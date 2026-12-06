# Devirtualized pseudocode — chain driver_1403e85e3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e85e3` |
| seed | `0xd8f434690a527698` |
| insns_emulated | `4000` |
| expected_insns | `1808` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2989181089e8902c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1686 |
| raw mem_writes | 5631 |
| stmts after lifting | 7317 |
| constant-only writes before fold | 6232 |
| constant-only writes after fold  | 6232 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 5510 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x2989181089e87f88
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2989181089e8902e
```

## CSE common sub-expressions

```
    t1 = (v3836 ^ v3834)
    t2 = (v3838 * v3834)
    t3 = (v3849 >> 0x3c)
    t4 = (v3858 >> 0x20)
    t5 = (v3860 >> (zext<64>(extract<7:0>(v3851)) & 0x3f))
    t6 = (v3867 ^ v3845)
    t7 = (v3884 * v3834)
    t8 = (v3897 ^ v3895)
    t9 = (v3901 * v3895)
   t10 = (v3912 >> 0x3c)
   t11 = (v3921 >> 0x20)
   t12 = (v3923 >> (zext<64>(extract<7:0>(v3914)) & 0x3f))
   t13 = (v3930 ^ v3908)
   t14 = (v3937 * v3895)
   t15 = (v3944 ^ v3891)
   t16 = (v3957 ^ v3948)
   t17 = (v3968 ^ v3966)
   t18 = (v3981 * v3966)
   t19 = (v3992 >> 0x3c)
   t20 = (v4001 >> 0x20)
   t21 = (v4003 >> (zext<64>(extract<7:0>(v3994)) & 0x3f))
   t22 = (v4010 ^ v3988)
   t23 = (v4017 * v3966)
   t24 = (v4024 ^ v3955)
   t25 = (v4046 ^ v4028)
   t26 = (v4048 | v3959)
   t27 = concat(0x0, ((v4067 == 1) ? 0x1 : 0x0))
   t28 = (v4073 ^ v4071)
   t29 = (v4075 * v4071)
   t30 = (v4086 >> 0x3c)
   t31 = (v4095 >> 0x20)
   t32 = (v4097 >> (zext<64>(extract<7:0>(v4088)) & 0x3f))
   t33 = (v4104 ^ v4082)
   t34 = (v4111 * v4071)
   t35 = (v4118 ^ v3955)
   t36 = concat(0x0, ((v4137 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4143)
   t38 = (v3876 * v4619)
   t39 = (v4591 + v4626)
   t40 = (v4686 * v4630)
   t41 = (v4725 + v4733)
   t42 = (v5448 & v5444)
   t43 = (v5479 & v5444)
   t44 = (v5446 >> 0x27)
   t45 = zext<?>(v5503)
   t46 = zext<?>(v5506)
   t47 = (v5507 << 0x27)
   t48 = (v5515 | v5481)
   t49 = (v5529 - v5522)
   t50 = (v5522 - v5539)
   t51 = (v5531 * v4619)
   t52 = (v5549 + v5541)
   t53 = concat(extract<63:8>(v5541), 0x0)
   t54 = (v6236 * v6264)
   t55 = (v6256 + v6266)
   t56 = (v6398 * v6264)
   t57 = (v6420 + v6406)
   t58 = (v6832 + 0x20)
   t59 = (v6834 & v6453)
   t60 = zext<?>(v6857)
   t61 = (v6858 << 0x27)
   t62 = (v6866 | v6842)
   t63 = (v6873 - v6527)
   t64 = (v6920 * v4144)
   t65 = (v6928 + v6912)
   t66 = (v7258 ^ v7254)
   t67 = (v7260 * v7254)
   t68 = (v7271 >> 0x3c)
   t69 = (v7280 >> 0x20)
   t70 = (v7282 >> (zext<64>(extract<7:0>(v7273)) & 0x3f))
   t71 = (v7289 ^ v7267)
   t72 = (v7304 * v7254)
   t73 = (v7317 ^ v7315)
   t74 = (v7319 * v7315)
   t75 = (v7330 >> 0x3c)
   t76 = (v7339 >> 0x20)
   t77 = (v7341 >> (zext<64>(extract<7:0>(v7332)) & 0x3f))
   t78 = (v7348 ^ v7326)
   t79 = (v7355 * v7315)
   t80 = (v7311 ^ v7362)
   t81 = (v7373 + v7366)
   t82 = (v7385 ^ v7383)
   t83 = (v7387 * v7383)
   t84 = (v7398 >> 0x3c)
   t85 = (v7407 >> 0x20)
   t86 = (v7409 >> (zext<64>(extract<7:0>(v7400)) & 0x3f))
   t87 = (v7416 ^ v7394)
   t88 = (v7423 * v7383)
   t89 = (v7430 ^ v7362)
   t90 = (v7443 ^ v7441)
   t91 = (v7445 * v7441)
   t92 = (v7456 >> 0x3c)
   t93 = (v7465 >> 0x20)
   t94 = (v7467 >> (zext<64>(extract<7:0>(v7458)) & 0x3f))
   t95 = (v7481 ^ v7434)
   t96 = (v7474 ^ v7452)
   t97 = (v7490 * v7441)
   t98 = (v7497 ^ v7362)
   t99 = (v7508 ^ v7501)
  t100 = (v7510 | v7483)
  t101 = concat(0x0, ((v7529 == 1) ? 0x1 : 0x0))
  t102 = (v7535 ^ v7533)
  t103 = (v7537 * v7533)
  t104 = (v7548 >> 0x3c)
  t105 = (v7557 >> 0x20)
  t106 = (v7559 >> (zext<64>(extract<7:0>(v7550)) & 0x3f))
  t107 = (v7566 ^ v7544)
  t108 = (v7573 * v7533)
  t109 = (v7580 ^ v7362)
  t110 = concat(0x0, ((v7606 == 1) ? 0x1 : 0x0))
  t111 = (v7616 ^ v7612)
  t112 = (v7618 * v7612)
  t113 = (v7629 >> 0x3c)
  t114 = (v7638 >> 0x20)
  t115 = (v7640 >> (zext<64>(extract<7:0>(v7631)) & 0x3f))
  t116 = zext<?>(v7654)
  t117 = (v7647 ^ v7625)
  t118 = (v7675 * v7612)
  t119 = (v7688 ^ v7686)
  t120 = (v7690 * v7686)
  t121 = (v7701 >> 0x3c)
  t122 = (v7710 >> 0x20)
  t123 = (v7712 >> (zext<64>(extract<7:0>(v7703)) & 0x3f))
  t124 = (v7719 ^ v7697)
  t125 = (v7726 * v7686)
  t126 = (v7682 ^ v7733)
  t127 = (v7746 ^ v7744)
  t128 = (v7748 * v7744)
  t129 = (v7759 >> 0x3c)
  t130 = (v7768 >> 0x20)
  t131 = (v7770 >> (zext<64>(extract<7:0>(v7761)) & 0x3f))
  t132 = (v7784 ^ v7737)
  t133 = (v7777 ^ v7755)
  t134 = (v7793 * v7744)
  t135 = (v7800 ^ v7733)
  t136 = (v7811 ^ v7804)
  t137 = (v7375 * v7662)
  t138 = (v7846 - v7820)
  t139 = (v7813 | v7786)
  t140 = concat(extract<63:8>(v7862), ((v7867 == 1) ? 0x1 : 0x0))
  t141 = (v7873 ^ v7871)
  t142 = (v7875 * v7871)
  t143 = (v7886 >> 0x3c)
  t144 = (v7895 >> 0x20)
  t145 = (v7897 >> (zext<64>(extract<7:0>(v7888)) & 0x3f))
  t146 = (v7904 ^ v7882)
  t147 = (v7911 * v7871)
  t148 = concat(extract<63:8>(v7862), 0x0)
  t149 = (v7918 ^ v7733)
  t150 = concat(0x0, ((v7944 == 1) ? 0x1 : 0x0))
  t151 = (v7974 ^ v7972)
  t152 = (v7976 * v7972)
  t153 = (v7987 >> 0x3c)
  t154 = (v7996 >> 0x20)
  t155 = (v7998 >> (zext<64>(extract<7:0>(v7989)) & 0x3f))
  t156 = (v8005 ^ v7983)
  t157 = (v8012 * v7972)
  t158 = (v8019 ^ v7733)
  t159 = (v8049 - v8041)
  t160 = (v8059 + v8051)
  t161 = (v7848 - v8073)
  t162 = (v8711 - v8073)
  t163 = (v8729 + v8721)
  t164 = (v9288 ^ v9284)
  t165 = (v9290 * v9284)
  t166 = (v9301 >> 0x3c)
  t167 = (v9310 >> 0x20)
  t168 = (v9312 >> (zext<64>(extract<7:0>(v9303)) & 0x3f))
  t169 = (v9319 ^ v9297)
  t170 = (v9355 * v9284)
  t171 = (v9362 ^ v3955)
  t172 = (v9366 - v8073)
  t173 = (v9460 + v9452)
  t174 = (v8073 + v3604)
  t175 = (v9502 + v9494)
  t176 = (v9546 - v9548)
  t177 = (v9286 - v9621)
  t178 = (v9662 + v9638)
  t179 = (v9990 * v9992)
  t180 = (v10022 * v10020)
  t181 = (v10024 + v9994)
  t182 = (v10016 * v9988)
  t183 = (v10040 * v9992)
  t184 = (v10056 + v10036)
  t185 = (v10060 + v10042)
  t186 = (v10076 * v10020)
  t187 = (v10078 + v10102)
  t188 = (v10088 + v10102)
  t189 = (v11443 + v8023)
  t190 = (v11453 * v7655)
  t191 = (v11455 + v11459)
  t192 = (v11480 - v11435)
  t193 = (v11482 + v11419)
  t194 = (v11512 + v11504)
  t195 = (v11543 - v11435)
  t196 = (v11564 + v11419)
  t197 = (v11614 + v11459)
  t198 = (v11718 ^ v11716)
  t199 = (v11722 * v11716)
  t200 = (v11733 >> 0x3c)
  t201 = (v11742 >> 0x20)
  t202 = (v11744 >> (zext<64>(extract<7:0>(v11735)) & 0x3f))
  t203 = (v11751 ^ v11729)
  t204 = (v11758 * v11716)
  t205 = (v11720 ^ v11769)
  t206 = (v11771 * v11769)
  t207 = (v11784 >> 0x3c)
  t208 = (v11778 >> 0x20)
  t209 = (v11793 >> (zext<64>(extract<7:0>(v11786)) & 0x3f))
  t210 = (v11800 ^ v11782)
  t211 = (v11807 * v11769)
  t212 = (v11814 ^ v11765)
  t213 = (v11825 ^ v11818)
  t214 = (v11827 * v11834)
  t215 = (v11836 - v11651)
  t216 = (v11900 + v11892)
  t217 = (v12085 + v12077)
  t218 = (v12168 * v7655)
  t219 = (v12176 + v12184)
  t220 = (v12200 + v12192)
  t221 = (v12214 + v12184)
  t222 = (v12170 + v3712)
  t223 = (v12274 + v9527)
  t224 = (v12292 + v12282)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2054)
  t240 = extract<55:48>(v2054)
  t241 = extract<47:40>(v2054)
  t242 = extract<39:32>(v2054)
  t243 = extract<31:24>(v2054)
  t244 = extract<23:16>(v2054)
  t245 = extract<15:8>(v2054)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2053)
  t268 = extract<55:48>(v2053)
  t269 = extract<47:40>(v2053)
  t270 = extract<39:32>(v2053)
  t271 = extract<31:24>(v2053)
  t272 = extract<23:16>(v2053)
  t273 = extract<15:8>(v2053)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v2403)
  t289 = extract<55:48>(v2403)
  t290 = extract<47:40>(v2403)
  t291 = extract<39:32>(v2403)
  t292 = extract<31:24>(v2403)
  t293 = extract<23:16>(v2403)
  t294 = extract<15:8>(v2403)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<63:56>(v3627)
  t310 = extract<55:48>(v3627)
  t311 = extract<47:40>(v3627)
  t312 = extract<39:32>(v3627)
  t313 = extract<31:24>(v3627)
  t314 = extract<23:16>(v3627)
  t315 = extract<15:8>(v3627)
  t316 = extract<63:56>(v3686)
  t317 = extract<55:48>(v3686)
  t318 = extract<47:40>(v3686)
  t319 = extract<39:32>(v3686)
  t320 = extract<31:24>(v3686)
  t321 = extract<23:16>(v3686)
  t322 = extract<15:8>(v3686)
  t323 = extract<63:56>(v3699)
  t324 = extract<55:48>(v3699)
  t325 = extract<47:40>(v3699)
  t326 = extract<39:32>(v3699)
  t327 = extract<31:24>(v3699)
  t328 = extract<23:16>(v3699)
  t329 = extract<15:8>(v3699)
  t330 = extract<63:56>(v3725)
  t331 = extract<55:48>(v3725)
  t332 = extract<47:40>(v3725)
  t333 = extract<39:32>(v3725)
  t334 = extract<31:24>(v3725)
  t335 = extract<23:16>(v3725)
  t336 = extract<15:8>(v3725)
  t337 = extract<63:56>(v3738)
  t338 = extract<55:48>(v3738)
  t339 = extract<47:40>(v3738)
  t340 = extract<39:32>(v3738)
  t341 = extract<31:24>(v3738)
  t342 = extract<23:16>(v3738)
  t343 = extract<15:8>(v3738)
  t344 = extract<63:56>(v3751)
  t345 = extract<55:48>(v3751)
  t346 = extract<47:40>(v3751)
  t347 = extract<39:32>(v3751)
  t348 = extract<31:24>(v3751)
  t349 = extract<23:16>(v3751)
  t350 = extract<15:8>(v3751)
  t351 = extract<63:56>(v3777)
  t352 = extract<55:48>(v3777)
  t353 = extract<47:40>(v3777)
  t354 = extract<39:32>(v3777)
  t355 = extract<31:24>(v3777)
  t356 = extract<23:16>(v3777)
  t357 = extract<15:8>(v3777)
  t358 = extract<63:56>(v3899)
  t359 = extract<55:48>(v3899)
  t360 = extract<47:40>(v3899)
  t361 = extract<39:32>(v3899)
  t362 = extract<31:24>(v3899)
  t363 = extract<23:16>(v3899)
  t364 = extract<15:8>(v3899)
  t365 = extract<63:56>(v3955)
  t366 = extract<55:48>(v3955)
  t367 = extract<47:40>(v3955)
  t368 = extract<39:32>(v3955)
  t369 = extract<31:24>(v3955)
  t370 = extract<23:16>(v3955)
  t371 = extract<15:8>(v3955)
  t372 = (v4122 - v4129)
  t373 = (extract<31:0>(v4141) & extract<31:0>(v4069))
  t374 = extract<63:56>(v4144)
  t375 = extract<55:48>(v4144)
  t376 = extract<47:40>(v4144)
  t377 = extract<39:32>(v4144)
  t378 = extract<31:24>(v4143)
  t379 = extract<23:16>(v4143)
  t380 = extract<15:8>(v4143)
  t381 = extract<63:56>(v4619)
  t382 = extract<55:48>(v4619)
  t383 = extract<47:40>(v4619)
  t384 = extract<39:32>(v4619)
  t385 = extract<63:56>(v5450)
  t386 = extract<55:48>(v5450)
  t387 = extract<47:40>(v5450)
  t388 = extract<39:32>(v5450)
  t389 = extract<31:24>(v5450)
  t390 = extract<23:16>(v5450)
  t391 = extract<15:8>(v5450)
  t392 = extract<31:0>(v5488)
  t393 = (v5503 + zext<?>(v5497))
  t394 = (v6842 - v5450)
  t395 = (extract<31:0>(v5488) + zext<?>(v6851))
  t396 = (v7584 - v7591)
  t397 = (extract<31:0>(v7610) & extract<31:0>(v7531))
  t398 = extract<63:56>(v7655)
  t399 = extract<55:48>(v7655)
  t400 = extract<47:40>(v7655)
  t401 = extract<39:32>(v7655)
  t402 = extract<31:24>(v7654)
  t403 = extract<23:16>(v7654)
  t404 = extract<15:8>(v7654)
  t405 = (v7929 - v7936)
  t406 = extract<63:56>(v8023)
  t407 = extract<55:48>(v8023)
  t408 = extract<47:40>(v8023)
  t409 = extract<39:32>(v8023)
  t410 = extract<31:24>(v8023)
  t411 = extract<23:16>(v8023)
  t412 = extract<15:8>(v8023)
  t413 = extract<63:56>(v8081)
  t414 = extract<55:48>(v8081)
  t415 = extract<47:40>(v8081)
  t416 = extract<39:32>(v8081)
  t417 = extract<31:24>(v8081)
  t418 = extract<23:16>(v8081)
  t419 = extract<15:8>(v8081)
  t420 = extract<63:56>(v9366)
  t421 = extract<55:48>(v9366)
  t422 = extract<47:40>(v9366)
  t423 = extract<39:32>(v9366)
  t424 = extract<31:24>(v9366)
  t425 = extract<23:16>(v9366)
  t426 = extract<15:8>(v9366)
  t427 = extract<63:56>(v9527)
  t428 = extract<55:48>(v9527)
  t429 = extract<47:40>(v9527)
  t430 = extract<39:32>(v9527)
  t431 = extract<31:24>(v9527)
  t432 = extract<23:16>(v9527)
  t433 = extract<15:8>(v9527)
  t434 = extract<63:56>(v9859)
  t435 = extract<55:48>(v9859)
  t436 = extract<47:40>(v9859)
  t437 = extract<39:32>(v9859)
  t438 = extract<31:24>(v9859)
  t439 = extract<23:16>(v9859)
  t440 = extract<15:8>(v9859)
  t441 = extract<63:56>(v9609)
  t442 = extract<55:48>(v9609)
  t443 = extract<47:40>(v9609)
  t444 = extract<39:32>(v9609)
  t445 = extract<31:24>(v9609)
  t446 = extract<23:16>(v9609)
  t447 = extract<15:8>(v9609)
  t448 = extract<63:56>(v9962)
  t449 = extract<55:48>(v9962)
  t450 = extract<47:40>(v9962)
  t451 = extract<39:32>(v9962)
  t452 = extract<31:24>(v9962)
  t453 = extract<23:16>(v9962)
  t454 = extract<15:8>(v9962)
  t455 = extract<63:56>(v10230)
  t456 = extract<55:48>(v10230)
  t457 = extract<47:40>(v10230)
  t458 = extract<39:32>(v10230)
  t459 = extract<31:24>(v10230)
  t460 = extract<23:16>(v10230)
  t461 = extract<15:8>(v10230)
  t462 = extract<63:56>(v10974)
  t463 = extract<55:48>(v10974)
  t464 = extract<47:40>(v10974)
  t465 = extract<39:32>(v10974)
  t466 = extract<31:24>(v10974)
  t467 = extract<23:16>(v10974)
  t468 = extract<15:8>(v10974)
  t469 = extract<63:56>(v11005)
  t470 = extract<55:48>(v11005)
  t471 = extract<47:40>(v11005)
  t472 = extract<39:32>(v11005)
  t473 = extract<31:24>(v11005)
  t474 = extract<23:16>(v11005)
  t475 = extract<15:8>(v11005)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425de0fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e9c9c8: mov rbp, rsp
    rbp = v2770;

    // 0x140e9c9d2: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140e9c9da: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140e9c9e2: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140e9ca50: add r9, rcx
    r9 = v2917;

    // 0x140e9ca67: mov r12, r13
    r12 = v2794;

    // 0x140e9ca86: mov rbx, r11
    rbx = v3006;

    // 0x140e9ca8d: add rbx, rdx
    rbx = v2977;

    // 0x140e9ca97: mov r8, r15
    r8 = v3027;

    // 0x140e9ca9e: add r8, rbx
    r8 = v3019;

    // 0x140e9cadc: mov r14, rdx
    r14 = v3057;

    // 0x140e9cb34: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2794;

    // 0x140e9cb3b: mov rcx, r12
    rcx = v3271;

    // 0x140e9cb53: mov r15, rdx
    r15 = v3057;

    // 0x140e9cbf3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x140e9cbf7: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x140e9cc07: mov rdx, qword ptr [rsi + 8]
    rdx = v2048;

    // 0x140e9cc14: mov r10, qword ptr [rsi + 0x30]
    r10 = v2050;

    // 0x140e9cc21: btr r14, 0x3f
    r14 = v3526;

    // 0x140e9cc26: or r14, rax
    r14 = v3666;

    // 0x140e9cc30: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x140e9cc3b: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x140e9cc46: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x140e9cc54: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x140e9cc62: mov rcx, qword ptr [rsi + 0xf8]
    rcx = v2053;

    // 0x140e9cc70: mov rcx, qword ptr [rsi + 0x100]
    rcx = v2055;

    // 0x140e9cc89: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x140e9cca1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2925;

    // 0x140e9ccd3: mov r8, r10
    r8 = v3647;

    // 0x140e9ccd6: xor r8, rsi
    r8 = t1;

    // 0x140e9ccd9: imul r8, rsi
    r8 = t2;

    // 0x140e9ccdd: mov rcx, r8
    rcx = v3845;

    // 0x140e9cce0: shr rcx, 0x3c
    rcx = t3;

    // 0x140e9cce4: mov r9, r8
    r9 = v3845;

    // 0x140e9cce7: shr r9, 0x20
    r9 = t4;

    // 0x140e9cceb: shr r9, cl
    r9 = t5;

    // 0x140e9ccfb: xor r9, r8
    r9 = t6;

    // 0x140e9ccfe: imul r9, rsi
    r9 = t7;

    // 0x140e9cd0c: mov rsi, r10
    rsi = v3647;

    // 0x140e9cd0f: mov r11, r10
    r11 = v3647;

    // 0x140e9cd12: xor rsi, rdx
    rsi = t8;

    // 0x140e9cd15: imul rsi, rdx
    rsi = t9;

    // 0x140e9cd19: mov rcx, rsi
    rcx = v3908;

    // 0x140e9cd1c: shr rcx, 0x3c
    rcx = t10;

    // 0x140e9cd20: mov r8, rsi
    r8 = v3908;

    // 0x140e9cd23: shr r8, 0x20
    r8 = t11;

    // 0x140e9cd27: shr r8, cl
    r8 = t12;

    // 0x140e9cd2a: xor r8, rsi
    r8 = t13;

    // 0x140e9cd2d: imul r8, rdx
    r8 = t14;

    // 0x140e9cd31: xor r8, r9
    r8 = t15;

    // 0x140e9cd34: mov r10, r9
    r10 = v3891;

    // 0x140e9cd41: xor rsi, r8
    rsi = t16;

    // 0x140e9cd4e: mov r8, r11
    r8 = v3899;

    // 0x140e9cd55: xor r8, rdx
    r8 = t17;

    // 0x140e9cd58: imul r8, rdx
    r8 = t18;

    // 0x140e9cd5c: mov rcx, r8
    rcx = v3988;

    // 0x140e9cd5f: shr rcx, 0x3c
    rcx = t19;

    // 0x140e9cd63: mov r9, r8
    r9 = v3988;

    // 0x140e9cd66: shr r9, 0x20
    r9 = t20;

    // 0x140e9cd6a: shr r9, cl
    r9 = t21;

    // 0x140e9cd6d: xor r9, r8
    r9 = t22;

    // 0x140e9cd70: imul r9, rdx
    r9 = t23;

    // 0x140e9cd74: xor r9, r10
    r9 = t24;

    // 0x140e9cd88: xor rcx, r9
    rcx = t25;

    // 0x140e9cd8d: or rcx, rsi
    rcx = t26;

    // 0x140e9cd90: sete dl
    rdx = t27;

    // 0x140e9cd9d: mov r8, r11
    r8 = v3899;

    // 0x140e9cda0: xor r8, rsi
    r8 = t28;

    // 0x140e9cda3: imul r8, rsi
    r8 = t29;

    // 0x140e9cda7: mov rcx, r8
    rcx = v4082;

    // 0x140e9cdaa: shr rcx, 0x3c
    rcx = t30;

    // 0x140e9cdae: mov r9, r8
    r9 = v4082;

    // 0x140e9cdb1: shr r9, 0x20
    r9 = t31;

    // 0x140e9cdb5: shr r9, cl
    r9 = t32;

    // 0x140e9cdb8: xor r9, r8
    r9 = t33;

    // 0x140e9cdbb: imul r9, rsi
    r9 = t34;

    // 0x140e9cdbf: xor r9, r10
    r9 = t35;

    // 0x140e9cdd4: sete cl
    rcx = t36;

    // 0x140e9cdd7: and ecx, edx
    rcx = t37;

    // 0x140e9cdd9: mov r13, rcx
    r13 = v4144;

    // 0x140e9cdfd: mov r9, r8
    r9 = v4166;

    // 0x140e9ce37: mov r11, rbx
    r11 = v4267;

    // 0x140e9ce3a: xor r11, r9
    r11 = v4269;

    // 0x140e9ce41: mov rcx, r11
    rcx = v4280;

    // 0x140e9ce48: mov r10, r11
    r10 = v4280;

    // 0x140e9ce66: mov r11, rbx
    r11 = v4267;

    // 0x140e9ce69: xor r11, r9
    r11 = v4327;

    // 0x140e9ce70: mov rcx, r11
    rcx = v4338;

    // 0x140e9ce77: mov rsi, r11
    rsi = v4338;

    // 0x140e9cea2: mov r14, rbx
    r14 = v4267;

    // 0x140e9cea5: xor r14, r11
    r14 = v4394;

    // 0x140e9ceac: mov rcx, r14
    rcx = v4405;

    // 0x140e9ceb3: mov r10, r14
    r10 = v4405;

    // 0x140e9ced1: mov r14, rbx
    r14 = v4267;

    // 0x140e9ced4: xor r14, r11
    r14 = v4452;

    // 0x140e9cedb: mov rcx, r14
    rcx = v4463;

    // 0x140e9cee2: mov r15, r14
    r15 = v4463;

    // 0x140e9cf27: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3712;

    // 0x140e9cf53: or rcx, r13
    rcx = v4151;

    // 0x140e9cf56: imul rdi, rcx
    rdi = t38;

    // 0x140e9cf5a: mov r9, rcx
    r9 = v4619;

    // 0x140e9cf61: add rax, rdi
    rax = t39;

    // 0x140e9cf6e: mov r10, qword ptr [rbp - 0x38]
    r10 = v2796;

    // 0x140e9cf7c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2792;

    // 0x140e9cf83: mov rdx, r13
    rdx = v4666;

    // 0x140e9cf96: mov rdx, r8
    rdx = v4571;

    // 0x140e9cfb0: imul rsi, r9
    rsi = t40;

    // 0x140e9cfb4: add r8, rsi
    r8 = t41;

    // 0x140e9cfb7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2861;

    // 0x140e9d031: add r9, rdx
    r9 = v4919;

    // 0x140e9d048: mov r14, r9
    r14 = v4936;

    // 0x140e9d167: mov r9, qword ptr [rbp - 0x78]
    r9 = v3899;

    // 0x140e9d16b: mov rax, r9
    rax = v5446;

    // 0x140e9d16e: and rax, rcx
    rax = t42;

    // 0x140e9d179: lea rax, [rbx + r9]
    rax = v5446;

    // 0x140e9d17d: and rax, rcx
    rax = t43;

    // 0x140e9d180: shr r9, 0x27
    r9 = t44;

    // 0x140e9d187: mov ecx, r9d
    rcx = t45;

    // 0x140e9d18a: adc ecx, 0
    rcx = t46;

    // 0x140e9d18d: shl rcx, 0x27
    rcx = t47;

    // 0x140e9d191: or rcx, rax
    rcx = t48;

    // 0x140e9d19b: sub r14, rcx
    r14 = t49;

    // 0x140e9d1a5: sub rcx, rdi
    rcx = t50;

    // 0x140e9d1a8: imul r14, qword ptr [rbp - 8]
    r14 = t51;

    // 0x140e9d1ad: add r14, rcx
    r14 = t52;

    // 0x140e9d1ba: mov rax, qword ptr [rbp - 0x28]
    rax = v4166;

    // 0x140e9d1ce: setne cl
    rcx = t53;

    // 0x140e9d1d5: sbb cl, 0
    rcx = t53;

    // 0x140e9d1e2: shl cl, 5
    rcx = t53;

    // 0x140e9d1e5: or cl, al
    rcx = t53;

    // 0x140e9d29e: mov r14, rax
    r14 = v5962;

    // 0x140e9d324: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2796;

    // 0x140e9d32b: mov rcx, r13
    rcx = v4666;

    // 0x140e9d33e: mov r8, qword ptr [rbp - 0x10]
    r8 = v4696;

    // 0x140e9d352: mov r10, qword ptr [rbp - 8]
    r10 = v4619;

    // 0x140e9d356: imul rdx, r10
    rdx = t54;

    // 0x140e9d35a: add rcx, rdx
    rcx = t55;

    // 0x140e9d35d: mov r12, qword ptr [rbp - 0x30]
    r12 = v2861;

    // 0x140e9d3ba: imul rcx, r10
    rcx = t56;

    // 0x140e9d3ce: add rdx, rcx
    rdx = t57;

    // 0x140e9d3d9: mov rax, rcx
    rax = v6440;

    // 0x140e9d402: mov rdi, rcx
    rdi = v6440;

    // 0x140e9d405: mov r8, rcx
    r8 = v6440;

    // 0x140e9d40f: mov rcx, rdi
    rcx = v6491;

    // 0x140e9d416: mov r15, rdi
    r15 = v6491;

    // 0x140e9d424: or rax, rdx
    rax = v6455;

    // 0x140e9d438: mov rdi, r8
    rdi = v6482;

    // 0x140e9d442: mov rcx, rdi
    rcx = v6556;

    // 0x140e9d449: mov rdx, rdi
    rdx = v6556;

    // 0x140e9d467: mov rdi, r8
    rdi = v6482;

    // 0x140e9d46a: mov r10, r8
    r10 = v6482;

    // 0x140e9d478: mov rcx, rdi
    rcx = v6627;

    // 0x140e9d47f: mov r8, rdi
    r8 = v6627;

    // 0x140e9d4ad: mov rsi, rax
    rsi = v6527;

    // 0x140e9d4b3: mov rbx, r14
    rbx = v5986;

    // 0x140e9d4d2: mov r8, r10
    r8 = v6607;

    // 0x140e9d4dc: mov rcx, r8
    rcx = v6741;

    // 0x140e9d4e3: mov r10, r8
    r10 = v6741;

    // 0x140e9d516: add rsi, rcx
    rsi = v6694;

    // 0x140e9d519: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3899;

    // 0x140e9d51d: add rdx, 0x20
    rdx = t58;

    // 0x140e9d521: and rdx, r13
    rdx = t59;

    // 0x140e9d528: adc r9d, 0
    r9 = t60;

    // 0x140e9d52c: shl r9, 0x27
    r9 = t61;

    // 0x140e9d530: or r9, rdx
    r9 = t62;

    // 0x140e9d533: sub r9, rax
    r9 = t63;

    // 0x140e9d536: sub r9, rcx
    r9 = v6880;

    // 0x140e9d539: mov rax, r14
    rax = v6706;

    // 0x140e9d53c: sub rax, rcx
    rax = v6896;

    // 0x140e9d53f: mov r14, qword ptr [rbp - 0x58]
    r14 = v4606;

    // 0x140e9d547: add rsi, r9
    rsi = v6824;

    // 0x140e9d54a: sub rax, r9
    rax = v6898;

    // 0x140e9d54d: imul rax, qword ptr [rbp - 0x40]
    rax = t64;

    // 0x140e9d552: add rax, rsi
    rax = t65;

    // 0x140e9d597: mov rax, r9
    rax = v6959;

    // 0x140e9d5c4: mov r9, qword ptr [rbp - 0x28]
    r9 = v4166;

    // 0x140e9d5c8: add rcx, r9
    rcx = v6957;

    // 0x140e9d5d9: mov r9, rcx
    r9 = v7114;

    // 0x140e9d617: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3699;

    // 0x140e9d61b: mov rdi, rbx
    rdi = v7256;

    // 0x140e9d61e: xor rdi, rsi
    rdi = t66;

    // 0x140e9d621: imul rdi, rsi
    rdi = t67;

    // 0x140e9d625: mov rcx, rdi
    rcx = v7267;

    // 0x140e9d628: shr rcx, 0x3c
    rcx = t68;

    // 0x140e9d62c: mov rdx, rdi
    rdx = v7267;

    // 0x140e9d62f: shr rdx, 0x20
    rdx = t69;

    // 0x140e9d633: shr rdx, cl
    rdx = t70;

    // 0x140e9d639: xor rdx, rdi
    rdx = t71;

    // 0x140e9d63c: imul rdx, rsi
    rdx = t72;

    // 0x140e9d64a: mov rdi, rbx
    rdi = v7256;

    // 0x140e9d64d: xor rdi, rax
    rdi = t73;

    // 0x140e9d650: imul rdi, rax
    rdi = t74;

    // 0x140e9d654: mov rcx, rdi
    rcx = v7326;

    // 0x140e9d657: shr rcx, 0x3c
    rcx = t75;

    // 0x140e9d65b: mov rsi, rdi
    rsi = v7326;

    // 0x140e9d65e: shr rsi, 0x20
    rsi = t76;

    // 0x140e9d662: shr rsi, cl
    rsi = t77;

    // 0x140e9d665: xor rsi, rdi
    rsi = t78;

    // 0x140e9d668: imul rsi, rax
    rsi = t79;

    // 0x140e9d66c: xor rdx, rsi
    rdx = t80;

    // 0x140e9d679: add rax, rdx
    rax = t81;

    // 0x140e9d686: mov r8, rbx
    r8 = v7256;

    // 0x140e9d689: xor r8, rdi
    r8 = t82;

    // 0x140e9d68c: imul r8, rdi
    r8 = t83;

    // 0x140e9d690: mov rcx, r8
    rcx = v7394;

    // 0x140e9d693: shr rcx, 0x3c
    rcx = t84;

    // 0x140e9d697: mov rdx, r8
    rdx = v7394;

    // 0x140e9d69a: shr rdx, 0x20
    rdx = t85;

    // 0x140e9d69e: shr rdx, cl
    rdx = t86;

    // 0x140e9d6a1: xor rdx, r8
    rdx = t87;

    // 0x140e9d6a4: imul rdx, rdi
    rdx = t88;

    // 0x140e9d6a8: xor rdx, rsi
    rdx = t89;

    // 0x140e9d6b5: mov r8, rbx
    r8 = v7256;

    // 0x140e9d6b8: xor r8, rdi
    r8 = t90;

    // 0x140e9d6bb: imul r8, rdi
    r8 = t91;

    // 0x140e9d6bf: mov rcx, r8
    rcx = v7452;

    // 0x140e9d6c2: shr rcx, 0x3c
    rcx = t92;

    // 0x140e9d6c6: mov r10, r8
    r10 = v7452;

    // 0x140e9d6c9: shr r10, 0x20
    r10 = t93;

    // 0x140e9d6cd: shr r10, cl
    r10 = t94;

    // 0x140e9d6da: xor rcx, rdx
    rcx = t95;

    // 0x140e9d6dd: xor r10, r8
    r10 = t96;

    // 0x140e9d6e0: imul r10, rdi
    r10 = t97;

    // 0x140e9d6e4: xor r10, rsi
    r10 = t98;

    // 0x140e9d6f1: xor rdx, r10
    rdx = t99;

    // 0x140e9d6f6: or rdx, rcx
    rdx = t100;

    // 0x140e9d6f9: sete dil
    rdi = t101;

    // 0x140e9d707: mov r10, rbx
    r10 = v7256;

    // 0x140e9d70a: xor r10, rdx
    r10 = t102;

    // 0x140e9d70d: imul r10, rdx
    r10 = t103;

    // 0x140e9d711: mov rcx, r10
    rcx = v7544;

    // 0x140e9d714: shr rcx, 0x3c
    rcx = t104;

    // 0x140e9d718: mov r8, r10
    r8 = v7544;

    // 0x140e9d71b: shr r8, 0x20
    r8 = t105;

    // 0x140e9d71f: shr r8, cl
    r8 = t106;

    // 0x140e9d722: xor r8, r10
    r8 = t107;

    // 0x140e9d725: imul r8, rdx
    r8 = t108;

    // 0x140e9d729: xor r8, rsi
    r8 = t109;

    // 0x140e9d73b: sete dl
    rdx = t110;

    // 0x140e9d73e: mov r10, rdx
    r10 = v7608;

    // 0x140e9d74b: mov r13, qword ptr [rbp - 0x48]
    r13 = v3751;

    // 0x140e9d74f: mov r8, r13
    r8 = v7614;

    // 0x140e9d752: xor r8, rsi
    r8 = t111;

    // 0x140e9d755: imul r8, rsi
    r8 = t112;

    // 0x140e9d759: mov rcx, r8
    rcx = v7625;

    // 0x140e9d75c: shr rcx, 0x3c
    rcx = t113;

    // 0x140e9d760: mov rdx, r8
    rdx = v7625;

    // 0x140e9d763: shr rdx, 0x20
    rdx = t114;

    // 0x140e9d767: shr rdx, cl
    rdx = t115;

    // 0x140e9d76a: and r10d, edi
    r10 = t116;

    // 0x140e9d76d: mov rbx, r10
    rbx = v7655;

    // 0x140e9d777: xor rdx, r8
    rdx = t117;

    // 0x140e9d77a: imul rdx, rsi
    rdx = t118;

    // 0x140e9d788: mov r8, r13
    r8 = v7614;

    // 0x140e9d78b: xor r8, rdi
    r8 = t119;

    // 0x140e9d78e: imul r8, rdi
    r8 = t120;

    // 0x140e9d792: mov rcx, r8
    rcx = v7697;

    // 0x140e9d795: shr rcx, 0x3c
    rcx = t121;

    // 0x140e9d799: mov rsi, r8
    rsi = v7697;

    // 0x140e9d79c: shr rsi, 0x20
    rsi = t122;

    // 0x140e9d7a0: shr rsi, cl
    rsi = t123;

    // 0x140e9d7a3: xor rsi, r8
    rsi = t124;

    // 0x140e9d7a6: imul rsi, rdi
    rsi = t125;

    // 0x140e9d7aa: xor rdx, rsi
    rdx = t126;

    // 0x140e9d7b7: mov r8, r13
    r8 = v7614;

    // 0x140e9d7ba: xor r8, rdi
    r8 = t127;

    // 0x140e9d7bd: imul r8, rdi
    r8 = t128;

    // 0x140e9d7c1: mov rcx, r8
    rcx = v7755;

    // 0x140e9d7c4: shr rcx, 0x3c
    rcx = t129;

    // 0x140e9d7c8: mov r10, r8
    r10 = v7755;

    // 0x140e9d7cb: shr r10, 0x20
    r10 = t130;

    // 0x140e9d7cf: shr r10, cl
    r10 = t131;

    // 0x140e9d7dc: xor rcx, rdx
    rcx = t132;

    // 0x140e9d7df: xor r10, r8
    r10 = t133;

    // 0x140e9d7e2: imul r10, rdi
    r10 = t134;

    // 0x140e9d7e6: xor r10, rsi
    r10 = t135;

    // 0x140e9d7f3: xor rdx, r10
    rdx = t136;

    // 0x140e9d7f6: imul rax, rbx
    rax = t137;

    // 0x140e9d7fa: mov r8, qword ptr [rbp - 0x38]
    r8 = v2796;

    // 0x140e9d80f: mov rdi, r10
    rdi = v7844;

    // 0x140e9d812: mov rbx, r10
    rbx = v7844;

    // 0x140e9d815: sub rdi, rax
    rdi = t138;

    // 0x140e9d81c: or rdx, rcx
    rdx = t139;

    // 0x140e9d81f: sete dl
    rdx = t140;

    // 0x140e9d82c: mov r10, r13
    r10 = v7614;

    // 0x140e9d82f: xor r10, r8
    r10 = t141;

    // 0x140e9d832: imul r10, r8
    r10 = t142;

    // 0x140e9d836: mov rcx, r10
    rcx = v7882;

    // 0x140e9d839: shr rcx, 0x3c
    rcx = t143;

    // 0x140e9d83d: mov r14, r10
    r14 = v7882;

    // 0x140e9d840: shr r14, 0x20
    r14 = t144;

    // 0x140e9d844: shr r14, cl
    r14 = t145;

    // 0x140e9d847: xor r14, r10
    r14 = t146;

    // 0x140e9d84a: imul r14, r8
    r14 = t147;

    // 0x140e9d84e: and dl, r12b
    rdx = t148;

    // 0x140e9d851: xor r14, rsi
    r14 = t149;

    // 0x140e9d867: sete r8b
    r8 = t150;

    // 0x140e9d871: mov r14, r8
    r14 = v7952;

    // 0x140e9d885: mov r8, r13
    r8 = v7614;

    // 0x140e9d888: xor r8, rdx
    r8 = t151;

    // 0x140e9d88b: imul r8, rdx
    r8 = t152;

    // 0x140e9d88f: mov rcx, r8
    rcx = v7983;

    // 0x140e9d892: shr rcx, 0x3c
    rcx = t153;

    // 0x140e9d896: mov r10, r8
    r10 = v7983;

    // 0x140e9d899: shr r10, 0x20
    r10 = t154;

    // 0x140e9d89d: shr r10, cl
    r10 = t155;

    // 0x140e9d8a0: xor r10, r8
    r10 = t156;

    // 0x140e9d8a3: imul r10, rdx
    r10 = t157;

    // 0x140e9d8a7: xor r10, rsi
    r10 = t158;

    // 0x140e9d8b1: add rdi, rax
    rdi = v7820;

    // 0x140e9d8b4: mov rax, r10
    rax = v8023;

    // 0x140e9d8b7: sub rax, rdi
    rax = t159;

    // 0x140e9d8c4: add r11, rax
    r11 = t160;

    // 0x140e9d8cb: add r11, rdi
    r11 = v8041;

    // 0x140e9d8ce: sub rbx, r11
    rbx = t161;

    // 0x140e9d8d1: mov rax, rbx
    rax = v8081;

    // 0x140e9d8db: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6354;

    // 0x140e9d8ed: mov rsi, r8
    rsi = v8106;

    // 0x140e9d92c: mov rsi, r10
    rsi = v8144;

    // 0x140e9d94a: or rsi, rcx
    rsi = v8177;

    // 0x140e9d957: mov r10, rsi
    r10 = v8272;

    // 0x140e9d95a: xor r10, rdi
    r10 = v8279;

    // 0x140e9d961: mov rcx, r10
    rcx = v8290;

    // 0x140e9d968: mov r8, r10
    r8 = v8290;

    // 0x140e9d983: mov r14, rsi
    r14 = v8272;

    // 0x140e9d986: xor r14, r10
    r14 = v8330;

    // 0x140e9d98d: mov rcx, r14
    rcx = v8341;

    // 0x140e9d994: mov rdi, r14
    rdi = v8341;

    // 0x140e9d9b5: mov r13, rcx
    r13 = v8390;

    // 0x140e9d9c9: mov r10, rsi
    r10 = v8272;

    // 0x140e9d9cc: xor r10, r8
    r10 = v8410;

    // 0x140e9d9d3: mov rcx, r10
    rcx = v8421;

    // 0x140e9d9da: mov r14, r10
    r14 = v8421;

    // 0x140e9d9fb: mov r14, rcx
    r14 = v8470;

    // 0x140e9da0f: xor rsi, r8
    rsi = v8490;

    // 0x140e9da16: mov rcx, rsi
    rcx = v8499;

    // 0x140e9da1d: mov r10, rsi
    r10 = v8499;

    // 0x140e9da55: mov r12, qword ptr [rbp - 0x30]
    r12 = v2861;

    // 0x140e9da5c: mov rsi, r14
    rsi = v8477;

    // 0x140e9da5f: or rsi, r13
    rsi = v8397;

    // 0x140e9da64: or rsi, r8
    rsi = v8548;

    // 0x140e9da7e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6482;

    // 0x140e9da89: mov rcx, rdi
    rcx = v8649;

    // 0x140e9da90: mov r10, rdi
    r10 = v8649;

    // 0x140e9daaf: mov rcx, r10
    rcx = v8689;

    // 0x140e9dab2: sub rcx, r11
    rcx = t162;

    // 0x140e9dab5: sub rcx, rbx
    rcx = v8713;

    // 0x140e9dac2: add rdi, rcx
    rdi = t163;

    // 0x140e9dac5: mov rax, qword ptr [rbp - 8]
    rax = v6802;

    // 0x140e9dac9: mov rcx, r12
    rcx = v8584;

    // 0x140e9dad6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4606;

    // 0x140e9dadc: mov r8, rsi
    r8 = v8767;

    // 0x140e9dadf: mov r10, qword ptr [rbp - 0x70]
    r10 = v4267;

    // 0x140e9dae3: lea r14, [r10 + rdx]
    r14 = v8104;

    // 0x140e9dae7: mov rcx, r14
    rcx = v8778;

    // 0x140e9db45: or r15, rax
    r15 = v8904;

    // 0x140e9db52: mov r14, r15
    r14 = v8931;

    // 0x140e9db55: xor r14, rax
    r14 = v8938;

    // 0x140e9db5c: mov rcx, r14
    rcx = v8949;

    // 0x140e9db63: mov r10, r14
    r10 = v8949;

    // 0x140e9db74: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6940;

    // 0x140e9db8d: mov r9, r15
    r9 = v8931;

    // 0x140e9db90: xor r9, rax
    r9 = v9000;

    // 0x140e9db97: mov rcx, r9
    rcx = v9011;

    // 0x140e9db9e: mov r13, r9
    r13 = v9011;

    // 0x140e9dbd8: mov rsi, r15
    rsi = v8931;

    // 0x140e9dbdb: xor rsi, r10
    rsi = v9090;

    // 0x140e9dbe2: mov rcx, rsi
    rcx = v9101;

    // 0x140e9dbe9: mov r14, rsi
    r14 = v9101;

    // 0x140e9dc0a: mov rdx, rcx
    rdx = v9150;

    // 0x140e9dc1e: xor r15, rsi
    r15 = v9170;

    // 0x140e9dc25: mov rcx, r15
    rcx = v9179;

    // 0x140e9dc2c: mov r10, r15
    r10 = v9179;

    // 0x140e9dc4d: or rax, rdx
    rax = v9157;

    // 0x140e9dc53: or rax, r9
    rax = v9228;

    // 0x140e9dc62: mov rsi, r8
    rsi = v8774;

    // 0x140e9dc75: mov r8, qword ptr [rbp - 0x78]
    r8 = v3899;

    // 0x140e9dc79: mov rax, r8
    rax = v9286;

    // 0x140e9dc7c: xor rax, r10
    rax = t164;

    // 0x140e9dc7f: imul rax, r10
    rax = t165;

    // 0x140e9dc83: mov rcx, rax
    rcx = v9297;

    // 0x140e9dc86: shr rcx, 0x3c
    rcx = t166;

    // 0x140e9dc8a: mov r14, rax
    r14 = v9297;

    // 0x140e9dc8d: shr r14, 0x20
    r14 = t167;

    // 0x140e9dc91: shr r14, cl
    r14 = t168;

    // 0x140e9dc94: mov rcx, r13
    rcx = v9260;

    // 0x140e9dc9d: mov r13, qword ptr [rbp - 0x40]
    r13 = v4144;

    // 0x140e9dca5: xor r14, rax
    r14 = t169;

    // 0x140e9dca8: imul r14, r10
    r14 = t170;

    // 0x140e9dcac: xor r14, qword ptr [rbp - 0x90]
    r14 = t171;

    // 0x140e9dcba: mov rax, rcx
    rax = v9328;

    // 0x140e9dcbd: or rax, rsi
    rax = v9264;

    // 0x140e9dcc0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8081;

    // 0x140e9dcc7: sub rcx, rbx
    rcx = v9393;

    // 0x140e9dcca: sub rcx, rdi
    rcx = v9395;

    // 0x140e9dcd1: mov rdx, rcx
    rdx = v9411;

    // 0x140e9dcdb: sub r14, r11
    r14 = t172;

    // 0x140e9dcde: sub r14, rbx
    r14 = v9428;

    // 0x140e9dce1: sub r14, rdi
    r14 = v9436;

    // 0x140e9dce4: sub r14, rcx
    r14 = v9444;

    // 0x140e9dcf1: add rcx, r14
    rcx = t173;

    // 0x140e9dcf4: add r11, qword ptr [rbp - 0xe8]
    r11 = t174;

    // 0x140e9dcfb: add r11, rbx
    r11 = v9470;

    // 0x140e9dcfe: add r11, rdi
    r11 = v9478;

    // 0x140e9dd01: add r11, rdx
    r11 = v9486;

    // 0x140e9dd0e: add rdx, r11
    rdx = t175;

    // 0x140e9dd19: add rdx, rcx
    rdx = v9504;

    // 0x140e9dd20: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3627;

    // 0x140e9dd27: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3738;

    // 0x140e9dd2e: sub rdx, rdi
    rdx = t176;

    // 0x140e9dd31: mov rcx, rax
    rcx = v9386;

    // 0x140e9dd34: or rcx, r13
    rcx = v9348;

    // 0x140e9dd37: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7826;

    // 0x140e9dd3b: mov rax, rsi
    rax = v9567;

    // 0x140e9dd3e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7952;

    // 0x140e9dd45: or rax, r13
    rax = v9571;

    // 0x140e9dd48: or rax, rcx
    rax = v9560;

    // 0x140e9dd4b: mov r15, qword ptr [rbp - 8]
    r15 = v8743;

    // 0x140e9dd4f: or rax, r15
    rax = v9587;

    // 0x140e9dd52: mov r11, qword ptr [rbp - 0x18]
    r11 = v8620;

    // 0x140e9dd56: or rax, r11
    rax = v9596;

    // 0x140e9dd5d: add rax, rdi
    rax = v9548;

    // 0x140e9dd6a: mov r14, qword ptr [rbp - 0x38]
    r14 = v2796;

    // 0x140e9dd71: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6482;

    // 0x140e9dd85: mov r10, rdx
    r10 = v9640;

    // 0x140e9dd8c: sub r8, rdi
    r8 = t177;

    // 0x140e9dd8f: sub r8, r10
    r8 = v9654;

    // 0x140e9dd92: add r8, rbx
    r8 = t178;

    // 0x140e9dd95: mov rbx, r8
    rbx = v9670;

    // 0x140e9dd9c: sub rdx, r10
    rdx = v9640;

    // 0x140e9dd9f: sub rdx, rbx
    rdx = v9684;

    // 0x140e9dda6: or rcx, r15
    rcx = v9587;

    // 0x140e9dda9: sub r8, rbx
    r8 = v9670;

    // 0x140e9ddac: sub r8, rdx
    r8 = v9711;

    // 0x140e9ddb3: add r10, rdi
    r10 = v9621;

    // 0x140e9ddb6: add r10, rbx
    r10 = v9731;

    // 0x140e9ddb9: add r10, rdx
    r10 = v9739;

    // 0x140e9ddc9: add rcx, r8
    rcx = v9757;

    // 0x140e9ddd5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4606;

    // 0x140e9dddf: mov rdi, rdx
    rdi = v9791;

    // 0x140e9dde4: or r9, qword ptr [rbp - 0xf0]
    r9 = v9150;

    // 0x140e9ddfc: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8548;

    // 0x140e9de03: or rdi, qword ptr [rbp - 0x108]
    rdi = v8390;

    // 0x140e9de0c: or rdi, qword ptr [rbp - 0x110]
    rdi = v8470;

    // 0x140e9de13: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2673;

    // 0x140e9de17: mov r8, qword ptr [rbp - 0x30]
    r8 = v9527;

    // 0x140e9de2a: mov r11, qword ptr [rbp - 0x48]
    r11 = v8774;

    // 0x140e9de42: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9348;

    // 0x140e9de52: imul rax, rsi
    rax = v9946;

    // 0x140e9de63: imul rdx, qword ptr [rbp - 0x98]
    rdx = v3686;

    // 0x140e9de87: mov r10, qword ptr [rbp - 0x160]
    r10 = v3725;

    // 0x140e9de8e: imul rdi, r10
    rdi = t179;

    // 0x140e9de98: mov r12, r13
    r12 = v9571;

    // 0x140e9de9b: or rcx, r13
    rcx = v10000;

    // 0x140e9de9e: imul rcx, r10
    rcx = v9992;

    // 0x140e9deac: mov rdx, rcx
    rdx = v10016;

    // 0x140e9deaf: imul rdx, rax
    rdx = t180;

    // 0x140e9deb3: add rdx, rdi
    rdx = t181;

    // 0x140e9deb6: imul rcx, rsi
    rcx = t182;

    // 0x140e9debe: imul rsi, r10
    rsi = t183;

    // 0x140e9decc: mov r8, qword ptr [rbp - 0x68]
    r8 = v6354;

    // 0x140e9dee2: add r8, rcx
    r8 = t184;

    // 0x140e9dee5: add r8, rsi
    r8 = t185;

    // 0x140e9dee8: mov r9, r10
    r9 = v9992;

    // 0x140e9deeb: imul r9, rax
    r9 = t186;

    // 0x140e9deef: mov r10, qword ptr [rbp - 0x70]
    r10 = v4267;

    // 0x140e9def7: add r10, rsi
    r10 = v10042;

    // 0x140e9defa: mov r13, qword ptr [rbp - 0x18]
    r13 = v8620;

    // 0x140e9df02: sub rcx, r8
    rcx = v10036;

    // 0x140e9df05: add r9, rcx
    r9 = t187;

    // 0x140e9df08: mov r14, r15
    r14 = v9587;

    // 0x140e9df0b: mov rax, r15
    rax = v9587;

    // 0x140e9df12: add r10, rcx
    r10 = t188;

    // 0x140e9df15: sub rcx, rax
    rcx = v10102;

    // 0x140e9df1c: sub r9, rax
    r9 = v10110;

    // 0x140e9df1f: sub r9, rcx
    r9 = v10146;

    // 0x140e9df22: add r8, rdx
    r8 = v10028;

    // 0x140e9df25: sub r10, rax
    r10 = v10126;

    // 0x140e9df28: add r8, rax
    r8 = v10162;

    // 0x140e9df2b: sub r10, rcx
    r10 = v10170;

    // 0x140e9df2e: add r8, rcx
    r8 = v10178;

    // 0x140e9df31: mov r11, qword ptr [rbp - 0x50]
    r11 = v9328;

    // 0x140e9df39: sub r9, r10
    r9 = v10154;

    // 0x140e9df3c: add r8, r10
    r8 = v10194;

    // 0x140e9df43: mov r15, rbx
    r15 = v9937;

    // 0x140e9df46: add r8, r9
    r8 = v10216;

    // 0x140e9df4d: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3668;

    // 0x140e9df66: mov r8, qword ptr [rbp - 0x10]
    r8 = v6482;

    // 0x140e9df6a: mov rdx, r8
    rdx = v10265;

    // 0x140e9df74: mov rcx, rdx
    rcx = v10276;

    // 0x140e9df7b: mov r9, rdx
    r9 = v10276;

    // 0x140e9df85: add rdi, rsi
    rdi = v10249;

    // 0x140e9df9d: mov rdx, r8
    rdx = v10265;

    // 0x140e9dfa7: mov rcx, rdx
    rcx = v10346;

    // 0x140e9dfae: mov rsi, rdx
    rsi = v10346;

    // 0x140e9dfcf: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6284;

    // 0x140e9dfef: mov rax, r13
    rax = v10096;

    // 0x140e9dff2: or rax, r12
    rax = v10007;

    // 0x140e9dff5: mov r10, qword ptr [rbp - 0x28]
    r10 = v4166;

    // 0x140e9e000: mov r12, r10
    r12 = v10464;

    // 0x140e9e02c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2794;

    // 0x140e9e048: sub rdx, rax
    rdx = v10535;

    // 0x140e9e053: sub r12, r8
    r12 = v10476;

    // 0x140e9e056: add r8, rdi
    r8 = v10305;

    // 0x140e9e05f: sub r9, rax
    r9 = v10573;

    // 0x140e9e062: sub r10, rax
    r10 = v10581;

    // 0x140e9e065: sub r9, rdx
    r9 = v10589;

    // 0x140e9e068: sub r10, rdx
    r10 = v10597;

    // 0x140e9e070: add r8, r9
    r8 = v10565;

    // 0x140e9e073: mov rax, r12
    rax = v10557;

    // 0x140e9e076: sub rax, r9
    rax = v10633;

    // 0x140e9e079: sub r10, r9
    r10 = v10613;

    // 0x140e9e080: add r8, rax
    r8 = v10625;

    // 0x140e9e083: sub r10, rax
    r10 = v10643;

    // 0x140e9e08a: add r10, r8
    r10 = v10655;

    // 0x140e9e08d: mov r15, qword ptr [rbp - 0x60]
    r15 = v8212;

    // 0x140e9e095: add r15, qword ptr [rbp - 0x120]
    r15 = v8184;

    // 0x140e9e09c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8869;

    // 0x140e9e0a7: add r12, qword ptr [rbp - 0x118]
    r12 = v8841;

    // 0x140e9e0ae: mov rsi, r12
    rsi = v10709;

    // 0x140e9e0c6: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4783;

    // 0x140e9e0f4: mov r14, r15
    r14 = v10692;

    // 0x140e9e0fb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3764;

    // 0x140e9e102: sub r14, r9
    r14 = v10824;

    // 0x140e9e11c: add r14, r9
    r14 = v10828;

    // 0x140e9e11f: sub rbx, r14
    rbx = v10855;

    // 0x140e9e134: mov rsi, r15
    rsi = v10692;

    // 0x140e9e13b: add r14, rbx
    r14 = v10875;

    // 0x140e9e13e: sub rsi, r14
    rsi = v10883;

    // 0x140e9e16a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x140e9e16e: mov r13, qword ptr [rbp - 0x98]
    r13 = v9962;

    // 0x140e9e17f: mov r15, rsi
    r15 = v10972;

    // 0x140e9e182: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10230;

    // 0x140e9e1b3: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4768;

    // 0x140e9e1c2: add rdx, rax
    rdx = v11111;

    // 0x140e9e1c5: add rcx, rcx
    rcx = v11120;

    // 0x140e9e1c8: mov rsi, rdx
    rsi = v11127;

    // 0x140e9e1cb: sub rsi, rcx
    rsi = v11143;

    // 0x140e9e1ed: or rsi, rcx
    rsi = v11195;

    // 0x140e9e1fe: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10709;

    // 0x140e9e229: add rbx, qword ptr [rbp - 0x28]
    rbx = v10838;

    // 0x140e9e22d: sub rcx, rbx
    rcx = v11229;

    // 0x140e9e230: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10903;

    // 0x140e9e234: add r14, rsi
    r14 = v11249;

    // 0x140e9e237: sub rcx, rsi
    rcx = v11241;

    // 0x140e9e23a: sub rax, r14
    rax = v11211;

    // 0x140e9e23d: mov r9, qword ptr [rbp - 8]
    r9 = v8743;

    // 0x140e9e245: sub rdi, r14
    rdi = v11217;

    // 0x140e9e248: sub rdi, rax
    rdi = v11281;

    // 0x140e9e24b: sub rdx, r14
    rdx = v11223;

    // 0x140e9e24e: sub rdx, rax
    rdx = v11297;

    // 0x140e9e251: sub rcx, rax
    rcx = v11259;

    // 0x140e9e254: add rax, r14
    rax = v11251;

    // 0x140e9e25c: sub rdx, rdi
    rdx = v11305;

    // 0x140e9e25f: sub rcx, rdi
    rcx = v11313;

    // 0x140e9e262: add rax, rdi
    rax = v11329;

    // 0x140e9e26a: sub rcx, rdx
    rcx = v11341;

    // 0x140e9e26d: add rax, rdx
    rax = v11357;

    // 0x140e9e275: add rax, rcx
    rax = v11377;

    // 0x140e9e28d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6482;

    // 0x140e9e2a1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7826;

    // 0x140e9e2a9: add rdx, rcx
    rdx = v11402;

    // 0x140e9e2b6: add r8, qword ptr [rbp - 0x138]
    r8 = t189;

    // 0x140e9e2c7: imul rdi, qword ptr [rbp - 0xc8]
    rdi = t190;

    // 0x140e9e2d9: lea rcx, [rdi + r13]
    rcx = t191;

    // 0x140e9e2e5: mov r11, qword ptr [rbp - 0x78]
    r11 = v3899;

    // 0x140e9e2e9: mov rbx, r11
    rbx = v11478;

    // 0x140e9e2ec: sub rbx, rdx
    rbx = t192;

    // 0x140e9e2ef: add rbx, rax
    rbx = t193;

    // 0x140e9e2f2: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7952;

    // 0x140e9e2fd: sub rdi, rcx
    rdi = v11455;

    // 0x140e9e30a: add rcx, rdi
    rcx = t194;

    // 0x140e9e311: mov r12, rcx
    r12 = v11522;

    // 0x140e9e31c: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3777;

    // 0x140e9e323: sub rsi, rdx
    rsi = t195;

    // 0x140e9e32a: sub rsi, r14
    rsi = v11545;

    // 0x140e9e32d: add rsi, rax
    rsi = t196;

    // 0x140e9e330: mov rax, qword ptr [rbp - 0x58]
    rax = v10382;

    // 0x140e9e34f: sub r10, r8
    r10 = v11598;

    // 0x140e9e352: mov r15, qword ptr [rbp - 0x18]
    r15 = v8620;

    // 0x140e9e35a: sub rdi, r12
    rdi = v11504;

    // 0x140e9e35d: lea rax, [rdi + r13]
    rax = t197;

    // 0x140e9e37f: add rdx, rax
    rdx = v11435;

    // 0x140e9e396: sub rbx, rax
    rbx = v11490;

    // 0x140e9e39d: sub rsi, r15
    rsi = v11572;

    // 0x140e9e3a0: sub rsi, r12
    rsi = v11700;

    // 0x140e9e3ad: mov rdx, r11
    rdx = v11478;

    // 0x140e9e3b0: mov r9, r11
    r9 = v11478;

    // 0x140e9e3b3: xor rdx, r13
    rdx = t198;

    // 0x140e9e3b6: imul rdx, r13
    rdx = t199;

    // 0x140e9e3ba: mov rcx, rdx
    rcx = v11729;

    // 0x140e9e3bd: shr rcx, 0x3c
    rcx = t200;

    // 0x140e9e3c1: mov rax, rdx
    rax = v11729;

    // 0x140e9e3c4: shr rax, 0x20
    rax = t201;

    // 0x140e9e3c8: shr rax, cl
    rax = t202;

    // 0x140e9e3cb: xor rax, rdx
    rax = t203;

    // 0x140e9e3ce: imul rax, r13
    rax = t204;

    // 0x140e9e3dc: xor r9, r11
    r9 = t205;

    // 0x140e9e3df: imul r9, r11
    r9 = t206;

    // 0x140e9e3e3: mov rdx, r9
    rdx = v11778;

    // 0x140e9e3e6: mov rcx, r9
    rcx = v11778;

    // 0x140e9e3e9: shr rcx, 0x3c
    rcx = t207;

    // 0x140e9e3ed: shr r9, 0x20
    r9 = t208;

    // 0x140e9e3f1: shr r9, cl
    r9 = t209;

    // 0x140e9e3f4: xor r9, rdx
    r9 = t210;

    // 0x140e9e3f7: imul r9, r11
    r9 = t211;

    // 0x140e9e3fb: xor r9, rax
    r9 = t212;

    // 0x140e9e408: xor rax, r9
    rax = t213;

    // 0x140e9e415: imul rax, rcx
    rax = t214;

    // 0x140e9e419: sub rax, qword ptr [rbp - 0x18]
    rax = t215;

    // 0x140e9e41d: sub rbx, r12
    rbx = v11688;

    // 0x140e9e420: mov r9, qword ptr [rbp - 0x48]
    r9 = v8774;

    // 0x140e9e428: sub rsi, rbx
    rsi = v11708;

    // 0x140e9e42b: mov r11, qword ptr [rbp - 0x50]
    r11 = v9328;

    // 0x140e9e433: sub rax, r12
    rax = v11840;

    // 0x140e9e436: sub rax, rbx
    rax = v11876;

    // 0x140e9e439: sub rax, rsi
    rax = v11884;

    // 0x140e9e446: add rcx, rax
    rcx = t216;

    // 0x140e9e449: add r14, qword ptr [rbp - 0x10]
    r14 = v11435;

    // 0x140e9e44d: add r14, r15
    r14 = v11910;

    // 0x140e9e450: add r14, r12
    r14 = v11918;

    // 0x140e9e453: add r14, rbx
    r14 = v11926;

    // 0x140e9e456: add r14, rsi
    r14 = v11934;

    // 0x140e9e466: mov r14, qword ptr [rbp - 0x40]
    r14 = v9348;

    // 0x140e9e46e: add rax, rcx
    rax = v11952;

    // 0x140e9e471: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x140e9e481: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8689;

    // 0x140e9e488: sub rdx, rax
    rdx = v11989;

    // 0x140e9e498: mov rsi, qword ptr [rbp - 8]
    rsi = v8743;

    // 0x140e9e4a0: add rax, rcx
    rax = v12011;

    // 0x140e9e4a3: mov rbx, qword ptr [rbp - 0x128]
    rbx = v9366;

    // 0x140e9e4aa: sub rbx, rax
    rbx = v12023;

    // 0x140e9e4b0: mov rdx, rax
    rdx = v12033;

    // 0x140e9e4b7: sub rax, rdx
    rax = v12033;

    // 0x140e9e4c4: add rax, r9
    rax = v12055;

    // 0x140e9e4cb: sub rbx, rdx
    rbx = v12025;

    // 0x140e9e4ce: sub rbx, rax
    rbx = v12069;

    // 0x140e9e4db: add r9, rbx
    r9 = t217;

    // 0x140e9e4de: add r8, qword ptr [rbp - 0xe8]
    r8 = v3604;

    // 0x140e9e4e5: add r8, r10
    r8 = v12095;

    // 0x140e9e4e8: add r8, rcx
    r8 = v12103;

    // 0x140e9e4eb: add r8, rdx
    r8 = v12111;

    // 0x140e9e4ee: add r8, rax
    r8 = v12119;

    // 0x140e9e502: add rax, r9
    rax = v12137;

    // 0x140e9e517: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t218;

    // 0x140e9e51f: mov r8, qword ptr [rbp - 0x20]
    r8 = v11624;

    // 0x140e9e523: sub rdi, r8
    rdi = v11614;

    // 0x140e9e530: lea rdx, [rdi + rax]
    rdx = t219;

    // 0x140e9e538: sub rdi, rdx
    rdi = v12176;

    // 0x140e9e545: add rsi, rdi
    rsi = t220;

    // 0x140e9e550: sub rdi, rsi
    rdi = v12192;

    // 0x140e9e553: add rdi, rax
    rdi = t221;

    // 0x140e9e55a: add rcx, qword ptr [rbp - 0xe0]
    rcx = t222;

    // 0x140e9e561: add rcx, qword ptr [rbp - 0x38]
    rcx = v12234;

    // 0x140e9e565: add rcx, qword ptr [rbp - 0x28]
    rcx = v12242;

    // 0x140e9e569: add rcx, r8
    rcx = v12250;

    // 0x140e9e56c: add rcx, rdx
    rcx = v12258;

    // 0x140e9e56f: add rcx, rsi
    rcx = v12266;

    // 0x140e9e572: add rcx, qword ptr [rbp - 0x30]
    rcx = t223;

    // 0x140e9e580: add rax, rdi
    rax = v12290;

    // 0x140e9e583: add rax, rcx
    rax = t224;

    // 0x140e9e58d: pop rbp
    rbp = v2057;

    // 0x1403f4b20: mov rsp, r12
    rsp = v11974;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9609;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9765;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10974;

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
    r9 = v11005;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10675;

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
    r10 = v11381;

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
    rdx = v11966;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f4b30: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee77 = t232;
    *(uint8_t*)0x7fff001fee76 = t233;
    *(uint8_t*)0x7fff001fee75 = t234;
    *(uint8_t*)0x7fff001fee74 = t235;
    *(uint8_t*)0x7fff001fee73 = t236;
    *(uint8_t*)0x7fff001fee72 = t237;
    *(uint8_t*)0x7fff001fee71 = t238;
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
    *(uint8_t*)0x7fff001fee97 = t239;
    *(uint8_t*)0x7fff001fee96 = t240;
    *(uint8_t*)0x7fff001fee95 = t241;
    *(uint8_t*)0x7fff001fee94 = t242;
    *(uint8_t*)0x7fff001fee93 = t243;
    *(uint8_t*)0x7fff001fee92 = t244;
    *(uint8_t*)0x7fff001fee91 = t245;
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
    *(uint8_t*)0x7fff001feecf = t246;
    *(uint8_t*)0x7fff001feece = t247;
    *(uint8_t*)0x7fff001feecd = t248;
    *(uint8_t*)0x7fff001feecc = t249;
    *(uint8_t*)0x7fff001feecb = t250;
    *(uint8_t*)0x7fff001feeca = t251;
    *(uint8_t*)0x7fff001feec9 = t252;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001fef2f = t260;
    *(uint8_t*)0x7fff001fef2e = t261;
    *(uint8_t*)0x7fff001fef2d = t262;
    *(uint8_t*)0x7fff001fef2c = t263;
    *(uint8_t*)0x7fff001fef2b = t264;
    *(uint8_t*)0x7fff001fef2a = t265;
    *(uint8_t*)0x7fff001fef29 = t266;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t267;
    *(uint8_t*)0x7fff001fef3e = t268;
    *(uint8_t*)0x7fff001fef3d = t269;
    *(uint8_t*)0x7fff001fef3c = t270;
    *(uint8_t*)0x7fff001fef3b = t271;
    *(uint8_t*)0x7fff001fef3a = t272;
    *(uint8_t*)0x7fff001fef39 = t273;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t274;
    *(uint8_t*)0x7fff001fef46 = t275;
    *(uint8_t*)0x7fff001fef45 = t276;
    *(uint8_t*)0x7fff001fef44 = t277;
    *(uint8_t*)0x7fff001fef43 = t278;
    *(uint8_t*)0x7fff001fef42 = t279;
    *(uint8_t*)0x7fff001fef41 = t280;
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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef97 = t288;
    *(uint8_t*)0x7fff001fef96 = t289;
    *(uint8_t*)0x7fff001fef95 = t290;
    *(uint8_t*)0x7fff001fef94 = t291;
    *(uint8_t*)0x7fff001fef93 = t292;
    *(uint8_t*)0x7fff001fef92 = t293;
    *(uint8_t*)0x7fff001fef91 = t294;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t295;
    *(uint8_t*)0x7fff001fef9e = t296;
    *(uint8_t*)0x7fff001fef9d = t297;
    *(uint8_t*)0x7fff001fef9c = t298;
    *(uint8_t*)0x7fff001fef9b = t299;
    *(uint8_t*)0x7fff001fef9a = t300;
    *(uint8_t*)0x7fff001fef99 = t301;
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
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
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

    // 0x1403e85fa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425de10d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425de11e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e9c9c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e9c9ea: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x140e9ca07: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe380ed247a6cdbfd;

    // 0x140e9ca0e: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x140e9ca20: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe380ed247a6cdbfe;

    // 0x140e9ca27: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2861;

    // 0x140e9ca32: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140e9ca53: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2925;

    // 0x140e9ca5c: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140e9ca60: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x140e9ca74: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2977;

    // 0x140e9caf6: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9cafd: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x87f88;

    // 0x140e9cb5d: cmp qword ptr [rbp - 8], rbx
    *(bytes<0>*)<sym> = v2977;

    // 0x140e9cb65: cmp rdx, rbx
    *(bytes<0>*)<sym> = v3057;

    // 0x140e9cb79: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x844f;

    // 0x140e9cb97: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9cbd4: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfff59dba;

    // 0x140e9cbe7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9cbfa: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xbd;
    *(uint8_t*)0x7fff001fed4e = 0x96;
    *(uint8_t*)0x7fff001fed4d = 0xe5;
    *(uint8_t*)0x7fff001fed4c = 0xc;
    *(uint8_t*)0x7fff001fed4b = 0xc5;
    *(uint8_t*)0x7fff001fed4a = 0xf8;
    *(uint8_t*)0x7fff001fed49 = 0x9d;
    *(uint64_t*)0x7fff001fed48 = v3604;

    // 0x140e9cc01: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9cc0b: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t309;
    *(uint8_t*)0x7fff001fece6 = t310;
    *(uint8_t*)0x7fff001fece5 = t311;
    *(uint8_t*)0x7fff001fece4 = t312;
    *(uint8_t*)0x7fff001fece3 = t313;
    *(uint8_t*)0x7fff001fece2 = t314;
    *(uint8_t*)0x7fff001fece1 = t315;
    *(uint64_t*)0x7fff001fece0 = v3627;

    // 0x140e9cc29: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x29;
    *(uint8_t*)0x7fff001fecc6 = 0x89;
    *(uint8_t*)0x7fff001fecc5 = 0x18;
    *(uint8_t*)0x7fff001fecc4 = 0x10;
    *(uint8_t*)0x7fff001fecc3 = 0x89;
    *(uint8_t*)0x7fff001fecc2 = 0xe8;
    *(uint8_t*)0x7fff001fecc1 = 0x7f;
    *(uint64_t*)0x7fff001fecc0 = v3668;

    // 0x140e9cc34: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t316;
    *(uint8_t*)0x7fff001fed9e = t317;
    *(uint8_t*)0x7fff001fed9d = t318;
    *(uint8_t*)0x7fff001fed9c = t319;
    *(uint8_t*)0x7fff001fed9b = t320;
    *(uint8_t*)0x7fff001fed9a = t321;
    *(uint8_t*)0x7fff001fed99 = t322;
    *(uint64_t*)0x7fff001fed98 = v3686;

    // 0x140e9cc42: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t323;
    *(uint8_t*)0x7fff001fee16 = t324;
    *(uint8_t*)0x7fff001fee15 = t325;
    *(uint8_t*)0x7fff001fee14 = t326;
    *(uint8_t*)0x7fff001fee13 = t327;
    *(uint8_t*)0x7fff001fee12 = t328;
    *(uint8_t*)0x7fff001fee11 = t329;
    *(uint64_t*)0x7fff001fee10 = v3699;

    // 0x140e9cc4d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3712;

    // 0x140e9cc5b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t330;
    *(uint8_t*)0x7fff001fecd6 = t331;
    *(uint8_t*)0x7fff001fecd5 = t332;
    *(uint8_t*)0x7fff001fecd4 = t333;
    *(uint8_t*)0x7fff001fecd3 = t334;
    *(uint8_t*)0x7fff001fecd2 = t335;
    *(uint8_t*)0x7fff001fecd1 = t336;
    *(uint64_t*)0x7fff001fecd0 = v3725;

    // 0x140e9cc69: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t337;
    *(uint8_t*)0x7fff001fecee = t338;
    *(uint8_t*)0x7fff001feced = t339;
    *(uint8_t*)0x7fff001fecec = t340;
    *(uint8_t*)0x7fff001feceb = t341;
    *(uint8_t*)0x7fff001fecea = t342;
    *(uint8_t*)0x7fff001fece9 = t343;
    *(uint64_t*)0x7fff001fece8 = v3738;

    // 0x140e9cc77: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v3751;

    // 0x140e9cc82: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3764;

    // 0x140e9cc90: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t351;
    *(uint8_t*)0x7fff001fecbe = t352;
    *(uint8_t*)0x7fff001fecbd = t353;
    *(uint8_t*)0x7fff001fecbc = t354;
    *(uint8_t*)0x7fff001fecbb = t355;
    *(uint8_t*)0x7fff001fecba = t356;
    *(uint8_t*)0x7fff001fecb9 = t357;
    *(uint64_t*)0x7fff001fecb8 = v3777;

    // 0x140e9cca5: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x29;
    *(uint8_t*)0x7fff001ff00e = 0x89;
    *(uint8_t*)0x7fff001ff00d = 0x18;
    *(uint8_t*)0x7fff001ff00c = 0x10;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0xe8;
    *(uint8_t*)0x7fff001ff009 = 0x7f;
    *(uint64_t*)0x7fff001ff008 = v3668;

    // 0x140e9cd51: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t358;
    *(uint8_t*)0x7fff001fedbe = t359;
    *(uint8_t*)0x7fff001fedbd = t360;
    *(uint8_t*)0x7fff001fedbc = t361;
    *(uint8_t*)0x7fff001fedbb = t362;
    *(uint8_t*)0x7fff001fedba = t363;
    *(uint8_t*)0x7fff001fedb9 = t364;
    *(uint64_t*)0x7fff001fedb8 = v3899;

    // 0x140e9cd77: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t365;
    *(uint8_t*)0x7fff001feda6 = t366;
    *(uint8_t*)0x7fff001feda5 = t367;
    *(uint8_t*)0x7fff001feda4 = t368;
    *(uint8_t*)0x7fff001feda3 = t369;
    *(uint8_t*)0x7fff001feda2 = t370;
    *(uint8_t*)0x7fff001feda1 = t371;
    *(uint64_t*)0x7fff001feda0 = v3955;

    // 0x140e9cdcc: cmp r9, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x140e9cdd7: and ecx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x140e9cddc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t374;
    *(uint8_t*)0x7fff001fedf6 = t375;
    *(uint8_t*)0x7fff001fedf5 = t376;
    *(uint8_t*)0x7fff001fedf4 = t377;
    *(uint8_t*)0x7fff001fedf3 = t378;
    *(uint8_t*)0x7fff001fedf2 = t379;
    *(uint8_t*)0x7fff001fedf1 = t380;
    *(uint64_t*)0x7fff001fedf0 = v4144;

    // 0x140e9ce00: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4166;

    // 0x140e9ce0d: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9cf4f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4606;

    // 0x140e9cf5d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t381;
    *(uint8_t*)0x7fff001fee2e = t382;
    *(uint8_t*)0x7fff001fee2d = t383;
    *(uint8_t*)0x7fff001fee2c = t384;
    *(uint8_t*)0x7fff001fee2b = t378;
    *(uint8_t*)0x7fff001fee2a = t379;
    *(uint8_t*)0x7fff001fee29 = t380;
    *(uint64_t*)0x7fff001fee28 = v4619;

    // 0x140e9cf9c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4696;

    // 0x140e9cfc3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4751;

    // 0x140e9cfcf: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4768;

    // 0x140e9cfdb: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4783;

    // 0x140e9cffe: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9d007: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9d04f: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9d0b2: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xffff6802;

    // 0x140e9d0b9: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xffffb461;

    // 0x140e9d10e: cmp edx, eax
    *(bytes<0>*)<sym> = 0x103fa;

    // 0x140e9d119: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x4;

    // 0x140e9d153: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xb7ad;

    // 0x140e9d171: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v5450;

    // 0x140e9d175: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4267;

    // 0x140e9d184: cmp rax, rbx
    *(bytes<0>*)<sym> = v5481;

    // 0x140e9d187: mov ecx, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x140e9d18a: adc ecx, 0
    *(bytes<0>*)<sym> = t393;

    // 0x140e9d1cb: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9d1d3: cmp dl, al
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140e9d229: cmp dil, 6
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9d25b: cmp sil, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x140e9d260: cmp sil, r11b
    *(bytes<0>*)<sym> = 0xec;

    // 0x140e9d265: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x6;

    // 0x140e9d271: cmp bl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9d2ef: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffffff3a;

    // 0x140e9d2fa: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9d300: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x18c;

    // 0x140e9d306: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xe6;

    // 0x140e9d369: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x9;
    *(uint8_t*)0x7fff001fecf2 = 0xc5;
    *(uint8_t*)0x7fff001fecf1 = 0x13;
    *(uint64_t*)0x7fff001fecf0 = v6284;

    // 0x140e9d37e: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x4;
    *(uint8_t*)0x7fff001fed74 = 0xe2;
    *(uint32_t*)0x7fff001fed74 = 0x4e2;

    // 0x140e9d384: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x140e9d399: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v6354;

    // 0x140e9d3f1: cmp rdx, 0x20
    *(bytes<0>*)<sym> = 0x9c51400;

    // 0x140e9d46d: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6482;

    // 0x140e9d501: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe22f19240be7b355;

    // 0x140e9d50e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6802;

    // 0x140e9d524: cmp rdx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t394;

    // 0x140e9d528: adc r9d, 0
    *(bytes<0>*)<sym> = t395;

    // 0x140e9d559: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6940;

    // 0x140e9d5ad: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x2000;

    // 0x140e9d5b5: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffff13dc;

    // 0x140e9d5ef: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x2800;

    // 0x140e9d5f6: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffffffdc;

    // 0x140e9d738: cmp r8, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x140e9d76a: and r10d, edi
    *(bytes<0>*)<sym> = t397;

    // 0x140e9d770: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t398;
    *(uint8_t*)0x7fff001fed6e = t399;
    *(uint8_t*)0x7fff001fed6d = t400;
    *(uint8_t*)0x7fff001fed6c = t401;
    *(uint8_t*)0x7fff001fed6b = t402;
    *(uint8_t*)0x7fff001fed6a = t403;
    *(uint8_t*)0x7fff001fed69 = t404;
    *(uint64_t*)0x7fff001fed68 = v7655;

    // 0x140e9d801: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7826;

    // 0x140e9d85e: cmp r14, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x140e9d874: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7952;

    // 0x140e9d8aa: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t406;
    *(uint8_t*)0x7fff001fecfe = t407;
    *(uint8_t*)0x7fff001fecfd = t408;
    *(uint8_t*)0x7fff001fecfc = t409;
    *(uint8_t*)0x7fff001fecfb = t410;
    *(uint8_t*)0x7fff001fecfa = t411;
    *(uint8_t*)0x7fff001fecf9 = t412;
    *(uint64_t*)0x7fff001fecf8 = v8023;

    // 0x140e9d8d4: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t413;
    *(uint8_t*)0x7fff001fed3e = t414;
    *(uint8_t*)0x7fff001fed3d = t415;
    *(uint8_t*)0x7fff001fed3c = t416;
    *(uint8_t*)0x7fff001fed3b = t417;
    *(uint8_t*)0x7fff001fed3a = t418;
    *(uint8_t*)0x7fff001fed39 = t419;
    *(uint64_t*)0x7fff001fed38 = v8081;

    // 0x140e9d8fa: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x40;

    // 0x140e9d901: cmp rcx, 0x3f
    *(bytes<0>*)<sym> = 0x9c51400;

    // 0x140e9d922: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x9;
    *(uint8_t*)0x7fff001fed12 = 0xc5;
    *(uint8_t*)0x7fff001fed11 = 0x14;
    *(uint64_t*)0x7fff001fed10 = v8184;

    // 0x140e9d929: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140e9d932: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v8212;

    // 0x140e9d936: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xfffffffff63aebff;

    // 0x140e9d93d: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x9c51400;

    // 0x140e9d9b8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8390;

    // 0x140e9d9fe: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8470;

    // 0x140e9da3e: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8548;

    // 0x140e9da49: mov dword ptr [rbp - 0xb8], r12d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140e9da70: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v8620;

    // 0x140e9daa4: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x2b;
    *(uint8_t*)0x7fff001fed06 = 0x2d;
    *(uint8_t*)0x7fff001fed05 = 0x13;
    *(uint8_t*)0x7fff001fed04 = 0x9b;
    *(uint8_t*)0x7fff001fed03 = 0xcb;
    *(uint8_t*)0x7fff001fed02 = 0xf;
    *(uint8_t*)0x7fff001fed01 = 0x4b;
    *(uint64_t*)0x7fff001fed00 = v8689;

    // 0x140e9dace: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8743;

    // 0x140e9dafa: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3f;

    // 0x140e9db05: cmp rsi, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9db16: cmp rcx, r14
    *(bytes<0>*)<sym> = v8782;

    // 0x140e9db19: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8841;

    // 0x140e9db26: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v8869;

    // 0x140e9db2d: cmp dword ptr [rbp - 0x28], 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140e9db37: cmp rax, r14
    *(bytes<0>*)<sym> = v8904;

    // 0x140e9db78: mov dword ptr [rdx + rcx], r9d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x7;
    *(uint8_t*)0x7fff001feda8 = 0xdc;
    *(uint32_t*)0x7fff001feda8 = 0x7dc;

    // 0x140e9dbc8: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x140e9dc0d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9150;

    // 0x140e9dc65: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8774;

    // 0x140e9dc99: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9328;

    // 0x140e9dcb3: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t420;
    *(uint8_t*)0x7fff001fed0e = t421;
    *(uint8_t*)0x7fff001fed0d = t422;
    *(uint8_t*)0x7fff001fed0c = t423;
    *(uint8_t*)0x7fff001fed0b = t424;
    *(uint8_t*)0x7fff001fed0a = t425;
    *(uint8_t*)0x7fff001fed09 = t426;
    *(uint64_t*)0x7fff001fed08 = v9366;

    // 0x140e9dcd4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9386;

    // 0x140e9dd11: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9348;

    // 0x140e9dd1c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t427;
    *(uint8_t*)0x7fff001fee06 = t428;
    *(uint8_t*)0x7fff001fee05 = t429;
    *(uint8_t*)0x7fff001fee04 = t430;
    *(uint8_t*)0x7fff001fee03 = t431;
    *(uint8_t*)0x7fff001fee02 = t432;
    *(uint8_t*)0x7fff001fee01 = t433;
    *(uint64_t*)0x7fff001fee00 = v9527;

    // 0x140e9de1b: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t434;
    *(uint8_t*)0x7fff001fee46 = t435;
    *(uint8_t*)0x7fff001fee45 = t436;
    *(uint8_t*)0x7fff001fee44 = t437;
    *(uint8_t*)0x7fff001fee43 = t438;
    *(uint8_t*)0x7fff001fee42 = t439;
    *(uint8_t*)0x7fff001fee41 = t440;
    *(uint64_t*)0x7fff001fee40 = v9859;

    // 0x140e9de1e: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
    *(uint64_t*)0x7fff001fee48 = v9609;

    // 0x140e9de22: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9765;

    // 0x140e9de6b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t448;
    *(uint8_t*)0x7fff001fed9e = t449;
    *(uint8_t*)0x7fff001fed9d = t450;
    *(uint8_t*)0x7fff001fed9c = t451;
    *(uint8_t*)0x7fff001fed9b = t452;
    *(uint8_t*)0x7fff001fed9a = t453;
    *(uint8_t*)0x7fff001fed99 = t454;
    *(uint64_t*)0x7fff001fed98 = v9962;

    // 0x140e9df49: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t455;
    *(uint8_t*)0x7fff001fedce = t456;
    *(uint8_t*)0x7fff001fedcd = t457;
    *(uint8_t*)0x7fff001fedcc = t458;
    *(uint8_t*)0x7fff001fedcb = t459;
    *(uint8_t*)0x7fff001fedca = t460;
    *(uint8_t*)0x7fff001fedc9 = t461;
    *(uint64_t*)0x7fff001fedc8 = v10230;

    // 0x140e9df8f: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xdf;
    *(uint8_t*)0x7fff001fedc6 = 0xab;
    *(uint8_t*)0x7fff001fedc5 = 0xf7;
    *(uint8_t*)0x7fff001fedc4 = 0x11;
    *(uint8_t*)0x7fff001fedc3 = 0x5c;
    *(uint8_t*)0x7fff001fedc2 = 0x34;
    *(uint8_t*)0x7fff001fedc1 = 0xa9;
    *(uint64_t*)0x7fff001fedc0 = v10320;

    // 0x140e9dfbf: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x1;
    *(uint8_t*)0x7fff001fedde = 0x5e;
    *(uint8_t*)0x7fff001feddd = 0x80;
    *(uint8_t*)0x7fff001feddc = 0x2c;
    *(uint8_t*)0x7fff001feddb = 0x1c;
    *(uint8_t*)0x7fff001fedda = 0x73;
    *(uint8_t*)0x7fff001fedd9 = 0x77;
    *(uint64_t*)0x7fff001fedd8 = v10382;

    // 0x140e9e006: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xffff13ff;

    // 0x140e9e0b1: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10709;

    // 0x140e9e10a: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v10838;

    // 0x140e9e146: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10903;

    // 0x140e9e163: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9e175: mov qword ptr [rsi + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t462;
    *(uint8_t*)0x7fff001fee96 = t463;
    *(uint8_t*)0x7fff001fee95 = t464;
    *(uint8_t*)0x7fff001fee94 = t465;
    *(uint8_t*)0x7fff001fee93 = t466;
    *(uint8_t*)0x7fff001fee92 = t467;
    *(uint8_t*)0x7fff001fee91 = t468;
    *(uint64_t*)0x7fff001fee90 = v10974;

    // 0x140e9e179: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9e186: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t469;
    *(uint8_t*)0x7fff001fef2e = t470;
    *(uint8_t*)0x7fff001fef2d = t471;
    *(uint8_t*)0x7fff001fef2c = t472;
    *(uint8_t*)0x7fff001fef2b = t473;
    *(uint8_t*)0x7fff001fef2a = t474;
    *(uint8_t*)0x7fff001fef29 = t475;
    *(uint64_t*)0x7fff001fef28 = v11005;

    // 0x140e9e196: cmp r12b, r11b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x140e9e1a1: cmp r12b, dl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x140e9e1a7: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x29;
    *(uint8_t*)0x7fff001fef36 = 0x89;
    *(uint8_t*)0x7fff001fef35 = 0x18;
    *(uint8_t*)0x7fff001fef34 = 0x10;
    *(uint8_t*)0x7fff001fef33 = 0x89;
    *(uint8_t*)0x7fff001fef32 = 0xe8;
    *(uint8_t*)0x7fff001fef31 = 0x7f;
    *(uint64_t*)0x7fff001fef30 = v10675;

    // 0x140e9e1d0: cmp rax, rdx
    *(bytes<0>*)<sym> = v11111;

    // 0x140e9e1d6: cmp rdx, rsi
    *(bytes<0>*)<sym> = v11127;

    // 0x140e9e278: mov qword ptr [r15 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11381;

    // 0x140e9e2e1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11463;

    // 0x140e9e314: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11522;

    // 0x140e9e326: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xea;
    *(uint8_t*)0x7fff001fee26 = 0x14;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0xf8;
    *(uint8_t*)0x7fff001fee23 = 0x48;
    *(uint8_t*)0x7fff001fee22 = 0xce;
    *(uint8_t*)0x7fff001fee21 = 0x55;
    *(uint64_t*)0x7fff001fee20 = v11435;

    // 0x140e9e365: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11624;

    // 0x140e9e382: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xea;
    *(uint8_t*)0x7fff001fee1e = 0x14;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0xf8;
    *(uint8_t*)0x7fff001fee1b = 0x48;
    *(uint8_t*)0x7fff001fee1a = 0xce;
    *(uint8_t*)0x7fff001fee19 = 0x55;
    *(uint64_t*)0x7fff001fee18 = v11651;

    // 0x140e9e475: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v11966;

    // 0x140e9e505: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x4f;
    *(uint8_t*)0x7fff001fefde = 0x60;
    *(uint8_t*)0x7fff001fefdd = 0x8d;
    *(uint8_t*)0x7fff001fefdc = 0xd3;
    *(uint8_t*)0x7fff001fefdb = 0x98;
    *(uint8_t*)0x7fff001fefda = 0x94;
    *(uint8_t*)0x7fff001fefd9 = 0xde;
    *(uint64_t*)0x7fff001fefd8 = v12149;

    // 0x1403f4b23: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1403f4b28;

    // 0x1403f4b30: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1403f4b34;

    // 0x2989181089e8902c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = 0x18;
```
