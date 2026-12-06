# Devirtualized pseudocode — chain driver_1403f73ab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f73ab` |
| seed | `0x2e3a39122a9d397` |
| insns_emulated | `3630` |
| expected_insns | `1011` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 994 |
| raw mem_writes | 6265 |
| stmts after lifting | 2303 |
| constant-only writes before fold | 1073 |
| constant-only writes after fold  | 1073 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 544 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259c4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2829)
    t2 = (v2841 - v2803)
    t3 = (v2853 + v2843)
    t4 = (v2861 * v2837)
    t5 = concat(extract<63:8>(v2403), 0x0)
    t6 = (v2949 - v2803)
    t7 = (v2853 + v2951)
    t8 = (v2959 - v2863)
    t9 = (v2822 + v2803)
   t10 = (v2975 + v2863)
   t11 = zext<?>(v2991)
   t12 = concat(extract<63:8>(v2992), 0x0)
   t13 = (v3026 + v2843)
   t14 = (v3034 * v2867)
   t15 = (v3026 + v2951)
   t16 = (v3040 - v3036)
   t17 = (v3017 + v2803)
   t18 = (v3056 + v3036)
   t19 = (v3095 + v2843)
   t20 = (v3103 * v2867)
   t21 = (v3095 + v2951)
   t22 = (v3109 - v3105)
   t23 = (v3086 + v2803)
   t24 = (v3125 + v3105)
   t25 = (v3166 + v2803)
   t26 = (v3175 + v2843)
   t27 = (v3202 * v2867)
   t28 = (v3175 + v2951)
   t29 = (v3208 - v3204)
   t30 = (v3204 + v3183)
   t31 = (v2843 + v3266)
   t32 = (v3266 + v2951)
   t33 = (v3274 * v2867)
   t34 = (v3282 - v3290)
   t35 = (v3257 + v2803)
   t36 = (v3302 + v3290)
   t37 = (v3372 * v2867)
   t38 = (v3386 - v3374)
   t39 = (v3402 + v3374)
   t40 = (v3460 * v2867)
   t41 = (v3468 - v3487)
   t42 = (v3503 + v3487)
   t43 = (v3558 - v2803)
   t44 = (v3616 - v3598)
   t45 = (v3551 + v3624)
   t46 = (v3640 + v3632)
   t47 = (v3588 * v2867)
   t48 = (v3642 + v3650)
   t49 = (v3664 + v3624)
   t50 = (v3671 - v3681)
   t51 = (v3693 + v3685)
   t52 = (v3598 + v2803)
   t53 = (v3703 + v3681)
   t54 = (v3753 - v3755)
   t55 = (v3746 + v3757)
   t56 = (v3773 + v3765)
   t57 = (v3785 + v3757)
   t58 = (v3792 - v3800)
   t59 = (v3812 + v3804)
   t60 = (v3800 + v3755)
   t61 = (v3840 ^ v3838)
   t62 = (v3842 * v3838)
   t63 = (v3853 >> 0x3c)
   t64 = (v3879 >> 0x2)
   t65 = zext<?>(v3890)
   t66 = (v3883 >> (zext<64>(extract<7:0>(v3855)) & 0x3f))
   t67 = (v3921 ^ v3919)
   t68 = (v3923 * v3919)
   t69 = (v3934 >> 0x3c)
   t70 = (v3943 >> 0x2)
   t71 = zext<?>(v3954)
   t72 = (v3947 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t73 = (v3893 ^ v3849)
   t74 = (v3964 * v3838)
   t75 = (v3957 ^ v3930)
   t76 = (v3975 * v3919)
   t77 = (v3988 ^ v3986)
   t78 = (v3990 * v3986)
   t79 = (v4001 >> 0x3c)
   t80 = (v4010 >> 0x2)
   t81 = zext<?>(v4021)
   t82 = (v4014 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t83 = (v4024 ^ v3997)
   t84 = (v4031 * v3986)
   t85 = (v4038 ^ v3982)
   t86 = (v4049 ^ v4042)
   t87 = (v4060 ^ v4058)
   t88 = (v4062 * v4058)
   t89 = (v4073 >> 0x3c)
   t90 = (v4082 >> 0x2)
   t91 = zext<?>(v4093)
   t92 = (v4086 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
   t93 = (v4096 ^ v4069)
   t94 = (v4103 * v4058)
   t95 = (v4110 ^ v3982)
   t96 = (v4121 ^ v4114)
   t97 = (v3971 ^ v3982)
   t98 = (v4195 + v4177)
   t99 = (v4130 | v4051)
  t100 = concat(0x0, ((v4228 == 1) ? 0x1 : 0x0))
  t101 = (v4249 ^ v4247)
  t102 = (v4251 * v4247)
  t103 = (v4262 >> 0x3c)
  t104 = (v4271 >> 0x2)
  t105 = zext<?>(v4282)
  t106 = (v4275 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
  t107 = (v4285 ^ v4258)
  t108 = (v4433 * v4247)
  t109 = (v4440 ^ v3982)
  t110 = (v4451 ^ v4444)
  t111 = concat(0x0, ((v4465 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4545)
  t113 = (v4717 * v4546)
  t114 = (v4916 - v4719)
  t115 = (v4931 + v4923)
  t116 = (v4945 ^ v4941)
  t117 = (v4947 * v4941)
  t118 = (v4958 >> 0x3c)
  t119 = (v4986 >> 0x20)
  t120 = zext<?>(v4997)
  t121 = (v4990 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
  t122 = (v5000 ^ v4954)
  t123 = (v5021 * v4941)
  t124 = (v5034 ^ v5032)
  t125 = (v5036 * v5032)
  t126 = (v5047 >> 0x3c)
  t127 = (v5056 >> 0x20)
  t128 = zext<?>(v5067)
  t129 = (v5060 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
  t130 = (v5070 ^ v5043)
  t131 = (v5077 * v5032)
  t132 = (v5084 ^ v5028)
  t133 = (v5095 ^ v5088)
  t134 = (v5106 ^ v5104)
  t135 = (v5108 * v5104)
  t136 = (v5119 >> 0x3c)
  t137 = (v5128 >> 0x20)
  t138 = zext<?>(v5139)
  t139 = (v5132 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
  t140 = (v5142 ^ v5115)
  t141 = (v5149 * v5104)
  t142 = (v5156 ^ v5028)
  t143 = (v5167 ^ v5160)
  t144 = (v5187 - v5019)
  t145 = concat(extract<63:8>(v5225), (extract<7:0>(v2829) & 0x1))
  t146 = zext<?>(v5235)
  t147 = (v5019 + v5221)
  t148 = (v5264 - v5249)
  t149 = (v5266 + 0x4acaa)
  t150 = (v5274 * v5236)
  t151 = (v5169 | v5097)
  t152 = concat(extract<63:8>(v5097), ((v5291 == 1) ? 0x1 : 0x0))
  t153 = concat(extract<63:8>(v5097), (((v5291 == 1) ? 0x1 : 0x0) & 0x1))
  t154 = (v5304 ^ v5302)
  t155 = (v5306 * v5302)
  t156 = (v5317 >> 0x3c)
  t157 = (v5326 >> 0x20)
  t158 = zext<?>(v5337)
  t159 = (v5330 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
  t160 = (v5340 ^ v5313)
  t161 = (v5347 * v5302)
  t162 = (v5354 ^ v5028)
  t163 = concat(0x0, ((v5373 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v5380)
  t165 = zext<?>(v5383)
  t166 = (v5404 ^ v5402)
  t167 = (v5406 * v5402)
  t168 = (v5417 >> 0x3c)
  t169 = (v5426 >> 0x20)
  t170 = zext<?>(v5437)
  t171 = (v5430 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
  t172 = (v5440 ^ v5413)
  t173 = (v5447 * v5402)
  t174 = (v5454 ^ v5028)
  t175 = (v5476 - v5019)
  t176 = (v5478 - v5251)
  t177 = (v5486 - v5282)
  t178 = (v5502 + v5494)
  t179 = (v5504 * v5384)
  t180 = (v5282 + v5512)
  t181 = (v5516 + v5249)
  t182 = (v5531 - v5529)
  t183 = (v6009 - v5019)
  t184 = (v6016 - v5221)
  t185 = (v6024 - v5282)
  t186 = (v6032 - v5512)
  t187 = (v6058 + v6050)
  t188 = (v5249 + v4292)
  t189 = (v6068 + v5516)
  t190 = (v6092 + v6084)
  t191 = (v6196 | v5384)
  t192 = (v6179 * v6203)
  t193 = (v6216 - v6210)
  t194 = (v6281 - v6283)
  t195 = (v6285 * v6293)
  t196 = (v6300 + v6283)
  t197 = (v6705 ^ v6701)
  t198 = (v6707 * v6701)
  t199 = (v6718 >> 0x3c)
  t200 = (v6727 >> 0x2)
  t201 = zext<?>(v6740)
  t202 = (v6733 >> (zext<64>(extract<7:0>(v6720)) & 0x3f))
  t203 = (v6750 * v6293)
  t204 = (v6743 ^ v6714)
  t205 = (v6775 * v6701)
  t206 = (v6788 ^ v6786)
  t207 = (v6790 * v6786)
  t208 = (v6801 >> 0x3c)
  t209 = (v6810 >> 0x2)
  t210 = zext<?>(v6821)
  t211 = (v6814 >> (zext<64>(extract<7:0>(v6803)) & 0x3f))
  t212 = (v6824 ^ v6797)
  t213 = (v6831 * v6786)
  t214 = (v6838 ^ v6782)
  t215 = (v6849 ^ v6842)
  t216 = (v6858 * v6851)
  t217 = (v6864 * v6851)
  t218 = (v6874 + v6866)
  t219 = (v6897 | v4223)
  t220 = concat(0x0, ((v6904 == 0) ? 0x1 : 0x0))
  t221 = (v6914 + v3183)
  t222 = (v6924 * v6882)
  t223 = (v6866 - v6931)
  t224 = (v6916 + v6935)
  t225 = (v6953 + v6935)
  t226 = (v6960 - v6968)
  t227 = (v6980 + v6972)
  t228 = (v6982 * v5236)
  t229 = (v6882 - v6931)
  t230 = (v7005 - v6968)
  t231 = (v7013 - v6990)
  t232 = (v7021 * v6998)
  t233 = (v6931 + v6860)
  t234 = (v7033 + v6968)
  t235 = (v7041 + v6990)
  t236 = (v7057 + v7049)
  t237 = (v7059 + v7029)
  t238 = -(v7077)
  t239 = (v7101 * v6293)
  t240 = (v7123 * v6203)
  t241 = (v7139 & v7135)
  t242 = (v7141 + v7141)
  t243 = (v7135 + v7137)
  t244 = (v7156 - v7148)
  t245 = (v7176 & v7174)
  t246 = (v7164 & v7174)
  t247 = (v7166 & v7174)
  t248 = (v7199 >> 0x26)
  t249 = (v7137 >> 0x25)
  t250 = zext<?>(v7215)
  t251 = concat(0x0, (((~(v7232) & ~(v7236)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7257)
  t253 = zext<?>(v7360)
  t254 = zext<?>(v7369)
  t255 = zext<?>(v7378)
  t256 = (v7379 << 0x26)
  t257 = (v7387 | v7192)
  t258 = (v7401 - v7131)
  t259 = (v7459 - v7461)
  t260 = (v7463 - v7450)
  t261 = (v7479 + v7471)
  t262 = (v7481 + v4177)
  t263 = (v7489 * v7497)
  t264 = (v7471 - v7499)
  t265 = (v7511 + v7503)
  t266 = (v7503 + v5458)
  t267 = (v7513 * v7529)
  t268 = (v7521 - v7531)
  t269 = (v7543 + v7535)
  t270 = (v7450 + v7461)
  t271 = (v7553 + v7499)
  t272 = (v7561 + v7531)
  t273 = (v7577 + v7569)
  t274 = (v7545 * v7587)
  t275 = (v7579 + v7589)
  t276 = (v7647 * v7497)
  t277 = (v7653 + v7649)
  t278 = (v7675 + v7667)
  t279 = (v7645 * v7689)
  t280 = (v7667 - v7685)
  t281 = (v7689 + v7695)
  t282 = (v7703 * v7529)
  t283 = (v7695 - v7711)
  t284 = (v7723 + v7715)
  t285 = (v7725 * v7587)
  t286 = (v7715 - v7733)
  t287 = (v7745 + v7737)
  t288 = (v7769 + v7767)
  t289 = (v7691 + v7612)
  t290 = (v7791 + v7685)
  t291 = (v7799 + v7711)
  t292 = (v7807 + v7733)
  t293 = (v7839 + v7831)
  t294 = (v7841 + v7275)
  t295 = (v8023 * v8021)
  t296 = (v8029 >> 0x20)
  t297 = (v8038 >> 0x3c)
  t298 = (v8031 >> (zext<64>(extract<7:0>(v8040)) & 0x3f))
  t299 = (v8047 ^ v8025)
  t300 = (v8056 * v8021)
  t301 = (v8063 ^ v8017)
  t302 = (v8019 << 0x30)
  t303 = (v8074 | v7913)
  t304 = (v8088 * v8067)
  t305 = -(v8090)
  t306 = (v8106 * v8067)
  t307 = (v8112 ^ v8017)
  t308 = (v8114 ^ v8108)
  t309 = (v8128 * v8067)
  t310 = (v8134 - v8130)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v2403)
  t375 = extract<55:48>(v2403)
  t376 = extract<47:40>(v2403)
  t377 = extract<39:32>(v2403)
  t378 = extract<31:24>(v2403)
  t379 = extract<23:16>(v2403)
  t380 = extract<15:8>(v2403)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v2805)
  t396 = extract<55:48>(v2805)
  t397 = extract<47:40>(v2805)
  t398 = extract<39:32>(v2805)
  t399 = extract<31:24>(v2805)
  t400 = extract<23:16>(v2805)
  t401 = extract<15:8>(v2805)
  t402 = (extract<31:0>(v2805) >> 0x1f)
  t403 = extract<31:0>(v2941)
  t404 = extract<63:56>(v3145)
  t405 = extract<55:48>(v3145)
  t406 = extract<47:40>(v3145)
  t407 = extract<39:32>(v3145)
  t408 = extract<31:24>(v3145)
  t409 = extract<23:16>(v3145)
  t410 = extract<15:8>(v3145)
  t411 = extract<63:56>(v3183)
  t412 = extract<55:48>(v3183)
  t413 = extract<47:40>(v3183)
  t414 = extract<39:32>(v3183)
  t415 = extract<31:24>(v3183)
  t416 = extract<23:16>(v3183)
  t417 = extract<15:8>(v3183)
  t418 = extract<63:56>(v3236)
  t419 = extract<55:48>(v3236)
  t420 = extract<47:40>(v3236)
  t421 = extract<39:32>(v3236)
  t422 = extract<31:24>(v3236)
  t423 = extract<23:16>(v3236)
  t424 = extract<15:8>(v3236)
  t425 = extract<63:56>(v3322)
  t426 = extract<55:48>(v3322)
  t427 = extract<47:40>(v3322)
  t428 = extract<39:32>(v3322)
  t429 = extract<31:24>(v3322)
  t430 = extract<23:16>(v3322)
  t431 = extract<15:8>(v3322)
  t432 = extract<63:56>(v3422)
  t433 = extract<55:48>(v3422)
  t434 = extract<47:40>(v3422)
  t435 = extract<39:32>(v3422)
  t436 = extract<31:24>(v3422)
  t437 = extract<23:16>(v3422)
  t438 = extract<15:8>(v3422)
  t439 = extract<63:56>(v2867)
  t440 = extract<55:48>(v2867)
  t441 = extract<47:40>(v2867)
  t442 = extract<39:32>(v2867)
  t443 = extract<31:24>(v2829)
  t444 = extract<23:16>(v2829)
  t445 = extract<15:8>(v2829)
  t446 = extract<63:56>(v3530)
  t447 = extract<55:48>(v3530)
  t448 = extract<47:40>(v3530)
  t449 = extract<39:32>(v3530)
  t450 = extract<31:24>(v3530)
  t451 = extract<23:16>(v3530)
  t452 = extract<15:8>(v3530)
  t453 = extract<63:56>(v2803)
  t454 = extract<55:48>(v2803)
  t455 = extract<47:40>(v2803)
  t456 = extract<39:32>(v2803)
  t457 = extract<31:24>(v2803)
  t458 = extract<23:16>(v2803)
  t459 = extract<15:8>(v2803)
  t460 = extract<63:56>(v3725)
  t461 = extract<55:48>(v3725)
  t462 = extract<47:40>(v3725)
  t463 = extract<39:32>(v3725)
  t464 = extract<31:24>(v3725)
  t465 = extract<23:16>(v3725)
  t466 = extract<15:8>(v3725)
  t467 = extract<31:0>(v3855)
  t468 = extract<63:56>(v3900)
  t469 = extract<55:48>(v3900)
  t470 = extract<47:40>(v3900)
  t471 = extract<39:32>(v3900)
  t472 = extract<31:24>(v3900)
  t473 = extract<23:16>(v3900)
  t474 = extract<15:8>(v3900)
  t475 = extract<31:0>(v3936)
  t476 = extract<31:0>(v4003)
  t477 = extract<31:0>(v4075)
  t478 = extract<63:56>(v4177)
  t479 = extract<55:48>(v4177)
  t480 = extract<47:40>(v4177)
  t481 = extract<39:32>(v4177)
  t482 = extract<31:24>(v4177)
  t483 = extract<23:16>(v4177)
  t484 = extract<15:8>(v4177)
  t485 = extract<63:56>(v4197)
  t486 = extract<55:48>(v4197)
  t487 = extract<47:40>(v4197)
  t488 = extract<39:32>(v4197)
  t489 = extract<31:24>(v4197)
  t490 = extract<23:16>(v4197)
  t491 = extract<15:8>(v4197)
  t492 = extract<63:56>(v4223)
  t493 = extract<55:48>(v4223)
  t494 = extract<47:40>(v4223)
  t495 = extract<39:32>(v4223)
  t496 = extract<31:24>(v4223)
  t497 = extract<23:16>(v4223)
  t498 = extract<15:8>(v4223)
  t499 = extract<31:0>(v4264)
  t500 = extract<63:56>(v4305)
  t501 = extract<55:48>(v4305)
  t502 = extract<47:40>(v4305)
  t503 = extract<39:32>(v4305)
  t504 = extract<31:24>(v4305)
  t505 = extract<23:16>(v4305)
  t506 = extract<15:8>(v4305)
  t507 = extract<63:56>(v4318)
  t508 = extract<55:48>(v4318)
  t509 = extract<47:40>(v4318)
  t510 = extract<39:32>(v4318)
  t511 = extract<31:24>(v4318)
  t512 = extract<23:16>(v4318)
  t513 = extract<15:8>(v4318)
  t514 = extract<63:56>(v4333)
  t515 = extract<55:48>(v4333)
  t516 = extract<47:40>(v4333)
  t517 = extract<39:32>(v4333)
  t518 = extract<31:24>(v4333)
  t519 = extract<23:16>(v4333)
  t520 = extract<15:8>(v4333)
  t521 = extract<63:56>(v4346)
  t522 = extract<55:48>(v4346)
  t523 = extract<47:40>(v4346)
  t524 = extract<39:32>(v4346)
  t525 = extract<31:24>(v4346)
  t526 = extract<23:16>(v4346)
  t527 = extract<15:8>(v4346)
  t528 = extract<63:56>(v4372)
  t529 = extract<55:48>(v4372)
  t530 = extract<47:40>(v4372)
  t531 = extract<39:32>(v4372)
  t532 = extract<31:24>(v4372)
  t533 = extract<23:16>(v4372)
  t534 = extract<15:8>(v4372)
  t535 = extract<63:56>(v4385)
  t536 = extract<55:48>(v4385)
  t537 = extract<47:40>(v4385)
  t538 = extract<39:32>(v4385)
  t539 = extract<31:24>(v4385)
  t540 = extract<23:16>(v4385)
  t541 = extract<15:8>(v4385)
  t542 = extract<63:56>(v4398)
  t543 = extract<55:48>(v4398)
  t544 = extract<47:40>(v4398)
  t545 = extract<39:32>(v4398)
  t546 = extract<31:24>(v4398)
  t547 = extract<23:16>(v4398)
  t548 = extract<15:8>(v4398)
  t549 = extract<63:56>(v4411)
  t550 = extract<55:48>(v4411)
  t551 = extract<47:40>(v4411)
  t552 = extract<39:32>(v4411)
  t553 = extract<31:24>(v4411)
  t554 = extract<23:16>(v4411)
  t555 = extract<15:8>(v4411)
  t556 = extract<63:56>(v4460)
  t557 = extract<55:48>(v4460)
  t558 = extract<47:40>(v4460)
  t559 = extract<39:32>(v4460)
  t560 = extract<31:24>(v4460)
  t561 = extract<23:16>(v4460)
  t562 = extract<15:8>(v4460)
  t563 = (extract<31:0>(v4478) & extract<31:0>(v4245))
  t564 = extract<63:56>(v4546)
  t565 = extract<55:48>(v4546)
  t566 = extract<47:40>(v4546)
  t567 = extract<39:32>(v4546)
  t568 = extract<31:24>(v4545)
  t569 = extract<23:16>(v4545)
  t570 = extract<15:8>(v4545)
  t571 = extract<31:0>(v4960)
  t572 = extract<31:0>(v5049)
  t573 = extract<31:0>(v5121)
  t574 = extract<63:56>(v5019)
  t575 = extract<55:48>(v5019)
  t576 = extract<47:40>(v5019)
  t577 = extract<39:32>(v5019)
  t578 = extract<31:24>(v5019)
  t579 = extract<23:16>(v5019)
  t580 = extract<15:8>(v5019)
  t581 = (extract<7:0>(v2829) & 0x1)
  t582 = zext<?>(v5234)
  t583 = extract<63:56>(v5236)
  t584 = extract<55:48>(v5236)
  t585 = extract<47:40>(v5236)
  t586 = extract<39:32>(v5236)
  t587 = extract<31:24>(v5235)
  t588 = extract<23:16>(v5235)
  t589 = extract<15:8>(v5235)
  t590 = extract<63:56>(v5221)
  t591 = extract<55:48>(v5221)
  t592 = extract<47:40>(v5221)
  t593 = extract<39:32>(v5221)
  t594 = extract<31:24>(v5221)
  t595 = extract<23:16>(v5221)
  t596 = extract<15:8>(v5221)
  t597 = extract<31:0>(v5319)
  t598 = (v5358 - v5365)
  t599 = (((v5291 == 1) ? 0x1 : 0x0) & 0x1)
  t600 = zext<?>(v5379)
  t601 = (extract<31:0>(v5377) & v5380)
  t602 = extract<63:56>(v5384)
  t603 = extract<55:48>(v5384)
  t604 = extract<47:40>(v5384)
  t605 = extract<39:32>(v5384)
  t606 = extract<31:24>(v5383)
  t607 = extract<23:16>(v5383)
  t608 = extract<15:8>(v5383)
  t609 = extract<31:0>(v5419)
  t610 = extract<63:56>(v5458)
  t611 = extract<55:48>(v5458)
  t612 = extract<47:40>(v5458)
  t613 = extract<39:32>(v5458)
  t614 = extract<31:24>(v5458)
  t615 = extract<23:16>(v5458)
  t616 = extract<15:8>(v5458)
  t617 = extract<63:56>(v5516)
  t618 = extract<55:48>(v5516)
  t619 = extract<47:40>(v5516)
  t620 = extract<39:32>(v5516)
  t621 = extract<31:24>(v5516)
  t622 = extract<23:16>(v5516)
  t623 = extract<15:8>(v5516)
  t624 = extract<63:56>(v6119)
  t625 = extract<55:48>(v6119)
  t626 = extract<47:40>(v6119)
  t627 = extract<39:32>(v6119)
  t628 = extract<31:24>(v6119)
  t629 = extract<23:16>(v6119)
  t630 = extract<15:8>(v6119)
  t631 = extract<63:56>(v6262)
  t632 = extract<55:48>(v6262)
  t633 = extract<47:40>(v6262)
  t634 = extract<39:32>(v6262)
  t635 = extract<31:24>(v6262)
  t636 = extract<23:16>(v6262)
  t637 = extract<15:8>(v6262)
  t638 = extract<63:56>(v6304)
  t639 = extract<55:48>(v6304)
  t640 = extract<47:40>(v6304)
  t641 = extract<39:32>(v6304)
  t642 = extract<31:24>(v6304)
  t643 = extract<23:16>(v6304)
  t644 = extract<15:8>(v6304)
  t645 = extract<31:0>(v6720)
  t646 = extract<63:56>(v6756)
  t647 = extract<55:48>(v6756)
  t648 = extract<47:40>(v6756)
  t649 = extract<39:32>(v6756)
  t650 = extract<31:24>(v6756)
  t651 = extract<23:16>(v6756)
  t652 = extract<15:8>(v6756)
  t653 = extract<31:0>(v6803)
  t654 = (extract<31:0>(v7208) & 0xfdee44)
  t655 = (v7192 - v7185)
  t656 = extract<63:56>(v7244)
  t657 = extract<55:48>(v7244)
  t658 = extract<47:40>(v7244)
  t659 = extract<39:32>(v7244)
  t660 = extract<31:24>(v7244)
  t661 = extract<23:16>(v7244)
  t662 = extract<15:8>(v7244)
  t663 = (extract<31:0>(v7238) | v7215)
  t664 = (v7185 - v7178)
  t665 = extract<63:56>(v7275)
  t666 = extract<55:48>(v7275)
  t667 = extract<47:40>(v7275)
  t668 = extract<39:32>(v7275)
  t669 = extract<31:24>(v7275)
  t670 = extract<23:16>(v7275)
  t671 = extract<15:8>(v7275)
  t672 = extract<63:56>(v7288)
  t673 = extract<55:48>(v7288)
  t674 = extract<47:40>(v7288)
  t675 = extract<39:32>(v7288)
  t676 = extract<31:24>(v7288)
  t677 = extract<23:16>(v7288)
  t678 = extract<15:8>(v7288)
  t679 = extract<63:56>(v7301)
  t680 = extract<55:48>(v7301)
  t681 = extract<47:40>(v7301)
  t682 = extract<39:32>(v7301)
  t683 = extract<31:24>(v7301)
  t684 = extract<23:16>(v7301)
  t685 = extract<15:8>(v7301)
  t686 = extract<63:56>(v7314)
  t687 = extract<55:48>(v7314)
  t688 = extract<47:40>(v7314)
  t689 = extract<39:32>(v7314)
  t690 = extract<31:24>(v7314)
  t691 = extract<23:16>(v7314)
  t692 = extract<15:8>(v7314)
  t693 = extract<63:56>(v7067)
  t694 = extract<55:48>(v7067)
  t695 = extract<47:40>(v7067)
  t696 = extract<39:32>(v7067)
  t697 = extract<31:24>(v7067)
  t698 = extract<23:16>(v7067)
  t699 = extract<15:8>(v7067)
  t700 = extract<63:56>(v7091)
  t701 = extract<55:48>(v7091)
  t702 = extract<47:40>(v7091)
  t703 = extract<39:32>(v7091)
  t704 = extract<31:24>(v7091)
  t705 = extract<23:16>(v7091)
  t706 = extract<15:8>(v7091)
  t707 = extract<63:56>(v7113)
  t708 = extract<55:48>(v7113)
  t709 = extract<47:40>(v7113)
  t710 = extract<39:32>(v7113)
  t711 = extract<31:24>(v7113)
  t712 = extract<23:16>(v7113)
  t713 = extract<15:8>(v7113)
  t714 = (extract<31:0>(v7201) + zext<?>(v7267))
  t715 = (v7360 - v7257)
  t716 = (v7369 + 0x7ef722)
  t717 = extract<63:56>(v7429)
  t718 = extract<55:48>(v7429)
  t719 = extract<47:40>(v7429)
  t720 = extract<39:32>(v7429)
  t721 = extract<31:24>(v7429)
  t722 = extract<23:16>(v7429)
  t723 = extract<15:8>(v7429)
  t724 = extract<63:56>(v7593)
  t725 = extract<55:48>(v7593)
  t726 = extract<47:40>(v7593)
  t727 = extract<39:32>(v7593)
  t728 = extract<31:24>(v7593)
  t729 = extract<23:16>(v7593)
  t730 = extract<15:8>(v7593)
  t731 = extract<63:56>(v7895)
  t732 = extract<55:48>(v7895)
  t733 = extract<47:40>(v7895)
  t734 = extract<39:32>(v7895)
  t735 = extract<31:24>(v7895)
  t736 = extract<23:16>(v7895)
  t737 = extract<15:8>(v7895)
  t738 = extract<63:56>(v7903)
  t739 = extract<55:48>(v7903)
  t740 = extract<47:40>(v7903)
  t741 = extract<39:32>(v7903)
  t742 = extract<31:24>(v7903)
  t743 = extract<23:16>(v7903)
  t744 = extract<15:8>(v7903)
  t745 = extract<63:56>(v7935)
  t746 = extract<55:48>(v7935)
  t747 = extract<47:40>(v7935)
  t748 = extract<39:32>(v7935)
  t749 = extract<31:24>(v7935)
  t750 = extract<23:16>(v7935)
  t751 = extract<15:8>(v7935)
  t752 = extract<63:56>(v7933)
  t753 = extract<55:48>(v7933)
  t754 = extract<47:40>(v7933)
  t755 = extract<39:32>(v7933)
  t756 = extract<31:24>(v7933)
  t757 = extract<23:16>(v7933)
  t758 = extract<15:8>(v7933)
  t759 = extract<7:0>(v8081)
  t760 = (0x2 * extract<7:0>(v8081))
  t761 = (0x3 * extract<7:0>(v8081))
  t762 = (0x4 * extract<7:0>(v8081))
  t763 = (0x5 * extract<7:0>(v8081))
  t764 = (0x6 * extract<7:0>(v8081))
  t765 = (0x7 * extract<7:0>(v8081))
  t766 = (0x8 * extract<7:0>(v8081))
  t767 = (0x9 * extract<7:0>(v8081))
  t768 = (0xa * extract<7:0>(v8081))
  t769 = (0xb * extract<7:0>(v8081))
  t770 = (0xc * extract<7:0>(v8081))
  t771 = (0xd * extract<7:0>(v8081))
  t772 = (0xe * extract<7:0>(v8081))
  t773 = (0xf * extract<7:0>(v8081))
  t774 = (0x10 * extract<7:0>(v8081))
  t775 = (0x11 * extract<7:0>(v8081))
  t776 = (0x12 * extract<7:0>(v8081))
  t777 = (0x13 * extract<7:0>(v8081))
  t778 = (0x14 * extract<7:0>(v8081))
  t779 = (0x15 * extract<7:0>(v8081))
  t780 = (0x16 * extract<7:0>(v8081))
  t781 = (0x17 * extract<7:0>(v8081))
  t782 = (0x18 * extract<7:0>(v8081))
  t783 = (0x19 * extract<7:0>(v8081))
  t784 = (0x1a * extract<7:0>(v8081))
  t785 = (0x1b * extract<7:0>(v8081))
  t786 = (0x1c * extract<7:0>(v8081))
  t787 = (0x1d * extract<7:0>(v8081))
  t788 = (0x1e * extract<7:0>(v8081))
  t789 = (0x1f * extract<7:0>(v8081))
  t790 = (0x20 * extract<7:0>(v8081))
  t791 = (0x21 * extract<7:0>(v8081))
  t792 = (0x22 * extract<7:0>(v8081))
  t793 = (0x23 * extract<7:0>(v8081))
  t794 = (0x24 * extract<7:0>(v8081))
  t795 = (0x25 * extract<7:0>(v8081))
  t796 = (0x26 * extract<7:0>(v8081))
  t797 = (0x27 * extract<7:0>(v8081))
  t798 = (0x28 * extract<7:0>(v8081))
  t799 = (0x29 * extract<7:0>(v8081))
  t800 = (0x2a * extract<7:0>(v8081))
  t801 = (0x2b * extract<7:0>(v8081))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140060166: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141166b77: mov rbp, rsp
    rbp = v2770;

    // 0x141166b85: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x141166b8d: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141166b9c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141166bb1: shr eax, 0x1f
    rax = t1;

    // 0x141166bb4: mov rcx, rax
    rcx = v2830;

    // 0x141166bbe: mov rdi, rax
    rdi = v2839;

    // 0x141166bc1: sub rdi, r15
    rdi = t2;

    // 0x141166bd1: lea rdx, [rsi + rdi]
    rdx = t3;

    // 0x141166bd5: imul rdx, rcx
    rdx = t4;

    // 0x141166bd9: mov r12, rcx
    r12 = v2837;

    // 0x141166bf0: mov r11, r8
    r11 = v2886;

    // 0x141166c1c: setb bl
    rbx = t5;

    // 0x141166c29: mov r8, rcx
    r8 = v2947;

    // 0x141166c2c: sub r8, r15
    r8 = t6;

    // 0x141166c2f: add rsi, r8
    rsi = t7;

    // 0x141166c32: sub rsi, rdx
    rsi = t8;

    // 0x141166c35: add r9, r15
    r9 = t9;

    // 0x141166c38: add r9, rdx
    r9 = t10;

    // 0x141166c3b: mov edx, ebx
    rdx = t11;

    // 0x141166c3d: or dl, r11b
    rdx = t12;

    // 0x141166c47: add r9, rsi
    r9 = v2983;

    // 0x141166c64: lea r11, [rsi + rdi]
    r11 = t13;

    // 0x141166c68: imul r11, r12
    r11 = t14;

    // 0x141166c6c: add rsi, r8
    rsi = t15;

    // 0x141166c6f: sub rsi, r11
    rsi = t16;

    // 0x141166c72: add r10, r15
    r10 = t17;

    // 0x141166c75: add r10, r11
    r10 = t18;

    // 0x141166c7c: add r10, rsi
    r10 = v3064;

    // 0x141166c99: lea r14, [r11 + rdi]
    r14 = t19;

    // 0x141166c9d: imul r14, r12
    r14 = t20;

    // 0x141166ca1: add r11, r8
    r11 = t21;

    // 0x141166ca4: sub r11, r14
    r11 = t22;

    // 0x141166ca7: add rsi, r15
    rsi = t23;

    // 0x141166caa: add rsi, r14
    rsi = t24;

    // 0x141166cb1: add rsi, r11
    rsi = v3133;

    // 0x141166cd2: add r14, r15
    r14 = t25;

    // 0x141166cdc: lea rsi, [r11 + rdi]
    rsi = t26;

    // 0x141166ce0: imul rsi, r12
    rsi = t27;

    // 0x141166ce4: add r11, r8
    r11 = t28;

    // 0x141166ce7: sub r11, rsi
    r11 = t29;

    // 0x141166cee: add rsi, r14
    rsi = t30;

    // 0x141166cf1: add rsi, r11
    rsi = v3228;

    // 0x141166d12: add rdi, r11
    rdi = t31;

    // 0x141166d15: add r11, r8
    r11 = t32;

    // 0x141166d18: imul rdi, r12
    rdi = t33;

    // 0x141166d1c: sub r11, rdi
    r11 = t34;

    // 0x141166d1f: add rsi, r15
    rsi = t35;

    // 0x141166d22: add rsi, rdi
    rsi = t36;

    // 0x141166d29: add rsi, r11
    rsi = v3310;

    // 0x141166d3d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x141166d41: mov r11, qword ptr [rbx + 0xc0]
    r11 = v2390;

    // 0x141166d5c: imul r8, r12
    r8 = t37;

    // 0x141166d66: sub rdi, r8
    rdi = t38;

    // 0x141166d6c: add rsi, r8
    rsi = t39;

    // 0x141166d73: add rsi, rdi
    rsi = v3410;

    // 0x141166da1: imul rax, r12
    rax = t40;

    // 0x141166da5: sub rdi, rax
    rdi = t41;

    // 0x141166db6: add r8, rax
    r8 = t42;

    // 0x141166db9: add r8, rdi
    r8 = v3522;

    // 0x141166dd0: mov rax, qword ptr [rbx + 0xa8]
    rax = v2315;

    // 0x141166e09: sub rax, r15
    rax = t43;

    // 0x141166e0c: sub rax, r8
    rax = t44;

    // 0x141166e0f: add rcx, rax
    rcx = t45;

    // 0x141166e1c: add rdx, rcx
    rdx = t46;

    // 0x141166e1f: imul rdi, r12
    rdi = t47;

    // 0x141166e23: add rdx, rdi
    rdx = t48;

    // 0x141166e33: add rcx, rax
    rcx = t49;

    // 0x141166e36: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2918;

    // 0x141166e3a: imul rdx, rsi
    rdx = v3654;

    // 0x141166e3e: sub rcx, rdx
    rcx = t50;

    // 0x141166e4b: add rax, rcx
    rax = t51;

    // 0x141166e4e: add r8, r15
    r8 = t52;

    // 0x141166e51: add r8, rdx
    r8 = t53;

    // 0x141166e54: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2886;

    // 0x141166e5c: add r8, rax
    r8 = v3711;

    // 0x141166e73: mov rdx, r11
    rdx = v3352;

    // 0x141166e76: mov r8, qword ptr [rbp - 0x90]
    r8 = v2805;

    // 0x141166e7d: sub rdx, r8
    rdx = t54;

    // 0x141166e80: add rcx, rdx
    rcx = t55;

    // 0x141166e8d: add rax, rcx
    rax = t56;

    // 0x141166e9d: add rcx, rdx
    rcx = t57;

    // 0x141166ea0: imul rax, rsi
    rax = v3775;

    // 0x141166ea4: sub rcx, rax
    rcx = t58;

    // 0x141166eb1: add rdx, rcx
    rdx = t59;

    // 0x141166eb4: mov rsi, r8
    rsi = v3755;

    // 0x141166eb7: add rax, r8
    rax = t60;

    // 0x141166ebe: mov r8, rdx
    r8 = v3832;

    // 0x141166ecb: mov r11, rsi
    r11 = v3822;

    // 0x141166ece: xor r11, rdi
    r11 = t61;

    // 0x141166ed1: imul r11, rdi
    r11 = t62;

    // 0x141166ed5: mov rdx, r11
    rdx = v3849;

    // 0x141166ed8: shr rdx, 0x3c
    rdx = t63;

    // 0x141166ee5: mov r12, r11
    r12 = v3849;

    // 0x141166eea: shr r12, cl
    r12 = t64;

    // 0x141166eed: mov ecx, edx
    rcx = t65;

    // 0x141166eef: shr r12, cl
    r12 = t66;

    // 0x141166ef2: add r8, rax
    r8 = v3824;

    // 0x141166f06: mov r14, rsi
    r14 = v3822;

    // 0x141166f09: xor r14, rax
    r14 = t67;

    // 0x141166f0c: imul r14, rax
    r14 = t68;

    // 0x141166f10: mov rdx, r14
    rdx = v3930;

    // 0x141166f13: shr rdx, 0x3c
    rdx = t69;

    // 0x141166f17: mov r8, r14
    r8 = v3930;

    // 0x141166f1c: shr r8, cl
    r8 = t70;

    // 0x141166f1f: mov ecx, edx
    rcx = t71;

    // 0x141166f21: shr r8, cl
    r8 = t72;

    // 0x141166f24: xor r12, r11
    r12 = t73;

    // 0x141166f27: imul r12, rdi
    r12 = t74;

    // 0x141166f2b: xor r8, r14
    r8 = t75;

    // 0x141166f2e: imul r8, rax
    r8 = t76;

    // 0x141166f3c: mov rdi, rsi
    rdi = v3822;

    // 0x141166f3f: xor rdi, rax
    rdi = t77;

    // 0x141166f42: imul rdi, rax
    rdi = t78;

    // 0x141166f46: mov rdx, rdi
    rdx = v3997;

    // 0x141166f49: shr rdx, 0x3c
    rdx = t79;

    // 0x141166f4d: mov r11, rdi
    r11 = v3997;

    // 0x141166f52: shr r11, cl
    r11 = t80;

    // 0x141166f55: mov ecx, edx
    rcx = t81;

    // 0x141166f57: shr r11, cl
    r11 = t82;

    // 0x141166f5a: xor r11, rdi
    r11 = t83;

    // 0x141166f5d: imul r11, rax
    r11 = t84;

    // 0x141166f61: xor r11, r8
    r11 = t85;

    // 0x141166f6e: xor r15, r11
    r15 = t86;

    // 0x141166f7b: mov rdi, rsi
    rdi = v3822;

    // 0x141166f7e: xor rdi, rax
    rdi = t87;

    // 0x141166f81: imul rdi, rax
    rdi = t88;

    // 0x141166f85: mov rdx, rdi
    rdx = v4069;

    // 0x141166f88: shr rdx, 0x3c
    rdx = t89;

    // 0x141166f8c: mov r11, rdi
    r11 = v4069;

    // 0x141166f91: shr r11, cl
    r11 = t90;

    // 0x141166f94: mov ecx, edx
    rcx = t91;

    // 0x141166f96: shr r11, cl
    r11 = t92;

    // 0x141166f99: xor r11, rdi
    r11 = t93;

    // 0x141166f9c: imul r11, rax
    r11 = t94;

    // 0x141166fa0: xor r11, r8
    r11 = t95;

    // 0x141166fad: xor rax, r11
    rax = t96;

    // 0x141166fb0: mov rcx, rax
    rcx = v4123;

    // 0x141166fd7: xor r12, r8
    r12 = t97;

    // 0x141166feb: add rdx, r12
    rdx = t98;

    // 0x141166ff5: or rcx, r15
    rcx = t99;

    // 0x141166fff: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x14116700a: sete r11b
    r11 = t100;

    // 0x141167018: mov r13, rsi
    r13 = v3822;

    // 0x14116701b: xor r13, r15
    r13 = t101;

    // 0x14116701e: imul r13, r15
    r13 = t102;

    // 0x141167022: mov rdx, r13
    rdx = v4258;

    // 0x141167025: shr rdx, 0x3c
    rdx = t103;

    // 0x141167029: mov r12, r13
    r12 = v4258;

    // 0x14116702e: shr r12, cl
    r12 = t104;

    // 0x141167031: mov ecx, edx
    rcx = t105;

    // 0x141167033: shr r12, cl
    r12 = t106;

    // 0x141167036: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141167040: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14116704b: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141167057: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x141167062: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14116706d: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x141167078: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141167083: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141167091: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14116709f: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1411670bb: xor r12, r13
    r12 = t107;

    // 0x1411670be: imul r12, r15
    r12 = t108;

    // 0x1411670c2: xor r12, r8
    r12 = t109;

    // 0x1411670d1: xor rcx, r12
    rcx = t110;

    // 0x1411670db: sete al
    rax = t111;

    // 0x1411670e8: mov r14, rsi
    r14 = v4331;

    // 0x1411670f2: mov rdx, r14
    rdx = v4491;

    // 0x1411670f9: mov r9, r14
    r9 = v4491;

    // 0x141167115: and eax, r11d
    rax = t112;

    // 0x141167130: mov r11, rsi
    r11 = v4331;

    // 0x14116713a: mov rdx, r11
    rdx = v4586;

    // 0x141167141: mov r8, r11
    r8 = v4586;

    // 0x14116716f: mov r11, rsi
    r11 = v4331;

    // 0x141167179: mov rdx, r11
    rdx = v4657;

    // 0x141167180: mov r14, r11
    r14 = v4657;

    // 0x1411671a4: mov r12, qword ptr [rbp - 0x38]
    r12 = v4197;

    // 0x1411671a8: imul r12, rax
    r12 = t113;

    // 0x1411671c0: mov r11, rsi
    r11 = v4331;

    // 0x1411671c3: mov r15, rsi
    r15 = v4331;

    // 0x1411671d4: mov rdx, r11
    rdx = v4763;

    // 0x1411671db: mov r14, r11
    r14 = v4763;

    // 0x1411671f5: mov rax, qword ptr [rbp - 0x40]
    rax = v3145;

    // 0x14116722c: mov rdi, r15
    rdi = v4743;

    // 0x141167236: mov rdx, rdi
    rdx = v4872;

    // 0x14116723d: mov r9, rdi
    r9 = v4872;

    // 0x141167254: sub r9, r12
    r9 = t114;

    // 0x141167261: add r11, r9
    r11 = t115;

    // 0x14116726e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4333;

    // 0x141167272: mov r8, r10
    r8 = v4943;

    // 0x141167275: xor r8, rdi
    r8 = t116;

    // 0x141167278: imul r8, rdi
    r8 = t117;

    // 0x14116727c: mov rsi, r8
    rsi = v4954;

    // 0x14116727f: shr rsi, 0x3c
    rsi = t118;

    // 0x141167283: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2818;

    // 0x14116728f: mov r9, r8
    r9 = v4954;

    // 0x141167294: shr r9, cl
    r9 = t119;

    // 0x141167297: mov ecx, esi
    rcx = t120;

    // 0x141167299: shr r9, cl
    r9 = t121;

    // 0x1411672a0: add r11, r12
    r11 = v4719;

    // 0x1411672a3: mov r14, r11
    r14 = v5011;

    // 0x1411672a6: xor r9, r8
    r9 = t122;

    // 0x1411672a9: imul r9, rdi
    r9 = t123;

    // 0x1411672b7: mov rdi, r10
    rdi = v4943;

    // 0x1411672ba: xor rdi, rax
    rdi = t124;

    // 0x1411672bd: imul rdi, rax
    rdi = t125;

    // 0x1411672c1: mov rsi, rdi
    rsi = v5043;

    // 0x1411672c4: shr rsi, 0x3c
    rsi = t126;

    // 0x1411672c8: mov r8, rdi
    r8 = v5043;

    // 0x1411672cd: shr r8, cl
    r8 = t127;

    // 0x1411672d0: mov ecx, esi
    rcx = t128;

    // 0x1411672d2: shr r8, cl
    r8 = t129;

    // 0x1411672d5: xor r8, rdi
    r8 = t130;

    // 0x1411672d8: imul r8, rax
    r8 = t131;

    // 0x1411672dc: xor r8, r9
    r8 = t132;

    // 0x1411672e9: xor rdi, r8
    rdi = t133;

    // 0x1411672f6: mov r8, r10
    r8 = v4943;

    // 0x1411672f9: xor r8, rax
    r8 = t134;

    // 0x1411672fc: imul r8, rax
    r8 = t135;

    // 0x141167300: mov rsi, r8
    rsi = v5115;

    // 0x141167303: shr rsi, 0x3c
    rsi = t136;

    // 0x141167307: mov r11, r8
    r11 = v5115;

    // 0x14116730c: shr r11, cl
    r11 = t137;

    // 0x14116730f: mov ecx, esi
    rcx = t138;

    // 0x141167311: shr r11, cl
    r11 = t139;

    // 0x141167314: xor r11, r8
    r11 = t140;

    // 0x141167317: imul r11, rax
    r11 = t141;

    // 0x14116731b: xor r11, r9
    r11 = t142;

    // 0x141167328: xor rcx, r11
    rcx = t143;

    // 0x14116732b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2918;

    // 0x141167341: sub r8, r14
    r8 = t144;

    // 0x14116734b: imul r8, rax
    r8 = v5200;

    // 0x14116734f: mov rax, qword ptr [rbp - 0x20]
    rax = v2867;

    // 0x141167353: and al, sil
    rax = t145;

    // 0x141167356: movzx eax, al
    rax = t146;

    // 0x14116735d: lea r15, [r14 + r8]
    r15 = t147;

    // 0x141167361: mov r13, r8
    r13 = v5221;

    // 0x141167375: sub r14, r15
    r14 = t148;

    // 0x141167378: add r14, 0x4acaa
    r14 = t149;

    // 0x14116737f: imul r14, rax
    r14 = t150;

    // 0x141167383: or rcx, rdi
    rcx = t151;

    // 0x141167386: sete dil
    rdi = t152;

    // 0x14116738a: and dil, sil
    rdi = t153;

    // 0x141167397: mov r11, r10
    r11 = v4943;

    // 0x14116739a: xor r11, r8
    r11 = t154;

    // 0x14116739d: imul r11, r8
    r11 = t155;

    // 0x1411673a1: mov rsi, r11
    rsi = v5313;

    // 0x1411673a4: shr rsi, 0x3c
    rsi = t156;

    // 0x1411673a8: mov r12, r11
    r12 = v5313;

    // 0x1411673ad: shr r12, cl
    r12 = t157;

    // 0x1411673b0: mov ecx, esi
    rcx = t158;

    // 0x1411673b2: shr r12, cl
    r12 = t159;

    // 0x1411673b5: xor r12, r11
    r12 = t160;

    // 0x1411673b8: imul r12, r8
    r12 = t161;

    // 0x1411673bc: xor r12, r9
    r12 = t162;

    // 0x1411673d1: sete al
    rax = t163;

    // 0x1411673d4: movzx ecx, dil
    rcx = t164;

    // 0x1411673d8: and eax, ecx
    rax = t165;

    // 0x1411673e8: mov r8, r10
    r8 = v4943;

    // 0x1411673eb: xor r8, rdi
    r8 = t166;

    // 0x1411673ee: imul r8, rdi
    r8 = t167;

    // 0x1411673f2: mov rsi, r8
    rsi = v5413;

    // 0x1411673f5: shr rsi, 0x3c
    rsi = t168;

    // 0x1411673f9: mov r10, r8
    r10 = v5413;

    // 0x1411673fe: shr r10, cl
    r10 = t169;

    // 0x141167401: mov ecx, esi
    rcx = t170;

    // 0x141167403: shr r10, cl
    r10 = t171;

    // 0x141167406: xor r10, r8
    r10 = t172;

    // 0x141167409: imul r10, rdi
    r10 = t173;

    // 0x14116740d: xor r10, r9
    r10 = t174;

    // 0x141167417: mov rcx, r10
    rcx = v5458;

    // 0x14116741a: sub rcx, qword ptr [rbp - 0x30]
    rcx = t175;

    // 0x14116741e: sub rcx, r13
    rcx = t176;

    // 0x141167421: sub rcx, r14
    rcx = t177;

    // 0x14116742e: add r13, rcx
    r13 = t178;

    // 0x141167431: imul r13, rax
    r13 = t179;

    // 0x141167435: lea rax, [r14 + r13]
    rax = t180;

    // 0x141167440: lea rcx, [rax + r15]
    rcx = t181;

    // 0x14116744e: sub rax, rcx
    rax = t182;

    // 0x141167451: mov rbx, rax
    rbx = v5533;

    // 0x14116745e: mov rax, qword ptr [rbp - 0x58]
    rax = v4359;

    // 0x141167462: mov rdi, rax
    rdi = v5545;

    // 0x141167465: xor rdi, r10
    rdi = v5543;

    // 0x14116746c: mov rsi, rdi
    rsi = v5556;

    // 0x141167473: mov r9, qword ptr [rbp - 0x28]
    r9 = v2818;

    // 0x141167480: mov r8, rdi
    r8 = v5556;

    // 0x14116749a: mov rsi, rax
    rsi = v5545;

    // 0x14116749d: xor rsi, r12
    rsi = v5615;

    // 0x1411674a4: mov r11, rsi
    r11 = v5626;

    // 0x1411674ab: mov rdi, rsi
    rdi = v5626;

    // 0x1411674d1: mov r11, rax
    r11 = v5545;

    // 0x1411674d4: xor r11, r10
    r11 = v5681;

    // 0x1411674db: mov rsi, r11
    rsi = v5692;

    // 0x1411674e2: mov r12, r11
    r12 = v5692;

    // 0x141167516: mov r9, qword ptr [rbp - 0x18]
    r9 = v2886;

    // 0x141167543: mov r8, qword ptr [rbp - 0x58]
    r8 = v4359;

    // 0x141167547: mov r11, r8
    r11 = v5811;

    // 0x14116754a: xor r11, r10
    r11 = v5809;

    // 0x141167551: mov rsi, r11
    rsi = v5822;

    // 0x141167558: mov r12, r11
    r12 = v5822;

    // 0x14116756f: mov rax, qword ptr [rbp - 0x50]
    rax = v3236;

    // 0x14116759d: mov rax, qword ptr [rbp - 0x48]
    rax = v3322;

    // 0x1411675b3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3422;

    // 0x1411675c2: mov r9, rsi
    r9 = v5943;

    // 0x1411675cf: xor r8, r10
    r8 = v5947;

    // 0x1411675d6: mov rax, r8
    rax = v5956;

    // 0x1411675dd: mov r12, r8
    r12 = v5956;

    // 0x1411675fa: sub r12, qword ptr [rbp - 0x30]
    r12 = t183;

    // 0x1411675fe: sub r12, qword ptr [rbp - 0xa8]
    r12 = t184;

    // 0x141167605: sub r12, r14
    r12 = t185;

    // 0x141167608: sub r12, r13
    r12 = t186;

    // 0x14116760b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5785;

    // 0x141167612: sub r12, rcx
    r12 = v6040;

    // 0x14116761f: add rax, r12
    rax = t187;

    // 0x141167622: add r15, qword ptr [rbp - 0x98]
    r15 = t188;

    // 0x141167629: add r15, qword ptr [rbp - 0xb0]
    r15 = t189;

    // 0x141167630: add r15, rcx
    r15 = v6076;

    // 0x14116763d: add rcx, r15
    rcx = t190;

    // 0x141167644: mov r12, r9
    r12 = v5991;

    // 0x14116764b: add rcx, rax
    rcx = v6094;

    // 0x141167652: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2818;

    // 0x14116765e: mov rax, r11
    rax = v5941;

    // 0x14116766b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4305;

    // 0x141167672: sub rdx, rax
    rdx = v6177;

    // 0x14116767d: or r14, qword ptr [rbp - 0x20]
    r14 = v5236;

    // 0x141167681: or r14, qword ptr [rbp - 0x10]
    r14 = t191;

    // 0x141167685: imul rdx, r14
    rdx = t192;

    // 0x141167689: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4372;

    // 0x14116768d: sub rcx, rax
    rcx = v6214;

    // 0x141167690: add rax, rdx
    rax = v6210;

    // 0x141167693: sub rcx, rdx
    rcx = t193;

    // 0x141167696: or r12, qword ptr [rbp - 0x88]
    r12 = v5772;

    // 0x1411676a5: add rcx, rax
    rcx = v6224;

    // 0x1411676ac: mov rax, qword ptr [rbp - 0x68]
    rax = v4318;

    // 0x1411676b0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4398;

    // 0x1411676b7: sub rax, rcx
    rax = t194;

    // 0x1411676ba: or r12, r14
    r12 = v6203;

    // 0x1411676bd: imul rax, r12
    rax = t195;

    // 0x1411676c1: add rax, rcx
    rax = t196;

    // 0x1411676cb: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4331;

    // 0x1411676ea: mov r9, rbx
    r9 = v6325;

    // 0x1411676f1: mov rdi, r11
    rdi = v5941;

    // 0x14116772c: or rcx, r15
    rcx = v6481;

    // 0x141167798: or rsi, r11
    rsi = v6677;

    // 0x14116779b: mov r9, qword ptr [rbp - 0x70]
    r9 = v4346;

    // 0x14116779f: sub r9, rsi
    r9 = v6691;

    // 0x1411677ac: mov r15, qword ptr [rbp - 0x90]
    r15 = v2805;

    // 0x1411677b3: mov r8, r15
    r8 = v6703;

    // 0x1411677b6: xor r8, rdi
    r8 = t197;

    // 0x1411677b9: imul r8, rdi
    r8 = t198;

    // 0x1411677bd: mov rdx, r8
    rdx = v6714;

    // 0x1411677c0: shr rdx, 0x3c
    rdx = t199;

    // 0x1411677c4: mov rax, r8
    rax = v6714;

    // 0x1411677cc: shr rax, cl
    rax = t200;

    // 0x1411677cf: mov ecx, edx
    rcx = t201;

    // 0x1411677d1: shr rax, cl
    rax = t202;

    // 0x1411677d4: mov rcx, r9
    rcx = v6693;

    // 0x1411677d7: imul rcx, r12
    rcx = t203;

    // 0x1411677db: add rcx, rsi
    rcx = v6752;

    // 0x1411677e2: xor rax, r8
    rax = t204;

    // 0x1411677e5: imul rax, rdi
    rax = t205;

    // 0x1411677f3: mov rdi, r15
    rdi = v6703;

    // 0x1411677f6: xor rdi, rsi
    rdi = t206;

    // 0x1411677f9: imul rdi, rsi
    rdi = t207;

    // 0x1411677fd: mov rdx, rdi
    rdx = v6797;

    // 0x141167800: shr rdx, 0x3c
    rdx = t208;

    // 0x141167804: mov r8, rdi
    r8 = v6797;

    // 0x141167809: shr r8, cl
    r8 = t209;

    // 0x14116780c: mov ecx, edx
    rcx = t210;

    // 0x14116780e: shr r8, cl
    r8 = t211;

    // 0x141167811: xor r8, rdi
    r8 = t212;

    // 0x141167814: imul r8, rsi
    r8 = t213;

    // 0x141167818: xor r8, rax
    r8 = t214;

    // 0x141167825: xor rcx, r8
    rcx = t215;

    // 0x141167832: imul rdx, rcx
    rdx = t216;

    // 0x141167840: imul rax, rcx
    rax = t217;

    // 0x14116784e: mov r10, qword ptr [rbp - 0x58]
    r10 = v4359;

    // 0x141167852: add rdi, r10
    rdi = v6870;

    // 0x141167855: add rdi, rax
    rdi = t218;

    // 0x14116785b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4460;

    // 0x141167862: or rcx, qword ptr [rbp - 0xe8]
    rcx = t219;

    // 0x141167873: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3530;

    // 0x14116787e: setne r8b
    r8 = t220;

    // 0x14116788c: add rsi, qword ptr [rbp - 0x128]
    rsi = t221;

    // 0x141167893: or r8, qword ptr [rbp - 0x40]
    r8 = v6912;

    // 0x141167897: imul r8, rdi
    r8 = t222;

    // 0x14116789b: sub rax, r8
    rax = t223;

    // 0x14116789e: add rsi, rax
    rsi = t224;

    // 0x1411678af: add r9, rax
    r9 = t225;

    // 0x1411678b2: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6943;

    // 0x1411678b7: sub r9, rsi
    r9 = t226;

    // 0x1411678c4: add rax, r9
    rax = t227;

    // 0x1411678c7: imul rax, qword ptr [rbp - 0x20]
    rax = t228;

    // 0x1411678cc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6240;

    // 0x1411678d0: mov r9, rcx
    r9 = v6994;

    // 0x1411678d3: or r9, qword ptr [rbp - 0x10]
    r9 = v5384;

    // 0x1411678d7: sub rdi, r8
    rdi = t229;

    // 0x1411678da: sub rdi, rsi
    rdi = t230;

    // 0x1411678dd: sub rdi, rax
    rdi = t231;

    // 0x1411678e0: imul rdi, r9
    rdi = t232;

    // 0x1411678e4: add r8, rdx
    r8 = t233;

    // 0x1411678e7: add r8, rsi
    r8 = t234;

    // 0x1411678ea: add r8, rax
    r8 = t235;

    // 0x1411678f7: add rdx, r8
    rdx = t236;

    // 0x1411678fa: add rdx, rdi
    rdx = t237;

    // 0x141167900: mov rax, qword ptr [rbp - 0xf0]
    rax = v4385;

    // 0x141167907: sub rdi, rax
    rdi = t238;

    // 0x14116790e: add rdi, rax
    rdi = v7077;

    // 0x141167911: mov rax, qword ptr [rbp - 0x48]
    rax = v5924;

    // 0x141167915: sub r15, rax
    r15 = v6703;

    // 0x141167918: imul r15, r12
    r15 = t239;

    // 0x14116791c: add r15, rax
    r15 = v7109;

    // 0x14116791f: mov r13, qword ptr [rbp - 0x100]
    r13 = v4411;

    // 0x141167926: sub r13, rbx
    r13 = v7121;

    // 0x141167929: imul r13, r14
    r13 = t240;

    // 0x141167937: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4333;

    // 0x14116793b: mov r8, rcx
    r8 = v7137;

    // 0x14116793e: and r8, rax
    r8 = t241;

    // 0x141167941: add r8, r8
    r8 = t242;

    // 0x141167944: add rax, rcx
    rax = t243;

    // 0x141167947: mov rsi, rax
    rsi = v7156;

    // 0x14116794a: sub rax, r8
    rax = t244;

    // 0x141167957: mov r9, rcx
    r9 = v7137;

    // 0x14116795a: and r9, r8
    r9 = t245;

    // 0x14116795d: and rsi, r8
    rsi = t246;

    // 0x141167960: and rax, r8
    rax = t247;

    // 0x141167963: mov r8, rcx
    r8 = v7137;

    // 0x141167966: shr r8, 0x26
    r8 = t248;

    // 0x14116796a: shr rcx, 0x25
    rcx = t249;

    // 0x14116796e: and ecx, 0xfdee44
    rcx = t250;

    // 0x14116797a: seta r10b
    r10 = t251;

    // 0x141167988: mov r14, qword ptr [rbp - 0x120]
    r14 = v3725;

    // 0x14116798f: mov r12, qword ptr [rbp - 0x118]
    r12 = v3900;

    // 0x14116799a: or r10d, ecx
    r10 = t252;

    // 0x1411679a0: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1411679a4: mov r14, qword ptr [rbp - 0x30]
    r14 = v6119;

    // 0x1411679ac: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6262;

    // 0x1411679b5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6304;

    // 0x1411679be: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6756;

    // 0x1411679e2: adc r8d, 0
    r8 = t253;

    // 0x1411679e6: sub r8d, r10d
    r8 = t254;

    // 0x1411679e9: add r8d, 0x7ef722
    r8 = t255;

    // 0x1411679f0: shl r8, 0x26
    r8 = t256;

    // 0x1411679f4: or r8, rax
    r8 = t257;

    // 0x1411679f7: sub r8, rbx
    r8 = v7394;

    // 0x1411679fa: sub r8, r13
    r8 = t258;

    // 0x141167a02: add r8, r13
    r8 = v7131;

    // 0x141167a05: add r8, rbx
    r8 = v7421;

    // 0x141167a1e: mov r9, qword ptr [rbp - 0x98]
    r9 = v4292;

    // 0x141167a25: mov rcx, r9
    rcx = v7457;

    // 0x141167a28: mov r8, qword ptr [rbp - 0x130]
    r8 = v2803;

    // 0x141167a2f: sub rcx, r8
    rcx = t259;

    // 0x141167a32: sub rcx, rax
    rcx = t260;

    // 0x141167a3f: add rdx, rcx
    rdx = t261;

    // 0x141167a42: add rdx, qword ptr [rbp - 0x108]
    rdx = t262;

    // 0x141167a49: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4546;

    // 0x141167a50: imul rdx, r11
    rdx = t263;

    // 0x141167a54: sub rcx, rdx
    rcx = t264;

    // 0x141167a61: add rsi, rcx
    rsi = t265;

    // 0x141167a64: add rcx, qword ptr [rbp - 0xd0]
    rcx = t266;

    // 0x141167a6b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5236;

    // 0x141167a6f: imul rsi, rbx
    rsi = t267;

    // 0x141167a73: sub rcx, rsi
    rcx = t268;

    // 0x141167a80: add rdi, rcx
    rdi = t269;

    // 0x141167a83: add rax, r8
    rax = t270;

    // 0x141167a86: add rax, rdx
    rax = t271;

    // 0x141167a89: add rax, rsi
    rax = t272;

    // 0x141167a96: add rcx, rax
    rcx = t273;

    // 0x141167a99: mov r8, qword ptr [rbp - 0x10]
    r8 = v5384;

    // 0x141167a9d: imul rdi, r8
    rdi = t274;

    // 0x141167aa1: add rcx, rdi
    rcx = t275;

    // 0x141167aac: mov r10, qword ptr [rbp - 0x138]
    r10 = v3352;

    // 0x141167ab3: mov rcx, r9
    rcx = v7457;

    // 0x141167ace: mov rcx, r11
    rcx = v7497;

    // 0x141167adb: imul r9, r11
    r9 = t276;

    // 0x141167ae9: add rax, r9
    rax = t277;

    // 0x141167af1: sub r9, rax
    r9 = v7649;

    // 0x141167afe: add rdx, r9
    rdx = t278;

    // 0x141167b01: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7677;

    // 0x141167b10: imul rcx, rsi
    rcx = t279;

    // 0x141167b14: sub r9, rdx
    r9 = t280;

    // 0x141167b17: add rsi, r9
    rsi = t281;

    // 0x141167b1a: imul rsi, rbx
    rsi = t282;

    // 0x141167b1e: sub r9, rsi
    r9 = t283;

    // 0x141167b2b: add rdi, r9
    rdi = t284;

    // 0x141167b2e: imul rdi, r8
    rdi = t285;

    // 0x141167b32: sub r9, rdi
    r9 = t286;

    // 0x141167b3f: add r8, r9
    r8 = t287;

    // 0x141167b4a: sub r9, r8
    r9 = v7737;

    // 0x141167b4d: mov r11, r9
    r11 = v7759;

    // 0x141167b5a: add r9, r11
    r9 = t288;

    // 0x141167b62: add rcx, r10
    rcx = t289;

    // 0x141167b65: add rcx, rax
    rcx = v7783;

    // 0x141167b68: add rcx, rdx
    rcx = t290;

    // 0x141167b6b: add rcx, rsi
    rcx = t291;

    // 0x141167b6e: add rcx, rdi
    rcx = t292;

    // 0x141167b71: add rcx, r8
    rcx = v7815;

    // 0x141167b74: add rcx, r9
    rcx = v7823;

    // 0x141167b81: add rax, rcx
    rax = t293;

    // 0x141167b84: add rax, r14
    rax = t294;

    // 0x141167b8e: pop rbp
    rbp = v2057;

    // 0x140448a8c: mov rsp, r12
    rsp = v7273;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7288;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7301;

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
    r9 = v7314;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7067;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7091;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7113;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7429;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7889;

    // 0x14014ff7b: mov rax, rcx
    rax = v7883;

    // 0x14014ff88: mov r10, rsi
    r10 = v8017;

    // 0x14014ff8b: imul r10, r8
    r10 = t295;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8025;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t296;

    // 0x14014ff96: mov rcx, r10
    rcx = v8025;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t297;

    // 0x14014ff9d: shr rbx, cl
    rbx = t298;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7939;

    // 0x14014ffa3: xor rbx, r10
    rbx = t299;

    // 0x14014ffa6: imul rbx, r8
    rbx = t300;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t301;

    // 0x14014ffad: shl rax, 0x30
    rax = t302;

    // 0x14014ffb1: or rax, r9
    rax = t303;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t304;

    // 0x14014ffc9: neg rcx
    rcx = t305;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t306;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t307;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t308;

    // 0x14014fff8: imul rdx, rbx
    rdx = t309;

    // 0x140150003: sub r9, rdx
    r9 = t310;

    // 0x140150006: mov rdx, rax
    rdx = v8081;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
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
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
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
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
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
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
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
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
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
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t353;
    *(uint8_t*)0x7fff001fef3e = t354;
    *(uint8_t*)0x7fff001fef3d = t355;
    *(uint8_t*)0x7fff001fef3c = t356;
    *(uint8_t*)0x7fff001fef3b = t357;
    *(uint8_t*)0x7fff001fef3a = t358;
    *(uint8_t*)0x7fff001fef39 = t359;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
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

    // 0x1403f73c2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140060177: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140060188: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141166b76: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141166b81: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141166b95: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t395;
    *(uint8_t*)0x7fff001feda6 = t396;
    *(uint8_t*)0x7fff001feda5 = t397;
    *(uint8_t*)0x7fff001feda4 = t398;
    *(uint8_t*)0x7fff001feda3 = t399;
    *(uint8_t*)0x7fff001feda2 = t400;
    *(uint8_t*)0x7fff001feda1 = t401;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141166bb1: shr eax, 0x1f
    *(bytes<0>*)<sym> = t402;

    // 0x141166be9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa32aab35e7f55b8a;

    // 0x141166bf3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2886;

    // 0x141166c04: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c22852462edbbc;

    // 0x141166c0b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2918;

    // 0x141166c19: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c22852462edbbb;

    // 0x141166c1f: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141166c3b: mov edx, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x141166cb4: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t404;
    *(uint8_t*)0x7fff001fedf6 = t405;
    *(uint8_t*)0x7fff001fedf5 = t406;
    *(uint8_t*)0x7fff001fedf4 = t407;
    *(uint8_t*)0x7fff001fedf3 = t408;
    *(uint8_t*)0x7fff001fedf2 = t409;
    *(uint8_t*)0x7fff001fedf1 = t410;
    *(uint64_t*)0x7fff001fedf0 = v3145;

    // 0x141166cd5: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t411;
    *(uint8_t*)0x7fff001fed0e = t412;
    *(uint8_t*)0x7fff001fed0d = t413;
    *(uint8_t*)0x7fff001fed0c = t414;
    *(uint8_t*)0x7fff001fed0b = t415;
    *(uint8_t*)0x7fff001fed0a = t416;
    *(uint8_t*)0x7fff001fed09 = t417;
    *(uint64_t*)0x7fff001fed08 = v3183;

    // 0x141166cf4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t418;
    *(uint8_t*)0x7fff001fede6 = t419;
    *(uint8_t*)0x7fff001fede5 = t420;
    *(uint8_t*)0x7fff001fede4 = t421;
    *(uint8_t*)0x7fff001fede3 = t422;
    *(uint8_t*)0x7fff001fede2 = t423;
    *(uint8_t*)0x7fff001fede1 = t424;
    *(uint64_t*)0x7fff001fede0 = v3236;

    // 0x141166d2c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t425;
    *(uint8_t*)0x7fff001fedee = t426;
    *(uint8_t*)0x7fff001feded = t427;
    *(uint8_t*)0x7fff001fedec = t428;
    *(uint8_t*)0x7fff001fedeb = t429;
    *(uint8_t*)0x7fff001fedea = t430;
    *(uint8_t*)0x7fff001fede9 = t431;
    *(uint64_t*)0x7fff001fede8 = v3322;

    // 0x141166d76: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t432;
    *(uint8_t*)0x7fff001fed5e = t433;
    *(uint8_t*)0x7fff001fed5d = t434;
    *(uint8_t*)0x7fff001fed5c = t435;
    *(uint8_t*)0x7fff001fed5b = t436;
    *(uint8_t*)0x7fff001fed5a = t437;
    *(uint8_t*)0x7fff001fed59 = t438;
    *(uint64_t*)0x7fff001fed58 = v3422;

    // 0x141166d9d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t439;
    *(uint8_t*)0x7fff001fee16 = t440;
    *(uint8_t*)0x7fff001fee15 = t441;
    *(uint8_t*)0x7fff001fee14 = t442;
    *(uint8_t*)0x7fff001fee13 = t443;
    *(uint8_t*)0x7fff001fee12 = t444;
    *(uint8_t*)0x7fff001fee11 = t445;
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x141166daf: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3352;

    // 0x141166dbc: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t446;
    *(uint8_t*)0x7fff001fed26 = t447;
    *(uint8_t*)0x7fff001fed25 = t448;
    *(uint8_t*)0x7fff001fed24 = t449;
    *(uint8_t*)0x7fff001fed23 = t450;
    *(uint8_t*)0x7fff001fed22 = t451;
    *(uint8_t*)0x7fff001fed21 = t452;
    *(uint64_t*)0x7fff001fed20 = v3530;

    // 0x141166e02: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t453;
    *(uint8_t*)0x7fff001fed06 = t454;
    *(uint8_t*)0x7fff001fed05 = t455;
    *(uint8_t*)0x7fff001fed04 = t456;
    *(uint8_t*)0x7fff001fed03 = t457;
    *(uint8_t*)0x7fff001fed02 = t458;
    *(uint8_t*)0x7fff001fed01 = t459;
    *(uint64_t*)0x7fff001fed00 = v2803;

    // 0x141166e5f: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t460;
    *(uint8_t*)0x7fff001fed16 = t461;
    *(uint8_t*)0x7fff001fed15 = t462;
    *(uint8_t*)0x7fff001fed14 = t463;
    *(uint8_t*)0x7fff001fed13 = t464;
    *(uint8_t*)0x7fff001fed12 = t465;
    *(uint8_t*)0x7fff001fed11 = t466;
    *(uint64_t*)0x7fff001fed10 = v3725;

    // 0x141166eed: mov ecx, edx
    *(bytes<0>*)<sym> = t467;

    // 0x141166ef5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t468;
    *(uint8_t*)0x7fff001fed1e = t469;
    *(uint8_t*)0x7fff001fed1d = t470;
    *(uint8_t*)0x7fff001fed1c = t471;
    *(uint8_t*)0x7fff001fed1b = t472;
    *(uint8_t*)0x7fff001fed1a = t473;
    *(uint8_t*)0x7fff001fed19 = t474;
    *(uint64_t*)0x7fff001fed18 = v3900;

    // 0x141166f1f: mov ecx, edx
    *(bytes<0>*)<sym> = t475;

    // 0x141166f55: mov ecx, edx
    *(bytes<0>*)<sym> = t476;

    // 0x141166f94: mov ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x141166fb3: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x81;
    *(uint8_t*)0x7fff001fee0e = 0x2d;
    *(uint8_t*)0x7fff001fee0d = 0x59;
    *(uint8_t*)0x7fff001fee0c = 0x20;
    *(uint8_t*)0x7fff001fee0b = 0x44;
    *(uint8_t*)0x7fff001fee0a = 0xa9;
    *(uint8_t*)0x7fff001fee09 = 0x28;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141166fda: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t478;
    *(uint8_t*)0x7fff001fed2e = t479;
    *(uint8_t*)0x7fff001fed2d = t480;
    *(uint8_t*)0x7fff001fed2c = t481;
    *(uint8_t*)0x7fff001fed2b = t482;
    *(uint8_t*)0x7fff001fed2a = t483;
    *(uint8_t*)0x7fff001fed29 = t484;
    *(uint64_t*)0x7fff001fed28 = v4177;

    // 0x141166fee: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t485;
    *(uint8_t*)0x7fff001fedfe = t486;
    *(uint8_t*)0x7fff001fedfd = t487;
    *(uint8_t*)0x7fff001fedfc = t488;
    *(uint8_t*)0x7fff001fedfb = t489;
    *(uint8_t*)0x7fff001fedfa = t490;
    *(uint8_t*)0x7fff001fedf9 = t491;
    *(uint64_t*)0x7fff001fedf8 = v4197;

    // 0x141166ff8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t492;
    *(uint8_t*)0x7fff001fed4e = t493;
    *(uint8_t*)0x7fff001fed4d = t494;
    *(uint8_t*)0x7fff001fed4c = t495;
    *(uint8_t*)0x7fff001fed4b = t496;
    *(uint8_t*)0x7fff001fed4a = t497;
    *(uint8_t*)0x7fff001fed49 = t498;
    *(uint64_t*)0x7fff001fed48 = v4223;

    // 0x141167031: mov ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x141167039: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc;
    *(uint8_t*)0x7fff001fed9e = 0x3f;
    *(uint8_t*)0x7fff001fed9d = 0x13;
    *(uint8_t*)0x7fff001fed9c = 0xc6;
    *(uint8_t*)0x7fff001fed9b = 0xa3;
    *(uint8_t*)0x7fff001fed9a = 0x30;
    *(uint8_t*)0x7fff001fed99 = 0x2b;
    *(uint64_t*)0x7fff001fed98 = v4292;

    // 0x141167044: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t500;
    *(uint8_t*)0x7fff001fed76 = t501;
    *(uint8_t*)0x7fff001fed75 = t502;
    *(uint8_t*)0x7fff001fed74 = t503;
    *(uint8_t*)0x7fff001fed73 = t504;
    *(uint8_t*)0x7fff001fed72 = t505;
    *(uint8_t*)0x7fff001fed71 = t506;
    *(uint64_t*)0x7fff001fed70 = v4305;

    // 0x14116704f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v4318;

    // 0x14116705e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t514;
    *(uint8_t*)0x7fff001fedb6 = t515;
    *(uint8_t*)0x7fff001fedb5 = t516;
    *(uint8_t*)0x7fff001fedb4 = t517;
    *(uint8_t*)0x7fff001fedb3 = t518;
    *(uint8_t*)0x7fff001fedb2 = t519;
    *(uint8_t*)0x7fff001fedb1 = t520;
    *(uint64_t*)0x7fff001fedb0 = v4333;

    // 0x141167069: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t521;
    *(uint8_t*)0x7fff001fedc6 = t522;
    *(uint8_t*)0x7fff001fedc5 = t523;
    *(uint8_t*)0x7fff001fedc4 = t524;
    *(uint8_t*)0x7fff001fedc3 = t525;
    *(uint8_t*)0x7fff001fedc2 = t526;
    *(uint8_t*)0x7fff001fedc1 = t527;
    *(uint64_t*)0x7fff001fedc0 = v4346;

    // 0x141167074: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4359;

    // 0x14116707f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t528;
    *(uint8_t*)0x7fff001fedd6 = t529;
    *(uint8_t*)0x7fff001fedd5 = t530;
    *(uint8_t*)0x7fff001fedd4 = t531;
    *(uint8_t*)0x7fff001fedd3 = t532;
    *(uint8_t*)0x7fff001fedd2 = t533;
    *(uint8_t*)0x7fff001fedd1 = t534;
    *(uint64_t*)0x7fff001fedd0 = v4372;

    // 0x14116708a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t535;
    *(uint8_t*)0x7fff001fed46 = t536;
    *(uint8_t*)0x7fff001fed45 = t537;
    *(uint8_t*)0x7fff001fed44 = t538;
    *(uint8_t*)0x7fff001fed43 = t539;
    *(uint8_t*)0x7fff001fed42 = t540;
    *(uint8_t*)0x7fff001fed41 = t541;
    *(uint64_t*)0x7fff001fed40 = v4385;

    // 0x141167098: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t542;
    *(uint8_t*)0x7fff001fed6e = t543;
    *(uint8_t*)0x7fff001fed6d = t544;
    *(uint8_t*)0x7fff001fed6c = t545;
    *(uint8_t*)0x7fff001fed6b = t546;
    *(uint8_t*)0x7fff001fed6a = t547;
    *(uint8_t*)0x7fff001fed69 = t548;
    *(uint64_t*)0x7fff001fed68 = v4398;

    // 0x1411670a6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t549;
    *(uint8_t*)0x7fff001fed36 = t550;
    *(uint8_t*)0x7fff001fed35 = t551;
    *(uint8_t*)0x7fff001fed34 = t552;
    *(uint8_t*)0x7fff001fed33 = t553;
    *(uint8_t*)0x7fff001fed32 = t554;
    *(uint8_t*)0x7fff001fed31 = t555;
    *(uint64_t*)0x7fff001fed30 = v4411;

    // 0x1411670b7: mov dword ptr [rcx + r9], r14d
    *(uint8_t*)0x213 = 0x0;
    *(uint8_t*)0x212 = 0x0;
    *(uint8_t*)0x211 = 0x0;
    *(uint8_t*)0x210 = 0x30;
    *(uint32_t*)0x210 = 0x30;

    // 0x1411670d4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t556;
    *(uint8_t*)0x7fff001fed56 = t557;
    *(uint8_t*)0x7fff001fed55 = t558;
    *(uint8_t*)0x7fff001fed54 = t559;
    *(uint8_t*)0x7fff001fed53 = t560;
    *(uint8_t*)0x7fff001fed52 = t561;
    *(uint8_t*)0x7fff001fed51 = t562;
    *(uint64_t*)0x7fff001fed50 = v4460;

    // 0x141167110: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x227 = 0x0;
    *(uint8_t*)0x226 = 0x0;
    *(uint8_t*)0x225 = 0x0;
    *(uint8_t*)0x224 = 0x0;
    *(uint8_t*)0x223 = 0x0;
    *(uint8_t*)0x222 = 0x0;
    *(uint8_t*)0x221 = 0x0;
    *(uint8_t*)0x220 = 0x0;
    *(uint8_t*)0x21f = 0x0;
    *(uint8_t*)0x21e = 0x0;
    *(uint8_t*)0x21d = 0x0;
    *(uint8_t*)0x21c = 0x0;
    *(uint8_t*)0x21b = 0x0;
    *(uint8_t*)0x21a = 0x0;
    *(uint8_t*)0x219 = 0x0;
    *(uint128_t*)0x218 = 0x0;

    // 0x141167115: and eax, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x141167118: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t564;
    *(uint8_t*)0x7fff001fed3e = t565;
    *(uint8_t*)0x7fff001fed3d = t566;
    *(uint8_t*)0x7fff001fed3c = t567;
    *(uint8_t*)0x7fff001fed3b = t568;
    *(uint8_t*)0x7fff001fed3a = t569;
    *(uint8_t*)0x7fff001fed39 = t570;
    *(uint64_t*)0x7fff001fed38 = v4546;

    // 0x1411671c6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v4331;

    // 0x1411671e0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x42;

    // 0x1411671f9: mov dword ptr [rcx + rax], edi
    *(uint8_t*)0x22b = 0x0;
    *(uint8_t*)0x22a = 0x0;
    *(uint8_t*)0x229 = 0x2;
    *(uint8_t*)0x228 = 0x0;
    *(uint32_t*)0x228 = 0x200;

    // 0x141167210: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa5e20ebdbf53a371;

    // 0x14116721e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4843;

    // 0x141167297: mov ecx, esi
    *(bytes<0>*)<sym> = t571;

    // 0x1411672d0: mov ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x14116730f: mov ecx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x14116733d: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t574;
    *(uint8_t*)0x7fff001fee06 = t575;
    *(uint8_t*)0x7fff001fee05 = t576;
    *(uint8_t*)0x7fff001fee04 = t577;
    *(uint8_t*)0x7fff001fee03 = t578;
    *(uint8_t*)0x7fff001fee02 = t579;
    *(uint8_t*)0x7fff001fee01 = t580;
    *(uint64_t*)0x7fff001fee00 = v5019;

    // 0x141167347: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5208;

    // 0x141167356: movzx eax, al
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x141167359: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t583;
    *(uint8_t*)0x7fff001fee16 = t584;
    *(uint8_t*)0x7fff001fee15 = t585;
    *(uint8_t*)0x7fff001fee14 = t586;
    *(uint8_t*)0x7fff001fee13 = t587;
    *(uint8_t*)0x7fff001fee12 = t588;
    *(uint8_t*)0x7fff001fee11 = t589;
    *(uint64_t*)0x7fff001fee10 = v5236;

    // 0x141167364: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t590;
    *(uint8_t*)0x7fff001fed8e = t591;
    *(uint8_t*)0x7fff001fed8d = t592;
    *(uint8_t*)0x7fff001fed8c = t593;
    *(uint8_t*)0x7fff001fed8b = t594;
    *(uint8_t*)0x7fff001fed8a = t595;
    *(uint8_t*)0x7fff001fed89 = t596;
    *(uint64_t*)0x7fff001fed88 = v5221;

    // 0x1411673b0: mov ecx, esi
    *(bytes<0>*)<sym> = t597;

    // 0x1411673c9: cmp r12, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x1411673d4: movzx ecx, dil
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x1411673d8: and eax, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1411673da: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t602;
    *(uint8_t*)0x7fff001fee26 = t603;
    *(uint8_t*)0x7fff001fee25 = t604;
    *(uint8_t*)0x7fff001fee24 = t605;
    *(uint8_t*)0x7fff001fee23 = t606;
    *(uint8_t*)0x7fff001fee22 = t607;
    *(uint8_t*)0x7fff001fee21 = t608;
    *(uint64_t*)0x7fff001fee20 = v5384;

    // 0x141167401: mov ecx, esi
    *(bytes<0>*)<sym> = t609;

    // 0x141167410: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t610;
    *(uint8_t*)0x7fff001fed66 = t611;
    *(uint8_t*)0x7fff001fed65 = t612;
    *(uint8_t*)0x7fff001fed64 = t613;
    *(uint8_t*)0x7fff001fed63 = t614;
    *(uint8_t*)0x7fff001fed62 = t615;
    *(uint8_t*)0x7fff001fed61 = t616;
    *(uint64_t*)0x7fff001fed60 = v5458;

    // 0x141167439: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t617;
    *(uint8_t*)0x7fff001fed86 = t618;
    *(uint8_t*)0x7fff001fed85 = t619;
    *(uint8_t*)0x7fff001fed84 = t620;
    *(uint8_t*)0x7fff001fed83 = t621;
    *(uint8_t*)0x7fff001fed82 = t622;
    *(uint8_t*)0x7fff001fed81 = t623;
    *(uint64_t*)0x7fff001fed80 = v5516;

    // 0x141167521: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5772;

    // 0x14116752c: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5785;

    // 0x141167573: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x23f = 0x0;
    *(uint8_t*)0x23e = 0x0;
    *(uint8_t*)0x23d = 0x0;
    *(uint8_t*)0x23c = 0x0;
    *(uint8_t*)0x23b = 0x0;
    *(uint8_t*)0x23a = 0x0;
    *(uint8_t*)0x239 = 0x0;
    *(uint8_t*)0x238 = 0x0;
    *(uint8_t*)0x237 = 0x0;
    *(uint8_t*)0x236 = 0x0;
    *(uint8_t*)0x235 = 0x0;
    *(uint8_t*)0x234 = 0x0;
    *(uint8_t*)0x233 = 0x0;
    *(uint8_t*)0x232 = 0x0;
    *(uint8_t*)0x231 = 0x0;
    *(uint128_t*)0x230 = 0x0;

    // 0x141167590: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x883dd8012fde94e1;

    // 0x1411675a5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5924;

    // 0x141167647: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5991;

    // 0x14116764e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t624;
    *(uint8_t*)0x7fff001fee06 = t625;
    *(uint8_t*)0x7fff001fee05 = t626;
    *(uint8_t*)0x7fff001fee04 = t627;
    *(uint8_t*)0x7fff001fee03 = t628;
    *(uint8_t*)0x7fff001fee02 = t629;
    *(uint8_t*)0x7fff001fee01 = t630;
    *(uint64_t*)0x7fff001fee00 = v6119;

    // 0x14116769d: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6240;

    // 0x1411676a8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t631;
    *(uint8_t*)0x7fff001fedd6 = t632;
    *(uint8_t*)0x7fff001fedd5 = t633;
    *(uint8_t*)0x7fff001fedd4 = t634;
    *(uint8_t*)0x7fff001fedd3 = t635;
    *(uint8_t*)0x7fff001fedd2 = t636;
    *(uint8_t*)0x7fff001fedd1 = t637;
    *(uint64_t*)0x7fff001fedd0 = v6262;

    // 0x1411676c4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t638;
    *(uint8_t*)0x7fff001fedce = t639;
    *(uint8_t*)0x7fff001fedcd = t640;
    *(uint8_t*)0x7fff001fedcc = t641;
    *(uint8_t*)0x7fff001fedcb = t642;
    *(uint8_t*)0x7fff001fedca = t643;
    *(uint8_t*)0x7fff001fedc9 = t644;
    *(uint64_t*)0x7fff001fedc8 = v6304;

    // 0x141167708: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141167711: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x14116773f: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xffc00000;

    // 0x14116774c: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x141167760: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffc00000;

    // 0x14116776d: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1411677cf: mov ecx, edx
    *(bytes<0>*)<sym> = t645;

    // 0x1411677de: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t646;
    *(uint8_t*)0x7fff001fedc6 = t647;
    *(uint8_t*)0x7fff001fedc5 = t648;
    *(uint8_t*)0x7fff001fedc4 = t649;
    *(uint8_t*)0x7fff001fedc3 = t650;
    *(uint8_t*)0x7fff001fedc2 = t651;
    *(uint8_t*)0x7fff001fedc1 = t652;
    *(uint64_t*)0x7fff001fedc0 = v6756;

    // 0x14116780c: mov ecx, edx
    *(bytes<0>*)<sym> = t653;

    // 0x14116796e: and ecx, 0xfdee44
    *(bytes<0>*)<sym> = t654;

    // 0x141167977: cmp rax, rsi
    *(bytes<0>*)<sym> = t655;

    // 0x141167996: mov qword ptr [r11 + r14], r12
    *(uint8_t*)0x7fff001ff00f = t656;
    *(uint8_t*)0x7fff001ff00e = t657;
    *(uint8_t*)0x7fff001ff00d = t658;
    *(uint8_t*)0x7fff001ff00c = t659;
    *(uint8_t*)0x7fff001ff00b = t660;
    *(uint8_t*)0x7fff001ff00a = t661;
    *(uint8_t*)0x7fff001ff009 = t662;
    *(uint64_t*)0x7fff001ff008 = v7244;

    // 0x14116799a: or r10d, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x14116799d: cmp rsi, r9
    *(bytes<0>*)<sym> = t664;

    // 0x1411679a8: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t665;
    *(uint8_t*)0x7fff001fee46 = t666;
    *(uint8_t*)0x7fff001fee45 = t667;
    *(uint8_t*)0x7fff001fee44 = t668;
    *(uint8_t*)0x7fff001fee43 = t669;
    *(uint8_t*)0x7fff001fee42 = t670;
    *(uint8_t*)0x7fff001fee41 = t671;
    *(uint64_t*)0x7fff001fee40 = v7275;

    // 0x1411679b0: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t672;
    *(uint8_t*)0x7fff001fee4e = t673;
    *(uint8_t*)0x7fff001fee4d = t674;
    *(uint8_t*)0x7fff001fee4c = t675;
    *(uint8_t*)0x7fff001fee4b = t676;
    *(uint8_t*)0x7fff001fee4a = t677;
    *(uint8_t*)0x7fff001fee49 = t678;
    *(uint64_t*)0x7fff001fee48 = v7288;

    // 0x1411679b9: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t679;
    *(uint8_t*)0x7fff001fee76 = t680;
    *(uint8_t*)0x7fff001fee75 = t681;
    *(uint8_t*)0x7fff001fee74 = t682;
    *(uint8_t*)0x7fff001fee73 = t683;
    *(uint8_t*)0x7fff001fee72 = t684;
    *(uint8_t*)0x7fff001fee71 = t685;
    *(uint64_t*)0x7fff001fee70 = v7301;

    // 0x1411679c2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t686;
    *(uint8_t*)0x7fff001fef2e = t687;
    *(uint8_t*)0x7fff001fef2d = t688;
    *(uint8_t*)0x7fff001fef2c = t689;
    *(uint8_t*)0x7fff001fef2b = t690;
    *(uint8_t*)0x7fff001fef2a = t691;
    *(uint8_t*)0x7fff001fef29 = t692;
    *(uint64_t*)0x7fff001fef28 = v7314;

    // 0x1411679ca: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t693;
    *(uint8_t*)0x7fff001fef36 = t694;
    *(uint8_t*)0x7fff001fef35 = t695;
    *(uint8_t*)0x7fff001fef34 = t696;
    *(uint8_t*)0x7fff001fef33 = t697;
    *(uint8_t*)0x7fff001fef32 = t698;
    *(uint8_t*)0x7fff001fef31 = t699;
    *(uint64_t*)0x7fff001fef30 = v7067;

    // 0x1411679d2: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t700;
    *(uint8_t*)0x7fff001fef46 = t701;
    *(uint8_t*)0x7fff001fef45 = t702;
    *(uint8_t*)0x7fff001fef44 = t703;
    *(uint8_t*)0x7fff001fef43 = t704;
    *(uint8_t*)0x7fff001fef42 = t705;
    *(uint8_t*)0x7fff001fef41 = t706;
    *(uint64_t*)0x7fff001fef40 = v7091;

    // 0x1411679da: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t707;
    *(uint8_t*)0x7fff001fef96 = t708;
    *(uint8_t*)0x7fff001fef95 = t709;
    *(uint8_t*)0x7fff001fef94 = t710;
    *(uint8_t*)0x7fff001fef93 = t711;
    *(uint8_t*)0x7fff001fef92 = t712;
    *(uint8_t*)0x7fff001fef91 = t713;
    *(uint64_t*)0x7fff001fef90 = v7113;

    // 0x1411679e2: adc r8d, 0
    *(bytes<0>*)<sym> = t714;

    // 0x1411679e6: sub r8d, r10d
    *(bytes<0>*)<sym> = t715;

    // 0x1411679e9: add r8d, 0x7ef722
    *(bytes<0>*)<sym> = t716;

    // 0x141167a08: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t717;
    *(uint8_t*)0x7fff001fefb6 = t718;
    *(uint8_t*)0x7fff001fefb5 = t719;
    *(uint8_t*)0x7fff001fefb4 = t720;
    *(uint8_t*)0x7fff001fefb3 = t721;
    *(uint8_t*)0x7fff001fefb2 = t722;
    *(uint8_t*)0x7fff001fefb1 = t723;
    *(uint64_t*)0x7fff001fefb0 = v7429;

    // 0x141167aa4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t724;
    *(uint8_t*)0x7fff001fefde = t725;
    *(uint8_t*)0x7fff001fefdd = t726;
    *(uint8_t*)0x7fff001fefdc = t727;
    *(uint8_t*)0x7fff001fefdb = t728;
    *(uint8_t*)0x7fff001fefda = t729;
    *(uint8_t*)0x7fff001fefd9 = t730;
    *(uint64_t*)0x7fff001fefd8 = v7593;

    // 0x141167ac6: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7626;

    // 0x140448a8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x8a;
    *(uint64_t*)0x7fff001fee38 = 0x140448a94;

    // 0x140448a9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x8a;
    *(uint64_t*)0x7fff001feff8 = 0x140448aa0;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t731;
    *(uint8_t*)0x7fff001feff6 = t732;
    *(uint8_t*)0x7fff001feff5 = t733;
    *(uint8_t*)0x7fff001feff4 = t734;
    *(uint8_t*)0x7fff001feff3 = t735;
    *(uint8_t*)0x7fff001feff2 = t736;
    *(uint8_t*)0x7fff001feff1 = t737;
    *(uint64_t*)0x7fff001feff0 = v7895;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t738;
    *(uint8_t*)0x7fff001fefee = t739;
    *(uint8_t*)0x7fff001fefed = t740;
    *(uint8_t*)0x7fff001fefec = t741;
    *(uint8_t*)0x7fff001fefeb = t742;
    *(uint8_t*)0x7fff001fefea = t743;
    *(uint8_t*)0x7fff001fefe9 = t744;
    *(uint64_t*)0x7fff001fefe8 = v7903;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t745;
    *(uint8_t*)0x7fff001fefe6 = t746;
    *(uint8_t*)0x7fff001fefe5 = t747;
    *(uint8_t*)0x7fff001fefe4 = t748;
    *(uint8_t*)0x7fff001fefe3 = t749;
    *(uint8_t*)0x7fff001fefe2 = t750;
    *(uint8_t*)0x7fff001fefe1 = t751;
    *(uint64_t*)0x7fff001fefe0 = v7935;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v7933;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;
```
