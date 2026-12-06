# Devirtualized pseudocode — chain bdll_1803cbc2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cbc2b` |
| seed | `0xad0e94f0c9ba6a14` |
| insns_emulated | `3444` |
| expected_insns | `738` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd71e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 756 |
| raw mem_writes | 6234 |
| stmts after lifting | 1886 |
| constant-only writes before fold | 927 |
| constant-only writes after fold  | 927 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 434 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd720
```

## CSE common sub-expressions

```
    t1 = (v2847 - v2801)
    t2 = (v2857 - v2807)
    t3 = (v2867 + v2859)
    t4 = (v2807 + v2801)
    t5 = (v2881 + v2877)
    t6 = (v2899 ^ v2897)
    t7 = (v2901 * v2897)
    t8 = (v2912 >> 0x3c)
    t9 = (v2921 >> 0x20)
   t10 = (v2923 >> (zext<64>(extract<7:0>(v2914)) & 0x3f))
   t11 = (v2939 ^ v2937)
   t12 = (v2941 * v2937)
   t13 = (v2952 >> 0x3c)
   t14 = (v2961 >> 0x20)
   t15 = (v2963 >> (zext<64>(extract<7:0>(v2954)) & 0x3f))
   t16 = (v2930 ^ v2908)
   t17 = (v2977 * v2897)
   t18 = (v2970 ^ v2948)
   t19 = (v2988 * v2937)
   t20 = (v2995 ^ v2984)
   t21 = (v3006 ^ v2999)
   t22 = (v3017 ^ v3015)
   t23 = (v3019 * v3015)
   t24 = (v3030 >> 0x3c)
   t25 = (v3039 >> 0x20)
   t26 = (v3041 >> (zext<64>(extract<7:0>(v3032)) & 0x3f))
   t27 = (v3048 ^ v3026)
   t28 = (v3055 * v3015)
   t29 = (v3062 ^ v2984)
   t30 = (v3073 ^ v3066)
   t31 = (v3075 | v3008)
   t32 = concat(0x0, ((v3094 == 1) ? 0x1 : 0x0))
   t33 = (v3100 ^ v3098)
   t34 = (v3115 * v3098)
   t35 = (v3126 >> 0x3c)
   t36 = (v3135 >> 0x20)
   t37 = (v3137 >> (zext<64>(extract<7:0>(v3128)) & 0x3f))
   t38 = (v3144 ^ v3122)
   t39 = (v3151 * v3098)
   t40 = (v3158 ^ v2984)
   t41 = concat(0x0, ((v3177 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3198)
   t43 = (v3199 * v3217)
   t44 = (v3219 + v2234)
   t45 = zext<?>(v3320)
   t46 = (v3362 - v3355)
   t47 = (v3372 + v3364)
   t48 = (v3355 + v2801)
   t49 = (v3388 + v3384)
   t50 = (v3432 - v3406)
   t51 = (v3442 + v3434)
   t52 = (v3406 + v2801)
   t53 = (v3547 - v3509)
   t54 = (v3549 - v3543)
   t55 = (v3565 + v3557)
   t56 = (v3509 + v2801)
   t57 = (v3575 + v3543)
   t58 = (v3625 - v3618)
   t59 = (v3635 + v3627)
   t60 = (v3618 + v2801)
   t61 = (v3662 + v3647)
   t62 = (v2849 - v3691)
   t63 = (v3708 + v3700)
   t64 = (v3691 + v2801)
   t65 = (v3722 + v3718)
   t66 = (v3751 ^ v3749)
   t67 = (v3753 * v3749)
   t68 = (v3764 >> 0x3c)
   t69 = (v3773 >> 0x20)
   t70 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t71 = (v3782 ^ v3760)
   t72 = (v3796 * v3749)
   t73 = (v3838 ^ v2984)
   t74 = (v4005 + v3842)
   t75 = (v4007 * v3199)
   t76 = (v4041 - v4015)
   t77 = (v4051 + v4015)
   t78 = (v4265 - v4257)
   t79 = (v4275 + v4267)
   t80 = (v4287 ^ v4285)
   t81 = (v4289 * v4285)
   t82 = (v4300 >> 0x3c)
   t83 = (v4309 >> 0x20)
   t84 = (v4311 >> (zext<64>(extract<7:0>(v4302)) & 0x3f))
   t85 = (v4318 ^ v4296)
   t86 = (v4337 * v4285)
   t87 = (v4350 ^ v4348)
   t88 = (v4352 * v4348)
   t89 = (v4363 >> 0x3c)
   t90 = (v4372 >> 0x20)
   t91 = (v4374 >> (zext<64>(extract<7:0>(v4365)) & 0x3f))
   t92 = (v4381 ^ v4359)
   t93 = (v4388 * v4348)
   t94 = (v4344 ^ v4395)
   t95 = (v4408 ^ v4406)
   t96 = (v4410 * v4406)
   t97 = (v4421 >> 0x3c)
   t98 = (v4430 >> 0x20)
   t99 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
  t100 = (v4446 ^ v4399)
  t101 = (v4439 ^ v4417)
  t102 = (v4455 * v4406)
  t103 = (v4462 ^ v4395)
  t104 = (v4473 ^ v4466)
  t105 = (v4493 - v4329)
  t106 = (v4475 | v4448)
  t107 = concat(extract<63:8>(v4520), ((v4525 == 1) ? 0x1 : 0x0))
  t108 = concat(extract<63:8>(v4520), 0x0)
  t109 = (v4538 ^ v4536)
  t110 = (v4540 * v4536)
  t111 = (v4551 >> 0x3c)
  t112 = (v4560 >> 0x20)
  t113 = (v4562 >> (zext<64>(extract<7:0>(v4553)) & 0x3f))
  t114 = (v4569 ^ v4547)
  t115 = (v4576 * v4536)
  t116 = (v4583 ^ v4395)
  t117 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
  t118 = (v3305 ^ v4628)
  t119 = (v4630 * v4628)
  t120 = (v4641 >> 0x3c)
  t121 = (v4650 >> 0x20)
  t122 = (v4652 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
  t123 = (v4659 ^ v4637)
  t124 = (v4666 * v4628)
  t125 = (v4673 ^ v4395)
  t126 = (v4684 - v4329)
  t127 = (v4713 + v4694)
  t128 = concat(extract<63:8>(v4417), 0x0)
  t129 = (v4981 - v4973)
  t130 = (v5181 - v4329)
  t131 = (v5220 + v5212)
  t132 = (v4973 + v3179)
  t133 = (v5246 + v5238)
  t134 = (v5294 - v5292)
  t135 = (v5306 * v5296)
  t136 = (v5312 - v5292)
  t137 = (v5314 - v5308)
  t138 = (v5332 + v5308)
  t139 = (v5292 + v5336)
  t140 = (v5296 - v5336)
  t141 = (v5364 - v5336)
  t142 = (v5420 + v5412)
  t143 = (v5495 & v5491)
  t144 = (v5497 + v5497)
  t145 = (v5491 + v5493)
  t146 = (v5512 - v5504)
  t147 = (v5532 & v5530)
  t148 = (v5520 & v5530)
  t149 = (v5522 & v5530)
  t150 = (v5555 >> 0x28)
  t151 = (v5564 >> 0x27)
  t152 = zext<?>(v5573)
  t153 = concat(0x0, (((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5598)
  t155 = zext<?>(v5614)
  t156 = zext<?>(v5640)
  t157 = zext<?>(v5649)
  t158 = (v5650 << 0x28)
  t159 = (v5658 | v5548)
  t160 = (v5672 - v5665)
  t161 = (v5682 * v5304)
  t162 = (v5665 + v5684)
  t163 = (v5698 - v5688)
  t164 = (v5713 + v5705)
  t165 = (v5684 + v5723)
  t166 = (v5674 - v5727)
  t167 = (v5758 & v5754)
  t168 = zext<?>(v5767)
  t169 = zext<?>(v5770)
  t170 = (v5771 + v5771)
  t171 = (0x28668a7a + v5493)
  t172 = (v5786 & v5754)
  t173 = -(v5778)
  t174 = (v5493 + v5795)
  t175 = (v5803 + 0x28668a7a)
  t176 = (v5805 & v5754)
  t177 = (v5688 + v5723)
  t178 = (v5834 >> 0x21)
  t179 = (v5756 >> 0x20)
  t180 = zext<?>(v5850)
  t181 = concat(0x0, (((~(v5869) & ~(v5873)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5894)
  t183 = zext<?>(v5938)
  t184 = zext<?>(v5947)
  t185 = zext<?>(v5956)
  t186 = (v5957 << 0x21)
  t187 = (v5965 | v5813)
  t188 = concat(extract<63:8>(v5858), 0x1)
  t189 = concat(extract<63:8>(v5858), 0x9b)
  t190 = (v6010 - v5972)
  t191 = (v6020 + v5972)
  t192 = (v5972 - v5688)
  t193 = (v6032 - v5723)
  t194 = (v6124 - v6122)
  t195 = (v6134 + v6126)
  t196 = (v6158 - v6150)
  t197 = (v4677 - v6150)
  t198 = (v6188 + v6180)
  t199 = (v6150 + v3179)
  t200 = (v6218 + v6210)
  t201 = (v6249 * v3199)
  t202 = (v6261 + v6257)
  t203 = (v6257 - v6271)
  t204 = (v6283 + v6275)
  t205 = (v6305 + v6297)
  t206 = (v6329 + v6319)
  t207 = (v6353 + v6351)
  t208 = (v6271 + v3234)
  t209 = (v6407 + v6399)
  t210 = (v6409 + v5910)
  t211 = (v6615 * v6613)
  t212 = (v6621 >> 0x20)
  t213 = (v6630 >> 0x3c)
  t214 = (v6623 >> (zext<64>(extract<7:0>(v6632)) & 0x3f))
  t215 = (v6639 ^ v6617)
  t216 = (v6646 * v6613)
  t217 = (v6653 ^ v6611)
  t218 = (v6664 * v6657)
  t219 = -(v6666)
  t220 = (v6682 * v6657)
  t221 = -(v6684)
  t222 = (v6700 * v6657)
  t223 = -(v6702)
  t224 = (v6718 * v6657)
  t225 = -(v6720)
  t226 = (v6736 * v6657)
  t227 = (v6742 ^ v6611)
  t228 = (v6744 ^ v6738)
  t229 = (v6758 * v6657)
  t230 = (v6764 - v6760)
  t231 = extract<63:56>(v2059)
  t232 = extract<55:48>(v2059)
  t233 = extract<47:40>(v2059)
  t234 = extract<39:32>(v2059)
  t235 = extract<31:24>(v2059)
  t236 = extract<23:16>(v2059)
  t237 = extract<15:8>(v2059)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2247)
  t288 = extract<55:48>(v2247)
  t289 = extract<47:40>(v2247)
  t290 = extract<39:32>(v2247)
  t291 = extract<31:24>(v2247)
  t292 = extract<23:16>(v2247)
  t293 = extract<15:8>(v2247)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2799)
  t316 = extract<55:48>(v2799)
  t317 = extract<47:40>(v2799)
  t318 = extract<39:32>(v2799)
  t319 = extract<31:24>(v2799)
  t320 = extract<23:16>(v2799)
  t321 = extract<15:8>(v2799)
  t322 = (v3162 - v3169)
  t323 = (extract<31:0>(v3196) & extract<31:0>(v3096))
  t324 = extract<63:56>(v3199)
  t325 = extract<55:48>(v3199)
  t326 = extract<47:40>(v3199)
  t327 = extract<39:32>(v3199)
  t328 = extract<31:24>(v3198)
  t329 = extract<23:16>(v3198)
  t330 = extract<15:8>(v3198)
  t331 = extract<63:56>(v3234)
  t332 = extract<55:48>(v3234)
  t333 = extract<47:40>(v3234)
  t334 = extract<39:32>(v3234)
  t335 = extract<31:24>(v3234)
  t336 = extract<23:16>(v3234)
  t337 = extract<15:8>(v3234)
  t338 = extract<63:56>(v3253)
  t339 = extract<55:48>(v3253)
  t340 = extract<47:40>(v3253)
  t341 = extract<39:32>(v3253)
  t342 = extract<31:24>(v3253)
  t343 = extract<23:16>(v3253)
  t344 = extract<15:8>(v3253)
  t345 = extract<63:56>(v3266)
  t346 = extract<55:48>(v3266)
  t347 = extract<47:40>(v3266)
  t348 = extract<39:32>(v3266)
  t349 = extract<31:24>(v3266)
  t350 = extract<23:16>(v3266)
  t351 = extract<15:8>(v3266)
  t352 = extract<63:56>(v3279)
  t353 = extract<55:48>(v3279)
  t354 = extract<47:40>(v3279)
  t355 = extract<39:32>(v3279)
  t356 = extract<31:24>(v3279)
  t357 = extract<23:16>(v3279)
  t358 = extract<15:8>(v3279)
  t359 = extract<63:56>(v3292)
  t360 = extract<55:48>(v3292)
  t361 = extract<47:40>(v3292)
  t362 = extract<39:32>(v3292)
  t363 = extract<31:24>(v3292)
  t364 = extract<23:16>(v3292)
  t365 = extract<15:8>(v3292)
  t366 = extract<31:0>(v2053)
  t367 = extract<63:56>(v3486)
  t368 = extract<55:48>(v3486)
  t369 = extract<47:40>(v3486)
  t370 = extract<39:32>(v3486)
  t371 = extract<31:24>(v3486)
  t372 = extract<23:16>(v3486)
  t373 = extract<15:8>(v3486)
  t374 = extract<63:56>(v3595)
  t375 = extract<55:48>(v3595)
  t376 = extract<47:40>(v3595)
  t377 = extract<39:32>(v3595)
  t378 = extract<31:24>(v3595)
  t379 = extract<23:16>(v3595)
  t380 = extract<15:8>(v3595)
  t381 = extract<63:56>(v2801)
  t382 = extract<55:48>(v2801)
  t383 = extract<47:40>(v2801)
  t384 = extract<39:32>(v2801)
  t385 = extract<31:24>(v2801)
  t386 = extract<23:16>(v2801)
  t387 = extract<15:8>(v2801)
  t388 = extract<63:56>(v3670)
  t389 = extract<55:48>(v3670)
  t390 = extract<47:40>(v3670)
  t391 = extract<39:32>(v3670)
  t392 = extract<31:24>(v3670)
  t393 = extract<23:16>(v3670)
  t394 = extract<15:8>(v3670)
  t395 = extract<63:56>(v3730)
  t396 = extract<55:48>(v3730)
  t397 = extract<47:40>(v3730)
  t398 = extract<39:32>(v3730)
  t399 = extract<31:24>(v3730)
  t400 = extract<23:16>(v3730)
  t401 = extract<15:8>(v3730)
  t402 = extract<63:56>(v3842)
  t403 = extract<55:48>(v3842)
  t404 = extract<47:40>(v3842)
  t405 = extract<39:32>(v3842)
  t406 = extract<31:24>(v3842)
  t407 = extract<23:16>(v3842)
  t408 = extract<15:8>(v3842)
  t409 = (v4587 - v4594)
  t410 = extract<7:0>(v2053)
  t411 = extract<63:56>(v5273)
  t412 = extract<55:48>(v5273)
  t413 = extract<47:40>(v5273)
  t414 = extract<39:32>(v5273)
  t415 = extract<31:24>(v5273)
  t416 = extract<23:16>(v5273)
  t417 = extract<15:8>(v5273)
  t418 = extract<63:56>(v5472)
  t419 = extract<55:48>(v5472)
  t420 = extract<47:40>(v5472)
  t421 = extract<39:32>(v5472)
  t422 = extract<31:24>(v5472)
  t423 = extract<23:16>(v5472)
  t424 = extract<15:8>(v5472)
  t425 = (extract<31:0>(v5566) & 0xa245a6)
  t426 = (v5548 - v5541)
  t427 = (extract<31:0>(v5596) | v5573)
  t428 = (v5541 - v5534)
  t429 = (extract<31:0>(v5557) + zext<?>(v5608))
  t430 = extract<63:56>(v5625)
  t431 = extract<55:48>(v5625)
  t432 = extract<47:40>(v5625)
  t433 = extract<39:32>(v5625)
  t434 = extract<31:24>(v5625)
  t435 = extract<23:16>(v5625)
  t436 = extract<15:8>(v5625)
  t437 = (v5614 - v5598)
  t438 = (v5640 + 0x5122d3)
  t439 = extract<63:56>(v5735)
  t440 = extract<55:48>(v5735)
  t441 = extract<47:40>(v5735)
  t442 = extract<39:32>(v5735)
  t443 = extract<31:24>(v5735)
  t444 = extract<23:16>(v5735)
  t445 = extract<15:8>(v5735)
  t446 = extract<31:0>(v5756)
  t447 = (v5767 & 0x28668a7a)
  t448 = (extract<31:0>(v5843) & 0x18f2ac52)
  t449 = (v5813 - v5788)
  t450 = extract<63:56>(v5879)
  t451 = extract<55:48>(v5879)
  t452 = extract<47:40>(v5879)
  t453 = extract<39:32>(v5879)
  t454 = extract<31:24>(v5879)
  t455 = extract<23:16>(v5879)
  t456 = extract<15:8>(v5879)
  t457 = (extract<31:0>(v5875) | v5850)
  t458 = (v5788 - v5760)
  t459 = extract<63:56>(v5910)
  t460 = extract<55:48>(v5910)
  t461 = extract<47:40>(v5910)
  t462 = extract<39:32>(v5910)
  t463 = extract<31:24>(v5910)
  t464 = extract<23:16>(v5910)
  t465 = extract<15:8>(v5910)
  t466 = extract<63:56>(v5925)
  t467 = extract<55:48>(v5925)
  t468 = extract<47:40>(v5925)
  t469 = extract<39:32>(v5925)
  t470 = extract<31:24>(v5925)
  t471 = extract<23:16>(v5925)
  t472 = extract<15:8>(v5925)
  t473 = (extract<31:0>(v5836) + zext<?>(v5904))
  t474 = (v5938 - v5894)
  t475 = (v5947 + 0x4c795629)
  t476 = extract<63:56>(v6092)
  t477 = extract<55:48>(v6092)
  t478 = extract<47:40>(v6092)
  t479 = extract<39:32>(v6092)
  t480 = extract<31:24>(v6092)
  t481 = extract<23:16>(v6092)
  t482 = extract<15:8>(v6092)
  t483 = extract<63:56>(v6024)
  t484 = extract<55:48>(v6024)
  t485 = extract<47:40>(v6024)
  t486 = extract<39:32>(v6024)
  t487 = extract<31:24>(v6024)
  t488 = extract<23:16>(v6024)
  t489 = extract<15:8>(v6024)
  t490 = extract<63:56>(v6228)
  t491 = extract<55:48>(v6228)
  t492 = extract<47:40>(v6228)
  t493 = extract<31:24>(v6228)
  t494 = extract<23:16>(v6228)
  t495 = extract<15:8>(v6228)
  t496 = extract<63:56>(v6473)
  t497 = extract<55:48>(v6473)
  t498 = extract<47:40>(v6473)
  t499 = extract<39:32>(v6473)
  t500 = extract<31:24>(v6473)
  t501 = extract<23:16>(v6473)
  t502 = extract<15:8>(v6473)
  t503 = extract<63:56>(v6477)
  t504 = extract<55:48>(v6477)
  t505 = extract<47:40>(v6477)
  t506 = extract<39:32>(v6477)
  t507 = extract<31:24>(v6477)
  t508 = extract<23:16>(v6477)
  t509 = extract<15:8>(v6477)
  t510 = extract<63:56>(v6487)
  t511 = extract<55:48>(v6487)
  t512 = extract<47:40>(v6487)
  t513 = extract<39:32>(v6487)
  t514 = extract<31:24>(v6487)
  t515 = extract<23:16>(v6487)
  t516 = extract<15:8>(v6487)
  t517 = extract<63:56>(v6493)
  t518 = extract<55:48>(v6493)
  t519 = extract<47:40>(v6493)
  t520 = extract<31:24>(v6493)
  t521 = extract<23:16>(v6493)
  t522 = extract<15:8>(v6493)
  t523 = extract<63:56>(v6451)
  t524 = extract<55:48>(v6451)
  t525 = extract<47:40>(v6451)
  t526 = extract<39:32>(v6451)
  t527 = extract<31:24>(v6451)
  t528 = extract<23:16>(v6451)
  t529 = extract<15:8>(v6451)
  t530 = extract<63:56>(v6485)
  t531 = extract<55:48>(v6485)
  t532 = extract<47:40>(v6485)
  t533 = extract<39:32>(v6485)
  t534 = extract<31:24>(v6485)
  t535 = extract<23:16>(v6485)
  t536 = extract<15:8>(v6485)
  t537 = extract<7:0>(v6760)
  t538 = (0x2 * extract<7:0>(v6760))
  t539 = (0x3 * extract<7:0>(v6760))
  t540 = (0x4 * extract<7:0>(v6760))
  t541 = (0x5 * extract<7:0>(v6760))
  t542 = (0x6 * extract<7:0>(v6760))
  t543 = (0x7 * extract<7:0>(v6760))
  t544 = (0x8 * extract<7:0>(v6760))
  t545 = (0x9 * extract<7:0>(v6760))
  t546 = (0xa * extract<7:0>(v6760))
  t547 = (0xb * extract<7:0>(v6760))
  t548 = (0xc * extract<7:0>(v6760))
  t549 = (0xd * extract<7:0>(v6760))
  t550 = (0xe * extract<7:0>(v6760))
  t551 = (0xf * extract<7:0>(v6760))
  t552 = (0x10 * extract<7:0>(v6760))
  t553 = (0x11 * extract<7:0>(v6760))
  t554 = (0x12 * extract<7:0>(v6760))
  t555 = (0x13 * extract<7:0>(v6760))
  t556 = (0x14 * extract<7:0>(v6760))
  t557 = (0x15 * extract<7:0>(v6760))
  t558 = (0x16 * extract<7:0>(v6760))
  t559 = (0x17 * extract<7:0>(v6760))
  t560 = (0x18 * extract<7:0>(v6760))
  t561 = (0x19 * extract<7:0>(v6760))
  t562 = (0x1a * extract<7:0>(v6760))
  t563 = (0x1b * extract<7:0>(v6760))
  t564 = (0x1c * extract<7:0>(v6760))
  t565 = (0x1d * extract<7:0>(v6760))
  t566 = (0x1e * extract<7:0>(v6760))
  t567 = (0x1f * extract<7:0>(v6760))
  t568 = (0x20 * extract<7:0>(v6760))
  t569 = (0x21 * extract<7:0>(v6760))
  t570 = (0x22 * extract<7:0>(v6760))
  t571 = (0x23 * extract<7:0>(v6760))
  t572 = (0x24 * extract<7:0>(v6760))
  t573 = (0x25 * extract<7:0>(v6760))
  t574 = (0x26 * extract<7:0>(v6760))
  t575 = (0x27 * extract<7:0>(v6760))
  t576 = (0x28 * extract<7:0>(v6760))
  t577 = (0x29 * extract<7:0>(v6760))
  t578 = (0x2a * extract<7:0>(v6760))
  t579 = (0x2b * extract<7:0>(v6760))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808ddeb3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180637b43: mov rbp, rsp
    rbp = v2777;

    // 0x180637b4d: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180637b52: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x180637b5a: mov rdi, qword ptr [r12 + 0x19c]
    rdi = v2738;

    // 0x180637b99: sub r10, r15
    r10 = t1;

    // 0x180637b9c: mov rcx, r10
    rcx = v2849;

    // 0x180637b9f: sub rcx, rsi
    rcx = t2;

    // 0x180637bac: add rdx, rcx
    rdx = t3;

    // 0x180637baf: imul rdx, rax
    rdx = v2869;

    // 0x180637bb3: add rsi, r15
    rsi = t4;

    // 0x180637bb6: add rsi, rdx
    rsi = t5;

    // 0x180637bc3: mov r9, r13
    r9 = v2799;

    // 0x180637bc6: xor r9, r8
    r9 = t6;

    // 0x180637bc9: imul r9, r8
    r9 = t7;

    // 0x180637bcd: mov rcx, r9
    rcx = v2908;

    // 0x180637bd0: shr rcx, 0x3c
    rcx = t8;

    // 0x180637bd4: mov rdx, r9
    rdx = v2908;

    // 0x180637bd7: shr rdx, 0x20
    rdx = t9;

    // 0x180637bdb: shr rdx, cl
    rdx = t10;

    // 0x180637be8: mov rbx, r13
    rbx = v2799;

    // 0x180637beb: xor rbx, r11
    rbx = t11;

    // 0x180637bee: imul rbx, r11
    rbx = t12;

    // 0x180637bf2: mov rcx, rbx
    rcx = v2948;

    // 0x180637bf5: shr rcx, 0x3c
    rcx = t13;

    // 0x180637bf9: mov r14, rbx
    r14 = v2948;

    // 0x180637bfc: shr r14, 0x20
    r14 = t14;

    // 0x180637c00: shr r14, cl
    r14 = t15;

    // 0x180637c03: xor rdx, r9
    rdx = t16;

    // 0x180637c06: imul rdx, r8
    rdx = t17;

    // 0x180637c0a: xor r14, rbx
    r14 = t18;

    // 0x180637c0d: imul r14, r11
    r14 = t19;

    // 0x180637c11: xor r14, rdx
    r14 = t20;

    // 0x180637c1e: xor r8, r14
    r8 = t21;

    // 0x180637c2b: mov r11, r13
    r11 = v2799;

    // 0x180637c2e: xor r11, r9
    r11 = t22;

    // 0x180637c31: imul r11, r9
    r11 = t23;

    // 0x180637c35: mov rcx, r11
    rcx = v3026;

    // 0x180637c38: shr rcx, 0x3c
    rcx = t24;

    // 0x180637c3c: mov rbx, r11
    rbx = v3026;

    // 0x180637c3f: shr rbx, 0x20
    rbx = t25;

    // 0x180637c43: shr rbx, cl
    rbx = t26;

    // 0x180637c46: xor rbx, r11
    rbx = t27;

    // 0x180637c49: imul rbx, r9
    rbx = t28;

    // 0x180637c4d: xor rbx, rdx
    rbx = t29;

    // 0x180637c5a: xor rcx, rbx
    rcx = t30;

    // 0x180637c5f: or rcx, r8
    rcx = t31;

    // 0x180637c62: sete bl
    rbx = t32;

    // 0x180637c6f: mov r9, r13
    r9 = v2799;

    // 0x180637c72: mov r14, r13
    r14 = v2799;

    // 0x180637c7c: xor r9, r8
    r9 = t33;

    // 0x180637c7f: imul r9, r8
    r9 = t34;

    // 0x180637c83: mov rcx, r9
    rcx = v3122;

    // 0x180637c86: shr rcx, 0x3c
    rcx = t35;

    // 0x180637c8a: mov r11, r9
    r11 = v3122;

    // 0x180637c8d: shr r11, 0x20
    r11 = t36;

    // 0x180637c91: shr r11, cl
    r11 = t37;

    // 0x180637c94: xor r11, r9
    r11 = t38;

    // 0x180637c97: imul r11, r8
    r11 = t39;

    // 0x180637c9b: xor r11, rdx
    r11 = t40;

    // 0x180637cab: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180637cc1: sete cl
    rcx = t41;

    // 0x180637cc4: and ecx, ebx
    rcx = t42;

    // 0x180637cd4: imul rcx, r8
    rcx = t43;

    // 0x180637cdf: add rcx, qword ptr [r12 + 0x50]
    rcx = t44;

    // 0x180637ceb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180637cf4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180637d00: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180637d0c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180637d18: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2247;

    // 0x180637d2f: mov ecx, dword ptr [r12 + 0x138]
    rcx = t45;

    // 0x180637d3a: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180637d5d: mov rcx, r10
    rcx = v2849;

    // 0x180637d60: sub rcx, rsi
    rcx = t46;

    // 0x180637d6d: add r8, rcx
    r8 = t47;

    // 0x180637d70: mov rbx, rax
    rbx = v2845;

    // 0x180637d73: imul r8, rax
    r8 = v3374;

    // 0x180637d77: add rsi, r15
    rsi = t48;

    // 0x180637d7a: add rsi, r8
    rsi = t49;

    // 0x180637d9e: mov rcx, r10
    rcx = v2849;

    // 0x180637da1: sub rcx, r9
    rcx = t50;

    // 0x180637dae: add r8, rcx
    r8 = t51;

    // 0x180637dc2: add r9, r15
    r9 = t52;

    // 0x180637dc5: add r9, r8
    r9 = v3478;

    // 0x180637dd6: mov rax, rdi
    rax = v2803;

    // 0x180637df9: imul rdi, rbx
    rdi = v3535;

    // 0x180637dfd: mov rcx, r10
    rcx = v2849;

    // 0x180637e00: sub rcx, r9
    rcx = t53;

    // 0x180637e03: sub rcx, rdi
    rcx = t54;

    // 0x180637e10: add r8, rcx
    r8 = t55;

    // 0x180637e13: add r9, r15
    r9 = t56;

    // 0x180637e16: add r9, rdi
    r9 = t57;

    // 0x180637e1d: add r9, r8
    r9 = v3583;

    // 0x180637e2e: mov r11, rax
    r11 = v3507;

    // 0x180637e34: mov rcx, r10
    rcx = v2849;

    // 0x180637e37: sub rcx, r8
    rcx = t58;

    // 0x180637e44: add rdi, rcx
    rdi = t59;

    // 0x180637e47: mov rax, rbx
    rax = v3382;

    // 0x180637e4a: imul rdi, rbx
    rdi = v3637;

    // 0x180637e55: add r8, r15
    r8 = t60;

    // 0x180637e58: add r8, rdi
    r8 = t61;

    // 0x180637e6f: mov rbx, r11
    rbx = v3616;

    // 0x180637e72: sub r10, rdi
    r10 = t62;

    // 0x180637e7f: add rcx, r10
    rcx = t63;

    // 0x180637e82: imul rcx, rax
    rcx = v3710;

    // 0x180637e86: add rdi, r15
    rdi = t64;

    // 0x180637e89: add rdi, rcx
    rdi = t65;

    // 0x180637e9d: mov r8, r14
    r8 = v3102;

    // 0x180637ea0: xor r8, rdi
    r8 = t66;

    // 0x180637ea3: imul r8, rdi
    r8 = t67;

    // 0x180637ea7: mov rcx, r8
    rcx = v3760;

    // 0x180637eaa: shr rcx, 0x3c
    rcx = t68;

    // 0x180637eae: mov r9, r8
    r9 = v3760;

    // 0x180637eb1: shr r9, 0x20
    r9 = t69;

    // 0x180637eb5: shr r9, cl
    r9 = t70;

    // 0x180637eb8: xor r9, r8
    r9 = t71;

    // 0x180637ebb: mov r11, r9
    r11 = v3789;

    // 0x180637ec8: mov r10, r12
    r10 = v3330;

    // 0x180637ecb: xor r10, r9
    r10 = v3798;

    // 0x180637ed2: mov rcx, r10
    rcx = v3809;

    // 0x180637ed9: mov r8, r10
    r8 = v3809;

    // 0x180637ee3: imul r11, rdi
    r11 = t72;

    // 0x180637ee7: xor r11, rdx
    r11 = t73;

    // 0x180637f02: mov r9, r12
    r9 = v3330;

    // 0x180637f05: xor r9, rdi
    r9 = v3871;

    // 0x180637f0c: mov rcx, r9
    rcx = v3882;

    // 0x180637f13: mov rdx, r9
    rdx = v3882;

    // 0x180637f31: mov r9, r12
    r9 = v3330;

    // 0x180637f34: xor r9, rdi
    r9 = v3929;

    // 0x180637f3b: mov rcx, r9
    rcx = v3940;

    // 0x180637f42: mov r10, r9
    r10 = v3940;

    // 0x180637f7a: add r8, r11
    r8 = t74;

    // 0x180637f7d: imul r8, qword ptr [rbp - 0x40]
    r8 = t75;

    // 0x180637f82: mov r15, rbx
    r15 = v3698;

    // 0x180637f99: sub rdi, r8
    rdi = t76;

    // 0x180637f9c: imul rdi, r10
    rdi = v4043;

    // 0x180637fb0: mov r10, r12
    r10 = v3330;

    // 0x180637fb3: mov r11, r12
    r11 = v3330;

    // 0x180637fb6: xor r10, r9
    r10 = v4064;

    // 0x180637fbd: mov rcx, r10
    rcx = v4077;

    // 0x180637fc4: mov r14, r10
    r14 = v4077;

    // 0x180638002: mov r9, rcx
    r9 = v4168;

    // 0x180638013: mov rsi, r12
    rsi = v3330;

    // 0x180638016: xor rsi, rax
    rsi = v4188;

    // 0x18063801d: mov rcx, rsi
    rcx = v4199;

    // 0x180638024: mov r10, rsi
    r10 = v4199;

    // 0x18063803f: add rdi, r8
    rdi = t77;

    // 0x180638042: mov rax, r10
    rax = v4239;

    // 0x180638045: sub rax, rdi
    rax = t78;

    // 0x180638052: add r8, rax
    r8 = t79;

    // 0x18063805f: mov rsi, r13
    rsi = v3305;

    // 0x180638062: xor rsi, rax
    rsi = t80;

    // 0x180638065: imul rsi, rax
    rsi = t81;

    // 0x180638069: mov rcx, rsi
    rcx = v4296;

    // 0x18063806c: shr rcx, 0x3c
    rcx = t82;

    // 0x180638070: mov rdx, rsi
    rdx = v4296;

    // 0x180638073: shr rdx, 0x20
    rdx = t83;

    // 0x180638077: shr rdx, cl
    rdx = t84;

    // 0x18063807e: add r8, rdi
    r8 = v4257;

    // 0x180638081: xor rdx, rsi
    rdx = t85;

    // 0x180638084: imul rdx, rax
    rdx = t86;

    // 0x180638092: mov rdi, r13
    rdi = v3305;

    // 0x180638095: xor rdi, rsi
    rdi = t87;

    // 0x180638098: imul rdi, rsi
    rdi = t88;

    // 0x18063809c: mov rcx, rdi
    rcx = v4359;

    // 0x18063809f: shr rcx, 0x3c
    rcx = t89;

    // 0x1806380a3: mov rax, rdi
    rax = v4359;

    // 0x1806380a6: shr rax, 0x20
    rax = t90;

    // 0x1806380aa: shr rax, cl
    rax = t91;

    // 0x1806380ad: xor rax, rdi
    rax = t92;

    // 0x1806380b0: imul rax, rsi
    rax = t93;

    // 0x1806380b4: xor rdx, rax
    rdx = t94;

    // 0x1806380c1: mov rdi, r13
    rdi = v3305;

    // 0x1806380c4: xor rdi, rsi
    rdi = t95;

    // 0x1806380c7: imul rdi, rsi
    rdi = t96;

    // 0x1806380cb: mov rcx, rdi
    rcx = v4417;

    // 0x1806380ce: shr rcx, 0x3c
    rcx = t97;

    // 0x1806380d2: mov r9, rdi
    r9 = v4417;

    // 0x1806380d5: shr r9, 0x20
    r9 = t98;

    // 0x1806380d9: shr r9, cl
    r9 = t99;

    // 0x1806380e6: xor rcx, rdx
    rcx = t100;

    // 0x1806380e9: xor r9, rdi
    r9 = t101;

    // 0x1806380ec: imul r9, rsi
    r9 = t102;

    // 0x1806380f0: xor r9, rax
    r9 = t103;

    // 0x1806380fd: xor rdx, r9
    rdx = t104;

    // 0x180638103: mov r9, qword ptr [rbp - 0x18]
    r9 = v3430;

    // 0x180638114: sub r12, r8
    r12 = t105;

    // 0x180638122: or rdx, rcx
    rdx = t106;

    // 0x180638125: sete dl
    rdx = t107;

    // 0x180638128: and dl, r9b
    rdx = t108;

    // 0x180638135: mov r9, r13
    r9 = v3305;

    // 0x180638138: xor r9, rsi
    r9 = t109;

    // 0x18063813b: imul r9, rsi
    r9 = t110;

    // 0x18063813f: mov rcx, r9
    rcx = v4547;

    // 0x180638142: shr rcx, 0x3c
    rcx = t111;

    // 0x180638146: mov rbx, r9
    rbx = v4547;

    // 0x180638149: shr rbx, 0x20
    rbx = t112;

    // 0x18063814d: shr rbx, cl
    rbx = t113;

    // 0x180638150: xor rbx, r9
    rbx = t114;

    // 0x180638153: imul rbx, rsi
    rbx = t115;

    // 0x180638157: xor rbx, rax
    rbx = t116;

    // 0x18063816c: sete sil
    rsi = t117;

    // 0x180638183: xor r13, rdx
    r13 = t118;

    // 0x180638186: imul r13, rdx
    r13 = t119;

    // 0x18063818a: mov rcx, r13
    rcx = v4637;

    // 0x18063818d: shr rcx, 0x3c
    rcx = t120;

    // 0x180638191: mov r9, r13
    r9 = v4637;

    // 0x180638194: shr r9, 0x20
    r9 = t121;

    // 0x180638198: shr r9, cl
    r9 = t122;

    // 0x18063819b: xor r9, r13
    r9 = t123;

    // 0x18063819e: imul r9, rdx
    r9 = t124;

    // 0x1806381a2: xor r9, rax
    r9 = t125;

    // 0x1806381a5: mov rax, r9
    rax = v4677;

    // 0x1806381a8: sub rax, r8
    rax = t126;

    // 0x1806381ab: sub rax, r12
    rax = v4686;

    // 0x1806381bc: add r13, rax
    r13 = t127;

    // 0x1806381e5: seta dil
    rdi = t128;

    // 0x1806381f3: mov r14, r11
    r14 = v4068;

    // 0x1806381f6: mov rsi, r11
    rsi = v4068;

    // 0x1806381f9: xor rsi, rax
    rsi = v4764;

    // 0x180638200: mov rcx, rsi
    rcx = v4777;

    // 0x180638207: mov rdx, rsi
    rdx = v4777;

    // 0x18063821b: mov ebx, dword ptr [rbp - 0x10]
    rbx = t45;

    // 0x18063821e: mov r10, qword ptr [rbp - 0x28]
    r10 = v3486;

    // 0x180638237: mov rbx, r11
    rbx = v4068;

    // 0x18063823a: xor rbx, rsi
    rbx = v4830;

    // 0x180638241: mov rcx, rbx
    rcx = v4841;

    // 0x180638248: mov rax, rbx
    rax = v4841;

    // 0x180638266: xor r11, rsi
    r11 = v4888;

    // 0x18063826d: mov rcx, r11
    rcx = v4897;

    // 0x180638274: mov rbx, r11
    rbx = v4897;

    // 0x1806382ac: add rdx, r8
    rdx = v4329;

    // 0x1806382b9: sub rsi, rdx
    rsi = t129;

    // 0x1806382d8: mov r12, r14
    r12 = v4766;

    // 0x1806382db: xor r12, r11
    r12 = v5017;

    // 0x1806382e2: mov rcx, r12
    rcx = v5028;

    // 0x1806382e9: mov r15, r12
    r15 = v5028;

    // 0x1806382fd: mov r10, qword ptr [rbp - 0x30]
    r10 = v3595;

    // 0x180638330: mov r15, r10
    r15 = v5121;

    // 0x18063833d: mov r10, r14
    r10 = v4766;

    // 0x180638340: xor r10, r11
    r10 = v5130;

    // 0x180638347: mov rcx, r10
    rcx = v5141;

    // 0x18063834e: mov rbx, r10
    rbx = v5141;

    // 0x180638362: sub rbx, r8
    rbx = t130;

    // 0x180638365: sub rbx, qword ptr [rbp - 0x80]
    rbx = v5188;

    // 0x180638369: sub rbx, r13
    rbx = v5196;

    // 0x18063836c: sub rbx, rsi
    rbx = v5204;

    // 0x180638379: add rax, rbx
    rax = t131;

    // 0x18063837c: add rdx, qword ptr [rbp - 0x78]
    rdx = t132;

    // 0x180638380: add rdx, rsi
    rdx = v5230;

    // 0x18063838d: add rcx, rdx
    rcx = t133;

    // 0x180638390: mov r10, r15
    r10 = v5128;

    // 0x18063839b: add rcx, rax
    rcx = v5248;

    // 0x1806383a2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2801;

    // 0x1806383a9: mov r8, qword ptr [rbp - 0x48]
    r8 = v3253;

    // 0x1806383ad: sub r8, rdx
    r8 = t134;

    // 0x1806383b0: mov r15, qword ptr [rbp - 0x40]
    r15 = v3199;

    // 0x1806383b4: mov rax, r15
    rax = v5304;

    // 0x1806383b7: imul rax, r8
    rax = t135;

    // 0x1806383bb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3279;

    // 0x1806383bf: sub rcx, rdx
    rcx = t136;

    // 0x1806383c2: sub rcx, rax
    rcx = t137;

    // 0x1806383c5: mov r14, qword ptr [rbp - 0x60]
    r14 = v4023;

    // 0x1806383c9: imul rcx, r14
    rcx = v5322;

    // 0x1806383cd: add rcx, rax
    rcx = t138;

    // 0x1806383d0: add rdx, rcx
    rdx = t139;

    // 0x1806383d3: sub r8, rcx
    r8 = t140;

    // 0x1806383e0: mov r12, qword ptr [rbp - 0x58]
    r12 = v4019;

    // 0x1806383e7: sub rax, rcx
    rax = t141;

    // 0x1806383ea: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4610;

    // 0x1806383ee: or rdi, qword ptr [rbp - 0x68]
    rdi = v4503;

    // 0x1806383f6: or rdi, qword ptr [rbp - 0x20]
    rdi = v4168;

    // 0x1806383fa: mov rcx, rdi
    rcx = v5399;

    // 0x180638401: sub rax, rcx
    rax = v5371;

    // 0x18063840e: add rsi, rax
    rsi = t142;

    // 0x180638411: add rdx, rcx
    rdx = v5344;

    // 0x180638414: mov rax, r8
    rax = v5352;

    // 0x180638417: sub rax, rcx
    rax = v5438;

    // 0x18063841f: add rdx, rsi
    rdx = v5430;

    // 0x180638422: sub rax, rsi
    rax = v5440;

    // 0x180638429: add rax, rdx
    rax = v5452;

    // 0x18063843a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2799;

    // 0x180638441: mov rsi, rdx
    rsi = v5493;

    // 0x180638444: and rsi, rax
    rsi = t143;

    // 0x180638447: add rsi, rsi
    rsi = t144;

    // 0x18063844a: add rax, rdx
    rax = t145;

    // 0x18063844d: mov rcx, rax
    rcx = v5512;

    // 0x180638450: sub rax, rsi
    rax = t146;

    // 0x18063845d: mov r11, rdx
    r11 = v5493;

    // 0x180638460: and r11, rsi
    r11 = t147;

    // 0x180638463: and rcx, rsi
    rcx = t148;

    // 0x180638466: and rax, rsi
    rax = t149;

    // 0x180638469: mov r8, rdx
    r8 = v5493;

    // 0x18063846c: shr r8, 0x28
    r8 = t150;

    // 0x180638470: mov rsi, rdx
    rsi = v5493;

    // 0x180638473: shr rsi, 0x27
    rsi = t151;

    // 0x180638477: and esi, 0xa245a6
    rsi = t152;

    // 0x180638482: seta bl
    rbx = t153;

    // 0x180638485: or ebx, esi
    rbx = t154;

    // 0x18063848a: adc r8d, 0
    r8 = t155;

    // 0x180638498: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3292;

    // 0x18063849c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3670;

    // 0x1806384a7: sub r8d, ebx
    r8 = t156;

    // 0x1806384aa: add r8d, 0x5122d3
    r8 = t157;

    // 0x1806384b1: shl r8, 0x28
    r8 = t158;

    // 0x1806384b5: or r8, rax
    r8 = t159;

    // 0x1806384b8: mov r10, qword ptr [rbp - 0x50]
    r10 = v3266;

    // 0x1806384bc: sub r10, r8
    r10 = t160;

    // 0x1806384bf: mov rax, r10
    rax = v5674;

    // 0x1806384c2: imul rax, r15
    rax = t161;

    // 0x1806384c6: add r8, rax
    r8 = t162;

    // 0x1806384d6: sub rcx, r8
    rcx = t163;

    // 0x1806384e3: add r11, rcx
    r11 = t164;

    // 0x1806384e6: imul r11, r14
    r11 = v5715;

    // 0x1806384ea: add rax, r11
    rax = t165;

    // 0x1806384ed: sub r10, rax
    r10 = t166;

    // 0x1806384fe: mov rbx, rdx
    rbx = v5493;

    // 0x180638501: mov r12, rdx
    r12 = v5493;

    // 0x180638504: and r12, rcx
    r12 = t167;

    // 0x180638507: mov esi, ebx
    rsi = t168;

    // 0x180638509: and esi, 0x28668a7a
    rsi = t169;

    // 0x18063850f: add rsi, rsi
    rsi = t170;

    // 0x180638512: lea rax, [rdx + 0x28668a7a]
    rax = t171;

    // 0x180638519: and rax, rcx
    rax = t172;

    // 0x18063851c: neg rsi
    rsi = t173;

    // 0x18063851f: lea r13, [rdx + rsi]
    r13 = t174;

    // 0x180638523: add r13, 0x28668a7a
    r13 = t175;

    // 0x18063852a: and r13, rcx
    r13 = t176;

    // 0x180638531: lea rdx, [r8 + r11]
    rdx = t177;

    // 0x180638535: add rdx, rdi
    rdx = v5824;

    // 0x180638538: mov rsi, rbx
    rsi = v5756;

    // 0x18063853b: shr rsi, 0x21
    rsi = t178;

    // 0x18063853f: shr rbx, 0x20
    rbx = t179;

    // 0x180638543: and ebx, 0x18f2ac52
    rbx = t180;

    // 0x180638549: mov rcx, rbx
    rcx = v5851;

    // 0x180638551: seta bl
    rbx = t181;

    // 0x18063855e: mov r14, qword ptr [rbp - 0x70]
    r14 = v3292;

    // 0x180638562: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3730;

    // 0x18063856d: or ebx, ecx
    rbx = t182;

    // 0x180638572: mov r14, qword ptr [rbp - 0x30]
    r14 = v5273;

    // 0x180638576: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x180638581: mov rax, qword ptr [rbp - 0x48]
    rax = v5472;

    // 0x18063858a: adc esi, 0
    rsi = t183;

    // 0x18063858d: sub esi, ebx
    rsi = t184;

    // 0x18063858f: add esi, 0x4c795629
    rsi = t185;

    // 0x180638595: shl rsi, 0x21
    rsi = t186;

    // 0x180638599: or rsi, r13
    rsi = t187;

    // 0x18063859c: mov rax, qword ptr [rbp - 0x58]
    rax = v4019;

    // 0x1806385a2: mov cl, byte ptr [rbp - 1]
    rcx = t188;

    // 0x1806385a5: or cl, al
    rcx = t189;

    // 0x1806385ad: mov r10, qword ptr [rbp - 0x28]
    r10 = v5128;

    // 0x1806385b1: or rax, r10
    rax = v5994;

    // 0x1806385b4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3307;

    // 0x1806385bb: sub rcx, rsi
    rcx = t190;

    // 0x1806385be: imul rcx, rax
    rcx = v6012;

    // 0x1806385c2: add rcx, rsi
    rcx = t191;

    // 0x1806385c5: sub rsi, r8
    rsi = t192;

    // 0x1806385c8: sub rsi, r11
    rsi = t193;

    // 0x1806385cb: sub rsi, rdi
    rsi = v6040;

    // 0x1806385ce: mov rax, qword ptr [rbp - 0x50]
    rax = v5735;

    // 0x1806385d2: sub rax, rdi
    rax = v6056;

    // 0x1806385d5: mov r8, qword ptr [rbp - 0x10]
    r8 = v4991;

    // 0x1806385dd: add rdx, rsi
    rdx = v5826;

    // 0x1806385e0: sub rax, rsi
    rax = v6058;

    // 0x1806385e7: add rax, rdx
    rax = v6072;

    // 0x1806385fa: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3842;

    // 0x180638601: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4239;

    // 0x180638608: sub rdx, rcx
    rdx = t194;

    // 0x180638615: add rax, rdx
    rax = t195;

    // 0x180638618: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4168;

    // 0x180638620: add rax, rcx
    rax = v6122;

    // 0x18063862d: sub rcx, rax
    rcx = t196;

    // 0x180638635: sub r9, rax
    r9 = t197;

    // 0x180638638: sub r9, rcx
    r9 = v6172;

    // 0x180638645: add rsi, r9
    rsi = t198;

    // 0x18063864d: add rax, qword ptr [rbp - 0x78]
    rax = t199;

    // 0x180638651: add rax, rcx
    rax = v6202;

    // 0x18063865e: add rcx, rax
    rcx = t200;

    // 0x180638661: add rcx, rsi
    rcx = v6220;

    // 0x18063867d: imul rsi, qword ptr [rbp - 0x40]
    rsi = t201;

    // 0x18063868c: add rax, rsi
    rax = t202;

    // 0x18063868f: imul rax, qword ptr [rbp - 0x60]
    rax = v6263;

    // 0x180638694: sub rsi, rax
    rsi = t203;

    // 0x1806386a1: add rcx, rsi
    rcx = t204;

    // 0x1806386a8: sub rsi, rcx
    rsi = v6275;

    // 0x1806386b5: add rdx, rsi
    rdx = t205;

    // 0x1806386bd: sub rsi, rdx
    rsi = v6297;

    // 0x1806386c0: mov rdi, rdx
    rdi = v6315;

    // 0x1806386cd: add rdx, rsi
    rdx = t206;

    // 0x1806386d4: sub rsi, rdx
    rsi = v6319;

    // 0x1806386d7: mov r8, rsi
    r8 = v6343;

    // 0x1806386e4: add rsi, r8
    rsi = t207;

    // 0x1806386eb: add rax, qword ptr [rbp - 0xc8]
    rax = t208;

    // 0x1806386f2: add rax, rcx
    rax = v6367;

    // 0x1806386f5: add rax, rdi
    rax = v6375;

    // 0x1806386f8: add rax, rdx
    rax = v6383;

    // 0x1806386fb: add rax, rsi
    rax = v6391;

    // 0x180638708: add rcx, rax
    rcx = t209;

    // 0x18063870b: add rcx, r14
    rcx = t210;

    // 0x180638715: pop rbp
    rbp = v2057;

    // 0x1803a496d: mov rsp, r12
    rsp = v5912;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5925;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6092;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6024;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v6467;

    // 0x180185aa0: mov rbx, rcx
    rbx = v6465;

    // 0x180185aad: mov rdx, rcx
    rdx = v6465;

    // 0x180185ab0: imul rdx, rax
    rdx = t211;

    // 0x180185ab4: mov r15, rdx
    r15 = v6617;

    // 0x180185ab7: shr r15, 0x20
    r15 = t212;

    // 0x180185abb: mov rcx, rdx
    rcx = v6617;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t213;

    // 0x180185ac2: shr r15, cl
    r15 = t214;

    // 0x180185ac5: xor r15, rdx
    r15 = t215;

    // 0x180185ac8: imul r15, rax
    r15 = t216;

    // 0x180185acc: xor r15, rbx
    r15 = t217;

    // 0x180185ad9: imul rax, r15
    rax = t218;

    // 0x180185ae4: neg rax
    rax = t219;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t220;

    // 0x180185b00: neg rax
    rax = t221;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t222;

    // 0x180185b1c: neg rax
    rax = t223;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t224;

    // 0x180185b38: neg rax
    rax = t225;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t226;

    // 0x180185b57: xor r8, rbx
    r8 = t227;

    // 0x180185b5a: xor r8, rax
    r8 = t228;

    // 0x180185b67: imul rax, r15
    rax = t229;

    // 0x180185b72: sub r9, rax
    r9 = t230;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee7f = t238;
    *(uint8_t*)0x7fff001fee7e = t239;
    *(uint8_t*)0x7fff001fee7d = t240;
    *(uint8_t*)0x7fff001fee7c = t241;
    *(uint8_t*)0x7fff001fee7b = t242;
    *(uint8_t*)0x7fff001fee7a = t243;
    *(uint8_t*)0x7fff001fee79 = t244;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001feebf = t252;
    *(uint8_t*)0x7fff001feebe = t253;
    *(uint8_t*)0x7fff001feebd = t254;
    *(uint8_t*)0x7fff001feebc = t255;
    *(uint8_t*)0x7fff001feebb = t256;
    *(uint8_t*)0x7fff001feeba = t257;
    *(uint8_t*)0x7fff001feeb9 = t258;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t259;
    *(uint8_t*)0x7fff001feec6 = t260;
    *(uint8_t*)0x7fff001feec5 = t261;
    *(uint8_t*)0x7fff001feec4 = t262;
    *(uint8_t*)0x7fff001feec3 = t263;
    *(uint8_t*)0x7fff001feec2 = t264;
    *(uint8_t*)0x7fff001feec1 = t265;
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
    *(uint8_t*)0x7fff001feee7 = t266;
    *(uint8_t*)0x7fff001feee6 = t267;
    *(uint8_t*)0x7fff001feee5 = t268;
    *(uint8_t*)0x7fff001feee4 = t269;
    *(uint8_t*)0x7fff001feee3 = t270;
    *(uint8_t*)0x7fff001feee2 = t271;
    *(uint8_t*)0x7fff001feee1 = t272;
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
    *(uint8_t*)0x7fff001feeff = t273;
    *(uint8_t*)0x7fff001feefe = t274;
    *(uint8_t*)0x7fff001feefd = t275;
    *(uint8_t*)0x7fff001feefc = t276;
    *(uint8_t*)0x7fff001feefb = t277;
    *(uint8_t*)0x7fff001feefa = t278;
    *(uint8_t*)0x7fff001feef9 = t279;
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
    *(uint8_t*)0x7fff001fef0f = t280;
    *(uint8_t*)0x7fff001fef0e = t281;
    *(uint8_t*)0x7fff001fef0d = t282;
    *(uint8_t*)0x7fff001fef0c = t283;
    *(uint8_t*)0x7fff001fef0b = t284;
    *(uint8_t*)0x7fff001fef0a = t285;
    *(uint8_t*)0x7fff001fef09 = t286;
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
    *(uint8_t*)0x7fff001fef37 = t287;
    *(uint8_t*)0x7fff001fef36 = t288;
    *(uint8_t*)0x7fff001fef35 = t289;
    *(uint8_t*)0x7fff001fef34 = t290;
    *(uint8_t*)0x7fff001fef33 = t291;
    *(uint8_t*)0x7fff001fef32 = t292;
    *(uint8_t*)0x7fff001fef31 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef7f = t301;
    *(uint8_t*)0x7fff001fef7e = t302;
    *(uint8_t*)0x7fff001fef7d = t303;
    *(uint8_t*)0x7fff001fef7c = t304;
    *(uint8_t*)0x7fff001fef7b = t305;
    *(uint8_t*)0x7fff001fef7a = t306;
    *(uint8_t*)0x7fff001fef79 = t307;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t308;
    *(uint8_t*)0x7fff001fefbe = t309;
    *(uint8_t*)0x7fff001fefbd = t310;
    *(uint8_t*)0x7fff001fefbc = t311;
    *(uint8_t*)0x7fff001fefbb = t312;
    *(uint8_t*)0x7fff001fefba = t313;
    *(uint8_t*)0x7fff001fefb9 = t314;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cbc42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808ddec4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808ddec8: mov dword ptr [r12 + 0x198], 0x759c2546
    *(uint32_t*)0x7fff001fefd8 = 0x759c2546;

    // 0x1808ddee1: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2738;

    // 0x180637b42: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180637b79: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x18810ccdd740fc5;

    // 0x180637b8c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x18810ccdd740fc6;

    // 0x180637c75: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t315;
    *(uint8_t*)0x7fff001fed9e = t316;
    *(uint8_t*)0x7fff001fed9d = t317;
    *(uint8_t*)0x7fff001fed9c = t318;
    *(uint8_t*)0x7fff001fed9b = t319;
    *(uint8_t*)0x7fff001fed9a = t320;
    *(uint8_t*)0x7fff001fed99 = t321;
    *(uint64_t*)0x7fff001fed98 = v2799;

    // 0x180637ca8: cmp r11, rcx
    *(bytes<0>*)<sym> = t322;

    // 0x180637caf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xd4;
    *(uint8_t*)0x7fff001fedbe = 0x23;
    *(uint8_t*)0x7fff001fedbd = 0xe7;
    *(uint8_t*)0x7fff001fedbc = 0x8e;
    *(uint8_t*)0x7fff001fedbb = 0xd6;
    *(uint8_t*)0x7fff001fedba = 0x62;
    *(uint8_t*)0x7fff001fedb9 = 0xcc;
    *(uint64_t*)0x7fff001fedb8 = v3179;

    // 0x180637cc4: and ecx, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x180637cc6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t324;
    *(uint8_t*)0x7fff001fedf6 = t325;
    *(uint8_t*)0x7fff001fedf5 = t326;
    *(uint8_t*)0x7fff001fedf4 = t327;
    *(uint8_t*)0x7fff001fedf3 = t328;
    *(uint8_t*)0x7fff001fedf2 = t329;
    *(uint8_t*)0x7fff001fedf1 = t330;
    *(uint64_t*)0x7fff001fedf0 = v3199;

    // 0x180637cd8: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180637ce4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t331;
    *(uint8_t*)0x7fff001fed6e = t332;
    *(uint8_t*)0x7fff001fed6d = t333;
    *(uint8_t*)0x7fff001fed6c = t334;
    *(uint8_t*)0x7fff001fed6b = t335;
    *(uint8_t*)0x7fff001fed6a = t336;
    *(uint8_t*)0x7fff001fed69 = t337;
    *(uint64_t*)0x7fff001fed68 = v3234;

    // 0x180637cf0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t338;
    *(uint8_t*)0x7fff001fedee = t339;
    *(uint8_t*)0x7fff001feded = t340;
    *(uint8_t*)0x7fff001fedec = t341;
    *(uint8_t*)0x7fff001fedeb = t342;
    *(uint8_t*)0x7fff001fedea = t343;
    *(uint8_t*)0x7fff001fede9 = t344;
    *(uint64_t*)0x7fff001fede8 = v3253;

    // 0x180637cfc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t345;
    *(uint8_t*)0x7fff001fede6 = t346;
    *(uint8_t*)0x7fff001fede5 = t347;
    *(uint8_t*)0x7fff001fede4 = t348;
    *(uint8_t*)0x7fff001fede3 = t349;
    *(uint8_t*)0x7fff001fede2 = t350;
    *(uint8_t*)0x7fff001fede1 = t351;
    *(uint64_t*)0x7fff001fede0 = v3266;

    // 0x180637d08: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v3279;

    // 0x180637d14: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t359;
    *(uint8_t*)0x7fff001fedc6 = t360;
    *(uint8_t*)0x7fff001fedc5 = t361;
    *(uint8_t*)0x7fff001fedc4 = t362;
    *(uint8_t*)0x7fff001fedc3 = t363;
    *(uint8_t*)0x7fff001fedc2 = t364;
    *(uint8_t*)0x7fff001fedc1 = t365;
    *(uint64_t*)0x7fff001fedc0 = v3292;

    // 0x180637d28: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3307;

    // 0x180637d2f: mov ecx, dword ptr [r12 + 0x138]
    *(bytes<0>*)<sym> = t366;

    // 0x180637d37: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
    *(uint32_t*)0x7fff001fee20 = v3320;

    // 0x180637d97: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf939e8d990062cac;

    // 0x180637db7: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3430;

    // 0x180637dc8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v3486;

    // 0x180637e20: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t374;
    *(uint8_t*)0x7fff001fee06 = t375;
    *(uint8_t*)0x7fff001fee05 = t376;
    *(uint8_t*)0x7fff001fee04 = t377;
    *(uint8_t*)0x7fff001fee03 = t378;
    *(uint8_t*)0x7fff001fee02 = t379;
    *(uint8_t*)0x7fff001fee01 = t380;
    *(uint64_t*)0x7fff001fee00 = v3595;

    // 0x180637e4e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t381;
    *(uint8_t*)0x7fff001feda6 = t382;
    *(uint8_t*)0x7fff001feda5 = t383;
    *(uint8_t*)0x7fff001feda4 = t384;
    *(uint8_t*)0x7fff001feda3 = t385;
    *(uint8_t*)0x7fff001feda2 = t386;
    *(uint8_t*)0x7fff001feda1 = t387;
    *(uint64_t*)0x7fff001feda0 = v2801;

    // 0x180637e5b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t388;
    *(uint8_t*)0x7fff001fed8e = t389;
    *(uint8_t*)0x7fff001fed8d = t390;
    *(uint8_t*)0x7fff001fed8c = t391;
    *(uint8_t*)0x7fff001fed8b = t392;
    *(uint8_t*)0x7fff001fed8a = t393;
    *(uint8_t*)0x7fff001fed89 = t394;
    *(uint64_t*)0x7fff001fed88 = v3670;

    // 0x180637e8c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t395;
    *(uint8_t*)0x7fff001fed7e = t396;
    *(uint8_t*)0x7fff001fed7d = t397;
    *(uint8_t*)0x7fff001fed7c = t398;
    *(uint8_t*)0x7fff001fed7b = t399;
    *(uint8_t*)0x7fff001fed7a = t400;
    *(uint8_t*)0x7fff001fed79 = t401;
    *(uint64_t*)0x7fff001fed78 = v3730;

    // 0x180637eea: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t402;
    *(uint8_t*)0x7fff001fed86 = t403;
    *(uint8_t*)0x7fff001fed85 = t404;
    *(uint8_t*)0x7fff001fed84 = t405;
    *(uint8_t*)0x7fff001fed83 = t406;
    *(uint8_t*)0x7fff001fed82 = t407;
    *(uint8_t*)0x7fff001fed81 = t408;
    *(uint64_t*)0x7fff001fed80 = v3842;

    // 0x180637f8b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4023;

    // 0x180637fd8: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x180637ff2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9ab5f27fbbd7634f;

    // 0x180638005: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4168;

    // 0x180638038: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0xe3;
    *(uint8_t*)0x7fff001fed96 = 0xbb;
    *(uint8_t*)0x7fff001fed95 = 0x7c;
    *(uint8_t*)0x7fff001fed94 = 0x40;
    *(uint8_t*)0x7fff001fed93 = 0xa6;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0x92;
    *(uint64_t*)0x7fff001fed90 = v4239;

    // 0x18063811a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4503;

    // 0x180638164: cmp rbx, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x180638175: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4610;

    // 0x1806381ae: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4516;

    // 0x1806381cd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdb6f75b81bb3311b;

    // 0x1806381d0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1806381de: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdb6f75b81bb3311c;

    // 0x1806381e1: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x84;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xeb;
    *(uint8_t*)0x7fff001feddc = 0xfd;
    *(uint8_t*)0x7fff001feddb = 0xe6;
    *(uint8_t*)0x7fff001fedda = 0xaa;
    *(uint8_t*)0x7fff001fedd9 = 0x92;
    *(uint64_t*)0x7fff001fedd8 = v4019;

    // 0x180638222: mov dword ptr [rcx + r10], ebx
    *(uint8_t*)0x93 = t305;
    *(uint8_t*)0x92 = t306;
    *(uint8_t*)0x91 = t307;
    *(uint8_t*)0x90 = t410;
    *(uint32_t*)0x90 = v3320;

    // 0x1806382c0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4991;

    // 0x180638301: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0xa7 = 0x0;
    *(uint8_t*)0xa6 = 0x0;
    *(uint8_t*)0xa5 = 0x0;
    *(uint8_t*)0xa4 = 0x0;
    *(uint8_t*)0xa3 = 0x0;
    *(uint8_t*)0xa2 = 0x0;
    *(uint8_t*)0xa1 = 0x0;
    *(uint8_t*)0xa0 = 0x0;
    *(uint8_t*)0x9f = 0x0;
    *(uint8_t*)0x9e = 0x0;
    *(uint8_t*)0x9d = 0x0;
    *(uint8_t*)0x9c = 0x0;
    *(uint8_t*)0x9b = 0x0;
    *(uint8_t*)0x9a = 0x0;
    *(uint8_t*)0x99 = 0x0;
    *(uint128_t*)0x98 = 0x0;

    // 0x18063831d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3a3811dfe2fafd70;

    // 0x180638393: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5128;

    // 0x18063839e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t411;
    *(uint8_t*)0x7fff001fee06 = t412;
    *(uint8_t*)0x7fff001fee05 = t413;
    *(uint8_t*)0x7fff001fee04 = t414;
    *(uint8_t*)0x7fff001fee03 = t415;
    *(uint8_t*)0x7fff001fee02 = t416;
    *(uint8_t*)0x7fff001fee01 = t417;
    *(uint64_t*)0x7fff001fee00 = v5273;

    // 0x1806383f2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5381;

    // 0x18063842c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t418;
    *(uint8_t*)0x7fff001fedee = t419;
    *(uint8_t*)0x7fff001feded = t420;
    *(uint8_t*)0x7fff001fedec = t421;
    *(uint8_t*)0x7fff001fedeb = t422;
    *(uint8_t*)0x7fff001fedea = t423;
    *(uint8_t*)0x7fff001fede9 = t424;
    *(uint64_t*)0x7fff001fede8 = v5472;

    // 0x180638477: and esi, 0xa245a6
    *(bytes<0>*)<sym> = t425;

    // 0x18063847f: cmp rax, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x180638485: or ebx, esi
    *(bytes<0>*)<sym> = t427;

    // 0x180638487: cmp rcx, r11
    *(bytes<0>*)<sym> = t428;

    // 0x18063848a: adc r8d, 0
    *(bytes<0>*)<sym> = t429;

    // 0x1806384a3: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001fed57 = t430;
    *(uint8_t*)0x7fff001fed56 = t431;
    *(uint8_t*)0x7fff001fed55 = t432;
    *(uint8_t*)0x7fff001fed54 = t433;
    *(uint8_t*)0x7fff001fed53 = t434;
    *(uint8_t*)0x7fff001fed52 = t435;
    *(uint8_t*)0x7fff001fed51 = t436;
    *(uint64_t*)0x7fff001fed50 = v5625;

    // 0x1806384a7: sub r8d, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x1806384aa: add r8d, 0x5122d3
    *(bytes<0>*)<sym> = t438;

    // 0x1806384f0: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t439;
    *(uint8_t*)0x7fff001fede6 = t440;
    *(uint8_t*)0x7fff001fede5 = t441;
    *(uint8_t*)0x7fff001fede4 = t442;
    *(uint8_t*)0x7fff001fede3 = t443;
    *(uint8_t*)0x7fff001fede2 = t444;
    *(uint8_t*)0x7fff001fede1 = t445;
    *(uint64_t*)0x7fff001fede0 = v5735;

    // 0x180638507: mov esi, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x180638509: and esi, 0x28668a7a
    *(bytes<0>*)<sym> = t447;

    // 0x180638543: and ebx, 0x18f2ac52
    *(bytes<0>*)<sym> = t448;

    // 0x18063854e: cmp r13, rax
    *(bytes<0>*)<sym> = t449;

    // 0x180638569: mov qword ptr [r15 + r10], r14
    *(uint8_t*)0x7fff001fed57 = t450;
    *(uint8_t*)0x7fff001fed56 = t451;
    *(uint8_t*)0x7fff001fed55 = t452;
    *(uint8_t*)0x7fff001fed54 = t453;
    *(uint8_t*)0x7fff001fed53 = t454;
    *(uint8_t*)0x7fff001fed52 = t455;
    *(uint8_t*)0x7fff001fed51 = t456;
    *(uint64_t*)0x7fff001fed50 = v5879;

    // 0x18063856d: or ebx, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x18063856f: cmp rax, r12
    *(bytes<0>*)<sym> = t458;

    // 0x18063857d: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t459;
    *(uint8_t*)0x7fff001fee46 = t460;
    *(uint8_t*)0x7fff001fee45 = t461;
    *(uint8_t*)0x7fff001fee44 = t462;
    *(uint8_t*)0x7fff001fee43 = t463;
    *(uint8_t*)0x7fff001fee42 = t464;
    *(uint8_t*)0x7fff001fee41 = t465;
    *(uint64_t*)0x7fff001fee40 = v5910;

    // 0x180638585: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t466;
    *(uint8_t*)0x7fff001feebe = t467;
    *(uint8_t*)0x7fff001feebd = t468;
    *(uint8_t*)0x7fff001feebc = t469;
    *(uint8_t*)0x7fff001feebb = t470;
    *(uint8_t*)0x7fff001feeba = t471;
    *(uint8_t*)0x7fff001feeb9 = t472;
    *(uint64_t*)0x7fff001feeb8 = v5925;

    // 0x18063858a: adc esi, 0
    *(bytes<0>*)<sym> = t473;

    // 0x18063858d: sub esi, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x18063858f: add esi, 0x4c795629
    *(bytes<0>*)<sym> = t475;

    // 0x1806385ea: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
    *(uint64_t*)0x7fff001feec0 = v6092;

    // 0x1806385f2: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t483;
    *(uint8_t*)0x7fff001fef3e = t484;
    *(uint8_t*)0x7fff001fef3d = t485;
    *(uint8_t*)0x7fff001fef3c = t486;
    *(uint8_t*)0x7fff001fef3b = t487;
    *(uint8_t*)0x7fff001fef3a = t488;
    *(uint8_t*)0x7fff001fef39 = t489;
    *(uint64_t*)0x7fff001fef38 = v6024;

    // 0x180638664: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t490;
    *(uint8_t*)0x7fff001fefde = t491;
    *(uint8_t*)0x7fff001fefdd = t492;
    *(uint8_t*)0x7fff001fefdb = t493;
    *(uint8_t*)0x7fff001fefda = t494;
    *(uint8_t*)0x7fff001fefd9 = t495;
    *(uint64_t*)0x7fff001fefd8 = v6228;

    // 0x1803a4970: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1803a4975;

    // 0x1803a497d: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1803a4982;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t496;
    *(uint8_t*)0x7fff001feff6 = t497;
    *(uint8_t*)0x7fff001feff5 = t498;
    *(uint8_t*)0x7fff001feff4 = t499;
    *(uint8_t*)0x7fff001feff3 = t500;
    *(uint8_t*)0x7fff001feff2 = t501;
    *(uint8_t*)0x7fff001feff1 = t502;
    *(uint64_t*)0x7fff001feff0 = v6473;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t503;
    *(uint8_t*)0x7fff001fefee = t504;
    *(uint8_t*)0x7fff001fefed = t505;
    *(uint8_t*)0x7fff001fefec = t506;
    *(uint8_t*)0x7fff001fefeb = t507;
    *(uint8_t*)0x7fff001fefea = t508;
    *(uint8_t*)0x7fff001fefe9 = t509;
    *(uint64_t*)0x7fff001fefe8 = v6477;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = t510;
    *(uint8_t*)0x7fff001fefe6 = t511;
    *(uint8_t*)0x7fff001fefe5 = t512;
    *(uint8_t*)0x7fff001fefe4 = t513;
    *(uint8_t*)0x7fff001fefe3 = t514;
    *(uint8_t*)0x7fff001fefe2 = t515;
    *(uint8_t*)0x7fff001fefe1 = t516;
    *(uint64_t*)0x7fff001fefe0 = v6487;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdb = t520;
    *(uint8_t*)0x7fff001fefda = t521;
    *(uint8_t*)0x7fff001fefd9 = t522;
    *(uint64_t*)0x7fff001fefd8 = v6493;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t523;
    *(uint8_t*)0x7fff001fefd6 = t524;
    *(uint8_t*)0x7fff001fefd5 = t525;
    *(uint8_t*)0x7fff001fefd4 = t526;
    *(uint8_t*)0x7fff001fefd3 = t527;
    *(uint8_t*)0x7fff001fefd2 = t528;
    *(uint8_t*)0x7fff001fefd1 = t529;
    *(uint64_t*)0x7fff001fefd0 = v6451;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t530;
    *(uint8_t*)0x7fff001fefce = t531;
    *(uint8_t*)0x7fff001fefcd = t532;
    *(uint8_t*)0x7fff001fefcc = t533;
    *(uint8_t*)0x7fff001fefcb = t534;
    *(uint8_t*)0x7fff001fefca = t535;
    *(uint8_t*)0x7fff001fefc9 = t536;
    *(uint64_t*)0x7fff001fefc8 = v6485;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;
```
