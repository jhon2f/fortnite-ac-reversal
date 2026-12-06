# Devirtualized pseudocode — chain driver_14043ec54

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043ec54` |
| seed | `0x2342121e471d87c1` |
| insns_emulated | `4000` |
| expected_insns | `1117` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x160a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1031 |
| raw mem_writes | 6880 |
| stmts after lifting | 7911 |
| constant-only writes before fold | 7024 |
| constant-only writes after fold  | 7024 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6348 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x160c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3055)
    t2 = (v2818 - v3069)
    t3 = (v3485 ^ v3483)
    t4 = (v3487 * v3483)
    t5 = (v3498 >> 0x3c)
    t6 = (v3507 >> 0x20)
    t7 = (v3509 >> (zext<64>(extract<7:0>(v3500)) & 0x3f))
    t8 = (v3516 ^ v3494)
    t9 = (v3542 * v3483)
   t10 = (v3555 ^ v3553)
   t11 = (v3557 * v3553)
   t12 = (v3568 >> 0x3c)
   t13 = (v3577 >> 0x20)
   t14 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t15 = (v3586 ^ v3564)
   t16 = (v3604 ^ v3602)
   t17 = (v3606 * v3602)
   t18 = (v3617 >> 0x3c)
   t19 = (v3626 >> 0x20)
   t20 = (v3628 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t21 = (v3600 * v3553)
   t22 = (v3635 ^ v3613)
   t23 = (v3646 * v3602)
   t24 = (v3653 ^ v3549)
   t25 = (v3666 ^ v3664)
   t26 = (v3668 * v3664)
   t27 = (v3679 >> 0x3c)
   t28 = (v3688 >> 0x20)
   t29 = (v3690 >> (zext<64>(extract<7:0>(v3681)) & 0x3f))
   t30 = (v3704 ^ v3657)
   t31 = (v3697 ^ v3675)
   t32 = (v3713 * v3664)
   t33 = (v3720 ^ v3549)
   t34 = (v3731 ^ v3724)
   t35 = (v3642 ^ v3549)
   t36 = (v3758 + v3740)
   t37 = (v3733 | v3706)
   t38 = concat(0x0, ((v3780 == 1) ? 0x1 : 0x0))
   t39 = (v2988 ^ v3784)
   t40 = (v3786 * v3784)
   t41 = (v3797 >> 0x3c)
   t42 = (v3806 >> 0x20)
   t43 = (v3808 >> (zext<64>(extract<7:0>(v3799)) & 0x3f))
   t44 = (v3815 ^ v3793)
   t45 = (v3822 * v3784)
   t46 = (v3829 ^ v3549)
   t47 = concat(0x0, ((v3855 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3901)
   t49 = (v3760 * v3909)
   t50 = (v4084 - v4067)
   t51 = (v4107 + v4067)
   t52 = (v4296 - v4288)
   t53 = (v4306 + v4298)
   t54 = (v4526 - v4362)
   t55 = (v4701 - v4362)
   t56 = (v4724 + v4716)
   t57 = (v4953 - v4945)
   t58 = (v5159 - v4362)
   t59 = (v5193 + v5185)
   t60 = (v4945 + v2792)
   t61 = (v5219 + v5211)
   t62 = (v5265 - v5272)
   t63 = (v5282 + v5274)
   t64 = (v5292 + v5272)
   t65 = (v5304 - v5296)
   t66 = (v6291 - v6304)
   t67 = (v6300 - v6304)
   t68 = (v6414 - v6416)
   t69 = (v6471 - v6416)
   t70 = (v6514 - v6498)
   t71 = (v6542 + v6534)
   t72 = (v6575 * v6577)
   t73 = (v6608 - v6606)
   t74 = (v7259 - v7272)
   t75 = (v7268 - v7272)
   t76 = (v7355 - v2944)
   t77 = (v7357 - v6441)
   t78 = (v7375 + v7373)
   t79 = (v7410 + v6471)
   t80 = (v7433 ^ v7441)
   t81 = (v7450 - v7443)
   t82 = (v7460 + v7443)
   t83 = (v7472 - v7464)
   t84 = zext<?>(v7505)
   t85 = zext<?>(v7510)
   t86 = zext<?>(v7520)
   t87 = zext<?>(v7523)
   t88 = zext<?>(v7531)
   t89 = zext<?>(v7540)
   t90 = zext<?>(v7549)
   t91 = zext<?>(v7557)
   t92 = zext<?>(v7566)
   t93 = zext<?>(v7569)
   t94 = zext<?>(v7578)
   t95 = (v7586 >> 0x15)
   t96 = zext<?>(v7595)
   t97 = zext<?>(v7598)
   t98 = (v7606 >> 0x14)
   t99 = zext<?>(v7615)
  t100 = concat(0x0, (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7665)
  t102 = zext<?>(v7676)
  t103 = zext<?>(v7685)
  t104 = (v7686 << 0x15)
  t105 = (v7579 | v7696)
  t106 = zext<?>(v7712)
  t107 = (v7720 >> 0x2a)
  t108 = zext<?>(v7729)
  t109 = zext<?>(v7732)
  t110 = (v7740 >> 0x29)
  t111 = zext<?>(v7749)
  t112 = zext<?>(v7757)
  t113 = zext<?>(v7765)
  t114 = zext<?>(v7773)
  t115 = concat(0x0, ((v7794 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v7798)
  t117 = zext<?>(v7801)
  t118 = concat(0x0, (((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7826)
  t120 = zext<?>(v7842)
  t121 = (v7703 & v7851)
  t122 = zext<?>(v7862)
  t123 = zext<?>(v7871)
  t124 = (v7872 << 0x2a)
  t125 = (v7853 | v7882)
  t126 = (v7896 >> 0x3f)
  t127 = (v7441 >> 0x3e)
  t128 = zext<?>(v7912)
  t129 = concat(extract<63:8>(v7913), (extract<7:0>(v7912) ^ v5262))
  t130 = zext<?>(v7929)
  t131 = zext<?>(v7937)
  t132 = concat(0x1fff, (((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0))
  t133 = concat(0x1fff, ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7912) ^ v5262)))
  t134 = concat(0x0, (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0)))
  t135 = concat(0x0, ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))))
  t136 = zext<?>(v7976)
  t137 = zext<?>(v7985)
  t138 = concat(0x0, ((v7999 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((v7999 == 1) ? 0x1 : 0x0) & ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0)))))
  t140 = concat(0x0, (((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, ((((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0) | (((v7999 == 1) ? 0x1 : 0x0) & ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))))))
  t142 = concat(0x0, (((((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0) | (((v7999 == 1) ? 0x1 : 0x0) & ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7912) ^ v5262))))
  t143 = zext<?>(v8137)
  t144 = (v8138 << 0x3f)
  t145 = ((extract<0:0>((v7889 >> 0x3f)) == 0) ? v7889 : (v7889 & (v7889 - 0x8000000000000000)))
  t146 = (v8148 | v8140)
  t147 = (v8157 * v8150)
  t148 = (v8150 - v8163)
  t149 = (v8159 - v8163)
  t150 = (v8230 - v8228)
  t151 = (v8240 + v8232)
  t152 = (v8264 - v8256)
  t153 = (v8280 - v8256)
  t154 = (v8300 + v8298)
  t155 = (v8256 + v2792)
  t156 = (v8326 + v8318)
  t157 = (v8359 * v8361)
  t158 = (v8367 + v8363)
  t159 = (v8361 * v8381)
  t160 = (v8363 - v8377)
  t161 = (v8381 + v8387)
  t162 = (v8415 + v8407)
  t163 = (v8437 + v8429)
  t164 = (v8459 + v8451)
  t165 = (v8481 + v8473)
  t166 = (v8383 + v3003)
  t167 = (v8495 + v8377)
  t168 = (v8551 + v8543)
  t169 = (v8553 + v8018)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2403)
  t234 = extract<55:48>(v2403)
  t235 = extract<47:40>(v2403)
  t236 = extract<39:32>(v2403)
  t237 = extract<31:24>(v2403)
  t238 = extract<23:16>(v2403)
  t239 = extract<15:8>(v2403)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2869)
  t255 = extract<55:48>(v2869)
  t256 = extract<47:40>(v2869)
  t257 = extract<39:32>(v2869)
  t258 = extract<31:24>(v2869)
  t259 = extract<23:16>(v2869)
  t260 = extract<15:8>(v2869)
  t261 = extract<63:56>(v2962)
  t262 = extract<55:48>(v2962)
  t263 = extract<47:40>(v2962)
  t264 = extract<39:32>(v2962)
  t265 = extract<31:24>(v2962)
  t266 = extract<23:16>(v2962)
  t267 = extract<15:8>(v2962)
  t268 = extract<63:56>(v2990)
  t269 = extract<55:48>(v2990)
  t270 = extract<47:40>(v2990)
  t271 = extract<39:32>(v2990)
  t272 = extract<31:24>(v2990)
  t273 = extract<23:16>(v2990)
  t274 = extract<15:8>(v2990)
  t275 = extract<63:56>(v3016)
  t276 = extract<55:48>(v3016)
  t277 = extract<47:40>(v3016)
  t278 = extract<39:32>(v3016)
  t279 = extract<31:24>(v3016)
  t280 = extract<23:16>(v3016)
  t281 = extract<15:8>(v3016)
  t282 = extract<63:56>(v3042)
  t283 = extract<55:48>(v3042)
  t284 = extract<47:40>(v3042)
  t285 = extract<39:32>(v3042)
  t286 = extract<31:24>(v3042)
  t287 = extract<23:16>(v3042)
  t288 = extract<15:8>(v3042)
  t289 = extract<31:0>(v2057)
  t290 = extract<63:56>(v3056)
  t291 = extract<55:48>(v3056)
  t292 = extract<47:40>(v3056)
  t293 = extract<39:32>(v3056)
  t294 = extract<63:56>(v3071)
  t295 = extract<55:48>(v3071)
  t296 = extract<47:40>(v3071)
  t297 = extract<39:32>(v3071)
  t298 = extract<31:24>(v3071)
  t299 = extract<23:16>(v3071)
  t300 = extract<15:8>(v3071)
  t301 = extract<63:56>(v3084)
  t302 = extract<55:48>(v3084)
  t303 = extract<47:40>(v3084)
  t304 = extract<39:32>(v3084)
  t305 = extract<31:24>(v3084)
  t306 = extract<23:16>(v3084)
  t307 = extract<15:8>(v3084)
  t308 = extract<7:0>(v2057)
  t309 = extract<63:56>(v3069)
  t310 = extract<55:48>(v3069)
  t311 = extract<47:40>(v3069)
  t312 = extract<39:32>(v3069)
  t313 = extract<31:24>(v3069)
  t314 = extract<23:16>(v3069)
  t315 = extract<15:8>(v3069)
  t316 = extract<63:56>(v3740)
  t317 = extract<55:48>(v3740)
  t318 = extract<47:40>(v3740)
  t319 = extract<39:32>(v3740)
  t320 = extract<31:24>(v3740)
  t321 = extract<23:16>(v3740)
  t322 = extract<15:8>(v3740)
  t323 = (v3833 - v3840)
  t324 = (extract<31:0>(v3859) & extract<31:0>(v3782))
  t325 = extract<63:56>(v3902)
  t326 = extract<55:48>(v3902)
  t327 = extract<47:40>(v3902)
  t328 = extract<39:32>(v3902)
  t329 = extract<31:24>(v3901)
  t330 = extract<23:16>(v3901)
  t331 = extract<15:8>(v3901)
  t332 = extract<63:56>(v5233)
  t333 = extract<55:48>(v5233)
  t334 = extract<47:40>(v5233)
  t335 = extract<39:32>(v5233)
  t336 = extract<31:24>(v5233)
  t337 = extract<23:16>(v5233)
  t338 = extract<15:8>(v5233)
  t339 = extract<63:56>(v5354)
  t340 = extract<55:48>(v5354)
  t341 = extract<47:40>(v5354)
  t342 = extract<39:32>(v5354)
  t343 = extract<31:24>(v5354)
  t344 = extract<23:16>(v5354)
  t345 = extract<15:8>(v5354)
  t346 = extract<63:56>(v6350)
  t347 = extract<55:48>(v6350)
  t348 = extract<47:40>(v6350)
  t349 = extract<39:32>(v6350)
  t350 = extract<31:24>(v6350)
  t351 = extract<23:16>(v6350)
  t352 = extract<15:8>(v6350)
  t353 = extract<63:56>(v6556)
  t354 = extract<55:48>(v6556)
  t355 = extract<47:40>(v6556)
  t356 = extract<39:32>(v6556)
  t357 = extract<63:56>(v6587)
  t358 = extract<55:48>(v6587)
  t359 = extract<47:40>(v6587)
  t360 = extract<39:32>(v6587)
  t361 = extract<31:24>(v6587)
  t362 = extract<23:16>(v6587)
  t363 = extract<15:8>(v6587)
  t364 = extract<63:56>(v6651)
  t365 = extract<55:48>(v6651)
  t366 = extract<47:40>(v6651)
  t367 = extract<39:32>(v6651)
  t368 = extract<31:24>(v6651)
  t369 = extract<23:16>(v6651)
  t370 = extract<15:8>(v6651)
  t371 = extract<63:56>(v7486)
  t372 = extract<55:48>(v7486)
  t373 = extract<47:40>(v7486)
  t374 = extract<39:32>(v7486)
  t375 = extract<31:24>(v7486)
  t376 = extract<23:16>(v7486)
  t377 = extract<15:8>(v7486)
  t378 = extract<31:0>(v7441)
  t379 = (v7505 & 0x1fffff)
  t380 = (v7520 & 0x82b2a)
  t381 = (v7523 + v7523)
  t382 = (0x82b2a + extract<31:0>(v7441))
  t383 = (v7540 & 0x1fffff)
  t384 = -(v7531)
  t385 = extract<31:0>((v7441 + v7558))
  t386 = (v7566 + 0x82b2a)
  t387 = (v7569 & 0x1fffff)
  t388 = extract<31:0>(v7588)
  t389 = (v7595 & 0x1fffff)
  t390 = (extract<31:0>(v7608) & 0x14d98a)
  t391 = (v7578 - v7549)
  t392 = (v7549 - v7510)
  t393 = ((extract<31:0>(v7588) + 0x1a6cc5) + zext<?>(v7659))
  t394 = (v7665 - v7615)
  t395 = (v7676 - extract<31:0>(v7638))
  t396 = (v7685 & 0x1fffff)
  t397 = extract<31:0>(v7722)
  t398 = (v7729 & 0x1fffff)
  t399 = (extract<31:0>(v7742) & 0x198dc5)
  t400 = (v7665 & 0x1fffff)
  t401 = (v7615 | extract<31:0>(v7638))
  t402 = -(v7765)
  t403 = (v7773 & 0x1fffff)
  t404 = extract<31:0>(v7796)
  t405 = (v7798 & extract<31:0>(v7638))
  t406 = (v7712 - v7757)
  t407 = (v7801 | extract<31:0>(v7824))
  t408 = (v7757 - v7598)
  t409 = ((extract<31:0>(v7722) + 0x1cc6e2) + zext<?>(v7836))
  t410 = (v7842 - v7749)
  t411 = (v7862 - v7826)
  t412 = (extract<31:0>(v7905) ^ extract<31:0>(v7898))
  t413 = (v7871 & 0x1fffff)
  t414 = (v7842 & 0x1fffff)
  t415 = (v7732 - v7937)
  t416 = (v7826 + v7749)
  t417 = -(v7976)
  t418 = (v7985 & 0x1fffff)
  t419 = (v7929 - v7937)
  t420 = extract<63:56>(v8018)
  t421 = extract<55:48>(v8018)
  t422 = extract<47:40>(v8018)
  t423 = extract<39:32>(v8018)
  t424 = extract<31:24>(v8018)
  t425 = extract<23:16>(v8018)
  t426 = extract<15:8>(v8018)
  t427 = extract<63:56>(v8033)
  t428 = extract<55:48>(v8033)
  t429 = extract<47:40>(v8033)
  t430 = extract<39:32>(v8033)
  t431 = extract<31:24>(v8033)
  t432 = extract<23:16>(v8033)
  t433 = extract<15:8>(v8033)
  t434 = extract<63:56>(v8046)
  t435 = extract<55:48>(v8046)
  t436 = extract<47:40>(v8046)
  t437 = extract<39:32>(v8046)
  t438 = extract<63:56>(v8059)
  t439 = extract<55:48>(v8059)
  t440 = extract<47:40>(v8059)
  t441 = extract<39:32>(v8059)
  t442 = extract<31:24>(v8059)
  t443 = extract<23:16>(v8059)
  t444 = extract<15:8>(v8059)
  t445 = extract<63:56>(v7316)
  t446 = extract<55:48>(v7316)
  t447 = extract<47:40>(v7316)
  t448 = extract<39:32>(v7316)
  t449 = extract<31:24>(v7316)
  t450 = extract<23:16>(v7316)
  t451 = extract<15:8>(v7316)
  t452 = extract<63:56>(v7414)
  t453 = extract<55:48>(v7414)
  t454 = extract<47:40>(v7414)
  t455 = extract<39:32>(v7414)
  t456 = extract<31:24>(v7414)
  t457 = extract<23:16>(v7414)
  t458 = extract<15:8>(v7414)
  t459 = (((((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0) | (((v7999 == 1) ? 0x1 : 0x0) & ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7912) ^ v5262)))
  t460 = zext<?>(v8136)
  t461 = extract<63:56>(v8209)
  t462 = extract<55:48>(v8209)
  t463 = extract<47:40>(v8209)
  t464 = extract<39:32>(v8209)
  t465 = extract<31:24>(v8209)
  t466 = extract<23:16>(v8209)
  t467 = extract<15:8>(v8209)
  t468 = extract<63:56>(v8340)
  t469 = extract<55:48>(v8340)
  t470 = extract<47:40>(v8340)
  t471 = extract<39:32>(v8340)
  t472 = extract<31:24>(v8340)
  t473 = extract<23:16>(v8340)
  t474 = extract<15:8>(v8340)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142412df7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422c16f2: mov rbp, rsp
    rbp = v2770;

    // 0x1422c16fc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422c1707: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1422c170f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1422c172b: mov rax, rbx
    rax = v2818;

    // 0x1422c1731: mov rdx, rax
    rdx = v2822;

    // 0x1422c1758: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1422c178c: mov r9, r11
    r9 = v2918;

    // 0x1422c178f: or r9, r15
    r9 = v2867;

    // 0x1422c1796: mov r13, r10
    r13 = v2805;

    // 0x1422c179c: add rdi, r8
    rdi = v2946;

    // 0x1422c179f: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1422c17b4: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1422c17b9: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1422c17c5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1422c17d4: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x1422c17e0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1422c17ec: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1422c17fb: mov ecx, dword ptr [r12 + 0x120]
    rcx = t1;

    // 0x1422c1807: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1422c180f: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1422c181e: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1422c1848: mov r10, rax
    r10 = v2822;

    // 0x1422c1869: add rdi, r11
    rdi = v3143;

    // 0x1422c187a: sub rbx, rdx
    rbx = t2;

    // 0x1422c18b2: imul r10, rsi
    r10 = v3230;

    // 0x1422c18bc: mov r11, r10
    r11 = v3242;

    // 0x1422c18d0: mov r12, r15
    r12 = v2867;

    // 0x1422c1906: sub r9, rdi
    r9 = v3318;

    // 0x1422c1919: add r11, rdi
    r11 = v3344;

    // 0x1422c1920: add r11, r10
    r11 = v3352;

    // 0x1422c193b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3003;

    // 0x1422c1946: mov r10, rdi
    r10 = v3383;

    // 0x1422c1966: mov rdx, r14
    rdx = v2807;

    // 0x1422c196c: imul r11, rsi
    r11 = v3410;

    // 0x1422c1990: mov r14, rcx
    r14 = v3469;

    // 0x1422c19a1: mov r11, r8
    r11 = v2988;

    // 0x1422c19a4: xor r11, r9
    r11 = t3;

    // 0x1422c19a7: imul r11, r9
    r11 = t4;

    // 0x1422c19ab: mov rcx, r11
    rcx = v3494;

    // 0x1422c19ae: shr rcx, 0x3c
    rcx = t5;

    // 0x1422c19b2: mov r10, r11
    r10 = v3494;

    // 0x1422c19b5: shr r10, 0x20
    r10 = t6;

    // 0x1422c19b9: shr r10, cl
    r10 = t7;

    // 0x1422c19bc: add r14, rbx
    r14 = v3479;

    // 0x1422c19c6: xor r10, r11
    r10 = t8;

    // 0x1422c19c9: imul r10, r9
    r10 = t9;

    // 0x1422c19d7: mov r11, r8
    r11 = v2988;

    // 0x1422c19da: xor r11, r9
    r11 = t10;

    // 0x1422c19dd: imul r11, r9
    r11 = t11;

    // 0x1422c19e1: mov rcx, r11
    rcx = v3564;

    // 0x1422c19e4: shr rcx, 0x3c
    rcx = t12;

    // 0x1422c19e8: mov rbx, r11
    rbx = v3564;

    // 0x1422c19eb: shr rbx, 0x20
    rbx = t13;

    // 0x1422c19ef: shr rbx, cl
    rbx = t14;

    // 0x1422c19f2: xor rbx, r11
    rbx = t15;

    // 0x1422c19f5: mov r13, rbx
    r13 = v3593;

    // 0x1422c1a02: mov r14, r8
    r14 = v2988;

    // 0x1422c1a05: xor r14, rbx
    r14 = t16;

    // 0x1422c1a08: imul r14, rbx
    r14 = t17;

    // 0x1422c1a0c: mov rcx, r14
    rcx = v3613;

    // 0x1422c1a0f: shr rcx, 0x3c
    rcx = t18;

    // 0x1422c1a13: mov r11, r14
    r11 = v3613;

    // 0x1422c1a16: shr r11, 0x20
    r11 = t19;

    // 0x1422c1a1a: shr r11, cl
    r11 = t20;

    // 0x1422c1a1d: imul r13, r9
    r13 = t21;

    // 0x1422c1a21: xor r11, r14
    r11 = t22;

    // 0x1422c1a24: imul r11, rbx
    r11 = t23;

    // 0x1422c1a28: xor r11, r10
    r11 = t24;

    // 0x1422c1a35: mov rbx, r8
    rbx = v2988;

    // 0x1422c1a38: xor rbx, r9
    rbx = t25;

    // 0x1422c1a3b: imul rbx, r9
    rbx = t26;

    // 0x1422c1a3f: mov rcx, rbx
    rcx = v3675;

    // 0x1422c1a42: shr rcx, 0x3c
    rcx = t27;

    // 0x1422c1a46: mov r14, rbx
    r14 = v3675;

    // 0x1422c1a49: shr r14, 0x20
    r14 = t28;

    // 0x1422c1a4d: shr r14, cl
    r14 = t29;

    // 0x1422c1a5a: xor rcx, r11
    rcx = t30;

    // 0x1422c1a5d: xor r14, rbx
    r14 = t31;

    // 0x1422c1a60: imul r14, r9
    r14 = t32;

    // 0x1422c1a64: xor r14, r10
    r14 = t33;

    // 0x1422c1a71: xor r11, r14
    r11 = t34;

    // 0x1422c1a74: xor r13, r10
    r13 = t35;

    // 0x1422c1a88: add r9, r13
    r9 = t36;

    // 0x1422c1a8d: or r11, rcx
    r11 = t37;

    // 0x1422c1a90: sete bl
    rbx = t38;

    // 0x1422c1a9d: xor r8, r11
    r8 = t39;

    // 0x1422c1aa0: imul r8, r11
    r8 = t40;

    // 0x1422c1aa4: mov rcx, r8
    rcx = v3793;

    // 0x1422c1aa7: shr rcx, 0x3c
    rcx = t41;

    // 0x1422c1aab: mov r14, r8
    r14 = v3793;

    // 0x1422c1aae: shr r14, 0x20
    r14 = t42;

    // 0x1422c1ab2: shr r14, cl
    r14 = t43;

    // 0x1422c1ab5: xor r14, r8
    r14 = t44;

    // 0x1422c1ab8: imul r14, r11
    r14 = t45;

    // 0x1422c1abc: xor r14, r10
    r14 = t46;

    // 0x1422c1acf: sete r8b
    r8 = t47;

    // 0x1422c1ad3: mov r14, r8
    r14 = v3857;

    // 0x1422c1ae0: mov r11, rdi
    r11 = v3383;

    // 0x1422c1ae3: xor r11, r8
    r11 = v3861;

    // 0x1422c1aea: mov rcx, r11
    rcx = v3872;

    // 0x1422c1af1: mov r10, r11
    r10 = v3872;

    // 0x1422c1afb: and r14d, ebx
    r14 = t48;

    // 0x1422c1afe: mov r13, r14
    r13 = v3902;

    // 0x1422c1b19: mov rbx, rdi
    rbx = v3383;

    // 0x1422c1b1c: xor rbx, r11
    rbx = v3933;

    // 0x1422c1b23: mov rcx, rbx
    rcx = v3944;

    // 0x1422c1b2a: mov r8, rbx
    r8 = v3944;

    // 0x1422c1b48: mov rbx, rdi
    rbx = v3383;

    // 0x1422c1b4b: xor rbx, r11
    rbx = v3991;

    // 0x1422c1b52: mov rcx, rbx
    rcx = v4002;

    // 0x1422c1b59: mov r14, rbx
    r14 = v4002;

    // 0x1422c1b87: imul r9, r13
    r9 = t49;

    // 0x1422c1b8b: mov r14, rsi
    r14 = v2899;

    // 0x1422c1b91: mov r13, rdx
    r13 = v3427;

    // 0x1422c1ba1: sub r10, r9
    r10 = t50;

    // 0x1422c1bae: imul r10, rsi
    r10 = v4086;

    // 0x1422c1bc5: mov r11, rdi
    r11 = v3383;

    // 0x1422c1bc8: xor r11, rsi
    r11 = v4127;

    // 0x1422c1bcf: mov rcx, r11
    rcx = v4138;

    // 0x1422c1bd6: mov r14, r11
    r14 = v4138;

    // 0x1422c1c05: mov r11, rsi
    r11 = v4201;

    // 0x1422c1c19: xor rdi, rsi
    rdi = v4221;

    // 0x1422c1c20: mov rcx, rdi
    rcx = v4230;

    // 0x1422c1c27: mov rbx, rdi
    rbx = v4230;

    // 0x1422c1c2e: shr rbx, cl
    rbx = v4245;

    // 0x1422c1c42: add r10, r9
    r10 = t51;

    // 0x1422c1c45: mov rcx, rbx
    rcx = v4270;

    // 0x1422c1c48: sub rcx, r10
    rcx = t52;

    // 0x1422c1c55: add rsi, rcx
    rsi = t53;

    // 0x1422c1c62: mov r15, qword ptr [rbp - 0x80]
    r15 = v3029;

    // 0x1422c1c66: mov r9, r15
    r9 = v4318;

    // 0x1422c1c69: xor r9, r8
    r9 = v4316;

    // 0x1422c1c70: mov rcx, r9
    rcx = v4329;

    // 0x1422c1c77: mov rdi, r9
    rdi = v4329;

    // 0x1422c1c85: add rsi, r10
    rsi = v4288;

    // 0x1422c1c99: mov r10, r15
    r10 = v4318;

    // 0x1422c1c9c: xor r10, r9
    r10 = v4381;

    // 0x1422c1ca3: mov rcx, r10
    rcx = v4392;

    // 0x1422c1caa: mov r8, r10
    r8 = v4392;

    // 0x1422c1cc8: mov r10, r15
    r10 = v4318;

    // 0x1422c1ccb: xor r10, r9
    r10 = v4439;

    // 0x1422c1cd2: mov rcx, r10
    rcx = v4450;

    // 0x1422c1cd9: mov r11, r10
    r11 = v4450;

    // 0x1422c1d07: mov r10, r12
    r10 = v3274;

    // 0x1422c1d1a: sub rdi, rsi
    rdi = t54;

    // 0x1422c1d3e: mov r9, r15
    r9 = v4318;

    // 0x1422c1d41: xor r9, rdx
    r9 = v4569;

    // 0x1422c1d48: mov rcx, r9
    rcx = v4580;

    // 0x1422c1d4f: mov r10, r9
    r10 = v4580;

    // 0x1422c1d8a: mov r9, r15
    r9 = v4318;

    // 0x1422c1d8d: xor r9, rdx
    r9 = v4650;

    // 0x1422c1d94: mov rcx, r9
    rcx = v4661;

    // 0x1422c1d9b: mov r10, r9
    r10 = v4661;

    // 0x1422c1daf: sub r10, rsi
    r10 = t55;

    // 0x1422c1db2: sub r10, rdi
    r10 = v4708;

    // 0x1422c1dbf: add rdx, r10
    rdx = t56;

    // 0x1422c1dcc: mov r10, r15
    r10 = v4318;

    // 0x1422c1dcf: xor r10, r9
    r10 = v4734;

    // 0x1422c1dd6: mov rcx, r10
    rcx = v4745;

    // 0x1422c1ddd: mov r8, r10
    r8 = v4745;

    // 0x1422c1df4: mov rbx, r15
    rbx = v4318;

    // 0x1422c1df7: xor rbx, r11
    rbx = v4781;

    // 0x1422c1dfe: mov rcx, rbx
    rcx = v4792;

    // 0x1422c1e05: mov r10, rbx
    r10 = v4792;

    // 0x1422c1e27: mov r11, r15
    r11 = v4318;

    // 0x1422c1e2a: xor r11, r9
    r11 = v4843;

    // 0x1422c1e31: mov rcx, r11
    rcx = v4854;

    // 0x1422c1e38: mov rbx, r11
    rbx = v4854;

    // 0x1422c1e7a: add r9, rsi
    r9 = v4362;

    // 0x1422c1e87: sub r10, r9
    r10 = t57;

    // 0x1422c1ea7: mov r11, r15
    r11 = v4318;

    // 0x1422c1eaa: xor r11, rax
    r11 = v4996;

    // 0x1422c1eb1: mov rcx, r11
    rcx = v5007;

    // 0x1422c1eb8: mov r14, r11
    r14 = v5007;

    // 0x1422c1ee6: mov r14, rcx
    r14 = v5070;

    // 0x1422c1ef7: mov r11, r15
    r11 = v4318;

    // 0x1422c1efa: xor r11, rax
    r11 = v5090;

    // 0x1422c1f01: mov rcx, r11
    rcx = v5101;

    // 0x1422c1f08: mov rbx, r11
    rbx = v5101;

    // 0x1422c1f23: mov rax, rbx
    rax = v5141;

    // 0x1422c1f26: sub rax, rsi
    rax = t58;

    // 0x1422c1f29: sub rax, rdi
    rax = v5161;

    // 0x1422c1f2c: sub rax, rdx
    rax = v5169;

    // 0x1422c1f2f: sub rax, r10
    rax = v5177;

    // 0x1422c1f3c: add rcx, rax
    rcx = t59;

    // 0x1422c1f3f: add r9, qword ptr [rbp - 0xd0]
    r9 = t60;

    // 0x1422c1f46: add r9, r10
    r9 = v5203;

    // 0x1422c1f53: add rax, r9
    rax = t61;

    // 0x1422c1f5a: add rax, rcx
    rax = v5221;

    // 0x1422c1f75: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3069;

    // 0x1422c1f7c: sub rax, rdx
    rax = t62;

    // 0x1422c1f89: add rcx, rax
    rcx = t63;

    // 0x1422c1f8c: imul rcx, qword ptr [rbp - 0x90]
    rcx = v5284;

    // 0x1422c1f94: add rcx, rdx
    rcx = t64;

    // 0x1422c1f97: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x1422c1f9b: sub rax, rcx
    rax = t65;

    // 0x1422c1f9e: or r12, qword ptr [rbp - 0xb8]
    r12 = v4536;

    // 0x1422c1fa9: or r12, qword ptr [rbp - 0x88]
    r12 = v4201;

    // 0x1422c1fbb: add rax, rcx
    rax = v5296;

    // 0x1422c1fc7: mov r8, r15
    r8 = v4318;

    // 0x1422c1fcd: mov rdx, r15
    rdx = v4318;

    // 0x1422c1fde: mov rax, rsi
    rax = v5400;

    // 0x1422c1fec: mov r9, r15
    r9 = v5413;

    // 0x1422c2001: add r9, rcx
    r9 = v5426;

    // 0x1422c2004: mov rcx, r9
    rcx = v5441;

    // 0x1422c2007: add r9, rax
    r9 = v5406;

    // 0x1422c205d: mov rax, r9
    rax = v5451;

    // 0x1422c2064: mov r10, rax
    r10 = v5582;

    // 0x1422c206b: mov rax, r9
    rax = v5451;

    // 0x1422c20f3: mov r8, qword ptr [rbp - 0x80]
    r8 = v3029;

    // 0x1422c2125: mov rsi, rdi
    rsi = v5500;

    // 0x1422c212e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5482;

    // 0x1422c221b: btr r12, 0x3f
    r12 = v6092;

    // 0x1422c2220: or r12, rax
    r12 = v6280;

    // 0x1422c2237: mov rax, qword ptr [rbp - 0x10]
    rax = v5354;

    // 0x1422c223b: sub r12, rax
    r12 = t66;

    // 0x1422c223e: mov r9, qword ptr [rbp - 0x78]
    r9 = v4963;

    // 0x1422c2246: sub rcx, rax
    rcx = t67;

    // 0x1422c2249: add rax, r12
    rax = v6304;

    // 0x1422c224c: sub rcx, r12
    rcx = v6320;

    // 0x1422c224f: mov r10, qword ptr [rbp - 0x60]
    r10 = v5070;

    // 0x1422c2257: add rcx, rax
    rcx = v6328;

    // 0x1422c225e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4075;

    // 0x1422c2270: or rax, qword ptr [rbp - 0x48]
    rax = v2918;

    // 0x1422c2274: or rax, qword ptr [rbp - 0x30]
    rax = v5314;

    // 0x1422c2278: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2962;

    // 0x1422c227c: mov r8, qword ptr [rbp - 0x38]
    r8 = v3056;

    // 0x1422c2280: sub rdx, r8
    rdx = t68;

    // 0x1422c2283: or rax, qword ptr [rbp - 0x88]
    rax = v4201;

    // 0x1422c228e: mov rsi, rdx
    rsi = v6433;

    // 0x1422c22ac: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2944;

    // 0x1422c22bd: sub rcx, r8
    rcx = t69;

    // 0x1422c22c0: lea rdx, [rsi + r8]
    rdx = v6416;

    // 0x1422c22c4: sub rcx, rsi
    rcx = v6490;

    // 0x1422c22d9: sub rsi, rdx
    rsi = t70;

    // 0x1422c22dc: add rdx, rcx
    rdx = v6498;

    // 0x1422c22df: sub rsi, rcx
    rsi = v6518;

    // 0x1422c22ec: add rcx, rsi
    rcx = t71;

    // 0x1422c22f3: add rcx, rdx
    rcx = v6526;

    // 0x1422c2304: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2990;

    // 0x1422c2308: imul rdx, rcx
    rdx = t72;

    // 0x1422c2310: add rdx, rcx
    rdx = v6577;

    // 0x1422c2317: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3042;

    // 0x1422c231e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3016;

    // 0x1422c2322: sub rdx, rcx
    rdx = t73;

    // 0x1422c233b: add rsi, rdi
    rsi = v6461;

    // 0x1422c2342: add rdx, rcx
    rdx = v6606;

    // 0x1422c2349: mov rax, qword ptr [rbp - 0x58]
    rax = v5582;

    // 0x1422c2356: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5615;

    // 0x1422c2377: mov rax, qword ptr [rbp - 0x100]
    rax = v5536;

    // 0x1422c2380: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5451;

    // 0x1422c23ab: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5573;

    // 0x1422c2439: mov rsi, rbx
    rsi = v7027;

    // 0x1422c244d: or r8, rsi
    r8 = v7046;

    // 0x1422c2479: mov r14, qword ptr [rbp - 0x68]
    r14 = v6692;

    // 0x1422c24c1: btr r8, 0x3f
    r8 = v7053;

    // 0x1422c24c6: or r8, rax
    r8 = v7257;

    // 0x1422c24d7: mov rax, qword ptr [rbp - 0x18]
    rax = v6651;

    // 0x1422c24db: sub r8, rax
    r8 = t74;

    // 0x1422c24e3: sub r11, rax
    r11 = t75;

    // 0x1422c24e6: add rax, r8
    rax = v7272;

    // 0x1422c24e9: sub r11, r8
    r11 = v7286;

    // 0x1422c24ec: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5070;

    // 0x1422c24f4: add r11, rax
    r11 = v7294;

    // 0x1422c2501: mov rax, qword ptr [rbp - 0x80]
    rax = v3029;

    // 0x1422c250d: add rsi, rax
    rsi = v7326;

    // 0x1422c2514: mov rax, qword ptr [rbp - 0xb0]
    rax = v3069;

    // 0x1422c251b: sub rax, qword ptr [rbp - 0xc0]
    rax = t76;

    // 0x1422c2522: sub rax, qword ptr [rbp - 0x30]
    rax = t77;

    // 0x1422c2526: mov rcx, rax
    rcx = v7365;

    // 0x1422c2533: add rax, rcx
    rax = t78;

    // 0x1422c2536: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6380;

    // 0x1422c2543: or rbx, rdx
    rbx = v7396;

    // 0x1422c2546: imul rbx, rax
    rbx = v7377;

    // 0x1422c254a: add rbx, qword ptr [rbp - 0x40]
    rbx = t79;

    // 0x1422c2569: mov r10, qword ptr [rbp - 0x158]
    r10 = v3071;

    // 0x1422c2570: xor rcx, r10
    rcx = t80;

    // 0x1422c2573: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3042;

    // 0x1422c257a: sub rdx, rcx
    rdx = t81;

    // 0x1422c257d: imul rdx, qword ptr [rbp - 0x90]
    rdx = v7452;

    // 0x1422c2585: add rdx, rcx
    rdx = t82;

    // 0x1422c2588: mov rax, qword ptr [rbp - 0x98]
    rax = v3084;

    // 0x1422c258f: sub rax, rdx
    rax = t83;

    // 0x1422c259a: add rax, rdx
    rax = v7464;

    // 0x1422c25a4: mov eax, r10d
    rax = t84;

    // 0x1422c25ac: and eax, esi
    rax = t85;

    // 0x1422c25b3: mov ecx, r10d
    rcx = t86;

    // 0x1422c25b6: and ecx, edx
    rcx = t87;

    // 0x1422c25b8: add ecx, ecx
    rcx = t88;

    // 0x1422c25ba: add edx, r10d
    rdx = t89;

    // 0x1422c25bd: and edx, esi
    rdx = t90;

    // 0x1422c25bf: neg ecx
    rcx = t91;

    // 0x1422c25c1: lea edi, [r10 + rcx]
    rdi = t92;

    // 0x1422c25c5: add edi, 0x82b2a
    rdi = t93;

    // 0x1422c25cb: and edi, esi
    rdi = t94;

    // 0x1422c25cd: mov rcx, r10
    rcx = v7441;

    // 0x1422c25d0: shr rcx, 0x15
    rcx = t95;

    // 0x1422c25d4: mov r14d, ecx
    r14 = t96;

    // 0x1422c25d7: and r14d, esi
    r14 = t97;

    // 0x1422c25da: mov r15, r10
    r15 = v7441;

    // 0x1422c25dd: shr r15, 0x14
    r15 = t98;

    // 0x1422c25e1: and r15d, 0x14d98a
    r15 = t99;

    // 0x1422c25ed: seta r8b
    r8 = t100;

    // 0x1422c25fb: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3364;

    // 0x1422c2602: mov r12, qword ptr [rbp - 0x140]
    r12 = v3523;

    // 0x1422c260f: adc ecx, 0x1a6cc5
    rcx = t101;

    // 0x1422c2615: mov eax, ecx
    rax = t101;

    // 0x1422c2617: sub eax, r15d
    rax = t102;

    // 0x1422c261a: sub eax, r8d
    rax = t103;

    // 0x1422c261d: mov edx, eax
    rdx = t103;

    // 0x1422c261f: shl rax, 0x15
    rax = t104;

    // 0x1422c2623: or rdi, rax
    rdi = t105;

    // 0x1422c262b: and edx, eax
    rdx = t106;

    // 0x1422c262d: mov r9, r10
    r9 = v7441;

    // 0x1422c2630: shr r9, 0x2a
    r9 = t107;

    // 0x1422c2634: mov r13d, r9d
    r13 = t108;

    // 0x1422c2637: and r13d, eax
    r13 = t109;

    // 0x1422c263a: mov rsi, r10
    rsi = v7441;

    // 0x1422c263d: shr rsi, 0x29
    rsi = t110;

    // 0x1422c2641: and esi, 0x198dc5
    rsi = t111;

    // 0x1422c2647: and ecx, eax
    rcx = t112;

    // 0x1422c2649: or r15d, r8d
    r15 = t113;

    // 0x1422c264c: neg r15d
    r15 = t114;

    // 0x1422c2658: sete al
    rax = t115;

    // 0x1422c265b: mov r12d, eax
    r12 = t116;

    // 0x1422c265e: and r12d, r8d
    r12 = t117;

    // 0x1422c2666: seta r15b
    r15 = t118;

    // 0x1422c266a: or r12d, r15d
    r12 = t119;

    // 0x1422c2670: adc r9d, 0x1cc6e2
    r9 = t120;

    // 0x1422c2681: and rdi, rcx
    rdi = t121;

    // 0x1422c2684: mov edx, r9d
    rdx = t120;

    // 0x1422c2687: sub edx, esi
    rdx = t122;

    // 0x1422c2689: sub edx, r12d
    rdx = t123;

    // 0x1422c268c: mov ecx, edx
    rcx = t123;

    // 0x1422c268e: shl rdx, 0x2a
    rdx = t124;

    // 0x1422c2692: or rdi, rdx
    rdi = t125;

    // 0x1422c2695: mov rdx, r10
    rdx = v7441;

    // 0x1422c2698: shr rdx, 0x3f
    rdx = t126;

    // 0x1422c269c: shr r10, 0x3e
    r10 = t127;

    // 0x1422c26a0: xor r10d, edx
    r10 = t128;

    // 0x1422c26a3: xor r10b, byte ptr [rbp - 0x70]
    r10 = t129;

    // 0x1422c26ac: and ecx, edx
    rcx = t130;

    // 0x1422c26ae: and r9d, edx
    r9 = t131;

    // 0x1422c26b4: seta dl
    rdx = t132;

    // 0x1422c26b7: xor dl, r10b
    rdx = t133;

    // 0x1422c26ba: and al, r8b
    rax = t134;

    // 0x1422c26bd: or r15b, al
    r15 = t135;

    // 0x1422c26c0: add r12d, esi
    r12 = t136;

    // 0x1422c26c3: neg r12d
    r12 = t137;

    // 0x1422c26cd: sete al
    rax = t138;

    // 0x1422c26d0: and al, r15b
    rax = t139;

    // 0x1422c26d6: mov r14, qword ptr [rbp - 0x118]
    r14 = v5233;

    // 0x1422c26dd: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x1422c26e8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6350;

    // 0x1422c26f1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6556;

    // 0x1422c26fa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6587;

    // 0x1422c2706: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6632;

    // 0x1422c271a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7336;

    // 0x1422c272e: seta cl
    rcx = t140;

    // 0x1422c2731: or cl, al
    rcx = t141;

    // 0x1422c2733: xor cl, dl
    rcx = t142;

    // 0x1422c2735: movzx eax, cl
    rax = t143;

    // 0x1422c2738: shl rax, 0x3f
    rax = t144;

    // 0x1422c273c: btr rdi, 0x3f
    rdi = t145;

    // 0x1422c2741: or rdi, rax
    rdi = t146;

    // 0x1422c274e: imul rax, rdi
    rax = t147;

    // 0x1422c2752: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7486;

    // 0x1422c2759: sub rdi, rcx
    rdi = t148;

    // 0x1422c275c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4963;

    // 0x1422c2764: sub rax, rcx
    rax = t149;

    // 0x1422c2767: add rcx, rdi
    rcx = v8163;

    // 0x1422c276a: sub rax, rdi
    rax = v8179;

    // 0x1422c276d: mov r11, qword ptr [rbp - 0x60]
    r11 = v5070;

    // 0x1422c2775: add rax, rcx
    rax = v8187;

    // 0x1422c2780: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3740;

    // 0x1422c2787: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4270;

    // 0x1422c278e: sub rdx, rcx
    rdx = t150;

    // 0x1422c279b: add rax, rdx
    rax = t151;

    // 0x1422c279e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4201;

    // 0x1422c27a9: add rax, rcx
    rax = v8228;

    // 0x1422c27b6: sub rcx, rax
    rcx = t152;

    // 0x1422c27b9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4536;

    // 0x1422c27c4: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5141;

    // 0x1422c27cb: sub rdx, rax
    rdx = t153;

    // 0x1422c27ce: sub rdx, rcx
    rdx = v8282;

    // 0x1422c27d1: mov rsi, rdx
    rsi = v8290;

    // 0x1422c27de: add rdx, rsi
    rdx = t154;

    // 0x1422c27e1: add rax, qword ptr [rbp - 0xd0]
    rax = t155;

    // 0x1422c27e8: add rax, rcx
    rax = v8310;

    // 0x1422c27f5: add rcx, rax
    rcx = t156;

    // 0x1422c27fc: add rcx, rdx
    rcx = v8328;

    // 0x1422c2811: mov rax, qword ptr [rbp - 0x138]
    rax = v3902;

    // 0x1422c2818: imul rdx, rax
    rdx = t157;

    // 0x1422c2826: add rcx, rdx
    rcx = t158;

    // 0x1422c2829: imul rcx, qword ptr [rbp - 0x90]
    rcx = v8369;

    // 0x1422c283b: imul rax, rsi
    rax = t159;

    // 0x1422c283f: sub rdx, rcx
    rdx = t160;

    // 0x1422c2842: add rsi, rdx
    rsi = t161;

    // 0x1422c2849: sub rdx, rsi
    rdx = v8387;

    // 0x1422c2856: add rdi, rdx
    rdi = t162;

    // 0x1422c285d: sub rdx, rdi
    rdx = v8407;

    // 0x1422c286a: add r8, rdx
    r8 = t163;

    // 0x1422c2875: sub rdx, r8
    rdx = v8429;

    // 0x1422c2882: add r9, rdx
    r9 = t164;

    // 0x1422c2889: sub rdx, r9
    rdx = v8451;

    // 0x1422c2896: add r10, rdx
    r10 = t165;

    // 0x1422c289d: add rax, qword ptr [rbp - 0xd8]
    rax = t166;

    // 0x1422c28a4: add rax, rcx
    rax = t167;

    // 0x1422c28a7: add rax, rsi
    rax = v8503;

    // 0x1422c28aa: add rax, rdi
    rax = v8511;

    // 0x1422c28ad: add rax, r8
    rax = v8519;

    // 0x1422c28b0: add rax, r9
    rax = v8527;

    // 0x1422c28b3: add rax, r10
    rax = v8535;

    // 0x1422c28c0: add rcx, rax
    rcx = t168;

    // 0x1422c28c3: add rcx, r14
    rcx = t169;

    // 0x1422c28cd: pop rbp
    rbp = v2057;

    // 0x140399d41: mov rsp, r12
    rsp = v8020;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8033;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8046;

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
    rsi = v8059;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7316;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8096;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7414;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8209;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140399d51: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee77 = t177;
    *(uint8_t*)0x7fff001fee76 = t178;
    *(uint8_t*)0x7fff001fee75 = t179;
    *(uint8_t*)0x7fff001fee74 = t180;
    *(uint8_t*)0x7fff001fee73 = t181;
    *(uint8_t*)0x7fff001fee72 = t182;
    *(uint8_t*)0x7fff001fee71 = t183;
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
    *(uint8_t*)0x7fff001fee97 = t184;
    *(uint8_t*)0x7fff001fee96 = t185;
    *(uint8_t*)0x7fff001fee95 = t186;
    *(uint8_t*)0x7fff001fee94 = t187;
    *(uint8_t*)0x7fff001fee93 = t188;
    *(uint8_t*)0x7fff001fee92 = t189;
    *(uint8_t*)0x7fff001fee91 = t190;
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
    *(uint8_t*)0x7fff001feecf = t191;
    *(uint8_t*)0x7fff001feece = t192;
    *(uint8_t*)0x7fff001feecd = t193;
    *(uint8_t*)0x7fff001feecc = t194;
    *(uint8_t*)0x7fff001feecb = t195;
    *(uint8_t*)0x7fff001feeca = t196;
    *(uint8_t*)0x7fff001feec9 = t197;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint8_t*)0x7fff001fef2f = t205;
    *(uint8_t*)0x7fff001fef2e = t206;
    *(uint8_t*)0x7fff001fef2d = t207;
    *(uint8_t*)0x7fff001fef2c = t208;
    *(uint8_t*)0x7fff001fef2b = t209;
    *(uint8_t*)0x7fff001fef2a = t210;
    *(uint8_t*)0x7fff001fef29 = t211;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t212;
    *(uint8_t*)0x7fff001fef3e = t213;
    *(uint8_t*)0x7fff001fef3d = t214;
    *(uint8_t*)0x7fff001fef3c = t215;
    *(uint8_t*)0x7fff001fef3b = t216;
    *(uint8_t*)0x7fff001fef3a = t217;
    *(uint8_t*)0x7fff001fef39 = t218;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t219;
    *(uint8_t*)0x7fff001fef46 = t220;
    *(uint8_t*)0x7fff001fef45 = t221;
    *(uint8_t*)0x7fff001fef44 = t222;
    *(uint8_t*)0x7fff001fef43 = t223;
    *(uint8_t*)0x7fff001fef42 = t224;
    *(uint8_t*)0x7fff001fef41 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef97 = t233;
    *(uint8_t*)0x7fff001fef96 = t234;
    *(uint8_t*)0x7fff001fef95 = t235;
    *(uint8_t*)0x7fff001fef94 = t236;
    *(uint8_t*)0x7fff001fef93 = t237;
    *(uint8_t*)0x7fff001fef92 = t238;
    *(uint8_t*)0x7fff001fef91 = t239;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t240;
    *(uint8_t*)0x7fff001fef9e = t241;
    *(uint8_t*)0x7fff001fef9d = t242;
    *(uint8_t*)0x7fff001fef9c = t243;
    *(uint8_t*)0x7fff001fef9b = t244;
    *(uint8_t*)0x7fff001fef9a = t245;
    *(uint8_t*)0x7fff001fef99 = t246;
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
    *(uint8_t*)0x7fff001fefb7 = t247;
    *(uint8_t*)0x7fff001fefb6 = t248;
    *(uint8_t*)0x7fff001fefb5 = t249;
    *(uint8_t*)0x7fff001fefb4 = t250;
    *(uint8_t*)0x7fff001fefb3 = t251;
    *(uint8_t*)0x7fff001fefb2 = t252;
    *(uint8_t*)0x7fff001fefb1 = t253;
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

    // 0x14043ec6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142412e08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142412e19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422c16f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422c1700: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xb0;
    *(uint8_t*)0x7fff001fed66 = 0xcd;
    *(uint8_t*)0x7fff001fed65 = 0x86;
    *(uint8_t*)0x7fff001fed64 = 0xaf;
    *(uint8_t*)0x7fff001fed63 = 0x37;
    *(uint8_t*)0x7fff001fed62 = 0xc2;
    *(uint8_t*)0x7fff001fed61 = 0x32;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1422c1751: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcb6e7c58ad6d6518;

    // 0x1422c175d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x1422c176d: cmp r14, r9
    *(bytes<0>*)<sym> = 0x2ab6bc6cc44422a0;

    // 0x1422c1781: cmp r14, r9
    *(bytes<0>*)<sym> = 0x2ab6bc6cc444229f;

    // 0x1422c1788: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2918;

    // 0x1422c17a4: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t261;
    *(uint8_t*)0x7fff001fedf6 = t262;
    *(uint8_t*)0x7fff001fedf5 = t263;
    *(uint8_t*)0x7fff001fedf4 = t264;
    *(uint8_t*)0x7fff001fedf3 = t265;
    *(uint8_t*)0x7fff001fedf2 = t266;
    *(uint8_t*)0x7fff001fedf1 = t267;
    *(uint64_t*)0x7fff001fedf0 = v2962;

    // 0x1422c17a8: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1422c17c1: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t268;
    *(uint8_t*)0x7fff001fede6 = t269;
    *(uint8_t*)0x7fff001fede5 = t270;
    *(uint8_t*)0x7fff001fede4 = t271;
    *(uint8_t*)0x7fff001fede3 = t272;
    *(uint8_t*)0x7fff001fede2 = t273;
    *(uint8_t*)0x7fff001fede1 = t274;
    *(uint64_t*)0x7fff001fede0 = v2990;

    // 0x1422c17cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3003;

    // 0x1422c17dc: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t275;
    *(uint8_t*)0x7fff001fee1e = t276;
    *(uint8_t*)0x7fff001fee1d = t277;
    *(uint8_t*)0x7fff001fee1c = t278;
    *(uint8_t*)0x7fff001fee1b = t279;
    *(uint8_t*)0x7fff001fee1a = t280;
    *(uint8_t*)0x7fff001fee19 = t281;
    *(uint64_t*)0x7fff001fee18 = v3016;

    // 0x1422c17e8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3029;

    // 0x1422c17f4: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v3042;

    // 0x1422c17fb: mov ecx, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t289;

    // 0x1422c1803: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t290;
    *(uint8_t*)0x7fff001fedfe = t291;
    *(uint8_t*)0x7fff001fedfd = t292;
    *(uint8_t*)0x7fff001fedfc = t293;
    *(uint8_t*)0x7fff001fedfb = t230;
    *(uint8_t*)0x7fff001fedfa = t231;
    *(uint8_t*)0x7fff001fedf9 = t232;
    *(uint64_t*)0x7fff001fedf8 = v3056;

    // 0x1422c1817: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t294;
    *(uint8_t*)0x7fff001fecde = t295;
    *(uint8_t*)0x7fff001fecdd = t296;
    *(uint8_t*)0x7fff001fecdc = t297;
    *(uint8_t*)0x7fff001fecdb = t298;
    *(uint8_t*)0x7fff001fecda = t299;
    *(uint8_t*)0x7fff001fecd9 = t300;
    *(uint64_t*)0x7fff001fecd8 = v3071;

    // 0x1422c1826: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t301;
    *(uint8_t*)0x7fff001fed9e = t302;
    *(uint8_t*)0x7fff001fed9d = t303;
    *(uint8_t*)0x7fff001fed9c = t304;
    *(uint8_t*)0x7fff001fed9b = t305;
    *(uint8_t*)0x7fff001fed9a = t306;
    *(uint8_t*)0x7fff001fed99 = t307;
    *(uint64_t*)0x7fff001fed98 = v3084;

    // 0x1422c1837: mov qword ptr [r11 + rdi], r10
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x60;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x4;
    *(uint64_t*)0x7fff001ff028 = v2986;

    // 0x1422c1862: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2944;

    // 0x1422c1876: mov dword ptr [r10 + rdi], ecx
    *(uint8_t*)0x7fff001ff023 = t230;
    *(uint8_t*)0x7fff001ff022 = t231;
    *(uint8_t*)0x7fff001ff021 = t232;
    *(uint8_t*)0x7fff001ff020 = t308;
    *(uint32_t*)0x7fff001ff020 = v3055;

    // 0x1422c187d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t309;
    *(uint8_t*)0x7fff001fed86 = t310;
    *(uint8_t*)0x7fff001fed85 = t311;
    *(uint8_t*)0x7fff001fed84 = t312;
    *(uint8_t*)0x7fff001fed83 = t313;
    *(uint8_t*)0x7fff001fed82 = t314;
    *(uint8_t*)0x7fff001fed81 = t315;
    *(uint64_t*)0x7fff001fed80 = v3069;

    // 0x1422c18dd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7a86570ffcc53e95;

    // 0x1422c18e0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1422c18f0: cmp r14, r9
    *(bytes<0>*)<sym> = 0x7a86570ffcc53e96;

    // 0x1422c1923: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0xdf;
    *(uint8_t*)0x7fff001fecee = 0xa6;
    *(uint8_t*)0x7fff001feced = 0x63;
    *(uint8_t*)0x7fff001fecec = 0x21;
    *(uint8_t*)0x7fff001feceb = 0x17;
    *(uint8_t*)0x7fff001fecea = 0xae;
    *(uint8_t*)0x7fff001fece9 = 0xb1;
    *(uint64_t*)0x7fff001fece8 = v3364;

    // 0x1422c19bf: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3523;

    // 0x1422c1a77: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t316;
    *(uint8_t*)0x7fff001fece6 = t317;
    *(uint8_t*)0x7fff001fece5 = t318;
    *(uint8_t*)0x7fff001fece4 = t319;
    *(uint8_t*)0x7fff001fece3 = t320;
    *(uint8_t*)0x7fff001fece2 = t321;
    *(uint8_t*)0x7fff001fece1 = t322;
    *(uint64_t*)0x7fff001fece0 = v3740;

    // 0x1422c1acc: cmp r14, rcx
    *(bytes<0>*)<sym> = t323;

    // 0x1422c1afb: and r14d, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x1422c1b01: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t325;
    *(uint8_t*)0x7fff001fecfe = t326;
    *(uint8_t*)0x7fff001fecfd = t327;
    *(uint8_t*)0x7fff001fecfc = t328;
    *(uint8_t*)0x7fff001fecfb = t329;
    *(uint8_t*)0x7fff001fecfa = t330;
    *(uint8_t*)0x7fff001fecf9 = t331;
    *(uint64_t*)0x7fff001fecf8 = v3902;

    // 0x1422c1ba7: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4094;

    // 0x1422c1bf4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1a70451b811cbdab;

    // 0x1422c1c08: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4201;

    // 0x1422c1c3b: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0xe8;
    *(uint8_t*)0x7fff001fed06 = 0x1c;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1c;
    *(uint8_t*)0x7fff001fed03 = 0xbc;
    *(uint8_t*)0x7fff001fed02 = 0xcd;
    *(uint8_t*)0x7fff001fed01 = 0x6d;
    *(uint64_t*)0x7fff001fed00 = v4270;

    // 0x1422c1d20: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4536;

    // 0x1422c1d6d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x294ccea90cc97fd0;

    // 0x1422c1e6a: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4643;

    // 0x1422c1e8d: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4963;

    // 0x1422c1ed6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x17121508004db3d8;

    // 0x1422c1ee9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5070;

    // 0x1422c1f1c: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x1c;
    *(uint8_t*)0x7fff001fed16 = 0x77;
    *(uint8_t*)0x7fff001fed15 = 0xec;
    *(uint8_t*)0x7fff001fed14 = 0xe6;
    *(uint8_t*)0x7fff001fed13 = 0x34;
    *(uint8_t*)0x7fff001fed12 = 0x53;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v5141;

    // 0x1422c1f5d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t332;
    *(uint8_t*)0x7fff001fed1e = t333;
    *(uint8_t*)0x7fff001fed1d = t334;
    *(uint8_t*)0x7fff001fed1c = t335;
    *(uint8_t*)0x7fff001fed1b = t336;
    *(uint8_t*)0x7fff001fed1a = t337;
    *(uint8_t*)0x7fff001fed19 = t338;
    *(uint64_t*)0x7fff001fed18 = v5233;

    // 0x1422c1f6e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x72;
    *(uint8_t*)0x7fff001fedc6 = 0x17;
    *(uint8_t*)0x7fff001fedc5 = 0xdb;
    *(uint8_t*)0x7fff001fedc4 = 0x5;
    *(uint8_t*)0x7fff001fedc3 = 0xe7;
    *(uint8_t*)0x7fff001fedc2 = 0x44;
    *(uint8_t*)0x7fff001fedc1 = 0x7a;
    *(uint64_t*)0x7fff001fedc0 = v4075;

    // 0x1422c1fa5: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5314;

    // 0x1422c1fb0: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5332;

    // 0x1422c1fbe: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
    *(uint64_t*)0x7fff001fee20 = v5354;

    // 0x1422c1ffa: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5426;

    // 0x1422c2021: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5482;

    // 0x1422c2037: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1422c204b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5536;

    // 0x1422c2067: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5582;

    // 0x1422c206e: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5451;

    // 0x1422c2079: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5615;

    // 0x1422c2088: mov dword ptr [rbp - 0xa0], r9d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0xc;
    *(uint8_t*)0x7fff001fed91 = 0x87;
    *(uint8_t*)0x7fff001fed90 = 0xa2;
    *(uint32_t*)0x7fff001fed90 = 0xc87a2;

    // 0x1422c2092: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2099: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5677;

    // 0x1422c20a0: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c20a3: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0xc;
    *(uint8_t*)0x7fff001fed41 = 0x87;
    *(uint64_t*)0x7fff001fed40 = v5573;

    // 0x1422c20d8: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c20e2: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2135: cmp qword ptr [rbp - 0xe8], r8
    *(bytes<0>*)<sym> = v5426;

    // 0x1422c213f: cmp rdi, r8
    *(bytes<0>*)<sym> = v5500;

    // 0x1422c2165: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2173: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c21cd: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c21da: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c21f0: mov dword ptr [rbp - 0x9c], r15d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1422c21fe: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2209: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c225a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v6350;

    // 0x1422c2269: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6380;

    // 0x1422c229e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x5f;
    *(uint8_t*)0x7fff001fee06 = 0xb2;
    *(uint8_t*)0x7fff001fee05 = 0xa3;
    *(uint8_t*)0x7fff001fee04 = 0xc7;
    *(uint8_t*)0x7fff001fee03 = 0xef;
    *(uint8_t*)0x7fff001fee02 = 0x91;
    *(uint8_t*)0x7fff001fee01 = 0x39;
    *(uint64_t*)0x7fff001fee00 = v6441;

    // 0x1422c22b9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x8a;
    *(uint8_t*)0x7fff001fedf6 = 0x23;
    *(uint8_t*)0x7fff001fedf5 = 0xce;
    *(uint8_t*)0x7fff001fedf4 = 0xe1;
    *(uint8_t*)0x7fff001fedf3 = 0xca;
    *(uint8_t*)0x7fff001fedf2 = 0xba;
    *(uint8_t*)0x7fff001fedf1 = 0xd3;
    *(uint64_t*)0x7fff001fedf0 = v6471;

    // 0x1422c22f6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t353;
    *(uint8_t*)0x7fff001fee16 = t354;
    *(uint8_t*)0x7fff001fee15 = t355;
    *(uint8_t*)0x7fff001fee14 = t356;
    *(uint8_t*)0x7fff001fee13 = t230;
    *(uint8_t*)0x7fff001fee12 = t231;
    *(uint8_t*)0x7fff001fee11 = t232;
    *(uint64_t*)0x7fff001fee10 = v6556;

    // 0x1422c2313: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t357;
    *(uint8_t*)0x7fff001fede6 = t358;
    *(uint8_t*)0x7fff001fede5 = t359;
    *(uint8_t*)0x7fff001fede4 = t360;
    *(uint8_t*)0x7fff001fede3 = t361;
    *(uint8_t*)0x7fff001fede2 = t362;
    *(uint8_t*)0x7fff001fede1 = t363;
    *(uint64_t*)0x7fff001fede0 = v6587;

    // 0x1422c233e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v6632;

    // 0x1422c2345: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t364;
    *(uint8_t*)0x7fff001fee1e = t365;
    *(uint8_t*)0x7fff001fee1d = t366;
    *(uint8_t*)0x7fff001fee1c = t367;
    *(uint8_t*)0x7fff001fee1b = t368;
    *(uint8_t*)0x7fff001fee1a = t369;
    *(uint8_t*)0x7fff001fee19 = t370;
    *(uint64_t*)0x7fff001fee18 = v6651;

    // 0x1422c2352: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6672;

    // 0x1422c2360: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6692;

    // 0x1422c236a: cmp edx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = 0xc87a2;

    // 0x1422c2398: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xffec87a2;

    // 0x1422c23b2: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1422c23f4: cmp ecx, 0x1ffb44
    *(bytes<0>*)<sym> = 0xffe004bd;

    // 0x1422c2406: cmp esi, 0x1f
    *(bytes<0>*)<sym> = 0x4bd;

    // 0x1422c2412: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0xfffffb40;

    // 0x1422c2419: mov dword ptr [rbp - 0x38], r14d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x1422c2424: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ffb40;

    // 0x1422c245a: cmp dword ptr [rbp - 0x58], r10d
    *(bytes<0>*)<sym> = 0xfffffb44;

    // 0x1422c2468: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2493: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c249d: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c24ac: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2510: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7336;

    // 0x1422c259d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t371;
    *(uint8_t*)0x7fff001fed9e = t372;
    *(uint8_t*)0x7fff001fed9d = t373;
    *(uint8_t*)0x7fff001fed9c = t374;
    *(uint8_t*)0x7fff001fed9b = t375;
    *(uint8_t*)0x7fff001fed9a = t376;
    *(uint8_t*)0x7fff001fed99 = t377;
    *(uint64_t*)0x7fff001fed98 = v7486;

    // 0x1422c25a4: mov eax, r10d
    *(bytes<0>*)<sym> = t378;

    // 0x1422c25ac: and eax, esi
    *(bytes<0>*)<sym> = t379;

    // 0x1422c25b3: mov ecx, r10d
    *(bytes<0>*)<sym> = t378;

    // 0x1422c25b6: and ecx, edx
    *(bytes<0>*)<sym> = t380;

    // 0x1422c25b8: add ecx, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x1422c25ba: add edx, r10d
    *(bytes<0>*)<sym> = t382;

    // 0x1422c25bd: and edx, esi
    *(bytes<0>*)<sym> = t383;

    // 0x1422c25bf: neg ecx
    *(bytes<0>*)<sym> = t384;

    // 0x1422c25c1: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t385;

    // 0x1422c25c5: add edi, 0x82b2a
    *(bytes<0>*)<sym> = t386;

    // 0x1422c25cb: and edi, esi
    *(bytes<0>*)<sym> = t387;

    // 0x1422c25d4: mov r14d, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x1422c25d7: and r14d, esi
    *(bytes<0>*)<sym> = t389;

    // 0x1422c25e1: and r15d, 0x14d98a
    *(bytes<0>*)<sym> = t390;

    // 0x1422c25eb: cmp edi, edx
    *(bytes<0>*)<sym> = t391;

    // 0x1422c2609: mov qword ptr [r9 + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7644;

    // 0x1422c260d: cmp edx, eax
    *(bytes<0>*)<sym> = t392;

    // 0x1422c260f: adc ecx, 0x1a6cc5
    *(bytes<0>*)<sym> = t393;

    // 0x1422c2617: sub eax, r15d
    *(bytes<0>*)<sym> = t394;

    // 0x1422c261a: sub eax, r8d
    *(bytes<0>*)<sym> = t395;

    // 0x1422c262b: and edx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x1422c2634: mov r13d, r9d
    *(bytes<0>*)<sym> = t397;

    // 0x1422c2637: and r13d, eax
    *(bytes<0>*)<sym> = t398;

    // 0x1422c2641: and esi, 0x198dc5
    *(bytes<0>*)<sym> = t399;

    // 0x1422c2647: and ecx, eax
    *(bytes<0>*)<sym> = t400;

    // 0x1422c2649: or r15d, r8d
    *(bytes<0>*)<sym> = t401;

    // 0x1422c264c: neg r15d
    *(bytes<0>*)<sym> = t402;

    // 0x1422c2651: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t403;

    // 0x1422c265b: mov r12d, eax
    *(bytes<0>*)<sym> = t404;

    // 0x1422c265e: and r12d, r8d
    *(bytes<0>*)<sym> = t405;

    // 0x1422c2664: cmp edx, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x1422c266a: or r12d, r15d
    *(bytes<0>*)<sym> = t407;

    // 0x1422c266d: cmp ecx, r14d
    *(bytes<0>*)<sym> = t408;

    // 0x1422c2670: adc r9d, 0x1cc6e2
    *(bytes<0>*)<sym> = t409;

    // 0x1422c2687: sub edx, esi
    *(bytes<0>*)<sym> = t410;

    // 0x1422c2689: sub edx, r12d
    *(bytes<0>*)<sym> = t411;

    // 0x1422c26a0: xor r10d, edx
    *(bytes<0>*)<sym> = t412;

    // 0x1422c26ac: and ecx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x1422c26ae: and r9d, edx
    *(bytes<0>*)<sym> = t414;

    // 0x1422c26b1: cmp r13d, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x1422c26c0: add r12d, esi
    *(bytes<0>*)<sym> = t416;

    // 0x1422c26c3: neg r12d
    *(bytes<0>*)<sym> = t417;

    // 0x1422c26c6: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t418;

    // 0x1422c26d3: cmp ecx, r9d
    *(bytes<0>*)<sym> = t419;

    // 0x1422c26e4: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v8018;

    // 0x1422c26ec: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v8033;

    // 0x1422c26f5: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
    *(uint64_t*)0x7fff001fee70 = v8046;

    // 0x1422c26fe: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t438;
    *(uint8_t*)0x7fff001feece = t439;
    *(uint8_t*)0x7fff001feecd = t440;
    *(uint8_t*)0x7fff001feecc = t441;
    *(uint8_t*)0x7fff001feecb = t442;
    *(uint8_t*)0x7fff001feeca = t443;
    *(uint8_t*)0x7fff001feec9 = t444;
    *(uint64_t*)0x7fff001feec8 = v8059;

    // 0x1422c270a: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8072;

    // 0x1422c2712: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t445;
    *(uint8_t*)0x7fff001fef2e = t446;
    *(uint8_t*)0x7fff001fef2d = t447;
    *(uint8_t*)0x7fff001fef2c = t448;
    *(uint8_t*)0x7fff001fef2b = t449;
    *(uint8_t*)0x7fff001fef2a = t450;
    *(uint8_t*)0x7fff001fef29 = t451;
    *(uint64_t*)0x7fff001fef28 = v7316;

    // 0x1422c271e: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8096;

    // 0x1422c2726: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t452;
    *(uint8_t*)0x7fff001fef96 = t453;
    *(uint8_t*)0x7fff001fef95 = t454;
    *(uint8_t*)0x7fff001fef94 = t455;
    *(uint8_t*)0x7fff001fef93 = t456;
    *(uint8_t*)0x7fff001fef92 = t457;
    *(uint8_t*)0x7fff001fef91 = t458;
    *(uint64_t*)0x7fff001fef90 = v7414;

    // 0x1422c2735: movzx eax, cl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x1422c2778: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t461;
    *(uint8_t*)0x7fff001fefb6 = t462;
    *(uint8_t*)0x7fff001fefb5 = t463;
    *(uint8_t*)0x7fff001fefb4 = t464;
    *(uint8_t*)0x7fff001fefb3 = t465;
    *(uint8_t*)0x7fff001fefb2 = t466;
    *(uint8_t*)0x7fff001fefb1 = t467;
    *(uint64_t*)0x7fff001fefb0 = v8209;

    // 0x1422c27ff: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t468;
    *(uint8_t*)0x7fff001fefde = t469;
    *(uint8_t*)0x7fff001fefdd = t470;
    *(uint8_t*)0x7fff001fefdc = t471;
    *(uint8_t*)0x7fff001fefdb = t472;
    *(uint8_t*)0x7fff001fefda = t473;
    *(uint8_t*)0x7fff001fefd9 = t474;
    *(uint64_t*)0x7fff001fefd8 = v8340;

    // 0x140399d44: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9d;
    *(uint64_t*)0x7fff001fee38 = 0x140399d49;

    // 0x140399d51: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9d;
    *(uint64_t*)0x7fff001feff8 = 0x140399d55;

    // 0x160a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
