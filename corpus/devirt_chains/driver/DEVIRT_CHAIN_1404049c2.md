# Devirtualized pseudocode — chain driver_1404049c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404049c2` |
| seed | `0xa344dc256f77ac9` |
| insns_emulated | `4000` |
| expected_insns | `1760` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff46ab88231029ff` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1635 |
| raw mem_writes | 5902 |
| stmts after lifting | 3261 |
| constant-only writes before fold | 1890 |
| constant-only writes after fold  | 1890 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 1126 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.90 |

## Final register state (meta.final_regs)

```
   rax = 0xff46ab88231018fb
   rcx = 0x0
   rdx = 0x7fff001ff0b0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff46ab8823102a01
```

## CSE common sub-expressions

```
    t1 = (v3412 * v2055)
    t2 = zext<?>(v3661)
    t3 = zext<?>(v3664)
    t4 = zext<?>(v3672)
    t5 = zext<?>(v3675)
    t6 = (v3683 >> 0x1e)
    t7 = zext<?>(v3716)
    t8 = zext<?>(v3719)
    t9 = zext<?>(v3735)
   t10 = zext<?>(v3738)
   t11 = (v3739 << 0x1e)
   t12 = (v3676 | v3749)
   t13 = zext<?>(v3763)
   t14 = (v3771 >> 0x3c)
   t15 = concat(extract<63:8>(v3773), (extract<7:0>(v3773) + zext<?>(v3793)))
   t16 = zext<?>(v3808)
   t17 = (v3809 << 0x3c)
   t18 = (v3756 & v3818)
   t19 = (v3820 - v3827)
   t20 = (v3829 + v3811)
   t21 = zext<?>(v5672)
   t22 = zext<?>(v5677)
   t23 = concat(0x0, ((v5694 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v5704)
   t25 = (v5713 << 0x1e)
   t26 = (v5678 | v5715)
   t27 = concat(extract<63:8>(v5715), ((v5734 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v5694 == 1) ? 0x1 : 0x0) & ((v5734 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, ((((v5694 == 1) ? 0x1 : 0x0) & ((v5734 == 1) ? 0x1 : 0x0)) + v3788))
   t30 = zext<?>(v5754)
   t31 = (v5755 << 0x3c)
   t32 = (v5722 & v5764)
   t33 = (v5766 | v5757)
   t34 = (v5894 - v5773)
   t35 = (v5773 - v5649)
   t36 = (v6227 - v6229)
   t37 = (v6239 - v6225)
   t38 = zext<?>(v6595)
   t39 = zext<?>(v6980)
   t40 = zext<?>(v6998)
   t41 = concat(0x0, ((v7016 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v7034)
   t43 = zext<?>(v7047)
   t44 = zext<?>(v7055)
   t45 = zext<?>(v7064)
   t46 = concat(extract<63:8>(v7024), ((v7078 == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, (((v7016 == 1) ? 0x1 : 0x0) & ((v7078 == 1) ? 0x1 : 0x0)))
   t48 = zext<?>(v7090)
   t49 = (v7091 << 0x3c)
   t50 = (v7065 | v7093)
   t51 = (v7223 ^ v7219)
   t52 = (v7225 * v7219)
   t53 = (v7236 >> 0x3c)
   t54 = (v7260 >> 0x20)
   t55 = zext<?>(v7271)
   t56 = (v7264 >> (zext<64>(extract<7:0>(v7238)) & 0x3f))
   t57 = (v7274 ^ v7232)
   t58 = (v7281 * v7219)
   t59 = (v7294 ^ v7292)
   t60 = (v7298 * v7292)
   t61 = (v7309 >> 0x3c)
   t62 = (v7318 >> 0x20)
   t63 = zext<?>(v7329)
   t64 = (v7322 >> (zext<64>(extract<7:0>(v7311)) & 0x3f))
   t65 = (v7332 ^ v7305)
   t66 = (v7350 ^ v7348)
   t67 = (v7352 * v7348)
   t68 = (v7363 >> 0x3c)
   t69 = (v7372 >> 0x20)
   t70 = zext<?>(v7383)
   t71 = (v7376 >> (zext<64>(extract<7:0>(v7365)) & 0x3f))
   t72 = (v7346 * v7292)
   t73 = (v7386 ^ v7359)
   t74 = (v7397 * v7348)
   t75 = (v7404 ^ v7288)
   t76 = (v7417 ^ v7415)
   t77 = (v7421 * v7415)
   t78 = (v7432 >> 0x3c)
   t79 = (v7441 >> 0x20)
   t80 = zext<?>(v7452)
   t81 = (v7445 >> (zext<64>(extract<7:0>(v7434)) & 0x3f))
   t82 = (v7462 ^ v7408)
   t83 = (v7455 ^ v7428)
   t84 = (v7471 * v7415)
   t85 = (v7478 ^ v7288)
   t86 = (v7489 ^ v7482)
   t87 = (v7393 ^ v7288)
   t88 = (v7531 + v7513)
   t89 = (v7491 | v7464)
   t90 = concat(0x0, ((v7553 == 1) ? 0x1 : 0x0))
   t91 = (v7559 ^ v7557)
   t92 = (v7561 * v7557)
   t93 = (v7572 >> 0x3c)
   t94 = (v7581 >> 0x20)
   t95 = zext<?>(v7592)
   t96 = (v7585 >> (zext<64>(extract<7:0>(v7574)) & 0x3f))
   t97 = (v7595 ^ v7568)
   t98 = (v7602 * v7557)
   t99 = (v7609 ^ v7288)
  t100 = concat(0x0, ((v7628 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7640)
  t102 = (v7533 * v7641)
  t103 = (v7702 - v7659)
  t104 = (v7722 & v7718)
  t105 = (v7731 & v7718)
  t106 = (v7720 >> 0x27)
  t107 = zext<?>(v7766)
  t108 = (v7767 << 0x27)
  t109 = (v7775 | v7733)
  t110 = (v7791 ^ v7789)
  t111 = (v7793 * v7789)
  t112 = (v7804 >> 0x3c)
  t113 = (v7830 >> 0x2c)
  t114 = zext<?>(v7841)
  t115 = (v7834 >> (zext<64>(extract<7:0>(v7806)) & 0x3f))
  t116 = (v7844 ^ v7800)
  t117 = (v7851 * v7789)
  t118 = (v7864 ^ v7862)
  t119 = (v7866 * v7862)
  t120 = (v7877 >> 0x3c)
  t121 = (v7886 >> 0x2c)
  t122 = zext<?>(v7897)
  t123 = (v7890 >> (zext<64>(extract<7:0>(v7879)) & 0x3f))
  t124 = (v7900 ^ v7873)
  t125 = (v7907 * v7862)
  t126 = (v7937 ^ v7914)
  t127 = (v7939 - v7918)
  t128 = (v7967 ^ v7965)
  t129 = (v7969 * v7965)
  t130 = (v7980 >> 0x3c)
  t131 = (v7989 >> 0x2c)
  t132 = zext<?>(v8000)
  t133 = (v7993 >> (zext<64>(extract<7:0>(v7982)) & 0x3f))
  t134 = (v8010 + v7957)
  t135 = (v8003 ^ v7976)
  t136 = (v8020 * v7965)
  t137 = (v8027 ^ v7914)
  t138 = concat(extract<63:8>(v8031), ((v8046 == 1) ? 0x1 : 0x0))
  t139 = (v8056 ^ v8054)
  t140 = (v8058 * v8054)
  t141 = (v8069 >> 0x3c)
  t142 = (v8078 >> 0x2c)
  t143 = zext<?>(v8089)
  t144 = (v8082 >> (zext<64>(extract<7:0>(v8071)) & 0x3f))
  t145 = (v8092 ^ v8065)
  t146 = (v8099 * v8054)
  t147 = (v8106 ^ v7914)
  t148 = concat(0x0, ((v8132 == 1) ? 0x1 : 0x0))
  t149 = (v7782 ^ v8149)
  t150 = (v8151 * v8149)
  t151 = (v8162 >> 0x3c)
  t152 = (v8171 >> 0x2c)
  t153 = zext<?>(v8182)
  t154 = (v8175 >> (zext<64>(extract<7:0>(v8164)) & 0x3f))
  t155 = (v8185 ^ v8158)
  t156 = (v8192 * v8149)
  t157 = (v8199 ^ v7914)
  t158 = zext<?>(v8210)
  t159 = concat(extract<63:8>(v8211), (((v8046 == 1) ? 0x1 : 0x0) & ((v8132 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v8211), 0x0)
  t161 = concat(0x0, ((v8242 == 1) ? 0x1 : 0x0))
  t162 = (v8709 - v8716)
  t163 = (v8732 + v8724)
  t164 = (v9080 - v8768)
  t165 = (v8768 + v3475)
  t166 = (v9193 + v9185)
  t167 = -(v9175)
  t168 = (v9203 + v9211)
  t169 = (v9213 + 0x436b9)
  t170 = (v9252 - v9254)
  t171 = zext<?>(v9308)
  t172 = zext<?>(v9311)
  t173 = zext<?>(v9319)
  t174 = zext<?>(v9330)
  t175 = zext<?>(v9335)
  t176 = zext<?>(v9343)
  t177 = zext<?>(v9352)
  t178 = zext<?>(v9355)
  t179 = zext<?>(v9364)
  t180 = (v9372 >> 0x1e)
  t181 = (v9381 >> 0x1d)
  t182 = zext<?>(v9390)
  t183 = concat(0x0, ((v9407 == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, (((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v9432)
  t186 = zext<?>(v9443)
  t187 = zext<?>(v9448)
  t188 = zext<?>(v9456)
  t189 = zext<?>(v9465)
  t190 = zext<?>(v9474)
  t191 = (v9466 << 0x1e)
  t192 = (v9365 | v9482)
  t193 = (v9496 >> 0x3c)
  t194 = (v9505 >> 0x3b)
  t195 = concat(extract<63:8>(v9507), (extract<7:0>(v9507) & 0xe))
  t196 = concat(0xf3fed, ((v9523 == 1) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v9433), ((v9536 == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, (((v9407 == 1) ? 0x1 : 0x0) & ((v9536 == 1) ? 0x1 : 0x0)))
  t199 = concat(0x0, ((((v9407 == 1) ? 0x1 : 0x0) & ((v9536 == 1) ? 0x1 : 0x0)) | ((v9523 == 1) ? 0x1 : 0x0)))
  t200 = concat(extract<63:8>(v9449), (((~(v9556) & ~(v9560)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v9564)
  t202 = zext<?>(v9573)
  t203 = concat(0xf3fed, ((v9587 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0) & ((v9587 == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, (((((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0) & ((v9587 == 1) ? 0x1 : 0x0)) | (((~(v9556) & ~(v9560)) == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, ((((((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0) & ((v9587 == 1) ? 0x1 : 0x0)) | (((~(v9556) & ~(v9560)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9507) & 0xe)))
  t207 = concat(0x0, (((((v9407 == 1) ? 0x1 : 0x0) & ((v9536 == 1) ? 0x1 : 0x0)) | ((v9523 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9498)))
  t208 = concat(0x0, ((((((v9407 == 1) ? 0x1 : 0x0) & ((v9536 == 1) ? 0x1 : 0x0)) | ((v9523 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9498)) - ((((((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0) & ((v9587 == 1) ? 0x1 : 0x0)) | (((~(v9556) & ~(v9560)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9507) & 0xe))))
  t209 = (v9489 & v9628)
  t210 = concat(0x0, (((((((v9407 == 1) ? 0x1 : 0x0) & ((v9536 == 1) ? 0x1 : 0x0)) | ((v9523 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9498)) - ((((((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0) & ((v9587 == 1) ? 0x1 : 0x0)) | (((~(v9556) & ~(v9560)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9507) & 0xe))) + 0x7))
  t211 = zext<?>(v9646)
  t212 = (v9647 << 0x3c)
  t213 = (v9630 - v9254)
  t214 = (v9656 + v9649)
  t215 = (v9775 * v9777)
  t216 = (v9947 & v9306)
  t217 = (v9951 + v9951)
  t218 = (v9966 + v9306)
  t219 = (v9968 - v9958)
  t220 = (v9986 & v9988)
  t221 = (v9976 & v9988)
  t222 = (v10004 >> 0x27)
  t223 = (v10013 >> 0x26)
  t224 = zext<?>(v10022)
  t225 = zext<?>(v10038)
  t226 = (v9978 & v9988)
  t227 = zext<?>(v10062)
  t228 = zext<?>(v10071)
  t229 = (v10072 << 0x27)
  t230 = (v10080 | v10047)
  t231 = (v10094 * v10087)
  t232 = (v10100 * v10087)
  t233 = (v10102 + v9949)
  t234 = (v10155 + v10096)
  t235 = zext<?>(v10318)
  t236 = concat(extract<63:8>(v10319), (((v8242 == 1) ? 0x1 : 0x0) & ((v8046 == 1) ? 0x1 : 0x0)))
  t237 = concat(extract<63:8>(v10319), 0x0)
  t238 = (v10493 * v10495)
  t239 = (v10538 * v10540)
  t240 = (v10528 + v10542)
  t241 = (v10554 - v10546)
  t242 = (v10530 - v10572)
  t243 = (v10592 - v10564)
  t244 = (v10638 + v10630)
  t245 = -(v10713)
  t246 = (v10842 * v10844)
  t247 = (v10937 * v10540)
  t248 = (v10945 + v10953)
  t249 = (v10967 - v10959)
  t250 = (v10969 + v10977)
  t251 = (v10985 * v10977)
  t252 = (v11004 + v10996)
  t253 = (v10992 + v10996)
  t254 = (v11052 + v11044)
  t255 = (v11101 - v11103)
  t256 = (v11103 + v11087)
  t257 = (v11133 + v7939)
  t258 = (v11230 + v11121)
  t259 = (v11263 * v11267)
  t260 = (v11273 + v11269)
  t261 = (v11295 + v11287)
  t262 = (v11317 + v11309)
  t263 = (v11341 + v11339)
  t264 = (v11265 * v11355)
  t265 = (v11361 + v11355)
  t266 = (v11357 + v3553)
  t267 = (v11429 + v11421)
  t268 = (v11431 + v9233)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v3435)
  t354 = extract<55:48>(v3435)
  t355 = extract<47:40>(v3435)
  t356 = extract<39:32>(v3435)
  t357 = extract<31:24>(v3435)
  t358 = extract<23:16>(v3435)
  t359 = extract<15:8>(v3435)
  t360 = extract<63:56>(v3456)
  t361 = extract<55:48>(v3456)
  t362 = extract<47:40>(v3456)
  t363 = extract<39:32>(v3456)
  t364 = extract<31:24>(v3456)
  t365 = extract<23:16>(v3456)
  t366 = extract<15:8>(v3456)
  t367 = extract<63:56>(v3488)
  t368 = extract<55:48>(v3488)
  t369 = extract<47:40>(v3488)
  t370 = extract<39:32>(v3488)
  t371 = extract<31:24>(v3488)
  t372 = extract<23:16>(v3488)
  t373 = extract<15:8>(v3488)
  t374 = extract<63:56>(v3501)
  t375 = extract<55:48>(v3501)
  t376 = extract<47:40>(v3501)
  t377 = extract<39:32>(v3501)
  t378 = extract<31:24>(v3501)
  t379 = extract<23:16>(v3501)
  t380 = extract<15:8>(v3501)
  t381 = extract<63:56>(v3527)
  t382 = extract<55:48>(v3527)
  t383 = extract<47:40>(v3527)
  t384 = extract<39:32>(v3527)
  t385 = extract<31:24>(v3527)
  t386 = extract<23:16>(v3527)
  t387 = extract<15:8>(v3527)
  t388 = extract<63:56>(v3540)
  t389 = extract<55:48>(v3540)
  t390 = extract<47:40>(v3540)
  t391 = extract<39:32>(v3540)
  t392 = extract<31:24>(v3540)
  t393 = extract<23:16>(v3540)
  t394 = extract<15:8>(v3540)
  t395 = extract<63:56>(v3592)
  t396 = extract<55:48>(v3592)
  t397 = extract<47:40>(v3592)
  t398 = extract<39:32>(v3592)
  t399 = extract<31:24>(v3592)
  t400 = extract<23:16>(v3592)
  t401 = extract<15:8>(v3592)
  t402 = extract<63:56>(v3605)
  t403 = extract<55:48>(v3605)
  t404 = extract<47:40>(v3605)
  t405 = extract<39:32>(v3605)
  t406 = extract<31:24>(v3605)
  t407 = extract<23:16>(v3605)
  t408 = extract<15:8>(v3605)
  t409 = extract<63:56>(v3618)
  t410 = extract<55:48>(v3618)
  t411 = extract<47:40>(v3618)
  t412 = extract<39:32>(v3618)
  t413 = extract<31:24>(v3618)
  t414 = extract<23:16>(v3618)
  t415 = extract<15:8>(v3618)
  t416 = extract<63:56>(v3633)
  t417 = extract<55:48>(v3633)
  t418 = extract<47:40>(v3633)
  t419 = extract<39:32>(v3633)
  t420 = extract<31:24>(v3633)
  t421 = extract<23:16>(v3633)
  t422 = extract<15:8>(v3633)
  t423 = extract<31:0>(v3631)
  t424 = (v3661 & 0x3fffffff)
  t425 = extract<31:0>((0x70 + v3631))
  t426 = (v3672 & 0x3fffffff)
  t427 = extract<63:56>(v3631)
  t428 = extract<55:48>(v3631)
  t429 = extract<47:40>(v3631)
  t430 = extract<39:32>(v3631)
  t431 = extract<31:24>(v3631)
  t432 = extract<23:16>(v3631)
  t433 = extract<15:8>(v3631)
  t434 = extract<63:56>(v3698)
  t435 = extract<55:48>(v3698)
  t436 = extract<47:40>(v3698)
  t437 = extract<39:32>(v3698)
  t438 = extract<31:24>(v3698)
  t439 = extract<23:16>(v3698)
  t440 = extract<15:8>(v3698)
  t441 = extract<31:0>(v3698)
  t442 = (v3716 & 0x3fffffff)
  t443 = (v3675 - v3664)
  t444 = (v3735 + zext<?>(v3729))
  t445 = (v3738 & 0x3fffffff)
  t446 = extract<63:56>(v3773)
  t447 = extract<55:48>(v3773)
  t448 = extract<47:40>(v3773)
  t449 = extract<39:32>(v3773)
  t450 = extract<31:24>(v3773)
  t451 = extract<23:16>(v3773)
  t452 = extract<15:8>(v3773)
  t453 = (v3763 - v3719)
  t454 = (extract<7:0>(v3773) + zext<?>(v3793))
  t455 = zext<?>(v3807)
  t456 = extract<31:0>((0x78 + v5670))
  t457 = (v5672 & 0x3fffffff)
  t458 = (v5677 - 0x78)
  t459 = (extract<31:0>(v5702) + extract<31:0>(v5700))
  t460 = (v5704 & 0x3fffffff)
  t461 = ((((v5694 == 1) ? 0x1 : 0x0) & ((v5734 == 1) ? 0x1 : 0x0)) + v3788)
  t462 = zext<?>(v5753)
  t463 = (extract<31:0>(v3618) * 0xf67589e9)
  t464 = extract<31:24>(v6595)
  t465 = extract<23:16>(v6595)
  t466 = extract<15:8>(v6595)
  t467 = zext<?>(v6604)
  t468 = (v6980 + 0x10)
  t469 = (v6998 - 0x10)
  t470 = extract<31:0>(v7022)
  t471 = (v7034 << 0x1e)
  t472 = (v7047 + v6980)
  t473 = (v7055 + 0x10)
  t474 = (((v7016 == 1) ? 0x1 : 0x0) & ((v7078 == 1) ? 0x1 : 0x0))
  t475 = zext<?>(v7089)
  t476 = extract<63:56>(v7100)
  t477 = extract<55:48>(v7100)
  t478 = extract<47:40>(v7100)
  t479 = extract<39:32>(v7100)
  t480 = extract<31:24>(v7100)
  t481 = extract<23:16>(v7100)
  t482 = extract<15:8>(v7100)
  t483 = extract<31:0>(v7238)
  t484 = extract<31:0>(v7311)
  t485 = extract<31:0>(v7365)
  t486 = extract<31:0>(v7434)
  t487 = extract<63:56>(v7513)
  t488 = extract<55:48>(v7513)
  t489 = extract<47:40>(v7513)
  t490 = extract<39:32>(v7513)
  t491 = extract<31:24>(v7513)
  t492 = extract<23:16>(v7513)
  t493 = extract<15:8>(v7513)
  t494 = extract<31:0>(v7574)
  t495 = (v7613 - v7620)
  t496 = (extract<31:0>(v7638) & extract<31:0>(v7555))
  t497 = extract<63:56>(v7641)
  t498 = extract<55:48>(v7641)
  t499 = extract<47:40>(v7641)
  t500 = extract<39:32>(v7641)
  t501 = extract<31:24>(v7640)
  t502 = extract<23:16>(v7640)
  t503 = extract<15:8>(v7640)
  t504 = extract<31:0>(v7751)
  t505 = extract<31:0>(v7806)
  t506 = extract<31:0>(v7879)
  t507 = extract<63:56>(v7918)
  t508 = extract<55:48>(v7918)
  t509 = extract<47:40>(v7918)
  t510 = extract<39:32>(v7918)
  t511 = extract<31:24>(v7918)
  t512 = extract<23:16>(v7918)
  t513 = extract<15:8>(v7918)
  t514 = extract<63:56>(v7939)
  t515 = extract<55:48>(v7939)
  t516 = extract<47:40>(v7939)
  t517 = extract<39:32>(v7939)
  t518 = extract<31:24>(v7939)
  t519 = extract<23:16>(v7939)
  t520 = extract<15:8>(v7939)
  t521 = extract<31:0>(v7982)
  t522 = (v8031 - v8038)
  t523 = ((v8046 == 1) ? 0x1 : 0x0)
  t524 = extract<31:0>(v8071)
  t525 = (v8110 - v8117)
  t526 = extract<31:0>(v8164)
  t527 = extract<31:0>(v8048)
  t528 = (v8203 - v8227)
  t529 = extract<31:0>(v8263)
  t530 = extract<63:56>(v6981)
  t531 = extract<55:48>(v6981)
  t532 = extract<47:40>(v6981)
  t533 = extract<39:32>(v6981)
  t534 = extract<31:24>(v6980)
  t535 = extract<23:16>(v6980)
  t536 = extract<15:8>(v6980)
  t537 = extract<63:56>(v8622)
  t538 = extract<55:48>(v8622)
  t539 = extract<47:40>(v8622)
  t540 = extract<39:32>(v8622)
  t541 = extract<31:24>(v8622)
  t542 = extract<23:16>(v8622)
  t543 = extract<15:8>(v8622)
  t544 = extract<63:56>(v9233)
  t545 = extract<55:48>(v9233)
  t546 = extract<47:40>(v9233)
  t547 = extract<39:32>(v9233)
  t548 = extract<31:24>(v9233)
  t549 = extract<23:16>(v9233)
  t550 = extract<15:8>(v9233)
  t551 = extract<31:0>(v9306)
  t552 = (v9308 & 0x8718ed5)
  t553 = (v9311 + v9311)
  t554 = extract<31:0>((v9306 + v9328))
  t555 = (v9330 & 0x3fffffff)
  t556 = -(v9319)
  t557 = extract<31:0>((v9306 + v9344))
  t558 = (v9352 + 0x28718ed5)
  t559 = (v9355 & 0x3fffffff)
  t560 = (extract<31:0>(v9383) & 0x1e7fdae9)
  t561 = (v9335 - 0x28718ed5)
  t562 = (v9364 - v9335)
  t563 = (extract<31:0>(v9374) + extract<31:0>(v9413))
  t564 = extract<31:0>((v9433 + v9441))
  t565 = (v9443 & 0x3fffffff)
  t566 = (v9443 - v9390)
  t567 = (v9456 - extract<31:0>(v9430))
  t568 = (0x3fffffff & v9465)
  t569 = (v9448 - 0xf3fed74)
  t570 = (v9432 & 0x3fffffff)
  t571 = (v9474 - v9448)
  t572 = (v9390 + extract<31:0>(v9430))
  t573 = -(v9564)
  t574 = (v9573 & 0x3fffffff)
  t575 = (((((((v9407 == 1) ? 0x1 : 0x0) & ((v9536 == 1) ? 0x1 : 0x0)) | ((v9523 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9498)) - ((((((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0) & ((v9587 == 1) ? 0x1 : 0x0)) | (((~(v9556) & ~(v9560)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9507) & 0xe))) + 0x7)
  t576 = zext<?>(v9645)
  t577 = extract<63:56>(v9730)
  t578 = extract<55:48>(v9730)
  t579 = extract<47:40>(v9730)
  t580 = extract<39:32>(v9730)
  t581 = extract<31:24>(v9730)
  t582 = extract<23:16>(v9730)
  t583 = extract<15:8>(v9730)
  t584 = extract<63:56>(v9720)
  t585 = extract<55:48>(v9720)
  t586 = extract<47:40>(v9720)
  t587 = extract<39:32>(v9720)
  t588 = extract<31:24>(v9720)
  t589 = extract<23:16>(v9720)
  t590 = extract<15:8>(v9720)
  t591 = (extract<31:0>(v10015) & 0x1c80c6f)
  t592 = (v9997 - v9990)
  t593 = (extract<31:0>(v10006) + zext<?>(v10032))
  t594 = (v9997 - v10047)
  t595 = (v10038 - (v10022 + zext<?>(v10056)))
  t596 = (v10062 + 0xe40637)
  t597 = extract<63:56>(v10159)
  t598 = extract<55:48>(v10159)
  t599 = extract<47:40>(v10159)
  t600 = extract<39:32>(v10159)
  t601 = extract<31:24>(v10159)
  t602 = extract<23:16>(v10159)
  t603 = extract<15:8>(v10159)
  t604 = extract<63:56>(v10507)
  t605 = extract<55:48>(v10507)
  t606 = extract<47:40>(v10507)
  t607 = extract<39:32>(v10507)
  t608 = extract<31:24>(v10507)
  t609 = extract<23:16>(v10507)
  t610 = extract<15:8>(v10507)
  t611 = extract<63:56>(v10694)
  t612 = extract<55:48>(v10694)
  t613 = extract<47:40>(v10694)
  t614 = extract<39:32>(v10694)
  t615 = extract<31:24>(v10694)
  t616 = extract<23:16>(v10694)
  t617 = extract<15:8>(v10694)
  t618 = extract<63:56>(v10729)
  t619 = extract<55:48>(v10729)
  t620 = extract<47:40>(v10729)
  t621 = extract<39:32>(v10729)
  t622 = extract<31:24>(v10729)
  t623 = extract<23:16>(v10729)
  t624 = extract<15:8>(v10729)
  t625 = extract<63:56>(v10754)
  t626 = extract<55:48>(v10754)
  t627 = extract<47:40>(v10754)
  t628 = extract<39:32>(v10754)
  t629 = extract<31:24>(v10754)
  t630 = extract<23:16>(v10754)
  t631 = extract<15:8>(v10754)
  t632 = extract<63:56>(v10854)
  t633 = extract<55:48>(v10854)
  t634 = extract<47:40>(v10854)
  t635 = extract<39:32>(v10854)
  t636 = extract<31:24>(v10854)
  t637 = extract<23:16>(v10854)
  t638 = extract<15:8>(v10854)
  t639 = extract<63:56>(v10889)
  t640 = extract<55:48>(v10889)
  t641 = extract<47:40>(v10889)
  t642 = extract<39:32>(v10889)
  t643 = extract<31:24>(v10889)
  t644 = extract<23:16>(v10889)
  t645 = extract<15:8>(v10889)
  t646 = extract<63:56>(v11066)
  t647 = extract<55:48>(v11066)
  t648 = extract<47:40>(v11066)
  t649 = extract<39:32>(v11066)
  t650 = extract<31:24>(v11066)
  t651 = extract<23:16>(v11066)
  t652 = extract<15:8>(v11066)
  t653 = extract<63:56>(v11244)
  t654 = extract<55:48>(v11244)
  t655 = extract<47:40>(v11244)
  t656 = extract<39:32>(v11244)
  t657 = extract<31:24>(v11244)
  t658 = extract<23:16>(v11244)
  t659 = extract<15:8>(v11244)
  t660 = extract<7:0>(v11505)
  t661 = (0x2 * extract<7:0>(v11505))
  t662 = (0x3 * extract<7:0>(v11505))
  t663 = (0x4 * extract<7:0>(v11505))
  t664 = (0x5 * extract<7:0>(v11505))
  t665 = (0x6 * extract<7:0>(v11505))
  t666 = (0x7 * extract<7:0>(v11505))
  t667 = (0x8 * extract<7:0>(v11505))
  t668 = (0x9 * extract<7:0>(v11505))
  t669 = (0xa * extract<7:0>(v11505))
  t670 = (0xb * extract<7:0>(v11505))
  t671 = (0xc * extract<7:0>(v11505))
  t672 = (0xd * extract<7:0>(v11505))
  t673 = (0xe * extract<7:0>(v11505))
  t674 = (0xf * extract<7:0>(v11505))
  t675 = (0x10 * extract<7:0>(v11505))
  t676 = (0x11 * extract<7:0>(v11505))
  t677 = (0x12 * extract<7:0>(v11505))
  t678 = (0x13 * extract<7:0>(v11505))
  t679 = (0x14 * extract<7:0>(v11505))
  t680 = (0x15 * extract<7:0>(v11505))
  t681 = (0x16 * extract<7:0>(v11505))
  t682 = (0x17 * extract<7:0>(v11505))
  t683 = (0x18 * extract<7:0>(v11505))
  t684 = (0x19 * extract<7:0>(v11505))
  t685 = (0x1a * extract<7:0>(v11505))
  t686 = (0x1b * extract<7:0>(v11505))
  t687 = (0x1c * extract<7:0>(v11505))
  t688 = (0x1d * extract<7:0>(v11505))
  t689 = (0x1e * extract<7:0>(v11505))
  t690 = (0x1f * extract<7:0>(v11505))
  t691 = (0x20 * extract<7:0>(v11505))
  t692 = (0x21 * extract<7:0>(v11505))
  t693 = (0x22 * extract<7:0>(v11505))
  t694 = (0x23 * extract<7:0>(v11505))
  t695 = (0x24 * extract<7:0>(v11505))
  t696 = (0x25 * extract<7:0>(v11505))
  t697 = (0x26 * extract<7:0>(v11505))
  t698 = (0x27 * extract<7:0>(v11505))
  t699 = (0x28 * extract<7:0>(v11505))
  t700 = (0x29 * extract<7:0>(v11505))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14255c7e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14071ac49: mov rbp, rsp
    rbp = v2770;

    // 0x14071ac53: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14071ac62: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14071ac6a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14071acd0: mov r8, rdx
    r8 = v2927;

    // 0x14071ad02: add rax, rdx
    rax = v2983;

    // 0x14071ad0a: mov rsi, rdi
    rsi = v2805;

    // 0x14071ad0d: mov r14, rdi
    r14 = v2805;

    // 0x14071ad13: mov rbx, rdi
    rbx = v2805;

    // 0x14071ad2b: mov r11, r9
    r11 = v3039;

    // 0x14071ad39: add r11, r13
    r11 = v3052;

    // 0x14071ad43: mov rcx, r8
    rcx = v3064;

    // 0x14071ad4a: add rcx, r11
    rcx = v3056;

    // 0x14071ad67: mov r15, rcx
    r15 = v3077;

    // 0x14071ad6d: mov rdi, rcx
    rdi = v3077;

    // 0x14071ad70: add rcx, r10
    rcx = v3101;

    // 0x14071ad73: add r15, r15
    r15 = v3105;

    // 0x14071ad76: mov r10, rcx
    r10 = v3114;

    // 0x14071ad79: sub rcx, r15
    rcx = v3114;

    // 0x14071adcc: mov r9, rdx
    r9 = v3094;

    // 0x14071ae20: mov r15, qword ptr [rbp - 0x48]
    r15 = v2807;

    // 0x14071ae34: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2673;

    // 0x14071ae49: imul rdx, qword ptr [rsi + 0x100]
    rdx = t1;

    // 0x14071ae63: add rdx, qword ptr [rsi + 0x120]
    rdx = v2057;

    // 0x14071ae71: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x14071ae7b: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x14071ae83: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x14071ae99: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x14071aea4: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x14071aeb2: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x14071aedc: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x14071aeea: mov rcx, qword ptr [rsi + 0xf8]
    rcx = v2053;

    // 0x14071aef8: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x14071af06: mov rdx, qword ptr [rsi + 0x158]
    rdx = v2059;

    // 0x14071af0d: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x14071af2e: mov ecx, edx
    rcx = t2;

    // 0x14071af30: and ecx, edi
    rcx = t3;

    // 0x14071af32: lea eax, [rdx + 0x70]
    rax = t4;

    // 0x14071af35: and eax, edi
    rax = t5;

    // 0x14071af37: mov rsi, rdx
    rsi = v3631;

    // 0x14071af3a: mov r8, rdx
    r8 = v3631;

    // 0x14071af44: shr rsi, 0x1e
    rsi = t6;

    // 0x14071af4c: mov edx, esi
    rdx = t7;

    // 0x14071af4e: and edx, edi
    rdx = t8;

    // 0x14071af52: mov ecx, esi
    rcx = t9;

    // 0x14071af54: adc ecx, 0
    rcx = t10;

    // 0x14071af57: mov esi, ecx
    rsi = t10;

    // 0x14071af59: shl rcx, 0x1e
    rcx = t11;

    // 0x14071af5d: or rax, rcx
    rax = t12;

    // 0x14071af60: and esi, edi
    rsi = t13;

    // 0x14071af62: mov rcx, r8
    rcx = v3685;

    // 0x14071af65: shr rcx, 0x3c
    rcx = t14;

    // 0x14071af72: adc cl, 0
    rcx = t15;

    // 0x14071af75: movzx ecx, cl
    rcx = t16;

    // 0x14071af78: shl rcx, 0x3c
    rcx = t17;

    // 0x14071af86: and rax, rsi
    rax = t18;

    // 0x14071af8d: sub rax, rdx
    rax = t19;

    // 0x14071af90: add rax, rcx
    rax = t20;

    // 0x14071af93: mov r13, qword ptr [rbp - 0x20]
    r13 = v2897;

    // 0x14071afb0: mov r9, r10
    r9 = v3851;

    // 0x14071afcb: or r11, rax
    r11 = v3866;

    // 0x14071afd0: mov rax, r10
    rax = v3851;

    // 0x14071afe9: or r11, rax
    r11 = v3977;

    // 0x14071aff6: mov r14, r10
    r14 = v3851;

    // 0x14071aff9: xor r14, rbx
    r14 = v3991;

    // 0x14071b000: mov rdx, r14
    rdx = v4002;

    // 0x14071b012: mov rsi, r14
    rsi = v4002;

    // 0x14071b031: mov r14, r10
    r14 = v3851;

    // 0x14071b034: xor r14, rbx
    r14 = v4063;

    // 0x14071b03b: mov rdx, r14
    rdx = v4074;

    // 0x14071b042: mov r15, r14
    r15 = v4074;

    // 0x14071b071: mov r15, r10
    r15 = v3851;

    // 0x14071b074: xor r15, rbx
    r15 = v4134;

    // 0x14071b07b: mov rdx, r15
    rdx = v4145;

    // 0x14071b082: mov r12, r15
    r12 = v4145;

    // 0x14071b0d0: mov r15, r10
    r15 = v3851;

    // 0x14071b0d3: xor r15, r14
    r15 = v4248;

    // 0x14071b0da: mov rdx, r15
    rdx = v4259;

    // 0x14071b0e1: mov r12, r15
    r12 = v4259;

    // 0x14071b11a: mov rcx, rax
    rcx = v4331;

    // 0x14071b121: add rcx, r11
    rcx = v4217;

    // 0x14071b136: mov r12, r11
    r12 = v4367;

    // 0x14071b139: xor r12, r15
    r12 = v4369;

    // 0x14071b140: mov rdx, r12
    rdx = v4380;

    // 0x14071b147: mov rbx, r12
    rbx = v4380;

    // 0x14071b15f: mov rdx, r11
    rdx = v4367;

    // 0x14071b162: xor rdx, r13
    rdx = v4413;

    // 0x14071b169: mov rax, rdx
    rax = v4424;

    // 0x14071b170: mov r14, rdx
    r14 = v4424;

    // 0x14071b17b: shr r14, cl
    r14 = v4441;

    // 0x14071b199: mov r15, r11
    r15 = v4367;

    // 0x14071b19c: xor r15, rax
    r15 = v4486;

    // 0x14071b1a3: mov rdx, r15
    rdx = v4497;

    // 0x14071b1aa: mov r12, r15
    r12 = v4497;

    // 0x14071b1dc: mov r15, r10
    r15 = v3851;

    // 0x14071b1e9: mov rbx, rdi
    rbx = v4576;

    // 0x14071b1ec: sub rbx, r10
    rbx = v4578;

    // 0x14071b210: xor r11, rax
    r11 = v4624;

    // 0x14071b217: mov rdx, r11
    rdx = v4633;

    // 0x14071b21e: mov r12, r11
    r12 = v4633;

    // 0x14071b263: add rbx, r15
    rbx = v4568;

    // 0x14071b283: mov rcx, r9
    rcx = v4783;

    // 0x14071b28a: or r11, rcx
    r11 = v4759;

    // 0x14071b2cd: mov r13, rax
    r13 = v4851;

    // 0x14071b2d0: mov rsi, rax
    rsi = v4851;

    // 0x14071b2d3: xor r13, r15
    r13 = v4855;

    // 0x14071b2da: mov rdx, r13
    rdx = v4868;

    // 0x14071b2e1: mov r9, r13
    r9 = v4868;

    // 0x14071b2ef: or r11, r10
    r11 = v4842;

    // 0x14071b2fc: mov r12, rsi
    r12 = v4859;

    // 0x14071b2ff: xor r12, rax
    r12 = v4908;

    // 0x14071b306: mov rdx, r12
    rdx = v4919;

    // 0x14071b30d: mov r10, r12
    r10 = v4919;

    // 0x14071b33d: mov r15, rsi
    r15 = v4859;

    // 0x14071b340: xor r15, rax
    r15 = v4981;

    // 0x14071b347: mov rdx, r15
    rdx = v5003;

    // 0x14071b34e: mov r12, r15
    r12 = v5003;

    // 0x14071b380: mov r9, rdi
    r9 = v4576;

    // 0x14071b3a8: mov r15, rsi
    r15 = v4859;

    // 0x14071b3ab: xor r15, rax
    r15 = v5117;

    // 0x14071b3b2: mov rdx, r15
    rdx = v5128;

    // 0x14071b3b9: mov r12, r15
    r12 = v5128;

    // 0x14071b3f6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4331;

    // 0x14071b40f: mov rax, r10
    rax = v5230;

    // 0x14071b412: xor rax, r14
    rax = v5232;

    // 0x14071b419: mov rdx, rax
    rdx = v5243;

    // 0x14071b420: mov rbx, rax
    rbx = v5243;

    // 0x14071b43e: mov r12, r10
    r12 = v5230;

    // 0x14071b441: xor r12, rax
    r12 = v5285;

    // 0x14071b448: mov rdx, r12
    rdx = v5296;

    // 0x14071b44f: mov r15, r12
    r15 = v5296;

    // 0x14071b475: mov r14, r10
    r14 = v5230;

    // 0x14071b478: xor r14, rax
    r14 = v5351;

    // 0x14071b47f: mov rdx, r14
    rdx = v5362;

    // 0x14071b486: mov r12, r14
    r12 = v5362;

    // 0x14071b4d2: mov r14, r10
    r14 = v5230;

    // 0x14071b4d5: xor r14, rax
    r14 = v5456;

    // 0x14071b4dc: mov rdx, r14
    rdx = v5467;

    // 0x14071b4e3: mov r15, r14
    r15 = v5467;

    // 0x14071b528: add r9, r11
    r9 = v5084;

    // 0x14071b535: mov r14, qword ptr [rbp - 0x48]
    r14 = v2807;

    // 0x14071b53c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2792;

    // 0x14071b568: add rsi, rcx
    rsi = v5602;

    // 0x14071b572: mov rdx, rcx
    rdx = v5602;

    // 0x14071b575: mov rax, qword ptr [rbp - 0xb0]
    rax = v3631;

    // 0x14071b57c: lea r11d, [rax + 0x78]
    r11 = t21;

    // 0x14071b585: and r11d, eax
    r11 = t22;

    // 0x14071b58e: setb al
    rax = t23;

    // 0x14071b591: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3698;

    // 0x14071b595: add edi, eax
    rdi = t24;

    // 0x14071b597: mov rcx, rdi
    rcx = v5705;

    // 0x14071b59a: shl rcx, 0x1e
    rcx = t25;

    // 0x14071b59e: or r11, rcx
    r11 = t26;

    // 0x14071b5a7: sete cl
    rcx = t27;

    // 0x14071b5aa: and al, cl
    rax = t28;

    // 0x14071b5ac: add al, byte ptr [rbp - 0xa0]
    rax = t29;

    // 0x14071b5b2: movzx eax, al
    rax = t30;

    // 0x14071b5b5: shl rax, 0x3c
    rax = t31;

    // 0x14071b5c3: and r11, rcx
    r11 = t32;

    // 0x14071b5c6: or r11, rax
    r11 = t33;

    // 0x14071b5d8: mov rdi, r8
    rdi = v5780;

    // 0x14071b5db: xor rdi, rax
    rdi = v5782;

    // 0x14071b5e2: mov rdx, rdi
    rdx = v5793;

    // 0x14071b5e9: mov r9, rdi
    r9 = v5793;

    // 0x14071b608: mov rdi, r8
    rdi = v5780;

    // 0x14071b60b: xor rdi, rax
    rdi = v5837;

    // 0x14071b612: mov rdx, rdi
    rdx = v5848;

    // 0x14071b619: mov rbx, rdi
    rbx = v5848;

    // 0x14071b638: sub r13, r11
    r13 = t34;

    // 0x14071b63b: sub r11, rsi
    r11 = t35;

    // 0x14071b660: mov rdi, r8
    rdi = v5780;

    // 0x14071b663: xor rdi, rax
    rdi = v5935;

    // 0x14071b66a: mov rdx, rdi
    rdx = v5946;

    // 0x14071b671: mov rbx, rdi
    rbx = v5946;

    // 0x14071b6ad: xor r8, rax
    r8 = v6017;

    // 0x14071b6b4: mov rdx, r8
    rdx = v6026;

    // 0x14071b6bb: mov rdi, r8
    rdi = v6026;

    // 0x14071b6fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5559;

    // 0x14071b705: mov rsi, rcx
    rsi = v6125;

    // 0x14071b708: add r13, r11
    r13 = v5904;

    // 0x14071b715: mov rdi, r14
    rdi = v5591;

    // 0x14071b722: mov r14, r8
    r14 = v6157;

    // 0x14071b72c: mov rcx, r14
    rcx = v6161;

    // 0x14071b73f: mov r15, qword ptr [rbp - 0x18]
    r15 = v5604;

    // 0x14071b753: mov r11, rsi
    r11 = v6136;

    // 0x14071b75a: add rcx, rdx
    rcx = v6201;

    // 0x14071b75d: mov rsi, rcx
    rsi = v6215;

    // 0x14071b760: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3631;

    // 0x14071b767: mov rax, rcx
    rax = v6225;

    // 0x14071b76e: sub rax, rdx
    rax = t36;

    // 0x14071b771: mov rdx, r8
    rdx = v6157;

    // 0x14071b774: sub rdx, rcx
    rdx = t37;

    // 0x14071b77b: add rdx, rax
    rdx = v6231;

    // 0x14071b77e: mov r8, rdx
    r8 = v6253;

    // 0x14071b78e: mov rbx, rdi
    rbx = v6148;

    // 0x14071b791: mov rcx, r14
    rcx = v6161;

    // 0x14071b7b8: add rcx, rdx
    rcx = v6304;

    // 0x14071b7bb: mov rdi, rcx
    rdi = v6316;

    // 0x14071b7cb: mov rcx, r14
    rcx = v6161;

    // 0x14071b7f6: add rcx, rdx
    rcx = v6365;

    // 0x14071b7f9: mov r9, rcx
    r9 = v6388;

    // 0x14071b809: mov rcx, r14
    rcx = v6161;

    // 0x14071b830: add rcx, rdx
    rcx = v6437;

    // 0x14071b833: mov rax, qword ptr [rbp - 0x20]
    rax = v2897;

    // 0x14071b892: imul ecx, dword ptr [rbp - 0x110], 0xf67589e9
    rcx = t38;

    // 0x14071b8c3: mov rdx, r10
    rdx = v5230;

    // 0x14071b8c6: xor rdx, r9
    rdx = v6642;

    // 0x14071b8cd: mov r12, rdx
    r12 = v6653;

    // 0x14071b8d4: mov rbx, rdx
    rbx = v6653;

    // 0x14071b8f1: mov rdi, r10
    rdi = v5230;

    // 0x14071b8f4: xor rdi, rax
    rdi = v6688;

    // 0x14071b8fb: mov r13, rdi
    r13 = v6699;

    // 0x14071b902: mov r12, rdi
    r12 = v6699;

    // 0x14071b92c: mov rsi, r10
    rsi = v5230;

    // 0x14071b92f: xor rsi, rax
    rsi = v6761;

    // 0x14071b936: mov rdx, rsi
    rdx = v6772;

    // 0x14071b93d: mov r13, rsi
    r13 = v6772;

    // 0x14071b96c: xor r10, rax
    r10 = v6832;

    // 0x14071b973: mov rdx, r10
    rdx = v6841;

    // 0x14071b97a: mov rsi, r10
    rsi = v6841;

    // 0x14071b9cb: mov rax, qword ptr [rbp - 0x38]
    rax = v6549;

    // 0x14071b9d6: movzx r13d, byte ptr [rbp - 0x98]
    r13 = t39;

    // 0x14071b9e8: lea eax, [rdx + r13]
    rax = t39;

    // 0x14071b9ec: add eax, 0x10
    rax = t40;

    // 0x14071b9f4: setb cl
    rcx = t41;

    // 0x14071b9f7: lea eax, [rdx + r13]
    rax = t39;

    // 0x14071b9fe: mov edx, ecx
    rdx = t42;

    // 0x14071ba00: adc edx, 0
    rdx = t42;

    // 0x14071ba03: mov esi, edx
    rsi = t42;

    // 0x14071ba05: shl esi, 0x1e
    rsi = t43;

    // 0x14071ba08: add esi, eax
    rsi = t44;

    // 0x14071ba0a: add esi, 0x10
    rsi = t45;

    // 0x14071ba0f: sete al
    rax = t46;

    // 0x14071ba12: and cl, al
    rcx = t47;

    // 0x14071ba14: movzx eax, cl
    rax = t48;

    // 0x14071ba17: shl rax, 0x3c
    rax = t49;

    // 0x14071ba1b: or rsi, rax
    rsi = t50;

    // 0x14071ba2c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x14071ba59: add rsi, rcx
    rsi = v7161;

    // 0x14071ba5c: mov r12, rsi
    r12 = v7169;

    // 0x14071ba69: mov r14, rdx
    r14 = v7120;

    // 0x14071ba94: mov r8, qword ptr [rbp - 0x100]
    r8 = v3540;

    // 0x14071ba9b: mov rdi, r8
    rdi = v7221;

    // 0x14071ba9e: xor rdi, rax
    rdi = t51;

    // 0x14071baa1: imul rdi, rax
    rdi = t52;

    // 0x14071baa5: mov rsi, rdi
    rsi = v7232;

    // 0x14071baa8: shr rsi, 0x3c
    rsi = t53;

    // 0x14071bab2: mov r10, rdi
    r10 = v7232;

    // 0x14071bab7: shr r10, cl
    r10 = t54;

    // 0x14071baba: mov ecx, esi
    rcx = t55;

    // 0x14071babc: shr r10, cl
    r10 = t56;

    // 0x14071babf: xor r10, rdi
    r10 = t57;

    // 0x14071bac2: imul r10, rax
    r10 = t58;

    // 0x14071bad0: mov rax, r8
    rax = v7221;

    // 0x14071bad3: mov rbx, r8
    rbx = v7221;

    // 0x14071bad6: xor rax, r9
    rax = t59;

    // 0x14071bad9: imul rax, r9
    rax = t60;

    // 0x14071badd: mov rsi, rax
    rsi = v7305;

    // 0x14071bae0: shr rsi, 0x3c
    rsi = t61;

    // 0x14071bae4: mov rdi, rax
    rdi = v7305;

    // 0x14071bae9: shr rdi, cl
    rdi = t62;

    // 0x14071baec: mov ecx, esi
    rcx = t63;

    // 0x14071baee: shr rdi, cl
    rdi = t64;

    // 0x14071baf1: xor rdi, rax
    rdi = t65;

    // 0x14071baf4: mov r8, rdi
    r8 = v7339;

    // 0x14071bb01: mov r11, rbx
    r11 = v7296;

    // 0x14071bb04: xor r11, rax
    r11 = t66;

    // 0x14071bb07: imul r11, rax
    r11 = t67;

    // 0x14071bb0b: mov rsi, r11
    rsi = v7359;

    // 0x14071bb0e: shr rsi, 0x3c
    rsi = t68;

    // 0x14071bb12: mov rdi, r11
    rdi = v7359;

    // 0x14071bb17: shr rdi, cl
    rdi = t69;

    // 0x14071bb1a: mov ecx, esi
    rcx = t70;

    // 0x14071bb1c: shr rdi, cl
    rdi = t71;

    // 0x14071bb1f: imul r8, r9
    r8 = t72;

    // 0x14071bb23: xor rdi, r11
    rdi = t73;

    // 0x14071bb26: imul rdi, rax
    rdi = t74;

    // 0x14071bb2a: xor rdi, r10
    rdi = t75;

    // 0x14071bb37: mov r9, rbx
    r9 = v7296;

    // 0x14071bb3a: mov r15, rbx
    r15 = v7296;

    // 0x14071bb3d: xor r9, rax
    r9 = t76;

    // 0x14071bb40: imul r9, rax
    r9 = t77;

    // 0x14071bb44: mov rsi, r9
    rsi = v7428;

    // 0x14071bb47: shr rsi, 0x3c
    rsi = t78;

    // 0x14071bb4b: mov r11, r9
    r11 = v7428;

    // 0x14071bb50: shr r11, cl
    r11 = t79;

    // 0x14071bb53: mov ecx, esi
    rcx = t80;

    // 0x14071bb55: shr r11, cl
    r11 = t81;

    // 0x14071bb62: xor rcx, rdi
    rcx = t82;

    // 0x14071bb65: xor r11, r9
    r11 = t83;

    // 0x14071bb68: imul r11, rax
    r11 = t84;

    // 0x14071bb6c: xor r11, r10
    r11 = t85;

    // 0x14071bb79: xor rax, r11
    rax = t86;

    // 0x14071bb88: xor r8, r10
    r8 = t87;

    // 0x14071bb9c: add r9, r8
    r9 = t88;

    // 0x14071bba1: or rax, rcx
    rax = t89;

    // 0x14071bba4: sete bl
    rbx = t90;

    // 0x14071bbb1: mov rdi, r15
    rdi = v7419;

    // 0x14071bbb4: xor rdi, rax
    rdi = t91;

    // 0x14071bbb7: imul rdi, rax
    rdi = t92;

    // 0x14071bbbb: mov rsi, rdi
    rsi = v7568;

    // 0x14071bbbe: shr rsi, 0x3c
    rsi = t93;

    // 0x14071bbc2: mov r11, rdi
    r11 = v7568;

    // 0x14071bbc7: shr r11, cl
    r11 = t94;

    // 0x14071bbca: mov ecx, esi
    rcx = t95;

    // 0x14071bbcc: shr r11, cl
    r11 = t96;

    // 0x14071bbcf: xor r11, rdi
    r11 = t97;

    // 0x14071bbd2: imul r11, rax
    r11 = t98;

    // 0x14071bbd6: xor r11, r10
    r11 = t99;

    // 0x14071bbe6: mov rax, qword ptr [rbp - 0x88]
    rax = v5649;

    // 0x14071bbed: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6459;

    // 0x14071bbfa: sete al
    rax = t100;

    // 0x14071bbfd: and eax, ebx
    rax = t101;

    // 0x14071bc03: imul r9, rax
    r9 = t102;

    // 0x14071bc07: mov rax, r14
    rax = v7181;

    // 0x14071bc14: mov rdi, r14
    rdi = v7181;

    // 0x14071bc17: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2927;

    // 0x14071bc2b: sub rax, r9
    rax = t103;

    // 0x14071bc32: mov r8, rax
    r8 = v7712;

    // 0x14071bc3f: mov r14, qword ptr [rbp - 0x30]
    r14 = v3435;

    // 0x14071bc43: mov rax, r14
    rax = v7720;

    // 0x14071bc46: and rax, rdx
    rax = t104;

    // 0x14071bc49: lea rcx, [rsi + r14]
    rcx = v7720;

    // 0x14071bc4d: and rcx, rdx
    rcx = t105;

    // 0x14071bc50: mov rdx, rsi
    rdx = v7634;

    // 0x14071bc53: mov r12, rsi
    r12 = v7634;

    // 0x14071bc5a: shr r14, 0x27
    r14 = t106;

    // 0x14071bc61: adc r14d, edx
    r14 = t107;

    // 0x14071bc64: shl r14, 0x27
    r14 = t108;

    // 0x14071bc68: or r14, rcx
    r14 = t109;

    // 0x14071bc75: mov r10, r14
    r10 = v7782;

    // 0x14071bc78: xor r10, rax
    r10 = t110;

    // 0x14071bc7b: imul r10, rax
    r10 = t111;

    // 0x14071bc7f: mov rsi, r10
    rsi = v7800;

    // 0x14071bc82: shr rsi, 0x3c
    rsi = t112;

    // 0x14071bc8e: mov rdi, r10
    rdi = v7800;

    // 0x14071bc93: shr rdi, cl
    rdi = t113;

    // 0x14071bc96: mov ecx, esi
    rcx = t114;

    // 0x14071bc98: shr rdi, cl
    rdi = t115;

    // 0x14071bc9b: xor rdi, r10
    rdi = t116;

    // 0x14071bc9e: imul rdi, rax
    rdi = t117;

    // 0x14071bcac: mov r11, r14
    r11 = v7782;

    // 0x14071bcaf: xor r11, rax
    r11 = t118;

    // 0x14071bcb2: imul r11, rax
    r11 = t119;

    // 0x14071bcb6: mov rsi, r11
    rsi = v7873;

    // 0x14071bcb9: shr rsi, 0x3c
    rsi = t120;

    // 0x14071bcbd: mov r10, r11
    r10 = v7873;

    // 0x14071bcc2: shr r10, cl
    r10 = t121;

    // 0x14071bcc5: mov ecx, esi
    rcx = t122;

    // 0x14071bcc7: shr r10, cl
    r10 = t123;

    // 0x14071bcca: xor r10, r11
    r10 = t124;

    // 0x14071bccd: imul r10, rax
    r10 = t125;

    // 0x14071bcd1: add r8, r9
    r8 = v7659;

    // 0x14071bcd8: mov rax, rdi
    rax = v7858;

    // 0x14071bcdb: xor rax, r10
    rax = t126;

    // 0x14071bce5: sub rax, r8
    rax = t127;

    // 0x14071bcf2: mov r11, r14
    r11 = v7782;

    // 0x14071bcf5: xor r11, r9
    r11 = t128;

    // 0x14071bcf8: imul r11, r9
    r11 = t129;

    // 0x14071bcfc: mov rsi, r11
    rsi = v7976;

    // 0x14071bcff: shr rsi, 0x3c
    rsi = t130;

    // 0x14071bd03: mov r15, r11
    r15 = v7976;

    // 0x14071bd08: shr r15, cl
    r15 = t131;

    // 0x14071bd0b: mov ecx, esi
    rcx = t132;

    // 0x14071bd0d: shr r15, cl
    r15 = t133;

    // 0x14071bd1a: add rdi, rax
    rdi = t134;

    // 0x14071bd1d: xor r15, r11
    r15 = t135;

    // 0x14071bd20: imul r15, r9
    r15 = t136;

    // 0x14071bd24: xor r15, r10
    r15 = t137;

    // 0x14071bd34: sete r15b
    r15 = t138;

    // 0x14071bd46: mov r9, r14
    r9 = v7782;

    // 0x14071bd49: xor r9, rax
    r9 = t139;

    // 0x14071bd4c: imul r9, rax
    r9 = t140;

    // 0x14071bd50: mov rsi, r9
    rsi = v8065;

    // 0x14071bd53: shr rsi, 0x3c
    rsi = t141;

    // 0x14071bd57: mov r11, r9
    r11 = v8065;

    // 0x14071bd5c: shr r11, cl
    r11 = t142;

    // 0x14071bd5f: mov ecx, esi
    rcx = t143;

    // 0x14071bd61: shr r11, cl
    r11 = t144;

    // 0x14071bd64: xor r11, r9
    r11 = t145;

    // 0x14071bd67: imul r11, rax
    r11 = t146;

    // 0x14071bd6b: xor r11, r10
    r11 = t147;

    // 0x14071bd7d: sete cl
    rcx = t148;

    // 0x14071bd80: mov r11, rcx
    r11 = v8134;

    // 0x14071bd94: xor r14, rax
    r14 = t149;

    // 0x14071bd97: imul r14, rax
    r14 = t150;

    // 0x14071bd9b: mov rsi, r14
    rsi = v8158;

    // 0x14071bd9e: shr rsi, 0x3c
    rsi = t151;

    // 0x14071bda2: mov r9, r14
    r9 = v8158;

    // 0x14071bda7: shr r9, cl
    r9 = t152;

    // 0x14071bdaa: mov ecx, esi
    rcx = t153;

    // 0x14071bdac: shr r9, cl
    r9 = t154;

    // 0x14071bdaf: xor r9, r14
    r9 = t155;

    // 0x14071bdb2: imul r9, rax
    r9 = t156;

    // 0x14071bdb6: xor r9, r10
    r9 = t157;

    // 0x14071bdb9: mov r10d, r15d
    r10 = t158;

    // 0x14071bdbc: and r10b, r11b
    r10 = t159;

    // 0x14071bdbf: and r10b, bl
    r10 = t160;

    // 0x14071bdd6: mov rax, qword ptr [rbp - 0x78]
    rax = v6474;

    // 0x14071bdde: mov rax, qword ptr [rbp - 0x138]
    rax = v6489;

    // 0x14071bdea: sete r8b
    r8 = t161;

    // 0x14071bdfc: mov r15, r12
    r15 = v7742;

    // 0x14071bdff: mov r14, r12
    r14 = v7742;

    // 0x14071be02: xor r15, rax
    r15 = v8272;

    // 0x14071be09: mov rsi, r15
    rsi = v8285;

    // 0x14071be10: mov r12, r15
    r12 = v8285;

    // 0x14071be1d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6504;

    // 0x14071be28: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6519;

    // 0x14071be44: mov r13, r14
    r13 = v8276;

    // 0x14071be47: xor r13, rax
    r13 = v8348;

    // 0x14071be4e: mov rsi, r13
    rsi = v8359;

    // 0x14071be55: mov r15, r13
    r15 = v8359;

    // 0x14071be83: mov rsi, r14
    rsi = v8276;

    // 0x14071be86: xor rsi, rax
    rsi = v8419;

    // 0x14071be8d: mov rbx, rsi
    rbx = v8430;

    // 0x14071be94: mov r12, rsi
    r12 = v8430;

    // 0x14071beca: sete r10b
    r10 = t160;

    // 0x14071bed8: mov r13, r14
    r13 = v8276;

    // 0x14071bee2: mov rbx, r14
    rbx = v8276;

    // 0x14071bee5: xor rbx, rax
    rbx = v8523;

    // 0x14071beec: mov rsi, rbx
    rsi = v8547;

    // 0x14071bef3: mov r12, rbx
    r12 = v8547;

    // 0x14071bf07: and r10b, byte ptr [rbp - 0x70]
    r10 = t160;

    // 0x14071bf1e: mov rax, qword ptr [rbp - 0x38]
    rax = v7100;

    // 0x14071bf22: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6534;

    // 0x14071bf3b: mov rbx, r13
    rbx = v8525;

    // 0x14071bf3e: xor rbx, rax
    rbx = v8639;

    // 0x14071bf45: mov rsi, rbx
    rsi = v8650;

    // 0x14071bf4c: mov r12, rbx
    r12 = v8650;

    // 0x14071bf59: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7200;

    // 0x14071bf60: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7498;

    // 0x14071bf75: add rdi, qword ptr [rbp - 0x30]
    rdi = v7918;

    // 0x14071bf79: sub r12, rdi
    r12 = t162;

    // 0x14071bf86: add rsi, r12
    rsi = t163;

    // 0x14071bf94: mov r12, r14
    r12 = v8744;

    // 0x14071bf9b: add rsi, rdi
    rsi = v8716;

    // 0x14071bfb3: mov rax, r9
    rax = v8261;

    // 0x14071bfb6: xor rax, r8
    rax = v8785;

    // 0x14071bfbd: mov rdx, rax
    rdx = v8796;

    // 0x14071bfc4: mov rdi, rax
    rdi = v8796;

    // 0x14071bfe3: mov rbx, r9
    rbx = v8261;

    // 0x14071bfe6: xor rbx, rax
    rbx = v8838;

    // 0x14071bfed: mov rdx, rbx
    rdx = v8849;

    // 0x14071bff4: mov r10, rbx
    r10 = v8849;

    // 0x14071c01a: mov r8, r9
    r8 = v8261;

    // 0x14071c01d: xor r8, rax
    r8 = v8904;

    // 0x14071c024: mov rdx, r8
    rdx = v8915;

    // 0x14071c02b: mov rbx, r8
    rbx = v8915;

    // 0x14071c067: xor r9, rax
    r9 = v8984;

    // 0x14071c06e: mov rdx, r9
    rdx = v8993;

    // 0x14071c075: mov r10, r9
    r10 = v8993;

    // 0x14071c09d: mov r9, qword ptr [rbp - 0x40]
    r9 = v5541;

    // 0x14071c0a5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2897;

    // 0x14071c0b8: sub rdx, rsi
    rdx = t164;

    // 0x14071c0da: mov rax, r9
    rax = v9116;

    // 0x14071c0e1: mov rdi, rax
    rdi = v9155;

    // 0x14071c0e8: lea rax, [rsi + rdx]
    rax = v8768;

    // 0x14071c0ec: add rsi, qword ptr [rbp - 0x118]
    rsi = t165;

    // 0x14071c0f3: add rsi, rdx
    rsi = v9177;

    // 0x14071c100: add rcx, rsi
    rcx = t166;

    // 0x14071c103: neg rax
    rax = t167;

    // 0x14071c110: add rax, rdx
    rax = t168;

    // 0x14071c113: add rax, 0x436b9
    rax = t169;

    // 0x14071c11d: add rcx, rax
    rcx = v9195;

    // 0x14071c124: mov r15, qword ptr [rbp - 0x68]
    r15 = v3488;

    // 0x14071c128: mov r13, qword ptr [rbp - 0x178]
    r13 = v3527;

    // 0x14071c12f: sub r15, r13
    r15 = t170;

    // 0x14071c132: mov r14, qword ptr [rbp - 0x10]
    r14 = v8492;

    // 0x14071c136: or r14, r12
    r14 = v8755;

    // 0x14071c140: or r14, qword ptr [rbp - 0x18]
    r14 = v7684;

    // 0x14071c14c: mov r11, qword ptr [rbp - 0x100]
    r11 = v3540;

    // 0x14071c153: mov eax, r11d
    rax = t171;

    // 0x14071c156: and eax, 0x8718ed5
    rax = t172;

    // 0x14071c15b: add eax, eax
    rax = t173;

    // 0x14071c162: lea ebx, [r11 + rdi]
    rbx = t174;

    // 0x14071c16b: and ebx, ecx
    rbx = t175;

    // 0x14071c16d: neg eax
    rax = t176;

    // 0x14071c16f: lea edx, [r11 + rax]
    rdx = t177;

    // 0x14071c173: add edx, 0x28718ed5
    rdx = t178;

    // 0x14071c179: and edx, ecx
    rdx = t179;

    // 0x14071c17b: mov r9, r11
    r9 = v9306;

    // 0x14071c17e: shr r9, 0x1e
    r9 = t180;

    // 0x14071c182: mov r8, r11
    r8 = v9306;

    // 0x14071c185: shr r8, 0x1d
    r8 = t181;

    // 0x14071c189: and r8d, 0x1e7fdae9
    r8 = t182;

    // 0x14071c194: setb sil
    rsi = t183;

    // 0x14071c19c: seta dil
    rdi = t184;

    // 0x14071c1a0: add r9d, esi
    r9 = t185;

    // 0x14071c1a8: lea r10d, [r9 + rbx]
    r10 = t186;

    // 0x14071c1ac: mov eax, r10d
    rax = t186;

    // 0x14071c1af: and eax, ecx
    rax = t187;

    // 0x14071c1b1: sub r10d, r8d
    r10 = t188;

    // 0x14071c1b4: sub r10d, edi
    r10 = t189;

    // 0x14071c1b7: and ecx, r10d
    rcx = t190;

    // 0x14071c1ba: shl r10, 0x1e
    r10 = t191;

    // 0x14071c1be: or rdx, r10
    rdx = t192;

    // 0x14071c1c1: mov r10, r11
    r10 = v9306;

    // 0x14071c1c4: shr r10, 0x3c
    r10 = t193;

    // 0x14071c1c8: mov r12, r11
    r12 = v9306;

    // 0x14071c1cb: shr r12, 0x3b
    r12 = t194;

    // 0x14071c1cf: and r12b, 0xe
    r12 = t195;

    // 0x14071c1d5: setb bl
    rbx = t196;

    // 0x14071c1df: sete r9b
    r9 = t197;

    // 0x14071c1e3: and sil, r9b
    rsi = t198;

    // 0x14071c1e6: or sil, bl
    rsi = t199;

    // 0x14071c1eb: seta al
    rax = t200;

    // 0x14071c1ee: add r8d, edi
    r8 = t201;

    // 0x14071c1f1: neg r8d
    r8 = t202;

    // 0x14071c1fb: sete bl
    rbx = t203;

    // 0x14071c1fe: and dil, bl
    rdi = t204;

    // 0x14071c201: or dil, al
    rdi = t205;

    // 0x14071c204: or dil, r12b
    rdi = t206;

    // 0x14071c207: add sil, r10b
    rsi = t207;

    // 0x14071c20a: sub sil, dil
    rsi = t208;

    // 0x14071c217: and rdx, rax
    rdx = t209;

    // 0x14071c21a: add sil, 7
    rsi = t210;

    // 0x14071c21e: movzx eax, sil
    rax = t211;

    // 0x14071c222: shl rax, 0x3c
    rax = t212;

    // 0x14071c226: sub rdx, r13
    rdx = t213;

    // 0x14071c229: add rdx, rax
    rdx = t214;

    // 0x14071c22c: lea rax, [r14 + r13]
    rax = v9254;

    // 0x14071c230: sub rdx, r14
    rdx = v9664;

    // 0x14071c233: mov rsi, r15
    rsi = v9256;

    // 0x14071c236: sub rsi, r14
    rsi = v9682;

    // 0x14071c239: mov r15, qword ptr [rbp - 0x60]
    r15 = v9090;

    // 0x14071c241: add rax, rdx
    rax = v9672;

    // 0x14071c244: sub rsi, rdx
    rsi = v9684;

    // 0x14071c247: mov r10, qword ptr [rbp - 0x40]
    r10 = v9155;

    // 0x14071c24f: add rsi, rax
    rsi = v9698;

    // 0x14071c252: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2673;

    // 0x14071c259: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9233;

    // 0x14071c26e: mov r9, qword ptr [rbp - 0x48]
    r9 = v2807;

    // 0x14071c28c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3501;

    // 0x14071c293: imul rdx, rsi
    rdx = t215;

    // 0x14071c297: add rsi, rcx
    rsi = v9777;

    // 0x14071c29a: add rdx, rcx
    rdx = v9779;

    // 0x14071c2a2: sub rdx, rsi
    rdx = v9791;

    // 0x14071c2a5: add rsi, rax
    rsi = v9758;

    // 0x14071c2b5: mov rsi, r10
    rsi = v9714;

    // 0x14071c2b8: or rsi, r15
    rsi = v9692;

    // 0x14071c2c6: add rax, rdx
    rax = v9849;

    // 0x14071c2d8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2867;

    // 0x14071c2df: or rdx, rdi
    rdx = v9883;

    // 0x14071c2e2: or rdx, r10
    rdx = v9885;

    // 0x14071c2ec: mov r14, r10
    r14 = v9714;

    // 0x14071c2ef: mov rax, qword ptr [rbp - 0x188]
    rax = v3514;

    // 0x14071c2f6: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6983;

    // 0x14071c2fd: sub rax, rcx
    rax = v9912;

    // 0x14071c300: imul rax, rdx
    rax = v9916;

    // 0x14071c304: add rax, rcx
    rax = v9924;

    // 0x14071c315: mov rcx, r11
    rcx = v9306;

    // 0x14071c318: and rdx, r11
    rdx = t216;

    // 0x14071c31b: add rdx, rdx
    rdx = t217;

    // 0x14071c328: add rax, r11
    rax = t218;

    // 0x14071c32b: mov rsi, rax
    rsi = v9968;

    // 0x14071c32e: sub rax, rdx
    rax = t219;

    // 0x14071c331: mov rdx, r11
    rdx = v9306;

    // 0x14071c33e: and rdx, r11
    rdx = t220;

    // 0x14071c341: and rsi, r11
    rsi = t221;

    // 0x14071c344: mov r8, rcx
    r8 = v9949;

    // 0x14071c347: shr r8, 0x27
    r8 = t222;

    // 0x14071c34b: mov r10, rcx
    r10 = v9949;

    // 0x14071c34e: shr r10, 0x26
    r10 = t223;

    // 0x14071c352: and r10d, 0x1c80c6f
    r10 = t224;

    // 0x14071c35c: adc r8d, 0
    r8 = t225;

    // 0x14071c360: and rax, r11
    rax = t226;

    // 0x14071c366: sbb r8d, r10d
    r8 = t227;

    // 0x14071c369: add r8d, 0xe40637
    r8 = t228;

    // 0x14071c370: shl r8, 0x27
    r8 = t229;

    // 0x14071c374: or r8, rax
    r8 = t230;

    // 0x14071c381: imul rax, r8
    rax = t231;

    // 0x14071c38f: imul rsi, r8
    rsi = t232;

    // 0x14071c393: add rsi, rcx
    rsi = t233;

    // 0x14071c396: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2837;

    // 0x14071c39d: or rdi, rcx
    rdi = v10114;

    // 0x14071c3a0: mov rbx, rdi
    rbx = v10116;

    // 0x14071c3a3: or rbx, r15
    rbx = v10123;

    // 0x14071c3a6: mov r10, qword ptr [rbp - 0x30]
    r10 = v8744;

    // 0x14071c3aa: or rbx, r10
    rbx = v10125;

    // 0x14071c3ad: or rbx, r14
    rbx = v10134;

    // 0x14071c3b0: or rbx, qword ptr [rbp - 0x10]
    rbx = v10141;

    // 0x14071c3b4: imul rsi, rbx
    rsi = v10106;

    // 0x14071c3b8: add rsi, rax
    rsi = t234;

    // 0x14071c3c8: mov rax, qword ptr [rbp - 0x190]
    rax = v3579;

    // 0x14071c3dc: mov r9, qword ptr [rbp - 0x198]
    r9 = v3566;

    // 0x14071c44c: mov rax, qword ptr [rbp - 0x20]
    rax = v2897;

    // 0x14071c45d: mov r11d, dword ptr [rbp - 0x78]
    r11 = t235;

    // 0x14071c461: and r11b, byte ptr [rbp - 1]
    r11 = t236;

    // 0x14071c465: and r11b, byte ptr [rbp - 0x70]
    r11 = t237;

    // 0x14071c46d: mov r14, qword ptr [rbp - 0x158]
    r14 = v8134;

    // 0x14071c477: mov r11, rcx
    r11 = v10114;

    // 0x14071c489: or rcx, r12
    rcx = v10366;

    // 0x14071c48c: or rcx, r10
    rcx = v10373;

    // 0x14071c48f: or rcx, rax
    rcx = v10380;

    // 0x14071c492: or rcx, r14
    rcx = v10387;

    // 0x14071c495: mov rax, rcx
    rax = v10394;

    // 0x14071c498: mul rdx
    rax = v10200;

    // 0x14071c49b: imul r9, rcx
    r9 = v10208;

    // 0x14071c49f: add rdx, r9
    rdx = v10408;

    // 0x14071c4cc: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x14071c4f5: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3592;

    // 0x14071c4fc: imul rax, rcx
    rax = t238;

    // 0x14071c500: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9831;

    // 0x14071c50b: add rax, rcx
    rax = v10495;

    // 0x14071c516: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v2805;

    // 0x14071c51d: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3381;

    // 0x14071c527: mov rax, rsi
    rax = v10530;

    // 0x14071c52a: mov r10, qword ptr [rbp - 0x80]
    r10 = v7641;

    // 0x14071c52e: imul rax, r10
    rax = t239;

    // 0x14071c532: add rcx, rax
    rcx = t240;

    // 0x14071c53f: sub rdx, rcx
    rdx = t241;

    // 0x14071c542: mov r8, rcx
    r8 = v10546;

    // 0x14071c545: mov r15, qword ptr [rbp - 0x18]
    r15 = v7684;

    // 0x14071c54d: add rax, rdx
    rax = v10542;

    // 0x14071c550: sub rsi, rax
    rsi = t242;

    // 0x14071c55d: mov r11, qword ptr [rbp - 0x48]
    r11 = v2807;

    // 0x14071c564: sub rcx, r8
    rcx = t243;

    // 0x14071c567: lea rax, [r8 + rdx]
    rax = v10564;

    // 0x14071c56b: sub rcx, rdx
    rcx = v10599;

    // 0x14071c56e: mov r13, qword ptr [rbp - 0x90]
    r13 = v9266;

    // 0x14071c575: or rdi, r13
    rdi = v10116;

    // 0x14071c57c: sub rcx, r13
    rcx = v10609;

    // 0x14071c589: add rdx, rcx
    rdx = t244;

    // 0x14071c58c: add rax, r13
    rax = v10607;

    // 0x14071c58f: mov rcx, rsi
    rcx = v10580;

    // 0x14071c592: sub rcx, r13
    rcx = v10656;

    // 0x14071c595: mov r14, qword ptr [rbp - 0x60]
    r14 = v9090;

    // 0x14071c59d: add rax, rdx
    rax = v10648;

    // 0x14071c5a0: sub rcx, rdx
    rcx = v10658;

    // 0x14071c5a3: mov r13, qword ptr [rbp - 0x40]
    r13 = v9155;

    // 0x14071c5ab: add rcx, rax
    rcx = v10672;

    // 0x14071c5b6: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3605;

    // 0x14071c5bd: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3851;

    // 0x14071c5c4: sub rcx, rax
    rcx = t245;

    // 0x14071c5cb: add rcx, rax
    rcx = v10713;

    // 0x14071c5d6: mov rax, qword ptr [rbp - 0xc8]
    rax = v9892;

    // 0x14071c5dd: imul rax, qword ptr [rbp - 0x1c8]
    rax = v3456;

    // 0x14071c5e5: add rax, qword ptr [rbp - 0x170]
    rax = v10750;

    // 0x14071c602: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3422;

    // 0x14071c61f: add rdx, rcx
    rdx = v10779;

    // 0x14071c634: add rdi, rcx
    rdi = v10803;

    // 0x14071c63b: add rdi, rdx
    rdi = v10793;

    // 0x14071c650: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3618;

    // 0x14071c657: imul rax, rcx
    rax = t246;

    // 0x14071c65f: add rax, rcx
    rax = v10844;

    // 0x14071c66a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3631;

    // 0x14071c671: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8276;

    // 0x14071c678: sub rax, rcx
    rax = v10873;

    // 0x14071c67b: imul rax, rbx
    rax = v10877;

    // 0x14071c67f: add rax, rcx
    rax = v10885;

    // 0x14071c6a1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x14071c6a8: mov rdx, rdi
    rdx = v10919;

    // 0x14071c6c2: imul rsi, r10
    rsi = t247;

    // 0x14071c6c6: mov r8, r10
    r8 = v10540;

    // 0x14071c6c9: add rcx, rsi
    rcx = t248;

    // 0x14071c6d6: sub rsi, rcx
    rsi = t249;

    // 0x14071c6d9: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v3633;

    // 0x14071c6e0: lea rdx, [rsi + rdi]
    rdx = t250;

    // 0x14071c6ec: imul rax, rdi
    rax = t251;

    // 0x14071c6f0: sub rsi, rdx
    rsi = v10969;

    // 0x14071c6f3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7100;

    // 0x14071c6f7: add rdi, rsi
    rdi = t252;

    // 0x14071c6fa: add rax, rsi
    rax = t253;

    // 0x14071c6fd: add rdx, rcx
    rdx = v10959;

    // 0x14071c700: mov rcx, rdi
    rcx = v11006;

    // 0x14071c707: sub rax, rcx
    rax = v11014;

    // 0x14071c70a: add rdx, rcx
    rdx = v11022;

    // 0x14071c717: add rcx, rdx
    rcx = t254;

    // 0x14071c71e: add rcx, rax
    rcx = v11054;

    // 0x14071c733: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3475;

    // 0x14071c74b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7513;

    // 0x14071c752: sub rcx, rsi
    rcx = t255;

    // 0x14071c755: add rsi, rdx
    rsi = t256;

    // 0x14071c758: mov rdi, rsi
    rdi = v11113;

    // 0x14071c75b: sub rdx, rax
    rdx = v11087;

    // 0x14071c76b: add rsi, qword ptr [rbp - 0x88]
    rsi = t257;

    // 0x14071c772: mov r10, qword ptr [rbp - 0x10]
    r10 = v8492;

    // 0x14071c77a: add rsi, rax
    rsi = v11097;

    // 0x14071c787: add rax, rsi
    rax = v11163;

    // 0x14071c791: add rax, rsi
    rax = v11165;

    // 0x14071c7ca: add rax, rdi
    rax = t258;

    // 0x14071c7d1: add rax, rcx
    rax = v11232;

    // 0x14071c7dc: mov rdi, r8
    rdi = v10957;

    // 0x14071c7df: mov rax, r8
    rax = v10957;

    // 0x14071c7ec: imul rdi, rcx
    rdi = t259;

    // 0x14071c7fa: add rcx, rdi
    rcx = t260;

    // 0x14071c801: sub rdi, rcx
    rdi = v11269;

    // 0x14071c80e: add rdx, rdi
    rdx = t261;

    // 0x14071c815: sub rdi, rdx
    rdi = v11287;

    // 0x14071c822: add rsi, rdi
    rsi = t262;

    // 0x14071c82a: sub rdi, rsi
    rdi = v11309;

    // 0x14071c82d: mov r9, rdi
    r9 = v11331;

    // 0x14071c83a: add rdi, r9
    rdi = t263;

    // 0x14071c84b: imul rax, r8
    rax = t264;

    // 0x14071c84f: sub r9, rdi
    r9 = v11339;

    // 0x14071c852: add r9, r8
    r9 = t265;

    // 0x14071c859: add rax, qword ptr [rbp - 0x120]
    rax = t266;

    // 0x14071c860: add rax, rcx
    rax = v11381;

    // 0x14071c863: add rax, rdx
    rax = v11389;

    // 0x14071c866: add rax, rsi
    rax = v11397;

    // 0x14071c869: add rax, rdi
    rax = v11405;

    // 0x14071c86c: add rax, r9
    rax = v11413;

    // 0x14071c879: add rcx, rax
    rcx = t267;

    // 0x14071c87c: add rcx, qword ptr [rbp - 0x58]
    rcx = t268;

    // 0x14071c887: pop rbp
    rbp = v2057;

    // 0x14039409a: mov rsp, r12
    rsp = v10458;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9720;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9853;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9928;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10159;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10507;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10694;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10729;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10754;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10823;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10854;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10889;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11066;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403940aa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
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
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x1404049d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14255c7f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14255c805: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14071ac48: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14071ac5b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14071ac72: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x56;
    *(uint8_t*)0x7fff001fedee = 0x3a;
    *(uint8_t*)0x7fff001feded = 0xb8;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0x66;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x14071ac82: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa92b8c5c3ef0b247;

    // 0x14071ac88: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v2837;

    // 0x14071ac9b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7654d96b4dd11565;

    // 0x14071aca1: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v2867;

    // 0x14071acb4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7654d96b4dd11566;

    // 0x14071acba: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2897;

    // 0x14071acca: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa92b8c5c3ef0b248;

    // 0x14071acd3: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2927;

    // 0x14071ad16: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v2805;

    // 0x14071ad92: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14071ada0: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14071add5: cmp r13, r11
    *(bytes<0>*)<sym> = v3052;

    // 0x14071addb: cmp rdx, r11
    *(bytes<0>*)<sym> = v3094;

    // 0x14071adf8: cmp r10, rdi
    *(bytes<0>*)<sym> = v3149;

    // 0x14071ae0f: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0x46;
    *(uint8_t*)0x7fff001fec8d = 0xab;
    *(uint8_t*)0x7fff001fec8c = 0x88;
    *(uint8_t*)0x7fff001fec8b = 0x23;
    *(uint8_t*)0x7fff001fec8a = 0x10;
    *(uint8_t*)0x7fff001fec89 = 0x18;
    *(uint64_t*)0x7fff001fec88 = v3381;

    // 0x14071ae42: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3422;

    // 0x14071ae51: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t353;
    *(uint8_t*)0x7fff001fee06 = t354;
    *(uint8_t*)0x7fff001fee05 = t355;
    *(uint8_t*)0x7fff001fee04 = t356;
    *(uint8_t*)0x7fff001fee03 = t357;
    *(uint8_t*)0x7fff001fee02 = t358;
    *(uint8_t*)0x7fff001fee01 = t359;
    *(uint64_t*)0x7fff001fee00 = v3435;

    // 0x14071ae6a: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t360;
    *(uint8_t*)0x7fff001fec6e = t361;
    *(uint8_t*)0x7fff001fec6d = t362;
    *(uint8_t*)0x7fff001fec6c = t363;
    *(uint8_t*)0x7fff001fec6b = t364;
    *(uint8_t*)0x7fff001fec6a = t365;
    *(uint8_t*)0x7fff001fec69 = t366;
    *(uint64_t*)0x7fff001fec68 = v3456;

    // 0x14071ae74: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x65;
    *(uint8_t*)0x7fff001fed1e = 0x14;
    *(uint8_t*)0x7fff001fed1d = 0xa5;
    *(uint8_t*)0x7fff001fed1c = 0x37;
    *(uint8_t*)0x7fff001fed1b = 0x57;
    *(uint8_t*)0x7fff001fed1a = 0x29;
    *(uint8_t*)0x7fff001fed19 = 0xdb;
    *(uint64_t*)0x7fff001fed18 = v3475;

    // 0x14071ae7f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t367;
    *(uint8_t*)0x7fff001fedce = t368;
    *(uint8_t*)0x7fff001fedcd = t369;
    *(uint8_t*)0x7fff001fedcc = t370;
    *(uint8_t*)0x7fff001fedcb = t371;
    *(uint8_t*)0x7fff001fedca = t372;
    *(uint8_t*)0x7fff001fedc9 = t373;
    *(uint64_t*)0x7fff001fedc8 = v3488;

    // 0x14071ae87: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t374;
    *(uint8_t*)0x7fff001fed8e = t375;
    *(uint8_t*)0x7fff001fed8d = t376;
    *(uint8_t*)0x7fff001fed8c = t377;
    *(uint8_t*)0x7fff001fed8b = t378;
    *(uint8_t*)0x7fff001fed8a = t379;
    *(uint8_t*)0x7fff001fed89 = t380;
    *(uint64_t*)0x7fff001fed88 = v3501;

    // 0x14071ae92: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x60;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v3514;

    // 0x14071ae9d: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t381;
    *(uint8_t*)0x7fff001fecbe = t382;
    *(uint8_t*)0x7fff001fecbd = t383;
    *(uint8_t*)0x7fff001fecbc = t384;
    *(uint8_t*)0x7fff001fecbb = t385;
    *(uint8_t*)0x7fff001fecba = t386;
    *(uint8_t*)0x7fff001fecb9 = t387;
    *(uint64_t*)0x7fff001fecb8 = v3527;

    // 0x14071aeab: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t388;
    *(uint8_t*)0x7fff001fed36 = t389;
    *(uint8_t*)0x7fff001fed35 = t390;
    *(uint8_t*)0x7fff001fed34 = t391;
    *(uint8_t*)0x7fff001fed33 = t392;
    *(uint8_t*)0x7fff001fed32 = t393;
    *(uint8_t*)0x7fff001fed31 = t394;
    *(uint64_t*)0x7fff001fed30 = v3540;

    // 0x14071aeb9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3553;

    // 0x14071aec7: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3566;

    // 0x14071aed5: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3579;

    // 0x14071aee3: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t395;
    *(uint8_t*)0x7fff001fec96 = t396;
    *(uint8_t*)0x7fff001fec95 = t397;
    *(uint8_t*)0x7fff001fec94 = t398;
    *(uint8_t*)0x7fff001fec93 = t399;
    *(uint8_t*)0x7fff001fec92 = t400;
    *(uint8_t*)0x7fff001fec91 = t401;
    *(uint64_t*)0x7fff001fec90 = v3592;

    // 0x14071aef1: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t402;
    *(uint8_t*)0x7fff001fec7e = t403;
    *(uint8_t*)0x7fff001fec7d = t404;
    *(uint8_t*)0x7fff001fec7c = t405;
    *(uint8_t*)0x7fff001fec7b = t406;
    *(uint8_t*)0x7fff001fec7a = t407;
    *(uint8_t*)0x7fff001fec79 = t408;
    *(uint64_t*)0x7fff001fec78 = v3605;

    // 0x14071aeff: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t409;
    *(uint8_t*)0x7fff001fed26 = t410;
    *(uint8_t*)0x7fff001fed25 = t411;
    *(uint8_t*)0x7fff001fed24 = t412;
    *(uint8_t*)0x7fff001fed23 = t413;
    *(uint8_t*)0x7fff001fed22 = t414;
    *(uint8_t*)0x7fff001fed21 = t415;
    *(uint64_t*)0x7fff001fed20 = v3618;

    // 0x14071af14: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t416;
    *(uint8_t*)0x7fff001fec66 = t417;
    *(uint8_t*)0x7fff001fec65 = t418;
    *(uint8_t*)0x7fff001fec64 = t419;
    *(uint8_t*)0x7fff001fec63 = t420;
    *(uint8_t*)0x7fff001fec62 = t421;
    *(uint8_t*)0x7fff001fec61 = t422;
    *(uint64_t*)0x7fff001fec60 = v3633;

    // 0x14071af25: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0xff;
    *(uint8_t*)0x7fff001ff00e = 0x46;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0x88;
    *(uint8_t*)0x7fff001ff00b = 0x23;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0x18;
    *(uint64_t*)0x7fff001ff008 = v3381;

    // 0x14071af2e: mov ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x14071af30: and ecx, edi
    *(bytes<0>*)<sym> = t424;

    // 0x14071af32: lea eax, [rdx + 0x70]
    *(bytes<0>*)<sym> = t425;

    // 0x14071af35: and eax, edi
    *(bytes<0>*)<sym> = t426;

    // 0x14071af3d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t427;
    *(uint8_t*)0x7fff001fed86 = t428;
    *(uint8_t*)0x7fff001fed85 = t429;
    *(uint8_t*)0x7fff001fed84 = t430;
    *(uint8_t*)0x7fff001fed83 = t431;
    *(uint8_t*)0x7fff001fed82 = t432;
    *(uint8_t*)0x7fff001fed81 = t433;
    *(uint64_t*)0x7fff001fed80 = v3631;

    // 0x14071af48: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t434;
    *(uint8_t*)0x7fff001fedfe = t435;
    *(uint8_t*)0x7fff001fedfd = t436;
    *(uint8_t*)0x7fff001fedfc = t437;
    *(uint8_t*)0x7fff001fedfb = t438;
    *(uint8_t*)0x7fff001fedfa = t439;
    *(uint8_t*)0x7fff001fedf9 = t440;
    *(uint64_t*)0x7fff001fedf8 = v3698;

    // 0x14071af4c: mov edx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x14071af4e: and edx, edi
    *(bytes<0>*)<sym> = t442;

    // 0x14071af50: cmp eax, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x14071af52: mov ecx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x14071af54: adc ecx, 0
    *(bytes<0>*)<sym> = t444;

    // 0x14071af60: and esi, edi
    *(bytes<0>*)<sym> = t445;

    // 0x14071af69: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t446;
    *(uint8_t*)0x7fff001fed96 = t447;
    *(uint8_t*)0x7fff001fed95 = t448;
    *(uint8_t*)0x7fff001fed94 = t449;
    *(uint8_t*)0x7fff001fed93 = t450;
    *(uint8_t*)0x7fff001fed92 = t451;
    *(uint8_t*)0x7fff001fed91 = t452;
    *(uint64_t*)0x7fff001fed90 = v3773;

    // 0x14071af70: cmp esi, edx
    *(bytes<0>*)<sym> = t453;

    // 0x14071af75: movzx ecx, cl
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x14071afbc: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x14071afd7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3934;

    // 0x14071afdb: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14071b0c0: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x14071b103: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf5cb1679a994bb6f;

    // 0x14071b10e: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x14071b116: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4331;

    // 0x14071b1ef: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3851;

    // 0x14071b200: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x14071b240: cmp r12, rax
    *(bytes<0>*)<sym> = 0xaf8339425c244c8c;

    // 0x14071b24b: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x14071b253: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14071b25b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4721;

    // 0x14071b279: cmp r11d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14071b28d: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14071b336: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4859;

    // 0x14071b398: mov dword ptr [rbp - 0xe4], edx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x14071b3db: cmp r12, rax
    *(bytes<0>*)<sym> = 0x610f6f0a7adca889;

    // 0x14071b3e6: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14071b3ef: mov dword ptr [rbp - 0x90], r13d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14071b4c2: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x14071b505: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6bc96d7b776547ba;

    // 0x14071b510: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14071b51a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5541;

    // 0x14071b520: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5559;

    // 0x14071b54a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5604;

    // 0x14071b56b: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5649;

    // 0x14071b57c: lea r11d, [rax + 0x78]
    *(bytes<0>*)<sym> = t456;

    // 0x14071b585: and r11d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x14071b58a: cmp r11d, 0x78
    *(bytes<0>*)<sym> = t458;

    // 0x14071b595: add edi, eax
    *(bytes<0>*)<sym> = t459;

    // 0x14071b5a1: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t460;

    // 0x14071b5b2: movzx eax, al
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x14071b64b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbcf81beaf0252fb7;

    // 0x14071b652: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14071b697: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb464473619ff9ba8;

    // 0x14071b6e2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5562f8ad87f0b0ab;

    // 0x14071b6ed: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x14071b7f2: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6209;

    // 0x14071b83b: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v6459;

    // 0x14071b843: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6474;

    // 0x14071b84b: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6489;

    // 0x14071b856: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6504;

    // 0x14071b861: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6519;

    // 0x14071b86c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6534;

    // 0x14071b879: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v6549;

    // 0x14071b892: imul ecx, dword ptr [rbp - 0x110], 0xf67589e9
    *(bytes<0>*)<sym> = t463;

    // 0x14071b89c: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t464;
    *(uint8_t*)0x7fff001fed9a = t465;
    *(uint8_t*)0x7fff001fed99 = t466;
    *(uint32_t*)0x7fff001fed98 = v6595;

    // 0x14071b8aa: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14071b8b0: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14071b9d6: movzx r13d, byte ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t467;

    // 0x14071b9e1: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6983;

    // 0x14071b9ec: add eax, 0x10
    *(bytes<0>*)<sym> = t468;

    // 0x14071b9f1: cmp eax, 0x10
    *(bytes<0>*)<sym> = t469;

    // 0x14071b9fb: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14071b9fe: mov edx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x14071ba05: shl esi, 0x1e
    *(bytes<0>*)<sym> = t471;

    // 0x14071ba08: add esi, eax
    *(bytes<0>*)<sym> = t472;

    // 0x14071ba0a: add esi, 0x10
    *(bytes<0>*)<sym> = t473;

    // 0x14071ba0d: test edx, edx
    *(bytes<0>*)<sym> = v7034;

    // 0x14071ba14: movzx eax, cl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x14071ba1e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t476;
    *(uint8_t*)0x7fff001fedfe = t477;
    *(uint8_t*)0x7fff001fedfd = t478;
    *(uint8_t*)0x7fff001fedfc = t479;
    *(uint8_t*)0x7fff001fedfb = t480;
    *(uint8_t*)0x7fff001fedfa = t481;
    *(uint8_t*)0x7fff001fedf9 = t482;
    *(uint64_t*)0x7fff001fedf8 = v7100;

    // 0x14071ba83: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x6a;
    *(uint8_t*)0x7fff001fed06 = 0xac;
    *(uint8_t*)0x7fff001fed05 = 0x20;
    *(uint8_t*)0x7fff001fed04 = 0x1e;
    *(uint8_t*)0x7fff001fed03 = 0x16;
    *(uint8_t*)0x7fff001fed02 = 0xca;
    *(uint8_t*)0x7fff001fed01 = 0x4d;
    *(uint64_t*)0x7fff001fed00 = v7200;

    // 0x14071baba: mov ecx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x14071baec: mov ecx, esi
    *(bytes<0>*)<sym> = t484;

    // 0x14071bb1a: mov ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x14071bb53: mov ecx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x14071bb81: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7498;

    // 0x14071bb8b: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t487;
    *(uint8_t*)0x7fff001fed9e = t488;
    *(uint8_t*)0x7fff001fed9d = t489;
    *(uint8_t*)0x7fff001fed9c = t490;
    *(uint8_t*)0x7fff001fed9b = t491;
    *(uint8_t*)0x7fff001fed9a = t492;
    *(uint8_t*)0x7fff001fed99 = t493;
    *(uint64_t*)0x7fff001fed98 = v7513;

    // 0x14071bbca: mov ecx, esi
    *(bytes<0>*)<sym> = t494;

    // 0x14071bbe3: cmp r11, rax
    *(bytes<0>*)<sym> = t495;

    // 0x14071bbfd: and eax, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x14071bbff: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t497;
    *(uint8_t*)0x7fff001fedb6 = t498;
    *(uint8_t*)0x7fff001fedb5 = t499;
    *(uint8_t*)0x7fff001fedb4 = t500;
    *(uint8_t*)0x7fff001fedb3 = t501;
    *(uint8_t*)0x7fff001fedb2 = t502;
    *(uint8_t*)0x7fff001fedb1 = t503;
    *(uint64_t*)0x7fff001fedb0 = v7641;

    // 0x14071bc0f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xe4;

    // 0x14071bc1d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7684;

    // 0x14071bc5e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14071bc61: adc r14d, edx
    *(bytes<0>*)<sym> = t504;

    // 0x14071bc96: mov ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x14071bcc5: mov ecx, esi
    *(bytes<0>*)<sym> = t506;

    // 0x14071bcd4: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t507;
    *(uint8_t*)0x7fff001fee06 = t508;
    *(uint8_t*)0x7fff001fee05 = t509;
    *(uint8_t*)0x7fff001fee04 = t510;
    *(uint8_t*)0x7fff001fee03 = t511;
    *(uint8_t*)0x7fff001fee02 = t512;
    *(uint8_t*)0x7fff001fee01 = t513;
    *(uint64_t*)0x7fff001fee00 = v7918;

    // 0x14071bcde: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t514;
    *(uint8_t*)0x7fff001fedae = t515;
    *(uint8_t*)0x7fff001fedad = t516;
    *(uint8_t*)0x7fff001fedac = t517;
    *(uint8_t*)0x7fff001fedab = t518;
    *(uint8_t*)0x7fff001fedaa = t519;
    *(uint8_t*)0x7fff001feda9 = t520;
    *(uint64_t*)0x7fff001feda8 = v7939;

    // 0x14071bd0b: mov ecx, esi
    *(bytes<0>*)<sym> = t521;

    // 0x14071bd31: cmp r15, rax
    *(bytes<0>*)<sym> = t522;

    // 0x14071bd38: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t523;
    *(uint8_t*)0x7fff001fee2f = t523;

    // 0x14071bd5f: mov ecx, esi
    *(bytes<0>*)<sym> = t524;

    // 0x14071bd7a: cmp r11, rax
    *(bytes<0>*)<sym> = t525;

    // 0x14071bd83: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8134;

    // 0x14071bdaa: mov ecx, esi
    *(bytes<0>*)<sym> = t526;

    // 0x14071bdb9: mov r10d, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x14071bdcf: cmp r9, rax
    *(bytes<0>*)<sym> = t528;

    // 0x14071bdda: mov qword ptr [rax + r11], r12
    *(uint64_t*)0x7fff001fede0 = v7742;

    // 0x14071bdee: mov dword ptr [rbp - 0x78], r8d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t529;

    // 0x14071be2f: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001fede7 = t530;
    *(uint8_t*)0x7fff001fede6 = t531;
    *(uint8_t*)0x7fff001fede5 = t532;
    *(uint8_t*)0x7fff001fede4 = t533;
    *(uint8_t*)0x7fff001fede3 = t534;
    *(uint8_t*)0x7fff001fede2 = t535;
    *(uint8_t*)0x7fff001fede1 = t536;
    *(uint64_t*)0x7fff001fede0 = v6981;

    // 0x14071bebf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8492;

    // 0x14071bedb: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8276;

    // 0x14071bf1b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf75dc65f0b2e6876;

    // 0x14071bf29: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001fede7 = t537;
    *(uint8_t*)0x7fff001fede6 = t538;
    *(uint8_t*)0x7fff001fede5 = t539;
    *(uint8_t*)0x7fff001fede4 = t540;
    *(uint8_t*)0x7fff001fede3 = t541;
    *(uint8_t*)0x7fff001fede2 = t542;
    *(uint8_t*)0x7fff001fede1 = t543;
    *(uint64_t*)0x7fff001fede0 = v8622;

    // 0x14071bf67: mov qword ptr [rdx + r11], rcx
    *(uint8_t*)0x7fff001fede7 = 0x6a;
    *(uint8_t*)0x7fff001fede6 = 0xac;
    *(uint8_t*)0x7fff001fede5 = 0x20;
    *(uint8_t*)0x7fff001fede4 = 0x1e;
    *(uint8_t*)0x7fff001fede3 = 0x16;
    *(uint8_t*)0x7fff001fede2 = 0xca;
    *(uint8_t*)0x7fff001fede1 = 0x4d;
    *(uint64_t*)0x7fff001fede0 = v8683;

    // 0x14071bf97: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8744;

    // 0x14071c0be: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9090;

    // 0x14071c0d7: mov dword ptr [rbp - 0x24], edi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x14071c0e4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9155;

    // 0x14071c120: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t544;
    *(uint8_t*)0x7fff001fedde = t545;
    *(uint8_t*)0x7fff001feddd = t546;
    *(uint8_t*)0x7fff001feddc = t547;
    *(uint8_t*)0x7fff001feddb = t548;
    *(uint8_t*)0x7fff001fedda = t549;
    *(uint8_t*)0x7fff001fedd9 = t550;
    *(uint64_t*)0x7fff001fedd8 = v9233;

    // 0x14071c139: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9266;

    // 0x14071c144: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9284;

    // 0x14071c153: mov eax, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x14071c156: and eax, 0x8718ed5
    *(bytes<0>*)<sym> = t552;

    // 0x14071c15b: add eax, eax
    *(bytes<0>*)<sym> = t553;

    // 0x14071c162: lea ebx, [r11 + rdi]
    *(bytes<0>*)<sym> = t554;

    // 0x14071c16b: and ebx, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x14071c16d: neg eax
    *(bytes<0>*)<sym> = t556;

    // 0x14071c16f: lea edx, [r11 + rax]
    *(bytes<0>*)<sym> = t557;

    // 0x14071c173: add edx, 0x28718ed5
    *(bytes<0>*)<sym> = t558;

    // 0x14071c179: and edx, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x14071c189: and r8d, 0x1e7fdae9
    *(bytes<0>*)<sym> = t560;

    // 0x14071c192: cmp ebx, edi
    *(bytes<0>*)<sym> = t561;

    // 0x14071c19a: cmp edx, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x14071c1a0: add r9d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x14071c1a8: lea r10d, [r9 + rbx]
    *(bytes<0>*)<sym> = t564;

    // 0x14071c1af: and eax, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x14071c1b1: sub r10d, r8d
    *(bytes<0>*)<sym> = t566;

    // 0x14071c1b4: sub r10d, edi
    *(bytes<0>*)<sym> = t567;

    // 0x14071c1b7: and ecx, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x14071c1d3: cmp eax, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x14071c1d8: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t570;

    // 0x14071c1e9: cmp ecx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x14071c1ee: add r8d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x14071c1f1: neg r8d
    *(bytes<0>*)<sym> = t573;

    // 0x14071c1f4: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t574;

    // 0x14071c21e: movzx eax, sil
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x14071c25d: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t577;
    *(uint8_t*)0x7fff001fee46 = t578;
    *(uint8_t*)0x7fff001fee45 = t579;
    *(uint8_t*)0x7fff001fee44 = t580;
    *(uint8_t*)0x7fff001fee43 = t581;
    *(uint8_t*)0x7fff001fee42 = t582;
    *(uint8_t*)0x7fff001fee41 = t583;
    *(uint64_t*)0x7fff001fee40 = v9730;

    // 0x14071c260: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t584;
    *(uint8_t*)0x7fff001fee4e = t585;
    *(uint8_t*)0x7fff001fee4d = t586;
    *(uint8_t*)0x7fff001fee4c = t587;
    *(uint8_t*)0x7fff001fee4b = t588;
    *(uint8_t*)0x7fff001fee4a = t589;
    *(uint8_t*)0x7fff001fee49 = t590;
    *(uint64_t*)0x7fff001fee48 = v9720;

    // 0x14071c2bb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9831;

    // 0x14071c2c9: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9853;

    // 0x14071c2e5: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9892;

    // 0x14071c307: mov qword ptr [r8 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9928;

    // 0x14071c352: and r10d, 0x1c80c6f
    *(bytes<0>*)<sym> = t591;

    // 0x14071c359: cmp rsi, rdx
    *(bytes<0>*)<sym> = t592;

    // 0x14071c35c: adc r8d, 0
    *(bytes<0>*)<sym> = t593;

    // 0x14071c363: cmp rsi, rax
    *(bytes<0>*)<sym> = t594;

    // 0x14071c366: sbb r8d, r10d
    *(bytes<0>*)<sym> = t595;

    // 0x14071c369: add r8d, 0xe40637
    *(bytes<0>*)<sym> = t596;

    // 0x14071c45d: mov r11d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t529;

    // 0x14071c4d3: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t597;
    *(uint8_t*)0x7fff001feece = t598;
    *(uint8_t*)0x7fff001feecd = t599;
    *(uint8_t*)0x7fff001feecc = t600;
    *(uint8_t*)0x7fff001feecb = t601;
    *(uint8_t*)0x7fff001feeca = t602;
    *(uint8_t*)0x7fff001feec9 = t603;
    *(uint64_t*)0x7fff001feec8 = v10159;

    // 0x14071c4db: mov qword ptr [r12 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v10440;

    // 0x14071c4e3: mov qword ptr [r12 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v10450;

    // 0x14071c50e: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t604;
    *(uint8_t*)0x7fff001fef2e = t605;
    *(uint8_t*)0x7fff001fef2d = t606;
    *(uint8_t*)0x7fff001fef2c = t607;
    *(uint8_t*)0x7fff001fef2b = t608;
    *(uint8_t*)0x7fff001fef2a = t609;
    *(uint8_t*)0x7fff001fef29 = t610;
    *(uint64_t*)0x7fff001fef28 = v10507;

    // 0x14071c5ae: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t611;
    *(uint8_t*)0x7fff001fef36 = t612;
    *(uint8_t*)0x7fff001fef35 = t613;
    *(uint8_t*)0x7fff001fef34 = t614;
    *(uint8_t*)0x7fff001fef33 = t615;
    *(uint8_t*)0x7fff001fef32 = t616;
    *(uint8_t*)0x7fff001fef31 = t617;
    *(uint64_t*)0x7fff001fef30 = v10694;

    // 0x14071c5ce: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t618;
    *(uint8_t*)0x7fff001fef3e = t619;
    *(uint8_t*)0x7fff001fef3d = t620;
    *(uint8_t*)0x7fff001fef3c = t621;
    *(uint8_t*)0x7fff001fef3b = t622;
    *(uint8_t*)0x7fff001fef3a = t623;
    *(uint8_t*)0x7fff001fef39 = t624;
    *(uint64_t*)0x7fff001fef38 = v10729;

    // 0x14071c5ec: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t625;
    *(uint8_t*)0x7fff001fef66 = t626;
    *(uint8_t*)0x7fff001fef65 = t627;
    *(uint8_t*)0x7fff001fef64 = t628;
    *(uint8_t*)0x7fff001fef63 = t629;
    *(uint8_t*)0x7fff001fef62 = t630;
    *(uint8_t*)0x7fff001fef61 = t631;
    *(uint64_t*)0x7fff001fef60 = v10754;

    // 0x14071c63e: mov qword ptr [r12 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10823;

    // 0x14071c662: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t632;
    *(uint8_t*)0x7fff001fef96 = t633;
    *(uint8_t*)0x7fff001fef95 = t634;
    *(uint8_t*)0x7fff001fef94 = t635;
    *(uint8_t*)0x7fff001fef93 = t636;
    *(uint8_t*)0x7fff001fef92 = t637;
    *(uint8_t*)0x7fff001fef91 = t638;
    *(uint64_t*)0x7fff001fef90 = v10854;

    // 0x14071c682: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t639;
    *(uint8_t*)0x7fff001fef9e = t640;
    *(uint8_t*)0x7fff001fef9d = t641;
    *(uint8_t*)0x7fff001fef9c = t642;
    *(uint8_t*)0x7fff001fef9b = t643;
    *(uint8_t*)0x7fff001fef9a = t644;
    *(uint8_t*)0x7fff001fef99 = t645;
    *(uint64_t*)0x7fff001fef98 = v10889;

    // 0x14071c721: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t646;
    *(uint8_t*)0x7fff001fefb6 = t647;
    *(uint8_t*)0x7fff001fefb5 = t648;
    *(uint8_t*)0x7fff001fefb4 = t649;
    *(uint8_t*)0x7fff001fefb3 = t650;
    *(uint8_t*)0x7fff001fefb2 = t651;
    *(uint8_t*)0x7fff001fefb1 = t652;
    *(uint64_t*)0x7fff001fefb0 = v11066;

    // 0x14071c794: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xef;
    *(uint8_t*)0x7fff001fefde = 0x65;
    *(uint8_t*)0x7fff001fefdd = 0xe6;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0x17;
    *(uint8_t*)0x7fff001fefda = 0x57;
    *(uint8_t*)0x7fff001fefd9 = 0x2c;
    *(uint64_t*)0x7fff001fefd8 = v11185;

    // 0x14071c7a6: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xeb;
    *(uint8_t*)0x7fff001fefe6 = 0x26;
    *(uint8_t*)0x7fff001fefe5 = 0x51;
    *(uint8_t*)0x7fff001fefe4 = 0x1e;
    *(uint8_t*)0x7fff001fefe3 = 0xf2;
    *(uint8_t*)0x7fff001fefe2 = 0x60;
    *(uint8_t*)0x7fff001fefe1 = 0x21;
    *(uint64_t*)0x7fff001fefe0 = v11204;

    // 0x14071c7b8: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x7;
    *(uint8_t*)0x7fff001fefee = 0x19;
    *(uint8_t*)0x7fff001fefed = 0xad;
    *(uint8_t*)0x7fff001fefec = 0xbf;
    *(uint8_t*)0x7fff001fefeb = 0x73;
    *(uint8_t*)0x7fff001fefea = 0x9b;
    *(uint8_t*)0x7fff001fefe9 = 0x7b;
    *(uint64_t*)0x7fff001fefe8 = v11217;

    // 0x14071c7d4: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v11244;

    // 0x14039409d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1403940a2;

    // 0x1403940aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1403940ae;

    // 0xff46ab88231018fb: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t660;
    *(uint8_t*)0xff46ab88231018fb = t660;

    // 0xff46ab88231018fd: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t661;
    *(uint8_t*)0xff46ab88231018fb = t661;

    // 0xff46ab88231018ff: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t662;
    *(uint8_t*)0xff46ab88231018fb = t662;

    // 0xff46ab8823101901: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t663;
    *(uint8_t*)0xff46ab88231018fb = t663;

    // 0xff46ab8823101903: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t664;
    *(uint8_t*)0xff46ab88231018fb = t664;

    // 0xff46ab8823101905: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t665;
    *(uint8_t*)0xff46ab88231018fb = t665;

    // 0xff46ab8823101907: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t666;
    *(uint8_t*)0xff46ab88231018fb = t666;

    // 0xff46ab8823101909: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t667;
    *(uint8_t*)0xff46ab88231018fb = t667;

    // 0xff46ab882310190b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t668;
    *(uint8_t*)0xff46ab88231018fb = t668;

    // 0xff46ab882310190d: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t669;
    *(uint8_t*)0xff46ab88231018fb = t669;

    // 0xff46ab882310190f: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t670;
    *(uint8_t*)0xff46ab88231018fb = t670;

    // 0xff46ab8823101911: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t671;
    *(uint8_t*)0xff46ab88231018fb = t671;

    // 0xff46ab8823101913: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t672;
    *(uint8_t*)0xff46ab88231018fb = t672;

    // 0xff46ab8823101915: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t673;
    *(uint8_t*)0xff46ab88231018fb = t673;

    // 0xff46ab8823101917: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t674;
    *(uint8_t*)0xff46ab88231018fb = t674;

    // 0xff46ab8823101919: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t675;
    *(uint8_t*)0xff46ab88231018fb = t675;

    // 0xff46ab882310191b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t676;
    *(uint8_t*)0xff46ab88231018fb = t676;

    // 0xff46ab882310191d: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t677;
    *(uint8_t*)0xff46ab88231018fb = t677;

    // 0xff46ab882310191f: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t678;
    *(uint8_t*)0xff46ab88231018fb = t678;

    // 0xff46ab8823101921: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t679;
    *(uint8_t*)0xff46ab88231018fb = t679;

    // 0xff46ab8823101923: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t680;
    *(uint8_t*)0xff46ab88231018fb = t680;

    // 0xff46ab8823101925: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t681;
    *(uint8_t*)0xff46ab88231018fb = t681;

    // 0xff46ab8823101927: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t682;
    *(uint8_t*)0xff46ab88231018fb = t682;

    // 0xff46ab8823101929: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t683;
    *(uint8_t*)0xff46ab88231018fb = t683;

    // 0xff46ab882310192b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t684;
    *(uint8_t*)0xff46ab88231018fb = t684;

    // 0xff46ab882310192d: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t685;
    *(uint8_t*)0xff46ab88231018fb = t685;

    // 0xff46ab882310192f: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t686;
    *(uint8_t*)0xff46ab88231018fb = t686;

    // 0xff46ab8823101931: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t687;
    *(uint8_t*)0xff46ab88231018fb = t687;

    // 0xff46ab8823101933: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t688;
    *(uint8_t*)0xff46ab88231018fb = t688;

    // 0xff46ab8823101935: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t689;
    *(uint8_t*)0xff46ab88231018fb = t689;

    // 0xff46ab8823101937: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t690;
    *(uint8_t*)0xff46ab88231018fb = t690;

    // 0xff46ab8823101939: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t691;
    *(uint8_t*)0xff46ab88231018fb = t691;

    // 0xff46ab882310193b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t692;
    *(uint8_t*)0xff46ab88231018fb = t692;

    // 0xff46ab882310193d: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t693;
    *(uint8_t*)0xff46ab88231018fb = t693;

    // 0xff46ab882310193f: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t694;
    *(uint8_t*)0xff46ab88231018fb = t694;

    // 0xff46ab8823101941: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t695;
    *(uint8_t*)0xff46ab88231018fb = t695;

    // 0xff46ab8823101943: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t696;
    *(uint8_t*)0xff46ab88231018fb = t696;

    // 0xff46ab8823101945: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t697;
    *(uint8_t*)0xff46ab88231018fb = t697;

    // 0xff46ab8823101947: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t698;
    *(uint8_t*)0xff46ab88231018fb = t698;

    // 0xff46ab8823101949: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t699;
    *(uint8_t*)0xff46ab88231018fb = t699;

    // 0xff46ab882310194b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t700;
    *(uint8_t*)0xff46ab88231018fb = t700;
```
