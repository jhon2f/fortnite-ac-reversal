# Devirtualized pseudocode — chain bdll_180402d73

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180402d73` |
| seed | `0xf44285ace98e3f4f` |
| insns_emulated | `3433` |
| expected_insns | `718` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b06` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 747 |
| raw mem_writes | 6246 |
| stmts after lifting | 1893 |
| constant-only writes before fold | 1032 |
| constant-only writes after fold  | 1032 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 516 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b08
```

## CSE common sub-expressions

```
    t1 = (v2822 + v2805)
    t2 = (v2925 - v2915)
    t3 = (v2937 + v2929)
    t4 = (v2959 - v2927)
    t5 = (v2971 + v2961)
    t6 = (v2986 + v2978)
    t7 = (v3000 + v2961)
    t8 = (v3015 + v3007)
    t9 = (v3539 ^ v3537)
   t10 = (v3543 * v3537)
   t11 = (v3554 >> 0x3c)
   t12 = (v3563 >> 0x20)
   t13 = (v3565 >> (zext<64>(extract<7:0>(v3556)) & 0x3f))
   t14 = (v3572 ^ v3550)
   t15 = (v3588 ^ v3586)
   t16 = (v3590 * v3586)
   t17 = (v3601 >> 0x3c)
   t18 = (v3610 >> 0x20)
   t19 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t20 = (v3579 * v3537)
   t21 = (v3619 ^ v3597)
   t22 = (v3630 * v3586)
   t23 = (v3637 ^ v3626)
   t24 = (v3650 ^ v3648)
   t25 = (v3652 * v3648)
   t26 = (v3663 >> 0x3c)
   t27 = (v3672 >> 0x20)
   t28 = (v3674 >> (zext<64>(extract<7:0>(v3665)) & 0x3f))
   t29 = (v3688 ^ v3641)
   t30 = (v3681 ^ v3659)
   t31 = (v3697 * v3648)
   t32 = (v3704 ^ v3626)
   t33 = (v3715 ^ v3708)
   t34 = (v3717 | v3690)
   t35 = concat(extract<63:8>(v3776), ((v3781 == 1) ? 0x1 : 0x0))
   t36 = (v3787 ^ v3785)
   t37 = (v3802 * v3785)
   t38 = (v3813 >> 0x3c)
   t39 = (v3822 >> 0x20)
   t40 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t41 = (v3831 ^ v3809)
   t42 = (v3838 * v3785)
   t43 = concat(0x0, (0x1 & ((v3781 == 1) ? 0x1 : 0x0)))
   t44 = (v3845 ^ v3626)
   t45 = concat(0x0, ((v3871 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3878)
   t47 = zext<?>(v3881)
   t48 = (v3904 ^ v3902)
   t49 = (v3906 * v3902)
   t50 = (v3917 >> 0x3c)
   t51 = (v3926 >> 0x20)
   t52 = (v3928 >> (zext<64>(extract<7:0>(v3919)) & 0x3f))
   t53 = (v3935 ^ v3913)
   t54 = (v3942 * v3902)
   t55 = (v3949 ^ v3626)
   t56 = (v3979 - v3971)
   t57 = (v3989 + v3981)
   t58 = (v3991 * v3889)
   t59 = (v4003 + v3971)
   t60 = (v4224 - v4053)
   t61 = concat(extract<63:8>(v4053), 0x0)
   t62 = (v4575 - v4234)
   t63 = (v4588 - v4596)
   t64 = (v4646 + v4598)
   t65 = (v4825 + v4234)
   t66 = (v4835 - v4827)
   t67 = (v4998 | v4989)
   t68 = (v5005 * v4974)
   t69 = (v5097 - v4234)
   t70 = (v5099 - v4236)
   t71 = (v5131 + v5123)
   t72 = (v4827 + v4311)
   t73 = (v5157 + v5149)
   t74 = zext<?>(v5224)
   t75 = zext<?>(v5227)
   t76 = (v5249 - v5228)
   t77 = (v5338 ^ v2792)
   t78 = (v5347 - v5340)
   t79 = (v5391 - v5384)
   t80 = (v5401 + v5393)
   t81 = (v5442 >> 0x9)
   t82 = (v5470 - v5444)
   t83 = (v5505 * v5012)
   t84 = (v5512 + v4976)
   t85 = (v5012 * v5524)
   t86 = (v5526 + v5022)
   t87 = (v5563 * v5222)
   t88 = (v4989 * v5222)
   t89 = (v5577 * v5575)
   t90 = (v5579 + v5565)
   t91 = (v5569 * v5561)
   t92 = (v5595 * v5222)
   t93 = (v5573 * v5575)
   t94 = (v5597 + v5591)
   t95 = (v5444 + v5605)
   t96 = (v5591 - v5623)
   t97 = (v5627 + v5601)
   t98 = (v5651 - v5623)
   t99 = (v5659 - v5623)
  t100 = (v5623 + v5583)
  t101 = (v5792 * v5800)
  t102 = (v5782 - v5802)
  t103 = (v5814 + v5806)
  t104 = (v5830 | v5800)
  t105 = (v5837 | v3346)
  t106 = (v5844 | v3259)
  t107 = (v5851 | v3450)
  t108 = (v5881 * v5874)
  t109 = (v5887 + v5883)
  t110 = (v5960 - v5952)
  t111 = (v5970 + v5962)
  t112 = (v5972 * v5800)
  t113 = (v5980 + v5952)
  t114 = (v5992 - v5984)
  t115 = (v6002 + v5994)
  t116 = (v5090 - v5984)
  t117 = (v6040 - v6024)
  t118 = (v6064 + v6056)
  t119 = (v6024 + v4311)
  t120 = (v6090 + v6082)
  t121 = (v5806 - v5826)
  t122 = (v5772 + v6131)
  t123 = (v6159 + v6151)
  t124 = (v6181 + v6173)
  t125 = (v6203 + v5802)
  t126 = (v6211 + v5826)
  t127 = (v6251 + v6243)
  t128 = (v6253 + v5182)
  t129 = (v6471 * v6469)
  t130 = (v6477 >> 0x20)
  t131 = (v6486 >> 0x3c)
  t132 = zext<?>(v6497)
  t133 = (v6495 >> (zext<64>(extract<7:0>(v6488)) & 0x3f))
  t134 = (v6500 ^ v6473)
  t135 = (v6507 * v6469)
  t136 = (v6514 ^ v6467)
  t137 = (v6465 << 0x9)
  t138 = (v6525 | v6301)
  t139 = zext<?>(v6540)
  t140 = (v6479 >> (zext<64>(extract<7:0>(v6488)) & 0x3f))
  t141 = (v6473 ^ v6543)
  t142 = (v6550 * v6469)
  t143 = (v6557 ^ v6467)
  t144 = (v6568 * v6518)
  t145 = -(v6570)
  t146 = (v6586 * v6518)
  t147 = -(v6588)
  t148 = (v6604 * v6518)
  t149 = -(v6606)
  t150 = (v6622 * v6518)
  t151 = -(v6624)
  t152 = (v6640 * v6561)
  t153 = (v6646 ^ v6467)
  t154 = (v6648 ^ v6642)
  t155 = (v6662 * v6518)
  t156 = (v6668 - v6664)
  t157 = extract<63:56>(v2059)
  t158 = extract<55:48>(v2059)
  t159 = extract<47:40>(v2059)
  t160 = extract<39:32>(v2059)
  t161 = extract<31:24>(v2059)
  t162 = extract<23:16>(v2059)
  t163 = extract<15:8>(v2059)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2049)
  t186 = extract<55:48>(v2049)
  t187 = extract<47:40>(v2049)
  t188 = extract<39:32>(v2049)
  t189 = extract<31:24>(v2049)
  t190 = extract<23:16>(v2049)
  t191 = extract<15:8>(v2049)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2051)
  t207 = extract<55:48>(v2051)
  t208 = extract<47:40>(v2051)
  t209 = extract<39:32>(v2051)
  t210 = extract<31:24>(v2051)
  t211 = extract<23:16>(v2051)
  t212 = extract<15:8>(v2051)
  t213 = extract<63:56>(v2247)
  t214 = extract<55:48>(v2247)
  t215 = extract<47:40>(v2247)
  t216 = extract<39:32>(v2247)
  t217 = extract<31:24>(v2247)
  t218 = extract<23:16>(v2247)
  t219 = extract<15:8>(v2247)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2792)
  t242 = extract<55:48>(v2792)
  t243 = extract<47:40>(v2792)
  t244 = extract<39:32>(v2792)
  t245 = extract<31:24>(v2792)
  t246 = extract<23:16>(v2792)
  t247 = extract<15:8>(v2792)
  t248 = extract<63:56>(v2805)
  t249 = extract<55:48>(v2805)
  t250 = extract<47:40>(v2805)
  t251 = extract<39:32>(v2805)
  t252 = extract<31:24>(v2805)
  t253 = extract<23:16>(v2805)
  t254 = extract<15:8>(v2805)
  t255 = extract<63:56>(v3541)
  t256 = extract<55:48>(v3541)
  t257 = extract<47:40>(v3541)
  t258 = extract<39:32>(v3541)
  t259 = extract<31:24>(v3541)
  t260 = extract<23:16>(v3541)
  t261 = extract<15:8>(v3541)
  t262 = (v3856 - v3863)
  t263 = (0x1 & ((v3781 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v3877)
  t265 = (extract<31:0>(v3875) & v3878)
  t266 = extract<63:56>(v3882)
  t267 = extract<55:48>(v3882)
  t268 = extract<47:40>(v3882)
  t269 = extract<39:32>(v3882)
  t270 = extract<31:24>(v3881)
  t271 = extract<23:16>(v3881)
  t272 = extract<15:8>(v3881)
  t273 = extract<63:56>(v3953)
  t274 = extract<55:48>(v3953)
  t275 = extract<47:40>(v3953)
  t276 = extract<39:32>(v3953)
  t277 = extract<31:24>(v3953)
  t278 = extract<23:16>(v3953)
  t279 = extract<15:8>(v3953)
  t280 = extract<63:56>(v4236)
  t281 = extract<55:48>(v4236)
  t282 = extract<47:40>(v4236)
  t283 = extract<39:32>(v4236)
  t284 = extract<31:24>(v4236)
  t285 = extract<23:16>(v4236)
  t286 = extract<15:8>(v4236)
  t287 = extract<63:56>(v4326)
  t288 = extract<55:48>(v4326)
  t289 = extract<47:40>(v4326)
  t290 = extract<39:32>(v4326)
  t291 = extract<31:24>(v4326)
  t292 = extract<23:16>(v4326)
  t293 = extract<15:8>(v4326)
  t294 = extract<63:56>(v4352)
  t295 = extract<55:48>(v4352)
  t296 = extract<47:40>(v4352)
  t297 = extract<39:32>(v4352)
  t298 = extract<31:24>(v4352)
  t299 = extract<23:16>(v4352)
  t300 = extract<15:8>(v4352)
  t301 = extract<63:56>(v4365)
  t302 = extract<55:48>(v4365)
  t303 = extract<47:40>(v4365)
  t304 = extract<39:32>(v4365)
  t305 = extract<31:24>(v4365)
  t306 = extract<23:16>(v4365)
  t307 = extract<15:8>(v4365)
  t308 = extract<63:56>(v4378)
  t309 = extract<55:48>(v4378)
  t310 = extract<47:40>(v4378)
  t311 = extract<39:32>(v4378)
  t312 = extract<31:24>(v4378)
  t313 = extract<23:16>(v4378)
  t314 = extract<15:8>(v4378)
  t315 = extract<63:56>(v4324)
  t316 = extract<55:48>(v4324)
  t317 = extract<47:40>(v4324)
  t318 = extract<39:32>(v4324)
  t319 = extract<31:24>(v4324)
  t320 = extract<23:16>(v4324)
  t321 = extract<15:8>(v4324)
  t322 = extract<63:56>(v4234)
  t323 = extract<55:48>(v4234)
  t324 = extract<47:40>(v4234)
  t325 = extract<39:32>(v4234)
  t326 = extract<31:24>(v4234)
  t327 = extract<23:16>(v4234)
  t328 = extract<15:8>(v4234)
  t329 = extract<63:56>(v5182)
  t330 = extract<55:48>(v5182)
  t331 = extract<47:40>(v5182)
  t332 = extract<39:32>(v5182)
  t333 = extract<31:24>(v5182)
  t334 = extract<23:16>(v5182)
  t335 = extract<15:8>(v5182)
  t336 = extract<31:0>(v5222)
  t337 = (v5224 & 0x1ff)
  t338 = extract<63:56>(v5190)
  t339 = extract<55:48>(v5190)
  t340 = extract<47:40>(v5190)
  t341 = extract<39:32>(v5190)
  t342 = extract<31:24>(v5190)
  t343 = extract<23:16>(v5190)
  t344 = extract<15:8>(v5190)
  t345 = extract<63:56>(v5306)
  t346 = extract<55:48>(v5306)
  t347 = extract<47:40>(v5306)
  t348 = extract<39:32>(v5306)
  t349 = extract<31:24>(v5227)
  t350 = extract<23:16>(v5227)
  t351 = extract<15:8>(v5227)
  t352 = extract<63:56>(v5361)
  t353 = extract<55:48>(v5361)
  t354 = extract<47:40>(v5361)
  t355 = extract<39:32>(v5361)
  t356 = extract<31:24>(v5361)
  t357 = extract<23:16>(v5361)
  t358 = extract<15:8>(v5361)
  t359 = extract<63:56>(v5484)
  t360 = extract<55:48>(v5484)
  t361 = extract<47:40>(v5484)
  t362 = extract<39:32>(v5484)
  t363 = extract<31:24>(v5484)
  t364 = extract<23:16>(v5484)
  t365 = extract<15:8>(v5484)
  t366 = extract<63:56>(v5542)
  t367 = extract<55:48>(v5542)
  t368 = extract<47:40>(v5542)
  t369 = extract<39:32>(v5542)
  t370 = extract<31:24>(v5542)
  t371 = extract<23:16>(v5542)
  t372 = extract<15:8>(v5542)
  t373 = extract<63:56>(v5743)
  t374 = extract<55:48>(v5743)
  t375 = extract<47:40>(v5743)
  t376 = extract<39:32>(v5743)
  t377 = extract<31:24>(v5743)
  t378 = extract<23:16>(v5743)
  t379 = extract<15:8>(v5743)
  t380 = extract<63:56>(v6106)
  t381 = extract<55:48>(v6106)
  t382 = extract<47:40>(v6106)
  t383 = extract<39:32>(v6106)
  t384 = extract<31:24>(v6106)
  t385 = extract<23:16>(v6106)
  t386 = extract<15:8>(v6106)
  t387 = extract<63:56>(v6317)
  t388 = extract<55:48>(v6317)
  t389 = extract<47:40>(v6317)
  t390 = extract<39:32>(v6317)
  t391 = extract<31:24>(v6317)
  t392 = extract<23:16>(v6317)
  t393 = extract<15:8>(v6317)
  t394 = extract<63:56>(v6321)
  t395 = extract<55:48>(v6321)
  t396 = extract<47:40>(v6321)
  t397 = extract<39:32>(v6321)
  t398 = extract<31:24>(v6321)
  t399 = extract<23:16>(v6321)
  t400 = extract<15:8>(v6321)
  t401 = extract<63:56>(v6341)
  t402 = extract<55:48>(v6341)
  t403 = extract<47:40>(v6341)
  t404 = extract<39:32>(v6341)
  t405 = extract<31:24>(v6341)
  t406 = extract<23:16>(v6341)
  t407 = extract<15:8>(v6341)
  t408 = extract<63:56>(v6331)
  t409 = extract<55:48>(v6331)
  t410 = extract<47:40>(v6331)
  t411 = extract<39:32>(v6331)
  t412 = extract<31:24>(v6331)
  t413 = extract<23:16>(v6331)
  t414 = extract<15:8>(v6331)
  t415 = extract<63:56>(v6337)
  t416 = extract<55:48>(v6337)
  t417 = extract<47:40>(v6337)
  t418 = extract<39:32>(v6337)
  t419 = extract<31:24>(v6337)
  t420 = extract<23:16>(v6337)
  t421 = extract<15:8>(v6337)
  t422 = extract<63:56>(v6295)
  t423 = extract<55:48>(v6295)
  t424 = extract<47:40>(v6295)
  t425 = extract<39:32>(v6295)
  t426 = extract<31:24>(v6295)
  t427 = extract<23:16>(v6295)
  t428 = extract<15:8>(v6295)
  t429 = extract<63:56>(v6329)
  t430 = extract<55:48>(v6329)
  t431 = extract<47:40>(v6329)
  t432 = extract<39:32>(v6329)
  t433 = extract<31:24>(v6329)
  t434 = extract<23:16>(v6329)
  t435 = extract<15:8>(v6329)
  t436 = extract<31:0>(v6488)
  t437 = extract<7:0>(v6664)
  t438 = (0x2 * extract<7:0>(v6664))
  t439 = (0x3 * extract<7:0>(v6664))
  t440 = (0x4 * extract<7:0>(v6664))
  t441 = (0x5 * extract<7:0>(v6664))
  t442 = (0x6 * extract<7:0>(v6664))
  t443 = (0x7 * extract<7:0>(v6664))
  t444 = (0x8 * extract<7:0>(v6664))
  t445 = (0x9 * extract<7:0>(v6664))
  t446 = (0xa * extract<7:0>(v6664))
  t447 = (0xb * extract<7:0>(v6664))
  t448 = (0xc * extract<7:0>(v6664))
  t449 = (0xd * extract<7:0>(v6664))
  t450 = (0xe * extract<7:0>(v6664))
  t451 = (0xf * extract<7:0>(v6664))
  t452 = (0x10 * extract<7:0>(v6664))
  t453 = (0x11 * extract<7:0>(v6664))
  t454 = (0x12 * extract<7:0>(v6664))
  t455 = (0x13 * extract<7:0>(v6664))
  t456 = (0x14 * extract<7:0>(v6664))
  t457 = (0x15 * extract<7:0>(v6664))
  t458 = (0x16 * extract<7:0>(v6664))
  t459 = (0x17 * extract<7:0>(v6664))
  t460 = (0x18 * extract<7:0>(v6664))
  t461 = (0x19 * extract<7:0>(v6664))
  t462 = (0x1a * extract<7:0>(v6664))
  t463 = (0x1b * extract<7:0>(v6664))
  t464 = (0x1c * extract<7:0>(v6664))
  t465 = (0x1d * extract<7:0>(v6664))
  t466 = (0x1e * extract<7:0>(v6664))
  t467 = (0x1f * extract<7:0>(v6664))
  t468 = (0x20 * extract<7:0>(v6664))
  t469 = (0x21 * extract<7:0>(v6664))
  t470 = (0x22 * extract<7:0>(v6664))
  t471 = (0x23 * extract<7:0>(v6664))
  t472 = (0x24 * extract<7:0>(v6664))
  t473 = (0x25 * extract<7:0>(v6664))
  t474 = (0x26 * extract<7:0>(v6664))
  t475 = (0x27 * extract<7:0>(v6664))
  t476 = (0x28 * extract<7:0>(v6664))
  t477 = (0x29 * extract<7:0>(v6664))
  t478 = (0x2a * extract<7:0>(v6664))
  t479 = (0x2b * extract<7:0>(v6664))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812f67e0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18107f6d6: mov rbp, rsp
    rbp = v2770;

    // 0x18107f6e0: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x18107f6ef: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18107f6fe: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18107f727: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18107f75c: mov rsi, r9
    rsi = v2893;

    // 0x18107f75f: or rsi, r14
    rsi = v2846;

    // 0x18107f762: add rcx, rdi
    rcx = t1;

    // 0x18107f76c: mov rdi, rdx
    rdi = v2923;

    // 0x18107f76f: mov r9, rdx
    r9 = v2923;

    // 0x18107f772: sub rdi, rcx
    rdi = t2;

    // 0x18107f77f: add rdx, rdi
    rdx = t3;

    // 0x18107f786: add rdx, rcx
    rdx = v2915;

    // 0x18107f789: mov rcx, r8
    rcx = v2792;

    // 0x18107f78c: sub rcx, r9
    rcx = t4;

    // 0x18107f79c: add rsi, rcx
    rsi = t5;

    // 0x18107f7a9: add rdi, rsi
    rdi = t6;

    // 0x18107f7ac: mov r13, rdi
    r13 = v2988;

    // 0x18107f7bc: add rdi, rcx
    rdi = t7;

    // 0x18107f7c9: add rsi, rdi
    rsi = t8;

    // 0x18107f7d6: mov r9, rax
    r9 = v2848;

    // 0x18107f7d9: xor r9, rdi
    r9 = v3025;

    // 0x18107f7e0: mov rcx, r9
    rcx = v3036;

    // 0x18107f7e7: mov rbx, r9
    rbx = v3036;

    // 0x18107f7fb: mov r11, rax
    r11 = v2848;

    // 0x18107f7fe: xor r11, r10
    r11 = v3065;

    // 0x18107f805: mov rcx, r11
    rcx = v3076;

    // 0x18107f80c: mov r8, r11
    r8 = v3076;

    // 0x18107f82e: mov r9, rax
    r9 = v2848;

    // 0x18107f831: xor r9, rdi
    r9 = v3127;

    // 0x18107f838: mov rcx, r9
    rcx = v3138;

    // 0x18107f83f: mov r10, r9
    r10 = v3138;

    // 0x18107f89d: mov r11, rax
    r11 = v2848;

    // 0x18107f8a0: xor r11, r10
    r11 = v3272;

    // 0x18107f8a7: mov rcx, r11
    rcx = v3283;

    // 0x18107f8ae: mov rbx, r11
    rbx = v3283;

    // 0x18107f8ef: mov r10, rax
    r10 = v2848;

    // 0x18107f8f2: xor r10, r9
    r10 = v3375;

    // 0x18107f8f9: mov rcx, r10
    rcx = v3386;

    // 0x18107f900: mov r11, r10
    r11 = v3386;

    // 0x18107f961: mov r13, r15
    r13 = v2818;

    // 0x18107f96b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18107f97d: mov r10, rcx
    r10 = v3535;

    // 0x18107f980: mov r15, rcx
    r15 = v3535;

    // 0x18107f983: xor r10, r9
    r10 = t9;

    // 0x18107f986: imul r10, r9
    r10 = t10;

    // 0x18107f98a: mov rcx, r10
    rcx = v3550;

    // 0x18107f98d: shr rcx, 0x3c
    rcx = t11;

    // 0x18107f991: mov r8, r10
    r8 = v3550;

    // 0x18107f994: shr r8, 0x20
    r8 = t12;

    // 0x18107f998: shr r8, cl
    r8 = t13;

    // 0x18107f99b: xor r8, r10
    r8 = t14;

    // 0x18107f9a8: mov r14, r15
    r14 = v3541;

    // 0x18107f9ab: xor r14, r11
    r14 = t15;

    // 0x18107f9ae: imul r14, r11
    r14 = t16;

    // 0x18107f9b2: mov rcx, r14
    rcx = v3597;

    // 0x18107f9b5: shr rcx, 0x3c
    rcx = t17;

    // 0x18107f9b9: mov r10, r14
    r10 = v3597;

    // 0x18107f9bc: shr r10, 0x20
    r10 = t18;

    // 0x18107f9c0: shr r10, cl
    r10 = t19;

    // 0x18107f9c3: imul r8, r9
    r8 = t20;

    // 0x18107f9c7: xor r10, r14
    r10 = t21;

    // 0x18107f9ca: imul r10, r11
    r10 = t22;

    // 0x18107f9ce: xor r10, r8
    r10 = t23;

    // 0x18107f9db: mov r11, r15
    r11 = v3541;

    // 0x18107f9de: xor r11, r9
    r11 = t24;

    // 0x18107f9e1: imul r11, r9
    r11 = t25;

    // 0x18107f9e5: mov rcx, r11
    rcx = v3659;

    // 0x18107f9e8: shr rcx, 0x3c
    rcx = t26;

    // 0x18107f9ec: mov r14, r11
    r14 = v3659;

    // 0x18107f9ef: shr r14, 0x20
    r14 = t27;

    // 0x18107f9f3: shr r14, cl
    r14 = t28;

    // 0x18107fa00: xor rcx, r10
    rcx = t29;

    // 0x18107fa03: xor r14, r11
    r14 = t30;

    // 0x18107fa06: imul r14, r9
    r14 = t31;

    // 0x18107fa0a: xor r14, r8
    r14 = t32;

    // 0x18107fa17: xor r10, r14
    r10 = t33;

    // 0x18107fa3c: sub r9, rdi
    r9 = v3762;

    // 0x18107fa3f: imul r9, r11
    r9 = v3764;

    // 0x18107fa43: or r10, rcx
    r10 = t34;

    // 0x18107fa46: sete r10b
    r10 = t35;

    // 0x18107fa54: mov r14, r15
    r14 = v3541;

    // 0x18107fa57: mov r13, r15
    r13 = v3541;

    // 0x18107fa61: xor r14, r11
    r14 = t36;

    // 0x18107fa64: imul r14, r11
    r14 = t37;

    // 0x18107fa68: mov rcx, r14
    rcx = v3809;

    // 0x18107fa6b: shr rcx, 0x3c
    rcx = t38;

    // 0x18107fa6f: mov r15, r14
    r15 = v3809;

    // 0x18107fa72: shr r15, 0x20
    r15 = t39;

    // 0x18107fa76: shr r15, cl
    r15 = t40;

    // 0x18107fa79: xor r15, r14
    r15 = t41;

    // 0x18107fa7c: imul r15, r11
    r15 = t42;

    // 0x18107fa80: and bl, r10b
    rbx = t43;

    // 0x18107fa83: xor r15, r8
    r15 = t44;

    // 0x18107fa99: sete r10b
    r10 = t45;

    // 0x18107fa9d: movzx ecx, bl
    rcx = t46;

    // 0x18107faa0: and r10d, ecx
    r10 = t47;

    // 0x18107faa3: mov r14, r10
    r14 = v3882;

    // 0x18107fab4: mov r11, r13
    r11 = v3789;

    // 0x18107fab7: xor r11, r10
    r11 = t48;

    // 0x18107faba: imul r11, r10
    r11 = t49;

    // 0x18107fabe: mov rcx, r11
    rcx = v3913;

    // 0x18107fac1: shr rcx, 0x3c
    rcx = t50;

    // 0x18107fac5: mov rbx, r11
    rbx = v3913;

    // 0x18107fac8: shr rbx, 0x20
    rbx = t51;

    // 0x18107facc: shr rbx, cl
    rbx = t52;

    // 0x18107facf: xor rbx, r11
    rbx = t53;

    // 0x18107fad2: imul rbx, r10
    rbx = t54;

    // 0x18107fad6: xor rbx, r8
    rbx = t55;

    // 0x18107fae0: add r9, rdi
    r9 = v3772;

    // 0x18107fae3: mov rcx, rbx
    rcx = v3953;

    // 0x18107fae6: sub rcx, r9
    rcx = t56;

    // 0x18107faf3: add rdi, rcx
    rdi = t57;

    // 0x18107faf6: imul rdi, r14
    rdi = t58;

    // 0x18107fafa: mov r11, rdi
    r11 = v3999;

    // 0x18107fb07: mov r10, rax
    r10 = v2848;

    // 0x18107fb0a: xor r10, rdi
    r10 = v4005;

    // 0x18107fb11: mov rcx, r10
    rcx = v4016;

    // 0x18107fb18: mov r8, r10
    r8 = v4016;

    // 0x18107fb22: add r11, r9
    r11 = t59;

    // 0x18107fb25: mov rbx, r11
    rbx = v4045;

    // 0x18107fb39: mov r10, rax
    r10 = v2848;

    // 0x18107fb3c: xor r10, r9
    r10 = v4066;

    // 0x18107fb43: mov rcx, r10
    rcx = v4077;

    // 0x18107fb4a: mov rdi, r10
    rdi = v4077;

    // 0x18107fb75: mov r10, rax
    r10 = v2848;

    // 0x18107fb78: mov r14, rax
    r14 = v2848;

    // 0x18107fb7b: xor r10, r8
    r10 = v4133;

    // 0x18107fb82: mov rcx, r10
    rcx = v4146;

    // 0x18107fb89: mov r11, r10
    r11 = v4146;

    // 0x18107fbaa: mov rax, qword ptr [rbp - 0x28]
    rax = v3726;

    // 0x18107fbc3: sub r8, rbx
    r8 = t60;

    // 0x18107fbc6: mov r13, rbx
    r13 = v4053;

    // 0x18107fbc9: imul r8, rax
    r8 = v4226;

    // 0x18107fbd4: sete bl
    rbx = t61;

    // 0x18107fbe1: mov r9, r14
    r9 = v4137;

    // 0x18107fbeb: xor r9, r8
    r9 = v4260;

    // 0x18107fbf2: mov rcx, r9
    rcx = v4282;

    // 0x18107fbf9: mov r10, r9
    r10 = v4282;

    // 0x18107fc03: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18107fc0b: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18107fc10: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18107fc19: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18107fc25: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18107fc31: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18107fc40: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18107fc8e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3189;

    // 0x18107fca8: mov r8, rax
    r8 = v4491;

    // 0x18107fcb8: mov rsi, r14
    rsi = v4137;

    // 0x18107fcbb: xor rsi, rdx
    rsi = v4497;

    // 0x18107fcc2: mov rcx, rsi
    rcx = v4508;

    // 0x18107fcc9: mov r9, rsi
    r9 = v4508;

    // 0x18107fcd6: mov r14, r8
    r14 = v4537;

    // 0x18107fce7: mov rax, r9
    rax = v4557;

    // 0x18107fcee: sub rax, r13
    rax = t62;

    // 0x18107fcf1: mov r9, qword ptr [rbp - 0x18]
    r9 = v4236;

    // 0x18107fcf5: sub rax, r9
    rax = t63;

    // 0x18107fd02: mov rdi, r12
    rdi = v4489;

    // 0x18107fd05: xor rdi, rdx
    rdi = v4606;

    // 0x18107fd0c: mov rcx, rdi
    rcx = v4617;

    // 0x18107fd13: mov rsi, rdi
    rsi = v4617;

    // 0x18107fd27: add rbx, rax
    rbx = t64;

    // 0x18107fd3b: mov rdx, r12
    rdx = v4489;

    // 0x18107fd3e: xor rdx, rax
    rdx = v4667;

    // 0x18107fd45: mov rcx, rdx
    rcx = v4678;

    // 0x18107fd4c: mov r10, rdx
    r10 = v4678;

    // 0x18107fd77: mov rsi, r12
    rsi = v4489;

    // 0x18107fd7a: xor rsi, rax
    rsi = v4734;

    // 0x18107fd81: mov rcx, rsi
    rcx = v4745;

    // 0x18107fd88: mov r8, rsi
    r8 = v4745;

    // 0x18107fdad: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2818;

    // 0x18107fdb5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2846;

    // 0x18107fdbc: lea r8, [r9 + rbx]
    r8 = v4596;

    // 0x18107fdc0: add r8, r13
    r8 = t65;

    // 0x18107fdcd: sub r11, r8
    r11 = t66;

    // 0x18107fdef: mov r15, r12
    r15 = v4489;

    // 0x18107fdf2: xor r15, rsi
    r15 = v4878;

    // 0x18107fdf9: mov rcx, r15
    rcx = v4889;

    // 0x18107fe00: mov r9, r15
    r9 = v4889;

    // 0x18107fe47: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4391;

    // 0x18107fe55: or rdx, qword ptr [rbp - 0x58]
    rdx = v3882;

    // 0x18107fe59: mov rax, qword ptr [rbp - 0x28]
    rax = v4206;

    // 0x18107fe5d: or rax, r14
    rax = v4996;

    // 0x18107fe60: or rax, rdx
    rax = t67;

    // 0x18107fe63: imul rax, rcx
    rax = t68;

    // 0x18107fe75: add rcx, r12
    rcx = v5018;

    // 0x18107fe86: xor r12, rdi
    r12 = v5041;

    // 0x18107fe8d: mov rcx, r12
    rcx = v5050;

    // 0x18107fe94: mov r15, r12
    r15 = v5050;

    // 0x18107fea8: mov rcx, r15
    rcx = v5090;

    // 0x18107feab: sub rcx, qword ptr [rbp - 0x70]
    rcx = t69;

    // 0x18107feaf: sub rcx, qword ptr [rbp - 0x18]
    rcx = t70;

    // 0x18107feb3: sub rcx, rbx
    rcx = v5107;

    // 0x18107feb6: sub rcx, r11
    rcx = v5115;

    // 0x18107fec3: add r10, rcx
    r10 = t71;

    // 0x18107fec6: add r8, qword ptr [rbp - 0x50]
    r8 = t72;

    // 0x18107feca: add r8, r11
    r8 = v5141;

    // 0x18107fed7: add rcx, r8
    rcx = t73;

    // 0x18107fee2: add rcx, r10
    rcx = v5159;

    // 0x18107fee5: mov r11, rcx
    r11 = v5182;

    // 0x18107feec: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2818;

    // 0x18107fefe: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2805;

    // 0x18107ff05: mov r10d, r12d
    r10 = t74;

    // 0x18107ff08: and r10d, ecx
    r10 = t75;

    // 0x18107ff0e: or rsi, qword ptr [rbp - 0x38]
    rsi = v2893;

    // 0x18107ff12: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4326;

    // 0x18107ff16: sub rcx, r10
    rcx = t76;

    // 0x18107ff19: or r9, qword ptr [rbp - 0x10]
    r9 = v4845;

    // 0x18107ff1d: or rsi, r14
    rsi = v4544;

    // 0x18107ff24: or rsi, r9
    rsi = v5259;

    // 0x18107ff2f: add rcx, r10
    rcx = v5228;

    // 0x18107ff32: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x18107ff3d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3541;

    // 0x18107ff44: xor rcx, qword ptr [rbp - 0xd8]
    rcx = t77;

    // 0x18107ff4b: mov r10, qword ptr [rbp - 0x88]
    r10 = v4352;

    // 0x18107ff52: sub r10, rcx
    r10 = t78;

    // 0x18107ff59: add r10, rcx
    r10 = v5340;

    // 0x18107ff6a: mov r10, rbx
    r10 = v5203;

    // 0x18107ff70: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4365;

    // 0x18107ff77: sub rdi, rcx
    rdi = t79;

    // 0x18107ff84: add r11, rdi
    r11 = t80;

    // 0x18107ffa0: mov rcx, r10
    rcx = v5432;

    // 0x18107ffa3: mov r10, r12
    r10 = v5222;

    // 0x18107ffa6: shr r10, cl
    r10 = t81;

    // 0x18107ffa9: add rbx, r11
    rbx = v5413;

    // 0x18107ffb3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4378;

    // 0x18107ffba: sub rcx, r10
    rcx = t82;

    // 0x18107ffc1: add rcx, r10
    rcx = v5444;

    // 0x18107ffd8: imul rcx, rax
    rcx = t83;

    // 0x18107ffdc: add rcx, r13
    rcx = t84;

    // 0x18107ffe9: imul rax, rsi
    rax = t85;

    // 0x18107ffed: add rax, qword ptr [rbp - 0x40]
    rax = t86;

    // 0x18107fff5: add rax, rcx
    rax = v5516;

    // 0x18108000d: imul rsi, r12
    rsi = t87;

    // 0x181080011: imul rdx, r12
    rdx = t88;

    // 0x181080015: mov r11, r12
    r11 = v5222;

    // 0x181080022: mov rcx, rdx
    rcx = v5569;

    // 0x181080025: imul rcx, r9
    rcx = t89;

    // 0x181080029: add rcx, rsi
    rcx = t90;

    // 0x18108002c: imul rdx, rax
    rdx = t91;

    // 0x181080034: imul rax, r12
    rax = t92;

    // 0x181080038: imul r11, r9
    r11 = t93;

    // 0x18108003c: add rax, rdx
    rax = t94;

    // 0x18108003f: add r10, rax
    r10 = t95;

    // 0x181080042: mov r12, qword ptr [rbp - 0x28]
    r12 = v4206;

    // 0x181080046: imul r10, r12
    r10 = v5613;

    // 0x18108004a: sub rdx, r10
    rdx = t96;

    // 0x18108004d: add rdx, r11
    rdx = t97;

    // 0x18108005a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4465;

    // 0x181080065: add rsi, rax
    rsi = v5605;

    // 0x181080068: add rax, rdi
    rax = v5605;

    // 0x18108006b: sub rsi, r10
    rsi = t98;

    // 0x18108006e: sub rax, r10
    rax = t99;

    // 0x181080071: add r10, rcx
    r10 = t100;

    // 0x181080078: sub rsi, rdx
    rsi = v5667;

    // 0x18108007b: sub rax, rdx
    rax = v5675;

    // 0x18108007e: add r10, rdx
    r10 = v5683;

    // 0x181080086: sub rax, rsi
    rax = v5703;

    // 0x181080089: add r10, rsi
    r10 = v5711;

    // 0x181080091: add r10, rax
    r10 = v5731;

    // 0x18108009b: mov r14, r8
    r14 = v5314;

    // 0x1810800a8: mov r11, qword ptr [rbp - 0x60]
    r11 = v3467;

    // 0x1810800ba: lea rdi, [rdx + rcx]
    rdi = v5772;

    // 0x1810800be: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3744;

    // 0x1810800c5: imul rdi, rbx
    rdi = v5774;

    // 0x1810800d9: mov r13, qword ptr [rbp - 0x58]
    r13 = v3882;

    // 0x1810800dd: imul rsi, r13
    rsi = t101;

    // 0x1810800e1: sub rdx, rsi
    rdx = t102;

    // 0x1810800ee: add r9, rdx
    r9 = t103;

    // 0x1810800f1: mov r10, r12
    r10 = v5621;

    // 0x1810800f4: imul r9, r12
    r9 = v5816;

    // 0x1810800fb: or r10, r13
    r10 = t104;

    // 0x1810800fe: or r10, qword ptr [rbp - 0xe8]
    r10 = t105;

    // 0x181080105: or r10, qword ptr [rbp - 0xf0]
    r10 = t106;

    // 0x18108010c: or r10, qword ptr [rbp - 0xe0]
    r10 = t107;

    // 0x181080113: mov rax, qword ptr [rbp - 0x68]
    rax = v4544;

    // 0x181080117: or r10, rax
    r10 = v5858;

    // 0x18108011a: or r10, qword ptr [rbp - 0x38]
    r10 = v5867;

    // 0x181080128: imul r8, r10
    r8 = t108;

    // 0x181080136: add r10, r8
    r10 = t109;

    // 0x181080141: mov r12, r14
    r12 = v5762;

    // 0x181080155: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4339;

    // 0x181080174: sub r10, r8
    r10 = v5938;

    // 0x181080177: imul r10, rbx
    r10 = v5940;

    // 0x18108017b: add r10, r8
    r10 = v5948;

    // 0x18108017e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3953;

    // 0x181080185: sub r11, r10
    r11 = t110;

    // 0x181080192: add r8, r11
    r8 = t111;

    // 0x181080195: imul r8, r13
    r8 = t112;

    // 0x181080199: add r8, r10
    r8 = t113;

    // 0x18108019c: mov r11, qword ptr [rbp - 0x30]
    r11 = v4557;

    // 0x1810801a0: sub r11, r8
    r11 = t114;

    // 0x1810801ad: add r10, r11
    r10 = t115;

    // 0x1810801b4: sub r15, r8
    r15 = t116;

    // 0x1810801b7: add r8, r10
    r8 = v5984;

    // 0x1810801ba: sub r15, r10
    r15 = v6016;

    // 0x1810801c7: sub r10, r8
    r10 = t117;

    // 0x1810801ca: mov r13, qword ptr [rbp - 0x10]
    r13 = v4845;

    // 0x1810801d2: sub r15, r10
    r15 = v6032;

    // 0x1810801df: add r11, r15
    r11 = t118;

    // 0x1810801e2: add r8, qword ptr [rbp - 0x50]
    r8 = t119;

    // 0x1810801e6: add r8, r10
    r8 = v6074;

    // 0x1810801f3: add r10, r8
    r10 = t120;

    // 0x1810801f6: mov r15, qword ptr [rbp - 0x20]
    r15 = v4952;

    // 0x1810801fe: add r10, r11
    r10 = v6092;

    // 0x181080218: sub rdx, r9
    rdx = t121;

    // 0x18108021b: add rcx, rdx
    rcx = t122;

    // 0x181080222: sub rdx, rcx
    rdx = v6131;

    // 0x18108022f: add r10, rdx
    r10 = t123;

    // 0x181080236: sub rdx, r10
    rdx = v6151;

    // 0x181080243: add r11, rdx
    r11 = t124;

    // 0x18108024a: add r8, r14
    r8 = v5916;

    // 0x181080250: add r8, rsi
    r8 = t125;

    // 0x181080253: add r8, r9
    r8 = t126;

    // 0x181080256: add r8, rcx
    r8 = v6219;

    // 0x181080259: add r8, r10
    r8 = v6227;

    // 0x18108025c: add r8, r11
    r8 = v6235;

    // 0x181080269: add rax, r8
    rax = t127;

    // 0x18108026c: add rax, qword ptr [rbp - 0x18]
    rax = t128;

    // 0x181080277: pop rbp
    rbp = v2057;

    // 0x1803f7263: mov rsp, r12
    rsp = v5901;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5306;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5361;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5451;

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
    r9 = v5484;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5542;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5743;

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
    rax = v5897;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v6323;

    // 0x180185f4a: mov rdi, rcx
    rdi = v6309;

    // 0x180185f57: mov r15, rcx
    r15 = v6309;

    // 0x180185f5a: imul r15, r14
    r15 = t129;

    // 0x180185f5e: mov r13, r15
    r13 = v6473;

    // 0x180185f61: shr r13, 0x20
    r13 = t130;

    // 0x180185f65: mov rbx, r15
    rbx = v6473;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t131;

    // 0x180185f6c: mov r12, r13
    r12 = v6479;

    // 0x180185f6f: mov ecx, ebx
    rcx = t132;

    // 0x180185f71: shr r12, cl
    r12 = t133;

    // 0x180185f74: xor r12, r15
    r12 = t134;

    // 0x180185f77: imul r12, r14
    r12 = t135;

    // 0x180185f7b: xor r12, rdi
    r12 = t136;

    // 0x180185f7e: shl rsi, 9
    rsi = t137;

    // 0x180185f82: or rsi, r8
    rsi = t138;

    // 0x180185f97: mov ecx, ebx
    rcx = t139;

    // 0x180185f99: shr r13, cl
    r13 = t140;

    // 0x180185f9c: xor r15, r13
    r15 = t141;

    // 0x180185f9f: imul r15, r14
    r15 = t142;

    // 0x180185fa3: xor r15, rdi
    r15 = t143;

    // 0x180185fb0: imul rax, r12
    rax = t144;

    // 0x180185fbb: neg rax
    rax = t145;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t146;

    // 0x180185fd7: neg rax
    rax = t147;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t148;

    // 0x180185ff3: neg rax
    rax = t149;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t150;

    // 0x18018600f: neg rax
    rax = t151;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t152;

    // 0x18018602e: xor r8, rdi
    r8 = t153;

    // 0x180186031: xor r8, rax
    r8 = t154;

    // 0x18018603e: imul rax, r12
    rax = t155;

    // 0x180186049: sub r9, rax
    r9 = t156;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee7f = t164;
    *(uint8_t*)0x7fff001fee7e = t165;
    *(uint8_t*)0x7fff001fee7d = t166;
    *(uint8_t*)0x7fff001fee7c = t167;
    *(uint8_t*)0x7fff001fee7b = t168;
    *(uint8_t*)0x7fff001fee7a = t169;
    *(uint8_t*)0x7fff001fee79 = t170;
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
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001feebf = t178;
    *(uint8_t*)0x7fff001feebe = t179;
    *(uint8_t*)0x7fff001feebd = t180;
    *(uint8_t*)0x7fff001feebc = t181;
    *(uint8_t*)0x7fff001feebb = t182;
    *(uint8_t*)0x7fff001feeba = t183;
    *(uint8_t*)0x7fff001feeb9 = t184;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t185;
    *(uint8_t*)0x7fff001feec6 = t186;
    *(uint8_t*)0x7fff001feec5 = t187;
    *(uint8_t*)0x7fff001feec4 = t188;
    *(uint8_t*)0x7fff001feec3 = t189;
    *(uint8_t*)0x7fff001feec2 = t190;
    *(uint8_t*)0x7fff001feec1 = t191;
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
    *(uint8_t*)0x7fff001feee7 = t192;
    *(uint8_t*)0x7fff001feee6 = t193;
    *(uint8_t*)0x7fff001feee5 = t194;
    *(uint8_t*)0x7fff001feee4 = t195;
    *(uint8_t*)0x7fff001feee3 = t196;
    *(uint8_t*)0x7fff001feee2 = t197;
    *(uint8_t*)0x7fff001feee1 = t198;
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
    *(uint8_t*)0x7fff001feeff = t199;
    *(uint8_t*)0x7fff001feefe = t200;
    *(uint8_t*)0x7fff001feefd = t201;
    *(uint8_t*)0x7fff001feefc = t202;
    *(uint8_t*)0x7fff001feefb = t203;
    *(uint8_t*)0x7fff001feefa = t204;
    *(uint8_t*)0x7fff001feef9 = t205;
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
    *(uint8_t*)0x7fff001fef0f = t206;
    *(uint8_t*)0x7fff001fef0e = t207;
    *(uint8_t*)0x7fff001fef0d = t208;
    *(uint8_t*)0x7fff001fef0c = t209;
    *(uint8_t*)0x7fff001fef0b = t210;
    *(uint8_t*)0x7fff001fef0a = t211;
    *(uint8_t*)0x7fff001fef09 = t212;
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
    *(uint8_t*)0x7fff001fef37 = t213;
    *(uint8_t*)0x7fff001fef36 = t214;
    *(uint8_t*)0x7fff001fef35 = t215;
    *(uint8_t*)0x7fff001fef34 = t216;
    *(uint8_t*)0x7fff001fef33 = t217;
    *(uint8_t*)0x7fff001fef32 = t218;
    *(uint8_t*)0x7fff001fef31 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef7f = t227;
    *(uint8_t*)0x7fff001fef7e = t228;
    *(uint8_t*)0x7fff001fef7d = t229;
    *(uint8_t*)0x7fff001fef7c = t230;
    *(uint8_t*)0x7fff001fef7b = t231;
    *(uint8_t*)0x7fff001fef7a = t232;
    *(uint8_t*)0x7fff001fef79 = t233;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t234;
    *(uint8_t*)0x7fff001fefbe = t235;
    *(uint8_t*)0x7fff001fefbd = t236;
    *(uint8_t*)0x7fff001fefbc = t237;
    *(uint8_t*)0x7fff001fefbb = t238;
    *(uint8_t*)0x7fff001fefba = t239;
    *(uint8_t*)0x7fff001fefb9 = t240;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180402d8a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812f67f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812f6802: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18107f6d5: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18107f6e8: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t241;
    *(uint8_t*)0x7fff001fed5e = t242;
    *(uint8_t*)0x7fff001fed5d = t243;
    *(uint8_t*)0x7fff001fed5c = t244;
    *(uint8_t*)0x7fff001fed5b = t245;
    *(uint8_t*)0x7fff001fed5a = t246;
    *(uint8_t*)0x7fff001fed59 = t247;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x18107f6f7: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t248;
    *(uint8_t*)0x7fff001fed66 = t249;
    *(uint8_t*)0x7fff001fed65 = t250;
    *(uint8_t*)0x7fff001fed64 = t251;
    *(uint8_t*)0x7fff001fed63 = t252;
    *(uint8_t*)0x7fff001fed62 = t253;
    *(uint8_t*)0x7fff001fed61 = t254;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x18107f720: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf891c437db364ee8;

    // 0x18107f73b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x6520841c416d924;

    // 0x18107f741: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18107f751: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x6520841c416d923;

    // 0x18107f758: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2893;

    // 0x18107f850: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x18107f858: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3189;

    // 0x18107f863: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x79;
    *(uint8_t*)0x7fff001fed3e = 0x39;
    *(uint8_t*)0x7fff001fed3d = 0x2b;
    *(uint8_t*)0x7fff001fed3c = 0xe;
    *(uint8_t*)0x7fff001fed3b = 0x1e;
    *(uint8_t*)0x7fff001fed3a = 0x49;
    *(uint8_t*)0x7fff001fed39 = 0xd4;
    *(uint64_t*)0x7fff001fed38 = v3208;

    // 0x18107f88c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3259;

    // 0x18107f8d6: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3346;

    // 0x18107f921: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x210f6bd6a4c4e1c5;

    // 0x18107f928: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3450;

    // 0x18107f939: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3467;

    // 0x18107f94b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3d615ad6de78d395;

    // 0x18107f94e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18107f95e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3d615ad6de78d396;

    // 0x18107f964: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xa0;
    *(uint8_t*)0x7fff001fedee = 0xb;
    *(uint8_t*)0x7fff001feded = 0xe0;
    *(uint8_t*)0x7fff001fedec = 0xec;
    *(uint8_t*)0x7fff001fedeb = 0xfc;
    *(uint8_t*)0x7fff001fedea = 0x11;
    *(uint8_t*)0x7fff001fede9 = 0x96;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x18107fa24: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3726;

    // 0x18107fa2b: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3744;

    // 0x18107fa5a: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t255;
    *(uint8_t*)0x7fff001fed8e = t256;
    *(uint8_t*)0x7fff001fed8d = t257;
    *(uint8_t*)0x7fff001fed8c = t258;
    *(uint8_t*)0x7fff001fed8b = t259;
    *(uint8_t*)0x7fff001fed8a = t260;
    *(uint8_t*)0x7fff001fed89 = t261;
    *(uint64_t*)0x7fff001fed88 = v3541;

    // 0x18107fa90: cmp r15, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x18107fa9d: movzx ecx, bl
    *(bytes<0>*)<sym> = t263;
    *(bytes<0>*)<sym> = t264;

    // 0x18107faa0: and r10d, ecx
    *(bytes<0>*)<sym> = t265;

    // 0x18107faa6: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t266;
    *(uint8_t*)0x7fff001fedde = t267;
    *(uint8_t*)0x7fff001feddd = t268;
    *(uint8_t*)0x7fff001feddc = t269;
    *(uint8_t*)0x7fff001feddb = t270;
    *(uint8_t*)0x7fff001fedda = t271;
    *(uint8_t*)0x7fff001fedd9 = t272;
    *(uint64_t*)0x7fff001fedd8 = v3882;

    // 0x18107fad9: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t273;
    *(uint8_t*)0x7fff001fed76 = t274;
    *(uint8_t*)0x7fff001fed75 = t275;
    *(uint8_t*)0x7fff001fed74 = t276;
    *(uint8_t*)0x7fff001fed73 = t277;
    *(uint8_t*)0x7fff001fed72 = t278;
    *(uint8_t*)0x7fff001fed71 = t279;
    *(uint64_t*)0x7fff001fed70 = v3953;

    // 0x18107fbb5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4206;

    // 0x18107fbcd: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t280;
    *(uint8_t*)0x7fff001fee1e = t281;
    *(uint8_t*)0x7fff001fee1d = t282;
    *(uint8_t*)0x7fff001fee1c = t283;
    *(uint8_t*)0x7fff001fee1b = t284;
    *(uint8_t*)0x7fff001fee1a = t285;
    *(uint8_t*)0x7fff001fee19 = t286;
    *(uint64_t*)0x7fff001fee18 = v4236;

    // 0x18107fbe4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4137;

    // 0x18107fc07: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xb0;
    *(uint8_t*)0x7fff001fede6 = 0xfc;
    *(uint8_t*)0x7fff001fede5 = 0xa7;
    *(uint8_t*)0x7fff001fede4 = 0x61;
    *(uint8_t*)0x7fff001fede3 = 0x92;
    *(uint8_t*)0x7fff001fede2 = 0x71;
    *(uint8_t*)0x7fff001fede1 = 0x26;
    *(uint64_t*)0x7fff001fede0 = v4311;

    // 0x18107fc15: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t287;
    *(uint8_t*)0x7fff001fedb6 = t288;
    *(uint8_t*)0x7fff001fedb5 = t289;
    *(uint8_t*)0x7fff001fedb4 = t290;
    *(uint8_t*)0x7fff001fedb3 = t291;
    *(uint8_t*)0x7fff001fedb2 = t292;
    *(uint8_t*)0x7fff001fedb1 = t293;
    *(uint64_t*)0x7fff001fedb0 = v4326;

    // 0x18107fc1e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v4339;

    // 0x18107fc2a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t294;
    *(uint8_t*)0x7fff001fedae = t295;
    *(uint8_t*)0x7fff001fedad = t296;
    *(uint8_t*)0x7fff001fedac = t297;
    *(uint8_t*)0x7fff001fedab = t298;
    *(uint8_t*)0x7fff001fedaa = t299;
    *(uint8_t*)0x7fff001feda9 = t300;
    *(uint64_t*)0x7fff001feda8 = v4352;

    // 0x18107fc39: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v4365;

    // 0x18107fc48: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t308;
    *(uint8_t*)0x7fff001fed9e = t309;
    *(uint8_t*)0x7fff001fed9d = t310;
    *(uint8_t*)0x7fff001fed9c = t311;
    *(uint8_t*)0x7fff001fed9b = t312;
    *(uint8_t*)0x7fff001fed9a = t313;
    *(uint8_t*)0x7fff001fed99 = t314;
    *(uint64_t*)0x7fff001fed98 = v4378;

    // 0x18107fc57: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4391;

    // 0x18107fc65: mov qword ptr [r11 + rdx], rcx
    *(uint8_t*)0x47 = t315;
    *(uint8_t*)0x46 = t316;
    *(uint8_t*)0x45 = t317;
    *(uint8_t*)0x44 = t318;
    *(uint8_t*)0x43 = t319;
    *(uint8_t*)0x42 = t320;
    *(uint8_t*)0x41 = t321;
    *(uint64_t*)0x40 = v4324;

    // 0x18107fc84: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x502328d4f77b5b1b;

    // 0x18107fc96: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4465;

    // 0x18107fc9d: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x18107fce3: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xda;
    *(uint8_t*)0x7fff001fee06 = 0xae;
    *(uint8_t*)0x7fff001fee05 = 0x7c;
    *(uint8_t*)0x7fff001fee04 = 0x53;
    *(uint8_t*)0x7fff001fee03 = 0xc6;
    *(uint8_t*)0x7fff001fee02 = 0x45;
    *(uint8_t*)0x7fff001fee01 = 0x9;
    *(uint64_t*)0x7fff001fee00 = v4557;

    // 0x18107fcea: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t322;
    *(uint8_t*)0x7fff001fedc6 = t323;
    *(uint8_t*)0x7fff001fedc5 = t324;
    *(uint8_t*)0x7fff001fedc4 = t325;
    *(uint8_t*)0x7fff001fedc3 = t326;
    *(uint8_t*)0x7fff001fedc2 = t327;
    *(uint8_t*)0x7fff001fedc1 = t328;
    *(uint64_t*)0x7fff001fedc0 = v4234;

    // 0x18107fdd4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4845;

    // 0x18107fe1e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7bf25d12f261dc7c;

    // 0x18107fe78: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x48;
    *(uint8_t*)0x7fff001fedf6 = 0xaa;
    *(uint8_t*)0x7fff001fedf5 = 0x69;
    *(uint8_t*)0x7fff001fedf4 = 0x29;
    *(uint8_t*)0x7fff001fedf3 = 0x31;
    *(uint8_t*)0x7fff001fedf2 = 0x98;
    *(uint8_t*)0x7fff001fedf1 = 0x5c;
    *(uint64_t*)0x7fff001fedf0 = v5022;

    // 0x18107feda: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4952;

    // 0x18107fee8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t329;
    *(uint8_t*)0x7fff001fee1e = t330;
    *(uint8_t*)0x7fff001fee1d = t331;
    *(uint8_t*)0x7fff001fee1c = t332;
    *(uint8_t*)0x7fff001fee1b = t333;
    *(uint8_t*)0x7fff001fee1a = t334;
    *(uint8_t*)0x7fff001fee19 = t335;
    *(uint64_t*)0x7fff001fee18 = v5182;

    // 0x18107ff05: mov r10d, r12d
    *(bytes<0>*)<sym> = t336;

    // 0x18107ff08: and r10d, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x18107ff20: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4544;

    // 0x18107ff27: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5259;

    // 0x18107ff36: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t338;
    *(uint8_t*)0x7fff001fee46 = t339;
    *(uint8_t*)0x7fff001fee45 = t340;
    *(uint8_t*)0x7fff001fee44 = t341;
    *(uint8_t*)0x7fff001fee43 = t342;
    *(uint8_t*)0x7fff001fee42 = t343;
    *(uint8_t*)0x7fff001fee41 = t344;
    *(uint64_t*)0x7fff001fee40 = v5190;

    // 0x18107ff39: mov qword ptr [r8 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t345;
    *(uint8_t*)0x7fff001fee7e = t346;
    *(uint8_t*)0x7fff001fee7d = t347;
    *(uint8_t*)0x7fff001fee7c = t348;
    *(uint8_t*)0x7fff001fee7b = t349;
    *(uint8_t*)0x7fff001fee7a = t350;
    *(uint8_t*)0x7fff001fee79 = t351;
    *(uint64_t*)0x7fff001fee78 = v5306;

    // 0x18107ff5c: mov qword ptr [r8 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t352;
    *(uint8_t*)0x7fff001feebe = t353;
    *(uint8_t*)0x7fff001feebd = t354;
    *(uint8_t*)0x7fff001feebc = t355;
    *(uint8_t*)0x7fff001feebb = t356;
    *(uint8_t*)0x7fff001feeba = t357;
    *(uint8_t*)0x7fff001feeb9 = t358;
    *(uint64_t*)0x7fff001feeb8 = v5361;

    // 0x18107ffac: mov qword ptr [r8 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5451;

    // 0x18107ffc4: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t359;
    *(uint8_t*)0x7fff001fef0e = t360;
    *(uint8_t*)0x7fff001fef0d = t361;
    *(uint8_t*)0x7fff001fef0c = t362;
    *(uint8_t*)0x7fff001fef0b = t363;
    *(uint8_t*)0x7fff001fef0a = t364;
    *(uint8_t*)0x7fff001fef09 = t365;
    *(uint64_t*)0x7fff001fef08 = v5484;

    // 0x18107fff8: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t366;
    *(uint8_t*)0x7fff001fef3e = t367;
    *(uint8_t*)0x7fff001fef3d = t368;
    *(uint8_t*)0x7fff001fef3c = t369;
    *(uint8_t*)0x7fff001fef3b = t370;
    *(uint8_t*)0x7fff001fef3a = t371;
    *(uint8_t*)0x7fff001fef39 = t372;
    *(uint64_t*)0x7fff001fef38 = v5542;

    // 0x181080094: mov qword ptr [r8 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t373;
    *(uint8_t*)0x7fff001fef66 = t374;
    *(uint8_t*)0x7fff001fef65 = t375;
    *(uint8_t*)0x7fff001fef64 = t376;
    *(uint8_t*)0x7fff001fef63 = t377;
    *(uint8_t*)0x7fff001fef62 = t378;
    *(uint8_t*)0x7fff001fef61 = t379;
    *(uint64_t*)0x7fff001fef60 = v5743;

    // 0x181080144: mov qword ptr [r14 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5897;

    // 0x181080201: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t380;
    *(uint8_t*)0x7fff001fefde = t381;
    *(uint8_t*)0x7fff001fefdd = t382;
    *(uint8_t*)0x7fff001fefdc = t383;
    *(uint8_t*)0x7fff001fefdb = t384;
    *(uint8_t*)0x7fff001fefda = t385;
    *(uint8_t*)0x7fff001fefd9 = t386;
    *(uint64_t*)0x7fff001fefd8 = v6106;

    // 0x1803f7266: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1803f726b;

    // 0x1803f7273: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1803f7278;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t387;
    *(uint8_t*)0x7fff001feff6 = t388;
    *(uint8_t*)0x7fff001feff5 = t389;
    *(uint8_t*)0x7fff001feff4 = t390;
    *(uint8_t*)0x7fff001feff3 = t391;
    *(uint8_t*)0x7fff001feff2 = t392;
    *(uint8_t*)0x7fff001feff1 = t393;
    *(uint64_t*)0x7fff001feff0 = v6317;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t394;
    *(uint8_t*)0x7fff001fefee = t395;
    *(uint8_t*)0x7fff001fefed = t396;
    *(uint8_t*)0x7fff001fefec = t397;
    *(uint8_t*)0x7fff001fefeb = t398;
    *(uint8_t*)0x7fff001fefea = t399;
    *(uint8_t*)0x7fff001fefe9 = t400;
    *(uint64_t*)0x7fff001fefe8 = v6321;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t401;
    *(uint8_t*)0x7fff001fefe6 = t402;
    *(uint8_t*)0x7fff001fefe5 = t403;
    *(uint8_t*)0x7fff001fefe4 = t404;
    *(uint8_t*)0x7fff001fefe3 = t405;
    *(uint8_t*)0x7fff001fefe2 = t406;
    *(uint8_t*)0x7fff001fefe1 = t407;
    *(uint64_t*)0x7fff001fefe0 = v6341;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = t408;
    *(uint8_t*)0x7fff001fefde = t409;
    *(uint8_t*)0x7fff001fefdd = t410;
    *(uint8_t*)0x7fff001fefdc = t411;
    *(uint8_t*)0x7fff001fefdb = t412;
    *(uint8_t*)0x7fff001fefda = t413;
    *(uint8_t*)0x7fff001fefd9 = t414;
    *(uint64_t*)0x7fff001fefd8 = v6331;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t415;
    *(uint8_t*)0x7fff001fefd6 = t416;
    *(uint8_t*)0x7fff001fefd5 = t417;
    *(uint8_t*)0x7fff001fefd4 = t418;
    *(uint8_t*)0x7fff001fefd3 = t419;
    *(uint8_t*)0x7fff001fefd2 = t420;
    *(uint8_t*)0x7fff001fefd1 = t421;
    *(uint64_t*)0x7fff001fefd0 = v6337;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t422;
    *(uint8_t*)0x7fff001fefce = t423;
    *(uint8_t*)0x7fff001fefcd = t424;
    *(uint8_t*)0x7fff001fefcc = t425;
    *(uint8_t*)0x7fff001fefcb = t426;
    *(uint8_t*)0x7fff001fefca = t427;
    *(uint8_t*)0x7fff001fefc9 = t428;
    *(uint64_t*)0x7fff001fefc8 = v6295;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t429;
    *(uint8_t*)0x7fff001fefc6 = t430;
    *(uint8_t*)0x7fff001fefc5 = t431;
    *(uint8_t*)0x7fff001fefc4 = t432;
    *(uint8_t*)0x7fff001fefc3 = t433;
    *(uint8_t*)0x7fff001fefc2 = t434;
    *(uint8_t*)0x7fff001fefc1 = t435;
    *(uint64_t*)0x7fff001fefc0 = v6329;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;
```
