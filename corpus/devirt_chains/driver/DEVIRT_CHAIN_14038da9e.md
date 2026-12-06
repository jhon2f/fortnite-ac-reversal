# Devirtualized pseudocode — chain driver_14038da9e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038da9e` |
| seed | `0x931337eab004355a` |
| insns_emulated | `3846` |
| expected_insns | `1302` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x32d9e8de9b335308` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1261 |
| raw mem_writes | 6271 |
| stmts after lifting | 2714 |
| constant-only writes before fold | 1621 |
| constant-only writes after fold  | 1621 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 952 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x32d9e8de9b333fe2
   rcx = 0xa20f45fab90c68d8
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff0e0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x32d9e8de9b33530a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2800)
    t2 = zext<?>(v2803)
    t3 = zext<?>(v2811)
    t4 = zext<?>(v2814)
    t5 = (v2822 >> 0x16)
    t6 = zext<?>(v2831)
    t7 = zext<?>(v2834)
    t8 = zext<?>(v2850)
    t9 = zext<?>(v2861)
   t10 = (v2851 << 0x16)
   t11 = (v2815 | v2869)
   t12 = (v2796 >> 0x2c)
   t13 = zext<?>(v2898)
   t14 = (v2899 << 0x2c)
   t15 = (v2876 & v2914)
   t16 = (v2916 | v2907)
   t17 = (v3042 - v2923)
   t18 = (v6693 - v6685)
   t19 = (v6681 + v6703)
   t20 = (v6664 - v6707)
   t21 = (v6727 & v6729)
   t22 = (v6731 + v6731)
   t23 = (v6746 + v6729)
   t24 = (v6748 - v6738)
   t25 = -(v6685)
   t26 = (v6796 - v6715)
   t27 = (v6828 & v6826)
   t28 = (v6756 & v6826)
   t29 = (v6844 >> 0x23)
   t30 = (v6729 >> 0x22)
   t31 = zext<?>(v6860)
   t32 = (v6758 & v6826)
   t33 = concat(0x0, (((~(v6886) & ~(v6890)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v6894)
   t35 = zext<?>(v6910)
   t36 = zext<?>(v6919)
   t37 = zext<?>(v6928)
   t38 = (v6929 << 0x23)
   t39 = (v6870 - v6685)
   t40 = (v6944 + v6937)
   t41 = (v6952 - v6715)
   t42 = (v6715 + v6685)
   t43 = (v7002 - v7018)
   t44 = (v7010 + v7018)
   t45 = (v7089 - v7087)
   t46 = (v7353 - v7087)
   t47 = (v7391 + v7384)
   t48 = (v7087 + v7421)
   t49 = -(v7421)
   t50 = zext<?>(v7883)
   t51 = zext<?>(v7891)
   t52 = zext<?>(v7917)
   t53 = zext<?>(v7920)
   t54 = zext<?>(v7930)
   t55 = (v7945 >> 0x1c)
   t56 = zext<?>(v7954)
   t57 = zext<?>(v7957)
   t58 = zext<?>(v7974)
   t59 = zext<?>(v7977)
   t60 = concat(0x0, (((~(v8011) & ~(v8015)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v8029)
   t62 = zext<?>(v8045)
   t63 = zext<?>(v8054)
   t64 = (v8046 << 0x1c)
   t65 = (v8083 >> 0x38)
   t66 = concat(0x0, extract<7:0>(v8085))
   t67 = concat(extract<63:8>(v7958), 0x0)
   t68 = concat(0x0, (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v8169)
   t70 = zext<?>(v8178)
   t71 = concat(extract<63:8>(v8179), ((v8192 == 1) ? 0x1 : 0x0))
   t72 = (v8212 & v8069)
   t73 = concat(0x0, ((((~(v8011) & ~(v8015)) == 1) ? 0x1 : 0x0) & ((v8192 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, (((((~(v8011) & ~(v8015)) == 1) ? 0x1 : 0x0) & ((v8192 == 1) ? 0x1 : 0x0)) | (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, ((((((~(v8011) & ~(v8015)) == 1) ? 0x1 : 0x0) & ((v8192 == 1) ? 0x1 : 0x0)) | (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8085)))
   t76 = zext<?>(v8243)
   t77 = concat(extract<63:16>(v8244), (zext<16>(((((((~(v8011) & ~(v8015)) == 1) ? 0x1 : 0x0) & ((v8192 == 1) ? 0x1 : 0x0)) | (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8085))) * 0xc3))
   t78 = concat(0x0, (extract<7:0>(v8085) + extract<7:0>((zext<16>(((((((~(v8011) & ~(v8015)) == 1) ? 0x1 : 0x0) & ((v8192 == 1) ? 0x1 : 0x0)) | (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8085))) * 0xc3))))
   t79 = zext<?>(v8259)
   t80 = (v8260 << 0x38)
   t81 = (v8214 | v8262)
   t82 = (v8285 - v8269)
   t83 = (v8269 + v8306)
   t84 = zext<?>(v8342)
   t85 = zext<?>(v8347)
   t86 = zext<?>(v8355)
   t87 = (v8385 >> 0x16)
   t88 = zext<?>(v8394)
   t89 = zext<?>(v8397)
   t90 = zext<?>(v8405)
   t91 = zext<?>(v8408)
   t92 = concat(0x0, (((~(v8442) & ~(v8446)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v8460)
   t94 = zext<?>(v8476)
   t95 = zext<?>(v8485)
   t96 = (v8477 << 0x16)
   t97 = (v8340 >> 0x2c)
   t98 = zext<?>(v8523)
   t99 = concat(0x0, (((~(v8595) & ~(v8599)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v8681)
  t101 = zext<?>(v8690)
  t102 = concat(0x0, ((v8711 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v8715)
  t104 = zext<?>(v8723)
  t105 = zext<?>(v8731)
  t106 = zext<?>(v8742)
  t107 = zext<?>(v8759)
  t108 = (v8770 & v8768)
  t109 = (v8760 << 0x2c)
  t110 = (v8772 | v8779)
  t111 = -(v8855)
  t112 = (v8880 - v8855)
  t113 = (v8882 + v7589)
  t114 = (v8890 - v8876)
  t115 = (v8908 + v8876)
  t116 = (v8855 + v8912)
  t117 = -(v8912)
  t118 = (v9116 * v8793)
  t119 = (v9120 - v9124)
  t120 = (v9118 - v9124)
  t121 = (v9170 - v9162)
  t122 = (v9202 + v9186)
  t123 = (v9747 * v9745)
  t124 = (v9753 >> 0x20)
  t125 = (v9762 >> 0x3c)
  t126 = (v9755 >> (zext<64>(extract<7:0>(v9764)) & 0x3f))
  t127 = (v9771 ^ v9749)
  t128 = (v9778 * v9745)
  t129 = (v9785 ^ v9741)
  t130 = (v9809 * v9789)
  t131 = (v9815 ^ v9741)
  t132 = (v9817 ^ v9811)
  t133 = (v9789 * v9743)
  t134 = (v9835 - v9831)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2054)
  t150 = extract<55:48>(v2054)
  t151 = extract<47:40>(v2054)
  t152 = extract<39:32>(v2054)
  t153 = extract<31:24>(v2054)
  t154 = extract<23:16>(v2054)
  t155 = extract<15:8>(v2054)
  t156 = extract<63:56>(v2058)
  t157 = extract<55:48>(v2058)
  t158 = extract<47:40>(v2058)
  t159 = extract<39:32>(v2058)
  t160 = extract<31:24>(v2058)
  t161 = extract<23:16>(v2058)
  t162 = extract<15:8>(v2058)
  t163 = extract<63:56>(v2056)
  t164 = extract<55:48>(v2056)
  t165 = extract<47:40>(v2056)
  t166 = extract<39:32>(v2056)
  t167 = extract<31:24>(v2056)
  t168 = extract<23:16>(v2056)
  t169 = extract<15:8>(v2056)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2053)
  t178 = extract<55:48>(v2053)
  t179 = extract<47:40>(v2053)
  t180 = extract<39:32>(v2053)
  t181 = extract<31:24>(v2053)
  t182 = extract<23:16>(v2053)
  t183 = extract<15:8>(v2053)
  t184 = extract<63:56>(v2055)
  t185 = extract<55:48>(v2055)
  t186 = extract<47:40>(v2055)
  t187 = extract<39:32>(v2055)
  t188 = extract<31:24>(v2055)
  t189 = extract<23:16>(v2055)
  t190 = extract<15:8>(v2055)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v2403)
  t199 = extract<55:48>(v2403)
  t200 = extract<47:40>(v2403)
  t201 = extract<39:32>(v2403)
  t202 = extract<31:24>(v2403)
  t203 = extract<23:16>(v2403)
  t204 = extract<15:8>(v2403)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<31:0>(v2796)
  t220 = (v2800 & 0x3fffff)
  t221 = extract<31:0>((0x20 + v2796))
  t222 = (v2811 & 0x3fffff)
  t223 = extract<31:0>(v2824)
  t224 = (v2831 & 0x3fffff)
  t225 = (v2814 - v2803)
  t226 = (extract<31:0>(v2824) + zext<?>(v2844))
  t227 = (v2850 & 0x3fffff)
  t228 = (v2861 - v2834)
  t229 = (extract<31:0>(v2883) + zext<?>(v2892))
  t230 = extract<63:56>(v3485)
  t231 = extract<55:48>(v3485)
  t232 = extract<47:40>(v3485)
  t233 = extract<39:32>(v3485)
  t234 = extract<31:24>(v3485)
  t235 = extract<23:16>(v3485)
  t236 = extract<15:8>(v3485)
  t237 = extract<63:56>(v3498)
  t238 = extract<55:48>(v3498)
  t239 = extract<47:40>(v3498)
  t240 = extract<39:32>(v3498)
  t241 = extract<31:24>(v3498)
  t242 = extract<23:16>(v3498)
  t243 = extract<15:8>(v3498)
  t244 = extract<63:56>(v3524)
  t245 = extract<55:48>(v3524)
  t246 = extract<47:40>(v3524)
  t247 = extract<39:32>(v3524)
  t248 = extract<31:24>(v3524)
  t249 = extract<23:16>(v3524)
  t250 = extract<15:8>(v3524)
  t251 = extract<63:56>(v3537)
  t252 = extract<55:48>(v3537)
  t253 = extract<47:40>(v3537)
  t254 = extract<39:32>(v3537)
  t255 = extract<31:24>(v3537)
  t256 = extract<23:16>(v3537)
  t257 = extract<15:8>(v3537)
  t258 = extract<63:56>(v3589)
  t259 = extract<55:48>(v3589)
  t260 = extract<47:40>(v3589)
  t261 = extract<39:32>(v3589)
  t262 = extract<31:24>(v3589)
  t263 = extract<23:16>(v3589)
  t264 = extract<15:8>(v3589)
  t265 = extract<63:56>(v3602)
  t266 = extract<55:48>(v3602)
  t267 = extract<47:40>(v3602)
  t268 = extract<39:32>(v3602)
  t269 = extract<31:24>(v3602)
  t270 = extract<23:16>(v3602)
  t271 = extract<15:8>(v3602)
  t272 = extract<63:56>(v3615)
  t273 = extract<55:48>(v3615)
  t274 = extract<47:40>(v3615)
  t275 = extract<39:32>(v3615)
  t276 = extract<31:24>(v3615)
  t277 = extract<23:16>(v3615)
  t278 = extract<15:8>(v3615)
  t279 = extract<63:56>(v3628)
  t280 = extract<55:48>(v3628)
  t281 = extract<47:40>(v3628)
  t282 = extract<39:32>(v3628)
  t283 = extract<31:24>(v3628)
  t284 = extract<23:16>(v3628)
  t285 = extract<15:8>(v3628)
  t286 = extract<63:56>(v3641)
  t287 = extract<55:48>(v3641)
  t288 = extract<47:40>(v3641)
  t289 = extract<39:32>(v3641)
  t290 = extract<31:24>(v3641)
  t291 = extract<23:16>(v3641)
  t292 = extract<15:8>(v3641)
  t293 = extract<63:56>(v3654)
  t294 = extract<55:48>(v3654)
  t295 = extract<47:40>(v3654)
  t296 = extract<39:32>(v3654)
  t297 = extract<31:24>(v3654)
  t298 = extract<23:16>(v3654)
  t299 = extract<15:8>(v3654)
  t300 = (extract<31:0>(v6853) & 0x13cbdb94)
  t301 = (v6870 - v6837)
  t302 = (extract<31:0>(v6892) | v6860)
  t303 = (v6837 - v6830)
  t304 = (extract<31:0>(v6846) + zext<?>(v6904))
  t305 = (v6910 - v6894)
  t306 = (v6919 + 0x19e5edca)
  t307 = extract<63:56>(v7042)
  t308 = extract<55:48>(v7042)
  t309 = extract<47:40>(v7042)
  t310 = extract<39:32>(v7042)
  t311 = extract<31:24>(v7042)
  t312 = extract<23:16>(v7042)
  t313 = extract<15:8>(v7042)
  t314 = extract<31:0>(v7881)
  t315 = (v7917 & 0xfffffff)
  t316 = (v7891 & 0xfffffff)
  t317 = extract<31:0>(v7947)
  t318 = (v7954 & 0xfffffff)
  t319 = -(v7930)
  t320 = (v7974 & 0xfffffff)
  t321 = -(extract<31:0>(v8017))
  t322 = (0xfffffff & v8045)
  t323 = (v8054 - v8029)
  t324 = (v7977 + extract<31:0>(v8017))
  t325 = -(v8169)
  t326 = (v8178 & 0xfffffff)
  t327 = extract<31:0>(v8235)
  t328 = (extract<7:0>(v8085) + extract<7:0>((zext<16>(((((((~(v8011) & ~(v8015)) == 1) ? 0x1 : 0x0) & ((v8192 == 1) ? 0x1 : 0x0)) | (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8085))) * 0xc3)))
  t329 = zext<?>(v8258)
  t330 = extract<63:56>(v8287)
  t331 = extract<55:48>(v8287)
  t332 = extract<47:40>(v8287)
  t333 = extract<39:32>(v8287)
  t334 = extract<31:24>(v8287)
  t335 = extract<23:16>(v8287)
  t336 = extract<15:8>(v8287)
  t337 = extract<63:56>(v8306)
  t338 = extract<55:48>(v8306)
  t339 = extract<47:40>(v8306)
  t340 = extract<39:32>(v8306)
  t341 = extract<31:24>(v8306)
  t342 = extract<23:16>(v8306)
  t343 = extract<15:8>(v8306)
  t344 = extract<63:56>(v8321)
  t345 = extract<55:48>(v8321)
  t346 = extract<47:40>(v8321)
  t347 = extract<39:32>(v8321)
  t348 = extract<31:24>(v8321)
  t349 = extract<23:16>(v8321)
  t350 = extract<15:8>(v8321)
  t351 = extract<31:0>(v8340)
  t352 = (v8342 & 0x3fffff)
  t353 = (v7891 & 0x3fffff)
  t354 = extract<31:0>(v8387)
  t355 = (v8394 & 0x3fffff)
  t356 = -(v8355)
  t357 = (v8405 & 0x3fffff)
  t358 = -(extract<31:0>(v8448))
  t359 = (0x3fffff & v8476)
  t360 = extract<31:0>(v8507)
  t361 = (v8485 - v8460)
  t362 = extract<63:56>(v8616)
  t363 = extract<55:48>(v8616)
  t364 = extract<47:40>(v8616)
  t365 = extract<39:32>(v8616)
  t366 = extract<31:24>(v8616)
  t367 = extract<23:16>(v8616)
  t368 = extract<15:8>(v8616)
  t369 = extract<63:56>(v7451)
  t370 = extract<55:48>(v7451)
  t371 = extract<47:40>(v7451)
  t372 = extract<39:32>(v7451)
  t373 = extract<31:24>(v7451)
  t374 = extract<23:16>(v7451)
  t375 = extract<15:8>(v7451)
  t376 = (v8408 + extract<31:0>(v8448))
  t377 = -(v8681)
  t378 = (v8690 & 0x3fffff)
  t379 = (extract<31:0>(v8713) & extract<31:0>(v8448))
  t380 = (v8715 | extract<31:0>(v8679))
  t381 = (v8723 + v8523)
  t382 = (v8742 - v8731)
  t383 = extract<63:56>(v9072)
  t384 = extract<55:48>(v9072)
  t385 = extract<47:40>(v9072)
  t386 = extract<39:32>(v9072)
  t387 = extract<31:24>(v9072)
  t388 = extract<23:16>(v9072)
  t389 = extract<15:8>(v9072)
  t390 = extract<63:56>(v9206)
  t391 = extract<55:48>(v9206)
  t392 = extract<47:40>(v9206)
  t393 = extract<39:32>(v9206)
  t394 = extract<31:24>(v9206)
  t395 = extract<23:16>(v9206)
  t396 = extract<15:8>(v9206)
  t397 = extract<63:56>(v9350)
  t398 = extract<55:48>(v9350)
  t399 = extract<47:40>(v9350)
  t400 = extract<39:32>(v9350)
  t401 = extract<31:24>(v9350)
  t402 = extract<23:16>(v9350)
  t403 = extract<15:8>(v9350)
  t404 = extract<63:56>(v9385)
  t405 = extract<55:48>(v9385)
  t406 = extract<47:40>(v9385)
  t407 = extract<39:32>(v9385)
  t408 = extract<31:24>(v9385)
  t409 = extract<23:16>(v9385)
  t410 = extract<15:8>(v9385)
  t411 = extract<63:56>(v9404)
  t412 = extract<55:48>(v9404)
  t413 = extract<47:40>(v9404)
  t414 = extract<39:32>(v9404)
  t415 = extract<31:24>(v9404)
  t416 = extract<23:16>(v9404)
  t417 = extract<15:8>(v9404)
  t418 = extract<63:56>(v9617)
  t419 = extract<55:48>(v9617)
  t420 = extract<47:40>(v9617)
  t421 = extract<39:32>(v9617)
  t422 = extract<31:24>(v9617)
  t423 = extract<23:16>(v9617)
  t424 = extract<15:8>(v9617)
  t425 = extract<63:56>(v9625)
  t426 = extract<55:48>(v9625)
  t427 = extract<47:40>(v9625)
  t428 = extract<39:32>(v9625)
  t429 = extract<31:24>(v9625)
  t430 = extract<23:16>(v9625)
  t431 = extract<15:8>(v9625)
  t432 = extract<63:56>(v9657)
  t433 = extract<55:48>(v9657)
  t434 = extract<47:40>(v9657)
  t435 = extract<39:32>(v9657)
  t436 = extract<31:24>(v9657)
  t437 = extract<23:16>(v9657)
  t438 = extract<15:8>(v9657)
  t439 = extract<63:56>(v9655)
  t440 = extract<55:48>(v9655)
  t441 = extract<47:40>(v9655)
  t442 = extract<39:32>(v9655)
  t443 = extract<31:24>(v9655)
  t444 = extract<23:16>(v9655)
  t445 = extract<15:8>(v9655)
  t446 = extract<63:56>(v9611)
  t447 = extract<55:48>(v9611)
  t448 = extract<47:40>(v9611)
  t449 = extract<39:32>(v9611)
  t450 = extract<31:24>(v9611)
  t451 = extract<23:16>(v9611)
  t452 = extract<15:8>(v9611)
  t453 = extract<7:0>(v9837)
  t454 = (0x2 * extract<7:0>(v9837))
  t455 = (0x3 * extract<7:0>(v9837))
  t456 = (0x4 * extract<7:0>(v9837))
  t457 = (0x5 * extract<7:0>(v9837))
  t458 = (0x6 * extract<7:0>(v9837))
  t459 = (0x7 * extract<7:0>(v9837))
  t460 = (0x8 * extract<7:0>(v9837))
  t461 = (0x9 * extract<7:0>(v9837))
  t462 = (0xa * extract<7:0>(v9837))
  t463 = (0xb * extract<7:0>(v9837))
  t464 = (0xc * extract<7:0>(v9837))
  t465 = (0xd * extract<7:0>(v9837))
  t466 = (0xe * extract<7:0>(v9837))
  t467 = (0xf * extract<7:0>(v9837))
  t468 = (0x10 * extract<7:0>(v9837))
  t469 = (0x11 * extract<7:0>(v9837))
  t470 = (0x12 * extract<7:0>(v9837))
  t471 = (0x13 * extract<7:0>(v9837))
  t472 = (0x14 * extract<7:0>(v9837))
  t473 = (0x15 * extract<7:0>(v9837))
  t474 = (0x16 * extract<7:0>(v9837))
  t475 = (0x17 * extract<7:0>(v9837))
  t476 = (0x18 * extract<7:0>(v9837))
  t477 = (0x19 * extract<7:0>(v9837))
  t478 = (0x1a * extract<7:0>(v9837))
  t479 = (0x1b * extract<7:0>(v9837))
  t480 = (0x1c * extract<7:0>(v9837))
  t481 = (0x1d * extract<7:0>(v9837))
  t482 = (0x1e * extract<7:0>(v9837))
  t483 = (0x1f * extract<7:0>(v9837))
  t484 = (0x20 * extract<7:0>(v9837))
  t485 = (0x21 * extract<7:0>(v9837))
  t486 = (0x22 * extract<7:0>(v9837))
  t487 = (0x23 * extract<7:0>(v9837))
  t488 = (0x24 * extract<7:0>(v9837))
  t489 = (0x25 * extract<7:0>(v9837))
  t490 = (0x26 * extract<7:0>(v9837))
  t491 = (0x27 * extract<7:0>(v9837))
  t492 = (0x28 * extract<7:0>(v9837))
  t493 = (0x29 * extract<7:0>(v9837))
  t494 = (0x2a * extract<7:0>(v9837))
  t495 = (0x2b * extract<7:0>(v9837))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14271b1f4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408c5f59: mov rbp, rsp
    rbp = v2770;

    // 0x1408c5f63: mov r14, r12
    r14 = v2673;

    // 0x1408c5f66: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1408c5f6e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1408c5f7b: mov edx, ecx
    rdx = t1;

    // 0x1408c5f7d: and edx, ebx
    rdx = t2;

    // 0x1408c5f7f: lea eax, [rcx + 0x20]
    rax = t3;

    // 0x1408c5f82: and eax, ebx
    rax = t4;

    // 0x1408c5f84: mov rsi, rcx
    rsi = v2796;

    // 0x1408c5f87: shr rsi, 0x16
    rsi = t5;

    // 0x1408c5f8b: mov edi, esi
    rdi = t6;

    // 0x1408c5f8d: and edi, ebx
    rdi = t7;

    // 0x1408c5f91: adc esi, 0
    rsi = t8;

    // 0x1408c5f94: mov edx, esi
    rdx = t8;

    // 0x1408c5f96: and edx, ebx
    rdx = t9;

    // 0x1408c5f98: shl rsi, 0x16
    rsi = t10;

    // 0x1408c5f9c: or rax, rsi
    rax = t11;

    // 0x1408c5f9f: shr rcx, 0x2c
    rcx = t12;

    // 0x1408c5fa5: adc ecx, 0
    rcx = t13;

    // 0x1408c5fa8: shl rcx, 0x2c
    rcx = t14;

    // 0x1408c5fb6: and rax, rdx
    rax = t15;

    // 0x1408c5fb9: or rax, rcx
    rax = t16;

    // 0x1408c5fbc: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1408c5fd6: mov rdi, rdx
    rdi = v2949;

    // 0x1408c6011: or rsi, rdi
    rsi = v2951;

    // 0x1408c601b: sub rdx, rax
    rdx = t17;

    // 0x1408c6028: mov rdi, r8
    rdi = v2794;

    // 0x1408c602b: mov r10, r8
    r10 = v2794;

    // 0x1408c602e: xor r10, r9
    r10 = v3052;

    // 0x1408c6035: mov rcx, r10
    rcx = v3065;

    // 0x1408c603c: mov r8, r10
    r8 = v3065;

    // 0x1408c6046: imul rdx, rsi
    rdx = v3044;

    // 0x1408c605b: mov r10, rdi
    r10 = v3054;

    // 0x1408c605e: xor r10, r9
    r10 = v3109;

    // 0x1408c6065: mov rcx, r10
    rcx = v3120;

    // 0x1408c606c: mov rsi, r10
    rsi = v3120;

    // 0x1408c608a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1408c609d: mov rbx, r13
    rbx = v3182;

    // 0x1408c60da: mov r10, rdi
    r10 = v3054;

    // 0x1408c60e4: mov r15, rdi
    r15 = v3054;

    // 0x1408c60e7: xor r15, r8
    r15 = v3259;

    // 0x1408c60ee: mov rcx, r15
    rcx = v3283;

    // 0x1408c60f5: mov r12, r15
    r12 = v3283;

    // 0x1408c6127: or rcx, r9
    rcx = v3239;

    // 0x1408c6138: mov r15, r10
    r15 = v3261;

    // 0x1408c613b: xor r15, r9
    r15 = v3386;

    // 0x1408c6142: mov rcx, r15
    rcx = v3397;

    // 0x1408c6149: mov r12, r15
    r12 = v3397;

    // 0x1408c6150: shr r12, cl
    r12 = v3412;

    // 0x1408c6174: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x1408c617e: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x1408c6189: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x1408c619c: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2054;

    // 0x1408c61a7: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x1408c61d1: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x1408c61df: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x1408c61ed: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x1408c61fb: mov rcx, qword ptr [r14 + 0x100]
    rcx = v2055;

    // 0x1408c6206: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x1408c6214: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x1408c621f: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x1408c6244: mov r14, rax
    r14 = v3686;

    // 0x1408c6259: mov r9, qword ptr [rbp - 0x10]
    r9 = v3169;

    // 0x1408c626d: mov r8, rdi
    r8 = v3667;

    // 0x1408c6270: xor r8, r12
    r8 = v3733;

    // 0x1408c6277: mov rcx, r8
    rcx = v3744;

    // 0x1408c627e: mov rax, r8
    rax = v3744;

    // 0x1408c62a6: mov r9, rdi
    r9 = v3667;

    // 0x1408c62a9: xor r9, r8
    r9 = v3794;

    // 0x1408c62b0: mov rcx, r9
    rcx = v3805;

    // 0x1408c62b7: mov r12, r9
    r12 = v3805;

    // 0x1408c62be: shr r12, cl
    r12 = v3820;

    // 0x1408c62e2: mov rdx, rdi
    rdx = v3667;

    // 0x1408c62e5: xor rdx, r8
    rdx = v3861;

    // 0x1408c62ec: mov rcx, rdx
    rcx = v3872;

    // 0x1408c62f3: mov r12, rdx
    r12 = v3872;

    // 0x1408c6311: mov rsi, rdi
    rsi = v3667;

    // 0x1408c6314: xor rsi, rdx
    rsi = v3919;

    // 0x1408c631b: mov rcx, rsi
    rcx = v3930;

    // 0x1408c6322: mov r8, rsi
    r8 = v3930;

    // 0x1408c6353: mov rax, r14
    rax = v3693;

    // 0x1408c6356: imul rax, rbx
    rax = v3215;

    // 0x1408c6361: mov r9, rdi
    r9 = v3667;

    // 0x1408c6368: mov rcx, rdi
    rcx = v3667;

    // 0x1408c63d1: mov r15, rcx
    r15 = v4202;

    // 0x1408c63d7: add rbx, r10
    rbx = v4204;

    // 0x1408c63da: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2981;

    // 0x1408c63ec: mov rcx, r8
    rcx = v4232;

    // 0x1408c63f2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3169;

    // 0x1408c63fc: sub rcx, rbx
    rcx = v4254;

    // 0x1408c6412: add r11, rbx
    r11 = v4288;

    // 0x1408c6415: mov r10, qword ptr [rbp - 0x38]
    r10 = v2949;

    // 0x1408c6419: imul rcx, r10
    rcx = v4272;

    // 0x1408c6435: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3576;

    // 0x1408c643c: mov rax, rdx
    rax = v4333;

    // 0x1408c644c: mov r12, qword ptr [rbp - 8]
    r12 = v2930;

    // 0x1408c6470: mov rcx, rdx
    rcx = v4333;

    // 0x1408c6476: mov rdx, r13
    rdx = v4385;

    // 0x1408c6489: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3686;

    // 0x1408c648d: mov rbx, rdi
    rbx = v4413;

    // 0x1408c6490: imul rbx, rdx
    rbx = v4405;

    // 0x1408c649b: add rdx, rsi
    rdx = v4421;

    // 0x1408c64a5: mov rsi, r8
    rsi = v4445;

    // 0x1408c64a8: mov r9, rcx
    r9 = v4383;

    // 0x1408c64d1: sub rsi, rdx
    rsi = v4500;

    // 0x1408c64dd: add rax, rdx
    rax = v4532;

    // 0x1408c64e0: imul rsi, r10
    rsi = v4516;

    // 0x1408c6509: mov rdx, r9
    rdx = v4455;

    // 0x1408c650c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3169;

    // 0x1408c6533: imul r13, rdi
    r13 = v4476;

    // 0x1408c653a: mov rdx, r11
    rdx = v4586;

    // 0x1408c655b: add rax, rsi
    rax = v4671;

    // 0x1408c6561: mov rdx, r14
    rdx = v4226;

    // 0x1408c6564: imul rax, r14
    rax = v4694;

    // 0x1408c6571: imul r8, r10
    r8 = v4716;

    // 0x1408c6575: mov rsi, r10
    rsi = v4304;

    // 0x1408c6596: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3186;

    // 0x1408c65aa: imul rbx, rdi
    rbx = v4779;

    // 0x1408c65ae: mov r10, rdi
    r10 = v4413;

    // 0x1408c65d1: imul rcx, rdx
    rcx = v4820;

    // 0x1408c65d5: mov r8, rdx
    r8 = v4710;

    // 0x1408c65fe: mov rdi, rsi
    rdi = v4744;

    // 0x1408c6601: imul rdx, rsi
    rdx = v4861;

    // 0x1408c6653: add rsi, rdx
    rsi = v4954;

    // 0x1408c6656: imul rsi, r8
    rsi = v4966;

    // 0x1408c665a: mov r15, r8
    r15 = v4832;

    // 0x1408c6690: imul rdx, rdi
    rdx = v5007;

    // 0x1408c66a1: mov rax, qword ptr [rbp - 0xa8]
    rax = v3054;

    // 0x1408c66a8: xor rax, rdx
    rax = v5053;

    // 0x1408c66af: mov rcx, rax
    rcx = v5064;

    // 0x1408c66b6: mov rsi, rax
    rsi = v5064;

    // 0x1408c66c3: mov r8, rsi
    r8 = v5093;

    // 0x1408c66d0: mov rdi, r14
    rdi = v4756;

    // 0x1408c66d3: xor rdi, rsi
    rdi = v5102;

    // 0x1408c66da: mov rcx, rdi
    rcx = v5113;

    // 0x1408c66e1: mov rax, rdi
    rax = v5113;

    // 0x1408c66f3: mov r11, r8
    r11 = v5146;

    // 0x1408c670e: mov rdi, r14
    rdi = v4756;

    // 0x1408c6711: xor rdi, rsi
    rdi = v5177;

    // 0x1408c6718: mov rcx, rdi
    rcx = v5188;

    // 0x1408c671f: mov rdx, rdi
    rdx = v5188;

    // 0x1408c673d: mov rdi, r14
    rdi = v4756;

    // 0x1408c6740: xor rdi, rsi
    rdi = v5235;

    // 0x1408c6747: mov rcx, rdi
    rcx = v5246;

    // 0x1408c674e: mov r8, rdi
    r8 = v5246;

    // 0x1408c6789: imul rdx, r10
    rdx = v5313;

    // 0x1408c67a7: mov r12, r14
    r12 = v4756;

    // 0x1408c67b1: mov r10, r14
    r10 = v4756;

    // 0x1408c67b4: xor r10, r8
    r10 = v5352;

    // 0x1408c67bb: mov rcx, r10
    rcx = v5376;

    // 0x1408c67c2: mov r11, r10
    r11 = v5376;

    // 0x1408c67ef: mov r14, rcx
    r14 = v5450;

    // 0x1408c67fc: mov r10, r12
    r10 = v5354;

    // 0x1408c67ff: xor r10, r8
    r10 = v5454;

    // 0x1408c6806: mov rcx, r10
    rcx = v5465;

    // 0x1408c680d: mov r11, r10
    r11 = v5465;

    // 0x1408c6842: mov r11, qword ptr [rbp - 0x58]
    r11 = v3511;

    // 0x1408c6846: mov rdi, r11
    rdi = v5550;

    // 0x1408c6850: mov rcx, rdi
    rcx = v5561;

    // 0x1408c6857: mov r8, rdi
    r8 = v5561;

    // 0x1408c6865: add r10, rdx
    r10 = v5321;

    // 0x1408c6879: mov rdi, r11
    rdi = v5550;

    // 0x1408c687c: mov rsi, r11
    rsi = v5550;

    // 0x1408c6886: mov rcx, rdi
    rcx = v5626;

    // 0x1408c688d: mov rax, rdi
    rax = v5626;

    // 0x1408c689e: mov rcx, qword ptr [rbp - 8]
    rcx = v2930;

    // 0x1408c68a2: mov r13, r15
    r13 = v4978;

    // 0x1408c68b9: imul r15, rcx
    r15 = v5690;

    // 0x1408c68ea: mov rcx, r11
    rcx = v5747;

    // 0x1408c68f1: mov r14, r11
    r14 = v5747;

    // 0x1408c6928: mov r14, rsi
    r14 = v5617;

    // 0x1408c6932: mov rcx, r14
    rcx = v5834;

    // 0x1408c6939: mov r12, r14
    r12 = v5834;

    // 0x1408c697f: mov r8, rsi
    r8 = v5617;

    // 0x1408c6989: mov rcx, r8
    rcx = v5944;

    // 0x1408c6990: mov r14, r8
    r14 = v5944;

    // 0x1408c69b9: mov rcx, r14
    rcx = v5997;

    // 0x1408c69cf: mov rdi, r13
    rdi = v5668;

    // 0x1408c69e0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4208;

    // 0x1408c69e7: lea rax, [r15 + rdx]
    rax = v5698;

    // 0x1408c6a0e: add r8, r13
    r8 = v6089;

    // 0x1408c6a28: mov rax, rsi
    rax = v5617;

    // 0x1408c6a2b: mov r8, rsi
    r8 = v5617;

    // 0x1408c6a35: mov rcx, r8
    rcx = v6149;

    // 0x1408c6a3c: mov r9, r8
    r9 = v6149;

    // 0x1408c6a53: mov r14, rsi
    r14 = v5617;

    // 0x1408c6a5d: mov rcx, r14
    rcx = v6196;

    // 0x1408c6a64: mov r8, r14
    r8 = v6196;

    // 0x1408c6a86: mov rbx, rsi
    rbx = v5617;

    // 0x1408c6a90: mov rcx, rbx
    rcx = v6258;

    // 0x1408c6a97: mov r14, rbx
    r14 = v6258;

    // 0x1408c6ad2: mov rbx, rsi
    rbx = v5617;

    // 0x1408c6adc: mov rcx, rbx
    rcx = v6341;

    // 0x1408c6ae3: mov r14, rbx
    r14 = v6341;

    // 0x1408c6b04: mov r14, qword ptr [rbp - 0x38]
    r14 = v2949;

    // 0x1408c6b0b: mov rdi, qword ptr [rbp - 8]
    rdi = v2930;

    // 0x1408c6b19: imul r12, rsi
    r12 = v6128;

    // 0x1408c6b37: mov rcx, rax
    rcx = v6452;

    // 0x1408c6b3e: mov rbx, rax
    rbx = v6452;

    // 0x1408c6b58: sub rbx, rdx
    rbx = v6507;

    // 0x1408c6b5b: sub rbx, r13
    rbx = v6515;

    // 0x1408c6b79: add r10, r13
    r10 = v6557;

    // 0x1408c6b97: add rcx, rax
    rcx = v6583;

    // 0x1408c6ba1: mov rsi, rdi
    rsi = v6401;

    // 0x1408c6bac: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4562;

    // 0x1408c6bb3: mov rax, rdi
    rax = v6651;

    // 0x1408c6bb9: mov r9, qword ptr [rbp - 0x110]
    r9 = v3485;

    // 0x1408c6bc0: sub r9, rax
    r9 = v6662;

    // 0x1408c6bc3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5494;

    // 0x1408c6bc7: or rcx, qword ptr [rbp - 0x50]
    rcx = v3686;

    // 0x1408c6bcb: imul rcx, r9
    rcx = v6664;

    // 0x1408c6bcf: add rax, rcx
    rax = v6681;

    // 0x1408c6bd2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3641;

    // 0x1408c6bd6: sub rdx, rax
    rdx = t18;

    // 0x1408c6bd9: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6695;

    // 0x1408c6bde: add rcx, rdx
    rcx = t19;

    // 0x1408c6be1: mov r13, rdx
    r13 = v6703;

    // 0x1408c6be4: sub r9, rcx
    r9 = t20;

    // 0x1408c6bf8: mov r14, qword ptr [rbp - 0x118]
    r14 = v3537;

    // 0x1408c6bff: and rcx, r14
    rcx = t21;

    // 0x1408c6c02: add rcx, rcx
    rcx = t22;

    // 0x1408c6c0f: add rdx, r14
    rdx = t23;

    // 0x1408c6c12: mov r8, rdx
    r8 = v6748;

    // 0x1408c6c15: sub rdx, rcx
    rdx = t24;

    // 0x1408c6c23: mov rcx, r9
    rcx = v6717;

    // 0x1408c6c2e: sub rdi, rax
    rdi = t25;

    // 0x1408c6c31: sub rdi, r13
    rdi = t26;

    // 0x1408c6c34: sub rdi, rcx
    rdi = v6804;

    // 0x1408c6c37: mov r12, qword ptr [rbp - 0x88]
    r12 = v6101;

    // 0x1408c6c4c: mov rbx, r14
    rbx = v6729;

    // 0x1408c6c4f: and rbx, rsi
    rbx = t27;

    // 0x1408c6c52: and r8, rsi
    r8 = t28;

    // 0x1408c6c55: mov r10, r14
    r10 = v6729;

    // 0x1408c6c58: shr r10, 0x23
    r10 = t29;

    // 0x1408c6c5c: shr r14, 0x22
    r14 = t30;

    // 0x1408c6c60: and r14d, 0x13cbdb94
    r14 = t31;

    // 0x1408c6c67: mov r15, r14
    r15 = v6861;

    // 0x1408c6c6a: and rdx, rsi
    rdx = t32;

    // 0x1408c6c73: seta r14b
    r14 = t33;

    // 0x1408c6c77: or r14d, r15d
    r14 = t34;

    // 0x1408c6c7d: adc r10d, 0
    r10 = t35;

    // 0x1408c6c81: sub r10d, r14d
    r10 = t36;

    // 0x1408c6c84: add r10d, 0x19e5edca
    r10 = t37;

    // 0x1408c6c8b: shl r10, 0x23
    r10 = t38;

    // 0x1408c6c8f: sub rdx, rax
    rdx = t39;

    // 0x1408c6c92: add rdx, r10
    rdx = t40;

    // 0x1408c6c95: sub rdx, r13
    rdx = t41;

    // 0x1408c6c98: sub rdx, rcx
    rdx = v6960;

    // 0x1408c6c9b: sub rdx, rdi
    rdx = v6968;

    // 0x1408c6c9e: add rdi, rcx
    rdi = v6792;

    // 0x1408c6ca1: add r13, rax
    r13 = t42;

    // 0x1408c6ca4: mov rax, r9
    rax = v6717;

    // 0x1408c6ca7: sub rax, rdi
    rax = v7000;

    // 0x1408c6caa: add r13, rdi
    r13 = v6992;

    // 0x1408c6cad: imul rdx, qword ptr [rbp - 0x80]
    rdx = v6976;

    // 0x1408c6cb2: sub rax, rdx
    rax = t43;

    // 0x1408c6cb5: add r13, rdx
    r13 = t44;

    // 0x1408c6cbd: add r13, rax
    r13 = v7030;

    // 0x1408c6cc4: mov rax, qword ptr [rbp - 0x28]
    rax = v3669;

    // 0x1408c6cc8: mov r15, qword ptr [rbp - 0x78]
    r15 = v3357;

    // 0x1408c6ccf: mov r13, qword ptr [rbp - 0x30]
    r13 = v3246;

    // 0x1408c6cd8: mov rax, qword ptr [rbp - 8]
    rax = v2930;

    // 0x1408c6cde: mov r9, qword ptr [rbp - 0x130]
    r9 = v3498;

    // 0x1408c6ce5: mov r10, qword ptr [rbp - 0x70]
    r10 = v3615;

    // 0x1408c6ce9: sub r10, r9
    r10 = t45;

    // 0x1408c6cf1: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5432;

    // 0x1408c6d0f: mov r14, r12
    r14 = v6820;

    // 0x1408c6d12: or r14, qword ptr [rbp - 0x98]
    r14 = v6045;

    // 0x1408c6d19: or rcx, r14
    rcx = v7151;

    // 0x1408c6d1c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3054;

    // 0x1408c6d23: mov rsi, r8
    rsi = v7165;

    // 0x1408c6d34: mov rax, rsi
    rax = v7169;

    // 0x1408c6d3a: mov rdi, rax
    rdi = v7180;

    // 0x1408c6d46: mov rdx, r8
    rdx = v7165;

    // 0x1408c6d49: mov rax, r8
    rax = v7165;

    // 0x1408c6d6f: add rax, rdi
    rax = v7185;

    // 0x1408c6d77: add r11, r11
    r11 = v7264;

    // 0x1408c6d84: lea r10, [rax + rsi]
    r10 = v7279;

    // 0x1408c6d88: mov rdi, r10
    rdi = v7281;

    // 0x1408c6d8b: sub r10, r11
    r10 = v7281;

    // 0x1408c6d91: mov r8, rax
    r8 = v7248;

    // 0x1408c6dc2: sub r10, r9
    r10 = t46;

    // 0x1408c6dc5: add r10, r8
    r10 = t47;

    // 0x1408c6dc8: sub r10, rcx
    r10 = v7399;

    // 0x1408c6dcb: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6410;

    // 0x1408c6dcf: imul r10, rbx
    r10 = v7407;

    // 0x1408c6dd3: add r10, rcx
    r10 = v7417;

    // 0x1408c6dd6: add r9, r10
    r9 = t48;

    // 0x1408c6dd9: neg r10
    r10 = t49;

    // 0x1408c6ddc: mov r12, qword ptr [rbp - 0x40]
    r12 = v6591;

    // 0x1408c6de4: add r10, r9
    r10 = v7429;

    // 0x1408c6de7: mov r8, qword ptr [rbp - 0x28]
    r8 = v3669;

    // 0x1408c6deb: or r8, r15
    r8 = v7063;

    // 0x1408c6dee: or r8, r13
    r8 = v7072;

    // 0x1408c6dff: mov r9, qword ptr [rbp - 0x58]
    r9 = v3511;

    // 0x1408c6e07: mov rax, qword ptr [rbp - 0x20]
    rax = v5494;

    // 0x1408c6e0b: or rax, qword ptr [rbp - 0x18]
    rax = v5670;

    // 0x1408c6e13: or r8, rax
    r8 = v7487;

    // 0x1408c6e16: imul r8, r9
    r8 = v7479;

    // 0x1408c6e24: mov rax, r8
    rax = v7512;

    // 0x1408c6e3a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4320;

    // 0x1408c6e41: add rsi, rcx
    rsi = v7538;

    // 0x1408c6e67: mov r11, qword ptr [rbp - 8]
    r11 = v2930;

    // 0x1408c6e7c: add rax, rsi
    rax = v7524;

    // 0x1408c6e7f: mov rdx, r8
    rdx = v7532;

    // 0x1408c6e85: sub rcx, rsi
    rcx = v7637;

    // 0x1408c6e88: sub rdx, rsi
    rdx = v7635;

    // 0x1408c6e8e: imul rcx, rbx
    rcx = v7645;

    // 0x1408c6e9c: add rdx, rax
    rdx = v7673;

    // 0x1408c6ea3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4208;

    // 0x1408c6ead: mov rax, qword ptr [rbp - 0xd0]
    rax = v5810;

    // 0x1408c6eba: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5897;

    // 0x1408c6ec6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2949;

    // 0x1408c6ed0: or rax, rdx
    rax = v7755;

    // 0x1408c6ed3: or rax, r12
    rax = v7757;

    // 0x1408c6ed6: or rax, rsi
    rax = v7764;

    // 0x1408c6ee3: imul rcx, rax
    rcx = v7778;

    // 0x1408c6ef1: mul rdx
    rax = v7784;

    // 0x1408c6ef4: mov rsi, rax
    rsi = v7786;

    // 0x1408c6ef7: or rdx, rcx
    rdx = v7780;

    // 0x1408c6f14: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3563;

    // 0x1408c6f1f: mov rax, rsi
    rax = v7802;

    // 0x1408c6f29: mov rax, qword ptr [rbp - 0x148]
    rax = v3550;

    // 0x1408c6f34: add rdx, rax
    rdx = v7846;

    // 0x1408c6f37: add rdx, rcx
    rdx = v7822;

    // 0x1408c6f3e: mov r11, qword ptr [rbp - 0x90]
    r11 = v4562;

    // 0x1408c6f48: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3524;

    // 0x1408c6f4f: or eax, r13d
    rax = t50;

    // 0x1408c6f52: lea r12d, [r11 + r13]
    r12 = t51;

    // 0x1408c6f56: mov r14d, r12d
    r14 = t51;

    // 0x1408c6f65: mov ecx, r13d
    rcx = t52;

    // 0x1408c6f68: and ecx, esi
    rcx = t53;

    // 0x1408c6f6a: mov edi, r12d
    rdi = t51;

    // 0x1408c6f6d: and edi, esi
    rdi = t54;

    // 0x1408c6f72: mov rax, r13
    rax = v7881;

    // 0x1408c6f75: shr rax, 0x1c
    rax = t55;

    // 0x1408c6f79: mov ebx, eax
    rbx = t56;

    // 0x1408c6f7b: and ebx, esi
    rbx = t57;

    // 0x1408c6f7d: mov rdx, r11
    rdx = v7877;

    // 0x1408c6f84: lea r8d, [rdx + rax]
    r8 = t58;

    // 0x1408c6f88: or eax, edx
    rax = t59;

    // 0x1408c6f98: seta cl
    rcx = t60;

    // 0x1408c6f9b: add r8d, r15d
    r8 = t58;

    // 0x1408c6f9e: mov edi, r8d
    rdi = t58;

    // 0x1408c6fa1: and edi, esi
    rdi = t61;

    // 0x1408c6fa6: sub r8d, ecx
    r8 = t62;

    // 0x1408c6fa9: and esi, r8d
    rsi = t63;

    // 0x1408c6fac: shl r8, 0x1c
    r8 = t64;

    // 0x1408c6fb0: or r14, r8
    r14 = v8062;

    // 0x1408c6fb7: mov r8, r13
    r8 = v7881;

    // 0x1408c6fba: shr r8, 0x38
    r8 = t65;

    // 0x1408c6fc1: or r9b, r8b
    r9 = t66;

    // 0x1408c6fc4: mov r13, qword ptr [rbp - 8]
    r13 = v2930;

    // 0x1408c6fd2: seta bl
    rbx = t67;

    // 0x1408c6fe9: seta dl
    rdx = t68;

    // 0x1408c6fec: add eax, ecx
    rax = t69;

    // 0x1408c6fee: neg eax
    rax = t70;

    // 0x1408c6ff5: sete al
    rax = t71;

    // 0x1408c6ff8: add r11b, r8b
    r11 = t66;

    // 0x1408c6ffb: add r11b, r15b
    r11 = t66;

    // 0x1408c7008: and rsi, r14
    rsi = t72;

    // 0x1408c700b: and cl, al
    rcx = t73;

    // 0x1408c700d: or cl, dl
    rcx = t74;

    // 0x1408c700f: add cl, r9b
    rcx = t75;

    // 0x1408c7012: mov eax, ecx
    rax = t76;

    // 0x1408c7014: mul r13b
    rax = t77;

    // 0x1408c7017: add r11b, al
    r11 = t78;

    // 0x1408c701a: movzx eax, r11b
    rax = t79;

    // 0x1408c701e: shl rax, 0x38
    rax = t80;

    // 0x1408c7022: or rsi, rax
    rsi = t81;

    // 0x1408c7025: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7487;

    // 0x1408c702d: mov rax, qword ptr [rbp - 0xb0]
    rax = v3589;

    // 0x1408c7034: sub rax, rsi
    rax = t82;

    // 0x1408c703e: imul rcx, rax
    rcx = v8287;

    // 0x1408c7046: add rsi, rcx
    rsi = t83;

    // 0x1408c704d: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3524;

    // 0x1408c7054: mov ecx, r15d
    rcx = t84;

    // 0x1408c705c: and ecx, eax
    rcx = t85;

    // 0x1408c705e: and r12d, eax
    r12 = t86;

    // 0x1408c7061: mov r14, qword ptr [rbp - 0x58]
    r14 = v7896;

    // 0x1408c706e: mov r13, qword ptr [rbp - 0x90]
    r13 = v4562;

    // 0x1408c7075: mov rdx, r13
    rdx = v8374;

    // 0x1408c707c: mov rax, r15
    rax = v8340;

    // 0x1408c707f: shr rax, 0x16
    rax = t87;

    // 0x1408c7083: mov edi, eax
    rdi = t88;

    // 0x1408c7085: and edi, r11d
    rdi = t89;

    // 0x1408c7088: lea r8d, [rdx + rax]
    r8 = t90;

    // 0x1408c708c: or eax, edx
    rax = t91;

    // 0x1408c709c: seta cl
    rcx = t92;

    // 0x1408c709f: add r8d, esi
    r8 = t90;

    // 0x1408c70a2: mov r9d, r8d
    r9 = t90;

    // 0x1408c70a5: and r9d, r11d
    r9 = t93;

    // 0x1408c70ab: sub r8d, ecx
    r8 = t94;

    // 0x1408c70ae: and r11d, r8d
    r11 = t95;

    // 0x1408c70b1: shl r8, 0x16
    r8 = t96;

    // 0x1408c70b5: or r14, r8
    r14 = v8493;

    // 0x1408c70b8: shr r15, 0x2c
    r15 = t97;

    // 0x1408c70c3: or ebx, r15d
    rbx = t98;

    // 0x1408c70e8: mov r9, qword ptr [rbp - 0x150]
    r9 = v2792;

    // 0x1408c70ef: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6613;

    // 0x1408c70f9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7042;

    // 0x1408c7105: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7693;

    // 0x1408c710d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7858;

    // 0x1408c7118: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7828;

    // 0x1408c7123: seta dl
    rdx = t99;

    // 0x1408c7126: add eax, ecx
    rax = t100;

    // 0x1408c7128: neg eax
    rax = t101;

    // 0x1408c7131: sete sil
    rsi = t102;

    // 0x1408c7135: and esi, ecx
    rsi = t103;

    // 0x1408c7137: or esi, edx
    rsi = t104;

    // 0x1408c7139: add esi, ebx
    rsi = t105;

    // 0x1408c713b: mov rcx, r13
    rcx = v8514;

    // 0x1408c713e: add ecx, r15d
    rcx = t106;

    // 0x1408c7141: add ecx, edi
    rcx = t106;

    // 0x1408c7143: sub ecx, esi
    rcx = t107;

    // 0x1408c714f: mov rdx, r14
    rdx = v8500;

    // 0x1408c7152: and rdx, rax
    rdx = t108;

    // 0x1408c7155: shl rcx, 0x2c
    rcx = t109;

    // 0x1408c7159: or rdx, rcx
    rdx = t110;

    // 0x1408c715c: mov rcx, rdx
    rcx = v8786;

    // 0x1408c715f: mov rax, qword ptr [rbp - 0xd0]
    rax = v5810;

    // 0x1408c7170: mov rdx, rax
    rdx = v8808;

    // 0x1408c7173: mov rax, qword ptr [rbp - 0xd8]
    rax = v5725;

    // 0x1408c717a: mov r11, rax
    r11 = v8817;

    // 0x1408c7182: mov r8, qword ptr [rbp - 0x18]
    r8 = v5670;

    // 0x1408c7191: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3654;

    // 0x1408c7198: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4756;

    // 0x1408c719f: sub rsi, r15
    rsi = t111;

    // 0x1408c71a2: mov rax, qword ptr [rbp - 0x88]
    rax = v6101;

    // 0x1408c71a9: or rdx, rax
    rdx = v8848;

    // 0x1408c71ac: imul rdx, rsi
    rdx = v8859;

    // 0x1408c71b0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7566;

    // 0x1408c71b4: sub rdi, r15
    rdi = t112;

    // 0x1408c71b7: add rdi, qword ptr [rbp - 0x10]
    rdi = t113;

    // 0x1408c71bb: sub rdi, rdx
    rdi = t114;

    // 0x1408c71be: mov r13, qword ptr [rbp - 0x80]
    r13 = v6410;

    // 0x1408c71c2: imul rdi, r13
    rdi = v8898;

    // 0x1408c71c6: add rdi, rdx
    rdi = t115;

    // 0x1408c71d3: imul rsi, qword ptr [rbp - 0x50]
    rsi = v8920;

    // 0x1408c71ee: sub rsi, rdx
    rsi = v8922;

    // 0x1408c71fe: imul rdx, r8
    rdx = v8961;

    // 0x1408c7216: mov r10, qword ptr [rbp - 0x98]
    r10 = v6045;

    // 0x1408c7221: sub rsi, r12
    rsi = v8984;

    // 0x1408c7235: sub rsi, r14
    rsi = v9008;

    // 0x1408c7245: mov r8, r13
    r8 = v8906;

    // 0x1408c7248: imul rbx, r13
    rbx = v9040;

    // 0x1408c725c: add r15, rdi
    r15 = t116;

    // 0x1408c7266: neg rdi
    rdi = t117;

    // 0x1408c7269: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6591;

    // 0x1408c7275: or rsi, r8
    rsi = v9048;

    // 0x1408c7282: mov rdx, rcx
    rdx = v8793;

    // 0x1408c7285: imul r8, rcx
    r8 = t118;

    // 0x1408c7289: mov r15, qword ptr [rbp - 8]
    r15 = v8321;

    // 0x1408c728d: sub r8, r15
    r8 = t119;

    // 0x1408c7294: sub rdx, r15
    rdx = t120;

    // 0x1408c7297: add r15, r8
    r15 = v9124;

    // 0x1408c729a: sub rdx, r8
    rdx = v9138;

    // 0x1408c729d: add r8, qword ptr [rbp - 0x30]
    r8 = v8306;

    // 0x1408c72a1: mov rax, qword ptr [rbp - 0xb0]
    rax = v8287;

    // 0x1408c72a8: sub rax, r8
    rax = t121;

    // 0x1408c72ab: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6101;

    // 0x1408c72b6: add r15, rdx
    r15 = v9146;

    // 0x1408c72b9: sub rax, rdx
    rax = v9172;

    // 0x1408c72bc: imul rax, rsi
    rax = v9194;

    // 0x1408c72c0: add rax, r15
    rax = t122;

    // 0x1408c72ca: mov rax, qword ptr [rbp - 0x28]
    rax = v8795;

    // 0x1408c72d8: or r11, qword ptr [rbp - 0x68]
    r11 = v9234;

    // 0x1408c72df: or r11, rcx
    r11 = v9248;

    // 0x1408c72e2: mov r15, rcx
    r15 = v9180;

    // 0x1408c72ef: imul rax, r11
    rax = v9264;

    // 0x1408c7300: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3054;

    // 0x1408c7312: mov rax, qword ptr [rbp - 0x18]
    rax = v5670;

    // 0x1408c7316: mov r8, qword ptr [rbp - 0x50]
    r8 = v3686;

    // 0x1408c731a: or rax, r8
    rax = v9297;

    // 0x1408c731d: or rax, r10
    rax = v9301;

    // 0x1408c7320: or rax, rsi
    rax = v9308;

    // 0x1408c7323: or rax, r15
    rax = v9315;

    // 0x1408c7326: or rax, qword ptr [rbp - 0x20]
    rax = v9322;

    // 0x1408c732a: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3602;

    // 0x1408c7331: sub rcx, rdx
    rcx = v9336;

    // 0x1408c7334: imul rcx, rax
    rcx = v9338;

    // 0x1408c7338: add rcx, rdx
    rcx = v9346;

    // 0x1408c7342: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3628;

    // 0x1408c7349: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4320;

    // 0x1408c7350: sub rcx, rsi
    rcx = v9369;

    // 0x1408c7353: imul rcx, rax
    rcx = v9373;

    // 0x1408c7357: add rcx, rsi
    rcx = v9381;

    // 0x1408c7361: add rdi, qword ptr [rbp - 0xb8]
    rdi = v9072;

    // 0x1408c7379: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3472;

    // 0x1408c7398: add rcx, rax
    rcx = v9447;

    // 0x1408c73c7: imul rax, r8
    rax = v9497;

    // 0x1408c73d2: add rax, qword ptr [rbp - 0x10]
    rax = v9503;

    // 0x1408c73da: add rax, r12
    rax = v9519;

    // 0x1408c73dd: add rax, r14
    rax = v9527;

    // 0x1408c73e3: add rax, r13
    rax = v9543;

    // 0x1408c73fa: mov r12, r9
    r12 = v8601;

    // 0x1408c7404: pop rbp
    rbp = v2057;

    // 0x14049a616: mov rsp, r12
    rsp = v9577;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8616;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7451;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8640;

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
    r9 = v9206;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9282;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9350;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9385;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9404;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v9661;

    // 0x14001603c: mov rax, rcx
    rax = v9605;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v9605;

    // 0x140016056: imul r10, r9
    r10 = t123;

    // 0x14001605a: mov rbx, r10
    rbx = v9749;

    // 0x14001605d: shr rbx, 0x20
    rbx = t124;

    // 0x140016061: mov rcx, r10
    rcx = v9749;

    // 0x140016064: shr rcx, 0x3c
    rcx = t125;

    // 0x140016068: shr rbx, cl
    rbx = t126;

    // 0x14001606b: xor rbx, r10
    rbx = t127;

    // 0x14001606e: imul rbx, r9
    rbx = t128;

    // 0x140016072: xor rbx, rax
    rbx = t129;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t130;

    // 0x140016099: xor rdi, rax
    rdi = t131;

    // 0x14001609c: xor rdi, rcx
    rdi = t132;

    // 0x14001609f: imul rbx, rdx
    rbx = t133;

    // 0x1400160aa: sub rax, rbx
    rax = t134;

    // 0x1400160ad: mov rcx, rdi
    rcx = v9824;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee77 = t142;
    *(uint8_t*)0x7fff001fee76 = t143;
    *(uint8_t*)0x7fff001fee75 = t144;
    *(uint8_t*)0x7fff001fee74 = t145;
    *(uint8_t*)0x7fff001fee73 = t146;
    *(uint8_t*)0x7fff001fee72 = t147;
    *(uint8_t*)0x7fff001fee71 = t148;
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
    *(uint8_t*)0x7fff001fee97 = t149;
    *(uint8_t*)0x7fff001fee96 = t150;
    *(uint8_t*)0x7fff001fee95 = t151;
    *(uint8_t*)0x7fff001fee94 = t152;
    *(uint8_t*)0x7fff001fee93 = t153;
    *(uint8_t*)0x7fff001fee92 = t154;
    *(uint8_t*)0x7fff001fee91 = t155;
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
    *(uint8_t*)0x7fff001feecf = t156;
    *(uint8_t*)0x7fff001feece = t157;
    *(uint8_t*)0x7fff001feecd = t158;
    *(uint8_t*)0x7fff001feecc = t159;
    *(uint8_t*)0x7fff001feecb = t160;
    *(uint8_t*)0x7fff001feeca = t161;
    *(uint8_t*)0x7fff001feec9 = t162;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t163;
    *(uint8_t*)0x7fff001fee26 = t164;
    *(uint8_t*)0x7fff001fee25 = t165;
    *(uint8_t*)0x7fff001fee24 = t166;
    *(uint8_t*)0x7fff001fee23 = t167;
    *(uint8_t*)0x7fff001fee22 = t168;
    *(uint8_t*)0x7fff001fee21 = t169;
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
    *(uint8_t*)0x7fff001fef2f = t170;
    *(uint8_t*)0x7fff001fef2e = t171;
    *(uint8_t*)0x7fff001fef2d = t172;
    *(uint8_t*)0x7fff001fef2c = t173;
    *(uint8_t*)0x7fff001fef2b = t174;
    *(uint8_t*)0x7fff001fef2a = t175;
    *(uint8_t*)0x7fff001fef29 = t176;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t177;
    *(uint8_t*)0x7fff001fef3e = t178;
    *(uint8_t*)0x7fff001fef3d = t179;
    *(uint8_t*)0x7fff001fef3c = t180;
    *(uint8_t*)0x7fff001fef3b = t181;
    *(uint8_t*)0x7fff001fef3a = t182;
    *(uint8_t*)0x7fff001fef39 = t183;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t184;
    *(uint8_t*)0x7fff001fef46 = t185;
    *(uint8_t*)0x7fff001fef45 = t186;
    *(uint8_t*)0x7fff001fef44 = t187;
    *(uint8_t*)0x7fff001fef43 = t188;
    *(uint8_t*)0x7fff001fef42 = t189;
    *(uint8_t*)0x7fff001fef41 = t190;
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
    *(uint8_t*)0x7fff001fef67 = t191;
    *(uint8_t*)0x7fff001fef66 = t192;
    *(uint8_t*)0x7fff001fef65 = t193;
    *(uint8_t*)0x7fff001fef64 = t194;
    *(uint8_t*)0x7fff001fef63 = t195;
    *(uint8_t*)0x7fff001fef62 = t196;
    *(uint8_t*)0x7fff001fef61 = t197;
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
    *(uint8_t*)0x7fff001fef97 = t198;
    *(uint8_t*)0x7fff001fef96 = t199;
    *(uint8_t*)0x7fff001fef95 = t200;
    *(uint8_t*)0x7fff001fef94 = t201;
    *(uint8_t*)0x7fff001fef93 = t202;
    *(uint8_t*)0x7fff001fef92 = t203;
    *(uint8_t*)0x7fff001fef91 = t204;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t205;
    *(uint8_t*)0x7fff001fef9e = t206;
    *(uint8_t*)0x7fff001fef9d = t207;
    *(uint8_t*)0x7fff001fef9c = t208;
    *(uint8_t*)0x7fff001fef9b = t209;
    *(uint8_t*)0x7fff001fef9a = t210;
    *(uint8_t*)0x7fff001fef99 = t211;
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
    *(uint8_t*)0x7fff001fefb7 = t212;
    *(uint8_t*)0x7fff001fefb6 = t213;
    *(uint8_t*)0x7fff001fefb5 = t214;
    *(uint8_t*)0x7fff001fefb4 = t215;
    *(uint8_t*)0x7fff001fefb3 = t216;
    *(uint8_t*)0x7fff001fefb2 = t217;
    *(uint8_t*)0x7fff001fefb1 = t218;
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

    // 0x14038dab5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14271b205: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14271b216: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408c5f58: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408c5f7b: mov edx, ecx
    *(bytes<0>*)<sym> = t219;

    // 0x1408c5f7d: and edx, ebx
    *(bytes<0>*)<sym> = t220;

    // 0x1408c5f7f: lea eax, [rcx + 0x20]
    *(bytes<0>*)<sym> = t221;

    // 0x1408c5f82: and eax, ebx
    *(bytes<0>*)<sym> = t222;

    // 0x1408c5f8b: mov edi, esi
    *(bytes<0>*)<sym> = t223;

    // 0x1408c5f8d: and edi, ebx
    *(bytes<0>*)<sym> = t224;

    // 0x1408c5f8f: cmp eax, edx
    *(bytes<0>*)<sym> = t225;

    // 0x1408c5f91: adc esi, 0
    *(bytes<0>*)<sym> = t226;

    // 0x1408c5f96: and edx, ebx
    *(bytes<0>*)<sym> = t227;

    // 0x1408c5fa3: cmp edx, edi
    *(bytes<0>*)<sym> = t228;

    // 0x1408c5fa5: adc ecx, 0
    *(bytes<0>*)<sym> = t229;

    // 0x1408c5fd0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9dbdfbd2ec5ee8;

    // 0x1408c5fd9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2949;

    // 0x1408c5fe9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x380938c3abdb38dc;

    // 0x1408c5fef: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2981;

    // 0x1408c6002: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x380938c3abdb38db;

    // 0x1408c6005: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v2930;

    // 0x1408c600d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3022;

    // 0x1408c6092: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3169;

    // 0x1408c60a3: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3186;

    // 0x1408c60cc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3246;

    // 0x1408c60dd: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3054;

    // 0x1408c6109: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3156;

    // 0x1408c6120: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3357;

    // 0x1408c616a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c616d: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1408c6177: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x44;
    *(uint8_t*)0x7fff001fed3e = 0x3f;
    *(uint8_t*)0x7fff001fed3d = 0xfc;
    *(uint8_t*)0x7fff001fed3c = 0xab;
    *(uint8_t*)0x7fff001fed3b = 0xb8;
    *(uint8_t*)0x7fff001fed3a = 0x21;
    *(uint8_t*)0x7fff001fed39 = 0x71;
    *(uint64_t*)0x7fff001fed38 = v3472;

    // 0x1408c6182: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t230;
    *(uint8_t*)0x7fff001fed26 = t231;
    *(uint8_t*)0x7fff001fed25 = t232;
    *(uint8_t*)0x7fff001fed24 = t233;
    *(uint8_t*)0x7fff001fed23 = t234;
    *(uint8_t*)0x7fff001fed22 = t235;
    *(uint8_t*)0x7fff001fed21 = t236;
    *(uint64_t*)0x7fff001fed20 = v3485;

    // 0x1408c618d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t237;
    *(uint8_t*)0x7fff001fed06 = t238;
    *(uint8_t*)0x7fff001fed05 = t239;
    *(uint8_t*)0x7fff001fed04 = t240;
    *(uint8_t*)0x7fff001fed03 = t241;
    *(uint8_t*)0x7fff001fed02 = t242;
    *(uint8_t*)0x7fff001fed01 = t243;
    *(uint64_t*)0x7fff001fed00 = v3498;

    // 0x1408c6198: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3511;

    // 0x1408c61a0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t244;
    *(uint8_t*)0x7fff001fed56 = t245;
    *(uint8_t*)0x7fff001fed55 = t246;
    *(uint8_t*)0x7fff001fed54 = t247;
    *(uint8_t*)0x7fff001fed53 = t248;
    *(uint8_t*)0x7fff001fed52 = t249;
    *(uint8_t*)0x7fff001fed51 = t250;
    *(uint64_t*)0x7fff001fed50 = v3524;

    // 0x1408c61ae: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t251;
    *(uint8_t*)0x7fff001fed1e = t252;
    *(uint8_t*)0x7fff001fed1d = t253;
    *(uint8_t*)0x7fff001fed1c = t254;
    *(uint8_t*)0x7fff001fed1b = t255;
    *(uint8_t*)0x7fff001fed1a = t256;
    *(uint8_t*)0x7fff001fed19 = t257;
    *(uint64_t*)0x7fff001fed18 = v3537;

    // 0x1408c61bc: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3550;

    // 0x1408c61ca: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3563;

    // 0x1408c61d8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3576;

    // 0x1408c61e6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v3589;

    // 0x1408c61f4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t265;
    *(uint8_t*)0x7fff001fecde = t266;
    *(uint8_t*)0x7fff001fecdd = t267;
    *(uint8_t*)0x7fff001fecdc = t268;
    *(uint8_t*)0x7fff001fecdb = t269;
    *(uint8_t*)0x7fff001fecda = t270;
    *(uint8_t*)0x7fff001fecd9 = t271;
    *(uint64_t*)0x7fff001fecd8 = v3602;

    // 0x1408c6202: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t272;
    *(uint8_t*)0x7fff001fedc6 = t273;
    *(uint8_t*)0x7fff001fedc5 = t274;
    *(uint8_t*)0x7fff001fedc4 = t275;
    *(uint8_t*)0x7fff001fedc3 = t276;
    *(uint8_t*)0x7fff001fedc2 = t277;
    *(uint8_t*)0x7fff001fedc1 = t278;
    *(uint64_t*)0x7fff001fedc0 = v3615;

    // 0x1408c620d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t279;
    *(uint8_t*)0x7fff001fecd6 = t280;
    *(uint8_t*)0x7fff001fecd5 = t281;
    *(uint8_t*)0x7fff001fecd4 = t282;
    *(uint8_t*)0x7fff001fecd3 = t283;
    *(uint8_t*)0x7fff001fecd2 = t284;
    *(uint8_t*)0x7fff001fecd1 = t285;
    *(uint64_t*)0x7fff001fecd0 = v3628;

    // 0x1408c621b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t286;
    *(uint8_t*)0x7fff001fedee = t287;
    *(uint8_t*)0x7fff001feded = t288;
    *(uint8_t*)0x7fff001fedec = t289;
    *(uint8_t*)0x7fff001fedeb = t290;
    *(uint8_t*)0x7fff001fedea = t291;
    *(uint8_t*)0x7fff001fede9 = t292;
    *(uint64_t*)0x7fff001fede8 = v3641;

    // 0x1408c6226: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t293;
    *(uint8_t*)0x7fff001fed7e = t294;
    *(uint8_t*)0x7fff001fed7d = t295;
    *(uint8_t*)0x7fff001fed7c = t296;
    *(uint8_t*)0x7fff001fed7b = t297;
    *(uint8_t*)0x7fff001fed7a = t298;
    *(uint8_t*)0x7fff001fed79 = t299;
    *(uint64_t*)0x7fff001fed78 = v3654;

    // 0x1408c6235: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3669;

    // 0x1408c6247: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3686;

    // 0x1408c6383: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c6390: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c642e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4320;

    // 0x1408c64f5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4562;

    // 0x1408c6553: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4208;

    // 0x1408c66f6: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xe1;
    *(uint8_t*)0x7fff001fecfe = 0x3e;
    *(uint8_t*)0x7fff001fecfd = 0xd9;
    *(uint8_t*)0x7fff001fecfc = 0x4f;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0x70;
    *(uint8_t*)0x7fff001fecf9 = 0x5d;
    *(uint64_t*)0x7fff001fecf8 = v5146;

    // 0x1408c6792: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x2e;
    *(uint8_t*)0x7fff001fed2e = 0x94;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xf6;
    *(uint8_t*)0x7fff001fed2b = 0xdf;
    *(uint8_t*)0x7fff001fed2a = 0xd3;
    *(uint8_t*)0x7fff001fed29 = 0xbb;
    *(uint64_t*)0x7fff001fed28 = v5332;

    // 0x1408c67aa: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4756;

    // 0x1408c67e5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x9f;
    *(uint8_t*)0x7fff001fed36 = 0x75;
    *(uint8_t*)0x7fff001fed35 = 0x23;
    *(uint8_t*)0x7fff001fed34 = 0x78;
    *(uint8_t*)0x7fff001fed33 = 0x26;
    *(uint8_t*)0x7fff001fed32 = 0xeb;
    *(uint8_t*)0x7fff001fed31 = 0x5b;
    *(uint64_t*)0x7fff001fed30 = v5432;

    // 0x1408c681a: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5494;

    // 0x1408c68a8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5670;

    // 0x1408c68d2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5725;

    // 0x1408c6917: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5810;

    // 0x1408c6961: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5897;

    // 0x1408c69a4: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5045;

    // 0x1408c69b2: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x1e;
    *(uint8_t*)0x7fff001fed16 = 0x7;
    *(uint8_t*)0x7fff001fed15 = 0x5c;
    *(uint8_t*)0x7fff001fed14 = 0xf1;
    *(uint8_t*)0x7fff001fed13 = 0xf2;
    *(uint8_t*)0x7fff001fed12 = 0x67;
    *(uint8_t*)0x7fff001fed11 = 0x70;
    *(uint64_t*)0x7fff001fed10 = v5997;

    // 0x1408c69d5: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6045;

    // 0x1408c69eb: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6076;

    // 0x1408c6a03: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6101;

    // 0x1408c6b15: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6410;

    // 0x1408c6b8f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6591;

    // 0x1408c6b9a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x28;
    *(uint8_t*)0x7fff001fed6e = 0x6f;
    *(uint8_t*)0x7fff001fed6d = 0x33;
    *(uint8_t*)0x7fff001fed6c = 0xdf;
    *(uint8_t*)0x7fff001fed6b = 0x9;
    *(uint8_t*)0x7fff001fed6a = 0x98;
    *(uint8_t*)0x7fff001fed69 = 0xea;
    *(uint64_t*)0x7fff001fed68 = v6613;

    // 0x1408c6c60: and r14d, 0x13cbdb94
    *(bytes<0>*)<sym> = t300;

    // 0x1408c6c70: cmp rdx, r8
    *(bytes<0>*)<sym> = t301;

    // 0x1408c6c77: or r14d, r15d
    *(bytes<0>*)<sym> = t302;

    // 0x1408c6c7a: cmp r8, rbx
    *(bytes<0>*)<sym> = t303;

    // 0x1408c6c7d: adc r10d, 0
    *(bytes<0>*)<sym> = t304;

    // 0x1408c6c81: sub r10d, r14d
    *(bytes<0>*)<sym> = t305;

    // 0x1408c6c84: add r10d, 0x19e5edca
    *(bytes<0>*)<sym> = t306;

    // 0x1408c6cc0: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t307;
    *(uint8_t*)0x7fff001fedee = t308;
    *(uint8_t*)0x7fff001feded = t309;
    *(uint8_t*)0x7fff001fedec = t310;
    *(uint8_t*)0x7fff001fedeb = t311;
    *(uint8_t*)0x7fff001fedea = t312;
    *(uint8_t*)0x7fff001fede9 = t313;
    *(uint64_t*)0x7fff001fede8 = v7042;

    // 0x1408c6d07: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1408c6da7: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c6db1: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c6e0f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7487;

    // 0x1408c6e59: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xa5;
    *(uint8_t*)0x7fff001fedbe = 0xa6;
    *(uint8_t*)0x7fff001fedbd = 0x35;
    *(uint8_t*)0x7fff001fedbc = 0xb0;
    *(uint8_t*)0x7fff001fedbb = 0xd8;
    *(uint8_t*)0x7fff001fedba = 0x9b;
    *(uint8_t*)0x7fff001fedb9 = 0x85;
    *(uint64_t*)0x7fff001fedb8 = v7566;

    // 0x1408c6e6e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7589;

    // 0x1408c6e9f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7693;

    // 0x1408c6f25: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7828;

    // 0x1408c6f3a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7858;

    // 0x1408c6f4f: or eax, r13d
    *(bytes<0>*)<sym> = t314;

    // 0x1408c6f52: lea r12d, [r11 + r13]
    *(bytes<0>*)<sym> = t314;

    // 0x1408c6f5c: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7896;

    // 0x1408c6f65: mov ecx, r13d
    *(bytes<0>*)<sym> = t314;

    // 0x1408c6f68: and ecx, esi
    *(bytes<0>*)<sym> = t315;

    // 0x1408c6f6d: and edi, esi
    *(bytes<0>*)<sym> = t316;

    // 0x1408c6f79: mov ebx, eax
    *(bytes<0>*)<sym> = t317;

    // 0x1408c6f7b: and ebx, esi
    *(bytes<0>*)<sym> = t318;

    // 0x1408c6f84: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t317;

    // 0x1408c6f88: or eax, edx
    *(bytes<0>*)<sym> = t317;

    // 0x1408c6f8d: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c6f95: cmp r14d, edi
    *(bytes<0>*)<sym> = t319;

    // 0x1408c6fa1: and edi, esi
    *(bytes<0>*)<sym> = t320;

    // 0x1408c6fa6: sub r8d, ecx
    *(bytes<0>*)<sym> = t321;

    // 0x1408c6fa9: and esi, r8d
    *(bytes<0>*)<sym> = t322;

    // 0x1408c6fd0: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c6fd8: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c6fe7: cmp esi, edi
    *(bytes<0>*)<sym> = t323;

    // 0x1408c6fec: add eax, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x1408c6fee: neg eax
    *(bytes<0>*)<sym> = t325;

    // 0x1408c6ff0: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t326;

    // 0x1408c7012: mov eax, ecx
    *(bytes<0>*)<sym> = t327;

    // 0x1408c701a: movzx eax, r11b
    *(bytes<0>*)<sym> = t328;
    *(bytes<0>*)<sym> = t329;

    // 0x1408c7037: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t330;
    *(uint8_t*)0x7fff001fed86 = t331;
    *(uint8_t*)0x7fff001fed85 = t332;
    *(uint8_t*)0x7fff001fed84 = t333;
    *(uint8_t*)0x7fff001fed83 = t334;
    *(uint8_t*)0x7fff001fed82 = t335;
    *(uint8_t*)0x7fff001fed81 = t336;
    *(uint64_t*)0x7fff001fed80 = v8287;

    // 0x1408c7042: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t337;
    *(uint8_t*)0x7fff001fee06 = t338;
    *(uint8_t*)0x7fff001fee05 = t339;
    *(uint8_t*)0x7fff001fee04 = t340;
    *(uint8_t*)0x7fff001fee03 = t341;
    *(uint8_t*)0x7fff001fee02 = t342;
    *(uint8_t*)0x7fff001fee01 = t343;
    *(uint64_t*)0x7fff001fee00 = v8306;

    // 0x1408c7049: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t344;
    *(uint8_t*)0x7fff001fee2e = t345;
    *(uint8_t*)0x7fff001fee2d = t346;
    *(uint8_t*)0x7fff001fee2c = t347;
    *(uint8_t*)0x7fff001fee2b = t348;
    *(uint8_t*)0x7fff001fee2a = t349;
    *(uint8_t*)0x7fff001fee29 = t350;
    *(uint64_t*)0x7fff001fee28 = v8321;

    // 0x1408c7054: mov ecx, r15d
    *(bytes<0>*)<sym> = t351;

    // 0x1408c705c: and ecx, eax
    *(bytes<0>*)<sym> = t352;

    // 0x1408c705e: and r12d, eax
    *(bytes<0>*)<sym> = t353;

    // 0x1408c7083: mov edi, eax
    *(bytes<0>*)<sym> = t354;

    // 0x1408c7085: and edi, r11d
    *(bytes<0>*)<sym> = t355;

    // 0x1408c7088: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t354;

    // 0x1408c708c: or eax, edx
    *(bytes<0>*)<sym> = t354;

    // 0x1408c7090: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c7099: cmp r14d, r12d
    *(bytes<0>*)<sym> = t356;

    // 0x1408c70a5: and r9d, r11d
    *(bytes<0>*)<sym> = t357;

    // 0x1408c70ab: sub r8d, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x1408c70ae: and r11d, r8d
    *(bytes<0>*)<sym> = t359;

    // 0x1408c70c3: or ebx, r15d
    *(bytes<0>*)<sym> = t360;

    // 0x1408c70c9: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c70d4: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c70e5: cmp r11d, r9d
    *(bytes<0>*)<sym> = t361;

    // 0x1408c70f6: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = 0x28;
    *(uint8_t*)0x7fff001fee46 = 0x6f;
    *(uint8_t*)0x7fff001fee45 = 0x33;
    *(uint8_t*)0x7fff001fee44 = 0xdf;
    *(uint8_t*)0x7fff001fee43 = 0x9;
    *(uint8_t*)0x7fff001fee42 = 0x98;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v8603;

    // 0x1408c70fd: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v8616;

    // 0x1408c7101: mov qword ptr [r9 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
    *(uint64_t*)0x7fff001fee70 = v7451;

    // 0x1408c7109: mov qword ptr [r9 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v8640;

    // 0x1408c7111: mov qword ptr [r9 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8653;

    // 0x1408c711c: mov qword ptr [r9 + 0xb0], rsi
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8666;

    // 0x1408c7126: add eax, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x1408c7128: neg eax
    *(bytes<0>*)<sym> = t377;

    // 0x1408c712c: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t378;

    // 0x1408c7135: and esi, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x1408c7137: or esi, edx
    *(bytes<0>*)<sym> = t380;

    // 0x1408c7139: add esi, ebx
    *(bytes<0>*)<sym> = t381;

    // 0x1408c713e: add ecx, r15d
    *(bytes<0>*)<sym> = t360;

    // 0x1408c7143: sub ecx, esi
    *(bytes<0>*)<sym> = t382;

    // 0x1408c7166: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8795;

    // 0x1408c71ea: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8936;

    // 0x1408c7202: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x7a;
    *(uint8_t*)0x7fff001fedee = 0x3b;
    *(uint8_t*)0x7fff001feded = 0xb0;
    *(uint8_t*)0x7fff001fedec = 0xa4;
    *(uint8_t*)0x7fff001fedeb = 0x81;
    *(uint8_t*)0x7fff001fedea = 0xfe;
    *(uint8_t*)0x7fff001fede9 = 0xf9;
    *(uint64_t*)0x7fff001fede8 = v8969;

    // 0x1408c725f: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t383;
    *(uint8_t*)0x7fff001fed7e = t384;
    *(uint8_t*)0x7fff001fed7d = t385;
    *(uint8_t*)0x7fff001fed7c = t386;
    *(uint8_t*)0x7fff001fed7b = t387;
    *(uint8_t*)0x7fff001fed7a = t388;
    *(uint8_t*)0x7fff001fed79 = t389;
    *(uint64_t*)0x7fff001fed78 = v9072;

    // 0x1408c72c3: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v9206;

    // 0x1408c730b: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9282;

    // 0x1408c733b: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v9350;

    // 0x1408c735a: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t404;
    *(uint8_t*)0x7fff001fef66 = t405;
    *(uint8_t*)0x7fff001fef65 = t406;
    *(uint8_t*)0x7fff001fef64 = t407;
    *(uint8_t*)0x7fff001fef63 = t408;
    *(uint8_t*)0x7fff001fef62 = t409;
    *(uint8_t*)0x7fff001fef61 = t410;
    *(uint64_t*)0x7fff001fef60 = v9385;

    // 0x1408c7368: mov qword ptr [r9 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v9404;

    // 0x1408c739b: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9449;

    // 0x1408c73b6: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9478;

    // 0x14049a619: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x14049a61e;

    // 0x14049a626: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x14049a62a;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t418;
    *(uint8_t*)0x7fff001feff6 = t419;
    *(uint8_t*)0x7fff001feff5 = t420;
    *(uint8_t*)0x7fff001feff4 = t421;
    *(uint8_t*)0x7fff001feff3 = t422;
    *(uint8_t*)0x7fff001feff2 = t423;
    *(uint8_t*)0x7fff001feff1 = t424;
    *(uint64_t*)0x7fff001feff0 = v9617;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t425;
    *(uint8_t*)0x7fff001fefee = t426;
    *(uint8_t*)0x7fff001fefed = t427;
    *(uint8_t*)0x7fff001fefec = t428;
    *(uint8_t*)0x7fff001fefeb = t429;
    *(uint8_t*)0x7fff001fefea = t430;
    *(uint8_t*)0x7fff001fefe9 = t431;
    *(uint64_t*)0x7fff001fefe8 = v9625;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t432;
    *(uint8_t*)0x7fff001fefe6 = t433;
    *(uint8_t*)0x7fff001fefe5 = t434;
    *(uint8_t*)0x7fff001fefe4 = t435;
    *(uint8_t*)0x7fff001fefe3 = t436;
    *(uint8_t*)0x7fff001fefe2 = t437;
    *(uint8_t*)0x7fff001fefe1 = t438;
    *(uint64_t*)0x7fff001fefe0 = v9657;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t439;
    *(uint8_t*)0x7fff001fefde = t440;
    *(uint8_t*)0x7fff001fefdd = t441;
    *(uint8_t*)0x7fff001fefdc = t442;
    *(uint8_t*)0x7fff001fefdb = t443;
    *(uint8_t*)0x7fff001fefda = t444;
    *(uint8_t*)0x7fff001fefd9 = t445;
    *(uint64_t*)0x7fff001fefd8 = v9655;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0e7 = t446;
    *(uint8_t*)0x7fff001ff0e6 = t447;
    *(uint8_t*)0x7fff001ff0e5 = t448;
    *(uint8_t*)0x7fff001ff0e4 = t449;
    *(uint8_t*)0x7fff001ff0e3 = t450;
    *(uint8_t*)0x7fff001ff0e2 = t451;
    *(uint8_t*)0x7fff001ff0e1 = t452;
    *(uint64_t*)0x7fff001ff0e0 = v9611;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x32d9e8de9b333fe2: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t453;
    *(uint8_t*)0x32d9e8de9b333fe2 = t453;

    // 0x32d9e8de9b333fe4: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t454;
    *(uint8_t*)0x32d9e8de9b333fe2 = t454;

    // 0x32d9e8de9b333fe6: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t455;
    *(uint8_t*)0x32d9e8de9b333fe2 = t455;

    // 0x32d9e8de9b333fe8: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t456;
    *(uint8_t*)0x32d9e8de9b333fe2 = t456;

    // 0x32d9e8de9b333fea: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t457;
    *(uint8_t*)0x32d9e8de9b333fe2 = t457;

    // 0x32d9e8de9b333fec: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t458;
    *(uint8_t*)0x32d9e8de9b333fe2 = t458;

    // 0x32d9e8de9b333fee: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t459;
    *(uint8_t*)0x32d9e8de9b333fe2 = t459;

    // 0x32d9e8de9b333ff0: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t460;
    *(uint8_t*)0x32d9e8de9b333fe2 = t460;

    // 0x32d9e8de9b333ff2: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t461;
    *(uint8_t*)0x32d9e8de9b333fe2 = t461;

    // 0x32d9e8de9b333ff4: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t462;
    *(uint8_t*)0x32d9e8de9b333fe2 = t462;

    // 0x32d9e8de9b333ff6: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t463;
    *(uint8_t*)0x32d9e8de9b333fe2 = t463;

    // 0x32d9e8de9b333ff8: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t464;
    *(uint8_t*)0x32d9e8de9b333fe2 = t464;

    // 0x32d9e8de9b333ffa: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t465;
    *(uint8_t*)0x32d9e8de9b333fe2 = t465;

    // 0x32d9e8de9b333ffc: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t466;
    *(uint8_t*)0x32d9e8de9b333fe2 = t466;

    // 0x32d9e8de9b333ffe: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t467;
    *(uint8_t*)0x32d9e8de9b333fe2 = t467;

    // 0x32d9e8de9b334000: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t468;
    *(uint8_t*)0x32d9e8de9b333fe2 = t468;

    // 0x32d9e8de9b334002: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t469;
    *(uint8_t*)0x32d9e8de9b333fe2 = t469;

    // 0x32d9e8de9b334004: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t470;
    *(uint8_t*)0x32d9e8de9b333fe2 = t470;

    // 0x32d9e8de9b334006: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t471;
    *(uint8_t*)0x32d9e8de9b333fe2 = t471;

    // 0x32d9e8de9b334008: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t472;
    *(uint8_t*)0x32d9e8de9b333fe2 = t472;

    // 0x32d9e8de9b33400a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t473;
    *(uint8_t*)0x32d9e8de9b333fe2 = t473;

    // 0x32d9e8de9b33400c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t474;
    *(uint8_t*)0x32d9e8de9b333fe2 = t474;

    // 0x32d9e8de9b33400e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t475;
    *(uint8_t*)0x32d9e8de9b333fe2 = t475;

    // 0x32d9e8de9b334010: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t476;
    *(uint8_t*)0x32d9e8de9b333fe2 = t476;

    // 0x32d9e8de9b334012: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t477;
    *(uint8_t*)0x32d9e8de9b333fe2 = t477;

    // 0x32d9e8de9b334014: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t478;
    *(uint8_t*)0x32d9e8de9b333fe2 = t478;

    // 0x32d9e8de9b334016: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t479;
    *(uint8_t*)0x32d9e8de9b333fe2 = t479;

    // 0x32d9e8de9b334018: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t480;
    *(uint8_t*)0x32d9e8de9b333fe2 = t480;

    // 0x32d9e8de9b33401a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t481;
    *(uint8_t*)0x32d9e8de9b333fe2 = t481;

    // 0x32d9e8de9b33401c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t482;
    *(uint8_t*)0x32d9e8de9b333fe2 = t482;

    // 0x32d9e8de9b33401e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t483;
    *(uint8_t*)0x32d9e8de9b333fe2 = t483;

    // 0x32d9e8de9b334020: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t484;
    *(uint8_t*)0x32d9e8de9b333fe2 = t484;

    // 0x32d9e8de9b334022: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t485;
    *(uint8_t*)0x32d9e8de9b333fe2 = t485;

    // 0x32d9e8de9b334024: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t486;
    *(uint8_t*)0x32d9e8de9b333fe2 = t486;

    // 0x32d9e8de9b334026: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t487;
    *(uint8_t*)0x32d9e8de9b333fe2 = t487;

    // 0x32d9e8de9b334028: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t488;
    *(uint8_t*)0x32d9e8de9b333fe2 = t488;

    // 0x32d9e8de9b33402a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t489;
    *(uint8_t*)0x32d9e8de9b333fe2 = t489;

    // 0x32d9e8de9b33402c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t490;
    *(uint8_t*)0x32d9e8de9b333fe2 = t490;

    // 0x32d9e8de9b33402e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t491;
    *(uint8_t*)0x32d9e8de9b333fe2 = t491;

    // 0x32d9e8de9b334030: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t492;
    *(uint8_t*)0x32d9e8de9b333fe2 = t492;

    // 0x32d9e8de9b334032: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t493;
    *(uint8_t*)0x32d9e8de9b333fe2 = t493;

    // 0x32d9e8de9b334034: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t494;
    *(uint8_t*)0x32d9e8de9b333fe2 = t494;

    // 0x32d9e8de9b334036: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t495;
    *(uint8_t*)0x32d9e8de9b333fe2 = t495;
```
