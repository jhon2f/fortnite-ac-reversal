# Devirtualized pseudocode — chain bdll_1803ab1b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ab1b0` |
| seed | `0xd0c70df2736388f7` |
| insns_emulated | `1580` |
| expected_insns | `4923` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1429 |
| raw mem_writes | 1344 |
| stmts after lifting | 2773 |
| constant-only writes before fold | 1316 |
| constant-only writes after fold  | 1316 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 760 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x238ff67e4a219010
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2801)
    t3 = zext<?>(v2809)
    t4 = zext<?>(v2812)
    t5 = (v2820 >> 0x1a)
    t6 = zext<?>(v2831)
    t7 = zext<?>(v2834)
    t8 = concat(0x0, ((v2851 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2859)
   t10 = (v2862 << 0x1a)
   t11 = (v2813 | v2864)
   t12 = (v2878 >> 0x34)
   t13 = concat(0x0, ((v2912 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2916)
   t15 = zext<?>(v2924)
   t16 = (v2925 << 0x34)
   t17 = (v2871 & v2940)
   t18 = (v2942 | v2933)
   t19 = (v2956 - v2949)
   t20 = zext<?>(v2968)
   t21 = zext<?>(v2977)
   t22 = zext<?>(v2980)
   t23 = zext<?>(v2989)
   t24 = (v2794 >> 0x1a)
   t25 = concat(0x0, ((v3029 == 0) ? 0x1 : 0x0))
   t26 = concat(0x0, (((~(v3042) & ~(v3046)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3050)
   t28 = zext<?>(v3059)
   t29 = zext<?>(v3062)
   t30 = zext<?>(v3071)
   t31 = (v3072 << 0x1a)
   t32 = (v2990 | v3082)
   t33 = zext<?>(v3096)
   t34 = zext<?>(v3105)
   t35 = (v3113 >> 0x34)
   t36 = concat(0x0, (((~(v3133) & ~(v3137)) == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3153 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3157)
   t39 = zext<?>(v3165)
   t40 = concat(0x0, ((v3192 == 0) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3192 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3198)
   t43 = zext<?>(v3206)
   t44 = zext<?>(v3214)
   t45 = zext<?>(v3223)
   t46 = zext<?>(v3232)
   t47 = (v3233 << 0x34)
   t48 = (v3248 & v3250)
   t49 = (v3252 | v3241)
   t50 = (v3268 ^ v3266)
   t51 = (v3272 * v3266)
   t52 = (v3283 >> 0x3c)
   t53 = (v3292 >> 0x20)
   t54 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t55 = (v3301 ^ v3279)
   t56 = (v3308 * v3266)
   t57 = (v3323 ^ v3321)
   t58 = (v3327 * v3321)
   t59 = (v3338 >> 0x3c)
   t60 = (v3347 >> 0x20)
   t61 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t62 = (v3356 ^ v3334)
   t63 = (v3363 * v3321)
   t64 = (v3370 ^ v3319)
   t65 = (v3383 ^ v3374)
   t66 = (v3394 ^ v3392)
   t67 = (v3409 * v3392)
   t68 = (v3420 >> 0x3c)
   t69 = (v3429 >> 0x20)
   t70 = (v3431 >> (zext<64>(extract<7:0>(v3422)) & 0x3f))
   t71 = (v3438 ^ v3416)
   t72 = (v3445 * v3392)
   t73 = (v3452 ^ v3381)
   t74 = (v3474 ^ v3456)
   t75 = (v3476 | v3385)
   t76 = concat(0x0, ((v3495 == 1) ? 0x1 : 0x0))
   t77 = (v3501 ^ v3499)
   t78 = (v3503 * v3499)
   t79 = (v3514 >> 0x3c)
   t80 = (v3523 >> 0x20)
   t81 = (v3525 >> (zext<64>(extract<7:0>(v3516)) & 0x3f))
   t82 = (v3532 ^ v3510)
   t83 = (v3539 * v3499)
   t84 = (v3546 ^ v3381)
   t85 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3584)
   t87 = (v2958 * v3585)
   t88 = (v3669 - v2949)
   t89 = (v2949 + v3592)
   t90 = (v3671 - v3592)
   t91 = (v3975 * v3596)
   t92 = zext<?>(v4000)
   t93 = zext<?>(v4005)
   t94 = (v4013 >> 0x1b)
   t95 = concat(0x0, ((v4042 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4050)
   t97 = (v4059 << 0x1b)
   t98 = (v4006 | v4061)
   t99 = (v4075 >> 0x36)
  t100 = concat(0x0, ((v4096 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4100)
  t102 = zext<?>(v4108)
  t103 = (v4109 << 0x36)
  t104 = (v4068 & v4124)
  t105 = (v4126 | v4117)
  t106 = (v3971 - v4133)
  t107 = (v4133 - v3964)
  t108 = (v4278 - v3987)
  t109 = (v4789 + v3964)
  t110 = (v5093 - v5095)
  t111 = (v5095 - v5105)
  t112 = (v5821 ^ v3777)
  t113 = (v6387 ^ v6385)
  t114 = (v6389 * v6385)
  t115 = (v6400 >> 0x3c)
  t116 = (v6409 >> 0x20)
  t117 = (v6411 >> (zext<64>(extract<7:0>(v6402)) & 0x3f))
  t118 = (v6418 ^ v6396)
  t119 = (v6443 * v6385)
  t120 = (v6450 ^ v3381)
  t121 = (v6454 - v6471)
  t122 = (v6483 + v6475)
  t123 = (v6485 * v6493)
  t124 = (v6495 + v6471)
  t125 = (v6587 - v6499)
  t126 = (v6558 - v6499)
  t127 = (v6601 - v6597)
  t128 = (v6617 + v6609)
  t129 = (v6631 ^ v6627)
  t130 = (v6633 * v6627)
  t131 = (v6644 >> 0x3c)
  t132 = (v6653 >> 0x20)
  t133 = (v6655 >> (zext<64>(extract<7:0>(v6646)) & 0x3f))
  t134 = (v6671 ^ v6669)
  t135 = (v6673 * v6669)
  t136 = (v6684 >> 0x3c)
  t137 = (v6693 >> 0x20)
  t138 = (v6695 >> (zext<64>(extract<7:0>(v6686)) & 0x3f))
  t139 = (v6662 ^ v6640)
  t140 = (v6709 * v6627)
  t141 = (v6702 ^ v6680)
  t142 = (v6720 * v6669)
  t143 = (v6727 ^ v6716)
  t144 = (v6738 ^ v6731)
  t145 = (v6749 ^ v6747)
  t146 = (v6751 * v6747)
  t147 = (v6762 >> 0x3c)
  t148 = (v6771 >> 0x20)
  t149 = (v6773 >> (zext<64>(extract<7:0>(v6764)) & 0x3f))
  t150 = (v6780 ^ v6758)
  t151 = (v6787 * v6747)
  t152 = (v6794 ^ v6716)
  t153 = (v6805 ^ v6798)
  t154 = (v6833 * v6816)
  t155 = (v6839 * v6818)
  t156 = (v6835 + v6841)
  t157 = (v6845 * v6493)
  t158 = (v6841 - v6853)
  t159 = (v6868 - v6816)
  t160 = (v6499 + v6949)
  t161 = (v6951 + v6953)
  t162 = (v6807 | v6740)
  t163 = concat(extract<63:8>(v6740), ((v6968 == 1) ? 0x1 : 0x0))
  t164 = (v6974 ^ v6972)
  t165 = (v6978 * v6972)
  t166 = (v6989 >> 0x3c)
  t167 = (v6998 >> 0x20)
  t168 = (v7000 >> (zext<64>(extract<7:0>(v6991)) & 0x3f))
  t169 = (v7007 ^ v6985)
  t170 = (v7014 * v6972)
  t171 = concat(extract<63:8>(v6740), (((v6968 == 1) ? 0x1 : 0x0) & 0x1))
  t172 = (v7021 ^ v6716)
  t173 = concat(0x0, ((v7054 == 1) ? 0x1 : 0x0))
  t174 = (v6976 ^ v7060)
  t175 = (v7062 * v7060)
  t176 = (v7073 >> 0x3c)
  t177 = (v7082 >> 0x20)
  t178 = (v7084 >> (zext<64>(extract<7:0>(v7075)) & 0x3f))
  t179 = zext<?>(v7099)
  t180 = zext<?>(v7102)
  t181 = (v7091 ^ v7069)
  t182 = (v7110 * v7060)
  t183 = (v7117 ^ v6716)
  t184 = (v7139 - v6499)
  t185 = (v7141 - v6597)
  t186 = (v7165 + v7157)
  t187 = (v6499 + v6953)
  t188 = (v7167 * v7103)
  t189 = (v6955 + v7192)
  t190 = (v7184 + v7192)
  t191 = -(v7215)
  t192 = (v7233 + v7225)
  t193 = (v7235 + 0x65314)
  t194 = (v7423 * v7415)
  t195 = (v7437 - v7429)
  t196 = (v7429 + v7447)
  t197 = (v7453 - v7460)
  t198 = (v7476 + v7468)
  t199 = (v7447 + v7425)
  t200 = (v7415 - v7486)
  t201 = (v7506 * v7522)
  t202 = (v7514 + v7540)
  t203 = (v7567 ^ v7563)
  t204 = (v7569 * v7563)
  t205 = (v7580 >> 0x3c)
  t206 = (v7589 >> 0x20)
  t207 = (v7591 >> (zext<64>(extract<7:0>(v7582)) & 0x3f))
  t208 = (v7598 ^ v7576)
  t209 = (v7605 * v7563)
  t210 = (v7618 ^ v7616)
  t211 = (v7620 * v7616)
  t212 = (v7631 >> 0x3c)
  t213 = (v7627 >> 0x20)
  t214 = (v7642 >> (zext<64>(extract<7:0>(v7635)) & 0x3f))
  t215 = (v7649 ^ v7633)
  t216 = (v7656 * v7616)
  t217 = (v7663 ^ v7612)
  t218 = (v7674 ^ v7667)
  t219 = (v7683 + v7676)
  t220 = zext<?>(v7693)
  t221 = zext<?>(v7698)
  t222 = zext<?>(v7706)
  t223 = zext<?>(v7715)
  t224 = zext<?>(v7720)
  t225 = (v7729 >> 0x19)
  t226 = (v7738 >> 0x19)
  t227 = zext<?>(v7747)
  t228 = zext<?>(v7755)
  t229 = zext<?>(v7760)
  t230 = zext<?>(v7768)
  t231 = zext<?>(v7776)
  t232 = (v7784 >> 0x1a)
  t233 = zext<?>(v7793)
  t234 = zext<?>(v7796)
  t235 = (v7804 >> 0x1a)
  t236 = concat(0x0, (((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((~(v7839) & ~(v7843)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v7847)
  t239 = zext<?>(v7850)
  t240 = zext<?>(v7861)
  t241 = zext<?>(v7870)
  t242 = (v7871 << 0x1a)
  t243 = (v7777 | v7881)
  t244 = (v7895 >> 0x33)
  t245 = (v7685 >> 0x33)
  t246 = zext<?>(v7913)
  t247 = zext<?>(v7923)
  t248 = zext<?>(v7931)
  t249 = (v7939 >> 0x34)
  t250 = (v7904 >> 0x34)
  t251 = concat(0x0, (((~(v7964) & ~(v7968)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7972)
  t253 = concat(0x0, ((v7993 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v7997)
  t255 = zext<?>(v8005)
  t256 = concat(0x0, (((~(v8022) & ~(v8026)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v8030)
  t258 = zext<?>(v8039)
  t259 = concat(0x0, ((v8060 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v8064)
  t261 = zext<?>(v8072)
  t262 = zext<?>(v8080)
  t263 = zext<?>(v8089)
  t264 = zext<?>(v8098)
  t265 = zext<?>(v8107)
  t266 = (v7888 & v8116)
  t267 = (v8108 << 0x34)
  t268 = (v8118 - v8132)
  t269 = (v8134 + v8125)
  t270 = zext<?>(v8171)
  t271 = zext<?>(v8179)
  t272 = zext<?>(v8188)
  t273 = zext<?>(v8193)
  t274 = zext<?>(v8211)
  t275 = (v8142 * v3585)
  t276 = (v8132 + v8219)
  t277 = -(v8223)
  t278 = zext<?>(v8278)
  t279 = zext<?>(v8286)
  t280 = (v8294 >> 0x1b)
  t281 = zext<?>(v8323)
  t282 = concat(0x0, (((~(v8341) & ~(v8345)) == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (((~(v8358) & ~(v8362)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v8366)
  t285 = zext<?>(v8377)
  t286 = zext<?>(v8386)
  t287 = (v8387 << 0x1b)
  t288 = (v8287 | v8397)
  t289 = (v7696 >> 0x35)
  t290 = zext<?>(v8429)
  t291 = zext<?>(v8437)
  t292 = zext<?>(v8445)
  t293 = (v8411 >> 0x36)
  t294 = concat(0x0, (((~(v8476) & ~(v8480)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v8484)
  t296 = concat(0x0, ((v8505 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v8509)
  t298 = zext<?>(v8517)
  t299 = concat(0x0, (((~(v8534) & ~(v8538)) == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v8542)
  t301 = zext<?>(v8551)
  t302 = concat(0x0, ((v8572 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v8576)
  t304 = zext<?>(v8584)
  t305 = zext<?>(v8592)
  t306 = zext<?>(v8601)
  t307 = zext<?>(v8610)
  t308 = zext<?>(v8619)
  t309 = (v8620 << 0x36)
  t310 = (v8404 & v8635)
  t311 = (v8644 + v8646)
  t312 = (v8637 - v8648)
  t313 = (v8656 + v8628)
  t314 = (v8674 + v8219)
  t315 = -(v8690)
  t316 = (v8706 * v7522)
  t317 = (v8698 + v8714)
  t318 = (v8737 * v6818)
  t319 = (v8739 + v8743)
  t320 = (v8745 + v6853)
  t321 = (v8763 + v6887)
  t322 = (v8770 - v8780)
  t323 = (v8792 + v8784)
  t324 = (v8753 + v8780)
  t325 = (v8810 - v8780)
  t326 = (v8840 * v8743)
  t327 = (v8842 + v8832)
  t328 = (v8832 * v7103)
  t329 = (v8824 + v8854)
  t330 = (v8846 - v8854)
  t331 = (v8910 >> 0x1a)
  t332 = zext<?>(v8926)
  t333 = zext<?>(v8931)
  t334 = zext<?>(v8956)
  t335 = zext<?>(v8963)
  t336 = zext<?>(v8973)
  t337 = zext<?>(v8976)
  t338 = zext<?>(v8984)
  t339 = zext<?>(v8995)
  t340 = (v8971 >> 0x1b)
  t341 = zext<?>(v9010)
  t342 = zext<?>(v9013)
  t343 = (v8959 >> 0x1b)
  t344 = zext<?>(v9035)
  t345 = zext<?>(v9038)
  t346 = concat(0x0, (((~(v9083) & ~(v9087)) == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v9091)
  t348 = zext<?>(v9109)
  t349 = zext<?>(v9134)
  t350 = zext<?>(v9143)
  t351 = zext<?>(v9168)
  t352 = (v9177 << 0x1b)
  t353 = (v8996 | v9187)
  t354 = (v9212 >> 0x35)
  t355 = zext<?>(v9228)
  t356 = (v9254 >> 0x36)
  t357 = (v9210 >> 0x36)
  t358 = zext<?>(v9280)
  t359 = concat(0x0, (((~(v9352) & ~(v9356)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v9376)
  t361 = zext<?>(v9384)
  t362 = zext<?>(v9387)
  t363 = concat(0x0, ((v9408 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v9412)
  t365 = zext<?>(v9420)
  t366 = zext<?>(v9553)
  t367 = zext<?>(v9578)
  t368 = (v9194 & v9595)
  t369 = (v9587 << 0x36)
  t370 = (v9597 | v9604)
  t371 = (v9640 - v9611)
  t372 = (v9642 * v9661)
  t373 = (v9679 + v9611)
  t374 = (v10046 * v9661)
  t375 = (v10165 - v6425)
  t376 = (v10175 + v10167)
  t377 = (v10215 * v10121)
  t378 = (v10237 * v10245)
  t379 = (v10177 * v10245)
  t380 = (v10209 - v10223)
  t381 = (v10263 + v10255)
  t382 = (v10255 - v10273)
  t383 = (v10285 + v10277)
  t384 = (v10309 + v10301)
  t385 = (v10311 * v10245)
  t386 = (v10245 | v9901)
  t387 = (v10247 + v10227)
  t388 = (v10185 - v10402)
  t389 = (v10418 + v10402)
  t390 = (v10251 + v6425)
  t391 = (v10461 - v10453)
  t392 = (v10453 + v3710)
  t393 = (v10479 + v10471)
  t394 = (v10301 - v10319)
  t395 = (v10518 + v10512)
  t396 = (v10538 + v10223)
  t397 = (v10546 + v10273)
  t398 = (v10562 + v10319)
  t399 = (v10586 + v10578)
  t400 = (v10588 + v7312)
  t401 = (v10750 * v10748)
  t402 = (v10756 >> 0x20)
  t403 = (v10765 >> 0x3c)
  t404 = (v10758 >> (zext<64>(extract<7:0>(v10767)) & 0x3f))
  t405 = (v10774 ^ v10752)
  t406 = (v10781 * v10748)
  t407 = (v10788 ^ v10636)
  t408 = (v10799 * v10792)
  t409 = (v10805 ^ v10801)
  t410 = (v10814 * v10792)
  t411 = (v10820 ^ v10816)
  t412 = (v10829 * v10792)
  t413 = (v10835 ^ v10831)
  t414 = (v10854 * v10746)
  t415 = extract<127:64>((zext<?>(v10854) * zext<?>(v10746)))
  t416 = extract<63:0>(bvudiv(concat(v10857, v10856), zext<?>(v10744)))
  t417 = extract<63:0>(bvurem(concat(v10857, v10856), zext<?>(v10744)))
  t418 = extract<63:56>(v2059)
  t419 = extract<55:48>(v2059)
  t420 = extract<47:40>(v2059)
  t421 = extract<39:32>(v2059)
  t422 = extract<31:24>(v2059)
  t423 = extract<23:16>(v2059)
  t424 = extract<15:8>(v2059)
  t425 = extract<63:56>(v2050)
  t426 = extract<55:48>(v2050)
  t427 = extract<47:40>(v2050)
  t428 = extract<39:32>(v2050)
  t429 = extract<31:24>(v2050)
  t430 = extract<23:16>(v2050)
  t431 = extract<15:8>(v2050)
  t432 = extract<63:56>(v2056)
  t433 = extract<55:48>(v2056)
  t434 = extract<47:40>(v2056)
  t435 = extract<39:32>(v2056)
  t436 = extract<31:24>(v2056)
  t437 = extract<23:16>(v2056)
  t438 = extract<15:8>(v2056)
  t439 = extract<63:56>(v2048)
  t440 = extract<55:48>(v2048)
  t441 = extract<47:40>(v2048)
  t442 = extract<39:32>(v2048)
  t443 = extract<31:24>(v2048)
  t444 = extract<23:16>(v2048)
  t445 = extract<15:8>(v2048)
  t446 = extract<63:56>(v2049)
  t447 = extract<55:48>(v2049)
  t448 = extract<47:40>(v2049)
  t449 = extract<39:32>(v2049)
  t450 = extract<31:24>(v2049)
  t451 = extract<23:16>(v2049)
  t452 = extract<15:8>(v2049)
  t453 = extract<63:56>(v2055)
  t454 = extract<55:48>(v2055)
  t455 = extract<47:40>(v2055)
  t456 = extract<39:32>(v2055)
  t457 = extract<31:24>(v2055)
  t458 = extract<23:16>(v2055)
  t459 = extract<15:8>(v2055)
  t460 = extract<63:56>(v2054)
  t461 = extract<55:48>(v2054)
  t462 = extract<47:40>(v2054)
  t463 = extract<39:32>(v2054)
  t464 = extract<31:24>(v2054)
  t465 = extract<23:16>(v2054)
  t466 = extract<15:8>(v2054)
  t467 = extract<63:56>(v2051)
  t468 = extract<55:48>(v2051)
  t469 = extract<47:40>(v2051)
  t470 = extract<39:32>(v2051)
  t471 = extract<31:24>(v2051)
  t472 = extract<23:16>(v2051)
  t473 = extract<15:8>(v2051)
  t474 = extract<63:56>(v2247)
  t475 = extract<55:48>(v2247)
  t476 = extract<47:40>(v2247)
  t477 = extract<39:32>(v2247)
  t478 = extract<31:24>(v2247)
  t479 = extract<23:16>(v2247)
  t480 = extract<15:8>(v2247)
  t481 = extract<63:56>(v2058)
  t482 = extract<55:48>(v2058)
  t483 = extract<47:40>(v2058)
  t484 = extract<39:32>(v2058)
  t485 = extract<31:24>(v2058)
  t486 = extract<23:16>(v2058)
  t487 = extract<15:8>(v2058)
  t488 = extract<63:56>(v2053)
  t489 = extract<55:48>(v2053)
  t490 = extract<47:40>(v2053)
  t491 = extract<39:32>(v2053)
  t492 = extract<31:24>(v2053)
  t493 = extract<23:16>(v2053)
  t494 = extract<15:8>(v2053)
  t495 = extract<63:56>(v2057)
  t496 = extract<55:48>(v2057)
  t497 = extract<47:40>(v2057)
  t498 = extract<39:32>(v2057)
  t499 = extract<31:24>(v2057)
  t500 = extract<23:16>(v2057)
  t501 = extract<15:8>(v2057)
  t502 = extract<31:0>(v2792)
  t503 = (v2798 & 0x3ffffff)
  t504 = extract<31:0>((0x8 + v2792))
  t505 = (v2809 & 0x3ffffff)
  t506 = extract<31:0>(v2824)
  t507 = (v2831 & 0x3ffffff)
  t508 = (v2812 - 0x8)
  t509 = extract<31:0>((v2857 + v2824))
  t510 = extract<63:56>(v2822)
  t511 = extract<55:48>(v2822)
  t512 = extract<47:40>(v2822)
  t513 = extract<39:32>(v2822)
  t514 = extract<31:24>(v2822)
  t515 = extract<23:16>(v2822)
  t516 = extract<15:8>(v2822)
  t517 = (v2859 & 0x3ffffff)
  t518 = (extract<31:0>(v2914) & extract<31:0>(v2857))
  t519 = (v2916 + extract<31:0>(v2893))
  t520 = (extract<31:0>(v2880) - extract<31:0>(v2966))
  t521 = extract<31:0>(v2966)
  t522 = -(v2977)
  t523 = (v2968 & 0x3ffffff)
  t524 = extract<63:56>(v2794)
  t525 = extract<55:48>(v2794)
  t526 = extract<47:40>(v2794)
  t527 = extract<39:32>(v2794)
  t528 = extract<31:24>(v2794)
  t529 = extract<23:16>(v2794)
  t530 = extract<15:8>(v2794)
  t531 = (v2980 & 0x3ffffff)
  t532 = (v2801 - v2989)
  t533 = (extract<31:0>(v3010) + extract<31:0>(v3031))
  t534 = extract<31:0>(v3048)
  t535 = (v3059 - v3050)
  t536 = (extract<31:0>(v2824) + v3062)
  t537 = -(v3050)
  t538 = (v3071 & 0x3ffffff)
  t539 = (v2834 - v3105)
  t540 = (v3062 & 0x3ffffff)
  t541 = (extract<31:0>(v3155) & extract<31:0>(v3048))
  t542 = (v3157 | extract<31:0>(v3139))
  t543 = (v3096 & 0x3ffffff)
  t544 = (extract<31:0>(v3196) & extract<31:0>(v3031))
  t545 = (v3198 | extract<31:0>(v3194))
  t546 = (v3206 + extract<31:0>(v3115))
  t547 = (v3165 + extract<31:0>(v2893))
  t548 = (v3223 - v3214)
  t549 = extract<63:56>(v3325)
  t550 = extract<55:48>(v3325)
  t551 = extract<47:40>(v3325)
  t552 = extract<39:32>(v3325)
  t553 = extract<31:24>(v3325)
  t554 = extract<23:16>(v3325)
  t555 = extract<15:8>(v3325)
  t556 = extract<63:56>(v3381)
  t557 = extract<55:48>(v3381)
  t558 = extract<47:40>(v3381)
  t559 = extract<39:32>(v3381)
  t560 = extract<31:24>(v3381)
  t561 = extract<23:16>(v3381)
  t562 = extract<15:8>(v3381)
  t563 = (v3550 - v3557)
  t564 = (extract<31:0>(v3582) & extract<31:0>(v3497))
  t565 = extract<63:56>(v3585)
  t566 = extract<55:48>(v3585)
  t567 = extract<47:40>(v3585)
  t568 = extract<39:32>(v3585)
  t569 = extract<31:24>(v3584)
  t570 = extract<23:16>(v3584)
  t571 = extract<15:8>(v3584)
  t572 = extract<63:56>(v3736)
  t573 = extract<55:48>(v3736)
  t574 = extract<47:40>(v3736)
  t575 = extract<39:32>(v3736)
  t576 = extract<31:24>(v3736)
  t577 = extract<23:16>(v3736)
  t578 = extract<15:8>(v3736)
  t579 = extract<63:56>(v3749)
  t580 = extract<55:48>(v3749)
  t581 = extract<47:40>(v3749)
  t582 = extract<39:32>(v3749)
  t583 = extract<31:24>(v3749)
  t584 = extract<23:16>(v3749)
  t585 = extract<15:8>(v3749)
  t586 = extract<63:56>(v3777)
  t587 = extract<55:48>(v3777)
  t588 = extract<47:40>(v3777)
  t589 = extract<39:32>(v3777)
  t590 = extract<31:24>(v3777)
  t591 = extract<23:16>(v3777)
  t592 = extract<15:8>(v3777)
  t593 = extract<63:56>(v3790)
  t594 = extract<55:48>(v3790)
  t595 = extract<47:40>(v3790)
  t596 = extract<39:32>(v3790)
  t597 = extract<31:24>(v3790)
  t598 = extract<23:16>(v3790)
  t599 = extract<15:8>(v3790)
  t600 = extract<63:56>(v3805)
  t601 = extract<55:48>(v3805)
  t602 = extract<47:40>(v3805)
  t603 = extract<39:32>(v3805)
  t604 = extract<31:24>(v3805)
  t605 = extract<23:16>(v3805)
  t606 = extract<15:8>(v3805)
  t607 = extract<63:56>(v3983)
  t608 = extract<55:48>(v3983)
  t609 = extract<47:40>(v3983)
  t610 = extract<39:32>(v3983)
  t611 = extract<31:24>(v3983)
  t612 = extract<23:16>(v3983)
  t613 = extract<15:8>(v3983)
  t614 = extract<31:0>((0x18 + v3762))
  t615 = (v4000 & 0x7ffffff)
  t616 = extract<63:56>(v3762)
  t617 = extract<55:48>(v3762)
  t618 = extract<47:40>(v3762)
  t619 = extract<39:32>(v3762)
  t620 = extract<31:24>(v3762)
  t621 = extract<23:16>(v3762)
  t622 = extract<15:8>(v3762)
  t623 = (v4005 - 0x18)
  t624 = (extract<31:0>(v4026) + extract<31:0>(v4048))
  t625 = (v4050 & 0x7ffffff)
  t626 = (extract<31:0>(v4098) & extract<31:0>(v4048))
  t627 = (v4100 + extract<31:0>(v4077))
  t628 = extract<63:56>(v5849)
  t629 = extract<55:48>(v5849)
  t630 = extract<47:40>(v5849)
  t631 = extract<39:32>(v5849)
  t632 = extract<31:24>(v5849)
  t633 = extract<23:16>(v5849)
  t634 = extract<15:8>(v5849)
  t635 = extract<63:56>(v6343)
  t636 = extract<55:48>(v6343)
  t637 = extract<47:40>(v6343)
  t638 = extract<39:32>(v6343)
  t639 = extract<31:24>(v6343)
  t640 = extract<23:16>(v6343)
  t641 = extract<15:8>(v6343)
  t642 = extract<63:56>(v6818)
  t643 = extract<55:48>(v6818)
  t644 = extract<47:40>(v6818)
  t645 = extract<39:32>(v6818)
  t646 = extract<31:24>(v6818)
  t647 = extract<23:16>(v6818)
  t648 = extract<15:8>(v6818)
  t649 = extract<63:56>(v6853)
  t650 = extract<55:48>(v6853)
  t651 = extract<47:40>(v6853)
  t652 = extract<39:32>(v6853)
  t653 = extract<31:24>(v6853)
  t654 = extract<23:16>(v6853)
  t655 = extract<15:8>(v6853)
  t656 = extract<63:56>(v6868)
  t657 = extract<55:48>(v6868)
  t658 = extract<47:40>(v6868)
  t659 = extract<39:32>(v6868)
  t660 = extract<31:24>(v6868)
  t661 = extract<23:16>(v6868)
  t662 = extract<15:8>(v6868)
  t663 = extract<63:56>(v6887)
  t664 = extract<55:48>(v6887)
  t665 = extract<47:40>(v6887)
  t666 = extract<39:32>(v6887)
  t667 = extract<31:24>(v6887)
  t668 = extract<23:16>(v6887)
  t669 = extract<15:8>(v6887)
  t670 = extract<63:56>(v6906)
  t671 = extract<55:48>(v6906)
  t672 = extract<47:40>(v6906)
  t673 = extract<39:32>(v6906)
  t674 = extract<31:24>(v6906)
  t675 = extract<23:16>(v6906)
  t676 = extract<15:8>(v6906)
  t677 = (v7032 - v7039)
  t678 = (((v6968 == 1) ? 0x1 : 0x0) & 0x1)
  t679 = zext<?>(v7098)
  t680 = (extract<31:0>(v7058) & v7099)
  t681 = extract<63:56>(v7121)
  t682 = extract<55:48>(v7121)
  t683 = extract<47:40>(v7121)
  t684 = extract<39:32>(v7121)
  t685 = extract<31:24>(v7121)
  t686 = extract<23:16>(v7121)
  t687 = extract<15:8>(v7121)
  t688 = extract<63:56>(v7103)
  t689 = extract<55:48>(v7103)
  t690 = extract<47:40>(v7103)
  t691 = extract<39:32>(v7103)
  t692 = extract<31:24>(v7102)
  t693 = extract<23:16>(v7102)
  t694 = extract<15:8>(v7102)
  t695 = extract<63:56>(v7312)
  t696 = extract<55:48>(v7312)
  t697 = extract<47:40>(v7312)
  t698 = extract<39:32>(v7312)
  t699 = extract<31:24>(v7312)
  t700 = extract<23:16>(v7312)
  t701 = extract<15:8>(v7312)
  t702 = extract<63:56>(v7522)
  t703 = extract<55:48>(v7522)
  t704 = extract<47:40>(v7522)
  t705 = extract<39:32>(v7522)
  t706 = extract<63:56>(v7544)
  t707 = extract<55:48>(v7544)
  t708 = extract<47:40>(v7544)
  t709 = extract<39:32>(v7544)
  t710 = extract<31:24>(v7544)
  t711 = extract<23:16>(v7544)
  t712 = extract<15:8>(v7544)
  t713 = extract<31:0>(v7685)
  t714 = (v7693 & extract<31:0>(v7696))
  t715 = (v7698 + v7698)
  t716 = extract<31:0>((v7685 + v7696))
  t717 = (v7715 - v7706)
  t718 = (extract<31:0>(v7731) & extract<31:0>(v7740))
  t719 = extract<31:0>(v7696)
  t720 = (v7755 & 0x3ffffff)
  t721 = (v7715 & 0x3ffffff)
  t722 = (v7720 & 0x3ffffff)
  t723 = extract<31:0>(v7786)
  t724 = (v7793 & 0x3ffffff)
  t725 = (v7760 - v7768)
  t726 = (v7776 - v7768)
  t727 = extract<31:0>((v7806 + v7786))
  t728 = (v7847 + extract<31:0>(v7828))
  t729 = (v7850 - v7747)
  t730 = (v7861 - extract<31:0>(v7845))
  t731 = (extract<31:0>(v7897) & extract<31:0>(v7906))
  t732 = (v7850 & 0x3ffffff)
  t733 = (v7870 & 0x3ffffff)
  t734 = (v7796 - v7923)
  t735 = (extract<31:0>(v7806) + extract<31:0>(v7828))
  t736 = (v7972 & 0x3ffffff)
  t737 = (extract<31:0>(v7995) & extract<31:0>(v7828))
  t738 = (v7997 | extract<31:0>(v7970))
  t739 = (v7931 - v7923)
  t740 = (v7747 + extract<31:0>(v7845))
  t741 = -(v8030)
  t742 = (v8039 & 0x3ffffff)
  t743 = (extract<31:0>(v8062) & extract<31:0>(v7845))
  t744 = (v8064 | extract<31:0>(v8028))
  t745 = (v8072 + v7913)
  t746 = (extract<31:0>(v7948) + extract<31:0>(v7941))
  t747 = (v8089 + v8005)
  t748 = (v8098 - v8080)
  t749 = (0x1421eb4c & extract<31:0>(v7696))
  t750 = (v8171 + v8171)
  t751 = extract<31:0>((v8161 + v7696))
  t752 = (v8188 - v8179)
  t753 = (0xc33f3745 & extract<31:0>(v7786))
  t754 = extract<63:56>(v8223)
  t755 = extract<55:48>(v8223)
  t756 = extract<47:40>(v8223)
  t757 = extract<39:32>(v8223)
  t758 = extract<31:24>(v8223)
  t759 = extract<23:16>(v8223)
  t760 = extract<15:8>(v8223)
  t761 = extract<63:56>(v8252)
  t762 = extract<55:48>(v8252)
  t763 = extract<47:40>(v8252)
  t764 = extract<39:32>(v8252)
  t765 = extract<31:24>(v8252)
  t766 = extract<23:16>(v8252)
  t767 = extract<15:8>(v8252)
  t768 = (v8188 & 0x7ffffff)
  t769 = (v8193 & 0x7ffffff)
  t770 = (0xe19f9ba2 + extract<31:0>(v8296))
  t771 = (0x421eb4c - v8278)
  t772 = (v8286 - v8278)
  t773 = (v8323 + extract<31:0>(v8347))
  t774 = (v8366 - v8211)
  t775 = (v8377 - extract<31:0>(v8364))
  t776 = (extract<31:0>(v8413) & 0x4f8)
  t777 = (v8366 & 0x7ffffff)
  t778 = (v8386 & 0x7ffffff)
  t779 = (0x19f9ba2 - v8437)
  t780 = (extract<31:0>(v8296) + extract<31:0>(v8347))
  t781 = (v8484 & 0x7ffffff)
  t782 = (extract<31:0>(v8507) & extract<31:0>(v8347))
  t783 = (v8509 | extract<31:0>(v8482))
  t784 = (v8445 - v8437)
  t785 = (v8211 + extract<31:0>(v8364))
  t786 = -(v8542)
  t787 = (v8551 & 0x7ffffff)
  t788 = (extract<31:0>(v8574) & extract<31:0>(v8364))
  t789 = (v8576 | extract<31:0>(v8540))
  t790 = (v8584 + v8429)
  t791 = (0x27c + extract<31:0>(v8453))
  t792 = (v8601 + v8517)
  t793 = (v8610 - v8592)
  t794 = extract<63:56>(v8718)
  t795 = extract<55:48>(v8718)
  t796 = extract<47:40>(v8718)
  t797 = extract<39:32>(v8718)
  t798 = extract<31:24>(v8718)
  t799 = extract<23:16>(v8718)
  t800 = extract<15:8>(v8718)
  t801 = extract<63:56>(v8878)
  t802 = extract<55:48>(v8878)
  t803 = extract<47:40>(v8878)
  t804 = extract<39:32>(v8878)
  t805 = extract<31:24>(v8878)
  t806 = extract<23:16>(v8878)
  t807 = extract<15:8>(v8878)
  t808 = extract<31:0>(v8908)
  t809 = (v8926 & 0x7ffffff)
  t810 = (v8956 & 0x7ffffff)
  t811 = extract<31:0>(v8971)
  t812 = (v8973 & 0x7ffffff)
  t813 = extract<31:0>((v8957 + v8971))
  t814 = (v8984 & 0x7ffffff)
  t815 = extract<31:0>(v9003)
  t816 = (v9010 & 0x7ffffff)
  t817 = extract<31:24>(v9013)
  t818 = extract<23:16>(v9013)
  t819 = extract<15:8>(v9013)
  t820 = extract<31:0>(v9028)
  t821 = (v9035 & 0x7ffffff)
  t822 = (v8976 - v8995)
  t823 = extract<31:0>(v9089)
  t824 = (extract<31:0>(v9003) + v9134)
  t825 = (v9143 + v9091)
  t826 = (v9168 & 0x7ffffff)
  t827 = (v9134 & 0x7ffffff)
  t828 = (v9013 - v9228)
  t829 = (0x7ffffff & v9134)
  t830 = (v9134 + v9384)
  t831 = (v9387 & 0x7ffffff)
  t832 = (extract<31:0>(v9410) & v9384)
  t833 = (v9412 | extract<31:0>(v9358))
  t834 = extract<63:56>(v9445)
  t835 = extract<55:48>(v9445)
  t836 = extract<47:40>(v9445)
  t837 = extract<39:32>(v9445)
  t838 = extract<31:24>(v9445)
  t839 = extract<23:16>(v9445)
  t840 = extract<15:8>(v9445)
  t841 = extract<63:56>(v9458)
  t842 = extract<55:48>(v9458)
  t843 = extract<47:40>(v9458)
  t844 = extract<39:32>(v9458)
  t845 = extract<31:24>(v9458)
  t846 = extract<23:16>(v9458)
  t847 = extract<15:8>(v9458)
  t848 = extract<63:56>(v9471)
  t849 = extract<55:48>(v9471)
  t850 = extract<47:40>(v9471)
  t851 = extract<39:32>(v9471)
  t852 = extract<31:24>(v9471)
  t853 = extract<23:16>(v9471)
  t854 = extract<15:8>(v9471)
  t855 = extract<63:56>(v9484)
  t856 = extract<55:48>(v9484)
  t857 = extract<47:40>(v9484)
  t858 = extract<39:32>(v9484)
  t859 = extract<31:24>(v9484)
  t860 = extract<23:16>(v9484)
  t861 = extract<15:8>(v9484)
  t862 = (extract<31:0>(v9263) + extract<31:0>(v9256))
  t863 = (v9553 + v9420)
  t864 = extract<63:56>(v9661)
  t865 = extract<55:48>(v9661)
  t866 = extract<47:40>(v9661)
  t867 = extract<39:32>(v9661)
  t868 = extract<63:56>(v9683)
  t869 = extract<55:48>(v9683)
  t870 = extract<47:40>(v9683)
  t871 = extract<39:32>(v9683)
  t872 = extract<31:24>(v9683)
  t873 = extract<23:16>(v9683)
  t874 = extract<15:8>(v9683)
  t875 = extract<63:56>(v10058)
  t876 = extract<55:48>(v10058)
  t877 = extract<47:40>(v10058)
  t878 = extract<39:32>(v10058)
  t879 = extract<31:24>(v10058)
  t880 = extract<23:16>(v10058)
  t881 = extract<15:8>(v10058)
  t882 = extract<63:56>(v10432)
  t883 = extract<55:48>(v10432)
  t884 = extract<47:40>(v10432)
  t885 = extract<39:32>(v10432)
  t886 = extract<31:24>(v10432)
  t887 = extract<23:16>(v10432)
  t888 = extract<15:8>(v10432)
  t889 = extract<63:56>(v10493)
  t890 = extract<55:48>(v10493)
  t891 = extract<47:40>(v10493)
  t892 = extract<39:32>(v10493)
  t893 = extract<31:24>(v10493)
  t894 = extract<23:16>(v10493)
  t895 = extract<15:8>(v10493)
  t896 = extract<63:56>(v10672)
  t897 = extract<55:48>(v10672)
  t898 = extract<47:40>(v10672)
  t899 = extract<39:32>(v10672)
  t900 = extract<31:24>(v10672)
  t901 = extract<23:16>(v10672)
  t902 = extract<15:8>(v10672)
  t903 = extract<63:56>(v10630)
  t904 = extract<55:48>(v10630)
  t905 = extract<47:40>(v10630)
  t906 = extract<39:32>(v10630)
  t907 = extract<31:24>(v10630)
  t908 = extract<23:16>(v10630)
  t909 = extract<15:8>(v10630)
  t910 = extract<63:56>(v10664)
  t911 = extract<55:48>(v10664)
  t912 = extract<47:40>(v10664)
  t913 = extract<39:32>(v10664)
  t914 = extract<31:24>(v10664)
  t915 = extract<23:16>(v10664)
  t916 = extract<15:8>(v10664)
  t917 = (v10822 & v10807)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fe246f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1801d61e6: mov rbp, rsp
    rbp = v2770;

    // 0x1801d61f0: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1801d61f5: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x1801d6200: mov ebx, ecx
    rbx = t1;

    // 0x1801d6202: and ebx, r15d
    rbx = t2;

    // 0x1801d6205: lea eax, [rcx + 8]
    rax = t3;

    // 0x1801d6208: and eax, r15d
    rax = t4;

    // 0x1801d620b: mov rdi, rcx
    rdi = v2792;

    // 0x1801d620e: mov r9, rcx
    r9 = v2792;

    // 0x1801d6211: shr rdi, 0x1a
    rdi = t5;

    // 0x1801d6215: mov esi, edi
    rsi = t6;

    // 0x1801d6217: and esi, r15d
    rsi = t7;

    // 0x1801d621f: setb dl
    rdx = t8;

    // 0x1801d6222: lea r8d, [rdx + rdi]
    r8 = t9;

    // 0x1801d6226: mov rcx, r8
    rcx = v2860;

    // 0x1801d6229: shl rcx, 0x1a
    rcx = t10;

    // 0x1801d622d: or rax, rcx
    rax = t11;

    // 0x1801d6230: mov rcx, r9
    rcx = v2822;

    // 0x1801d6233: mov r13, r9
    r13 = v2822;

    // 0x1801d623a: shr rcx, 0x34
    rcx = t12;

    // 0x1801d6248: sete r9b
    r9 = t13;

    // 0x1801d624c: and r9d, edx
    r9 = t14;

    // 0x1801d624f: add r9d, ecx
    r9 = t15;

    // 0x1801d6252: shl r9, 0x34
    r9 = t16;

    // 0x1801d6260: and rax, rdx
    rax = t17;

    // 0x1801d6263: or rax, r9
    rax = t18;

    // 0x1801d626d: sub rdx, rax
    rdx = t19;

    // 0x1801d6270: mov r9, r10
    r9 = v2794;

    // 0x1801d6273: sub r13d, r9d
    r13 = t20;

    // 0x1801d6276: mov r8d, r9d
    r8 = t21;

    // 0x1801d6279: neg r8d
    r8 = t22;

    // 0x1801d627c: and r13d, r15d
    r13 = t23;

    // 0x1801d627f: mov r14, r10
    r14 = v2794;

    // 0x1801d6286: shr r10, 0x1a
    r10 = t24;

    // 0x1801d6294: setne r9b
    r9 = t25;

    // 0x1801d629e: seta r8b
    r8 = t26;

    // 0x1801d62a2: add r10d, r9d
    r10 = t27;

    // 0x1801d62a5: mov ebx, r8d
    rbx = t28;

    // 0x1801d62a8: sub ebx, r10d
    rbx = t29;

    // 0x1801d62ab: add edi, ebx
    rdi = t30;

    // 0x1801d62ad: mov r11d, edi
    r11 = t30;

    // 0x1801d62b0: shl rdi, 0x1a
    rdi = t31;

    // 0x1801d62b4: or r13, rdi
    r13 = t32;

    // 0x1801d62b7: neg r10d
    r10 = t33;

    // 0x1801d62ba: and r11d, r15d
    r11 = t34;

    // 0x1801d62bd: mov rdi, r14
    rdi = v2997;

    // 0x1801d62c0: shr rdi, 0x34
    rdi = t35;

    // 0x1801d62c4: mov r14, r12
    r14 = v2673;

    // 0x1801d62cd: seta r12b
    r12 = t36;

    // 0x1801d62d9: sete sil
    rsi = t37;

    // 0x1801d62dd: and esi, r8d
    rsi = t38;

    // 0x1801d62e0: or esi, r12d
    rsi = t39;

    // 0x1801d62ef: setne bl
    rbx = t40;

    // 0x1801d62f2: sete r8b
    r8 = t41;

    // 0x1801d62f6: and r8d, r9d
    r8 = t42;

    // 0x1801d62f9: or r8d, ebx
    r8 = t43;

    // 0x1801d62fc: add r8d, edi
    r8 = t44;

    // 0x1801d62ff: add esi, ecx
    rsi = t45;

    // 0x1801d6301: sub esi, r8d
    rsi = t46;

    // 0x1801d6304: shl rsi, 0x34
    rsi = t47;

    // 0x1801d6308: mov rcx, r13
    rcx = v3089;

    // 0x1801d6315: and rcx, r10
    rcx = t48;

    // 0x1801d6318: or rcx, rsi
    rcx = t49;

    // 0x1801d6325: mov rdi, rcx
    rdi = v3259;

    // 0x1801d6328: mov r8, rcx
    r8 = v3259;

    // 0x1801d632b: xor rdi, rsi
    rdi = t50;

    // 0x1801d632e: imul rdi, rsi
    rdi = t51;

    // 0x1801d6332: mov rcx, rdi
    rcx = v3279;

    // 0x1801d6335: shr rcx, 0x3c
    rcx = t52;

    // 0x1801d6339: mov r9, rdi
    r9 = v3279;

    // 0x1801d633c: shr r9, 0x20
    r9 = t53;

    // 0x1801d6340: shr r9, cl
    r9 = t54;

    // 0x1801d6343: xor r9, rdi
    r9 = t55;

    // 0x1801d6346: imul r9, rsi
    r9 = t56;

    // 0x1801d634a: mov r11, r9
    r11 = v3315;

    // 0x1801d6357: mov rdi, r8
    rdi = v3270;

    // 0x1801d635a: mov r9, r8
    r9 = v3270;

    // 0x1801d635d: xor rdi, rsi
    rdi = t57;

    // 0x1801d6360: imul rdi, rsi
    rdi = t58;

    // 0x1801d6364: mov rcx, rdi
    rcx = v3334;

    // 0x1801d6367: shr rcx, 0x3c
    rcx = t59;

    // 0x1801d636b: mov r8, rdi
    r8 = v3334;

    // 0x1801d636e: shr r8, 0x20
    r8 = t60;

    // 0x1801d6372: shr r8, cl
    r8 = t61;

    // 0x1801d6375: xor r8, rdi
    r8 = t62;

    // 0x1801d6378: imul r8, rsi
    r8 = t63;

    // 0x1801d637c: xor r8, r11
    r8 = t64;

    // 0x1801d637f: mov rbx, r11
    rbx = v3319;

    // 0x1801d638c: xor rdi, r8
    rdi = t65;

    // 0x1801d6399: mov r8, r9
    r8 = v3325;

    // 0x1801d639c: mov r11, r9
    r11 = v3325;

    // 0x1801d63a3: xor r8, rsi
    r8 = t66;

    // 0x1801d63a6: imul r8, rsi
    r8 = t67;

    // 0x1801d63aa: mov rcx, r8
    rcx = v3416;

    // 0x1801d63ad: shr rcx, 0x3c
    rcx = t68;

    // 0x1801d63b1: mov r9, r8
    r9 = v3416;

    // 0x1801d63b4: shr r9, 0x20
    r9 = t69;

    // 0x1801d63b8: shr r9, cl
    r9 = t70;

    // 0x1801d63bb: xor r9, r8
    r9 = t71;

    // 0x1801d63be: imul r9, rsi
    r9 = t72;

    // 0x1801d63c2: xor r9, rbx
    r9 = t73;

    // 0x1801d63d3: xor rcx, r9
    rcx = t74;

    // 0x1801d63d8: or rcx, rdi
    rcx = t75;

    // 0x1801d63db: sete sil
    rsi = t76;

    // 0x1801d63e9: mov r8, r11
    r8 = v3396;

    // 0x1801d63ec: xor r8, rdi
    r8 = t77;

    // 0x1801d63ef: imul r8, rdi
    r8 = t78;

    // 0x1801d63f3: mov rcx, r8
    rcx = v3510;

    // 0x1801d63f6: shr rcx, 0x3c
    rcx = t79;

    // 0x1801d63fa: mov r9, r8
    r9 = v3510;

    // 0x1801d63fd: shr r9, 0x20
    r9 = t80;

    // 0x1801d6401: shr r9, cl
    r9 = t81;

    // 0x1801d6404: xor r9, r8
    r9 = t82;

    // 0x1801d6407: imul r9, rdi
    r9 = t83;

    // 0x1801d640b: xor r9, rbx
    r9 = t84;

    // 0x1801d641b: mov rdi, qword ptr [r14 + 0x198]
    rdi = v2731;

    // 0x1801d642b: sete cl
    rcx = t85;

    // 0x1801d642e: and ecx, esi
    rcx = t86;

    // 0x1801d6430: imul rdx, rcx
    rdx = t87;

    // 0x1801d6434: mov rsi, rcx
    rsi = v3585;

    // 0x1801d6472: sub rcx, rax
    rcx = t88;

    // 0x1801d6475: add rax, rdx
    rax = t89;

    // 0x1801d6478: sub rcx, rdx
    rcx = t90;

    // 0x1801d647b: imul rcx, r8
    rcx = v3687;

    // 0x1801d6486: mov rdx, qword ptr [r14]
    rdx = v2710;

    // 0x1801d6490: mov rdx, qword ptr [r14 + 0x50]
    rdx = v2234;

    // 0x1801d649b: mov rdx, qword ptr [r14 + 0x80]
    rdx = v2049;

    // 0x1801d64a6: mov rdx, qword ptr [r14 + 0xa0]
    rdx = v2055;

    // 0x1801d64b1: mov r9, qword ptr [r14 + 0xb8]
    r9 = v2054;

    // 0x1801d64b8: mov rdx, qword ptr [r14 + 0xc0]
    rdx = v2398;

    // 0x1801d64c3: mov rdx, qword ptr [r14 + 0x120]
    rdx = v2058;

    // 0x1801d64ce: mov rdx, qword ptr [r14 + 0x138]
    rdx = v2053;

    // 0x1801d64dc: mov r8, qword ptr [r14 + 0x170]
    r8 = v2411;

    // 0x1801d64e3: mov rdx, qword ptr [r14 + 0x178]
    rdx = v2057;

    // 0x1801d6513: mov rcx, rdx
    rcx = v3831;

    // 0x1801d6516: mov rdi, rdx
    rdi = v3831;

    // 0x1801d6534: or r15, rcx
    r15 = v3846;

    // 0x1801d6539: mov rcx, rdi
    rcx = v3855;

    // 0x1801d6550: or r15, rax
    r15 = v3957;

    // 0x1801d655a: mov rax, r13
    rax = v3971;

    // 0x1801d6560: imul rax, rsi
    rax = t91;

    // 0x1801d6564: mov rdi, rax
    rdi = v3983;

    // 0x1801d656b: lea r14d, [r9 + 0x18]
    r14 = t92;

    // 0x1801d6574: and r14d, eax
    r14 = t93;

    // 0x1801d6577: mov rax, r9
    rax = v3762;

    // 0x1801d657e: shr rax, 0x1b
    rax = t94;

    // 0x1801d6588: setb cl
    rcx = t95;

    // 0x1801d658b: add eax, ecx
    rax = t96;

    // 0x1801d658d: mov rdx, rax
    rdx = v4051;

    // 0x1801d6590: shl rdx, 0x1b
    rdx = t97;

    // 0x1801d6594: or r14, rdx
    r14 = t98;

    // 0x1801d6597: mov rdx, r9
    rdx = v3762;

    // 0x1801d659a: shr rdx, 0x36
    rdx = t99;

    // 0x1801d65a5: sete sil
    rsi = t100;

    // 0x1801d65a9: and esi, ecx
    rsi = t101;

    // 0x1801d65ab: add esi, edx
    rsi = t102;

    // 0x1801d65ad: shl rsi, 0x36
    rsi = t103;

    // 0x1801d65bb: and r14, rax
    r14 = t104;

    // 0x1801d65be: or r14, rsi
    r14 = t105;

    // 0x1801d65c6: mov rsi, r8
    rsi = v3803;

    // 0x1801d65c9: mov rcx, r8
    rcx = v3803;

    // 0x1801d65cf: mov rax, r8
    rax = v3803;

    // 0x1801d65e0: mov rdx, rcx
    rdx = v4146;

    // 0x1801d65e7: sub rdx, rcx
    rdx = v4182;

    // 0x1801d65f5: add rsi, rdx
    rsi = v4189;

    // 0x1801d65ff: add rsi, rdx
    rsi = v4216;

    // 0x1801d6609: mov rdx, rax
    rdx = v4228;

    // 0x1801d6610: add rax, rsi
    rax = v4220;

    // 0x1801d661a: mov r10, rbx
    r10 = v4249;

    // 0x1801d6621: add rbx, rax
    rbx = v4241;

    // 0x1801d6624: sub r13, r14
    r13 = t106;

    // 0x1801d6627: sub r14, r15
    r14 = t107;

    // 0x1801d662a: sub r14, rdi
    r14 = t108;

    // 0x1801d6638: add rdx, rax
    rdx = v4294;

    // 0x1801d663f: add r10, rdx
    r10 = v4305;

    // 0x1801d6662: mov r8, r11
    r8 = v4369;

    // 0x1801d6669: or r8, rdi
    r8 = v4337;

    // 0x1801d6676: mov r12, r8
    r12 = v4386;

    // 0x1801d6679: xor r12, rax
    r12 = v4393;

    // 0x1801d6680: mov rcx, r12
    rcx = v4404;

    // 0x1801d6687: mov rdx, r12
    rdx = v4404;

    // 0x1801d66a2: mov rbx, r8
    rbx = v4386;

    // 0x1801d66a5: xor rbx, rax
    rbx = v4444;

    // 0x1801d66ac: mov rcx, rbx
    rcx = v4455;

    // 0x1801d66b3: mov r12, rbx
    r12 = v4455;

    // 0x1801d66d1: mov r9, r8
    r9 = v4386;

    // 0x1801d66d4: xor r9, rbx
    r9 = v4502;

    // 0x1801d66db: mov rcx, r9
    rcx = v4513;

    // 0x1801d66e2: mov rax, r9
    rax = v4513;

    // 0x1801d670d: xor r8, rdx
    r8 = v4569;

    // 0x1801d6714: mov rcx, r8
    rcx = v4578;

    // 0x1801d671b: mov r9, r8
    r9 = v4578;

    // 0x1801d6752: mov rax, rdi
    rax = v4337;

    // 0x1801d677d: mov rdx, r10
    rdx = v4320;

    // 0x1801d679f: mov rax, qword ptr [rbp - 0x30]
    rax = v3983;

    // 0x1801d67a3: lea rax, [rax + r15]
    rax = t109;

    // 0x1801d67da: mov r15, rcx
    r15 = v4891;

    // 0x1801d67e1: add r13, r14
    r13 = v4286;

    // 0x1801d67e4: mov r12, qword ptr [rbp - 0x18]
    r12 = v3656;

    // 0x1801d67e8: imul r13, r12
    r13 = v4910;

    // 0x1801d686d: mov r11, r14
    r11 = v5091;

    // 0x1801d6870: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3762;

    // 0x1801d6874: sub r11, rbx
    r11 = t110;

    // 0x1801d687e: sub rbx, r10
    rbx = t111;

    // 0x1801d68ac: mov rsi, rcx
    rsi = v5188;

    // 0x1801d68af: mov rdi, rcx
    rdi = v5188;

    // 0x1801d68b2: xor rsi, rdx
    rsi = v5195;

    // 0x1801d68b9: mov rcx, rsi
    rcx = v5208;

    // 0x1801d68c0: mov rax, rsi
    rax = v5208;

    // 0x1801d68db: mov rsi, rdi
    rsi = v5199;

    // 0x1801d68de: xor rsi, rdx
    rsi = v5248;

    // 0x1801d68e5: mov rcx, rsi
    rcx = v5259;

    // 0x1801d68ec: mov r13, rsi
    r13 = v5259;

    // 0x1801d68f3: shr r13, cl
    r13 = v5274;

    // 0x1801d6917: mov rsi, rdi
    rsi = v5199;

    // 0x1801d691a: mov r8, rdi
    r8 = v5199;

    // 0x1801d6921: xor rsi, rax
    rsi = v5315;

    // 0x1801d6928: mov rcx, rsi
    rcx = v5339;

    // 0x1801d692f: mov rdi, rsi
    rdi = v5339;

    // 0x1801d6962: mov rsi, r8
    rsi = v5319;

    // 0x1801d6965: xor rsi, rdx
    rsi = v5411;

    // 0x1801d696c: mov rcx, rsi
    rcx = v5422;

    // 0x1801d6973: mov rdi, rsi
    rdi = v5422;

    // 0x1801d69a2: mov rax, rcx
    rax = v5483;

    // 0x1801d69a5: or rax, r15
    rax = v4897;

    // 0x1801d69ac: add r11, rbx
    r11 = v5107;

    // 0x1801d69b9: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3567;

    // 0x1801d69c0: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3723;

    // 0x1801d69ca: mov rcx, r14
    rcx = v5535;

    // 0x1801d69dd: mov rcx, rdi
    rcx = v5533;

    // 0x1801d69e3: mov r15, r10
    r15 = v5105;

    // 0x1801d69fa: add r10, rsi
    r10 = v5585;

    // 0x1801d6a0a: mov rsi, r14
    rsi = v5535;

    // 0x1801d6a31: add rdi, r8
    rdi = v5644;

    // 0x1801d6a65: add r8, rsi
    r8 = v5701;

    // 0x1801d6a75: mov r14, rbx
    r14 = v5524;

    // 0x1801d6a78: mov rsi, qword ptr [rbp - 8]
    rsi = v3764;

    // 0x1801d6a9e: mov rax, rsi
    rax = v5732;

    // 0x1801d6ab4: add rsi, rbx
    rsi = v5794;

    // 0x1801d6ad1: imul r11, r12
    r11 = v5514;

    // 0x1801d6ad5: imul r10, r12
    r10 = v5597;

    // 0x1801d6ad9: imul rdi, r12
    rdi = v5656;

    // 0x1801d6add: imul r8, r12
    r8 = v5713;

    // 0x1801d6ae1: imul rsi, r12
    rsi = v5802;

    // 0x1801d6ae5: xor rcx, qword ptr [rbp - 0x60]
    rcx = t112;

    // 0x1801d6af2: mov rax, qword ptr [rbp - 0xc8]
    rax = v3803;

    // 0x1801d6b39: mov r14, rax
    r14 = v5975;

    // 0x1801d6b3c: xor r14, r9
    r14 = v5982;

    // 0x1801d6b43: mov rcx, r14
    rcx = v5993;

    // 0x1801d6b4a: mov rdx, r14
    rdx = v5993;

    // 0x1801d6b65: mov r14, rax
    r14 = v5975;

    // 0x1801d6b68: xor r14, r9
    r14 = v6033;

    // 0x1801d6b6f: mov rcx, r14
    rcx = v6044;

    // 0x1801d6b76: mov r15, r14
    r15 = v6044;

    // 0x1801d6ba1: mov r15, rax
    r15 = v5975;

    // 0x1801d6ba4: xor r15, r9
    r15 = v6100;

    // 0x1801d6bab: mov rcx, r15
    rcx = v6111;

    // 0x1801d6bb2: mov r12, r15
    r12 = v6111;

    // 0x1801d6bd6: or rcx, r14
    rcx = v6093;

    // 0x1801d6be7: mov r15, rax
    r15 = v5975;

    // 0x1801d6bea: xor r15, r14
    r15 = v6183;

    // 0x1801d6bf1: mov rcx, r15
    rcx = v6194;

    // 0x1801d6bf8: mov r12, r15
    r12 = v6194;

    // 0x1801d6c3a: mov r10, rbx
    r10 = v6258;

    // 0x1801d6c56: xor rax, rdi
    rax = v6305;

    // 0x1801d6c5d: mov rcx, rax
    rcx = v6314;

    // 0x1801d6c64: mov r8, rax
    r8 = v6314;

    // 0x1801d6c6b: shr r8, cl
    r8 = v6329;

    // 0x1801d6c6e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5849;

    // 0x1801d6c91: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3325;

    // 0x1801d6c95: xor rsi, rax
    rsi = t113;

    // 0x1801d6c98: imul rsi, rax
    rsi = t114;

    // 0x1801d6c9c: mov rcx, rsi
    rcx = v6396;

    // 0x1801d6c9f: shr rcx, 0x3c
    rcx = t115;

    // 0x1801d6ca3: mov rdi, rsi
    rdi = v6396;

    // 0x1801d6ca6: shr rdi, 0x20
    rdi = t116;

    // 0x1801d6caa: shr rdi, cl
    rdi = t117;

    // 0x1801d6cb7: xor rdi, rsi
    rdi = t118;

    // 0x1801d6cba: imul rdi, rax
    rdi = t119;

    // 0x1801d6cbe: xor rdi, qword ptr [rbp - 0x20]
    rdi = t120;

    // 0x1801d6ccf: imul rax, r14
    rax = v6463;

    // 0x1801d6cd3: sub rdi, rax
    rdi = t121;

    // 0x1801d6ce0: add r8, rdi
    r8 = t122;

    // 0x1801d6ce3: mov r12, qword ptr [rbp - 0x70]
    r12 = v3585;

    // 0x1801d6ce7: imul r8, r12
    r8 = t123;

    // 0x1801d6ceb: add r8, rax
    r8 = t124;

    // 0x1801d6cf8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5199;

    // 0x1801d6cfc: xor rdx, rax
    rdx = v6507;

    // 0x1801d6d03: mov rcx, rdx
    rcx = v6518;

    // 0x1801d6d0a: mov r9, rdx
    r9 = v6518;

    // 0x1801d6d1e: mov rax, qword ptr [rbp - 0x80]
    rax = v3567;

    // 0x1801d6d22: mov r13, qword ptr [rbp - 0x18]
    r13 = v3656;

    // 0x1801d6d37: sub rsi, r8
    rsi = t125;

    // 0x1801d6d3a: imul rsi, rax
    rsi = v6589;

    // 0x1801d6d3e: sub r9, r8
    r9 = t126;

    // 0x1801d6d41: sub r9, rsi
    r9 = t127;

    // 0x1801d6d4e: add rdi, r9
    rdi = t128;

    // 0x1801d6d5b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3805;

    // 0x1801d6d62: mov rdx, r10
    rdx = v6629;

    // 0x1801d6d65: xor rdx, rax
    rdx = t129;

    // 0x1801d6d68: imul rdx, rax
    rdx = t130;

    // 0x1801d6d6c: mov rcx, rdx
    rcx = v6640;

    // 0x1801d6d6f: shr rcx, 0x3c
    rcx = t131;

    // 0x1801d6d73: mov r11, rdx
    r11 = v6640;

    // 0x1801d6d76: shr r11, 0x20
    r11 = t132;

    // 0x1801d6d7a: shr r11, cl
    r11 = t133;

    // 0x1801d6d87: mov r14, r10
    r14 = v6629;

    // 0x1801d6d8a: xor r14, r9
    r14 = t134;

    // 0x1801d6d8d: imul r14, r9
    r14 = t135;

    // 0x1801d6d91: mov rcx, r14
    rcx = v6680;

    // 0x1801d6d94: shr rcx, 0x3c
    rcx = t136;

    // 0x1801d6d98: mov r15, r14
    r15 = v6680;

    // 0x1801d6d9b: shr r15, 0x20
    r15 = t137;

    // 0x1801d6d9f: shr r15, cl
    r15 = t138;

    // 0x1801d6da2: xor r11, rdx
    r11 = t139;

    // 0x1801d6da5: imul r11, rax
    r11 = t140;

    // 0x1801d6da9: xor r15, r14
    r15 = t141;

    // 0x1801d6dac: imul r15, r9
    r15 = t142;

    // 0x1801d6db0: xor r15, r11
    r15 = t143;

    // 0x1801d6dbd: xor rdx, r15
    rdx = t144;

    // 0x1801d6dca: mov r9, r10
    r9 = v6629;

    // 0x1801d6dcd: xor r9, rax
    r9 = t145;

    // 0x1801d6dd0: imul r9, rax
    r9 = t146;

    // 0x1801d6dd4: mov rcx, r9
    rcx = v6758;

    // 0x1801d6dd7: shr rcx, 0x3c
    rcx = t147;

    // 0x1801d6ddb: mov r14, r9
    r14 = v6758;

    // 0x1801d6dde: shr r14, 0x20
    r14 = t148;

    // 0x1801d6de2: shr r14, cl
    r14 = t149;

    // 0x1801d6de5: xor r14, r9
    r14 = t150;

    // 0x1801d6de8: imul r14, rax
    r14 = t151;

    // 0x1801d6dec: xor r14, r11
    r14 = t152;

    // 0x1801d6df9: xor rcx, r14
    rcx = t153;

    // 0x1801d6dfc: mov r15, qword ptr [rbp - 0xc0]
    r15 = v6356;

    // 0x1801d6e03: mov r9, qword ptr [rbp - 0x50]
    r9 = v3736;

    // 0x1801d6e07: imul r15, r9
    r15 = v6816;

    // 0x1801d6e1c: imul r14, r9
    r14 = t154;

    // 0x1801d6e2a: imul rax, r15
    rax = t155;

    // 0x1801d6e2e: add r14, rax
    r14 = t156;

    // 0x1801d6e31: imul r14, r12
    r14 = t157;

    // 0x1801d6e3c: sub rax, r14
    rax = t158;

    // 0x1801d6e46: sub rax, r9
    rax = t159;

    // 0x1801d6e50: add rbx, rax
    rbx = v6887;

    // 0x1801d6e5a: mov rax, qword ptr [rbp - 0x10]
    rax = v5483;

    // 0x1801d6e69: mov rax, qword ptr [rbp - 0x88]
    rax = v3710;

    // 0x1801d6e70: lea r14, [r8 + rax]
    r14 = t160;

    // 0x1801d6e74: lea rbx, [rsi + rdi]
    rbx = v6597;

    // 0x1801d6e78: add r14, rbx
    r14 = t161;

    // 0x1801d6e7b: or rcx, rdx
    rcx = t162;

    // 0x1801d6e7e: sete dl
    rdx = t163;

    // 0x1801d6e8b: mov r15, r10
    r15 = v6629;

    // 0x1801d6e8e: mov rax, r10
    rax = v6629;

    // 0x1801d6e91: xor r15, r9
    r15 = t164;

    // 0x1801d6e94: imul r15, r9
    r15 = t165;

    // 0x1801d6e98: mov rcx, r15
    rcx = v6985;

    // 0x1801d6e9b: shr rcx, 0x3c
    rcx = t166;

    // 0x1801d6e9f: mov r12, r15
    r12 = v6985;

    // 0x1801d6ea2: shr r12, 0x20
    r12 = t167;

    // 0x1801d6ea6: shr r12, cl
    r12 = t168;

    // 0x1801d6ea9: xor r12, r15
    r12 = t169;

    // 0x1801d6eac: imul r12, r9
    r12 = t170;

    // 0x1801d6eb0: and dl, r13b
    rdx = t171;

    // 0x1801d6eb3: xor r12, r11
    r12 = t172;

    // 0x1801d6ec6: sete r9b
    r9 = t173;

    // 0x1801d6eca: mov r10, r9
    r10 = v7056;

    // 0x1801d6ed7: xor rax, r9
    rax = t174;

    // 0x1801d6eda: imul rax, r9
    rax = t175;

    // 0x1801d6ede: mov rcx, rax
    rcx = v7069;

    // 0x1801d6ee1: shr rcx, 0x3c
    rcx = t176;

    // 0x1801d6ee5: mov r12, rax
    r12 = v7069;

    // 0x1801d6ee8: shr r12, 0x20
    r12 = t177;

    // 0x1801d6eec: shr r12, cl
    r12 = t178;

    // 0x1801d6eef: movzx ecx, dl
    rcx = t179;

    // 0x1801d6ef2: and r10d, ecx
    r10 = t180;

    // 0x1801d6ef5: xor r12, rax
    r12 = t181;

    // 0x1801d6ef8: imul r12, r9
    r12 = t182;

    // 0x1801d6efc: xor r12, r11
    r12 = t183;

    // 0x1801d6f06: mov rcx, r12
    rcx = v7121;

    // 0x1801d6f09: sub rcx, r8
    rcx = t184;

    // 0x1801d6f0c: sub rcx, rsi
    rcx = t185;

    // 0x1801d6f0f: sub rcx, rdi
    rcx = v7149;

    // 0x1801d6f1c: add rdx, rcx
    rdx = t186;

    // 0x1801d6f1f: mov rax, qword ptr [rbp - 0x58]
    rax = v4891;

    // 0x1801d6f26: add r8, rbx
    r8 = t187;

    // 0x1801d6f29: imul rdx, r10
    rdx = t188;

    // 0x1801d6f34: add r14, rdx
    r14 = t189;

    // 0x1801d6f37: add r8, rdx
    r8 = t190;

    // 0x1801d6f3d: neg r8
    r8 = t191;

    // 0x1801d6f4a: add rax, r8
    rax = t192;

    // 0x1801d6f4d: add rax, 0x65314
    rax = t193;

    // 0x1801d6f57: mov r9, rcx
    r9 = v7223;

    // 0x1801d6f61: mov r8, rax
    r8 = v7251;

    // 0x1801d6f6e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5199;

    // 0x1801d6f72: mov rsi, rdi
    rsi = v7272;

    // 0x1801d6f75: xor rsi, rdx
    rsi = v7270;

    // 0x1801d6f7c: mov rcx, rsi
    rcx = v7283;

    // 0x1801d6f83: mov rax, rsi
    rax = v7283;

    // 0x1801d6f8d: add r8, r14
    r8 = v7207;

    // 0x1801d6fa5: mov rsi, rdi
    rsi = v7272;

    // 0x1801d6fa8: xor rsi, rdx
    rsi = v7342;

    // 0x1801d6faf: mov rcx, rsi
    rcx = v7353;

    // 0x1801d6fb6: mov rdi, rsi
    rdi = v7353;

    // 0x1801d6fce: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2822;

    // 0x1801d6fd2: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3831;

    // 0x1801d6fd9: sub rdx, rsi
    rdx = v7411;

    // 0x1801d6fdc: mov rax, qword ptr [rbp - 0x70]
    rax = v3585;

    // 0x1801d6fe0: imul rax, rdx
    rax = t194;

    // 0x1801d6fe4: add rsi, rax
    rsi = v7425;

    // 0x1801d6fe7: mov r8, qword ptr [rbp - 0x28]
    r8 = v5849;

    // 0x1801d6feb: sub r8, rsi
    r8 = t195;

    // 0x1801d6fee: imul r8, qword ptr [rbp - 0x20]
    r8 = v7439;

    // 0x1801d7000: add rsi, r8
    rsi = t196;

    // 0x1801d7003: sub rcx, rsi
    rcx = t197;

    // 0x1801d7010: add rdi, rcx
    rdi = t198;

    // 0x1801d7013: add r8, rax
    r8 = t199;

    // 0x1801d7016: sub rdx, r8
    rdx = t200;

    // 0x1801d701e: sub rdx, rdi
    rdx = v7494;

    // 0x1801d7021: add rdi, rsi
    rdi = v7460;

    // 0x1801d7024: or r9, r10
    r9 = v7103;

    // 0x1801d702b: imul rdx, r9
    rdx = t201;

    // 0x1801d702f: add rdi, rdx
    rdi = t202;

    // 0x1801d7040: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3325;

    // 0x1801d7044: mov rdx, rdi
    rdx = v7565;

    // 0x1801d7047: xor rdx, rax
    rdx = t203;

    // 0x1801d704a: imul rdx, rax
    rdx = t204;

    // 0x1801d704e: mov rcx, rdx
    rcx = v7576;

    // 0x1801d7051: shr rcx, 0x3c
    rcx = t205;

    // 0x1801d7055: mov rsi, rdx
    rsi = v7576;

    // 0x1801d7058: shr rsi, 0x20
    rsi = t206;

    // 0x1801d705c: shr rsi, cl
    rsi = t207;

    // 0x1801d705f: xor rsi, rdx
    rsi = t208;

    // 0x1801d7062: imul rsi, rax
    rsi = t209;

    // 0x1801d7070: mov rdx, rdi
    rdx = v7565;

    // 0x1801d7073: xor rdx, rax
    rdx = t210;

    // 0x1801d7076: imul rdx, rax
    rdx = t211;

    // 0x1801d707a: mov rcx, rdx
    rcx = v7627;

    // 0x1801d707d: mov rdi, rdx
    rdi = v7627;

    // 0x1801d7080: shr rcx, 0x3c
    rcx = t212;

    // 0x1801d7084: shr rdx, 0x20
    rdx = t213;

    // 0x1801d7088: shr rdx, cl
    rdx = t214;

    // 0x1801d708b: xor rdx, rdi
    rdx = t215;

    // 0x1801d708e: imul rdx, rax
    rdx = t216;

    // 0x1801d7092: xor rdx, rsi
    rdx = t217;

    // 0x1801d709f: xor rcx, rdx
    rcx = t218;

    // 0x1801d70ac: add rax, rcx
    rax = t219;

    // 0x1801d70af: mov ecx, eax
    rcx = t220;

    // 0x1801d70b1: mov r13, qword ptr [rbp - 0x60]
    r13 = v3777;

    // 0x1801d70b5: and ecx, r13d
    rcx = t221;

    // 0x1801d70b8: add ecx, ecx
    rcx = t222;

    // 0x1801d70ba: lea r12d, [rax + r13]
    r12 = t223;

    // 0x1801d70be: mov r8d, r12d
    r8 = t223;

    // 0x1801d70c1: sub r12d, ecx
    r12 = t224;

    // 0x1801d70c4: mov rcx, r13
    rcx = v7696;

    // 0x1801d70c7: shr rcx, 0x19
    rcx = t225;

    // 0x1801d70cb: mov rdx, rax
    rdx = v7685;

    // 0x1801d70ce: shr rdx, 0x19
    rdx = t226;

    // 0x1801d70d2: and ecx, edx
    rcx = t227;

    // 0x1801d70d4: mov edx, r13d
    rdx = t228;

    // 0x1801d70dc: and edx, esi
    rdx = t229;

    // 0x1801d70de: and r8d, esi
    r8 = t230;

    // 0x1801d70e1: and r12d, esi
    r12 = t231;

    // 0x1801d70e4: mov r10, r13
    r10 = v7696;

    // 0x1801d70e7: shr r10, 0x1a
    r10 = t232;

    // 0x1801d70eb: mov r11d, r10d
    r11 = t233;

    // 0x1801d70ee: and r11d, esi
    r11 = t234;

    // 0x1801d70f1: mov r9, rax
    r9 = v7685;

    // 0x1801d70f4: shr r9, 0x1a
    r9 = t235;

    // 0x1801d70fd: seta bl
    rbx = t236;

    // 0x1801d7105: seta sil
    rsi = t237;

    // 0x1801d7109: lea r8d, [r9 + r10]
    r8 = t238;

    // 0x1801d710d: add r8d, ebx
    r8 = t239;

    // 0x1801d7110: mov r14d, r8d
    r14 = t239;

    // 0x1801d7113: sub r8d, ecx
    r8 = t240;

    // 0x1801d7116: sub r8d, esi
    r8 = t241;

    // 0x1801d7119: mov edi, r8d
    rdi = t241;

    // 0x1801d711c: shl r8, 0x1a
    r8 = t242;

    // 0x1801d7120: or r12, r8
    r12 = t243;

    // 0x1801d7123: mov r15, r13
    r15 = v7696;

    // 0x1801d7126: shr r15, 0x33
    r15 = t244;

    // 0x1801d712a: mov r8, rax
    r8 = v7685;

    // 0x1801d712d: shr rax, 0x33
    rax = t245;

    // 0x1801d7131: and r15d, eax
    r15 = t246;

    // 0x1801d7139: and r14d, eax
    r14 = t247;

    // 0x1801d713c: and edi, eax
    rdi = t248;

    // 0x1801d713e: mov rdx, r13
    rdx = v7696;

    // 0x1801d7141: shr rdx, 0x34
    rdx = t249;

    // 0x1801d7145: shr r8, 0x34
    r8 = t250;

    // 0x1801d714e: seta al
    rax = t251;

    // 0x1801d7151: add r9d, ebx
    r9 = t252;

    // 0x1801d715e: sete r11b
    r11 = t253;

    // 0x1801d7162: and r11d, ebx
    r11 = t254;

    // 0x1801d7165: or r11d, eax
    r11 = t255;

    // 0x1801d716d: seta al
    rax = t256;

    // 0x1801d7170: add ecx, esi
    rcx = t257;

    // 0x1801d7172: neg ecx
    rcx = t258;

    // 0x1801d717c: sete bl
    rbx = t259;

    // 0x1801d717f: and ebx, esi
    rbx = t260;

    // 0x1801d7181: or ebx, eax
    rbx = t261;

    // 0x1801d7183: add ebx, r15d
    rbx = t262;

    // 0x1801d7186: add r8d, edx
    r8 = t263;

    // 0x1801d7189: add r8d, r11d
    r8 = t264;

    // 0x1801d718c: sub r8d, ebx
    r8 = t265;

    // 0x1801d7199: and r12, rax
    r12 = t266;

    // 0x1801d719c: shl r8, 0x34
    r8 = t267;

    // 0x1801d71a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x1801d71a4: sub r12, rdx
    r12 = t268;

    // 0x1801d71a7: add r12, r8
    r12 = t269;

    // 0x1801d71c8: and eax, r13d
    rax = t270;

    // 0x1801d71cb: add eax, eax
    rax = t271;

    // 0x1801d71cd: lea edi, [r15 + r13]
    rdi = t272;

    // 0x1801d71d1: mov ecx, edi
    rcx = t272;

    // 0x1801d71d3: sub edi, eax
    rdi = t273;

    // 0x1801d71d5: mov rbx, r15
    rbx = v8161;

    // 0x1801d71dc: and ebx, r10d
    rbx = t274;

    // 0x1801d71df: imul r12, qword ptr [rbp - 0x70]
    r12 = t275;

    // 0x1801d71e4: add rdx, r12
    rdx = t276;

    // 0x1801d71eb: mov rax, qword ptr [rbp - 8]
    rax = v6273;

    // 0x1801d71ef: sub rax, rdx
    rax = t277;

    // 0x1801d71f2: imul rax, qword ptr [rbp - 0x20]
    rax = v8244;

    // 0x1801d7205: and ecx, esi
    rcx = t278;

    // 0x1801d7207: and edi, esi
    rdi = t279;

    // 0x1801d7209: mov rdx, r13
    rdx = v7696;

    // 0x1801d720c: shr rdx, 0x1b
    rdx = t280;

    // 0x1801d7210: mov r8, r15
    r8 = v8161;

    // 0x1801d7223: add r8d, edx
    r8 = t281;

    // 0x1801d722a: seta sil
    rsi = t282;

    // 0x1801d7232: seta al
    rax = t283;

    // 0x1801d7235: add r8d, esi
    r8 = t284;

    // 0x1801d7238: mov r11d, r8d
    r11 = t284;

    // 0x1801d723b: sub r8d, ebx
    r8 = t285;

    // 0x1801d723e: sub r8d, eax
    r8 = t286;

    // 0x1801d7241: mov r9d, r8d
    r9 = t286;

    // 0x1801d7244: shl r8, 0x1b
    r8 = t287;

    // 0x1801d7248: or rdi, r8
    rdi = t288;

    // 0x1801d724b: mov r8, r13
    r8 = v7696;

    // 0x1801d724e: shr r13, 0x35
    r13 = t289;

    // 0x1801d7252: mov rcx, r15
    rcx = v8161;

    // 0x1801d7259: and r13d, r15d
    r13 = t290;

    // 0x1801d725c: and r11d, r10d
    r11 = t291;

    // 0x1801d725f: and r9d, r10d
    r9 = t292;

    // 0x1801d7262: shr r8, 0x36
    r8 = t293;

    // 0x1801d7270: seta r10b
    r10 = t294;

    // 0x1801d7274: add edx, esi
    rdx = t295;

    // 0x1801d727f: sete r14b
    r14 = t296;

    // 0x1801d7283: and r14d, esi
    r14 = t297;

    // 0x1801d7286: or r14d, r10d
    r14 = t298;

    // 0x1801d728e: seta dl
    rdx = t299;

    // 0x1801d7291: add ebx, eax
    rbx = t300;

    // 0x1801d7293: neg ebx
    rbx = t301;

    // 0x1801d729d: sete sil
    rsi = t302;

    // 0x1801d72a1: and esi, eax
    rsi = t303;

    // 0x1801d72a3: or esi, edx
    rsi = t304;

    // 0x1801d72a5: add esi, r13d
    rsi = t305;

    // 0x1801d72a8: add ecx, r8d
    rcx = t306;

    // 0x1801d72ab: add ecx, r14d
    rcx = t307;

    // 0x1801d72ae: sub ecx, esi
    rcx = t308;

    // 0x1801d72b0: shl rcx, 0x36
    rcx = t309;

    // 0x1801d72be: and rdi, rax
    rdi = t310;

    // 0x1801d72c1: mov rax, qword ptr [rbp - 0x38]
    rax = v8223;

    // 0x1801d72c5: mov rsi, qword ptr [rbp - 8]
    rsi = v8252;

    // 0x1801d72c9: add rax, rsi
    rax = t311;

    // 0x1801d72cc: sub rdi, rax
    rdi = t312;

    // 0x1801d72cf: mov rdx, rax
    rdx = v8648;

    // 0x1801d72d2: add rdi, rcx
    rdi = t313;

    // 0x1801d72d5: mov rax, rsi
    rax = v8646;

    // 0x1801d72d8: add rax, r12
    rax = t314;

    // 0x1801d72db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6927;

    // 0x1801d72e3: add rax, rdi
    rax = v8676;

    // 0x1801d72e6: add rdi, rdx
    rdi = v8664;

    // 0x1801d72e9: neg rax
    rax = t315;

    // 0x1801d72ec: imul rax, qword ptr [rbp - 0x28]
    rax = t316;

    // 0x1801d72f1: add rdi, rax
    rdi = t317;

    // 0x1801d7302: imul rax, qword ptr [rbp - 0x100]
    rax = t318;

    // 0x1801d730a: mov r8, qword ptr [rbp - 0x50]
    r8 = v3736;

    // 0x1801d730e: add rax, r8
    rax = t319;

    // 0x1801d7311: add rax, qword ptr [rbp - 0x108]
    rax = t320;

    // 0x1801d7326: add rcx, qword ptr [rbp - 0x110]
    rcx = t321;

    // 0x1801d732d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6906;

    // 0x1801d7334: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8778;

    // 0x1801d7339: sub rcx, rdi
    rcx = t322;

    // 0x1801d7346: add rdx, rcx
    rdx = t323;

    // 0x1801d7349: add rax, rdi
    rax = t324;

    // 0x1801d734c: mov r13, qword ptr [rbp - 0x120]
    r13 = v6868;

    // 0x1801d7353: sub r13, rdi
    r13 = t325;

    // 0x1801d735a: add rax, rdx
    rax = v8802;

    // 0x1801d735d: sub r13, rdx
    r13 = v8812;

    // 0x1801d736a: imul rcx, r8
    rcx = t326;

    // 0x1801d736e: add rcx, r13
    rcx = t327;

    // 0x1801d7371: imul r13, qword ptr [rbp - 0xa8]
    r13 = t328;

    // 0x1801d7379: add rax, r13
    rax = t329;

    // 0x1801d737c: sub rcx, r13
    rcx = t330;

    // 0x1801d7387: add rcx, rax
    rcx = v8858;

    // 0x1801d738e: mov r11, qword ptr [rbp - 0x128]
    r11 = v6260;

    // 0x1801d7395: mov rax, r11
    rax = v8897;

    // 0x1801d739c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3749;

    // 0x1801d73a0: mov rdi, rdx
    rdi = v8908;

    // 0x1801d73a3: shr rdi, 0x1a
    rdi = t331;

    // 0x1801d73a9: mov r12d, edx
    r12 = t332;

    // 0x1801d73b1: and r12d, ebx
    r12 = t333;

    // 0x1801d73bd: lea ecx, [r11 + rdx]
    rcx = t334;

    // 0x1801d73c1: mov r10, rdx
    r10 = v8908;

    // 0x1801d73c4: mov r15d, ecx
    r15 = t334;

    // 0x1801d73c7: and r15d, ebx
    r15 = t335;

    // 0x1801d73ca: mov rax, qword ptr [rbp - 0xe0]
    rax = v3790;

    // 0x1801d73d1: mov edx, eax
    rdx = t336;

    // 0x1801d73d3: and edx, ebx
    rdx = t337;

    // 0x1801d73d5: lea r9d, [rcx + rax]
    r9 = t338;

    // 0x1801d73d9: sub r9d, r8d
    r9 = t338;

    // 0x1801d73dc: and r9d, ebx
    r9 = t339;

    // 0x1801d73df: shr rax, 0x1b
    rax = t340;

    // 0x1801d73e3: mov esi, eax
    rsi = t341;

    // 0x1801d73e5: and esi, ebx
    rsi = t342;

    // 0x1801d73ea: shr r10, 0x1b
    r10 = t343;

    // 0x1801d73ee: mov r14d, r10d
    r14 = t344;

    // 0x1801d73f1: and r14d, ebx
    r14 = t345;

    // 0x1801d73fa: mov rsi, r11
    rsi = v8897;

    // 0x1801d740f: seta r12b
    r12 = t346;

    // 0x1801d7413: mov edx, r12d
    rdx = t347;

    // 0x1801d741a: sub ecx, r8d
    rcx = t334;

    // 0x1801d741d: and ecx, r13d
    rcx = t348;

    // 0x1801d742a: add r10d, esi
    r10 = t349;

    // 0x1801d742d: add eax, r10d
    rax = t350;

    // 0x1801d7430: sub eax, edi
    rax = t350;

    // 0x1801d7432: add eax, ebx
    rax = t350;

    // 0x1801d7434: add eax, edx
    rax = t351;

    // 0x1801d7436: sub eax, r12d
    rax = t351;

    // 0x1801d7439: mov r15d, eax
    r15 = t351;

    // 0x1801d743c: shl rax, 0x1b
    rax = t352;

    // 0x1801d7440: or r9, rax
    r9 = t353;

    // 0x1801d7443: mov rcx, r11
    rcx = v8897;

    // 0x1801d744a: mov rax, qword ptr [rbp - 0x40]
    rax = v3749;

    // 0x1801d744e: mov r8, rax
    r8 = v9210;

    // 0x1801d7451: shr r8, 0x35
    r8 = t354;

    // 0x1801d7458: and r15d, r13d
    r15 = t355;

    // 0x1801d7463: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3790;

    // 0x1801d746a: shr r11, 0x36
    r11 = t356;

    // 0x1801d746e: shr rax, 0x36
    rax = t357;

    // 0x1801d7472: add r10d, ebx
    r10 = t349;

    // 0x1801d7475: mov ecx, r10d
    rcx = t349;

    // 0x1801d7478: and ecx, r13d
    rcx = t358;

    // 0x1801d749e: seta sil
    rsi = t359;

    // 0x1801d74a2: sub r10d, edi
    r10 = t349;

    // 0x1801d74a5: sub r10d, r12d
    r10 = t349;

    // 0x1801d74a8: and r13d, r10d
    r13 = t360;

    // 0x1801d74ab: mov ebx, dword ptr [rbp - 0x50]
    rbx = t361;

    // 0x1801d74ae: add r10d, ebx
    r10 = t362;

    // 0x1801d74ba: sete dl
    rdx = t363;

    // 0x1801d74bd: and edx, ebx
    rdx = t364;

    // 0x1801d74bf: or edx, esi
    rdx = t365;

    // 0x1801d74c6: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3122;

    // 0x1801d74cd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7312;

    // 0x1801d74d4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7544;

    // 0x1801d74dc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8718;

    // 0x1801d74e4: mov rcx, qword ptr [rbp - 8]
    rcx = v8878;

    // 0x1801d750b: add eax, r11d
    rax = t366;

    // 0x1801d750e: add eax, dword ptr [rbp - 0x60]
    rax = t366;

    // 0x1801d7511: add eax, r14d
    rax = t366;

    // 0x1801d7514: add eax, edx
    rax = t367;

    // 0x1801d7516: sub eax, ecx
    rax = t367;

    // 0x1801d7522: and r9, rcx
    r9 = t368;

    // 0x1801d7525: shl rax, 0x36
    rax = t369;

    // 0x1801d7529: or r9, rax
    r9 = t370;

    // 0x1801d752c: mov rax, qword ptr [rbp - 0x80]
    rax = v3567;

    // 0x1801d7538: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3626;

    // 0x1801d753c: or rcx, rax
    rcx = v9624;

    // 0x1801d753f: mov rax, qword ptr [rbp - 0x40]
    rax = v3749;

    // 0x1801d7543: sub rax, r9
    rax = t371;

    // 0x1801d7546: mov r15, qword ptr [rbp - 0x28]
    r15 = v7522;

    // 0x1801d754a: or rcx, r15
    rcx = v9650;

    // 0x1801d754d: mov r13, qword ptr [rbp - 0x10]
    r13 = v6927;

    // 0x1801d7551: or rcx, r13
    rcx = v9652;

    // 0x1801d7558: imul rax, rcx
    rax = t372;

    // 0x1801d755c: add rax, r9
    rax = t373;

    // 0x1801d7566: mov r8, r10
    r8 = v9443;

    // 0x1801d75f9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5199;

    // 0x1801d75fd: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3803;

    // 0x1801d7604: sub rdx, r9
    rdx = v9889;

    // 0x1801d7607: mov r12, qword ptr [rbp - 0x20]
    r12 = v6569;

    // 0x1801d760f: add r9, rdx
    r9 = v9903;

    // 0x1801d7612: mov rsi, rdx
    rsi = v9903;

    // 0x1801d762c: sub rcx, r9
    rcx = v9974;

    // 0x1801d7633: mov rbx, r13
    rbx = v9659;

    // 0x1801d7636: add r9, rcx
    r9 = v9989;

    // 0x1801d7639: add rcx, rsi
    rcx = v9915;

    // 0x1801d7643: add rcx, r9
    rcx = v9995;

    // 0x1801d764d: mov rax, qword ptr [rbp - 0xb0]
    rax = v3805;

    // 0x1801d7654: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6286;

    // 0x1801d765b: sub rax, rcx
    rax = v10042;

    // 0x1801d765e: imul rax, qword ptr [rbp - 0x48]
    rax = t374;

    // 0x1801d7663: add rax, rcx
    rax = v10054;

    // 0x1801d766d: mov r15, qword ptr [rbp - 0xc0]
    r15 = v6356;

    // 0x1801d7674: mov rax, r15
    rax = v10077;

    // 0x1801d7677: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3818;

    // 0x1801d769e: add rcx, rsi
    rcx = v10081;

    // 0x1801d76af: add rax, rdx
    rax = v10095;

    // 0x1801d76b2: mov r10, qword ptr [rbp - 0x70]
    r10 = v3585;

    // 0x1801d76ba: add rcx, rax
    rcx = v10123;

    // 0x1801d76c1: sub rdx, rax
    rdx = v10095;

    // 0x1801d76c8: mov rax, qword ptr [rbp - 0x130]
    rax = v7121;

    // 0x1801d76cf: sub rax, qword ptr [rbp - 0xd0]
    rax = t375;

    // 0x1801d76e0: add rsi, rax
    rsi = t376;

    // 0x1801d76ed: mov r9, rdi
    r9 = v10185;

    // 0x1801d76f0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3710;

    // 0x1801d76fa: mov r13, r15
    r13 = v10077;

    // 0x1801d76fd: imul r9, r15
    r9 = v10191;

    // 0x1801d7701: mov rax, r15
    rax = v10077;

    // 0x1801d770e: imul r13, rcx
    r13 = v10207;

    // 0x1801d771f: imul r8, r10
    r8 = t377;

    // 0x1801d7733: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7103;

    // 0x1801d773a: imul r14, rdx
    r14 = t378;

    // 0x1801d773e: imul rsi, rdx
    rsi = t379;

    // 0x1801d7742: sub r13, r8
    r13 = t380;

    // 0x1801d774f: add r10, r13
    r10 = t381;

    // 0x1801d7752: imul r10, r12
    r10 = v10265;

    // 0x1801d7756: sub r13, r10
    r13 = t382;

    // 0x1801d7763: add r11, r13
    r11 = t383;

    // 0x1801d7766: mov rcx, rbx
    rcx = v9993;

    // 0x1801d776d: sub r13, r11
    r13 = v10277;

    // 0x1801d777a: add rbx, r13
    rbx = t384;

    // 0x1801d777d: imul rbx, rdx
    rbx = t385;

    // 0x1801d7781: or rdx, r12
    rdx = t386;

    // 0x1801d7784: or rdx, rcx
    rdx = v10323;

    // 0x1801d7799: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10146;

    // 0x1801d77a1: add r12, rcx
    r12 = v10343;

    // 0x1801d77a4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10127;

    // 0x1801d77a8: add rcx, rdx
    rcx = v10345;

    // 0x1801d77ab: sub r12, rdx
    r12 = v10349;

    // 0x1801d77ae: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7223;

    // 0x1801d77b9: add r12, rcx
    r12 = v10359;

    // 0x1801d77bc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3122;

    // 0x1801d77ca: add r14, r9
    r14 = t387;

    // 0x1801d77cd: sub rdi, r14
    rdi = t388;

    // 0x1801d77da: add rcx, r14
    rcx = t389;

    // 0x1801d77e1: add rcx, rdi
    rcx = v10420;

    // 0x1801d77eb: mov r12, rdx
    r12 = v10389;

    // 0x1801d77ee: add rsi, qword ptr [rbp - 0xd0]
    rsi = t390;

    // 0x1801d77ff: sub rcx, rsi
    rcx = t391;

    // 0x1801d7802: add rsi, qword ptr [rbp - 0x88]
    rsi = t392;

    // 0x1801d7813: add rdx, rsi
    rdx = t393;

    // 0x1801d781a: add rdx, rcx
    rdx = v10481;

    // 0x1801d782f: imul rax, rcx
    rax = v10512;

    // 0x1801d7833: sub r13, rbx
    r13 = t394;

    // 0x1801d7836: add r13, rcx
    r13 = t395;

    // 0x1801d7844: add rax, r8
    rax = t396;

    // 0x1801d7847: add rax, r10
    rax = t397;

    // 0x1801d784a: add rax, r11
    rax = v10554;

    // 0x1801d784d: add rax, rbx
    rax = t398;

    // 0x1801d7850: add rax, r13
    rax = v10570;

    // 0x1801d785d: add rcx, rax
    rcx = t399;

    // 0x1801d7860: add rcx, qword ptr [rbp - 0x58]
    rcx = t400;

    // 0x1801d786b: pop rbp
    rbp = v2057;

    // 0x1803f2cd5: mov rsp, r12
    rsp = v10451;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9458;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9471;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9484;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9683;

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
    r12 = 0x600000000400;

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
    rax = v10023;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10058;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10381;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v10646;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10644;

    // 0x18000fb89: mov rdx, r8
    rdx = v10636;

    // 0x18000fb8c: imul rdx, rax
    rdx = t401;

    // 0x18000fb90: mov r10, rdx
    r10 = v10752;

    // 0x18000fb93: shr r10, 0x20
    r10 = t402;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10752;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t403;

    // 0x18000fb9e: shr r10, cl
    r10 = t404;

    // 0x18000fba1: xor r10, rdx
    r10 = t405;

    // 0x18000fba4: imul r10, rax
    r10 = t406;

    // 0x18000fba8: xor r10, r8
    r10 = t407;

    // 0x18000fbb5: imul rax, r10
    rax = t408;

    // 0x18000fbc3: xor rcx, rax
    rcx = t409;

    // 0x18000fbd0: imul rax, r10
    rax = t410;

    // 0x18000fbde: xor r8, rax
    r8 = t411;

    // 0x18000fbeb: imul rax, r10
    rax = t412;

    // 0x18000fbf9: xor rsi, rax
    rsi = t413;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10807;

    // 0x18000fc04: mov rax, r10
    rax = v10844;

    // 0x18000fc07: mul r9
    rax = t414;
    rdx = t415;

    // 0x18000fc0a: div r11
    rax = t416;
    rdx = t417;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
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
    *(uint8_t*)0x7fff001fee7f = t425;
    *(uint8_t*)0x7fff001fee7e = t426;
    *(uint8_t*)0x7fff001fee7d = t427;
    *(uint8_t*)0x7fff001fee7c = t428;
    *(uint8_t*)0x7fff001fee7b = t429;
    *(uint8_t*)0x7fff001fee7a = t430;
    *(uint8_t*)0x7fff001fee79 = t431;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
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
    *(uint8_t*)0x7fff001feebf = t439;
    *(uint8_t*)0x7fff001feebe = t440;
    *(uint8_t*)0x7fff001feebd = t441;
    *(uint8_t*)0x7fff001feebc = t442;
    *(uint8_t*)0x7fff001feebb = t443;
    *(uint8_t*)0x7fff001feeba = t444;
    *(uint8_t*)0x7fff001feeb9 = t445;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t446;
    *(uint8_t*)0x7fff001feec6 = t447;
    *(uint8_t*)0x7fff001feec5 = t448;
    *(uint8_t*)0x7fff001feec4 = t449;
    *(uint8_t*)0x7fff001feec3 = t450;
    *(uint8_t*)0x7fff001feec2 = t451;
    *(uint8_t*)0x7fff001feec1 = t452;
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
    *(uint8_t*)0x7fff001feee7 = t453;
    *(uint8_t*)0x7fff001feee6 = t454;
    *(uint8_t*)0x7fff001feee5 = t455;
    *(uint8_t*)0x7fff001feee4 = t456;
    *(uint8_t*)0x7fff001feee3 = t457;
    *(uint8_t*)0x7fff001feee2 = t458;
    *(uint8_t*)0x7fff001feee1 = t459;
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
    *(uint8_t*)0x7fff001feeff = t460;
    *(uint8_t*)0x7fff001feefe = t461;
    *(uint8_t*)0x7fff001feefd = t462;
    *(uint8_t*)0x7fff001feefc = t463;
    *(uint8_t*)0x7fff001feefb = t464;
    *(uint8_t*)0x7fff001feefa = t465;
    *(uint8_t*)0x7fff001feef9 = t466;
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
    *(uint8_t*)0x7fff001fef0f = t467;
    *(uint8_t*)0x7fff001fef0e = t468;
    *(uint8_t*)0x7fff001fef0d = t469;
    *(uint8_t*)0x7fff001fef0c = t470;
    *(uint8_t*)0x7fff001fef0b = t471;
    *(uint8_t*)0x7fff001fef0a = t472;
    *(uint8_t*)0x7fff001fef09 = t473;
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
    *(uint8_t*)0x7fff001fef37 = t474;
    *(uint8_t*)0x7fff001fef36 = t475;
    *(uint8_t*)0x7fff001fef35 = t476;
    *(uint8_t*)0x7fff001fef34 = t477;
    *(uint8_t*)0x7fff001fef33 = t478;
    *(uint8_t*)0x7fff001fef32 = t479;
    *(uint8_t*)0x7fff001fef31 = t480;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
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
    *(uint8_t*)0x7fff001fef7f = t488;
    *(uint8_t*)0x7fff001fef7e = t489;
    *(uint8_t*)0x7fff001fef7d = t490;
    *(uint8_t*)0x7fff001fef7c = t491;
    *(uint8_t*)0x7fff001fef7b = t492;
    *(uint8_t*)0x7fff001fef7a = t493;
    *(uint8_t*)0x7fff001fef79 = t494;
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
    *(uint8_t*)0x7fff001fefbf = t495;
    *(uint8_t*)0x7fff001fefbe = t496;
    *(uint8_t*)0x7fff001fefbd = t497;
    *(uint8_t*)0x7fff001fefbc = t498;
    *(uint8_t*)0x7fff001fefbb = t499;
    *(uint8_t*)0x7fff001fefba = t500;
    *(uint8_t*)0x7fff001fefb9 = t501;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ab1c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fe2480: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fe2491: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1801d61e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t495;
    *(uint8_t*)0x7fff001fee36 = t496;
    *(uint8_t*)0x7fff001fee35 = t497;
    *(uint8_t*)0x7fff001fee34 = t498;
    *(uint8_t*)0x7fff001fee33 = t499;
    *(uint8_t*)0x7fff001fee32 = t500;
    *(uint8_t*)0x7fff001fee31 = t501;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1801d6200: mov ebx, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x1801d6202: and ebx, r15d
    *(bytes<0>*)<sym> = t503;

    // 0x1801d6205: lea eax, [rcx + 8]
    *(bytes<0>*)<sym> = t504;

    // 0x1801d6208: and eax, r15d
    *(bytes<0>*)<sym> = t505;

    // 0x1801d6215: mov esi, edi
    *(bytes<0>*)<sym> = t506;

    // 0x1801d6217: and esi, r15d
    *(bytes<0>*)<sym> = t507;

    // 0x1801d621c: cmp eax, 8
    *(bytes<0>*)<sym> = t508;

    // 0x1801d6222: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t509;

    // 0x1801d6236: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t510;
    *(uint8_t*)0x7fff001fedbe = t511;
    *(uint8_t*)0x7fff001fedbd = t512;
    *(uint8_t*)0x7fff001fedbc = t513;
    *(uint8_t*)0x7fff001fedbb = t514;
    *(uint8_t*)0x7fff001fedba = t515;
    *(uint8_t*)0x7fff001fedb9 = t516;
    *(uint64_t*)0x7fff001fedb8 = v2822;

    // 0x1801d6241: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t517;

    // 0x1801d624c: and r9d, edx
    *(bytes<0>*)<sym> = t518;

    // 0x1801d624f: add r9d, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1801d6273: sub r13d, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x1801d6276: mov r8d, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x1801d6279: neg r8d
    *(bytes<0>*)<sym> = t522;

    // 0x1801d627c: and r13d, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x1801d6282: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t524;
    *(uint8_t*)0x7fff001fedfe = t525;
    *(uint8_t*)0x7fff001fedfd = t526;
    *(uint8_t*)0x7fff001fedfc = t527;
    *(uint8_t*)0x7fff001fedfb = t528;
    *(uint8_t*)0x7fff001fedfa = t529;
    *(uint8_t*)0x7fff001fedf9 = t530;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1801d628d: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t531;

    // 0x1801d629b: cmp ebx, r13d
    *(bytes<0>*)<sym> = t532;

    // 0x1801d62a2: add r10d, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x1801d62a5: mov ebx, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x1801d62a8: sub ebx, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x1801d62ab: add edi, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x1801d62b7: neg r10d
    *(bytes<0>*)<sym> = t537;

    // 0x1801d62ba: and r11d, r15d
    *(bytes<0>*)<sym> = t538;

    // 0x1801d62ca: cmp esi, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x1801d62d3: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = t540;

    // 0x1801d62dd: and esi, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x1801d62e0: or esi, r12d
    *(bytes<0>*)<sym> = t542;

    // 0x1801d62e8: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t543;

    // 0x1801d62f6: and r8d, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x1801d62f9: or r8d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x1801d62fc: add r8d, edi
    *(bytes<0>*)<sym> = t546;

    // 0x1801d62ff: add esi, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x1801d6301: sub esi, r8d
    *(bytes<0>*)<sym> = t548;

    // 0x1801d639f: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t549;
    *(uint8_t*)0x7fff001fedce = t550;
    *(uint8_t*)0x7fff001fedcd = t551;
    *(uint8_t*)0x7fff001fedcc = t552;
    *(uint8_t*)0x7fff001fedcb = t553;
    *(uint8_t*)0x7fff001fedca = t554;
    *(uint8_t*)0x7fff001fedc9 = t555;
    *(uint64_t*)0x7fff001fedc8 = v3325;

    // 0x1801d63c5: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t556;
    *(uint8_t*)0x7fff001fee16 = t557;
    *(uint8_t*)0x7fff001fee15 = t558;
    *(uint8_t*)0x7fff001fee14 = t559;
    *(uint8_t*)0x7fff001fee13 = t560;
    *(uint8_t*)0x7fff001fee12 = t561;
    *(uint8_t*)0x7fff001fee11 = t562;
    *(uint64_t*)0x7fff001fee10 = v3381;

    // 0x1801d6418: cmp r9, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x1801d6422: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xca;
    *(uint8_t*)0x7fff001fedb6 = 0x92;
    *(uint8_t*)0x7fff001fedb5 = 0xce;
    *(uint8_t*)0x7fff001fedb4 = 0x41;
    *(uint8_t*)0x7fff001fedb3 = 0xbb;
    *(uint8_t*)0x7fff001fedb2 = 0x84;
    *(uint8_t*)0x7fff001fedb1 = 0xd0;
    *(uint64_t*)0x7fff001fedb0 = v3567;

    // 0x1801d642e: and ecx, esi
    *(bytes<0>*)<sym> = t564;

    // 0x1801d6437: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t565;
    *(uint8_t*)0x7fff001fedc6 = t566;
    *(uint8_t*)0x7fff001fedc5 = t567;
    *(uint8_t*)0x7fff001fedc4 = t568;
    *(uint8_t*)0x7fff001fedc3 = t569;
    *(uint8_t*)0x7fff001fedc2 = t570;
    *(uint8_t*)0x7fff001fedc1 = t571;
    *(uint64_t*)0x7fff001fedc0 = v3585;

    // 0x1801d6448: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x937df1206a799b53;

    // 0x1801d644f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3626;

    // 0x1801d6460: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x937df1206a799b54;

    // 0x1801d6467: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3656;

    // 0x1801d647f: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v3122;

    // 0x1801d6489: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x59;
    *(uint8_t*)0x7fff001fedae = 0xbf;
    *(uint8_t*)0x7fff001fedad = 0x54;
    *(uint8_t*)0x7fff001fedac = 0x92;
    *(uint8_t*)0x7fff001fedab = 0x9a;
    *(uint8_t*)0x7fff001fedaa = 0xa5;
    *(uint8_t*)0x7fff001feda9 = 0x5a;
    *(uint64_t*)0x7fff001feda8 = v3710;

    // 0x1801d6494: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3723;

    // 0x1801d64a2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t572;
    *(uint8_t*)0x7fff001fede6 = t573;
    *(uint8_t*)0x7fff001fede5 = t574;
    *(uint8_t*)0x7fff001fede4 = t575;
    *(uint8_t*)0x7fff001fede3 = t576;
    *(uint8_t*)0x7fff001fede2 = t577;
    *(uint8_t*)0x7fff001fede1 = t578;
    *(uint64_t*)0x7fff001fede0 = v3736;

    // 0x1801d64ad: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t579;
    *(uint8_t*)0x7fff001fedf6 = t580;
    *(uint8_t*)0x7fff001fedf5 = t581;
    *(uint8_t*)0x7fff001fedf4 = t582;
    *(uint8_t*)0x7fff001fedf3 = t583;
    *(uint8_t*)0x7fff001fedf2 = t584;
    *(uint8_t*)0x7fff001fedf1 = t585;
    *(uint64_t*)0x7fff001fedf0 = v3749;

    // 0x1801d64bf: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3764;

    // 0x1801d64ca: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t586;
    *(uint8_t*)0x7fff001fedd6 = t587;
    *(uint8_t*)0x7fff001fedd5 = t588;
    *(uint8_t*)0x7fff001fedd4 = t589;
    *(uint8_t*)0x7fff001fedd3 = t590;
    *(uint8_t*)0x7fff001fedd2 = t591;
    *(uint8_t*)0x7fff001fedd1 = t592;
    *(uint64_t*)0x7fff001fedd0 = v3777;

    // 0x1801d64d5: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t593;
    *(uint8_t*)0x7fff001fed56 = t594;
    *(uint8_t*)0x7fff001fed55 = t595;
    *(uint8_t*)0x7fff001fed54 = t596;
    *(uint8_t*)0x7fff001fed53 = t597;
    *(uint8_t*)0x7fff001fed52 = t598;
    *(uint8_t*)0x7fff001fed51 = t599;
    *(uint64_t*)0x7fff001fed50 = v3790;

    // 0x1801d64ea: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t600;
    *(uint8_t*)0x7fff001fed86 = t601;
    *(uint8_t*)0x7fff001fed85 = t602;
    *(uint8_t*)0x7fff001fed84 = t603;
    *(uint8_t*)0x7fff001fed83 = t604;
    *(uint8_t*)0x7fff001fed82 = t605;
    *(uint8_t*)0x7fff001fed81 = t606;
    *(uint64_t*)0x7fff001fed80 = v3805;

    // 0x1801d64f8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3818;

    // 0x1801d6519: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3831;

    // 0x1801d6528: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x1801d6540: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d6567: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t607;
    *(uint8_t*)0x7fff001fee06 = t608;
    *(uint8_t*)0x7fff001fee05 = t609;
    *(uint8_t*)0x7fff001fee04 = t610;
    *(uint8_t*)0x7fff001fee03 = t611;
    *(uint8_t*)0x7fff001fee02 = t612;
    *(uint8_t*)0x7fff001fee01 = t613;
    *(uint64_t*)0x7fff001fee00 = v3983;

    // 0x1801d656b: lea r14d, [r9 + 0x18]
    *(bytes<0>*)<sym> = t614;

    // 0x1801d6574: and r14d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1801d657a: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t616;
    *(uint8_t*)0x7fff001fee26 = t617;
    *(uint8_t*)0x7fff001fee25 = t618;
    *(uint8_t*)0x7fff001fee24 = t619;
    *(uint8_t*)0x7fff001fee23 = t620;
    *(uint8_t*)0x7fff001fee22 = t621;
    *(uint8_t*)0x7fff001fee21 = t622;
    *(uint64_t*)0x7fff001fee20 = v3762;

    // 0x1801d6584: cmp r14d, 0x18
    *(bytes<0>*)<sym> = t623;

    // 0x1801d658b: add eax, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x1801d65a0: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t625;

    // 0x1801d65a9: and esi, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x1801d65ab: add esi, edx
    *(bytes<0>*)<sym> = t627;

    // 0x1801d65d2: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3803;

    // 0x1801d6655: cmp rax, rdx
    *(bytes<0>*)<sym> = v4294;

    // 0x1801d665c: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4337;

    // 0x1801d6792: cmp edx, esi
    *(bytes<0>*)<sym> = 0x538ef35;

    // 0x1801d679d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x72e48e8;

    // 0x1801d67dd: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4891;

    // 0x1801d681f: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1801d6831: mov dword ptr [rbp - 0x94], r8d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1801d6847: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1801d688c: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d6896: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d691d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5199;

    // 0x1801d6991: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdc16f8fcf33ca913;

    // 0x1801d699e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5483;

    // 0x1801d6ae9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t628;
    *(uint8_t*)0x7fff001fee0e = t629;
    *(uint8_t*)0x7fff001fee0d = t630;
    *(uint8_t*)0x7fff001fee0c = t631;
    *(uint8_t*)0x7fff001fee0b = t632;
    *(uint8_t*)0x7fff001fee0a = t633;
    *(uint8_t*)0x7fff001fee09 = t634;
    *(uint64_t*)0x7fff001fee08 = v5849;

    // 0x1801d6b13: cmp r14d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1801d6b1f: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d6c19: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d6c27: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6260;

    // 0x1801d6c32: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6273;

    // 0x1801d6c3d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6286;

    // 0x1801d6c72: mov qword ptr [rsi + r10], rcx
    *(uint8_t*)0x7fff001ff03f = t635;
    *(uint8_t*)0x7fff001ff03e = t636;
    *(uint8_t*)0x7fff001ff03d = t637;
    *(uint8_t*)0x7fff001ff03c = t638;
    *(uint8_t*)0x7fff001ff03b = t639;
    *(uint8_t*)0x7fff001ff03a = t640;
    *(uint8_t*)0x7fff001ff039 = t641;
    *(uint64_t*)0x7fff001ff038 = v6343;

    // 0x1801d6c79: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6356;

    // 0x1801d6cb0: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x5b;
    *(uint8_t*)0x7fff001fed66 = 0xa1;
    *(uint8_t*)0x7fff001fed65 = 0x45;
    *(uint8_t*)0x7fff001fed64 = 0x5a;
    *(uint8_t*)0x7fff001fed63 = 0xc0;
    *(uint8_t*)0x7fff001fed62 = 0xb2;
    *(uint8_t*)0x7fff001fed61 = 0xb7;
    *(uint64_t*)0x7fff001fed60 = v6425;

    // 0x1801d6d29: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6569;

    // 0x1801d6e0b: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t642;
    *(uint8_t*)0x7fff001fed36 = t643;
    *(uint8_t*)0x7fff001fed35 = t644;
    *(uint8_t*)0x7fff001fed34 = t645;
    *(uint8_t*)0x7fff001fed33 = t646;
    *(uint8_t*)0x7fff001fed32 = t647;
    *(uint8_t*)0x7fff001fed31 = t648;
    *(uint64_t*)0x7fff001fed30 = v6818;

    // 0x1801d6e35: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t649;
    *(uint8_t*)0x7fff001fed2e = t650;
    *(uint8_t*)0x7fff001fed2d = t651;
    *(uint8_t*)0x7fff001fed2c = t652;
    *(uint8_t*)0x7fff001fed2b = t653;
    *(uint8_t*)0x7fff001fed2a = t654;
    *(uint8_t*)0x7fff001fed29 = t655;
    *(uint64_t*)0x7fff001fed28 = v6853;

    // 0x1801d6e3f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t656;
    *(uint8_t*)0x7fff001fed16 = t657;
    *(uint8_t*)0x7fff001fed15 = t658;
    *(uint8_t*)0x7fff001fed14 = t659;
    *(uint8_t*)0x7fff001fed13 = t660;
    *(uint8_t*)0x7fff001fed12 = t661;
    *(uint8_t*)0x7fff001fed11 = t662;
    *(uint64_t*)0x7fff001fed10 = v6868;

    // 0x1801d6e49: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t663;
    *(uint8_t*)0x7fff001fed26 = t664;
    *(uint8_t*)0x7fff001fed25 = t665;
    *(uint8_t*)0x7fff001fed24 = t666;
    *(uint8_t*)0x7fff001fed23 = t667;
    *(uint8_t*)0x7fff001fed22 = t668;
    *(uint8_t*)0x7fff001fed21 = t669;
    *(uint64_t*)0x7fff001fed20 = v6887;

    // 0x1801d6e53: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t670;
    *(uint8_t*)0x7fff001fed1e = t671;
    *(uint8_t*)0x7fff001fed1d = t672;
    *(uint8_t*)0x7fff001fed1c = t673;
    *(uint8_t*)0x7fff001fed1b = t674;
    *(uint8_t*)0x7fff001fed1a = t675;
    *(uint8_t*)0x7fff001fed19 = t676;
    *(uint64_t*)0x7fff001fed18 = v6906;

    // 0x1801d6e61: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6927;

    // 0x1801d6ec3: cmp r12, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x1801d6eef: movzx ecx, dl
    *(bytes<0>*)<sym> = t678;
    *(bytes<0>*)<sym> = t679;

    // 0x1801d6ef2: and r10d, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x1801d6eff: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t681;
    *(uint8_t*)0x7fff001fed06 = t682;
    *(uint8_t*)0x7fff001fed05 = t683;
    *(uint8_t*)0x7fff001fed04 = t684;
    *(uint8_t*)0x7fff001fed03 = t685;
    *(uint8_t*)0x7fff001fed02 = t686;
    *(uint8_t*)0x7fff001fed01 = t687;
    *(uint64_t*)0x7fff001fed00 = v7121;

    // 0x1801d6f2d: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t688;
    *(uint8_t*)0x7fff001fed8e = t689;
    *(uint8_t*)0x7fff001fed8d = t690;
    *(uint8_t*)0x7fff001fed8c = t691;
    *(uint8_t*)0x7fff001fed8b = t692;
    *(uint8_t*)0x7fff001fed8a = t693;
    *(uint8_t*)0x7fff001fed89 = t694;
    *(uint64_t*)0x7fff001fed88 = v7103;

    // 0x1801d6f5a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7223;

    // 0x1801d6f90: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t695;
    *(uint8_t*)0x7fff001fedde = t696;
    *(uint8_t*)0x7fff001feddd = t697;
    *(uint8_t*)0x7fff001feddc = t698;
    *(uint8_t*)0x7fff001feddb = t699;
    *(uint8_t*)0x7fff001fedda = t700;
    *(uint8_t*)0x7fff001fedd9 = t701;
    *(uint64_t*)0x7fff001fedd8 = v7312;

    // 0x1801d6fca: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x49;
    *(uint8_t*)0x7fff001fee1e = 0xae;
    *(uint8_t*)0x7fff001fee1d = 0xd8;
    *(uint8_t*)0x7fff001fee1c = 0xf0;
    *(uint8_t*)0x7fff001fee1b = 0x4f;
    *(uint8_t*)0x7fff001fee1a = 0xa4;
    *(uint8_t*)0x7fff001fee19 = 0xe;
    *(uint64_t*)0x7fff001fee18 = v7393;

    // 0x1801d7027: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t702;
    *(uint8_t*)0x7fff001fee0e = t703;
    *(uint8_t*)0x7fff001fee0d = t704;
    *(uint8_t*)0x7fff001fee0c = t705;
    *(uint8_t*)0x7fff001fee0b = t692;
    *(uint8_t*)0x7fff001fee0a = t693;
    *(uint8_t*)0x7fff001fee09 = t694;
    *(uint64_t*)0x7fff001fee08 = v7522;

    // 0x1801d7032: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t706;
    *(uint8_t*)0x7fff001fedbe = t707;
    *(uint8_t*)0x7fff001fedbd = t708;
    *(uint8_t*)0x7fff001fedbc = t709;
    *(uint8_t*)0x7fff001fedbb = t710;
    *(uint8_t*)0x7fff001fedba = t711;
    *(uint8_t*)0x7fff001fedb9 = t712;
    *(uint64_t*)0x7fff001fedb8 = v7544;

    // 0x1801d70af: mov ecx, eax
    *(bytes<0>*)<sym> = t713;

    // 0x1801d70b5: and ecx, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x1801d70b8: add ecx, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x1801d70ba: lea r12d, [rax + r13]
    *(bytes<0>*)<sym> = t716;

    // 0x1801d70c1: sub r12d, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x1801d70d2: and ecx, edx
    *(bytes<0>*)<sym> = t718;

    // 0x1801d70d4: mov edx, r13d
    *(bytes<0>*)<sym> = t719;

    // 0x1801d70dc: and edx, esi
    *(bytes<0>*)<sym> = t720;

    // 0x1801d70de: and r8d, esi
    *(bytes<0>*)<sym> = t721;

    // 0x1801d70e1: and r12d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x1801d70eb: mov r11d, r10d
    *(bytes<0>*)<sym> = t723;

    // 0x1801d70ee: and r11d, esi
    *(bytes<0>*)<sym> = t724;

    // 0x1801d70fa: cmp edx, r8d
    *(bytes<0>*)<sym> = t725;

    // 0x1801d7102: cmp r12d, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x1801d7109: lea r8d, [r9 + r10]
    *(bytes<0>*)<sym> = t727;

    // 0x1801d710d: add r8d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x1801d7113: sub r8d, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x1801d7116: sub r8d, esi
    *(bytes<0>*)<sym> = t730;

    // 0x1801d7131: and r15d, eax
    *(bytes<0>*)<sym> = t731;

    // 0x1801d7139: and r14d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x1801d713c: and edi, eax
    *(bytes<0>*)<sym> = t733;

    // 0x1801d714b: cmp r11d, r14d
    *(bytes<0>*)<sym> = t734;

    // 0x1801d7151: add r9d, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x1801d7157: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t736;

    // 0x1801d7162: and r11d, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x1801d7165: or r11d, eax
    *(bytes<0>*)<sym> = t738;

    // 0x1801d716a: cmp edi, r14d
    *(bytes<0>*)<sym> = t739;

    // 0x1801d7170: add ecx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x1801d7172: neg ecx
    *(bytes<0>*)<sym> = t741;

    // 0x1801d7176: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t742;

    // 0x1801d717f: and ebx, esi
    *(bytes<0>*)<sym> = t743;

    // 0x1801d7181: or ebx, eax
    *(bytes<0>*)<sym> = t744;

    // 0x1801d7183: add ebx, r15d
    *(bytes<0>*)<sym> = t745;

    // 0x1801d7186: add r8d, edx
    *(bytes<0>*)<sym> = t746;

    // 0x1801d7189: add r8d, r11d
    *(bytes<0>*)<sym> = t747;

    // 0x1801d718c: sub r8d, ebx
    *(bytes<0>*)<sym> = t748;

    // 0x1801d71c8: and eax, r13d
    *(bytes<0>*)<sym> = t749;

    // 0x1801d71cb: add eax, eax
    *(bytes<0>*)<sym> = t750;

    // 0x1801d71cd: lea edi, [r15 + r13]
    *(bytes<0>*)<sym> = t751;

    // 0x1801d71d3: sub edi, eax
    *(bytes<0>*)<sym> = t752;

    // 0x1801d71dc: and ebx, r10d
    *(bytes<0>*)<sym> = t753;

    // 0x1801d71e7: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t754;
    *(uint8_t*)0x7fff001fedfe = t755;
    *(uint8_t*)0x7fff001fedfd = t756;
    *(uint8_t*)0x7fff001fedfc = t757;
    *(uint8_t*)0x7fff001fedfb = t758;
    *(uint8_t*)0x7fff001fedfa = t759;
    *(uint8_t*)0x7fff001fedf9 = t760;
    *(uint64_t*)0x7fff001fedf8 = v8223;

    // 0x1801d71f7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t761;
    *(uint8_t*)0x7fff001fee2e = t762;
    *(uint8_t*)0x7fff001fee2d = t763;
    *(uint8_t*)0x7fff001fee2c = t764;
    *(uint8_t*)0x7fff001fee2b = t765;
    *(uint8_t*)0x7fff001fee2a = t766;
    *(uint8_t*)0x7fff001fee29 = t767;
    *(uint64_t*)0x7fff001fee28 = v8252;

    // 0x1801d7205: and ecx, esi
    *(bytes<0>*)<sym> = t768;

    // 0x1801d7207: and edi, esi
    *(bytes<0>*)<sym> = t769;

    // 0x1801d7223: add r8d, edx
    *(bytes<0>*)<sym> = t770;

    // 0x1801d7228: cmp eax, ecx
    *(bytes<0>*)<sym> = t771;

    // 0x1801d7230: cmp edi, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x1801d7235: add r8d, esi
    *(bytes<0>*)<sym> = t773;

    // 0x1801d723b: sub r8d, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x1801d723e: sub r8d, eax
    *(bytes<0>*)<sym> = t775;

    // 0x1801d7259: and r13d, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x1801d725c: and r11d, r10d
    *(bytes<0>*)<sym> = t777;

    // 0x1801d725f: and r9d, r10d
    *(bytes<0>*)<sym> = t778;

    // 0x1801d726d: cmp r14d, r11d
    *(bytes<0>*)<sym> = t779;

    // 0x1801d7274: add edx, esi
    *(bytes<0>*)<sym> = t780;

    // 0x1801d7279: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t781;

    // 0x1801d7283: and r14d, esi
    *(bytes<0>*)<sym> = t782;

    // 0x1801d7286: or r14d, r10d
    *(bytes<0>*)<sym> = t783;

    // 0x1801d728b: cmp r9d, r11d
    *(bytes<0>*)<sym> = t784;

    // 0x1801d7291: add ebx, eax
    *(bytes<0>*)<sym> = t785;

    // 0x1801d7293: neg ebx
    *(bytes<0>*)<sym> = t786;

    // 0x1801d7297: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t787;

    // 0x1801d72a1: and esi, eax
    *(bytes<0>*)<sym> = t788;

    // 0x1801d72a3: or esi, edx
    *(bytes<0>*)<sym> = t789;

    // 0x1801d72a5: add esi, r13d
    *(bytes<0>*)<sym> = t790;

    // 0x1801d72a8: add ecx, r8d
    *(bytes<0>*)<sym> = t791;

    // 0x1801d72ab: add ecx, r14d
    *(bytes<0>*)<sym> = t792;

    // 0x1801d72ae: sub ecx, esi
    *(bytes<0>*)<sym> = t793;

    // 0x1801d72f4: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t794;
    *(uint8_t*)0x7fff001fedfe = t795;
    *(uint8_t*)0x7fff001fedfd = t796;
    *(uint8_t*)0x7fff001fedfc = t797;
    *(uint8_t*)0x7fff001fedfb = t798;
    *(uint8_t*)0x7fff001fedfa = t799;
    *(uint8_t*)0x7fff001fedf9 = t800;
    *(uint64_t*)0x7fff001fedf8 = v8718;

    // 0x1801d738a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t801;
    *(uint8_t*)0x7fff001fee2e = t802;
    *(uint8_t*)0x7fff001fee2d = t803;
    *(uint8_t*)0x7fff001fee2c = t804;
    *(uint8_t*)0x7fff001fee2b = t805;
    *(uint8_t*)0x7fff001fee2a = t806;
    *(uint8_t*)0x7fff001fee29 = t807;
    *(uint64_t*)0x7fff001fee28 = v8878;

    // 0x1801d73a9: mov r12d, edx
    *(bytes<0>*)<sym> = t808;

    // 0x1801d73b1: and r12d, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x1801d73bd: lea ecx, [r11 + rdx]
    *(bytes<0>*)<sym> = t808;

    // 0x1801d73c7: and r15d, ebx
    *(bytes<0>*)<sym> = t810;

    // 0x1801d73d1: mov edx, eax
    *(bytes<0>*)<sym> = t811;

    // 0x1801d73d3: and edx, ebx
    *(bytes<0>*)<sym> = t812;

    // 0x1801d73d5: lea r9d, [rcx + rax]
    *(bytes<0>*)<sym> = t813;

    // 0x1801d73dc: and r9d, ebx
    *(bytes<0>*)<sym> = t814;

    // 0x1801d73e3: mov esi, eax
    *(bytes<0>*)<sym> = t815;

    // 0x1801d73e5: and esi, ebx
    *(bytes<0>*)<sym> = t816;

    // 0x1801d73e7: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = t817;
    *(uint8_t*)0x7fff001fedca = t818;
    *(uint8_t*)0x7fff001fedc9 = t819;
    *(uint32_t*)0x7fff001fedc8 = v9013;

    // 0x1801d73ee: mov r14d, r10d
    *(bytes<0>*)<sym> = t820;

    // 0x1801d73f1: and r14d, ebx
    *(bytes<0>*)<sym> = t821;

    // 0x1801d7403: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d740c: cmp edx, r9d
    *(bytes<0>*)<sym> = t822;

    // 0x1801d7413: mov edx, r12d
    *(bytes<0>*)<sym> = t823;

    // 0x1801d7416: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = t823;

    // 0x1801d741d: and ecx, r13d
    *(bytes<0>*)<sym> = t810;

    // 0x1801d7423: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d742a: add r10d, esi
    *(bytes<0>*)<sym> = t820;

    // 0x1801d742d: add eax, r10d
    *(bytes<0>*)<sym> = t824;

    // 0x1801d7434: add eax, edx
    *(bytes<0>*)<sym> = t825;

    // 0x1801d7458: and r15d, r13d
    *(bytes<0>*)<sym> = t826;

    // 0x1801d745f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9236;

    // 0x1801d7478: and ecx, r13d
    *(bytes<0>*)<sym> = t827;

    // 0x1801d747d: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d7488: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d749a: cmp dword ptr [rbp - 0x68], r15d
    *(bytes<0>*)<sym> = t828;

    // 0x1801d74a8: and r13d, r10d
    *(bytes<0>*)<sym> = t829;

    // 0x1801d74ab: mov ebx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t823;

    // 0x1801d74ae: add r10d, ebx
    *(bytes<0>*)<sym> = t830;

    // 0x1801d74b3: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t831;

    // 0x1801d74bd: and edx, ebx
    *(bytes<0>*)<sym> = t832;

    // 0x1801d74bf: or edx, esi
    *(bytes<0>*)<sym> = t833;

    // 0x1801d74c3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d74d1: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t834;
    *(uint8_t*)0x7fff001fee46 = t835;
    *(uint8_t*)0x7fff001fee45 = t836;
    *(uint8_t*)0x7fff001fee44 = t837;
    *(uint8_t*)0x7fff001fee43 = t838;
    *(uint8_t*)0x7fff001fee42 = t839;
    *(uint8_t*)0x7fff001fee41 = t840;
    *(uint64_t*)0x7fff001fee40 = v9445;

    // 0x1801d74d8: mov qword ptr [r10 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t841;
    *(uint8_t*)0x7fff001fee7e = t842;
    *(uint8_t*)0x7fff001fee7d = t843;
    *(uint8_t*)0x7fff001fee7c = t844;
    *(uint8_t*)0x7fff001fee7b = t845;
    *(uint8_t*)0x7fff001fee7a = t846;
    *(uint8_t*)0x7fff001fee79 = t847;
    *(uint64_t*)0x7fff001fee78 = v9458;

    // 0x1801d74e0: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t848;
    *(uint8_t*)0x7fff001feebe = t849;
    *(uint8_t*)0x7fff001feebd = t850;
    *(uint8_t*)0x7fff001feebc = t851;
    *(uint8_t*)0x7fff001feebb = t852;
    *(uint8_t*)0x7fff001feeba = t853;
    *(uint8_t*)0x7fff001feeb9 = t854;
    *(uint64_t*)0x7fff001feeb8 = v9471;

    // 0x1801d74e8: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t855;
    *(uint8_t*)0x7fff001feec6 = t856;
    *(uint8_t*)0x7fff001feec5 = t857;
    *(uint8_t*)0x7fff001feec4 = t858;
    *(uint8_t*)0x7fff001feec3 = t859;
    *(uint8_t*)0x7fff001feec2 = t860;
    *(uint8_t*)0x7fff001feec1 = t861;
    *(uint64_t*)0x7fff001feec0 = v9484;

    // 0x1801d74fa: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d750b: add eax, r11d
    *(bytes<0>*)<sym> = t862;

    // 0x1801d7514: add eax, edx
    *(bytes<0>*)<sym> = t863;

    // 0x1801d7554: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t864;
    *(uint8_t*)0x7fff001fedee = t865;
    *(uint8_t*)0x7fff001feded = t866;
    *(uint8_t*)0x7fff001fedec = t867;
    *(uint8_t*)0x7fff001fedeb = t692;
    *(uint8_t*)0x7fff001fedea = t693;
    *(uint8_t*)0x7fff001fede9 = t694;
    *(uint64_t*)0x7fff001fede8 = v9661;

    // 0x1801d755f: mov qword ptr [r10 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t868;
    *(uint8_t*)0x7fff001feee6 = t869;
    *(uint8_t*)0x7fff001feee5 = t870;
    *(uint8_t*)0x7fff001feee4 = t871;
    *(uint8_t*)0x7fff001feee3 = t872;
    *(uint8_t*)0x7fff001feee2 = t873;
    *(uint8_t*)0x7fff001feee1 = t874;
    *(uint64_t*)0x7fff001feee0 = v9683;

    // 0x1801d7617: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d7620: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d7646: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10023;

    // 0x1801d7666: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t875;
    *(uint8_t*)0x7fff001fefbe = t876;
    *(uint8_t*)0x7fff001fefbd = t877;
    *(uint8_t*)0x7fff001fefbc = t878;
    *(uint8_t*)0x7fff001fefbb = t879;
    *(uint8_t*)0x7fff001fefba = t880;
    *(uint8_t*)0x7fff001fefb9 = t881;
    *(uint64_t*)0x7fff001fefb8 = v10058;

    // 0x1801d76bd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10127;

    // 0x1801d76c4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10146;

    // 0x1801d77c3: mov qword ptr [rdx + 0x190], r12
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10381;

    // 0x1801d77e4: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t882;
    *(uint8_t*)0x7fff001fefde = t883;
    *(uint8_t*)0x7fff001fefdd = t884;
    *(uint8_t*)0x7fff001fefdc = t885;
    *(uint8_t*)0x7fff001fefdb = t886;
    *(uint8_t*)0x7fff001fefda = t887;
    *(uint8_t*)0x7fff001fefd9 = t888;
    *(uint64_t*)0x7fff001fefd8 = v10432;

    // 0x1801d781d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t889;
    *(uint8_t*)0x7fff001fefe6 = t890;
    *(uint8_t*)0x7fff001fefe5 = t891;
    *(uint8_t*)0x7fff001fefe4 = t892;
    *(uint8_t*)0x7fff001fefe3 = t893;
    *(uint8_t*)0x7fff001fefe2 = t894;
    *(uint8_t*)0x7fff001fefe1 = t895;
    *(uint64_t*)0x7fff001fefe0 = v10493;

    // 0x1803f2cd8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x1803f2cdd;

    // 0x1803f2ce5: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x1803f2cea;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t896;
    *(uint8_t*)0x7fff001feff6 = t897;
    *(uint8_t*)0x7fff001feff5 = t898;
    *(uint8_t*)0x7fff001feff4 = t899;
    *(uint8_t*)0x7fff001feff3 = t900;
    *(uint8_t*)0x7fff001feff2 = t901;
    *(uint8_t*)0x7fff001feff1 = t902;
    *(uint64_t*)0x7fff001feff0 = v10672;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t903;
    *(uint8_t*)0x7fff001fefee = t904;
    *(uint8_t*)0x7fff001fefed = t905;
    *(uint8_t*)0x7fff001fefec = t906;
    *(uint8_t*)0x7fff001fefeb = t907;
    *(uint8_t*)0x7fff001fefea = t908;
    *(uint8_t*)0x7fff001fefe9 = t909;
    *(uint64_t*)0x7fff001fefe8 = v10630;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t910;
    *(uint8_t*)0x7fff001fefe6 = t911;
    *(uint8_t*)0x7fff001fefe5 = t912;
    *(uint8_t*)0x7fff001fefe4 = t913;
    *(uint8_t*)0x7fff001fefe3 = t914;
    *(uint8_t*)0x7fff001fefe2 = t915;
    *(uint8_t*)0x7fff001fefe1 = t916;
    *(uint64_t*)0x7fff001fefe0 = v10664;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t917;
```
