# Devirtualized pseudocode — chain driver_14038e7b7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e7b7` |
| seed | `0x9fd3bdf34d1faf6` |
| insns_emulated | `3507` |
| expected_insns | `1011` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4fcbd5f3da7c8bfe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 984 |
| raw mem_writes | 6021 |
| stmts after lifting | 2275 |
| constant-only writes before fold | 1045 |
| constant-only writes after fold  | 1045 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 541 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x636a05c122fcf288
   rcx = 0x20fa8d5eafcef63f
   rdx = 0x4fcbd5f3da7c7930
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4fcbd5f3da7c8c00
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
   t12 = concat(extract<63:8>(v2992), 0x1)
   t13 = (v2983 + v3003)
   t14 = (v3026 + v2843)
   t15 = (v3034 * v2867)
   t16 = (v3026 + v2951)
   t17 = (v3040 - v3036)
   t18 = (v3017 + v2803)
   t19 = (v3056 + v3036)
   t20 = (v3064 + v3072)
   t21 = (v3095 + v2843)
   t22 = (v3103 * v2867)
   t23 = (v3095 + v2951)
   t24 = (v3109 - v3105)
   t25 = (v3086 + v2803)
   t26 = (v3125 + v3105)
   t27 = (v3133 + v3141)
   t28 = (v3166 + v2803)
   t29 = (v3175 + v2843)
   t30 = (v3202 * v2867)
   t31 = (v3175 + v2951)
   t32 = (v3208 - v3204)
   t33 = (v3204 + v3183)
   t34 = (v3228 + v3224)
   t35 = (v2843 + v3266)
   t36 = (v3266 + v2951)
   t37 = (v3274 * v2867)
   t38 = (v3282 - v3290)
   t39 = (v3257 + v2803)
   t40 = (v3302 + v3290)
   t41 = (v3310 + v3318)
   t42 = (v3372 * v2867)
   t43 = (v3386 - v3374)
   t44 = (v3402 + v3374)
   t45 = (v3410 + v3418)
   t46 = (v3460 * v2867)
   t47 = (v3468 - v3487)
   t48 = (v3503 + v3487)
   t49 = (v3522 + v3499)
   t50 = (v3558 - v2803)
   t51 = (v3616 - v3598)
   t52 = (v3551 + v3624)
   t53 = (v3640 + v3632)
   t54 = (v3588 * v2867)
   t55 = (v3642 + v3650)
   t56 = (v3664 + v3624)
   t57 = (v3671 - v3681)
   t58 = (v3693 + v3685)
   t59 = (v3598 + v2803)
   t60 = (v3703 + v3681)
   t61 = (v3711 + v3721)
   t62 = (v3753 - v3755)
   t63 = (v3746 + v3757)
   t64 = (v3773 + v3765)
   t65 = (v3785 + v3757)
   t66 = (v3792 - v3800)
   t67 = (v3812 + v3804)
   t68 = (v3800 + v3755)
   t69 = (v3840 ^ v3838)
   t70 = (v3842 * v3838)
   t71 = (v3853 >> 0x3c)
   t72 = (v3879 >> 0x6)
   t73 = zext<?>(v3890)
   t74 = (v3883 >> (zext<64>(extract<7:0>(v3855)) & 0x3f))
   t75 = (v3836 + v3824)
   t76 = (v3921 ^ v3919)
   t77 = (v3923 * v3919)
   t78 = (v3934 >> 0x3c)
   t79 = (v3943 >> 0x6)
   t80 = zext<?>(v3954)
   t81 = (v3947 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t82 = (v3893 ^ v3849)
   t83 = (v3964 * v3838)
   t84 = (v3957 ^ v3930)
   t85 = (v3975 * v3919)
   t86 = (v3988 ^ v3986)
   t87 = (v3990 * v3986)
   t88 = (v4001 >> 0x3c)
   t89 = (v4010 >> 0x6)
   t90 = zext<?>(v4021)
   t91 = (v4014 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t92 = (v4024 ^ v3997)
   t93 = (v4031 * v3986)
   t94 = (v4038 ^ v3982)
   t95 = (v4049 ^ v4042)
   t96 = (v4060 ^ v4058)
   t97 = (v4062 * v4058)
   t98 = (v4073 >> 0x3c)
   t99 = (v4082 >> 0x6)
  t100 = zext<?>(v4093)
  t101 = (v4086 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
  t102 = (v4096 ^ v4069)
  t103 = (v4103 * v4058)
  t104 = (v4110 ^ v3982)
  t105 = (v4121 ^ v4114)
  t106 = (v3971 ^ v3982)
  t107 = (v4195 + v4177)
  t108 = (v4130 | v4051)
  t109 = concat(0x0, ((v4228 == 1) ? 0x1 : 0x0))
  t110 = (v4249 ^ v4247)
  t111 = (v4251 * v4247)
  t112 = (v4262 >> 0x3c)
  t113 = (v4271 >> 0x6)
  t114 = zext<?>(v4282)
  t115 = (v4275 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
  t116 = (v4285 ^ v4258)
  t117 = (v4433 * v4247)
  t118 = (v4440 ^ v3982)
  t119 = (v4451 ^ v4444)
  t120 = concat(0x0, ((v4465 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v4545)
  t122 = (v4717 * v4546)
  t123 = (v4916 - v4719)
  t124 = (v4931 + v4923)
  t125 = (v4945 ^ v4941)
  t126 = (v4947 * v4941)
  t127 = (v4958 >> 0x3c)
  t128 = (v4986 >> 0x1c)
  t129 = zext<?>(v4997)
  t130 = (v4990 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
  t131 = (v5000 ^ v4954)
  t132 = (v5021 * v4941)
  t133 = (v5034 ^ v5032)
  t134 = (v5036 * v5032)
  t135 = (v5047 >> 0x3c)
  t136 = (v5056 >> 0x1c)
  t137 = zext<?>(v5067)
  t138 = (v5060 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
  t139 = (v5070 ^ v5043)
  t140 = (v5077 * v5032)
  t141 = (v5084 ^ v5028)
  t142 = (v5095 ^ v5088)
  t143 = (v5106 ^ v5104)
  t144 = (v5108 * v5104)
  t145 = (v5119 >> 0x3c)
  t146 = (v5128 >> 0x1c)
  t147 = zext<?>(v5139)
  t148 = (v5132 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
  t149 = (v5142 ^ v5115)
  t150 = (v5149 * v5104)
  t151 = (v5156 ^ v5028)
  t152 = (v5167 ^ v5160)
  t153 = (v5187 - v5019)
  t154 = concat(extract<63:8>(v5225), (extract<7:0>(v2829) & 0x1))
  t155 = zext<?>(v5235)
  t156 = (v5019 + v5221)
  t157 = (v5264 - v5249)
  t158 = (v5266 + 0x4acaa)
  t159 = (v5274 * v5236)
  t160 = (v5169 | v5097)
  t161 = concat(extract<63:8>(v5097), ((v5291 == 1) ? 0x1 : 0x0))
  t162 = concat(extract<63:8>(v5097), (((v5291 == 1) ? 0x1 : 0x0) & 0x1))
  t163 = (v5304 ^ v5302)
  t164 = (v5306 * v5302)
  t165 = (v5317 >> 0x3c)
  t166 = (v5326 >> 0x1c)
  t167 = zext<?>(v5337)
  t168 = (v5330 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
  t169 = (v5340 ^ v5313)
  t170 = (v5347 * v5302)
  t171 = (v5354 ^ v5028)
  t172 = concat(0x0, ((v5373 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5380)
  t174 = zext<?>(v5383)
  t175 = (v5404 ^ v5402)
  t176 = (v5406 * v5402)
  t177 = (v5417 >> 0x3c)
  t178 = (v5426 >> 0x1c)
  t179 = zext<?>(v5437)
  t180 = (v5430 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
  t181 = (v5440 ^ v5413)
  t182 = (v5447 * v5402)
  t183 = (v5454 ^ v5028)
  t184 = (v5476 - v5019)
  t185 = (v5478 - v5251)
  t186 = (v5486 - v5282)
  t187 = (v5502 + v5494)
  t188 = (v5504 * v5384)
  t189 = (v5282 + v5512)
  t190 = (v5516 + v5249)
  t191 = (v5531 - v5529)
  t192 = concat(extract<63:8>(v5785), 0x0)
  t193 = (v6009 - v5019)
  t194 = (v6016 - v5221)
  t195 = (v6024 - v5282)
  t196 = (v6032 - v5512)
  t197 = (v6040 - v6048)
  t198 = (v6058 + v6050)
  t199 = (v5249 + v4292)
  t200 = (v6068 + v5516)
  t201 = (v6076 + v6048)
  t202 = (v6092 + v6084)
  t203 = (v6196 | v5384)
  t204 = (v6179 * v6203)
  t205 = (v6216 - v6210)
  t206 = (v6258 + v6224)
  t207 = (v6281 - v6283)
  t208 = (v6240 | v6203)
  t209 = (v6285 * v6293)
  t210 = (v6300 + v6283)
  t211 = (v6705 ^ v6701)
  t212 = (v6707 * v6701)
  t213 = (v6718 >> 0x3c)
  t214 = (v6727 >> 0x6)
  t215 = zext<?>(v6740)
  t216 = (v6733 >> (zext<64>(extract<7:0>(v6720)) & 0x3f))
  t217 = (v6750 * v6293)
  t218 = (v6743 ^ v6714)
  t219 = (v6775 * v6701)
  t220 = (v6788 ^ v6786)
  t221 = (v6790 * v6786)
  t222 = (v6801 >> 0x3c)
  t223 = (v6810 >> 0x6)
  t224 = zext<?>(v6821)
  t225 = (v6814 >> (zext<64>(extract<7:0>(v6803)) & 0x3f))
  t226 = (v6824 ^ v6797)
  t227 = (v6831 * v6786)
  t228 = (v6838 ^ v6782)
  t229 = (v6849 ^ v6842)
  t230 = (v6858 * v6851)
  t231 = (v6864 * v6851)
  t232 = (v6874 + v6866)
  t233 = (v6897 | v4223)
  t234 = concat(0x0, ((v6904 == 0) ? 0x1 : 0x0))
  t235 = (v6914 + v3183)
  t236 = (v6924 * v6882)
  t237 = (v6866 - v6931)
  t238 = (v6916 + v6935)
  t239 = (v6953 + v6935)
  t240 = (v6960 - v6968)
  t241 = (v6980 + v6972)
  t242 = (v6982 * v5236)
  t243 = (v6996 | v5384)
  t244 = (v6882 - v6931)
  t245 = (v7005 - v6968)
  t246 = (v7013 - v6990)
  t247 = (v7021 * v6998)
  t248 = (v6931 + v6860)
  t249 = (v7033 + v6968)
  t250 = (v7041 + v6990)
  t251 = (v7057 + v7049)
  t252 = (v7059 + v7029)
  t253 = -(v7077)
  t254 = (v7087 + v7077)
  t255 = (v7101 * v6293)
  t256 = (v7123 * v6203)
  t257 = (v7139 & v7135)
  t258 = (v7141 + v7141)
  t259 = (v7135 + v7137)
  t260 = (v7156 - v7148)
  t261 = (v7176 & v7174)
  t262 = (v7164 & v7174)
  t263 = (v7166 & v7174)
  t264 = (v7199 >> 0x26)
  t265 = (v7137 >> 0x25)
  t266 = zext<?>(v7215)
  t267 = concat(0x0, (((~(v7232) & ~(v7236)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v7257)
  t269 = zext<?>(v7360)
  t270 = zext<?>(v7369)
  t271 = zext<?>(v7378)
  t272 = (v7379 << 0x26)
  t273 = (v7387 | v7192)
  t274 = (v7401 - v7131)
  t275 = (v7417 + v7131)
  t276 = (v7459 - v7461)
  t277 = (v7463 - v7450)
  t278 = (v7479 + v7471)
  t279 = (v7481 + v4177)
  t280 = (v7489 * v7497)
  t281 = (v7471 - v7499)
  t282 = (v7511 + v7503)
  t283 = (v7503 + v5458)
  t284 = (v7513 * v7529)
  t285 = (v7521 - v7531)
  t286 = (v7543 + v7535)
  t287 = (v7450 + v7461)
  t288 = (v7553 + v7499)
  t289 = (v7561 + v7531)
  t290 = (v7577 + v7569)
  t291 = (v7545 * v7587)
  t292 = (v7579 + v7589)
  t293 = (v7647 * v7497)
  t294 = (v7653 + v7649)
  t295 = (v7675 + v7667)
  t296 = (v7645 * v7689)
  t297 = (v7667 - v7685)
  t298 = (v7689 + v7695)
  t299 = (v7703 * v7529)
  t300 = (v7695 - v7711)
  t301 = (v7723 + v7715)
  t302 = (v7725 * v7587)
  t303 = (v7715 - v7733)
  t304 = (v7745 + v7737)
  t305 = (v7737 - v7755)
  t306 = (v7769 + v7767)
  t307 = (v7691 + v7612)
  t308 = (v7791 + v7685)
  t309 = (v7799 + v7711)
  t310 = (v7807 + v7733)
  t311 = (v7815 + v7755)
  t312 = (v7839 + v7831)
  t313 = (v7841 + v7275)
  t314 = (v7997 * v7995)
  t315 = (v8003 >> 0x20)
  t316 = (v8012 >> 0x3c)
  t317 = (v8005 >> (zext<64>(extract<7:0>(v8014)) & 0x3f))
  t318 = (v8021 ^ v7999)
  t319 = (v8028 * v7995)
  t320 = (v8035 ^ v7939)
  t321 = concat(extract<63:8>(v7933), 0x0)
  t322 = (v8050 * v8039)
  t323 = (v8056 ^ v7939)
  t324 = (v8058 ^ v8052)
  t325 = (v8072 * v8039)
  t326 = (v8078 - v8074)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = extract<63:56>(v2403)
  t391 = extract<55:48>(v2403)
  t392 = extract<47:40>(v2403)
  t393 = extract<39:32>(v2403)
  t394 = extract<31:24>(v2403)
  t395 = extract<23:16>(v2403)
  t396 = extract<15:8>(v2403)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v2805)
  t412 = extract<55:48>(v2805)
  t413 = extract<47:40>(v2805)
  t414 = extract<39:32>(v2805)
  t415 = extract<31:24>(v2805)
  t416 = extract<23:16>(v2805)
  t417 = extract<15:8>(v2805)
  t418 = (extract<31:0>(v2805) >> 0x1f)
  t419 = extract<31:0>(v2941)
  t420 = extract<63:56>(v3145)
  t421 = extract<55:48>(v3145)
  t422 = extract<47:40>(v3145)
  t423 = extract<39:32>(v3145)
  t424 = extract<31:24>(v3145)
  t425 = extract<23:16>(v3145)
  t426 = extract<15:8>(v3145)
  t427 = extract<63:56>(v3183)
  t428 = extract<55:48>(v3183)
  t429 = extract<47:40>(v3183)
  t430 = extract<39:32>(v3183)
  t431 = extract<31:24>(v3183)
  t432 = extract<23:16>(v3183)
  t433 = extract<15:8>(v3183)
  t434 = extract<63:56>(v3236)
  t435 = extract<55:48>(v3236)
  t436 = extract<47:40>(v3236)
  t437 = extract<39:32>(v3236)
  t438 = extract<31:24>(v3236)
  t439 = extract<23:16>(v3236)
  t440 = extract<15:8>(v3236)
  t441 = extract<63:56>(v3322)
  t442 = extract<55:48>(v3322)
  t443 = extract<47:40>(v3322)
  t444 = extract<39:32>(v3322)
  t445 = extract<31:24>(v3322)
  t446 = extract<23:16>(v3322)
  t447 = extract<15:8>(v3322)
  t448 = extract<63:56>(v3422)
  t449 = extract<55:48>(v3422)
  t450 = extract<47:40>(v3422)
  t451 = extract<39:32>(v3422)
  t452 = extract<31:24>(v3422)
  t453 = extract<23:16>(v3422)
  t454 = extract<15:8>(v3422)
  t455 = extract<63:56>(v2867)
  t456 = extract<55:48>(v2867)
  t457 = extract<47:40>(v2867)
  t458 = extract<39:32>(v2867)
  t459 = extract<31:24>(v2829)
  t460 = extract<23:16>(v2829)
  t461 = extract<15:8>(v2829)
  t462 = extract<63:56>(v3530)
  t463 = extract<55:48>(v3530)
  t464 = extract<47:40>(v3530)
  t465 = extract<39:32>(v3530)
  t466 = extract<31:24>(v3530)
  t467 = extract<23:16>(v3530)
  t468 = extract<15:8>(v3530)
  t469 = extract<63:56>(v2803)
  t470 = extract<55:48>(v2803)
  t471 = extract<47:40>(v2803)
  t472 = extract<39:32>(v2803)
  t473 = extract<31:24>(v2803)
  t474 = extract<23:16>(v2803)
  t475 = extract<15:8>(v2803)
  t476 = extract<63:56>(v3725)
  t477 = extract<55:48>(v3725)
  t478 = extract<47:40>(v3725)
  t479 = extract<39:32>(v3725)
  t480 = extract<31:24>(v3725)
  t481 = extract<23:16>(v3725)
  t482 = extract<15:8>(v3725)
  t483 = extract<31:0>(v3855)
  t484 = extract<63:56>(v3900)
  t485 = extract<55:48>(v3900)
  t486 = extract<47:40>(v3900)
  t487 = extract<39:32>(v3900)
  t488 = extract<31:24>(v3900)
  t489 = extract<23:16>(v3900)
  t490 = extract<15:8>(v3900)
  t491 = extract<31:0>(v3936)
  t492 = extract<31:0>(v4003)
  t493 = extract<31:0>(v4075)
  t494 = extract<63:56>(v4177)
  t495 = extract<55:48>(v4177)
  t496 = extract<47:40>(v4177)
  t497 = extract<39:32>(v4177)
  t498 = extract<31:24>(v4177)
  t499 = extract<23:16>(v4177)
  t500 = extract<15:8>(v4177)
  t501 = extract<63:56>(v4197)
  t502 = extract<55:48>(v4197)
  t503 = extract<47:40>(v4197)
  t504 = extract<39:32>(v4197)
  t505 = extract<31:24>(v4197)
  t506 = extract<23:16>(v4197)
  t507 = extract<15:8>(v4197)
  t508 = extract<63:56>(v4223)
  t509 = extract<55:48>(v4223)
  t510 = extract<47:40>(v4223)
  t511 = extract<39:32>(v4223)
  t512 = extract<31:24>(v4223)
  t513 = extract<23:16>(v4223)
  t514 = extract<15:8>(v4223)
  t515 = extract<31:0>(v4264)
  t516 = extract<63:56>(v4305)
  t517 = extract<55:48>(v4305)
  t518 = extract<47:40>(v4305)
  t519 = extract<39:32>(v4305)
  t520 = extract<31:24>(v4305)
  t521 = extract<23:16>(v4305)
  t522 = extract<15:8>(v4305)
  t523 = extract<63:56>(v4318)
  t524 = extract<55:48>(v4318)
  t525 = extract<47:40>(v4318)
  t526 = extract<39:32>(v4318)
  t527 = extract<31:24>(v4318)
  t528 = extract<23:16>(v4318)
  t529 = extract<15:8>(v4318)
  t530 = extract<63:56>(v4333)
  t531 = extract<55:48>(v4333)
  t532 = extract<47:40>(v4333)
  t533 = extract<39:32>(v4333)
  t534 = extract<31:24>(v4333)
  t535 = extract<23:16>(v4333)
  t536 = extract<15:8>(v4333)
  t537 = extract<63:56>(v4346)
  t538 = extract<55:48>(v4346)
  t539 = extract<47:40>(v4346)
  t540 = extract<39:32>(v4346)
  t541 = extract<31:24>(v4346)
  t542 = extract<23:16>(v4346)
  t543 = extract<15:8>(v4346)
  t544 = extract<63:56>(v4372)
  t545 = extract<55:48>(v4372)
  t546 = extract<47:40>(v4372)
  t547 = extract<39:32>(v4372)
  t548 = extract<31:24>(v4372)
  t549 = extract<23:16>(v4372)
  t550 = extract<15:8>(v4372)
  t551 = extract<63:56>(v4385)
  t552 = extract<55:48>(v4385)
  t553 = extract<47:40>(v4385)
  t554 = extract<39:32>(v4385)
  t555 = extract<31:24>(v4385)
  t556 = extract<23:16>(v4385)
  t557 = extract<15:8>(v4385)
  t558 = extract<63:56>(v4398)
  t559 = extract<55:48>(v4398)
  t560 = extract<47:40>(v4398)
  t561 = extract<39:32>(v4398)
  t562 = extract<31:24>(v4398)
  t563 = extract<23:16>(v4398)
  t564 = extract<15:8>(v4398)
  t565 = extract<63:56>(v4411)
  t566 = extract<55:48>(v4411)
  t567 = extract<47:40>(v4411)
  t568 = extract<39:32>(v4411)
  t569 = extract<31:24>(v4411)
  t570 = extract<23:16>(v4411)
  t571 = extract<15:8>(v4411)
  t572 = extract<63:56>(v4460)
  t573 = extract<55:48>(v4460)
  t574 = extract<47:40>(v4460)
  t575 = extract<39:32>(v4460)
  t576 = extract<31:24>(v4460)
  t577 = extract<23:16>(v4460)
  t578 = extract<15:8>(v4460)
  t579 = (extract<31:0>(v4478) & extract<31:0>(v4245))
  t580 = extract<63:56>(v4546)
  t581 = extract<55:48>(v4546)
  t582 = extract<47:40>(v4546)
  t583 = extract<39:32>(v4546)
  t584 = extract<31:24>(v4545)
  t585 = extract<23:16>(v4545)
  t586 = extract<15:8>(v4545)
  t587 = extract<31:0>(v4960)
  t588 = extract<31:0>(v5049)
  t589 = extract<31:0>(v5121)
  t590 = extract<63:56>(v5019)
  t591 = extract<55:48>(v5019)
  t592 = extract<47:40>(v5019)
  t593 = extract<39:32>(v5019)
  t594 = extract<31:24>(v5019)
  t595 = extract<23:16>(v5019)
  t596 = extract<15:8>(v5019)
  t597 = (extract<7:0>(v2829) & 0x1)
  t598 = zext<?>(v5234)
  t599 = extract<63:56>(v5236)
  t600 = extract<55:48>(v5236)
  t601 = extract<47:40>(v5236)
  t602 = extract<39:32>(v5236)
  t603 = extract<31:24>(v5235)
  t604 = extract<23:16>(v5235)
  t605 = extract<15:8>(v5235)
  t606 = extract<63:56>(v5221)
  t607 = extract<55:48>(v5221)
  t608 = extract<47:40>(v5221)
  t609 = extract<39:32>(v5221)
  t610 = extract<31:24>(v5221)
  t611 = extract<23:16>(v5221)
  t612 = extract<15:8>(v5221)
  t613 = extract<31:0>(v5319)
  t614 = (v5358 - v5365)
  t615 = (((v5291 == 1) ? 0x1 : 0x0) & 0x1)
  t616 = zext<?>(v5379)
  t617 = (extract<31:0>(v5377) & v5380)
  t618 = extract<63:56>(v5384)
  t619 = extract<55:48>(v5384)
  t620 = extract<47:40>(v5384)
  t621 = extract<39:32>(v5384)
  t622 = extract<31:24>(v5383)
  t623 = extract<23:16>(v5383)
  t624 = extract<15:8>(v5383)
  t625 = extract<31:0>(v5419)
  t626 = extract<63:56>(v5458)
  t627 = extract<55:48>(v5458)
  t628 = extract<47:40>(v5458)
  t629 = extract<39:32>(v5458)
  t630 = extract<31:24>(v5458)
  t631 = extract<23:16>(v5458)
  t632 = extract<15:8>(v5458)
  t633 = extract<63:56>(v5516)
  t634 = extract<55:48>(v5516)
  t635 = extract<47:40>(v5516)
  t636 = extract<39:32>(v5516)
  t637 = extract<31:24>(v5516)
  t638 = extract<23:16>(v5516)
  t639 = extract<15:8>(v5516)
  t640 = extract<63:56>(v5785)
  t641 = extract<55:48>(v5785)
  t642 = extract<47:40>(v5785)
  t643 = extract<39:32>(v5785)
  t644 = extract<31:24>(v5785)
  t645 = extract<23:16>(v5785)
  t646 = extract<15:8>(v5785)
  t647 = extract<63:56>(v6119)
  t648 = extract<55:48>(v6119)
  t649 = extract<47:40>(v6119)
  t650 = extract<39:32>(v6119)
  t651 = extract<31:24>(v6119)
  t652 = extract<23:16>(v6119)
  t653 = extract<15:8>(v6119)
  t654 = extract<63:56>(v6262)
  t655 = extract<55:48>(v6262)
  t656 = extract<47:40>(v6262)
  t657 = extract<39:32>(v6262)
  t658 = extract<31:24>(v6262)
  t659 = extract<23:16>(v6262)
  t660 = extract<15:8>(v6262)
  t661 = extract<63:56>(v6304)
  t662 = extract<55:48>(v6304)
  t663 = extract<47:40>(v6304)
  t664 = extract<39:32>(v6304)
  t665 = extract<31:24>(v6304)
  t666 = extract<23:16>(v6304)
  t667 = extract<15:8>(v6304)
  t668 = extract<31:0>(v6720)
  t669 = extract<63:56>(v6756)
  t670 = extract<55:48>(v6756)
  t671 = extract<47:40>(v6756)
  t672 = extract<39:32>(v6756)
  t673 = extract<31:24>(v6756)
  t674 = extract<23:16>(v6756)
  t675 = extract<15:8>(v6756)
  t676 = extract<31:0>(v6803)
  t677 = (extract<31:0>(v7208) & 0xfdee44)
  t678 = (v7192 - v7185)
  t679 = extract<63:56>(v7244)
  t680 = extract<55:48>(v7244)
  t681 = extract<47:40>(v7244)
  t682 = extract<39:32>(v7244)
  t683 = extract<31:24>(v7244)
  t684 = extract<23:16>(v7244)
  t685 = extract<15:8>(v7244)
  t686 = (extract<31:0>(v7238) | v7215)
  t687 = (v7185 - v7178)
  t688 = extract<63:56>(v7275)
  t689 = extract<55:48>(v7275)
  t690 = extract<47:40>(v7275)
  t691 = extract<39:32>(v7275)
  t692 = extract<31:24>(v7275)
  t693 = extract<23:16>(v7275)
  t694 = extract<15:8>(v7275)
  t695 = extract<63:56>(v7288)
  t696 = extract<55:48>(v7288)
  t697 = extract<47:40>(v7288)
  t698 = extract<39:32>(v7288)
  t699 = extract<31:24>(v7288)
  t700 = extract<23:16>(v7288)
  t701 = extract<15:8>(v7288)
  t702 = extract<63:56>(v7301)
  t703 = extract<55:48>(v7301)
  t704 = extract<47:40>(v7301)
  t705 = extract<39:32>(v7301)
  t706 = extract<31:24>(v7301)
  t707 = extract<23:16>(v7301)
  t708 = extract<15:8>(v7301)
  t709 = extract<63:56>(v7314)
  t710 = extract<55:48>(v7314)
  t711 = extract<47:40>(v7314)
  t712 = extract<39:32>(v7314)
  t713 = extract<31:24>(v7314)
  t714 = extract<23:16>(v7314)
  t715 = extract<15:8>(v7314)
  t716 = extract<63:56>(v7067)
  t717 = extract<55:48>(v7067)
  t718 = extract<47:40>(v7067)
  t719 = extract<39:32>(v7067)
  t720 = extract<31:24>(v7067)
  t721 = extract<23:16>(v7067)
  t722 = extract<15:8>(v7067)
  t723 = extract<63:56>(v7091)
  t724 = extract<55:48>(v7091)
  t725 = extract<47:40>(v7091)
  t726 = extract<39:32>(v7091)
  t727 = extract<31:24>(v7091)
  t728 = extract<23:16>(v7091)
  t729 = extract<15:8>(v7091)
  t730 = extract<63:56>(v7113)
  t731 = extract<55:48>(v7113)
  t732 = extract<47:40>(v7113)
  t733 = extract<39:32>(v7113)
  t734 = extract<31:24>(v7113)
  t735 = extract<23:16>(v7113)
  t736 = extract<15:8>(v7113)
  t737 = (extract<31:0>(v7201) + zext<?>(v7267))
  t738 = (v7360 - v7257)
  t739 = (v7369 + 0x7ef722)
  t740 = extract<63:56>(v7429)
  t741 = extract<55:48>(v7429)
  t742 = extract<47:40>(v7429)
  t743 = extract<39:32>(v7429)
  t744 = extract<31:24>(v7429)
  t745 = extract<23:16>(v7429)
  t746 = extract<15:8>(v7429)
  t747 = extract<63:56>(v7593)
  t748 = extract<55:48>(v7593)
  t749 = extract<47:40>(v7593)
  t750 = extract<39:32>(v7593)
  t751 = extract<31:24>(v7593)
  t752 = extract<23:16>(v7593)
  t753 = extract<15:8>(v7593)
  t754 = extract<63:56>(v7903)
  t755 = extract<55:48>(v7903)
  t756 = extract<47:40>(v7903)
  t757 = extract<39:32>(v7903)
  t758 = extract<31:24>(v7903)
  t759 = extract<23:16>(v7903)
  t760 = extract<15:8>(v7903)
  t761 = extract<63:56>(v7933)
  t762 = extract<55:48>(v7933)
  t763 = extract<47:40>(v7933)
  t764 = extract<39:32>(v7933)
  t765 = extract<31:24>(v7933)
  t766 = extract<23:16>(v7933)
  t767 = extract<15:8>(v7933)
  t768 = extract<7:0>(v8074)
  t769 = (0x2 * extract<7:0>(v8074))
  t770 = (0x3 * extract<7:0>(v8074))
  t771 = (0x4 * extract<7:0>(v8074))
  t772 = (0x5 * extract<7:0>(v8074))
  t773 = (0x6 * extract<7:0>(v8074))
  t774 = (0x7 * extract<7:0>(v8074))
  t775 = (0x8 * extract<7:0>(v8074))
  t776 = (0x9 * extract<7:0>(v8074))
  t777 = (0xa * extract<7:0>(v8074))
  t778 = (0xb * extract<7:0>(v8074))
  t779 = (0xc * extract<7:0>(v8074))
  t780 = (0xd * extract<7:0>(v8074))
  t781 = (0xe * extract<7:0>(v8074))
  t782 = (0xf * extract<7:0>(v8074))
  t783 = (0x10 * extract<7:0>(v8074))
  t784 = (0x11 * extract<7:0>(v8074))
  t785 = (0x12 * extract<7:0>(v8074))
  t786 = (0x13 * extract<7:0>(v8074))
  t787 = (0x14 * extract<7:0>(v8074))
  t788 = (0x15 * extract<7:0>(v8074))
  t789 = (0x16 * extract<7:0>(v8074))
  t790 = (0x17 * extract<7:0>(v8074))
  t791 = (0x18 * extract<7:0>(v8074))
  t792 = (0x19 * extract<7:0>(v8074))
  t793 = (0x1a * extract<7:0>(v8074))
  t794 = (0x1b * extract<7:0>(v8074))
  t795 = (0x1c * extract<7:0>(v8074))
  t796 = (0x1d * extract<7:0>(v8074))
  t797 = (0x1e * extract<7:0>(v8074))
  t798 = (0x1f * extract<7:0>(v8074))
  t799 = (0x20 * extract<7:0>(v8074))
  t800 = (0x21 * extract<7:0>(v8074))
  t801 = (0x22 * extract<7:0>(v8074))
  t802 = (0x23 * extract<7:0>(v8074))
  t803 = (0x24 * extract<7:0>(v8074))
  t804 = (0x25 * extract<7:0>(v8074))
  t805 = (0x26 * extract<7:0>(v8074))
  t806 = (0x27 * extract<7:0>(v8074))
  t807 = (0x28 * extract<7:0>(v8074))
  t808 = (0x29 * extract<7:0>(v8074))
  t809 = (0x2a * extract<7:0>(v8074))
  t810 = (0x2b * extract<7:0>(v8074))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023ffae: mov rax, qword ptr [r12]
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

    // 0x141166c43: imul rsi, rdx
    rsi = v2967;

    // 0x141166c47: add r9, rsi
    r9 = t13;

    // 0x141166c64: lea r11, [rsi + rdi]
    r11 = t14;

    // 0x141166c68: imul r11, r12
    r11 = t15;

    // 0x141166c6c: add rsi, r8
    rsi = t16;

    // 0x141166c6f: sub rsi, r11
    rsi = t17;

    // 0x141166c72: add r10, r15
    r10 = t18;

    // 0x141166c75: add r10, r11
    r10 = t19;

    // 0x141166c78: imul rsi, rdx
    rsi = v3048;

    // 0x141166c7c: add r10, rsi
    r10 = t20;

    // 0x141166c99: lea r14, [r11 + rdi]
    r14 = t21;

    // 0x141166c9d: imul r14, r12
    r14 = t22;

    // 0x141166ca1: add r11, r8
    r11 = t23;

    // 0x141166ca4: sub r11, r14
    r11 = t24;

    // 0x141166ca7: add rsi, r15
    rsi = t25;

    // 0x141166caa: add rsi, r14
    rsi = t26;

    // 0x141166cad: imul r11, rdx
    r11 = v3117;

    // 0x141166cb1: add rsi, r11
    rsi = t27;

    // 0x141166cd2: add r14, r15
    r14 = t28;

    // 0x141166cdc: lea rsi, [r11 + rdi]
    rsi = t29;

    // 0x141166ce0: imul rsi, r12
    rsi = t30;

    // 0x141166ce4: add r11, r8
    r11 = t31;

    // 0x141166ce7: sub r11, rsi
    r11 = t32;

    // 0x141166cea: imul r11, rdx
    r11 = v3216;

    // 0x141166cee: add rsi, r14
    rsi = t33;

    // 0x141166cf1: add rsi, r11
    rsi = t34;

    // 0x141166d12: add rdi, r11
    rdi = t35;

    // 0x141166d15: add r11, r8
    r11 = t36;

    // 0x141166d18: imul rdi, r12
    rdi = t37;

    // 0x141166d1c: sub r11, rdi
    r11 = t38;

    // 0x141166d1f: add rsi, r15
    rsi = t39;

    // 0x141166d22: add rsi, rdi
    rsi = t40;

    // 0x141166d25: imul r11, rdx
    r11 = v3294;

    // 0x141166d29: add rsi, r11
    rsi = t41;

    // 0x141166d3d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x141166d41: mov r11, qword ptr [rbx + 0xc0]
    r11 = v2390;

    // 0x141166d5c: imul r8, r12
    r8 = t42;

    // 0x141166d66: sub rdi, r8
    rdi = t43;

    // 0x141166d6c: add rsi, r8
    rsi = t44;

    // 0x141166d6f: imul rdi, rdx
    rdi = v3394;

    // 0x141166d73: add rsi, rdi
    rsi = t45;

    // 0x141166da1: imul rax, r12
    rax = t46;

    // 0x141166da5: sub rdi, rax
    rdi = t47;

    // 0x141166da8: imul rdi, rdx
    rdi = v3491;

    // 0x141166db6: add r8, rax
    r8 = t48;

    // 0x141166db9: add r8, rdi
    r8 = t49;

    // 0x141166dd0: mov rax, qword ptr [rbx + 0xa8]
    rax = v2315;

    // 0x141166e09: sub rax, r15
    rax = t50;

    // 0x141166e0c: sub rax, r8
    rax = t51;

    // 0x141166e0f: add rcx, rax
    rcx = t52;

    // 0x141166e1c: add rdx, rcx
    rdx = t53;

    // 0x141166e1f: imul rdi, r12
    rdi = t54;

    // 0x141166e23: add rdx, rdi
    rdx = t55;

    // 0x141166e33: add rcx, rax
    rcx = t56;

    // 0x141166e36: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2918;

    // 0x141166e3a: imul rdx, rsi
    rdx = v3654;

    // 0x141166e3e: sub rcx, rdx
    rcx = t57;

    // 0x141166e4b: add rax, rcx
    rax = t58;

    // 0x141166e4e: add r8, r15
    r8 = t59;

    // 0x141166e51: add r8, rdx
    r8 = t60;

    // 0x141166e54: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2886;

    // 0x141166e58: imul rax, rdi
    rax = v3695;

    // 0x141166e5c: add r8, rax
    r8 = t61;

    // 0x141166e73: mov rdx, r11
    rdx = v3352;

    // 0x141166e76: mov r8, qword ptr [rbp - 0x90]
    r8 = v2805;

    // 0x141166e7d: sub rdx, r8
    rdx = t62;

    // 0x141166e80: add rcx, rdx
    rcx = t63;

    // 0x141166e8d: add rax, rcx
    rax = t64;

    // 0x141166e9d: add rcx, rdx
    rcx = t65;

    // 0x141166ea0: imul rax, rsi
    rax = v3775;

    // 0x141166ea4: sub rcx, rax
    rcx = t66;

    // 0x141166eb1: add rdx, rcx
    rdx = t67;

    // 0x141166eb4: mov rsi, r8
    rsi = v3755;

    // 0x141166eb7: add rax, r8
    rax = t68;

    // 0x141166eba: imul rdx, rdi
    rdx = v3814;

    // 0x141166ebe: mov r8, rdx
    r8 = v3832;

    // 0x141166ecb: mov r11, rsi
    r11 = v3822;

    // 0x141166ece: xor r11, rdi
    r11 = t69;

    // 0x141166ed1: imul r11, rdi
    r11 = t70;

    // 0x141166ed5: mov rdx, r11
    rdx = v3849;

    // 0x141166ed8: shr rdx, 0x3c
    rdx = t71;

    // 0x141166ee5: mov r12, r11
    r12 = v3849;

    // 0x141166eea: shr r12, cl
    r12 = t72;

    // 0x141166eed: mov ecx, edx
    rcx = t73;

    // 0x141166eef: shr r12, cl
    r12 = t74;

    // 0x141166ef2: add r8, rax
    r8 = t75;

    // 0x141166f06: mov r14, rsi
    r14 = v3822;

    // 0x141166f09: xor r14, rax
    r14 = t76;

    // 0x141166f0c: imul r14, rax
    r14 = t77;

    // 0x141166f10: mov rdx, r14
    rdx = v3930;

    // 0x141166f13: shr rdx, 0x3c
    rdx = t78;

    // 0x141166f17: mov r8, r14
    r8 = v3930;

    // 0x141166f1c: shr r8, cl
    r8 = t79;

    // 0x141166f1f: mov ecx, edx
    rcx = t80;

    // 0x141166f21: shr r8, cl
    r8 = t81;

    // 0x141166f24: xor r12, r11
    r12 = t82;

    // 0x141166f27: imul r12, rdi
    r12 = t83;

    // 0x141166f2b: xor r8, r14
    r8 = t84;

    // 0x141166f2e: imul r8, rax
    r8 = t85;

    // 0x141166f3c: mov rdi, rsi
    rdi = v3822;

    // 0x141166f3f: xor rdi, rax
    rdi = t86;

    // 0x141166f42: imul rdi, rax
    rdi = t87;

    // 0x141166f46: mov rdx, rdi
    rdx = v3997;

    // 0x141166f49: shr rdx, 0x3c
    rdx = t88;

    // 0x141166f4d: mov r11, rdi
    r11 = v3997;

    // 0x141166f52: shr r11, cl
    r11 = t89;

    // 0x141166f55: mov ecx, edx
    rcx = t90;

    // 0x141166f57: shr r11, cl
    r11 = t91;

    // 0x141166f5a: xor r11, rdi
    r11 = t92;

    // 0x141166f5d: imul r11, rax
    r11 = t93;

    // 0x141166f61: xor r11, r8
    r11 = t94;

    // 0x141166f6e: xor r15, r11
    r15 = t95;

    // 0x141166f7b: mov rdi, rsi
    rdi = v3822;

    // 0x141166f7e: xor rdi, rax
    rdi = t96;

    // 0x141166f81: imul rdi, rax
    rdi = t97;

    // 0x141166f85: mov rdx, rdi
    rdx = v4069;

    // 0x141166f88: shr rdx, 0x3c
    rdx = t98;

    // 0x141166f8c: mov r11, rdi
    r11 = v4069;

    // 0x141166f91: shr r11, cl
    r11 = t99;

    // 0x141166f94: mov ecx, edx
    rcx = t100;

    // 0x141166f96: shr r11, cl
    r11 = t101;

    // 0x141166f99: xor r11, rdi
    r11 = t102;

    // 0x141166f9c: imul r11, rax
    r11 = t103;

    // 0x141166fa0: xor r11, r8
    r11 = t104;

    // 0x141166fad: xor rax, r11
    rax = t105;

    // 0x141166fb0: mov rcx, rax
    rcx = v4123;

    // 0x141166fd7: xor r12, r8
    r12 = t106;

    // 0x141166feb: add rdx, r12
    rdx = t107;

    // 0x141166ff5: or rcx, r15
    rcx = t108;

    // 0x141166fff: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x14116700a: sete r11b
    r11 = t109;

    // 0x141167018: mov r13, rsi
    r13 = v3822;

    // 0x14116701b: xor r13, r15
    r13 = t110;

    // 0x14116701e: imul r13, r15
    r13 = t111;

    // 0x141167022: mov rdx, r13
    rdx = v4258;

    // 0x141167025: shr rdx, 0x3c
    rdx = t112;

    // 0x141167029: mov r12, r13
    r12 = v4258;

    // 0x14116702e: shr r12, cl
    r12 = t113;

    // 0x141167031: mov ecx, edx
    rcx = t114;

    // 0x141167033: shr r12, cl
    r12 = t115;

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
    r12 = t116;

    // 0x1411670be: imul r12, r15
    r12 = t117;

    // 0x1411670c2: xor r12, r8
    r12 = t118;

    // 0x1411670d1: xor rcx, r12
    rcx = t119;

    // 0x1411670db: sete al
    rax = t120;

    // 0x1411670e8: mov r14, rsi
    r14 = v4331;

    // 0x1411670f2: mov rdx, r14
    rdx = v4491;

    // 0x1411670f9: mov r9, r14
    r9 = v4491;

    // 0x141167115: and eax, r11d
    rax = t121;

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
    r12 = t122;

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
    r9 = t123;

    // 0x141167261: add r11, r9
    r11 = t124;

    // 0x14116726e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4333;

    // 0x141167272: mov r8, r10
    r8 = v4943;

    // 0x141167275: xor r8, rdi
    r8 = t125;

    // 0x141167278: imul r8, rdi
    r8 = t126;

    // 0x14116727c: mov rsi, r8
    rsi = v4954;

    // 0x14116727f: shr rsi, 0x3c
    rsi = t127;

    // 0x141167283: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2818;

    // 0x14116728f: mov r9, r8
    r9 = v4954;

    // 0x141167294: shr r9, cl
    r9 = t128;

    // 0x141167297: mov ecx, esi
    rcx = t129;

    // 0x141167299: shr r9, cl
    r9 = t130;

    // 0x1411672a0: add r11, r12
    r11 = v4719;

    // 0x1411672a3: mov r14, r11
    r14 = v5011;

    // 0x1411672a6: xor r9, r8
    r9 = t131;

    // 0x1411672a9: imul r9, rdi
    r9 = t132;

    // 0x1411672b7: mov rdi, r10
    rdi = v4943;

    // 0x1411672ba: xor rdi, rax
    rdi = t133;

    // 0x1411672bd: imul rdi, rax
    rdi = t134;

    // 0x1411672c1: mov rsi, rdi
    rsi = v5043;

    // 0x1411672c4: shr rsi, 0x3c
    rsi = t135;

    // 0x1411672c8: mov r8, rdi
    r8 = v5043;

    // 0x1411672cd: shr r8, cl
    r8 = t136;

    // 0x1411672d0: mov ecx, esi
    rcx = t137;

    // 0x1411672d2: shr r8, cl
    r8 = t138;

    // 0x1411672d5: xor r8, rdi
    r8 = t139;

    // 0x1411672d8: imul r8, rax
    r8 = t140;

    // 0x1411672dc: xor r8, r9
    r8 = t141;

    // 0x1411672e9: xor rdi, r8
    rdi = t142;

    // 0x1411672f6: mov r8, r10
    r8 = v4943;

    // 0x1411672f9: xor r8, rax
    r8 = t143;

    // 0x1411672fc: imul r8, rax
    r8 = t144;

    // 0x141167300: mov rsi, r8
    rsi = v5115;

    // 0x141167303: shr rsi, 0x3c
    rsi = t145;

    // 0x141167307: mov r11, r8
    r11 = v5115;

    // 0x14116730c: shr r11, cl
    r11 = t146;

    // 0x14116730f: mov ecx, esi
    rcx = t147;

    // 0x141167311: shr r11, cl
    r11 = t148;

    // 0x141167314: xor r11, r8
    r11 = t149;

    // 0x141167317: imul r11, rax
    r11 = t150;

    // 0x14116731b: xor r11, r9
    r11 = t151;

    // 0x141167328: xor rcx, r11
    rcx = t152;

    // 0x14116732b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2918;

    // 0x141167341: sub r8, r14
    r8 = t153;

    // 0x14116734b: imul r8, rax
    r8 = v5200;

    // 0x14116734f: mov rax, qword ptr [rbp - 0x20]
    rax = v2867;

    // 0x141167353: and al, sil
    rax = t154;

    // 0x141167356: movzx eax, al
    rax = t155;

    // 0x14116735d: lea r15, [r14 + r8]
    r15 = t156;

    // 0x141167361: mov r13, r8
    r13 = v5221;

    // 0x141167375: sub r14, r15
    r14 = t157;

    // 0x141167378: add r14, 0x4acaa
    r14 = t158;

    // 0x14116737f: imul r14, rax
    r14 = t159;

    // 0x141167383: or rcx, rdi
    rcx = t160;

    // 0x141167386: sete dil
    rdi = t161;

    // 0x14116738a: and dil, sil
    rdi = t162;

    // 0x141167397: mov r11, r10
    r11 = v4943;

    // 0x14116739a: xor r11, r8
    r11 = t163;

    // 0x14116739d: imul r11, r8
    r11 = t164;

    // 0x1411673a1: mov rsi, r11
    rsi = v5313;

    // 0x1411673a4: shr rsi, 0x3c
    rsi = t165;

    // 0x1411673a8: mov r12, r11
    r12 = v5313;

    // 0x1411673ad: shr r12, cl
    r12 = t166;

    // 0x1411673b0: mov ecx, esi
    rcx = t167;

    // 0x1411673b2: shr r12, cl
    r12 = t168;

    // 0x1411673b5: xor r12, r11
    r12 = t169;

    // 0x1411673b8: imul r12, r8
    r12 = t170;

    // 0x1411673bc: xor r12, r9
    r12 = t171;

    // 0x1411673d1: sete al
    rax = t172;

    // 0x1411673d4: movzx ecx, dil
    rcx = t173;

    // 0x1411673d8: and eax, ecx
    rax = t174;

    // 0x1411673e8: mov r8, r10
    r8 = v4943;

    // 0x1411673eb: xor r8, rdi
    r8 = t175;

    // 0x1411673ee: imul r8, rdi
    r8 = t176;

    // 0x1411673f2: mov rsi, r8
    rsi = v5413;

    // 0x1411673f5: shr rsi, 0x3c
    rsi = t177;

    // 0x1411673f9: mov r10, r8
    r10 = v5413;

    // 0x1411673fe: shr r10, cl
    r10 = t178;

    // 0x141167401: mov ecx, esi
    rcx = t179;

    // 0x141167403: shr r10, cl
    r10 = t180;

    // 0x141167406: xor r10, r8
    r10 = t181;

    // 0x141167409: imul r10, rdi
    r10 = t182;

    // 0x14116740d: xor r10, r9
    r10 = t183;

    // 0x141167417: mov rcx, r10
    rcx = v5458;

    // 0x14116741a: sub rcx, qword ptr [rbp - 0x30]
    rcx = t184;

    // 0x14116741e: sub rcx, r13
    rcx = t185;

    // 0x141167421: sub rcx, r14
    rcx = t186;

    // 0x14116742e: add r13, rcx
    r13 = t187;

    // 0x141167431: imul r13, rax
    r13 = t188;

    // 0x141167435: lea rax, [r14 + r13]
    rax = t189;

    // 0x141167440: lea rcx, [rax + r15]
    rcx = t190;

    // 0x14116744e: sub rax, rcx
    rax = t191;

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

    // 0x141167528: imul rbx, rax
    rbx = v5541;

    // 0x141167536: sete bl
    rbx = t192;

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

    // 0x141167577: and bl, r9b
    rbx = t192;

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
    r12 = t193;

    // 0x1411675fe: sub r12, qword ptr [rbp - 0xa8]
    r12 = t194;

    // 0x141167605: sub r12, r14
    r12 = t195;

    // 0x141167608: sub r12, r13
    r12 = t196;

    // 0x14116760b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5785;

    // 0x141167612: sub r12, rcx
    r12 = t197;

    // 0x14116761f: add rax, r12
    rax = t198;

    // 0x141167622: add r15, qword ptr [rbp - 0x98]
    r15 = t199;

    // 0x141167629: add r15, qword ptr [rbp - 0xb0]
    r15 = t200;

    // 0x141167630: add r15, rcx
    r15 = t201;

    // 0x14116763d: add rcx, r15
    rcx = t202;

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
    r14 = t203;

    // 0x141167685: imul rdx, r14
    rdx = t204;

    // 0x141167689: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4372;

    // 0x14116768d: sub rcx, rax
    rcx = v6214;

    // 0x141167690: add rax, rdx
    rax = v6210;

    // 0x141167693: sub rcx, rdx
    rcx = t205;

    // 0x141167696: or r12, qword ptr [rbp - 0x88]
    r12 = v5772;

    // 0x1411676a1: imul rcx, r12
    rcx = v6232;

    // 0x1411676a5: add rcx, rax
    rcx = t206;

    // 0x1411676ac: mov rax, qword ptr [rbp - 0x68]
    rax = v4318;

    // 0x1411676b0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4398;

    // 0x1411676b7: sub rax, rcx
    rax = t207;

    // 0x1411676ba: or r12, r14
    r12 = t208;

    // 0x1411676bd: imul rax, r12
    rax = t209;

    // 0x1411676c1: add rax, rcx
    rax = t210;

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
    r8 = t211;

    // 0x1411677b9: imul r8, rdi
    r8 = t212;

    // 0x1411677bd: mov rdx, r8
    rdx = v6714;

    // 0x1411677c0: shr rdx, 0x3c
    rdx = t213;

    // 0x1411677c4: mov rax, r8
    rax = v6714;

    // 0x1411677cc: shr rax, cl
    rax = t214;

    // 0x1411677cf: mov ecx, edx
    rcx = t215;

    // 0x1411677d1: shr rax, cl
    rax = t216;

    // 0x1411677d4: mov rcx, r9
    rcx = v6693;

    // 0x1411677d7: imul rcx, r12
    rcx = t217;

    // 0x1411677db: add rcx, rsi
    rcx = v6752;

    // 0x1411677e2: xor rax, r8
    rax = t218;

    // 0x1411677e5: imul rax, rdi
    rax = t219;

    // 0x1411677f3: mov rdi, r15
    rdi = v6703;

    // 0x1411677f6: xor rdi, rsi
    rdi = t220;

    // 0x1411677f9: imul rdi, rsi
    rdi = t221;

    // 0x1411677fd: mov rdx, rdi
    rdx = v6797;

    // 0x141167800: shr rdx, 0x3c
    rdx = t222;

    // 0x141167804: mov r8, rdi
    r8 = v6797;

    // 0x141167809: shr r8, cl
    r8 = t223;

    // 0x14116780c: mov ecx, edx
    rcx = t224;

    // 0x14116780e: shr r8, cl
    r8 = t225;

    // 0x141167811: xor r8, rdi
    r8 = t226;

    // 0x141167814: imul r8, rsi
    r8 = t227;

    // 0x141167818: xor r8, rax
    r8 = t228;

    // 0x141167825: xor rcx, r8
    rcx = t229;

    // 0x141167832: imul rdx, rcx
    rdx = t230;

    // 0x141167840: imul rax, rcx
    rax = t231;

    // 0x14116784e: mov r10, qword ptr [rbp - 0x58]
    r10 = v4359;

    // 0x141167852: add rdi, r10
    rdi = v6870;

    // 0x141167855: add rdi, rax
    rdi = t232;

    // 0x14116785b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4460;

    // 0x141167862: or rcx, qword ptr [rbp - 0xe8]
    rcx = t233;

    // 0x141167873: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3530;

    // 0x14116787e: setne r8b
    r8 = t234;

    // 0x14116788c: add rsi, qword ptr [rbp - 0x128]
    rsi = t235;

    // 0x141167893: or r8, qword ptr [rbp - 0x40]
    r8 = v6912;

    // 0x141167897: imul r8, rdi
    r8 = t236;

    // 0x14116789b: sub rax, r8
    rax = t237;

    // 0x14116789e: add rsi, rax
    rsi = t238;

    // 0x1411678af: add r9, rax
    r9 = t239;

    // 0x1411678b2: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6943;

    // 0x1411678b7: sub r9, rsi
    r9 = t240;

    // 0x1411678c4: add rax, r9
    rax = t241;

    // 0x1411678c7: imul rax, qword ptr [rbp - 0x20]
    rax = t242;

    // 0x1411678cc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6240;

    // 0x1411678d0: mov r9, rcx
    r9 = v6994;

    // 0x1411678d3: or r9, qword ptr [rbp - 0x10]
    r9 = t243;

    // 0x1411678d7: sub rdi, r8
    rdi = t244;

    // 0x1411678da: sub rdi, rsi
    rdi = t245;

    // 0x1411678dd: sub rdi, rax
    rdi = t246;

    // 0x1411678e0: imul rdi, r9
    rdi = t247;

    // 0x1411678e4: add r8, rdx
    r8 = t248;

    // 0x1411678e7: add r8, rsi
    r8 = t249;

    // 0x1411678ea: add r8, rax
    r8 = t250;

    // 0x1411678f7: add rdx, r8
    rdx = t251;

    // 0x1411678fa: add rdx, rdi
    rdx = t252;

    // 0x141167900: mov rax, qword ptr [rbp - 0xf0]
    rax = v4385;

    // 0x141167907: sub rdi, rax
    rdi = t253;

    // 0x14116790a: imul rdi, rcx
    rdi = v7079;

    // 0x14116790e: add rdi, rax
    rdi = t254;

    // 0x141167911: mov rax, qword ptr [rbp - 0x48]
    rax = v5924;

    // 0x141167915: sub r15, rax
    r15 = v6703;

    // 0x141167918: imul r15, r12
    r15 = t255;

    // 0x14116791c: add r15, rax
    r15 = v7109;

    // 0x14116791f: mov r13, qword ptr [rbp - 0x100]
    r13 = v4411;

    // 0x141167926: sub r13, rbx
    r13 = v7121;

    // 0x141167929: imul r13, r14
    r13 = t256;

    // 0x141167937: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4333;

    // 0x14116793b: mov r8, rcx
    r8 = v7137;

    // 0x14116793e: and r8, rax
    r8 = t257;

    // 0x141167941: add r8, r8
    r8 = t258;

    // 0x141167944: add rax, rcx
    rax = t259;

    // 0x141167947: mov rsi, rax
    rsi = v7156;

    // 0x14116794a: sub rax, r8
    rax = t260;

    // 0x141167957: mov r9, rcx
    r9 = v7137;

    // 0x14116795a: and r9, r8
    r9 = t261;

    // 0x14116795d: and rsi, r8
    rsi = t262;

    // 0x141167960: and rax, r8
    rax = t263;

    // 0x141167963: mov r8, rcx
    r8 = v7137;

    // 0x141167966: shr r8, 0x26
    r8 = t264;

    // 0x14116796a: shr rcx, 0x25
    rcx = t265;

    // 0x14116796e: and ecx, 0xfdee44
    rcx = t266;

    // 0x14116797a: seta r10b
    r10 = t267;

    // 0x141167988: mov r14, qword ptr [rbp - 0x120]
    r14 = v3725;

    // 0x14116798f: mov r12, qword ptr [rbp - 0x118]
    r12 = v3900;

    // 0x14116799a: or r10d, ecx
    r10 = t268;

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
    r8 = t269;

    // 0x1411679e6: sub r8d, r10d
    r8 = t270;

    // 0x1411679e9: add r8d, 0x7ef722
    r8 = t271;

    // 0x1411679f0: shl r8, 0x26
    r8 = t272;

    // 0x1411679f4: or r8, rax
    r8 = t273;

    // 0x1411679f7: sub r8, rbx
    r8 = v7394;

    // 0x1411679fa: sub r8, r13
    r8 = t274;

    // 0x1411679fd: imul r8, qword ptr [rbp - 0x18]
    r8 = v7409;

    // 0x141167a02: add r8, r13
    r8 = t275;

    // 0x141167a05: add r8, rbx
    r8 = v7421;

    // 0x141167a1e: mov r9, qword ptr [rbp - 0x98]
    r9 = v4292;

    // 0x141167a25: mov rcx, r9
    rcx = v7457;

    // 0x141167a28: mov r8, qword ptr [rbp - 0x130]
    r8 = v2803;

    // 0x141167a2f: sub rcx, r8
    rcx = t276;

    // 0x141167a32: sub rcx, rax
    rcx = t277;

    // 0x141167a3f: add rdx, rcx
    rdx = t278;

    // 0x141167a42: add rdx, qword ptr [rbp - 0x108]
    rdx = t279;

    // 0x141167a49: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4546;

    // 0x141167a50: imul rdx, r11
    rdx = t280;

    // 0x141167a54: sub rcx, rdx
    rcx = t281;

    // 0x141167a61: add rsi, rcx
    rsi = t282;

    // 0x141167a64: add rcx, qword ptr [rbp - 0xd0]
    rcx = t283;

    // 0x141167a6b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5236;

    // 0x141167a6f: imul rsi, rbx
    rsi = t284;

    // 0x141167a73: sub rcx, rsi
    rcx = t285;

    // 0x141167a80: add rdi, rcx
    rdi = t286;

    // 0x141167a83: add rax, r8
    rax = t287;

    // 0x141167a86: add rax, rdx
    rax = t288;

    // 0x141167a89: add rax, rsi
    rax = t289;

    // 0x141167a96: add rcx, rax
    rcx = t290;

    // 0x141167a99: mov r8, qword ptr [rbp - 0x10]
    r8 = v5384;

    // 0x141167a9d: imul rdi, r8
    rdi = t291;

    // 0x141167aa1: add rcx, rdi
    rcx = t292;

    // 0x141167aac: mov r10, qword ptr [rbp - 0x138]
    r10 = v3352;

    // 0x141167ab3: mov rcx, r9
    rcx = v7457;

    // 0x141167ace: mov rcx, r11
    rcx = v7497;

    // 0x141167adb: imul r9, r11
    r9 = t293;

    // 0x141167ae9: add rax, r9
    rax = t294;

    // 0x141167af1: sub r9, rax
    r9 = v7649;

    // 0x141167afe: add rdx, r9
    rdx = t295;

    // 0x141167b01: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7677;

    // 0x141167b10: imul rcx, rsi
    rcx = t296;

    // 0x141167b14: sub r9, rdx
    r9 = t297;

    // 0x141167b17: add rsi, r9
    rsi = t298;

    // 0x141167b1a: imul rsi, rbx
    rsi = t299;

    // 0x141167b1e: sub r9, rsi
    r9 = t300;

    // 0x141167b2b: add rdi, r9
    rdi = t301;

    // 0x141167b2e: imul rdi, r8
    rdi = t302;

    // 0x141167b32: sub r9, rdi
    r9 = t303;

    // 0x141167b3f: add r8, r9
    r8 = t304;

    // 0x141167b42: imul r8, qword ptr [rbp - 0x88]
    r8 = v7747;

    // 0x141167b4a: sub r9, r8
    r9 = t305;

    // 0x141167b4d: mov r11, r9
    r11 = v7759;

    // 0x141167b5a: add r9, r11
    r9 = t306;

    // 0x141167b62: add rcx, r10
    rcx = t307;

    // 0x141167b65: add rcx, rax
    rcx = v7783;

    // 0x141167b68: add rcx, rdx
    rcx = t308;

    // 0x141167b6b: add rcx, rsi
    rcx = t309;

    // 0x141167b6e: add rcx, rdi
    rcx = t310;

    // 0x141167b71: add rcx, r8
    rcx = t311;

    // 0x141167b74: add rcx, r9
    rcx = v7823;

    // 0x141167b81: add rax, rcx
    rax = t312;

    // 0x141167b84: add rax, r14
    rax = t313;

    // 0x141167b8e: pop rbp
    rbp = v2057;

    // 0x1404750f4: mov rsp, r12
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

    // 0x140025768: mov rax, rcx
    rax = v7883;

    // 0x14002576b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140025775: mov r9, rdx
    r9 = v7939;

    // 0x140025778: imul r9, r8
    r9 = t314;

    // 0x14002577c: mov r10, r9
    r10 = v7999;

    // 0x14002577f: shr r10, 0x20
    r10 = t315;

    // 0x140025783: mov rcx, r9
    rcx = v7999;

    // 0x140025786: shr rcx, 0x3c
    rcx = t316;

    // 0x14002578a: shr r10, cl
    r10 = t317;

    // 0x14002578d: xor r10, r9
    r10 = t318;

    // 0x140025790: imul r10, r8
    r10 = t319;

    // 0x140025794: xor r10, rdx
    r10 = t320;

    // 0x140025797: mov bl, byte ptr [rax + 8]
    rbx = t321;

    // 0x14002579a: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400257ad: imul rax, r10
    rax = t322;

    // 0x1400257bb: xor rcx, rdx
    rcx = t323;

    // 0x1400257be: xor rcx, rax
    rcx = t324;

    // 0x1400257cb: imul rax, r10
    rax = t325;

    // 0x1400257d6: sub rdx, rax
    rdx = t326;

    // 0x1400257d9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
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
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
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
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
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
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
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
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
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

    // 0x14038e7ce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023ffbf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023ffd0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141166b76: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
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
    *(uint8_t*)0x7fff001feda7 = t411;
    *(uint8_t*)0x7fff001feda6 = t412;
    *(uint8_t*)0x7fff001feda5 = t413;
    *(uint8_t*)0x7fff001feda4 = t414;
    *(uint8_t*)0x7fff001feda3 = t415;
    *(uint8_t*)0x7fff001feda2 = t416;
    *(uint8_t*)0x7fff001feda1 = t417;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141166bb1: shr eax, 0x1f
    *(bytes<0>*)<sym> = t418;

    // 0x141166be9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x137bb1da5cffc60e;

    // 0x141166bf3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2886;

    // 0x141166c04: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x77132ef6bb394640;

    // 0x141166c0b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2918;

    // 0x141166c19: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x77132ef6bb39463f;

    // 0x141166c1f: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141166c3b: mov edx, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x141166cb4: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t420;
    *(uint8_t*)0x7fff001fedf6 = t421;
    *(uint8_t*)0x7fff001fedf5 = t422;
    *(uint8_t*)0x7fff001fedf4 = t423;
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint64_t*)0x7fff001fedf0 = v3145;

    // 0x141166cd5: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t427;
    *(uint8_t*)0x7fff001fed0e = t428;
    *(uint8_t*)0x7fff001fed0d = t429;
    *(uint8_t*)0x7fff001fed0c = t430;
    *(uint8_t*)0x7fff001fed0b = t431;
    *(uint8_t*)0x7fff001fed0a = t432;
    *(uint8_t*)0x7fff001fed09 = t433;
    *(uint64_t*)0x7fff001fed08 = v3183;

    // 0x141166cf4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t434;
    *(uint8_t*)0x7fff001fede6 = t435;
    *(uint8_t*)0x7fff001fede5 = t436;
    *(uint8_t*)0x7fff001fede4 = t437;
    *(uint8_t*)0x7fff001fede3 = t438;
    *(uint8_t*)0x7fff001fede2 = t439;
    *(uint8_t*)0x7fff001fede1 = t440;
    *(uint64_t*)0x7fff001fede0 = v3236;

    // 0x141166d2c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t441;
    *(uint8_t*)0x7fff001fedee = t442;
    *(uint8_t*)0x7fff001feded = t443;
    *(uint8_t*)0x7fff001fedec = t444;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v3322;

    // 0x141166d76: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t448;
    *(uint8_t*)0x7fff001fed5e = t449;
    *(uint8_t*)0x7fff001fed5d = t450;
    *(uint8_t*)0x7fff001fed5c = t451;
    *(uint8_t*)0x7fff001fed5b = t452;
    *(uint8_t*)0x7fff001fed5a = t453;
    *(uint8_t*)0x7fff001fed59 = t454;
    *(uint64_t*)0x7fff001fed58 = v3422;

    // 0x141166d9d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t455;
    *(uint8_t*)0x7fff001fee16 = t456;
    *(uint8_t*)0x7fff001fee15 = t457;
    *(uint8_t*)0x7fff001fee14 = t458;
    *(uint8_t*)0x7fff001fee13 = t459;
    *(uint8_t*)0x7fff001fee12 = t460;
    *(uint8_t*)0x7fff001fee11 = t461;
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
    *(uint8_t*)0x7fff001fed27 = t462;
    *(uint8_t*)0x7fff001fed26 = t463;
    *(uint8_t*)0x7fff001fed25 = t464;
    *(uint8_t*)0x7fff001fed24 = t465;
    *(uint8_t*)0x7fff001fed23 = t466;
    *(uint8_t*)0x7fff001fed22 = t467;
    *(uint8_t*)0x7fff001fed21 = t468;
    *(uint64_t*)0x7fff001fed20 = v3530;

    // 0x141166e02: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t469;
    *(uint8_t*)0x7fff001fed06 = t470;
    *(uint8_t*)0x7fff001fed05 = t471;
    *(uint8_t*)0x7fff001fed04 = t472;
    *(uint8_t*)0x7fff001fed03 = t473;
    *(uint8_t*)0x7fff001fed02 = t474;
    *(uint8_t*)0x7fff001fed01 = t475;
    *(uint64_t*)0x7fff001fed00 = v2803;

    // 0x141166e5f: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t476;
    *(uint8_t*)0x7fff001fed16 = t477;
    *(uint8_t*)0x7fff001fed15 = t478;
    *(uint8_t*)0x7fff001fed14 = t479;
    *(uint8_t*)0x7fff001fed13 = t480;
    *(uint8_t*)0x7fff001fed12 = t481;
    *(uint8_t*)0x7fff001fed11 = t482;
    *(uint64_t*)0x7fff001fed10 = v3725;

    // 0x141166eed: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x141166ef5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t484;
    *(uint8_t*)0x7fff001fed1e = t485;
    *(uint8_t*)0x7fff001fed1d = t486;
    *(uint8_t*)0x7fff001fed1c = t487;
    *(uint8_t*)0x7fff001fed1b = t488;
    *(uint8_t*)0x7fff001fed1a = t489;
    *(uint8_t*)0x7fff001fed19 = t490;
    *(uint64_t*)0x7fff001fed18 = v3900;

    // 0x141166f1f: mov ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x141166f55: mov ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x141166f94: mov ecx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x141166fb3: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xf1;
    *(uint8_t*)0x7fff001fee0e = 0x7e;
    *(uint8_t*)0x7fff001fee0d = 0x5f;
    *(uint8_t*)0x7fff001fee0c = 0xc4;
    *(uint8_t*)0x7fff001fee0b = 0xb9;
    *(uint8_t*)0x7fff001fee0a = 0xb3;
    *(uint8_t*)0x7fff001fee09 = 0x92;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141166fda: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t494;
    *(uint8_t*)0x7fff001fed2e = t495;
    *(uint8_t*)0x7fff001fed2d = t496;
    *(uint8_t*)0x7fff001fed2c = t497;
    *(uint8_t*)0x7fff001fed2b = t498;
    *(uint8_t*)0x7fff001fed2a = t499;
    *(uint8_t*)0x7fff001fed29 = t500;
    *(uint64_t*)0x7fff001fed28 = v4177;

    // 0x141166fee: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v4197;

    // 0x141166ff8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t508;
    *(uint8_t*)0x7fff001fed4e = t509;
    *(uint8_t*)0x7fff001fed4d = t510;
    *(uint8_t*)0x7fff001fed4c = t511;
    *(uint8_t*)0x7fff001fed4b = t512;
    *(uint8_t*)0x7fff001fed4a = t513;
    *(uint8_t*)0x7fff001fed49 = t514;
    *(uint64_t*)0x7fff001fed48 = v4223;

    // 0x141167031: mov ecx, edx
    *(bytes<0>*)<sym> = t515;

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
    *(uint8_t*)0x7fff001fed77 = t516;
    *(uint8_t*)0x7fff001fed76 = t517;
    *(uint8_t*)0x7fff001fed75 = t518;
    *(uint8_t*)0x7fff001fed74 = t519;
    *(uint8_t*)0x7fff001fed73 = t520;
    *(uint8_t*)0x7fff001fed72 = t521;
    *(uint8_t*)0x7fff001fed71 = t522;
    *(uint64_t*)0x7fff001fed70 = v4305;

    // 0x14116704f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t523;
    *(uint8_t*)0x7fff001fedce = t524;
    *(uint8_t*)0x7fff001fedcd = t525;
    *(uint8_t*)0x7fff001fedcc = t526;
    *(uint8_t*)0x7fff001fedcb = t527;
    *(uint8_t*)0x7fff001fedca = t528;
    *(uint8_t*)0x7fff001fedc9 = t529;
    *(uint64_t*)0x7fff001fedc8 = v4318;

    // 0x14116705e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t530;
    *(uint8_t*)0x7fff001fedb6 = t531;
    *(uint8_t*)0x7fff001fedb5 = t532;
    *(uint8_t*)0x7fff001fedb4 = t533;
    *(uint8_t*)0x7fff001fedb3 = t534;
    *(uint8_t*)0x7fff001fedb2 = t535;
    *(uint8_t*)0x7fff001fedb1 = t536;
    *(uint64_t*)0x7fff001fedb0 = v4333;

    // 0x141167069: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t537;
    *(uint8_t*)0x7fff001fedc6 = t538;
    *(uint8_t*)0x7fff001fedc5 = t539;
    *(uint8_t*)0x7fff001fedc4 = t540;
    *(uint8_t*)0x7fff001fedc3 = t541;
    *(uint8_t*)0x7fff001fedc2 = t542;
    *(uint8_t*)0x7fff001fedc1 = t543;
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
    *(uint8_t*)0x7fff001fedd7 = t544;
    *(uint8_t*)0x7fff001fedd6 = t545;
    *(uint8_t*)0x7fff001fedd5 = t546;
    *(uint8_t*)0x7fff001fedd4 = t547;
    *(uint8_t*)0x7fff001fedd3 = t548;
    *(uint8_t*)0x7fff001fedd2 = t549;
    *(uint8_t*)0x7fff001fedd1 = t550;
    *(uint64_t*)0x7fff001fedd0 = v4372;

    // 0x14116708a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t551;
    *(uint8_t*)0x7fff001fed46 = t552;
    *(uint8_t*)0x7fff001fed45 = t553;
    *(uint8_t*)0x7fff001fed44 = t554;
    *(uint8_t*)0x7fff001fed43 = t555;
    *(uint8_t*)0x7fff001fed42 = t556;
    *(uint8_t*)0x7fff001fed41 = t557;
    *(uint64_t*)0x7fff001fed40 = v4385;

    // 0x141167098: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t558;
    *(uint8_t*)0x7fff001fed6e = t559;
    *(uint8_t*)0x7fff001fed6d = t560;
    *(uint8_t*)0x7fff001fed6c = t561;
    *(uint8_t*)0x7fff001fed6b = t562;
    *(uint8_t*)0x7fff001fed6a = t563;
    *(uint8_t*)0x7fff001fed69 = t564;
    *(uint64_t*)0x7fff001fed68 = v4398;

    // 0x1411670a6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t565;
    *(uint8_t*)0x7fff001fed36 = t566;
    *(uint8_t*)0x7fff001fed35 = t567;
    *(uint8_t*)0x7fff001fed34 = t568;
    *(uint8_t*)0x7fff001fed33 = t569;
    *(uint8_t*)0x7fff001fed32 = t570;
    *(uint8_t*)0x7fff001fed31 = t571;
    *(uint64_t*)0x7fff001fed30 = v4411;

    // 0x1411670d4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t572;
    *(uint8_t*)0x7fff001fed56 = t573;
    *(uint8_t*)0x7fff001fed55 = t574;
    *(uint8_t*)0x7fff001fed54 = t575;
    *(uint8_t*)0x7fff001fed53 = t576;
    *(uint8_t*)0x7fff001fed52 = t577;
    *(uint8_t*)0x7fff001fed51 = t578;
    *(uint64_t*)0x7fff001fed50 = v4460;

    // 0x141167115: and eax, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x141167118: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t580;
    *(uint8_t*)0x7fff001fed3e = t581;
    *(uint8_t*)0x7fff001fed3d = t582;
    *(uint8_t*)0x7fff001fed3c = t583;
    *(uint8_t*)0x7fff001fed3b = t584;
    *(uint8_t*)0x7fff001fed3a = t585;
    *(uint8_t*)0x7fff001fed39 = t586;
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
    *(uint8_t*)0x7fff001fee2f = 0xc6;

    // 0x1411671f9: mov dword ptr [rcx + rax], edi
    *(uint32_t*)0x7fff001fecd0 = 0x8aea9884;

    // 0x141167210: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7b8295df6fae2a90;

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
    *(bytes<0>*)<sym> = t587;

    // 0x1411672d0: mov ecx, esi
    *(bytes<0>*)<sym> = t588;

    // 0x14116730f: mov ecx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x14116733d: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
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
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x141167359: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t599;
    *(uint8_t*)0x7fff001fee16 = t600;
    *(uint8_t*)0x7fff001fee15 = t601;
    *(uint8_t*)0x7fff001fee14 = t602;
    *(uint8_t*)0x7fff001fee13 = t603;
    *(uint8_t*)0x7fff001fee12 = t604;
    *(uint8_t*)0x7fff001fee11 = t605;
    *(uint64_t*)0x7fff001fee10 = v5236;

    // 0x141167364: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t610;
    *(uint8_t*)0x7fff001fed8a = t611;
    *(uint8_t*)0x7fff001fed89 = t612;
    *(uint64_t*)0x7fff001fed88 = v5221;

    // 0x1411673b0: mov ecx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1411673c9: cmp r12, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x1411673d4: movzx ecx, dil
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x1411673d8: and eax, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x1411673da: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t618;
    *(uint8_t*)0x7fff001fee26 = t619;
    *(uint8_t*)0x7fff001fee25 = t620;
    *(uint8_t*)0x7fff001fee24 = t621;
    *(uint8_t*)0x7fff001fee23 = t622;
    *(uint8_t*)0x7fff001fee22 = t623;
    *(uint8_t*)0x7fff001fee21 = t624;
    *(uint64_t*)0x7fff001fee20 = v5384;

    // 0x141167401: mov ecx, esi
    *(bytes<0>*)<sym> = t625;

    // 0x141167410: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t626;
    *(uint8_t*)0x7fff001fed66 = t627;
    *(uint8_t*)0x7fff001fed65 = t628;
    *(uint8_t*)0x7fff001fed64 = t629;
    *(uint8_t*)0x7fff001fed63 = t630;
    *(uint8_t*)0x7fff001fed62 = t631;
    *(uint8_t*)0x7fff001fed61 = t632;
    *(uint64_t*)0x7fff001fed60 = v5458;

    // 0x141167439: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t633;
    *(uint8_t*)0x7fff001fed86 = t634;
    *(uint8_t*)0x7fff001fed85 = t635;
    *(uint8_t*)0x7fff001fed84 = t636;
    *(uint8_t*)0x7fff001fed83 = t637;
    *(uint8_t*)0x7fff001fed82 = t638;
    *(uint8_t*)0x7fff001fed81 = t639;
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
    *(uint8_t*)0x7fff001fed97 = t640;
    *(uint8_t*)0x7fff001fed96 = t641;
    *(uint8_t*)0x7fff001fed95 = t642;
    *(uint8_t*)0x7fff001fed94 = t643;
    *(uint8_t*)0x7fff001fed93 = t644;
    *(uint8_t*)0x7fff001fed92 = t645;
    *(uint8_t*)0x7fff001fed91 = t646;
    *(uint64_t*)0x7fff001fed90 = v5785;

    // 0x141167573: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x141167590: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd983779035e16093;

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
    *(uint8_t*)0x7fff001fee07 = t647;
    *(uint8_t*)0x7fff001fee06 = t648;
    *(uint8_t*)0x7fff001fee05 = t649;
    *(uint8_t*)0x7fff001fee04 = t650;
    *(uint8_t*)0x7fff001fee03 = t651;
    *(uint8_t*)0x7fff001fee02 = t652;
    *(uint8_t*)0x7fff001fee01 = t653;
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
    *(uint8_t*)0x7fff001fedd7 = t654;
    *(uint8_t*)0x7fff001fedd6 = t655;
    *(uint8_t*)0x7fff001fedd5 = t656;
    *(uint8_t*)0x7fff001fedd4 = t657;
    *(uint8_t*)0x7fff001fedd3 = t658;
    *(uint8_t*)0x7fff001fedd2 = t659;
    *(uint8_t*)0x7fff001fedd1 = t660;
    *(uint64_t*)0x7fff001fedd0 = v6262;

    // 0x1411676c4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t661;
    *(uint8_t*)0x7fff001fedce = t662;
    *(uint8_t*)0x7fff001fedcd = t663;
    *(uint8_t*)0x7fff001fedcc = t664;
    *(uint8_t*)0x7fff001fedcb = t665;
    *(uint8_t*)0x7fff001fedca = t666;
    *(uint8_t*)0x7fff001fedc9 = t667;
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
    *(bytes<0>*)<sym> = t668;

    // 0x1411677de: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t669;
    *(uint8_t*)0x7fff001fedc6 = t670;
    *(uint8_t*)0x7fff001fedc5 = t671;
    *(uint8_t*)0x7fff001fedc4 = t672;
    *(uint8_t*)0x7fff001fedc3 = t673;
    *(uint8_t*)0x7fff001fedc2 = t674;
    *(uint8_t*)0x7fff001fedc1 = t675;
    *(uint64_t*)0x7fff001fedc0 = v6756;

    // 0x14116780c: mov ecx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x14116796e: and ecx, 0xfdee44
    *(bytes<0>*)<sym> = t677;

    // 0x141167977: cmp rax, rsi
    *(bytes<0>*)<sym> = t678;

    // 0x141167996: mov qword ptr [r11 + r14], r12
    *(uint8_t*)0x7fff001ff00f = t679;
    *(uint8_t*)0x7fff001ff00e = t680;
    *(uint8_t*)0x7fff001ff00d = t681;
    *(uint8_t*)0x7fff001ff00c = t682;
    *(uint8_t*)0x7fff001ff00b = t683;
    *(uint8_t*)0x7fff001ff00a = t684;
    *(uint8_t*)0x7fff001ff009 = t685;
    *(uint64_t*)0x7fff001ff008 = v7244;

    // 0x14116799a: or r10d, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x14116799d: cmp rsi, r9
    *(bytes<0>*)<sym> = t687;

    // 0x1411679a8: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t688;
    *(uint8_t*)0x7fff001fee46 = t689;
    *(uint8_t*)0x7fff001fee45 = t690;
    *(uint8_t*)0x7fff001fee44 = t691;
    *(uint8_t*)0x7fff001fee43 = t692;
    *(uint8_t*)0x7fff001fee42 = t693;
    *(uint8_t*)0x7fff001fee41 = t694;
    *(uint64_t*)0x7fff001fee40 = v7275;

    // 0x1411679b0: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t695;
    *(uint8_t*)0x7fff001fee4e = t696;
    *(uint8_t*)0x7fff001fee4d = t697;
    *(uint8_t*)0x7fff001fee4c = t698;
    *(uint8_t*)0x7fff001fee4b = t699;
    *(uint8_t*)0x7fff001fee4a = t700;
    *(uint8_t*)0x7fff001fee49 = t701;
    *(uint64_t*)0x7fff001fee48 = v7288;

    // 0x1411679b9: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t702;
    *(uint8_t*)0x7fff001fee76 = t703;
    *(uint8_t*)0x7fff001fee75 = t704;
    *(uint8_t*)0x7fff001fee74 = t705;
    *(uint8_t*)0x7fff001fee73 = t706;
    *(uint8_t*)0x7fff001fee72 = t707;
    *(uint8_t*)0x7fff001fee71 = t708;
    *(uint64_t*)0x7fff001fee70 = v7301;

    // 0x1411679c2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t709;
    *(uint8_t*)0x7fff001fef2e = t710;
    *(uint8_t*)0x7fff001fef2d = t711;
    *(uint8_t*)0x7fff001fef2c = t712;
    *(uint8_t*)0x7fff001fef2b = t713;
    *(uint8_t*)0x7fff001fef2a = t714;
    *(uint8_t*)0x7fff001fef29 = t715;
    *(uint64_t*)0x7fff001fef28 = v7314;

    // 0x1411679ca: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t716;
    *(uint8_t*)0x7fff001fef36 = t717;
    *(uint8_t*)0x7fff001fef35 = t718;
    *(uint8_t*)0x7fff001fef34 = t719;
    *(uint8_t*)0x7fff001fef33 = t720;
    *(uint8_t*)0x7fff001fef32 = t721;
    *(uint8_t*)0x7fff001fef31 = t722;
    *(uint64_t*)0x7fff001fef30 = v7067;

    // 0x1411679d2: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t723;
    *(uint8_t*)0x7fff001fef46 = t724;
    *(uint8_t*)0x7fff001fef45 = t725;
    *(uint8_t*)0x7fff001fef44 = t726;
    *(uint8_t*)0x7fff001fef43 = t727;
    *(uint8_t*)0x7fff001fef42 = t728;
    *(uint8_t*)0x7fff001fef41 = t729;
    *(uint64_t*)0x7fff001fef40 = v7091;

    // 0x1411679da: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t730;
    *(uint8_t*)0x7fff001fef96 = t731;
    *(uint8_t*)0x7fff001fef95 = t732;
    *(uint8_t*)0x7fff001fef94 = t733;
    *(uint8_t*)0x7fff001fef93 = t734;
    *(uint8_t*)0x7fff001fef92 = t735;
    *(uint8_t*)0x7fff001fef91 = t736;
    *(uint64_t*)0x7fff001fef90 = v7113;

    // 0x1411679e2: adc r8d, 0
    *(bytes<0>*)<sym> = t737;

    // 0x1411679e6: sub r8d, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x1411679e9: add r8d, 0x7ef722
    *(bytes<0>*)<sym> = t739;

    // 0x141167a08: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t740;
    *(uint8_t*)0x7fff001fefb6 = t741;
    *(uint8_t*)0x7fff001fefb5 = t742;
    *(uint8_t*)0x7fff001fefb4 = t743;
    *(uint8_t*)0x7fff001fefb3 = t744;
    *(uint8_t*)0x7fff001fefb2 = t745;
    *(uint8_t*)0x7fff001fefb1 = t746;
    *(uint64_t*)0x7fff001fefb0 = v7429;

    // 0x141167aa4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t747;
    *(uint8_t*)0x7fff001fefde = t748;
    *(uint8_t*)0x7fff001fefdd = t749;
    *(uint8_t*)0x7fff001fefdc = t750;
    *(uint8_t*)0x7fff001fefdb = t751;
    *(uint8_t*)0x7fff001fefda = t752;
    *(uint8_t*)0x7fff001fefd9 = t753;
    *(uint64_t*)0x7fff001fefd8 = v7593;

    // 0x141167ac6: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0xaa;
    *(uint64_t*)0x7fff001fefe0 = v7626;

    // 0x1404750f7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1404750fc;

    // 0x140475104: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x140475108;

    // 0x140025762: push rsi
    *(uint8_t*)0x7fff001feff7 = t754;
    *(uint8_t*)0x7fff001feff6 = t755;
    *(uint8_t*)0x7fff001feff5 = t756;
    *(uint8_t*)0x7fff001feff4 = t757;
    *(uint8_t*)0x7fff001feff3 = t758;
    *(uint8_t*)0x7fff001feff2 = t759;
    *(uint8_t*)0x7fff001feff1 = t760;
    *(uint64_t*)0x7fff001feff0 = v7903;

    // 0x140025763: push rbx
    *(uint8_t*)0x7fff001fefef = t761;
    *(uint8_t*)0x7fff001fefee = t762;
    *(uint8_t*)0x7fff001fefed = t763;
    *(uint8_t*)0x7fff001fefec = t764;
    *(uint8_t*)0x7fff001fefeb = t765;
    *(uint8_t*)0x7fff001fefea = t766;
    *(uint8_t*)0x7fff001fefe9 = t767;
    *(uint64_t*)0x7fff001fefe8 = v7933;

    // 0x1400257d9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x57;
    *(uint64_t*)0x7fff001fefb8 = 0x1400257db;

    // 0x4fcbd5f3da7c7930: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t768;
    *(uint8_t*)0x636a05c122fcf288 = t768;

    // 0x4fcbd5f3da7c7932: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t769;
    *(uint8_t*)0x636a05c122fcf288 = t769;

    // 0x4fcbd5f3da7c7934: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t770;
    *(uint8_t*)0x636a05c122fcf288 = t770;

    // 0x4fcbd5f3da7c7936: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t771;
    *(uint8_t*)0x636a05c122fcf288 = t771;

    // 0x4fcbd5f3da7c7938: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t772;
    *(uint8_t*)0x636a05c122fcf288 = t772;

    // 0x4fcbd5f3da7c793a: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t773;
    *(uint8_t*)0x636a05c122fcf288 = t773;

    // 0x4fcbd5f3da7c793c: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t774;
    *(uint8_t*)0x636a05c122fcf288 = t774;

    // 0x4fcbd5f3da7c793e: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t775;
    *(uint8_t*)0x636a05c122fcf288 = t775;

    // 0x4fcbd5f3da7c7940: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t776;
    *(uint8_t*)0x636a05c122fcf288 = t776;

    // 0x4fcbd5f3da7c7942: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t777;
    *(uint8_t*)0x636a05c122fcf288 = t777;

    // 0x4fcbd5f3da7c7944: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t778;
    *(uint8_t*)0x636a05c122fcf288 = t778;

    // 0x4fcbd5f3da7c7946: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t779;
    *(uint8_t*)0x636a05c122fcf288 = t779;

    // 0x4fcbd5f3da7c7948: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t780;
    *(uint8_t*)0x636a05c122fcf288 = t780;

    // 0x4fcbd5f3da7c794a: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t781;
    *(uint8_t*)0x636a05c122fcf288 = t781;

    // 0x4fcbd5f3da7c794c: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t782;
    *(uint8_t*)0x636a05c122fcf288 = t782;

    // 0x4fcbd5f3da7c794e: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t783;
    *(uint8_t*)0x636a05c122fcf288 = t783;

    // 0x4fcbd5f3da7c7950: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t784;
    *(uint8_t*)0x636a05c122fcf288 = t784;

    // 0x4fcbd5f3da7c7952: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t785;
    *(uint8_t*)0x636a05c122fcf288 = t785;

    // 0x4fcbd5f3da7c7954: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t786;
    *(uint8_t*)0x636a05c122fcf288 = t786;

    // 0x4fcbd5f3da7c7956: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t787;
    *(uint8_t*)0x636a05c122fcf288 = t787;

    // 0x4fcbd5f3da7c7958: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t788;
    *(uint8_t*)0x636a05c122fcf288 = t788;

    // 0x4fcbd5f3da7c795a: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t789;
    *(uint8_t*)0x636a05c122fcf288 = t789;

    // 0x4fcbd5f3da7c795c: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t790;
    *(uint8_t*)0x636a05c122fcf288 = t790;

    // 0x4fcbd5f3da7c795e: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t791;
    *(uint8_t*)0x636a05c122fcf288 = t791;

    // 0x4fcbd5f3da7c7960: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t792;
    *(uint8_t*)0x636a05c122fcf288 = t792;

    // 0x4fcbd5f3da7c7962: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t793;
    *(uint8_t*)0x636a05c122fcf288 = t793;

    // 0x4fcbd5f3da7c7964: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t794;
    *(uint8_t*)0x636a05c122fcf288 = t794;

    // 0x4fcbd5f3da7c7966: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t795;
    *(uint8_t*)0x636a05c122fcf288 = t795;

    // 0x4fcbd5f3da7c7968: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t796;
    *(uint8_t*)0x636a05c122fcf288 = t796;

    // 0x4fcbd5f3da7c796a: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t797;
    *(uint8_t*)0x636a05c122fcf288 = t797;

    // 0x4fcbd5f3da7c796c: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t798;
    *(uint8_t*)0x636a05c122fcf288 = t798;

    // 0x4fcbd5f3da7c796e: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t799;
    *(uint8_t*)0x636a05c122fcf288 = t799;

    // 0x4fcbd5f3da7c7970: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t800;
    *(uint8_t*)0x636a05c122fcf288 = t800;

    // 0x4fcbd5f3da7c7972: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t801;
    *(uint8_t*)0x636a05c122fcf288 = t801;

    // 0x4fcbd5f3da7c7974: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t802;
    *(uint8_t*)0x636a05c122fcf288 = t802;

    // 0x4fcbd5f3da7c7976: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t803;
    *(uint8_t*)0x636a05c122fcf288 = t803;

    // 0x4fcbd5f3da7c7978: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t804;
    *(uint8_t*)0x636a05c122fcf288 = t804;

    // 0x4fcbd5f3da7c797a: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t805;
    *(uint8_t*)0x636a05c122fcf288 = t805;

    // 0x4fcbd5f3da7c797c: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t806;
    *(uint8_t*)0x636a05c122fcf288 = t806;

    // 0x4fcbd5f3da7c797e: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t807;
    *(uint8_t*)0x636a05c122fcf288 = t807;

    // 0x4fcbd5f3da7c7980: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t808;
    *(uint8_t*)0x636a05c122fcf288 = t808;

    // 0x4fcbd5f3da7c7982: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t809;
    *(uint8_t*)0x636a05c122fcf288 = t809;

    // 0x4fcbd5f3da7c7984: add byte ptr [rax], al
    *(uint8_t*)0x636a05c122fcf288 = t810;
    *(uint8_t*)0x636a05c122fcf288 = t810;
```
