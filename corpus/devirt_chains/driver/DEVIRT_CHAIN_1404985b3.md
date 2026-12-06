# Devirtualized pseudocode — chain driver_1404985b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404985b3` |
| seed | `0xfeccf9f4857fef92` |
| insns_emulated | `4000` |
| expected_insns | `2814` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa558de08e6240138` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2698 |
| raw mem_writes | 3965 |
| stmts after lifting | 4569 |
| constant-only writes before fold | 2859 |
| constant-only writes after fold  | 2859 |
| byte-stores coalesced | 185 |
| stmts killed by DCE | 1991 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.33 |

## Final register state (meta.final_regs)

```
   rax = 0xa558de08e623f8ba
   rcx = 0x277d13a6c6c1b10d
   rdx = 0x34fa353cc4a0438e
   r12 = 0xdf27fa4640c9e002
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xa558de08e624013a
```

## CSE common sub-expressions

```
    t1 = (v7449 ^ v7445)
    t2 = (v7451 * v7445)
    t3 = (v7462 >> 0x3c)
    t4 = (v7471 >> 0x20)
    t5 = (v7473 >> (zext<64>(extract<7:0>(v7464)) & 0x3f))
    t6 = (v7480 ^ v7458)
    t7 = (v7496 ^ v7494)
    t8 = (v7498 * v7494)
    t9 = (v7509 >> 0x3c)
   t10 = (v7518 >> 0x20)
   t11 = (v7520 >> (zext<64>(extract<7:0>(v7511)) & 0x3f))
   t12 = (v7487 * v7445)
   t13 = (v7527 ^ v7505)
   t14 = (v7538 * v7494)
   t15 = (v7534 ^ v7545)
   t16 = (v7558 ^ v7556)
   t17 = (v7560 * v7556)
   t18 = (v7571 >> 0x3c)
   t19 = (v7580 >> 0x20)
   t20 = (v7582 >> (zext<64>(extract<7:0>(v7573)) & 0x3f))
   t21 = (v7596 ^ v7549)
   t22 = (v7589 ^ v7567)
   t23 = (v7618 * v7556)
   t24 = (v7625 ^ v7545)
   t25 = (v7636 ^ v7629)
   t26 = (v7638 | v7605)
   t27 = concat(0x0, ((v7672 == 1) ? 0x1 : 0x0))
   t28 = (v7678 ^ v7676)
   t29 = (v7682 * v7676)
   t30 = (v7693 >> 0x3c)
   t31 = (v7702 >> 0x20)
   t32 = (v7704 >> (zext<64>(extract<7:0>(v7695)) & 0x3f))
   t33 = (v7711 ^ v7689)
   t34 = (v7718 * v7676)
   t35 = (v7725 ^ v7545)
   t36 = (v7736 ^ v7729)
   t37 = concat(0x0, ((v7750 == 1) ? 0x1 : 0x0))
   t38 = (v7769 ^ v7767)
   t39 = (v7771 * v7767)
   t40 = (v7782 >> 0x3c)
   t41 = (v7791 >> 0x20)
   t42 = (v7793 >> (zext<64>(extract<7:0>(v7784)) & 0x3f))
   t43 = zext<?>(v7807)
   t44 = (v7800 ^ v7778)
   t45 = (v7826 * v7767)
   t46 = (v7833 ^ v7545)
   t47 = (v7837 - v7656)
   t48 = (v7852 + v7844)
   t49 = (v7854 * v7808)
   t50 = (v7870 ^ v7866)
   t51 = (v7872 * v7866)
   t52 = (v7883 >> 0x3c)
   t53 = (v7892 >> 0x20)
   t54 = (v7894 >> (zext<64>(extract<7:0>(v7885)) & 0x3f))
   t55 = (v7862 + v7656)
   t56 = (v7901 ^ v7879)
   t57 = (v7916 * v7866)
   t58 = (v7929 ^ v7927)
   t59 = (v7931 * v7927)
   t60 = (v7942 >> 0x3c)
   t61 = (v7951 >> 0x20)
   t62 = (v7953 >> (zext<64>(extract<7:0>(v7944)) & 0x3f))
   t63 = (v7960 ^ v7938)
   t64 = (v7967 * v7927)
   t65 = (v7923 ^ v7974)
   t66 = (v7985 ^ v7978)
   t67 = (v8009 ^ v8007)
   t68 = (v8011 * v8007)
   t69 = (v8022 >> 0x3c)
   t70 = (v8031 >> 0x20)
   t71 = (v8033 >> (zext<64>(extract<7:0>(v8024)) & 0x3f))
   t72 = (v8040 ^ v8018)
   t73 = (v8047 * v8007)
   t74 = (v8054 ^ v7974)
   t75 = (v8065 ^ v8058)
   t76 = (v8096 - v7908)
   t77 = (v8125 | v8067)
   t78 = concat(extract<63:8>(v7680), ((v8132 == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v7680), (((v8132 == 1) ? 0x1 : 0x0) & 0x1))
   t80 = (v8145 ^ v8143)
   t81 = (v8147 * v8143)
   t82 = (v8158 >> 0x3c)
   t83 = (v8167 >> 0x20)
   t84 = (v8169 >> (zext<64>(extract<7:0>(v8160)) & 0x3f))
   t85 = (v8176 ^ v8154)
   t86 = (v8183 * v8143)
   t87 = (v8190 ^ v7974)
   t88 = (v8201 ^ v8194)
   t89 = concat(0x0, ((v8208 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v8226)
   t91 = zext<?>(v8229)
   t92 = (v7868 ^ v8250)
   t93 = (v8252 * v8250)
   t94 = (v8263 >> 0x3c)
   t95 = (v8272 >> 0x20)
   t96 = (v8274 >> (zext<64>(extract<7:0>(v8265)) & 0x3f))
   t97 = (v8281 ^ v8259)
   t98 = (v8288 * v8250)
   t99 = (v8295 ^ v7974)
  t100 = (v8317 - v7908)
  t101 = (v8319 - v8123)
  t102 = (v8335 + v8327)
  t103 = (v8123 + v7908)
  t104 = (v8337 * v8237)
  t105 = (v8345 + v8393)
  t106 = (v8491 - v8397)
  t107 = concat(extract<63:8>(v7680), 0x1)
  t108 = concat(extract<63:8>(v8397), 0x1)
  t109 = (v8747 * v8764)
  t110 = (v8770 >> 0x28)
  t111 = zext<?>(v8779)
  t112 = concat(extract<63:8>(v8397), 0x0)
  t113 = (v8802 & v8804)
  t114 = (v8813 & v8804)
  t115 = (0xffffffffffffffff + v8766)
  t116 = (v8837 & v8804)
  t117 = zext<?>(v8869)
  t118 = zext<?>(v8897)
  t119 = zext<?>(v8905)
  t120 = zext<?>(v8913)
  t121 = (v8930 + v8764)
  t122 = (v8932 >> 0x3f)
  t123 = zext<?>(v8947)
  t124 = concat(0x0, extract<7:0>(v8913))
  t125 = concat(0x0, (extract<7:0>(v8913) & extract<7:0>(v8940)))
  t126 = concat(0x0, ((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913)))
  t127 = (v8867 << 0x28)
  t128 = (v8978 | v8815)
  t129 = (v8994 ^ v8992)
  t130 = (v8996 * v8992)
  t131 = (v9007 >> 0x3c)
  t132 = (v9016 >> 0x20)
  t133 = (v9018 >> (zext<64>(extract<7:0>(v9009)) & 0x3f))
  t134 = (v9025 ^ v9003)
  t135 = (v9041 ^ v9039)
  t136 = (v9043 * v9039)
  t137 = (v9054 >> 0x3c)
  t138 = (v9063 >> 0x20)
  t139 = (v9065 >> (zext<64>(extract<7:0>(v9056)) & 0x3f))
  t140 = (v9032 * v8992)
  t141 = (v9072 ^ v9050)
  t142 = (v9083 * v9039)
  t143 = (v9079 ^ v9090)
  t144 = (v9103 ^ v9101)
  t145 = (v9105 * v9101)
  t146 = (v9116 >> 0x3c)
  t147 = (v9125 >> 0x20)
  t148 = (v9127 >> (zext<64>(extract<7:0>(v9118)) & 0x3f))
  t149 = (v9141 ^ v9094)
  t150 = (v9134 ^ v9112)
  t151 = (v9150 * v9101)
  t152 = (v9157 ^ v9090)
  t153 = (v9168 ^ v9161)
  t154 = (v9170 | v9143)
  t155 = (v8985 ^ v9184)
  t156 = (v9186 * v9184)
  t157 = (v9197 >> 0x3c)
  t158 = (v9206 >> 0x20)
  t159 = (v9208 >> (zext<64>(extract<7:0>(v9199)) & 0x3f))
  t160 = (v9215 ^ v9193)
  t161 = (v9222 * v9184)
  t162 = (v9229 ^ v9090)
  t163 = (v9240 ^ v9233)
  t164 = (v9242 | v9177)
  t165 = concat(0x0, ~(((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913))))
  t166 = concat(extract<63:8>(v9177), ((v9254 == 0) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v9177), (((v9254 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913)))))
  t168 = concat(0x0, (((v9254 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913)))))
  t169 = concat(0x0, ((((v9254 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913)))) & extract<7:0>(v8940)))
  t170 = concat(0x0, (((((v9254 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913)))) & extract<7:0>(v8940)) ^ (((v9254 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913))))))
  t171 = zext<?>(v9436)
  t172 = (v9455 - v9321)
  t173 = (v9482 - v9321)
  t174 = (v9500 + v9492)
  t175 = (v9321 + v2792)
  t176 = (v9526 + v9518)
  t177 = (v9579 * v9581)
  t178 = (v9583 + v9591)
  t179 = (v9572 + v9607)
  t180 = (v9581 - v9611)
  t181 = (v9619 + v9587)
  t182 = (v9654 * v9656)
  t183 = (v9646 ^ v3007)
  t184 = (v9591 + v9662)
  t185 = (v9669 - v9658)
  t186 = (v9677 - v9607)
  t187 = (v9699 - v9658)
  t188 = (v9701 - v9695)
  t189 = (v9750 * v9717)
  t190 = (v9658 + v9611)
  t191 = (v9761 + v9695)
  t192 = (v9777 + v9769)
  t193 = (v9779 + v9757)
  t194 = (v9808 * v9810)
  t195 = (v9836 * v9810)
  t196 = (v9860 * v9858)
  t197 = (v9862 + v9812)
  t198 = (v9874 * v9810)
  t199 = (v9882 & v9880)
  t200 = (v9884 + v9876)
  t201 = (v9854 * v9806)
  t202 = (v9810 * v9858)
  t203 = (v9891 + v9926)
  t204 = (v9939 + v9899)
  t205 = (v9955 + v9899)
  t206 = (v9748 | v9693)
  t207 = (v9947 * v9965)
  t208 = (v9866 + v9972)
  t209 = (v9957 - v9972)
  t210 = concat(extract<63:8>(v10062), (v9435 ^ 0x1))
  t211 = zext<?>(v10079)
  t212 = (v10071 | v10080)
  t213 = (v10100 * v10082)
  t214 = (v10106 + v10102)
  t215 = (v10108 * v2831)
  t216 = (v10131 | v7987)
  t217 = (v10140 - v9662)
  t218 = concat(extract<63:8>(v10007), 0x0)
  t219 = (v10133 | v8067)
  t220 = concat(0xa14b7f09a140f7, ((v10186 == 0) ? 0x1 : 0x0))
  t221 = concat(0xa14b7f09a140f7, (((v10186 == 0) ? 0x1 : 0x0) & 0x44))
  t222 = zext<?>(v10205)
  t223 = (v10208 * v10142)
  t224 = (v10215 + v9662)
  t225 = (v10369 | v7598)
  t226 = (v10371 | v7638)
  t227 = concat(0x0, ((v10405 == 0) ? 0x1 : 0x0))
  t228 = (v15634 * v15636)
  t229 = (v15642 * v15636)
  t230 = (v15648 + v15644)
  t231 = (v15658 + v15638)
  t232 = (v15650 * v15668)
  t233 = (v15660 + v15670)
  t234 = (v15693 * v15668)
  t235 = (v15699 + v15695)
  t236 = (v15701 * v3020)
  t237 = (v15717 * v15713)
  t238 = (v15713 + v15719)
  t239 = (v15723 + 0x1)
  t240 = (v15744 * v15742)
  t241 = (v15752 + v15742)
  t242 = (v15760 + 0x1)
  t243 = (v16561 * v16563)
  t244 = (v16569 * v16563)
  t245 = (v16577 * v16571)
  t246 = (v16579 + v16565)
  t247 = (v16575 * v16563)
  t248 = (v16595 & v16563)
  t249 = (v16597 + v16591)
  t250 = (v16571 * v16559)
  t251 = (v16604 + v9926)
  t252 = (v16616 + v16612)
  t253 = (v16624 * v9965)
  t254 = (v16583 + v16632)
  t255 = (v16612 - v16632)
  t256 = (v16652 * v16563)
  t257 = (v16658 * v16563)
  t258 = (v16664 * v16563)
  t259 = (v16654 + v16644)
  t260 = (v16660 + v16644)
  t261 = (v16666 + v16644)
  t262 = (v16791 - v16789)
  t263 = (v16801 + v16793)
  t264 = (v16803 * v16811)
  t265 = (v16789 + v16813)
  t266 = (v16825 - v16817)
  t267 = (v16847 - v16839)
  t268 = (v16857 - v16839)
  t269 = (v16879 + v16871)
  t270 = (v16899 + v16813)
  t271 = (v16931 + v16923)
  t272 = (v16978 * v7808)
  t273 = (v16972 - v16986)
  t274 = (v16998 + v16990)
  t275 = (v16990 - v17008)
  t276 = (v17020 + v17012)
  t277 = (v17022 * v16811)
  t278 = (v17012 - v17030)
  t279 = (v17042 + v17034)
  t280 = (v17064 + v17056)
  t281 = (v17086 + v17078)
  t282 = (v17100 + v16986)
  t283 = (v17108 + v17008)
  t284 = (v17116 + v17030)
  t285 = (v17156 + v17148)
  t286 = (v17158 + v9549)
  t287 = zext<?>(v17372)
  t288 = zext<?>(v17375)
  t289 = (v17382 * v17380)
  t290 = (v17388 >> 0x20)
  t291 = (v17397 >> 0x3c)
  t292 = (v17390 >> (zext<64>(extract<7:0>(v17399)) & 0x3f))
  t293 = (v17406 ^ v17384)
  t294 = (v17415 * v17380)
  t295 = (v17422 ^ v17378)
  t296 = (v17433 * v17426)
  t297 = (v17439 ^ v17378)
  t298 = (v17441 ^ v17435)
  t299 = (v17455 * v17426)
  t300 = (v17461 ^ v17457)
  t301 = (v17413 * v17426)
  t302 = (v17474 - v17470)
  t303 = extract<63:56>(v2048)
  t304 = extract<55:48>(v2048)
  t305 = extract<47:40>(v2048)
  t306 = extract<39:32>(v2048)
  t307 = extract<31:24>(v2048)
  t308 = extract<23:16>(v2048)
  t309 = extract<15:8>(v2048)
  t310 = extract<63:56>(v2050)
  t311 = extract<55:48>(v2050)
  t312 = extract<47:40>(v2050)
  t313 = extract<39:32>(v2050)
  t314 = extract<31:24>(v2050)
  t315 = extract<23:16>(v2050)
  t316 = extract<15:8>(v2050)
  t317 = extract<63:56>(v2054)
  t318 = extract<55:48>(v2054)
  t319 = extract<47:40>(v2054)
  t320 = extract<39:32>(v2054)
  t321 = extract<31:24>(v2054)
  t322 = extract<23:16>(v2054)
  t323 = extract<15:8>(v2054)
  t324 = extract<63:56>(v2058)
  t325 = extract<55:48>(v2058)
  t326 = extract<47:40>(v2058)
  t327 = extract<39:32>(v2058)
  t328 = extract<31:24>(v2058)
  t329 = extract<23:16>(v2058)
  t330 = extract<15:8>(v2058)
  t331 = extract<63:56>(v2056)
  t332 = extract<55:48>(v2056)
  t333 = extract<47:40>(v2056)
  t334 = extract<39:32>(v2056)
  t335 = extract<31:24>(v2056)
  t336 = extract<23:16>(v2056)
  t337 = extract<15:8>(v2056)
  t338 = extract<63:56>(v2051)
  t339 = extract<55:48>(v2051)
  t340 = extract<47:40>(v2051)
  t341 = extract<39:32>(v2051)
  t342 = extract<31:24>(v2051)
  t343 = extract<23:16>(v2051)
  t344 = extract<15:8>(v2051)
  t345 = extract<63:56>(v2053)
  t346 = extract<55:48>(v2053)
  t347 = extract<47:40>(v2053)
  t348 = extract<39:32>(v2053)
  t349 = extract<31:24>(v2053)
  t350 = extract<23:16>(v2053)
  t351 = extract<15:8>(v2053)
  t352 = extract<63:56>(v2055)
  t353 = extract<55:48>(v2055)
  t354 = extract<47:40>(v2055)
  t355 = extract<39:32>(v2055)
  t356 = extract<31:24>(v2055)
  t357 = extract<23:16>(v2055)
  t358 = extract<15:8>(v2055)
  t359 = extract<63:56>(v2057)
  t360 = extract<55:48>(v2057)
  t361 = extract<47:40>(v2057)
  t362 = extract<39:32>(v2057)
  t363 = extract<31:24>(v2057)
  t364 = extract<23:16>(v2057)
  t365 = extract<15:8>(v2057)
  t366 = extract<63:56>(v2403)
  t367 = extract<55:48>(v2403)
  t368 = extract<47:40>(v2403)
  t369 = extract<39:32>(v2403)
  t370 = extract<31:24>(v2403)
  t371 = extract<23:16>(v2403)
  t372 = extract<15:8>(v2403)
  t373 = extract<63:56>(v2059)
  t374 = extract<55:48>(v2059)
  t375 = extract<47:40>(v2059)
  t376 = extract<39:32>(v2059)
  t377 = extract<31:24>(v2059)
  t378 = extract<23:16>(v2059)
  t379 = extract<15:8>(v2059)
  t380 = extract<63:56>(v2049)
  t381 = extract<55:48>(v2049)
  t382 = extract<47:40>(v2049)
  t383 = extract<39:32>(v2049)
  t384 = extract<31:24>(v2049)
  t385 = extract<23:16>(v2049)
  t386 = extract<15:8>(v2049)
  t387 = extract<63:56>(v2805)
  t388 = extract<55:48>(v2805)
  t389 = extract<47:40>(v2805)
  t390 = extract<39:32>(v2805)
  t391 = extract<31:24>(v2805)
  t392 = extract<23:16>(v2805)
  t393 = extract<15:8>(v2805)
  t394 = extract<63:56>(v2818)
  t395 = extract<55:48>(v2818)
  t396 = extract<47:40>(v2818)
  t397 = extract<39:32>(v2818)
  t398 = extract<31:24>(v2818)
  t399 = extract<23:16>(v2818)
  t400 = extract<15:8>(v2818)
  t401 = extract<63:56>(v2831)
  t402 = extract<55:48>(v2831)
  t403 = extract<47:40>(v2831)
  t404 = extract<39:32>(v2831)
  t405 = extract<31:24>(v2831)
  t406 = extract<23:16>(v2831)
  t407 = extract<15:8>(v2831)
  t408 = extract<63:56>(v2844)
  t409 = extract<55:48>(v2844)
  t410 = extract<47:40>(v2844)
  t411 = extract<39:32>(v2844)
  t412 = extract<31:24>(v2844)
  t413 = extract<23:16>(v2844)
  t414 = extract<15:8>(v2844)
  t415 = extract<63:56>(v3007)
  t416 = extract<55:48>(v3007)
  t417 = extract<47:40>(v3007)
  t418 = extract<39:32>(v3007)
  t419 = extract<31:24>(v3007)
  t420 = extract<23:16>(v3007)
  t421 = extract<15:8>(v3007)
  t422 = extract<63:56>(v3020)
  t423 = extract<55:48>(v3020)
  t424 = extract<47:40>(v3020)
  t425 = extract<39:32>(v3020)
  t426 = extract<31:24>(v3020)
  t427 = extract<23:16>(v3020)
  t428 = extract<15:8>(v3020)
  t429 = extract<63:56>(v3033)
  t430 = extract<55:48>(v3033)
  t431 = extract<47:40>(v3033)
  t432 = extract<39:32>(v3033)
  t433 = extract<31:24>(v3033)
  t434 = extract<23:16>(v3033)
  t435 = extract<15:8>(v3033)
  t436 = extract<63:56>(v3046)
  t437 = extract<55:48>(v3046)
  t438 = extract<47:40>(v3046)
  t439 = extract<39:32>(v3046)
  t440 = extract<31:24>(v3046)
  t441 = extract<23:16>(v3046)
  t442 = extract<15:8>(v3046)
  t443 = extract<63:56>(v3085)
  t444 = extract<55:48>(v3085)
  t445 = extract<47:40>(v3085)
  t446 = extract<39:32>(v3085)
  t447 = extract<31:24>(v3085)
  t448 = extract<23:16>(v3085)
  t449 = extract<15:8>(v3085)
  t450 = extract<63:56>(v7598)
  t451 = extract<55:48>(v7598)
  t452 = extract<47:40>(v7598)
  t453 = extract<39:32>(v7598)
  t454 = extract<31:24>(v7598)
  t455 = extract<23:16>(v7598)
  t456 = extract<15:8>(v7598)
  t457 = extract<63:56>(v7638)
  t458 = extract<55:48>(v7638)
  t459 = extract<47:40>(v7638)
  t460 = extract<39:32>(v7638)
  t461 = extract<31:24>(v7638)
  t462 = extract<23:16>(v7638)
  t463 = extract<15:8>(v7638)
  t464 = extract<63:56>(v7745)
  t465 = extract<55:48>(v7745)
  t466 = extract<47:40>(v7745)
  t467 = extract<39:32>(v7745)
  t468 = extract<31:24>(v7745)
  t469 = extract<23:16>(v7745)
  t470 = extract<15:8>(v7745)
  t471 = (extract<31:0>(v7765) & extract<31:0>(v7674))
  t472 = extract<63:56>(v7808)
  t473 = extract<55:48>(v7808)
  t474 = extract<47:40>(v7808)
  t475 = extract<39:32>(v7808)
  t476 = extract<31:24>(v7807)
  t477 = extract<23:16>(v7807)
  t478 = extract<15:8>(v7807)
  t479 = extract<63:56>(v7987)
  t480 = extract<55:48>(v7987)
  t481 = extract<47:40>(v7987)
  t482 = extract<39:32>(v7987)
  t483 = extract<31:24>(v7987)
  t484 = extract<23:16>(v7987)
  t485 = extract<15:8>(v7987)
  t486 = extract<63:56>(v8067)
  t487 = extract<55:48>(v8067)
  t488 = extract<47:40>(v8067)
  t489 = extract<39:32>(v8067)
  t490 = extract<31:24>(v8067)
  t491 = extract<23:16>(v8067)
  t492 = extract<15:8>(v8067)
  t493 = extract<63:56>(v8203)
  t494 = extract<55:48>(v8203)
  t495 = extract<47:40>(v8203)
  t496 = extract<39:32>(v8203)
  t497 = extract<31:24>(v8203)
  t498 = extract<23:16>(v8203)
  t499 = extract<15:8>(v8203)
  t500 = (((v8132 == 1) ? 0x1 : 0x0) & 0x1)
  t501 = zext<?>(v8225)
  t502 = (extract<31:0>(v8223) & v8226)
  t503 = extract<63:56>(v8230)
  t504 = extract<55:48>(v8230)
  t505 = extract<47:40>(v8230)
  t506 = extract<39:32>(v8230)
  t507 = extract<31:24>(v8229)
  t508 = extract<23:16>(v8229)
  t509 = extract<15:8>(v8229)
  t510 = extract<63:56>(v8299)
  t511 = extract<55:48>(v8299)
  t512 = extract<47:40>(v8299)
  t513 = extract<39:32>(v8299)
  t514 = extract<31:24>(v8299)
  t515 = extract<23:16>(v8299)
  t516 = extract<15:8>(v8299)
  t517 = extract<63:56>(v8397)
  t518 = extract<55:48>(v8397)
  t519 = extract<47:40>(v8397)
  t520 = extract<39:32>(v8397)
  t521 = extract<31:24>(v8397)
  t522 = extract<23:16>(v8397)
  t523 = extract<15:8>(v8397)
  t524 = extract<31:0>(v8772)
  t525 = (v8852 - v8815)
  t526 = (v8779 + zext<?>(v8861))
  t527 = (v8869 - 0x1)
  t528 = (v8897 >> 0x17)
  t529 = (v8905 & 0x1)
  t530 = extract<31:0>(v8940)
  t531 = (((((v9254 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913)))) & extract<7:0>(v8940)) ^ (((v9254 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8913) & extract<7:0>(v8940)) ^ extract<7:0>(v8913)))))
  t532 = zext<?>(v9435)
  t533 = extract<31:24>(v9436)
  t534 = extract<23:16>(v9436)
  t535 = extract<15:8>(v9436)
  t536 = extract<63:56>(v9549)
  t537 = extract<55:48>(v9549)
  t538 = extract<47:40>(v9549)
  t539 = extract<39:32>(v9549)
  t540 = extract<31:24>(v9549)
  t541 = extract<23:16>(v9549)
  t542 = extract<15:8>(v9549)
  t543 = extract<63:56>(v9787)
  t544 = extract<55:48>(v9787)
  t545 = extract<47:40>(v9787)
  t546 = extract<39:32>(v9787)
  t547 = extract<31:24>(v9787)
  t548 = extract<23:16>(v9787)
  t549 = extract<15:8>(v9787)
  t550 = extract<63:56>(v9836)
  t551 = extract<55:48>(v9836)
  t552 = extract<47:40>(v9836)
  t553 = extract<39:32>(v9836)
  t554 = extract<63:56>(v9965)
  t555 = extract<55:48>(v9965)
  t556 = extract<47:40>(v9965)
  t557 = extract<39:32>(v9965)
  t558 = extract<31:24>(v9965)
  t559 = extract<23:16>(v9965)
  t560 = extract<15:8>(v9965)
  t561 = extract<63:56>(v10007)
  t562 = extract<55:48>(v10007)
  t563 = extract<47:40>(v10007)
  t564 = extract<39:32>(v10007)
  t565 = extract<31:24>(v10007)
  t566 = extract<23:16>(v10007)
  t567 = extract<15:8>(v10007)
  t568 = (v9435 ^ 0x1)
  t569 = zext<?>(v10078)
  t570 = extract<63:56>(v10082)
  t571 = extract<55:48>(v10082)
  t572 = extract<47:40>(v10082)
  t573 = extract<39:32>(v10082)
  t574 = extract<31:24>(v10082)
  t575 = extract<23:16>(v10082)
  t576 = extract<15:8>(v10082)
  t577 = extract<63:56>(v10116)
  t578 = extract<55:48>(v10116)
  t579 = extract<47:40>(v10116)
  t580 = extract<39:32>(v10116)
  t581 = extract<31:24>(v10116)
  t582 = extract<23:16>(v10116)
  t583 = extract<15:8>(v10116)
  t584 = (((v10186 == 0) ? 0x1 : 0x0) & 0x44)
  t585 = zext<?>(v10204)
  t586 = extract<63:56>(v10219)
  t587 = extract<55:48>(v10219)
  t588 = extract<47:40>(v10219)
  t589 = extract<39:32>(v10219)
  t590 = extract<31:24>(v10219)
  t591 = extract<23:16>(v10219)
  t592 = extract<15:8>(v10219)
  t593 = extract<63:56>(v15384)
  t594 = extract<55:48>(v15384)
  t595 = extract<47:40>(v15384)
  t596 = extract<39:32>(v15384)
  t597 = extract<31:24>(v15384)
  t598 = extract<23:16>(v15384)
  t599 = extract<15:8>(v15384)
  t600 = extract<63:56>(v15397)
  t601 = extract<55:48>(v15397)
  t602 = extract<47:40>(v15397)
  t603 = extract<39:32>(v15397)
  t604 = extract<31:24>(v15397)
  t605 = extract<23:16>(v15397)
  t606 = extract<15:8>(v15397)
  t607 = extract<63:56>(v15410)
  t608 = extract<55:48>(v15410)
  t609 = extract<47:40>(v15410)
  t610 = extract<39:32>(v15410)
  t611 = extract<31:24>(v15410)
  t612 = extract<23:16>(v15410)
  t613 = extract<15:8>(v15410)
  t614 = extract<63:56>(v15423)
  t615 = extract<55:48>(v15423)
  t616 = extract<47:40>(v15423)
  t617 = extract<39:32>(v15423)
  t618 = extract<31:24>(v15423)
  t619 = extract<23:16>(v15423)
  t620 = extract<15:8>(v15423)
  t621 = extract<63:56>(v15436)
  t622 = extract<55:48>(v15436)
  t623 = extract<47:40>(v15436)
  t624 = extract<39:32>(v15436)
  t625 = extract<31:24>(v15436)
  t626 = extract<23:16>(v15436)
  t627 = extract<15:8>(v15436)
  t628 = extract<63:56>(v15674)
  t629 = extract<55:48>(v15674)
  t630 = extract<47:40>(v15674)
  t631 = extract<39:32>(v15674)
  t632 = extract<31:24>(v15674)
  t633 = extract<23:16>(v15674)
  t634 = extract<15:8>(v15674)
  t635 = extract<63:56>(v15709)
  t636 = extract<55:48>(v15709)
  t637 = extract<47:40>(v15709)
  t638 = extract<39:32>(v15709)
  t639 = extract<31:24>(v15709)
  t640 = extract<23:16>(v15709)
  t641 = extract<15:8>(v15709)
  t642 = extract<63:56>(v15801)
  t643 = extract<55:48>(v15801)
  t644 = extract<47:40>(v15801)
  t645 = extract<39:32>(v15801)
  t646 = extract<31:24>(v15801)
  t647 = extract<23:16>(v15801)
  t648 = extract<15:8>(v15801)
  t649 = extract<63:56>(v16752)
  t650 = extract<55:48>(v16752)
  t651 = extract<47:40>(v16752)
  t652 = extract<39:32>(v16752)
  t653 = extract<31:24>(v16752)
  t654 = extract<23:16>(v16752)
  t655 = extract<15:8>(v16752)
  t656 = extract<63:56>(v16945)
  t657 = extract<55:48>(v16945)
  t658 = extract<47:40>(v16945)
  t659 = extract<39:32>(v16945)
  t660 = extract<31:24>(v16945)
  t661 = extract<23:16>(v16945)
  t662 = extract<15:8>(v16945)
  t663 = extract<63:56>(v17238)
  t664 = extract<55:48>(v17238)
  t665 = extract<47:40>(v17238)
  t666 = extract<39:32>(v17238)
  t667 = extract<31:24>(v17238)
  t668 = extract<23:16>(v17238)
  t669 = extract<15:8>(v17238)
  t670 = extract<63:56>(v17214)
  t671 = extract<55:48>(v17214)
  t672 = extract<47:40>(v17214)
  t673 = extract<39:32>(v17214)
  t674 = extract<31:24>(v17214)
  t675 = extract<23:16>(v17214)
  t676 = extract<15:8>(v17214)
  t677 = extract<63:56>(v17222)
  t678 = extract<55:48>(v17222)
  t679 = extract<47:40>(v17222)
  t680 = extract<39:32>(v17222)
  t681 = extract<31:24>(v17222)
  t682 = extract<23:16>(v17222)
  t683 = extract<15:8>(v17222)
  t684 = extract<63:56>(v17254)
  t685 = extract<55:48>(v17254)
  t686 = extract<47:40>(v17254)
  t687 = extract<39:32>(v17254)
  t688 = extract<31:24>(v17254)
  t689 = extract<23:16>(v17254)
  t690 = extract<15:8>(v17254)
  t691 = extract<63:56>(v17244)
  t692 = extract<55:48>(v17244)
  t693 = extract<47:40>(v17244)
  t694 = extract<39:32>(v17244)
  t695 = extract<31:24>(v17244)
  t696 = extract<23:16>(v17244)
  t697 = extract<15:8>(v17244)
  t698 = extract<63:56>(v17252)
  t699 = extract<55:48>(v17252)
  t700 = extract<47:40>(v17252)
  t701 = extract<39:32>(v17252)
  t702 = extract<31:24>(v17252)
  t703 = extract<23:16>(v17252)
  t704 = extract<15:8>(v17252)
  t705 = extract<31:0>(v17258)
  t706 = extract<31:0>(v17208)
  t707 = extract<7:0>(v17476)
  t708 = (0x2 * extract<7:0>(v17476))
  t709 = (0x3 * extract<7:0>(v17476))
  t710 = (0x4 * extract<7:0>(v17476))
  t711 = (0x5 * extract<7:0>(v17476))
  t712 = (0x6 * extract<7:0>(v17476))
  t713 = (0x7 * extract<7:0>(v17476))
  t714 = (0x8 * extract<7:0>(v17476))
  t715 = (0x9 * extract<7:0>(v17476))
  t716 = (0xa * extract<7:0>(v17476))
  t717 = (0xb * extract<7:0>(v17476))
  t718 = (0xc * extract<7:0>(v17476))
  t719 = (0xd * extract<7:0>(v17476))
  t720 = (0xe * extract<7:0>(v17476))
  t721 = (0xf * extract<7:0>(v17476))
  t722 = (0x10 * extract<7:0>(v17476))
  t723 = (0x11 * extract<7:0>(v17476))
  t724 = (0x12 * extract<7:0>(v17476))
  t725 = (0x13 * extract<7:0>(v17476))
  t726 = (0x14 * extract<7:0>(v17476))
  t727 = (0x15 * extract<7:0>(v17476))
  t728 = (0x16 * extract<7:0>(v17476))
  t729 = (0x17 * extract<7:0>(v17476))
  t730 = (0x18 * extract<7:0>(v17476))
  t731 = (0x19 * extract<7:0>(v17476))
  t732 = (0x1a * extract<7:0>(v17476))
  t733 = (0x1b * extract<7:0>(v17476))
  t734 = (0x1c * extract<7:0>(v17476))
  t735 = (0x1d * extract<7:0>(v17476))
  t736 = (0x1e * extract<7:0>(v17476))
  t737 = (0x1f * extract<7:0>(v17476))
  t738 = (0x20 * extract<7:0>(v17476))
  t739 = (0x21 * extract<7:0>(v17476))
  t740 = (0x22 * extract<7:0>(v17476))
  t741 = (0x23 * extract<7:0>(v17476))
  t742 = (0x24 * extract<7:0>(v17476))
  t743 = (0x25 * extract<7:0>(v17476))
  t744 = (0x26 * extract<7:0>(v17476))
  t745 = (0x27 * extract<7:0>(v17476))
  t746 = (0x28 * extract<7:0>(v17476))
  t747 = (0x29 * extract<7:0>(v17476))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bfccd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142922228: mov rbp, rsp
    rbp = v2770;

    // 0x142922232: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14292223d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142922249: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142922255: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142922261: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142922270: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142922278: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1429222ab: mov r8, rcx
    r8 = v2908;

    // 0x1429222c6: mov rcx, rdi
    rcx = v2857;

    // 0x1429222f4: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x142922303: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142922312: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142922321: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142922330: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14292233f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142922369: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14292238a: mov r11, rax
    r11 = v3102;

    // 0x1429223b1: mov r8, rdx
    r8 = v2859;

    // 0x1429223bf: mov rax, rsi
    rax = v2932;

    // 0x14292240d: imul rdx, rcx
    rdx = v3210;

    // 0x14292241a: mov rax, r13
    rax = v3294;

    // 0x14292242d: mov rdi, rsi
    rdi = v3316;

    // 0x142922438: mov r8, r9
    r8 = v2979;

    // 0x142922449: mov rcx, r13
    rcx = v3294;

    // 0x142922454: mov rcx, rsi
    rcx = v3316;

    // 0x14292245b: mov r10, r9
    r10 = v2979;

    // 0x14292247c: mov rax, r13
    rax = v3294;

    // 0x14292248a: mov rdi, rsi
    rdi = v3316;

    // 0x142922495: mov r10, r9
    r10 = v2979;

    // 0x1429224c5: mov r8, r13
    r8 = v3294;

    // 0x1429224cc: mov rcx, rsi
    rcx = v3316;

    // 0x1429224d3: mov rdi, r9
    rdi = v2979;

    // 0x14292253a: mov rdi, r9
    rdi = v2979;

    // 0x142922541: mov rdx, r13
    rdx = v3294;

    // 0x14292254f: mov r10, rsi
    r10 = v3316;

    // 0x14292260d: mov r10, rbx
    r10 = v4127;

    // 0x142922614: or r12, r10
    r12 = v4131;

    // 0x142922662: or r12, rax
    r12 = v4256;

    // 0x142922670: mov rax, rcx
    rax = v4296;

    // 0x142922684: or r12, rax
    r12 = v4300;

    // 0x1429226c3: or r12, rax
    r12 = v4418;

    // 0x1429226c6: mov rdx, rsi
    rdx = v3316;

    // 0x1429226cd: mov rax, r9
    rax = v2979;

    // 0x1429226db: mov rdx, rbx
    rdx = v4469;

    // 0x1429226ef: or r12, rdx
    r12 = v4473;

    // 0x1429226f2: mov r11, r13
    r11 = v3294;

    // 0x142922700: mov r15, r13
    r15 = v3294;

    // 0x142922707: mov rdx, rsi
    rdx = v3316;

    // 0x14292270e: mov r10, r9
    r10 = v2979;

    // 0x142922747: or r12, rax
    r12 = v4625;

    // 0x14292274a: mov rdx, r14
    rdx = v2973;

    // 0x142922751: mov rax, r13
    rax = v3294;

    // 0x14292275f: mov rdx, rbx
    rdx = v4676;

    // 0x142922773: or r12, rdx
    r12 = v4680;

    // 0x14292277d: mov rdx, r14
    rdx = v2973;

    // 0x142922784: mov r10, r13
    r10 = v3294;

    // 0x1429227ba: mov rdx, r12
    rdx = v4696;

    // 0x1429227c0: or rdx, rax
    rdx = v4814;

    // 0x1429227cd: mov rax, rdx
    rax = v4832;

    // 0x1429227d0: mov r10, rdx
    r10 = v4832;

    // 0x1429227d3: xor rax, rdi
    rax = v4839;

    // 0x1429227da: mov rcx, rax
    rcx = v4852;

    // 0x1429227e1: mov rdx, rax
    rdx = v4852;

    // 0x1429227ee: mov rbx, rdx
    rbx = v4881;

    // 0x1429227fb: mov rdx, r10
    rdx = v4843;

    // 0x1429227fe: mov r12, r10
    r12 = v4843;

    // 0x142922801: xor rdx, rax
    rdx = v4890;

    // 0x142922808: mov rcx, rdx
    rcx = v4903;

    // 0x14292280f: mov r10, rdx
    r10 = v4903;

    // 0x14292287a: mov rcx, r14
    rcx = v2973;

    // 0x1429228a7: mov rax, r14
    rax = v2973;

    // 0x142922935: mov rax, r14
    rax = v2973;

    // 0x14292293c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3469;

    // 0x14292295c: mov rcx, r14
    rcx = v2973;

    // 0x142922993: mov rcx, r9
    rcx = v2979;

    // 0x14292299a: mov rax, rsi
    rax = v3316;

    // 0x1429229a6: mov rcx, rdi
    rcx = v5610;

    // 0x1429229ad: or r10, rcx
    r10 = v5614;

    // 0x1429229b4: mov rcx, r9
    rcx = v2979;

    // 0x1429229bc: mov rdx, rsi
    rdx = v3316;

    // 0x1429229fa: or r10, rax
    r10 = v5743;

    // 0x142922a0d: mov rcx, rdx
    rcx = v5783;

    // 0x142922a21: or r10, rcx
    r10 = v5787;

    // 0x142922a64: or r10, rax
    r10 = v5919;

    // 0x142922a77: mov rdx, rdi
    rdx = v5954;

    // 0x142922a8b: or r10, rdx
    r10 = v5958;

    // 0x142922a95: mov rdx, r14
    rdx = v2973;

    // 0x142922a9f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3796;

    // 0x142922ad7: or r10, rax
    r10 = v6094;

    // 0x142922ada: mov rcx, r14
    rcx = v2973;

    // 0x142922ae1: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3298;

    // 0x142922aef: mov rdx, rdi
    rdx = v6129;

    // 0x142922b03: or r10, rdx
    r10 = v6133;

    // 0x142922b14: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3370;

    // 0x142922b4a: or r10, rax
    r10 = v6267;

    // 0x142922b57: mov rdx, r10
    rdx = v6274;

    // 0x142922b5a: xor rdx, rax
    rdx = v6281;

    // 0x142922b61: mov rcx, rdx
    rcx = v6292;

    // 0x142922b68: mov rsi, rdx
    rsi = v6292;

    // 0x142922b75: mov r8, rsi
    r8 = v6321;

    // 0x142922b82: mov rsi, r10
    rsi = v6274;

    // 0x142922b85: xor rsi, rdx
    rsi = v6330;

    // 0x142922b8c: mov rcx, rsi
    rcx = v6341;

    // 0x142922b93: mov rdi, rsi
    rdi = v6341;

    // 0x142922bab: mov r11, r8
    r11 = v6370;

    // 0x142922bc0: mov r8, rcx
    r8 = v6411;

    // 0x142922bdb: mov rdx, r12
    rdx = v4894;

    // 0x142922bde: xor rdx, rax
    rdx = v6426;

    // 0x142922be5: mov rcx, rdx
    rcx = v6448;

    // 0x142922bec: mov rsi, rdx
    rsi = v6448;

    // 0x142922bfd: mov r9, qword ptr [rbp - 0x28]
    r9 = v4943;

    // 0x142922c1e: mov rsi, r10
    rsi = v6274;

    // 0x142922c21: xor rsi, rdx
    rsi = v6509;

    // 0x142922c28: mov rcx, rsi
    rcx = v6520;

    // 0x142922c2f: mov rdi, rsi
    rdi = v6520;

    // 0x142922c6e: mov rsi, r12
    rsi = v4894;

    // 0x142922c71: xor rsi, rdx
    rsi = v6606;

    // 0x142922c78: mov rcx, rsi
    rcx = v6617;

    // 0x142922c7f: mov rdi, rsi
    rdi = v6617;

    // 0x142922c86: shr rdi, cl
    rdi = v6632;

    // 0x142922cb5: mov rsi, r10
    rsi = v6274;

    // 0x142922cb8: xor rsi, rdx
    rsi = v6692;

    // 0x142922cbf: mov rcx, rsi
    rcx = v6703;

    // 0x142922cc6: mov rdi, rsi
    rdi = v6703;

    // 0x142922d0d: mov r9, rcx
    r9 = v6815;

    // 0x142922d14: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2981;

    // 0x142922d1b: mov rax, rdx
    rax = v6835;

    // 0x142922d1e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2857;

    // 0x142922d29: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3102;

    // 0x142922d30: mov r8, qword ptr [rbp - 0x48]
    r8 = v3279;

    // 0x142922d44: mov rax, qword ptr [rbp - 0x58]
    rax = v3258;

    // 0x142922d48: imul rax, r9
    rax = v6887;

    // 0x142922d4f: mov rax, rdi
    rax = v6857;

    // 0x142922d55: mov r9, rsi
    r9 = v6839;

    // 0x142922d5b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2908;

    // 0x142922d63: add rax, rcx
    rax = v6913;

    // 0x142922d66: mov rcx, rax
    rcx = v6927;

    // 0x142922d81: mov r14, qword ptr [rbp - 0x40]
    r14 = v2859;

    // 0x142922d88: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3181;

    // 0x142922dac: add rdi, rcx
    rdi = v6987;

    // 0x142922de4: mov rsi, r15
    rsi = v6939;

    // 0x142922de7: xor rsi, rax
    rsi = v7052;

    // 0x142922dee: mov rcx, rsi
    rcx = v7063;

    // 0x142922df5: mov rdx, rsi
    rdx = v7063;

    // 0x142922e0c: mov rdi, r15
    rdi = v6939;

    // 0x142922e0f: xor rdi, rsi
    rdi = v7099;

    // 0x142922e16: mov rcx, rdi
    rcx = v7110;

    // 0x142922e1d: mov r8, rdi
    r8 = v7110;

    // 0x142922e3c: mov rsi, r15
    rsi = v6939;

    // 0x142922e3f: xor rsi, rax
    rsi = v7154;

    // 0x142922e46: mov rcx, rsi
    rcx = v7165;

    // 0x142922e4d: mov r9, rsi
    r9 = v7165;

    // 0x142922e78: mov rsi, r15
    rsi = v6939;

    // 0x142922e7b: xor rsi, rax
    rsi = v7221;

    // 0x142922e82: mov rcx, rsi
    rcx = v7232;

    // 0x142922e89: mov r9, rsi
    r9 = v7232;

    // 0x142922ec3: or rcx, rdi
    rcx = v7214;

    // 0x142922edb: mov r9, r15
    r9 = v6939;

    // 0x142922ede: xor r9, rdi
    r9 = v7343;

    // 0x142922ee5: mov rcx, r9
    rcx = v7354;

    // 0x142922eec: mov r11, r9
    r11 = v7354;

    // 0x142922f1e: mov rbx, rcx
    rbx = v7425;

    // 0x142922f2f: mov r8, qword ptr [rbp - 0x138]
    r8 = v3007;

    // 0x142922f36: mov rdx, r8
    rdx = v7447;

    // 0x142922f39: xor rdx, rdi
    rdx = t1;

    // 0x142922f3c: imul rdx, rdi
    rdx = t2;

    // 0x142922f40: mov rcx, rdx
    rcx = v7458;

    // 0x142922f43: shr rcx, 0x3c
    rcx = t3;

    // 0x142922f47: mov rsi, rdx
    rsi = v7458;

    // 0x142922f4a: shr rsi, 0x20
    rsi = t4;

    // 0x142922f4e: shr rsi, cl
    rsi = t5;

    // 0x142922f51: xor rsi, rdx
    rsi = t6;

    // 0x142922f5e: mov r11, r8
    r11 = v7447;

    // 0x142922f61: xor r11, r9
    r11 = t7;

    // 0x142922f64: imul r11, r9
    r11 = t8;

    // 0x142922f68: mov rcx, r11
    rcx = v7505;

    // 0x142922f6b: shr rcx, 0x3c
    rcx = t9;

    // 0x142922f6f: mov rdx, r11
    rdx = v7505;

    // 0x142922f72: shr rdx, 0x20
    rdx = t10;

    // 0x142922f76: shr rdx, cl
    rdx = t11;

    // 0x142922f79: imul rsi, rdi
    rsi = t12;

    // 0x142922f7d: xor rdx, r11
    rdx = t13;

    // 0x142922f80: imul rdx, r9
    rdx = t14;

    // 0x142922f84: xor rsi, rdx
    rsi = t15;

    // 0x142922f91: mov r9, r8
    r9 = v7447;

    // 0x142922f94: xor r9, rdi
    r9 = t16;

    // 0x142922f97: imul r9, rdi
    r9 = t17;

    // 0x142922f9b: mov rcx, r9
    rcx = v7567;

    // 0x142922f9e: shr rcx, 0x3c
    rcx = t18;

    // 0x142922fa2: mov r11, r9
    r11 = v7567;

    // 0x142922fa5: shr r11, 0x20
    r11 = t19;

    // 0x142922fa9: shr r11, cl
    r11 = t20;

    // 0x142922fb6: xor rcx, rsi
    rcx = t21;

    // 0x142922fb9: mov r13, rcx
    r13 = v7598;

    // 0x142922fc3: xor r11, r9
    r11 = t22;

    // 0x142922fc6: imul r11, rdi
    r11 = t23;

    // 0x142922fca: xor r11, rdx
    r11 = t24;

    // 0x142922fd7: xor rcx, r11
    rcx = t25;

    // 0x142922fde: imul rax, rbx
    rax = v7308;

    // 0x142922fe4: or rcx, r13
    rcx = t26;

    // 0x142922fe7: sete sil
    rsi = t27;

    // 0x142922ff5: mov r9, r8
    r9 = v7447;

    // 0x142922ff8: mov rbx, r8
    rbx = v7447;

    // 0x142922ffb: xor r9, rdi
    r9 = t28;

    // 0x142922ffe: imul r9, rdi
    r9 = t29;

    // 0x142923002: mov rcx, r9
    rcx = v7689;

    // 0x142923005: shr rcx, 0x3c
    rcx = t30;

    // 0x142923009: mov r11, r9
    r11 = v7689;

    // 0x14292300c: shr r11, 0x20
    r11 = t31;

    // 0x142923010: shr r11, cl
    r11 = t32;

    // 0x142923013: xor r11, r9
    r11 = t33;

    // 0x142923016: imul r11, rdi
    r11 = t34;

    // 0x14292301a: xor r11, rdx
    r11 = t35;

    // 0x142923029: xor rdi, r11
    rdi = t36;

    // 0x142923033: sete cl
    rcx = t37;

    // 0x142923036: mov r8, rcx
    r8 = v7763;

    // 0x142923043: mov r9, rbx
    r9 = v7680;

    // 0x142923046: xor r9, rdi
    r9 = t38;

    // 0x142923049: imul r9, rdi
    r9 = t39;

    // 0x14292304d: mov rcx, r9
    rcx = v7778;

    // 0x142923050: shr rcx, 0x3c
    rcx = t40;

    // 0x142923054: mov r11, r9
    r11 = v7778;

    // 0x142923057: shr r11, 0x20
    r11 = t41;

    // 0x14292305b: shr r11, cl
    r11 = t42;

    // 0x14292305e: and r8d, esi
    r8 = t43;

    // 0x142923065: xor r11, r9
    r11 = t44;

    // 0x142923068: imul r11, rdi
    r11 = t45;

    // 0x14292306c: xor r11, rdx
    r11 = t46;

    // 0x14292306f: sub r11, rax
    r11 = t47;

    // 0x14292307c: add rdx, r11
    rdx = t48;

    // 0x14292307f: imul rdx, r8
    rdx = t49;

    // 0x14292308d: mov r8, qword ptr [rbp - 0x30]
    r8 = v3046;

    // 0x142923091: mov r9, r8
    r9 = v7868;

    // 0x142923094: xor r9, rdi
    r9 = t50;

    // 0x142923097: imul r9, rdi
    r9 = t51;

    // 0x14292309b: mov rcx, r9
    rcx = v7879;

    // 0x14292309e: shr rcx, 0x3c
    rcx = t52;

    // 0x1429230a2: mov rsi, r9
    rsi = v7879;

    // 0x1429230a5: shr rsi, 0x20
    rsi = t53;

    // 0x1429230a9: shr rsi, cl
    rsi = t54;

    // 0x1429230ac: add rdx, rax
    rdx = t55;

    // 0x1429230af: xor rsi, r9
    rsi = t56;

    // 0x1429230b2: imul rsi, rdi
    rsi = t57;

    // 0x1429230c0: mov r9, r8
    r9 = v7868;

    // 0x1429230c3: xor r9, rdi
    r9 = t58;

    // 0x1429230c6: imul r9, rdi
    r9 = t59;

    // 0x1429230ca: mov rcx, r9
    rcx = v7938;

    // 0x1429230cd: shr rcx, 0x3c
    rcx = t60;

    // 0x1429230d1: mov rax, r9
    rax = v7938;

    // 0x1429230d4: shr rax, 0x20
    rax = t61;

    // 0x1429230d8: shr rax, cl
    rax = t62;

    // 0x1429230db: xor rax, r9
    rax = t63;

    // 0x1429230de: imul rax, rdi
    rax = t64;

    // 0x1429230e2: xor rsi, rax
    rsi = t65;

    // 0x1429230ef: xor rcx, rsi
    rcx = t66;

    // 0x1429230f2: mov r11, rcx
    r11 = v7987;

    // 0x142923106: mov rdi, r8
    rdi = v7868;

    // 0x142923109: xor rdi, rsi
    rdi = t67;

    // 0x14292310c: imul rdi, rsi
    rdi = t68;

    // 0x142923110: mov rcx, rdi
    rcx = v8018;

    // 0x142923113: shr rcx, 0x3c
    rcx = t69;

    // 0x142923117: mov r9, rdi
    r9 = v8018;

    // 0x14292311a: shr r9, 0x20
    r9 = t70;

    // 0x14292311e: shr r9, cl
    r9 = t71;

    // 0x142923121: xor r9, rdi
    r9 = t72;

    // 0x142923124: imul r9, rsi
    r9 = t73;

    // 0x142923128: xor r9, rax
    r9 = t74;

    // 0x142923135: xor rdi, r9
    rdi = t75;

    // 0x14292313f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3166;

    // 0x142923152: sub r9, rdx
    r9 = t76;

    // 0x14292315c: imul r9, rcx
    r9 = v8098;

    // 0x142923160: mov r13, r9
    r13 = v8119;

    // 0x142923163: mov rcx, r11
    rcx = v7994;

    // 0x142923166: or rcx, rdi
    rcx = t77;

    // 0x142923169: sete bl
    rbx = t78;

    // 0x14292316c: and bl, sil
    rbx = t79;

    // 0x142923179: mov rdi, r8
    rdi = v7868;

    // 0x14292317c: xor rdi, rsi
    rdi = t80;

    // 0x14292317f: imul rdi, rsi
    rdi = t81;

    // 0x142923183: mov rcx, rdi
    rcx = v8154;

    // 0x142923186: shr rcx, 0x3c
    rcx = t82;

    // 0x14292318a: mov r9, rdi
    r9 = v8154;

    // 0x14292318d: shr r9, 0x20
    r9 = t83;

    // 0x142923191: shr r9, cl
    r9 = t84;

    // 0x142923194: xor r9, rdi
    r9 = t85;

    // 0x142923197: imul r9, rsi
    r9 = t86;

    // 0x14292319b: xor r9, rax
    r9 = t87;

    // 0x1429231a8: xor rcx, r9
    rcx = t88;

    // 0x1429231b7: sete sil
    rsi = t89;

    // 0x1429231bb: movzx ecx, bl
    rcx = t90;

    // 0x1429231be: and esi, ecx
    rsi = t91;

    // 0x1429231c0: mov r9, rsi
    r9 = v8230;

    // 0x1429231d1: xor r8, rsi
    r8 = t92;

    // 0x1429231d4: imul r8, rsi
    r8 = t93;

    // 0x1429231d8: mov rcx, r8
    rcx = v8259;

    // 0x1429231db: shr rcx, 0x3c
    rcx = t94;

    // 0x1429231df: mov rdi, r8
    rdi = v8259;

    // 0x1429231e2: shr rdi, 0x20
    rdi = t95;

    // 0x1429231e6: shr rdi, cl
    rdi = t96;

    // 0x1429231e9: xor rdi, r8
    rdi = t97;

    // 0x1429231ec: imul rdi, rsi
    rdi = t98;

    // 0x1429231f0: xor rdi, rax
    rdi = t99;

    // 0x1429231fa: mov rax, rdi
    rax = v8299;

    // 0x1429231fd: sub rax, rdx
    rax = t100;

    // 0x142923200: sub rax, r13
    rax = t101;

    // 0x14292320d: add rsi, rax
    rsi = t102;

    // 0x142923210: add r13, rdx
    r13 = t103;

    // 0x14292321d: mov rdi, r15
    rdi = v6939;

    // 0x142923220: xor rdi, rdx
    rdi = v8353;

    // 0x142923227: mov rcx, rdi
    rcx = v8364;

    // 0x14292322e: mov rax, rdi
    rax = v8364;

    // 0x142923238: imul rsi, r9
    rsi = t104;

    // 0x14292323c: add r13, rsi
    r13 = t105;

    // 0x142923254: mov rsi, r15
    rsi = v6939;

    // 0x142923257: xor rsi, rdx
    rsi = v8427;

    // 0x14292325e: mov rcx, rsi
    rcx = v8438;

    // 0x142923265: mov r9, rsi
    r9 = v8438;

    // 0x142923276: mov r11, r14
    r11 = v6943;

    // 0x14292327c: mov r14, qword ptr [rbp - 0x78]
    r14 = v2908;

    // 0x14292328d: sub r12, r13
    r12 = t106;

    // 0x1429232b2: setne bl
    rbx = t107;

    // 0x1429232c2: mov rsi, r15
    rsi = v6939;

    // 0x1429232c5: xor rsi, rdx
    rsi = v8551;

    // 0x1429232cc: mov rcx, rsi
    rcx = v8562;

    // 0x1429232d3: mov r9, rsi
    r9 = v8562;

    // 0x1429232fb: setne r13b
    r13 = t108;

    // 0x14292330d: mov rsi, r15
    rsi = v6939;

    // 0x142923310: xor rsi, rdx
    rsi = v8635;

    // 0x142923317: mov rcx, rsi
    rcx = v8646;

    // 0x14292331e: mov r9, rsi
    r9 = v8646;

    // 0x142923332: or r13b, bl
    r13 = t108;

    // 0x14292334b: setne bl
    rbx = t107;

    // 0x14292336b: mov rax, r15
    rax = v6939;

    // 0x142923372: mov r8, qword ptr [rbp - 0x160]
    r8 = v3033;

    // 0x142923379: imul rdx, r8
    rdx = t109;

    // 0x14292337d: mov rcx, rdx
    rcx = v8766;

    // 0x142923380: shr rcx, 0x28
    rcx = t110;

    // 0x142923384: add ecx, eax
    rcx = t111;

    // 0x142923386: or r13b, bl
    r13 = t108;

    // 0x142923389: and r13b, r14b
    r13 = t112;

    // 0x14292338c: mov rax, rdx
    rax = v8766;

    // 0x142923399: and rax, rdi
    rax = t113;

    // 0x14292339c: lea rsi, [rdx + r15]
    rsi = v8766;

    // 0x1429233a0: and rsi, rdi
    rsi = t114;

    // 0x1429233a9: lea rax, [rdx + r15 - 1]
    rax = t115;

    // 0x1429233b9: and rax, rdi
    rax = t116;

    // 0x1429233bf: lea edi, [rcx + r9]
    rdi = t111;

    // 0x1429233c3: adc ecx, r9d
    rcx = t117;

    // 0x1429233e0: dec ecx
    rcx = t118;

    // 0x1429233e2: shr ecx, 0x17
    rcx = t119;

    // 0x1429233e5: and ecx, 1
    rcx = t120;

    // 0x1429233e8: mov r14, r15
    r14 = v6939;

    // 0x1429233ef: mov r15, r11
    r15 = v8889;

    // 0x1429233f2: add r15, r8
    r15 = t121;

    // 0x1429233f5: shr r15, 0x3f
    r15 = t122;

    // 0x1429233f9: xor r15d, r14d
    r15 = t123;

    // 0x1429233ff: xor bl, cl
    rbx = t124;

    // 0x142923401: and bl, r15b
    rbx = t125;

    // 0x142923404: xor bl, cl
    rbx = t126;

    // 0x142923406: shl rdi, 0x28
    rdi = t127;

    // 0x14292340a: or rdi, rsi
    rdi = t128;

    // 0x142923417: mov rsi, rdi
    rsi = v8985;

    // 0x14292341a: xor rsi, r9
    rsi = t129;

    // 0x14292341d: imul rsi, r9
    rsi = t130;

    // 0x142923421: mov rcx, rsi
    rcx = v9003;

    // 0x142923424: shr rcx, 0x3c
    rcx = t131;

    // 0x142923428: mov rax, rsi
    rax = v9003;

    // 0x14292342b: shr rax, 0x20
    rax = t132;

    // 0x14292342f: shr rax, cl
    rax = t133;

    // 0x142923432: xor rax, rsi
    rax = t134;

    // 0x14292343f: mov rdx, rdi
    rdx = v8985;

    // 0x142923442: xor rdx, r8
    rdx = t135;

    // 0x142923445: imul rdx, r8
    rdx = t136;

    // 0x142923449: mov rcx, rdx
    rcx = v9050;

    // 0x14292344c: shr rcx, 0x3c
    rcx = t137;

    // 0x142923450: mov rsi, rdx
    rsi = v9050;

    // 0x142923453: shr rsi, 0x20
    rsi = t138;

    // 0x142923457: shr rsi, cl
    rsi = t139;

    // 0x14292345a: imul rax, r9
    rax = t140;

    // 0x14292345e: xor rsi, rdx
    rsi = t141;

    // 0x142923461: imul rsi, r8
    rsi = t142;

    // 0x142923465: xor rax, rsi
    rax = t143;

    // 0x142923472: mov r8, rdi
    r8 = v8985;

    // 0x142923475: xor r8, rdx
    r8 = t144;

    // 0x142923478: imul r8, rdx
    r8 = t145;

    // 0x14292347c: mov rcx, r8
    rcx = v9112;

    // 0x14292347f: shr rcx, 0x3c
    rcx = t146;

    // 0x142923483: mov r9, r8
    r9 = v9112;

    // 0x142923486: shr r9, 0x20
    r9 = t147;

    // 0x14292348a: shr r9, cl
    r9 = t148;

    // 0x142923497: xor rcx, rax
    rcx = t149;

    // 0x14292349a: xor r9, r8
    r9 = t150;

    // 0x14292349d: imul r9, rdx
    r9 = t151;

    // 0x1429234a1: xor r9, rsi
    r9 = t152;

    // 0x1429234ae: xor rax, r9
    rax = t153;

    // 0x1429234b1: or rax, rcx
    rax = t154;

    // 0x1429234be: xor rdi, rdx
    rdi = t155;

    // 0x1429234c1: imul rdi, rdx
    rdi = t156;

    // 0x1429234c5: mov rcx, rdi
    rcx = v9193;

    // 0x1429234c8: shr rcx, 0x3c
    rcx = t157;

    // 0x1429234cc: mov r8, rdi
    r8 = v9193;

    // 0x1429234cf: shr r8, 0x20
    r8 = t158;

    // 0x1429234d3: shr r8, cl
    r8 = t159;

    // 0x1429234d6: xor r8, rdi
    r8 = t160;

    // 0x1429234d9: imul r8, rdx
    r8 = t161;

    // 0x1429234dd: xor r8, rsi
    r8 = t162;

    // 0x1429234ea: xor rcx, r8
    rcx = t163;

    // 0x1429234ed: or rcx, rax
    rcx = t164;

    // 0x1429234f0: not bl
    rbx = t165;

    // 0x1429234f2: setne al
    rax = t166;

    // 0x1429234f5: and al, bl
    rax = t167;

    // 0x1429234f7: xor r14b, al
    r14 = t168;

    // 0x142923504: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4894;

    // 0x14292350b: xor rdi, rsi
    rdi = v9274;

    // 0x142923512: mov rcx, rdi
    rcx = v9285;

    // 0x142923519: mov rdx, rdi
    rdx = v9285;

    // 0x142923520: shr rdx, cl
    rdx = v9300;

    // 0x142923523: and r14b, r15b
    r14 = t169;

    // 0x142923526: add r12, qword ptr [rbp - 0x18]
    r12 = v8397;

    // 0x14292353f: xor r10, rsi
    r10 = v9347;

    // 0x142923546: mov rcx, r10
    rcx = v9356;

    // 0x14292354d: mov rdi, r10
    rdi = v9356;

    // 0x142923575: xor r14b, al
    r14 = t170;

    // 0x142923578: movzx eax, r14b
    rax = t171;

    // 0x14292358f: sub rax, r12
    rax = t172;

    // 0x142923596: mov r8, rcx
    r8 = v9448;

    // 0x14292359d: mov rcx, rdi
    rcx = v9409;

    // 0x1429235a0: sub rcx, r12
    rcx = t173;

    // 0x1429235a3: sub rcx, rax
    rcx = v9484;

    // 0x1429235b0: add rdx, rcx
    rdx = t174;

    // 0x1429235b3: add r12, qword ptr [rbp - 0x178]
    r12 = t175;

    // 0x1429235ba: add r12, rax
    r12 = v9510;

    // 0x1429235c7: add rcx, r12
    rcx = t176;

    // 0x1429235ca: mov r12, qword ptr [rbp - 0x20]
    r12 = v6815;

    // 0x1429235d6: add rcx, rdx
    rcx = v9528;

    // 0x1429235e7: mov r9, qword ptr [rbp - 0x40]
    r9 = v2859;

    // 0x1429235f8: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2805;

    // 0x1429235ff: imul rdx, r11
    rdx = t177;

    // 0x14292360d: mov rsi, rcx
    rsi = v9587;

    // 0x142923613: add rdx, rsi
    rdx = t178;

    // 0x142923616: imul rdx, qword ptr [rbp - 0x70]
    rdx = v9599;

    // 0x14292361b: add rax, rdx
    rax = t179;

    // 0x14292361e: sub r11, rax
    r11 = t180;

    // 0x142923621: add r11, rcx
    r11 = t181;

    // 0x14292363e: mov rdi, r11
    rdi = v9627;

    // 0x142923641: mov r9, qword ptr [rbp - 0x68]
    r9 = v7808;

    // 0x142923645: imul rdi, r9
    rdi = t182;

    // 0x142923649: xor rcx, qword ptr [rbp - 0x138]
    rcx = t183;

    // 0x142923650: add rsi, rcx
    rsi = t184;

    // 0x142923653: sub rsi, rdi
    rsi = t185;

    // 0x142923656: sub rsi, rdx
    rsi = t186;

    // 0x142923659: mov r14, qword ptr [rbp - 0x60]
    r14 = v8106;

    // 0x14292365d: imul rsi, r14
    rsi = v9685;

    // 0x142923661: mov rdx, r11
    rdx = v9627;

    // 0x142923664: sub rdx, rdi
    rdx = t187;

    // 0x142923667: sub rdx, rsi
    rdx = t188;

    // 0x14292366a: mov r11, rdx
    r11 = v9709;

    // 0x14292366d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8501;

    // 0x142923671: or rdx, r12
    rdx = v9538;

    // 0x142923678: or rdx, r8
    rdx = v9469;

    // 0x14292367b: mov r8, rdx
    r8 = v9739;

    // 0x14292367e: mov r15, qword ptr [rbp - 0x58]
    r15 = v8230;

    // 0x142923682: or r8, r15
    r8 = v9748;

    // 0x142923685: imul r8, r11
    r8 = t189;

    // 0x142923689: add rdi, rax
    rdi = t190;

    // 0x14292368c: add rdi, rsi
    rdi = t191;

    // 0x142923699: add rax, rdi
    rax = t192;

    // 0x14292369c: add rax, r8
    rax = t193;

    // 0x1429236b4: mov r13, qword ptr [rbp - 0x130]
    r13 = v2818;

    // 0x1429236bb: imul r10, r13
    r10 = t194;

    // 0x1429236c1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7403;

    // 0x1429236c8: or rsi, qword ptr [rbp - 0xc0]
    rsi = v7323;

    // 0x1429236d2: mov rdi, rax
    rdi = v9832;

    // 0x1429236d5: or rdi, r9
    rdi = v9656;

    // 0x1429236df: imul rdi, r13
    rdi = t195;

    // 0x1429236ed: mov rsi, rdi
    rsi = v9854;

    // 0x1429236f0: imul rsi, r9
    rsi = t196;

    // 0x1429236f4: add rsi, r10
    rsi = t197;

    // 0x1429236fb: imul r11, r13
    r11 = t198;

    // 0x142923706: mov r10, r13
    r10 = v9810;

    // 0x142923709: and r10, rbx
    r10 = t199;

    // 0x14292370c: add r10, r11
    r10 = t200;

    // 0x14292370f: imul rdi, r8
    rdi = t201;

    // 0x142923713: imul r13, r9
    r13 = t202;

    // 0x142923717: mov r11, qword ptr [rbp - 0x40]
    r11 = v2859;

    // 0x14292372f: add r10, r8
    r10 = t203;

    // 0x142923732: add r10, rdi
    r10 = t204;

    // 0x142923735: mov r8, r13
    r8 = v9903;

    // 0x142923738: add r8, rdi
    r8 = t205;

    // 0x14292373b: or r15, r14
    r15 = t206;

    // 0x14292373e: imul r10, r15
    r10 = t207;

    // 0x142923749: add rsi, r10
    rsi = t208;

    // 0x14292374c: sub r8, r10
    r8 = t209;

    // 0x142923753: add r8, rsi
    r8 = v9987;

    // 0x14292375f: mov rdi, qword ptr [rbp - 0x188]
    rdi = v8611;

    // 0x142923771: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8717;

    // 0x142923777: or rdi, qword ptr [rbp - 0x170]
    rdi = v2878;

    // 0x14292377e: mov esi, dword ptr [rbp - 0x18]
    rsi = t171;

    // 0x142923781: mov ebx, esi
    rbx = t171;

    // 0x142923783: xor bl, 1
    rbx = t210;

    // 0x142923786: or rdi, r12
    rdi = v10053;

    // 0x142923789: movzx esi, bl
    rsi = t211;

    // 0x14292378c: or rdi, rsi
    rdi = t212;

    // 0x14292379d: imul rsi, rdi
    rsi = t213;

    // 0x1429237ab: add rdi, rsi
    rdi = t214;

    // 0x1429237ae: imul rdi, qword ptr [rbp - 0x98]
    rdi = t215;

    // 0x1429237bd: mov r9, qword ptr [rbp - 0x198]
    r9 = v8203;

    // 0x1429237c4: or r9, qword ptr [rbp - 0x1a0]
    r9 = t216;

    // 0x1429237cb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2844;

    // 0x1429237d2: sub rdi, rcx
    rdi = t217;

    // 0x1429237d5: mov rsi, r11
    rsi = v9907;

    // 0x1429237e2: mov r8b, byte ptr [rbp - 0x50]
    r8 = t218;

    // 0x1429237e9: or r9, qword ptr [rbp - 0x1a8]
    r9 = t219;

    // 0x1429237f0: setne sil
    rsi = t220;

    // 0x1429237f4: or sil, r8b
    rsi = t220;

    // 0x1429237f7: and sil, bl
    rsi = t221;

    // 0x1429237fa: movzx esi, sil
    rsi = t222;

    // 0x1429237fe: or rsi, rdx
    rsi = v10206;

    // 0x142923801: imul rsi, rdi
    rsi = t223;

    // 0x142923805: add rsi, rcx
    rsi = t224;

    // 0x142923816: mov r8, qword ptr [rbp - 0x180]
    r8 = v6939;

    // 0x14292381d: mov rsi, r8
    rsi = v10240;

    // 0x142923820: xor rsi, rdx
    rsi = v10238;

    // 0x142923827: mov rcx, rsi
    rcx = v10251;

    // 0x14292382e: mov rdi, rsi
    rdi = v10251;

    // 0x142923849: mov rsi, r8
    rsi = v10240;

    // 0x14292384c: xor rsi, rdx
    rsi = v10291;

    // 0x142923853: mov rcx, rsi
    rcx = v10302;

    // 0x142923856: mov r8, rsi
    r8 = v10302;

    // 0x142923882: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v7745;

    // 0x142923889: or rsi, qword ptr [rbp - 0x1b8]
    rsi = t225;

    // 0x142923890: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2994;

    // 0x1429238a7: mov rdx, rcx
    rdx = v10390;

    // 0x1429238aa: or rsi, qword ptr [rbp - 0x80]
    rsi = t226;

    // 0x1429238ae: setne cl
    rcx = t227;

    // 0x1429238b6: or rax, r15
    rax = v9965;

    // 0x1429238cb: mov r10, qword ptr [rbp - 0x88]
    r10 = v5155;

    // 0x1429238d2: mov rax, r10
    rax = v10442;

    // 0x1429238d5: xor rax, rsi
    rax = v10440;

    // 0x1429238dc: mov rcx, rax
    rcx = v10453;

    // 0x1429238e3: mov rdx, rax
    rdx = v10453;

    // 0x1429238fa: mov r8, r10
    r8 = v10442;

    // 0x1429238fd: xor r8, rdi
    r8 = v10489;

    // 0x142923904: mov rcx, r8
    rcx = v10500;

    // 0x14292390b: mov rax, r8
    rax = v10500;

    // 0x14292392d: mov r8, r10
    r8 = v10442;

    // 0x142923930: xor r8, rdi
    r8 = v10551;

    // 0x142923937: mov rcx, r8
    rcx = v10562;

    // 0x14292393e: mov rsi, r8
    rsi = v10562;

    // 0x142923969: mov r8, r10
    r8 = v10442;

    // 0x14292396c: xor r8, rdi
    r8 = v10618;

    // 0x142923973: mov rcx, r8
    rcx = v10629;

    // 0x14292397a: mov rdx, r8
    rdx = v10629;

    // 0x142923991: or rcx, r9
    rcx = v10593;

    // 0x1429239ab: or rax, rcx
    rax = v10667;

    // 0x1429239b7: mov rax, qword ptr [rbp - 0x1c0]
    rax = v5906;

    // 0x1429239d4: mov rdi, rax
    rdi = v10731;

    // 0x1429239d7: xor rdi, rsi
    rdi = v10733;

    // 0x1429239de: mov rcx, rdi
    rcx = v10744;

    // 0x1429239e5: mov rdx, rdi
    rdx = v10744;

    // 0x142923a00: mov rdi, rax
    rdi = v10731;

    // 0x142923a03: xor rdi, rsi
    rdi = v10784;

    // 0x142923a0a: mov rcx, rdi
    rcx = v10795;

    // 0x142923a11: mov r8, rdi
    r8 = v10795;

    // 0x142923a3c: mov r8, rax
    r8 = v10731;

    // 0x142923a3f: xor r8, rdi
    r8 = v10851;

    // 0x142923a46: mov rcx, r8
    rcx = v10862;

    // 0x142923a4d: mov r9, r8
    r9 = v10862;

    // 0x142923a78: xor rax, r8
    rax = v10918;

    // 0x142923a7f: mov rcx, rax
    rcx = v10927;

    // 0x142923a86: mov r9, rax
    r9 = v10927;

    // 0x142923a90: or rdi, rsi
    rdi = v10844;

    // 0x142923aac: or rax, rdi
    rax = v10956;

    // 0x142923ab2: mov r11, rcx
    r11 = v11004;

    // 0x142923ad8: mov rdi, rax
    rdi = v11036;

    // 0x142923adb: xor rdi, rsi
    rdi = v11038;

    // 0x142923ae2: mov rcx, rdi
    rcx = v11049;

    // 0x142923ae9: mov rdx, rdi
    rdx = v11049;

    // 0x142923b04: mov r8, rax
    r8 = v11036;

    // 0x142923b07: xor r8, rsi
    r8 = v11089;

    // 0x142923b0e: mov rcx, r8
    rcx = v11100;

    // 0x142923b15: mov rdi, r8
    rdi = v11100;

    // 0x142923b33: mov r9, rax
    r9 = v11036;

    // 0x142923b36: xor r9, r8
    r9 = v11147;

    // 0x142923b3d: mov rcx, r9
    rcx = v11158;

    // 0x142923b44: mov rsi, r9
    rsi = v11158;

    // 0x142923b6f: xor rax, rdi
    rax = v11214;

    // 0x142923b76: mov rcx, rax
    rcx = v11223;

    // 0x142923b7d: mov r8, rax
    r8 = v11223;

    // 0x142923b94: or rcx, r10
    rcx = v11189;

    // 0x142923bb7: or rax, rcx
    rax = v11261;

    // 0x142923bbd: mov r10, rdx
    r10 = v11318;

    // 0x142923be3: mov r9, rdx
    r9 = v11350;

    // 0x142923be6: xor r9, rdi
    r9 = v11352;

    // 0x142923bed: mov rcx, r9
    rcx = v11363;

    // 0x142923bf4: mov r8, r9
    r8 = v11363;

    // 0x142923c1a: mov r9, rdx
    r9 = v11350;

    // 0x142923c1d: xor r9, rdi
    r9 = v11412;

    // 0x142923c24: mov rcx, r9
    rcx = v11423;

    // 0x142923c2b: mov rsi, r9
    rsi = v11423;

    // 0x142923c56: mov r9, rdx
    r9 = v11350;

    // 0x142923c59: xor r9, r8
    r9 = v11479;

    // 0x142923c60: mov rcx, r9
    rcx = v11490;

    // 0x142923c67: mov r10, r9
    r10 = v11490;

    // 0x142923c92: xor rdx, r9
    rdx = v11546;

    // 0x142923c99: mov rcx, rdx
    rcx = v11555;

    // 0x142923ca0: mov r10, rdx
    r10 = v11555;

    // 0x142923caa: or r8, rdi
    r8 = v11472;

    // 0x142923cc6: or rcx, r8
    rcx = v11584;

    // 0x142923ccc: mov rsi, rdx
    rsi = v11632;

    // 0x142923cd6: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v4612;

    // 0x142923cf3: mov r9, rdx
    r9 = v11664;

    // 0x142923cf6: xor r9, r8
    r9 = v11666;

    // 0x142923cfd: mov rcx, r9
    rcx = v11677;

    // 0x142923d04: mov rdi, r9
    rdi = v11677;

    // 0x142923d29: mov r9, rdx
    r9 = v11664;

    // 0x142923d2c: xor r9, rax
    r9 = v11726;

    // 0x142923d33: mov rcx, r9
    rcx = v11737;

    // 0x142923d3a: mov r8, r9
    r8 = v11737;

    // 0x142923d58: mov r10, rdx
    r10 = v11664;

    // 0x142923d5b: xor r10, r9
    r10 = v11784;

    // 0x142923d62: mov rcx, r10
    rcx = v11795;

    // 0x142923d69: mov rax, r10
    rax = v11795;

    // 0x142923d94: xor rdx, r8
    rdx = v11851;

    // 0x142923d9b: mov rcx, rdx
    rcx = v11860;

    // 0x142923da2: mov r9, rdx
    r9 = v11860;

    // 0x142923db9: or rcx, r11
    rcx = v11826;

    // 0x142923dd3: or rax, rcx
    rax = v11898;

    // 0x142923e06: mov r9, rax
    r9 = v11987;

    // 0x142923e09: xor r9, r8
    r9 = v11989;

    // 0x142923e10: mov rcx, r9
    rcx = v12000;

    // 0x142923e17: mov rdi, r9
    rdi = v12000;

    // 0x142923e2b: mov r11, rax
    r11 = v11987;

    // 0x142923e2e: xor r11, r10
    r11 = v12029;

    // 0x142923e35: mov rcx, r11
    rcx = v12040;

    // 0x142923e3c: mov rsi, r11
    rsi = v12040;

    // 0x142923e6e: mov r9, rax
    r9 = v11987;

    // 0x142923e71: xor r9, rdi
    r9 = v12107;

    // 0x142923e78: mov rcx, r9
    rcx = v12118;

    // 0x142923e7f: mov r10, r9
    r10 = v12118;

    // 0x142923ea0: or rdi, r8
    rdi = v12100;

    // 0x142923ead: xor rax, r8
    rax = v12181;

    // 0x142923eb4: mov rcx, rax
    rcx = v12190;

    // 0x142923ebb: mov r9, rax
    r9 = v12190;

    // 0x142923ede: or rax, rdi
    rax = v12174;

    // 0x142923ee4: mov r11, rcx
    r11 = v12260;

    // 0x142923ef8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3559;

    // 0x142923eff: mov rdi, r10
    rdi = v12277;

    // 0x142923f02: xor rdi, rsi
    rdi = v12275;

    // 0x142923f09: mov rcx, rdi
    rcx = v12288;

    // 0x142923f10: mov rax, rdi
    rax = v12288;

    // 0x142923f2b: mov rdi, r10
    rdi = v12277;

    // 0x142923f2e: xor rdi, rsi
    rdi = v12328;

    // 0x142923f35: mov rcx, rdi
    rcx = v12339;

    // 0x142923f3c: mov r8, rdi
    r8 = v12339;

    // 0x142923f67: mov r8, r10
    r8 = v12277;

    // 0x142923f6a: xor r8, rdi
    r8 = v12395;

    // 0x142923f71: mov rcx, r8
    rcx = v12406;

    // 0x142923f78: mov r9, r8
    r9 = v12406;

    // 0x142923fa3: mov r9, r10
    r9 = v12277;

    // 0x142923fa6: xor r9, r8
    r9 = v12462;

    // 0x142923fad: mov rcx, r9
    rcx = v12473;

    // 0x142923fb0: mov r10, r9
    r10 = v12473;

    // 0x142923fbe: or rdi, rsi
    rdi = v12388;

    // 0x142923fe2: or rcx, rdi
    rcx = v12502;

    // 0x142923fe8: mov r11, rdx
    r11 = v12566;

    // 0x142923ff2: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v5730;

    // 0x14292400f: mov rsi, rdx
    rsi = v12598;

    // 0x142924012: xor rsi, r8
    rsi = v12600;

    // 0x142924019: mov rcx, rsi
    rcx = v12611;

    // 0x142924020: mov rdi, rsi
    rdi = v12611;

    // 0x142924037: mov r10, rdx
    r10 = v12598;

    // 0x14292403a: xor r10, r9
    r10 = v12647;

    // 0x142924041: mov rcx, r10
    rcx = v12658;

    // 0x142924048: mov rsi, r10
    rsi = v12658;

    // 0x14292406a: mov r9, rdx
    r9 = v12598;

    // 0x14292406d: xor r9, r8
    r9 = v12709;

    // 0x142924074: mov rcx, r9
    rcx = v12720;

    // 0x14292407b: mov r10, r9
    r10 = v12720;

    // 0x1429240a9: or rdi, rcx
    rdi = v12751;

    // 0x1429240b6: xor rdx, r8
    rdx = v12792;

    // 0x1429240bd: mov rcx, rdx
    rcx = v12801;

    // 0x1429240c4: mov r9, rdx
    r9 = v12801;

    // 0x1429240ee: or rcx, rdi
    rcx = v12785;

    // 0x142924111: mov r9, rsi
    r9 = v12899;

    // 0x142924114: xor r9, r8
    r9 = v12901;

    // 0x14292411b: mov rcx, r9
    rcx = v12912;

    // 0x142924122: mov rdi, r9
    rdi = v12912;

    // 0x14292413d: mov r10, rsi
    r10 = v12899;

    // 0x142924140: xor r10, r8
    r10 = v12952;

    // 0x142924147: mov rcx, r10
    rcx = v12963;

    // 0x14292414e: mov r9, r10
    r9 = v12963;

    // 0x14292416c: mov r11, rsi
    r11 = v12899;

    // 0x14292416f: xor r11, r10
    r11 = v13010;

    // 0x142924176: mov rcx, r11
    rcx = v13021;

    // 0x14292417d: mov r8, r11
    r8 = v13021;

    // 0x1429241a8: xor rsi, r9
    rsi = v13077;

    // 0x1429241af: mov rcx, rsi
    rcx = v13086;

    // 0x1429241b6: mov r10, rsi
    r10 = v13086;

    // 0x1429241cd: or rcx, rbx
    rcx = v13052;

    // 0x1429241f3: or rsi, rcx
    rsi = v13124;

    // 0x1429241fe: mov rax, qword ptr [rbp - 0x220]
    rax = v4243;

    // 0x14292421e: mov r9, rax
    r9 = v13230;

    // 0x142924221: xor r9, r8
    r9 = v13232;

    // 0x142924228: mov rcx, r9
    rcx = v13243;

    // 0x14292422f: mov rdx, r9
    rdx = v13243;

    // 0x142924251: mov r8, rax
    r8 = v13230;

    // 0x142924254: xor r8, rsi
    r8 = v13292;

    // 0x14292425b: mov rcx, r8
    rcx = v13303;

    // 0x142924262: mov r9, r8
    r9 = v13303;

    // 0x14292428d: mov r8, rax
    r8 = v13230;

    // 0x142924290: xor r8, r10
    r8 = v13359;

    // 0x142924297: mov rcx, r8
    rcx = v13370;

    // 0x14292429e: mov r9, r8
    r9 = v13370;

    // 0x1429242c9: xor rax, r9
    rax = v13426;

    // 0x1429242d0: mov rcx, rax
    rcx = v13435;

    // 0x1429242d7: mov r11, rax
    r11 = v13435;

    // 0x1429242e1: or r8, rsi
    r8 = v13352;

    // 0x1429242fd: or rax, r8
    rax = v13464;

    // 0x14292430b: mov rax, qword ptr [rbp - 0x100]
    rax = v4405;

    // 0x142924328: mov r8, rax
    r8 = v13540;

    // 0x14292432b: xor r8, rdx
    r8 = v13542;

    // 0x142924332: mov rcx, r8
    rcx = v13553;

    // 0x142924339: mov rsi, r8
    rsi = v13553;

    // 0x142924354: mov r11, rax
    r11 = v13540;

    // 0x142924357: xor r11, r8
    r11 = v13593;

    // 0x14292435e: mov rcx, r11
    rcx = v13604;

    // 0x142924365: mov rdx, r11
    rdx = v13604;

    // 0x142924383: mov rbx, rax
    rbx = v13540;

    // 0x142924386: xor rbx, r11
    rbx = v13651;

    // 0x14292438d: mov rcx, rbx
    rcx = v13662;

    // 0x142924394: mov r8, rbx
    r8 = v13662;

    // 0x1429243bf: xor rax, rsi
    rax = v13718;

    // 0x1429243c6: mov rcx, rax
    rcx = v13727;

    // 0x1429243cd: mov r11, rax
    r11 = v13727;

    // 0x1429243e4: or rcx, r12
    rcx = v13693;

    // 0x142924406: or rax, rcx
    rax = v13765;

    // 0x142924414: mov rax, qword ptr [rbp - 0x1f0]
    rax = v6081;

    // 0x142924431: mov r12, rax
    r12 = v13848;

    // 0x142924434: xor r12, rbx
    r12 = v13850;

    // 0x14292443b: mov rcx, r12
    rcx = v13861;

    // 0x142924442: mov r8, r12
    r8 = v13861;

    // 0x142924464: mov r12, rax
    r12 = v13848;

    // 0x142924467: xor r12, rdx
    r12 = v13915;

    // 0x14292446e: mov rcx, r12
    rcx = v13926;

    // 0x142924475: mov rbx, r12
    rbx = v13926;

    // 0x142924493: mov r13, rax
    r13 = v13848;

    // 0x142924496: xor r13, r12
    r13 = v13973;

    // 0x14292449d: mov rcx, r13
    rcx = v13984;

    // 0x1429244a4: mov rdx, r13
    rdx = v13984;

    // 0x1429244cf: xor rax, rbx
    rax = v14040;

    // 0x1429244d6: mov rcx, rax
    rcx = v14049;

    // 0x1429244dd: mov r12, rax
    r12 = v14049;

    // 0x1429244f4: or rcx, rsi
    rcx = v14015;

    // 0x14292450e: or rax, rcx
    rax = v14087;

    // 0x142924545: mov r13, rsi
    r13 = v14170;

    // 0x142924548: xor r13, rdi
    r13 = v14172;

    // 0x14292454f: mov rcx, r13
    rcx = v14183;

    // 0x142924556: mov r8, r13
    r8 = v14183;

    // 0x14292456a: mov rax, rsi
    rax = v14170;

    // 0x14292456d: xor rax, r11
    rax = v14212;

    // 0x142924574: mov rcx, rax
    rcx = v14223;

    // 0x14292457b: mov rdx, rax
    rdx = v14223;

    // 0x1429245ad: mov r8, rsi
    r8 = v14170;

    // 0x1429245b0: xor r8, rax
    r8 = v14290;

    // 0x1429245b7: mov rcx, r8
    rcx = v14301;

    // 0x1429245be: mov r11, r8
    r11 = v14301;

    // 0x1429245df: or rax, rdi
    rax = v14283;

    // 0x1429245ec: xor rsi, rdi
    rsi = v14364;

    // 0x1429245f3: mov rcx, rsi
    rcx = v14373;

    // 0x1429245fa: mov r8, rsi
    r8 = v14373;

    // 0x14292461d: or rcx, rax
    rcx = v14357;

    // 0x14292463f: mov rdi, rsi
    rdi = v14462;

    // 0x142924642: xor rdi, rdx
    rdi = v14464;

    // 0x142924649: mov rcx, rdi
    rcx = v14475;

    // 0x142924650: mov rax, rdi
    rax = v14475;

    // 0x142924675: mov r11, rsi
    r11 = v14462;

    // 0x142924678: xor r11, rdi
    r11 = v14531;

    // 0x14292467f: mov rcx, r11
    rcx = v14542;

    // 0x142924686: mov rdx, r11
    rdx = v14542;

    // 0x1429246a4: mov r11, rsi
    r11 = v14462;

    // 0x1429246a7: xor r11, r9
    r11 = v14589;

    // 0x1429246ae: mov rcx, r11
    rcx = v14600;

    // 0x1429246b5: mov r12, r11
    r12 = v14600;

    // 0x1429246e3: xor rsi, r10
    rsi = v13359;

    // 0x1429246ea: mov rcx, rsi
    rcx = v14672;

    // 0x1429246f1: mov r9, rsi
    r9 = v14672;

    // 0x1429246fb: or rdx, rdi
    rdx = v14631;

    // 0x142924718: or rax, rdx
    rax = v14701;

    // 0x14292472b: mov rax, qword ptr [rbp - 0x210]
    rax = v6254;

    // 0x142924748: mov r8, rax
    r8 = v14791;

    // 0x14292474b: xor r8, rdx
    r8 = v14793;

    // 0x142924752: mov rcx, r8
    rcx = v14804;

    // 0x142924759: mov rdi, r8
    rdi = v14804;

    // 0x14292476d: mov r11, rax
    r11 = v14791;

    // 0x142924770: xor r11, r9
    r11 = v14833;

    // 0x142924777: mov rcx, r11
    rcx = v14844;

    // 0x14292477e: mov r12, r11
    r12 = v14844;

    // 0x1429247b0: mov r9, rax
    r9 = v14791;

    // 0x1429247b3: xor r9, rdx
    r9 = v14911;

    // 0x1429247ba: mov rcx, r9
    rcx = v14922;

    // 0x1429247c1: mov r11, r9
    r11 = v14922;

    // 0x1429247e2: or rdx, r8
    rdx = v14904;

    // 0x1429247ef: xor rax, r8
    rax = v14985;

    // 0x1429247f6: mov rcx, rax
    rcx = v14994;

    // 0x1429247fd: mov r9, rax
    r9 = v14994;

    // 0x142924820: or rax, rdx
    rax = v14978;

    // 0x142924827: mov rax, qword ptr [rbp - 0x230]
    rax = v4801;

    // 0x142924844: mov r9, rdx
    r9 = v15083;

    // 0x142924847: xor r9, rax
    r9 = v15085;

    // 0x14292484e: mov rcx, r9
    rcx = v15096;

    // 0x142924855: mov r8, r9
    r8 = v15096;

    // 0x142924869: mov r11, qword ptr [rbp - 0x208]
    r11 = v6995;

    // 0x142924870: mov r12, qword ptr [rbp - 0x200]
    r12 = v7033;

    // 0x14292488c: mov r9, rdx
    r9 = v15083;

    // 0x14292488f: xor r9, rax
    r9 = v15153;

    // 0x142924896: mov rcx, r9
    rcx = v15164;

    // 0x14292489d: mov r11, r9
    r11 = v15164;

    // 0x1429248c8: mov r9, rdx
    r9 = v15083;

    // 0x1429248cb: xor r9, rax
    r9 = v15220;

    // 0x1429248d2: mov rcx, r9
    rcx = v15231;

    // 0x1429248d9: mov r11, r9
    r11 = v15231;

    // 0x142924904: xor rdx, r9
    rdx = v15287;

    // 0x14292490b: mov rcx, rdx
    rcx = v15296;

    // 0x142924912: mov r11, rdx
    r11 = v15296;

    // 0x14292491c: or rax, r12
    rax = v15213;

    // 0x14292493e: or rcx, rax
    rcx = v15325;

    // 0x142924941: mov r13, qword ptr [rbp - 0x240]
    r13 = v2673;

    // 0x142924948: mov rax, qword ptr [rbp - 0x28]
    rax = v9549;

    // 0x142924950: mov rax, qword ptr [rbp - 0x90]
    rax = v9787;

    // 0x14292495b: mov rax, qword ptr [rbp - 0x130]
    rax = v10007;

    // 0x142924966: mov rax, qword ptr [rbp - 0x98]
    rax = v10116;

    // 0x142924971: mov rax, qword ptr [rbp - 0x50]
    rax = v10219;

    // 0x14292498d: mov r9, qword ptr [rbp - 0x80]
    r9 = v10425;

    // 0x142924991: add r9, qword ptr [rbp - 0xa0]
    r9 = v10351;

    // 0x1429249d7: mov r8, r9
    r8 = v15476;

    // 0x1429249da: add rcx, rsi
    rcx = v15495;

    // 0x1429249dd: add rax, rsi
    rax = v15501;

    // 0x1429249e0: add rdx, rsi
    rdx = v15507;

    // 0x1429249e3: mov r9, qword ptr [rbp - 0x38]
    r9 = v8501;

    // 0x1429249eb: sub rax, rcx
    rax = v15531;

    // 0x1429249ee: sub rdx, rcx
    rdx = v15539;

    // 0x1429249f1: add rcx, r8
    rcx = v15521;

    // 0x1429249f4: mov r15, qword ptr [rbp - 0x48]
    r15 = v9448;

    // 0x1429249fc: sub rdx, rax
    rdx = v15561;

    // 0x1429249ff: add rcx, rax
    rcx = v15569;

    // 0x142924a0f: mov r11, qword ptr [rbp - 0x20]
    r11 = v9538;

    // 0x142924a17: add rax, rdx
    rax = v15611;

    // 0x142924a2b: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3007;

    // 0x142924a32: imul rax, rdx
    rax = t228;

    // 0x142924a40: imul rcx, rdx
    rcx = t229;

    // 0x142924a4e: add rdx, rcx
    rdx = t230;

    // 0x142924a5b: add rcx, rax
    rcx = t231;

    // 0x142924a5e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10082;

    // 0x142924a62: imul rdx, rsi
    rdx = t232;

    // 0x142924a66: add rcx, rdx
    rcx = t233;

    // 0x142924a7a: imul rax, rsi
    rax = t234;

    // 0x142924a88: add r8, rax
    r8 = t235;

    // 0x142924a8b: imul r8, qword ptr [rbp - 0x248]
    r8 = t236;

    // 0x142924a9d: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3033;

    // 0x142924aa4: mov rcx, rsi
    rcx = v15715;

    // 0x142924aa7: imul rcx, rax
    rcx = t237;

    // 0x142924aab: add rax, rcx
    rax = t238;

    // 0x142924aae: inc rax
    rax = t239;

    // 0x142924abf: mov rdx, rsi
    rdx = v15715;

    // 0x142924ac2: mov r9, rsi
    r9 = v15715;

    // 0x142924ac5: imul rdx, rcx
    rdx = t240;

    // 0x142924ac9: sub rdx, rax
    rdx = v15748;

    // 0x142924acc: lea rsi, [rdx + rcx]
    rsi = t241;

    // 0x142924ad0: inc rsi
    rsi = t242;

    // 0x142924ad7: add rsi, rax
    rsi = v15738;

    // 0x142924ada: add r9, rsi
    r9 = v15746;

    // 0x142924ae4: add rsi, r9
    rsi = v15781;

    // 0x142924aef: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11004;

    // 0x142924b05: mov rax, qword ptr [rbp - 0xa8]
    rax = v11318;

    // 0x142924b18: mov rax, qword ptr [rbp - 0xd8]
    rax = v11632;

    // 0x142924b24: mov rax, qword ptr [rbp - 0xc8]
    rax = v11941;

    // 0x142924b34: mov rax, qword ptr [rbp - 0xe8]
    rax = v12260;

    // 0x142924b41: mov r9, rax
    r9 = v15924;

    // 0x142924b4e: and rcx, rax
    rcx = v15933;

    // 0x142924b54: mov r9, qword ptr [rbp - 0xf0]
    r9 = v12566;

    // 0x142924b62: mov r11, r9
    r11 = v15959;

    // 0x142924b6f: and rcx, r9
    rcx = v15968;

    // 0x142924b86: and rcx, r11
    rcx = v15999;

    // 0x142924bd8: and r14, rax
    r14 = v15933;

    // 0x142924be5: and r14, r9
    r14 = v15968;

    // 0x142924bf1: and r14, r11
    r14 = v15999;

    // 0x142924c16: mov rax, rcx
    rax = v16008;

    // 0x142924c1c: mov r9, rax
    r9 = v16234;

    // 0x142924c29: mov rax, qword ptr [rbp - 0x170]
    rax = v2878;

    // 0x142924c3f: mov r12, qword ptr [rbp - 0x78]
    r12 = v2908;

    // 0x142924c4f: or rbx, rax
    rbx = v16306;

    // 0x142924c6a: mov rax, rcx
    rax = v16008;

    // 0x142924c70: mov rdi, rax
    rdi = v16330;

    // 0x142924c7d: add rdi, qword ptr [rbp - 0x250]
    rdi = v16335;

    // 0x142924c84: adc r11, qword ptr [rbp - 0x258]
    r11 = v16349;

    // 0x142924c8b: imul r11, rbx
    r11 = v16365;

    // 0x142924c8f: imul rdi, rbx
    rdi = v16357;

    // 0x142924cb4: mov rax, qword ptr [rbp - 0x120]
    rax = v6411;

    // 0x142924cc3: mov r15, rax
    r15 = v16442;

    // 0x142924cde: mov rax, rcx
    rax = v16008;

    // 0x142924d03: add rax, r9
    rax = v16381;

    // 0x142924d25: mov rdi, qword ptr [rbp - 0x260]
    rdi = v3085;

    // 0x142924d2c: imul rdx, rdi
    rdx = t243;

    // 0x142924d30: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9836;

    // 0x142924d37: imul r8, rdi
    r8 = t244;

    // 0x142924d49: imul rax, r8
    rax = t245;

    // 0x142924d4d: add rax, rdx
    rax = t246;

    // 0x142924d50: imul rsi, rdi
    rsi = t247;

    // 0x142924d5b: and rdx, rdi
    rdx = t248;

    // 0x142924d5e: add rdx, rsi
    rdx = t249;

    // 0x142924d61: imul r8, rcx
    r8 = t250;

    // 0x142924d65: add rdx, qword ptr [rbp - 0xc0]
    rdx = t251;

    // 0x142924d6c: add rdx, r8
    rdx = t252;

    // 0x142924d6f: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t253;

    // 0x142924d77: add rax, rdx
    rax = t254;

    // 0x142924d7a: sub r8, rdx
    r8 = t255;

    // 0x142924d87: imul rcx, rdi
    rcx = t256;

    // 0x142924d95: imul rdx, rdi
    rdx = t257;

    // 0x142924da3: imul rsi, rdi
    rsi = t258;

    // 0x142924da7: add rcx, r8
    rcx = t259;

    // 0x142924daa: add rdx, r8
    rdx = t260;

    // 0x142924dad: add rsi, r8
    rsi = t261;

    // 0x142924db0: mov r10, qword ptr [rbp - 0x38]
    r10 = v8501;

    // 0x142924db8: add rax, rcx
    rax = v16636;

    // 0x142924dbb: sub rdx, rcx
    rdx = v16678;

    // 0x142924dbe: sub rsi, rcx
    rsi = v16686;

    // 0x142924dc1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9448;

    // 0x142924dc9: add rax, rdx
    rax = v16700;

    // 0x142924dcc: sub rsi, rdx
    rsi = v16716;

    // 0x142924dcf: mov r15, qword ptr [rbp - 0x20]
    r15 = v9538;

    // 0x142924dd7: add rsi, rax
    rsi = v16730;

    // 0x142924df2: mov r9, qword ptr [rbp - 0x70]
    r9 = v7425;

    // 0x142924df6: imul rax, r9
    rax = v16773;

    // 0x142924dfa: mov r11, qword ptr [rbp - 0x168]
    r11 = v2981;

    // 0x142924e05: mov rdx, qword ptr [rbp - 0x228]
    rdx = v8299;

    // 0x142924e0c: sub rdx, rsi
    rdx = t262;

    // 0x142924e19: add rcx, rdx
    rcx = t263;

    // 0x142924e1c: mov r14, qword ptr [rbp - 0x58]
    r14 = v8230;

    // 0x142924e20: imul rcx, r14
    rcx = t264;

    // 0x142924e24: add rsi, rcx
    rsi = t265;

    // 0x142924e31: sub rdx, rsi
    rdx = t266;

    // 0x142924e38: add rsi, rdx
    rsi = v16817;

    // 0x142924e45: sub rdi, rsi
    rdi = t267;

    // 0x142924e48: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9409;

    // 0x142924e4f: sub r8, rsi
    r8 = t268;

    // 0x142924e56: sub r8, rdi
    r8 = v16859;

    // 0x142924e63: add rsi, r8
    rsi = t269;

    // 0x142924e66: mov r8, qword ptr [rbp - 0x178]
    r8 = v2792;

    // 0x142924e73: add r8, rcx
    r8 = t270;

    // 0x142924e76: add r8, rdx
    r8 = v16907;

    // 0x142924e79: add r8, rdi
    r8 = v16915;

    // 0x142924e86: add rax, r8
    rax = t271;

    // 0x142924e8d: add rax, rsi
    rax = v16933;

    // 0x142924ea1: imul rax, r9
    rax = v16964;

    // 0x142924eaf: imul rdx, r9
    rdx = v16970;

    // 0x142924ec0: imul rcx, qword ptr [rbp - 0x68]
    rcx = t272;

    // 0x142924ec5: sub rdx, rcx
    rdx = t273;

    // 0x142924ed2: add rsi, rdx
    rsi = t274;

    // 0x142924ed5: imul rsi, qword ptr [rbp - 0x60]
    rsi = v17000;

    // 0x142924eda: sub rdx, rsi
    rdx = t275;

    // 0x142924ee7: add rdi, rdx
    rdi = t276;

    // 0x142924eea: imul rdi, r14
    rdi = t277;

    // 0x142924eee: sub rdx, rdi
    rdx = t278;

    // 0x142924efb: add r8, rdx
    r8 = t279;

    // 0x142924f02: sub rdx, r8
    rdx = v17034;

    // 0x142924f0f: add r9, rdx
    r9 = t280;

    // 0x142924f16: sub rdx, r9
    rdx = v17056;

    // 0x142924f23: add r10, rdx
    r10 = t281;

    // 0x142924f2d: add rax, rcx
    rax = t282;

    // 0x142924f30: add rax, rsi
    rax = t283;

    // 0x142924f33: add rax, rdi
    rax = t284;

    // 0x142924f36: add rax, r8
    rax = v17124;

    // 0x142924f39: add rax, r9
    rax = v17132;

    // 0x142924f3c: add rax, r10
    rax = v17140;

    // 0x142924f49: add rcx, rax
    rcx = t285;

    // 0x142924f4c: add rcx, qword ptr [rbp - 0x28]
    rcx = t286;

    // 0x142924f50: mov r12, r13
    r12 = v15382;

    // 0x142924f5a: pop rbp
    rbp = v2057;

    // 0x140494552: mov rsp, r12
    rsp = v17174;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15397;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15410;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15423;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15436;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15615;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15674;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15709;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15801;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v16752;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023c55f: mov ebp, edx
    rbp = t287;

    // 0x14023c561: mov ebx, r8d
    rbx = t288;

    // 0x14023c564: mov rsi, rcx
    rsi = v17202;

    // 0x14023c571: mov rdx, rcx
    rdx = v17202;

    // 0x14023c574: imul rdx, rax
    rdx = t289;

    // 0x14023c578: mov r15, rdx
    r15 = v17384;

    // 0x14023c57b: shr r15, 0x20
    r15 = t290;

    // 0x14023c57f: mov rcx, rdx
    rcx = v17384;

    // 0x14023c582: shr rcx, 0x3c
    rcx = t291;

    // 0x14023c586: shr r15, cl
    r15 = t292;

    // 0x14023c593: xor r15, rdx
    r15 = t293;

    // 0x14023c596: imul r15, rax
    r15 = t294;

    // 0x14023c59a: xor r15, rsi
    r15 = t295;

    // 0x14023c5a7: imul rax, r15
    rax = t296;

    // 0x14023c5b5: xor r14, rsi
    r14 = t297;

    // 0x14023c5b8: xor r14, rax
    r14 = t298;

    // 0x14023c5c5: imul rax, r15
    rax = t299;

    // 0x14023c5d3: xor rdx, rax
    rdx = t300;

    // 0x14023c5d6: imul r12, r15
    r12 = t301;

    // 0x14023c5e1: sub rax, r12
    rax = t302;

    // 0x14023c5e4: mov rcx, r14
    rcx = v17448;

    // 0x14023c5e7: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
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
    *(uint8_t*)0x7fff001fee77 = t310;
    *(uint8_t*)0x7fff001fee76 = t311;
    *(uint8_t*)0x7fff001fee75 = t312;
    *(uint8_t*)0x7fff001fee74 = t313;
    *(uint8_t*)0x7fff001fee73 = t314;
    *(uint8_t*)0x7fff001fee72 = t315;
    *(uint8_t*)0x7fff001fee71 = t316;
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
    *(uint8_t*)0x7fff001fee97 = t317;
    *(uint8_t*)0x7fff001fee96 = t318;
    *(uint8_t*)0x7fff001fee95 = t319;
    *(uint8_t*)0x7fff001fee94 = t320;
    *(uint8_t*)0x7fff001fee93 = t321;
    *(uint8_t*)0x7fff001fee92 = t322;
    *(uint8_t*)0x7fff001fee91 = t323;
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
    *(uint8_t*)0x7fff001feecf = t324;
    *(uint8_t*)0x7fff001feece = t325;
    *(uint8_t*)0x7fff001feecd = t326;
    *(uint8_t*)0x7fff001feecc = t327;
    *(uint8_t*)0x7fff001feecb = t328;
    *(uint8_t*)0x7fff001feeca = t329;
    *(uint8_t*)0x7fff001feec9 = t330;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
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
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t345;
    *(uint8_t*)0x7fff001fef3e = t346;
    *(uint8_t*)0x7fff001fef3d = t347;
    *(uint8_t*)0x7fff001fef3c = t348;
    *(uint8_t*)0x7fff001fef3b = t349;
    *(uint8_t*)0x7fff001fef3a = t350;
    *(uint8_t*)0x7fff001fef39 = t351;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t352;
    *(uint8_t*)0x7fff001fef46 = t353;
    *(uint8_t*)0x7fff001fef45 = t354;
    *(uint8_t*)0x7fff001fef44 = t355;
    *(uint8_t*)0x7fff001fef43 = t356;
    *(uint8_t*)0x7fff001fef42 = t357;
    *(uint8_t*)0x7fff001fef41 = t358;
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
    *(uint8_t*)0x7fff001fef67 = t359;
    *(uint8_t*)0x7fff001fef66 = t360;
    *(uint8_t*)0x7fff001fef65 = t361;
    *(uint8_t*)0x7fff001fef64 = t362;
    *(uint8_t*)0x7fff001fef63 = t363;
    *(uint8_t*)0x7fff001fef62 = t364;
    *(uint8_t*)0x7fff001fef61 = t365;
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
    *(uint8_t*)0x7fff001fef97 = t366;
    *(uint8_t*)0x7fff001fef96 = t367;
    *(uint8_t*)0x7fff001fef95 = t368;
    *(uint8_t*)0x7fff001fef94 = t369;
    *(uint8_t*)0x7fff001fef93 = t370;
    *(uint8_t*)0x7fff001fef92 = t371;
    *(uint8_t*)0x7fff001fef91 = t372;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t373;
    *(uint8_t*)0x7fff001fef9e = t374;
    *(uint8_t*)0x7fff001fef9d = t375;
    *(uint8_t*)0x7fff001fef9c = t376;
    *(uint8_t*)0x7fff001fef9b = t377;
    *(uint8_t*)0x7fff001fef9a = t378;
    *(uint8_t*)0x7fff001fef99 = t379;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t380;
    *(uint8_t*)0x7fff001fefb6 = t381;
    *(uint8_t*)0x7fff001fefb5 = t382;
    *(uint8_t*)0x7fff001fefb4 = t383;
    *(uint8_t*)0x7fff001fefb3 = t384;
    *(uint8_t*)0x7fff001fefb2 = t385;
    *(uint8_t*)0x7fff001fefb1 = t386;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404985ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bfcde: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bfcef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142922227: push rbp
    *(uint8_t*)0x7fff001fee37 = t359;
    *(uint8_t*)0x7fff001fee36 = t360;
    *(uint8_t*)0x7fff001fee35 = t361;
    *(uint8_t*)0x7fff001fee34 = t362;
    *(uint8_t*)0x7fff001fee33 = t363;
    *(uint8_t*)0x7fff001fee32 = t364;
    *(uint8_t*)0x7fff001fee31 = t365;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142922236: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xcf;
    *(uint8_t*)0x7fff001fecbe = 0xbd;
    *(uint8_t*)0x7fff001fecbd = 0x81;
    *(uint8_t*)0x7fff001fecbc = 0x32;
    *(uint8_t*)0x7fff001fecbb = 0x76;
    *(uint8_t*)0x7fff001fecba = 0x35;
    *(uint8_t*)0x7fff001fecb9 = 0x79;
    *(uint64_t*)0x7fff001fecb8 = v2792;

    // 0x142922242: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t387;
    *(uint8_t*)0x7fff001fed66 = t388;
    *(uint8_t*)0x7fff001fed65 = t389;
    *(uint8_t*)0x7fff001fed64 = t390;
    *(uint8_t*)0x7fff001fed63 = t391;
    *(uint8_t*)0x7fff001fed62 = t392;
    *(uint8_t*)0x7fff001fed61 = t393;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x14292224e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t394;
    *(uint8_t*)0x7fff001fed06 = t395;
    *(uint8_t*)0x7fff001fed05 = t396;
    *(uint8_t*)0x7fff001fed04 = t397;
    *(uint8_t*)0x7fff001fed03 = t398;
    *(uint8_t*)0x7fff001fed02 = t399;
    *(uint8_t*)0x7fff001fed01 = t400;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x14292225a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t401;
    *(uint8_t*)0x7fff001fed9e = t402;
    *(uint8_t*)0x7fff001fed9d = t403;
    *(uint8_t*)0x7fff001fed9c = t404;
    *(uint8_t*)0x7fff001fed9b = t405;
    *(uint8_t*)0x7fff001fed9a = t406;
    *(uint8_t*)0x7fff001fed99 = t407;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x142922269: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t408;
    *(uint8_t*)0x7fff001fed96 = t409;
    *(uint8_t*)0x7fff001fed95 = t410;
    *(uint8_t*)0x7fff001fed94 = t411;
    *(uint8_t*)0x7fff001fed93 = t412;
    *(uint8_t*)0x7fff001fed92 = t413;
    *(uint8_t*)0x7fff001fed91 = t414;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x14292228c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd664c1c87f86f703;

    // 0x142922292: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2878;

    // 0x1429222a5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd664c1c87f86f704;

    // 0x1429222ae: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2908;

    // 0x1429222c9: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2857;

    // 0x1429222fc: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v2981;

    // 0x14292230b: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v2994;

    // 0x14292231a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t415;
    *(uint8_t*)0x7fff001fecfe = t416;
    *(uint8_t*)0x7fff001fecfd = t417;
    *(uint8_t*)0x7fff001fecfc = t418;
    *(uint8_t*)0x7fff001fecfb = t419;
    *(uint8_t*)0x7fff001fecfa = t420;
    *(uint8_t*)0x7fff001fecf9 = t421;
    *(uint64_t*)0x7fff001fecf8 = v3007;

    // 0x142922329: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t422;
    *(uint8_t*)0x7fff001febee = t423;
    *(uint8_t*)0x7fff001febed = t424;
    *(uint8_t*)0x7fff001febec = t425;
    *(uint8_t*)0x7fff001febeb = t426;
    *(uint8_t*)0x7fff001febea = t427;
    *(uint8_t*)0x7fff001febe9 = t428;
    *(uint64_t*)0x7fff001febe8 = v3020;

    // 0x142922338: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t429;
    *(uint8_t*)0x7fff001fecd6 = t430;
    *(uint8_t*)0x7fff001fecd5 = t431;
    *(uint8_t*)0x7fff001fecd4 = t432;
    *(uint8_t*)0x7fff001fecd3 = t433;
    *(uint8_t*)0x7fff001fecd2 = t434;
    *(uint8_t*)0x7fff001fecd1 = t435;
    *(uint64_t*)0x7fff001fecd0 = v3033;

    // 0x142922347: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t436;
    *(uint8_t*)0x7fff001fee06 = t437;
    *(uint8_t*)0x7fff001fee05 = t438;
    *(uint8_t*)0x7fff001fee04 = t439;
    *(uint8_t*)0x7fff001fee03 = t440;
    *(uint8_t*)0x7fff001fee02 = t441;
    *(uint8_t*)0x7fff001fee01 = t442;
    *(uint64_t*)0x7fff001fee00 = v3046;

    // 0x142922353: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3059;

    // 0x142922362: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3072;

    // 0x142922371: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t443;
    *(uint8_t*)0x7fff001febd6 = t444;
    *(uint8_t*)0x7fff001febd5 = t445;
    *(uint8_t*)0x7fff001febd4 = t446;
    *(uint8_t*)0x7fff001febd3 = t447;
    *(uint8_t*)0x7fff001febd2 = t448;
    *(uint8_t*)0x7fff001febd1 = t449;
    *(uint64_t*)0x7fff001febd0 = v3085;

    // 0x14292238d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3102;

    // 0x14292239b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6b783cb5f90911b;

    // 0x1429223ae: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6b783cb5f90911c;

    // 0x1429223b4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2859;

    // 0x1429223bb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3166;

    // 0x1429223c5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3181;

    // 0x1429223e6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3220;

    // 0x142922404: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3258;

    // 0x142922411: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3279;

    // 0x142922421: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3298;

    // 0x142922450: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3370;

    // 0x142922462: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922470: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922483: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3469;

    // 0x1429224aa: mov qword ptr [rbp - 0x240], r12
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x7f;
    *(uint8_t*)0x7fff001febf4 = 0xff;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1f;
    *(uint8_t*)0x7fff001febf1 = 0xee;
    *(uint64_t*)0x7fff001febf0 = v2673;

    // 0x1429224bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3559;

    // 0x1429224da: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429224e7: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1429224ed: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922548: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v3796;

    // 0x142922559: mov dword ptr [rbp - 0xd8], ebx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14292255f: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922565: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922573: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1429225c8: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429225d4: mov dword ptr [rbp - 0xa8], ebx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1429225da: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429225e2: mov dword ptr [rbp - 0x13c], eax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x14292262f: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4185;

    // 0x142922636: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292263d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14292264a: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4243;

    // 0x142922695: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4347;

    // 0x14292269c: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429226a0: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429226ab: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4405;

    // 0x142922715: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922720: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4578;

    // 0x142922727: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292272f: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4612;

    // 0x14292278e: mov qword ptr [rbp - 0x238], rbx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v4743;

    // 0x142922795: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292279a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429227a5: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4801;

    // 0x142922824: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4943;

    // 0x142922835: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922869: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292286d: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14292289d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5155;

    // 0x1429228b1: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1429228b7: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429228bb: cmp r11b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429228cf: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x14292290a: mov dword ptr [rbp - 0x144], ebx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x142922910: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922915: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922929: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x142922963: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14292296f: mov dword ptr [rbp - 0x154], edx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x142922975: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922987: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1429229c7: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5661;

    // 0x1429229ce: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429229d8: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429229ef: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5730;

    // 0x142922a2f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922a3b: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5863;

    // 0x142922a42: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922a59: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5906;

    // 0x142922a9c: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922aaf: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6038;

    // 0x142922ab6: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922acc: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6081;

    // 0x142922b11: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922b22: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v6211;

    // 0x142922b29: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922b3f: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6254;

    // 0x142922bba: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922bc3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6411;

    // 0x142922bd4: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v4894;

    // 0x142922c0e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922c43: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v6392;

    // 0x142922c56: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922c5e: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x1;
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x142922c9f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922ca8: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x142922ce6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922cec: mov dword ptr [rbp - 0x118], edx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x142922cfb: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x142922d10: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6815;

    // 0x142922daf: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0xc6;
    *(uint8_t*)0x7fff001fec2e = 0xa2;
    *(uint8_t*)0x7fff001fec2d = 0xbd;
    *(uint8_t*)0x7fff001fec2c = 0x8e;
    *(uint8_t*)0x7fff001fec2b = 0x59;
    *(uint8_t*)0x7fff001fec2a = 0x5a;
    *(uint8_t*)0x7fff001fec29 = 0xa2;
    *(uint64_t*)0x7fff001fec28 = v6995;

    // 0x142922dd3: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x40;
    *(uint8_t*)0x7fff001fec32 = 0x23;
    *(uint8_t*)0x7fff001fec31 = 0xc5;
    *(uint64_t*)0x7fff001fec30 = v7033;

    // 0x142922ead: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x8d;
    *(uint8_t*)0x7fff001fed26 = 0x22;
    *(uint8_t*)0x7fff001fed25 = 0xdf;
    *(uint8_t*)0x7fff001fed24 = 0x67;
    *(uint8_t*)0x7fff001fed23 = 0xac;
    *(uint8_t*)0x7fff001fed22 = 0xc7;
    *(uint8_t*)0x7fff001fed21 = 0x45;
    *(uint64_t*)0x7fff001fed20 = v7288;

    // 0x142922ec6: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7323;

    // 0x142922f0d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7403;

    // 0x142922f21: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7425;

    // 0x142922fbc: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t450;
    *(uint8_t*)0x7fff001fec7e = t451;
    *(uint8_t*)0x7fff001fec7d = t452;
    *(uint8_t*)0x7fff001fec7c = t453;
    *(uint8_t*)0x7fff001fec7b = t454;
    *(uint8_t*)0x7fff001fec7a = t455;
    *(uint8_t*)0x7fff001fec79 = t456;
    *(uint64_t*)0x7fff001fec78 = v7598;

    // 0x142922fda: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t457;
    *(uint8_t*)0x7fff001fedb6 = t458;
    *(uint8_t*)0x7fff001fedb5 = t459;
    *(uint8_t*)0x7fff001fedb4 = t460;
    *(uint8_t*)0x7fff001fedb3 = t461;
    *(uint8_t*)0x7fff001fedb2 = t462;
    *(uint8_t*)0x7fff001fedb1 = t463;
    *(uint64_t*)0x7fff001fedb0 = v7638;

    // 0x14292302c: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t464;
    *(uint8_t*)0x7fff001fec86 = t465;
    *(uint8_t*)0x7fff001fec85 = t466;
    *(uint8_t*)0x7fff001fec84 = t467;
    *(uint8_t*)0x7fff001fec83 = t468;
    *(uint8_t*)0x7fff001fec82 = t469;
    *(uint8_t*)0x7fff001fec81 = t470;
    *(uint64_t*)0x7fff001fec80 = v7745;

    // 0x14292305e: and r8d, esi
    *(bytes<0>*)<sym> = t471;

    // 0x142923061: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t472;
    *(uint8_t*)0x7fff001fedce = t473;
    *(uint8_t*)0x7fff001fedcd = t474;
    *(uint8_t*)0x7fff001fedcc = t475;
    *(uint8_t*)0x7fff001fedcb = t476;
    *(uint8_t*)0x7fff001fedca = t477;
    *(uint8_t*)0x7fff001fedc9 = t478;
    *(uint64_t*)0x7fff001fedc8 = v7808;

    // 0x1429230f5: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t479;
    *(uint8_t*)0x7fff001fec96 = t480;
    *(uint8_t*)0x7fff001fec95 = t481;
    *(uint8_t*)0x7fff001fec94 = t482;
    *(uint8_t*)0x7fff001fec93 = t483;
    *(uint8_t*)0x7fff001fec92 = t484;
    *(uint8_t*)0x7fff001fec91 = t485;
    *(uint64_t*)0x7fff001fec90 = v7987;

    // 0x142923138: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t486;
    *(uint8_t*)0x7fff001fec8e = t487;
    *(uint8_t*)0x7fff001fec8d = t488;
    *(uint8_t*)0x7fff001fec8c = t489;
    *(uint8_t*)0x7fff001fec8b = t490;
    *(uint8_t*)0x7fff001fec8a = t491;
    *(uint8_t*)0x7fff001fec89 = t492;
    *(uint64_t*)0x7fff001fec88 = v8067;

    // 0x142923158: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8106;

    // 0x1429231ab: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t493;
    *(uint8_t*)0x7fff001fec9e = t494;
    *(uint8_t*)0x7fff001fec9d = t495;
    *(uint8_t*)0x7fff001fec9c = t496;
    *(uint8_t*)0x7fff001fec9b = t497;
    *(uint8_t*)0x7fff001fec9a = t498;
    *(uint8_t*)0x7fff001fec99 = t499;
    *(uint64_t*)0x7fff001fec98 = v8203;

    // 0x1429231bb: movzx ecx, bl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x1429231be: and esi, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x1429231c3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t503;
    *(uint8_t*)0x7fff001fedde = t504;
    *(uint8_t*)0x7fff001feddd = t505;
    *(uint8_t*)0x7fff001feddc = t506;
    *(uint8_t*)0x7fff001feddb = t507;
    *(uint8_t*)0x7fff001fedda = t508;
    *(uint8_t*)0x7fff001fedd9 = t509;
    *(uint64_t*)0x7fff001fedd8 = v8230;

    // 0x1429231f3: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = t510;
    *(uint8_t*)0x7fff001fec0e = t511;
    *(uint8_t*)0x7fff001fec0d = t512;
    *(uint8_t*)0x7fff001fec0c = t513;
    *(uint8_t*)0x7fff001fec0b = t514;
    *(uint8_t*)0x7fff001fec0a = t515;
    *(uint8_t*)0x7fff001fec09 = t516;
    *(uint64_t*)0x7fff001fec08 = v8299;

    // 0x14292323f: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v8397;

    // 0x142923293: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8501;

    // 0x1429232ab: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x36;
    *(uint8_t*)0x7fff001feca6 = 0x77;
    *(uint8_t*)0x7fff001feca5 = 0x15;
    *(uint8_t*)0x7fff001feca4 = 0xb4;
    *(uint8_t*)0x7fff001feca3 = 0xd4;
    *(uint8_t*)0x7fff001feca2 = 0x4a;
    *(uint8_t*)0x7fff001feca1 = 0xed;
    *(uint64_t*)0x7fff001feca0 = v8527;

    // 0x1429232b5: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1429232f4: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x7e;
    *(uint8_t*)0x7fff001fecae = 0x19;
    *(uint8_t*)0x7fff001fecad = 0xb1;
    *(uint8_t*)0x7fff001fecac = 0x9a;
    *(uint8_t*)0x7fff001fecab = 0x92;
    *(uint8_t*)0x7fff001fecaa = 0x90;
    *(uint8_t*)0x7fff001feca9 = 0x64;
    *(uint64_t*)0x7fff001feca8 = v8611;

    // 0x1429232ff: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142923341: cmp r9, rax
    *(bytes<0>*)<sym> = 0x40af544540444c14;

    // 0x142923347: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8717;

    // 0x14292334e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142923384: add ecx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1429233a6: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429233ae: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6939;

    // 0x1429233bc: cmp rax, rsi
    *(bytes<0>*)<sym> = t525;

    // 0x1429233c3: adc ecx, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x1429233e0: dec ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1429233e2: shr ecx, 0x17
    *(bytes<0>*)<sym> = t528;

    // 0x1429233e5: and ecx, 1
    *(bytes<0>*)<sym> = t529;

    // 0x1429233f9: xor r15d, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x14292356e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x25;
    *(uint8_t*)0x7fff001fed56 = 0xfc;
    *(uint8_t*)0x7fff001fed55 = 0x4c;
    *(uint8_t*)0x7fff001fed54 = 0x6d;
    *(uint8_t*)0x7fff001fed53 = 0x4;
    *(uint8_t*)0x7fff001fed52 = 0xdf;
    *(uint8_t*)0x7fff001fed51 = 0xa0;
    *(uint64_t*)0x7fff001fed50 = v9409;

    // 0x142923578: movzx eax, r14b
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x14292357c: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t533;
    *(uint8_t*)0x7fff001fee1a = t534;
    *(uint8_t*)0x7fff001fee19 = t535;
    *(uint32_t*)0x7fff001fee18 = v9436;

    // 0x142923599: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9448;

    // 0x1429235d9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t536;
    *(uint8_t*)0x7fff001fee0e = t537;
    *(uint8_t*)0x7fff001fee0d = t538;
    *(uint8_t*)0x7fff001fee0c = t539;
    *(uint8_t*)0x7fff001fee0b = t540;
    *(uint8_t*)0x7fff001fee0a = t541;
    *(uint8_t*)0x7fff001fee09 = t542;
    *(uint64_t*)0x7fff001fee08 = v9549;

    // 0x142923674: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9538;

    // 0x14292369f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t543;
    *(uint8_t*)0x7fff001feda6 = t544;
    *(uint8_t*)0x7fff001feda5 = t545;
    *(uint8_t*)0x7fff001feda4 = t546;
    *(uint8_t*)0x7fff001feda3 = t547;
    *(uint8_t*)0x7fff001feda2 = t548;
    *(uint8_t*)0x7fff001feda1 = t549;
    *(uint64_t*)0x7fff001feda0 = v9787;

    // 0x1429236d8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t550;
    *(uint8_t*)0x7fff001fed66 = t551;
    *(uint8_t*)0x7fff001fed65 = t552;
    *(uint8_t*)0x7fff001fed64 = t553;
    *(uint8_t*)0x7fff001fed63 = t476;
    *(uint8_t*)0x7fff001fed62 = t477;
    *(uint8_t*)0x7fff001fed61 = t478;
    *(uint64_t*)0x7fff001fed60 = v9836;

    // 0x142923728: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9926;

    // 0x142923742: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t554;
    *(uint8_t*)0x7fff001fed86 = t555;
    *(uint8_t*)0x7fff001fed85 = t556;
    *(uint8_t*)0x7fff001fed84 = t557;
    *(uint8_t*)0x7fff001fed83 = t558;
    *(uint8_t*)0x7fff001fed82 = t559;
    *(uint8_t*)0x7fff001fed81 = t560;
    *(uint64_t*)0x7fff001fed80 = v9965;

    // 0x142923756: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t561;
    *(uint8_t*)0x7fff001fed06 = t562;
    *(uint8_t*)0x7fff001fed05 = t563;
    *(uint8_t*)0x7fff001fed04 = t564;
    *(uint8_t*)0x7fff001fed03 = t565;
    *(uint8_t*)0x7fff001fed02 = t566;
    *(uint8_t*)0x7fff001fed01 = t567;
    *(uint64_t*)0x7fff001fed00 = v10007;

    // 0x142923789: movzx esi, bl
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x14292378f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t570;
    *(uint8_t*)0x7fff001fee06 = t571;
    *(uint8_t*)0x7fff001fee05 = t572;
    *(uint8_t*)0x7fff001fee04 = t573;
    *(uint8_t*)0x7fff001fee03 = t574;
    *(uint8_t*)0x7fff001fee02 = t575;
    *(uint8_t*)0x7fff001fee01 = t576;
    *(uint64_t*)0x7fff001fee00 = v10082;

    // 0x1429237b6: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t577;
    *(uint8_t*)0x7fff001fed9e = t578;
    *(uint8_t*)0x7fff001fed9d = t579;
    *(uint8_t*)0x7fff001fed9c = t580;
    *(uint8_t*)0x7fff001fed9b = t581;
    *(uint8_t*)0x7fff001fed9a = t582;
    *(uint8_t*)0x7fff001fed99 = t583;
    *(uint64_t*)0x7fff001fed98 = v10116;

    // 0x1429237dc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xa1;
    *(uint8_t*)0x7fff001fedf6 = 0x4b;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0x9;
    *(uint8_t*)0x7fff001fedf3 = 0xa1;
    *(uint8_t*)0x7fff001fedf2 = 0x40;
    *(uint8_t*)0x7fff001fedf1 = 0xf7;
    *(uint64_t*)0x7fff001fedf0 = v10152;

    // 0x1429237fa: movzx esi, sil
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x142923808: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t586;
    *(uint8_t*)0x7fff001fede6 = t587;
    *(uint8_t*)0x7fff001fede5 = t588;
    *(uint8_t*)0x7fff001fede4 = t589;
    *(uint8_t*)0x7fff001fede3 = t590;
    *(uint8_t*)0x7fff001fede2 = t591;
    *(uint8_t*)0x7fff001fede1 = t592;
    *(uint64_t*)0x7fff001fede0 = v10219;

    // 0x14292387b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x5c;
    *(uint8_t*)0x7fff001fed96 = 0xc6;
    *(uint8_t*)0x7fff001fed95 = 0x28;
    *(uint8_t*)0x7fff001fed94 = 0xd3;
    *(uint8_t*)0x7fff001fed93 = 0xa1;
    *(uint8_t*)0x7fff001fed92 = 0x5f;
    *(uint8_t*)0x7fff001fed91 = 0xa9;
    *(uint64_t*)0x7fff001fed90 = v10351;

    // 0x1429238bd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10425;

    // 0x142923ab5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11004;

    // 0x142923bc0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11318;

    // 0x142923ccf: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11632;

    // 0x142923dde: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11941;

    // 0x142923ee7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12260;

    // 0x142923feb: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12566;

    // 0x1429241fb: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x142924305: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x14292440d: mov dword ptr [rbp - 0x108], r11d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x14292451b: mov dword ptr [rbp - 0x100], r12d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x142924877: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v15129;

    // 0x14292494c: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v15384;

    // 0x142924957: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v15397;

    // 0x142924962: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v15410;

    // 0x14292496d: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t614;
    *(uint8_t*)0x7fff001fee96 = t615;
    *(uint8_t*)0x7fff001fee95 = t616;
    *(uint8_t*)0x7fff001fee94 = t617;
    *(uint8_t*)0x7fff001fee93 = t618;
    *(uint8_t*)0x7fff001fee92 = t619;
    *(uint8_t*)0x7fff001fee91 = t620;
    *(uint64_t*)0x7fff001fee90 = v15423;

    // 0x142924975: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t621;
    *(uint8_t*)0x7fff001feece = t622;
    *(uint8_t*)0x7fff001feecd = t623;
    *(uint8_t*)0x7fff001feecc = t624;
    *(uint8_t*)0x7fff001feecb = t625;
    *(uint8_t*)0x7fff001feeca = t626;
    *(uint8_t*)0x7fff001feec9 = t627;
    *(uint64_t*)0x7fff001feec8 = v15436;

    // 0x142924a1a: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v15615;

    // 0x142924a69: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t628;
    *(uint8_t*)0x7fff001fef3e = t629;
    *(uint8_t*)0x7fff001fef3d = t630;
    *(uint8_t*)0x7fff001fef3c = t631;
    *(uint8_t*)0x7fff001fef3b = t632;
    *(uint8_t*)0x7fff001fef3a = t633;
    *(uint8_t*)0x7fff001fef39 = t634;
    *(uint64_t*)0x7fff001fef38 = v15674;

    // 0x142924c99: mov qword ptr [r13 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t635;
    *(uint8_t*)0x7fff001fef46 = t636;
    *(uint8_t*)0x7fff001fef45 = t637;
    *(uint8_t*)0x7fff001fef44 = t638;
    *(uint8_t*)0x7fff001fef43 = t639;
    *(uint8_t*)0x7fff001fef42 = t640;
    *(uint8_t*)0x7fff001fef41 = t641;
    *(uint64_t*)0x7fff001fef40 = v15709;

    // 0x142924cf4: mov qword ptr [r13 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t642;
    *(uint8_t*)0x7fff001fef66 = t643;
    *(uint8_t*)0x7fff001fef65 = t644;
    *(uint8_t*)0x7fff001fef64 = t645;
    *(uint8_t*)0x7fff001fef63 = t646;
    *(uint8_t*)0x7fff001fef62 = t647;
    *(uint8_t*)0x7fff001fef61 = t648;
    *(uint64_t*)0x7fff001fef60 = v15801;

    // 0x142924d09: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v16521;

    // 0x142924d10: mov qword ptr [r13 + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v16529;

    // 0x142924dda: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v16752;

    // 0x142924e90: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t656;
    *(uint8_t*)0x7fff001fefde = t657;
    *(uint8_t*)0x7fff001fefdd = t658;
    *(uint8_t*)0x7fff001fefdc = t659;
    *(uint8_t*)0x7fff001fefdb = t660;
    *(uint8_t*)0x7fff001fefda = t661;
    *(uint8_t*)0x7fff001fefd9 = t662;
    *(uint64_t*)0x7fff001fefd8 = v16945;

    // 0x140494555: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x14049455a;

    // 0x140494562: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x140494566;

    // 0x14023c551: push r15
    *(uint8_t*)0x7fff001feff7 = t663;
    *(uint8_t*)0x7fff001feff6 = t664;
    *(uint8_t*)0x7fff001feff5 = t665;
    *(uint8_t*)0x7fff001feff4 = t666;
    *(uint8_t*)0x7fff001feff3 = t667;
    *(uint8_t*)0x7fff001feff2 = t668;
    *(uint8_t*)0x7fff001feff1 = t669;
    *(uint64_t*)0x7fff001feff0 = v17238;

    // 0x14023c553: push r14
    *(uint8_t*)0x7fff001fefef = t670;
    *(uint8_t*)0x7fff001fefee = t671;
    *(uint8_t*)0x7fff001fefed = t672;
    *(uint8_t*)0x7fff001fefec = t673;
    *(uint8_t*)0x7fff001fefeb = t674;
    *(uint8_t*)0x7fff001fefea = t675;
    *(uint8_t*)0x7fff001fefe9 = t676;
    *(uint64_t*)0x7fff001fefe8 = v17214;

    // 0x14023c555: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v17212;

    // 0x14023c557: push rsi
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v17222;

    // 0x14023c558: push rdi
    *(uint8_t*)0x7fff001fefd7 = t684;
    *(uint8_t*)0x7fff001fefd6 = t685;
    *(uint8_t*)0x7fff001fefd5 = t686;
    *(uint8_t*)0x7fff001fefd4 = t687;
    *(uint8_t*)0x7fff001fefd3 = t688;
    *(uint8_t*)0x7fff001fefd2 = t689;
    *(uint8_t*)0x7fff001fefd1 = t690;
    *(uint64_t*)0x7fff001fefd0 = v17254;

    // 0x14023c559: push rbp
    *(uint8_t*)0x7fff001fefcf = t691;
    *(uint8_t*)0x7fff001fefce = t692;
    *(uint8_t*)0x7fff001fefcd = t693;
    *(uint8_t*)0x7fff001fefcc = t694;
    *(uint8_t*)0x7fff001fefcb = t695;
    *(uint8_t*)0x7fff001fefca = t696;
    *(uint8_t*)0x7fff001fefc9 = t697;
    *(uint64_t*)0x7fff001fefc8 = v17244;

    // 0x14023c55a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t698;
    *(uint8_t*)0x7fff001fefc6 = t699;
    *(uint8_t*)0x7fff001fefc5 = t700;
    *(uint8_t*)0x7fff001fefc4 = t701;
    *(uint8_t*)0x7fff001fefc3 = t702;
    *(uint8_t*)0x7fff001fefc2 = t703;
    *(uint8_t*)0x7fff001fefc1 = t704;
    *(uint64_t*)0x7fff001fefc0 = v17252;

    // 0x14023c55f: mov ebp, edx
    *(bytes<0>*)<sym> = t705;

    // 0x14023c561: mov ebx, r8d
    *(bytes<0>*)<sym> = t706;

    // 0x14023c5e7: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x23;
    *(uint8_t*)0x7fff001fef99 = 0xc5;
    *(uint64_t*)0x7fff001fef98 = 0x14023c5e9;

    // 0xa558de08e623f8ba: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t707;
    *(uint8_t*)0xa558de08e623f8ba = t707;

    // 0xa558de08e623f8bc: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t708;
    *(uint8_t*)0xa558de08e623f8ba = t708;

    // 0xa558de08e623f8be: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t709;
    *(uint8_t*)0xa558de08e623f8ba = t709;

    // 0xa558de08e623f8c0: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t710;
    *(uint8_t*)0xa558de08e623f8ba = t710;

    // 0xa558de08e623f8c2: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t711;
    *(uint8_t*)0xa558de08e623f8ba = t711;

    // 0xa558de08e623f8c4: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t712;
    *(uint8_t*)0xa558de08e623f8ba = t712;

    // 0xa558de08e623f8c6: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t713;
    *(uint8_t*)0xa558de08e623f8ba = t713;

    // 0xa558de08e623f8c8: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t714;
    *(uint8_t*)0xa558de08e623f8ba = t714;

    // 0xa558de08e623f8ca: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t715;
    *(uint8_t*)0xa558de08e623f8ba = t715;

    // 0xa558de08e623f8cc: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t716;
    *(uint8_t*)0xa558de08e623f8ba = t716;

    // 0xa558de08e623f8ce: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t717;
    *(uint8_t*)0xa558de08e623f8ba = t717;

    // 0xa558de08e623f8d0: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t718;
    *(uint8_t*)0xa558de08e623f8ba = t718;

    // 0xa558de08e623f8d2: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t719;
    *(uint8_t*)0xa558de08e623f8ba = t719;

    // 0xa558de08e623f8d4: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t720;
    *(uint8_t*)0xa558de08e623f8ba = t720;

    // 0xa558de08e623f8d6: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t721;
    *(uint8_t*)0xa558de08e623f8ba = t721;

    // 0xa558de08e623f8d8: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t722;
    *(uint8_t*)0xa558de08e623f8ba = t722;

    // 0xa558de08e623f8da: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t723;
    *(uint8_t*)0xa558de08e623f8ba = t723;

    // 0xa558de08e623f8dc: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t724;
    *(uint8_t*)0xa558de08e623f8ba = t724;

    // 0xa558de08e623f8de: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t725;
    *(uint8_t*)0xa558de08e623f8ba = t725;

    // 0xa558de08e623f8e0: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t726;
    *(uint8_t*)0xa558de08e623f8ba = t726;

    // 0xa558de08e623f8e2: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t727;
    *(uint8_t*)0xa558de08e623f8ba = t727;

    // 0xa558de08e623f8e4: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t728;
    *(uint8_t*)0xa558de08e623f8ba = t728;

    // 0xa558de08e623f8e6: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t729;
    *(uint8_t*)0xa558de08e623f8ba = t729;

    // 0xa558de08e623f8e8: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t730;
    *(uint8_t*)0xa558de08e623f8ba = t730;

    // 0xa558de08e623f8ea: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t731;
    *(uint8_t*)0xa558de08e623f8ba = t731;

    // 0xa558de08e623f8ec: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t732;
    *(uint8_t*)0xa558de08e623f8ba = t732;

    // 0xa558de08e623f8ee: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t733;
    *(uint8_t*)0xa558de08e623f8ba = t733;

    // 0xa558de08e623f8f0: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t734;
    *(uint8_t*)0xa558de08e623f8ba = t734;

    // 0xa558de08e623f8f2: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t735;
    *(uint8_t*)0xa558de08e623f8ba = t735;

    // 0xa558de08e623f8f4: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t736;
    *(uint8_t*)0xa558de08e623f8ba = t736;

    // 0xa558de08e623f8f6: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t737;
    *(uint8_t*)0xa558de08e623f8ba = t737;

    // 0xa558de08e623f8f8: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t738;
    *(uint8_t*)0xa558de08e623f8ba = t738;

    // 0xa558de08e623f8fa: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t739;
    *(uint8_t*)0xa558de08e623f8ba = t739;

    // 0xa558de08e623f8fc: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t740;
    *(uint8_t*)0xa558de08e623f8ba = t740;

    // 0xa558de08e623f8fe: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t741;
    *(uint8_t*)0xa558de08e623f8ba = t741;

    // 0xa558de08e623f900: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t742;
    *(uint8_t*)0xa558de08e623f8ba = t742;

    // 0xa558de08e623f902: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t743;
    *(uint8_t*)0xa558de08e623f8ba = t743;

    // 0xa558de08e623f904: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t744;
    *(uint8_t*)0xa558de08e623f8ba = t744;

    // 0xa558de08e623f906: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t745;
    *(uint8_t*)0xa558de08e623f8ba = t745;

    // 0xa558de08e623f908: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t746;
    *(uint8_t*)0xa558de08e623f8ba = t746;

    // 0xa558de08e623f90a: add byte ptr [rax], al
    *(uint8_t*)0xa558de08e623f8ba = t747;
    *(uint8_t*)0xa558de08e623f8ba = t747;
```
