# Devirtualized pseudocode — chain driver_140399d55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140399d55` |
| seed | `0xad8f3671f614cf14` |
| insns_emulated | `3583` |
| expected_insns | `1117` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfc239de215bd5f2a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1058 |
| raw mem_writes | 6019 |
| stmts after lifting | 2407 |
| constant-only writes before fold | 1349 |
| constant-only writes after fold  | 1349 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 685 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xc6323281438ca9d0
   rcx = 0xb59c6c9c16d65069
   rdx = 0xfc239de215bd4c98
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xfc239de215bd5f2c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3055)
    t2 = (v2818 - v3069)
    t3 = concat(v3100, v3101, v3102, v3103, v3173, v3174, v3175, v3176)
    t4 = (v3398 - v3396)
    t5 = (v3408 + v3400)
    t6 = (v3485 ^ v3483)
    t7 = (v3487 * v3483)
    t8 = (v3498 >> 0x3c)
    t9 = (v3507 >> 0x20)
   t10 = (v3509 >> (zext<64>(extract<7:0>(v3500)) & 0x3f))
   t11 = (v3516 ^ v3494)
   t12 = (v3542 * v3483)
   t13 = (v3555 ^ v3553)
   t14 = (v3557 * v3553)
   t15 = (v3568 >> 0x3c)
   t16 = (v3577 >> 0x20)
   t17 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t18 = (v3586 ^ v3564)
   t19 = (v3604 ^ v3602)
   t20 = (v3606 * v3602)
   t21 = (v3617 >> 0x3c)
   t22 = (v3626 >> 0x20)
   t23 = (v3628 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t24 = (v3600 * v3553)
   t25 = (v3635 ^ v3613)
   t26 = (v3646 * v3602)
   t27 = (v3653 ^ v3549)
   t28 = (v3666 ^ v3664)
   t29 = (v3668 * v3664)
   t30 = (v3679 >> 0x3c)
   t31 = (v3688 >> 0x20)
   t32 = (v3690 >> (zext<64>(extract<7:0>(v3681)) & 0x3f))
   t33 = (v3704 ^ v3657)
   t34 = (v3697 ^ v3675)
   t35 = (v3713 * v3664)
   t36 = (v3720 ^ v3549)
   t37 = (v3731 ^ v3724)
   t38 = (v3642 ^ v3549)
   t39 = (v3758 + v3740)
   t40 = (v3733 | v3706)
   t41 = concat(0x0, ((v3780 == 1) ? 0x1 : 0x0))
   t42 = (v2988 ^ v3784)
   t43 = (v3786 * v3784)
   t44 = (v3797 >> 0x3c)
   t45 = (v3806 >> 0x20)
   t46 = (v3808 >> (zext<64>(extract<7:0>(v3799)) & 0x3f))
   t47 = (v3815 ^ v3793)
   t48 = (v3822 * v3784)
   t49 = (v3829 ^ v3549)
   t50 = concat(0x0, ((v3855 == 1) ? 0x1 : 0x0))
   t51 = (v3863 ^ v3861)
   t52 = (v3865 * v3861)
   t53 = (v3876 >> 0x3c)
   t54 = (v3885 >> 0x20)
   t55 = (v3887 >> (zext<64>(extract<7:0>(v3878)) & 0x3f))
   t56 = zext<?>(v3901)
   t57 = (v3894 ^ v3872)
   t58 = (v3922 * v3861)
   t59 = (v3935 ^ v3933)
   t60 = (v3937 * v3933)
   t61 = (v3948 >> 0x3c)
   t62 = (v3957 >> 0x20)
   t63 = (v3959 >> (zext<64>(extract<7:0>(v3950)) & 0x3f))
   t64 = (v3966 ^ v3944)
   t65 = (v3973 * v3933)
   t66 = (v3929 ^ v3980)
   t67 = (v3993 ^ v3991)
   t68 = (v3995 * v3991)
   t69 = (v4006 >> 0x3c)
   t70 = (v4015 >> 0x20)
   t71 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t72 = (v4031 ^ v3984)
   t73 = (v4024 ^ v4002)
   t74 = (v4040 * v3991)
   t75 = (v4047 ^ v3980)
   t76 = (v4058 ^ v4051)
   t77 = (v3760 * v3909)
   t78 = (v4084 - v4067)
   t79 = (v4060 | v4033)
   t80 = concat(0x0, ((v4116 == 1) ? 0x1 : 0x0))
   t81 = (v4129 ^ v4127)
   t82 = (v4131 * v4127)
   t83 = (v4142 >> 0x3c)
   t84 = (v4151 >> 0x20)
   t85 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t86 = (v4160 ^ v4138)
   t87 = (v4167 * v4127)
   t88 = (v4174 ^ v3980)
   t89 = concat(0x0, ((v4193 == 1) ? 0x1 : 0x0))
   t90 = (v3383 ^ v4221)
   t91 = (v4223 * v4221)
   t92 = (v4234 >> 0x3c)
   t93 = (v4243 >> 0x20)
   t94 = (v4245 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
   t95 = (v4252 ^ v4230)
   t96 = (v4259 * v4221)
   t97 = (v4266 ^ v3980)
   t98 = (v4296 - v4288)
   t99 = (v4306 + v4298)
  t100 = (v4526 - v4362)
  t101 = (v4701 - v4362)
  t102 = (v4724 + v4716)
  t103 = (v4953 - v4945)
  t104 = (v5159 - v4362)
  t105 = (v5193 + v5185)
  t106 = (v4945 + v2792)
  t107 = (v5219 + v5211)
  t108 = (v5265 - v5272)
  t109 = (v5282 + v5274)
  t110 = (v5304 - v5296)
  t111 = (v6291 - v6304)
  t112 = (v6300 - v6304)
  t113 = (v6414 - v6416)
  t114 = (v6471 - v6416)
  t115 = (v6437 + v6416)
  t116 = (v6490 - v6437)
  t117 = (v6514 - v6498)
  t118 = (v6542 + v6534)
  t119 = (v6575 * v6577)
  t120 = (v6608 - v6606)
  t121 = (v6618 + v6606)
  t122 = (v7259 - v7272)
  t123 = (v7268 - v7272)
  t124 = (v7355 - v2944)
  t125 = (v7357 - v6441)
  t126 = (v7375 + v7373)
  t127 = (v7410 + v6471)
  t128 = (v7433 ^ v7441)
  t129 = (v7450 - v7443)
  t130 = (v7472 - v7464)
  t131 = zext<?>(v7505)
  t132 = zext<?>(v7510)
  t133 = zext<?>(v7520)
  t134 = zext<?>(v7523)
  t135 = zext<?>(v7531)
  t136 = zext<?>(v7540)
  t137 = zext<?>(v7549)
  t138 = zext<?>(v7557)
  t139 = zext<?>(v7566)
  t140 = zext<?>(v7569)
  t141 = zext<?>(v7578)
  t142 = (v7586 >> 0x15)
  t143 = zext<?>(v7595)
  t144 = zext<?>(v7598)
  t145 = (v7606 >> 0x14)
  t146 = zext<?>(v7615)
  t147 = concat(0x0, (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7665)
  t149 = zext<?>(v7676)
  t150 = zext<?>(v7685)
  t151 = (v7686 << 0x15)
  t152 = (v7579 | v7696)
  t153 = zext<?>(v7712)
  t154 = (v7720 >> 0x2a)
  t155 = zext<?>(v7729)
  t156 = zext<?>(v7732)
  t157 = (v7740 >> 0x29)
  t158 = zext<?>(v7749)
  t159 = zext<?>(v7757)
  t160 = zext<?>(v7765)
  t161 = zext<?>(v7773)
  t162 = concat(0x0, ((v7794 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v7798)
  t164 = zext<?>(v7801)
  t165 = concat(0x0, (((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7826)
  t167 = zext<?>(v7842)
  t168 = (v7703 & v7851)
  t169 = zext<?>(v7862)
  t170 = zext<?>(v7871)
  t171 = (v7872 << 0x2a)
  t172 = (v7853 | v7882)
  t173 = (v7896 >> 0x3f)
  t174 = (v7441 >> 0x3e)
  t175 = zext<?>(v7912)
  t176 = concat(extract<63:8>(v7913), (extract<7:0>(v7912) ^ v5262))
  t177 = zext<?>(v7929)
  t178 = zext<?>(v7937)
  t179 = concat(0x1fff, (((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0))
  t180 = concat(0x1fff, ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7912) ^ v5262)))
  t181 = concat(0x0, (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))))
  t183 = zext<?>(v7976)
  t184 = zext<?>(v7985)
  t185 = concat(0x0, ((v7999 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, (((v7999 == 1) ? 0x1 : 0x0) & ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0)))))
  t187 = concat(0x0, (((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, ((((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0) | (((v7999 == 1) ? 0x1 : 0x0) & ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))))))
  t189 = concat(0x0, (((((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0) | (((v7999 == 1) ? 0x1 : 0x0) & ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7912) ^ v5262))))
  t190 = zext<?>(v8137)
  t191 = (v8138 << 0x3f)
  t192 = ((extract<0:0>((v7889 >> 0x3f)) == 0) ? v7889 : (v7889 & (v7889 - 0x8000000000000000)))
  t193 = (v8148 | v8140)
  t194 = (v8157 * v8150)
  t195 = (v8150 - v8163)
  t196 = (v8159 - v8163)
  t197 = (v8230 - v8228)
  t198 = (v8240 + v8232)
  t199 = (v8264 - v8256)
  t200 = (v8280 - v8256)
  t201 = (v8300 + v8298)
  t202 = (v8256 + v2792)
  t203 = (v8326 + v8318)
  t204 = (v8359 * v8361)
  t205 = (v8367 + v8363)
  t206 = (v8361 * v8381)
  t207 = (v8381 + v8387)
  t208 = (v8415 + v8407)
  t209 = (v8437 + v8429)
  t210 = (v8459 + v8451)
  t211 = (v8481 + v8473)
  t212 = (v8383 + v3003)
  t213 = (v8551 + v8543)
  t214 = (v8553 + v8018)
  t215 = (v8709 * v8707)
  t216 = (v8715 >> 0x20)
  t217 = (v8724 >> 0x3c)
  t218 = (v8717 >> (zext<64>(extract<7:0>(v8726)) & 0x3f))
  t219 = (v8733 ^ v8711)
  t220 = (v8740 * v8707)
  t221 = (v8747 ^ v8651)
  t222 = concat(extract<63:8>(v8645), 0x0)
  t223 = (v8762 * v8751)
  t224 = (v8768 ^ v8651)
  t225 = (v8770 ^ v8764)
  t226 = (v8784 * v8751)
  t227 = (v8790 - v8786)
  t228 = extract<63:56>(v2048)
  t229 = extract<55:48>(v2048)
  t230 = extract<47:40>(v2048)
  t231 = extract<39:32>(v2048)
  t232 = extract<31:24>(v2048)
  t233 = extract<23:16>(v2048)
  t234 = extract<15:8>(v2048)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2055)
  t278 = extract<55:48>(v2055)
  t279 = extract<47:40>(v2055)
  t280 = extract<39:32>(v2055)
  t281 = extract<31:24>(v2055)
  t282 = extract<23:16>(v2055)
  t283 = extract<15:8>(v2055)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v2403)
  t292 = extract<55:48>(v2403)
  t293 = extract<47:40>(v2403)
  t294 = extract<39:32>(v2403)
  t295 = extract<31:24>(v2403)
  t296 = extract<23:16>(v2403)
  t297 = extract<15:8>(v2403)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v2869)
  t313 = extract<55:48>(v2869)
  t314 = extract<47:40>(v2869)
  t315 = extract<39:32>(v2869)
  t316 = extract<31:24>(v2869)
  t317 = extract<23:16>(v2869)
  t318 = extract<15:8>(v2869)
  t319 = extract<63:56>(v2962)
  t320 = extract<55:48>(v2962)
  t321 = extract<47:40>(v2962)
  t322 = extract<39:32>(v2962)
  t323 = extract<31:24>(v2962)
  t324 = extract<23:16>(v2962)
  t325 = extract<15:8>(v2962)
  t326 = extract<63:56>(v2990)
  t327 = extract<55:48>(v2990)
  t328 = extract<47:40>(v2990)
  t329 = extract<39:32>(v2990)
  t330 = extract<31:24>(v2990)
  t331 = extract<23:16>(v2990)
  t332 = extract<15:8>(v2990)
  t333 = extract<63:56>(v3016)
  t334 = extract<55:48>(v3016)
  t335 = extract<47:40>(v3016)
  t336 = extract<39:32>(v3016)
  t337 = extract<31:24>(v3016)
  t338 = extract<23:16>(v3016)
  t339 = extract<15:8>(v3016)
  t340 = extract<63:56>(v3042)
  t341 = extract<55:48>(v3042)
  t342 = extract<47:40>(v3042)
  t343 = extract<39:32>(v3042)
  t344 = extract<31:24>(v3042)
  t345 = extract<23:16>(v3042)
  t346 = extract<15:8>(v3042)
  t347 = extract<31:0>(v2057)
  t348 = extract<63:56>(v3056)
  t349 = extract<55:48>(v3056)
  t350 = extract<47:40>(v3056)
  t351 = extract<39:32>(v3056)
  t352 = extract<63:56>(v3071)
  t353 = extract<55:48>(v3071)
  t354 = extract<47:40>(v3071)
  t355 = extract<39:32>(v3071)
  t356 = extract<31:24>(v3071)
  t357 = extract<23:16>(v3071)
  t358 = extract<15:8>(v3071)
  t359 = extract<63:56>(v3084)
  t360 = extract<55:48>(v3084)
  t361 = extract<47:40>(v3084)
  t362 = extract<39:32>(v3084)
  t363 = extract<31:24>(v3084)
  t364 = extract<23:16>(v3084)
  t365 = extract<15:8>(v3084)
  t366 = extract<63:56>(v3069)
  t367 = extract<55:48>(v3069)
  t368 = extract<47:40>(v3069)
  t369 = extract<39:32>(v3069)
  t370 = extract<31:24>(v3069)
  t371 = extract<23:16>(v3069)
  t372 = extract<15:8>(v3069)
  t373 = extract<63:56>(v3740)
  t374 = extract<55:48>(v3740)
  t375 = extract<47:40>(v3740)
  t376 = extract<39:32>(v3740)
  t377 = extract<31:24>(v3740)
  t378 = extract<23:16>(v3740)
  t379 = extract<15:8>(v3740)
  t380 = (v3833 - v3840)
  t381 = (extract<31:0>(v3859) & extract<31:0>(v3782))
  t382 = extract<63:56>(v3902)
  t383 = extract<55:48>(v3902)
  t384 = extract<47:40>(v3902)
  t385 = extract<39:32>(v3902)
  t386 = extract<31:24>(v3901)
  t387 = extract<23:16>(v3901)
  t388 = extract<15:8>(v3901)
  t389 = (v4178 - v4185)
  t390 = extract<63:56>(v4270)
  t391 = extract<55:48>(v4270)
  t392 = extract<47:40>(v4270)
  t393 = extract<39:32>(v4270)
  t394 = extract<31:24>(v4270)
  t395 = extract<23:16>(v4270)
  t396 = extract<15:8>(v4270)
  t397 = extract<63:56>(v5233)
  t398 = extract<55:48>(v5233)
  t399 = extract<47:40>(v5233)
  t400 = extract<39:32>(v5233)
  t401 = extract<31:24>(v5233)
  t402 = extract<23:16>(v5233)
  t403 = extract<15:8>(v5233)
  t404 = extract<63:56>(v5354)
  t405 = extract<55:48>(v5354)
  t406 = extract<47:40>(v5354)
  t407 = extract<39:32>(v5354)
  t408 = extract<31:24>(v5354)
  t409 = extract<23:16>(v5354)
  t410 = extract<15:8>(v5354)
  t411 = extract<63:56>(v6350)
  t412 = extract<55:48>(v6350)
  t413 = extract<47:40>(v6350)
  t414 = extract<39:32>(v6350)
  t415 = extract<31:24>(v6350)
  t416 = extract<23:16>(v6350)
  t417 = extract<15:8>(v6350)
  t418 = extract<63:56>(v6556)
  t419 = extract<55:48>(v6556)
  t420 = extract<47:40>(v6556)
  t421 = extract<39:32>(v6556)
  t422 = extract<31:24>(v6556)
  t423 = extract<23:16>(v6556)
  t424 = extract<15:8>(v6556)
  t425 = extract<63:56>(v6587)
  t426 = extract<55:48>(v6587)
  t427 = extract<47:40>(v6587)
  t428 = extract<39:32>(v6587)
  t429 = extract<31:24>(v6587)
  t430 = extract<23:16>(v6587)
  t431 = extract<15:8>(v6587)
  t432 = extract<63:56>(v6651)
  t433 = extract<55:48>(v6651)
  t434 = extract<47:40>(v6651)
  t435 = extract<39:32>(v6651)
  t436 = extract<31:24>(v6651)
  t437 = extract<23:16>(v6651)
  t438 = extract<15:8>(v6651)
  t439 = extract<63:56>(v7486)
  t440 = extract<55:48>(v7486)
  t441 = extract<47:40>(v7486)
  t442 = extract<39:32>(v7486)
  t443 = extract<31:24>(v7486)
  t444 = extract<23:16>(v7486)
  t445 = extract<15:8>(v7486)
  t446 = extract<31:0>(v7441)
  t447 = (v7505 & 0x1fffff)
  t448 = (v7520 & 0x82b2a)
  t449 = (v7523 + v7523)
  t450 = (0x82b2a + extract<31:0>(v7441))
  t451 = (v7540 & 0x1fffff)
  t452 = -(v7531)
  t453 = extract<31:0>((v7441 + v7558))
  t454 = (v7566 + 0x82b2a)
  t455 = (v7569 & 0x1fffff)
  t456 = extract<31:0>(v7588)
  t457 = (v7595 & 0x1fffff)
  t458 = (extract<31:0>(v7608) & 0x14d98a)
  t459 = (v7578 - v7549)
  t460 = (v7549 - v7510)
  t461 = ((extract<31:0>(v7588) + 0x1a6cc5) + zext<?>(v7659))
  t462 = (v7665 - v7615)
  t463 = (v7676 - extract<31:0>(v7638))
  t464 = (v7685 & 0x1fffff)
  t465 = extract<31:0>(v7722)
  t466 = (v7729 & 0x1fffff)
  t467 = (extract<31:0>(v7742) & 0x198dc5)
  t468 = (v7665 & 0x1fffff)
  t469 = (v7615 | extract<31:0>(v7638))
  t470 = -(v7765)
  t471 = (v7773 & 0x1fffff)
  t472 = extract<31:0>(v7796)
  t473 = (v7798 & extract<31:0>(v7638))
  t474 = (v7712 - v7757)
  t475 = (v7801 | extract<31:0>(v7824))
  t476 = (v7757 - v7598)
  t477 = ((extract<31:0>(v7722) + 0x1cc6e2) + zext<?>(v7836))
  t478 = (v7842 - v7749)
  t479 = (v7862 - v7826)
  t480 = (extract<31:0>(v7905) ^ extract<31:0>(v7898))
  t481 = (v7871 & 0x1fffff)
  t482 = (v7842 & 0x1fffff)
  t483 = (v7732 - v7937)
  t484 = (v7826 + v7749)
  t485 = -(v7976)
  t486 = (v7985 & 0x1fffff)
  t487 = (v7929 - v7937)
  t488 = extract<63:56>(v8018)
  t489 = extract<55:48>(v8018)
  t490 = extract<47:40>(v8018)
  t491 = extract<39:32>(v8018)
  t492 = extract<31:24>(v8018)
  t493 = extract<23:16>(v8018)
  t494 = extract<15:8>(v8018)
  t495 = extract<63:56>(v8033)
  t496 = extract<55:48>(v8033)
  t497 = extract<47:40>(v8033)
  t498 = extract<39:32>(v8033)
  t499 = extract<31:24>(v8033)
  t500 = extract<23:16>(v8033)
  t501 = extract<15:8>(v8033)
  t502 = extract<63:56>(v8046)
  t503 = extract<55:48>(v8046)
  t504 = extract<47:40>(v8046)
  t505 = extract<39:32>(v8046)
  t506 = extract<31:24>(v8046)
  t507 = extract<23:16>(v8046)
  t508 = extract<15:8>(v8046)
  t509 = extract<63:56>(v8059)
  t510 = extract<55:48>(v8059)
  t511 = extract<47:40>(v8059)
  t512 = extract<39:32>(v8059)
  t513 = extract<31:24>(v8059)
  t514 = extract<23:16>(v8059)
  t515 = extract<15:8>(v8059)
  t516 = extract<63:56>(v7316)
  t517 = extract<55:48>(v7316)
  t518 = extract<47:40>(v7316)
  t519 = extract<39:32>(v7316)
  t520 = extract<31:24>(v7316)
  t521 = extract<23:16>(v7316)
  t522 = extract<15:8>(v7316)
  t523 = extract<63:56>(v7414)
  t524 = extract<55:48>(v7414)
  t525 = extract<47:40>(v7414)
  t526 = extract<39:32>(v7414)
  t527 = extract<31:24>(v7414)
  t528 = extract<23:16>(v7414)
  t529 = extract<15:8>(v7414)
  t530 = (((((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0) | (((v7999 == 1) ? 0x1 : 0x0) & ((((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0) | (((v7794 == 1) ? 0x1 : 0x0) & (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7912) ^ v5262)))
  t531 = zext<?>(v8136)
  t532 = extract<63:56>(v8209)
  t533 = extract<55:48>(v8209)
  t534 = extract<47:40>(v8209)
  t535 = extract<39:32>(v8209)
  t536 = extract<31:24>(v8209)
  t537 = extract<23:16>(v8209)
  t538 = extract<15:8>(v8209)
  t539 = extract<63:56>(v8340)
  t540 = extract<55:48>(v8340)
  t541 = extract<47:40>(v8340)
  t542 = extract<39:32>(v8340)
  t543 = extract<31:24>(v8340)
  t544 = extract<23:16>(v8340)
  t545 = extract<15:8>(v8340)
  t546 = extract<63:56>(v8615)
  t547 = extract<55:48>(v8615)
  t548 = extract<47:40>(v8615)
  t549 = extract<39:32>(v8615)
  t550 = extract<31:24>(v8615)
  t551 = extract<23:16>(v8615)
  t552 = extract<15:8>(v8615)
  t553 = extract<63:56>(v8645)
  t554 = extract<55:48>(v8645)
  t555 = extract<47:40>(v8645)
  t556 = extract<39:32>(v8645)
  t557 = extract<31:24>(v8645)
  t558 = extract<23:16>(v8645)
  t559 = extract<15:8>(v8645)
  t560 = extract<7:0>(v8786)
  t561 = (0x2 * extract<7:0>(v8786))
  t562 = (0x3 * extract<7:0>(v8786))
  t563 = (0x4 * extract<7:0>(v8786))
  t564 = (0x5 * extract<7:0>(v8786))
  t565 = (0x6 * extract<7:0>(v8786))
  t566 = (0x7 * extract<7:0>(v8786))
  t567 = (0x8 * extract<7:0>(v8786))
  t568 = (0x9 * extract<7:0>(v8786))
  t569 = (0xa * extract<7:0>(v8786))
  t570 = (0xb * extract<7:0>(v8786))
  t571 = (0xc * extract<7:0>(v8786))
  t572 = (0xd * extract<7:0>(v8786))
  t573 = (0xe * extract<7:0>(v8786))
  t574 = (0xf * extract<7:0>(v8786))
  t575 = (0x10 * extract<7:0>(v8786))
  t576 = (0x11 * extract<7:0>(v8786))
  t577 = (0x12 * extract<7:0>(v8786))
  t578 = (0x13 * extract<7:0>(v8786))
  t579 = (0x14 * extract<7:0>(v8786))
  t580 = (0x15 * extract<7:0>(v8786))
  t581 = (0x16 * extract<7:0>(v8786))
  t582 = (0x17 * extract<7:0>(v8786))
  t583 = (0x18 * extract<7:0>(v8786))
  t584 = (0x19 * extract<7:0>(v8786))
  t585 = (0x1a * extract<7:0>(v8786))
  t586 = (0x1b * extract<7:0>(v8786))
  t587 = (0x1c * extract<7:0>(v8786))
  t588 = (0x1d * extract<7:0>(v8786))
  t589 = (0x1e * extract<7:0>(v8786))
  t590 = (0x1f * extract<7:0>(v8786))
  t591 = (0x20 * extract<7:0>(v8786))
  t592 = (0x21 * extract<7:0>(v8786))
  t593 = (0x22 * extract<7:0>(v8786))
  t594 = (0x23 * extract<7:0>(v8786))
  t595 = (0x24 * extract<7:0>(v8786))
  t596 = (0x25 * extract<7:0>(v8786))
  t597 = (0x26 * extract<7:0>(v8786))
  t598 = (0x27 * extract<7:0>(v8786))
  t599 = (0x28 * extract<7:0>(v8786))
  t600 = (0x29 * extract<7:0>(v8786))
  t601 = (0x2a * extract<7:0>(v8786))
  t602 = (0x2b * extract<7:0>(v8786))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14006db9d: mov rax, qword ptr [r12]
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
    r9 = v2931;

    // 0x1422c1792: imul r8, r9
    r8 = v2842;

    // 0x1422c1796: mov r13, r10
    r13 = v2805;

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

    // 0x1422c185b: imul r11, r9
    r11 = v3131;

    // 0x1422c187a: sub rbx, rdx
    rbx = t2;

    // 0x1422c1884: imul rbx, r9
    rbx = v3179;

    // 0x1422c18b6: add r10, rdi
    r10 = v3204;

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

    // 0x1422c192a: mov rdi, qword ptr [rbx + rdx]
    rdi = t3;

    // 0x1422c193b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3003;

    // 0x1422c1946: mov r10, rdi
    r10 = v3383;

    // 0x1422c1949: sub r10, r9
    r10 = t4;

    // 0x1422c1956: add r11, r10
    r11 = t5;

    // 0x1422c1966: mov rdx, r14
    rdx = v2807;

    // 0x1422c1970: sub r10, r11
    r10 = v3429;

    // 0x1422c1980: add r11, r9
    r11 = v3396;

    // 0x1422c1990: mov r14, rcx
    r14 = v3469;

    // 0x1422c19a1: mov r11, r8
    r11 = v2988;

    // 0x1422c19a4: xor r11, r9
    r11 = t6;

    // 0x1422c19a7: imul r11, r9
    r11 = t7;

    // 0x1422c19ab: mov rcx, r11
    rcx = v3494;

    // 0x1422c19ae: shr rcx, 0x3c
    rcx = t8;

    // 0x1422c19b2: mov r10, r11
    r10 = v3494;

    // 0x1422c19b5: shr r10, 0x20
    r10 = t9;

    // 0x1422c19b9: shr r10, cl
    r10 = t10;

    // 0x1422c19bc: add r14, rbx
    r14 = v3477;

    // 0x1422c19c6: xor r10, r11
    r10 = t11;

    // 0x1422c19c9: imul r10, r9
    r10 = t12;

    // 0x1422c19d7: mov r11, r8
    r11 = v2988;

    // 0x1422c19da: xor r11, r9
    r11 = t13;

    // 0x1422c19dd: imul r11, r9
    r11 = t14;

    // 0x1422c19e1: mov rcx, r11
    rcx = v3564;

    // 0x1422c19e4: shr rcx, 0x3c
    rcx = t15;

    // 0x1422c19e8: mov rbx, r11
    rbx = v3564;

    // 0x1422c19eb: shr rbx, 0x20
    rbx = t16;

    // 0x1422c19ef: shr rbx, cl
    rbx = t17;

    // 0x1422c19f2: xor rbx, r11
    rbx = t18;

    // 0x1422c19f5: mov r13, rbx
    r13 = v3593;

    // 0x1422c1a02: mov r14, r8
    r14 = v2988;

    // 0x1422c1a05: xor r14, rbx
    r14 = t19;

    // 0x1422c1a08: imul r14, rbx
    r14 = t20;

    // 0x1422c1a0c: mov rcx, r14
    rcx = v3613;

    // 0x1422c1a0f: shr rcx, 0x3c
    rcx = t21;

    // 0x1422c1a13: mov r11, r14
    r11 = v3613;

    // 0x1422c1a16: shr r11, 0x20
    r11 = t22;

    // 0x1422c1a1a: shr r11, cl
    r11 = t23;

    // 0x1422c1a1d: imul r13, r9
    r13 = t24;

    // 0x1422c1a21: xor r11, r14
    r11 = t25;

    // 0x1422c1a24: imul r11, rbx
    r11 = t26;

    // 0x1422c1a28: xor r11, r10
    r11 = t27;

    // 0x1422c1a35: mov rbx, r8
    rbx = v2988;

    // 0x1422c1a38: xor rbx, r9
    rbx = t28;

    // 0x1422c1a3b: imul rbx, r9
    rbx = t29;

    // 0x1422c1a3f: mov rcx, rbx
    rcx = v3675;

    // 0x1422c1a42: shr rcx, 0x3c
    rcx = t30;

    // 0x1422c1a46: mov r14, rbx
    r14 = v3675;

    // 0x1422c1a49: shr r14, 0x20
    r14 = t31;

    // 0x1422c1a4d: shr r14, cl
    r14 = t32;

    // 0x1422c1a5a: xor rcx, r11
    rcx = t33;

    // 0x1422c1a5d: xor r14, rbx
    r14 = t34;

    // 0x1422c1a60: imul r14, r9
    r14 = t35;

    // 0x1422c1a64: xor r14, r10
    r14 = t36;

    // 0x1422c1a71: xor r11, r14
    r11 = t37;

    // 0x1422c1a74: xor r13, r10
    r13 = t38;

    // 0x1422c1a88: add r9, r13
    r9 = t39;

    // 0x1422c1a8d: or r11, rcx
    r11 = t40;

    // 0x1422c1a90: sete bl
    rbx = t41;

    // 0x1422c1a9d: xor r8, r11
    r8 = t42;

    // 0x1422c1aa0: imul r8, r11
    r8 = t43;

    // 0x1422c1aa4: mov rcx, r8
    rcx = v3793;

    // 0x1422c1aa7: shr rcx, 0x3c
    rcx = t44;

    // 0x1422c1aab: mov r14, r8
    r14 = v3793;

    // 0x1422c1aae: shr r14, 0x20
    r14 = t45;

    // 0x1422c1ab2: shr r14, cl
    r14 = t46;

    // 0x1422c1ab5: xor r14, r8
    r14 = t47;

    // 0x1422c1ab8: imul r14, r11
    r14 = t48;

    // 0x1422c1abc: xor r14, r10
    r14 = t49;

    // 0x1422c1acf: sete r8b
    r8 = t50;

    // 0x1422c1ad3: mov r14, r8
    r14 = v3857;

    // 0x1422c1ae0: mov r11, rdi
    r11 = v3383;

    // 0x1422c1ae3: xor r11, r8
    r11 = t51;

    // 0x1422c1ae6: imul r11, r8
    r11 = t52;

    // 0x1422c1aea: mov rcx, r11
    rcx = v3872;

    // 0x1422c1aed: shr rcx, 0x3c
    rcx = t53;

    // 0x1422c1af1: mov r10, r11
    r10 = v3872;

    // 0x1422c1af4: shr r10, 0x20
    r10 = t54;

    // 0x1422c1af8: shr r10, cl
    r10 = t55;

    // 0x1422c1afb: and r14d, ebx
    r14 = t56;

    // 0x1422c1afe: mov r13, r14
    r13 = v3902;

    // 0x1422c1b08: xor r10, r11
    r10 = t57;

    // 0x1422c1b0b: imul r10, r8
    r10 = t58;

    // 0x1422c1b19: mov rbx, rdi
    rbx = v3383;

    // 0x1422c1b1c: xor rbx, r11
    rbx = t59;

    // 0x1422c1b1f: imul rbx, r11
    rbx = t60;

    // 0x1422c1b23: mov rcx, rbx
    rcx = v3944;

    // 0x1422c1b26: shr rcx, 0x3c
    rcx = t61;

    // 0x1422c1b2a: mov r8, rbx
    r8 = v3944;

    // 0x1422c1b2d: shr r8, 0x20
    r8 = t62;

    // 0x1422c1b31: shr r8, cl
    r8 = t63;

    // 0x1422c1b34: xor r8, rbx
    r8 = t64;

    // 0x1422c1b37: imul r8, r11
    r8 = t65;

    // 0x1422c1b3b: xor r10, r8
    r10 = t66;

    // 0x1422c1b48: mov rbx, rdi
    rbx = v3383;

    // 0x1422c1b4b: xor rbx, r11
    rbx = t67;

    // 0x1422c1b4e: imul rbx, r11
    rbx = t68;

    // 0x1422c1b52: mov rcx, rbx
    rcx = v4002;

    // 0x1422c1b55: shr rcx, 0x3c
    rcx = t69;

    // 0x1422c1b59: mov r14, rbx
    r14 = v4002;

    // 0x1422c1b5c: shr r14, 0x20
    r14 = t70;

    // 0x1422c1b60: shr r14, cl
    r14 = t71;

    // 0x1422c1b6d: xor rcx, r10
    rcx = t72;

    // 0x1422c1b70: xor r14, rbx
    r14 = t73;

    // 0x1422c1b73: imul r14, r11
    r14 = t74;

    // 0x1422c1b77: xor r14, r8
    r14 = t75;

    // 0x1422c1b84: xor r11, r14
    r11 = t76;

    // 0x1422c1b87: imul r9, r13
    r9 = t77;

    // 0x1422c1b8b: mov r14, rsi
    r14 = v2899;

    // 0x1422c1b91: mov r13, rdx
    r13 = v3427;

    // 0x1422c1ba1: sub r10, r9
    r10 = t78;

    // 0x1422c1bb2: or r11, rcx
    r11 = t79;

    // 0x1422c1bb5: sete bl
    rbx = t80;

    // 0x1422c1bc5: mov r11, rdi
    r11 = v3383;

    // 0x1422c1bc8: xor r11, rsi
    r11 = t81;

    // 0x1422c1bcb: imul r11, rsi
    r11 = t82;

    // 0x1422c1bcf: mov rcx, r11
    rcx = v4138;

    // 0x1422c1bd2: shr rcx, 0x3c
    rcx = t83;

    // 0x1422c1bd6: mov r14, r11
    r14 = v4138;

    // 0x1422c1bd9: shr r14, 0x20
    r14 = t84;

    // 0x1422c1bdd: shr r14, cl
    r14 = t85;

    // 0x1422c1be0: xor r14, r11
    r14 = t86;

    // 0x1422c1be3: imul r14, rsi
    r14 = t87;

    // 0x1422c1be7: xor r14, r8
    r14 = t88;

    // 0x1422c1bfc: sete sil
    rsi = t89;

    // 0x1422c1c05: mov r11, rsi
    r11 = v4201;

    // 0x1422c1c19: xor rdi, rsi
    rdi = t90;

    // 0x1422c1c1c: imul rdi, rsi
    rdi = t91;

    // 0x1422c1c20: mov rcx, rdi
    rcx = v4230;

    // 0x1422c1c23: shr rcx, 0x3c
    rcx = t92;

    // 0x1422c1c27: mov rbx, rdi
    rbx = v4230;

    // 0x1422c1c2a: shr rbx, 0x20
    rbx = t93;

    // 0x1422c1c2e: shr rbx, cl
    rbx = t94;

    // 0x1422c1c31: xor rbx, rdi
    rbx = t95;

    // 0x1422c1c34: imul rbx, rsi
    rbx = t96;

    // 0x1422c1c38: xor rbx, r8
    rbx = t97;

    // 0x1422c1c42: add r10, r9
    r10 = v4067;

    // 0x1422c1c45: mov rcx, rbx
    rcx = v4270;

    // 0x1422c1c48: sub rcx, r10
    rcx = t98;

    // 0x1422c1c55: add rsi, rcx
    rsi = t99;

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
    rdi = t100;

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
    r10 = t101;

    // 0x1422c1db2: sub r10, rdi
    r10 = v4708;

    // 0x1422c1dbf: add rdx, r10
    rdx = t102;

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
    r10 = t103;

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
    rax = t104;

    // 0x1422c1f29: sub rax, rdi
    rax = v5161;

    // 0x1422c1f2c: sub rax, rdx
    rax = v5169;

    // 0x1422c1f2f: sub rax, r10
    rax = v5177;

    // 0x1422c1f3c: add rcx, rax
    rcx = t105;

    // 0x1422c1f3f: add r9, qword ptr [rbp - 0xd0]
    r9 = t106;

    // 0x1422c1f46: add r9, r10
    r9 = v5203;

    // 0x1422c1f53: add rax, r9
    rax = t107;

    // 0x1422c1f5a: add rax, rcx
    rax = v5221;

    // 0x1422c1f75: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3069;

    // 0x1422c1f7c: sub rax, rdx
    rax = t108;

    // 0x1422c1f89: add rcx, rax
    rcx = t109;

    // 0x1422c1f94: add rcx, rdx
    rcx = v5272;

    // 0x1422c1f97: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x1422c1f9b: sub rax, rcx
    rax = t110;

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
    r12 = t111;

    // 0x1422c223e: mov r9, qword ptr [rbp - 0x78]
    r9 = v4963;

    // 0x1422c2246: sub rcx, rax
    rcx = t112;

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
    rax = v6400;

    // 0x1422c2278: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2962;

    // 0x1422c227c: mov r8, qword ptr [rbp - 0x38]
    r8 = v3056;

    // 0x1422c2280: sub rdx, r8
    rdx = t113;

    // 0x1422c2283: or rax, qword ptr [rbp - 0x88]
    rax = v6407;

    // 0x1422c228a: imul rdx, rax
    rdx = v6418;

    // 0x1422c228e: mov rsi, rdx
    rsi = v6433;

    // 0x1422c22ac: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2944;

    // 0x1422c22bd: sub rcx, r8
    rcx = t114;

    // 0x1422c22c0: lea rdx, [rsi + r8]
    rdx = t115;

    // 0x1422c22c4: sub rcx, rsi
    rcx = t116;

    // 0x1422c22d9: sub rsi, rdx
    rsi = t117;

    // 0x1422c22dc: add rdx, rcx
    rdx = v6498;

    // 0x1422c22df: sub rsi, rcx
    rsi = v6518;

    // 0x1422c22ec: add rcx, rsi
    rcx = t118;

    // 0x1422c22f3: add rcx, rdx
    rcx = v6526;

    // 0x1422c2304: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2990;

    // 0x1422c2308: imul rdx, rcx
    rdx = t119;

    // 0x1422c2310: add rdx, rcx
    rdx = v6577;

    // 0x1422c2317: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3042;

    // 0x1422c231e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3016;

    // 0x1422c2322: sub rdx, rcx
    rdx = t120;

    // 0x1422c2325: imul rdx, rax
    rdx = v6610;

    // 0x1422c233b: add rsi, rdi
    rsi = v6461;

    // 0x1422c2342: add rdx, rcx
    rdx = t121;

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
    r8 = t122;

    // 0x1422c24e3: sub r11, rax
    r11 = t123;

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
    rax = t124;

    // 0x1422c2522: sub rax, qword ptr [rbp - 0x30]
    rax = t125;

    // 0x1422c2526: mov rcx, rax
    rcx = v7365;

    // 0x1422c2533: add rax, rcx
    rax = t126;

    // 0x1422c2536: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6380;

    // 0x1422c2543: or rbx, rdx
    rbx = v7396;

    // 0x1422c2546: imul rbx, rax
    rbx = v7377;

    // 0x1422c254a: add rbx, qword ptr [rbp - 0x40]
    rbx = t127;

    // 0x1422c2569: mov r10, qword ptr [rbp - 0x158]
    r10 = v3071;

    // 0x1422c2570: xor rcx, r10
    rcx = t128;

    // 0x1422c2573: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3042;

    // 0x1422c257a: sub rdx, rcx
    rdx = t129;

    // 0x1422c2585: add rdx, rcx
    rdx = v7443;

    // 0x1422c2588: mov rax, qword ptr [rbp - 0x98]
    rax = v3084;

    // 0x1422c258f: sub rax, rdx
    rax = t130;

    // 0x1422c259a: add rax, rdx
    rax = v7464;

    // 0x1422c25a4: mov eax, r10d
    rax = t131;

    // 0x1422c25ac: and eax, esi
    rax = t132;

    // 0x1422c25b3: mov ecx, r10d
    rcx = t133;

    // 0x1422c25b6: and ecx, edx
    rcx = t134;

    // 0x1422c25b8: add ecx, ecx
    rcx = t135;

    // 0x1422c25ba: add edx, r10d
    rdx = t136;

    // 0x1422c25bd: and edx, esi
    rdx = t137;

    // 0x1422c25bf: neg ecx
    rcx = t138;

    // 0x1422c25c1: lea edi, [r10 + rcx]
    rdi = t139;

    // 0x1422c25c5: add edi, 0x82b2a
    rdi = t140;

    // 0x1422c25cb: and edi, esi
    rdi = t141;

    // 0x1422c25cd: mov rcx, r10
    rcx = v7441;

    // 0x1422c25d0: shr rcx, 0x15
    rcx = t142;

    // 0x1422c25d4: mov r14d, ecx
    r14 = t143;

    // 0x1422c25d7: and r14d, esi
    r14 = t144;

    // 0x1422c25da: mov r15, r10
    r15 = v7441;

    // 0x1422c25dd: shr r15, 0x14
    r15 = t145;

    // 0x1422c25e1: and r15d, 0x14d98a
    r15 = t146;

    // 0x1422c25ed: seta r8b
    r8 = t147;

    // 0x1422c25fb: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3364;

    // 0x1422c2602: mov r12, qword ptr [rbp - 0x140]
    r12 = v3523;

    // 0x1422c260f: adc ecx, 0x1a6cc5
    rcx = t148;

    // 0x1422c2615: mov eax, ecx
    rax = t148;

    // 0x1422c2617: sub eax, r15d
    rax = t149;

    // 0x1422c261a: sub eax, r8d
    rax = t150;

    // 0x1422c261d: mov edx, eax
    rdx = t150;

    // 0x1422c261f: shl rax, 0x15
    rax = t151;

    // 0x1422c2623: or rdi, rax
    rdi = t152;

    // 0x1422c262b: and edx, eax
    rdx = t153;

    // 0x1422c262d: mov r9, r10
    r9 = v7441;

    // 0x1422c2630: shr r9, 0x2a
    r9 = t154;

    // 0x1422c2634: mov r13d, r9d
    r13 = t155;

    // 0x1422c2637: and r13d, eax
    r13 = t156;

    // 0x1422c263a: mov rsi, r10
    rsi = v7441;

    // 0x1422c263d: shr rsi, 0x29
    rsi = t157;

    // 0x1422c2641: and esi, 0x198dc5
    rsi = t158;

    // 0x1422c2647: and ecx, eax
    rcx = t159;

    // 0x1422c2649: or r15d, r8d
    r15 = t160;

    // 0x1422c264c: neg r15d
    r15 = t161;

    // 0x1422c2658: sete al
    rax = t162;

    // 0x1422c265b: mov r12d, eax
    r12 = t163;

    // 0x1422c265e: and r12d, r8d
    r12 = t164;

    // 0x1422c2666: seta r15b
    r15 = t165;

    // 0x1422c266a: or r12d, r15d
    r12 = t166;

    // 0x1422c2670: adc r9d, 0x1cc6e2
    r9 = t167;

    // 0x1422c2681: and rdi, rcx
    rdi = t168;

    // 0x1422c2684: mov edx, r9d
    rdx = t167;

    // 0x1422c2687: sub edx, esi
    rdx = t169;

    // 0x1422c2689: sub edx, r12d
    rdx = t170;

    // 0x1422c268c: mov ecx, edx
    rcx = t170;

    // 0x1422c268e: shl rdx, 0x2a
    rdx = t171;

    // 0x1422c2692: or rdi, rdx
    rdi = t172;

    // 0x1422c2695: mov rdx, r10
    rdx = v7441;

    // 0x1422c2698: shr rdx, 0x3f
    rdx = t173;

    // 0x1422c269c: shr r10, 0x3e
    r10 = t174;

    // 0x1422c26a0: xor r10d, edx
    r10 = t175;

    // 0x1422c26a3: xor r10b, byte ptr [rbp - 0x70]
    r10 = t176;

    // 0x1422c26ac: and ecx, edx
    rcx = t177;

    // 0x1422c26ae: and r9d, edx
    r9 = t178;

    // 0x1422c26b4: seta dl
    rdx = t179;

    // 0x1422c26b7: xor dl, r10b
    rdx = t180;

    // 0x1422c26ba: and al, r8b
    rax = t181;

    // 0x1422c26bd: or r15b, al
    r15 = t182;

    // 0x1422c26c0: add r12d, esi
    r12 = t183;

    // 0x1422c26c3: neg r12d
    r12 = t184;

    // 0x1422c26cd: sete al
    rax = t185;

    // 0x1422c26d0: and al, r15b
    rax = t186;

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
    rcx = t187;

    // 0x1422c2731: or cl, al
    rcx = t188;

    // 0x1422c2733: xor cl, dl
    rcx = t189;

    // 0x1422c2735: movzx eax, cl
    rax = t190;

    // 0x1422c2738: shl rax, 0x3f
    rax = t191;

    // 0x1422c273c: btr rdi, 0x3f
    rdi = t192;

    // 0x1422c2741: or rdi, rax
    rdi = t193;

    // 0x1422c274e: imul rax, rdi
    rax = t194;

    // 0x1422c2752: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7486;

    // 0x1422c2759: sub rdi, rcx
    rdi = t195;

    // 0x1422c275c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4963;

    // 0x1422c2764: sub rax, rcx
    rax = t196;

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
    rdx = t197;

    // 0x1422c279b: add rax, rdx
    rax = t198;

    // 0x1422c279e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4201;

    // 0x1422c27a9: add rax, rcx
    rax = v8228;

    // 0x1422c27b6: sub rcx, rax
    rcx = t199;

    // 0x1422c27b9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4536;

    // 0x1422c27c4: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5141;

    // 0x1422c27cb: sub rdx, rax
    rdx = t200;

    // 0x1422c27ce: sub rdx, rcx
    rdx = v8282;

    // 0x1422c27d1: mov rsi, rdx
    rsi = v8290;

    // 0x1422c27de: add rdx, rsi
    rdx = t201;

    // 0x1422c27e1: add rax, qword ptr [rbp - 0xd0]
    rax = t202;

    // 0x1422c27e8: add rax, rcx
    rax = v8310;

    // 0x1422c27f5: add rcx, rax
    rcx = t203;

    // 0x1422c27fc: add rcx, rdx
    rcx = v8328;

    // 0x1422c2811: mov rax, qword ptr [rbp - 0x138]
    rax = v3902;

    // 0x1422c2818: imul rdx, rax
    rdx = t204;

    // 0x1422c2826: add rcx, rdx
    rcx = t205;

    // 0x1422c283b: imul rax, rsi
    rax = t206;

    // 0x1422c283f: sub rdx, rcx
    rdx = v8363;

    // 0x1422c2842: add rsi, rdx
    rsi = t207;

    // 0x1422c2849: sub rdx, rsi
    rdx = v8387;

    // 0x1422c2856: add rdi, rdx
    rdi = t208;

    // 0x1422c285d: sub rdx, rdi
    rdx = v8407;

    // 0x1422c286a: add r8, rdx
    r8 = t209;

    // 0x1422c2875: sub rdx, r8
    rdx = v8429;

    // 0x1422c2882: add r9, rdx
    r9 = t210;

    // 0x1422c2889: sub rdx, r9
    rdx = v8451;

    // 0x1422c2896: add r10, rdx
    r10 = t211;

    // 0x1422c289d: add rax, qword ptr [rbp - 0xd8]
    rax = t212;

    // 0x1422c28a4: add rax, rcx
    rax = v8495;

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
    rcx = t213;

    // 0x1422c28c3: add rcx, r14
    rcx = t214;

    // 0x1422c28cd: pop rbp
    rbp = v2057;

    // 0x14044a166: mov rsp, r12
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

    // 0x14000b682: mov rax, rcx
    rax = v8595;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v8651;

    // 0x14000b692: imul r9, r8
    r9 = t215;

    // 0x14000b696: mov r10, r9
    r10 = v8711;

    // 0x14000b699: shr r10, 0x20
    r10 = t216;

    // 0x14000b69d: mov rcx, r9
    rcx = v8711;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t217;

    // 0x14000b6a4: shr r10, cl
    r10 = t218;

    // 0x14000b6a7: xor r10, r9
    r10 = t219;

    // 0x14000b6aa: imul r10, r8
    r10 = t220;

    // 0x14000b6ae: xor r10, rdx
    r10 = t221;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t222;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t223;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t224;

    // 0x14000b6d8: xor rcx, rax
    rcx = t225;

    // 0x14000b6e5: imul rax, r10
    rax = t226;

    // 0x14000b6f0: sub rdx, rax
    rdx = t227;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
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
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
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
    *(uint8_t*)0x7fff001feecf = t249;
    *(uint8_t*)0x7fff001feece = t250;
    *(uint8_t*)0x7fff001feecd = t251;
    *(uint8_t*)0x7fff001feecc = t252;
    *(uint8_t*)0x7fff001feecb = t253;
    *(uint8_t*)0x7fff001feeca = t254;
    *(uint8_t*)0x7fff001feec9 = t255;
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
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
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
    *(uint8_t*)0x7fff001fef2f = t263;
    *(uint8_t*)0x7fff001fef2e = t264;
    *(uint8_t*)0x7fff001fef2d = t265;
    *(uint8_t*)0x7fff001fef2c = t266;
    *(uint8_t*)0x7fff001fef2b = t267;
    *(uint8_t*)0x7fff001fef2a = t268;
    *(uint8_t*)0x7fff001fef29 = t269;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t270;
    *(uint8_t*)0x7fff001fef3e = t271;
    *(uint8_t*)0x7fff001fef3d = t272;
    *(uint8_t*)0x7fff001fef3c = t273;
    *(uint8_t*)0x7fff001fef3b = t274;
    *(uint8_t*)0x7fff001fef3a = t275;
    *(uint8_t*)0x7fff001fef39 = t276;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t277;
    *(uint8_t*)0x7fff001fef46 = t278;
    *(uint8_t*)0x7fff001fef45 = t279;
    *(uint8_t*)0x7fff001fef44 = t280;
    *(uint8_t*)0x7fff001fef43 = t281;
    *(uint8_t*)0x7fff001fef42 = t282;
    *(uint8_t*)0x7fff001fef41 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef97 = t291;
    *(uint8_t*)0x7fff001fef96 = t292;
    *(uint8_t*)0x7fff001fef95 = t293;
    *(uint8_t*)0x7fff001fef94 = t294;
    *(uint8_t*)0x7fff001fef93 = t295;
    *(uint8_t*)0x7fff001fef92 = t296;
    *(uint8_t*)0x7fff001fef91 = t297;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t298;
    *(uint8_t*)0x7fff001fef9e = t299;
    *(uint8_t*)0x7fff001fef9d = t300;
    *(uint8_t*)0x7fff001fef9c = t301;
    *(uint8_t*)0x7fff001fef9b = t302;
    *(uint8_t*)0x7fff001fef9a = t303;
    *(uint8_t*)0x7fff001fef99 = t304;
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
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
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

    // 0x140399d6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14006dbae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14006dbbf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422c16f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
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
    *(bytes<0>*)<sym> = 0x9e26d6d7dab2950e;

    // 0x1422c175d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x1422c176d: cmp r14, r9
    *(bytes<0>*)<sym> = 0xfd6f16ebf1895296;

    // 0x1422c1781: cmp r14, r9
    *(bytes<0>*)<sym> = 0xfd6f16ebf1895295;

    // 0x1422c1788: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2918;

    // 0x1422c17a4: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t319;
    *(uint8_t*)0x7fff001fedf6 = t320;
    *(uint8_t*)0x7fff001fedf5 = t321;
    *(uint8_t*)0x7fff001fedf4 = t322;
    *(uint8_t*)0x7fff001fedf3 = t323;
    *(uint8_t*)0x7fff001fedf2 = t324;
    *(uint8_t*)0x7fff001fedf1 = t325;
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
    *(uint8_t*)0x7fff001fede7 = t326;
    *(uint8_t*)0x7fff001fede6 = t327;
    *(uint8_t*)0x7fff001fede5 = t328;
    *(uint8_t*)0x7fff001fede4 = t329;
    *(uint8_t*)0x7fff001fede3 = t330;
    *(uint8_t*)0x7fff001fede2 = t331;
    *(uint8_t*)0x7fff001fede1 = t332;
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
    *(uint8_t*)0x7fff001fee1f = t333;
    *(uint8_t*)0x7fff001fee1e = t334;
    *(uint8_t*)0x7fff001fee1d = t335;
    *(uint8_t*)0x7fff001fee1c = t336;
    *(uint8_t*)0x7fff001fee1b = t337;
    *(uint8_t*)0x7fff001fee1a = t338;
    *(uint8_t*)0x7fff001fee19 = t339;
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
    *(uint8_t*)0x7fff001fed6f = t340;
    *(uint8_t*)0x7fff001fed6e = t341;
    *(uint8_t*)0x7fff001fed6d = t342;
    *(uint8_t*)0x7fff001fed6c = t343;
    *(uint8_t*)0x7fff001fed6b = t344;
    *(uint8_t*)0x7fff001fed6a = t345;
    *(uint8_t*)0x7fff001fed69 = t346;
    *(uint64_t*)0x7fff001fed68 = v3042;

    // 0x1422c17fb: mov ecx, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t347;

    // 0x1422c1803: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t348;
    *(uint8_t*)0x7fff001fedfe = t349;
    *(uint8_t*)0x7fff001fedfd = t350;
    *(uint8_t*)0x7fff001fedfc = t351;
    *(uint8_t*)0x7fff001fedfb = t288;
    *(uint8_t*)0x7fff001fedfa = t289;
    *(uint8_t*)0x7fff001fedf9 = t290;
    *(uint64_t*)0x7fff001fedf8 = v3056;

    // 0x1422c1817: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t352;
    *(uint8_t*)0x7fff001fecde = t353;
    *(uint8_t*)0x7fff001fecdd = t354;
    *(uint8_t*)0x7fff001fecdc = t355;
    *(uint8_t*)0x7fff001fecdb = t356;
    *(uint8_t*)0x7fff001fecda = t357;
    *(uint8_t*)0x7fff001fecd9 = t358;
    *(uint64_t*)0x7fff001fecd8 = v3071;

    // 0x1422c1826: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t359;
    *(uint8_t*)0x7fff001fed9e = t360;
    *(uint8_t*)0x7fff001fed9d = t361;
    *(uint8_t*)0x7fff001fed9c = t362;
    *(uint8_t*)0x7fff001fed9b = t363;
    *(uint8_t*)0x7fff001fed9a = t364;
    *(uint8_t*)0x7fff001fed99 = t365;
    *(uint64_t*)0x7fff001fed98 = v3084;

    // 0x1422c1837: mov qword ptr [r11 + rdi], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2986;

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
    *(uint8_t*)0x7fff001fecd3 = t288;
    *(uint8_t*)0x7fff001fecd2 = t289;
    *(uint8_t*)0x7fff001fecd1 = t290;
    *(uint32_t*)0x7fff001fecd0 = v3055;

    // 0x1422c187d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t366;
    *(uint8_t*)0x7fff001fed86 = t367;
    *(uint8_t*)0x7fff001fed85 = t368;
    *(uint8_t*)0x7fff001fed84 = t369;
    *(uint8_t*)0x7fff001fed83 = t370;
    *(uint8_t*)0x7fff001fed82 = t371;
    *(uint8_t*)0x7fff001fed81 = t372;
    *(uint64_t*)0x7fff001fed80 = v3069;

    // 0x1422c18dd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4d3eb18f2a0a6e8b;

    // 0x1422c18e0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1422c18f0: cmp r14, r9
    *(bytes<0>*)<sym> = 0x4d3eb18f2a0a6e8c;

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
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v3523;

    // 0x1422c1a77: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t373;
    *(uint8_t*)0x7fff001fece6 = t374;
    *(uint8_t*)0x7fff001fece5 = t375;
    *(uint8_t*)0x7fff001fece4 = t376;
    *(uint8_t*)0x7fff001fece3 = t377;
    *(uint8_t*)0x7fff001fece2 = t378;
    *(uint8_t*)0x7fff001fece1 = t379;
    *(uint64_t*)0x7fff001fece0 = v3740;

    // 0x1422c1acc: cmp r14, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x1422c1afb: and r14d, ebx
    *(bytes<0>*)<sym> = t381;

    // 0x1422c1b01: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t382;
    *(uint8_t*)0x7fff001fecfe = t383;
    *(uint8_t*)0x7fff001fecfd = t384;
    *(uint8_t*)0x7fff001fecfc = t385;
    *(uint8_t*)0x7fff001fecfb = t386;
    *(uint8_t*)0x7fff001fecfa = t387;
    *(uint8_t*)0x7fff001fecf9 = t388;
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
    *(bytes<0>*)<sym> = t389;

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
    *(uint8_t*)0x7fff001fed07 = t390;
    *(uint8_t*)0x7fff001fed06 = t391;
    *(uint8_t*)0x7fff001fed05 = t392;
    *(uint8_t*)0x7fff001fed04 = t393;
    *(uint8_t*)0x7fff001fed03 = t394;
    *(uint8_t*)0x7fff001fed02 = t395;
    *(uint8_t*)0x7fff001fed01 = t396;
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
    *(uint8_t*)0x7fff001fed1f = t397;
    *(uint8_t*)0x7fff001fed1e = t398;
    *(uint8_t*)0x7fff001fed1d = t399;
    *(uint8_t*)0x7fff001fed1c = t400;
    *(uint8_t*)0x7fff001fed1b = t401;
    *(uint8_t*)0x7fff001fed1a = t402;
    *(uint8_t*)0x7fff001fed19 = t403;
    *(uint64_t*)0x7fff001fed18 = v5233;

    // 0x1422c1f6e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x44;
    *(uint8_t*)0x7fff001fedc6 = 0xd0;
    *(uint8_t*)0x7fff001fedc5 = 0x35;
    *(uint8_t*)0x7fff001fedc4 = 0x85;
    *(uint8_t*)0x7fff001fedc3 = 0x14;
    *(uint8_t*)0x7fff001fedc2 = 0x89;
    *(uint8_t*)0x7fff001fedc1 = 0xaa;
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
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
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
    *(uint8_t*)0x7fff001fee07 = 0x69;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0x4d;
    *(uint8_t*)0x7fff001fee04 = 0x47;
    *(uint8_t*)0x7fff001fee03 = 0x1c;
    *(uint8_t*)0x7fff001fee02 = 0x5c;
    *(uint8_t*)0x7fff001fee01 = 0xe9;
    *(uint64_t*)0x7fff001fee00 = v6441;

    // 0x1422c22b9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x93;
    *(uint8_t*)0x7fff001fedf6 = 0xe6;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0x60;
    *(uint8_t*)0x7fff001fedf3 = 0xf7;
    *(uint8_t*)0x7fff001fedf2 = 0x86;
    *(uint8_t*)0x7fff001fedf1 = 0x83;
    *(uint64_t*)0x7fff001fedf0 = v6471;

    // 0x1422c22f6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t418;
    *(uint8_t*)0x7fff001fee16 = t419;
    *(uint8_t*)0x7fff001fee15 = t420;
    *(uint8_t*)0x7fff001fee14 = t421;
    *(uint8_t*)0x7fff001fee13 = t422;
    *(uint8_t*)0x7fff001fee12 = t423;
    *(uint8_t*)0x7fff001fee11 = t424;
    *(uint64_t*)0x7fff001fee10 = v6556;

    // 0x1422c2313: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t425;
    *(uint8_t*)0x7fff001fede6 = t426;
    *(uint8_t*)0x7fff001fede5 = t427;
    *(uint8_t*)0x7fff001fede4 = t428;
    *(uint8_t*)0x7fff001fede3 = t429;
    *(uint8_t*)0x7fff001fede2 = t430;
    *(uint8_t*)0x7fff001fede1 = t431;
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
    *(uint8_t*)0x7fff001fee1f = t432;
    *(uint8_t*)0x7fff001fee1e = t433;
    *(uint8_t*)0x7fff001fee1d = t434;
    *(uint8_t*)0x7fff001fee1c = t435;
    *(uint8_t*)0x7fff001fee1b = t436;
    *(uint8_t*)0x7fff001fee1a = t437;
    *(uint8_t*)0x7fff001fee19 = t438;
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
    *(uint8_t*)0x7fff001fed9f = t439;
    *(uint8_t*)0x7fff001fed9e = t440;
    *(uint8_t*)0x7fff001fed9d = t441;
    *(uint8_t*)0x7fff001fed9c = t442;
    *(uint8_t*)0x7fff001fed9b = t443;
    *(uint8_t*)0x7fff001fed9a = t444;
    *(uint8_t*)0x7fff001fed99 = t445;
    *(uint64_t*)0x7fff001fed98 = v7486;

    // 0x1422c25a4: mov eax, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x1422c25ac: and eax, esi
    *(bytes<0>*)<sym> = t447;

    // 0x1422c25b3: mov ecx, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x1422c25b6: and ecx, edx
    *(bytes<0>*)<sym> = t448;

    // 0x1422c25b8: add ecx, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x1422c25ba: add edx, r10d
    *(bytes<0>*)<sym> = t450;

    // 0x1422c25bd: and edx, esi
    *(bytes<0>*)<sym> = t451;

    // 0x1422c25bf: neg ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1422c25c1: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t453;

    // 0x1422c25c5: add edi, 0x82b2a
    *(bytes<0>*)<sym> = t454;

    // 0x1422c25cb: and edi, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1422c25d4: mov r14d, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x1422c25d7: and r14d, esi
    *(bytes<0>*)<sym> = t457;

    // 0x1422c25e1: and r15d, 0x14d98a
    *(bytes<0>*)<sym> = t458;

    // 0x1422c25eb: cmp edi, edx
    *(bytes<0>*)<sym> = t459;

    // 0x1422c2609: mov qword ptr [r9 + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v7644;

    // 0x1422c260d: cmp edx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1422c260f: adc ecx, 0x1a6cc5
    *(bytes<0>*)<sym> = t461;

    // 0x1422c2617: sub eax, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x1422c261a: sub eax, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x1422c262b: and edx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x1422c2634: mov r13d, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x1422c2637: and r13d, eax
    *(bytes<0>*)<sym> = t466;

    // 0x1422c2641: and esi, 0x198dc5
    *(bytes<0>*)<sym> = t467;

    // 0x1422c2647: and ecx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x1422c2649: or r15d, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x1422c264c: neg r15d
    *(bytes<0>*)<sym> = t470;

    // 0x1422c2651: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t471;

    // 0x1422c265b: mov r12d, eax
    *(bytes<0>*)<sym> = t472;

    // 0x1422c265e: and r12d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x1422c2664: cmp edx, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1422c266a: or r12d, r15d
    *(bytes<0>*)<sym> = t475;

    // 0x1422c266d: cmp ecx, r14d
    *(bytes<0>*)<sym> = t476;

    // 0x1422c2670: adc r9d, 0x1cc6e2
    *(bytes<0>*)<sym> = t477;

    // 0x1422c2687: sub edx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x1422c2689: sub edx, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x1422c26a0: xor r10d, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1422c26ac: and ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x1422c26ae: and r9d, edx
    *(bytes<0>*)<sym> = t482;

    // 0x1422c26b1: cmp r13d, r9d
    *(bytes<0>*)<sym> = t483;

    // 0x1422c26c0: add r12d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1422c26c3: neg r12d
    *(bytes<0>*)<sym> = t485;

    // 0x1422c26c6: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t486;

    // 0x1422c26d3: cmp ecx, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x1422c26e4: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t488;
    *(uint8_t*)0x7fff001fee46 = t489;
    *(uint8_t*)0x7fff001fee45 = t490;
    *(uint8_t*)0x7fff001fee44 = t491;
    *(uint8_t*)0x7fff001fee43 = t492;
    *(uint8_t*)0x7fff001fee42 = t493;
    *(uint8_t*)0x7fff001fee41 = t494;
    *(uint64_t*)0x7fff001fee40 = v8018;

    // 0x1422c26ec: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v8033;

    // 0x1422c26f5: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t502;
    *(uint8_t*)0x7fff001fee76 = t503;
    *(uint8_t*)0x7fff001fee75 = t504;
    *(uint8_t*)0x7fff001fee74 = t505;
    *(uint8_t*)0x7fff001fee73 = t506;
    *(uint8_t*)0x7fff001fee72 = t507;
    *(uint8_t*)0x7fff001fee71 = t508;
    *(uint64_t*)0x7fff001fee70 = v8046;

    // 0x1422c26fe: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t509;
    *(uint8_t*)0x7fff001feece = t510;
    *(uint8_t*)0x7fff001feecd = t511;
    *(uint8_t*)0x7fff001feecc = t512;
    *(uint8_t*)0x7fff001feecb = t513;
    *(uint8_t*)0x7fff001feeca = t514;
    *(uint8_t*)0x7fff001feec9 = t515;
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
    *(uint8_t*)0x7fff001fef2f = t516;
    *(uint8_t*)0x7fff001fef2e = t517;
    *(uint8_t*)0x7fff001fef2d = t518;
    *(uint8_t*)0x7fff001fef2c = t519;
    *(uint8_t*)0x7fff001fef2b = t520;
    *(uint8_t*)0x7fff001fef2a = t521;
    *(uint8_t*)0x7fff001fef29 = t522;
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
    *(uint8_t*)0x7fff001fef97 = t523;
    *(uint8_t*)0x7fff001fef96 = t524;
    *(uint8_t*)0x7fff001fef95 = t525;
    *(uint8_t*)0x7fff001fef94 = t526;
    *(uint8_t*)0x7fff001fef93 = t527;
    *(uint8_t*)0x7fff001fef92 = t528;
    *(uint8_t*)0x7fff001fef91 = t529;
    *(uint64_t*)0x7fff001fef90 = v7414;

    // 0x1422c2735: movzx eax, cl
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x1422c2778: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t532;
    *(uint8_t*)0x7fff001fefb6 = t533;
    *(uint8_t*)0x7fff001fefb5 = t534;
    *(uint8_t*)0x7fff001fefb4 = t535;
    *(uint8_t*)0x7fff001fefb3 = t536;
    *(uint8_t*)0x7fff001fefb2 = t537;
    *(uint8_t*)0x7fff001fefb1 = t538;
    *(uint64_t*)0x7fff001fefb0 = v8209;

    // 0x1422c27ff: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t539;
    *(uint8_t*)0x7fff001fefde = t540;
    *(uint8_t*)0x7fff001fefdd = t541;
    *(uint8_t*)0x7fff001fefdc = t542;
    *(uint8_t*)0x7fff001fefdb = t543;
    *(uint8_t*)0x7fff001fefda = t544;
    *(uint8_t*)0x7fff001fefd9 = t545;
    *(uint64_t*)0x7fff001fefd8 = v8340;

    // 0x14044a169: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x14044a16e;

    // 0x14044a176: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x14044a17a;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t546;
    *(uint8_t*)0x7fff001feff6 = t547;
    *(uint8_t*)0x7fff001feff5 = t548;
    *(uint8_t*)0x7fff001feff4 = t549;
    *(uint8_t*)0x7fff001feff3 = t550;
    *(uint8_t*)0x7fff001feff2 = t551;
    *(uint8_t*)0x7fff001feff1 = t552;
    *(uint64_t*)0x7fff001feff0 = v8615;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t553;
    *(uint8_t*)0x7fff001fefee = t554;
    *(uint8_t*)0x7fff001fefed = t555;
    *(uint8_t*)0x7fff001fefec = t556;
    *(uint8_t*)0x7fff001fefeb = t557;
    *(uint8_t*)0x7fff001fefea = t558;
    *(uint8_t*)0x7fff001fefe9 = t559;
    *(uint64_t*)0x7fff001fefe8 = v8645;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xfc239de215bd4c98: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t560;
    *(uint8_t*)0xc6323281438ca9d0 = t560;

    // 0xfc239de215bd4c9a: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t561;
    *(uint8_t*)0xc6323281438ca9d0 = t561;

    // 0xfc239de215bd4c9c: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t562;
    *(uint8_t*)0xc6323281438ca9d0 = t562;

    // 0xfc239de215bd4c9e: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t563;
    *(uint8_t*)0xc6323281438ca9d0 = t563;

    // 0xfc239de215bd4ca0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t564;
    *(uint8_t*)0xc6323281438ca9d0 = t564;

    // 0xfc239de215bd4ca2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t565;
    *(uint8_t*)0xc6323281438ca9d0 = t565;

    // 0xfc239de215bd4ca4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t566;
    *(uint8_t*)0xc6323281438ca9d0 = t566;

    // 0xfc239de215bd4ca6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t567;
    *(uint8_t*)0xc6323281438ca9d0 = t567;

    // 0xfc239de215bd4ca8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t568;
    *(uint8_t*)0xc6323281438ca9d0 = t568;

    // 0xfc239de215bd4caa: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t569;
    *(uint8_t*)0xc6323281438ca9d0 = t569;

    // 0xfc239de215bd4cac: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t570;
    *(uint8_t*)0xc6323281438ca9d0 = t570;

    // 0xfc239de215bd4cae: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t571;
    *(uint8_t*)0xc6323281438ca9d0 = t571;

    // 0xfc239de215bd4cb0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t572;
    *(uint8_t*)0xc6323281438ca9d0 = t572;

    // 0xfc239de215bd4cb2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t573;
    *(uint8_t*)0xc6323281438ca9d0 = t573;

    // 0xfc239de215bd4cb4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t574;
    *(uint8_t*)0xc6323281438ca9d0 = t574;

    // 0xfc239de215bd4cb6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t575;
    *(uint8_t*)0xc6323281438ca9d0 = t575;

    // 0xfc239de215bd4cb8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t576;
    *(uint8_t*)0xc6323281438ca9d0 = t576;

    // 0xfc239de215bd4cba: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t577;
    *(uint8_t*)0xc6323281438ca9d0 = t577;

    // 0xfc239de215bd4cbc: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t578;
    *(uint8_t*)0xc6323281438ca9d0 = t578;

    // 0xfc239de215bd4cbe: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t579;
    *(uint8_t*)0xc6323281438ca9d0 = t579;

    // 0xfc239de215bd4cc0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t580;
    *(uint8_t*)0xc6323281438ca9d0 = t580;

    // 0xfc239de215bd4cc2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t581;
    *(uint8_t*)0xc6323281438ca9d0 = t581;

    // 0xfc239de215bd4cc4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t582;
    *(uint8_t*)0xc6323281438ca9d0 = t582;

    // 0xfc239de215bd4cc6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t583;
    *(uint8_t*)0xc6323281438ca9d0 = t583;

    // 0xfc239de215bd4cc8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t584;
    *(uint8_t*)0xc6323281438ca9d0 = t584;

    // 0xfc239de215bd4cca: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t585;
    *(uint8_t*)0xc6323281438ca9d0 = t585;

    // 0xfc239de215bd4ccc: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t586;
    *(uint8_t*)0xc6323281438ca9d0 = t586;

    // 0xfc239de215bd4cce: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t587;
    *(uint8_t*)0xc6323281438ca9d0 = t587;

    // 0xfc239de215bd4cd0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t588;
    *(uint8_t*)0xc6323281438ca9d0 = t588;

    // 0xfc239de215bd4cd2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t589;
    *(uint8_t*)0xc6323281438ca9d0 = t589;

    // 0xfc239de215bd4cd4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t590;
    *(uint8_t*)0xc6323281438ca9d0 = t590;

    // 0xfc239de215bd4cd6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t591;
    *(uint8_t*)0xc6323281438ca9d0 = t591;

    // 0xfc239de215bd4cd8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t592;
    *(uint8_t*)0xc6323281438ca9d0 = t592;

    // 0xfc239de215bd4cda: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t593;
    *(uint8_t*)0xc6323281438ca9d0 = t593;

    // 0xfc239de215bd4cdc: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t594;
    *(uint8_t*)0xc6323281438ca9d0 = t594;

    // 0xfc239de215bd4cde: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t595;
    *(uint8_t*)0xc6323281438ca9d0 = t595;

    // 0xfc239de215bd4ce0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t596;
    *(uint8_t*)0xc6323281438ca9d0 = t596;

    // 0xfc239de215bd4ce2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t597;
    *(uint8_t*)0xc6323281438ca9d0 = t597;

    // 0xfc239de215bd4ce4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t598;
    *(uint8_t*)0xc6323281438ca9d0 = t598;

    // 0xfc239de215bd4ce6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t599;
    *(uint8_t*)0xc6323281438ca9d0 = t599;

    // 0xfc239de215bd4ce8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t600;
    *(uint8_t*)0xc6323281438ca9d0 = t600;

    // 0xfc239de215bd4cea: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t601;
    *(uint8_t*)0xc6323281438ca9d0 = t601;

    // 0xfc239de215bd4cec: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t602;
    *(uint8_t*)0xc6323281438ca9d0 = t602;
```
