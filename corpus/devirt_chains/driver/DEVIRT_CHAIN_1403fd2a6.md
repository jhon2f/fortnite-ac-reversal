# Devirtualized pseudocode — chain driver_1403fd2a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fd2a6` |
| seed | `0xb601e97e8d5fef3d` |
| insns_emulated | `4000` |
| expected_insns | `1387` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13ee` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1298 |
| raw mem_writes | 6558 |
| stmts after lifting | 7856 |
| constant-only writes before fold | 6484 |
| constant-only writes after fold  | 6484 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 5876 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x10
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13f0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2824)
    t2 = zext<?>(v2840)
    t3 = -(v2850)
    t4 = (v2882 - v2820)
    t5 = (v2884 + v2875)
    t6 = (v2900 + v2892)
    t7 = (v2902 * v2848)
    t8 = (v2965 - v2820)
    t9 = (v2967 - v2910)
   t10 = (v2910 + v2820)
   t11 = (v3289 - v3168)
   t12 = (v3282 + v3291)
   t13 = (v3307 + v3299)
   t14 = (v3336 + v2827)
   t15 = (v3291 + v3343)
   t16 = -(v3343)
   t17 = (v3359 + v2782)
   t18 = (v3367 + 0xfffffffffffffe88)
   t19 = (v3383 + v3375)
   t20 = zext<?>(v3393)
   t21 = (v3385 * v3394)
   t22 = (v3412 + v3351)
   t23 = (v3326 * v2914)
   t24 = (v3416 - v3435)
   t25 = (v3447 + v3439)
   t26 = (v3168 + v2991)
   t27 = (v3457 + v3435)
   t28 = (v3520 * v2914)
   t29 = (v3536 - v3522)
   t30 = (v3552 + v3522)
   t31 = (v3990 | v3394)
   t32 = (v3601 * v4037)
   t33 = (v4029 + v4044)
   t34 = (v4103 * v2914)
   t35 = (v4157 - v4153)
   t36 = (v4173 + v4165)
   t37 = (v4145 * v4048)
   t38 = (v4175 + v4183)
   t39 = (v4208 + v4153)
   t40 = (v4677 | v4630)
   t41 = (v4263 * v4679)
   t42 = (v4669 + v4686)
   t43 = (v4734 * v4679)
   t44 = (v4752 + v4760)
   t45 = zext<?>(v4817)
   t46 = zext<?>(v4820)
   t47 = zext<?>(v4837)
   t48 = zext<?>(v4840)
   t49 = zext<?>(v4848)
   t50 = zext<?>(v4857)
   t51 = zext<?>(v4860)
   t52 = zext<?>(v4868)
   t53 = zext<?>(v4877)
   t54 = zext<?>(v4880)
   t55 = zext<?>(v4889)
   t56 = (v4908 >> 0x17)
   t57 = zext<?>(v4917)
   t58 = zext<?>(v4920)
   t59 = (v4935 >> 0x16)
   t60 = zext<?>(v4944)
   t61 = zext<?>(v4947)
   t62 = concat(0x0, (((~(v4964) & ~(v4968)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4980)
   t64 = zext<?>(v4983)
   t65 = zext<?>(v4994)
   t66 = zext<?>(v5003)
   t67 = (v5004 << 0x17)
   t68 = (v4890 | v5014)
   t69 = zext<?>(v5028)
   t70 = (v5036 >> 0x2e)
   t71 = (v5045 >> 0x2d)
   t72 = zext<?>(v5065)
   t73 = zext<?>(v5068)
   t74 = zext<?>(v5076)
   t75 = concat(0x0, (((~(v5093) & ~(v5097)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v5101)
   t77 = zext<?>(v5110)
   t78 = concat(0x0, ((v5131 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5135)
   t80 = zext<?>(v5143)
   t81 = zext<?>(v5151)
   t82 = zext<?>(v5168)
   t83 = zext<?>(v5171)
   t84 = zext<?>(v5180)
   t85 = zext<?>(v5189)
   t86 = (v5190 << 0x2e)
   t87 = (v5021 & v5205)
   t88 = (v5207 | v5198)
   t89 = (v5242 * v4679)
   t90 = (v5264 + v5250)
   t91 = zext<?>(v5295)
   t92 = zext<?>(v5298)
   t93 = zext<?>(v5306)
   t94 = zext<?>(v5317)
   t95 = zext<?>(v5320)
   t96 = zext<?>(v5328)
   t97 = zext<?>(v5337)
   t98 = zext<?>(v5346)
   t99 = zext<?>(v5355)
  t100 = zext<?>(v5363)
  t101 = zext<?>(v5366)
  t102 = concat(0x0, ((v5383 == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, (((~(v5400) & ~(v5404)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5408)
  t105 = zext<?>(v5413)
  t106 = zext<?>(v5418)
  t107 = zext<?>(v5427)
  t108 = (v5428 << 0x17)
  t109 = (v5356 | v5438)
  t110 = zext<?>(v5454)
  t111 = zext<?>(v5462)
  t112 = zext<?>(v5472)
  t113 = zext<?>(v5475)
  t114 = concat(0x0, ((v5492 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, ((v5512 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v5516)
  t117 = zext<?>(v5524)
  t118 = concat(0x0, (((~(v5541) & ~(v5545)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v5566)
  t120 = zext<?>(v5575)
  t121 = concat(0x0, ((v5596 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v5600)
  t123 = zext<?>(v5608)
  t124 = zext<?>(v5616)
  t125 = zext<?>(v5624)
  t126 = zext<?>(v5633)
  t127 = zext<?>(v5642)
  t128 = (v5643 << 0x2e)
  t129 = (v5445 & v5658)
  t130 = (v5660 | v5651)
  t131 = (v5699 * v2914)
  t132 = (v5788 - v5784)
  t133 = (v5796 + v5745)
  t134 = (v5812 + v5804)
  t135 = (v5776 * v5822)
  t136 = (v5814 + v5824)
  t137 = (v5836 + v5784)
  t138 = zext<?>(v5868)
  t139 = zext<?>(v5871)
  t140 = zext<?>(v5879)
  t141 = zext<?>(v5888)
  t142 = zext<?>(v5897)
  t143 = zext<?>(v5906)
  t144 = zext<?>(v5909)
  t145 = zext<?>(v5920)
  t146 = zext<?>(v5928)
  t147 = zext<?>(v5938)
  t148 = concat(0x0, (((~(v5955) & ~(v5959)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5986)
  t150 = zext<?>(v5997)
  t151 = zext<?>(v6006)
  t152 = (v6007 << 0x17)
  t153 = (v5929 | v6017)
  t154 = zext<?>(v6031)
  t155 = zext<?>(v6039)
  t156 = zext<?>(v6049)
  t157 = zext<?>(v6057)
  t158 = zext<?>(v6065)
  t159 = concat(0x0, ((v6086 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6090)
  t161 = concat(0x0, (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6115)
  t163 = zext<?>(v6123)
  t164 = zext<?>(v6139)
  t165 = zext<?>(v6161)
  t166 = (v6024 & v6170)
  t167 = zext<?>(v6179)
  t168 = (v6180 << 0x2e)
  t169 = (v6172 | v6188)
  t170 = (v6222 - v6195)
  t171 = (v6238 + v6230)
  t172 = (v6240 * v5822)
  t173 = (v6260 + v6252)
  t174 = (v6350 * v6324)
  t175 = (v6371 + v6357)
  t176 = (v6783 * v2914)
  t177 = (v6892 - v6795)
  t178 = (v6906 - v6795)
  t179 = (v6964 + v6916)
  t180 = (v7027 - v6795)
  t181 = (v7053 + v7045)
  t182 = (v7065 ^ v7063)
  t183 = (v7067 * v7063)
  t184 = (v7078 >> 0x3c)
  t185 = (v7087 >> 0x20)
  t186 = (v7089 >> (zext<64>(extract<7:0>(v7080)) & 0x3f))
  t187 = (v7096 ^ v7074)
  t188 = (v7112 * v7063)
  t189 = (v7125 ^ v7123)
  t190 = (v7127 * v7123)
  t191 = (v7138 >> 0x3c)
  t192 = (v7147 >> 0x20)
  t193 = (v7149 >> (zext<64>(extract<7:0>(v7140)) & 0x3f))
  t194 = (v7156 ^ v7134)
  t195 = (v7163 * v7123)
  t196 = (v7216 - v7208)
  t197 = (v7170 ^ v7119)
  t198 = concat(0x0, ((v7265 == 1) ? 0x1 : 0x0))
  t199 = (v6391 ^ v7269)
  t200 = (v7273 * v7269)
  t201 = (v7284 >> 0x3c)
  t202 = (v7293 >> 0x20)
  t203 = (v7295 >> (zext<64>(extract<7:0>(v7286)) & 0x3f))
  t204 = (v7302 ^ v7280)
  t205 = (v7316 * v7269)
  t206 = (v7323 ^ v7119)
  t207 = concat(0x0, ((v7349 == 1) ? 0x1 : 0x0))
  t208 = (v7355 ^ v7353)
  t209 = (v7368 * v7353)
  t210 = (v7379 >> 0x3c)
  t211 = (v7388 >> 0x20)
  t212 = (v7390 >> (zext<64>(extract<7:0>(v7381)) & 0x3f))
  t213 = (v7397 ^ v7375)
  t214 = (v7404 * v7353)
  t215 = (v7411 ^ v7119)
  t216 = concat(0x0, ((v7430 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v7436)
  t218 = (v7271 ^ v7453)
  t219 = (v7455 * v7453)
  t220 = (v7466 >> 0x3c)
  t221 = (v7475 >> 0x20)
  t222 = (v7477 >> (zext<64>(extract<7:0>(v7468)) & 0x3f))
  t223 = (v7484 ^ v7462)
  t224 = (v7491 * v7453)
  t225 = (v7498 ^ v7119)
  t226 = (v7520 - v6795)
  t227 = (v7562 + v7554)
  t228 = (v7208 + v2792)
  t229 = (v7588 + v7580)
  t230 = (v7632 - v7625)
  t231 = (v7642 + v7634)
  t232 = (v7652 * v7654)
  t233 = (v7644 + v7654)
  t234 = (v7656 + v7644)
  t235 = (v7644 + v6195)
  t236 = (v7722 * v7660)
  t237 = (v7662 - v7749)
  t238 = (v7670 - v7749)
  t239 = (v7660 - v7749)
  t240 = (v7625 + v2820)
  t241 = (v7777 + v7749)
  t242 = (v7841 + v7833)
  t243 = (v7883 * v7885)
  t244 = (v7891 * v7887)
  t245 = (v7897 * v7887)
  t246 = (v7893 + v7885)
  t247 = (v7917 + v7899)
  t248 = (v8031 * v8039)
  t249 = -(v8069)
  t250 = (v8071 * v7704)
  t251 = (v8079 + v8069)
  t252 = (v8093 - v8083)
  t253 = (v8109 * v8091)
  t254 = (v8111 - v8083)
  t255 = (v8135 * v8091)
  t256 = (v8137 - v8083)
  t257 = (v8236 * v8039)
  t258 = (v8730 & 0xffffffffffffff00)
  t259 = (v8746 * v8739)
  t260 = (v8739 - v8728)
  t261 = (v8748 - v8764)
  t262 = (v8772 * v2914)
  t263 = (v7876 - v8764)
  t264 = (v8784 - v8780)
  t265 = (v8792 + v8800)
  t266 = (v8934 | v8732)
  t267 = (v8943 * v8936)
  t268 = (v8945 - v8764)
  t269 = (v8764 + v8780)
  t270 = (v8949 - v8780)
  t271 = -(v9029)
  t272 = (v9091 * v9093)
  t273 = (v9099 * v9095)
  t274 = (v9105 * v9095)
  t275 = (v9101 + v9093)
  t276 = (v9119 - v9093)
  t277 = (v9121 + v9107)
  t278 = concat(extract<63:8>(v9171), (extract<7:0>(v2840) ^ 0x1))
  t279 = zext<?>(v9181)
  t280 = (v9216 * v9209)
  t281 = (v9222 + v9218)
  t282 = (v9224 * v3138)
  t283 = zext<?>(v9392)
  t284 = (v9400 * v9242)
  t285 = (v9415 - v9407)
  t286 = (v9242 - v9407)
  t287 = -(v9497)
  t288 = (v9513 - v9497)
  t289 = (v9578 * v7704)
  t290 = (v9590 - v9586)
  t291 = (v9612 * v9614)
  t292 = (v9614 - v9598)
  t293 = (v9616 - v9598)
  t294 = (v9236 - v9598)
  t295 = (v9861 + v9853)
  t296 = (v9946 * v2914)
  t297 = -(v9954)
  t298 = (v9966 + v9958)
  t299 = (v9988 + v9980)
  t300 = (v10010 + v10002)
  t301 = (v10032 + v10024)
  t302 = (v10046 + v9954)
  t303 = (v10094 + v10086)
  t304 = (v10096 + v7602)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = extract<31:0>(v2818)
  t390 = extract<63:56>(v2818)
  t391 = extract<55:48>(v2818)
  t392 = extract<47:40>(v2818)
  t393 = extract<39:32>(v2818)
  t394 = extract<31:24>(v2818)
  t395 = extract<23:16>(v2818)
  t396 = extract<15:8>(v2818)
  t397 = (v2824 >> 0x1f)
  t398 = extract<63:56>(v2852)
  t399 = extract<55:48>(v2852)
  t400 = extract<47:40>(v2852)
  t401 = extract<39:32>(v2852)
  t402 = extract<31:24>(v2852)
  t403 = extract<23:16>(v2852)
  t404 = extract<15:8>(v2852)
  t405 = extract<63:56>(v2820)
  t406 = extract<55:48>(v2820)
  t407 = extract<47:40>(v2820)
  t408 = extract<39:32>(v2820)
  t409 = extract<31:24>(v2820)
  t410 = extract<23:16>(v2820)
  t411 = extract<15:8>(v2820)
  t412 = extract<63:56>(v3008)
  t413 = extract<55:48>(v3008)
  t414 = extract<47:40>(v3008)
  t415 = extract<39:32>(v3008)
  t416 = extract<31:24>(v3008)
  t417 = extract<23:16>(v3008)
  t418 = extract<15:8>(v3008)
  t419 = extract<63:56>(v3021)
  t420 = extract<55:48>(v3021)
  t421 = extract<47:40>(v3021)
  t422 = extract<39:32>(v3021)
  t423 = extract<31:24>(v3021)
  t424 = extract<23:16>(v3021)
  t425 = extract<15:8>(v3021)
  t426 = extract<63:56>(v3047)
  t427 = extract<55:48>(v3047)
  t428 = extract<47:40>(v3047)
  t429 = extract<39:32>(v3047)
  t430 = extract<31:24>(v3047)
  t431 = extract<23:16>(v3047)
  t432 = extract<15:8>(v3047)
  t433 = extract<63:56>(v3060)
  t434 = extract<55:48>(v3060)
  t435 = extract<47:40>(v3060)
  t436 = extract<39:32>(v3060)
  t437 = extract<31:24>(v3060)
  t438 = extract<23:16>(v3060)
  t439 = extract<15:8>(v3060)
  t440 = extract<63:56>(v3086)
  t441 = extract<55:48>(v3086)
  t442 = extract<47:40>(v3086)
  t443 = extract<39:32>(v3086)
  t444 = extract<31:24>(v3086)
  t445 = extract<23:16>(v3086)
  t446 = extract<15:8>(v3086)
  t447 = extract<63:56>(v3112)
  t448 = extract<55:48>(v3112)
  t449 = extract<47:40>(v3112)
  t450 = extract<39:32>(v3112)
  t451 = extract<31:24>(v3112)
  t452 = extract<23:16>(v3112)
  t453 = extract<15:8>(v3112)
  t454 = extract<63:56>(v3125)
  t455 = extract<55:48>(v3125)
  t456 = extract<47:40>(v3125)
  t457 = extract<39:32>(v3125)
  t458 = extract<31:24>(v3125)
  t459 = extract<23:16>(v3125)
  t460 = extract<15:8>(v3125)
  t461 = extract<63:56>(v3138)
  t462 = extract<55:48>(v3138)
  t463 = extract<47:40>(v3138)
  t464 = extract<39:32>(v3138)
  t465 = extract<31:24>(v3138)
  t466 = extract<23:16>(v3138)
  t467 = extract<15:8>(v3138)
  t468 = extract<63:56>(v3151)
  t469 = extract<55:48>(v3151)
  t470 = extract<47:40>(v3151)
  t471 = extract<39:32>(v3151)
  t472 = extract<31:24>(v3151)
  t473 = extract<23:16>(v3151)
  t474 = extract<15:8>(v3151)
  t475 = (extract<31:0>(v3138) >> 0x1f)
  t476 = extract<63:56>(v3394)
  t477 = extract<55:48>(v3394)
  t478 = extract<47:40>(v3394)
  t479 = extract<39:32>(v3394)
  t480 = extract<31:24>(v3393)
  t481 = extract<23:16>(v3393)
  t482 = extract<15:8>(v3393)
  t483 = extract<63:56>(v2914)
  t484 = extract<55:48>(v2914)
  t485 = extract<47:40>(v2914)
  t486 = extract<39:32>(v2914)
  t487 = extract<31:24>(v2840)
  t488 = extract<23:16>(v2840)
  t489 = extract<15:8>(v2840)
  t490 = extract<63:56>(v4062)
  t491 = extract<55:48>(v4062)
  t492 = extract<47:40>(v4062)
  t493 = extract<39:32>(v4062)
  t494 = extract<31:24>(v4062)
  t495 = extract<23:16>(v4062)
  t496 = extract<15:8>(v4062)
  t497 = extract<63:56>(v4048)
  t498 = extract<55:48>(v4048)
  t499 = extract<47:40>(v4048)
  t500 = extract<39:32>(v4048)
  t501 = extract<31:24>(v4048)
  t502 = extract<23:16>(v4048)
  t503 = extract<15:8>(v4048)
  t504 = extract<31:0>(v4815)
  t505 = (v4817 & 0x7fffff)
  t506 = extract<31:24>(v4820)
  t507 = extract<23:16>(v4820)
  t508 = extract<15:8>(v4820)
  t509 = extract<7:0>(v4820)
  t510 = (v4837 & 0x14d50d)
  t511 = (v4840 + v4840)
  t512 = extract<31:0>((0x54d50d + v4815))
  t513 = (v4857 & 0x7fffff)
  t514 = -(v4848)
  t515 = extract<31:0>((v4815 + v4869))
  t516 = (v4877 + 0x54d50d)
  t517 = (v4880 & 0x7fffff)
  t518 = extract<31:0>(v4910)
  t519 = (v4917 & 0x7fffff)
  t520 = extract<31:24>(v4920)
  t521 = extract<23:16>(v4920)
  t522 = extract<15:8>(v4920)
  t523 = extract<7:0>(v4920)
  t524 = extract<31:0>(v4937)
  t525 = (v4944 & 0x517067)
  t526 = (v4889 - v4860)
  t527 = (v4860 - v4820)
  t528 = ((v4980 + 0x68b833) + zext<?>(v4974))
  t529 = (v4983 - v4947)
  t530 = (v4994 - extract<31:0>(v4970))
  t531 = (v5003 & 0x7fffff)
  t532 = extract<63:56>(v5047)
  t533 = extract<55:48>(v5047)
  t534 = extract<47:40>(v5047)
  t535 = extract<39:32>(v5047)
  t536 = extract<31:24>(v5047)
  t537 = extract<23:16>(v5047)
  t538 = extract<15:8>(v5047)
  t539 = extract<31:0>(v5047)
  t540 = (v5065 & 0x28be7)
  t541 = (v4983 & 0x7fffff)
  t542 = (v5028 - v5076)
  t543 = (v4947 + extract<31:0>(v4970))
  t544 = -(v5101)
  t545 = (v5110 & 0x7fffff)
  t546 = (extract<31:0>(v5133) & extract<31:0>(v4970))
  t547 = (v5135 | extract<31:0>(v5099))
  t548 = (v5143 + v5068)
  t549 = (v5076 - v4920)
  t550 = extract<31:0>(v5038)
  t551 = (v5168 + zext<?>(v5162))
  t552 = (v5171 - v5151)
  t553 = (v5180 + 0x145f3)
  t554 = (v5295 & 0x1996c8)
  t555 = (v5298 + v5298)
  t556 = extract<31:0>((v4815 + v5315))
  t557 = (v5317 & 0x7fffff)
  t558 = -(v5306)
  t559 = (extract<31:0>(v4815) + v5328)
  t560 = (v5337 + 0x5996c8)
  t561 = (v5346 & 0x7fffff)
  t562 = (v5363 & 0x5b672d)
  t563 = (v5320 - 0x5996c8)
  t564 = (v5355 - v5320)
  t565 = extract<31:0>((v5389 + v4910))
  t566 = extract<31:0>((v5409 + v5411))
  t567 = (v5413 - v5366)
  t568 = (v5418 - extract<31:0>(v5406))
  t569 = (v5413 & 0x7fffff)
  t570 = (v5427 & 0x7fffff)
  t571 = extract<31:0>(v5470)
  t572 = (v5472 & 0x3e788)
  t573 = (v5454 - 0x2db396)
  t574 = (v5408 & 0x7fffff)
  t575 = (extract<31:0>(v5514) & extract<31:0>(v5389))
  t576 = (v5516 | extract<31:0>(v5498))
  t577 = (v5462 - v5454)
  t578 = extract<63:56>(v5547)
  t579 = extract<55:48>(v5547)
  t580 = extract<47:40>(v5547)
  t581 = extract<39:32>(v5547)
  t582 = extract<31:24>(v5547)
  t583 = extract<23:16>(v5547)
  t584 = extract<15:8>(v5547)
  t585 = (v5366 + extract<31:0>(v5406))
  t586 = -(v5566)
  t587 = (v5575 & 0x7fffff)
  t588 = (extract<31:0>(v5598) & extract<31:0>(v5406))
  t589 = (v5600 | extract<31:0>(v5564))
  t590 = (v5608 | v5475)
  t591 = (v5524 + extract<31:0>(v5038))
  t592 = (v5624 - v5616)
  t593 = (v5633 + 0x1f3c4)
  t594 = extract<31:0>(v5866)
  t595 = (v5868 & 0x2d92c2)
  t596 = (v5871 + v5871)
  t597 = (0x2d92c2 + extract<31:0>(v5866))
  t598 = -(v5879)
  t599 = extract<31:0>((v5866 + v5898))
  t600 = (v5906 + 0x2d92c2)
  t601 = (v5888 & 0x7fffff)
  t602 = (v5909 & 0x7fffff)
  t603 = (extract<31:0>(v4937) & 0x634ae6)
  t604 = (v5928 - v5920)
  t605 = extract<63:56>(v5214)
  t606 = extract<55:48>(v5214)
  t607 = extract<47:40>(v5214)
  t608 = extract<39:32>(v5214)
  t609 = extract<31:24>(v5214)
  t610 = extract<23:16>(v5214)
  t611 = extract<15:8>(v5214)
  t612 = (v5920 - v4820)
  t613 = ((extract<31:0>(v4910) + 0x31a573) + zext<?>(v5980))
  t614 = (v5986 - v5938)
  t615 = (v5997 - extract<31:0>(v5961))
  t616 = (v6006 & 0x7fffff)
  t617 = (v5986 & 0x7fffff)
  t618 = (extract<31:0>(v6047) & 0x31348)
  t619 = (v5938 | extract<31:0>(v5961))
  t620 = -(v6057)
  t621 = (v6065 & 0x7fffff)
  t622 = (extract<31:0>(v6088) & extract<31:0>(v5961))
  t623 = (v6031 - v6039)
  t624 = (extract<31:0>(v6113) | v6090)
  t625 = (v6115 | v6049)
  t626 = (v6039 - v4920)
  t627 = (extract<31:0>(v5038) + zext<?>(v6133))
  t628 = extract<63:56>(v5667)
  t629 = extract<55:48>(v5667)
  t630 = extract<47:40>(v5667)
  t631 = extract<39:32>(v5667)
  t632 = extract<31:24>(v5667)
  t633 = extract<23:16>(v5667)
  t634 = extract<15:8>(v5667)
  t635 = (v6139 - v6123)
  t636 = (v6161 + 0x189a4)
  t637 = extract<63:56>(v6195)
  t638 = extract<55:48>(v6195)
  t639 = extract<47:40>(v6195)
  t640 = extract<39:32>(v6195)
  t641 = extract<31:24>(v6195)
  t642 = extract<23:16>(v6195)
  t643 = extract<15:8>(v6195)
  t644 = (v7243 - v7250)
  t645 = (v7327 - v7334)
  t646 = extract<63:56>(v7271)
  t647 = extract<55:48>(v7271)
  t648 = extract<47:40>(v7271)
  t649 = extract<39:32>(v7271)
  t650 = extract<31:24>(v7271)
  t651 = extract<23:16>(v7271)
  t652 = extract<15:8>(v7271)
  t653 = (v7415 - v7422)
  t654 = (extract<31:0>(v7434) & extract<31:0>(v7351))
  t655 = extract<63:56>(v7502)
  t656 = extract<55:48>(v7502)
  t657 = extract<47:40>(v7502)
  t658 = extract<39:32>(v7502)
  t659 = extract<31:24>(v7502)
  t660 = extract<23:16>(v7502)
  t661 = extract<15:8>(v7502)
  t662 = extract<63:56>(v7602)
  t663 = extract<55:48>(v7602)
  t664 = extract<47:40>(v7602)
  t665 = extract<39:32>(v7602)
  t666 = extract<31:24>(v7602)
  t667 = extract<23:16>(v7602)
  t668 = extract<15:8>(v7602)
  t669 = extract<63:56>(v7704)
  t670 = extract<55:48>(v7704)
  t671 = extract<47:40>(v7704)
  t672 = extract<39:32>(v7704)
  t673 = extract<63:56>(v7855)
  t674 = extract<55:48>(v7855)
  t675 = extract<47:40>(v7855)
  t676 = extract<39:32>(v7855)
  t677 = extract<31:24>(v7855)
  t678 = extract<23:16>(v7855)
  t679 = extract<15:8>(v7855)
  t680 = extract<63:56>(v8008)
  t681 = extract<55:48>(v8008)
  t682 = extract<47:40>(v8008)
  t683 = extract<39:32>(v8008)
  t684 = extract<31:24>(v8008)
  t685 = extract<23:16>(v8008)
  t686 = extract<15:8>(v8008)
  t687 = extract<63:56>(v8050)
  t688 = extract<55:48>(v8050)
  t689 = extract<47:40>(v8050)
  t690 = extract<39:32>(v8050)
  t691 = extract<31:24>(v8050)
  t692 = extract<23:16>(v8050)
  t693 = extract<15:8>(v8050)
  t694 = extract<63:56>(v8248)
  t695 = extract<55:48>(v8248)
  t696 = extract<47:40>(v8248)
  t697 = extract<39:32>(v8248)
  t698 = extract<31:24>(v8248)
  t699 = extract<23:16>(v8248)
  t700 = extract<15:8>(v8248)
  t701 = (extract<7:0>(v2840) ^ 0x1)
  t702 = zext<?>(v9180)
  t703 = extract<63:56>(v9268)
  t704 = extract<55:48>(v9268)
  t705 = extract<47:40>(v9268)
  t706 = extract<39:32>(v9268)
  t707 = extract<31:24>(v9268)
  t708 = extract<23:16>(v9268)
  t709 = extract<15:8>(v9268)
  t710 = extract<63:56>(v9281)
  t711 = extract<55:48>(v9281)
  t712 = extract<47:40>(v9281)
  t713 = extract<39:32>(v9281)
  t714 = extract<31:24>(v9281)
  t715 = extract<23:16>(v9281)
  t716 = extract<15:8>(v9281)
  t717 = extract<63:56>(v9294)
  t718 = extract<55:48>(v9294)
  t719 = extract<47:40>(v9294)
  t720 = extract<39:32>(v9294)
  t721 = extract<31:24>(v9294)
  t722 = extract<23:16>(v9294)
  t723 = extract<15:8>(v9294)
  t724 = extract<63:56>(v9307)
  t725 = extract<55:48>(v9307)
  t726 = extract<47:40>(v9307)
  t727 = extract<39:32>(v9307)
  t728 = extract<31:24>(v9307)
  t729 = extract<23:16>(v9307)
  t730 = extract<15:8>(v9307)
  t731 = extract<63:56>(v8224)
  t732 = extract<55:48>(v8224)
  t733 = extract<47:40>(v8224)
  t734 = extract<39:32>(v8224)
  t735 = extract<31:24>(v8224)
  t736 = extract<23:16>(v8224)
  t737 = extract<15:8>(v8224)
  t738 = extract<63:56>(v9331)
  t739 = extract<55:48>(v9331)
  t740 = extract<47:40>(v9331)
  t741 = extract<39:32>(v9331)
  t742 = extract<31:24>(v9331)
  t743 = extract<23:16>(v9331)
  t744 = extract<15:8>(v9331)
  t745 = extract<63:56>(v9081)
  t746 = extract<55:48>(v9081)
  t747 = extract<47:40>(v9081)
  t748 = extract<39:32>(v9081)
  t749 = extract<31:24>(v9081)
  t750 = extract<23:16>(v9081)
  t751 = extract<15:8>(v9081)
  t752 = extract<63:56>(v9163)
  t753 = extract<55:48>(v9163)
  t754 = extract<47:40>(v9163)
  t755 = extract<39:32>(v9163)
  t756 = extract<31:24>(v9163)
  t757 = extract<23:16>(v9163)
  t758 = extract<15:8>(v9163)
  t759 = extract<63:56>(v9232)
  t760 = extract<55:48>(v9232)
  t761 = extract<47:40>(v9232)
  t762 = extract<39:32>(v9232)
  t763 = extract<31:24>(v9232)
  t764 = extract<23:16>(v9232)
  t765 = extract<15:8>(v9232)
  t766 = (0x1 & v9181)
  t767 = extract<63:56>(v9478)
  t768 = extract<55:48>(v9478)
  t769 = extract<47:40>(v9478)
  t770 = extract<39:32>(v9478)
  t771 = extract<31:24>(v9478)
  t772 = extract<23:16>(v9478)
  t773 = extract<15:8>(v9478)
  t774 = extract<63:56>(v9557)
  t775 = extract<55:48>(v9557)
  t776 = extract<47:40>(v9557)
  t777 = extract<39:32>(v9557)
  t778 = extract<31:24>(v9557)
  t779 = extract<23:16>(v9557)
  t780 = extract<15:8>(v9557)
  t781 = extract<63:56>(v9762)
  t782 = extract<55:48>(v9762)
  t783 = extract<47:40>(v9762)
  t784 = extract<39:32>(v9762)
  t785 = extract<31:24>(v9762)
  t786 = extract<23:16>(v9762)
  t787 = extract<15:8>(v9762)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f7ef2e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ace63d: mov rbp, rsp
    rbp = v2770;

    // 0x140ace647: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ace652: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140ace65e: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140ace666: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140ace66e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140ace676: mov eax, ecx
    rax = t1;

    // 0x140ace678: mov r14, rcx
    r14 = v2818;

    // 0x140ace682: shr eax, 0x1f
    rax = t2;

    // 0x140ace685: mov rsi, rax
    rsi = v2841;

    // 0x140ace688: mov rax, rdx
    rax = v2820;

    // 0x140ace68b: neg rax
    rax = t3;

    // 0x140ace68e: mov r13, rax
    r13 = v2852;

    // 0x140ace6a5: mov rcx, rdi
    rcx = v2805;

    // 0x140ace6a8: sub rcx, rdx
    rcx = t4;

    // 0x140ace6ab: add rcx, rax
    rcx = t5;

    // 0x140ace6b8: add rax, rcx
    rax = t6;

    // 0x140ace6bb: imul rax, rsi
    rax = t7;

    // 0x140ace6bf: mov r10, rsi
    r10 = v2848;

    // 0x140ace6f4: sub rcx, rdx
    rcx = t8;

    // 0x140ace6f7: sub rcx, rax
    rcx = t9;

    // 0x140ace6fa: add rax, rdx
    rax = t10;

    // 0x140ace6fd: mov r8, rdx
    r8 = v2820;

    // 0x140ace70b: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140ace717: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140ace72f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140ace73b: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140ace747: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ace756: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140ace765: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140ace774: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140ace783: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140ace792: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140ace7a1: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140ace7ca: mov rsi, rdx
    rsi = v3164;

    // 0x140ace7cd: mov rbx, rdx
    rbx = v3164;

    // 0x140ace7e5: mov rdi, rsi
    rdi = v3223;

    // 0x140ace7ec: or rcx, rdi
    rcx = v3177;

    // 0x140ace7ef: mov rdi, rbx
    rdi = v3186;

    // 0x140ace811: mov rsi, r13
    rsi = v2860;

    // 0x140ace814: sub rsi, rax
    rsi = t11;

    // 0x140ace817: add rdi, rsi
    rdi = t12;

    // 0x140ace824: add rcx, rdi
    rcx = t13;

    // 0x140ace82e: add rcx, rdx
    rcx = v3309;

    // 0x140ace83e: add rdx, r14
    rdx = t14;

    // 0x140ace841: add rsi, rdx
    rsi = t15;

    // 0x140ace844: neg rdx
    rdx = t16;

    // 0x140ace847: add rdx, rbp
    rdx = t17;

    // 0x140ace84a: add rdx, -0x178
    rdx = t18;

    // 0x140ace85b: add rdi, rdx
    rdi = t19;

    // 0x140ace85e: shr r9d, 0x1f
    r9 = t20;

    // 0x140ace866: imul rdi, r9
    rdi = t21;

    // 0x140ace86a: add rdi, rsi
    rdi = t22;

    // 0x140ace871: imul rcx, r10
    rcx = t23;

    // 0x140ace875: sub rdi, rcx
    rdi = t24;

    // 0x140ace882: add rdx, rdi
    rdx = t25;

    // 0x140ace885: add rax, r8
    rax = t26;

    // 0x140ace888: add rax, rcx
    rax = t27;

    // 0x140ace88f: add rax, rdx
    rax = v3465;

    // 0x140ace8b4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x140ace8cc: imul rdx, r10
    rdx = t28;

    // 0x140ace8da: sub rcx, rdx
    rcx = t29;

    // 0x140ace8e0: add rax, rdx
    rax = t30;

    // 0x140ace8e7: add rax, rcx
    rax = v3560;

    // 0x140ace8f7: mov rcx, r14
    rcx = v3502;

    // 0x140ace914: mov r10, r8
    r10 = v3487;

    // 0x140ace917: xor r8, rdi
    r8 = v3609;

    // 0x140ace91e: mov rcx, r8
    rcx = v3620;

    // 0x140ace925: mov r9, r8
    r9 = v3620;

    // 0x140ace932: mov r13, r9
    r13 = v3649;

    // 0x140ace93f: mov r9, r10
    r9 = v3611;

    // 0x140ace942: mov rbx, r10
    rbx = v3611;

    // 0x140ace945: xor r9, r8
    r9 = v3658;

    // 0x140ace94c: mov rcx, r9
    rcx = v3671;

    // 0x140ace953: mov r10, r9
    r10 = v3671;

    // 0x140ace98e: mov r9, rbx
    r9 = v3662;

    // 0x140ace998: xor r9, rdi
    r9 = v3751;

    // 0x140ace99f: mov rcx, r9
    rcx = v3773;

    // 0x140ace9a6: mov r10, r9
    r10 = v3773;

    // 0x140ace9dd: or rcx, r8
    rcx = v3731;

    // 0x140ace9ee: mov r9, rbx
    r9 = v3662;

    // 0x140ace9f1: xor r9, r8
    r9 = v3876;

    // 0x140ace9f8: mov rcx, r9
    rcx = v3887;

    // 0x140ace9ff: mov r10, r9
    r10 = v3887;

    // 0x140acea4a: mov rcx, rax
    rcx = v3983;

    // 0x140acea51: mov r8, qword ptr [rbp - 0x18]
    r8 = v2805;

    // 0x140acea55: mov rax, r8
    rax = v4003;

    // 0x140acea62: mov rbx, rax
    rbx = v4009;

    // 0x140acea72: or rcx, qword ptr [rbp - 0x50]
    rcx = t31;

    // 0x140acea76: imul rdx, rcx
    rdx = t32;

    // 0x140acea7a: mov r9, rcx
    r9 = v4037;

    // 0x140acea7d: add rax, rdx
    rax = t33;

    // 0x140acea84: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3112;

    // 0x140aceac6: mov r10, r15
    r10 = v2822;

    // 0x140aceacd: mov rsi, r14
    rsi = v3502;

    // 0x140aceae0: imul rcx, qword ptr [rbp - 0x20]
    rcx = t34;

    // 0x140aceae8: sub rdx, rcx
    rdx = t35;

    // 0x140aceaf5: add rsi, rdx
    rsi = t36;

    // 0x140aceaf8: imul rdi, r9
    rdi = t37;

    // 0x140aceafc: mov r15, r9
    r15 = v4048;

    // 0x140aceb03: add rsi, rdi
    rsi = t38;

    // 0x140aceb09: add rax, rcx
    rax = t39;

    // 0x140aceb10: add rax, rsi
    rax = v4216;

    // 0x140aceb2e: mov rcx, r14
    rcx = v3502;

    // 0x140aceb31: mov r13, r14
    r13 = v3502;

    // 0x140aceb4e: mov r8, rsi
    r8 = v4238;

    // 0x140aceb51: mov r10, rsi
    r10 = v4238;

    // 0x140aceb54: xor r8, rdi
    r8 = v4271;

    // 0x140aceb5b: mov rcx, r8
    rcx = v4284;

    // 0x140aceb62: mov rsi, r8
    rsi = v4284;

    // 0x140aceb79: mov r9, r10
    r9 = v4275;

    // 0x140aceb7c: mov r14, r10
    r14 = v4275;

    // 0x140aceb7f: xor r9, r8
    r9 = v4320;

    // 0x140aceb86: mov rcx, r9
    rcx = v4333;

    // 0x140aceb8d: mov r10, r9
    r10 = v4333;

    // 0x140acebc8: mov r8, r14
    r8 = v4324;

    // 0x140acebd2: xor r8, rsi
    r8 = v4413;

    // 0x140acebd9: mov rcx, r8
    rcx = v4435;

    // 0x140acebe0: mov r9, r8
    r9 = v4435;

    // 0x140acec17: or rcx, rdi
    rcx = v4393;

    // 0x140acec28: mov r8, r14
    r8 = v4324;

    // 0x140acec2b: xor r8, rdi
    r8 = v4538;

    // 0x140acec32: mov rcx, r8
    rcx = v4549;

    // 0x140acec39: mov r9, r8
    r9 = v4549;

    // 0x140acec86: mov rax, r15
    rax = v4187;

    // 0x140acec89: or rax, rcx
    rax = t40;

    // 0x140acec8c: imul rdx, rax
    rdx = t41;

    // 0x140acec90: add rsi, rdx
    rsi = t42;

    // 0x140acec93: mov rdi, rsi
    rdi = v4690;

    // 0x140aceca0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2822;

    // 0x140aceca7: mov rdx, r13
    rdx = v4251;

    // 0x140acecce: imul rsi, rax
    rsi = t43;

    // 0x140acecd2: add rdx, rsi
    rdx = t44;

    // 0x140acecf2: mov r11, qword ptr [rbp - 8]
    r11 = v3060;

    // 0x140acecf6: mov ecx, r11d
    rcx = t45;

    // 0x140acecf9: and ecx, r10d
    rcx = t46;

    // 0x140acecfc: mov edi, ecx
    rdi = t46;

    // 0x140aced04: mov ecx, r11d
    rcx = t47;

    // 0x140aced07: and ecx, 0x14d50d
    rcx = t48;

    // 0x140aced0d: add ecx, ecx
    rcx = t49;

    // 0x140aced0f: lea edx, [r11 + 0x54d50d]
    rdx = t50;

    // 0x140aced16: and edx, r10d
    rdx = t51;

    // 0x140aced19: neg ecx
    rcx = t52;

    // 0x140aced1b: lea r13d, [r11 + rcx]
    r13 = t53;

    // 0x140aced1f: add r13d, 0x54d50d
    r13 = t54;

    // 0x140aced26: and r13d, r10d
    r13 = t55;

    // 0x140aced30: mov r12, r11
    r12 = v4815;

    // 0x140aced33: shr r12, 0x17
    r12 = t56;

    // 0x140aced37: mov r9d, r12d
    r9 = t57;

    // 0x140aced3a: and r9d, r10d
    r9 = t58;

    // 0x140aced44: mov r15, r11
    r15 = v4815;

    // 0x140aced47: shr r15, 0x16
    r15 = t59;

    // 0x140aced4b: mov ebx, r15d
    rbx = t60;

    // 0x140aced4e: and ebx, 0x517067
    rbx = t61;

    // 0x140aced59: seta cl
    rcx = t62;

    // 0x140aced5e: mov edx, r12d
    rdx = t63;

    // 0x140aced61: adc edx, 0x68b833
    rdx = t64;

    // 0x140aced67: mov esi, edx
    rsi = t64;

    // 0x140aced69: sub esi, ebx
    rsi = t65;

    // 0x140aced6b: sub esi, ecx
    rsi = t66;

    // 0x140aced6d: mov edi, esi
    rdi = t66;

    // 0x140aced6f: shl rsi, 0x17
    rsi = t67;

    // 0x140aced73: or r13, rsi
    r13 = t68;

    // 0x140aced76: and edi, r10d
    rdi = t69;

    // 0x140aced79: mov r14, r11
    r14 = v4815;

    // 0x140aced7c: shr r14, 0x2e
    r14 = t70;

    // 0x140aced80: mov r8, r11
    r8 = v4815;

    // 0x140aced83: shr r8, 0x2d
    r8 = t71;

    // 0x140aced8b: mov esi, r8d
    rsi = t72;

    // 0x140aced8e: and esi, 0x28be7
    rsi = t73;

    // 0x140aced94: and edx, r10d
    rdx = t74;

    // 0x140aced9c: seta r8b
    r8 = t75;

    // 0x140aceda0: add ebx, ecx
    rbx = t76;

    // 0x140aceda2: neg ebx
    rbx = t77;

    // 0x140acedac: sete dil
    rdi = t78;

    // 0x140acedb0: and edi, ecx
    rdi = t79;

    // 0x140acedb2: or edi, r8d
    rdi = t80;

    // 0x140acedb5: add edi, esi
    rdi = t81;

    // 0x140acedba: mov ecx, r14d
    rcx = t82;

    // 0x140acedbd: adc ecx, 0
    rcx = t83;

    // 0x140acedc0: sub ecx, edi
    rcx = t84;

    // 0x140acedc2: add ecx, 0x145f3
    rcx = t85;

    // 0x140acedc8: shl rcx, 0x2e
    rcx = t86;

    // 0x140acedd6: and r13, rdx
    r13 = t87;

    // 0x140acedd9: or r13, rcx
    r13 = t88;

    // 0x140acedea: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4251;

    // 0x140acedfe: imul rsi, rax
    rsi = t89;

    // 0x140acee13: add rax, rsi
    rax = t90;

    // 0x140acee22: mov eax, r11d
    rax = t91;

    // 0x140acee25: and eax, 0x1996c8
    rax = t92;

    // 0x140acee2a: add eax, eax
    rax = t93;

    // 0x140acee31: lea edi, [r11 + rcx]
    rdi = t94;

    // 0x140acee35: and edi, r10d
    rdi = t95;

    // 0x140acee38: neg eax
    rax = t96;

    // 0x140acee3a: add r11d, eax
    r11 = t97;

    // 0x140acee3d: add r11d, 0x5996c8
    r11 = t98;

    // 0x140acee44: and r11d, r10d
    r11 = t99;

    // 0x140acee47: mov ebx, r15d
    rbx = t100;

    // 0x140acee4a: and ebx, 0x5b672d
    rbx = t101;

    // 0x140acee55: setb r8b
    r8 = t102;

    // 0x140acee5f: seta r9b
    r9 = t103;

    // 0x140acee63: lea r10d, [r8 + r12]
    r10 = t104;

    // 0x140acee6c: lea edi, [r10 + rax]
    rdi = t105;

    // 0x140acee70: mov edx, edi
    rdx = t105;

    // 0x140acee72: sub edi, ebx
    rdi = t106;

    // 0x140acee74: sub edi, r9d
    rdi = t107;

    // 0x140acee77: mov esi, edi
    rsi = t107;

    // 0x140acee79: shl rdi, 0x17
    rdi = t108;

    // 0x140acee7d: or r11, rdi
    r11 = t109;

    // 0x140acee85: and edx, ecx
    rdx = t110;

    // 0x140acee87: and esi, ecx
    rsi = t111;

    // 0x140acee89: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5047;

    // 0x140acee8d: mov edi, ecx
    rdi = t112;

    // 0x140acee8f: and edi, 0x3e788
    rdi = t113;

    // 0x140acee99: setb cl
    rcx = t114;

    // 0x140aceea5: sete al
    rax = t115;

    // 0x140aceea8: and eax, r8d
    rax = t116;

    // 0x140aceeab: or eax, ecx
    rax = t117;

    // 0x140aceeb1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2818;

    // 0x140aceebc: mov r8, qword ptr [rbp - 0x108]
    r8 = v4783;

    // 0x140aceec7: seta cl
    rcx = t118;

    // 0x140aceeca: add ebx, r9d
    rbx = t119;

    // 0x140aceecd: neg ebx
    rbx = t120;

    // 0x140aceed7: sete dl
    rdx = t121;

    // 0x140aceeda: and edx, r9d
    rdx = t122;

    // 0x140aceedd: or edx, ecx
    rdx = t123;

    // 0x140aceedf: or edx, edi
    rdx = t124;

    // 0x140aceee1: add eax, r14d
    rax = t125;

    // 0x140aceee4: sub eax, edx
    rax = t126;

    // 0x140aceee6: add eax, 0x1f3c4
    rax = t127;

    // 0x140aceeeb: shl rax, 0x2e
    rax = t128;

    // 0x140aceef9: and r11, rcx
    r11 = t129;

    // 0x140aceefc: or r11, rax
    r11 = t130;

    // 0x140acef09: mov r10, qword ptr [rbp - 0x30]
    r10 = v2822;

    // 0x140acef10: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4251;

    // 0x140acef14: mov rcx, rdi
    rcx = v5685;

    // 0x140acef34: mov rdx, rdi
    rdx = v5685;

    // 0x140acef47: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4630;

    // 0x140acef4f: imul rdx, rdi
    rdx = v5728;

    // 0x140acef73: imul rax, qword ptr [rbp - 0x20]
    rax = t131;

    // 0x140acef7b: sub rcx, rax
    rcx = t132;

    // 0x140acef7e: add rcx, rdx
    rcx = t133;

    // 0x140acef8b: add rdx, rcx
    rdx = t134;

    // 0x140acef8e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3394;

    // 0x140acef92: imul r8, rdi
    r8 = t135;

    // 0x140acef96: add rdx, r8
    rdx = t136;

    // 0x140acef9d: add rsi, rax
    rsi = t137;

    // 0x140acefa5: add rsi, rdx
    rsi = v5844;

    // 0x140acefad: mov rdx, qword ptr [rbp - 8]
    rdx = v3060;

    // 0x140acefb1: mov eax, edx
    rax = t138;

    // 0x140acefb3: and eax, ecx
    rax = t139;

    // 0x140acefb5: add eax, eax
    rax = t140;

    // 0x140acefb7: add ecx, edx
    rcx = t141;

    // 0x140acefb9: neg eax
    rax = t142;

    // 0x140acefbb: lea ebx, [rdx + rax]
    rbx = t143;

    // 0x140acefbe: add ebx, 0x2d92c2
    rbx = t144;

    // 0x140acefc9: and ecx, eax
    rcx = t145;

    // 0x140acefcb: and ebx, eax
    rbx = t146;

    // 0x140acefd3: and r15d, 0x634ae6
    r15 = t147;

    // 0x140acefde: seta al
    rax = t148;

    // 0x140acefe5: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4798;

    // 0x140aceff3: adc r12d, 0x31a573
    r12 = t149;

    // 0x140aceffa: mov ecx, r12d
    rcx = t149;

    // 0x140aceffd: sub ecx, r15d
    rcx = t150;

    // 0x140acf000: sub ecx, eax
    rcx = t151;

    // 0x140acf002: mov edx, ecx
    rdx = t151;

    // 0x140acf004: shl rcx, 0x17
    rcx = t152;

    // 0x140acf008: or rbx, rcx
    rbx = t153;

    // 0x140acf00b: and edx, r9d
    rdx = t154;

    // 0x140acf00e: and r12d, r9d
    r12 = t155;

    // 0x140acf011: mov r13, qword ptr [rbp - 0x40]
    r13 = v5047;

    // 0x140acf015: and r13d, 0x31348
    r13 = t156;

    // 0x140acf01c: or r15d, eax
    r15 = t157;

    // 0x140acf01f: neg r15d
    r15 = t158;

    // 0x140acf02b: sete cl
    rcx = t159;

    // 0x140acf02e: and ecx, eax
    rcx = t160;

    // 0x140acf035: seta al
    rax = t161;

    // 0x140acf038: or eax, ecx
    rax = t162;

    // 0x140acf03a: or eax, r13d
    rax = t163;

    // 0x140acf044: adc r14d, 0
    r14 = t164;

    // 0x140acf048: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5280;

    // 0x140acf053: sub r14d, eax
    r14 = t165;

    // 0x140acf060: and rbx, rax
    rbx = t166;

    // 0x140acf063: add r14d, 0x189a4
    r14 = t167;

    // 0x140acf06a: shl r14, 0x2e
    r14 = t168;

    // 0x140acf06e: or rbx, r14
    rbx = t169;

    // 0x140acf089: sub rax, rbx
    rax = t170;

    // 0x140acf096: add rcx, rax
    rcx = t171;

    // 0x140acf099: mov rax, rbx
    rax = v6195;

    // 0x140acf09c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4324;

    // 0x140acf0a3: sub rax, r11
    rax = v6248;

    // 0x140acf0a6: imul rcx, rdi
    rcx = t172;

    // 0x140acf0aa: mov r14, rdi
    r14 = v5822;

    // 0x140acf0ad: add rcx, rax
    rcx = t173;

    // 0x140acf0b0: mov r13, qword ptr [rbp - 0x28]
    r13 = v2963;

    // 0x140acf0b8: add rcx, r11
    rcx = v6250;

    // 0x140acf0d6: mov r12, r10
    r12 = v5676;

    // 0x140acf0d9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4251;

    // 0x140acf0ed: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4613;

    // 0x140acf0f1: or rsi, qword ptr [rbp - 0x90]
    rsi = v4400;

    // 0x140acf0f8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4509;

    // 0x140acf0ff: or rdx, qword ptr [rbp - 0x78]
    rdx = v4048;

    // 0x140acf103: or rdx, rsi
    rdx = v6343;

    // 0x140acf106: imul rdx, rcx
    rdx = t174;

    // 0x140acf11b: add rcx, rdx
    rcx = t175;

    // 0x140acf122: mov r15, qword ptr [rcx + r8]
    r15 = v5667;

    // 0x140acf130: mov r9, qword ptr [rbp - 0x60]
    r9 = v3953;

    // 0x140acf134: mov rsi, r9
    rsi = v6395;

    // 0x140acf137: xor rsi, rdx
    rsi = v6393;

    // 0x140acf13e: mov rcx, rsi
    rcx = v6406;

    // 0x140acf145: mov rax, rsi
    rax = v6406;

    // 0x140acf15c: mov r8, r9
    r8 = v6395;

    // 0x140acf15f: xor r8, rdi
    r8 = v6442;

    // 0x140acf166: mov rcx, r8
    rcx = v6453;

    // 0x140acf16d: mov rsi, r8
    rsi = v6453;

    // 0x140acf18f: mov r8, r9
    r8 = v6395;

    // 0x140acf192: mov r10, r9
    r10 = v6395;

    // 0x140acf195: xor r8, rdi
    r8 = v6504;

    // 0x140acf19c: mov rcx, r8
    rcx = v6517;

    // 0x140acf1a3: mov r9, r8
    r9 = v6517;

    // 0x140acf1db: mov r8, r10
    r8 = v6508;

    // 0x140acf1de: xor r8, rsi
    r8 = v6583;

    // 0x140acf1e5: mov rcx, r8
    rcx = v6594;

    // 0x140acf1ec: mov r9, r8
    r9 = v6594;

    // 0x140acf227: mov r8, r10
    r8 = v6508;

    // 0x140acf22a: xor r8, rdi
    r8 = v6677;

    // 0x140acf231: mov rcx, r8
    rcx = v6688;

    // 0x140acf238: mov r9, r8
    r9 = v6688;

    // 0x140acf27c: sub rbx, rdx
    rbx = v6781;

    // 0x140acf27f: imul rbx, qword ptr [rbp - 0x20]
    rbx = t176;

    // 0x140acf284: add rbx, rdx
    rbx = v6791;

    // 0x140acf291: mov rsi, r11
    rsi = v6250;

    // 0x140acf294: xor rsi, rdx
    rsi = v6803;

    // 0x140acf29b: mov rcx, rsi
    rcx = v6814;

    // 0x140acf2a2: mov rdi, rsi
    rdi = v6814;

    // 0x140acf2d5: sub rdx, rbx
    rdx = t177;

    // 0x140acf2dc: mov rsi, rdi
    rsi = v6854;

    // 0x140acf2df: sub rsi, rbx
    rsi = t178;

    // 0x140acf2e2: sub rsi, rdx
    rsi = v6908;

    // 0x140acf2ef: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3662;

    // 0x140acf2f6: xor r9, r8
    r9 = v6924;

    // 0x140acf2fd: mov rcx, r9
    rcx = v6935;

    // 0x140acf304: mov r10, r9
    r10 = v6935;

    // 0x140acf318: add rdi, rsi
    rdi = t179;

    // 0x140acf330: mov rax, qword ptr [rbp - 0x38]
    rax = v4630;

    // 0x140acf33f: mov rcx, r10
    rcx = v6985;

    // 0x140acf342: sub rcx, rbx
    rcx = t180;

    // 0x140acf345: sub rcx, rdx
    rcx = v7029;

    // 0x140acf348: sub rcx, rdi
    rcx = v7037;

    // 0x140acf355: add rsi, rcx
    rsi = t181;

    // 0x140acf362: mov r10, r15
    r10 = v6391;

    // 0x140acf365: xor r10, r9
    r10 = t182;

    // 0x140acf368: imul r10, r9
    r10 = t183;

    // 0x140acf36c: mov rcx, r10
    rcx = v7074;

    // 0x140acf36f: shr rcx, 0x3c
    rcx = t184;

    // 0x140acf373: mov r8, r10
    r8 = v7074;

    // 0x140acf376: shr r8, 0x20
    r8 = t185;

    // 0x140acf37a: shr r8, cl
    r8 = t186;

    // 0x140acf383: xor r8, r10
    r8 = t187;

    // 0x140acf386: imul r8, r9
    r8 = t188;

    // 0x140acf394: mov r10, r15
    r10 = v6391;

    // 0x140acf397: xor r10, r9
    r10 = t189;

    // 0x140acf39a: imul r10, r9
    r10 = t190;

    // 0x140acf39e: mov rcx, r10
    rcx = v7134;

    // 0x140acf3a1: shr rcx, 0x3c
    rcx = t191;

    // 0x140acf3a5: mov r14, r10
    r14 = v7134;

    // 0x140acf3a8: shr r14, 0x20
    r14 = t192;

    // 0x140acf3ac: shr r14, cl
    r14 = t193;

    // 0x140acf3af: xor r14, r10
    r14 = t194;

    // 0x140acf3b2: imul r14, r9
    r14 = t195;

    // 0x140acf3b6: mov rax, qword ptr [rbp - 0x58]
    rax = v3983;

    // 0x140acf3c9: add r9, rbx
    r9 = v6795;

    // 0x140acf3cc: add r9, rsi
    r9 = v7200;

    // 0x140acf3d9: sub r10, r9
    r10 = t196;

    // 0x140acf3e8: xor r14, r8
    r14 = t197;

    // 0x140acf3fb: sete r11b
    r11 = t198;

    // 0x140acf409: mov rax, r15
    rax = v6391;

    // 0x140acf40c: xor r15, r14
    r15 = t199;

    // 0x140acf40f: imul r15, r14
    r15 = t200;

    // 0x140acf413: mov rcx, r15
    rcx = v7280;

    // 0x140acf416: shr rcx, 0x3c
    rcx = t201;

    // 0x140acf41a: mov r12, r15
    r12 = v7280;

    // 0x140acf41d: shr r12, 0x20
    r12 = t202;

    // 0x140acf421: shr r12, cl
    r12 = t203;

    // 0x140acf427: xor r12, r15
    r12 = t204;

    // 0x140acf42a: imul r12, r14
    r12 = t205;

    // 0x140acf42e: xor r12, r8
    r12 = t206;

    // 0x140acf441: sete r14b
    r14 = t207;

    // 0x140acf44f: mov r12, rax
    r12 = v7271;

    // 0x140acf456: xor r12, r15
    r12 = t208;

    // 0x140acf459: imul r12, r15
    r12 = t209;

    // 0x140acf45d: mov rcx, r12
    rcx = v7375;

    // 0x140acf460: shr rcx, 0x3c
    rcx = t210;

    // 0x140acf464: mov r13, r12
    r13 = v7375;

    // 0x140acf467: shr r13, 0x20
    r13 = t211;

    // 0x140acf46b: shr r13, cl
    r13 = t212;

    // 0x140acf46e: xor r13, r12
    r13 = t213;

    // 0x140acf471: imul r13, r15
    r13 = t214;

    // 0x140acf475: xor r13, r8
    r13 = t215;

    // 0x140acf48a: sete cl
    rcx = t216;

    // 0x140acf48d: and ecx, r14d
    rcx = t217;

    // 0x140acf493: mov r12, rcx
    r12 = v7444;

    // 0x140acf4a0: xor rax, r11
    rax = t218;

    // 0x140acf4a3: imul rax, r11
    rax = t219;

    // 0x140acf4a7: mov rcx, rax
    rcx = v7462;

    // 0x140acf4aa: shr rcx, 0x3c
    rcx = t220;

    // 0x140acf4ae: mov r15, rax
    r15 = v7462;

    // 0x140acf4b1: shr r15, 0x20
    r15 = t221;

    // 0x140acf4b5: shr r15, cl
    r15 = t222;

    // 0x140acf4b8: xor r15, rax
    r15 = t223;

    // 0x140acf4bb: imul r15, r11
    r15 = t224;

    // 0x140acf4bf: xor r15, r8
    r15 = t225;

    // 0x140acf4c6: mov rcx, r15
    rcx = v7502;

    // 0x140acf4c9: sub rcx, rbx
    rcx = t226;

    // 0x140acf4cc: sub rcx, rdx
    rcx = v7522;

    // 0x140acf4cf: sub rcx, rdi
    rcx = v7530;

    // 0x140acf4d2: sub rcx, rsi
    rcx = v7538;

    // 0x140acf4d5: sub rcx, r10
    rcx = v7546;

    // 0x140acf4e2: add rax, rcx
    rax = t227;

    // 0x140acf4e5: add r9, qword ptr [rbp - 0x100]
    r9 = t228;

    // 0x140acf4ec: add r9, r10
    r9 = v7572;

    // 0x140acf4f9: add rcx, r9
    rcx = t229;

    // 0x140acf500: add rcx, rax
    rcx = v7590;

    // 0x140acf511: mov r15, qword ptr [rbp - 0x30]
    r15 = v2822;

    // 0x140acf518: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2852;

    // 0x140acf51f: sub rcx, rax
    rcx = t230;

    // 0x140acf52c: add rdx, rcx
    rdx = t231;

    // 0x140acf539: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3008;

    // 0x140acf540: imul rdi, rcx
    rdi = t232;

    // 0x140acf544: lea rsi, [rdx + rcx]
    rsi = t233;

    // 0x140acf548: add rdi, rdx
    rdi = t234;

    // 0x140acf54b: add rdx, qword ptr [rbp - 8]
    rdx = t235;

    // 0x140acf54f: mov r8, qword ptr [rbp - 0x38]
    r8 = v7005;

    // 0x140acf553: mov r14, qword ptr [rbp - 0x48]
    r14 = v6874;

    // 0x140acf557: or r8, r14
    r8 = v7680;

    // 0x140acf55e: mov r9, qword ptr [rbp - 0x20]
    r9 = v2914;

    // 0x140acf562: mov r10, r9
    r10 = v7700;

    // 0x140acf565: or r10, qword ptr [rbp - 0x18]
    r10 = v7702;

    // 0x140acf56d: or r8, r10
    r8 = v7704;

    // 0x140acf570: mov r11, qword ptr [rbp - 0x10]
    r11 = v7226;

    // 0x140acf574: mov rcx, r11
    rcx = v7729;

    // 0x140acf577: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7176;

    // 0x140acf57b: or rcx, rbx
    rcx = v7733;

    // 0x140acf57e: or rcx, r8
    rcx = v7722;

    // 0x140acf581: imul r8, rsi
    r8 = t236;

    // 0x140acf585: sub rdi, r8
    rdi = t237;

    // 0x140acf588: sub rdx, r8
    rdx = t238;

    // 0x140acf58b: sub rsi, r8
    rsi = t239;

    // 0x140acf58e: add rax, qword ptr [rbp - 0xf0]
    rax = t240;

    // 0x140acf595: add rax, r8
    rax = t241;

    // 0x140acf59c: sub rdx, rdi
    rdx = v7761;

    // 0x140acf59f: sub rsi, rdi
    rsi = v7769;

    // 0x140acf5a2: add rax, rdi
    rax = v7785;

    // 0x140acf5a9: sub rsi, rdx
    rsi = v7805;

    // 0x140acf5ac: add rax, rdx
    rax = v7813;

    // 0x140acf5b9: add rdx, rax
    rdx = t242;

    // 0x140acf5c0: add rdx, rsi
    rdx = v7843;

    // 0x140acf5d7: mov rax, r9
    rax = v7700;

    // 0x140acf5da: mov r8, qword ptr [rbp - 0x140]
    r8 = v3034;

    // 0x140acf5e1: imul rax, r8
    rax = t243;

    // 0x140acf5ef: imul rdx, rax
    rdx = t244;

    // 0x140acf5fd: imul rdi, rax
    rdi = t245;

    // 0x140acf601: add rdx, r8
    rdx = t246;

    // 0x140acf612: mov rax, r15
    rax = v7913;

    // 0x140acf618: add rax, rdi
    rax = t247;

    // 0x140acf61b: mov rsi, r14
    rsi = v7680;

    // 0x140acf622: add rdx, rax
    rdx = v7903;

    // 0x140acf625: sub rdi, rax
    rdi = v7899;

    // 0x140acf62c: mov r14, r12
    r14 = v7451;

    // 0x140acf62f: or r14, r11
    r14 = v7729;

    // 0x140acf632: mov r10, qword ptr [rbp - 0x38]
    r10 = v7005;

    // 0x140acf636: mov r9, r10
    r9 = v7975;

    // 0x140acf639: or r9, rbx
    r9 = v7733;

    // 0x140acf63c: or r9, r14
    r9 = v7968;

    // 0x140acf64a: add rdi, rdx
    rdi = v7939;

    // 0x140acf651: mov rax, qword ptr [rbp - 0xc8]
    rax = v3021;

    // 0x140acf658: mov r9, qword ptr [rbp - 0x138]
    r9 = v3164;

    // 0x140acf65f: sub rax, r9
    rax = v8027;

    // 0x140acf662: or rcx, r12
    rcx = v7742;

    // 0x140acf665: imul rax, rcx
    rax = t248;

    // 0x140acf669: add rax, r9
    rax = v8046;

    // 0x140acf673: mov rax, qword ptr [rbp - 0x148]
    rax = v3047;

    // 0x140acf67a: sub r9, rax
    r9 = t249;

    // 0x140acf67d: imul r9, qword ptr [rbp - 0x50]
    r9 = t250;

    // 0x140acf682: add r9, rax
    r9 = t251;

    // 0x140acf685: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2818;

    // 0x140acf68c: mov rax, rdi
    rax = v8091;

    // 0x140acf68f: sub rax, r9
    rax = t252;

    // 0x140acf692: mov rdx, rsi
    rdx = v7933;

    // 0x140acf6a3: imul r11, rdi
    r11 = t253;

    // 0x140acf6a7: sub r11, r9
    r11 = t254;

    // 0x140acf6aa: sub r11, rdx
    r11 = v8115;

    // 0x140acf6bb: imul rsi, rdi
    rsi = t255;

    // 0x140acf6bf: sub rsi, r9
    rsi = t256;

    // 0x140acf6c2: sub rsi, rdx
    rsi = v8141;

    // 0x140acf6c5: sub rsi, r11
    rsi = v8149;

    // 0x140acf6c8: add r11, rdx
    r11 = v8105;

    // 0x140acf6cb: sub rax, r11
    rax = v8095;

    // 0x140acf6ce: add r11, r9
    r11 = v8083;

    // 0x140acf6d5: sub rax, rsi
    rax = v8173;

    // 0x140acf6d8: add r11, rsi
    r11 = v8181;

    // 0x140acf6e3: add r11, rax
    r11 = v8201;

    // 0x140acf6e6: mov rax, qword ptr [rbp - 0xd0]
    rax = v3086;

    // 0x140acf6ed: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3953;

    // 0x140acf6f1: sub rax, rdx
    rax = v8232;

    // 0x140acf6f4: imul rax, rcx
    rax = t257;

    // 0x140acf6f8: add rax, rdx
    rax = v8244;

    // 0x140acf702: mov rax, qword ptr [rbp - 0x118]
    rax = v3966;

    // 0x140acf709: or rax, qword ptr [rbp - 0x158]
    rax = v2933;

    // 0x140acf710: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3847;

    // 0x140acf717: or rcx, rax
    rcx = v8269;

    // 0x140acf71a: mov rax, qword ptr [rbp - 0x128]
    rax = v3738;

    // 0x140acf721: or rax, rcx
    rax = v8278;

    // 0x140acf724: or rax, r14
    rax = v8287;

    // 0x140acf727: mov rcx, rax
    rcx = v8294;

    // 0x140acf734: imul rax, rcx
    rax = v8303;

    // 0x140acf75b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3662;

    // 0x140acf774: mov r14, rdi
    r14 = v8345;

    // 0x140acf787: mov rdi, r8
    rdi = v8374;

    // 0x140acf7a0: mov rsi, rdi
    rsi = v8448;

    // 0x140acf7aa: mov rcx, rsi
    rcx = v8466;

    // 0x140acf7b1: mov rax, rsi
    rax = v8466;

    // 0x140acf7cc: mov rsi, rdi
    rsi = v8448;

    // 0x140acf7d6: mov rcx, rsi
    rcx = v8517;

    // 0x140acf7dd: mov r10, rsi
    r10 = v8517;

    // 0x140acf808: mov r10, rdi
    r10 = v8448;

    // 0x140acf812: mov rcx, r10
    rcx = v8584;

    // 0x140acf819: mov r12, r10
    r12 = v8584;

    // 0x140acf84b: mov rcx, rdi
    rcx = v8649;

    // 0x140acf852: mov r12, rdi
    r12 = v8649;

    // 0x140acf880: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3112;

    // 0x140acf887: mov r12, rbx
    r12 = v8728;

    // 0x140acf88a: and r12, 0xffffffffffffff00
    r12 = t258;

    // 0x140acf891: or r9, r12
    r9 = v8732;

    // 0x140acf89e: imul r10, r9
    r10 = t259;

    // 0x140acf8a2: sub r9, rbx
    r9 = t260;

    // 0x140acf8aa: add rbx, r9
    rbx = v8728;

    // 0x140acf8ad: sub r10, rbx
    r10 = t261;

    // 0x140acf8b0: imul r10, qword ptr [rbp - 0x20]
    r10 = t262;

    // 0x140acf8b5: sub r13, rbx
    r13 = t263;

    // 0x140acf8b8: sub r13, r10
    r13 = t264;

    // 0x140acf8c5: add r13, rax
    r13 = t265;

    // 0x140acf8d2: mov rsi, r14
    rsi = v8383;

    // 0x140acf8d5: xor rsi, r8
    rsi = v8810;

    // 0x140acf8dc: mov rcx, rsi
    rcx = v8821;

    // 0x140acf8e3: mov rax, rsi
    rax = v8821;

    // 0x140acf8f9: mov rax, r14
    rax = v8383;

    // 0x140acf8fc: xor rax, rdx
    rax = v8857;

    // 0x140acf903: mov rcx, rax
    rcx = v8868;

    // 0x140acf90a: mov rdi, rax
    rdi = v8868;

    // 0x140acf929: or rax, r12
    rax = t266;

    // 0x140acf936: imul rcx, rax
    rcx = t267;

    // 0x140acf93a: sub rcx, rbx
    rcx = t268;

    // 0x140acf93d: lea rax, [rbx + r10]
    rax = t269;

    // 0x140acf941: sub rcx, r10
    rcx = t270;

    // 0x140acf944: add r10, r9
    r10 = v8780;

    // 0x140acf947: mov rdx, r13
    rdx = v8802;

    // 0x140acf94a: mov r8, qword ptr [rbp - 8]
    r8 = v7682;

    // 0x140acf952: add rax, rdx
    rax = v8957;

    // 0x140acf955: sub rcx, rdx
    rcx = v8959;

    // 0x140acf958: add r10, rdx
    r10 = v8967;

    // 0x140acf95b: sub r13, rdx
    r13 = v8802;

    // 0x140acf95e: mov r9, qword ptr [rbp - 0x58]
    r9 = v7176;

    // 0x140acf966: add rax, rcx
    rax = v8983;

    // 0x140acf969: add r10, rcx
    r10 = v8999;

    // 0x140acf96c: sub r13, rcx
    r13 = v9007;

    // 0x140acf96f: neg r10
    r10 = t271;

    // 0x140acf972: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7226;

    // 0x140acf97a: add rax, r10
    rax = v9021;

    // 0x140acf97d: sub r13, r10
    r13 = v9037;

    // 0x140acf980: mov r10, qword ptr [rbp - 0x40]
    r10 = v7451;

    // 0x140acf988: add r13, rax
    r13 = v9059;

    // 0x140acf98b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2914;

    // 0x140acf98f: mov rcx, rsi
    rcx = v9089;

    // 0x140acf992: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3125;

    // 0x140acf999: imul rcx, rdi
    rcx = t272;

    // 0x140acf9a7: imul rdx, rcx
    rdx = t273;

    // 0x140acf9b5: imul rax, rcx
    rax = t274;

    // 0x140acf9b9: add rdx, rdi
    rdx = t275;

    // 0x140acf9bc: mov rcx, r15
    rcx = v7913;

    // 0x140acf9bf: sub rcx, rdi
    rcx = t276;

    // 0x140acf9c2: add rcx, rax
    rcx = t277;

    // 0x140acf9c5: mov r14, qword ptr [rbp - 0x48]
    r14 = v6874;

    // 0x140acf9cd: add rdx, rcx
    rdx = v9111;

    // 0x140acf9d0: sub rax, rcx
    rax = v9107;

    // 0x140acf9db: add rax, rdx
    rax = v9143;

    // 0x140acf9de: mov ecx, esi
    rcx = t2;

    // 0x140acf9e0: xor cl, 1
    rcx = t278;

    // 0x140acf9e3: movzx edx, cl
    rdx = t279;

    // 0x140acf9e6: mov rcx, rdx
    rcx = v9182;

    // 0x140acf9e9: or rcx, rbx
    rcx = v9184;

    // 0x140acf9ec: or rcx, r9
    rcx = v9186;

    // 0x140acf9ef: mov rbx, r9
    rbx = v9015;

    // 0x140acf9f2: or rcx, r8
    rcx = v9193;

    // 0x140acf9f5: or rcx, r10
    rcx = v9202;

    // 0x140acfa02: imul rsi, rcx
    rsi = t280;

    // 0x140acfa10: add rdi, rsi
    rdi = t281;

    // 0x140acfa13: imul rdi, qword ptr [rbp - 0x160]
    rdi = t282;

    // 0x140acfa1b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2818;

    // 0x140acfa22: mov rcx, r8
    rcx = v9236;

    // 0x140acfa25: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4324;

    // 0x140acfa2c: sub rcx, rsi
    rcx = v9238;

    // 0x140acfa32: mov r10, qword ptr [rbp - 0x88]
    r10 = v6737;

    // 0x140acfa40: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x140acfa47: mov r10, qword ptr [rbp - 0x28]
    r10 = v7602;

    // 0x140acfa4f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7855;

    // 0x140acfa5b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8050;

    // 0x140acfa67: mov r10, qword ptr [rbp - 0x30]
    r10 = v8008;

    // 0x140acfa75: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8248;

    // 0x140acfa84: mov r10, qword ptr [rbp - 0x60]
    r10 = v8319;

    // 0x140acfaac: and r9d, edx
    r9 = t283;

    // 0x140acfaaf: or r9d, r14d
    r9 = t283;

    // 0x140acfab2: imul r9, rcx
    r9 = t284;

    // 0x140acfab6: mov rdx, rsi
    rdx = v9240;

    // 0x140acfab9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7271;

    // 0x140acfabd: sub rsi, rdx
    rsi = v9413;

    // 0x140acfac0: sub rsi, r9
    rsi = t285;

    // 0x140acfac3: sub rcx, r9
    rcx = t286;

    // 0x140acfac6: lea rax, [r9 + rdx]
    rax = v9407;

    // 0x140acfaca: mov r10, qword ptr [rbp - 0x38]
    r10 = v7005;

    // 0x140acfad2: add rax, rsi
    rax = v9439;

    // 0x140acfad5: sub rcx, rsi
    rcx = v9431;

    // 0x140acfad8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7968;

    // 0x140acfadc: or rsi, rbx
    rsi = v9200;

    // 0x140acfae3: mov rdi, rsi
    rdi = v9465;

    // 0x140acfae6: add rcx, rax
    rcx = v9447;

    // 0x140acfaf1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2820;

    // 0x140acfaf8: mov rcx, rdx
    rcx = v9411;

    // 0x140acfafb: sub rcx, rsi
    rcx = t287;

    // 0x140acfb02: mov rax, r15
    rax = v7913;

    // 0x140acfb05: sub rax, rsi
    rax = t288;

    // 0x140acfb08: sub rax, rcx
    rax = v9515;

    // 0x140acfb0f: add rax, rcx
    rax = v9509;

    // 0x140acfb12: lea rcx, [rax + rsi]
    rcx = v9497;

    // 0x140acfb1d: add rax, rcx
    rax = v9543;

    // 0x140acfb28: mov rax, qword ptr [rbp - 0xb8]
    rax = v3662;

    // 0x140acfb2f: sub rsi, rax
    rsi = v9497;

    // 0x140acfb32: imul rsi, qword ptr [rbp - 0x50]
    rsi = t289;

    // 0x140acfb37: sub r15, rax
    r15 = v7913;

    // 0x140acfb3a: lea rdx, [rsi + rax]
    rdx = v9586;

    // 0x140acfb3e: sub r15, rsi
    r15 = t290;

    // 0x140acfb4f: mov rax, qword ptr [rbp - 0x170]
    rax = v3151;

    // 0x140acfb56: imul rcx, rax
    rcx = t291;

    // 0x140acfb5a: sub rax, rdx
    rax = t292;

    // 0x140acfb5d: sub rcx, rdx
    rcx = t293;

    // 0x140acfb60: sub r8, rdx
    r8 = t294;

    // 0x140acfb63: add rdx, r15
    rdx = v9598;

    // 0x140acfb66: sub rax, r15
    rax = v9620;

    // 0x140acfb69: sub rcx, r15
    rcx = v9628;

    // 0x140acfb6c: sub r8, r15
    r8 = v9636;

    // 0x140acfb6f: mov rsi, rax
    rsi = v9652;

    // 0x140acfb76: sub rcx, rsi
    rcx = v9660;

    // 0x140acfb7d: sub r8, rsi
    r8 = v9668;

    // 0x140acfb80: add rsi, rcx
    rsi = v9690;

    // 0x140acfb83: sub r8, rcx
    r8 = v9694;

    // 0x140acfb86: add rdx, rsi
    rdx = v9644;

    // 0x140acfb89: sub rax, rsi
    rax = v9652;

    // 0x140acfb8c: mov r11, qword ptr [rbp - 0x10]
    r11 = v7226;

    // 0x140acfb94: add rdx, r8
    rdx = v9718;

    // 0x140acfb97: sub rax, r8
    rax = v9726;

    // 0x140acfb9a: mov r8, qword ptr [rbp - 0x40]
    r8 = v7451;

    // 0x140acfba2: add rax, rdx
    rax = v9740;

    // 0x140acfbd3: add rcx, rdx
    rcx = v9793;

    // 0x140acfbf2: sub rdx, rcx
    rdx = v9789;

    // 0x140acfbf5: add rsi, rdx
    rsi = v9817;

    // 0x140acfbf8: add rdx, qword ptr [rbp - 0x80]
    rdx = v7502;

    // 0x140acfc00: sub rdx, rsi
    rdx = v9841;

    // 0x140acfc0d: add rdi, rdx
    rdi = t295;

    // 0x140acfc10: add rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x140acfc17: add rax, rcx
    rax = v9871;

    // 0x140acfc1a: add rax, rsi
    rax = v9879;

    // 0x140acfc2e: mov r10, r8
    r10 = v9756;

    // 0x140acfc31: add rcx, rdi
    rcx = v9897;

    // 0x140acfc46: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6759;

    // 0x140acfc66: add rcx, rdx
    rcx = v9944;

    // 0x140acfc69: imul rcx, qword ptr [rbp - 0x20]
    rcx = t296;

    // 0x140acfc6e: sub rdx, rcx
    rdx = t297;

    // 0x140acfc7b: add rsi, rdx
    rsi = t298;

    // 0x140acfc83: sub rdx, rsi
    rdx = v9958;

    // 0x140acfc90: add rdi, rdx
    rdi = t299;

    // 0x140acfc97: sub rdx, rdi
    rdx = v9980;

    // 0x140acfca4: add r8, rdx
    r8 = t300;

    // 0x140acfcab: sub rdx, r8
    rdx = v10002;

    // 0x140acfcb8: add r9, rdx
    r9 = t301;

    // 0x140acfcbf: add rax, qword ptr [rbp - 0xf8]
    rax = v3073;

    // 0x140acfcc6: add rax, rcx
    rax = t302;

    // 0x140acfcc9: add rax, rsi
    rax = v10054;

    // 0x140acfccc: add rax, rdi
    rax = v10062;

    // 0x140acfccf: add rax, r8
    rax = v10070;

    // 0x140acfcd2: add rax, r9
    rax = v10078;

    // 0x140acfcdf: add rcx, rax
    rcx = t303;

    // 0x140acfce2: add rcx, qword ptr [rbp - 0x28]
    rcx = t304;

    // 0x140acfced: pop rbp
    rbp = v2057;

    // 0x1404546b4: mov rsp, r12
    rsp = v9266;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9281;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9294;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9307;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8224;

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
    r9 = v9331;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9344;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9081;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9163;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9232;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9478;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9557;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9762;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404546c4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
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

    // 0x1403fd2bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f7ef3f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f7ef50: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ace63c: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ace64b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x19;
    *(uint8_t*)0x7fff001fed36 = 0x56;
    *(uint8_t*)0x7fff001fed35 = 0x23;
    *(uint8_t*)0x7fff001fed34 = 0xec;
    *(uint8_t*)0x7fff001fed33 = 0x98;
    *(uint8_t*)0x7fff001fed32 = 0x9;
    *(uint8_t*)0x7fff001fed31 = 0x10;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x140ace65a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x140ace676: mov eax, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x140ace67b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t390;
    *(uint8_t*)0x7fff001fed76 = t391;
    *(uint8_t*)0x7fff001fed75 = t392;
    *(uint8_t*)0x7fff001fed74 = t393;
    *(uint8_t*)0x7fff001fed73 = t394;
    *(uint8_t*)0x7fff001fed72 = t395;
    *(uint8_t*)0x7fff001fed71 = t396;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x140ace682: shr eax, 0x1f
    *(bytes<0>*)<sym> = t397;

    // 0x140ace691: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t398;
    *(uint8_t*)0x7fff001fed8e = t399;
    *(uint8_t*)0x7fff001fed8d = t400;
    *(uint8_t*)0x7fff001fed8c = t401;
    *(uint8_t*)0x7fff001fed8b = t402;
    *(uint8_t*)0x7fff001fed8a = t403;
    *(uint8_t*)0x7fff001fed89 = t404;
    *(uint64_t*)0x7fff001fed88 = v2852;

    // 0x140ace6ce: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc8801d5a82e6283;

    // 0x140ace6d5: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2933;

    // 0x140ace6e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc8801d5a82e6284;

    // 0x140ace700: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t405;
    *(uint8_t*)0x7fff001fed46 = t406;
    *(uint8_t*)0x7fff001fed45 = t407;
    *(uint8_t*)0x7fff001fed44 = t408;
    *(uint8_t*)0x7fff001fed43 = t409;
    *(uint8_t*)0x7fff001fed42 = t410;
    *(uint8_t*)0x7fff001fed41 = t411;
    *(uint64_t*)0x7fff001fed40 = v2820;

    // 0x140ace710: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t412;
    *(uint8_t*)0x7fff001fed86 = t413;
    *(uint8_t*)0x7fff001fed85 = t414;
    *(uint8_t*)0x7fff001fed84 = t415;
    *(uint8_t*)0x7fff001fed83 = t416;
    *(uint8_t*)0x7fff001fed82 = t417;
    *(uint8_t*)0x7fff001fed81 = t418;
    *(uint64_t*)0x7fff001fed80 = v3008;

    // 0x140ace71c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t419;
    *(uint8_t*)0x7fff001fed6e = t420;
    *(uint8_t*)0x7fff001fed6d = t421;
    *(uint8_t*)0x7fff001fed6c = t422;
    *(uint8_t*)0x7fff001fed6b = t423;
    *(uint8_t*)0x7fff001fed6a = t424;
    *(uint8_t*)0x7fff001fed69 = t425;
    *(uint64_t*)0x7fff001fed68 = v3021;

    // 0x140ace728: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3034;

    // 0x140ace734: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t426;
    *(uint8_t*)0x7fff001fecee = t427;
    *(uint8_t*)0x7fff001feced = t428;
    *(uint8_t*)0x7fff001fecec = t429;
    *(uint8_t*)0x7fff001feceb = t430;
    *(uint8_t*)0x7fff001fecea = t431;
    *(uint8_t*)0x7fff001fece9 = t432;
    *(uint64_t*)0x7fff001fece8 = v3047;

    // 0x140ace743: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t433;
    *(uint8_t*)0x7fff001fee2e = t434;
    *(uint8_t*)0x7fff001fee2d = t435;
    *(uint8_t*)0x7fff001fee2c = t436;
    *(uint8_t*)0x7fff001fee2b = t437;
    *(uint8_t*)0x7fff001fee2a = t438;
    *(uint8_t*)0x7fff001fee29 = t439;
    *(uint64_t*)0x7fff001fee28 = v3060;

    // 0x140ace74f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3073;

    // 0x140ace75e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t440;
    *(uint8_t*)0x7fff001fed66 = t441;
    *(uint8_t*)0x7fff001fed65 = t442;
    *(uint8_t*)0x7fff001fed64 = t443;
    *(uint8_t*)0x7fff001fed63 = t444;
    *(uint8_t*)0x7fff001fed62 = t445;
    *(uint8_t*)0x7fff001fed61 = t446;
    *(uint64_t*)0x7fff001fed60 = v3086;

    // 0x140ace76d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3099;

    // 0x140ace77c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t447;
    *(uint8_t*)0x7fff001fed4e = t448;
    *(uint8_t*)0x7fff001fed4d = t449;
    *(uint8_t*)0x7fff001fed4c = t450;
    *(uint8_t*)0x7fff001fed4b = t451;
    *(uint8_t*)0x7fff001fed4a = t452;
    *(uint8_t*)0x7fff001fed49 = t453;
    *(uint64_t*)0x7fff001fed48 = v3112;

    // 0x140ace78b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t454;
    *(uint8_t*)0x7fff001fecce = t455;
    *(uint8_t*)0x7fff001feccd = t456;
    *(uint8_t*)0x7fff001feccc = t457;
    *(uint8_t*)0x7fff001feccb = t458;
    *(uint8_t*)0x7fff001fecca = t459;
    *(uint8_t*)0x7fff001fecc9 = t460;
    *(uint64_t*)0x7fff001fecc8 = v3125;

    // 0x140ace79a: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t461;
    *(uint8_t*)0x7fff001fecd6 = t462;
    *(uint8_t*)0x7fff001fecd5 = t463;
    *(uint8_t*)0x7fff001fecd4 = t464;
    *(uint8_t*)0x7fff001fecd3 = t465;
    *(uint8_t*)0x7fff001fecd2 = t466;
    *(uint8_t*)0x7fff001fecd1 = t467;
    *(uint64_t*)0x7fff001fecd0 = v3138;

    // 0x140ace7a9: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t468;
    *(uint8_t*)0x7fff001fecc6 = t469;
    *(uint8_t*)0x7fff001fecc5 = t470;
    *(uint8_t*)0x7fff001fecc4 = t471;
    *(uint8_t*)0x7fff001fecc3 = t472;
    *(uint8_t*)0x7fff001fecc2 = t473;
    *(uint8_t*)0x7fff001fecc1 = t474;
    *(uint64_t*)0x7fff001fecc0 = v3151;

    // 0x140ace7d0: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3164;

    // 0x140ace7dd: cmp ecx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ace7f6: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ace85e: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t475;

    // 0x140ace862: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t476;
    *(uint8_t*)0x7fff001fede6 = t477;
    *(uint8_t*)0x7fff001fede5 = t478;
    *(uint8_t*)0x7fff001fede4 = t479;
    *(uint8_t*)0x7fff001fede3 = t480;
    *(uint8_t*)0x7fff001fede2 = t481;
    *(uint8_t*)0x7fff001fede1 = t482;
    *(uint64_t*)0x7fff001fede0 = v3394;

    // 0x140ace86d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t483;
    *(uint8_t*)0x7fff001fee16 = t484;
    *(uint8_t*)0x7fff001fee15 = t485;
    *(uint8_t*)0x7fff001fee14 = t486;
    *(uint8_t*)0x7fff001fee13 = t487;
    *(uint8_t*)0x7fff001fee12 = t488;
    *(uint8_t*)0x7fff001fee11 = t489;
    *(uint64_t*)0x7fff001fee10 = v2914;

    // 0x140ace97d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3738;

    // 0x140ace991: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3662;

    // 0x140ace9ba: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v3700;

    // 0x140ace9d4: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3847;

    // 0x140acea20: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140acea31: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3953;

    // 0x140acea39: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3966;

    // 0x140acea4d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3983;

    // 0x140acea8b: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001fedcf = t490;
    *(uint8_t*)0x7fff001fedce = t491;
    *(uint8_t*)0x7fff001fedcd = t492;
    *(uint8_t*)0x7fff001fedcc = t493;
    *(uint8_t*)0x7fff001fedcb = t494;
    *(uint8_t*)0x7fff001fedca = t495;
    *(uint8_t*)0x7fff001fedc9 = t496;
    *(uint64_t*)0x7fff001fedc8 = v4062;

    // 0x140aceac9: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x140aceaff: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t497;
    *(uint8_t*)0x7fff001fedbe = t498;
    *(uint8_t*)0x7fff001fedbd = t499;
    *(uint8_t*)0x7fff001fedbc = t500;
    *(uint8_t*)0x7fff001fedbb = t501;
    *(uint8_t*)0x7fff001fedba = t502;
    *(uint8_t*)0x7fff001fedb9 = t503;
    *(uint64_t*)0x7fff001fedb8 = v4048;

    // 0x140acebb7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4400;

    // 0x140acebcb: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4324;

    // 0x140acebf4: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4373;

    // 0x140acec0e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4509;

    // 0x140acec59: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140acec60: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4613;

    // 0x140acec6e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4630;

    // 0x140acec72: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v4025;

    // 0x140acecaa: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4251;

    // 0x140acecd5: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2963;

    // 0x140acecdd: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4783;

    // 0x140acece8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4798;

    // 0x140acecf6: mov ecx, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x140acecf9: and ecx, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x140acecfe: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = t506;
    *(uint8_t*)0x7fff001fed5a = t507;
    *(uint8_t*)0x7fff001fed59 = t508;
    *(uint8_t*)0x7fff001fed58 = t509;
    *(uint32_t*)0x7fff001fed58 = v4820;

    // 0x140aced04: mov ecx, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x140aced07: and ecx, 0x14d50d
    *(bytes<0>*)<sym> = t510;

    // 0x140aced0d: add ecx, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x140aced0f: lea edx, [r11 + 0x54d50d]
    *(bytes<0>*)<sym> = t512;

    // 0x140aced16: and edx, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x140aced19: neg ecx
    *(bytes<0>*)<sym> = t514;

    // 0x140aced1b: lea r13d, [r11 + rcx]
    *(bytes<0>*)<sym> = t515;

    // 0x140aced1f: add r13d, 0x54d50d
    *(bytes<0>*)<sym> = t516;

    // 0x140aced26: and r13d, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x140aced29: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x140aced37: mov r9d, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x140aced3a: and r9d, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x140aced3d: mov dword ptr [rbp - 0xd4], r9d
    *(uint8_t*)0x7fff001fed5f = t520;
    *(uint8_t*)0x7fff001fed5e = t521;
    *(uint8_t*)0x7fff001fed5d = t522;
    *(uint8_t*)0x7fff001fed5c = t523;
    *(uint32_t*)0x7fff001fed5c = v4920;

    // 0x140aced4b: mov ebx, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x140aced4e: and ebx, 0x517067
    *(bytes<0>*)<sym> = t525;

    // 0x140aced56: cmp r13d, edx
    *(bytes<0>*)<sym> = t526;

    // 0x140aced5c: cmp edx, edi
    *(bytes<0>*)<sym> = t527;

    // 0x140aced5e: mov edx, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x140aced61: adc edx, 0x68b833
    *(bytes<0>*)<sym> = t528;

    // 0x140aced69: sub esi, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x140aced6b: sub esi, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x140aced76: and edi, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x140aced87: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t532;
    *(uint8_t*)0x7fff001fedf6 = t533;
    *(uint8_t*)0x7fff001fedf5 = t534;
    *(uint8_t*)0x7fff001fedf4 = t535;
    *(uint8_t*)0x7fff001fedf3 = t536;
    *(uint8_t*)0x7fff001fedf2 = t537;
    *(uint8_t*)0x7fff001fedf1 = t538;
    *(uint64_t*)0x7fff001fedf0 = v5047;

    // 0x140aced8b: mov esi, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x140aced8e: and esi, 0x28be7
    *(bytes<0>*)<sym> = t540;

    // 0x140aced94: and edx, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x140aced9a: cmp edi, edx
    *(bytes<0>*)<sym> = t542;

    // 0x140aceda0: add ebx, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x140aceda2: neg ebx
    *(bytes<0>*)<sym> = t544;

    // 0x140aceda6: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t545;

    // 0x140acedb0: and edi, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x140acedb2: or edi, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x140acedb5: add edi, esi
    *(bytes<0>*)<sym> = t548;

    // 0x140acedb7: cmp edx, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x140acedba: mov ecx, r14d
    *(bytes<0>*)<sym> = t550;

    // 0x140acedbd: adc ecx, 0
    *(bytes<0>*)<sym> = t551;

    // 0x140acedc0: sub ecx, edi
    *(bytes<0>*)<sym> = t552;

    // 0x140acedc2: add ecx, 0x145f3
    *(bytes<0>*)<sym> = t553;

    // 0x140acee1b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5280;

    // 0x140acee22: mov eax, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x140acee25: and eax, 0x1996c8
    *(bytes<0>*)<sym> = t554;

    // 0x140acee2a: add eax, eax
    *(bytes<0>*)<sym> = t555;

    // 0x140acee31: lea edi, [r11 + rcx]
    *(bytes<0>*)<sym> = t556;

    // 0x140acee35: and edi, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x140acee38: neg eax
    *(bytes<0>*)<sym> = t558;

    // 0x140acee3a: add r11d, eax
    *(bytes<0>*)<sym> = t559;

    // 0x140acee3d: add r11d, 0x5996c8
    *(bytes<0>*)<sym> = t560;

    // 0x140acee44: and r11d, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x140acee47: mov ebx, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x140acee4a: and ebx, 0x5b672d
    *(bytes<0>*)<sym> = t562;

    // 0x140acee53: cmp edi, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x140acee5c: cmp r11d, edi
    *(bytes<0>*)<sym> = t564;

    // 0x140acee63: lea r10d, [r8 + r12]
    *(bytes<0>*)<sym> = t565;

    // 0x140acee6c: lea edi, [r10 + rax]
    *(bytes<0>*)<sym> = t566;

    // 0x140acee72: sub edi, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x140acee74: sub edi, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x140acee85: and edx, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x140acee87: and esi, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x140acee8d: mov edi, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x140acee8f: and edi, 0x3e788
    *(bytes<0>*)<sym> = t572;

    // 0x140acee97: cmp edx, eax
    *(bytes<0>*)<sym> = t573;

    // 0x140acee9e: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t574;

    // 0x140aceea8: and eax, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x140aceeab: or eax, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x140aceeaf: cmp esi, edx
    *(bytes<0>*)<sym> = t577;

    // 0x140aceec3: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7fff001fedcf = t578;
    *(uint8_t*)0x7fff001fedce = t579;
    *(uint8_t*)0x7fff001fedcd = t580;
    *(uint8_t*)0x7fff001fedcc = t581;
    *(uint8_t*)0x7fff001fedcb = t582;
    *(uint8_t*)0x7fff001fedca = t583;
    *(uint8_t*)0x7fff001fedc9 = t584;
    *(uint64_t*)0x7fff001fedc8 = v5547;

    // 0x140aceeca: add ebx, r9d
    *(bytes<0>*)<sym> = t585;

    // 0x140aceecd: neg ebx
    *(bytes<0>*)<sym> = t586;

    // 0x140aceed1: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t587;

    // 0x140aceeda: and edx, r9d
    *(bytes<0>*)<sym> = t588;

    // 0x140aceedd: or edx, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x140aceedf: or edx, edi
    *(bytes<0>*)<sym> = t590;

    // 0x140aceee1: add eax, r14d
    *(bytes<0>*)<sym> = t591;

    // 0x140aceee4: sub eax, edx
    *(bytes<0>*)<sym> = t592;

    // 0x140aceee6: add eax, 0x1f3c4
    *(bytes<0>*)<sym> = t593;

    // 0x140acefb1: mov eax, edx
    *(bytes<0>*)<sym> = t594;

    // 0x140acefb3: and eax, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x140acefb5: add eax, eax
    *(bytes<0>*)<sym> = t596;

    // 0x140acefb7: add ecx, edx
    *(bytes<0>*)<sym> = t597;

    // 0x140acefb9: neg eax
    *(bytes<0>*)<sym> = t598;

    // 0x140acefbb: lea ebx, [rdx + rax]
    *(bytes<0>*)<sym> = t599;

    // 0x140acefbe: add ebx, 0x2d92c2
    *(bytes<0>*)<sym> = t600;

    // 0x140acefc9: and ecx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x140acefcb: and ebx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x140acefd3: and r15d, 0x634ae6
    *(bytes<0>*)<sym> = t603;

    // 0x140acefdc: cmp ebx, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x140acefe9: mov qword ptr [rdx + r8], r13
    *(uint8_t*)0x7fff001fedcf = t605;
    *(uint8_t*)0x7fff001fedce = t606;
    *(uint8_t*)0x7fff001fedcd = t607;
    *(uint8_t*)0x7fff001fedcc = t608;
    *(uint8_t*)0x7fff001fedcb = t609;
    *(uint8_t*)0x7fff001fedca = t610;
    *(uint8_t*)0x7fff001fedc9 = t611;
    *(uint64_t*)0x7fff001fedc8 = v5214;

    // 0x140acefed: cmp ecx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t612;

    // 0x140aceff3: adc r12d, 0x31a573
    *(bytes<0>*)<sym> = t613;

    // 0x140aceffd: sub ecx, r15d
    *(bytes<0>*)<sym> = t614;

    // 0x140acf000: sub ecx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x140acf00b: and edx, r9d
    *(bytes<0>*)<sym> = t616;

    // 0x140acf00e: and r12d, r9d
    *(bytes<0>*)<sym> = t617;

    // 0x140acf015: and r13d, 0x31348
    *(bytes<0>*)<sym> = t618;

    // 0x140acf01c: or r15d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x140acf01f: neg r15d
    *(bytes<0>*)<sym> = t620;

    // 0x140acf024: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t621;

    // 0x140acf02e: and ecx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x140acf032: cmp edx, r12d
    *(bytes<0>*)<sym> = t623;

    // 0x140acf038: or eax, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x140acf03a: or eax, r13d
    *(bytes<0>*)<sym> = t625;

    // 0x140acf03d: cmp r12d, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t626;

    // 0x140acf044: adc r14d, 0
    *(bytes<0>*)<sym> = t627;

    // 0x140acf04f: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001fedcf = t628;
    *(uint8_t*)0x7fff001fedce = t629;
    *(uint8_t*)0x7fff001fedcd = t630;
    *(uint8_t*)0x7fff001fedcc = t631;
    *(uint8_t*)0x7fff001fedcb = t632;
    *(uint8_t*)0x7fff001fedca = t633;
    *(uint8_t*)0x7fff001fedc9 = t634;
    *(uint64_t*)0x7fff001fedc8 = v5667;

    // 0x140acf053: sub r14d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x140acf063: add r14d, 0x189a4
    *(bytes<0>*)<sym> = t636;

    // 0x140acf071: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t637;
    *(uint8_t*)0x7fff001fee2e = t638;
    *(uint8_t*)0x7fff001fee2d = t639;
    *(uint8_t*)0x7fff001fee2c = t640;
    *(uint8_t*)0x7fff001fee2b = t641;
    *(uint8_t*)0x7fff001fee2a = t642;
    *(uint8_t*)0x7fff001fee29 = t643;
    *(uint64_t*)0x7fff001fee28 = v6195;

    // 0x140acf0c5: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6280;

    // 0x140acf212: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xfc;
    *(uint8_t*)0x7fff001feda6 = 0x7f;
    *(uint8_t*)0x7fff001feda5 = 0x3c;
    *(uint8_t*)0x7fff001feda4 = 0xf7;
    *(uint8_t*)0x7fff001feda3 = 0xfd;
    *(uint8_t*)0x7fff001feda2 = 0xef;
    *(uint8_t*)0x7fff001feda1 = 0xd3;
    *(uint64_t*)0x7fff001feda0 = v6657;

    // 0x140acf259: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xf5;
    *(uint8_t*)0x7fff001fedae = 0x1d;
    *(uint8_t*)0x7fff001fedad = 0x3c;
    *(uint8_t*)0x7fff001fedac = 0x34;
    *(uint8_t*)0x7fff001fedab = 0x28;
    *(uint8_t*)0x7fff001fedaa = 0xab;
    *(uint8_t*)0x7fff001feda9 = 0x7a;
    *(uint64_t*)0x7fff001feda8 = v6737;

    // 0x140acf26a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6759;

    // 0x140acf2ba: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x40;
    *(uint8_t*)0x7fff001fed96 = 0x70;
    *(uint8_t*)0x7fff001fed95 = 0xa4;
    *(uint8_t*)0x7fff001fed94 = 0x15;
    *(uint8_t*)0x7fff001fed93 = 0x89;
    *(uint8_t*)0x7fff001fed92 = 0x4c;
    *(uint8_t*)0x7fff001fed91 = 0xb1;
    *(uint64_t*)0x7fff001fed90 = v6854;

    // 0x140acf2c7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6874;

    // 0x140acf329: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x20;
    *(uint8_t*)0x7fff001fed9e = 0x3b;
    *(uint8_t*)0x7fff001fed9d = 0xc3;
    *(uint8_t*)0x7fff001fed9c = 0x4d;
    *(uint8_t*)0x7fff001fed9b = 0xe9;
    *(uint8_t*)0x7fff001fed9a = 0xcc;
    *(uint8_t*)0x7fff001fed99 = 0x61;
    *(uint64_t*)0x7fff001fed98 = v6985;

    // 0x140acf337: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7005;

    // 0x140acf3bd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7176;

    // 0x140acf3e0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7226;

    // 0x140acf3f8: cmp r14, rcx
    *(bytes<0>*)<sym> = t644;

    // 0x140acf43e: cmp r12, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x140acf452: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t646;
    *(uint8_t*)0x7fff001fedbe = t647;
    *(uint8_t*)0x7fff001fedbd = t648;
    *(uint8_t*)0x7fff001fedbc = t649;
    *(uint8_t*)0x7fff001fedbb = t650;
    *(uint8_t*)0x7fff001fedba = t651;
    *(uint8_t*)0x7fff001fedb9 = t652;
    *(uint64_t*)0x7fff001fedb8 = v7271;

    // 0x140acf482: cmp r13, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x140acf48d: and ecx, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x140acf4c2: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t655;
    *(uint8_t*)0x7fff001fedb6 = t656;
    *(uint8_t*)0x7fff001fedb5 = t657;
    *(uint8_t*)0x7fff001fedb4 = t658;
    *(uint8_t*)0x7fff001fedb3 = t659;
    *(uint8_t*)0x7fff001fedb2 = t660;
    *(uint8_t*)0x7fff001fedb1 = t661;
    *(uint64_t*)0x7fff001fedb0 = v7502;

    // 0x140acf503: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t662;
    *(uint8_t*)0x7fff001fee0e = t663;
    *(uint8_t*)0x7fff001fee0d = t664;
    *(uint8_t*)0x7fff001fee0c = t665;
    *(uint8_t*)0x7fff001fee0b = t666;
    *(uint8_t*)0x7fff001fee0a = t667;
    *(uint8_t*)0x7fff001fee09 = t668;
    *(uint64_t*)0x7fff001fee08 = v7602;

    // 0x140acf55a: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7682;

    // 0x140acf569: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t669;
    *(uint8_t*)0x7fff001fede6 = t670;
    *(uint8_t*)0x7fff001fede5 = t671;
    *(uint8_t*)0x7fff001fede4 = t672;
    *(uint8_t*)0x7fff001fede3 = t487;
    *(uint8_t*)0x7fff001fede2 = t488;
    *(uint8_t*)0x7fff001fede1 = t489;
    *(uint64_t*)0x7fff001fede0 = v7704;

    // 0x140acf5c3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t673;
    *(uint8_t*)0x7fff001fed86 = t674;
    *(uint8_t*)0x7fff001fed85 = t675;
    *(uint8_t*)0x7fff001fed84 = t676;
    *(uint8_t*)0x7fff001fed83 = t677;
    *(uint8_t*)0x7fff001fed82 = t678;
    *(uint8_t*)0x7fff001fed81 = t679;
    *(uint64_t*)0x7fff001fed80 = v7855;

    // 0x140acf628: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7451;

    // 0x140acf63f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7986;

    // 0x140acf64d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t680;
    *(uint8_t*)0x7fff001fee06 = t681;
    *(uint8_t*)0x7fff001fee05 = t682;
    *(uint8_t*)0x7fff001fee04 = t683;
    *(uint8_t*)0x7fff001fee03 = t684;
    *(uint8_t*)0x7fff001fee02 = t685;
    *(uint8_t*)0x7fff001fee01 = t686;
    *(uint64_t*)0x7fff001fee00 = v8008;

    // 0x140acf66c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t687;
    *(uint8_t*)0x7fff001fed6e = t688;
    *(uint8_t*)0x7fff001fed6d = t689;
    *(uint8_t*)0x7fff001fed6c = t690;
    *(uint8_t*)0x7fff001fed6b = t691;
    *(uint8_t*)0x7fff001fed6a = t692;
    *(uint8_t*)0x7fff001fed69 = t693;
    *(uint64_t*)0x7fff001fed68 = v8050;

    // 0x140acf6db: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7968;

    // 0x140acf6fb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t694;
    *(uint8_t*)0x7fff001fed66 = t695;
    *(uint8_t*)0x7fff001fed65 = t696;
    *(uint8_t*)0x7fff001fed64 = t697;
    *(uint8_t*)0x7fff001fed63 = t698;
    *(uint8_t*)0x7fff001fed62 = t699;
    *(uint8_t*)0x7fff001fed61 = t700;
    *(uint64_t*)0x7fff001fed60 = v8248;

    // 0x140acf74d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8319;

    // 0x140acf77b: cmp edx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140acf785: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140acf9e3: movzx edx, cl
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x140acfa4b: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t703;
    *(uint8_t*)0x7fff001fee46 = t704;
    *(uint8_t*)0x7fff001fee45 = t705;
    *(uint8_t*)0x7fff001fee44 = t706;
    *(uint8_t*)0x7fff001fee43 = t707;
    *(uint8_t*)0x7fff001fee42 = t708;
    *(uint8_t*)0x7fff001fee41 = t709;
    *(uint64_t*)0x7fff001fee40 = v9268;

    // 0x140acfa56: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t710;
    *(uint8_t*)0x7fff001fee4e = t711;
    *(uint8_t*)0x7fff001fee4d = t712;
    *(uint8_t*)0x7fff001fee4c = t713;
    *(uint8_t*)0x7fff001fee4b = t714;
    *(uint8_t*)0x7fff001fee4a = t715;
    *(uint8_t*)0x7fff001fee49 = t716;
    *(uint64_t*)0x7fff001fee48 = v9281;

    // 0x140acfa62: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t717;
    *(uint8_t*)0x7fff001fee76 = t718;
    *(uint8_t*)0x7fff001fee75 = t719;
    *(uint8_t*)0x7fff001fee74 = t720;
    *(uint8_t*)0x7fff001fee73 = t721;
    *(uint8_t*)0x7fff001fee72 = t722;
    *(uint8_t*)0x7fff001fee71 = t723;
    *(uint64_t*)0x7fff001fee70 = v9294;

    // 0x140acfa6b: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t724;
    *(uint8_t*)0x7fff001fee8e = t725;
    *(uint8_t*)0x7fff001fee8d = t726;
    *(uint8_t*)0x7fff001fee8c = t727;
    *(uint8_t*)0x7fff001fee8b = t728;
    *(uint8_t*)0x7fff001fee8a = t729;
    *(uint8_t*)0x7fff001fee89 = t730;
    *(uint64_t*)0x7fff001fee88 = v9307;

    // 0x140acfa70: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t731;
    *(uint8_t*)0x7fff001fee96 = t732;
    *(uint8_t*)0x7fff001fee95 = t733;
    *(uint8_t*)0x7fff001fee94 = t734;
    *(uint8_t*)0x7fff001fee93 = t735;
    *(uint8_t*)0x7fff001fee92 = t736;
    *(uint8_t*)0x7fff001fee91 = t737;
    *(uint64_t*)0x7fff001fee90 = v8224;

    // 0x140acfa7c: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t738;
    *(uint8_t*)0x7fff001fef2e = t739;
    *(uint8_t*)0x7fff001fef2d = t740;
    *(uint8_t*)0x7fff001fef2c = t741;
    *(uint8_t*)0x7fff001fef2b = t742;
    *(uint8_t*)0x7fff001fef2a = t743;
    *(uint8_t*)0x7fff001fef29 = t744;
    *(uint64_t*)0x7fff001fef28 = v9331;

    // 0x140acfa88: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9344;

    // 0x140acfa90: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t745;
    *(uint8_t*)0x7fff001fef3e = t746;
    *(uint8_t*)0x7fff001fef3d = t747;
    *(uint8_t*)0x7fff001fef3c = t748;
    *(uint8_t*)0x7fff001fef3b = t749;
    *(uint8_t*)0x7fff001fef3a = t750;
    *(uint8_t*)0x7fff001fef39 = t751;
    *(uint64_t*)0x7fff001fef38 = v9081;

    // 0x140acfa98: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t752;
    *(uint8_t*)0x7fff001fef46 = t753;
    *(uint8_t*)0x7fff001fef45 = t754;
    *(uint8_t*)0x7fff001fef44 = t755;
    *(uint8_t*)0x7fff001fef43 = t756;
    *(uint8_t*)0x7fff001fef42 = t757;
    *(uint8_t*)0x7fff001fef41 = t758;
    *(uint64_t*)0x7fff001fef40 = v9163;

    // 0x140acfaa0: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t759;
    *(uint8_t*)0x7fff001fef66 = t760;
    *(uint8_t*)0x7fff001fef65 = t761;
    *(uint8_t*)0x7fff001fef64 = t762;
    *(uint8_t*)0x7fff001fef63 = t763;
    *(uint8_t*)0x7fff001fef62 = t764;
    *(uint8_t*)0x7fff001fef61 = t765;
    *(uint64_t*)0x7fff001fef60 = v9232;

    // 0x140acfaac: and r9d, edx
    *(bytes<0>*)<sym> = t766;

    // 0x140acfae9: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t767;
    *(uint8_t*)0x7fff001fef96 = t768;
    *(uint8_t*)0x7fff001fef95 = t769;
    *(uint8_t*)0x7fff001fef94 = t770;
    *(uint8_t*)0x7fff001fef93 = t771;
    *(uint8_t*)0x7fff001fef92 = t772;
    *(uint8_t*)0x7fff001fef91 = t773;
    *(uint64_t*)0x7fff001fef90 = v9478;

    // 0x140acfb20: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t774;
    *(uint8_t*)0x7fff001fef9e = t775;
    *(uint8_t*)0x7fff001fef9d = t776;
    *(uint8_t*)0x7fff001fef9c = t777;
    *(uint8_t*)0x7fff001fef9b = t778;
    *(uint8_t*)0x7fff001fef9a = t779;
    *(uint8_t*)0x7fff001fef99 = t780;
    *(uint64_t*)0x7fff001fef98 = v9557;

    // 0x140acfba5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t781;
    *(uint8_t*)0x7fff001fefb6 = t782;
    *(uint8_t*)0x7fff001fefb5 = t783;
    *(uint8_t*)0x7fff001fefb4 = t784;
    *(uint8_t*)0x7fff001fefb3 = t785;
    *(uint8_t*)0x7fff001fefb2 = t786;
    *(uint8_t*)0x7fff001fefb1 = t787;
    *(uint64_t*)0x7fff001fefb0 = v9762;

    // 0x140acfc34: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xb8;
    *(uint8_t*)0x7fff001fefde = 0xd7;
    *(uint8_t*)0x7fff001fefdd = 0x93;
    *(uint8_t*)0x7fff001fefdc = 0xe2;
    *(uint8_t*)0x7fff001fefdb = 0x33;
    *(uint8_t*)0x7fff001fefda = 0x6f;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v9911;

    // 0x1404546b7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1404546bc;

    // 0x1404546c4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1404546c8;

    // 0x13ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
