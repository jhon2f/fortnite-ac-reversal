# Devirtualized pseudocode — chain driver_1404834be

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404834be` |
| seed | `0x590e8a19def62e50` |
| insns_emulated | `4000` |
| expected_insns | `1559` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x11f719deec5b7309` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1429 |
| raw mem_writes | 6403 |
| stmts after lifting | 3154 |
| constant-only writes before fold | 1699 |
| constant-only writes after fold  | 1699 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1063 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff048
   rdx = 0x1fffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x11f719deec5b730b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4605)
    t2 = zext<?>(v4608)
    t3 = zext<?>(v4616)
    t4 = zext<?>(v4619)
    t5 = (v4603 >> 0x1f)
    t6 = zext<?>(v4636)
    t7 = zext<?>(v4641)
    t8 = zext<?>(v4657)
    t9 = (v4658 << 0x1f)
   t10 = (v4620 | v4668)
   t11 = zext<?>(v4682)
   t12 = (v4627 >> 0x3e)
   t13 = concat(extract<63:8>(v4690), (extract<7:0>(v4690) + zext<?>(v4699)))
   t14 = zext<?>(v4793)
   t15 = (v4794 << 0x3e)
   t16 = (v4675 & v4803)
   t17 = (v4805 - v4812)
   t18 = (v4814 + v4796)
   t19 = (v4864 - v4830)
   t20 = (v4880 + v4872)
   t21 = (v4890 + v4830)
   t22 = (v4894 + v2782)
   t23 = (v4902 + 0xffffffffffffffc8)
   t24 = -(v4894)
   t25 = (v7221 ^ v7217)
   t26 = (v7223 * v7217)
   t27 = (v7234 >> 0x3c)
   t28 = (v7243 >> 0x20)
   t29 = (v7245 >> (zext<64>(extract<7:0>(v7236)) & 0x3f))
   t30 = (v7252 ^ v7230)
   t31 = (v7270 * v7217)
   t32 = (v7283 ^ v7281)
   t33 = (v7285 * v7281)
   t34 = (v7296 >> 0x3c)
   t35 = (v7305 >> 0x20)
   t36 = (v7307 >> (zext<64>(extract<7:0>(v7298)) & 0x3f))
   t37 = (v7314 ^ v7292)
   t38 = (v7321 * v7281)
   t39 = (v7328 ^ v7277)
   t40 = (v7341 ^ v7339)
   t41 = (v7345 * v7339)
   t42 = (v7356 >> 0x3c)
   t43 = (v7365 >> 0x20)
   t44 = (v7367 >> (zext<64>(extract<7:0>(v7358)) & 0x3f))
   t45 = (v7381 ^ v7332)
   t46 = (v7374 ^ v7352)
   t47 = (v7390 * v7339)
   t48 = (v7397 ^ v7277)
   t49 = (v7408 ^ v7401)
   t50 = (v7410 | v7383)
   t51 = (v7426 ^ v7424)
   t52 = (v7428 * v7424)
   t53 = (v7439 >> 0x3c)
   t54 = (v7448 >> 0x20)
   t55 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
   t56 = (v7457 ^ v7435)
   t57 = (v7464 * v7424)
   t58 = (v7471 ^ v7277)
   t59 = (v7482 ^ v7475)
   t60 = (v7484 | v7417)
   t61 = concat(0x0, ((v7553 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v7559)
   t63 = (v7582 ^ v7580)
   t64 = (v7584 * v7580)
   t65 = (v7595 >> 0x3c)
   t66 = (v7604 >> 0x20)
   t67 = (v7606 >> (zext<64>(extract<7:0>(v7597)) & 0x3f))
   t68 = (v7613 ^ v7591)
   t69 = (v7620 * v7580)
   t70 = (v7627 ^ v7277)
   t71 = (v7631 - v7659)
   t72 = (v7675 + v7667)
   t73 = (v7689 ^ v7685)
   t74 = (v7691 * v7685)
   t75 = (v7702 >> 0x3c)
   t76 = (v7711 >> 0x20)
   t77 = (v7713 >> (zext<64>(extract<7:0>(v7704)) & 0x3f))
   t78 = (v7720 ^ v7698)
   t79 = (v7736 ^ v7734)
   t80 = (v7740 * v7734)
   t81 = (v7751 >> 0x3c)
   t82 = (v7760 >> 0x20)
   t83 = (v7762 >> (zext<64>(extract<7:0>(v7753)) & 0x3f))
   t84 = (v7727 * v7685)
   t85 = (v7769 ^ v7747)
   t86 = (v7780 * v7734)
   t87 = (v7787 ^ v7776)
   t88 = (v7800 ^ v7798)
   t89 = (v7802 * v7798)
   t90 = (v7813 >> 0x3c)
   t91 = (v7822 >> 0x20)
   t92 = (v7824 >> (zext<64>(extract<7:0>(v7815)) & 0x3f))
   t93 = (v7838 ^ v7791)
   t94 = (v7831 ^ v7809)
   t95 = (v7860 * v7798)
   t96 = (v7867 ^ v7776)
   t97 = (v7878 ^ v7871)
   t98 = (v7677 * v7567)
   t99 = (v7659 + v7898)
  t100 = (v7932 - v7924)
  t101 = (v7959 | v7880)
  t102 = concat(0x776470f9cd0f0a, ((v7966 == 1) ? 0x1 : 0x0))
  t103 = concat(0x776470f9cd0f0a, (((v7966 == 1) ? 0x1 : 0x0) & 0x1))
  t104 = (v7979 ^ v7977)
  t105 = (v7981 * v7977)
  t106 = (v7992 >> 0x3c)
  t107 = (v8001 >> 0x20)
  t108 = (v8003 >> (zext<64>(extract<7:0>(v7994)) & 0x3f))
  t109 = (v8010 ^ v7988)
  t110 = (v8017 * v7977)
  t111 = (v8024 ^ v7776)
  t112 = (v8035 ^ v8028)
  t113 = concat(0x0, ((v8042 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v8060)
  t115 = zext<?>(v8063)
  t116 = (v8086 ^ v8084)
  t117 = (v8088 * v8084)
  t118 = (v8099 >> 0x3c)
  t119 = (v8108 >> 0x20)
  t120 = (v8110 >> (zext<64>(extract<7:0>(v8101)) & 0x3f))
  t121 = (v8117 ^ v8095)
  t122 = (v8124 * v8084)
  t123 = (v8131 ^ v7776)
  t124 = (v8153 - v7924)
  t125 = (v8155 - v7955)
  t126 = (v8171 + v8163)
  t127 = (v8185 ^ v8181)
  t128 = (v8187 * v8181)
  t129 = (v8198 >> 0x3c)
  t130 = (v8207 >> 0x20)
  t131 = (v8209 >> (zext<64>(extract<7:0>(v8200)) & 0x3f))
  t132 = (v8173 * v8071)
  t133 = (v8223 + v7955)
  t134 = (v8229 - v7924)
  t135 = (v8231 - v8227)
  t136 = (v8216 ^ v8194)
  t137 = (v8247 * v8181)
  t138 = (v8260 ^ v8258)
  t139 = (v8262 * v8258)
  t140 = (v8273 >> 0x3c)
  t141 = (v8282 >> 0x20)
  t142 = (v8284 >> (zext<64>(extract<7:0>(v8275)) & 0x3f))
  t143 = (v8291 ^ v8269)
  t144 = (v8298 * v8258)
  t145 = (v8254 ^ v8305)
  t146 = (v8316 ^ v8309)
  t147 = (v7343 ^ v8325)
  t148 = (v8327 * v8325)
  t149 = (v8338 >> 0x3c)
  t150 = (v8347 >> 0x20)
  t151 = (v8349 >> (zext<64>(extract<7:0>(v8340)) & 0x3f))
  t152 = (v8356 ^ v8334)
  t153 = (v8363 * v8325)
  t154 = (v8370 ^ v8305)
  t155 = (v8383 ^ v8381)
  t156 = (v8385 * v8381)
  t157 = (v8396 >> 0x3c)
  t158 = (v8405 >> 0x20)
  t159 = (v8407 >> (zext<64>(extract<7:0>(v8398)) & 0x3f))
  t160 = (v8421 ^ v8374)
  t161 = (v8423 | v8318)
  t162 = (v8414 ^ v8392)
  t163 = (v8437 * v8381)
  t164 = (v8444 ^ v8305)
  t165 = (v8455 ^ v8448)
  t166 = (v8457 | v8430)
  t167 = concat(0x0, ((v8488 == 1) ? 0x1 : 0x0))
  t168 = (v8183 ^ v8503)
  t169 = (v8505 * v8503)
  t170 = (v8516 >> 0x3c)
  t171 = (v8525 >> 0x20)
  t172 = (v8527 >> (zext<64>(extract<7:0>(v8518)) & 0x3f))
  t173 = (v8534 ^ v8512)
  t174 = (v8541 * v8503)
  t175 = (v8548 ^ v8305)
  t176 = (v8552 - v7924)
  t177 = (v8570 - v7955)
  t178 = (v8578 - v8223)
  t179 = (v8602 + v8594)
  t180 = (v8614 + v7898)
  t181 = (v8622 + v8227)
  t182 = (v8638 + v8650)
  t183 = (v8742 * v8738)
  t184 = (v8758 | v7497)
  t185 = (v8750 * v8760)
  t186 = (v8773 - v8767)
  t187 = (v8730 + v8775)
  t188 = (v8767 + v8795)
  t189 = (v8744 - v8808)
  t190 = (v8818 + v8810)
  t191 = (v8834 * v8740)
  t192 = (v8841 - v8808)
  t193 = (v8845 * v8853)
  t194 = (v8826 - v8855)
  t195 = (v8867 + v8859)
  t196 = (v8877 * v8740)
  t197 = (v8885 * v8883)
  t198 = (v8887 - v8808)
  t199 = (v8783 + v8879)
  t200 = (v8899 + v8795)
  t201 = (v8891 - v8855)
  t202 = (v8907 + v8855)
  t203 = (v8974 - v8976)
  t204 = (v8978 * v8771)
  t205 = (v9001 | v8793)
  t206 = (v9025 - v8976)
  t207 = (v9027 - v8997)
  t208 = (v9035 * v9005)
  t209 = (v9043 + v8997)
  t210 = (v8976 + v9047)
  t211 = -(v9047)
  t212 = (v9137 | v8853)
  t213 = (v9144 | v8771)
  t214 = (v9129 * v9160)
  t215 = (v9209 * v9151)
  t216 = (v9221 * v9203)
  t217 = (v9227 - v9217)
  t218 = (v9151 * v8718)
  t219 = (v9289 * v9285)
  t220 = (v9291 + v3835)
  t221 = (v9285 * v9309)
  t222 = (v9311 + v9305)
  t223 = zext<?>(v9341)
  t224 = zext<?>(v9349)
  t225 = (v9366 * v9171)
  t226 = (v9397 * v9399)
  t227 = (v9399 * v9416)
  t228 = zext<?>(v9433)
  t229 = (v9470 >> 0x1f)
  t230 = zext<?>(v9481)
  t231 = zext<?>(v9484)
  t232 = concat(0x0, (((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((~(v9518) & ~(v9522)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v9526)
  t235 = zext<?>(v9537)
  t236 = zext<?>(v9545)
  t237 = zext<?>(v9554)
  t238 = zext<?>(v9563)
  t239 = (v9555 << 0x1f)
  t240 = (v9592 >> 0x3e)
  t241 = concat(0x0, extract<7:0>(v9594))
  t242 = concat(0x0, (((~(v9612) & ~(v9616)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v9620)
  t244 = concat(extract<63:8>(v9621), ((v9634 == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, ((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9634 == 1) ? 0x1 : 0x0)))
  t246 = concat(0x0, (((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9634 == 1) ? 0x1 : 0x0)) | (((~(v9612) & ~(v9616)) == 1) ? 0x1 : 0x0)))
  t247 = concat(extract<63:8>(v9621), (((~(v9654) & ~(v9658)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v9662)
  t249 = zext<?>(v9671)
  t250 = concat(extract<63:8>(v9538), ((v9685 == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, (extract<7:0>(v9594) + (((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9634 == 1) ? 0x1 : 0x0)) | (((~(v9612) & ~(v9616)) == 1) ? 0x1 : 0x0))))
  t252 = concat(0x0, ((((~(v9518) & ~(v9522)) == 1) ? 0x1 : 0x0) & ((v9685 == 1) ? 0x1 : 0x0)))
  t253 = concat(0x0, (((((~(v9518) & ~(v9522)) == 1) ? 0x1 : 0x0) & ((v9685 == 1) ? 0x1 : 0x0)) | (((~(v9654) & ~(v9658)) == 1) ? 0x1 : 0x0)))
  t254 = concat(0x0, ((((((~(v9518) & ~(v9522)) == 1) ? 0x1 : 0x0) & ((v9685 == 1) ? 0x1 : 0x0)) | (((~(v9654) & ~(v9658)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9594)))
  t255 = concat(0x0, ((extract<7:0>(v9594) + (((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9634 == 1) ? 0x1 : 0x0)) | (((~(v9612) & ~(v9616)) == 1) ? 0x1 : 0x0))) - ((((((~(v9518) & ~(v9522)) == 1) ? 0x1 : 0x0) & ((v9685 == 1) ? 0x1 : 0x0)) | (((~(v9654) & ~(v9658)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9594))))
  t256 = zext<?>(v9736)
  t257 = (v9737 << 0x3e)
  t258 = (v9578 & v9746)
  t259 = (v9748 + v9418)
  t260 = (v9755 + v9739)
  t261 = (v9763 * v9771)
  t262 = (v9779 - v9773)
  t263 = (v9787 * v9795)
  t264 = (v9797 + v9773)
  t265 = (v9809 * v9816)
  t266 = (v9822 * v9816)
  t267 = (v9828 + v9801)
  t268 = (v9818 - v9801)
  t269 = (v9824 - v9801)
  t270 = (v9890 * v9892)
  t271 = (v9898 * v9892)
  t272 = (v9922 + v9900)
  t273 = (v9948 + v9941)
  t274 = (v9956 * v9771)
  t275 = (v9894 + v9964)
  t276 = (v9978 - v9964)
  t277 = (v9900 - v9964)
  t278 = (v10002 + v9994)
  t279 = (v9986 * v9795)
  t280 = (v9968 + v10020)
  t281 = (v10004 - v10020)
  t282 = (v10012 - v10020)
  t283 = (v10086 * v10094)
  t284 = (v10114 * v10094)
  t285 = (v10136 | v7880)
  t286 = concat(extract<63:8>(v9771), 0x0)
  t287 = (v10138 | v7840)
  t288 = concat(extract<63:8>(v9882), ((v10165 == 0) ? 0x1 : 0x0))
  t289 = concat(extract<63:8>(v9882), (((v10165 == 0) ? 0x1 : 0x0) & 0xb8))
  t290 = zext<?>(v10331)
  t291 = (v10308 * v10336)
  t292 = (v10361 + v10343)
  t293 = (v10392 * v10094)
  t294 = (v10427 * v10094)
  t295 = -(v10462)
  t296 = (v10464 * v8771)
  t297 = (v10478 - v10462)
  t298 = (v10485 - v10472)
  t299 = (v10501 + v10493)
  t300 = (v10503 * v9795)
  t301 = (v10511 + v10472)
  t302 = (v10462 + v10515)
  t303 = -(v10515)
  t304 = (v10562 + v8135)
  t305 = (v10564 + v10576)
  t306 = (v10576 + v8552)
  t307 = (v10584 * v10600)
  t308 = (v10592 - v10602)
  t309 = (v10622 + v10614)
  t310 = (v10734 * v7560)
  t311 = (v10728 - v10736)
  t312 = (v10748 + v10740)
  t313 = (v10740 - v10758)
  t314 = (v10770 + v10762)
  t315 = (v10772 * v10600)
  t316 = (v10762 - v10780)
  t317 = (v10732 + v10784)
  t318 = (v10804 + v10812)
  t319 = (v10814 + 0x504ec)
  t320 = (v10834 + v10736)
  t321 = (v10842 + v10758)
  t322 = (v10850 + v10780)
  t323 = (v10882 + v10874)
  t324 = (v10884 + v10169)
  t325 = extract<63:56>(v2048)
  t326 = extract<55:48>(v2048)
  t327 = extract<47:40>(v2048)
  t328 = extract<39:32>(v2048)
  t329 = extract<31:24>(v2048)
  t330 = extract<23:16>(v2048)
  t331 = extract<15:8>(v2048)
  t332 = extract<63:56>(v2050)
  t333 = extract<55:48>(v2050)
  t334 = extract<47:40>(v2050)
  t335 = extract<39:32>(v2050)
  t336 = extract<31:24>(v2050)
  t337 = extract<23:16>(v2050)
  t338 = extract<15:8>(v2050)
  t339 = extract<63:56>(v2054)
  t340 = extract<55:48>(v2054)
  t341 = extract<47:40>(v2054)
  t342 = extract<39:32>(v2054)
  t343 = extract<31:24>(v2054)
  t344 = extract<23:16>(v2054)
  t345 = extract<15:8>(v2054)
  t346 = extract<63:56>(v2058)
  t347 = extract<55:48>(v2058)
  t348 = extract<47:40>(v2058)
  t349 = extract<39:32>(v2058)
  t350 = extract<31:24>(v2058)
  t351 = extract<23:16>(v2058)
  t352 = extract<15:8>(v2058)
  t353 = extract<63:56>(v2056)
  t354 = extract<55:48>(v2056)
  t355 = extract<47:40>(v2056)
  t356 = extract<39:32>(v2056)
  t357 = extract<31:24>(v2056)
  t358 = extract<23:16>(v2056)
  t359 = extract<15:8>(v2056)
  t360 = extract<63:56>(v2051)
  t361 = extract<55:48>(v2051)
  t362 = extract<47:40>(v2051)
  t363 = extract<39:32>(v2051)
  t364 = extract<31:24>(v2051)
  t365 = extract<23:16>(v2051)
  t366 = extract<15:8>(v2051)
  t367 = extract<63:56>(v2053)
  t368 = extract<55:48>(v2053)
  t369 = extract<47:40>(v2053)
  t370 = extract<39:32>(v2053)
  t371 = extract<31:24>(v2053)
  t372 = extract<23:16>(v2053)
  t373 = extract<15:8>(v2053)
  t374 = extract<63:56>(v2055)
  t375 = extract<55:48>(v2055)
  t376 = extract<47:40>(v2055)
  t377 = extract<39:32>(v2055)
  t378 = extract<31:24>(v2055)
  t379 = extract<23:16>(v2055)
  t380 = extract<15:8>(v2055)
  t381 = extract<63:56>(v2057)
  t382 = extract<55:48>(v2057)
  t383 = extract<47:40>(v2057)
  t384 = extract<39:32>(v2057)
  t385 = extract<31:24>(v2057)
  t386 = extract<23:16>(v2057)
  t387 = extract<15:8>(v2057)
  t388 = extract<63:56>(v2403)
  t389 = extract<55:48>(v2403)
  t390 = extract<47:40>(v2403)
  t391 = extract<39:32>(v2403)
  t392 = extract<31:24>(v2403)
  t393 = extract<23:16>(v2403)
  t394 = extract<15:8>(v2403)
  t395 = extract<63:56>(v2059)
  t396 = extract<55:48>(v2059)
  t397 = extract<47:40>(v2059)
  t398 = extract<39:32>(v2059)
  t399 = extract<31:24>(v2059)
  t400 = extract<23:16>(v2059)
  t401 = extract<15:8>(v2059)
  t402 = extract<63:56>(v2049)
  t403 = extract<55:48>(v2049)
  t404 = extract<47:40>(v2049)
  t405 = extract<39:32>(v2049)
  t406 = extract<31:24>(v2049)
  t407 = extract<23:16>(v2049)
  t408 = extract<15:8>(v2049)
  t409 = extract<63:56>(v3489)
  t410 = extract<55:48>(v3489)
  t411 = extract<47:40>(v3489)
  t412 = extract<39:32>(v3489)
  t413 = extract<31:24>(v3489)
  t414 = extract<23:16>(v3489)
  t415 = extract<15:8>(v3489)
  t416 = extract<63:56>(v3502)
  t417 = extract<55:48>(v3502)
  t418 = extract<47:40>(v3502)
  t419 = extract<39:32>(v3502)
  t420 = extract<31:24>(v3502)
  t421 = extract<23:16>(v3502)
  t422 = extract<15:8>(v3502)
  t423 = extract<63:56>(v3528)
  t424 = extract<55:48>(v3528)
  t425 = extract<47:40>(v3528)
  t426 = extract<39:32>(v3528)
  t427 = extract<31:24>(v3528)
  t428 = extract<23:16>(v3528)
  t429 = extract<15:8>(v3528)
  t430 = extract<63:56>(v3541)
  t431 = extract<55:48>(v3541)
  t432 = extract<47:40>(v3541)
  t433 = extract<39:32>(v3541)
  t434 = extract<31:24>(v3541)
  t435 = extract<23:16>(v3541)
  t436 = extract<15:8>(v3541)
  t437 = extract<63:56>(v3554)
  t438 = extract<55:48>(v3554)
  t439 = extract<47:40>(v3554)
  t440 = extract<39:32>(v3554)
  t441 = extract<31:24>(v3554)
  t442 = extract<23:16>(v3554)
  t443 = extract<15:8>(v3554)
  t444 = extract<63:56>(v3567)
  t445 = extract<55:48>(v3567)
  t446 = extract<47:40>(v3567)
  t447 = extract<39:32>(v3567)
  t448 = extract<31:24>(v3567)
  t449 = extract<23:16>(v3567)
  t450 = extract<15:8>(v3567)
  t451 = extract<63:56>(v3580)
  t452 = extract<55:48>(v3580)
  t453 = extract<47:40>(v3580)
  t454 = extract<39:32>(v3580)
  t455 = extract<31:24>(v3580)
  t456 = extract<23:16>(v3580)
  t457 = extract<15:8>(v3580)
  t458 = extract<63:56>(v3593)
  t459 = extract<55:48>(v3593)
  t460 = extract<47:40>(v3593)
  t461 = extract<39:32>(v3593)
  t462 = extract<31:24>(v3593)
  t463 = extract<23:16>(v3593)
  t464 = extract<15:8>(v3593)
  t465 = extract<63:56>(v3606)
  t466 = extract<55:48>(v3606)
  t467 = extract<47:40>(v3606)
  t468 = extract<39:32>(v3606)
  t469 = extract<31:24>(v3606)
  t470 = extract<23:16>(v3606)
  t471 = extract<15:8>(v3606)
  t472 = extract<63:56>(v3619)
  t473 = extract<55:48>(v3619)
  t474 = extract<47:40>(v3619)
  t475 = extract<39:32>(v3619)
  t476 = extract<31:24>(v3619)
  t477 = extract<23:16>(v3619)
  t478 = extract<15:8>(v3619)
  t479 = extract<63:56>(v4268)
  t480 = extract<55:48>(v4268)
  t481 = extract<47:40>(v4268)
  t482 = extract<39:32>(v4268)
  t483 = extract<31:24>(v4268)
  t484 = extract<23:16>(v4268)
  t485 = extract<15:8>(v4268)
  t486 = extract<31:0>(v4603)
  t487 = (v4605 & 0x7fffffff)
  t488 = extract<31:0>((0x68 + v4603))
  t489 = (v4616 & 0x7fffffff)
  t490 = extract<31:0>(v4629)
  t491 = (v4636 & 0x7fffffff)
  t492 = (v4619 - v4608)
  t493 = (extract<31:0>(v4629) + zext<?>(v4651))
  t494 = (v4657 & 0x7fffffff)
  t495 = (v4682 - v4641)
  t496 = (extract<7:0>(v4690) + zext<?>(v4699))
  t497 = zext<?>(v4792)
  t498 = extract<63:56>(v4904)
  t499 = extract<55:48>(v4904)
  t500 = extract<47:40>(v4904)
  t501 = extract<39:32>(v4904)
  t502 = extract<31:24>(v4904)
  t503 = extract<23:16>(v4904)
  t504 = extract<15:8>(v4904)
  t505 = (extract<31:0>(v7557) & 0x1)
  t506 = extract<63:56>(v7560)
  t507 = extract<55:48>(v7560)
  t508 = extract<47:40>(v7560)
  t509 = extract<39:32>(v7560)
  t510 = extract<31:24>(v7559)
  t511 = extract<23:16>(v7559)
  t512 = extract<15:8>(v7559)
  t513 = extract<63:56>(v7840)
  t514 = extract<55:48>(v7840)
  t515 = extract<47:40>(v7840)
  t516 = extract<39:32>(v7840)
  t517 = extract<31:24>(v7840)
  t518 = extract<23:16>(v7840)
  t519 = extract<15:8>(v7840)
  t520 = extract<63:56>(v7880)
  t521 = extract<55:48>(v7880)
  t522 = extract<47:40>(v7880)
  t523 = extract<39:32>(v7880)
  t524 = extract<31:24>(v7880)
  t525 = extract<23:16>(v7880)
  t526 = extract<15:8>(v7880)
  t527 = extract<63:56>(v7898)
  t528 = extract<55:48>(v7898)
  t529 = extract<47:40>(v7898)
  t530 = extract<39:32>(v7898)
  t531 = extract<31:24>(v7898)
  t532 = extract<23:16>(v7898)
  t533 = extract<15:8>(v7898)
  t534 = extract<63:56>(v8037)
  t535 = extract<55:48>(v8037)
  t536 = extract<47:40>(v8037)
  t537 = extract<39:32>(v8037)
  t538 = extract<31:24>(v8037)
  t539 = extract<23:16>(v8037)
  t540 = extract<15:8>(v8037)
  t541 = (((v7966 == 1) ? 0x1 : 0x0) & 0x1)
  t542 = zext<?>(v8059)
  t543 = (extract<31:0>(v8057) & v8060)
  t544 = extract<63:56>(v8064)
  t545 = extract<55:48>(v8064)
  t546 = extract<47:40>(v8064)
  t547 = extract<39:32>(v8064)
  t548 = extract<31:24>(v8063)
  t549 = extract<23:16>(v8063)
  t550 = extract<15:8>(v8063)
  t551 = extract<63:56>(v8135)
  t552 = extract<55:48>(v8135)
  t553 = extract<47:40>(v8135)
  t554 = extract<39:32>(v8135)
  t555 = extract<31:24>(v8135)
  t556 = extract<23:16>(v8135)
  t557 = extract<15:8>(v8135)
  t558 = extract<63:56>(v8552)
  t559 = extract<55:48>(v8552)
  t560 = extract<47:40>(v8552)
  t561 = extract<39:32>(v8552)
  t562 = extract<31:24>(v8552)
  t563 = extract<23:16>(v8552)
  t564 = extract<15:8>(v8552)
  t565 = extract<63:56>(v8688)
  t566 = extract<55:48>(v8688)
  t567 = extract<47:40>(v8688)
  t568 = extract<39:32>(v8688)
  t569 = extract<31:24>(v8688)
  t570 = extract<23:16>(v8688)
  t571 = extract<15:8>(v8688)
  t572 = extract<63:56>(v8955)
  t573 = extract<55:48>(v8955)
  t574 = extract<47:40>(v8955)
  t575 = extract<39:32>(v8955)
  t576 = extract<31:24>(v8955)
  t577 = extract<23:16>(v8955)
  t578 = extract<15:8>(v8955)
  t579 = extract<63:56>(v8771)
  t580 = extract<55:48>(v8771)
  t581 = extract<47:40>(v8771)
  t582 = extract<39:32>(v8771)
  t583 = extract<31:24>(v8771)
  t584 = extract<23:16>(v8771)
  t585 = extract<15:8>(v8771)
  t586 = extract<63:56>(v9005)
  t587 = extract<55:48>(v9005)
  t588 = extract<47:40>(v9005)
  t589 = extract<39:32>(v9005)
  t590 = extract<31:24>(v9005)
  t591 = extract<23:16>(v9005)
  t592 = extract<15:8>(v9005)
  t593 = extract<63:56>(v9106)
  t594 = extract<55:48>(v9106)
  t595 = extract<47:40>(v9106)
  t596 = extract<39:32>(v9106)
  t597 = extract<31:24>(v9106)
  t598 = extract<23:16>(v9106)
  t599 = extract<15:8>(v9106)
  t600 = extract<63:56>(v9160)
  t601 = extract<55:48>(v9160)
  t602 = extract<47:40>(v9160)
  t603 = extract<39:32>(v9160)
  t604 = extract<31:24>(v9160)
  t605 = extract<23:16>(v9160)
  t606 = extract<15:8>(v9160)
  t607 = extract<63:56>(v9184)
  t608 = extract<55:48>(v9184)
  t609 = extract<47:40>(v9184)
  t610 = extract<39:32>(v9184)
  t611 = extract<31:24>(v9184)
  t612 = extract<23:16>(v9184)
  t613 = extract<15:8>(v9184)
  t614 = extract<63:56>(v9266)
  t615 = extract<55:48>(v9266)
  t616 = extract<47:40>(v9266)
  t617 = extract<39:32>(v9266)
  t618 = extract<31:24>(v9266)
  t619 = extract<23:16>(v9266)
  t620 = extract<15:8>(v9266)
  t621 = extract<31:0>(v9339)
  t622 = extract<63:56>(v9378)
  t623 = extract<55:48>(v9378)
  t624 = extract<47:40>(v9378)
  t625 = extract<39:32>(v9378)
  t626 = extract<31:24>(v9378)
  t627 = extract<23:16>(v9378)
  t628 = extract<15:8>(v9378)
  t629 = extract<63:56>(v9401)
  t630 = extract<55:48>(v9401)
  t631 = extract<47:40>(v9401)
  t632 = extract<39:32>(v9401)
  t633 = extract<31:24>(v9401)
  t634 = extract<23:16>(v9401)
  t635 = extract<15:8>(v9401)
  t636 = (v9349 & 0x7fffffff)
  t637 = extract<31:0>(v9474)
  t638 = -(v9433)
  t639 = (v9481 + extract<31:0>(v9507))
  t640 = (v9526 & 0x7fffffff)
  t641 = (v9526 - v9484)
  t642 = (v9545 - extract<31:0>(v9524))
  t643 = (0x7fffffff & v9554)
  t644 = -(v9537)
  t645 = (extract<31:0>(v9474) + extract<31:0>(v9507))
  t646 = (v9620 & 0x7fffffff)
  t647 = (v9563 - v9537)
  t648 = (v9484 + extract<31:0>(v9524))
  t649 = -(v9662)
  t650 = (v9671 & 0x7fffffff)
  t651 = ((extract<7:0>(v9594) + (((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9634 == 1) ? 0x1 : 0x0)) | (((~(v9612) & ~(v9616)) == 1) ? 0x1 : 0x0))) - ((((((~(v9518) & ~(v9522)) == 1) ? 0x1 : 0x0) & ((v9685 == 1) ? 0x1 : 0x0)) | (((~(v9654) & ~(v9658)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9594)))
  t652 = zext<?>(v9735)
  t653 = extract<63:56>(v10169)
  t654 = extract<55:48>(v10169)
  t655 = extract<47:40>(v10169)
  t656 = extract<39:32>(v10169)
  t657 = extract<31:24>(v10169)
  t658 = extract<23:16>(v10169)
  t659 = extract<15:8>(v10169)
  t660 = extract<63:56>(v10182)
  t661 = extract<55:48>(v10182)
  t662 = extract<47:40>(v10182)
  t663 = extract<39:32>(v10182)
  t664 = extract<31:24>(v10182)
  t665 = extract<23:16>(v10182)
  t666 = extract<15:8>(v10182)
  t667 = extract<63:56>(v10195)
  t668 = extract<55:48>(v10195)
  t669 = extract<47:40>(v10195)
  t670 = extract<39:32>(v10195)
  t671 = extract<31:24>(v10195)
  t672 = extract<23:16>(v10195)
  t673 = extract<15:8>(v10195)
  t674 = extract<63:56>(v10208)
  t675 = extract<55:48>(v10208)
  t676 = extract<47:40>(v10208)
  t677 = extract<39:32>(v10208)
  t678 = extract<31:24>(v10208)
  t679 = extract<23:16>(v10208)
  t680 = extract<15:8>(v10208)
  t681 = extract<63:56>(v10221)
  t682 = extract<55:48>(v10221)
  t683 = extract<47:40>(v10221)
  t684 = extract<39:32>(v10221)
  t685 = extract<31:24>(v10221)
  t686 = extract<23:16>(v10221)
  t687 = extract<15:8>(v10221)
  t688 = extract<63:56>(v10234)
  t689 = extract<55:48>(v10234)
  t690 = extract<47:40>(v10234)
  t691 = extract<39:32>(v10234)
  t692 = extract<31:24>(v10234)
  t693 = extract<23:16>(v10234)
  t694 = extract<15:8>(v10234)
  t695 = extract<63:56>(v9327)
  t696 = extract<55:48>(v9327)
  t697 = extract<47:40>(v9327)
  t698 = extract<39:32>(v9327)
  t699 = extract<31:24>(v9327)
  t700 = extract<23:16>(v9327)
  t701 = extract<15:8>(v9327)
  t702 = extract<63:56>(v9882)
  t703 = extract<55:48>(v9882)
  t704 = extract<47:40>(v9882)
  t705 = extract<39:32>(v9882)
  t706 = extract<31:24>(v9882)
  t707 = extract<23:16>(v9882)
  t708 = extract<15:8>(v9882)
  t709 = extract<63:56>(v10074)
  t710 = extract<55:48>(v10074)
  t711 = extract<47:40>(v10074)
  t712 = extract<39:32>(v10074)
  t713 = extract<31:24>(v10074)
  t714 = extract<23:16>(v10074)
  t715 = extract<15:8>(v10074)
  t716 = extract<63:56>(v10108)
  t717 = extract<55:48>(v10108)
  t718 = extract<47:40>(v10108)
  t719 = extract<39:32>(v10108)
  t720 = extract<31:24>(v10108)
  t721 = extract<23:16>(v10108)
  t722 = extract<15:8>(v10108)
  t723 = extract<63:56>(v10134)
  t724 = extract<55:48>(v10134)
  t725 = extract<47:40>(v10134)
  t726 = extract<39:32>(v10134)
  t727 = extract<31:24>(v10134)
  t728 = extract<23:16>(v10134)
  t729 = extract<15:8>(v10134)
  t730 = (((v10165 == 0) ? 0x1 : 0x0) & 0xb8)
  t731 = zext<?>(v10330)
  t732 = extract<63:56>(v10369)
  t733 = extract<55:48>(v10369)
  t734 = extract<47:40>(v10369)
  t735 = extract<39:32>(v10369)
  t736 = extract<31:24>(v10369)
  t737 = extract<23:16>(v10369)
  t738 = extract<15:8>(v10369)
  t739 = extract<63:56>(v10404)
  t740 = extract<55:48>(v10404)
  t741 = extract<47:40>(v10404)
  t742 = extract<39:32>(v10404)
  t743 = extract<31:24>(v10404)
  t744 = extract<23:16>(v10404)
  t745 = extract<15:8>(v10404)
  t746 = extract<63:56>(v10439)
  t747 = extract<55:48>(v10439)
  t748 = extract<47:40>(v10439)
  t749 = extract<39:32>(v10439)
  t750 = extract<31:24>(v10439)
  t751 = extract<23:16>(v10439)
  t752 = extract<15:8>(v10439)
  t753 = extract<63:56>(v10543)
  t754 = extract<55:48>(v10543)
  t755 = extract<47:40>(v10543)
  t756 = extract<39:32>(v10543)
  t757 = extract<31:24>(v10543)
  t758 = extract<23:16>(v10543)
  t759 = extract<15:8>(v10543)
  t760 = extract<63:56>(v10638)
  t761 = extract<55:48>(v10638)
  t762 = extract<47:40>(v10638)
  t763 = extract<39:32>(v10638)
  t764 = extract<31:24>(v10638)
  t765 = extract<23:16>(v10638)
  t766 = extract<15:8>(v10638)
  t767 = extract<7:0>(v10958)
  t768 = (0x2 * extract<7:0>(v10958))
  t769 = (0x3 * extract<7:0>(v10958))
  t770 = (0x4 * extract<7:0>(v10958))
  t771 = (0x5 * extract<7:0>(v10958))
  t772 = (0x6 * extract<7:0>(v10958))
  t773 = (0x7 * extract<7:0>(v10958))
  t774 = (0x8 * extract<7:0>(v10958))
  t775 = (0x9 * extract<7:0>(v10958))
  t776 = (0xa * extract<7:0>(v10958))
  t777 = (0xb * extract<7:0>(v10958))
  t778 = (0xc * extract<7:0>(v10958))
  t779 = (0xd * extract<7:0>(v10958))
  t780 = (0xe * extract<7:0>(v10958))
  t781 = (0xf * extract<7:0>(v10958))
  t782 = (0x10 * extract<7:0>(v10958))
  t783 = (0x11 * extract<7:0>(v10958))
  t784 = (0x12 * extract<7:0>(v10958))
  t785 = (0x13 * extract<7:0>(v10958))
  t786 = (0x14 * extract<7:0>(v10958))
  t787 = (0x15 * extract<7:0>(v10958))
  t788 = (0x16 * extract<7:0>(v10958))
  t789 = (0x17 * extract<7:0>(v10958))
  t790 = (0x18 * extract<7:0>(v10958))
  t791 = (0x19 * extract<7:0>(v10958))
  t792 = (0x1a * extract<7:0>(v10958))
  t793 = (0x1b * extract<7:0>(v10958))
  t794 = (0x1c * extract<7:0>(v10958))
  t795 = (0x1d * extract<7:0>(v10958))
  t796 = (0x1e * extract<7:0>(v10958))
  t797 = (0x1f * extract<7:0>(v10958))
  t798 = (0x20 * extract<7:0>(v10958))
  t799 = (0x21 * extract<7:0>(v10958))
  t800 = (0x22 * extract<7:0>(v10958))
  t801 = (0x23 * extract<7:0>(v10958))
  t802 = (0x24 * extract<7:0>(v10958))
  t803 = (0x25 * extract<7:0>(v10958))
  t804 = (0x26 * extract<7:0>(v10958))
  t805 = (0x27 * extract<7:0>(v10958))
  t806 = (0x28 * extract<7:0>(v10958))
  t807 = (0x29 * extract<7:0>(v10958))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d9bbee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f42be1: mov rbp, rsp
    rbp = v2770;

    // 0x140f42beb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140f42bf3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140f42bfb: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140f42c61: mov rdx, rcx
    rdx = v2903;

    // 0x140f42c64: mov rdi, rsi
    rdi = v2794;

    // 0x140f42c7e: mov rbx, r8
    rbx = v2901;

    // 0x140f42c88: mov r10, rdi
    r10 = v2907;

    // 0x140f42c8f: add rax, rsi
    rax = v2952;

    // 0x140f42c9f: mov rdx, rcx
    rdx = v2903;

    // 0x140f42ca9: mov rdi, rdx
    rdi = v3003;

    // 0x140f42cc3: add rsi, r8
    rsi = v3035;

    // 0x140f42cc6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f42cd5: mov rdi, rcx
    rdi = v3051;

    // 0x140f42d05: add rdi, r8
    rdi = v3075;

    // 0x140f42d08: mov rcx, r10
    rcx = v2960;

    // 0x140f42d42: mov r14, rdi
    r14 = v3094;

    // 0x140f42d49: mov r10, rdi
    r10 = v3094;

    // 0x140f42d72: mov rcx, r12
    rcx = v2673;

    // 0x140f42d8f: mov r12, rdi
    r12 = v3094;

    // 0x140f42dfb: mov rdi, qword ptr [rcx]
    rdi = v2710;

    // 0x140f42e05: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x140f42e10: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x140f42e26: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x140f42e2e: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x140f42e3c: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x140f42e4a: mov rdi, qword ptr [rcx + 0xf8]
    rdi = v2053;

    // 0x140f42e58: mov rdi, qword ptr [rcx + 0x120]
    rdi = v2057;

    // 0x140f42e66: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x140f42e74: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x140f42e82: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x140f42ec8: mov r13, qword ptr [rbp - 0x30]
    r13 = v2796;

    // 0x140f42ed6: mov rax, qword ptr [rbp - 0x68]
    rax = v3104;

    // 0x140f42eea: mov rdi, rsi
    rdi = v3707;

    // 0x140f42f13: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x140f42f1a: add rax, rsi
    rax = v3761;

    // 0x140f42f1d: add rcx, rdi
    rcx = v3715;

    // 0x140f42f38: mov rsi, rdx
    rsi = v3759;

    // 0x140f42f45: mov rdx, rcx
    rdx = v3805;

    // 0x140f42f4b: mov r12, rdx
    r12 = v3815;

    // 0x140f42f4e: mov rdi, rcx
    rdi = v3805;

    // 0x140f42f59: mov rbx, rcx
    rbx = v3805;

    // 0x140f42f65: mov r14, rdi
    r14 = v3826;

    // 0x140f42f9d: mov r8, r10
    r8 = v3922;

    // 0x140f42fa3: mov rdx, r11
    rdx = v3895;

    // 0x140f42fa6: imul rdx, r8
    rdx = v3926;

    // 0x140f42fc0: mov r9, qword ptr [rbp - 0x18]
    r9 = v2854;

    // 0x140f42fc4: imul rdi, r9
    rdi = v3950;

    // 0x140f43010: imul rsi, r9
    rsi = v4043;

    // 0x140f4302b: mov rsi, r14
    rsi = v3854;

    // 0x140f43040: mov r9, r10
    r9 = v3922;

    // 0x140f43043: mov rcx, r10
    rcx = v3922;

    // 0x140f43049: imul rcx, r11
    rcx = v4135;

    // 0x140f43066: mov rdi, rsi
    rdi = v4096;

    // 0x140f43077: imul r9, r11
    r9 = v4203;

    // 0x140f4308c: mov rsi, r12
    rsi = v3822;

    // 0x140f430a7: mov r10, qword ptr [rbp - 0x88]
    r10 = v3541;

    // 0x140f430bd: mov rax, rcx
    rax = v4295;

    // 0x140f430c3: mov r10, r11
    r10 = v3895;

    // 0x140f430c6: imul rax, r11
    rax = v4299;

    // 0x140f430de: mov rsi, rdi
    rsi = v4179;

    // 0x140f430ef: mov rax, rcx
    rax = v4295;

    // 0x140f430f5: imul rax, r11
    rax = v4369;

    // 0x140f43109: mov rdx, rbx
    rdx = v3835;

    // 0x140f4312b: imul rbx, r11
    rbx = v4459;

    // 0x140f43147: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3980;

    // 0x140f43174: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x140f4317e: imul r11, r10
    r11 = v4567;

    // 0x140f4318c: imul r13, qword ptr [rbp - 0x18]
    r13 = v4589;

    // 0x140f43197: mov rax, qword ptr [rbp - 0x88]
    rax = v3541;

    // 0x140f4319e: mov edx, eax
    rdx = t1;

    // 0x140f431a0: and edx, r10d
    rdx = t2;

    // 0x140f431a3: lea r8d, [rax + 0x68]
    r8 = t3;

    // 0x140f431a7: and r8d, r10d
    r8 = t4;

    // 0x140f431aa: mov r10, rax
    r10 = v4603;

    // 0x140f431ad: shr rax, 0x1f
    rax = t5;

    // 0x140f431b1: mov esi, eax
    rsi = t6;

    // 0x140f431b9: and esi, r15d
    rsi = t7;

    // 0x140f431bf: adc eax, 0
    rax = t8;

    // 0x140f431c2: mov edx, eax
    rdx = t8;

    // 0x140f431c4: shl rax, 0x1f
    rax = t9;

    // 0x140f431c8: or r8, rax
    r8 = t10;

    // 0x140f431cb: and edx, r15d
    rdx = t11;

    // 0x140f431ce: shr r10, 0x3e
    r10 = t12;

    // 0x140f431d4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4143;

    // 0x140f431db: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4113;

    // 0x140f431ed: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4211;

    // 0x140f431ff: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4309;

    // 0x140f43211: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4377;

    // 0x140f43237: adc r10b, 0
    r10 = t13;

    // 0x140f4323b: movzx eax, r10b
    rax = t14;

    // 0x140f4323f: shl rax, 0x3e
    rax = t15;

    // 0x140f4324d: and r8, rcx
    r8 = t16;

    // 0x140f43254: sub r8, rcx
    r8 = t17;

    // 0x140f43257: add r8, rax
    r8 = t18;

    // 0x140f4325a: imul r8, qword ptr [rbp - 0x58]
    r8 = v4822;

    // 0x140f4325f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x140f4327e: sub rax, r8
    rax = t19;

    // 0x140f4328b: add rcx, rax
    rcx = t20;

    // 0x140f4328e: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4882;

    // 0x140f43293: add rcx, r8
    rcx = t21;

    // 0x140f43296: lea rax, [rcx + rbp]
    rax = t22;

    // 0x140f4329a: add rax, -0x38
    rax = t23;

    // 0x140f432a5: neg rcx
    rcx = t24;

    // 0x140f432c5: mov r8, rdx
    r8 = v4954;

    // 0x140f432f5: mov r9, rsi
    r9 = v4782;

    // 0x140f432f8: mov rbx, rsi
    rbx = v4782;

    // 0x140f4338f: mov rbx, r9
    rbx = v5246;

    // 0x140f433f2: or rdi, rax
    rdi = v5391;

    // 0x140f433ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v2796;

    // 0x140f4341d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2854;

    // 0x140f43421: imul rcx, rsi
    rcx = v5437;

    // 0x140f4342f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3835;

    // 0x140f4344b: mov r13, qword ptr [rbp - 0x28]
    r13 = v4179;

    // 0x140f43476: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2907;

    // 0x140f4347a: mov rax, rdx
    rax = v5536;

    // 0x140f43480: mov r9, rcx
    r9 = v5510;

    // 0x140f43499: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3895;

    // 0x140f4349d: imul r8, rdi
    r8 = v5561;

    // 0x140f434ac: mov r10, rbx
    r10 = v5597;

    // 0x140f434b5: imul r10, rsi
    r10 = v5609;

    // 0x140f434e8: mov rax, rdx
    rax = v5536;

    // 0x140f43502: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4836;

    // 0x140f43519: imul rcx, rdi
    rcx = v5731;

    // 0x140f4351d: mov r10, rdi
    r10 = v5580;

    // 0x140f43520: mov rax, rbx
    rax = v5597;

    // 0x140f4352a: mov rdi, rax
    rdi = v5758;

    // 0x140f4355a: mov r15, r11
    r15 = v5407;

    // 0x140f43560: mov r9, rsi
    r9 = v5445;

    // 0x140f43563: imul rcx, rsi
    rcx = v5795;

    // 0x140f43581: mov r14, rcx
    r14 = v5857;

    // 0x140f43584: mov r11, qword ptr [rbp - 0x40]
    r11 = v3707;

    // 0x140f4358c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3647;

    // 0x140f435b1: mov rdx, rbx
    rdx = v5916;

    // 0x140f435bb: mov rcx, rdx
    rcx = v5929;

    // 0x140f435c2: mov rax, rdx
    rax = v5929;

    // 0x140f435d9: mov r8, rbx
    r8 = v5916;

    // 0x140f435e3: mov rcx, r8
    rcx = v5976;

    // 0x140f435ea: mov rdx, r8
    rdx = v5976;

    // 0x140f4360c: mov rdi, rbx
    rdi = v5916;

    // 0x140f43616: mov rcx, rdi
    rcx = v6038;

    // 0x140f4361d: mov r8, rdi
    r8 = v6038;

    // 0x140f43624: shr r8, cl
    r8 = v6053;

    // 0x140f4364b: imul r12, r10
    r12 = v5702;

    // 0x140f43653: mov rax, qword ptr [rbp - 0x10]
    rax = v5597;

    // 0x140f4365d: imul rax, r9
    rax = v6128;

    // 0x140f43665: mov r13, r9
    r13 = v5822;

    // 0x140f43680: or rsi, rcx
    rsi = v6069;

    // 0x140f43697: mov rcx, rbx
    rcx = v6202;

    // 0x140f4369e: mov rdi, rbx
    rdi = v6202;

    // 0x140f436c9: imul rcx, r11
    rcx = v5869;

    // 0x140f436d4: mov rax, qword ptr [rbp - 0x128]
    rax = v3677;

    // 0x140f436fa: mov r14, qword ptr [rbp - 0x138]
    r14 = v3051;

    // 0x140f43701: mov rdx, r14
    rdx = v6326;

    // 0x140f43707: mov rax, r14
    rax = v6326;

    // 0x140f43718: mov rdi, rsi
    rdi = v6353;

    // 0x140f4372a: add rdi, rcx
    rdi = v6366;

    // 0x140f43734: mov rbx, rcx
    rbx = v6389;

    // 0x140f4373b: add rbx, rdi
    rbx = v6381;

    // 0x140f43758: mov r9, rbx
    r9 = v6402;

    // 0x140f4375e: mov r12, rbx
    r12 = v6402;

    // 0x140f43761: add rbx, r8
    rbx = v6426;

    // 0x140f43764: add r9, r9
    r9 = v6430;

    // 0x140f43767: mov r8, rbx
    r8 = v6439;

    // 0x140f4376a: sub rbx, r9
    rbx = v6439;

    // 0x140f43780: imul r11, r13
    r11 = v6316;

    // 0x140f437b8: mov rdx, r15
    rdx = v6419;

    // 0x140f437eb: mov rax, qword ptr [rbp - 0xc8]
    rax = v4904;

    // 0x140f437f2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4931;

    // 0x140f437f9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5451;

    // 0x140f4381b: mov rax, qword ptr [rbp - 0x68]
    rax = v3104;

    // 0x140f43825: mov rcx, rax
    rcx = v6744;

    // 0x140f43851: add rbx, rax
    rbx = v6790;

    // 0x140f4385e: mov r8, qword ptr [rbp - 0x70]
    r8 = v3835;

    // 0x140f43862: mov rdx, r8
    rdx = v6812;

    // 0x140f4386c: mov rcx, rdx
    rcx = v6823;

    // 0x140f43873: mov r9, rdx
    r9 = v6823;

    // 0x140f43887: mov rdi, r8
    rdi = v6812;

    // 0x140f4388a: mov r10, r8
    r10 = v6812;

    // 0x140f43894: mov rcx, rdi
    rcx = v6865;

    // 0x140f4389b: mov r8, rdi
    r8 = v6865;

    // 0x140f438cd: mov rsi, r10
    rsi = v6856;

    // 0x140f438d7: mov rcx, rsi
    rcx = v6944;

    // 0x140f438de: mov rdi, rsi
    rdi = v6944;

    // 0x140f43909: mov rdi, r10
    rdi = v6856;

    // 0x140f43913: mov rcx, rdi
    rcx = v7011;

    // 0x140f4391a: mov r8, rdi
    r8 = v7011;

    // 0x140f43941: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5510;

    // 0x140f43948: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5582;

    // 0x140f43953: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5617;

    // 0x140f43962: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5655;

    // 0x140f43966: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6103;

    // 0x140f4396e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6136;

    // 0x140f4398b: mov rsi, r10
    rsi = v6856;

    // 0x140f43995: mov rcx, rsi
    rcx = v7136;

    // 0x140f4399c: mov rdi, rsi
    rdi = v7136;

    // 0x140f439a6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5828;

    // 0x140f439ad: mov r8, qword ptr [rbp - 0x48]
    r8 = v6153;

    // 0x140f439dd: mov r13, qword ptr [rbp - 0x80]
    r13 = v3528;

    // 0x140f439e1: mov rdi, r13
    rdi = v7219;

    // 0x140f439e4: xor rdi, rsi
    rdi = t25;

    // 0x140f439e7: imul rdi, rsi
    rdi = t26;

    // 0x140f439eb: mov rcx, rdi
    rcx = v7230;

    // 0x140f439ee: shr rcx, 0x3c
    rcx = t27;

    // 0x140f439f2: mov rdx, rdi
    rdx = v7230;

    // 0x140f439f5: shr rdx, 0x20
    rdx = t28;

    // 0x140f439f9: shr rdx, cl
    rdx = t29;

    // 0x140f43a03: xor rdx, rdi
    rdx = t30;

    // 0x140f43a06: imul rdx, rsi
    rdx = t31;

    // 0x140f43a14: mov rdi, r13
    rdi = v7219;

    // 0x140f43a17: xor rdi, rsi
    rdi = t32;

    // 0x140f43a1a: imul rdi, rsi
    rdi = t33;

    // 0x140f43a1e: mov rcx, rdi
    rcx = v7292;

    // 0x140f43a21: shr rcx, 0x3c
    rcx = t34;

    // 0x140f43a25: mov rax, rdi
    rax = v7292;

    // 0x140f43a28: shr rax, 0x20
    rax = t35;

    // 0x140f43a2c: shr rax, cl
    rax = t36;

    // 0x140f43a2f: xor rax, rdi
    rax = t37;

    // 0x140f43a32: imul rax, rsi
    rax = t38;

    // 0x140f43a36: xor rax, rdx
    rax = t39;

    // 0x140f43a43: mov rdi, r13
    rdi = v7219;

    // 0x140f43a46: mov r15, r13
    r15 = v7219;

    // 0x140f43a49: xor rdi, rsi
    rdi = t40;

    // 0x140f43a4c: imul rdi, rsi
    rdi = t41;

    // 0x140f43a50: mov rcx, rdi
    rcx = v7352;

    // 0x140f43a53: shr rcx, 0x3c
    rcx = t42;

    // 0x140f43a57: mov r8, rdi
    r8 = v7352;

    // 0x140f43a5a: shr r8, 0x20
    r8 = t43;

    // 0x140f43a5e: shr r8, cl
    r8 = t44;

    // 0x140f43a6b: xor rcx, rax
    rcx = t45;

    // 0x140f43a6e: xor r8, rdi
    r8 = t46;

    // 0x140f43a71: imul r8, rsi
    r8 = t47;

    // 0x140f43a75: xor r8, rdx
    r8 = t48;

    // 0x140f43a82: xor rax, r8
    rax = t49;

    // 0x140f43a85: or rax, rcx
    rax = t50;

    // 0x140f43a92: mov rdi, r13
    rdi = v7219;

    // 0x140f43a95: xor rdi, rsi
    rdi = t51;

    // 0x140f43a98: imul rdi, rsi
    rdi = t52;

    // 0x140f43a9c: mov rcx, rdi
    rcx = v7435;

    // 0x140f43a9f: shr rcx, 0x3c
    rcx = t53;

    // 0x140f43aa3: mov r8, rdi
    r8 = v7435;

    // 0x140f43aa6: shr r8, 0x20
    r8 = t54;

    // 0x140f43aaa: shr r8, cl
    r8 = t55;

    // 0x140f43aad: xor r8, rdi
    r8 = t56;

    // 0x140f43ab0: imul r8, rsi
    r8 = t57;

    // 0x140f43ab4: xor r8, rdx
    r8 = t58;

    // 0x140f43ac1: xor rcx, r8
    rcx = t59;

    // 0x140f43ac4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2796;

    // 0x140f43aca: mov r8, qword ptr [rbp - 0x58]
    r8 = v3895;

    // 0x140f43adf: sub r13, r14
    r13 = v7515;

    // 0x140f43ae9: imul r13, rsi
    r13 = v7525;

    // 0x140f43af1: or rcx, rax
    rcx = t60;

    // 0x140f43af9: sete al
    rax = t61;

    // 0x140f43afc: and eax, r8d
    rax = t62;

    // 0x140f43aff: mov r11, rax
    r11 = v7560;

    // 0x140f43b10: mov rsi, r15
    rsi = v7343;

    // 0x140f43b13: xor rsi, rax
    rsi = t63;

    // 0x140f43b16: imul rsi, rax
    rsi = t64;

    // 0x140f43b1a: mov rcx, rsi
    rcx = v7591;

    // 0x140f43b1d: shr rcx, 0x3c
    rcx = t65;

    // 0x140f43b21: mov rdi, rsi
    rdi = v7591;

    // 0x140f43b24: shr rdi, 0x20
    rdi = t66;

    // 0x140f43b28: shr rdi, cl
    rdi = t67;

    // 0x140f43b2b: xor rdi, rsi
    rdi = t68;

    // 0x140f43b2e: imul rdi, rax
    rdi = t69;

    // 0x140f43b32: xor rdi, rdx
    rdi = t70;

    // 0x140f43b35: mov rax, qword ptr [rbp - 0x150]
    rax = v3476;

    // 0x140f43b3c: add rax, r14
    rax = v7638;

    // 0x140f43b43: add r14, r13
    r14 = v7533;

    // 0x140f43b46: sub rdi, r14
    rdi = t71;

    // 0x140f43b53: add r12, rdi
    r12 = t72;

    // 0x140f43b60: mov r10, qword ptr [rbp - 0x120]
    r10 = v3606;

    // 0x140f43b67: mov rdi, r10
    rdi = v7687;

    // 0x140f43b6a: xor rdi, rdx
    rdi = t73;

    // 0x140f43b6d: imul rdi, rdx
    rdi = t74;

    // 0x140f43b71: mov rcx, rdi
    rcx = v7698;

    // 0x140f43b74: shr rcx, 0x3c
    rcx = t75;

    // 0x140f43b78: mov rsi, rdi
    rsi = v7698;

    // 0x140f43b7b: shr rsi, 0x20
    rsi = t76;

    // 0x140f43b7f: shr rsi, cl
    rsi = t77;

    // 0x140f43b82: xor rsi, rdi
    rsi = t78;

    // 0x140f43b8f: mov r9, r10
    r9 = v7687;

    // 0x140f43b92: mov rax, r10
    rax = v7687;

    // 0x140f43b95: xor r9, r8
    r9 = t79;

    // 0x140f43b98: imul r9, r8
    r9 = t80;

    // 0x140f43b9c: mov rcx, r9
    rcx = v7747;

    // 0x140f43b9f: shr rcx, 0x3c
    rcx = t81;

    // 0x140f43ba3: mov rdi, r9
    rdi = v7747;

    // 0x140f43ba6: shr rdi, 0x20
    rdi = t82;

    // 0x140f43baa: shr rdi, cl
    rdi = t83;

    // 0x140f43bad: imul rsi, rdx
    rsi = t84;

    // 0x140f43bb1: xor rdi, r9
    rdi = t85;

    // 0x140f43bb4: imul rdi, r8
    rdi = t86;

    // 0x140f43bb8: xor rdi, rsi
    rdi = t87;

    // 0x140f43bc5: mov r8, r10
    r8 = v7687;

    // 0x140f43bc8: xor r8, rdx
    r8 = t88;

    // 0x140f43bcb: imul r8, rdx
    r8 = t89;

    // 0x140f43bcf: mov rcx, r8
    rcx = v7809;

    // 0x140f43bd2: shr rcx, 0x3c
    rcx = t90;

    // 0x140f43bd6: mov r9, r8
    r9 = v7809;

    // 0x140f43bd9: shr r9, 0x20
    r9 = t91;

    // 0x140f43bdd: shr r9, cl
    r9 = t92;

    // 0x140f43bea: xor rcx, rdi
    rcx = t93;

    // 0x140f43bed: mov r10, rcx
    r10 = v7840;

    // 0x140f43bf7: xor r9, r8
    r9 = t94;

    // 0x140f43bfa: imul r9, rdx
    r9 = t95;

    // 0x140f43bfe: xor r9, rsi
    r9 = t96;

    // 0x140f43c0b: xor r8, r9
    r8 = t97;

    // 0x140f43c15: imul r12, r11
    r12 = t98;

    // 0x140f43c20: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2854;

    // 0x140f43c28: add r14, r12
    r14 = t99;

    // 0x140f43c35: sub r13, r14
    r13 = t100;

    // 0x140f43c3f: imul r13, rcx
    r13 = v7934;

    // 0x140f43c43: mov rcx, r10
    rcx = v7847;

    // 0x140f43c46: or rcx, r8
    rcx = t101;

    // 0x140f43c49: sete bl
    rbx = t102;

    // 0x140f43c4c: and bl, dil
    rbx = t103;

    // 0x140f43c59: mov r8, rax
    r8 = v7738;

    // 0x140f43c5c: xor r8, rdi
    r8 = t104;

    // 0x140f43c5f: imul r8, rdi
    r8 = t105;

    // 0x140f43c63: mov rcx, r8
    rcx = v7988;

    // 0x140f43c66: shr rcx, 0x3c
    rcx = t106;

    // 0x140f43c6a: mov r9, r8
    r9 = v7988;

    // 0x140f43c6d: shr r9, 0x20
    r9 = t107;

    // 0x140f43c71: shr r9, cl
    r9 = t108;

    // 0x140f43c74: xor r9, r8
    r9 = t109;

    // 0x140f43c77: imul r9, rdi
    r9 = t110;

    // 0x140f43c7b: xor r9, rsi
    r9 = t111;

    // 0x140f43c88: xor rcx, r9
    rcx = t112;

    // 0x140f43c97: sete dil
    rdi = t113;

    // 0x140f43c9b: movzx ecx, bl
    rcx = t114;

    // 0x140f43c9e: and edi, ecx
    rdi = t115;

    // 0x140f43ca0: mov rdx, rdi
    rdx = v8064;

    // 0x140f43cb1: mov r8, rax
    r8 = v7738;

    // 0x140f43cb4: xor r8, rdi
    r8 = t116;

    // 0x140f43cb7: imul r8, rdi
    r8 = t117;

    // 0x140f43cbb: mov rcx, r8
    rcx = v8095;

    // 0x140f43cbe: shr rcx, 0x3c
    rcx = t118;

    // 0x140f43cc2: mov r9, r8
    r9 = v8095;

    // 0x140f43cc5: shr r9, 0x20
    r9 = t119;

    // 0x140f43cc9: shr r9, cl
    r9 = t120;

    // 0x140f43ccc: xor r9, r8
    r9 = t121;

    // 0x140f43ccf: imul r9, rdi
    r9 = t122;

    // 0x140f43cd3: xor r9, rsi
    r9 = t123;

    // 0x140f43cdd: mov rcx, r9
    rcx = v8135;

    // 0x140f43ce0: sub rcx, r14
    rcx = t124;

    // 0x140f43ce3: sub rcx, r13
    rcx = t125;

    // 0x140f43cf0: add rsi, rcx
    rsi = t126;

    // 0x140f43cfd: mov rax, r15
    rax = v7343;

    // 0x140f43d00: mov r10, r15
    r10 = v7343;

    // 0x140f43d03: xor r10, r9
    r10 = t127;

    // 0x140f43d06: imul r10, r9
    r10 = t128;

    // 0x140f43d0a: mov rcx, r10
    rcx = v8194;

    // 0x140f43d0d: shr rcx, 0x3c
    rcx = t129;

    // 0x140f43d11: mov r11, r10
    r11 = v8194;

    // 0x140f43d14: shr r11, 0x20
    r11 = t130;

    // 0x140f43d18: shr r11, cl
    r11 = t131;

    // 0x140f43d1b: imul rsi, rdx
    rsi = t132;

    // 0x140f43d1f: lea rdi, [rsi + r13]
    rdi = t133;

    // 0x140f43d2d: sub r8, r14
    r8 = t134;

    // 0x140f43d30: sub r8, rdi
    r8 = t135;

    // 0x140f43d33: xor r11, r10
    r11 = t136;

    // 0x140f43d36: imul r11, r9
    r11 = t137;

    // 0x140f43d44: mov rbx, r15
    rbx = v7343;

    // 0x140f43d47: xor rbx, r10
    rbx = t138;

    // 0x140f43d4a: imul rbx, r10
    rbx = t139;

    // 0x140f43d4e: mov rcx, rbx
    rcx = v8269;

    // 0x140f43d51: shr rcx, 0x3c
    rcx = t140;

    // 0x140f43d55: mov r9, rbx
    r9 = v8269;

    // 0x140f43d58: shr r9, 0x20
    r9 = t141;

    // 0x140f43d5c: shr r9, cl
    r9 = t142;

    // 0x140f43d5f: xor r9, rbx
    r9 = t143;

    // 0x140f43d62: imul r9, r10
    r9 = t144;

    // 0x140f43d66: xor r11, r9
    r11 = t145;

    // 0x140f43d73: xor r10, r11
    r10 = t146;

    // 0x140f43d80: xor r15, rbx
    r15 = t147;

    // 0x140f43d83: imul r15, rbx
    r15 = t148;

    // 0x140f43d87: mov rcx, r15
    rcx = v8334;

    // 0x140f43d8a: shr rcx, 0x3c
    rcx = t149;

    // 0x140f43d8e: mov r11, r15
    r11 = v8334;

    // 0x140f43d91: shr r11, 0x20
    r11 = t150;

    // 0x140f43d95: shr r11, cl
    r11 = t151;

    // 0x140f43d98: xor r11, r15
    r11 = t152;

    // 0x140f43d9b: imul r11, rbx
    r11 = t153;

    // 0x140f43d9f: xor r11, r9
    r11 = t154;

    // 0x140f43dac: mov r15, rax
    r15 = v8183;

    // 0x140f43daf: xor r15, rbx
    r15 = t155;

    // 0x140f43db2: imul r15, rbx
    r15 = t156;

    // 0x140f43db6: mov rcx, r15
    rcx = v8392;

    // 0x140f43db9: shr rcx, 0x3c
    rcx = t157;

    // 0x140f43dbd: mov r12, r15
    r12 = v8392;

    // 0x140f43dc0: shr r12, 0x20
    r12 = t158;

    // 0x140f43dc4: shr r12, cl
    r12 = t159;

    // 0x140f43dd1: xor rcx, r11
    rcx = t160;

    // 0x140f43dd4: or rcx, r10
    rcx = t161;

    // 0x140f43dd7: xor r12, r15
    r12 = t162;

    // 0x140f43dda: imul r12, rbx
    r12 = t163;

    // 0x140f43dde: xor r12, r9
    r12 = t164;

    // 0x140f43deb: xor r10, r12
    r10 = t165;

    // 0x140f43dee: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x140f43df5: mov r11, qword ptr [rbp - 0x20]
    r11 = v2824;

    // 0x140f43e03: or r10, rcx
    r10 = t166;

    // 0x140f43e0b: sete cl
    rcx = t167;

    // 0x140f43e11: mov r12, rcx
    r12 = v8494;

    // 0x140f43e1e: xor rax, r10
    rax = t168;

    // 0x140f43e21: imul rax, r10
    rax = t169;

    // 0x140f43e25: mov rcx, rax
    rcx = v8512;

    // 0x140f43e28: shr rcx, 0x3c
    rcx = t170;

    // 0x140f43e2c: mov r11, rax
    r11 = v8512;

    // 0x140f43e2f: shr r11, 0x20
    r11 = t171;

    // 0x140f43e33: shr r11, cl
    r11 = t172;

    // 0x140f43e36: xor r11, rax
    r11 = t173;

    // 0x140f43e39: imul r11, r10
    r11 = t174;

    // 0x140f43e3d: xor r11, r9
    r11 = t175;

    // 0x140f43e47: sub r11, r14
    r11 = t176;

    // 0x140f43e4a: sub r11, r13
    r11 = t177;

    // 0x140f43e4d: sub r11, rsi
    r11 = t178;

    // 0x140f43e50: sub r11, r8
    r11 = v8586;

    // 0x140f43e5d: add rdx, r11
    rdx = t179;

    // 0x140f43e60: mov r13, qword ptr [rbp - 0x28]
    r13 = v7533;

    // 0x140f43e68: add r13, qword ptr [rbp - 0x90]
    r13 = t180;

    // 0x140f43e6f: add r13, rdi
    r13 = t181;

    // 0x140f43e72: add r13, r8
    r13 = v8630;

    // 0x140f43e83: add r13, rax
    r13 = t182;

    // 0x140f43e86: mov rax, r15
    rax = v8464;

    // 0x140f43e91: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7089;

    // 0x140f43e98: add r13, rdx
    r13 = v8652;

    // 0x140f43eac: mov rdi, r15
    rdi = v8464;

    // 0x140f43eaf: mov r11, qword ptr [rbp - 0x60]
    r11 = v2792;

    // 0x140f43ecd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3489;

    // 0x140f43ed4: mov rdx, r8
    rdx = v8740;

    // 0x140f43ed7: imul rdx, rcx
    rdx = t183;

    // 0x140f43edb: mov r9, rsi
    r9 = v8681;

    // 0x140f43ede: add r9, rdx
    r9 = v8744;

    // 0x140f43ee1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7560;

    // 0x140f43ee5: or rsi, qword ptr [rbp - 0x10]
    rsi = t184;

    // 0x140f43ee9: imul r9, rsi
    r9 = t185;

    // 0x140f43eed: mov r14, rsi
    r14 = v8760;

    // 0x140f43ef0: mov rsi, rdx
    rsi = v8744;

    // 0x140f43ef3: sub rsi, r9
    rsi = t186;

    // 0x140f43ef6: mov r15, r9
    r15 = v8767;

    // 0x140f43ef9: add rax, rsi
    rax = t187;

    // 0x140f43efc: mov r13, qword ptr [rbp - 0x48]
    r13 = v7942;

    // 0x140f43f00: imul rax, r13
    rax = v8785;

    // 0x140f43f11: lea rdi, [r9 + rax]
    rdi = t188;

    // 0x140f43f15: sub rdx, rdi
    rdx = t189;

    // 0x140f43f1c: add rsi, rdx
    rsi = t190;

    // 0x140f43f22: imul rcx, r8
    rcx = t191;

    // 0x140f43f26: sub rcx, rdi
    rcx = t192;

    // 0x140f43f29: mov r10, qword ptr [rbp - 0x18]
    r10 = v8064;

    // 0x140f43f2d: imul rcx, r10
    rcx = t193;

    // 0x140f43f31: sub rsi, rcx
    rsi = t194;

    // 0x140f43f3e: add rdx, rsi
    rdx = t195;

    // 0x140f43f4b: imul rsi, r8
    rsi = t196;

    // 0x140f43f4f: mov r9, r8
    r9 = v8740;

    // 0x140f43f5c: imul r8, r9
    r8 = t197;

    // 0x140f43f60: sub r8, rdi
    r8 = t198;

    // 0x140f43f63: add r15, rsi
    r15 = t199;

    // 0x140f43f66: add r15, rax
    r15 = t200;

    // 0x140f43f69: sub r8, rcx
    r8 = t201;

    // 0x140f43f6c: add r15, rcx
    r15 = t202;

    // 0x140f43f73: sub r8, rdx
    r8 = v8915;

    // 0x140f43f76: add r15, rdx
    r15 = v8923;

    // 0x140f43f7d: add r15, r8
    r15 = v8943;

    // 0x140f43f87: mov rax, qword ptr [rbp - 0x148]
    rax = v3593;

    // 0x140f43f8e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3502;

    // 0x140f43f95: sub rax, rdx
    rax = t203;

    // 0x140f43f9c: imul rax, r14
    rax = t204;

    // 0x140f43fa0: mov rsi, r10
    rsi = v8853;

    // 0x140f43fa3: mov r15, r13
    r15 = v8793;

    // 0x140f43fa6: or rsi, r13
    rsi = t205;

    // 0x140f43fb0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3515;

    // 0x140f43fb7: mov r8, rcx
    r8 = v9023;

    // 0x140f43fba: sub r8, rdx
    r8 = t206;

    // 0x140f43fbd: sub r8, rax
    r8 = t207;

    // 0x140f43fc0: imul r8, rsi
    r8 = t208;

    // 0x140f43fc4: add r8, rax
    r8 = t209;

    // 0x140f43fc7: add rdx, r8
    rdx = t210;

    // 0x140f43fca: mov rax, r12
    rax = v8501;

    // 0x140f43fd1: or rax, rbx
    rax = v8477;

    // 0x140f43fdb: neg r8
    r8 = t211;

    // 0x140f43fe2: add r8, rdx
    r8 = v9055;

    // 0x140f43fec: mov rax, rcx
    rax = v9023;

    // 0x140f43fef: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4767;

    // 0x140f43ff6: sub rax, rcx
    rax = v9125;

    // 0x140f43ff9: or r15, rbx
    r15 = v9003;

    // 0x140f43ffc: or r15, r10
    r15 = t212;

    // 0x140f43fff: or r15, r14
    r15 = t213;

    // 0x140f44002: mov rdx, r15
    rdx = v9151;

    // 0x140f44005: or rdx, r12
    rdx = v9158;

    // 0x140f44008: imul rax, rdx
    rax = t214;

    // 0x140f4400c: mov rdi, rdx
    rdi = v9160;

    // 0x140f44016: add rax, rcx
    rax = v9167;

    // 0x140f44020: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3541;

    // 0x140f44027: mov rax, rcx
    rax = v9203;

    // 0x140f4402a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4754;

    // 0x140f44031: sub rax, rdx
    rax = v9205;

    // 0x140f44034: imul rax, r15
    rax = t215;

    // 0x140f44042: imul rsi, rcx
    rsi = t216;

    // 0x140f44046: sub rsi, rdx
    rsi = v9223;

    // 0x140f44049: sub rsi, rax
    rsi = t217;

    // 0x140f44057: add rsi, rax
    rsi = v9217;

    // 0x140f4405a: add rsi, rdx
    rsi = v9258;

    // 0x140f44064: imul r15, r11
    r15 = t218;

    // 0x140f44072: imul rax, r15
    rax = t219;

    // 0x140f44076: add rax, qword ptr [rbp - 0x70]
    rax = t220;

    // 0x140f44092: imul r15, rdx
    r15 = t221;

    // 0x140f44096: add r15, rcx
    r15 = t222;

    // 0x140f4409d: add r15, rax
    r15 = v9295;

    // 0x140f440a0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7089;

    // 0x140f440a6: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3606;

    // 0x140f440ad: or eax, edx
    rax = t223;

    // 0x140f440af: lea ecx, [rsi + rdx]
    rcx = t224;

    // 0x140f440b2: mov r8, rdx
    r8 = v9339;

    // 0x140f440b5: mov ebx, ecx
    rbx = t224;

    // 0x140f440b9: mov rax, qword ptr [rbp - 0x80]
    rax = v3528;

    // 0x140f440bd: sub rax, rsi
    rax = v9364;

    // 0x140f440c0: imul rax, rdi
    rax = t225;

    // 0x140f440c4: add rax, rsi
    rax = v9374;

    // 0x140f440d5: mov r9, qword ptr [rbp - 0x140]
    r9 = v3554;

    // 0x140f440dc: imul rdx, r9
    rdx = t226;

    // 0x140f440ee: imul r9, r10
    r9 = t227;

    // 0x140f440fb: and ebx, edx
    rbx = t228;

    // 0x140f440ff: mov r13, rsi
    r13 = v9335;

    // 0x140f44102: mov rdi, rsi
    rdi = v9335;

    // 0x140f44115: mov rdx, r8
    rdx = v9352;

    // 0x140f44118: mov r11, r8
    r11 = v9352;

    // 0x140f4411b: shr rdx, 0x1f
    rdx = t229;

    // 0x140f4411f: lea r8d, [rdx + r13]
    r8 = t230;

    // 0x140f44123: or r13d, edx
    r13 = t231;

    // 0x140f4412a: seta sil
    rsi = t232;

    // 0x140f44132: seta al
    rax = t233;

    // 0x140f44135: add r8d, esi
    r8 = t234;

    // 0x140f44138: mov ebx, r8d
    rbx = t234;

    // 0x140f4413b: and ebx, r14d
    rbx = t235;

    // 0x140f4413e: sub r8d, r13d
    r8 = t236;

    // 0x140f44141: sub r8d, eax
    r8 = t237;

    // 0x140f44144: and r14d, r8d
    r14 = t238;

    // 0x140f44147: shl r8, 0x1f
    r8 = t239;

    // 0x140f4414b: or rcx, r8
    rcx = v9571;

    // 0x140f44152: mov r8, r11
    r8 = v9472;

    // 0x140f44155: shr r8, 0x3e
    r8 = t240;

    // 0x140f4415c: or r11b, r8b
    r11 = t241;

    // 0x140f44162: seta r12b
    r12 = t242;

    // 0x140f44166: add edx, esi
    rdx = t243;

    // 0x140f4416e: sete dl
    rdx = t244;

    // 0x140f44171: and sil, dl
    rsi = t245;

    // 0x140f44174: or sil, r12b
    rsi = t246;

    // 0x140f4417a: seta dl
    rdx = t247;

    // 0x140f4417d: add r13d, eax
    r13 = t248;

    // 0x140f44180: neg r13d
    r13 = t249;

    // 0x140f4418a: sete bl
    rbx = t250;

    // 0x140f4418d: add dil, r8b
    rdi = t241;

    // 0x140f44190: add dil, sil
    rdi = t251;

    // 0x140f44193: and al, bl
    rax = t252;

    // 0x140f44195: or al, dl
    rax = t253;

    // 0x140f44197: add al, r11b
    rax = t254;

    // 0x140f4419a: sub dil, al
    rdi = t255;

    // 0x140f4419d: movzx eax, dil
    rax = t256;

    // 0x140f441a1: shl rax, 0x3e
    rax = t257;

    // 0x140f441af: and rcx, rsi
    rcx = t258;

    // 0x140f441b2: add rcx, r9
    rcx = t259;

    // 0x140f441b5: add rcx, rax
    rcx = t260;

    // 0x140f441b8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8771;

    // 0x140f441bc: imul rcx, rbx
    rcx = t261;

    // 0x140f441c0: mov r11, qword ptr [rbp - 0x178]
    r11 = v5418;

    // 0x140f441c7: add r9, r11
    r9 = v9418;

    // 0x140f441ca: sub r9, rcx
    r9 = t262;

    // 0x140f441cd: mov r13, qword ptr [rbp - 0x160]
    r13 = v9005;

    // 0x140f441d4: imul r9, r13
    r9 = t263;

    // 0x140f441d8: add r9, rcx
    r9 = t264;

    // 0x140f441de: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3554;

    // 0x140f441e5: imul r10, rcx
    r10 = t265;

    // 0x140f441f3: imul rax, rcx
    rax = t266;

    // 0x140f441f7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9401;

    // 0x140f441fb: add rcx, r9
    rcx = t267;

    // 0x140f441fe: sub r10, r9
    r10 = t268;

    // 0x140f44201: sub rax, r9
    rax = t269;

    // 0x140f44204: mov r9, qword ptr [rbp - 0x40]
    r9 = v8477;

    // 0x140f4420c: add rcx, r10
    rcx = v9830;

    // 0x140f4420f: sub rax, r10
    rax = v9846;

    // 0x140f44212: mov r14, qword ptr [rbp - 0x158]
    r14 = v8501;

    // 0x140f4421d: add rax, rcx
    rax = v9860;

    // 0x140f4422a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3541;

    // 0x140f44231: imul rdx, rdi
    rdx = t270;

    // 0x140f4423f: imul rcx, rdi
    rcx = t271;

    // 0x140f44243: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5102;

    // 0x140f4424e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4954;

    // 0x140f4425b: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5246;

    // 0x140f4426d: add rdi, rcx
    rdi = t272;

    // 0x140f44270: add rdi, rsi
    rdi = t273;

    // 0x140f44273: imul rdi, rbx
    rdi = t274;

    // 0x140f44277: add rdx, rdi
    rdx = t275;

    // 0x140f4427a: mov rsi, r11
    rsi = v9777;

    // 0x140f4427d: add rsi, rcx
    rsi = v9900;

    // 0x140f44280: sub rsi, rdi
    rsi = t276;

    // 0x140f44283: sub rcx, rdi
    rcx = t277;

    // 0x140f44286: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6716;

    // 0x140f4428d: add rdi, rcx
    rdi = t278;

    // 0x140f44290: add rcx, qword ptr [rbp - 0x138]
    rcx = v9994;

    // 0x140f44297: imul rsi, r13
    rsi = t279;

    // 0x140f4429b: add rdx, rsi
    rdx = t280;

    // 0x140f4429e: sub rdi, rsi
    rdi = t281;

    // 0x140f442a1: sub rcx, rsi
    rcx = t282;

    // 0x140f442a8: add rdx, rdi
    rdx = v10024;

    // 0x140f442ab: sub rcx, rdi
    rcx = v10040;

    // 0x140f442b2: mov r11, r14
    r11 = v9876;

    // 0x140f442b5: add rcx, rdx
    rcx = v10052;

    // 0x140f442b8: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3567;

    // 0x140f442bf: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4782;

    // 0x140f442c6: sub rdx, rsi
    rdx = v10082;

    // 0x140f442c9: mov r10, qword ptr [rbp - 0x168]
    r10 = v9160;

    // 0x140f442d0: imul rdx, r10
    rdx = t283;

    // 0x140f442d4: add rdx, rsi
    rdx = v10096;

    // 0x140f442d7: mov rdi, rdx
    rdi = v10100;

    // 0x140f442da: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3580;

    // 0x140f442e1: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4724;

    // 0x140f442e8: sub rdx, rsi
    rdx = v10110;

    // 0x140f442eb: imul rdx, r10
    rdx = t284;

    // 0x140f442ef: add rdx, rsi
    rdx = v10122;

    // 0x140f442f2: mov r8, rdx
    r8 = v10126;

    // 0x140f442f5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8037;

    // 0x140f442fc: or rsi, qword ptr [rbp - 0xa8]
    rsi = t285;

    // 0x140f44303: mov r9, qword ptr [rbp - 0x30]
    r9 = v2796;

    // 0x140f4430c: mov bl, byte ptr [rbp - 1]
    rbx = t286;

    // 0x140f44311: or rsi, qword ptr [rbp - 0xb0]
    rsi = t287;

    // 0x140f44318: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3253;

    // 0x140f4431f: mov r14, qword ptr [rbp - 0x28]
    r14 = v8688;

    // 0x140f44326: mov r12, qword ptr [rbp - 0xf8]
    r12 = v8955;

    // 0x140f44331: mov r12, qword ptr [rbp - 0x90]
    r12 = v9106;

    // 0x140f4433c: mov r12, qword ptr [rbp - 0x130]
    r12 = v9184;

    // 0x140f44347: mov r12, qword ptr [rbp - 0x80]
    r12 = v9378;

    // 0x140f4434f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9266;

    // 0x140f44380: mov r12, rsi
    r12 = v10167;

    // 0x140f44383: setne al
    rax = t288;

    // 0x140f44386: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3777;

    // 0x140f44394: or al, bl
    rax = t288;

    // 0x140f44396: and al, dl
    rax = t289;

    // 0x140f44398: movzx eax, al
    rax = t290;

    // 0x140f4439b: mov rbx, qword ptr [rbp - 0x100]
    rbx = v9076;

    // 0x140f443a2: or rax, rbx
    rax = v10332;

    // 0x140f443a5: imul rcx, rax
    rcx = t291;

    // 0x140f443a9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2907;

    // 0x140f443ad: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6287;

    // 0x140f443c4: add rax, rcx
    rax = t292;

    // 0x140f443ce: mov rax, qword ptr [rbp - 0x148]
    rax = v3593;

    // 0x140f443d5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4709;

    // 0x140f443dc: sub rax, rcx
    rax = v10388;

    // 0x140f443df: imul rax, r10
    rax = t293;

    // 0x140f443e3: add rax, rcx
    rax = v10400;

    // 0x140f443ed: mov rax, qword ptr [rbp - 0x120]
    rax = v3606;

    // 0x140f443f4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4739;

    // 0x140f443fb: sub rax, rcx
    rax = v10423;

    // 0x140f443fe: imul rax, r10
    rax = t294;

    // 0x140f44402: add rax, rcx
    rax = v10435;

    // 0x140f4440c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7110;

    // 0x140f44413: mov rax, r8
    rax = v10458;

    // 0x140f44416: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3619;

    // 0x140f4441d: sub rax, rsi
    rax = t295;

    // 0x140f44420: imul rax, qword ptr [rbp - 0x20]
    rax = t296;

    // 0x140f44432: sub rcx, rsi
    rcx = t297;

    // 0x140f44435: sub rcx, rax
    rcx = t298;

    // 0x140f44442: add rdx, rcx
    rdx = t299;

    // 0x140f44445: imul rdx, r13
    rdx = t300;

    // 0x140f44449: add rdx, rax
    rdx = t301;

    // 0x140f4444c: add rsi, rdx
    rsi = t302;

    // 0x140f4444f: neg rdx
    rdx = t303;

    // 0x140f44456: add rdx, rsi
    rdx = v10523;

    // 0x140f4446b: add rax, qword ptr [rbp - 0xb8]
    rax = t304;

    // 0x140f44472: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3476;

    // 0x140f44479: mov rdx, r8
    rdx = v10458;

    // 0x140f4447c: sub rcx, r8
    rcx = v10572;

    // 0x140f4447f: add rax, rcx
    rax = t305;

    // 0x140f44482: add rcx, qword ptr [rbp - 0x98]
    rcx = t306;

    // 0x140f44489: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8064;

    // 0x140f4448d: imul rax, rbx
    rax = t307;

    // 0x140f44491: add rdx, rax
    rdx = v10602;

    // 0x140f44494: sub rcx, rax
    rcx = t308;

    // 0x140f444a1: add rax, rcx
    rax = t309;

    // 0x140f444a4: mov r10, r11
    r10 = v10072;

    // 0x140f444ab: add rax, rdx
    rax = v10606;

    // 0x140f444e5: mov r9, rdi
    r9 = v10347;

    // 0x140f444fe: mov r8, qword ptr [rbp - 0x10]
    r8 = v7497;

    // 0x140f44502: imul rax, r8
    rax = v10718;

    // 0x140f44510: imul r8, rcx
    r8 = v10726;

    // 0x140f44522: imul rdx, qword ptr [rbp - 0x68]
    rdx = t310;

    // 0x140f44527: sub r8, rdx
    r8 = t311;

    // 0x140f44534: add rsi, r8
    rsi = t312;

    // 0x140f44537: imul rsi, qword ptr [rbp - 0x48]
    rsi = v10750;

    // 0x140f4453c: sub r8, rsi
    r8 = t313;

    // 0x140f44549: add rdi, r8
    rdi = t314;

    // 0x140f4454c: imul rdi, rbx
    rdi = t315;

    // 0x140f44550: sub r8, rdi
    r8 = t316;

    // 0x140f44553: add rcx, r8
    rcx = t317;

    // 0x140f4455b: sub r8, rcx
    r8 = v10784;

    // 0x140f44568: add r8, r11
    r8 = t318;

    // 0x140f4456b: add r8, 0x504ec
    r8 = t319;

    // 0x140f44579: add rax, rdx
    rax = t320;

    // 0x140f4457c: add rax, rsi
    rax = t321;

    // 0x140f4457f: add rax, rdi
    rax = t322;

    // 0x140f44582: add rax, rcx
    rax = v10858;

    // 0x140f44585: add rax, r8
    rax = v10866;

    // 0x140f44592: add rcx, rax
    rcx = t323;

    // 0x140f44595: add rcx, r14
    rcx = t324;

    // 0x140f4459f: pop rbp
    rbp = v2057;

    // 0x140486817: mov rsp, r12
    rsp = v10302;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10182;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10195;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10208;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10221;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10234;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9882;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10074;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10108;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10134;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10369;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10404;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10439;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10543;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140486827: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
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
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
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
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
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
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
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
    *(uint8_t*)0x7fff001fee27 = t353;
    *(uint8_t*)0x7fff001fee26 = t354;
    *(uint8_t*)0x7fff001fee25 = t355;
    *(uint8_t*)0x7fff001fee24 = t356;
    *(uint8_t*)0x7fff001fee23 = t357;
    *(uint8_t*)0x7fff001fee22 = t358;
    *(uint8_t*)0x7fff001fee21 = t359;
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
    *(uint8_t*)0x7fff001fef2f = t360;
    *(uint8_t*)0x7fff001fef2e = t361;
    *(uint8_t*)0x7fff001fef2d = t362;
    *(uint8_t*)0x7fff001fef2c = t363;
    *(uint8_t*)0x7fff001fef2b = t364;
    *(uint8_t*)0x7fff001fef2a = t365;
    *(uint8_t*)0x7fff001fef29 = t366;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t367;
    *(uint8_t*)0x7fff001fef3e = t368;
    *(uint8_t*)0x7fff001fef3d = t369;
    *(uint8_t*)0x7fff001fef3c = t370;
    *(uint8_t*)0x7fff001fef3b = t371;
    *(uint8_t*)0x7fff001fef3a = t372;
    *(uint8_t*)0x7fff001fef39 = t373;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t374;
    *(uint8_t*)0x7fff001fef46 = t375;
    *(uint8_t*)0x7fff001fef45 = t376;
    *(uint8_t*)0x7fff001fef44 = t377;
    *(uint8_t*)0x7fff001fef43 = t378;
    *(uint8_t*)0x7fff001fef42 = t379;
    *(uint8_t*)0x7fff001fef41 = t380;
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
    *(uint8_t*)0x7fff001fef67 = t381;
    *(uint8_t*)0x7fff001fef66 = t382;
    *(uint8_t*)0x7fff001fef65 = t383;
    *(uint8_t*)0x7fff001fef64 = t384;
    *(uint8_t*)0x7fff001fef63 = t385;
    *(uint8_t*)0x7fff001fef62 = t386;
    *(uint8_t*)0x7fff001fef61 = t387;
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
    *(uint8_t*)0x7fff001fef97 = t388;
    *(uint8_t*)0x7fff001fef96 = t389;
    *(uint8_t*)0x7fff001fef95 = t390;
    *(uint8_t*)0x7fff001fef94 = t391;
    *(uint8_t*)0x7fff001fef93 = t392;
    *(uint8_t*)0x7fff001fef92 = t393;
    *(uint8_t*)0x7fff001fef91 = t394;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t395;
    *(uint8_t*)0x7fff001fef9e = t396;
    *(uint8_t*)0x7fff001fef9d = t397;
    *(uint8_t*)0x7fff001fef9c = t398;
    *(uint8_t*)0x7fff001fef9b = t399;
    *(uint8_t*)0x7fff001fef9a = t400;
    *(uint8_t*)0x7fff001fef99 = t401;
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
    *(uint8_t*)0x7fff001fefb7 = t402;
    *(uint8_t*)0x7fff001fefb6 = t403;
    *(uint8_t*)0x7fff001fefb5 = t404;
    *(uint8_t*)0x7fff001fefb4 = t405;
    *(uint8_t*)0x7fff001fefb3 = t406;
    *(uint8_t*)0x7fff001fefb2 = t407;
    *(uint8_t*)0x7fff001fefb1 = t408;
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

    // 0x1404834d5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d9bbff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d9bc10: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f42be0: push rbp
    *(uint8_t*)0x7fff001fee37 = t381;
    *(uint8_t*)0x7fff001fee36 = t382;
    *(uint8_t*)0x7fff001fee35 = t383;
    *(uint8_t*)0x7fff001fee34 = t384;
    *(uint8_t*)0x7fff001fee33 = t385;
    *(uint8_t*)0x7fff001fee32 = t386;
    *(uint8_t*)0x7fff001fee31 = t387;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f42c1c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbbeed79234f2d6e8;

    // 0x140f42c23: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2824;

    // 0x140f42c34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2c0912f9e610b84;

    // 0x140f42c3b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x140f42c49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2c0912f9e610b83;

    // 0x140f42c4c: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x77;
    *(uint8_t*)0x7fff001fee06 = 0x64;
    *(uint8_t*)0x7fff001fee05 = 0x70;
    *(uint8_t*)0x7fff001fee04 = 0xf9;
    *(uint8_t*)0x7fff001fee03 = 0xcd;
    *(uint8_t*)0x7fff001fee02 = 0xf;
    *(uint8_t*)0x7fff001fee01 = 0xa;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x140f42c53: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f42c81: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2901;

    // 0x140f42c8b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2907;

    // 0x140f42ca2: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x140f42cce: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3051;

    // 0x140f42d0e: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3104;

    // 0x140f42d59: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42d62: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42d9e: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42da5: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42dbc: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42dca: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42df7: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3458;

    // 0x140f42dfe: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x8b;
    *(uint8_t*)0x7fff001fece6 = 0xd4;
    *(uint8_t*)0x7fff001fece5 = 0xaf;
    *(uint8_t*)0x7fff001fece4 = 0xf8;
    *(uint8_t*)0x7fff001fece3 = 0x8;
    *(uint8_t*)0x7fff001fece2 = 0x95;
    *(uint8_t*)0x7fff001fece1 = 0x9d;
    *(uint64_t*)0x7fff001fece0 = v3476;

    // 0x140f42e09: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t409;
    *(uint8_t*)0x7fff001fed3e = t410;
    *(uint8_t*)0x7fff001fed3d = t411;
    *(uint8_t*)0x7fff001fed3c = t412;
    *(uint8_t*)0x7fff001fed3b = t413;
    *(uint8_t*)0x7fff001fed3a = t414;
    *(uint8_t*)0x7fff001fed39 = t415;
    *(uint64_t*)0x7fff001fed38 = v3489;

    // 0x140f42e14: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t416;
    *(uint8_t*)0x7fff001fed36 = t417;
    *(uint8_t*)0x7fff001fed35 = t418;
    *(uint8_t*)0x7fff001fed34 = t419;
    *(uint8_t*)0x7fff001fed33 = t420;
    *(uint8_t*)0x7fff001fed32 = t421;
    *(uint8_t*)0x7fff001fed31 = t422;
    *(uint64_t*)0x7fff001fed30 = v3502;

    // 0x140f42e1f: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3515;

    // 0x140f42e2a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t423;
    *(uint8_t*)0x7fff001fedb6 = t424;
    *(uint8_t*)0x7fff001fedb5 = t425;
    *(uint8_t*)0x7fff001fedb4 = t426;
    *(uint8_t*)0x7fff001fedb3 = t427;
    *(uint8_t*)0x7fff001fedb2 = t428;
    *(uint8_t*)0x7fff001fedb1 = t429;
    *(uint64_t*)0x7fff001fedb0 = v3528;

    // 0x140f42e35: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t430;
    *(uint8_t*)0x7fff001fedae = t431;
    *(uint8_t*)0x7fff001fedad = t432;
    *(uint8_t*)0x7fff001fedac = t433;
    *(uint8_t*)0x7fff001fedab = t434;
    *(uint8_t*)0x7fff001fedaa = t435;
    *(uint8_t*)0x7fff001feda9 = t436;
    *(uint64_t*)0x7fff001feda8 = v3541;

    // 0x140f42e43: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t437;
    *(uint8_t*)0x7fff001fecf6 = t438;
    *(uint8_t*)0x7fff001fecf5 = t439;
    *(uint8_t*)0x7fff001fecf4 = t440;
    *(uint8_t*)0x7fff001fecf3 = t441;
    *(uint8_t*)0x7fff001fecf2 = t442;
    *(uint8_t*)0x7fff001fecf1 = t443;
    *(uint64_t*)0x7fff001fecf0 = v3554;

    // 0x140f42e51: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t444;
    *(uint8_t*)0x7fff001fecae = t445;
    *(uint8_t*)0x7fff001fecad = t446;
    *(uint8_t*)0x7fff001fecac = t447;
    *(uint8_t*)0x7fff001fecab = t448;
    *(uint8_t*)0x7fff001fecaa = t449;
    *(uint8_t*)0x7fff001feca9 = t450;
    *(uint64_t*)0x7fff001feca8 = v3567;

    // 0x140f42e5f: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t451;
    *(uint8_t*)0x7fff001fec9e = t452;
    *(uint8_t*)0x7fff001fec9d = t453;
    *(uint8_t*)0x7fff001fec9c = t454;
    *(uint8_t*)0x7fff001fec9b = t455;
    *(uint8_t*)0x7fff001fec9a = t456;
    *(uint8_t*)0x7fff001fec99 = t457;
    *(uint64_t*)0x7fff001fec98 = v3580;

    // 0x140f42e6d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t458;
    *(uint8_t*)0x7fff001fecee = t459;
    *(uint8_t*)0x7fff001feced = t460;
    *(uint8_t*)0x7fff001fecec = t461;
    *(uint8_t*)0x7fff001feceb = t462;
    *(uint8_t*)0x7fff001fecea = t463;
    *(uint8_t*)0x7fff001fece9 = t464;
    *(uint64_t*)0x7fff001fece8 = v3593;

    // 0x140f42e7b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t465;
    *(uint8_t*)0x7fff001fed16 = t466;
    *(uint8_t*)0x7fff001fed15 = t467;
    *(uint8_t*)0x7fff001fed14 = t468;
    *(uint8_t*)0x7fff001fed13 = t469;
    *(uint8_t*)0x7fff001fed12 = t470;
    *(uint8_t*)0x7fff001fed11 = t471;
    *(uint64_t*)0x7fff001fed10 = v3606;

    // 0x140f42e89: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t472;
    *(uint8_t*)0x7fff001fec8e = t473;
    *(uint8_t*)0x7fff001fec8d = t474;
    *(uint8_t*)0x7fff001fec8c = t475;
    *(uint8_t*)0x7fff001fec8b = t476;
    *(uint8_t*)0x7fff001fec8a = t477;
    *(uint8_t*)0x7fff001fec89 = t478;
    *(uint64_t*)0x7fff001fec88 = v3619;

    // 0x140f42e90: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v3253;

    // 0x140f42eac: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3647;

    // 0x140f42eba: mov qword ptr [rax + rsi], r10
    *(uint8_t*)0x7fff001ff03f = 0x11;
    *(uint8_t*)0x7fff001ff03e = 0xf7;
    *(uint8_t*)0x7fff001ff03d = 0x19;
    *(uint8_t*)0x7fff001ff03c = 0xde;
    *(uint8_t*)0x7fff001ff03b = 0xec;
    *(uint8_t*)0x7fff001ff03a = 0x5b;
    *(uint8_t*)0x7fff001ff039 = 0x60;
    *(uint64_t*)0x7fff001ff038 = v3458;

    // 0x140f42ecf: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v3677;

    // 0x140f42eed: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3707;

    // 0x140f42f20: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0xff;
    *(uint8_t*)0x7fff001feca4 = 0xfe;
    *(uint8_t*)0x7fff001feca3 = 0xbf;
    *(uint8_t*)0x7fff001feca2 = 0xf1;
    *(uint8_t*)0x7fff001feca1 = 0x5a;
    *(uint64_t*)0x7fff001feca0 = v3777;

    // 0x140f42f5f: cmp rdx, 0x70
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f42f7f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x30d0b3374e37b644;

    // 0x140f42fcb: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3980;

    // 0x140f43028: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f43039: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v4113;

    // 0x140f4304d: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4143;

    // 0x140f43060: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f4307b: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v4211;

    // 0x140f4308f: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3822;

    // 0x140f43093: cmp rcx, r12
    *(bytes<0>*)<sym> = 0xb8;

    // 0x140f430ae: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001ff037 = t479;
    *(uint8_t*)0x7fff001ff036 = t480;
    *(uint8_t*)0x7fff001ff035 = t481;
    *(uint8_t*)0x7fff001ff034 = t482;
    *(uint8_t*)0x7fff001ff033 = t483;
    *(uint8_t*)0x7fff001ff032 = t484;
    *(uint8_t*)0x7fff001ff031 = t485;
    *(uint64_t*)0x7fff001ff030 = v4268;

    // 0x140f430ca: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4309;

    // 0x140f430db: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xc0;

    // 0x140f430f9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4377;

    // 0x140f4310c: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xcc;
    *(uint8_t*)0x7fff001fedc6 = 0xbc;
    *(uint8_t*)0x7fff001fedc5 = 0xda;
    *(uint8_t*)0x7fff001fedc4 = 0x55;
    *(uint8_t*)0x7fff001fedc3 = 0xe2;
    *(uint8_t*)0x7fff001fedc2 = 0x4a;
    *(uint8_t*)0x7fff001fedc1 = 0x70;
    *(uint64_t*)0x7fff001fedc0 = v3835;

    // 0x140f43113: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f43116: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4179;

    // 0x140f4312f: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3895;

    // 0x140f4313f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f4314e: mov qword ptr [r8 + rdx], r13
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x40;
    *(uint8_t*)0x7fff001ff02a = 0xe;
    *(uint8_t*)0x7fff001ff029 = 0x9c;
    *(uint64_t*)0x7fff001ff028 = v4065;

    // 0x140f4319e: mov edx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x140f431a0: and edx, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x140f431a3: lea r8d, [rax + 0x68]
    *(bytes<0>*)<sym> = t488;

    // 0x140f431a7: and r8d, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x140f431b1: mov esi, eax
    *(bytes<0>*)<sym> = t490;

    // 0x140f431b9: and esi, r15d
    *(bytes<0>*)<sym> = t491;

    // 0x140f431bc: cmp r8d, edx
    *(bytes<0>*)<sym> = t492;

    // 0x140f431bf: adc eax, 0
    *(bytes<0>*)<sym> = t493;

    // 0x140f431cb: and edx, r15d
    *(bytes<0>*)<sym> = t494;

    // 0x140f431d2: cmp edx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x140f431e6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4709;

    // 0x140f431f8: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4724;

    // 0x140f4320a: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4739;

    // 0x140f4321c: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4754;

    // 0x140f43227: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4767;

    // 0x140f4323b: movzx eax, r10b
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x140f43266: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4836;

    // 0x140f4329e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t498;
    *(uint8_t*)0x7fff001fed6e = t499;
    *(uint8_t*)0x7fff001fed6d = t500;
    *(uint8_t*)0x7fff001fed6c = t501;
    *(uint8_t*)0x7fff001fed6b = t502;
    *(uint8_t*)0x7fff001fed6a = t503;
    *(uint8_t*)0x7fff001fed69 = t504;
    *(uint64_t*)0x7fff001fed68 = v4904;

    // 0x140f432ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4931;

    // 0x140f432c8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x44;
    *(uint8_t*)0x7fff001fed4a = 0x59;
    *(uint8_t*)0x7fff001fed49 = 0x74;
    *(uint64_t*)0x7fff001fed48 = v4954;

    // 0x140f432fb: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4782;

    // 0x140f43308: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f43314: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x4459741e;

    // 0x140f4332b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0x89;
    *(uint8_t*)0x7fff001fed51 = 0xa;
    *(uint64_t*)0x7fff001fed50 = v5102;

    // 0x140f43346: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xf75f7ffc;

    // 0x140f43374: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f43382: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f43392: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5246;

    // 0x140f43399: cmp r10d, 0x772e2870
    *(bytes<0>*)<sym> = 0x8e890a2a;

    // 0x140f433a4: cmp r11d, 0x7176f5d6
    *(bytes<0>*)<sym> = 0x8e890a2a;

    // 0x140f433be: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x73efefc0;

    // 0x140f433cc: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x73efefc0;

    // 0x140f43413: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5418;

    // 0x140f43428: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5451;

    // 0x140f43447: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xd8;

    // 0x140f43483: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5510;

    // 0x140f434a1: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5582;

    // 0x140f434b9: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5617;

    // 0x140f434c0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f434ee: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5655;

    // 0x140f43523: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5597;

    // 0x140f4356a: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5828;

    // 0x140f4364f: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v6103;

    // 0x140f43661: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6136;

    // 0x140f4366d: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6153;

    // 0x140f436bc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f436cd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x11;
    *(uint8_t*)0x7fff001fed66 = 0xf7;
    *(uint8_t*)0x7fff001fed65 = 0x19;
    *(uint8_t*)0x7fff001fed64 = 0xdd;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0x4c;
    *(uint8_t*)0x7fff001fed61 = 0xbb;
    *(uint64_t*)0x7fff001fed60 = v6270;

    // 0x140f436de: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x97;
    *(uint8_t*)0x7fff001fed0e = 0x23;
    *(uint8_t*)0x7fff001fed0d = 0x85;
    *(uint8_t*)0x7fff001fed0c = 0x3e;
    *(uint8_t*)0x7fff001fed0b = 0x31;
    *(uint8_t*)0x7fff001fed0a = 0xf6;
    *(uint8_t*)0x7fff001fed09 = 0x23;
    *(uint64_t*)0x7fff001fed08 = v6287;

    // 0x140f43726: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6366;

    // 0x140f43787: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f437c1: cmp qword ptr [rbp - 0x50], rdi
    *(bytes<0>*)<sym> = v6366;

    // 0x140f437c8: cmp r15, rdi
    *(bytes<0>*)<sym> = v6419;

    // 0x140f437e6: cmp r8, r12
    *(bytes<0>*)<sym> = v6474;

    // 0x140f43800: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6680;

    // 0x140f43814: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x51;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x8;
    *(uint8_t*)0x7fff001fed6c = 0xd0;
    *(uint8_t*)0x7fff001fed6b = 0x96;
    *(uint8_t*)0x7fff001fed6a = 0x27;
    *(uint8_t*)0x7fff001fed69 = 0xa3;
    *(uint64_t*)0x7fff001fed68 = v6716;

    // 0x140f4395e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7089;

    // 0x140f43976: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7110;

    // 0x140f439b1: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x11;
    *(uint8_t*)0x7fff001ff00e = 0xf7;
    *(uint8_t*)0x7fff001ff00d = 0x19;
    *(uint8_t*)0x7fff001ff00c = 0xde;
    *(uint8_t*)0x7fff001ff00b = 0xec;
    *(uint8_t*)0x7fff001ff00a = 0x5b;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6802;

    // 0x140f439cc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6cf849e91854192;

    // 0x140f43ad1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7497;

    // 0x140f43aed: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v7533;

    // 0x140f43afc: and eax, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x140f43b02: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t506;
    *(uint8_t*)0x7fff001fedce = t507;
    *(uint8_t*)0x7fff001fedcd = t508;
    *(uint8_t*)0x7fff001fedcc = t509;
    *(uint8_t*)0x7fff001fedcb = t510;
    *(uint8_t*)0x7fff001fedca = t511;
    *(uint8_t*)0x7fff001fedc9 = t512;
    *(uint64_t*)0x7fff001fedc8 = v7560;

    // 0x140f43b3f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x8b;
    *(uint8_t*)0x7fff001fedde = 0xd4;
    *(uint8_t*)0x7fff001feddd = 0xaf;
    *(uint8_t*)0x7fff001feddc = 0xf8;
    *(uint8_t*)0x7fff001feddb = 0x8;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0x9d;
    *(uint64_t*)0x7fff001fedd8 = v7640;

    // 0x140f43bf0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t513;
    *(uint8_t*)0x7fff001fed86 = t514;
    *(uint8_t*)0x7fff001fed85 = t515;
    *(uint8_t*)0x7fff001fed84 = t516;
    *(uint8_t*)0x7fff001fed83 = t517;
    *(uint8_t*)0x7fff001fed82 = t518;
    *(uint8_t*)0x7fff001fed81 = t519;
    *(uint64_t*)0x7fff001fed80 = v7840;

    // 0x140f43c0e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t520;
    *(uint8_t*)0x7fff001fed8e = t521;
    *(uint8_t*)0x7fff001fed8d = t522;
    *(uint8_t*)0x7fff001fed8c = t523;
    *(uint8_t*)0x7fff001fed8b = t524;
    *(uint8_t*)0x7fff001fed8a = t525;
    *(uint8_t*)0x7fff001fed89 = t526;
    *(uint64_t*)0x7fff001fed88 = v7880;

    // 0x140f43c19: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t527;
    *(uint8_t*)0x7fff001feda6 = t528;
    *(uint8_t*)0x7fff001feda5 = t529;
    *(uint8_t*)0x7fff001feda4 = t530;
    *(uint8_t*)0x7fff001feda3 = t531;
    *(uint8_t*)0x7fff001feda2 = t532;
    *(uint8_t*)0x7fff001feda1 = t533;
    *(uint64_t*)0x7fff001feda0 = v7898;

    // 0x140f43c3b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7942;

    // 0x140f43c8b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t534;
    *(uint8_t*)0x7fff001fed96 = t535;
    *(uint8_t*)0x7fff001fed95 = t536;
    *(uint8_t*)0x7fff001fed94 = t537;
    *(uint8_t*)0x7fff001fed93 = t538;
    *(uint8_t*)0x7fff001fed92 = t539;
    *(uint8_t*)0x7fff001fed91 = t540;
    *(uint64_t*)0x7fff001fed90 = v8037;

    // 0x140f43c9b: movzx ecx, bl
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x140f43c9e: and edi, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x140f43ca3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t544;
    *(uint8_t*)0x7fff001fee1e = t545;
    *(uint8_t*)0x7fff001fee1d = t546;
    *(uint8_t*)0x7fff001fee1c = t547;
    *(uint8_t*)0x7fff001fee1b = t548;
    *(uint8_t*)0x7fff001fee1a = t549;
    *(uint8_t*)0x7fff001fee19 = t550;
    *(uint64_t*)0x7fff001fee18 = v8064;

    // 0x140f43cd6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t551;
    *(uint8_t*)0x7fff001fed7e = t552;
    *(uint8_t*)0x7fff001fed7d = t553;
    *(uint8_t*)0x7fff001fed7c = t554;
    *(uint8_t*)0x7fff001fed7b = t555;
    *(uint8_t*)0x7fff001fed7a = t556;
    *(uint8_t*)0x7fff001fed79 = t557;
    *(uint64_t*)0x7fff001fed78 = v8135;

    // 0x140f43e40: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t558;
    *(uint8_t*)0x7fff001fed9e = t559;
    *(uint8_t*)0x7fff001fed9d = t560;
    *(uint8_t*)0x7fff001fed9c = t561;
    *(uint8_t*)0x7fff001fed9b = t562;
    *(uint8_t*)0x7fff001fed9a = t563;
    *(uint8_t*)0x7fff001fed99 = t564;
    *(uint64_t*)0x7fff001fed98 = v8552;

    // 0x140f43e9b: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v8688;

    // 0x140f43f80: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t572;
    *(uint8_t*)0x7fff001fed3e = t573;
    *(uint8_t*)0x7fff001fed3d = t574;
    *(uint8_t*)0x7fff001fed3c = t575;
    *(uint8_t*)0x7fff001fed3b = t576;
    *(uint8_t*)0x7fff001fed3a = t577;
    *(uint8_t*)0x7fff001fed39 = t578;
    *(uint64_t*)0x7fff001fed38 = v8955;

    // 0x140f43f98: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t579;
    *(uint8_t*)0x7fff001fee16 = t580;
    *(uint8_t*)0x7fff001fee15 = t581;
    *(uint8_t*)0x7fff001fee14 = t582;
    *(uint8_t*)0x7fff001fee13 = t583;
    *(uint8_t*)0x7fff001fee12 = t584;
    *(uint8_t*)0x7fff001fee11 = t585;
    *(uint64_t*)0x7fff001fee10 = v8771;

    // 0x140f43fa9: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t586;
    *(uint8_t*)0x7fff001fecd6 = t587;
    *(uint8_t*)0x7fff001fecd5 = t588;
    *(uint8_t*)0x7fff001fecd4 = t589;
    *(uint8_t*)0x7fff001fecd3 = t590;
    *(uint8_t*)0x7fff001fecd2 = t591;
    *(uint8_t*)0x7fff001fecd1 = t592;
    *(uint64_t*)0x7fff001fecd0 = v9005;

    // 0x140f43fcd: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8477;

    // 0x140f43fd4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9076;

    // 0x140f43fe5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t593;
    *(uint8_t*)0x7fff001feda6 = t594;
    *(uint8_t*)0x7fff001feda5 = t595;
    *(uint8_t*)0x7fff001feda4 = t596;
    *(uint8_t*)0x7fff001feda3 = t597;
    *(uint8_t*)0x7fff001feda2 = t598;
    *(uint8_t*)0x7fff001feda1 = t599;
    *(uint64_t*)0x7fff001feda0 = v9106;

    // 0x140f4400f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t600;
    *(uint8_t*)0x7fff001fecce = t601;
    *(uint8_t*)0x7fff001feccd = t602;
    *(uint8_t*)0x7fff001feccc = t603;
    *(uint8_t*)0x7fff001feccb = t604;
    *(uint8_t*)0x7fff001fecca = t605;
    *(uint8_t*)0x7fff001fecc9 = t606;
    *(uint64_t*)0x7fff001fecc8 = v9160;

    // 0x140f44019: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t607;
    *(uint8_t*)0x7fff001fed06 = t608;
    *(uint8_t*)0x7fff001fed05 = t609;
    *(uint8_t*)0x7fff001fed04 = t610;
    *(uint8_t*)0x7fff001fed03 = t611;
    *(uint8_t*)0x7fff001fed02 = t612;
    *(uint8_t*)0x7fff001fed01 = t613;
    *(uint64_t*)0x7fff001fed00 = v9184;

    // 0x140f44050: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8501;

    // 0x140f4405d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t614;
    *(uint8_t*)0x7fff001fed5e = t615;
    *(uint8_t*)0x7fff001fed5d = t616;
    *(uint8_t*)0x7fff001fed5c = t617;
    *(uint8_t*)0x7fff001fed5b = t618;
    *(uint8_t*)0x7fff001fed5a = t619;
    *(uint8_t*)0x7fff001fed59 = t620;
    *(uint64_t*)0x7fff001fed58 = v9266;

    // 0x140f440ad: or eax, edx
    *(bytes<0>*)<sym> = t621;

    // 0x140f440af: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t621;

    // 0x140f440c7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t622;
    *(uint8_t*)0x7fff001fedb6 = t623;
    *(uint8_t*)0x7fff001fedb5 = t624;
    *(uint8_t*)0x7fff001fedb4 = t625;
    *(uint8_t*)0x7fff001fedb3 = t626;
    *(uint8_t*)0x7fff001fedb2 = t627;
    *(uint8_t*)0x7fff001fedb1 = t628;
    *(uint64_t*)0x7fff001fedb0 = v9378;

    // 0x140f440e0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t629;
    *(uint8_t*)0x7fff001fedd6 = t630;
    *(uint8_t*)0x7fff001fedd5 = t631;
    *(uint8_t*)0x7fff001fedd4 = t632;
    *(uint8_t*)0x7fff001fedd3 = t633;
    *(uint8_t*)0x7fff001fedd2 = t634;
    *(uint8_t*)0x7fff001fedd1 = t635;
    *(uint64_t*)0x7fff001fedd0 = v9401;

    // 0x140f440fb: and ebx, edx
    *(bytes<0>*)<sym> = t636;

    // 0x140f4411f: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t637;

    // 0x140f44123: or r13d, edx
    *(bytes<0>*)<sym> = t637;

    // 0x140f44128: cmp eax, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x140f44130: cmp ecx, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x140f44135: add r8d, esi
    *(bytes<0>*)<sym> = t639;

    // 0x140f4413b: and ebx, r14d
    *(bytes<0>*)<sym> = t640;

    // 0x140f4413e: sub r8d, r13d
    *(bytes<0>*)<sym> = t641;

    // 0x140f44141: sub r8d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x140f44144: and r14d, r8d
    *(bytes<0>*)<sym> = t643;

    // 0x140f4415f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x140f44166: add edx, esi
    *(bytes<0>*)<sym> = t645;

    // 0x140f44168: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t646;

    // 0x140f44177: cmp r14d, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x140f4417d: add r13d, eax
    *(bytes<0>*)<sym> = t648;

    // 0x140f44180: neg r13d
    *(bytes<0>*)<sym> = t649;

    // 0x140f44183: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t650;

    // 0x140f4419d: movzx eax, dil
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x140f44323: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = t653;
    *(uint8_t*)0x7fff001fee46 = t654;
    *(uint8_t*)0x7fff001fee45 = t655;
    *(uint8_t*)0x7fff001fee44 = t656;
    *(uint8_t*)0x7fff001fee43 = t657;
    *(uint8_t*)0x7fff001fee42 = t658;
    *(uint8_t*)0x7fff001fee41 = t659;
    *(uint64_t*)0x7fff001fee40 = v10169;

    // 0x140f4432d: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t660;
    *(uint8_t*)0x7fff001fee4e = t661;
    *(uint8_t*)0x7fff001fee4d = t662;
    *(uint8_t*)0x7fff001fee4c = t663;
    *(uint8_t*)0x7fff001fee4b = t664;
    *(uint8_t*)0x7fff001fee4a = t665;
    *(uint8_t*)0x7fff001fee49 = t666;
    *(uint64_t*)0x7fff001fee48 = v10182;

    // 0x140f44338: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t667;
    *(uint8_t*)0x7fff001fee76 = t668;
    *(uint8_t*)0x7fff001fee75 = t669;
    *(uint8_t*)0x7fff001fee74 = t670;
    *(uint8_t*)0x7fff001fee73 = t671;
    *(uint8_t*)0x7fff001fee72 = t672;
    *(uint8_t*)0x7fff001fee71 = t673;
    *(uint64_t*)0x7fff001fee70 = v10195;

    // 0x140f44343: mov qword ptr [rsi + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t674;
    *(uint8_t*)0x7fff001fee8e = t675;
    *(uint8_t*)0x7fff001fee8d = t676;
    *(uint8_t*)0x7fff001fee8c = t677;
    *(uint8_t*)0x7fff001fee8b = t678;
    *(uint8_t*)0x7fff001fee8a = t679;
    *(uint8_t*)0x7fff001fee89 = t680;
    *(uint64_t*)0x7fff001fee88 = v10208;

    // 0x140f4434b: mov qword ptr [rsi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t681;
    *(uint8_t*)0x7fff001fee96 = t682;
    *(uint8_t*)0x7fff001fee95 = t683;
    *(uint8_t*)0x7fff001fee94 = t684;
    *(uint8_t*)0x7fff001fee93 = t685;
    *(uint8_t*)0x7fff001fee92 = t686;
    *(uint8_t*)0x7fff001fee91 = t687;
    *(uint64_t*)0x7fff001fee90 = v10221;

    // 0x140f44356: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t688;
    *(uint8_t*)0x7fff001feece = t689;
    *(uint8_t*)0x7fff001feecd = t690;
    *(uint8_t*)0x7fff001feecc = t691;
    *(uint8_t*)0x7fff001feecb = t692;
    *(uint8_t*)0x7fff001feeca = t693;
    *(uint8_t*)0x7fff001feec9 = t694;
    *(uint64_t*)0x7fff001feec8 = v10234;

    // 0x140f4435d: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t695;
    *(uint8_t*)0x7fff001feeee = t696;
    *(uint8_t*)0x7fff001feeed = t697;
    *(uint8_t*)0x7fff001feeec = t698;
    *(uint8_t*)0x7fff001feeeb = t699;
    *(uint8_t*)0x7fff001feeea = t700;
    *(uint8_t*)0x7fff001feee9 = t701;
    *(uint64_t*)0x7fff001feee8 = v9327;

    // 0x140f44364: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t702;
    *(uint8_t*)0x7fff001fef2e = t703;
    *(uint8_t*)0x7fff001fef2d = t704;
    *(uint8_t*)0x7fff001fef2c = t705;
    *(uint8_t*)0x7fff001fef2b = t706;
    *(uint8_t*)0x7fff001fef2a = t707;
    *(uint8_t*)0x7fff001fef29 = t708;
    *(uint64_t*)0x7fff001fef28 = v9882;

    // 0x140f4436b: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t709;
    *(uint8_t*)0x7fff001fef36 = t710;
    *(uint8_t*)0x7fff001fef35 = t711;
    *(uint8_t*)0x7fff001fef34 = t712;
    *(uint8_t*)0x7fff001fef33 = t713;
    *(uint8_t*)0x7fff001fef32 = t714;
    *(uint8_t*)0x7fff001fef31 = t715;
    *(uint64_t*)0x7fff001fef30 = v10074;

    // 0x140f44372: mov qword ptr [rsi + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t716;
    *(uint8_t*)0x7fff001fef3e = t717;
    *(uint8_t*)0x7fff001fef3d = t718;
    *(uint8_t*)0x7fff001fef3c = t719;
    *(uint8_t*)0x7fff001fef3b = t720;
    *(uint8_t*)0x7fff001fef3a = t721;
    *(uint8_t*)0x7fff001fef39 = t722;
    *(uint64_t*)0x7fff001fef38 = v10108;

    // 0x140f44379: mov qword ptr [rsi + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t723;
    *(uint8_t*)0x7fff001fef66 = t724;
    *(uint8_t*)0x7fff001fef65 = t725;
    *(uint8_t*)0x7fff001fef64 = t726;
    *(uint8_t*)0x7fff001fef63 = t727;
    *(uint8_t*)0x7fff001fef62 = t728;
    *(uint8_t*)0x7fff001fef61 = t729;
    *(uint64_t*)0x7fff001fef60 = v10134;

    // 0x140f44398: movzx eax, al
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x140f443c7: mov qword ptr [rsi + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t732;
    *(uint8_t*)0x7fff001fef6e = t733;
    *(uint8_t*)0x7fff001fef6d = t734;
    *(uint8_t*)0x7fff001fef6c = t735;
    *(uint8_t*)0x7fff001fef6b = t736;
    *(uint8_t*)0x7fff001fef6a = t737;
    *(uint8_t*)0x7fff001fef69 = t738;
    *(uint64_t*)0x7fff001fef68 = v10369;

    // 0x140f443e6: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t739;
    *(uint8_t*)0x7fff001fef96 = t740;
    *(uint8_t*)0x7fff001fef95 = t741;
    *(uint8_t*)0x7fff001fef94 = t742;
    *(uint8_t*)0x7fff001fef93 = t743;
    *(uint8_t*)0x7fff001fef92 = t744;
    *(uint8_t*)0x7fff001fef91 = t745;
    *(uint64_t*)0x7fff001fef90 = v10404;

    // 0x140f44405: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t746;
    *(uint8_t*)0x7fff001fef9e = t747;
    *(uint8_t*)0x7fff001fef9d = t748;
    *(uint8_t*)0x7fff001fef9c = t749;
    *(uint8_t*)0x7fff001fef9b = t750;
    *(uint8_t*)0x7fff001fef9a = t751;
    *(uint8_t*)0x7fff001fef99 = t752;
    *(uint64_t*)0x7fff001fef98 = v10439;

    // 0x140f44459: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t753;
    *(uint8_t*)0x7fff001fefb6 = t754;
    *(uint8_t*)0x7fff001fefb5 = t755;
    *(uint8_t*)0x7fff001fefb4 = t756;
    *(uint8_t*)0x7fff001fefb3 = t757;
    *(uint8_t*)0x7fff001fefb2 = t758;
    *(uint8_t*)0x7fff001fefb1 = t759;
    *(uint64_t*)0x7fff001fefb0 = v10543;

    // 0x140f444ae: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t760;
    *(uint8_t*)0x7fff001fefde = t761;
    *(uint8_t*)0x7fff001fefdd = t762;
    *(uint8_t*)0x7fff001fefdc = t763;
    *(uint8_t*)0x7fff001fefdb = t764;
    *(uint8_t*)0x7fff001fefda = t765;
    *(uint8_t*)0x7fff001fefd9 = t766;
    *(uint64_t*)0x7fff001fefd8 = v10638;

    // 0x140f444d0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xd0;
    *(uint8_t*)0x7fff001fefe6 = 0x5f;
    *(uint8_t*)0x7fff001fefe5 = 0x98;
    *(uint8_t*)0x7fff001fefe4 = 0x3c;
    *(uint8_t*)0x7fff001fefe3 = 0xc9;
    *(uint8_t*)0x7fff001fefe2 = 0x37;
    *(uint8_t*)0x7fff001fefe1 = 0x5d;
    *(uint64_t*)0x7fff001fefe0 = v10668;

    // 0x140f444ec: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0xb9;
    *(uint64_t*)0x7fff001fefe8 = v10699;

    // 0x14048681a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x14048681f;

    // 0x140486827: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x14048682b;

    // 0x11f719deec5b6073: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x11f719deec5b6075: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x11f719deec5b6077: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x11f719deec5b6079: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x11f719deec5b607b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x11f719deec5b607d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x11f719deec5b607f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x11f719deec5b6081: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x11f719deec5b6083: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x11f719deec5b6085: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x11f719deec5b6087: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x11f719deec5b6089: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x11f719deec5b608b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x11f719deec5b608d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x11f719deec5b608f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x11f719deec5b6091: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x11f719deec5b6093: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x11f719deec5b6095: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x11f719deec5b6097: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x11f719deec5b6099: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x11f719deec5b609b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x11f719deec5b609d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x11f719deec5b609f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x11f719deec5b60a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x11f719deec5b60a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x11f719deec5b60a5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x11f719deec5b60a7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x11f719deec5b60a9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x11f719deec5b60ab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x11f719deec5b60ad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x11f719deec5b60af: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x11f719deec5b60b1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x11f719deec5b60b3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x11f719deec5b60b5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x11f719deec5b60b7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x11f719deec5b60b9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x11f719deec5b60bb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x11f719deec5b60bd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x11f719deec5b60bf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x11f719deec5b60c1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x11f719deec5b60c3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;
```
