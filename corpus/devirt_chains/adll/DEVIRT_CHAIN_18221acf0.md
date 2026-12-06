# Devirtualized pseudocode — chain adll_18221acf0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221acf0` |
| seed | `0x26bf0ee50e376f69` |
| insns_emulated | `965` |
| expected_insns | `874` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 857 |
| raw mem_writes | 1121 |
| stmts after lifting | 1978 |
| constant-only writes before fold | 1116 |
| constant-only writes after fold  | 1116 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 523 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x536bc88062702230
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2844)
    t2 = (v2892 ^ v2890)
    t3 = (v2894 * v2890)
    t4 = (v2905 >> 0x3c)
    t5 = (v2914 >> 0x20)
    t6 = (v2916 >> (zext<64>(extract<7:0>(v2907)) & 0x3f))
    t7 = (v2932 ^ v2930)
    t8 = (v2934 * v2930)
    t9 = (v2945 >> 0x3c)
   t10 = (v2954 >> 0x20)
   t11 = (v2956 >> (zext<64>(extract<7:0>(v2947)) & 0x3f))
   t12 = (v2923 ^ v2901)
   t13 = (v2970 * v2890)
   t14 = (v2963 ^ v2941)
   t15 = (v2981 * v2930)
   t16 = (v2977 ^ v2988)
   t17 = (v2999 + v2992)
   t18 = (v3011 ^ v3009)
   t19 = (v3013 * v3009)
   t20 = (v3024 >> 0x3c)
   t21 = (v3033 >> 0x20)
   t22 = (v3035 >> (zext<64>(extract<7:0>(v3026)) & 0x3f))
   t23 = (v3042 ^ v3020)
   t24 = (v3049 * v3009)
   t25 = (v3056 ^ v2988)
   t26 = (v3067 ^ v3060)
   t27 = (v3078 ^ v3076)
   t28 = (v3093 * v3076)
   t29 = (v3104 >> 0x3c)
   t30 = (v3113 >> 0x20)
   t31 = (v3115 >> (zext<64>(extract<7:0>(v3106)) & 0x3f))
   t32 = (v3122 ^ v3100)
   t33 = (v3129 * v3076)
   t34 = (v3136 ^ v2988)
   t35 = (v3147 ^ v3140)
   t36 = (v3149 | v3069)
   t37 = concat(0x0, ((v3168 == 1) ? 0x1 : 0x0))
   t38 = (v3174 ^ v3172)
   t39 = (v3176 * v3172)
   t40 = (v3187 >> 0x3c)
   t41 = (v3196 >> 0x20)
   t42 = (v3198 >> (zext<64>(extract<7:0>(v3189)) & 0x3f))
   t43 = (v3205 ^ v3183)
   t44 = (v3212 * v3172)
   t45 = (v3219 ^ v2988)
   t46 = concat(0x0, ((v3238 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3246)
   t48 = (v3001 * v3254)
   t49 = (v3476 - v3452)
   t50 = (v3499 + v3452)
   t51 = (v3690 - v3697)
   t52 = (v3713 + v3705)
   t53 = (v3929 - v3727)
   t54 = (v4137 - v3727)
   t55 = (v4155 - v3956)
   t56 = (v4182 + v4174)
   t57 = (v4380 + v3727)
   t58 = (v4337 + v4388)
   t59 = (v4779 - v4466)
   t60 = (v4926 + v4933)
   t61 = (v4935 - v4917)
   t62 = (v4962 + v4954)
   t63 = (v5232 + v4933)
   t64 = (v5258 - v5226)
   t65 = (v5274 + v5266)
   t66 = (v4244 - v4466)
   t67 = (v5391 + v5381)
   t68 = (v5406 + v5398)
   t69 = (v5426 + v5381)
   t70 = (v4466 + v5416)
   t71 = (v5433 - v5416)
   t72 = (v5470 + v5462)
   t73 = (v5520 - v4388)
   t74 = (v5882 - v3727)
   t75 = (v5889 - v3956)
   t76 = (v5921 + v5913)
   t77 = (v5939 + v5931)
   t78 = (v5992 - v4285)
   t79 = (v5994 - v5974)
   t80 = (v6010 + v6002)
   t81 = concat(extract<63:8>(v5931), 0x0)
   t82 = zext<?>(v6022)
   t83 = concat(extract<63:8>(v6023), 0xf8)
   t84 = (v6045 * v6047)
   t85 = (v6053 + v6049)
   t86 = (v6049 - v6065)
   t87 = (v6088 + v6080)
   t88 = (v6123 + v6115)
   t89 = (v6115 - v6135)
   t90 = (v6158 + v6150)
   t91 = (v6193 + v6185)
   t92 = (v6228 + v6220)
   t93 = (v6336 + v6306)
   t94 = (v6368 - v6366)
   t95 = (v6378 * v6370)
   t96 = (v6384 - v6366)
   t97 = (v6386 - v6380)
   t98 = (v6402 + v6380)
   t99 = (v6366 + v6406)
  t100 = (v6370 - v6406)
  t101 = -(v6406)
  t102 = (v6414 + v6440)
  t103 = (v6422 - v6440)
  t104 = (v6430 - v6440)
  t105 = (v6520 - v6296)
  t106 = (v6522 - v6513)
  t107 = (v6538 + v6530)
  t108 = (v6548 + v6562)
  t109 = (v6589 - v6591)
  t110 = (v6047 * v6593)
  t111 = (v6562 - v6591)
  t112 = (v6591 + v6603)
  t113 = (v6607 - v6603)
  t114 = -(v6615)
  t115 = (v6615 + v6631)
  t116 = (v6635 - v6631)
  t117 = (v6631 + v6603)
  t118 = (v6593 - v6659)
  t119 = (v6643 + v6677)
  t120 = (v6667 - v6677)
  t121 = (v6651 - v6677)
  t122 = (v6760 * v6601)
  t123 = (v6306 - v6766)
  t124 = (v6762 + v6782)
  t125 = (v6752 - v6786)
  t126 = (v6802 - v6766)
  t127 = (v6812 - v6766)
  t128 = (v6766 + v6782)
  t129 = (v6804 - v6782)
  t130 = (v6814 - v6782)
  t131 = (v6822 + v6840)
  t132 = (v6794 - v6840)
  t133 = (v6832 - v6840)
  t134 = (v6890 + v6882)
  t135 = (v6923 * v6601)
  t136 = (v6933 - v6931)
  t137 = (v6925 * v6935)
  t138 = (v6931 + v6943)
  t139 = (v6955 - v6947)
  t140 = (v6969 - v6947)
  t141 = (v6971 - v6965)
  t142 = (v6947 + v6965)
  t143 = (v6965 + v6943)
  t144 = (v6935 - v7001)
  t145 = (v6993 + v6989)
  t146 = (v7009 - v6989)
  t147 = (v6979 - v6989)
  t148 = (v7135 - v7086)
  t149 = (v7155 + v7153)
  t150 = (v6927 + v4839)
  t151 = (v7196 + v6065)
  t152 = (v7212 + v6135)
  t153 = (v7252 + v7244)
  t154 = (v7254 + v5953)
  t155 = (v7416 * v7414)
  t156 = (v7422 >> 0x20)
  t157 = (v7431 >> 0x3c)
  t158 = (v7424 >> (zext<64>(extract<7:0>(v7433)) & 0x3f))
  t159 = (v7440 ^ v7418)
  t160 = (v7447 * v7414)
  t161 = (v7454 ^ v7306)
  t162 = (v7465 * v7458)
  t163 = (v7471 ^ v7467)
  t164 = (v7458 * v7488)
  t165 = (v7494 ^ v7490)
  t166 = (v7513 * v7412)
  t167 = extract<127:64>((zext<?>(v7513) * zext<?>(v7412)))
  t168 = extract<63:0>(bvudiv(concat(v7516, v7515), zext<?>(v7316)))
  t169 = extract<63:0>(bvurem(concat(v7516, v7515), zext<?>(v7316)))
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2055)
  t178 = extract<55:48>(v2055)
  t179 = extract<47:40>(v2055)
  t180 = extract<39:32>(v2055)
  t181 = extract<31:24>(v2055)
  t182 = extract<23:16>(v2055)
  t183 = extract<15:8>(v2055)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2059)
  t213 = extract<55:48>(v2059)
  t214 = extract<47:40>(v2059)
  t215 = extract<39:32>(v2059)
  t216 = extract<31:24>(v2059)
  t217 = extract<23:16>(v2059)
  t218 = extract<15:8>(v2059)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2794)
  t248 = extract<55:48>(v2794)
  t249 = extract<47:40>(v2794)
  t250 = extract<39:32>(v2794)
  t251 = extract<31:24>(v2794)
  t252 = extract<23:16>(v2794)
  t253 = extract<15:8>(v2794)
  t254 = extract<63:56>(v2854)
  t255 = extract<55:48>(v2854)
  t256 = extract<47:40>(v2854)
  t257 = extract<39:32>(v2854)
  t258 = extract<31:24>(v2854)
  t259 = extract<23:16>(v2854)
  t260 = extract<15:8>(v2854)
  t261 = extract<63:56>(v2807)
  t262 = extract<55:48>(v2807)
  t263 = extract<47:40>(v2807)
  t264 = extract<39:32>(v2807)
  t265 = extract<31:24>(v2807)
  t266 = extract<23:16>(v2807)
  t267 = extract<15:8>(v2807)
  t268 = (v3223 - v3230)
  t269 = (extract<31:0>(v3244) & extract<31:0>(v3170))
  t270 = extract<63:56>(v3247)
  t271 = extract<55:48>(v3247)
  t272 = extract<47:40>(v3247)
  t273 = extract<39:32>(v3247)
  t274 = extract<31:24>(v3246)
  t275 = extract<23:16>(v3246)
  t276 = extract<15:8>(v3246)
  t277 = extract<63:56>(v3727)
  t278 = extract<55:48>(v3727)
  t279 = extract<47:40>(v3727)
  t280 = extract<39:32>(v3727)
  t281 = extract<31:24>(v3727)
  t282 = extract<23:16>(v3727)
  t283 = extract<15:8>(v3727)
  t284 = extract<63:56>(v3956)
  t285 = extract<55:48>(v3956)
  t286 = extract<47:40>(v3956)
  t287 = extract<39:32>(v3956)
  t288 = extract<31:24>(v3956)
  t289 = extract<23:16>(v3956)
  t290 = extract<15:8>(v3956)
  t291 = extract<63:56>(v4192)
  t292 = extract<55:48>(v4192)
  t293 = extract<47:40>(v4192)
  t294 = extract<39:32>(v4192)
  t295 = extract<31:24>(v4192)
  t296 = extract<23:16>(v4192)
  t297 = extract<15:8>(v4192)
  t298 = extract<63:56>(v4218)
  t299 = extract<55:48>(v4218)
  t300 = extract<47:40>(v4218)
  t301 = extract<39:32>(v4218)
  t302 = extract<31:24>(v4218)
  t303 = extract<23:16>(v4218)
  t304 = extract<15:8>(v4218)
  t305 = extract<63:56>(v4231)
  t306 = extract<55:48>(v4231)
  t307 = extract<47:40>(v4231)
  t308 = extract<39:32>(v4231)
  t309 = extract<31:24>(v4231)
  t310 = extract<23:16>(v4231)
  t311 = extract<15:8>(v4231)
  t312 = extract<63:56>(v4246)
  t313 = extract<55:48>(v4246)
  t314 = extract<47:40>(v4246)
  t315 = extract<39:32>(v4246)
  t316 = extract<31:24>(v4246)
  t317 = extract<23:16>(v4246)
  t318 = extract<15:8>(v4246)
  t319 = extract<63:56>(v4259)
  t320 = extract<55:48>(v4259)
  t321 = extract<47:40>(v4259)
  t322 = extract<39:32>(v4259)
  t323 = extract<31:24>(v4259)
  t324 = extract<23:16>(v4259)
  t325 = extract<15:8>(v4259)
  t326 = extract<63:56>(v4272)
  t327 = extract<55:48>(v4272)
  t328 = extract<47:40>(v4272)
  t329 = extract<39:32>(v4272)
  t330 = extract<31:24>(v4272)
  t331 = extract<23:16>(v4272)
  t332 = extract<15:8>(v4272)
  t333 = extract<63:56>(v4298)
  t334 = extract<55:48>(v4298)
  t335 = extract<47:40>(v4298)
  t336 = extract<39:32>(v4298)
  t337 = extract<31:24>(v4298)
  t338 = extract<23:16>(v4298)
  t339 = extract<15:8>(v4298)
  t340 = extract<63:56>(v4311)
  t341 = extract<55:48>(v4311)
  t342 = extract<47:40>(v4311)
  t343 = extract<39:32>(v4311)
  t344 = extract<31:24>(v4311)
  t345 = extract<23:16>(v4311)
  t346 = extract<15:8>(v4311)
  t347 = extract<63:56>(v4388)
  t348 = extract<55:48>(v4388)
  t349 = extract<47:40>(v4388)
  t350 = extract<39:32>(v4388)
  t351 = extract<31:24>(v4388)
  t352 = extract<23:16>(v4388)
  t353 = extract<15:8>(v4388)
  t354 = extract<63:56>(v4407)
  t355 = extract<55:48>(v4407)
  t356 = extract<47:40>(v4407)
  t357 = extract<39:32>(v4407)
  t358 = extract<31:24>(v4407)
  t359 = extract<23:16>(v4407)
  t360 = extract<15:8>(v4407)
  t361 = extract<63:56>(v4935)
  t362 = extract<55:48>(v4935)
  t363 = extract<47:40>(v4935)
  t364 = extract<39:32>(v4935)
  t365 = extract<31:24>(v4935)
  t366 = extract<23:16>(v4935)
  t367 = extract<15:8>(v4935)
  t368 = extract<63:56>(v5239)
  t369 = extract<55:48>(v5239)
  t370 = extract<47:40>(v5239)
  t371 = extract<39:32>(v5239)
  t372 = extract<31:24>(v5239)
  t373 = extract<23:16>(v5239)
  t374 = extract<15:8>(v5239)
  t375 = extract<63:56>(v5953)
  t376 = extract<55:48>(v5953)
  t377 = extract<47:40>(v5953)
  t378 = extract<39:32>(v5953)
  t379 = extract<31:24>(v5953)
  t380 = extract<23:16>(v5953)
  t381 = extract<15:8>(v5953)
  t382 = extract<31:0>(v6020)
  t383 = extract<63:56>(v6065)
  t384 = extract<55:48>(v6065)
  t385 = extract<47:40>(v6065)
  t386 = extract<39:32>(v6065)
  t387 = extract<31:24>(v6065)
  t388 = extract<23:16>(v6065)
  t389 = extract<15:8>(v6065)
  t390 = extract<63:56>(v6135)
  t391 = extract<55:48>(v6135)
  t392 = extract<47:40>(v6135)
  t393 = extract<39:32>(v6135)
  t394 = extract<31:24>(v6135)
  t395 = extract<23:16>(v6135)
  t396 = extract<15:8>(v6135)
  t397 = extract<63:56>(v6316)
  t398 = extract<55:48>(v6316)
  t399 = extract<47:40>(v6316)
  t400 = extract<39:32>(v6316)
  t401 = extract<31:24>(v6316)
  t402 = extract<23:16>(v6316)
  t403 = extract<15:8>(v6316)
  t404 = extract<63:56>(v6340)
  t405 = extract<55:48>(v6340)
  t406 = extract<47:40>(v6340)
  t407 = extract<39:32>(v6340)
  t408 = extract<31:24>(v6340)
  t409 = extract<23:16>(v6340)
  t410 = extract<15:8>(v6340)
  t411 = extract<63:56>(v6492)
  t412 = extract<55:48>(v6492)
  t413 = extract<47:40>(v6492)
  t414 = extract<39:32>(v6492)
  t415 = extract<31:24>(v6492)
  t416 = extract<23:16>(v6492)
  t417 = extract<15:8>(v6492)
  t418 = extract<63:56>(v6570)
  t419 = extract<55:48>(v6570)
  t420 = extract<47:40>(v6570)
  t421 = extract<39:32>(v6570)
  t422 = extract<31:24>(v6570)
  t423 = extract<23:16>(v6570)
  t424 = extract<15:8>(v6570)
  t425 = extract<63:56>(v6729)
  t426 = extract<55:48>(v6729)
  t427 = extract<47:40>(v6729)
  t428 = extract<39:32>(v6729)
  t429 = extract<31:24>(v6729)
  t430 = extract<23:16>(v6729)
  t431 = extract<15:8>(v6729)
  t432 = extract<63:56>(v6904)
  t433 = extract<55:48>(v6904)
  t434 = extract<47:40>(v6904)
  t435 = extract<39:32>(v6904)
  t436 = extract<31:24>(v6904)
  t437 = extract<23:16>(v6904)
  t438 = extract<15:8>(v6904)
  t439 = extract<63:56>(v7065)
  t440 = extract<55:48>(v7065)
  t441 = extract<47:40>(v7065)
  t442 = extract<39:32>(v7065)
  t443 = extract<31:24>(v7065)
  t444 = extract<23:16>(v7065)
  t445 = extract<15:8>(v7065)
  t446 = extract<63:56>(v7342)
  t447 = extract<55:48>(v7342)
  t448 = extract<47:40>(v7342)
  t449 = extract<39:32>(v7342)
  t450 = extract<31:24>(v7342)
  t451 = extract<23:16>(v7342)
  t452 = extract<15:8>(v7342)
  t453 = extract<63:56>(v7332)
  t454 = extract<55:48>(v7332)
  t455 = extract<47:40>(v7332)
  t456 = extract<39:32>(v7332)
  t457 = extract<31:24>(v7332)
  t458 = extract<23:16>(v7332)
  t459 = extract<15:8>(v7332)
  t460 = extract<63:56>(v7298)
  t461 = extract<55:48>(v7298)
  t462 = extract<47:40>(v7298)
  t463 = extract<39:32>(v7298)
  t464 = extract<31:24>(v7298)
  t465 = extract<23:16>(v7298)
  t466 = extract<15:8>(v7298)
  t467 = (v7354 & v7473)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18226eaf5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182289910: mov rbp, rsp
    rbp = v2770;

    // 0x18228991a: mov r14, r12
    r14 = v2673;

    // 0x18228991d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x182289929: mov rbx, qword ptr [r12 + 0x130]
    rbx = v2057;

    // 0x182289931: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x182289964: sub rcx, rax
    rcx = t1;

    // 0x182289967: imul rcx, rsi
    rcx = v2846;

    // 0x182289981: mov r13, rax
    r13 = v2886;

    // 0x18228998e: mov r9, rbx
    r9 = v2807;

    // 0x182289991: xor r9, rdx
    r9 = t2;

    // 0x182289994: imul r9, rdx
    r9 = t3;

    // 0x182289998: mov rcx, r9
    rcx = v2901;

    // 0x18228999b: shr rcx, 0x3c
    rcx = t4;

    // 0x18228999f: mov r8, r9
    r8 = v2901;

    // 0x1822899a2: shr r8, 0x20
    r8 = t5;

    // 0x1822899a6: shr r8, cl
    r8 = t6;

    // 0x1822899b3: mov r11, rbx
    r11 = v2807;

    // 0x1822899b6: xor r11, r10
    r11 = t7;

    // 0x1822899b9: imul r11, r10
    r11 = t8;

    // 0x1822899bd: mov rcx, r11
    rcx = v2941;

    // 0x1822899c0: shr rcx, 0x3c
    rcx = t9;

    // 0x1822899c4: mov rdi, r11
    rdi = v2941;

    // 0x1822899c7: shr rdi, 0x20
    rdi = t10;

    // 0x1822899cb: shr rdi, cl
    rdi = t11;

    // 0x1822899ce: xor r8, r9
    r8 = t12;

    // 0x1822899d1: imul r8, rdx
    r8 = t13;

    // 0x1822899d5: xor rdi, r11
    rdi = t14;

    // 0x1822899d8: imul rdi, r10
    rdi = t15;

    // 0x1822899dc: xor r8, rdi
    r8 = t16;

    // 0x1822899e9: add rdx, r8
    rdx = t17;

    // 0x1822899f6: mov r9, rbx
    r9 = v2807;

    // 0x1822899f9: xor r9, r8
    r9 = t18;

    // 0x1822899fc: imul r9, r8
    r9 = t19;

    // 0x182289a00: mov rcx, r9
    rcx = v3020;

    // 0x182289a03: shr rcx, 0x3c
    rcx = t20;

    // 0x182289a07: mov r10, r9
    r10 = v3020;

    // 0x182289a0a: shr r10, 0x20
    r10 = t21;

    // 0x182289a0e: shr r10, cl
    r10 = t22;

    // 0x182289a11: xor r10, r9
    r10 = t23;

    // 0x182289a14: imul r10, r8
    r10 = t24;

    // 0x182289a18: xor r10, rdi
    r10 = t25;

    // 0x182289a25: xor r8, r10
    r8 = t26;

    // 0x182289a32: mov r10, rbx
    r10 = v2807;

    // 0x182289a35: mov r15, rbx
    r15 = v2807;

    // 0x182289a3f: xor r10, r9
    r10 = t27;

    // 0x182289a42: imul r10, r9
    r10 = t28;

    // 0x182289a46: mov rcx, r10
    rcx = v3100;

    // 0x182289a49: shr rcx, 0x3c
    rcx = t29;

    // 0x182289a4d: mov r11, r10
    r11 = v3100;

    // 0x182289a50: shr r11, 0x20
    r11 = t30;

    // 0x182289a54: shr r11, cl
    r11 = t31;

    // 0x182289a57: xor r11, r10
    r11 = t32;

    // 0x182289a5a: imul r11, r9
    r11 = t33;

    // 0x182289a5e: xor r11, rdi
    r11 = t34;

    // 0x182289a6b: xor rcx, r11
    rcx = t35;

    // 0x182289a70: or rcx, r8
    rcx = t36;

    // 0x182289a73: sete bl
    rbx = t37;

    // 0x182289a80: mov r9, r15
    r9 = v3080;

    // 0x182289a83: xor r9, r8
    r9 = t38;

    // 0x182289a86: imul r9, r8
    r9 = t39;

    // 0x182289a8a: mov rcx, r9
    rcx = v3183;

    // 0x182289a8d: shr rcx, 0x3c
    rcx = t40;

    // 0x182289a91: mov r10, r9
    r10 = v3183;

    // 0x182289a94: shr r10, 0x20
    r10 = t41;

    // 0x182289a98: shr r10, cl
    r10 = t42;

    // 0x182289a9b: xor r10, r9
    r10 = t43;

    // 0x182289a9e: imul r10, r8
    r10 = t44;

    // 0x182289aa2: xor r10, rdi
    r10 = t45;

    // 0x182289ab2: mov rax, qword ptr [r14 + 0x188]
    rax = v2598;

    // 0x182289abe: sete cl
    rcx = t46;

    // 0x182289ac1: and ecx, ebx
    rcx = t47;

    // 0x182289ac3: mov rbx, rcx
    rbx = v3247;

    // 0x182289ad7: mov r9, rax
    r9 = v3240;

    // 0x182289ada: xor r9, r8
    r9 = v3267;

    // 0x182289ae1: mov rcx, r9
    rcx = v3278;

    // 0x182289ae8: mov rdi, r9
    rdi = v3278;

    // 0x182289aff: mov r11, rax
    r11 = v3240;

    // 0x182289b02: xor r11, r10
    r11 = v3314;

    // 0x182289b09: mov rcx, r11
    rcx = v3325;

    // 0x182289b10: mov r9, r11
    r9 = v3325;

    // 0x182289b32: mov r10, rax
    r10 = v3240;

    // 0x182289b35: xor r10, r8
    r10 = v3376;

    // 0x182289b3c: mov rcx, r10
    rcx = v3387;

    // 0x182289b43: mov r11, r10
    r11 = v3387;

    // 0x182289b4a: shr r11, cl
    r11 = v3402;

    // 0x182289b71: imul rdx, rbx
    rdx = t48;

    // 0x182289b89: sub r9, rdx
    r9 = t49;

    // 0x182289b97: imul r9, r8
    r9 = v3478;

    // 0x182289baf: mov r10, rax
    r10 = v3240;

    // 0x182289bb2: xor r10, r8
    r10 = v3523;

    // 0x182289bb9: mov rcx, r10
    rcx = v3534;

    // 0x182289bc0: mov r11, r10
    r11 = v3534;

    // 0x182289bc7: shr r11, cl
    r11 = v3549;

    // 0x182289bed: mov r15, rcx
    r15 = v3615;

    // 0x182289bfa: mov r10, rax
    r10 = v3240;

    // 0x182289bfd: xor r10, r8
    r10 = v3619;

    // 0x182289c04: mov rcx, r10
    rcx = v3630;

    // 0x182289c0b: mov r11, r10
    r11 = v3630;

    // 0x182289c2c: add r9, rdx
    r9 = t50;

    // 0x182289c2f: sub r11, r9
    r11 = t51;

    // 0x182289c3c: add r13, r11
    r13 = t52;

    // 0x182289c43: add r13, r9
    r13 = v3697;

    // 0x182289c50: mov rdx, rax
    rdx = v3240;

    // 0x182289c53: xor rdx, r9
    rdx = v3735;

    // 0x182289c5a: mov rcx, rdx
    rcx = v3746;

    // 0x182289c61: mov rdi, rdx
    rdi = v3746;

    // 0x182289c78: mov r11, rax
    r11 = v3240;

    // 0x182289c7b: xor r11, r10
    r11 = v3782;

    // 0x182289c82: mov rcx, r11
    rcx = v3793;

    // 0x182289c89: mov rdx, r11
    rdx = v3793;

    // 0x182289c90: shr rdx, cl
    rdx = v3808;

    // 0x182289cab: mov r10, rax
    r10 = v3240;

    // 0x182289cae: xor r10, r9
    r10 = v3844;

    // 0x182289cb5: mov rcx, r10
    rcx = v3855;

    // 0x182289cbc: mov r11, r10
    r11 = v3855;

    // 0x182289cfa: sub r9, r13
    r9 = t53;

    // 0x182289d08: imul r9, r8
    r9 = v3931;

    // 0x182289d0c: mov r15, r9
    r15 = v3952;

    // 0x182289d23: mov r9, rax
    r9 = v3240;

    // 0x182289d26: xor r9, rdi
    r9 = v3967;

    // 0x182289d2d: mov rcx, r9
    rcx = v3989;

    // 0x182289d34: mov r10, r9
    r10 = v3989;

    // 0x182289d5e: mov r8, rdi
    r8 = v4060;

    // 0x182289d6b: mov r9, rax
    r9 = v3240;

    // 0x182289d6e: xor r9, rdi
    r9 = v4064;

    // 0x182289d75: mov rcx, r9
    rcx = v4075;

    // 0x182289d7c: mov r10, r9
    r10 = v4075;

    // 0x182289d8c: mov r11, r8
    r11 = v4106;

    // 0x182289da4: sub r10, r13
    r10 = t54;

    // 0x182289dab: sub r10, r15
    r10 = t55;

    // 0x182289db8: add rax, r10
    rax = t56;

    // 0x182289dbb: mov rcx, qword ptr [r14 + 8]
    rcx = v2056;

    // 0x182289dce: mov rcx, qword ptr [r14 + 0x28]
    rcx = v2055;

    // 0x182289dd9: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2049;

    // 0x182289de4: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2053;

    // 0x182289de8: mov rdx, qword ptr [r14 + 0x68]
    rdx = v2050;

    // 0x182289df3: mov rdx, qword ptr [r14 + 0xd8]
    rdx = v2059;

    // 0x182289dfe: mov rdx, qword ptr [r14 + 0x118]
    rdx = v2058;

    // 0x182289e0c: mov rdx, qword ptr [r14 + 0x148]
    rdx = v2484;

    // 0x182289e17: mov rdx, qword ptr [r14 + 0x160]
    rdx = v2048;

    // 0x182289e25: mov rdx, qword ptr [r14 + 0x168]
    rdx = v2051;

    // 0x182289e33: mov rbx, qword ptr [r14 + 0x190]
    rbx = v2652;

    // 0x182289e41: mov r14, qword ptr [r14]
    r14 = v2710;

    // 0x182289e4b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2854;

    // 0x182289e5d: mov r9, r8
    r9 = v4343;

    // 0x182289e72: add rax, r15
    rax = v3956;

    // 0x182289e75: add rax, r13
    rax = t57;

    // 0x182289e7c: add r14, rax
    r14 = t58;

    // 0x182289e83: mov rdx, r8
    rdx = v4343;

    // 0x182289e97: mov r13, r10
    r13 = v4339;

    // 0x182289e9a: add rdi, rdx
    rdi = v4458;

    // 0x182289e9d: imul rdi, rsi
    rdi = v4468;

    // 0x182289ec6: mov r14, r8
    r14 = v4343;

    // 0x182289ee1: or r10, r14
    r10 = v4512;

    // 0x182289ee4: mov r11, r8
    r11 = v4343;

    // 0x182289f0b: add r9, r10
    r9 = v4617;

    // 0x182289f4c: add r11, r14
    r11 = v4679;

    // 0x182289f7a: mov r11, r9
    r11 = v4732;

    // 0x182289f91: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4192;

    // 0x182289f95: sub rdi, r13
    rdi = t59;

    // 0x182289f98: imul rdi, rsi
    rdi = v4781;

    // 0x182289fb4: add r9, r10
    r9 = v4799;

    // 0x182289fbb: mov r9, rbx
    r9 = v4324;

    // 0x182289fbe: mov r15, rbx
    r15 = v4324;

    // 0x182289ff1: imul rdi, rsi
    rdi = v4868;

    // 0x18228a01f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4259;

    // 0x18228a023: add r11, rbx
    r11 = t60;

    // 0x18228a02d: sub r11, r10
    r11 = t61;

    // 0x18228a03a: add r14, r11
    r14 = t62;

    // 0x18228a05c: add r14, r11
    r14 = v4974;

    // 0x18228a09e: mov r14, qword ptr [rbp - 0x40]
    r14 = v2888;

    // 0x18228a0a2: imul rdi, r14
    rdi = v5070;

    // 0x18228a0c6: imul r10, rsi
    r10 = v5111;

    // 0x18228a0fb: add rdi, r11
    rdi = v5177;

    // 0x18228a10b: mov rax, qword ptr [rbp - 0x68]
    rax = v3240;

    // 0x18228a10f: sub r9, rax
    r9 = v5199;

    // 0x18228a11f: imul r10, rsi
    r10 = v5218;

    // 0x18228a130: add r9, rbx
    r9 = t63;

    // 0x18228a13a: sub r9, rax
    r9 = v5239;

    // 0x18228a13d: sub r9, r10
    r9 = t64;

    // 0x18228a14a: add r11, r9
    r11 = t65;

    // 0x18228a14d: add r10, rax
    r10 = v5226;

    // 0x18228a154: add r11, r10
    r11 = v5284;

    // 0x18228a175: mov r9, r13
    r9 = v4466;

    // 0x18228a188: imul r10, r14
    r10 = v5346;

    // 0x18228a1a4: sub rcx, r13
    rcx = t66;

    // 0x18228a1b4: add rdi, rcx
    rdi = t67;

    // 0x18228a1c1: add r9, rdi
    r9 = t68;

    // 0x18228a1c4: imul r9, rsi
    r9 = v5408;

    // 0x18228a1c8: imul rsi, rcx
    rsi = v5381;

    // 0x18228a1d9: add r10, rcx
    r10 = t69;

    // 0x18228a1dc: mov rax, qword ptr [rsi + r13]
    rax = v4818;

    // 0x18228a1e4: add r13, r9
    r13 = t70;

    // 0x18228a1e7: sub r10, r9
    r10 = t71;

    // 0x18228a1f4: add rdi, r10
    rdi = t72;

    // 0x18228a201: mov r11, r8
    r11 = v4343;

    // 0x18228a204: xor r11, r10
    r11 = v5480;

    // 0x18228a20b: mov rcx, r11
    rcx = v5491;

    // 0x18228a212: mov r9, r11
    r9 = v5491;

    // 0x18228a226: sub rsi, qword ptr [rbp - 0x28]
    rsi = t73;

    // 0x18228a23b: mov r14, r8
    r14 = v4343;

    // 0x18228a23e: xor r14, r11
    r14 = v5541;

    // 0x18228a245: mov rcx, r14
    rcx = v5552;

    // 0x18228a24c: mov r10, r14
    r10 = v5552;

    // 0x18228a26a: mov rax, r8
    rax = v4343;

    // 0x18228a26d: xor rax, r11
    rax = v5599;

    // 0x18228a274: mov rcx, rax
    rcx = v5610;

    // 0x18228a27b: mov r14, rax
    r14 = v5610;

    // 0x18228a2e3: mov r10, r8
    r10 = v4343;

    // 0x18228a2e6: xor r10, rdx
    r10 = v5747;

    // 0x18228a2ed: mov rcx, r10
    rcx = v5758;

    // 0x18228a2f4: mov r11, r10
    r11 = v5758;

    // 0x18228a32c: xor r8, rax
    r8 = v5833;

    // 0x18228a333: mov rcx, r8
    rcx = v5842;

    // 0x18228a33a: mov rdx, r8
    rdx = v5842;

    // 0x18228a34e: sub rdx, qword ptr [rbp - 0x30]
    rdx = t74;

    // 0x18228a352: sub rdx, qword ptr [rbp - 0x38]
    rdx = t75;

    // 0x18228a356: sub rdx, qword ptr [rbp - 0x10]
    rdx = v5897;

    // 0x18228a35a: sub rdx, rsi
    rdx = v5905;

    // 0x18228a367: add rax, rdx
    rax = t76;

    // 0x18228a36a: add rsi, qword ptr [rbp - 0x20]
    rsi = v4407;

    // 0x18228a378: add rcx, rsi
    rcx = t77;

    // 0x18228a37f: add rcx, rax
    rcx = v5941;

    // 0x18228a397: mov rax, qword ptr [rbp - 0x18]
    rax = v4192;

    // 0x18228a39b: sub rax, qword ptr [rbp - 0x58]
    rax = t78;

    // 0x18228a39f: sub rax, rcx
    rax = t79;

    // 0x18228a3ac: add r12, rax
    r12 = t80;

    // 0x18228a3af: mov sil, byte ptr [rbp - 1]
    rsi = t81;

    // 0x18228a3b3: mov r10d, esi
    r10 = t82;

    // 0x18228a3b6: or r10b, r15b
    r10 = t83;

    // 0x18228a3b9: mov rax, qword ptr [rbp - 0x48]
    rax = v3597;

    // 0x18228a3d3: mov r11, qword ptr [rbp - 0x120]
    r11 = v3247;

    // 0x18228a3da: imul rax, r11
    rax = t84;

    // 0x18228a3e8: add rdx, rax
    rdx = t85;

    // 0x18228a3eb: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3486;

    // 0x18228a3f2: imul rdx, rbx
    rdx = v6055;

    // 0x18228a3fa: sub rax, rdx
    rax = t86;

    // 0x18228a407: add rdx, rax
    rdx = t87;

    // 0x18228a40a: mov r13, qword ptr [rbp - 0x110]
    r13 = v3661;

    // 0x18228a419: sub rax, rdx
    rax = v6080;

    // 0x18228a426: add rdx, rax
    rdx = t88;

    // 0x18228a429: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3939;

    // 0x18228a430: imul rdx, r15
    rdx = v6125;

    // 0x18228a438: sub rax, rdx
    rax = t89;

    // 0x18228a445: add rcx, rax
    rcx = t90;

    // 0x18228a448: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4106;

    // 0x18228a457: sub rax, rcx
    rax = v6150;

    // 0x18228a464: add rcx, rax
    rcx = t91;

    // 0x18228a467: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5714;

    // 0x18228a473: sub rax, rcx
    rax = v6185;

    // 0x18228a480: add rcx, rax
    rcx = t92;

    // 0x18228a48b: or r14, rdx
    r14 = v6203;

    // 0x18228a494: mov rdx, r15
    rdx = v6133;

    // 0x18228a497: or rdx, r8
    rdx = v6274;

    // 0x18228a49a: mov r10, r8
    r10 = v6168;

    // 0x18228a4a1: or rdx, rcx
    rdx = v6276;

    // 0x18228a4ae: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4285;

    // 0x18228a4b9: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2792;

    // 0x18228a4c0: mov rax, qword ptr [rbp - 0x10]
    rax = v5953;

    // 0x18228a4c7: or rdx, r14
    rdx = v6287;

    // 0x18228a4ca: imul r12, rdx
    r12 = v6012;

    // 0x18228a4ce: add r12, rcx
    r12 = t93;

    // 0x18228a4d5: or r13, rbx
    r13 = v6063;

    // 0x18228a4d8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4205;

    // 0x18228a4df: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4231;

    // 0x18228a4e6: sub r12, rdi
    r12 = t94;

    // 0x18228a4e9: mov rax, r11
    rax = v6047;

    // 0x18228a4ec: imul rax, r12
    rax = t95;

    // 0x18228a4f0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4259;

    // 0x18228a4f4: sub rbx, rdi
    rbx = t96;

    // 0x18228a4f7: sub rbx, rax
    rbx = t97;

    // 0x18228a4fa: imul rbx, r13
    rbx = v6394;

    // 0x18228a4fe: add rbx, rax
    rbx = t98;

    // 0x18228a501: add rdi, rbx
    rdi = t99;

    // 0x18228a504: sub r12, rbx
    r12 = t100;

    // 0x18228a507: neg rbx
    rbx = t101;

    // 0x18228a50a: mov rax, rbx
    rax = v6430;

    // 0x18228a50d: imul rax, r15
    rax = v6438;

    // 0x18228a511: add rdi, rax
    rdi = t102;

    // 0x18228a514: sub r12, rax
    r12 = t103;

    // 0x18228a517: sub rbx, rax
    rbx = t104;

    // 0x18228a51e: add rdi, r12
    rdi = v6444;

    // 0x18228a521: sub rbx, r12
    rbx = v6460;

    // 0x18228a528: add rbx, rdi
    rbx = v6472;

    // 0x18228a53d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2794;

    // 0x18228a544: sub rdi, rsi
    rdi = t105;

    // 0x18228a547: sub rdi, rax
    rdi = t106;

    // 0x18228a554: add r12, rdi
    r12 = t107;

    // 0x18228a557: imul r12, rdx
    r12 = v6540;

    // 0x18228a56b: add r12, rdx
    r12 = t108;

    // 0x18228a572: mov rax, qword ptr [rbp - 0xf0]
    rax = v4246;

    // 0x18228a579: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4272;

    // 0x18228a580: sub rax, r12
    rax = t109;

    // 0x18228a583: mov rsi, r11
    rsi = v6047;

    // 0x18228a586: imul r11, rax
    r11 = t110;

    // 0x18228a58a: sub rdx, r12
    rdx = t111;

    // 0x18228a58d: add r12, r11
    r12 = t112;

    // 0x18228a590: sub rdx, r11
    rdx = t113;

    // 0x18228a593: imul rdx, r13
    rdx = v6623;

    // 0x18228a597: sub r9, r12
    r9 = t114;

    // 0x18228a59a: add r12, rdx
    r12 = t115;

    // 0x18228a59d: sub r9, rdx
    r9 = t116;

    // 0x18228a5a0: add rdx, r11
    rdx = t117;

    // 0x18228a5a3: sub rax, rdx
    rax = t118;

    // 0x18228a5a6: mov r11, r9
    r11 = v6651;

    // 0x18228a5a9: imul r11, r15
    r11 = v6675;

    // 0x18228a5ad: add r12, r11
    r12 = t119;

    // 0x18228a5b0: sub rax, r11
    rax = t120;

    // 0x18228a5b3: sub r9, r11
    r9 = t121;

    // 0x18228a5ba: add r12, rax
    r12 = v6681;

    // 0x18228a5bd: sub r9, rax
    r9 = v6697;

    // 0x18228a5c4: add r9, r12
    r9 = v6709;

    // 0x18228a5cb: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4298;

    // 0x18228a5d2: mov r9, qword ptr [rbp - 0x88]
    r9 = v5368;

    // 0x18228a5d9: sub r11, r9
    r11 = v6748;

    // 0x18228a5dc: mov rax, r11
    rax = v6752;

    // 0x18228a5df: imul rax, rsi
    rax = t122;

    // 0x18228a5e3: add r9, rax
    r9 = v6762;

    // 0x18228a5e6: sub rcx, r9
    rcx = t123;

    // 0x18228a5e9: imul rcx, r13
    rcx = v6774;

    // 0x18228a5ed: add rax, rcx
    rax = t124;

    // 0x18228a5f0: sub r11, rax
    r11 = t125;

    // 0x18228a5f3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4974;

    // 0x18228a5fa: sub rbx, r9
    rbx = t126;

    // 0x18228a5fd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4935;

    // 0x18228a604: sub rdi, r9
    rdi = t127;

    // 0x18228a607: lea rax, [r9 + rcx]
    rax = t128;

    // 0x18228a60b: sub rbx, rcx
    rbx = t129;

    // 0x18228a60e: sub rdi, rcx
    rdi = t130;

    // 0x18228a611: imul rbx, r15
    rbx = v6824;

    // 0x18228a615: mov r9, r15
    r9 = v6133;

    // 0x18228a618: add rax, rbx
    rax = t131;

    // 0x18228a61b: sub r11, rbx
    r11 = t132;

    // 0x18228a61e: sub rdi, rbx
    rdi = t133;

    // 0x18228a625: add rax, r11
    rax = v6846;

    // 0x18228a628: sub rdi, r11
    rdi = v6862;

    // 0x18228a635: add rcx, rdi
    rcx = t134;

    // 0x18228a63c: add rcx, rax
    rcx = v6874;

    // 0x18228a650: mov rcx, rsi
    rcx = v6601;

    // 0x18228a653: imul rax, rsi
    rax = t135;

    // 0x18228a657: mov r11, qword ptr [rbp - 0x108]
    r11 = v4218;

    // 0x18228a65e: mov r15, qword ptr [rbp - 0x100]
    r15 = v4311;

    // 0x18228a665: sub r15, r11
    r15 = t136;

    // 0x18228a668: imul rcx, r15
    rcx = t137;

    // 0x18228a66c: add r11, rcx
    r11 = t138;

    // 0x18228a66f: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2807;

    // 0x18228a676: sub rsi, r11
    rsi = t139;

    // 0x18228a679: imul rsi, r13
    rsi = v6957;

    // 0x18228a67d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5441;

    // 0x18228a681: sub rdi, r11
    rdi = t140;

    // 0x18228a684: sub rdi, rsi
    rdi = t141;

    // 0x18228a687: mov rdx, rdi
    rdx = v6979;

    // 0x18228a68a: imul rdx, r9
    rdx = v6987;

    // 0x18228a68e: add r11, rsi
    r11 = t142;

    // 0x18228a691: add rsi, rcx
    rsi = t143;

    // 0x18228a694: sub r15, rsi
    r15 = t144;

    // 0x18228a697: add r11, rdx
    r11 = t145;

    // 0x18228a69a: sub r15, rdx
    r15 = t146;

    // 0x18228a69d: sub rdi, rdx
    rdi = t147;

    // 0x18228a6a4: add r11, r15
    r11 = v7017;

    // 0x18228a6a7: sub rdi, r15
    rdi = v7033;

    // 0x18228a6ae: add rdi, r11
    rdi = v7045;

    // 0x18228a6b8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3240;

    // 0x18228a6bc: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4732;

    // 0x18228a6df: or rdx, r10
    rdx = v6283;

    // 0x18228a6e6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5239;

    // 0x18228a6ed: sub rcx, rsi
    rcx = t148;

    // 0x18228a6f0: sub rcx, rdx
    rcx = v7137;

    // 0x18228a6f3: mov rsi, rcx
    rsi = v7145;

    // 0x18228a700: add rcx, rsi
    rcx = t149;

    // 0x18228a707: add rdx, qword ptr [rbp - 0xc0]
    rdx = v4799;

    // 0x18228a70e: add rdx, rcx
    rdx = v7169;

    // 0x18228a718: add rax, qword ptr [rbp - 0x90]
    rax = t150;

    // 0x18228a71f: add rax, qword ptr [rbp - 0x18]
    rax = t151;

    // 0x18228a723: add rax, qword ptr [rbp - 0x50]
    rax = v7204;

    // 0x18228a727: add rax, qword ptr [rbp - 0x48]
    rax = t152;

    // 0x18228a72b: add rax, qword ptr [rbp - 0x30]
    rax = v7220;

    // 0x18228a72f: add rax, qword ptr [rbp - 0x20]
    rax = v7228;

    // 0x18228a733: add rax, qword ptr [rbp - 0x70]
    rax = v7236;

    // 0x18228a741: add rcx, rax
    rcx = t153;

    // 0x18228a744: add rcx, qword ptr [rbp - 0x10]
    rcx = t154;

    // 0x18228a748: mov r12, r8
    r12 = v6314;

    // 0x18228a752: pop rbp
    rbp = v2057;

    // 0x18221e143: mov rsp, r12
    rsp = v7270;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6340;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6492;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6570;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6729;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6904;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7065;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7177;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7352;

    // 0x18005c632: mov rsi, rdx
    rsi = v7306;

    // 0x18005c635: imul rsi, r11
    rsi = t155;

    // 0x18005c639: mov rax, rsi
    rax = v7418;

    // 0x18005c63c: shr rax, 0x20
    rax = t156;

    // 0x18005c640: mov rcx, rsi
    rcx = v7418;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t157;

    // 0x18005c647: shr rax, cl
    rax = t158;

    // 0x18005c64a: xor rax, rsi
    rax = t159;

    // 0x18005c64d: imul rax, r11
    rax = t160;

    // 0x18005c651: xor rax, rdx
    rax = t161;

    // 0x18005c65e: imul rdx, rax
    rdx = t162;

    // 0x18005c66c: xor rcx, rdx
    rcx = t163;

    // 0x18005c67e: imul rax, rdx
    rax = t164;

    // 0x18005c68c: xor rsi, rax
    rsi = t165;

    // 0x18005c68f: mov r11, rcx
    r11 = v7473;

    // 0x18005c697: mov rax, r11
    rax = v7503;

    // 0x18005c69a: mul r10
    rax = t166;
    rdx = t167;

    // 0x18005c69d: div r8
    rax = t168;
    rdx = t169;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t177;
    *(uint8_t*)0x7fff001fee6e = t178;
    *(uint8_t*)0x7fff001fee6d = t179;
    *(uint8_t*)0x7fff001fee6c = t180;
    *(uint8_t*)0x7fff001fee6b = t181;
    *(uint8_t*)0x7fff001fee6a = t182;
    *(uint8_t*)0x7fff001fee69 = t183;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t191;
    *(uint8_t*)0x7fff001fee7e = t192;
    *(uint8_t*)0x7fff001fee7d = t193;
    *(uint8_t*)0x7fff001fee7c = t194;
    *(uint8_t*)0x7fff001fee7b = t195;
    *(uint8_t*)0x7fff001fee7a = t196;
    *(uint8_t*)0x7fff001fee79 = t197;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t198;
    *(uint8_t*)0x7fff001fee96 = t199;
    *(uint8_t*)0x7fff001fee95 = t200;
    *(uint8_t*)0x7fff001fee94 = t201;
    *(uint8_t*)0x7fff001fee93 = t202;
    *(uint8_t*)0x7fff001fee92 = t203;
    *(uint8_t*)0x7fff001fee91 = t204;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t205;
    *(uint8_t*)0x7fff001feeae = t206;
    *(uint8_t*)0x7fff001feead = t207;
    *(uint8_t*)0x7fff001feeac = t208;
    *(uint8_t*)0x7fff001feeab = t209;
    *(uint8_t*)0x7fff001feeaa = t210;
    *(uint8_t*)0x7fff001feea9 = t211;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t212;
    *(uint8_t*)0x7fff001fef1e = t213;
    *(uint8_t*)0x7fff001fef1d = t214;
    *(uint8_t*)0x7fff001fef1c = t215;
    *(uint8_t*)0x7fff001fef1b = t216;
    *(uint8_t*)0x7fff001fef1a = t217;
    *(uint8_t*)0x7fff001fef19 = t218;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t219;
    *(uint8_t*)0x7fff001fef5e = t220;
    *(uint8_t*)0x7fff001fef5d = t221;
    *(uint8_t*)0x7fff001fef5c = t222;
    *(uint8_t*)0x7fff001fef5b = t223;
    *(uint8_t*)0x7fff001fef5a = t224;
    *(uint8_t*)0x7fff001fef59 = t225;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t226;
    *(uint8_t*)0x7fff001fef76 = t227;
    *(uint8_t*)0x7fff001fef75 = t228;
    *(uint8_t*)0x7fff001fef74 = t229;
    *(uint8_t*)0x7fff001fef73 = t230;
    *(uint8_t*)0x7fff001fef72 = t231;
    *(uint8_t*)0x7fff001fef71 = t232;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t233;
    *(uint8_t*)0x7fff001fefa6 = t234;
    *(uint8_t*)0x7fff001fefa5 = t235;
    *(uint8_t*)0x7fff001fefa4 = t236;
    *(uint8_t*)0x7fff001fefa3 = t237;
    *(uint8_t*)0x7fff001fefa2 = t238;
    *(uint8_t*)0x7fff001fefa1 = t239;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t240;
    *(uint8_t*)0x7fff001fefae = t241;
    *(uint8_t*)0x7fff001fefad = t242;
    *(uint8_t*)0x7fff001fefac = t243;
    *(uint8_t*)0x7fff001fefab = t244;
    *(uint8_t*)0x7fff001fefaa = t245;
    *(uint8_t*)0x7fff001fefa9 = t246;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221ad07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18226eb06: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18226eb17: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x72;
    *(uint8_t*)0x7fff001fefde = 0xdd;
    *(uint8_t*)0x7fff001fefdd = 0x10;
    *(uint8_t*)0x7fff001fefdc = 0xb8;
    *(uint8_t*)0x7fff001fefdb = 0xb7;
    *(uint8_t*)0x7fff001fefda = 0xb6;
    *(uint8_t*)0x7fff001fefd9 = 0x1d;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18228990f: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182289922: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t247;
    *(uint8_t*)0x7fff001fed06 = t248;
    *(uint8_t*)0x7fff001fed05 = t249;
    *(uint8_t*)0x7fff001fed04 = t250;
    *(uint8_t*)0x7fff001fed03 = t251;
    *(uint8_t*)0x7fff001fed02 = t252;
    *(uint8_t*)0x7fff001fed01 = t253;
    *(uint64_t*)0x7fff001fed00 = v2794;

    // 0x182289943: cmp r12, rax
    *(bytes<0>*)<sym> = 0x20c10354dcff441;

    // 0x182289946: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x182289956: cmp r12, rax
    *(bytes<0>*)<sym> = 0x20c10354dcff442;

    // 0x18228996b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x18228997b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3bd975ac20e71a0c;

    // 0x182289a38: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t261;
    *(uint8_t*)0x7fff001fed0e = t262;
    *(uint8_t*)0x7fff001fed0d = t263;
    *(uint8_t*)0x7fff001fed0c = t264;
    *(uint8_t*)0x7fff001fed0b = t265;
    *(uint8_t*)0x7fff001fed0a = t266;
    *(uint8_t*)0x7fff001fed09 = t267;
    *(uint64_t*)0x7fff001fed08 = v2807;

    // 0x182289aaf: cmp r10, rcx
    *(bytes<0>*)<sym> = t268;

    // 0x182289ac1: and ecx, ebx
    *(bytes<0>*)<sym> = t269;

    // 0x182289ac6: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t270;
    *(uint8_t*)0x7fff001fed16 = t271;
    *(uint8_t*)0x7fff001fed15 = t272;
    *(uint8_t*)0x7fff001fed14 = t273;
    *(uint8_t*)0x7fff001fed13 = t274;
    *(uint8_t*)0x7fff001fed12 = t275;
    *(uint8_t*)0x7fff001fed11 = t276;
    *(uint64_t*)0x7fff001fed10 = v3247;

    // 0x182289b75: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2888;

    // 0x182289b90: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3486;

    // 0x182289b9e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3503;

    // 0x182289be6: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3597;

    // 0x182289c1b: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3661;

    // 0x182289d01: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3939;

    // 0x182289d1f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3240;

    // 0x182289d57: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe791ba1bc48081e1;

    // 0x182289d8f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4106;

    // 0x182289da0: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t277;
    *(uint8_t*)0x7fff001fee06 = t278;
    *(uint8_t*)0x7fff001fee05 = t279;
    *(uint8_t*)0x7fff001fee04 = t280;
    *(uint8_t*)0x7fff001fee03 = t281;
    *(uint8_t*)0x7fff001fee02 = t282;
    *(uint8_t*)0x7fff001fee01 = t283;
    *(uint64_t*)0x7fff001fee00 = v3727;

    // 0x182289da7: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t284;
    *(uint8_t*)0x7fff001fedfe = t285;
    *(uint8_t*)0x7fff001fedfd = t286;
    *(uint8_t*)0x7fff001fedfc = t287;
    *(uint8_t*)0x7fff001fedfb = t288;
    *(uint8_t*)0x7fff001fedfa = t289;
    *(uint8_t*)0x7fff001fedf9 = t290;
    *(uint64_t*)0x7fff001fedf8 = v3956;

    // 0x182289dbf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t291;
    *(uint8_t*)0x7fff001fee1e = t292;
    *(uint8_t*)0x7fff001fee1d = t293;
    *(uint8_t*)0x7fff001fee1c = t294;
    *(uint8_t*)0x7fff001fee1b = t295;
    *(uint8_t*)0x7fff001fee1a = t296;
    *(uint8_t*)0x7fff001fee19 = t297;
    *(uint64_t*)0x7fff001fee18 = v4192;

    // 0x182289dc7: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4205;

    // 0x182289dd2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t298;
    *(uint8_t*)0x7fff001fed2e = t299;
    *(uint8_t*)0x7fff001fed2d = t300;
    *(uint8_t*)0x7fff001fed2c = t301;
    *(uint8_t*)0x7fff001fed2b = t302;
    *(uint8_t*)0x7fff001fed2a = t303;
    *(uint8_t*)0x7fff001fed29 = t304;
    *(uint64_t*)0x7fff001fed28 = v4218;

    // 0x182289ddd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t305;
    *(uint8_t*)0x7fff001fed66 = t306;
    *(uint8_t*)0x7fff001fed65 = t307;
    *(uint8_t*)0x7fff001fed64 = t308;
    *(uint8_t*)0x7fff001fed63 = t309;
    *(uint8_t*)0x7fff001fed62 = t310;
    *(uint8_t*)0x7fff001fed61 = t311;
    *(uint64_t*)0x7fff001fed60 = v4231;

    // 0x182289dec: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t312;
    *(uint8_t*)0x7fff001fed46 = t313;
    *(uint8_t*)0x7fff001fed45 = t314;
    *(uint8_t*)0x7fff001fed44 = t315;
    *(uint8_t*)0x7fff001fed43 = t316;
    *(uint8_t*)0x7fff001fed42 = t317;
    *(uint8_t*)0x7fff001fed41 = t318;
    *(uint64_t*)0x7fff001fed40 = v4246;

    // 0x182289dfa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t319;
    *(uint8_t*)0x7fff001fedd6 = t320;
    *(uint8_t*)0x7fff001fedd5 = t321;
    *(uint8_t*)0x7fff001fedd4 = t322;
    *(uint8_t*)0x7fff001fedd3 = t323;
    *(uint8_t*)0x7fff001fedd2 = t324;
    *(uint8_t*)0x7fff001fedd1 = t325;
    *(uint64_t*)0x7fff001fedd0 = v4259;

    // 0x182289e05: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t326;
    *(uint8_t*)0x7fff001fed4e = t327;
    *(uint8_t*)0x7fff001fed4d = t328;
    *(uint8_t*)0x7fff001fed4c = t329;
    *(uint8_t*)0x7fff001fed4b = t330;
    *(uint8_t*)0x7fff001fed4a = t331;
    *(uint8_t*)0x7fff001fed49 = t332;
    *(uint64_t*)0x7fff001fed48 = v4272;

    // 0x182289e13: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v4285;

    // 0x182289e1e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t333;
    *(uint8_t*)0x7fff001fed3e = t334;
    *(uint8_t*)0x7fff001fed3d = t335;
    *(uint8_t*)0x7fff001fed3c = t336;
    *(uint8_t*)0x7fff001fed3b = t337;
    *(uint8_t*)0x7fff001fed3a = t338;
    *(uint8_t*)0x7fff001fed39 = t339;
    *(uint64_t*)0x7fff001fed38 = v4298;

    // 0x182289e2c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t340;
    *(uint8_t*)0x7fff001fed36 = t341;
    *(uint8_t*)0x7fff001fed35 = t342;
    *(uint8_t*)0x7fff001fed34 = t343;
    *(uint8_t*)0x7fff001fed33 = t344;
    *(uint8_t*)0x7fff001fed32 = t345;
    *(uint8_t*)0x7fff001fed31 = t346;
    *(uint64_t*)0x7fff001fed30 = v4311;

    // 0x182289e3a: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x182289e6e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4365;

    // 0x182289e78: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t347;
    *(uint8_t*)0x7fff001fee0e = t348;
    *(uint8_t*)0x7fff001fee0d = t349;
    *(uint8_t*)0x7fff001fee0c = t350;
    *(uint8_t*)0x7fff001fee0b = t351;
    *(uint8_t*)0x7fff001fee0a = t352;
    *(uint8_t*)0x7fff001fee09 = t353;
    *(uint64_t*)0x7fff001fee08 = v4388;

    // 0x182289e7f: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t354;
    *(uint8_t*)0x7fff001fee16 = t355;
    *(uint8_t*)0x7fff001fee15 = t356;
    *(uint8_t*)0x7fff001fee14 = t357;
    *(uint8_t*)0x7fff001fee13 = t358;
    *(uint8_t*)0x7fff001fee12 = t359;
    *(uint8_t*)0x7fff001fee11 = t360;
    *(uint64_t*)0x7fff001fee10 = v4407;

    // 0x182289e8a: cmp rdi, r9
    *(bytes<0>*)<sym> = v4358;

    // 0x182289ead: cmp r12, r9
    *(bytes<0>*)<sym> = 0xe72ddf99e8163560;

    // 0x182289ed3: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x182289eeb: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x182289f59: mov qword ptr [r9 + rdi], r11
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x36;
    *(uint64_t*)0x18 = v4691;

    // 0x182289f7d: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x43;
    *(uint8_t*)0x7fff001fed7e = 0x86;
    *(uint8_t*)0x7fff001fed7d = 0xd7;
    *(uint8_t*)0x7fff001fed7c = 0xbe;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0x7c;
    *(uint8_t*)0x7fff001fed79 = 0xdd;
    *(uint64_t*)0x7fff001fed78 = v4732;

    // 0x182289fad: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x9e;
    *(uint8_t*)0x7fff001fed76 = 0x8;
    *(uint8_t*)0x7fff001fed75 = 0xc3;
    *(uint8_t*)0x7fff001fed74 = 0x9b;
    *(uint8_t*)0x7fff001fed73 = 0xee;
    *(uint8_t*)0x7fff001fed72 = 0xb1;
    *(uint8_t*)0x7fff001fed71 = 0xdc;
    *(uint64_t*)0x7fff001fed70 = v4799;

    // 0x182289fb7: mov qword ptr [rdi + r13], r9
    *(uint8_t*)0x7 = 0x9e;
    *(uint8_t*)0x6 = 0x8;
    *(uint8_t*)0x5 = 0xc3;
    *(uint8_t*)0x4 = 0x9b;
    *(uint8_t*)0x3 = 0xee;
    *(uint8_t*)0x2 = 0xb1;
    *(uint8_t*)0x1 = 0xdc;
    *(uint64_t*)0x0 = v4818;

    // 0x18228a026: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t361;
    *(uint8_t*)0x7fff001fed8e = t362;
    *(uint8_t*)0x7fff001fed8d = t363;
    *(uint8_t*)0x7fff001fed8c = t364;
    *(uint8_t*)0x7fff001fed8b = t365;
    *(uint8_t*)0x7fff001fed8a = t366;
    *(uint8_t*)0x7fff001fed89 = t367;
    *(uint64_t*)0x7fff001fed88 = v4935;

    // 0x18228a04a: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x4d;
    *(uint8_t*)0x7fff001fed92 = 0xbd;
    *(uint8_t*)0x7fff001fed91 = 0x1f;
    *(uint64_t*)0x7fff001fed90 = v4974;

    // 0x18228a05f: mov qword ptr [r9 + rdi], r14
    *(uint8_t*)0x1821d3617 = 0x0;
    *(uint8_t*)0x1821d3616 = 0x0;
    *(uint8_t*)0x1821d3615 = 0x0;
    *(uint8_t*)0x1821d3614 = 0x0;
    *(uint8_t*)0x1821d3613 = 0x4d;
    *(uint8_t*)0x1821d3612 = 0xbd;
    *(uint8_t*)0x1821d3611 = 0x1f;
    *(uint64_t*)0x1821d3610 = v5009;

    // 0x18228a07a: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x3bd975ac20e71a0b;

    // 0x18228a07d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18228a0ea: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xbd;
    *(uint64_t*)0x7fff001feda0 = v4839;

    // 0x18228a133: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t368;
    *(uint8_t*)0x7fff001fed9e = t369;
    *(uint8_t*)0x7fff001fed9d = t370;
    *(uint8_t*)0x7fff001fed9c = t371;
    *(uint8_t*)0x7fff001fed9b = t372;
    *(uint8_t*)0x7fff001fed9a = t373;
    *(uint8_t*)0x7fff001fed99 = t374;
    *(uint64_t*)0x7fff001fed98 = v5239;

    // 0x18228a161: mov qword ptr [r9 + rdi], r11
    *(uint8_t*)0x1821d361f = 0x0;
    *(uint8_t*)0x1821d361e = 0x0;
    *(uint8_t*)0x1821d361d = 0x0;
    *(uint8_t*)0x1821d361c = 0x0;
    *(uint8_t*)0x1821d361b = 0x63;
    *(uint8_t*)0x1821d361a = 0x2a;
    *(uint8_t*)0x1821d3619 = 0xa;
    *(uint64_t*)0x1821d3618 = v5296;

    // 0x18228a19d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5368;

    // 0x18228a1e0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x9e;
    *(uint8_t*)0x7fff001fedf6 = 0x8;
    *(uint8_t*)0x7fff001fedf5 = 0xc3;
    *(uint8_t*)0x7fff001fedf4 = 0x9b;
    *(uint8_t*)0x7fff001fedf3 = 0xee;
    *(uint8_t*)0x7fff001fedf2 = 0xb1;
    *(uint8_t*)0x7fff001fedf1 = 0xdc;
    *(uint64_t*)0x7fff001fedf0 = v5441;

    // 0x18228a2be: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x72;
    *(uint8_t*)0x7fff001fedbe = 0xdd;
    *(uint8_t*)0x7fff001fedbd = 0x10;
    *(uint8_t*)0x7fff001fedbc = 0xb8;
    *(uint8_t*)0x7fff001fedbb = 0xb7;
    *(uint8_t*)0x7fff001fedba = 0xb6;
    *(uint8_t*)0x7fff001fedb9 = 0x1d;
    *(uint64_t*)0x7fff001fedb8 = v2809;

    // 0x18228a2c9: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5714;

    // 0x18228a315: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x529e916815d6040;

    // 0x18228a382: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v5953;

    // 0x18228a393: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xb5;
    *(uint8_t*)0x7fff001fedfe = 0x1f;
    *(uint8_t*)0x7fff001fedfd = 0x54;
    *(uint8_t*)0x7fff001fedfc = 0xe7;
    *(uint8_t*)0x7fff001fedfb = 0xa8;
    *(uint8_t*)0x7fff001fedfa = 0xfe;
    *(uint8_t*)0x7fff001fedf9 = 0x95;
    *(uint64_t*)0x7fff001fedf8 = v5974;

    // 0x18228a3b3: mov r10d, esi
    *(bytes<0>*)<sym> = t382;

    // 0x18228a3f6: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v6065;

    // 0x18228a415: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6100;

    // 0x18228a434: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t390;
    *(uint8_t*)0x7fff001fedee = t391;
    *(uint8_t*)0x7fff001feded = t392;
    *(uint8_t*)0x7fff001fedec = t393;
    *(uint8_t*)0x7fff001fedeb = t394;
    *(uint8_t*)0x7fff001fedea = t395;
    *(uint8_t*)0x7fff001fede9 = t396;
    *(uint64_t*)0x7fff001fede8 = v6135;

    // 0x18228a453: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6170;

    // 0x18228a46f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6205;

    // 0x18228a487: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6238;

    // 0x18228a4c4: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v6316;

    // 0x18228a4d1: mov qword ptr [r8 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v6340;

    // 0x18228a52b: mov qword ptr [r8 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t411;
    *(uint8_t*)0x7fff001fee76 = t412;
    *(uint8_t*)0x7fff001fee75 = t413;
    *(uint8_t*)0x7fff001fee74 = t414;
    *(uint8_t*)0x7fff001fee73 = t415;
    *(uint8_t*)0x7fff001fee72 = t416;
    *(uint8_t*)0x7fff001fee71 = t417;
    *(uint64_t*)0x7fff001fee70 = v6492;

    // 0x18228a56e: mov qword ptr [r8 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t418;
    *(uint8_t*)0x7fff001fee96 = t419;
    *(uint8_t*)0x7fff001fee95 = t420;
    *(uint8_t*)0x7fff001fee94 = t421;
    *(uint8_t*)0x7fff001fee93 = t422;
    *(uint8_t*)0x7fff001fee92 = t423;
    *(uint8_t*)0x7fff001fee91 = t424;
    *(uint64_t*)0x7fff001fee90 = v6570;

    // 0x18228a5c7: mov qword ptr [r8 + 0x68], r9
    *(uint8_t*)0x7fff001feeaf = t425;
    *(uint8_t*)0x7fff001feeae = t426;
    *(uint8_t*)0x7fff001feead = t427;
    *(uint8_t*)0x7fff001feeac = t428;
    *(uint8_t*)0x7fff001feeab = t429;
    *(uint8_t*)0x7fff001feeaa = t430;
    *(uint8_t*)0x7fff001feea9 = t431;
    *(uint64_t*)0x7fff001feea8 = v6729;

    // 0x18228a63f: mov qword ptr [r8 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t432;
    *(uint8_t*)0x7fff001fefa6 = t433;
    *(uint8_t*)0x7fff001fefa5 = t434;
    *(uint8_t*)0x7fff001fefa4 = t435;
    *(uint8_t*)0x7fff001fefa3 = t436;
    *(uint8_t*)0x7fff001fefa2 = t437;
    *(uint8_t*)0x7fff001fefa1 = t438;
    *(uint64_t*)0x7fff001fefa0 = v6904;

    // 0x18228a6b1: mov qword ptr [r8 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = t439;
    *(uint8_t*)0x7fff001fefae = t440;
    *(uint8_t*)0x7fff001fefad = t441;
    *(uint8_t*)0x7fff001fefac = t442;
    *(uint8_t*)0x7fff001fefab = t443;
    *(uint8_t*)0x7fff001fefaa = t444;
    *(uint8_t*)0x7fff001fefa9 = t445;
    *(uint64_t*)0x7fff001fefa8 = v7065;

    // 0x18228a711: mov qword ptr [r8 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x9e;
    *(uint8_t*)0x7fff001fefce = 0x8;
    *(uint8_t*)0x7fff001fefcd = 0xc3;
    *(uint8_t*)0x7fff001fefcc = 0x9b;
    *(uint8_t*)0x7fff001fefcb = 0xee;
    *(uint8_t*)0x7fff001fefca = 0xb1;
    *(uint8_t*)0x7fff001fefc9 = 0xdc;
    *(uint64_t*)0x7fff001fefc8 = v7177;

    // 0x18221e146: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x18221e14b;

    // 0x18221e153: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x18221e158;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t446;
    *(uint8_t*)0x7fff001feff6 = t447;
    *(uint8_t*)0x7fff001feff5 = t448;
    *(uint8_t*)0x7fff001feff4 = t449;
    *(uint8_t*)0x7fff001feff3 = t450;
    *(uint8_t*)0x7fff001feff2 = t451;
    *(uint8_t*)0x7fff001feff1 = t452;
    *(uint64_t*)0x7fff001feff0 = v7342;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t453;
    *(uint8_t*)0x7fff001fefee = t454;
    *(uint8_t*)0x7fff001fefed = t455;
    *(uint8_t*)0x7fff001fefec = t456;
    *(uint8_t*)0x7fff001fefeb = t457;
    *(uint8_t*)0x7fff001fefea = t458;
    *(uint8_t*)0x7fff001fefe9 = t459;
    *(uint64_t*)0x7fff001fefe8 = v7332;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t460;
    *(uint8_t*)0x7fff001fefe6 = t461;
    *(uint8_t*)0x7fff001fefe5 = t462;
    *(uint8_t*)0x7fff001fefe4 = t463;
    *(uint8_t*)0x7fff001fefe3 = t464;
    *(uint8_t*)0x7fff001fefe2 = t465;
    *(uint8_t*)0x7fff001fefe1 = t466;
    *(uint64_t*)0x7fff001fefe0 = v7298;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7354;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t467;
```
