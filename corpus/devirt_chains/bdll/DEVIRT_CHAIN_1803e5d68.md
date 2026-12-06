# Devirtualized pseudocode — chain bdll_1803e5d68

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e5d68` |
| seed | `0x8bdd7e0f0b0edc91` |
| insns_emulated | `3719` |
| expected_insns | `1000` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9e2c3ca6cb49212` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 987 |
| raw mem_writes | 6551 |
| stmts after lifting | 2408 |
| constant-only writes before fold | 1359 |
| constant-only writes after fold  | 1359 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 670 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xe39c56547c94526
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xb9e2c3ca6cb49214
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3789)
    t2 = zext<?>(v3792)
    t3 = zext<?>(v3800)
    t4 = zext<?>(v3803)
    t5 = (v3811 >> 0x15)
    t6 = zext<?>(v3820)
    t7 = zext<?>(v3823)
    t8 = zext<?>(v3839)
    t9 = (v3840 << 0x15)
   t10 = (v3804 | v3850)
   t11 = zext<?>(v3864)
   t12 = (v3872 >> 0x2a)
   t13 = zext<?>(v3881)
   t14 = zext<?>(v3884)
   t15 = zext<?>(v3900)
   t16 = (v3909 & v3857)
   t17 = zext<?>(v3918)
   t18 = (v3901 << 0x2a)
   t19 = (v3911 | v3926)
   t20 = (v3940 >> 0x3f)
   t21 = concat(0x6000000004, (((~(v3953) & ~(v3957)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x6000000004, ((((~(v3953) & ~(v3957)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3944)))
   t23 = zext<?>(v3982)
   t24 = (v3983 << 0x3f)
   t25 = ((extract<0:0>((v3933 >> 0x3f)) == 0) ? v3933 : (v3933 & (v3933 - 0x8000000000000000)))
   t26 = (v3993 - v2913)
   t27 = (v3995 + v3985)
   t28 = (v4763 ^ v4761)
   t29 = (v4765 * v4761)
   t30 = (v4776 >> 0x3c)
   t31 = (v4785 >> 0x20)
   t32 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
   t33 = (v4803 ^ v4801)
   t34 = (v4805 * v4801)
   t35 = (v4816 >> 0x3c)
   t36 = (v4825 >> 0x20)
   t37 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
   t38 = (v4794 ^ v4772)
   t39 = (v4841 * v4761)
   t40 = (v4834 ^ v4812)
   t41 = (v4852 * v4801)
   t42 = (v4859 ^ v4848)
   t43 = (v4870 ^ v4863)
   t44 = (v4881 ^ v4879)
   t45 = (v4883 * v4879)
   t46 = (v4894 >> 0x3c)
   t47 = (v4903 >> 0x20)
   t48 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t49 = (v4912 ^ v4890)
   t50 = (v4919 * v4879)
   t51 = (v4926 ^ v4848)
   t52 = (v4937 ^ v4930)
   t53 = (v4948 ^ v4946)
   t54 = (v4950 * v4946)
   t55 = (v4961 >> 0x3c)
   t56 = (v4970 >> 0x20)
   t57 = (v4972 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
   t58 = (v4939 | v4872)
   t59 = (v4979 ^ v4957)
   t60 = (v4993 * v4946)
   t61 = (v5000 ^ v4848)
   t62 = (v5011 ^ v5004)
   t63 = (v5013 | v4986)
   t64 = concat(0x0, ((v5072 == 1) ? 0x1 : 0x0))
   t65 = (v5080 ^ v5078)
   t66 = (v5082 * v5078)
   t67 = (v5093 >> 0x3c)
   t68 = (v5102 >> 0x20)
   t69 = (v5104 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
   t70 = (v5111 ^ v5089)
   t71 = (v5136 * v5078)
   t72 = (v5143 ^ v4848)
   t73 = (v5183 + v5175)
   t74 = (v5704 ^ v5700)
   t75 = (v5706 * v5700)
   t76 = (v5717 >> 0x3c)
   t77 = (v5726 >> 0x20)
   t78 = (v5728 >> (zext<64>(extract<7:0>(v5719)) & 0x3f))
   t79 = (v5735 ^ v5713)
   t80 = (v5752 * v5700)
   t81 = (v5765 ^ v5763)
   t82 = (v5767 * v5763)
   t83 = (v5778 >> 0x3c)
   t84 = (v5787 >> 0x20)
   t85 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
   t86 = (v5796 ^ v5774)
   t87 = (v5803 * v5763)
   t88 = (v5759 ^ v5810)
   t89 = (v5821 ^ v5814)
   t90 = (v5832 ^ v5830)
   t91 = (v5836 * v5830)
   t92 = (v5847 >> 0x3c)
   t93 = (v5856 >> 0x20)
   t94 = (v5858 >> (zext<64>(extract<7:0>(v5849)) & 0x3f))
   t95 = (v5865 ^ v5843)
   t96 = (v5872 * v5830)
   t97 = (v5879 ^ v5810)
   t98 = (v5890 ^ v5883)
   t99 = (v5892 | v5823)
  t100 = concat(0x44280570e3d5f7, ((v5956 == 1) ? 0x1 : 0x0))
  t101 = (v5962 ^ v5960)
  t102 = (v5966 * v5960)
  t103 = (v5977 >> 0x3c)
  t104 = (v5986 >> 0x20)
  t105 = (v5988 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
  t106 = (v5995 ^ v5973)
  t107 = (v6009 * v5960)
  t108 = (v6016 ^ v5810)
  t109 = concat(0x0, ((v6042 == 1) ? 0x1 : 0x0))
  t110 = (v6048 ^ v6046)
  t111 = (v6050 * v6046)
  t112 = (v6061 >> 0x3c)
  t113 = (v6070 >> 0x20)
  t114 = (v6072 >> (zext<64>(extract<7:0>(v6063)) & 0x3f))
  t115 = (v6079 ^ v6057)
  t116 = (v6103 * v6046)
  t117 = (v6110 ^ v5810)
  t118 = (v6164 + v6156)
  t119 = (v6243 - v6245)
  t120 = (v6369 - v6362)
  t121 = (v6362 + v6405)
  t122 = (v6371 - v6405)
  t123 = (v6434 - v6409)
  t124 = (v6500 ^ v3183)
  t125 = (v6515 - v6508)
  t126 = (v6542 - v6557)
  t127 = (v6595 - v6557)
  t128 = (v6711 - v6704)
  t129 = (v6713 + v6721)
  t130 = (v6894 - v6892)
  t131 = concat(extract<63:8>(v6948), 0x1)
  t132 = (v7008 + v6892)
  t133 = (v7124 - v6892)
  t134 = (v7159 + v6892)
  t135 = (v7182 - v6892)
  t136 = (v7196 - v6892)
  t137 = (v7284 - v7282)
  t138 = (v7319 - v7317)
  t139 = (v7521 - v7519)
  t140 = (v7556 - v7554)
  t141 = (v7566 + v7558)
  t142 = (v7582 - v7554)
  t143 = (v7596 - v7594)
  t144 = (v7612 + v7604)
  t145 = (v7622 + v7594)
  t146 = (v7640 + v7632)
  t147 = (v7703 + v6114)
  t148 = (v8128 * v8126)
  t149 = (v8134 >> 0x20)
  t150 = (v8143 >> 0x3c)
  t151 = (v8136 >> (zext<64>(extract<7:0>(v8145)) & 0x3f))
  t152 = (v8152 ^ v8130)
  t153 = (v8159 * v8126)
  t154 = (v8166 ^ v8124)
  t155 = (v8177 * v8170)
  t156 = -(v8179)
  t157 = (v8195 * v8170)
  t158 = -(v8197)
  t159 = (v8213 * v8170)
  t160 = -(v8215)
  t161 = (v8231 * v8170)
  t162 = -(v8233)
  t163 = (v8249 * v8170)
  t164 = (v8255 ^ v8124)
  t165 = (v8257 ^ v8251)
  t166 = (v8271 * v8170)
  t167 = (v8277 - v8273)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v2055)
  t204 = extract<55:48>(v2055)
  t205 = extract<47:40>(v2055)
  t206 = extract<39:32>(v2055)
  t207 = extract<31:24>(v2055)
  t208 = extract<23:16>(v2055)
  t209 = extract<15:8>(v2055)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2247)
  t225 = extract<55:48>(v2247)
  t226 = extract<47:40>(v2247)
  t227 = extract<39:32>(v2247)
  t228 = extract<31:24>(v2247)
  t229 = extract<23:16>(v2247)
  t230 = extract<15:8>(v2247)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v3118)
  t253 = extract<55:48>(v3118)
  t254 = extract<47:40>(v3118)
  t255 = extract<39:32>(v3118)
  t256 = extract<31:24>(v3118)
  t257 = extract<23:16>(v3118)
  t258 = extract<15:8>(v3118)
  t259 = extract<63:56>(v3131)
  t260 = extract<55:48>(v3131)
  t261 = extract<47:40>(v3131)
  t262 = extract<39:32>(v3131)
  t263 = extract<31:24>(v3131)
  t264 = extract<23:16>(v3131)
  t265 = extract<15:8>(v3131)
  t266 = extract<63:56>(v3157)
  t267 = extract<55:48>(v3157)
  t268 = extract<47:40>(v3157)
  t269 = extract<39:32>(v3157)
  t270 = extract<31:24>(v3157)
  t271 = extract<23:16>(v3157)
  t272 = extract<15:8>(v3157)
  t273 = extract<63:56>(v3170)
  t274 = extract<55:48>(v3170)
  t275 = extract<47:40>(v3170)
  t276 = extract<39:32>(v3170)
  t277 = extract<31:24>(v3170)
  t278 = extract<23:16>(v3170)
  t279 = extract<15:8>(v3170)
  t280 = extract<63:56>(v3183)
  t281 = extract<55:48>(v3183)
  t282 = extract<47:40>(v3183)
  t283 = extract<39:32>(v3183)
  t284 = extract<31:24>(v3183)
  t285 = extract<23:16>(v3183)
  t286 = extract<15:8>(v3183)
  t287 = extract<63:56>(v3196)
  t288 = extract<55:48>(v3196)
  t289 = extract<47:40>(v3196)
  t290 = extract<39:32>(v3196)
  t291 = extract<31:24>(v3196)
  t292 = extract<23:16>(v3196)
  t293 = extract<15:8>(v3196)
  t294 = extract<63:56>(v3209)
  t295 = extract<55:48>(v3209)
  t296 = extract<47:40>(v3209)
  t297 = extract<39:32>(v3209)
  t298 = extract<31:24>(v3209)
  t299 = extract<23:16>(v3209)
  t300 = extract<15:8>(v3209)
  t301 = extract<63:56>(v3222)
  t302 = extract<55:48>(v3222)
  t303 = extract<47:40>(v3222)
  t304 = extract<39:32>(v3222)
  t305 = extract<31:24>(v3222)
  t306 = extract<23:16>(v3222)
  t307 = extract<15:8>(v3222)
  t308 = extract<63:56>(v3235)
  t309 = extract<55:48>(v3235)
  t310 = extract<47:40>(v3235)
  t311 = extract<39:32>(v3235)
  t312 = extract<31:24>(v3235)
  t313 = extract<23:16>(v3235)
  t314 = extract<15:8>(v3235)
  t315 = extract<63:56>(v3287)
  t316 = extract<55:48>(v3287)
  t317 = extract<47:40>(v3287)
  t318 = extract<39:32>(v3287)
  t319 = extract<31:24>(v3287)
  t320 = extract<23:16>(v3287)
  t321 = extract<15:8>(v3287)
  t322 = extract<63:56>(v3311)
  t323 = extract<55:48>(v3311)
  t324 = extract<47:40>(v3311)
  t325 = extract<39:32>(v3311)
  t326 = extract<31:24>(v3311)
  t327 = extract<23:16>(v3311)
  t328 = extract<15:8>(v3311)
  t329 = extract<63:56>((v3311 + v3737))
  t330 = extract<55:48>((v3311 + v3737))
  t331 = extract<47:40>((v3311 + v3737))
  t332 = extract<39:32>((v3311 + v3737))
  t333 = extract<31:24>((v3311 + v3737))
  t334 = extract<23:16>((v3311 + v3737))
  t335 = extract<15:8>((v3311 + v3737))
  t336 = (v3311 + v3737)
  t337 = extract<31:0>(v3787)
  t338 = (v3789 & 0x1fffff)
  t339 = extract<31:0>((0x50 + v3787))
  t340 = (v3800 & 0x1fffff)
  t341 = extract<31:0>(v3813)
  t342 = (v3820 & 0x1fffff)
  t343 = (v3803 - v3792)
  t344 = (extract<31:0>(v3813) + zext<?>(v3833))
  t345 = (v3839 & 0x1fffff)
  t346 = extract<31:0>(v3874)
  t347 = (v3881 & 0x1fffff)
  t348 = (v3864 - v3823)
  t349 = (extract<31:0>(v3874) + zext<?>(v3894))
  t350 = (0x1fffff & v3900)
  t351 = (v3884 - v3918)
  t352 = ((((~(v3953) & ~(v3957)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3944))
  t353 = zext<?>(v3981)
  t354 = extract<63:56>(v5147)
  t355 = extract<55:48>(v5147)
  t356 = extract<47:40>(v5147)
  t357 = extract<39:32>(v5147)
  t358 = extract<31:24>(v5147)
  t359 = extract<23:16>(v5147)
  t360 = extract<15:8>(v5147)
  t361 = (v6020 - v6027)
  t362 = extract<63:56>(v6114)
  t363 = extract<55:48>(v6114)
  t364 = extract<47:40>(v6114)
  t365 = extract<39:32>(v6114)
  t366 = extract<31:24>(v6114)
  t367 = extract<23:16>(v6114)
  t368 = extract<15:8>(v6114)
  t369 = extract<63:56>(v6268)
  t370 = extract<55:48>(v6268)
  t371 = extract<47:40>(v6268)
  t372 = extract<39:32>(v6268)
  t373 = extract<31:24>(v6268)
  t374 = extract<23:16>(v6268)
  t375 = extract<15:8>(v6268)
  t376 = extract<63:56>(v6468)
  t377 = extract<55:48>(v6468)
  t378 = extract<47:40>(v6468)
  t379 = extract<39:32>(v6468)
  t380 = extract<31:24>(v6468)
  t381 = extract<23:16>(v6468)
  t382 = extract<15:8>(v6468)
  t383 = extract<63:56>(v6935)
  t384 = extract<55:48>(v6935)
  t385 = extract<47:40>(v6935)
  t386 = extract<39:32>(v6935)
  t387 = extract<31:24>(v6935)
  t388 = extract<23:16>(v6935)
  t389 = extract<15:8>(v6935)
  t390 = extract<63:56>(v6948)
  t391 = extract<55:48>(v6948)
  t392 = extract<47:40>(v6948)
  t393 = extract<39:32>(v6948)
  t394 = extract<31:24>(v6948)
  t395 = extract<23:16>(v6948)
  t396 = extract<15:8>(v6948)
  t397 = extract<63:56>(v6675)
  t398 = extract<55:48>(v6675)
  t399 = extract<47:40>(v6675)
  t400 = extract<39:32>(v6675)
  t401 = extract<31:24>(v6675)
  t402 = extract<23:16>(v6675)
  t403 = extract<15:8>(v6675)
  t404 = extract<63:56>(v7012)
  t405 = extract<55:48>(v7012)
  t406 = extract<47:40>(v7012)
  t407 = extract<39:32>(v7012)
  t408 = extract<31:24>(v7012)
  t409 = extract<23:16>(v7012)
  t410 = extract<15:8>(v7012)
  t411 = extract<63:56>(v7163)
  t412 = extract<55:48>(v7163)
  t413 = extract<47:40>(v7163)
  t414 = extract<39:32>(v7163)
  t415 = extract<31:24>(v7163)
  t416 = extract<23:16>(v7163)
  t417 = extract<15:8>(v7163)
  t418 = extract<63:56>(v7226)
  t419 = extract<55:48>(v7226)
  t420 = extract<47:40>(v7226)
  t421 = extract<39:32>(v7226)
  t422 = extract<31:24>(v7226)
  t423 = extract<23:16>(v7226)
  t424 = extract<15:8>(v7226)
  t425 = extract<63:56>(v7298)
  t426 = extract<55:48>(v7298)
  t427 = extract<47:40>(v7298)
  t428 = extract<39:32>(v7298)
  t429 = extract<31:24>(v7298)
  t430 = extract<23:16>(v7298)
  t431 = extract<15:8>(v7298)
  t432 = extract<63:56>(v7333)
  t433 = extract<55:48>(v7333)
  t434 = extract<47:40>(v7333)
  t435 = extract<39:32>(v7333)
  t436 = extract<31:24>(v7333)
  t437 = extract<23:16>(v7333)
  t438 = extract<15:8>(v7333)
  t439 = extract<63:56>(v7535)
  t440 = extract<55:48>(v7535)
  t441 = extract<47:40>(v7535)
  t442 = extract<39:32>(v7535)
  t443 = extract<31:24>(v7535)
  t444 = extract<23:16>(v7535)
  t445 = extract<15:8>(v7535)
  t446 = extract<63:56>(v7654)
  t447 = extract<55:48>(v7654)
  t448 = extract<47:40>(v7654)
  t449 = extract<39:32>(v7654)
  t450 = extract<31:24>(v7654)
  t451 = extract<23:16>(v7654)
  t452 = extract<15:8>(v7654)
  t453 = extract<63:56>(v7986)
  t454 = extract<55:48>(v7986)
  t455 = extract<47:40>(v7986)
  t456 = extract<39:32>(v7986)
  t457 = extract<31:24>(v7986)
  t458 = extract<23:16>(v7986)
  t459 = extract<15:8>(v7986)
  t460 = extract<63:56>(v8006)
  t461 = extract<55:48>(v8006)
  t462 = extract<47:40>(v8006)
  t463 = extract<39:32>(v8006)
  t464 = extract<31:24>(v8006)
  t465 = extract<23:16>(v8006)
  t466 = extract<15:8>(v8006)
  t467 = extract<63:56>(v7964)
  t468 = extract<55:48>(v7964)
  t469 = extract<47:40>(v7964)
  t470 = extract<39:32>(v7964)
  t471 = extract<31:24>(v7964)
  t472 = extract<23:16>(v7964)
  t473 = extract<15:8>(v7964)
  t474 = extract<63:56>(v7998)
  t475 = extract<55:48>(v7998)
  t476 = extract<47:40>(v7998)
  t477 = extract<39:32>(v7998)
  t478 = extract<31:24>(v7998)
  t479 = extract<23:16>(v7998)
  t480 = extract<15:8>(v7998)
  t481 = extract<7:0>(v8273)
  t482 = (0x2 * extract<7:0>(v8273))
  t483 = (0x3 * extract<7:0>(v8273))
  t484 = (0x4 * extract<7:0>(v8273))
  t485 = (0x5 * extract<7:0>(v8273))
  t486 = (0x6 * extract<7:0>(v8273))
  t487 = (0x7 * extract<7:0>(v8273))
  t488 = (0x8 * extract<7:0>(v8273))
  t489 = (0x9 * extract<7:0>(v8273))
  t490 = (0xa * extract<7:0>(v8273))
  t491 = (0xb * extract<7:0>(v8273))
  t492 = (0xc * extract<7:0>(v8273))
  t493 = (0xd * extract<7:0>(v8273))
  t494 = (0xe * extract<7:0>(v8273))
  t495 = (0xf * extract<7:0>(v8273))
  t496 = (0x10 * extract<7:0>(v8273))
  t497 = (0x11 * extract<7:0>(v8273))
  t498 = (0x12 * extract<7:0>(v8273))
  t499 = (0x13 * extract<7:0>(v8273))
  t500 = (0x14 * extract<7:0>(v8273))
  t501 = (0x15 * extract<7:0>(v8273))
  t502 = (0x16 * extract<7:0>(v8273))
  t503 = (0x17 * extract<7:0>(v8273))
  t504 = (0x18 * extract<7:0>(v8273))
  t505 = (0x19 * extract<7:0>(v8273))
  t506 = (0x1a * extract<7:0>(v8273))
  t507 = (0x1b * extract<7:0>(v8273))
  t508 = (0x1c * extract<7:0>(v8273))
  t509 = (0x1d * extract<7:0>(v8273))
  t510 = (0x1e * extract<7:0>(v8273))
  t511 = (0x1f * extract<7:0>(v8273))
  t512 = (0x20 * extract<7:0>(v8273))
  t513 = (0x21 * extract<7:0>(v8273))
  t514 = (0x22 * extract<7:0>(v8273))
  t515 = (0x23 * extract<7:0>(v8273))
  t516 = (0x24 * extract<7:0>(v8273))
  t517 = (0x25 * extract<7:0>(v8273))
  t518 = (0x26 * extract<7:0>(v8273))
  t519 = (0x27 * extract<7:0>(v8273))
  t520 = (0x28 * extract<7:0>(v8273))
  t521 = (0x29 * extract<7:0>(v8273))
  t522 = (0x2a * extract<7:0>(v8273))
  t523 = (0x2b * extract<7:0>(v8273))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816597a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180537e6f: mov rbp, rsp
    rbp = v2770;

    // 0x180537e79: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180537e81: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180537eba: mov r8, rsi
    r8 = v2836;

    // 0x180537ef5: or rsi, r8
    rsi = v2893;

    // 0x180537eff: mov rdx, r13
    rdx = v2913;

    // 0x180537f09: mov rdi, rdx
    rdi = v2917;

    // 0x180537f1c: imul r8, rsi
    r8 = v2948;

    // 0x180537f6f: add rax, rdi
    rax = v3033;

    // 0x180537f93: add rsi, rcx
    rsi = v3041;

    // 0x180537f96: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180537fa1: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180537faa: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180537fb3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180537fbf: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180537fcb: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180537fda: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180537fe9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180537ff8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180538007: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180538016: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180538043: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180538052: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180538068: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180538140: mov r12, qword ptr [rbp - 0x28]
    r12 = v2836;

    // 0x180538158: sub r14, r15
    r14 = v3528;

    // 0x18053816c: mov rcx, qword ptr [rcx + r13]
    rcx = v3097;

    // 0x18053817b: mov rcx, qword ptr [rsi + r13]
    rcx = v3097;

    // 0x18053818a: mov rcx, qword ptr [r8 + r13]
    rcx = v3097;

    // 0x180538196: mov rcx, qword ptr [rbx + r13]
    rcx = v3097;

    // 0x1805381a1: add r15, r13
    r15 = v2913;

    // 0x1805381a8: mov rsi, rdx
    rsi = v2977;

    // 0x1805381af: mov rdx, qword ptr [rax + r15]
    rdx = v3097;

    // 0x1805381d1: sub rcx, rdx
    rcx = v3681;

    // 0x180538214: add rdx, r13
    rdx = v2913;

    // 0x180538220: mov r9, qword ptr [rbp - 0x20]
    r9 = v3118;

    // 0x180538224: mov ecx, r9d
    rcx = t1;

    // 0x180538227: and ecx, ebx
    rcx = t2;

    // 0x180538229: lea r14d, [r9 + 0x50]
    r14 = t3;

    // 0x18053822d: and r14d, ebx
    r14 = t4;

    // 0x180538230: mov r8, r9
    r8 = v3787;

    // 0x180538233: shr r8, 0x15
    r8 = t5;

    // 0x180538237: mov r15d, r8d
    r15 = t6;

    // 0x18053823a: and r15d, ebx
    r15 = t7;

    // 0x180538240: adc r8d, 0
    r8 = t8;

    // 0x180538244: mov ecx, r8d
    rcx = t8;

    // 0x180538247: shl r8, 0x15
    r8 = t9;

    // 0x18053824b: or r14, r8
    r14 = t10;

    // 0x18053824e: and ecx, ebx
    rcx = t11;

    // 0x180538250: mov rax, r9
    rax = v3787;

    // 0x180538253: shr rax, 0x2a
    rax = t12;

    // 0x180538257: mov esi, eax
    rsi = t13;

    // 0x180538259: and esi, ebx
    rsi = t14;

    // 0x18053825e: adc eax, 0
    rax = t15;

    // 0x18053826b: and r8, r14
    r8 = t16;

    // 0x18053826e: and ebx, eax
    rbx = t17;

    // 0x180538270: shl rax, 0x2a
    rax = t18;

    // 0x180538274: or r8, rax
    r8 = t19;

    // 0x180538277: mov rax, r9
    rax = v3787;

    // 0x18053827a: mov r14, r9
    r14 = v3787;

    // 0x18053827d: shr rax, 0x3f
    rax = t20;

    // 0x180538283: mov rcx, qword ptr [rdi + rdx]
    rcx = v3097;

    // 0x18053828e: seta cl
    rcx = t21;

    // 0x180538291: xor cl, al
    rcx = t22;

    // 0x180538293: movzx eax, cl
    rax = t23;

    // 0x180538296: shl rax, 0x3f
    rax = t24;

    // 0x18053829a: btr r8, 0x3f
    r8 = t25;

    // 0x18053829f: sub r8, r13
    r8 = t26;

    // 0x1805382a2: add r8, rax
    r8 = t27;

    // 0x1805382b9: sub rax, r8
    rax = v4024;

    // 0x1805382c9: add r8, r13
    r8 = v2913;

    // 0x1805382cc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2977;

    // 0x1805382d4: mov rax, qword ptr [rcx + r8]
    rax = v3097;

    // 0x1805382fc: mov r15, qword ptr [rbp - 0x30]
    r15 = v2868;

    // 0x180538314: sub rax, rcx
    rax = v4119;

    // 0x180538334: add r13, rcx
    r13 = v2913;

    // 0x180538337: sub rax, rcx
    rax = v4154;

    // 0x18053833e: add r13, rdx
    r13 = v4162;

    // 0x180538341: sub rax, rdx
    rax = v4170;

    // 0x180538355: mov rdx, qword ptr [rcx + r13]
    rdx = v3097;

    // 0x18053838e: mov rax, qword ptr [rbp - 0x18]
    rax = v2917;

    // 0x180538395: sub rax, rcx
    rax = v4267;

    // 0x180538398: mov r8, rax
    r8 = v4275;

    // 0x1805383ac: add rsi, rcx
    rsi = v4295;

    // 0x1805383b3: add rsi, rax
    rsi = v4303;

    // 0x1805383c7: mov rcx, rdx
    rcx = v4212;

    // 0x1805383eb: add rcx, rdx
    rcx = v4373;

    // 0x1805383fc: mov r9, qword ptr [rbp - 0x98]
    r9 = v3274;

    // 0x180538403: mov rsi, r9
    rsi = v4398;

    // 0x180538406: xor rsi, rdx
    rsi = v4396;

    // 0x18053840d: mov rcx, rsi
    rcx = v4409;

    // 0x180538414: mov rax, rsi
    rax = v4409;

    // 0x180538428: mov r8, r9
    r8 = v4398;

    // 0x18053842b: mov r10, r9
    r10 = v4398;

    // 0x18053842e: xor r8, rdi
    r8 = v4438;

    // 0x180538435: mov rcx, r8
    rcx = v4451;

    // 0x18053843c: mov r9, r8
    r9 = v4451;

    // 0x18053846e: mov rdi, r10
    rdi = v4442;

    // 0x180538471: xor rdi, rsi
    rdi = v4519;

    // 0x180538478: mov rcx, rdi
    rcx = v4530;

    // 0x18053847f: mov r8, rdi
    r8 = v4530;

    // 0x180538486: shr r8, cl
    r8 = v4545;

    // 0x1805384aa: mov r8, r10
    r8 = v4442;

    // 0x1805384ad: xor r8, rsi
    r8 = v4586;

    // 0x1805384b4: mov rcx, r8
    rcx = v4597;

    // 0x1805384bb: mov r9, r8
    r9 = v4597;

    // 0x1805384c2: shr r9, cl
    r9 = v4612;

    // 0x1805384ef: mov r8, r10
    r8 = v4442;

    // 0x1805384f2: xor r8, rdi
    r8 = v4669;

    // 0x1805384f9: mov rcx, r8
    rcx = v4680;

    // 0x180538500: mov r9, r8
    r9 = v4680;

    // 0x18053852b: mov rbx, rax
    rbx = v4741;

    // 0x18053853c: mov rdi, r14
    rdi = v3942;

    // 0x18053853f: xor rdi, rsi
    rdi = t28;

    // 0x180538542: imul rdi, rsi
    rdi = t29;

    // 0x180538546: mov rcx, rdi
    rcx = v4772;

    // 0x180538549: shr rcx, 0x3c
    rcx = t30;

    // 0x18053854d: mov rax, rdi
    rax = v4772;

    // 0x180538550: shr rax, 0x20
    rax = t31;

    // 0x180538554: shr rax, cl
    rax = t32;

    // 0x180538561: mov r9, r14
    r9 = v3942;

    // 0x180538564: xor r9, r8
    r9 = t33;

    // 0x180538567: imul r9, r8
    r9 = t34;

    // 0x18053856b: mov rcx, r9
    rcx = v4812;

    // 0x18053856e: shr rcx, 0x3c
    rcx = t35;

    // 0x180538572: mov r10, r9
    r10 = v4812;

    // 0x180538575: shr r10, 0x20
    r10 = t36;

    // 0x180538579: shr r10, cl
    r10 = t37;

    // 0x18053857c: xor rax, rdi
    rax = t38;

    // 0x18053857f: imul rax, rsi
    rax = t39;

    // 0x180538583: xor r10, r9
    r10 = t40;

    // 0x180538586: imul r10, r8
    r10 = t41;

    // 0x18053858a: xor r10, rax
    r10 = t42;

    // 0x180538597: xor rsi, r10
    rsi = t43;

    // 0x1805385a4: mov r8, r14
    r8 = v3942;

    // 0x1805385a7: xor r8, rdi
    r8 = t44;

    // 0x1805385aa: imul r8, rdi
    r8 = t45;

    // 0x1805385ae: mov rcx, r8
    rcx = v4890;

    // 0x1805385b1: shr rcx, 0x3c
    rcx = t46;

    // 0x1805385b5: mov r9, r8
    r9 = v4890;

    // 0x1805385b8: shr r9, 0x20
    r9 = t47;

    // 0x1805385bc: shr r9, cl
    r9 = t48;

    // 0x1805385bf: xor r9, r8
    r9 = t49;

    // 0x1805385c2: imul r9, rdi
    r9 = t50;

    // 0x1805385c6: xor r9, rax
    r9 = t51;

    // 0x1805385d3: xor rdi, r9
    rdi = t52;

    // 0x1805385e0: mov r9, r14
    r9 = v3942;

    // 0x1805385e3: xor r9, r8
    r9 = t53;

    // 0x1805385e6: imul r9, r8
    r9 = t54;

    // 0x1805385ea: mov rcx, r9
    rcx = v4957;

    // 0x1805385ed: shr rcx, 0x3c
    rcx = t55;

    // 0x1805385f1: mov r10, r9
    r10 = v4957;

    // 0x1805385f4: shr r10, 0x20
    r10 = t56;

    // 0x1805385f8: shr r10, cl
    r10 = t57;

    // 0x1805385fb: or rdi, rsi
    rdi = t58;

    // 0x1805385fe: xor r10, r9
    r10 = t59;

    // 0x180538601: imul r10, r8
    r10 = t60;

    // 0x180538605: xor r10, rax
    r10 = t61;

    // 0x180538612: xor rcx, r10
    rcx = t62;

    // 0x180538629: sub rsi, rdx
    rsi = v5033;

    // 0x18053863b: or rcx, rdi
    rcx = t63;

    // 0x18053863e: sete r8b
    r8 = t64;

    // 0x180538642: mov r9, r8
    r9 = v5074;

    // 0x18053864f: mov r8, r14
    r8 = v3942;

    // 0x180538652: xor r8, rdi
    r8 = t65;

    // 0x180538655: imul r8, rdi
    r8 = t66;

    // 0x180538659: mov rcx, r8
    rcx = v5089;

    // 0x18053865c: shr rcx, 0x3c
    rcx = t67;

    // 0x180538660: mov r10, r8
    r10 = v5089;

    // 0x180538663: shr r10, 0x20
    r10 = t68;

    // 0x180538667: shr r10, cl
    r10 = t69;

    // 0x180538671: xor r10, r8
    r10 = t70;

    // 0x180538674: imul r10, rdi
    r10 = t71;

    // 0x180538678: xor r10, rax
    r10 = t72;

    // 0x180538682: add rsi, rdx
    rsi = v5020;

    // 0x180538685: mov rax, r10
    rax = v5147;

    // 0x180538688: sub rax, rsi
    rax = v5173;

    // 0x180538695: add r15, rax
    r15 = t73;

    // 0x18053869c: add r15, rsi
    r15 = v5165;

    // 0x1805386a9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3647;

    // 0x1805386b0: mov rdi, rdx
    rdi = v5207;

    // 0x1805386ba: mov rcx, rdi
    rcx = v5218;

    // 0x1805386c1: mov rax, rdi
    rax = v5218;

    // 0x1805386d5: mov r9, rdx
    r9 = v5207;

    // 0x1805386d8: mov rbx, rdx
    rbx = v5207;

    // 0x1805386e2: mov rcx, r9
    rcx = v5260;

    // 0x1805386e9: mov rdx, r9
    rdx = v5260;

    // 0x180538711: mov r8, rcx
    r8 = v5320;

    // 0x180538725: mov rsi, rbx
    rsi = v5251;

    // 0x18053872f: mov rcx, rsi
    rcx = v5351;

    // 0x180538736: mov rdi, rsi
    rdi = v5351;

    // 0x180538757: mov rsi, rax
    rsi = v5400;

    // 0x18053876c: mov r10, r11
    r10 = v2794;

    // 0x180538773: mov rcx, r12
    rcx = v3513;

    // 0x180538782: sub r12, r15
    r12 = v5457;

    // 0x180538790: mov rax, r8
    rax = v5327;

    // 0x1805387a5: mov rdi, rbx
    rdi = v5251;

    // 0x1805387af: mov rcx, rdi
    rcx = v5513;

    // 0x1805387b6: mov r9, rdi
    r9 = v5513;

    // 0x1805387e3: mov r8, rcx
    r8 = v5587;

    // 0x1805387f0: mov rdi, rbx
    rdi = v5251;

    // 0x1805387fa: mov rcx, rdi
    rcx = v5602;

    // 0x180538801: mov r9, rdi
    r9 = v5602;

    // 0x180538811: mov r11, r8
    r11 = v5633;

    // 0x180538829: mov rax, r9
    rax = v5664;

    // 0x18053882c: sub rax, r15
    rax = v5682;

    // 0x18053882f: sub rax, r12
    rax = v5684;

    // 0x18053883c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3287;

    // 0x180538843: mov rdi, rdx
    rdi = v5702;

    // 0x180538846: xor rdi, rsi
    rdi = t74;

    // 0x180538849: imul rdi, rsi
    rdi = t75;

    // 0x18053884d: mov rcx, rdi
    rcx = v5713;

    // 0x180538850: shr rcx, 0x3c
    rcx = t76;

    // 0x180538854: mov rbx, rdi
    rbx = v5713;

    // 0x180538857: shr rbx, 0x20
    rbx = t77;

    // 0x18053885b: shr rbx, cl
    rbx = t78;

    // 0x18053886b: xor rbx, rdi
    rbx = t79;

    // 0x18053886e: imul rbx, rsi
    rbx = t80;

    // 0x18053887c: mov rsi, rdx
    rsi = v5702;

    // 0x18053887f: xor rsi, rax
    rsi = t81;

    // 0x180538882: imul rsi, rax
    rsi = t82;

    // 0x180538886: mov rcx, rsi
    rcx = v5774;

    // 0x180538889: shr rcx, 0x3c
    rcx = t83;

    // 0x18053888d: mov rdi, rsi
    rdi = v5774;

    // 0x180538890: shr rdi, 0x20
    rdi = t84;

    // 0x180538894: shr rdi, cl
    rdi = t85;

    // 0x180538897: xor rdi, rsi
    rdi = t86;

    // 0x18053889a: imul rdi, rax
    rdi = t87;

    // 0x18053889e: xor rbx, rdi
    rbx = t88;

    // 0x1805388ab: xor rsi, rbx
    rsi = t89;

    // 0x1805388b8: mov r9, rdx
    r9 = v5702;

    // 0x1805388bb: mov r13, rdx
    r13 = v5702;

    // 0x1805388be: xor r9, rax
    r9 = t90;

    // 0x1805388c1: imul r9, rax
    r9 = t91;

    // 0x1805388c5: mov rcx, r9
    rcx = v5843;

    // 0x1805388c8: shr rcx, 0x3c
    rcx = t92;

    // 0x1805388cc: mov rbx, r9
    rbx = v5843;

    // 0x1805388cf: shr rbx, 0x20
    rbx = t93;

    // 0x1805388d3: shr rbx, cl
    rbx = t94;

    // 0x1805388d6: xor rbx, r9
    rbx = t95;

    // 0x1805388d9: imul rbx, rax
    rbx = t96;

    // 0x1805388dd: xor rbx, rdi
    rbx = t97;

    // 0x1805388ea: xor rcx, rbx
    rcx = t98;

    // 0x1805388f1: mov r11, qword ptr [rbp - 0x10]
    r11 = v2977;

    // 0x1805388ff: add rbx, r15
    rbx = v5197;

    // 0x18053890c: sub rdx, rbx
    rdx = v5924;

    // 0x18053891b: or rcx, rsi
    rcx = t99;

    // 0x18053891e: sete r10b
    r10 = t100;

    // 0x18053892c: mov rax, r13
    rax = v5834;

    // 0x18053892f: mov r9, r13
    r9 = v5834;

    // 0x180538932: xor rax, rsi
    rax = t101;

    // 0x180538935: imul rax, rsi
    rax = t102;

    // 0x180538939: mov rcx, rax
    rcx = v5973;

    // 0x18053893c: shr rcx, 0x3c
    rcx = t103;

    // 0x180538940: mov r13, rax
    r13 = v5973;

    // 0x180538943: shr r13, 0x20
    r13 = t104;

    // 0x180538947: shr r13, cl
    r13 = t105;

    // 0x18053894d: xor r13, rax
    r13 = t106;

    // 0x180538950: imul r13, rsi
    r13 = t107;

    // 0x180538954: xor r13, rdi
    r13 = t108;

    // 0x180538966: sete sil
    rsi = t109;

    // 0x180538974: mov r13, r9
    r13 = v5964;

    // 0x180538977: xor r13, r14
    r13 = t110;

    // 0x18053897a: imul r13, r14
    r13 = t111;

    // 0x18053897e: mov rcx, r13
    rcx = v6057;

    // 0x180538981: shr rcx, 0x3c
    rcx = t112;

    // 0x180538985: mov rax, r13
    rax = v6057;

    // 0x180538988: shr rax, 0x20
    rax = t113;

    // 0x18053898c: shr rax, cl
    rax = t114;

    // 0x180538999: mov r9, qword ptr [rbp - 0x48]
    r9 = v4377;

    // 0x18053899d: mov r11, qword ptr [rbp - 0x40]
    r11 = v4315;

    // 0x1805389a5: xor rax, r13
    rax = t115;

    // 0x1805389a8: imul rax, r14
    rax = t116;

    // 0x1805389ac: xor rax, rdi
    rax = t117;

    // 0x1805389b3: sub rax, r15
    rax = v6114;

    // 0x1805389b6: sub rax, r12
    rax = v6132;

    // 0x1805389b9: sub rax, r8
    rax = v6140;

    // 0x1805389bc: sub rax, rdx
    rax = v6148;

    // 0x1805389c9: add rcx, rax
    rcx = t118;

    // 0x1805389d6: add rbx, qword ptr [rbp - 0xc0]
    rbx = v3105;

    // 0x1805389dd: add rbx, rdx
    rbx = v6194;

    // 0x1805389f1: add rax, rcx
    rax = v6212;

    // 0x1805389f8: mov rax, qword ptr [rbp - 0x50]
    rax = v3592;

    // 0x1805389fc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3118;

    // 0x180538a00: sub rax, rcx
    rax = t119;

    // 0x180538a03: mov rbx, rsi
    rbx = v6176;

    // 0x180538a06: or rbx, qword ptr [rbp - 0x70]
    rbx = v5934;

    // 0x180538a0e: add rax, rcx
    rax = v6245;

    // 0x180538a1f: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x180538a30: mov r15, qword ptr [rbp - 0x58]
    r15 = v2792;

    // 0x180538a47: or r13, qword ptr [rbp - 0x108]
    r13 = v2893;

    // 0x180538a5e: mov r8, qword ptr [rbp - 0x60]
    r8 = v3131;

    // 0x180538a62: sub r8, rcx
    r8 = t120;

    // 0x180538a65: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x180538a6c: mov rsi, r13
    rsi = v6338;

    // 0x180538a6f: mov r11, qword ptr [rbp - 0x78]
    r11 = v5118;

    // 0x180538a73: or rsi, r11
    rsi = v6381;

    // 0x180538a7a: mov rdx, r8
    rdx = v6371;

    // 0x180538a7d: imul rdx, rsi
    rdx = v6403;

    // 0x180538a81: add rcx, rdx
    rcx = t121;

    // 0x180538a84: sub r8, rdx
    r8 = t122;

    // 0x180538a87: mov r9, qword ptr [rbp - 0x28]
    r9 = v5633;

    // 0x180538a8b: or r9, qword ptr [rbp - 0x30]
    r9 = v5467;

    // 0x180538a8f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4212;

    // 0x180538a96: sub rsi, rcx
    rsi = t123;

    // 0x180538a9d: add rcx, rsi
    rcx = v6409;

    // 0x180538aa0: sub r8, rsi
    r8 = v6417;

    // 0x180538aa7: add r8, rcx
    r8 = v6448;

    // 0x180538ab8: mov r10, rax
    r10 = v6289;

    // 0x180538acb: xor rsi, qword ptr [rbp - 0xb0]
    rsi = t124;

    // 0x180538ad2: mov rax, qword ptr [rbp - 0x100]
    rax = v3157;

    // 0x180538ad9: sub rax, rsi
    rax = t125;

    // 0x180538ae8: mov r8, qword ptr [rbp - 0x18]
    r8 = v4741;

    // 0x180538aec: mov rcx, r8
    rcx = v6549;

    // 0x180538af3: add rsi, rcx
    rsi = v6508;

    // 0x180538af6: sub rdi, rsi
    rdi = t126;

    // 0x180538af9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5043;

    // 0x180538b01: add rcx, rdi
    rcx = v6575;

    // 0x180538b04: sub rax, rcx
    rax = v6517;

    // 0x180538b07: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4064;

    // 0x180538b0e: sub rcx, rsi
    rcx = t127;

    // 0x180538b11: sub rcx, rdi
    rcx = v6597;

    // 0x180538b14: add rdi, rsi
    rdi = v6557;

    // 0x180538b17: mov rsi, rax
    rsi = v6587;

    // 0x180538b1e: sub rcx, rsi
    rcx = v6605;

    // 0x180538b21: sub rax, rsi
    rax = v6587;

    // 0x180538b24: add rdi, rsi
    rdi = v6613;

    // 0x180538b2b: sub rax, rcx
    rax = v6635;

    // 0x180538b2e: add rdi, rcx
    rdi = v6643;

    // 0x180538b35: add rdi, rax
    rdi = v6663;

    // 0x180538b5f: mov rax, qword ptr [rbp - 0x120]
    rax = v3170;

    // 0x180538b66: sub rax, rsi
    rax = t128;

    // 0x180538b73: add rax, r10
    rax = t129;

    // 0x180538b7a: add rsi, r8
    rsi = v6704;

    // 0x180538b87: mov r11, rdx
    r11 = v6573;

    // 0x180538b8a: add r8, rcx
    r8 = v6759;

    // 0x180538b8d: sub rax, r8
    rax = v6723;

    // 0x180538b90: add rcx, rsi
    rcx = v6735;

    // 0x180538b93: mov rsi, rax
    rsi = v6773;

    // 0x180538b96: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5118;

    // 0x180538b9e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3959;

    // 0x180538ba5: mov r14, r15
    r14 = v6797;

    // 0x180538bab: sub r14, rsi
    r14 = v6801;

    // 0x180538bb1: sub rax, rsi
    rax = v6773;

    // 0x180538bb4: add rcx, rsi
    rcx = v6781;

    // 0x180538bbb: sub rax, r14
    rax = v6825;

    // 0x180538bbe: add rcx, r14
    rcx = v6833;

    // 0x180538bd2: add rsi, rax
    rsi = v6863;

    // 0x180538bd5: mov rax, qword ptr [rbp - 0xc8]
    rax = v5569;

    // 0x180538be3: mov r10, qword ptr [rbp - 0x138]
    r10 = v3209;

    // 0x180538bea: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3183;

    // 0x180538bf1: sub r14, r10
    r14 = t130;

    // 0x180538bf7: mov r8, qword ptr [rbp - 0x38]
    r8 = v6318;

    // 0x180538c05: mov rax, qword ptr [rbp - 0x10]
    rax = v6224;

    // 0x180538c0d: mov rax, qword ptr [rbp - 0x50]
    rax = v6268;

    // 0x180538c16: mov rax, qword ptr [rbp - 0x60]
    rax = v6468;

    // 0x180538c2c: setne al
    rax = t131;

    // 0x180538c2f: or al, cl
    rax = t131;

    // 0x180538c31: and al, r8b
    rax = t131;

    // 0x180538c37: or rax, rbx
    rax = v6999;

    // 0x180538c3a: imul rax, r14
    rax = v6896;

    // 0x180538c3e: add rax, r10
    rax = t132;

    // 0x180538c49: or r11, rdx
    r11 = v6791;

    // 0x180538c4c: or r11, qword ptr [rbp - 0x18]
    r11 = v4741;

    // 0x180538c50: or r11, r9
    r11 = v6427;

    // 0x180538c5b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3737;

    // 0x180538c69: sub rcx, r11
    rcx = v7058;

    // 0x180538c6c: mov rdi, rcx
    rdi = v7066;

    // 0x180538c6f: add r11, qword ptr [rbp - 0x118]
    r11 = v3716;

    // 0x180538c87: add rcx, rdi
    rcx = v7086;

    // 0x180538c92: or r13, qword ptr [rbp - 0x70]
    r13 = v6338;

    // 0x180538c96: mov rax, qword ptr [rbp - 0x148]
    rax = v3196;

    // 0x180538c9d: sub rax, r10
    rax = t133;

    // 0x180538ca0: or r13, rdx
    r13 = v7117;

    // 0x180538ca3: mov r8, rdx
    r8 = v6791;

    // 0x180538ca6: mov r11, qword ptr [rbp - 0x40]
    r11 = v6176;

    // 0x180538caa: or r13, r11
    r13 = v7134;

    // 0x180538cad: or r13, r9
    r13 = v7145;

    // 0x180538cb0: imul r13, rax
    r13 = v7126;

    // 0x180538cb4: add r13, r10
    r13 = t134;

    // 0x180538cbf: mov rax, r15
    rax = v6797;

    // 0x180538cc2: sub rax, r10
    rax = t135;

    // 0x180538cc9: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3558;

    // 0x180538cd0: sub rsi, r10
    rsi = t136;

    // 0x180538cd3: sub rsi, rax
    rsi = v7198;

    // 0x180538cda: add rsi, rax
    rsi = v7192;

    // 0x180538cdd: add rsi, r10
    rsi = v6892;

    // 0x180538ce8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3647;

    // 0x180538cef: mov rax, rdx
    rax = v7245;

    // 0x180538cf2: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3041;

    // 0x180538d00: add rax, rcx
    rax = v7249;

    // 0x180538d0b: mov rax, qword ptr [rbp - 0x150]
    rax = v3222;

    // 0x180538d12: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3609;

    // 0x180538d19: sub rcx, rax
    rcx = t137;

    // 0x180538d20: add rcx, rax
    rcx = v7282;

    // 0x180538d2b: mov rax, qword ptr [rbp - 0x160]
    rax = v3235;

    // 0x180538d32: mov rcx, r15
    rcx = v6797;

    // 0x180538d35: sub rcx, rax
    rcx = t138;

    // 0x180538d3c: add rcx, rax
    rcx = v7317;

    // 0x180538d51: mov r10, qword ptr [rbp - 0x168]
    r10 = v3261;

    // 0x180538d58: sub rax, r10
    rax = v7354;

    // 0x180538d60: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3248;

    // 0x180538d67: sbb rcx, rsi
    rcx = v7366;

    // 0x180538d72: add rax, r10
    rax = v7356;

    // 0x180538d88: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3274;

    // 0x180538d8f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4212;

    // 0x180538d99: mov rax, qword ptr [rbp - 0x20]
    rax = v6385;

    // 0x180538d9d: imul rax, rcx
    rax = v7428;

    // 0x180538da1: mov rsi, rdx
    rsi = v7245;

    // 0x180538db4: add rax, rsi
    rax = v7460;

    // 0x180538db7: sub rcx, rsi
    rcx = v7464;

    // 0x180538dbe: add rcx, rax
    rcx = v7480;

    // 0x180538dc9: mov rax, qword ptr [rbp - 0x90]
    rax = v3287;

    // 0x180538dd0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3575;

    // 0x180538dd7: sub rcx, rax
    rcx = t139;

    // 0x180538dde: add rcx, rax
    rcx = v7519;

    // 0x180538de9: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5147;

    // 0x180538df0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5664;

    // 0x180538df7: sub rdx, rcx
    rdx = t140;

    // 0x180538e04: add rax, rdx
    rax = t141;

    // 0x180538e07: mov r10, qword ptr [rbp - 0x28]
    r10 = v5633;

    // 0x180538e0f: mov rsi, rdi
    rsi = v7426;

    // 0x180538e12: sub rsi, rcx
    rsi = t142;

    // 0x180538e15: mov rdi, rcx
    rdi = v7554;

    // 0x180538e18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3105;

    // 0x180538e1f: sub rsi, rax
    rsi = v7584;

    // 0x180538e22: sub rsi, rdx
    rsi = t143;

    // 0x180538e2f: add rcx, rsi
    rcx = t144;

    // 0x180538e32: mov rsi, rdi
    rsi = v7592;

    // 0x180538e35: add rsi, rdx
    rsi = t145;

    // 0x180538e38: add rsi, rax
    rsi = v7624;

    // 0x180538e45: add rax, rsi
    rax = t146;

    // 0x180538e4c: add rax, rcx
    rax = v7642;

    // 0x180538e84: add rax, qword ptr [rbp - 0x48]
    rax = t147;

    // 0x180538e8c: mov r11, qword ptr [rbp - 0x178]
    r11 = v3144;

    // 0x180538ea3: add rcx, rax
    rcx = v7729;

    // 0x180538eb8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4741;

    // 0x180538ed8: add rcx, rdx
    rcx = v7770;

    // 0x180538ee0: sub rdx, rcx
    rdx = v7766;

    // 0x180538eed: add rsi, rdx
    rsi = v7792;

    // 0x180538ef4: sub rdx, rsi
    rdx = v7784;

    // 0x180538f01: add rdi, rdx
    rdi = v7814;

    // 0x180538f09: sub rdx, rdi
    rdx = v7806;

    // 0x180538f16: add r9, rdx
    r9 = v7836;

    // 0x180538f1d: sub rdx, r9
    rdx = v7828;

    // 0x180538f2a: add r10, rdx
    r10 = v7858;

    // 0x180538f31: add rax, r11
    rax = v7717;

    // 0x180538f34: add rax, rcx
    rax = v7872;

    // 0x180538f37: add rax, rsi
    rax = v7880;

    // 0x180538f3a: add rax, rdi
    rax = v7888;

    // 0x180538f3d: add rax, r9
    rax = v7896;

    // 0x180538f40: add rax, r10
    rax = v7904;

    // 0x180538f5b: pop rbp
    rbp = v2057;

    // 0x180399ed3: mov rsp, r12
    rsp = v6379;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6935;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6948;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6675;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6875;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7012;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7098;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7163;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7226;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7263;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7298;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7333;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7500;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7535;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7980;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7978;

    // 0x180185aad: mov rdx, rcx
    rdx = v7978;

    // 0x180185ab0: imul rdx, rax
    rdx = t148;

    // 0x180185ab4: mov r15, rdx
    r15 = v8130;

    // 0x180185ab7: shr r15, 0x20
    r15 = t149;

    // 0x180185abb: mov rcx, rdx
    rcx = v8130;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t150;

    // 0x180185ac2: shr r15, cl
    r15 = t151;

    // 0x180185ac5: xor r15, rdx
    r15 = t152;

    // 0x180185ac8: imul r15, rax
    r15 = t153;

    // 0x180185acc: xor r15, rbx
    r15 = t154;

    // 0x180185ad9: imul rax, r15
    rax = t155;

    // 0x180185ae4: neg rax
    rax = t156;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t157;

    // 0x180185b00: neg rax
    rax = t158;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t159;

    // 0x180185b1c: neg rax
    rax = t160;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t161;

    // 0x180185b38: neg rax
    rax = t162;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t163;

    // 0x180185b57: xor r8, rbx
    r8 = t164;

    // 0x180185b5a: xor r8, rax
    r8 = t165;

    // 0x180185b67: imul rax, r15
    rax = t166;

    // 0x180185b72: sub r9, rax
    r9 = t167;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t168;
    *(uint8_t*)0x7fff001fee4e = t169;
    *(uint8_t*)0x7fff001fee4d = t170;
    *(uint8_t*)0x7fff001fee4c = t171;
    *(uint8_t*)0x7fff001fee4b = t172;
    *(uint8_t*)0x7fff001fee4a = t173;
    *(uint8_t*)0x7fff001fee49 = t174;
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
    *(uint8_t*)0x7fff001fee7f = t175;
    *(uint8_t*)0x7fff001fee7e = t176;
    *(uint8_t*)0x7fff001fee7d = t177;
    *(uint8_t*)0x7fff001fee7c = t178;
    *(uint8_t*)0x7fff001fee7b = t179;
    *(uint8_t*)0x7fff001fee7a = t180;
    *(uint8_t*)0x7fff001fee79 = t181;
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
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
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
    *(uint8_t*)0x7fff001feebf = t189;
    *(uint8_t*)0x7fff001feebe = t190;
    *(uint8_t*)0x7fff001feebd = t191;
    *(uint8_t*)0x7fff001feebc = t192;
    *(uint8_t*)0x7fff001feebb = t193;
    *(uint8_t*)0x7fff001feeba = t194;
    *(uint8_t*)0x7fff001feeb9 = t195;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t196;
    *(uint8_t*)0x7fff001feec6 = t197;
    *(uint8_t*)0x7fff001feec5 = t198;
    *(uint8_t*)0x7fff001feec4 = t199;
    *(uint8_t*)0x7fff001feec3 = t200;
    *(uint8_t*)0x7fff001feec2 = t201;
    *(uint8_t*)0x7fff001feec1 = t202;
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
    *(uint8_t*)0x7fff001feee7 = t203;
    *(uint8_t*)0x7fff001feee6 = t204;
    *(uint8_t*)0x7fff001feee5 = t205;
    *(uint8_t*)0x7fff001feee4 = t206;
    *(uint8_t*)0x7fff001feee3 = t207;
    *(uint8_t*)0x7fff001feee2 = t208;
    *(uint8_t*)0x7fff001feee1 = t209;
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
    *(uint8_t*)0x7fff001feeff = t210;
    *(uint8_t*)0x7fff001feefe = t211;
    *(uint8_t*)0x7fff001feefd = t212;
    *(uint8_t*)0x7fff001feefc = t213;
    *(uint8_t*)0x7fff001feefb = t214;
    *(uint8_t*)0x7fff001feefa = t215;
    *(uint8_t*)0x7fff001feef9 = t216;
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
    *(uint8_t*)0x7fff001fef0f = t217;
    *(uint8_t*)0x7fff001fef0e = t218;
    *(uint8_t*)0x7fff001fef0d = t219;
    *(uint8_t*)0x7fff001fef0c = t220;
    *(uint8_t*)0x7fff001fef0b = t221;
    *(uint8_t*)0x7fff001fef0a = t222;
    *(uint8_t*)0x7fff001fef09 = t223;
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
    *(uint8_t*)0x7fff001fef37 = t224;
    *(uint8_t*)0x7fff001fef36 = t225;
    *(uint8_t*)0x7fff001fef35 = t226;
    *(uint8_t*)0x7fff001fef34 = t227;
    *(uint8_t*)0x7fff001fef33 = t228;
    *(uint8_t*)0x7fff001fef32 = t229;
    *(uint8_t*)0x7fff001fef31 = t230;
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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef7f = t238;
    *(uint8_t*)0x7fff001fef7e = t239;
    *(uint8_t*)0x7fff001fef7d = t240;
    *(uint8_t*)0x7fff001fef7c = t241;
    *(uint8_t*)0x7fff001fef7b = t242;
    *(uint8_t*)0x7fff001fef7a = t243;
    *(uint8_t*)0x7fff001fef79 = t244;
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
    *(uint8_t*)0x7fff001fefbf = t245;
    *(uint8_t*)0x7fff001fefbe = t246;
    *(uint8_t*)0x7fff001fefbd = t247;
    *(uint8_t*)0x7fff001fefbc = t248;
    *(uint8_t*)0x7fff001fefbb = t249;
    *(uint8_t*)0x7fff001fefba = t250;
    *(uint8_t*)0x7fff001fefb9 = t251;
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

    // 0x1803e5d7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816597b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816597c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180537e6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180537ea0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb60a241024a481b3;

    // 0x180537ea3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180537eb3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb60a241024a481b4;

    // 0x180537ebd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2836;

    // 0x180537ecd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe51388bbeae5ceae;

    // 0x180537ed4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2868;

    // 0x180537ee2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe51388bbeae5cead;

    // 0x180537eee: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2893;

    // 0x180537f05: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x180537f2c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x8085179efbee7572;

    // 0x180537f55: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x180537f64: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3041;

    // 0x180537f9a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x92;
    *(uint8_t*)0x7fff001fed76 = 0xd;
    *(uint8_t*)0x7fff001fed75 = 0xd4;
    *(uint8_t*)0x7fff001fed74 = 0x1b;
    *(uint8_t*)0x7fff001fed73 = 0x23;
    *(uint8_t*)0x7fff001fed72 = 0x11;
    *(uint8_t*)0x7fff001fed71 = 0xc;
    *(uint64_t*)0x7fff001fed70 = v3105;

    // 0x180537fa6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t252;
    *(uint8_t*)0x7fff001fee16 = t253;
    *(uint8_t*)0x7fff001fee15 = t254;
    *(uint8_t*)0x7fff001fee14 = t255;
    *(uint8_t*)0x7fff001fee13 = t256;
    *(uint8_t*)0x7fff001fee12 = t257;
    *(uint8_t*)0x7fff001fee11 = t258;
    *(uint64_t*)0x7fff001fee10 = v3118;

    // 0x180537faf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t259;
    *(uint8_t*)0x7fff001fedd6 = t260;
    *(uint8_t*)0x7fff001fedd5 = t261;
    *(uint8_t*)0x7fff001fedd4 = t262;
    *(uint8_t*)0x7fff001fedd3 = t263;
    *(uint8_t*)0x7fff001fedd2 = t264;
    *(uint8_t*)0x7fff001fedd1 = t265;
    *(uint64_t*)0x7fff001fedd0 = v3131;

    // 0x180537fb8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v3144;

    // 0x180537fc4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t266;
    *(uint8_t*)0x7fff001fed36 = t267;
    *(uint8_t*)0x7fff001fed35 = t268;
    *(uint8_t*)0x7fff001fed34 = t269;
    *(uint8_t*)0x7fff001fed33 = t270;
    *(uint8_t*)0x7fff001fed32 = t271;
    *(uint8_t*)0x7fff001fed31 = t272;
    *(uint64_t*)0x7fff001fed30 = v3157;

    // 0x180537fd3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t273;
    *(uint8_t*)0x7fff001fed16 = t274;
    *(uint8_t*)0x7fff001fed15 = t275;
    *(uint8_t*)0x7fff001fed14 = t276;
    *(uint8_t*)0x7fff001fed13 = t277;
    *(uint8_t*)0x7fff001fed12 = t278;
    *(uint8_t*)0x7fff001fed11 = t279;
    *(uint64_t*)0x7fff001fed10 = v3170;

    // 0x180537fe2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t280;
    *(uint8_t*)0x7fff001fed86 = t281;
    *(uint8_t*)0x7fff001fed85 = t282;
    *(uint8_t*)0x7fff001fed84 = t283;
    *(uint8_t*)0x7fff001fed83 = t284;
    *(uint8_t*)0x7fff001fed82 = t285;
    *(uint8_t*)0x7fff001fed81 = t286;
    *(uint64_t*)0x7fff001fed80 = v3183;

    // 0x180537ff1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t287;
    *(uint8_t*)0x7fff001fecee = t288;
    *(uint8_t*)0x7fff001feced = t289;
    *(uint8_t*)0x7fff001fecec = t290;
    *(uint8_t*)0x7fff001feceb = t291;
    *(uint8_t*)0x7fff001fecea = t292;
    *(uint8_t*)0x7fff001fece9 = t293;
    *(uint64_t*)0x7fff001fece8 = v3196;

    // 0x180538000: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t294;
    *(uint8_t*)0x7fff001fecfe = t295;
    *(uint8_t*)0x7fff001fecfd = t296;
    *(uint8_t*)0x7fff001fecfc = t297;
    *(uint8_t*)0x7fff001fecfb = t298;
    *(uint8_t*)0x7fff001fecfa = t299;
    *(uint8_t*)0x7fff001fecf9 = t300;
    *(uint64_t*)0x7fff001fecf8 = v3209;

    // 0x18053800f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t301;
    *(uint8_t*)0x7fff001fece6 = t302;
    *(uint8_t*)0x7fff001fece5 = t303;
    *(uint8_t*)0x7fff001fece4 = t304;
    *(uint8_t*)0x7fff001fece3 = t305;
    *(uint8_t*)0x7fff001fece2 = t306;
    *(uint8_t*)0x7fff001fece1 = t307;
    *(uint64_t*)0x7fff001fece0 = v3222;

    // 0x18053801e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t308;
    *(uint8_t*)0x7fff001fecd6 = t309;
    *(uint8_t*)0x7fff001fecd5 = t310;
    *(uint8_t*)0x7fff001fecd4 = t311;
    *(uint8_t*)0x7fff001fecd3 = t312;
    *(uint8_t*)0x7fff001fecd2 = t313;
    *(uint8_t*)0x7fff001fecd1 = t314;
    *(uint64_t*)0x7fff001fecd0 = v3235;

    // 0x18053802d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3248;

    // 0x18053803c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3261;

    // 0x18053804b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3274;

    // 0x18053805a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180538061: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t315;
    *(uint8_t*)0x7fff001feda6 = t316;
    *(uint8_t*)0x7fff001feda5 = t317;
    *(uint8_t*)0x7fff001feda4 = t318;
    *(uint8_t*)0x7fff001feda3 = t319;
    *(uint8_t*)0x7fff001feda2 = t320;
    *(uint8_t*)0x7fff001feda1 = t321;
    *(uint64_t*)0x7fff001feda0 = v3287;

    // 0x180538070: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t322;
    *(uint8_t*)0x7fff001fed7e = t323;
    *(uint8_t*)0x7fff001fed7d = t324;
    *(uint8_t*)0x7fff001fed7c = t325;
    *(uint8_t*)0x7fff001fed7b = t326;
    *(uint8_t*)0x7fff001fed7a = t327;
    *(uint8_t*)0x7fff001fed79 = t328;
    *(uint64_t*)0x7fff001fed78 = v3311;

    // 0x180538081: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v3097;

    // 0x180538170: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3558;

    // 0x18053817f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3575;

    // 0x18053818e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3592;

    // 0x18053819a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3609;

    // 0x1805381ab: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2977;

    // 0x1805381b3: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3647;

    // 0x1805381f2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xfa;
    *(uint8_t*)0x7fff001fed1e = 0x32;
    *(uint8_t*)0x7fff001fed1d = 0xa8;
    *(uint8_t*)0x7fff001fed1c = 0xa;
    *(uint8_t*)0x7fff001fed1b = 0xe6;
    *(uint8_t*)0x7fff001fed1a = 0xca;
    *(uint8_t*)0x7fff001fed19 = 0xcf;
    *(uint64_t*)0x7fff001fed18 = v3716;

    // 0x180538206: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0x80;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xe0;
    *(uint8_t*)0x7fff001fed21 = 0xe;
    *(uint64_t*)0x7fff001fed20 = v3737;

    // 0x18053820d: add qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t329;
    *(uint8_t*)0x7fff001fed7e = t330;
    *(uint8_t*)0x7fff001fed7d = t331;
    *(uint8_t*)0x7fff001fed7c = t332;
    *(uint8_t*)0x7fff001fed7b = t333;
    *(uint8_t*)0x7fff001fed7a = t334;
    *(uint8_t*)0x7fff001fed79 = t335;
    *(uint64_t*)0x7fff001fed78 = t336;

    // 0x180538224: mov ecx, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x180538227: and ecx, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x180538229: lea r14d, [r9 + 0x50]
    *(bytes<0>*)<sym> = t339;

    // 0x18053822d: and r14d, ebx
    *(bytes<0>*)<sym> = t340;

    // 0x180538237: mov r15d, r8d
    *(bytes<0>*)<sym> = t341;

    // 0x18053823a: and r15d, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x18053823d: cmp r14d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x180538240: adc r8d, 0
    *(bytes<0>*)<sym> = t344;

    // 0x18053824e: and ecx, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x180538257: mov esi, eax
    *(bytes<0>*)<sym> = t346;

    // 0x180538259: and esi, ebx
    *(bytes<0>*)<sym> = t347;

    // 0x18053825b: cmp ecx, r15d
    *(bytes<0>*)<sym> = t348;

    // 0x18053825e: adc eax, 0
    *(bytes<0>*)<sym> = t349;

    // 0x18053826e: and ebx, eax
    *(bytes<0>*)<sym> = t350;

    // 0x180538281: cmp esi, ebx
    *(bytes<0>*)<sym> = t351;

    // 0x180538287: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3959;

    // 0x180538293: movzx eax, cl
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x1805382d8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4064;

    // 0x180538359: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4212;

    // 0x1805383b6: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4315;

    // 0x1805383ee: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4377;

    // 0x18053851e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x47d740c06bb30227;

    // 0x18053852e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4741;

    // 0x180538630: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5043;

    // 0x18053866d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5118;

    // 0x18053867b: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t354;
    *(uint8_t*)0x7fff001fed46 = t355;
    *(uint8_t*)0x7fff001fed45 = t356;
    *(uint8_t*)0x7fff001fed44 = t357;
    *(uint8_t*)0x7fff001fed43 = t358;
    *(uint8_t*)0x7fff001fed42 = t359;
    *(uint8_t*)0x7fff001fed41 = t360;
    *(uint64_t*)0x7fff001fed40 = v5147;

    // 0x180538714: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x5c;
    *(uint8_t*)0x7fff001fed56 = 0x64;
    *(uint8_t*)0x7fff001fed55 = 0x53;
    *(uint8_t*)0x7fff001fed54 = 0xeb;
    *(uint8_t*)0x7fff001fed53 = 0x41;
    *(uint8_t*)0x7fff001fed52 = 0x8d;
    *(uint8_t*)0x7fff001fed51 = 0x7b;
    *(uint64_t*)0x7fff001fed50 = v5320;

    // 0x18053875a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x58;
    *(uint8_t*)0x7fff001fed5e = 0x8a;
    *(uint8_t*)0x7fff001fed5d = 0x61;
    *(uint8_t*)0x7fff001fed5c = 0xde;
    *(uint8_t*)0x7fff001fed5b = 0xf3;
    *(uint8_t*)0x7fff001fed5a = 0x3e;
    *(uint8_t*)0x7fff001fed59 = 0x63;
    *(uint64_t*)0x7fff001fed58 = v5400;

    // 0x18053876f: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x44;
    *(uint8_t*)0x7fff001fedce = 0x28;
    *(uint8_t*)0x7fff001fedcd = 0x5;
    *(uint8_t*)0x7fff001fedcc = 0x70;
    *(uint8_t*)0x7fff001fedcb = 0xe3;
    *(uint8_t*)0x7fff001fedca = 0xd5;
    *(uint8_t*)0x7fff001fedc9 = 0xf7;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x180538788: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5467;

    // 0x1805387d9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x94;
    *(uint8_t*)0x7fff001fed6e = 0x8a;
    *(uint8_t*)0x7fff001fed6d = 0xd8;
    *(uint8_t*)0x7fff001fed6c = 0x9;
    *(uint8_t*)0x7fff001fed6b = 0x1a;
    *(uint8_t*)0x7fff001fed6a = 0x6e;
    *(uint8_t*)0x7fff001fed69 = 0x17;
    *(uint64_t*)0x7fff001fed68 = v5569;

    // 0x180538814: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5633;

    // 0x180538822: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xea;
    *(uint8_t*)0x7fff001fed4e = 0x82;
    *(uint8_t*)0x7fff001fed4d = 0x2a;
    *(uint8_t*)0x7fff001fed4c = 0x40;
    *(uint8_t*)0x7fff001fed4b = 0xd7;
    *(uint8_t*)0x7fff001fed4a = 0x9d;
    *(uint8_t*)0x7fff001fed49 = 0xcc;
    *(uint64_t*)0x7fff001fed48 = v5664;

    // 0x180538913: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5934;

    // 0x180538963: cmp r13, rax
    *(bytes<0>*)<sym> = t361;

    // 0x1805389a1: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v6088;

    // 0x1805389af: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t362;
    *(uint8_t*)0x7fff001fedee = t363;
    *(uint8_t*)0x7fff001feded = t364;
    *(uint8_t*)0x7fff001fedec = t365;
    *(uint8_t*)0x7fff001fedeb = t366;
    *(uint8_t*)0x7fff001fedea = t367;
    *(uint8_t*)0x7fff001fede9 = t368;
    *(uint64_t*)0x7fff001fede8 = v6114;

    // 0x1805389d2: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6176;

    // 0x1805389f4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xd9;
    *(uint8_t*)0x7fff001fee26 = 0x1b;
    *(uint8_t*)0x7fff001fee25 = 0x36;
    *(uint8_t*)0x7fff001fee24 = 0x30;
    *(uint8_t*)0x7fff001fee23 = 0xdf;
    *(uint8_t*)0x7fff001fee22 = 0x93;
    *(uint8_t*)0x7fff001fee21 = 0x95;
    *(uint64_t*)0x7fff001fee20 = v6224;

    // 0x180538a11: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t369;
    *(uint8_t*)0x7fff001fede6 = t370;
    *(uint8_t*)0x7fff001fede5 = t371;
    *(uint8_t*)0x7fff001fede4 = t372;
    *(uint8_t*)0x7fff001fede3 = t373;
    *(uint8_t*)0x7fff001fede2 = t374;
    *(uint8_t*)0x7fff001fede1 = t375;
    *(uint64_t*)0x7fff001fede0 = v6268;

    // 0x180538a3f: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6318;

    // 0x180538a76: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6385;

    // 0x180538aaa: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t376;
    *(uint8_t*)0x7fff001fedd6 = t377;
    *(uint8_t*)0x7fff001fedd5 = t378;
    *(uint8_t*)0x7fff001fedd4 = t379;
    *(uint8_t*)0x7fff001fedd3 = t380;
    *(uint8_t*)0x7fff001fedd2 = t381;
    *(uint8_t*)0x7fff001fedd1 = t382;
    *(uint64_t*)0x7fff001fedd0 = v6468;

    // 0x180538c09: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xd9;
    *(uint8_t*)0x7fff001fee46 = 0x1b;
    *(uint8_t*)0x7fff001fee45 = 0x36;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0xdf;
    *(uint8_t*)0x7fff001fee42 = 0x93;
    *(uint8_t*)0x7fff001fee41 = 0x95;
    *(uint64_t*)0x7fff001fee40 = v6922;

    // 0x180538c11: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
    *(uint64_t*)0x7fff001fee48 = v6935;

    // 0x180538c1a: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t390;
    *(uint8_t*)0x7fff001fee7e = t391;
    *(uint8_t*)0x7fff001fee7d = t392;
    *(uint8_t*)0x7fff001fee7c = t393;
    *(uint8_t*)0x7fff001fee7b = t394;
    *(uint8_t*)0x7fff001fee7a = t395;
    *(uint8_t*)0x7fff001fee79 = t396;
    *(uint64_t*)0x7fff001fee78 = v6948;

    // 0x180538c1f: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t397;
    *(uint8_t*)0x7fff001feebe = t398;
    *(uint8_t*)0x7fff001feebd = t399;
    *(uint8_t*)0x7fff001feebc = t400;
    *(uint8_t*)0x7fff001feebb = t401;
    *(uint8_t*)0x7fff001feeba = t402;
    *(uint8_t*)0x7fff001feeb9 = t403;
    *(uint64_t*)0x7fff001feeb8 = v6675;

    // 0x180538c24: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x3;
    *(uint64_t*)0x7fff001feec0 = v6875;

    // 0x180538c41: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t404;
    *(uint8_t*)0x7fff001feee6 = t405;
    *(uint8_t*)0x7fff001feee5 = t406;
    *(uint8_t*)0x7fff001feee4 = t407;
    *(uint8_t*)0x7fff001feee3 = t408;
    *(uint8_t*)0x7fff001feee2 = t409;
    *(uint8_t*)0x7fff001feee1 = t410;
    *(uint64_t*)0x7fff001feee0 = v7012;

    // 0x180538c8a: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xf1;
    *(uint64_t*)0x7fff001feef8 = v7098;

    // 0x180538cb7: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t411;
    *(uint8_t*)0x7fff001fef0e = t412;
    *(uint8_t*)0x7fff001fef0d = t413;
    *(uint8_t*)0x7fff001fef0c = t414;
    *(uint8_t*)0x7fff001fef0b = t415;
    *(uint8_t*)0x7fff001fef0a = t416;
    *(uint8_t*)0x7fff001fef09 = t417;
    *(uint64_t*)0x7fff001fef08 = v7163;

    // 0x180538ce0: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
    *(uint64_t*)0x7fff001fef30 = v7226;

    // 0x180538d03: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7263;

    // 0x180538d23: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
    *(uint64_t*)0x7fff001fef60 = v7298;

    // 0x180538d3f: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t432;
    *(uint8_t*)0x7fff001fef7e = t433;
    *(uint8_t*)0x7fff001fef7d = t434;
    *(uint8_t*)0x7fff001fef7c = t435;
    *(uint8_t*)0x7fff001fef7b = t436;
    *(uint8_t*)0x7fff001fef7a = t437;
    *(uint8_t*)0x7fff001fef79 = t438;
    *(uint64_t*)0x7fff001fef78 = v7333;

    // 0x180538d78: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v7394;

    // 0x180538d80: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7386;

    // 0x180538dc1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7500;

    // 0x180538de1: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t439;
    *(uint8_t*)0x7fff001fefbe = t440;
    *(uint8_t*)0x7fff001fefbd = t441;
    *(uint8_t*)0x7fff001fefbc = t442;
    *(uint8_t*)0x7fff001fefbb = t443;
    *(uint8_t*)0x7fff001fefba = t444;
    *(uint8_t*)0x7fff001fefb9 = t445;
    *(uint64_t*)0x7fff001fefb8 = v7535;

    // 0x180538e4f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t446;
    *(uint8_t*)0x7fff001fefde = t447;
    *(uint8_t*)0x7fff001fefdd = t448;
    *(uint8_t*)0x7fff001fefdc = t449;
    *(uint8_t*)0x7fff001fefdb = t450;
    *(uint8_t*)0x7fff001fefda = t451;
    *(uint8_t*)0x7fff001fefd9 = t452;
    *(uint64_t*)0x7fff001fefd8 = v7654;

    // 0x180538e72: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7684;

    // 0x180538ea6: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7737;

    // 0x180399ed6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x180399edb;

    // 0x180399ee3: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x180399ee8;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t453;
    *(uint8_t*)0x7fff001feff6 = t454;
    *(uint8_t*)0x7fff001feff5 = t455;
    *(uint8_t*)0x7fff001feff4 = t456;
    *(uint8_t*)0x7fff001feff3 = t457;
    *(uint8_t*)0x7fff001feff2 = t458;
    *(uint8_t*)0x7fff001feff1 = t459;
    *(uint64_t*)0x7fff001feff0 = v7986;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xf1;
    *(uint64_t*)0x7fff001fefe8 = v7990;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8000;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t460;
    *(uint8_t*)0x7fff001fefde = t461;
    *(uint8_t*)0x7fff001fefdd = t462;
    *(uint8_t*)0x7fff001fefdc = t463;
    *(uint8_t*)0x7fff001fefdb = t464;
    *(uint8_t*)0x7fff001fefda = t465;
    *(uint8_t*)0x7fff001fefd9 = t466;
    *(uint64_t*)0x7fff001fefd8 = v8006;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t467;
    *(uint8_t*)0x7fff001fefd6 = t468;
    *(uint8_t*)0x7fff001fefd5 = t469;
    *(uint8_t*)0x7fff001fefd4 = t470;
    *(uint8_t*)0x7fff001fefd3 = t471;
    *(uint8_t*)0x7fff001fefd2 = t472;
    *(uint8_t*)0x7fff001fefd1 = t473;
    *(uint64_t*)0x7fff001fefd0 = v7964;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t474;
    *(uint8_t*)0x7fff001fefce = t475;
    *(uint8_t*)0x7fff001fefcd = t476;
    *(uint8_t*)0x7fff001fefcc = t477;
    *(uint8_t*)0x7fff001fefcb = t478;
    *(uint8_t*)0x7fff001fefca = t479;
    *(uint8_t*)0x7fff001fefc9 = t480;
    *(uint64_t*)0x7fff001fefc8 = v7998;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xb9e2c3ca6cb47db4: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t481;
    *(uint8_t*)0xe39c56547c94526 = t481;

    // 0xb9e2c3ca6cb47db6: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t482;
    *(uint8_t*)0xe39c56547c94526 = t482;

    // 0xb9e2c3ca6cb47db8: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t483;
    *(uint8_t*)0xe39c56547c94526 = t483;

    // 0xb9e2c3ca6cb47dba: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t484;
    *(uint8_t*)0xe39c56547c94526 = t484;

    // 0xb9e2c3ca6cb47dbc: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t485;
    *(uint8_t*)0xe39c56547c94526 = t485;

    // 0xb9e2c3ca6cb47dbe: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t486;
    *(uint8_t*)0xe39c56547c94526 = t486;

    // 0xb9e2c3ca6cb47dc0: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t487;
    *(uint8_t*)0xe39c56547c94526 = t487;

    // 0xb9e2c3ca6cb47dc2: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t488;
    *(uint8_t*)0xe39c56547c94526 = t488;

    // 0xb9e2c3ca6cb47dc4: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t489;
    *(uint8_t*)0xe39c56547c94526 = t489;

    // 0xb9e2c3ca6cb47dc6: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t490;
    *(uint8_t*)0xe39c56547c94526 = t490;

    // 0xb9e2c3ca6cb47dc8: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t491;
    *(uint8_t*)0xe39c56547c94526 = t491;

    // 0xb9e2c3ca6cb47dca: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t492;
    *(uint8_t*)0xe39c56547c94526 = t492;

    // 0xb9e2c3ca6cb47dcc: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t493;
    *(uint8_t*)0xe39c56547c94526 = t493;

    // 0xb9e2c3ca6cb47dce: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t494;
    *(uint8_t*)0xe39c56547c94526 = t494;

    // 0xb9e2c3ca6cb47dd0: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t495;
    *(uint8_t*)0xe39c56547c94526 = t495;

    // 0xb9e2c3ca6cb47dd2: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t496;
    *(uint8_t*)0xe39c56547c94526 = t496;

    // 0xb9e2c3ca6cb47dd4: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t497;
    *(uint8_t*)0xe39c56547c94526 = t497;

    // 0xb9e2c3ca6cb47dd6: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t498;
    *(uint8_t*)0xe39c56547c94526 = t498;

    // 0xb9e2c3ca6cb47dd8: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t499;
    *(uint8_t*)0xe39c56547c94526 = t499;

    // 0xb9e2c3ca6cb47dda: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t500;
    *(uint8_t*)0xe39c56547c94526 = t500;

    // 0xb9e2c3ca6cb47ddc: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t501;
    *(uint8_t*)0xe39c56547c94526 = t501;

    // 0xb9e2c3ca6cb47dde: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t502;
    *(uint8_t*)0xe39c56547c94526 = t502;

    // 0xb9e2c3ca6cb47de0: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t503;
    *(uint8_t*)0xe39c56547c94526 = t503;

    // 0xb9e2c3ca6cb47de2: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t504;
    *(uint8_t*)0xe39c56547c94526 = t504;

    // 0xb9e2c3ca6cb47de4: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t505;
    *(uint8_t*)0xe39c56547c94526 = t505;

    // 0xb9e2c3ca6cb47de6: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t506;
    *(uint8_t*)0xe39c56547c94526 = t506;

    // 0xb9e2c3ca6cb47de8: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t507;
    *(uint8_t*)0xe39c56547c94526 = t507;

    // 0xb9e2c3ca6cb47dea: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t508;
    *(uint8_t*)0xe39c56547c94526 = t508;

    // 0xb9e2c3ca6cb47dec: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t509;
    *(uint8_t*)0xe39c56547c94526 = t509;

    // 0xb9e2c3ca6cb47dee: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t510;
    *(uint8_t*)0xe39c56547c94526 = t510;

    // 0xb9e2c3ca6cb47df0: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t511;
    *(uint8_t*)0xe39c56547c94526 = t511;

    // 0xb9e2c3ca6cb47df2: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t512;
    *(uint8_t*)0xe39c56547c94526 = t512;

    // 0xb9e2c3ca6cb47df4: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t513;
    *(uint8_t*)0xe39c56547c94526 = t513;

    // 0xb9e2c3ca6cb47df6: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t514;
    *(uint8_t*)0xe39c56547c94526 = t514;

    // 0xb9e2c3ca6cb47df8: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t515;
    *(uint8_t*)0xe39c56547c94526 = t515;

    // 0xb9e2c3ca6cb47dfa: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t516;
    *(uint8_t*)0xe39c56547c94526 = t516;

    // 0xb9e2c3ca6cb47dfc: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t517;
    *(uint8_t*)0xe39c56547c94526 = t517;

    // 0xb9e2c3ca6cb47dfe: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t518;
    *(uint8_t*)0xe39c56547c94526 = t518;

    // 0xb9e2c3ca6cb47e00: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t519;
    *(uint8_t*)0xe39c56547c94526 = t519;

    // 0xb9e2c3ca6cb47e02: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t520;
    *(uint8_t*)0xe39c56547c94526 = t520;

    // 0xb9e2c3ca6cb47e04: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t521;
    *(uint8_t*)0xe39c56547c94526 = t521;

    // 0xb9e2c3ca6cb47e06: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t522;
    *(uint8_t*)0xe39c56547c94526 = t522;

    // 0xb9e2c3ca6cb47e08: add byte ptr [rax], al
    *(uint8_t*)0xe39c56547c94526 = t523;
    *(uint8_t*)0xe39c56547c94526 = t523;
```
