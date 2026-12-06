# Devirtualized pseudocode — chain bdll_18040aeab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040aeab` |
| seed | `0xbaab325278e93117` |
| insns_emulated | `3661` |
| expected_insns | `939` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfabed94181809edc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 6653 |
| stmts after lifting | 2426 |
| constant-only writes before fold | 1418 |
| constant-only writes after fold  | 1418 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 739 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0xfabed94181808a7c
   rcx = 0x0
   rdx = 0x7fff001fefc6
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xfabed94181809ede
```

## CSE common sub-expressions

```
    t1 = (v3122 - v3129)
    t2 = (v3150 + v3142)
    t3 = (v3820 ^ v3818)
    t4 = (v3822 * v3818)
    t5 = (v3833 >> 0x3c)
    t6 = (v3842 >> 0x20)
    t7 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
    t8 = (v3860 ^ v3858)
    t9 = (v3862 * v3858)
   t10 = (v3873 >> 0x3c)
   t11 = (v3882 >> 0x20)
   t12 = (v3884 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
   t13 = (v3851 ^ v3829)
   t14 = (v3898 * v3818)
   t15 = (v3891 ^ v3869)
   t16 = (v3909 * v3858)
   t17 = (v3905 ^ v3916)
   t18 = (v3927 + v3920)
   t19 = (v3939 ^ v3937)
   t20 = (v3941 * v3937)
   t21 = (v3952 >> 0x3c)
   t22 = (v3961 >> 0x20)
   t23 = (v3963 >> (zext<64>(extract<7:0>(v3954)) & 0x3f))
   t24 = (v3970 ^ v3948)
   t25 = (v3977 * v3937)
   t26 = (v3984 ^ v3916)
   t27 = (v3995 ^ v3988)
   t28 = (v4006 ^ v4004)
   t29 = (v4019 * v4004)
   t30 = (v4030 >> 0x3c)
   t31 = (v4039 >> 0x20)
   t32 = (v4041 >> (zext<64>(extract<7:0>(v4032)) & 0x3f))
   t33 = (v4048 ^ v4026)
   t34 = (v4055 * v4004)
   t35 = (v4062 ^ v3916)
   t36 = (v4073 ^ v4066)
   t37 = (v4075 | v3997)
   t38 = concat(0x0, ((v4094 == 1) ? 0x1 : 0x0))
   t39 = (v4100 ^ v4098)
   t40 = (v4102 * v4098)
   t41 = (v4113 >> 0x3c)
   t42 = (v4122 >> 0x20)
   t43 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t44 = (v4131 ^ v4109)
   t45 = (v4138 * v4098)
   t46 = (v4145 ^ v3916)
   t47 = concat(0x0, ((v4164 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4170)
   t49 = (v3929 * v4178)
   t50 = (v4500 - v4461)
   t51 = (v4626 - v4618)
   t52 = (v4636 + v4628)
   t53 = (v4882 - v4700)
   t54 = (v5089 - v4700)
   t55 = (v5138 + v5117)
   t56 = (v5397 - v5389)
   t57 = (v5833 - v4700)
   t58 = (v5867 + v5859)
   t59 = (v5389 + v5488)
   t60 = (v5893 + v5885)
   t61 = concat(extract<63:8>(v5920), 0x76)
   t62 = concat(extract<63:8>(v5920), 0x77)
   t63 = concat(extract<63:8>(v5885), 0x1)
   t64 = (v6072 ^ v3129)
   t65 = (v6087 - v6080)
   t66 = (v6089 * v6133)
   t67 = (v6144 - v6146)
   t68 = (v6148 * v6133)
   t69 = (v5553 - v6191)
   t70 = (v6201 + v6191)
   t71 = (v6213 * v6205)
   t72 = (v6189 - v6219)
   t73 = (v6236 * v6221)
   t74 = (v6215 - v6219)
   t75 = (v6247 - v6243)
   t76 = (v6267 - v6243)
   t77 = (v6243 + v6219)
   t78 = (v6140 + v6080)
   t79 = (v6156 + v6146)
   t80 = (v6146 - v6336)
   t81 = concat(extract<63:8>(v6303), 0x1)
   t82 = (v6522 + v6336)
   t83 = (v6554 - v6080)
   t84 = (v6564 * v6566)
   t85 = (v6080 + v6568)
   t86 = -(v6572)
   t87 = (v6556 - v6601)
   t88 = (v6619 - v6572)
   t89 = (v6647 * v6566)
   t90 = (v6653 + v6649)
   t91 = (v6686 + v6678)
   t92 = (v6712 + v6704)
   t93 = (v6917 - v6902)
   t94 = (v6935 + v6927)
   t95 = (v6892 - v6902)
   t96 = (v7415 * v6566)
   t97 = (v7429 + v7421)
   t98 = (v7451 + v7443)
   t99 = (v7417 + v7325)
  t100 = (v7505 + v7497)
  t101 = (v7507 + v5920)
  t102 = (v7713 * v7711)
  t103 = (v7719 >> 0x20)
  t104 = (v7728 >> 0x3c)
  t105 = (v7721 >> (zext<64>(extract<7:0>(v7730)) & 0x3f))
  t106 = (v7737 ^ v7715)
  t107 = (v7746 * v7711)
  t108 = (v7753 ^ v7557)
  t109 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t110 = (v7766 * v7757)
  t111 = (v7772 ^ v7768)
  t112 = zext<?>(v7781)
  t113 = concat(extract<63:8>(v7782), (extract<7:0>(v7781) ^ 0xa5))
  t114 = zext<?>(v7793)
  t115 = zext<?>(v7796)
  t116 = zext<?>(v7818)
  t117 = (v7832 * v7757)
  t118 = (v7838 ^ v7557)
  t119 = (v7840 ^ v7834)
  t120 = (v7854 * v7757)
  t121 = (v7860 ^ v7856)
  t122 = (v7821 * v7757)
  t123 = (v7873 - v7869)
  t124 = extract<63:56>(v2059)
  t125 = extract<55:48>(v2059)
  t126 = extract<47:40>(v2059)
  t127 = extract<39:32>(v2059)
  t128 = extract<31:24>(v2059)
  t129 = extract<23:16>(v2059)
  t130 = extract<15:8>(v2059)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2056)
  t139 = extract<55:48>(v2056)
  t140 = extract<47:40>(v2056)
  t141 = extract<39:32>(v2056)
  t142 = extract<31:24>(v2056)
  t143 = extract<23:16>(v2056)
  t144 = extract<15:8>(v2056)
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2049)
  t153 = extract<55:48>(v2049)
  t154 = extract<47:40>(v2049)
  t155 = extract<39:32>(v2049)
  t156 = extract<31:24>(v2049)
  t157 = extract<23:16>(v2049)
  t158 = extract<15:8>(v2049)
  t159 = extract<63:56>(v2055)
  t160 = extract<55:48>(v2055)
  t161 = extract<47:40>(v2055)
  t162 = extract<39:32>(v2055)
  t163 = extract<31:24>(v2055)
  t164 = extract<23:16>(v2055)
  t165 = extract<15:8>(v2055)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2247)
  t181 = extract<55:48>(v2247)
  t182 = extract<47:40>(v2247)
  t183 = extract<39:32>(v2247)
  t184 = extract<31:24>(v2247)
  t185 = extract<23:16>(v2247)
  t186 = extract<15:8>(v2247)
  t187 = extract<63:56>(v2058)
  t188 = extract<55:48>(v2058)
  t189 = extract<47:40>(v2058)
  t190 = extract<39:32>(v2058)
  t191 = extract<31:24>(v2058)
  t192 = extract<23:16>(v2058)
  t193 = extract<15:8>(v2058)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = extract<63:56>(v3129)
  t209 = extract<55:48>(v3129)
  t210 = extract<47:40>(v3129)
  t211 = extract<39:32>(v3129)
  t212 = extract<31:24>(v3129)
  t213 = extract<23:16>(v3129)
  t214 = extract<15:8>(v3129)
  t215 = extract<63:56>(v3164)
  t216 = extract<55:48>(v3164)
  t217 = extract<47:40>(v3164)
  t218 = extract<39:32>(v3164)
  t219 = extract<31:24>(v3164)
  t220 = extract<23:16>(v3164)
  t221 = extract<15:8>(v3164)
  t222 = extract<63:56>(v3816)
  t223 = extract<55:48>(v3816)
  t224 = extract<47:40>(v3816)
  t225 = extract<39:32>(v3816)
  t226 = extract<31:24>(v3816)
  t227 = extract<23:16>(v3816)
  t228 = extract<15:8>(v3816)
  t229 = (v4149 - v4156)
  t230 = (extract<31:0>(v4168) & extract<31:0>(v4096))
  t231 = extract<63:56>(v4171)
  t232 = extract<55:48>(v4171)
  t233 = extract<47:40>(v4171)
  t234 = extract<39:32>(v4171)
  t235 = extract<31:24>(v4170)
  t236 = extract<23:16>(v4170)
  t237 = extract<15:8>(v4170)
  t238 = extract<63:56>(v4700)
  t239 = extract<55:48>(v4700)
  t240 = extract<47:40>(v4700)
  t241 = extract<39:32>(v4700)
  t242 = extract<31:24>(v4700)
  t243 = extract<23:16>(v4700)
  t244 = extract<15:8>(v4700)
  t245 = extract<63:56>(v5501)
  t246 = extract<55:48>(v5501)
  t247 = extract<47:40>(v5501)
  t248 = extract<39:32>(v5501)
  t249 = extract<31:24>(v5501)
  t250 = extract<23:16>(v5501)
  t251 = extract<15:8>(v5501)
  t252 = extract<63:56>(v5514)
  t253 = extract<55:48>(v5514)
  t254 = extract<47:40>(v5514)
  t255 = extract<39:32>(v5514)
  t256 = extract<31:24>(v5514)
  t257 = extract<23:16>(v5514)
  t258 = extract<15:8>(v5514)
  t259 = extract<63:56>(v5540)
  t260 = extract<55:48>(v5540)
  t261 = extract<47:40>(v5540)
  t262 = extract<39:32>(v5540)
  t263 = extract<31:24>(v5540)
  t264 = extract<23:16>(v5540)
  t265 = extract<15:8>(v5540)
  t266 = extract<63:56>(v5555)
  t267 = extract<55:48>(v5555)
  t268 = extract<47:40>(v5555)
  t269 = extract<39:32>(v5555)
  t270 = extract<31:24>(v5555)
  t271 = extract<23:16>(v5555)
  t272 = extract<15:8>(v5555)
  t273 = extract<63:56>(v5581)
  t274 = extract<55:48>(v5581)
  t275 = extract<47:40>(v5581)
  t276 = extract<39:32>(v5581)
  t277 = extract<31:24>(v5581)
  t278 = extract<23:16>(v5581)
  t279 = extract<15:8>(v5581)
  t280 = extract<63:56>(v5594)
  t281 = extract<55:48>(v5594)
  t282 = extract<47:40>(v5594)
  t283 = extract<39:32>(v5594)
  t284 = extract<31:24>(v5594)
  t285 = extract<23:16>(v5594)
  t286 = extract<15:8>(v5594)
  t287 = extract<63:56>(v5620)
  t288 = extract<55:48>(v5620)
  t289 = extract<47:40>(v5620)
  t290 = extract<39:32>(v5620)
  t291 = extract<31:24>(v5620)
  t292 = extract<23:16>(v5620)
  t293 = extract<15:8>(v5620)
  t294 = extract<63:56>(v5663)
  t295 = extract<55:48>(v5663)
  t296 = extract<47:40>(v5663)
  t297 = extract<39:32>(v5663)
  t298 = extract<31:24>(v5663)
  t299 = extract<23:16>(v5663)
  t300 = extract<15:8>(v5663)
  t301 = extract<63:56>(v5920)
  t302 = extract<55:48>(v5920)
  t303 = extract<47:40>(v5920)
  t304 = extract<39:32>(v5920)
  t305 = extract<31:24>(v5920)
  t306 = extract<23:16>(v5920)
  t307 = extract<15:8>(v5920)
  t308 = extract<63:56>(v6042)
  t309 = extract<55:48>(v6042)
  t310 = extract<47:40>(v6042)
  t311 = extract<39:32>(v6042)
  t312 = extract<31:24>(v6042)
  t313 = extract<23:16>(v6042)
  t314 = extract<15:8>(v6042)
  t315 = extract<63:56>(v6438)
  t316 = extract<55:48>(v6438)
  t317 = extract<47:40>(v6438)
  t318 = extract<39:32>(v6438)
  t319 = extract<31:24>(v6438)
  t320 = extract<23:16>(v6438)
  t321 = extract<15:8>(v6438)
  t322 = extract<63:56>(v6451)
  t323 = extract<55:48>(v6451)
  t324 = extract<47:40>(v6451)
  t325 = extract<39:32>(v6451)
  t326 = extract<31:24>(v6451)
  t327 = extract<23:16>(v6451)
  t328 = extract<15:8>(v6451)
  t329 = extract<63:56>(v6320)
  t330 = extract<55:48>(v6320)
  t331 = extract<47:40>(v6320)
  t332 = extract<39:32>(v6320)
  t333 = extract<31:24>(v6320)
  t334 = extract<23:16>(v6320)
  t335 = extract<15:8>(v6320)
  t336 = extract<63:56>(v6328)
  t337 = extract<55:48>(v6328)
  t338 = extract<47:40>(v6328)
  t339 = extract<39:32>(v6328)
  t340 = extract<31:24>(v6328)
  t341 = extract<23:16>(v6328)
  t342 = extract<15:8>(v6328)
  t343 = extract<63:56>(v6303)
  t344 = extract<55:48>(v6303)
  t345 = extract<47:40>(v6303)
  t346 = extract<39:32>(v6303)
  t347 = extract<31:24>(v6303)
  t348 = extract<23:16>(v6303)
  t349 = extract<15:8>(v6303)
  t350 = extract<63:56>(v6526)
  t351 = extract<55:48>(v6526)
  t352 = extract<47:40>(v6526)
  t353 = extract<39:32>(v6526)
  t354 = extract<31:24>(v6526)
  t355 = extract<23:16>(v6526)
  t356 = extract<15:8>(v6526)
  t357 = extract<63:56>(v6768)
  t358 = extract<55:48>(v6768)
  t359 = extract<47:40>(v6768)
  t360 = extract<39:32>(v6768)
  t361 = extract<31:24>(v6768)
  t362 = extract<23:16>(v6768)
  t363 = extract<15:8>(v6768)
  t364 = extract<63:56>(v6834)
  t365 = extract<55:48>(v6834)
  t366 = extract<47:40>(v6834)
  t367 = extract<39:32>(v6834)
  t368 = extract<31:24>(v6834)
  t369 = extract<23:16>(v6834)
  t370 = extract<15:8>(v6834)
  t371 = extract<63:56>(v6979)
  t372 = extract<55:48>(v6979)
  t373 = extract<47:40>(v6979)
  t374 = extract<39:32>(v6979)
  t375 = extract<31:24>(v6979)
  t376 = extract<23:16>(v6979)
  t377 = extract<15:8>(v6979)
  t378 = extract<63:56>(v7014)
  t379 = extract<55:48>(v7014)
  t380 = extract<47:40>(v7014)
  t381 = extract<39:32>(v7014)
  t382 = extract<31:24>(v7014)
  t383 = extract<23:16>(v7014)
  t384 = extract<15:8>(v7014)
  t385 = extract<63:56>(v7143)
  t386 = extract<55:48>(v7143)
  t387 = extract<47:40>(v7143)
  t388 = extract<39:32>(v7143)
  t389 = extract<31:24>(v7143)
  t390 = extract<23:16>(v7143)
  t391 = extract<15:8>(v7143)
  t392 = extract<63:56>(v7573)
  t393 = extract<55:48>(v7573)
  t394 = extract<47:40>(v7573)
  t395 = extract<39:32>(v7573)
  t396 = extract<31:24>(v7573)
  t397 = extract<23:16>(v7573)
  t398 = extract<15:8>(v7573)
  t399 = extract<63:56>(v7577)
  t400 = extract<55:48>(v7577)
  t401 = extract<47:40>(v7577)
  t402 = extract<39:32>(v7577)
  t403 = extract<31:24>(v7577)
  t404 = extract<23:16>(v7577)
  t405 = extract<15:8>(v7577)
  t406 = extract<63:56>(v7593)
  t407 = extract<55:48>(v7593)
  t408 = extract<47:40>(v7593)
  t409 = extract<39:32>(v7593)
  t410 = extract<31:24>(v7593)
  t411 = extract<23:16>(v7593)
  t412 = extract<15:8>(v7593)
  t413 = extract<63:56>(v7551)
  t414 = extract<55:48>(v7551)
  t415 = extract<47:40>(v7551)
  t416 = extract<39:32>(v7551)
  t417 = extract<31:24>(v7551)
  t418 = extract<23:16>(v7551)
  t419 = extract<15:8>(v7551)
  t420 = extract<63:56>(v7607)
  t421 = extract<55:48>(v7607)
  t422 = extract<47:40>(v7607)
  t423 = extract<39:32>(v7607)
  t424 = extract<31:24>(v7607)
  t425 = extract<23:16>(v7607)
  t426 = extract<15:8>(v7607)
  t427 = extract<63:56>(v7585)
  t428 = extract<55:48>(v7585)
  t429 = extract<47:40>(v7585)
  t430 = extract<39:32>(v7585)
  t431 = extract<31:24>(v7585)
  t432 = extract<23:16>(v7585)
  t433 = extract<15:8>(v7585)
  t434 = (extract<31:0>(v7757) * 0x3c)
  t435 = extract<31:0>(v7764)
  t436 = (v7793 << (zext<32>((extract<7:0>(v7781) ^ 0xa5)) & 0x1f))
  t437 = (v7764 & v7774)
  t438 = ((v7816 == 1) ? v7796 : 0x0)
  t439 = extract<15:8>(v7818)
  t440 = extract<7:0>(v7818)
  t441 = extract<15:0>(v7818)
  t442 = extract<63:56>(v7862)
  t443 = extract<55:48>(v7862)
  t444 = extract<47:40>(v7862)
  t445 = extract<39:32>(v7862)
  t446 = extract<31:24>(v7862)
  t447 = extract<23:16>(v7862)
  t448 = extract<15:8>(v7862)
  t449 = extract<7:0>(v7875)
  t450 = (0x2 * extract<7:0>(v7875))
  t451 = (0x3 * extract<7:0>(v7875))
  t452 = (0x4 * extract<7:0>(v7875))
  t453 = (0x5 * extract<7:0>(v7875))
  t454 = (0x6 * extract<7:0>(v7875))
  t455 = (0x7 * extract<7:0>(v7875))
  t456 = (0x8 * extract<7:0>(v7875))
  t457 = (0x9 * extract<7:0>(v7875))
  t458 = (0xa * extract<7:0>(v7875))
  t459 = (0xb * extract<7:0>(v7875))
  t460 = (0xc * extract<7:0>(v7875))
  t461 = (0xd * extract<7:0>(v7875))
  t462 = (0xe * extract<7:0>(v7875))
  t463 = (0xf * extract<7:0>(v7875))
  t464 = (0x10 * extract<7:0>(v7875))
  t465 = (0x11 * extract<7:0>(v7875))
  t466 = (0x12 * extract<7:0>(v7875))
  t467 = (0x13 * extract<7:0>(v7875))
  t468 = (0x14 * extract<7:0>(v7875))
  t469 = (0x15 * extract<7:0>(v7875))
  t470 = (0x16 * extract<7:0>(v7875))
  t471 = (0x17 * extract<7:0>(v7875))
  t472 = (0x18 * extract<7:0>(v7875))
  t473 = (0x19 * extract<7:0>(v7875))
  t474 = (0x1a * extract<7:0>(v7875))
  t475 = (0x1b * extract<7:0>(v7875))
  t476 = (0x1c * extract<7:0>(v7875))
  t477 = (0x1d * extract<7:0>(v7875))
  t478 = (0x1e * extract<7:0>(v7875))
  t479 = (0x1f * extract<7:0>(v7875))
  t480 = (0x20 * extract<7:0>(v7875))
  t481 = (0x21 * extract<7:0>(v7875))
  t482 = (0x22 * extract<7:0>(v7875))
  t483 = (0x23 * extract<7:0>(v7875))
  t484 = (0x24 * extract<7:0>(v7875))
  t485 = (0x25 * extract<7:0>(v7875))
  t486 = (0x26 * extract<7:0>(v7875))
  t487 = (0x27 * extract<7:0>(v7875))
  t488 = (0x28 * extract<7:0>(v7875))
  t489 = (0x29 * extract<7:0>(v7875))
  t490 = (0x2a * extract<7:0>(v7875))
  t491 = (0x2b * extract<7:0>(v7875))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180221dac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18142da01: mov rbp, rsp
    rbp = v2809;

    // 0x18142da0b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18142da13: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x18142da67: mov rdx, r8
    rdx = v2881;

    // 0x18142da76: mov r10, r8
    r10 = v2881;

    // 0x18142da79: mov r15, r8
    r15 = v2881;

    // 0x18142da89: mov r11, r10
    r11 = v2904;

    // 0x18142daa0: mov r10, r9
    r10 = v2831;

    // 0x18142dadf: mov r9, rsi
    r9 = v3038;

    // 0x18142daef: sub r8, rdi
    r8 = v3052;

    // 0x18142daf5: add rbx, rdi
    rbx = v3068;

    // 0x18142dafc: mov r10, r9
    r10 = v3040;

    // 0x18142db03: add rbx, r8
    rbx = v3076;

    // 0x18142db17: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18142db26: sub rdi, r8
    rdi = t1;

    // 0x18142db33: add r9, rdi
    r9 = t2;

    // 0x18142db3a: add r9, r8
    r9 = v3129;

    // 0x18142db65: mov rax, rsi
    rax = v3042;

    // 0x18142db6e: imul rax, rdi
    rax = v3246;

    // 0x18142db94: mov r8, rsi
    r8 = v3042;

    // 0x18142db9a: imul r8, rdi
    r8 = v3325;

    // 0x18142dbc3: mov r8, rsi
    r8 = v3042;

    // 0x18142dbc9: imul r8, rdi
    r8 = v3404;

    // 0x18142dbf5: mov r8, rsi
    r8 = v3042;

    // 0x18142dbfb: imul r8, rdi
    r8 = v3483;

    // 0x18142dc24: mov r8, rsi
    r8 = v3042;

    // 0x18142dc2a: imul r8, rdi
    r8 = v3562;

    // 0x18142dc59: mov r8, rsi
    r8 = v3042;

    // 0x18142dc5f: imul r8, rdi
    r8 = v3641;

    // 0x18142dc97: mov rcx, rsi
    rcx = v3042;

    // 0x18142dc9d: imul rcx, rdi
    rcx = v3729;

    // 0x18142dcc0: imul rsi, rdi
    rsi = v3793;

    // 0x18142dccb: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18142dcdd: mov r9, rax
    r9 = v3816;

    // 0x18142dce0: xor r9, rdx
    r9 = t3;

    // 0x18142dce3: imul r9, rdx
    r9 = t4;

    // 0x18142dce7: mov rcx, r9
    rcx = v3829;

    // 0x18142dcea: shr rcx, 0x3c
    rcx = t5;

    // 0x18142dcee: mov r8, r9
    r8 = v3829;

    // 0x18142dcf1: shr r8, 0x20
    r8 = t6;

    // 0x18142dcf5: shr r8, cl
    r8 = t7;

    // 0x18142dd02: mov r11, rax
    r11 = v3816;

    // 0x18142dd05: xor r11, r10
    r11 = t8;

    // 0x18142dd08: imul r11, r10
    r11 = t9;

    // 0x18142dd0c: mov rcx, r11
    rcx = v3869;

    // 0x18142dd0f: shr rcx, 0x3c
    rcx = t10;

    // 0x18142dd13: mov rdi, r11
    rdi = v3869;

    // 0x18142dd16: shr rdi, 0x20
    rdi = t11;

    // 0x18142dd1a: shr rdi, cl
    rdi = t12;

    // 0x18142dd1d: xor r8, r9
    r8 = t13;

    // 0x18142dd20: imul r8, rdx
    r8 = t14;

    // 0x18142dd24: xor rdi, r11
    rdi = t15;

    // 0x18142dd27: imul rdi, r10
    rdi = t16;

    // 0x18142dd2b: xor r8, rdi
    r8 = t17;

    // 0x18142dd38: add rdx, r8
    rdx = t18;

    // 0x18142dd45: mov r9, rax
    r9 = v3816;

    // 0x18142dd48: xor r9, r8
    r9 = t19;

    // 0x18142dd4b: imul r9, r8
    r9 = t20;

    // 0x18142dd4f: mov rcx, r9
    rcx = v3948;

    // 0x18142dd52: shr rcx, 0x3c
    rcx = t21;

    // 0x18142dd56: mov r10, r9
    r10 = v3948;

    // 0x18142dd59: shr r10, 0x20
    r10 = t22;

    // 0x18142dd5d: shr r10, cl
    r10 = t23;

    // 0x18142dd60: xor r10, r9
    r10 = t24;

    // 0x18142dd63: imul r10, r8
    r10 = t25;

    // 0x18142dd67: xor r10, rdi
    r10 = t26;

    // 0x18142dd74: xor r8, r10
    r8 = t27;

    // 0x18142dd81: mov r10, rax
    r10 = v3816;

    // 0x18142dd8b: xor r10, r9
    r10 = t28;

    // 0x18142dd8e: imul r10, r9
    r10 = t29;

    // 0x18142dd92: mov rcx, r10
    rcx = v4026;

    // 0x18142dd95: shr rcx, 0x3c
    rcx = t30;

    // 0x18142dd99: mov r11, r10
    r11 = v4026;

    // 0x18142dd9c: shr r11, 0x20
    r11 = t31;

    // 0x18142dda0: shr r11, cl
    r11 = t32;

    // 0x18142dda3: xor r11, r10
    r11 = t33;

    // 0x18142dda6: imul r11, r9
    r11 = t34;

    // 0x18142ddaa: xor r11, rdi
    r11 = t35;

    // 0x18142ddb7: xor rcx, r11
    rcx = t36;

    // 0x18142ddbc: or rcx, r8
    rcx = t37;

    // 0x18142ddbf: sete bl
    rbx = t38;

    // 0x18142ddcc: mov r9, rax
    r9 = v3816;

    // 0x18142ddcf: xor r9, r8
    r9 = t39;

    // 0x18142ddd2: imul r9, r8
    r9 = t40;

    // 0x18142ddd6: mov rcx, r9
    rcx = v4109;

    // 0x18142ddd9: shr rcx, 0x3c
    rcx = t41;

    // 0x18142dddd: mov r10, r9
    r10 = v4109;

    // 0x18142dde0: shr r10, 0x20
    r10 = t42;

    // 0x18142dde4: shr r10, cl
    r10 = t43;

    // 0x18142dde7: xor r10, r9
    r10 = t44;

    // 0x18142ddea: imul r10, r8
    r10 = t45;

    // 0x18142ddee: xor r10, rdi
    r10 = t46;

    // 0x18142de03: sete cl
    rcx = t47;

    // 0x18142de06: and ecx, ebx
    rcx = t48;

    // 0x18142de08: mov rax, rcx
    rax = v4171;

    // 0x18142de1c: mov r9, r15
    r9 = v2902;

    // 0x18142de26: mov rcx, r9
    rcx = v4202;

    // 0x18142de2d: mov rdi, r9
    rdi = v4202;

    // 0x18142de41: mov r11, r15
    r11 = v2902;

    // 0x18142de4b: mov rcx, r11
    rcx = v4242;

    // 0x18142de52: mov rbx, r11
    rbx = v4242;

    // 0x18142de84: mov r10, r15
    r10 = v2902;

    // 0x18142de8e: mov rcx, r10
    rcx = v4320;

    // 0x18142de95: mov r11, r10
    r11 = v4320;

    // 0x18142dec0: mov r11, r15
    r11 = v2902;

    // 0x18142ded1: mov rcx, r11
    rcx = v4398;

    // 0x18142ded8: mov rbx, r11
    rbx = v4398;

    // 0x18142dedf: shr rbx, cl
    rbx = v4413;

    // 0x18142defc: imul rdx, rax
    rdx = t49;

    // 0x18142df0b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2877;

    // 0x18142df23: sub r8, rdx
    r8 = t50;

    // 0x18142df3c: mov rsi, rcx
    rsi = v4529;

    // 0x18142df4d: mov r9, r15
    r9 = v2902;

    // 0x18142df57: mov rcx, r9
    rcx = v4560;

    // 0x18142df5e: mov r10, r9
    r10 = v4560;

    // 0x18142df79: add r8, rdx
    r8 = v4461;

    // 0x18142df7c: mov rax, r10
    rax = v4600;

    // 0x18142df7f: sub rax, r8
    rax = t51;

    // 0x18142df8c: add r9, rax
    r9 = t52;

    // 0x18142df8f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x18142dfa1: mov rdi, r10
    rdi = v4646;

    // 0x18142dfab: mov rcx, rdi
    rcx = v4659;

    // 0x18142dfb2: mov rdx, rdi
    rdx = v4659;

    // 0x18142dfc0: add r9, r8
    r9 = v4618;

    // 0x18142dfc3: mov rbx, r9
    rbx = v4692;

    // 0x18142dfd7: mov r8, r10
    r8 = v4646;

    // 0x18142dfe1: mov rcx, r8
    rcx = v4724;

    // 0x18142dfe8: mov rax, r8
    rax = v4724;

    // 0x18142e006: mov r8, r10
    r8 = v4646;

    // 0x18142e010: mov rcx, r8
    rcx = v4782;

    // 0x18142e017: mov r9, r8
    r9 = v4782;

    // 0x18142e02e: mov r11, rcx
    r11 = v4813;

    // 0x18142e059: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3040;

    // 0x18142e06a: sub rdi, rbx
    rdi = t53;

    // 0x18142e07b: mov r15, rdi
    r15 = v4905;

    // 0x18142e07e: mov rcx, r11
    rcx = v4820;

    // 0x18142e094: mov rdi, r10
    rdi = v4646;

    // 0x18142e09e: mov rcx, rdi
    rcx = v4940;

    // 0x18142e0a5: mov r8, rdi
    r8 = v4940;

    // 0x18142e0d2: mov r9, rcx
    r9 = v5014;

    // 0x18142e0df: mov rdi, r10
    rdi = v4646;

    // 0x18142e0e9: mov rcx, rdi
    rcx = v5029;

    // 0x18142e0f0: mov r8, rdi
    r8 = v5029;

    // 0x18142e10e: sub r8, rbx
    r8 = t54;

    // 0x18142e111: mov r11, rbx
    r11 = v4700;

    // 0x18142e11b: sub r8, r15
    r8 = v5096;

    // 0x18142e11e: mov r13, r15
    r13 = v4909;

    // 0x18142e132: add r15, r8
    r15 = t55;

    // 0x18142e170: mov rsi, r10
    rsi = v4646;

    // 0x18142e17a: mov rcx, rsi
    rcx = v5204;

    // 0x18142e181: mov rdx, rsi
    rdx = v5204;

    // 0x18142e19c: mov rdi, r10
    rdi = v4646;

    // 0x18142e1a6: mov rcx, rdi
    rcx = v5255;

    // 0x18142e1ad: mov rsi, rdi
    rsi = v5255;

    // 0x18142e1cb: mov rdi, r10
    rdi = v4646;

    // 0x18142e1d5: mov rcx, rdi
    rcx = v5313;

    // 0x18142e1dc: mov r8, rdi
    r8 = v5313;

    // 0x18142e214: add rdx, r11
    rdx = v5104;

    // 0x18142e221: sub rdi, rdx
    rdi = t56;

    // 0x18142e244: mov rax, r10
    rax = v4646;

    // 0x18142e247: mov r11, r10
    r11 = v4646;

    // 0x18142e258: mov rcx, rax
    rcx = v5457;

    // 0x18142e25f: mov r8, r12
    r8 = v2673;

    // 0x18142e262: mov r12, rax
    r12 = v5457;

    // 0x18142e26c: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x18142e276: mov rcx, qword ptr [r8 + 8]
    rcx = v2059;

    // 0x18142e27e: mov rcx, qword ptr [r8 + 0x38]
    rcx = v2050;

    // 0x18142e289: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2234;

    // 0x18142e294: mov rcx, qword ptr [r8 + 0x78]
    rcx = v2048;

    // 0x18142e29f: mov r9, qword ptr [r8 + 0x80]
    r9 = v2049;

    // 0x18142e2a6: mov rcx, qword ptr [r8 + 0xa0]
    rcx = v2055;

    // 0x18142e2c2: mov rcx, qword ptr [r8 + 0x120]
    rcx = v2058;

    // 0x18142e2d0: mov rcx, qword ptr [r8 + 0x138]
    rcx = v2053;

    // 0x18142e2de: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2411;

    // 0x18142e2ec: mov rcx, qword ptr [r8 + 0x178]
    rcx = v2057;

    // 0x18142e2fa: mov rcx, qword ptr [r8 + 0x1a0]
    rcx = v2742;

    // 0x18142e308: mov rcx, qword ptr [r8 + 0x1a8]
    rcx = v2755;

    // 0x18142e320: mov r10, qword ptr [rbp - 0x28]
    r10 = v3101;

    // 0x18142e324: mov r14, qword ptr [rbp - 0x20]
    r14 = v3164;

    // 0x18142e347: mov rax, qword ptr [rbp - 0x58]
    rax = v3217;

    // 0x18142e34b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3256;

    // 0x18142e357: mov rax, qword ptr [rbp - 0x48]
    rax = v3305;

    // 0x18142e35b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3333;

    // 0x18142e367: mov rax, qword ptr [rbp - 0x38]
    rax = v3384;

    // 0x18142e36b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3412;

    // 0x18142e384: mov r14, rcx
    r14 = v5757;

    // 0x18142e398: mov rcx, r11
    rcx = v5775;

    // 0x18142e39f: mov r13, r11
    r13 = v5775;

    // 0x18142e3b7: mov rax, r13
    rax = v5815;

    // 0x18142e3ba: sub rax, qword ptr [rbp - 0xe8]
    rax = t57;

    // 0x18142e3c1: sub rax, qword ptr [rbp - 0xf0]
    rax = v5835;

    // 0x18142e3c8: sub rax, r15
    rax = v5843;

    // 0x18142e3cb: sub rax, rdi
    rax = v5851;

    // 0x18142e3d8: add rcx, rax
    rcx = t58;

    // 0x18142e3db: add rdx, qword ptr [rbp - 0xc8]
    rdx = t59;

    // 0x18142e3e2: add rdx, rdi
    rdx = v5877;

    // 0x18142e3ef: add rax, rdx
    rax = t60;

    // 0x18142e3f2: mov r13, r14
    r13 = v5764;

    // 0x18142e3fd: add rax, rcx
    rax = v5895;

    // 0x18142e404: mov al, byte ptr [rbp - 1]
    rax = t61;

    // 0x18142e40a: or al, cl
    rax = t62;

    // 0x18142e40c: mov dl, byte ptr [rbp - 2]
    rdx = t63;

    // 0x18142e40f: or dl, cl
    rdx = t63;

    // 0x18142e411: and dl, al
    rdx = t63;

    // 0x18142e413: mov r11, qword ptr [rbp - 0x10]
    r11 = v5501;

    // 0x18142e417: sub r11, r12
    r11 = v5966;

    // 0x18142e41a: mov r14, qword ptr [rbp - 0x98]
    r14 = v5407;

    // 0x18142e421: or r13, r14
    r13 = v5976;

    // 0x18142e424: mov rdi, r13
    rdi = v5978;

    // 0x18142e427: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4892;

    // 0x18142e42e: or rdi, rsi
    rdi = v5987;

    // 0x18142e431: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5060;

    // 0x18142e435: or rdi, rcx
    rdi = v5996;

    // 0x18142e43f: or rdi, rax
    rdi = v6005;

    // 0x18142e446: mov rax, r11
    rax = v5968;

    // 0x18142e449: imul rax, rdi
    rax = v6036;

    // 0x18142e44d: add rax, r12
    rax = v6038;

    // 0x18142e472: xor rdx, qword ptr [rbp - 0xe0]
    rdx = t64;

    // 0x18142e479: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5514;

    // 0x18142e480: sub rbx, rdx
    rbx = t65;

    // 0x18142e483: mov rax, qword ptr [rbp - 0xd8]
    rax = v4482;

    // 0x18142e48a: or rax, rsi
    rax = v5987;

    // 0x18142e48d: or rax, qword ptr [rbp - 0xb8]
    rax = v4171;

    // 0x18142e494: mov rsi, r13
    rsi = v5978;

    // 0x18142e497: or rsi, rax
    rsi = v6106;

    // 0x18142e49a: or rsi, rcx
    rsi = v6115;

    // 0x18142e49d: mov r12, rcx
    r12 = v5996;

    // 0x18142e4a0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4529;

    // 0x18142e4a4: or rsi, rcx
    rsi = v6122;

    // 0x18142e4a7: imul rbx, rsi
    rbx = t66;

    // 0x18142e4ab: mov r10, qword ptr [rbp - 0x108]
    r10 = v5540;

    // 0x18142e4b2: mov r15, qword ptr [rbp - 0x100]
    r15 = v5555;

    // 0x18142e4b9: sub r10, r15
    r10 = t67;

    // 0x18142e4bc: imul r10, rsi
    r10 = t68;

    // 0x18142e4c0: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5646;

    // 0x18142e4d6: mov rsi, r9
    rsi = v5553;

    // 0x18142e4d9: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5633;

    // 0x18142e4e0: sub r9, rdi
    r9 = t69;

    // 0x18142e4e3: imul r9, r11
    r9 = v6193;

    // 0x18142e4e7: add r9, rdi
    r9 = t70;

    // 0x18142e4f4: imul rdi, r9
    rdi = t71;

    // 0x18142e4f8: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5568;

    // 0x18142e4ff: sub rsi, r9
    rsi = t72;

    // 0x18142e502: or rax, r12
    rax = v6106;

    // 0x18142e505: or rax, rcx
    rax = v6229;

    // 0x18142e508: imul rax, rsi
    rax = t73;

    // 0x18142e50c: sub rdi, r9
    rdi = t74;

    // 0x18142e50f: sub rdi, rax
    rdi = t75;

    // 0x18142e516: sub rsi, rdi
    rsi = v6221;

    // 0x18142e519: sub rsi, rax
    rsi = t76;

    // 0x18142e51c: add rax, r9
    rax = t77;

    // 0x18142e51f: add rax, rdi
    rax = v6283;

    // 0x18142e527: add rax, rsi
    rax = v6291;

    // 0x18142e52a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4996;

    // 0x18142e538: add rbx, rdx
    rbx = t78;

    // 0x18142e53b: add r10, r15
    r10 = t79;

    // 0x18142e53e: mov r14, qword ptr [rbp - 0x90]
    r14 = v4646;

    // 0x18142e545: sub r15, r14
    r15 = t80;

    // 0x18142e55a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3463;

    // 0x18142e55e: mov r12, qword ptr [rbp - 0x70]
    r12 = v3491;

    // 0x18142e56a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3542;

    // 0x18142e56e: mov r12, qword ptr [rbp - 0x190]
    r12 = v3570;

    // 0x18142e57d: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3621;

    // 0x18142e584: mov r12, qword ptr [rbp - 0x180]
    r12 = v3649;

    // 0x18142e593: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3698;

    // 0x18142e59a: mov r12, qword ptr [rbp - 0x168]
    r12 = v3737;

    // 0x18142e5a5: mov r12, qword ptr [rbp - 0x160]
    r12 = v3775;

    // 0x18142e5ac: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3801;

    // 0x18142e5bb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5920;

    // 0x18142e5c2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6042;

    // 0x18142e5d9: setne al
    rax = t81;

    // 0x18142e5dc: or al, r9b
    rax = t81;

    // 0x18142e5df: and al, dil
    rax = t81;

    // 0x18142e5e5: or rax, r13
    rax = v6513;

    // 0x18142e5e8: imul rax, r15
    rax = v6338;

    // 0x18142e5ec: add rax, r14
    rax = t82;

    // 0x18142e5f6: mov r10, qword ptr [rbp - 0x80]
    r10 = v5060;

    // 0x18142e5fa: or r10, qword ptr [rbp - 0x88]
    r10 = v4892;

    // 0x18142e601: mov r14, qword ptr [rbp - 0x150]
    r14 = v3816;

    // 0x18142e608: sub r14, rdx
    r14 = t83;

    // 0x18142e60b: mov rax, r14
    rax = v6556;

    // 0x18142e60e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4171;

    // 0x18142e615: imul rax, r15
    rax = t84;

    // 0x18142e619: add rdx, rax
    rdx = t85;

    // 0x18142e61c: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4482;

    // 0x18142e623: or r9, qword ptr [rbp - 0x18]
    r9 = v4529;

    // 0x18142e627: sub rsi, rdx
    rsi = t86;

    // 0x18142e62e: add rax, rsi
    rax = v6568;

    // 0x18142e631: sub r14, rax
    r14 = t87;

    // 0x18142e646: sub rax, rdx
    rax = t88;

    // 0x18142e649: add rdx, rsi
    rdx = v6572;

    // 0x18142e64c: sub rax, rsi
    rax = v6623;

    // 0x18142e659: imul rdi, r15
    rdi = t89;

    // 0x18142e667: add r11, rdi
    r11 = t90;

    // 0x18142e66e: mov r9, r10
    r9 = v6547;

    // 0x18142e671: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6005;

    // 0x18142e675: or rcx, r10
    rcx = v6669;

    // 0x18142e678: sub rdi, r11
    rdi = v6649;

    // 0x18142e685: add rbx, rdi
    rbx = t91;

    // 0x18142e690: sub rax, r9
    rax = v6639;

    // 0x18142e69d: add r10, rax
    r10 = t92;

    // 0x18142e6a0: add rdx, r9
    rdx = v6631;

    // 0x18142e6a3: sub r14, r9
    r14 = v6609;

    // 0x18142e6a6: mov r12, qword ptr [rbp - 0x98]
    r12 = v5407;

    // 0x18142e6b1: add rdx, r10
    rdx = v6722;

    // 0x18142e6b4: mov rax, r14
    rax = v6730;

    // 0x18142e6b7: sub rax, r10
    rax = v6752;

    // 0x18142e6ba: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5764;

    // 0x18142e6c2: add rax, rdx
    rax = v6744;

    // 0x18142e6de: mov r13, qword ptr [rbp - 0x38]
    r13 = v6018;

    // 0x18142e6e2: imul rax, r13
    rax = v6789;

    // 0x18142e6f4: mov rax, qword ptr [rbp - 0xe0]
    rax = v3129;

    // 0x18142e6fb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5715;

    // 0x18142e6ff: sub rax, rdx
    rax = v6818;

    // 0x18142e702: imul rax, r13
    rax = v6822;

    // 0x18142e706: add rax, rdx
    rax = v6830;

    // 0x18142e710: mov rax, qword ptr [rbp - 0xa0]
    rax = v5568;

    // 0x18142e717: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6385;

    // 0x18142e71b: sub rax, rdx
    rax = v6853;

    // 0x18142e71e: imul rax, r13
    rax = v6857;

    // 0x18142e722: add rax, rdx
    rax = v6865;

    // 0x18142e72c: mov r9, qword ptr [rbp - 0x128]
    r9 = v5581;

    // 0x18142e733: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6368;

    // 0x18142e737: sub r9, rdx
    r9 = v6888;

    // 0x18142e73a: mov r10, rcx
    r10 = v6671;

    // 0x18142e73d: imul r10, r9
    r10 = v6892;

    // 0x18142e74b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2833;

    // 0x18142e755: sub rax, rdx
    rax = v6910;

    // 0x18142e758: mov rcx, rdx
    rcx = v6890;

    // 0x18142e75b: sub rax, r10
    rax = t93;

    // 0x18142e768: add rdx, rax
    rdx = t94;

    // 0x18142e76b: lea rax, [r10 + rcx]
    rax = v6902;

    // 0x18142e76f: sub r9, r10
    r9 = t95;

    // 0x18142e776: add rax, rdx
    rax = v6945;

    // 0x18142e779: sub r9, rdx
    r9 = v6947;

    // 0x18142e780: add r9, rax
    r9 = v6959;

    // 0x18142e78a: mov rax, qword ptr [rbp - 0x130]
    rax = v5594;

    // 0x18142e791: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6402;

    // 0x18142e795: sub rax, rcx
    rax = v6998;

    // 0x18142e798: imul rax, r13
    rax = v7002;

    // 0x18142e79c: add rax, rcx
    rax = v7010;

    // 0x18142e7a6: mov r9, qword ptr [rbp - 0x138]
    r9 = v5607;

    // 0x18142e7ad: mov rax, r9
    rax = v7033;

    // 0x18142e7b0: mov r10, qword ptr [rbp - 0x90]
    r10 = v4646;

    // 0x18142e7ba: imul rax, qword ptr [rbp - 0x60]
    rax = v7039;

    // 0x18142e7d0: add rdx, r9
    rdx = v7033;

    // 0x18142e7e1: or r9, rsi
    r9 = v7084;

    // 0x18142e7f6: add rdx, r9
    rdx = v7098;

    // 0x18142e800: mov rax, qword ptr [rbp - 0x140]
    rax = v5620;

    // 0x18142e807: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5732;

    // 0x18142e80b: sub rax, rcx
    rax = v7127;

    // 0x18142e80e: imul rax, r13
    rax = v7131;

    // 0x18142e812: add rax, rcx
    rax = v7139;

    // 0x18142e81c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5488;

    // 0x18142e823: mov rax, r9
    rax = v7162;

    // 0x18142e826: mov r13, qword ptr [rbp - 0x78]
    r13 = v6425;

    // 0x18142e82a: sub rax, r13
    rax = v7164;

    // 0x18142e83e: mov rdx, r10
    rdx = v7037;

    // 0x18142e841: sub rdx, r13
    rdx = v7190;

    // 0x18142e844: sub rdx, rcx
    rdx = v7192;

    // 0x18142e84b: add rdx, rcx
    rdx = v7186;

    // 0x18142e84e: add rdx, r13
    rdx = v7166;

    // 0x18142e865: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5633;

    // 0x18142e88d: add rdx, rcx
    rdx = v7270;

    // 0x18142e8ba: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5527;

    // 0x18142e8c1: add rax, r10
    rax = v7325;

    // 0x18142e8c7: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5646;

    // 0x18142e8ef: add r9, rdx
    r9 = v7365;

    // 0x18142e90e: imul rax, r15
    rax = t96;

    // 0x18142e912: sub rdi, rbx
    rdi = v6678;

    // 0x18142e91f: add rcx, rdi
    rcx = t97;

    // 0x18142e926: sub rdi, rcx
    rdi = v7421;

    // 0x18142e933: add rdx, rdi
    rdx = t98;

    // 0x18142e93a: add rax, r10
    rax = t99;

    // 0x18142e93d: add rax, r11
    rax = v7465;

    // 0x18142e940: add rax, rbx
    rax = v7473;

    // 0x18142e943: add rax, rcx
    rax = v7481;

    // 0x18142e946: add rax, rdx
    rax = v7489;

    // 0x18142e953: add rcx, rax
    rcx = t100;

    // 0x18142e956: add rcx, qword ptr [rbp - 0x28]
    rcx = t101;

    // 0x18142e95a: mov r12, r8
    r12 = v5470;

    // 0x18142e964: pop rbp
    rbp = v2057;

    // 0x1803e710d: mov rsp, r12
    rsp = v7523;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6451;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6320;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6328;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6303;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6526;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6768;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6834;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6869;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6979;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7014;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7108;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7143;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180032a7c: mov rsi, rcx
    rsi = v7565;

    // 0x180032a89: mov r9, r8
    r9 = v7557;

    // 0x180032a8c: imul r9, rax
    r9 = t102;

    // 0x180032a90: mov r14, r9
    r14 = v7715;

    // 0x180032a93: shr r14, 0x20
    r14 = t103;

    // 0x180032a97: mov rcx, r9
    rcx = v7715;

    // 0x180032a9a: shr rcx, 0x3c
    rcx = t104;

    // 0x180032a9e: shr r14, cl
    r14 = t105;

    // 0x180032aa1: mov rdi, rdx
    rdi = v7567;

    // 0x180032aa4: xor r14, r9
    r14 = t106;

    // 0x180032aa7: imul r14, rax
    r14 = t107;

    // 0x180032aab: xor r14, r8
    r14 = t108;

    // 0x180032aae: mov rax, qword ptr [rdx + 0x10]
    rax = t109;

    // 0x180032abc: imul rcx, r14
    rcx = t110;

    // 0x180032aca: xor rdx, rcx
    rdx = t111;

    // 0x180032acd: imul ecx, r14d, 0x3c
    rcx = t112;

    // 0x180032ad1: xor cl, 0xa5
    rcx = t113;

    // 0x180032ad4: mov r9d, eax
    r9 = t114;

    // 0x180032ad7: shl r9d, cl
    r9 = t115;

    // 0x180032adf: cmove ebp, r9d
    rbp = t116;

    // 0x180032aed: lea rdx, [rsp + 0x36]
    rdx = 0x7fff001fefc6;

    // 0x180032af5: mov rcx, qword ptr [rsi + 8]
    rcx = 0x0;

    // 0x180032b03: imul rax, r14
    rax = t117;

    // 0x180032b11: xor rbx, r8
    rbx = t118;

    // 0x180032b14: xor rbx, rax
    rbx = t119;

    // 0x180032b21: imul rax, r14
    rax = t120;

    // 0x180032b2f: xor r8, rax
    r8 = t121;

    // 0x180032b32: imul r15, r14
    r15 = t122;

    // 0x180032b3d: sub rax, r15
    rax = t123;

    // 0x180032b45: mov r8, rsi
    r8 = v7709;

    // 0x180032b48: mov r9, rbx
    r9 = v7847;

    // 0x180032b4b: call rax
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee7f = t131;
    *(uint8_t*)0x7fff001fee7e = t132;
    *(uint8_t*)0x7fff001fee7d = t133;
    *(uint8_t*)0x7fff001fee7c = t134;
    *(uint8_t*)0x7fff001fee7b = t135;
    *(uint8_t*)0x7fff001fee7a = t136;
    *(uint8_t*)0x7fff001fee79 = t137;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t138;
    *(uint8_t*)0x7fff001fee26 = t139;
    *(uint8_t*)0x7fff001fee25 = t140;
    *(uint8_t*)0x7fff001fee24 = t141;
    *(uint8_t*)0x7fff001fee23 = t142;
    *(uint8_t*)0x7fff001fee22 = t143;
    *(uint8_t*)0x7fff001fee21 = t144;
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
    *(uint8_t*)0x7fff001feebf = t145;
    *(uint8_t*)0x7fff001feebe = t146;
    *(uint8_t*)0x7fff001feebd = t147;
    *(uint8_t*)0x7fff001feebc = t148;
    *(uint8_t*)0x7fff001feebb = t149;
    *(uint8_t*)0x7fff001feeba = t150;
    *(uint8_t*)0x7fff001feeb9 = t151;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t152;
    *(uint8_t*)0x7fff001feec6 = t153;
    *(uint8_t*)0x7fff001feec5 = t154;
    *(uint8_t*)0x7fff001feec4 = t155;
    *(uint8_t*)0x7fff001feec3 = t156;
    *(uint8_t*)0x7fff001feec2 = t157;
    *(uint8_t*)0x7fff001feec1 = t158;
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
    *(uint8_t*)0x7fff001feee7 = t159;
    *(uint8_t*)0x7fff001feee6 = t160;
    *(uint8_t*)0x7fff001feee5 = t161;
    *(uint8_t*)0x7fff001feee4 = t162;
    *(uint8_t*)0x7fff001feee3 = t163;
    *(uint8_t*)0x7fff001feee2 = t164;
    *(uint8_t*)0x7fff001feee1 = t165;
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
    *(uint8_t*)0x7fff001feeff = t166;
    *(uint8_t*)0x7fff001feefe = t167;
    *(uint8_t*)0x7fff001feefd = t168;
    *(uint8_t*)0x7fff001feefc = t169;
    *(uint8_t*)0x7fff001feefb = t170;
    *(uint8_t*)0x7fff001feefa = t171;
    *(uint8_t*)0x7fff001feef9 = t172;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t173;
    *(uint8_t*)0x7fff001fef0e = t174;
    *(uint8_t*)0x7fff001fef0d = t175;
    *(uint8_t*)0x7fff001fef0c = t176;
    *(uint8_t*)0x7fff001fef0b = t177;
    *(uint8_t*)0x7fff001fef0a = t178;
    *(uint8_t*)0x7fff001fef09 = t179;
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
    *(uint8_t*)0x7fff001fef37 = t180;
    *(uint8_t*)0x7fff001fef36 = t181;
    *(uint8_t*)0x7fff001fef35 = t182;
    *(uint8_t*)0x7fff001fef34 = t183;
    *(uint8_t*)0x7fff001fef33 = t184;
    *(uint8_t*)0x7fff001fef32 = t185;
    *(uint8_t*)0x7fff001fef31 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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
    *(uint8_t*)0x7fff001fef7f = t194;
    *(uint8_t*)0x7fff001fef7e = t195;
    *(uint8_t*)0x7fff001fef7d = t196;
    *(uint8_t*)0x7fff001fef7c = t197;
    *(uint8_t*)0x7fff001fef7b = t198;
    *(uint8_t*)0x7fff001fef7a = t199;
    *(uint8_t*)0x7fff001fef79 = t200;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t201;
    *(uint8_t*)0x7fff001fefbe = t202;
    *(uint8_t*)0x7fff001fefbd = t203;
    *(uint8_t*)0x7fff001fefbc = t204;
    *(uint8_t*)0x7fff001fefbb = t205;
    *(uint8_t*)0x7fff001fefba = t206;
    *(uint8_t*)0x7fff001fefb9 = t207;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040aec2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180221dbd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180221dcb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180221ddd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180221def: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180221e04: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18142da00: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18142da32: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc858fdf05b2c9647;

    // 0x18142da48: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc858fdf05b2c9648;

    // 0x18142da83: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x7fc2aad000;

    // 0x18142daa3: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xf0;
    *(uint64_t*)0x7fff001fec90 = v2831;

    // 0x18142dab7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x18142dac5: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xb6e54a4db87dd69b;

    // 0x18142dac8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18142dad8: cmp r14, r9
    *(bytes<0>*)<sym> = 0xb6e54a4db87dd69c;

    // 0x18142daff: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3040;

    // 0x18142db06: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3101;

    // 0x18142db1f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t208;
    *(uint8_t*)0x7fff001fed56 = t209;
    *(uint8_t*)0x7fff001fed55 = t210;
    *(uint8_t*)0x7fff001fed54 = t211;
    *(uint8_t*)0x7fff001fed53 = t212;
    *(uint8_t*)0x7fff001fed52 = t213;
    *(uint8_t*)0x7fff001fed51 = t214;
    *(uint64_t*)0x7fff001fed50 = v3129;

    // 0x18142db3d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t215;
    *(uint8_t*)0x7fff001fee16 = t216;
    *(uint8_t*)0x7fff001fee15 = t217;
    *(uint8_t*)0x7fff001fee14 = t218;
    *(uint8_t*)0x7fff001fee13 = t219;
    *(uint8_t*)0x7fff001fee12 = t220;
    *(uint8_t*)0x7fff001fee11 = t221;
    *(uint64_t*)0x7fff001fee10 = v3164;

    // 0x18142db4b: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x2b8;

    // 0x18142db5c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3217;

    // 0x18142db72: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3256;

    // 0x18142db80: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x2c0;

    // 0x18142db90: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3305;

    // 0x18142db9e: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3333;

    // 0x18142dbaf: cmp r9, r8
    *(bytes<0>*)<sym> = 0x7fc2aad000;

    // 0x18142dbbf: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3384;

    // 0x18142dbcd: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0xed;
    *(uint8_t*)0x7fff001fecee = 0xf0;
    *(uint8_t*)0x7fff001feced = 0x6e;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x3d;
    *(uint8_t*)0x7fff001fecea = 0x75;
    *(uint8_t*)0x7fff001fece9 = 0x19;
    *(uint64_t*)0x7fff001fece8 = v3412;

    // 0x18142dbe1: cmp r9, r8
    *(bytes<0>*)<sym> = 0x7fc2aad000;

    // 0x18142dbf1: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3463;

    // 0x18142dbff: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3491;

    // 0x18142dc10: cmp r9, r8
    *(bytes<0>*)<sym> = 0x7fc2aad000;

    // 0x18142dc20: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3542;

    // 0x18142dc2e: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0xed;
    *(uint8_t*)0x7fff001feca6 = 0xf0;
    *(uint8_t*)0x7fff001feca5 = 0x6e;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x3d;
    *(uint8_t*)0x7fff001feca2 = 0x75;
    *(uint8_t*)0x7fff001feca1 = 0x19;
    *(uint64_t*)0x7fff001feca0 = v3570;

    // 0x18142dc42: cmp r9, r8
    *(bytes<0>*)<sym> = 0x7fc2aad000;

    // 0x18142dc52: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x12;
    *(uint8_t*)0x7fff001fecae = 0x10;
    *(uint8_t*)0x7fff001fecad = 0x10;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xc2;
    *(uint8_t*)0x7fff001fecaa = 0xaa;
    *(uint8_t*)0x7fff001feca9 = 0xd2;
    *(uint64_t*)0x7fff001feca8 = v3621;

    // 0x18142dc63: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0xed;
    *(uint8_t*)0x7fff001fecb6 = 0xf0;
    *(uint8_t*)0x7fff001fecb5 = 0x6e;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x3d;
    *(uint8_t*)0x7fff001fecb2 = 0x75;
    *(uint8_t*)0x7fff001fecb1 = 0x19;
    *(uint64_t*)0x7fff001fecb0 = v3649;

    // 0x18142dc74: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x2e8;

    // 0x18142dc84: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x12;
    *(uint8_t*)0x7fff001fecc6 = 0x10;
    *(uint8_t*)0x7fff001fecc5 = 0x10;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0xc2;
    *(uint8_t*)0x7fff001fecc2 = 0xaa;
    *(uint8_t*)0x7fff001fecc1 = 0xd2;
    *(uint64_t*)0x7fff001fecc0 = v3698;

    // 0x18142dca1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xed;
    *(uint8_t*)0x7fff001fecce = 0xf0;
    *(uint8_t*)0x7fff001feccd = 0x6e;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x3d;
    *(uint8_t*)0x7fff001fecca = 0x75;
    *(uint8_t*)0x7fff001fecc9 = 0x19;
    *(uint64_t*)0x7fff001fecc8 = v3737;

    // 0x18142dca8: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x7fc2aad000;

    // 0x18142dcb6: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x12;
    *(uint8_t*)0x7fff001fecd6 = 0x10;
    *(uint8_t*)0x7fff001fecd5 = 0x10;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xc2;
    *(uint8_t*)0x7fff001fecd2 = 0xaa;
    *(uint8_t*)0x7fff001fecd1 = 0xd2;
    *(uint64_t*)0x7fff001fecd0 = v3775;

    // 0x18142dcc4: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xed;
    *(uint8_t*)0x7fff001fecde = 0xf0;
    *(uint8_t*)0x7fff001fecdd = 0x6e;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x3d;
    *(uint8_t*)0x7fff001fecda = 0x75;
    *(uint8_t*)0x7fff001fecd9 = 0x19;
    *(uint64_t*)0x7fff001fecd8 = v3801;

    // 0x18142dd84: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t222;
    *(uint8_t*)0x7fff001fece6 = t223;
    *(uint8_t*)0x7fff001fece5 = t224;
    *(uint8_t*)0x7fff001fece4 = t225;
    *(uint8_t*)0x7fff001fece3 = t226;
    *(uint8_t*)0x7fff001fece2 = t227;
    *(uint8_t*)0x7fff001fece1 = t228;
    *(uint64_t*)0x7fff001fece0 = v3816;

    // 0x18142ddfb: cmp r10, rcx
    *(bytes<0>*)<sym> = t229;

    // 0x18142de06: and ecx, ebx
    *(bytes<0>*)<sym> = t230;

    // 0x18142de0b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t231;
    *(uint8_t*)0x7fff001fed7e = t232;
    *(uint8_t*)0x7fff001fed7d = t233;
    *(uint8_t*)0x7fff001fed7c = t234;
    *(uint8_t*)0x7fff001fed7b = t235;
    *(uint8_t*)0x7fff001fed7a = t236;
    *(uint8_t*)0x7fff001fed79 = t237;
    *(uint64_t*)0x7fff001fed78 = v4171;

    // 0x18142dec3: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x12;
    *(uint8_t*)0x7fff001fecbe = 0x10;
    *(uint8_t*)0x7fff001fecbd = 0x10;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xc2;
    *(uint8_t*)0x7fff001fecba = 0xaa;
    *(uint8_t*)0x7fff001fecb9 = 0xd0;
    *(uint64_t*)0x7fff001fecb8 = v2902;

    // 0x18142df05: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x76;

    // 0x18142df12: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4482;

    // 0x18142df35: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18142df3f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4529;

    // 0x18142df72: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0xf5;
    *(uint8_t*)0x7fff001fec9e = 0xaf;
    *(uint8_t*)0x7fff001fec9d = 0xd8;
    *(uint8_t*)0x7fff001fec9c = 0xc6;
    *(uint8_t*)0x7fff001fec9b = 0x90;
    *(uint8_t*)0x7fff001fec9a = 0x44;
    *(uint8_t*)0x7fff001fec99 = 0x1a;
    *(uint64_t*)0x7fff001fec98 = v4600;

    // 0x18142e031: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xa9;
    *(uint8_t*)0x7fff001fed1e = 0xab;
    *(uint8_t*)0x7fff001fed1d = 0xaa;
    *(uint8_t*)0x7fff001fed1c = 0x91;
    *(uint8_t*)0x7fff001fed1b = 0x96;
    *(uint8_t*)0x7fff001fed1a = 0x99;
    *(uint8_t*)0x7fff001fed19 = 0x62;
    *(uint64_t*)0x7fff001fed18 = v4813;

    // 0x18142e04f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x22;
    *(uint8_t*)0x7fff001fed16 = 0xfd;
    *(uint8_t*)0x7fff001fed15 = 0x5f;
    *(uint8_t*)0x7fff001fed14 = 0x5e;
    *(uint8_t*)0x7fff001fed13 = 0x47;
    *(uint8_t*)0x7fff001fed12 = 0x51;
    *(uint8_t*)0x7fff001fed11 = 0x8b;
    *(uint64_t*)0x7fff001fed10 = v4853;

    // 0x18142e070: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4892;

    // 0x18142e0c8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x5d;
    *(uint8_t*)0x7fff001fed26 = 0xbb;
    *(uint8_t*)0x7fff001fed25 = 0xa7;
    *(uint8_t*)0x7fff001fed24 = 0x3c;
    *(uint8_t*)0x7fff001fed23 = 0xc9;
    *(uint8_t*)0x7fff001fed22 = 0x3f;
    *(uint8_t*)0x7fff001fed21 = 0x8f;
    *(uint64_t*)0x7fff001fed20 = v4996;

    // 0x18142e100: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5060;

    // 0x18142e114: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t238;
    *(uint8_t*)0x7fff001fed4e = t239;
    *(uint8_t*)0x7fff001fed4d = t240;
    *(uint8_t*)0x7fff001fed4c = t241;
    *(uint8_t*)0x7fff001fed4b = t242;
    *(uint8_t*)0x7fff001fed4a = t243;
    *(uint8_t*)0x7fff001fed49 = t244;
    *(uint64_t*)0x7fff001fed48 = v4700;

    // 0x18142e121: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4909;

    // 0x18142e143: cmp r14, rax
    *(bytes<0>*)<sym> = 0x963809e897f2bf07;

    // 0x18142e146: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18142e154: cmp r14, rax
    *(bytes<0>*)<sym> = 0x963809e897f2bf08;

    // 0x18142e157: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x31;
    *(uint8_t*)0x7fff001fed76 = 0x4c;
    *(uint8_t*)0x7fff001fed75 = 0xc7;
    *(uint8_t*)0x7fff001fed74 = 0xf9;
    *(uint8_t*)0x7fff001fed73 = 0x1b;
    *(uint8_t*)0x7fff001fed72 = 0xc7;
    *(uint8_t*)0x7fff001fed71 = 0x2e;
    *(uint64_t*)0x7fff001fed70 = v2833;

    // 0x18142e228: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5407;

    // 0x18142e24a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xba;
    *(uint8_t*)0x7fff001feda6 = 0xf1;
    *(uint8_t*)0x7fff001feda5 = 0x5f;
    *(uint8_t*)0x7fff001feda4 = 0xe8;
    *(uint8_t*)0x7fff001feda3 = 0x2;
    *(uint8_t*)0x7fff001feda2 = 0x40;
    *(uint8_t*)0x7fff001feda1 = 0x53;
    *(uint64_t*)0x7fff001feda0 = v4646;

    // 0x18142e26f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x79;
    *(uint8_t*)0x7fff001fed6e = 0xc6;
    *(uint8_t*)0x7fff001fed6d = 0x9b;
    *(uint8_t*)0x7fff001fed6c = 0x40;
    *(uint8_t*)0x7fff001fed6b = 0x9a;
    *(uint8_t*)0x7fff001fed6a = 0x86;
    *(uint8_t*)0x7fff001fed69 = 0x3c;
    *(uint64_t*)0x7fff001fed68 = v5488;

    // 0x18142e27a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
    *(uint64_t*)0x7fff001fee20 = v5501;

    // 0x18142e282: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t252;
    *(uint8_t*)0x7fff001fed3e = t253;
    *(uint8_t*)0x7fff001fed3d = t254;
    *(uint8_t*)0x7fff001fed3c = t255;
    *(uint8_t*)0x7fff001fed3b = t256;
    *(uint8_t*)0x7fff001fed3a = t257;
    *(uint8_t*)0x7fff001fed39 = t258;
    *(uint64_t*)0x7fff001fed38 = v5514;

    // 0x18142e28d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v5527;

    // 0x18142e298: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t259;
    *(uint8_t*)0x7fff001fed2e = t260;
    *(uint8_t*)0x7fff001fed2d = t261;
    *(uint8_t*)0x7fff001fed2c = t262;
    *(uint8_t*)0x7fff001fed2b = t263;
    *(uint8_t*)0x7fff001fed2a = t264;
    *(uint8_t*)0x7fff001fed29 = t265;
    *(uint64_t*)0x7fff001fed28 = v5540;

    // 0x18142e2ad: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t266;
    *(uint8_t*)0x7fff001fed36 = t267;
    *(uint8_t*)0x7fff001fed35 = t268;
    *(uint8_t*)0x7fff001fed34 = t269;
    *(uint8_t*)0x7fff001fed33 = t270;
    *(uint8_t*)0x7fff001fed32 = t271;
    *(uint8_t*)0x7fff001fed31 = t272;
    *(uint64_t*)0x7fff001fed30 = v5555;

    // 0x18142e2bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v5568;

    // 0x18142e2c9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t273;
    *(uint8_t*)0x7fff001fed0e = t274;
    *(uint8_t*)0x7fff001fed0d = t275;
    *(uint8_t*)0x7fff001fed0c = t276;
    *(uint8_t*)0x7fff001fed0b = t277;
    *(uint8_t*)0x7fff001fed0a = t278;
    *(uint8_t*)0x7fff001fed09 = t279;
    *(uint64_t*)0x7fff001fed08 = v5581;

    // 0x18142e2d7: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t280;
    *(uint8_t*)0x7fff001fed06 = t281;
    *(uint8_t*)0x7fff001fed05 = t282;
    *(uint8_t*)0x7fff001fed04 = t283;
    *(uint8_t*)0x7fff001fed03 = t284;
    *(uint8_t*)0x7fff001fed02 = t285;
    *(uint8_t*)0x7fff001fed01 = t286;
    *(uint64_t*)0x7fff001fed00 = v5594;

    // 0x18142e2e5: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5607;

    // 0x18142e2f3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t287;
    *(uint8_t*)0x7fff001fecf6 = t288;
    *(uint8_t*)0x7fff001fecf5 = t289;
    *(uint8_t*)0x7fff001fecf4 = t290;
    *(uint8_t*)0x7fff001fecf3 = t291;
    *(uint8_t*)0x7fff001fecf2 = t292;
    *(uint8_t*)0x7fff001fecf1 = t293;
    *(uint64_t*)0x7fff001fecf0 = v5620;

    // 0x18142e301: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x42;
    *(uint8_t*)0x7fff001fed86 = 0x64;
    *(uint8_t*)0x7fff001fed85 = 0x9a;
    *(uint8_t*)0x7fff001fed84 = 0x3d;
    *(uint8_t*)0x7fff001fed83 = 0x7d;
    *(uint8_t*)0x7fff001fed82 = 0xe6;
    *(uint8_t*)0x7fff001fed81 = 0x71;
    *(uint64_t*)0x7fff001fed80 = v5633;

    // 0x18142e30f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x9;
    *(uint8_t*)0x7fff001fed66 = 0x9;
    *(uint8_t*)0x7fff001fed65 = 0xe9;
    *(uint8_t*)0x7fff001fed64 = 0xc3;
    *(uint8_t*)0x7fff001fed63 = 0x89;
    *(uint8_t*)0x7fff001fed62 = 0x2e;
    *(uint8_t*)0x7fff001fed61 = 0x69;
    *(uint64_t*)0x7fff001fed60 = v5646;

    // 0x18142e328: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff02f = t294;
    *(uint8_t*)0x7fff001ff02e = t295;
    *(uint8_t*)0x7fff001ff02d = t296;
    *(uint8_t*)0x7fff001ff02c = t297;
    *(uint8_t*)0x7fff001ff02b = t298;
    *(uint8_t*)0x7fff001ff02a = t299;
    *(uint8_t*)0x7fff001ff029 = t300;
    *(uint64_t*)0x7fff001ff028 = v5663;

    // 0x18142e344: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf37e404d62bb954;

    // 0x18142e353: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5715;

    // 0x18142e363: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5732;

    // 0x18142e3b3: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x7e;
    *(uint8_t*)0x7fff001fedde = 0x11;
    *(uint8_t*)0x7fff001feddd = 0x57;
    *(uint8_t*)0x7fff001feddc = 0xe6;
    *(uint8_t*)0x7fff001feddb = 0x2b;
    *(uint8_t*)0x7fff001fedda = 0x3e;
    *(uint8_t*)0x7fff001fedd9 = 0xc;
    *(uint64_t*)0x7fff001fedd8 = v5815;

    // 0x18142e3f5: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5764;

    // 0x18142e400: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t301;
    *(uint8_t*)0x7fff001fee0e = t302;
    *(uint8_t*)0x7fff001fee0d = t303;
    *(uint8_t*)0x7fff001fee0c = t304;
    *(uint8_t*)0x7fff001fee0b = t305;
    *(uint8_t*)0x7fff001fee0a = t306;
    *(uint8_t*)0x7fff001fee09 = t307;
    *(uint64_t*)0x7fff001fee08 = v5920;

    // 0x18142e43b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6005;

    // 0x18142e442: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6018;

    // 0x18142e450: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
    *(uint64_t*)0x7fff001fee20 = v6042;

    // 0x18142e4d2: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6171;

    // 0x18142e566: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6368;

    // 0x18142e579: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6385;

    // 0x18142e58f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6402;

    // 0x18142e5b7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6425;

    // 0x18142e5bf: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t315;
    *(uint8_t*)0x7fff001fee46 = t316;
    *(uint8_t*)0x7fff001fee45 = t317;
    *(uint8_t*)0x7fff001fee44 = t318;
    *(uint8_t*)0x7fff001fee43 = t319;
    *(uint8_t*)0x7fff001fee42 = t320;
    *(uint8_t*)0x7fff001fee41 = t321;
    *(uint64_t*)0x7fff001fee40 = v6438;

    // 0x18142e5c6: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v6451;

    // 0x18142e5ca: mov qword ptr [r8 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t329;
    *(uint8_t*)0x7fff001fee7e = t330;
    *(uint8_t*)0x7fff001fee7d = t331;
    *(uint8_t*)0x7fff001fee7c = t332;
    *(uint8_t*)0x7fff001fee7b = t333;
    *(uint8_t*)0x7fff001fee7a = t334;
    *(uint8_t*)0x7fff001fee79 = t335;
    *(uint64_t*)0x7fff001fee78 = v6320;

    // 0x18142e5ce: mov qword ptr [r8 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t336;
    *(uint8_t*)0x7fff001feebe = t337;
    *(uint8_t*)0x7fff001feebd = t338;
    *(uint8_t*)0x7fff001feebc = t339;
    *(uint8_t*)0x7fff001feebb = t340;
    *(uint8_t*)0x7fff001feeba = t341;
    *(uint8_t*)0x7fff001feeb9 = t342;
    *(uint64_t*)0x7fff001feeb8 = v6328;

    // 0x18142e5d2: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t343;
    *(uint8_t*)0x7fff001feec6 = t344;
    *(uint8_t*)0x7fff001feec5 = t345;
    *(uint8_t*)0x7fff001feec4 = t346;
    *(uint8_t*)0x7fff001feec3 = t347;
    *(uint8_t*)0x7fff001feec2 = t348;
    *(uint8_t*)0x7fff001feec1 = t349;
    *(uint64_t*)0x7fff001feec0 = v6303;

    // 0x18142e5ef: mov qword ptr [r8 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t350;
    *(uint8_t*)0x7fff001feee6 = t351;
    *(uint8_t*)0x7fff001feee5 = t352;
    *(uint8_t*)0x7fff001feee4 = t353;
    *(uint8_t*)0x7fff001feee3 = t354;
    *(uint8_t*)0x7fff001feee2 = t355;
    *(uint8_t*)0x7fff001feee1 = t356;
    *(uint64_t*)0x7fff001feee0 = v6526;

    // 0x18142e6c5: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t357;
    *(uint8_t*)0x7fff001feefe = t358;
    *(uint8_t*)0x7fff001feefd = t359;
    *(uint8_t*)0x7fff001feefc = t360;
    *(uint8_t*)0x7fff001feefb = t361;
    *(uint8_t*)0x7fff001feefa = t362;
    *(uint8_t*)0x7fff001feef9 = t363;
    *(uint64_t*)0x7fff001feef8 = v6768;

    // 0x18142e6ed: mov qword ptr [r8 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6799;

    // 0x18142e709: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t364;
    *(uint8_t*)0x7fff001fef36 = t365;
    *(uint8_t*)0x7fff001fef35 = t366;
    *(uint8_t*)0x7fff001fef34 = t367;
    *(uint8_t*)0x7fff001fef33 = t368;
    *(uint8_t*)0x7fff001fef32 = t369;
    *(uint8_t*)0x7fff001fef31 = t370;
    *(uint64_t*)0x7fff001fef30 = v6834;

    // 0x18142e725: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6869;

    // 0x18142e783: mov qword ptr [r8 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
    *(uint64_t*)0x7fff001fef60 = v6979;

    // 0x18142e79f: mov qword ptr [r8 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t378;
    *(uint8_t*)0x7fff001fef7e = t379;
    *(uint8_t*)0x7fff001fef7d = t380;
    *(uint8_t*)0x7fff001fef7c = t381;
    *(uint8_t*)0x7fff001fef7b = t382;
    *(uint8_t*)0x7fff001fef7a = t383;
    *(uint8_t*)0x7fff001fef79 = t384;
    *(uint64_t*)0x7fff001fef78 = v7014;

    // 0x18142e7f9: mov qword ptr [r8 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7108;

    // 0x18142e815: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v7143;

    // 0x18142e851: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7220;

    // 0x18142e890: mov qword ptr [r8 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7282;

    // 0x18142e8f2: mov qword ptr [r8 + 0x1a8], r9
    *(uint64_t*)0x7fff001fefe8 = v7377;

    // 0x18142e8fd: mov qword ptr [r8 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7396;

    // 0x1803e7110: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7115;

    // 0x1803e711d: call 0x180032a70
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7122;

    // 0x180032a70: push r15
    *(uint8_t*)0x7fff001feff7 = t392;
    *(uint8_t*)0x7fff001feff6 = t393;
    *(uint8_t*)0x7fff001feff5 = t394;
    *(uint8_t*)0x7fff001feff4 = t395;
    *(uint8_t*)0x7fff001feff3 = t396;
    *(uint8_t*)0x7fff001feff2 = t397;
    *(uint8_t*)0x7fff001feff1 = t398;
    *(uint64_t*)0x7fff001feff0 = v7573;

    // 0x180032a72: push r14
    *(uint8_t*)0x7fff001fefef = t399;
    *(uint8_t*)0x7fff001fefee = t400;
    *(uint8_t*)0x7fff001fefed = t401;
    *(uint8_t*)0x7fff001fefec = t402;
    *(uint8_t*)0x7fff001fefeb = t403;
    *(uint8_t*)0x7fff001fefea = t404;
    *(uint8_t*)0x7fff001fefe9 = t405;
    *(uint64_t*)0x7fff001fefe8 = v7577;

    // 0x180032a74: push rsi
    *(uint8_t*)0x7fff001fefe7 = t406;
    *(uint8_t*)0x7fff001fefe6 = t407;
    *(uint8_t*)0x7fff001fefe5 = t408;
    *(uint8_t*)0x7fff001fefe4 = t409;
    *(uint8_t*)0x7fff001fefe3 = t410;
    *(uint8_t*)0x7fff001fefe2 = t411;
    *(uint8_t*)0x7fff001fefe1 = t412;
    *(uint64_t*)0x7fff001fefe0 = v7593;

    // 0x180032a75: push rdi
    *(uint8_t*)0x7fff001fefdf = t413;
    *(uint8_t*)0x7fff001fefde = t414;
    *(uint8_t*)0x7fff001fefdd = t415;
    *(uint8_t*)0x7fff001fefdc = t416;
    *(uint8_t*)0x7fff001fefdb = t417;
    *(uint8_t*)0x7fff001fefda = t418;
    *(uint8_t*)0x7fff001fefd9 = t419;
    *(uint64_t*)0x7fff001fefd8 = v7551;

    // 0x180032a76: push rbp
    *(uint8_t*)0x7fff001fefd7 = t420;
    *(uint8_t*)0x7fff001fefd6 = t421;
    *(uint8_t*)0x7fff001fefd5 = t422;
    *(uint8_t*)0x7fff001fefd4 = t423;
    *(uint8_t*)0x7fff001fefd3 = t424;
    *(uint8_t*)0x7fff001fefd2 = t425;
    *(uint8_t*)0x7fff001fefd1 = t426;
    *(uint64_t*)0x7fff001fefd0 = v7607;

    // 0x180032a77: push rbx
    *(uint8_t*)0x7fff001fefcf = t427;
    *(uint8_t*)0x7fff001fefce = t428;
    *(uint8_t*)0x7fff001fefcd = t429;
    *(uint8_t*)0x7fff001fefcc = t430;
    *(uint8_t*)0x7fff001fefcb = t431;
    *(uint8_t*)0x7fff001fefca = t432;
    *(uint8_t*)0x7fff001fefc9 = t433;
    *(uint64_t*)0x7fff001fefc8 = v7585;

    // 0x180032acd: imul ecx, r14d, 0x3c
    *(bytes<0>*)<sym> = t434;

    // 0x180032ad4: mov r9d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x180032ad7: shl r9d, cl
    *(bytes<0>*)<sym> = t436;

    // 0x180032adc: test rax, rdx
    *(bytes<0>*)<sym> = t437;

    // 0x180032adf: cmove ebp, r9d
    *(bytes<0>*)<sym> = t438;

    // 0x180032af2: mov word ptr [rdx], bp
    *(uint8_t*)0x7fff001fefc7 = t439;
    *(uint8_t*)0x7fff001fefc6 = t440;
    *(uint16_t*)0x7fff001fefc6 = t441;

    // 0x180032b40: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
    *(uint64_t*)0x7fff001fefb0 = v7862;

    // 0x180032b4b: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x3;
    *(uint8_t*)0x7fff001fef89 = 0x2b;
    *(uint64_t*)0x7fff001fef88 = 0x180032b4d;

    // 0xfabed94181808a7c: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t449;
    *(uint8_t*)0xfabed94181808a7c = t449;

    // 0xfabed94181808a7e: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t450;
    *(uint8_t*)0xfabed94181808a7c = t450;

    // 0xfabed94181808a80: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t451;
    *(uint8_t*)0xfabed94181808a7c = t451;

    // 0xfabed94181808a82: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t452;
    *(uint8_t*)0xfabed94181808a7c = t452;

    // 0xfabed94181808a84: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t453;
    *(uint8_t*)0xfabed94181808a7c = t453;

    // 0xfabed94181808a86: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t454;
    *(uint8_t*)0xfabed94181808a7c = t454;

    // 0xfabed94181808a88: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t455;
    *(uint8_t*)0xfabed94181808a7c = t455;

    // 0xfabed94181808a8a: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t456;
    *(uint8_t*)0xfabed94181808a7c = t456;

    // 0xfabed94181808a8c: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t457;
    *(uint8_t*)0xfabed94181808a7c = t457;

    // 0xfabed94181808a8e: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t458;
    *(uint8_t*)0xfabed94181808a7c = t458;

    // 0xfabed94181808a90: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t459;
    *(uint8_t*)0xfabed94181808a7c = t459;

    // 0xfabed94181808a92: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t460;
    *(uint8_t*)0xfabed94181808a7c = t460;

    // 0xfabed94181808a94: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t461;
    *(uint8_t*)0xfabed94181808a7c = t461;

    // 0xfabed94181808a96: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t462;
    *(uint8_t*)0xfabed94181808a7c = t462;

    // 0xfabed94181808a98: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t463;
    *(uint8_t*)0xfabed94181808a7c = t463;

    // 0xfabed94181808a9a: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t464;
    *(uint8_t*)0xfabed94181808a7c = t464;

    // 0xfabed94181808a9c: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t465;
    *(uint8_t*)0xfabed94181808a7c = t465;

    // 0xfabed94181808a9e: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t466;
    *(uint8_t*)0xfabed94181808a7c = t466;

    // 0xfabed94181808aa0: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t467;
    *(uint8_t*)0xfabed94181808a7c = t467;

    // 0xfabed94181808aa2: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t468;
    *(uint8_t*)0xfabed94181808a7c = t468;

    // 0xfabed94181808aa4: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t469;
    *(uint8_t*)0xfabed94181808a7c = t469;

    // 0xfabed94181808aa6: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t470;
    *(uint8_t*)0xfabed94181808a7c = t470;

    // 0xfabed94181808aa8: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t471;
    *(uint8_t*)0xfabed94181808a7c = t471;

    // 0xfabed94181808aaa: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t472;
    *(uint8_t*)0xfabed94181808a7c = t472;

    // 0xfabed94181808aac: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t473;
    *(uint8_t*)0xfabed94181808a7c = t473;

    // 0xfabed94181808aae: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t474;
    *(uint8_t*)0xfabed94181808a7c = t474;

    // 0xfabed94181808ab0: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t475;
    *(uint8_t*)0xfabed94181808a7c = t475;

    // 0xfabed94181808ab2: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t476;
    *(uint8_t*)0xfabed94181808a7c = t476;

    // 0xfabed94181808ab4: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t477;
    *(uint8_t*)0xfabed94181808a7c = t477;

    // 0xfabed94181808ab6: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t478;
    *(uint8_t*)0xfabed94181808a7c = t478;

    // 0xfabed94181808ab8: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t479;
    *(uint8_t*)0xfabed94181808a7c = t479;

    // 0xfabed94181808aba: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t480;
    *(uint8_t*)0xfabed94181808a7c = t480;

    // 0xfabed94181808abc: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t481;
    *(uint8_t*)0xfabed94181808a7c = t481;

    // 0xfabed94181808abe: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t482;
    *(uint8_t*)0xfabed94181808a7c = t482;

    // 0xfabed94181808ac0: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t483;
    *(uint8_t*)0xfabed94181808a7c = t483;

    // 0xfabed94181808ac2: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t484;
    *(uint8_t*)0xfabed94181808a7c = t484;

    // 0xfabed94181808ac4: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t485;
    *(uint8_t*)0xfabed94181808a7c = t485;

    // 0xfabed94181808ac6: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t486;
    *(uint8_t*)0xfabed94181808a7c = t486;

    // 0xfabed94181808ac8: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t487;
    *(uint8_t*)0xfabed94181808a7c = t487;

    // 0xfabed94181808aca: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t488;
    *(uint8_t*)0xfabed94181808a7c = t488;

    // 0xfabed94181808acc: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t489;
    *(uint8_t*)0xfabed94181808a7c = t489;

    // 0xfabed94181808ace: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t490;
    *(uint8_t*)0xfabed94181808a7c = t490;

    // 0xfabed94181808ad0: add byte ptr [rax], al
    *(uint8_t*)0xfabed94181808a7c = t491;
    *(uint8_t*)0xfabed94181808a7c = t491;
```
