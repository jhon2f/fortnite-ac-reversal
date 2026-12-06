# Devirtualized pseudocode — chain bdll_1803b4412

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b4412` |
| seed | `0x2388eb5b1308f0b3` |
| insns_emulated | `4186` |
| expected_insns | `1650` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf612729f84627b9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1574 |
| raw mem_writes | 6617 |
| stmts after lifting | 3463 |
| constant-only writes before fold | 1875 |
| constant-only writes after fold  | 1875 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1124 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0xf5e955e1dd534b24
   rcx = 0x5bcc225670d16872
   rdx = 0xefeb44428ef3c000
   r12 = 0x495fbfad110a3bcf
   r13 = 0xb6e8e246f76422c
   rsp = 0x7fff001fef88
   rip = 0xaf612729f84627bb
```

## CSE common sub-expressions

```
    t1 = (v2931 - v2870)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v4350 - v4352)
    t4 = (v5030 - v4352)
    t5 = (v5032 - v5024)
    t6 = (v5024 + v4352)
    t7 = (v6029 - v5028)
    t8 = zext<?>(v6402)
    t9 = zext<?>(v6409)
   t10 = zext<?>(v6417)
   t11 = zext<?>(v6425)
   t12 = zext<?>(v6434)
   t13 = zext<?>(v6437)
   t14 = zext<?>(v6445)
   t15 = zext<?>(v6454)
   t16 = zext<?>(v6457)
   t17 = zext<?>(v6466)
   t18 = (v6474 >> 0x16)
   t19 = concat(0x0, ((v6503 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v6519)
   t21 = zext<?>(v6522)
   t22 = zext<?>(v6533)
   t23 = zext<?>(v6547)
   t24 = zext<?>(v6555)
   t25 = zext<?>(v6558)
   t26 = concat(0x0, (((~(v6575) & ~(v6579)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v6583)
   t28 = zext<?>(v6594)
   t29 = zext<?>(v6602)
   t30 = zext<?>(v6611)
   t31 = zext<?>(v6620)
   t32 = (v6612 << 0x16)
   t33 = (v6467 | v6628)
   t34 = (v6400 >> 0x2c)
   t35 = concat(0x0, ((v6661 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v6665)
   t37 = concat(0x0, ((v6682 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6690)
   t39 = zext<?>(v6700)
   t40 = zext<?>(v6708)
   t41 = zext<?>(v6711)
   t42 = zext<?>(v6714)
   t43 = zext<?>(v6723)
   t44 = concat(0x0, (((~(v6740) & ~(v6744)) == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v6748)
   t46 = zext<?>(v6756)
   t47 = concat(0x0, ((v6777 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v6781)
   t49 = zext<?>(v6789)
   t50 = zext<?>(v6797)
   t51 = zext<?>(v6814)
   t52 = zext<?>(v6828)
   t53 = zext<?>(v6837)
   t54 = zext<?>(v6846)
   t55 = (v6847 << 0x2c)
   t56 = (v6635 & v6862)
   t57 = (v6864 | v6855)
   t58 = (v6889 >> 0x27)
   t59 = (v6898 * v6891)
   t60 = (v6906 & v6904)
   t61 = (v6915 * v6908)
   t62 = (v6917 + v6900)
   t63 = (v6921 - v6391)
   t64 = (v7385 * v2986)
   t65 = (v7393 ^ v7391)
   t66 = (v7395 * v7391)
   t67 = (v7406 >> 0x3c)
   t68 = (v7415 >> 0x20)
   t69 = (v7417 >> (zext<64>(extract<7:0>(v7408)) & 0x3f))
   t70 = (v7433 ^ v7431)
   t71 = (v7437 * v7431)
   t72 = (v7448 >> 0x3c)
   t73 = (v7457 >> 0x20)
   t74 = (v7459 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
   t75 = (v7424 ^ v7402)
   t76 = (v7473 * v7391)
   t77 = (v7466 ^ v7444)
   t78 = (v7484 * v7431)
   t79 = (v7480 ^ v7491)
   t80 = (v7553 ^ v7546)
   t81 = concat(0x0, ((v7567 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v7582)
   t83 = (v7594 ^ v7592)
   t84 = (v7596 * v7592)
   t85 = (v7607 >> 0x3c)
   t86 = (v7616 >> 0x20)
   t87 = (v7618 >> (zext<64>(extract<7:0>(v7609)) & 0x3f))
   t88 = (v7625 ^ v7603)
   t89 = (v7632 * v7592)
   t90 = (v7639 ^ v7491)
   t91 = (v7650 ^ v7643)
   t92 = concat(0x0, ((v7664 == 1) ? 0x1 : 0x0))
   t93 = (v7694 ^ v7692)
   t94 = (v7709 * v7692)
   t95 = (v7720 >> 0x3c)
   t96 = (v7729 >> 0x20)
   t97 = (v7731 >> (zext<64>(extract<7:0>(v7722)) & 0x3f))
   t98 = (v7738 ^ v7716)
   t99 = (v7745 * v7692)
  t100 = concat(extract<63:8>(v7756), (((v7567 == 1) ? 0x1 : 0x0) & ((v7664 == 1) ? 0x1 : 0x0)))
  t101 = (v7752 ^ v7491)
  t102 = (v7781 ^ v7774)
  t103 = concat(0x0, ((v7795 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7810)
  t105 = (v7822 ^ v7820)
  t106 = (v7824 * v7820)
  t107 = (v7835 >> 0x3c)
  t108 = (v7844 >> 0x20)
  t109 = (v7846 >> (zext<64>(extract<7:0>(v7837)) & 0x3f))
  t110 = (v7853 ^ v7831)
  t111 = (v7860 * v7820)
  t112 = (v7867 ^ v7491)
  t113 = (v7889 - v7383)
  t114 = (v7935 ^ v7931)
  t115 = (v7937 * v7931)
  t116 = (v7948 >> 0x3c)
  t117 = (v7957 >> 0x20)
  t118 = (v7959 >> (zext<64>(extract<7:0>(v7950)) & 0x3f))
  t119 = (v7973 + v7912)
  t120 = (v7966 ^ v7944)
  t121 = (v7983 * v7931)
  t122 = (v7996 ^ v7994)
  t123 = (v7998 * v7994)
  t124 = (v8009 >> 0x3c)
  t125 = (v8018 >> 0x20)
  t126 = (v8020 >> (zext<64>(extract<7:0>(v8011)) & 0x3f))
  t127 = (v8027 ^ v8005)
  t128 = (v8034 * v7994)
  t129 = (v8041 ^ v7990)
  t130 = concat(extract<63:8>(v7811), ((v8132 == 1) ? 0x1 : 0x0))
  t131 = (v8142 ^ v8140)
  t132 = (v8144 * v8140)
  t133 = (v8155 >> 0x3c)
  t134 = (v8164 >> 0x20)
  t135 = (v8166 >> (zext<64>(extract<7:0>(v8157)) & 0x3f))
  t136 = (v8173 ^ v8151)
  t137 = (v8180 * v8140)
  t138 = (v8187 ^ v7990)
  t139 = concat(0x0, ((v8213 == 1) ? 0x1 : 0x0))
  t140 = (v8232 ^ v8230)
  t141 = (v8234 * v8230)
  t142 = (v8245 >> 0x3c)
  t143 = (v8254 >> 0x20)
  t144 = (v8256 >> (zext<64>(extract<7:0>(v8247)) & 0x3f))
  t145 = (v8263 ^ v8241)
  t146 = (v8287 * v8230)
  t147 = zext<?>(v8298)
  t148 = concat(extract<63:8>(v8299), (((v8132 == 1) ? 0x1 : 0x0) & ((v8213 == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v8299), 0x0)
  t150 = (v8294 ^ v7990)
  t151 = concat(0x0, ((v8337 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v8341)
  t153 = (v8353 ^ v8351)
  t154 = (v8355 * v8351)
  t155 = (v8366 >> 0x3c)
  t156 = (v8375 >> 0x20)
  t157 = (v8377 >> (zext<64>(extract<7:0>(v8368)) & 0x3f))
  t158 = (v8384 ^ v8362)
  t159 = (v8391 * v8351)
  t160 = (v8398 ^ v7990)
  t161 = (v8420 - v7383)
  t162 = (v8454 + v8446)
  t163 = (v8614 & v8610)
  t164 = (v8616 + v8616)
  t165 = (v8612 + v8610)
  t166 = (v8631 - v8623)
  t167 = (v8643 >> 0x27)
  t168 = zext<?>(v8656)
  t169 = zext<?>(v8664)
  t170 = zext<?>(v8667)
  t171 = zext<?>(v8675)
  t172 = (v8684 - v8686)
  t173 = (v8725 + v8686)
  t174 = (v8633 & v8762)
  t175 = zext<?>(v8784)
  t176 = (v8635 & v8762)
  t177 = concat(0x0, (((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v8826)
  t179 = zext<?>(v8835)
  t180 = zext<?>(v8838)
  t181 = zext<?>(v8847)
  t182 = (v8848 << 0x27)
  t183 = (v8856 + v8792)
  t184 = zext<?>(v9070)
  t185 = zext<?>(v9078)
  t186 = zext<?>(v9087)
  t187 = zext<?>(v9092)
  t188 = (v9101 >> 0x1e)
  t189 = zext<?>(v9119)
  t190 = zext<?>(v9127)
  t191 = zext<?>(v9132)
  t192 = zext<?>(v9140)
  t193 = zext<?>(v9148)
  t194 = (v9156 >> 0x1f)
  t195 = zext<?>(v9174)
  t196 = zext<?>(v9177)
  t197 = concat(0x0, (((~(v9194) & ~(v9198)) == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, (((~(v9211) & ~(v9215)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v9219)
  t200 = zext<?>(v9230)
  t201 = zext<?>(v9239)
  t202 = (v9240 << 0x1f)
  t203 = (v9149 | v9250)
  t204 = (v9264 >> 0x3d)
  t205 = zext<?>(v9282)
  t206 = zext<?>(v9292)
  t207 = zext<?>(v9300)
  t208 = (v9308 >> 0x3e)
  t209 = concat(extract<63:8>(v9178), (((~(v9326) & ~(v9330)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v9334)
  t211 = concat(extract<63:8>(v9335), ((v9348 == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, ((((~(v9194) & ~(v9198)) == 1) ? 0x1 : 0x0) & ((v9348 == 1) ? 0x1 : 0x0)))
  t213 = concat(0x0, (((((~(v9194) & ~(v9198)) == 1) ? 0x1 : 0x0) & ((v9348 == 1) ? 0x1 : 0x0)) | (((~(v9326) & ~(v9330)) == 1) ? 0x1 : 0x0)))
  t214 = concat(extract<63:8>(v9293), (((~(v9368) & ~(v9372)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v9376)
  t216 = zext<?>(v9385)
  t217 = concat(extract<63:8>(v9386), ((v9399 == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, ((((~(v9211) & ~(v9215)) == 1) ? 0x1 : 0x0) & ((v9399 == 1) ? 0x1 : 0x0)))
  t219 = concat(0x0, (((((~(v9211) & ~(v9215)) == 1) ? 0x1 : 0x0) & ((v9399 == 1) ? 0x1 : 0x0)) | (((~(v9368) & ~(v9372)) == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, ((((((~(v9211) & ~(v9215)) == 1) ? 0x1 : 0x0) & ((v9399 == 1) ? 0x1 : 0x0)) | (((~(v9368) & ~(v9372)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9282)))
  t221 = concat(0x0, (0x1 + extract<7:0>(v9310)))
  t222 = concat(0x0, ((0x1 + extract<7:0>(v9310)) + (((((~(v9194) & ~(v9198)) == 1) ? 0x1 : 0x0) & ((v9348 == 1) ? 0x1 : 0x0)) | (((~(v9326) & ~(v9330)) == 1) ? 0x1 : 0x0))))
  t223 = concat(0x0, (((0x1 + extract<7:0>(v9310)) + (((((~(v9194) & ~(v9198)) == 1) ? 0x1 : 0x0) & ((v9348 == 1) ? 0x1 : 0x0)) | (((~(v9326) & ~(v9330)) == 1) ? 0x1 : 0x0))) - ((((((~(v9211) & ~(v9215)) == 1) ? 0x1 : 0x0) & ((v9399 == 1) ? 0x1 : 0x0)) | (((~(v9368) & ~(v9372)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9282))))
  t224 = zext<?>(v9450)
  t225 = (v9451 << 0x3e)
  t226 = (v9257 & v9460)
  t227 = (v9462 | v9453)
  t228 = (v9497 - v9469)
  t229 = (v9489 ^ v9068)
  t230 = (v9523 - v9515)
  t231 = (v9560 - v9515)
  t232 = (v9650 - v9648)
  t233 = (v9668 - v9648)
  t234 = (v9678 + v9670)
  t235 = (v9670 + v5559)
  t236 = (v9834 - v9826)
  t237 = (v9844 + v9836)
  t238 = (v9864 | v7562)
  t239 = (v9920 + v9856)
  t240 = (v9866 | v7659)
  t241 = concat(0x0, ((v9944 == 0) ? 0x1 : 0x0))
  t242 = concat(0x0, (((v9944 == 0) ? 0x1 : 0x0) | 0x1))
  t243 = concat(0x0, ((((v9944 == 0) ? 0x1 : 0x0) | 0x1) & 0xc7))
  t244 = zext<?>(v9963)
  t245 = (v9984 * v9966)
  t246 = (v9990 + v9986)
  t247 = (v9992 * v2947)
  t248 = concat(extract<63:8>(v10000), 0x0)
  t249 = concat(extract<63:8>(v10196), 0x1)
  t250 = (v10329 - v10307)
  t251 = (v10501 * v2986)
  t252 = (v10503 * v10507)
  t253 = (v10509 + v7435)
  t254 = (v10532 * v10507)
  t255 = (v10538 + v10534)
  t256 = (v10540 * v2999)
  t257 = (v10563 & v10382)
  t258 = (v10572 << 0x27)
  t259 = (v10565 | v10574)
  t260 = (v10588 - v10581)
  t261 = (v10598 + v10581)
  t262 = (v10621 << 0x16)
  t263 = (v10630 | v10623)
  t264 = (v10632 & v10639)
  t265 = (v10648 << 0x2c)
  t266 = (v10641 | v10650)
  t267 = (v10664 - v10657)
  t268 = (v10674 + v10657)
  t269 = zext<?>(v10908)
  t270 = zext<?>(v10920)
  t271 = zext<?>(v11075)
  t272 = concat(extract<63:8>(v11076), (((v8337 == 1) ? 0x1 : 0x0) & ((v8132 == 1) ? 0x1 : 0x0)))
  t273 = concat(extract<63:8>(v11076), 0x0)
  t274 = (v11185 + v7871)
  t275 = (v11209 + v11201)
  t276 = (v11622 * v11620)
  t277 = (v11628 >> 0x20)
  t278 = (v11637 >> 0x3c)
  t279 = (v11630 >> (zext<64>(extract<7:0>(v11639)) & 0x3f))
  t280 = (v11646 ^ v11624)
  t281 = (v11653 * v11620)
  t282 = (v11660 ^ v11618)
  t283 = zext<?>(v11685)
  t284 = concat(extract<63:8>(v11686), (extract<7:0>(v11685) ^ 0x12))
  t285 = zext<?>(v11697)
  t286 = (v11715 * v11664)
  t287 = (v11721 ^ v11717)
  t288 = zext<?>(v11740)
  t289 = zext<?>(v11752)
  t290 = (v11770 * v11664)
  t291 = (v11776 ^ v11772)
  t292 = (((v11805 | v11809) == 1) ? v11762 : v11795)
  t293 = (((~(v11815) & ~(v11819)) == 1) ? v11778 : v11811)
  t294 = zext<?>(v11827)
  t295 = (v11825 << (zext<64>((extract<7:0>(v11685) ^ 0x12)) & 0x3f))
  t296 = (v11837 * v11664)
  t297 = (v11843 ^ v11618)
  t298 = (v11856 ^ v11839)
  t299 = (v11870 * v11664)
  t300 = (v11876 - v11872)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2247)
  t358 = extract<55:48>(v2247)
  t359 = extract<47:40>(v2247)
  t360 = extract<39:32>(v2247)
  t361 = extract<31:24>(v2247)
  t362 = extract<23:16>(v2247)
  t363 = extract<15:8>(v2247)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2805)
  t386 = extract<55:48>(v2805)
  t387 = extract<47:40>(v2805)
  t388 = extract<39:32>(v2805)
  t389 = extract<31:24>(v2805)
  t390 = extract<23:16>(v2805)
  t391 = extract<15:8>(v2805)
  t392 = extract<63:56>(v2818)
  t393 = extract<55:48>(v2818)
  t394 = extract<47:40>(v2818)
  t395 = extract<39:32>(v2818)
  t396 = extract<31:24>(v2818)
  t397 = extract<23:16>(v2818)
  t398 = extract<15:8>(v2818)
  t399 = extract<63:56>(v2844)
  t400 = extract<55:48>(v2844)
  t401 = extract<47:40>(v2844)
  t402 = extract<39:32>(v2844)
  t403 = extract<31:24>(v2844)
  t404 = extract<23:16>(v2844)
  t405 = extract<15:8>(v2844)
  t406 = extract<63:56>(v2857)
  t407 = extract<55:48>(v2857)
  t408 = extract<47:40>(v2857)
  t409 = extract<39:32>(v2857)
  t410 = extract<31:24>(v2857)
  t411 = extract<23:16>(v2857)
  t412 = extract<15:8>(v2857)
  t413 = extract<63:56>(v2870)
  t414 = extract<55:48>(v2870)
  t415 = extract<47:40>(v2870)
  t416 = extract<39:32>(v2870)
  t417 = extract<31:24>(v2870)
  t418 = extract<23:16>(v2870)
  t419 = extract<15:8>(v2870)
  t420 = extract<63:56>(v2947)
  t421 = extract<55:48>(v2947)
  t422 = extract<47:40>(v2947)
  t423 = extract<39:32>(v2947)
  t424 = extract<31:24>(v2947)
  t425 = extract<23:16>(v2947)
  t426 = extract<15:8>(v2947)
  t427 = extract<63:56>(v2973)
  t428 = extract<55:48>(v2973)
  t429 = extract<47:40>(v2973)
  t430 = extract<39:32>(v2973)
  t431 = extract<31:24>(v2973)
  t432 = extract<23:16>(v2973)
  t433 = extract<15:8>(v2973)
  t434 = extract<63:56>(v2986)
  t435 = extract<55:48>(v2986)
  t436 = extract<47:40>(v2986)
  t437 = extract<39:32>(v2986)
  t438 = extract<31:24>(v2986)
  t439 = extract<23:16>(v2986)
  t440 = extract<15:8>(v2986)
  t441 = extract<63:56>(v3012)
  t442 = extract<55:48>(v3012)
  t443 = extract<47:40>(v3012)
  t444 = extract<39:32>(v3012)
  t445 = extract<31:24>(v3012)
  t446 = extract<23:16>(v3012)
  t447 = extract<15:8>(v3012)
  t448 = extract<63:56>(v3025)
  t449 = extract<55:48>(v3025)
  t450 = extract<47:40>(v3025)
  t451 = extract<39:32>(v3025)
  t452 = extract<31:24>(v3025)
  t453 = extract<23:16>(v3025)
  t454 = extract<15:8>(v3025)
  t455 = extract<63:56>(v5158)
  t456 = extract<55:48>(v5158)
  t457 = extract<47:40>(v5158)
  t458 = extract<39:32>(v5158)
  t459 = extract<31:24>(v5158)
  t460 = extract<23:16>(v5158)
  t461 = extract<15:8>(v5158)
  t462 = extract<63:56>(v5202)
  t463 = extract<55:48>(v5202)
  t464 = extract<47:40>(v5202)
  t465 = extract<39:32>(v5202)
  t466 = extract<31:24>(v5202)
  t467 = extract<23:16>(v5202)
  t468 = extract<15:8>(v5202)
  t469 = extract<63:56>(v5246)
  t470 = extract<55:48>(v5246)
  t471 = extract<47:40>(v5246)
  t472 = extract<39:32>(v5246)
  t473 = extract<31:24>(v5246)
  t474 = extract<23:16>(v5246)
  t475 = extract<15:8>(v5246)
  t476 = extract<63:56>(v5334)
  t477 = extract<55:48>(v5334)
  t478 = extract<47:40>(v5334)
  t479 = extract<39:32>(v5334)
  t480 = extract<31:24>(v5334)
  t481 = extract<23:16>(v5334)
  t482 = extract<15:8>(v5334)
  t483 = extract<63:56>(v5056)
  t484 = extract<55:48>(v5056)
  t485 = extract<47:40>(v5056)
  t486 = extract<39:32>(v5056)
  t487 = extract<31:24>(v5056)
  t488 = extract<23:16>(v5056)
  t489 = extract<15:8>(v5056)
  t490 = extract<63:56>(v5420)
  t491 = extract<55:48>(v5420)
  t492 = extract<47:40>(v5420)
  t493 = extract<39:32>(v5420)
  t494 = extract<31:24>(v5420)
  t495 = extract<23:16>(v5420)
  t496 = extract<15:8>(v5420)
  t497 = extract<31:0>((v6400 + v6398))
  t498 = (v6402 & 0x3fffff)
  t499 = (v6402 & 0xdf823)
  t500 = (v6417 + v6417)
  t501 = extract<31:0>((0x1f4836 + v6400))
  t502 = (v6434 & 0x3fffff)
  t503 = -(v6425)
  t504 = extract<31:0>((v6400 + v6446))
  t505 = (v6454 + 0x1f4836)
  t506 = (v6457 & 0x3fffff)
  t507 = extract<63:56>(v6410)
  t508 = extract<55:48>(v6410)
  t509 = extract<47:40>(v6410)
  t510 = extract<39:32>(v6410)
  t511 = extract<31:24>(v6409)
  t512 = extract<23:16>(v6409)
  t513 = extract<15:8>(v6409)
  t514 = (v6409 - 0x115013)
  t515 = (v6437 - v6409)
  t516 = extract<31:0>((v6509 + v6476))
  t517 = ((extract<31:0>(v6476) + extract<31:0>(v6509)) + zext<?>(v6513))
  t518 = extract<31:0>((v6520 + v6531))
  t519 = extract<63:56>(v6534)
  t520 = extract<55:48>(v6534)
  t521 = extract<47:40>(v6534)
  t522 = extract<39:32>(v6534)
  t523 = extract<31:24>((v6520 + v6531))
  t524 = extract<23:16>((v6520 + v6531))
  t525 = extract<15:8>((v6520 + v6531))
  t526 = (v6533 & 0x3fffff)
  t527 = extract<31:0>((0x7f46fa + (v6520 * 0x2)))
  t528 = (v6555 & 0x26157c)
  t529 = (v6466 - v6437)
  t530 = (v6522 + 0x32ae3b)
  t531 = (v6583 & 0x3fffff)
  t532 = (v6583 - extract<31:0>(v6581))
  t533 = (v6602 - v6558)
  t534 = (0x3fffff & v6611)
  t535 = (v6519 & 0x3fffff)
  t536 = (extract<31:0>(v6663) & extract<31:0>(v6509))
  t537 = (v6547 - 0x3fa37d)
  t538 = (extract<31:0>(v6688) | v6665)
  t539 = (v6547 >> 0x15)
  t540 = extract<31:0>((v6691 + v6642))
  t541 = extract<31:0>((v6701 + (v6709 * 0x2)))
  t542 = (v6711 + 0x1536d0)
  t543 = (v6714 & 0xd9689)
  t544 = (v6620 - v6594)
  t545 = (v6558 | extract<31:0>(v6581))
  t546 = -(v6748)
  t547 = (v6756 & 0x3fffff)
  t548 = (extract<31:0>(v6779) & extract<31:0>(v6581))
  t549 = (v6781 | extract<31:0>(v6746))
  t550 = (v6789 + v6723)
  t551 = (v6594 - v6547)
  t552 = extract<31:0>((0xa9b68 + (v6691 + v6642)))
  t553 = extract<63:56>(v6815)
  t554 = extract<55:48>(v6815)
  t555 = extract<47:40>(v6815)
  t556 = extract<39:32>(v6815)
  t557 = extract<31:24>((0xa9b68 + (v6691 + v6642)))
  t558 = extract<23:16>((0xa9b68 + (v6691 + v6642)))
  t559 = extract<15:8>((0xa9b68 + (v6691 + v6642)))
  t560 = ((v6690 + extract<31:0>(v6642)) + zext<?>(v6808))
  t561 = (v6828 - v6797)
  t562 = (v6837 + 0x166ac)
  t563 = extract<63:56>(v6871)
  t564 = extract<55:48>(v6871)
  t565 = extract<47:40>(v6871)
  t566 = extract<39:32>(v6871)
  t567 = extract<31:24>(v6871)
  t568 = extract<23:16>(v6871)
  t569 = extract<15:8>(v6871)
  t570 = extract<63:56>(v7562)
  t571 = extract<55:48>(v7562)
  t572 = extract<47:40>(v7562)
  t573 = extract<39:32>(v7562)
  t574 = extract<31:24>(v7562)
  t575 = extract<23:16>(v7562)
  t576 = extract<15:8>(v7562)
  t577 = extract<31:0>(v7580)
  t578 = ((v7567 == 1) ? 0x1 : 0x0)
  t579 = extract<63:56>(v7659)
  t580 = extract<55:48>(v7659)
  t581 = extract<47:40>(v7659)
  t582 = extract<39:32>(v7659)
  t583 = extract<31:24>(v7659)
  t584 = extract<23:16>(v7659)
  t585 = extract<15:8>(v7659)
  t586 = extract<63:56>(v7435)
  t587 = extract<55:48>(v7435)
  t588 = extract<47:40>(v7435)
  t589 = extract<39:32>(v7435)
  t590 = extract<31:24>(v7435)
  t591 = extract<23:16>(v7435)
  t592 = extract<15:8>(v7435)
  t593 = extract<63:56>(v7790)
  t594 = extract<55:48>(v7790)
  t595 = extract<47:40>(v7790)
  t596 = extract<39:32>(v7790)
  t597 = extract<31:24>(v7790)
  t598 = extract<23:16>(v7790)
  t599 = extract<15:8>(v7790)
  t600 = extract<31:0>(v7808)
  t601 = ((v7795 == 1) ? 0x1 : 0x0)
  t602 = extract<63:56>(v7871)
  t603 = extract<55:48>(v7871)
  t604 = extract<47:40>(v7871)
  t605 = extract<39:32>(v7871)
  t606 = extract<31:24>(v7871)
  t607 = extract<23:16>(v7871)
  t608 = extract<15:8>(v7871)
  t609 = (v8117 - v8124)
  t610 = ((v8132 == 1) ? 0x1 : 0x0)
  t611 = (v8191 - v8198)
  t612 = extract<31:0>(v8134)
  t613 = (v8315 - v8322)
  t614 = extract<31:0>(v8339)
  t615 = extract<63:56>(v8402)
  t616 = extract<55:48>(v8402)
  t617 = extract<47:40>(v8402)
  t618 = extract<39:32>(v8402)
  t619 = extract<31:24>(v8402)
  t620 = extract<23:16>(v8402)
  t621 = extract<15:8>(v8402)
  t622 = (extract<31:0>(v8652) << 0x10)
  t623 = extract<31:0>((v8657 + v8645))
  t624 = (v8656 & extract<31:0>(v8645))
  t625 = (v8664 - v8667)
  t626 = extract<63:56>(v8729)
  t627 = extract<55:48>(v8729)
  t628 = extract<47:40>(v8729)
  t629 = extract<39:32>(v8729)
  t630 = extract<31:24>(v8729)
  t631 = extract<23:16>(v8729)
  t632 = extract<15:8>(v8729)
  t633 = extract<63:56>(v8676)
  t634 = extract<55:48>(v8676)
  t635 = extract<47:40>(v8676)
  t636 = extract<39:32>(v8676)
  t637 = extract<31:24>(v8675)
  t638 = extract<23:16>(v8675)
  t639 = extract<15:8>(v8675)
  t640 = (v8675 & 0x1711b3)
  t641 = (v8792 - v8764)
  t642 = (v8764 - v8610)
  t643 = (v8675 + zext<?>(v8818))
  t644 = extract<31:0>((v8814 + (v8785 * 0x2)))
  t645 = (v8826 - v8835)
  t646 = (v8838 + 0x11711b3)
  t647 = (0x6cae2ff8 & extract<31:0>(v9068))
  t648 = (v9070 + v9070)
  t649 = extract<31:0>((v9058 + v9068))
  t650 = (v9087 - v9078)
  t651 = (extract<31:0>(v9103) & 0xae673e41)
  t652 = extract<31:0>(v9068)
  t653 = (v9127 & 0x7fffffff)
  t654 = (v9087 & 0x7fffffff)
  t655 = (v9092 & 0x7fffffff)
  t656 = extract<31:0>((v9167 + v9158))
  t657 = (extract<31:0>(v9158) & 0x7fffffff)
  t658 = (v9132 - v9140)
  t659 = (v9148 - v9140)
  t660 = (v9174 + extract<31:0>(v9200))
  t661 = (v9219 - v9119)
  t662 = (v9230 - extract<31:0>(v9217))
  t663 = (extract<31:0>(v9266) & 0x3)
  t664 = (v9219 & 0x7fffffff)
  t665 = (v9239 & 0x7fffffff)
  t666 = (v9177 - v9292)
  t667 = (0xd7339f20 + extract<31:0>(v9200))
  t668 = (v9334 & 0x7fffffff)
  t669 = (v9300 - v9292)
  t670 = (v9119 + extract<31:0>(v9217))
  t671 = -(v9376)
  t672 = (v9385 & 0x7fffffff)
  t673 = (((0x1 + extract<7:0>(v9310)) + (((((~(v9194) & ~(v9198)) == 1) ? 0x1 : 0x0) & ((v9348 == 1) ? 0x1 : 0x0)) | (((~(v9326) & ~(v9330)) == 1) ? 0x1 : 0x0))) - ((((((~(v9211) & ~(v9215)) == 1) ? 0x1 : 0x0) & ((v9399 == 1) ? 0x1 : 0x0)) | (((~(v9368) & ~(v9372)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9282)))
  t674 = zext<?>(v9449)
  t675 = extract<63:56>(v9798)
  t676 = extract<55:48>(v9798)
  t677 = extract<47:40>(v9798)
  t678 = extract<39:32>(v9798)
  t679 = extract<31:24>(v9798)
  t680 = extract<23:16>(v9798)
  t681 = extract<15:8>(v9798)
  t682 = ((((v9944 == 0) ? 0x1 : 0x0) | 0x1) & 0xc7)
  t683 = zext<?>(v9962)
  t684 = extract<63:56>(v9966)
  t685 = extract<55:48>(v9966)
  t686 = extract<47:40>(v9966)
  t687 = extract<39:32>(v9966)
  t688 = extract<31:24>(v9963)
  t689 = extract<23:16>(v9963)
  t690 = extract<15:8>(v9963)
  t691 = extract<63:56>(v10159)
  t692 = extract<55:48>(v10159)
  t693 = extract<47:40>(v10159)
  t694 = extract<39:32>(v10159)
  t695 = extract<31:24>(v10159)
  t696 = extract<23:16>(v10159)
  t697 = extract<15:8>(v10159)
  t698 = extract<63:56>(v9640)
  t699 = extract<55:48>(v9640)
  t700 = extract<47:40>(v9640)
  t701 = extract<39:32>(v9640)
  t702 = extract<31:24>(v9640)
  t703 = extract<23:16>(v9640)
  t704 = extract<15:8>(v9640)
  t705 = extract<63:56>(v10196)
  t706 = extract<55:48>(v10196)
  t707 = extract<47:40>(v10196)
  t708 = extract<39:32>(v10196)
  t709 = extract<31:24>(v10196)
  t710 = extract<23:16>(v10196)
  t711 = extract<15:8>(v10196)
  t712 = extract<63:56>(v9924)
  t713 = extract<55:48>(v9924)
  t714 = extract<47:40>(v9924)
  t715 = extract<39:32>(v9924)
  t716 = extract<31:24>(v9924)
  t717 = extract<23:16>(v9924)
  t718 = extract<15:8>(v9924)
  t719 = extract<63:56>(v10000)
  t720 = extract<55:48>(v10000)
  t721 = extract<47:40>(v10000)
  t722 = extract<39:32>(v10000)
  t723 = extract<31:24>(v10000)
  t724 = extract<23:16>(v10000)
  t725 = extract<15:8>(v10000)
  t726 = extract<63:56>(v10513)
  t727 = extract<55:48>(v10513)
  t728 = extract<47:40>(v10513)
  t729 = extract<39:32>(v10513)
  t730 = extract<31:24>(v10513)
  t731 = extract<23:16>(v10513)
  t732 = extract<15:8>(v10513)
  t733 = extract<63:56>(v10548)
  t734 = extract<55:48>(v10548)
  t735 = extract<47:40>(v10548)
  t736 = extract<39:32>(v10548)
  t737 = extract<31:24>(v10548)
  t738 = extract<23:16>(v10548)
  t739 = extract<15:8>(v10548)
  t740 = extract<63:56>(v10602)
  t741 = extract<55:48>(v10602)
  t742 = extract<47:40>(v10602)
  t743 = extract<39:32>(v10602)
  t744 = extract<31:24>(v10602)
  t745 = extract<23:16>(v10602)
  t746 = extract<15:8>(v10602)
  t747 = extract<63:56>(v10678)
  t748 = extract<55:48>(v10678)
  t749 = extract<47:40>(v10678)
  t750 = extract<39:32>(v10678)
  t751 = extract<31:24>(v10678)
  t752 = extract<23:16>(v10678)
  t753 = extract<15:8>(v10678)
  t754 = (extract<31:0>(v10918) & extract<31:0>(v7808))
  t755 = extract<63:56>(v11454)
  t756 = extract<55:48>(v11454)
  t757 = extract<47:40>(v11454)
  t758 = extract<39:32>(v11454)
  t759 = extract<31:24>(v11454)
  t760 = extract<23:16>(v11454)
  t761 = extract<15:8>(v11454)
  t762 = extract<63:56>(v11458)
  t763 = extract<55:48>(v11458)
  t764 = extract<47:40>(v11458)
  t765 = extract<39:32>(v11458)
  t766 = extract<31:24>(v11458)
  t767 = extract<23:16>(v11458)
  t768 = extract<15:8>(v11458)
  t769 = extract<63:56>(v11478)
  t770 = extract<55:48>(v11478)
  t771 = extract<47:40>(v11478)
  t772 = extract<39:32>(v11478)
  t773 = extract<31:24>(v11478)
  t774 = extract<23:16>(v11478)
  t775 = extract<15:8>(v11478)
  t776 = extract<63:56>(v11468)
  t777 = extract<55:48>(v11468)
  t778 = extract<47:40>(v11468)
  t779 = extract<39:32>(v11468)
  t780 = extract<31:24>(v11468)
  t781 = extract<23:16>(v11468)
  t782 = extract<15:8>(v11468)
  t783 = extract<63:56>(v11474)
  t784 = extract<55:48>(v11474)
  t785 = extract<47:40>(v11474)
  t786 = extract<39:32>(v11474)
  t787 = extract<31:24>(v11474)
  t788 = extract<23:16>(v11474)
  t789 = extract<15:8>(v11474)
  t790 = extract<63:56>(v11432)
  t791 = extract<55:48>(v11432)
  t792 = extract<47:40>(v11432)
  t793 = extract<39:32>(v11432)
  t794 = extract<31:24>(v11432)
  t795 = extract<23:16>(v11432)
  t796 = extract<15:8>(v11432)
  t797 = extract<63:56>(v11488)
  t798 = extract<55:48>(v11488)
  t799 = extract<47:40>(v11488)
  t800 = extract<39:32>(v11488)
  t801 = extract<31:24>(v11488)
  t802 = extract<23:16>(v11488)
  t803 = extract<15:8>(v11488)
  t804 = extract<63:56>(v11466)
  t805 = extract<55:48>(v11466)
  t806 = extract<47:40>(v11466)
  t807 = extract<39:32>(v11466)
  t808 = extract<31:24>(v11466)
  t809 = extract<23:16>(v11466)
  t810 = extract<15:8>(v11466)
  t811 = (extract<31:0>(v11664) * 0x75)
  t812 = extract<31:0>(v11690)
  t813 = extract<31:0>(v11723)
  t814 = -(v11762)
  t815 = -(v11787)
  t816 = extract<63:56>(v11618)
  t817 = extract<55:48>(v11618)
  t818 = extract<47:40>(v11618)
  t819 = extract<39:32>(v11618)
  t820 = extract<31:24>(v11618)
  t821 = extract<23:16>(v11618)
  t822 = extract<15:8>(v11618)
  t823 = extract<7:0>(v11872)
  t824 = (0x2 * extract<7:0>(v11872))
  t825 = (0x3 * extract<7:0>(v11872))
  t826 = (0x4 * extract<7:0>(v11872))
  t827 = (0x5 * extract<7:0>(v11872))
  t828 = (0x6 * extract<7:0>(v11872))
  t829 = (0x7 * extract<7:0>(v11872))
  t830 = (0x8 * extract<7:0>(v11872))
  t831 = (0x9 * extract<7:0>(v11872))
  t832 = (0xa * extract<7:0>(v11872))
  t833 = (0xb * extract<7:0>(v11872))
  t834 = (0xc * extract<7:0>(v11872))
  t835 = (0xd * extract<7:0>(v11872))
  t836 = (0xe * extract<7:0>(v11872))
  t837 = (0xf * extract<7:0>(v11872))
  t838 = (0x10 * extract<7:0>(v11872))
  t839 = (0x11 * extract<7:0>(v11872))
  t840 = (0x12 * extract<7:0>(v11872))
  t841 = (0x13 * extract<7:0>(v11872))
  t842 = (0x14 * extract<7:0>(v11872))
  t843 = (0x15 * extract<7:0>(v11872))
  t844 = (0x16 * extract<7:0>(v11872))
  t845 = (0x17 * extract<7:0>(v11872))
  t846 = (0x18 * extract<7:0>(v11872))
  t847 = (0x19 * extract<7:0>(v11872))
  t848 = (0x1a * extract<7:0>(v11872))
  t849 = (0x1b * extract<7:0>(v11872))
  t850 = (0x1c * extract<7:0>(v11872))
  t851 = (0x1d * extract<7:0>(v11872))
  t852 = (0x1e * extract<7:0>(v11872))
  t853 = (0x1f * extract<7:0>(v11872))
  t854 = (0x20 * extract<7:0>(v11872))
  t855 = (0x21 * extract<7:0>(v11872))
  t856 = (0x22 * extract<7:0>(v11872))
  t857 = (0x23 * extract<7:0>(v11872))
  t858 = (0x24 * extract<7:0>(v11872))
  t859 = (0x25 * extract<7:0>(v11872))
  t860 = (0x26 * extract<7:0>(v11872))
  t861 = (0x27 * extract<7:0>(v11872))
  t862 = (0x28 * extract<7:0>(v11872))
  t863 = (0x29 * extract<7:0>(v11872))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c482f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813751f6: mov rbp, rsp
    rbp = v2770;

    // 0x181375200: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18137520b: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181375214: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181375220: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181375229: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181375235: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181375241: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x181375250: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x181375288: mov rax, rsi
    rax = v2929;

    // 0x18137528b: mov r13, rsi
    r13 = v2929;

    // 0x18137528e: sub rax, rdx
    rax = t1;

    // 0x181375295: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1813752a4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1813752b3: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1813752c2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1813752e0: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1813752ef: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1813752fe: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18137533f: mov rdx, rax
    rdx = v3077;

    // 0x181375349: mov rdi, rdx
    rdi = v3101;

    // 0x18137535b: mov r9, rdi
    r9 = v3110;

    // 0x18137535e: mov rdi, rsi
    rdi = v3136;

    // 0x181375365: or r10, rdi
    r10 = v3092;

    // 0x181375368: mov rdi, rax
    rdi = v3077;

    // 0x18137536b: mov r8, rax
    r8 = v3077;

    // 0x181375378: sete bl
    rbx = t2;

    // 0x181375380: mov r14, r8
    r14 = v3160;

    // 0x181375397: or r10, rdx
    r10 = v3204;

    // 0x18137539a: mov rsi, r13
    rsi = v2933;

    // 0x1813753b7: mov rax, rdi
    rax = v3156;

    // 0x1813753d6: mov r13, r9
    r13 = v3138;

    // 0x1813753e0: mov r9, rdi
    r9 = v3306;

    // 0x1813753e7: or r8, r9
    r8 = v3282;

    // 0x1813753f0: sete bl
    rbx = t2;

    // 0x181375413: or r8, rdx
    r8 = v3383;

    // 0x18137543f: or r9, rcx
    r9 = v3415;

    // 0x18137545e: or r9, rax
    r9 = v3494;

    // 0x18137546b: mov r8, rcx
    r8 = v3471;

    // 0x18137546e: mov rax, rcx
    rax = v3471;

    // 0x181375475: mov rsi, rax
    rsi = v3522;

    // 0x18137547c: mov rdx, r10
    rdx = v3473;

    // 0x181375562: or rdi, rcx
    rdi = v3957;

    // 0x18137557a: or rdi, rcx
    rdi = v3973;

    // 0x181375587: mov rbx, rdi
    rbx = v3989;

    // 0x18137558a: xor rbx, r11
    rbx = v3996;

    // 0x181375591: mov rcx, rbx
    rcx = v4007;

    // 0x181375598: mov rdx, rbx
    rdx = v4007;

    // 0x1813755ac: mov r12, rdi
    r12 = v3989;

    // 0x1813755af: xor r12, r13
    r12 = v4036;

    // 0x1813755b6: mov rcx, r12
    rcx = v4047;

    // 0x1813755bd: mov rax, r12
    rax = v4047;

    // 0x1813755ef: mov rbx, rdi
    rbx = v3989;

    // 0x1813755f9: xor rbx, rdx
    rbx = v4114;

    // 0x181375600: mov rcx, rbx
    rcx = v4136;

    // 0x181375607: mov r12, rbx
    r12 = v4136;

    // 0x181375632: xor rdi, rbx
    rdi = v4192;

    // 0x181375639: mov rcx, rdi
    rcx = v4201;

    // 0x181375640: mov r13, rdi
    r13 = v4201;

    // 0x181375691: lea rcx, [r14 + r9]
    rcx = v3501;

    // 0x181375695: sub rax, r14
    rax = v4324;

    // 0x181375698: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2927;

    // 0x1813756ae: mov r13, qword ptr [rbp - 0x48]
    r13 = v2805;

    // 0x1813756b2: sub r12, r13
    r12 = t3;

    // 0x1813756b5: mov r9, qword ptr [rbp - 0x40]
    r9 = v3471;

    // 0x1813756c3: mov r10, rax
    r10 = v4348;

    // 0x1813756c6: mov rdi, rax
    rdi = v4348;

    // 0x1813756f7: or r9, r8
    r9 = v4472;

    // 0x181375741: mov rcx, r9
    rcx = v4479;

    // 0x181375747: or rcx, rax
    rcx = v4592;

    // 0x181375754: mov rdx, rcx
    rdx = v4610;

    // 0x181375757: mov rsi, rcx
    rsi = v4610;

    // 0x18137575a: xor rdx, rax
    rdx = v4617;

    // 0x181375761: mov rcx, rdx
    rcx = v4630;

    // 0x181375768: mov rdi, rdx
    rdi = v4630;

    // 0x181375779: mov r8, rdi
    r8 = v4666;

    // 0x181375786: mov rdx, rsi
    rdx = v4621;

    // 0x181375789: mov rdi, rsi
    rdi = v4621;

    // 0x18137578c: xor rdx, rax
    rdx = v4672;

    // 0x181375793: mov rcx, rdx
    rcx = v4685;

    // 0x18137579a: mov rsi, rdx
    rsi = v4685;

    // 0x1813757ae: mov r9, r8
    r9 = v4670;

    // 0x1813757d7: mov rdx, rdi
    rdx = v4676;

    // 0x1813757da: mov r8, rdi
    r8 = v4676;

    // 0x1813757e4: xor rdx, rax
    rdx = v4770;

    // 0x1813757eb: mov rcx, rdx
    rcx = v4794;

    // 0x1813757f2: mov rsi, rdx
    rsi = v4794;

    // 0x18137583a: mov rdx, r8
    rdx = v4774;

    // 0x18137583d: xor rdx, rax
    rdx = v4900;

    // 0x181375844: mov rcx, rdx
    rcx = v4911;

    // 0x18137584b: mov rsi, rdx
    rsi = v4911;

    // 0x18137588e: or r11, qword ptr [rbp - 0xd0]
    r11 = v5010;

    // 0x181375895: imul r12, r11
    r12 = v4354;

    // 0x1813758a0: mov rax, r10
    rax = v5028;

    // 0x1813758a3: sub rax, r13
    rax = t4;

    // 0x1813758a6: sub rax, r12
    rax = t5;

    // 0x1813758a9: add r12, r13
    r12 = t6;

    // 0x1813758ac: mov rcx, r13
    rcx = v4352;

    // 0x1813758bf: mov r13, qword ptr [rbp - 0x60]
    r13 = v2883;

    // 0x1813758f6: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2960;

    // 0x1813758fd: mov r8, r9
    r8 = v5124;

    // 0x181375917: mov rax, qword ptr [rbp - 0x108]
    rax = v2870;

    // 0x181375943: mov rax, qword ptr [rbp - 0x110]
    rax = v2947;

    // 0x18137596f: mov rax, qword ptr [rbp - 0xb8]
    rax = v3025;

    // 0x18137599b: mov rax, qword ptr [rbp - 0x118]
    rax = v2999;

    // 0x1813759c7: mov rax, qword ptr [rbp - 0xc8]
    rax = v3012;

    // 0x181375a18: mov rax, qword ptr [rbp - 0xd8]
    rax = v2986;

    // 0x181375a70: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2831;

    // 0x181375b67: mov r12, rsi
    r12 = v5747;

    // 0x181375b79: mov rax, qword ptr [rbp - 0x40]
    rax = v3471;

    // 0x181375b7d: mov rcx, rax
    rcx = v5790;

    // 0x181375b8e: sub rsi, rax
    rsi = v5813;

    // 0x181375b91: mov r8, rax
    r8 = v5790;

    // 0x181375b94: imul rsi, r11
    rsi = v5815;

    // 0x181375b98: mov rax, rcx
    rax = v5794;

    // 0x181375bb5: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2927;

    // 0x181375bc0: sub rdx, rdi
    rdx = v5856;

    // 0x181375bd0: add rsi, r8
    rsi = v5825;

    // 0x181375bd3: add rsi, rdi
    rsi = v5890;

    // 0x181375be4: sub r12, r8
    r12 = v5765;

    // 0x181375c01: mov rdx, r14
    rdx = v5755;

    // 0x181375c04: sbb rdx, rax
    rdx = v5957;

    // 0x181375c12: mov rdi, r12
    rdi = v5914;

    // 0x181375c19: add rdi, r8
    rdi = v5912;

    // 0x181375c32: mov rax, qword ptr [rbp - 0x50]
    rax = v2857;

    // 0x181375c36: sub rax, r10
    rax = t7;

    // 0x181375c48: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3211;

    // 0x181375c56: imul rsi, r11
    rsi = v6060;

    // 0x181375c6b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2831;

    // 0x181375c75: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3220;

    // 0x181375c7c: mov rax, rdx
    rax = v6103;

    // 0x181375c7f: mov r11, rdx
    r11 = v6103;

    // 0x181375c86: sub rcx, rax
    rcx = v6093;

    // 0x181375c96: add rax, r10
    rax = v6081;

    // 0x181375cd7: mov r12, r15
    r12 = v5866;

    // 0x181375cda: add r10, rax
    r10 = v6081;

    // 0x181375ce4: sub r11, rax
    r11 = v6113;

    // 0x181375cff: mov rcx, rdx
    rcx = v6160;

    // 0x181375d02: mov rsi, rdx
    rsi = v6160;

    // 0x181375d20: or r8, rcx
    r8 = v6271;

    // 0x181375d25: mov rcx, rsi
    rcx = v6280;

    // 0x181375d45: or r8, rax
    r8 = v6384;

    // 0x181375d4d: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3025;

    // 0x181375d54: lea edx, [r15 + rax]
    rdx = t8;

    // 0x181375d5d: mov edi, edx
    rdi = t8;

    // 0x181375d5f: and edi, ecx
    rdi = t9;

    // 0x181375d61: and edx, 0xdf823
    rdx = t10;

    // 0x181375d67: add edx, edx
    rdx = t11;

    // 0x181375d69: lea r9d, [r15 + 0x1f4836]
    r9 = t12;

    // 0x181375d70: and r9d, ecx
    r9 = t13;

    // 0x181375d73: neg edx
    rdx = t14;

    // 0x181375d75: lea r11d, [r15 + rdx]
    r11 = t15;

    // 0x181375d79: add r11d, 0x1f4836
    r11 = t16;

    // 0x181375d80: and r11d, ecx
    r11 = t17;

    // 0x181375d83: mov r14, r15
    r14 = v6400;

    // 0x181375d86: shr r14, 0x16
    r14 = t18;

    // 0x181375d95: setb bl
    rbx = t19;

    // 0x181375d9b: lea eax, [rbx + r14]
    rax = t20;

    // 0x181375d9f: adc r14d, ebx
    r14 = t21;

    // 0x181375da7: lea edx, [rax + rdi]
    rdx = t22;

    // 0x181375db1: and edx, ecx
    rdx = t23;

    // 0x181375db3: lea r10d, [rax*2 + 0x7f46fa]
    r10 = t24;

    // 0x181375dbb: and r10d, 0x26157c
    r10 = t25;

    // 0x181375dc7: seta sil
    rsi = t26;

    // 0x181375dcb: add r14d, 0x32ae3b
    r14 = t27;

    // 0x181375dd2: mov r9d, r14d
    r9 = t27;

    // 0x181375dd5: and r9d, ecx
    r9 = t28;

    // 0x181375dd8: sub r14d, esi
    r14 = t29;

    // 0x181375ddb: sub r14d, r10d
    r14 = t30;

    // 0x181375dde: and ecx, r14d
    rcx = t31;

    // 0x181375de1: shl r14, 0x16
    r14 = t32;

    // 0x181375de5: or r11, r14
    r11 = t33;

    // 0x181375de8: shr r15, 0x2c
    r15 = t34;

    // 0x181375df4: sete r14b
    r14 = t35;

    // 0x181375df8: and r14d, ebx
    r14 = t36;

    // 0x181375dff: setb bl
    rbx = t37;

    // 0x181375e02: or ebx, r14d
    rbx = t38;

    // 0x181375e05: mov eax, edx
    rax = t23;

    // 0x181375e07: shr eax, 0x15
    rax = t39;

    // 0x181375e0a: lea edi, [rbx + r15]
    rdi = t40;

    // 0x181375e0e: lea eax, [rax + rdi*2]
    rax = t41;

    // 0x181375e11: add eax, 0x1536d0
    rax = t42;

    // 0x181375e16: and eax, 0xd9689
    rax = t43;

    // 0x181375e20: seta dil
    rdi = t44;

    // 0x181375e24: or r10d, esi
    r10 = t45;

    // 0x181375e27: neg r10d
    r10 = t46;

    // 0x181375e33: sete cl
    rcx = t47;

    // 0x181375e36: and ecx, esi
    rcx = t48;

    // 0x181375e38: or ecx, edi
    rcx = t49;

    // 0x181375e3a: add ecx, eax
    rcx = t50;

    // 0x181375e3f: lea eax, [rbx + r15 + 0xa9b68]
    rax = t51;

    // 0x181375e4e: adc ebx, r15d
    rbx = t52;

    // 0x181375e51: sub ebx, ecx
    rbx = t53;

    // 0x181375e53: add ebx, 0x166ac
    rbx = t54;

    // 0x181375e59: shl rbx, 0x2c
    rbx = t55;

    // 0x181375e67: and r11, rax
    r11 = t56;

    // 0x181375e6a: or r11, rbx
    r11 = t57;

    // 0x181375e74: mov rax, r11
    rax = v6871;

    // 0x181375e77: shr rax, 0x27
    rax = t58;

    // 0x181375e85: imul rcx, rax
    rcx = t59;

    // 0x181375e93: mov rax, r11
    rax = v6871;

    // 0x181375e96: and rax, rdx
    rax = t60;

    // 0x181375ea3: imul rdx, rax
    rdx = t61;

    // 0x181375ea7: add rdx, rcx
    rdx = t62;

    // 0x181375eaa: sub rdx, r8
    rdx = t63;

    // 0x181375eb1: mov rdi, rdx
    rdi = v6937;

    // 0x181375ebe: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4676;

    // 0x181375ec5: xor rdx, rax
    rdx = v6943;

    // 0x181375ecc: mov rcx, rdx
    rcx = v6954;

    // 0x181375ed3: mov rsi, rdx
    rsi = v6954;

    // 0x181375edd: add rdi, r8
    rdi = v6391;

    // 0x181375efc: mov r9, qword ptr [rbp - 0x38]
    r9 = v4348;

    // 0x181375f00: mov r8, r9
    r8 = v7022;

    // 0x181375f03: xor r8, rdx
    r8 = v7020;

    // 0x181375f0a: mov rcx, r8
    rcx = v7033;

    // 0x181375f11: mov rdi, r8
    rdi = v7033;

    // 0x181375f25: mov r11, r9
    r11 = v7022;

    // 0x181375f28: xor r11, r10
    r11 = v7062;

    // 0x181375f2f: mov rcx, r11
    rcx = v7073;

    // 0x181375f36: mov rax, r11
    rax = v7073;

    // 0x181375f68: mov r8, r9
    r8 = v7022;

    // 0x181375f6b: xor r8, rdi
    r8 = v7140;

    // 0x181375f72: mov rcx, r8
    rcx = v7151;

    // 0x181375f79: mov r10, r8
    r10 = v7151;

    // 0x181375fa4: xor r9, rdi
    r9 = v7207;

    // 0x181375fab: mov rcx, r9
    rcx = v7216;

    // 0x181375fb2: mov r10, r9
    r10 = v7216;

    // 0x181375fd3: mov rdi, rax
    rdi = v7265;

    // 0x181375ff9: mov rax, qword ptr [rbp - 0x18]
    rax = v4876;

    // 0x181375ffd: or rax, qword ptr [rbp - 0x10]
    rax = v4751;

    // 0x181376001: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4984;

    // 0x181376005: or rdx, rcx
    rdx = v7310;

    // 0x181376008: or rax, rdx
    rax = v7339;

    // 0x18137600b: or rax, qword ptr [rbp - 0xd0]
    rax = v4305;

    // 0x18137601a: add rdi, rsi
    rdi = v7013;

    // 0x18137601d: mov r9, rdi
    r9 = v7375;

    // 0x18137602a: imul rax, qword ptr [rbp - 0xd8]
    rax = t64;

    // 0x18137603c: mov r8, rax
    r8 = v7387;

    // 0x18137603f: xor r8, rsi
    r8 = t65;

    // 0x181376042: imul r8, rsi
    r8 = t66;

    // 0x181376046: mov rcx, r8
    rcx = v7402;

    // 0x181376049: shr rcx, 0x3c
    rcx = t67;

    // 0x18137604d: mov rdx, r8
    rdx = v7402;

    // 0x181376050: shr rdx, 0x20
    rdx = t68;

    // 0x181376054: shr rdx, cl
    rdx = t69;

    // 0x181376061: mov r11, rax
    r11 = v7387;

    // 0x181376064: mov rbx, rax
    rbx = v7387;

    // 0x181376067: xor r11, r10
    r11 = t70;

    // 0x18137606a: imul r11, r10
    r11 = t71;

    // 0x18137606e: mov rcx, r11
    rcx = v7444;

    // 0x181376071: shr rcx, 0x3c
    rcx = t72;

    // 0x181376075: mov rax, r11
    rax = v7444;

    // 0x181376078: shr rax, 0x20
    rax = t73;

    // 0x18137607c: shr rax, cl
    rax = t74;

    // 0x18137607f: xor rdx, r8
    rdx = t75;

    // 0x181376082: imul rdx, rsi
    rdx = t76;

    // 0x181376086: xor rax, r11
    rax = t77;

    // 0x181376089: imul rax, r10
    rax = t78;

    // 0x18137609b: mov rdi, r12
    rdi = v6214;

    // 0x1813760b5: mov r11, rcx
    r11 = v7540;

    // 0x1813760b8: xor rdx, rax
    rdx = t79;

    // 0x1813760c7: xor rsi, rdx
    rsi = t80;

    // 0x1813760d1: sete cl
    rcx = t81;

    // 0x1813760d4: mov r15d, ecx
    r15 = t82;

    // 0x1813760e7: mov rsi, rbx
    rsi = v7435;

    // 0x1813760ea: xor rsi, rdx
    rsi = t83;

    // 0x1813760ed: imul rsi, rdx
    rsi = t84;

    // 0x1813760f1: mov rcx, rsi
    rcx = v7603;

    // 0x1813760f4: shr rcx, 0x3c
    rcx = t85;

    // 0x1813760f8: mov r10, rsi
    r10 = v7603;

    // 0x1813760fb: shr r10, 0x20
    r10 = t86;

    // 0x1813760ff: shr r10, cl
    r10 = t87;

    // 0x181376102: xor r10, rsi
    r10 = t88;

    // 0x181376105: imul r10, rdx
    r10 = t89;

    // 0x181376109: xor r10, rax
    r10 = t90;

    // 0x181376118: xor rdx, r10
    rdx = t91;

    // 0x181376122: sete cl
    rcx = t92;

    // 0x181376125: mov r10, rcx
    r10 = v7677;

    // 0x181376139: mov rsi, rbx
    rsi = v7435;

    // 0x18137613c: mov r8, rbx
    r8 = v7435;

    // 0x181376146: xor rsi, rdx
    rsi = t93;

    // 0x181376149: imul rsi, rdx
    rsi = t94;

    // 0x18137614d: mov rcx, rsi
    rcx = v7716;

    // 0x181376150: shr rcx, 0x3c
    rcx = t95;

    // 0x181376154: mov rbx, rsi
    rbx = v7716;

    // 0x181376157: shr rbx, 0x20
    rbx = t96;

    // 0x18137615b: shr rbx, cl
    rbx = t97;

    // 0x18137615e: xor rbx, rsi
    rbx = t98;

    // 0x181376161: imul rbx, rdx
    rbx = t99;

    // 0x181376165: mov ecx, r15d
    rcx = t82;

    // 0x181376168: and cl, r10b
    rcx = t100;

    // 0x181376171: xor rbx, rax
    rbx = t101;

    // 0x181376180: xor rdx, rbx
    rdx = t102;

    // 0x18137618a: sete cl
    rcx = t103;

    // 0x18137618d: mov r12d, ecx
    r12 = t104;

    // 0x1813761a0: mov rsi, r8
    rsi = v7696;

    // 0x1813761a3: xor rsi, rdx
    rsi = t105;

    // 0x1813761a6: imul rsi, rdx
    rsi = t106;

    // 0x1813761aa: mov rcx, rsi
    rcx = v7831;

    // 0x1813761ad: shr rcx, 0x3c
    rcx = t107;

    // 0x1813761b1: mov rdi, rsi
    rdi = v7831;

    // 0x1813761b4: shr rdi, 0x20
    rdi = t108;

    // 0x1813761b8: shr rdi, cl
    rdi = t109;

    // 0x1813761bb: xor rdi, rsi
    rdi = t110;

    // 0x1813761be: imul rdi, rdx
    rdi = t111;

    // 0x1813761c2: xor rdi, rax
    rdi = t112;

    // 0x1813761cc: mov rax, rdi
    rax = v7871;

    // 0x1813761cf: mov r8, r9
    r8 = v7383;

    // 0x1813761d9: sub rax, r9
    rax = t113;

    // 0x1813761dc: sub rax, r11
    rax = v7904;

    // 0x1813761ed: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2973;

    // 0x1813761f4: mov rbx, rdi
    rbx = v7933;

    // 0x1813761f7: xor rbx, rsi
    rbx = t114;

    // 0x1813761fa: imul rbx, rsi
    rbx = t115;

    // 0x1813761fe: mov rcx, rbx
    rcx = v7944;

    // 0x181376201: shr rcx, 0x3c
    rcx = t116;

    // 0x181376205: mov r15, rbx
    r15 = v7944;

    // 0x181376208: shr r15, 0x20
    r15 = t117;

    // 0x18137620c: shr r15, cl
    r15 = t118;

    // 0x181376219: add r9, rax
    r9 = t119;

    // 0x18137621c: xor r15, rbx
    r15 = t120;

    // 0x18137621f: imul r15, rsi
    r15 = t121;

    // 0x18137622d: mov rsi, rdi
    rsi = v7933;

    // 0x181376230: xor rsi, rax
    rsi = t122;

    // 0x181376233: imul rsi, rax
    rsi = t123;

    // 0x181376237: mov rcx, rsi
    rcx = v8005;

    // 0x18137623a: shr rcx, 0x3c
    rcx = t124;

    // 0x18137623e: mov rbx, rsi
    rbx = v8005;

    // 0x181376241: shr rbx, 0x20
    rbx = t125;

    // 0x181376245: shr rbx, cl
    rbx = t126;

    // 0x181376248: xor rbx, rsi
    rbx = t127;

    // 0x18137624b: imul rbx, rax
    rbx = t128;

    // 0x181376261: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5111;

    // 0x18137626f: add rdx, r8
    rdx = v7891;

    // 0x18137628a: xor rbx, r15
    rbx = t129;

    // 0x18137629a: sete r12b
    r12 = t130;

    // 0x1813762ac: mov rax, rdi
    rax = v7933;

    // 0x1813762af: xor rax, rsi
    rax = t131;

    // 0x1813762b2: imul rax, rsi
    rax = t132;

    // 0x1813762b6: mov rcx, rax
    rcx = v8151;

    // 0x1813762b9: shr rcx, 0x3c
    rcx = t133;

    // 0x1813762bd: mov rbx, rax
    rbx = v8151;

    // 0x1813762c0: shr rbx, 0x20
    rbx = t134;

    // 0x1813762c4: shr rbx, cl
    rbx = t135;

    // 0x1813762c7: xor rbx, rax
    rbx = t136;

    // 0x1813762ca: imul rbx, rsi
    rbx = t137;

    // 0x1813762ce: xor rbx, r15
    rbx = t138;

    // 0x1813762e0: sete cl
    rcx = t139;

    // 0x1813762e3: mov rax, rcx
    rax = v8215;

    // 0x1813762f7: mov rsi, rdi
    rsi = v7933;

    // 0x1813762fa: xor rsi, r8
    rsi = t140;

    // 0x1813762fd: imul rsi, r8
    rsi = t141;

    // 0x181376301: mov rcx, rsi
    rcx = v8241;

    // 0x181376304: shr rcx, 0x3c
    rcx = t142;

    // 0x181376308: mov rbx, rsi
    rbx = v8241;

    // 0x18137630b: shr rbx, 0x20
    rbx = t143;

    // 0x18137630f: shr rbx, cl
    rbx = t144;

    // 0x181376312: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6216;

    // 0x181376319: mov r14, qword ptr [rbp - 0x28]
    r14 = v6243;

    // 0x18137631d: mov r11, qword ptr [rbp - 0x78]
    r11 = v6983;

    // 0x181376325: xor rbx, rsi
    rbx = t145;

    // 0x181376328: imul rbx, r8
    rbx = t146;

    // 0x18137632c: mov esi, r12d
    rsi = t147;

    // 0x18137632f: and sil, al
    rsi = t148;

    // 0x181376332: and sil, r13b
    rsi = t149;

    // 0x181376335: xor rbx, r15
    rbx = t150;

    // 0x181376347: sete cl
    rcx = t151;

    // 0x18137634a: mov r14d, ecx
    r14 = t152;

    // 0x18137635a: mov rbx, rdi
    rbx = v7933;

    // 0x18137635d: xor rbx, rax
    rbx = t153;

    // 0x181376360: imul rbx, rax
    rbx = t154;

    // 0x181376364: mov rcx, rbx
    rcx = v8362;

    // 0x181376367: shr rcx, 0x3c
    rcx = t155;

    // 0x18137636b: mov rdi, rbx
    rdi = v8362;

    // 0x18137636e: shr rdi, 0x20
    rdi = t156;

    // 0x181376372: shr rdi, cl
    rdi = t157;

    // 0x181376375: xor rdi, rbx
    rdi = t158;

    // 0x181376378: imul rdi, rax
    rdi = t159;

    // 0x18137637c: xor rdi, r15
    rdi = t160;

    // 0x181376386: mov rax, rdi
    rax = v8402;

    // 0x181376389: sub rax, qword ptr [rbp - 0x148]
    rax = t161;

    // 0x181376390: sub rax, qword ptr [rbp - 0x20]
    rax = v8422;

    // 0x181376394: sub rax, r9
    rax = v8430;

    // 0x181376397: sub rax, r10
    rax = v8438;

    // 0x1813763a4: add rcx, rax
    rcx = t162;

    // 0x1813763ae: add rdx, r10
    rdx = v8464;

    // 0x1813763c9: mov r14, rdx
    r14 = v8492;

    // 0x1813763cc: add rax, rcx
    rax = v8482;

    // 0x1813763e0: or r8, qword ptr [rbp - 0x90]
    r8 = v5081;

    // 0x1813763f9: mov r9, qword ptr [rbp - 0x40]
    r9 = v3471;

    // 0x1813763fd: sub rax, r9
    rax = v8560;

    // 0x181376412: add r9, rcx
    r9 = v8588;

    // 0x181376415: mov r10, qword ptr [rbp - 0x80]
    r10 = v5794;

    // 0x181376419: sub r10, rcx
    r10 = v8600;

    // 0x181376426: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2844;

    // 0x18137642d: mov rdx, rdi
    rdx = v8612;

    // 0x181376430: and rdx, rcx
    rdx = t163;

    // 0x181376433: add rdx, rdx
    rdx = t164;

    // 0x181376436: lea rax, [rdi + rcx]
    rax = t165;

    // 0x18137643a: mov rsi, rax
    rsi = v8631;

    // 0x18137643d: sub rax, rdx
    rax = t166;

    // 0x181376440: mov rdx, rdi
    rdx = v8612;

    // 0x181376443: shr rdx, 0x27
    rdx = t167;

    // 0x181376447: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2818;

    // 0x18137644e: lea rbx, [r10 + rdi]
    rbx = v8652;

    // 0x181376452: shl edi, 0x10
    rdi = t168;

    // 0x181376455: lea r11d, [rdi + rdx]
    r11 = t169;

    // 0x181376459: and edi, edx
    rdi = t170;

    // 0x18137645b: sub r11d, edi
    r11 = t171;

    // 0x18137645e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x181376462: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2857;

    // 0x181376466: sub rdx, rdi
    rdx = t172;

    // 0x181376469: or r8, r14
    r8 = v8544;

    // 0x181376474: imul rdx, r8
    rdx = v8688;

    // 0x181376478: add rdx, rdi
    rdx = t173;

    // 0x181376482: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8047;

    // 0x18137648a: add r9, rdx
    r9 = v8750;

    // 0x181376497: and rsi, r8
    rsi = t174;

    // 0x18137649a: mov edi, r11d
    rdi = t171;

    // 0x1813764a4: and edi, 0x1711b3
    rdi = t175;

    // 0x1813764aa: and rax, r8
    rax = t176;

    // 0x1813764b3: seta r8b
    r8 = t177;

    // 0x1813764ba: mov ecx, r11d
    rcx = t171;

    // 0x1813764bd: adc ecx, 0
    rcx = t178;

    // 0x1813764c0: lea esi, [r8 + rdi*2]
    rsi = t179;

    // 0x1813764c4: sub ecx, esi
    rcx = t180;

    // 0x1813764c6: add ecx, 0x11711b3
    rcx = t181;

    // 0x1813764cc: shl rcx, 0x27
    rcx = t182;

    // 0x1813764d0: add rcx, rax
    rcx = t183;

    // 0x1813764d3: add rcx, r10
    rcx = v8863;

    // 0x1813764d6: sub rcx, rdx
    rcx = v8871;

    // 0x1813764d9: sub rbx, rdx
    rbx = v8654;

    // 0x1813764e1: add r9, rcx
    r9 = v8895;

    // 0x1813764e4: sub rbx, rcx
    rbx = v8887;

    // 0x1813764f5: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4676;

    // 0x1813764fc: mov rsi, r8
    rsi = v8921;

    // 0x1813764ff: xor rsi, rax
    rsi = v8919;

    // 0x181376506: mov rcx, rsi
    rcx = v8932;

    // 0x18137650d: mov rdx, rsi
    rdx = v8932;

    // 0x181376517: add rbx, r9
    rbx = v8899;

    // 0x181376528: xor r8, rdi
    r8 = v8980;

    // 0x18137652f: mov rcx, r8
    rcx = v8989;

    // 0x181376536: mov r12, r8
    r12 = v8989;

    // 0x18137656d: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3012;

    // 0x181376574: and ecx, r11d
    rcx = t184;

    // 0x181376577: add ecx, ecx
    rcx = t185;

    // 0x181376579: lea r13d, [rsi + r11]
    r13 = t186;

    // 0x18137657d: mov eax, r13d
    rax = t186;

    // 0x181376580: sub r13d, ecx
    r13 = t187;

    // 0x181376583: mov rcx, r11
    rcx = v9068;

    // 0x181376586: shr rcx, 0x1e
    rcx = t188;

    // 0x18137658a: mov rdx, rsi
    rdx = v9058;

    // 0x181376591: and ecx, edx
    rcx = t189;

    // 0x181376593: mov edi, r11d
    rdi = t190;

    // 0x18137659b: and edi, edx
    rdi = t191;

    // 0x18137659d: and eax, edx
    rax = t192;

    // 0x18137659f: and r13d, edx
    r13 = t193;

    // 0x1813765a2: mov r8, r11
    r8 = v9068;

    // 0x1813765a5: shr r8, 0x1f
    r8 = t194;

    // 0x1813765a9: mov r9, rsi
    r9 = v9058;

    // 0x1813765b0: lea r14d, [r9 + r8]
    r14 = t195;

    // 0x1813765b4: and r8d, edx
    r8 = t196;

    // 0x1813765bb: seta dl
    rdx = t197;

    // 0x1813765c4: seta r15b
    r15 = t198;

    // 0x1813765c8: add r14d, edx
    r14 = t199;

    // 0x1813765cb: mov ebx, r14d
    rbx = t199;

    // 0x1813765ce: sub r14d, ecx
    r14 = t200;

    // 0x1813765d1: sub r14d, r15d
    r14 = t201;

    // 0x1813765d4: mov r10d, r14d
    r10 = t201;

    // 0x1813765d7: shl r14, 0x1f
    r14 = t202;

    // 0x1813765db: or r13, r14
    r13 = t203;

    // 0x1813765de: mov rdi, r11
    rdi = v9068;

    // 0x1813765e1: shr rdi, 0x3d
    rdi = t204;

    // 0x1813765e5: mov rax, rsi
    rax = v9058;

    // 0x1813765ec: and edi, esi
    rdi = t205;

    // 0x1813765f3: and ebx, esi
    rbx = t206;

    // 0x1813765f5: and r10d, esi
    r10 = t207;

    // 0x1813765f8: mov rsi, r11
    rsi = v9068;

    // 0x1813765fb: shr rsi, 0x3e
    rsi = t208;

    // 0x181376606: seta r8b
    r8 = t209;

    // 0x18137660a: add r9d, edx
    r9 = t210;

    // 0x181376614: sete r9b
    r9 = t211;

    // 0x181376618: and dl, r9b
    rdx = t212;

    // 0x18137661b: or dl, r8b
    rdx = t213;

    // 0x181376621: seta bl
    rbx = t214;

    // 0x181376624: add ecx, r15d
    rcx = t215;

    // 0x181376627: neg ecx
    rcx = t216;

    // 0x18137662f: sete cl
    rcx = t217;

    // 0x181376632: and r15b, cl
    r15 = t218;

    // 0x181376635: or r15b, bl
    r15 = t219;

    // 0x181376638: add r15b, dil
    r15 = t220;

    // 0x18137663b: add al, sil
    rax = t221;

    // 0x18137663e: add al, dl
    rax = t222;

    // 0x181376640: sub al, r15b
    rax = t223;

    // 0x181376643: movzx eax, al
    rax = t224;

    // 0x181376646: shl rax, 0x3e
    rax = t225;

    // 0x181376654: and r13, rcx
    r13 = t226;

    // 0x181376657: or r13, rax
    r13 = t227;

    // 0x181376664: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2883;

    // 0x181376678: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2844;

    // 0x18137667f: sub rdx, r13
    rdx = t228;

    // 0x181376682: mov rax, rdx
    rax = v9499;

    // 0x181376685: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7353;

    // 0x18137668d: add r13, rax
    r13 = v9469;

    // 0x181376690: xor rcx, r11
    rcx = t229;

    // 0x181376693: sub rcx, r13
    rcx = t230;

    // 0x181376696: mov r9, qword ptr [rbp - 0x38]
    r9 = v7512;

    // 0x18137669e: add rax, rcx
    rax = v9540;

    // 0x1813766a1: sub rdx, rax
    rdx = v9499;

    // 0x1813766a4: mov rdi, qword ptr [rbp - 0x190]
    rdi = v6043;

    // 0x1813766ab: sub rdi, r13
    rdi = t231;

    // 0x1813766ae: lea rax, [rcx + r13]
    rax = v9515;

    // 0x1813766b2: sub rdi, rcx
    rdi = v9562;

    // 0x1813766b5: mov rcx, rdx
    rcx = v9552;

    // 0x1813766b8: mov r15, qword ptr [rbp - 0x10]
    r15 = v8047;

    // 0x1813766c0: add rax, rcx
    rax = v9570;

    // 0x1813766c3: sub rdi, rcx
    rdi = v9572;

    // 0x1813766c6: sub rdx, rcx
    rdx = v9552;

    // 0x1813766c9: mov r13, qword ptr [rbp - 0x30]
    r13 = v8100;

    // 0x1813766d1: add rax, rdi
    rax = v9588;

    // 0x1813766d4: sub rdx, rdi
    rdx = v9604;

    // 0x1813766d7: mov r11, qword ptr [rbp - 0x20]
    r11 = v8503;

    // 0x1813766df: add rdx, rax
    rdx = v9618;

    // 0x1813766e2: mov r8, qword ptr [rbp - 0x48]
    r8 = v2805;

    // 0x1813766e6: mov r14, qword ptr [rbp - 0x50]
    r14 = v2857;

    // 0x1813766ea: sub r14, r8
    r14 = t232;

    // 0x1813766ed: mov rcx, rsi
    rcx = v9509;

    // 0x1813766f4: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2960;

    // 0x1813766fb: mov rax, rdi
    rax = v9666;

    // 0x1813766fe: sub rax, r8
    rax = t233;

    // 0x181376701: mov r10, qword ptr [rbp - 0x188]
    r10 = v6173;

    // 0x181376708: add r10, rax
    r10 = t234;

    // 0x18137670b: sub r10, rcx
    r10 = v9680;

    // 0x181376716: add r8, rsi
    r8 = v9648;

    // 0x181376719: sub r14, rsi
    r14 = v9652;

    // 0x18137671c: add rax, qword ptr [rbp - 0x58]
    rax = t235;

    // 0x181376720: sub rax, rcx
    rax = v9718;

    // 0x181376723: sub rax, r10
    rax = v9726;

    // 0x181376726: mov rcx, r14
    rcx = v9710;

    // 0x18137672d: add r8, rcx
    r8 = v9702;

    // 0x181376730: sub rax, rcx
    rax = v9734;

    // 0x181376733: sub r14, rcx
    r14 = v9710;

    // 0x18137673a: add r8, rax
    r8 = v9748;

    // 0x18137673d: mov rcx, r14
    rcx = v9764;

    // 0x181376740: sub rcx, rax
    rcx = v9784;

    // 0x181376747: add rcx, r8
    rcx = v9776;

    // 0x18137675e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2870;

    // 0x181376765: sub rcx, rax
    rcx = t236;

    // 0x181376772: add rdi, rcx
    rdi = t237;

    // 0x181376782: mov r9, qword ptr [rbp - 0x150]
    r9 = v7790;

    // 0x181376789: or r9, qword ptr [rbp - 0x160]
    r9 = t238;

    // 0x181376793: mov r8, qword ptr [rbp - 0x70]
    r8 = v8524;

    // 0x18137679a: mov rcx, r13
    rcx = v9612;

    // 0x1813767a2: mov r10, r8
    r10 = v9877;

    // 0x1813767ad: or r13, r11
    r13 = v9899;

    // 0x1813767b0: or r13, qword ptr [rbp - 0x10]
    r13 = v9906;

    // 0x1813767b4: imul rdi, r13
    rdi = v9846;

    // 0x1813767b8: add rdi, rsi
    rdi = t239;

    // 0x1813767bb: or r11, rcx
    r11 = v9884;

    // 0x1813767be: or r9, qword ptr [rbp - 0x158]
    r9 = t240;

    // 0x1813767c5: setne cl
    rcx = t241;

    // 0x1813767c8: or cl, bl
    rcx = t242;

    // 0x1813767ca: and cl, r10b
    rcx = t243;

    // 0x1813767cd: movzx ecx, cl
    rcx = t244;

    // 0x1813767d0: or rcx, r11
    rcx = v9964;

    // 0x1813767e1: imul rax, rcx
    rax = t245;

    // 0x1813767ef: add rcx, rax
    rcx = t246;

    // 0x1813767f2: imul rcx, qword ptr [rbp - 0x110]
    rcx = t247;

    // 0x18137681f: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v3156;

    // 0x18137682d: mov r10, rax
    r10 = v10015;

    // 0x181376848: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v3138;

    // 0x18137685c: or r8, r10
    r8 = v10038;

    // 0x18137686c: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v2673;

    // 0x181376873: mov r10, qword ptr [rbp - 0x28]
    r10 = v8505;

    // 0x18137687a: mov r10, qword ptr [rbp - 0x90]
    r10 = v8729;

    // 0x181376885: mov r10, qword ptr [rbp - 0x80]
    r10 = v8961;

    // 0x181376891: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9798;

    // 0x1813768aa: mov r10, r9
    r10 = v10144;

    // 0x1813768ad: seta cl
    rcx = t248;

    // 0x1813768b7: sete dl
    rdx = t249;

    // 0x1813768d4: or r8, rax
    r8 = v10268;

    // 0x1813768d7: mov rdx, r15
    rdx = v10034;

    // 0x1813768dd: mov r15, qword ptr [rbp - 0x18]
    r15 = v7353;

    // 0x1813768e5: add rdx, r8
    rdx = v10284;

    // 0x1813768eb: mov r12, qword ptr [rbp - 0x38]
    r12 = v7512;

    // 0x1813768f3: mov rax, qword ptr [rbp - 0x100]
    rax = v2973;

    // 0x1813768fa: sub rax, rdx
    rax = t250;

    // 0x1813768fd: sub rax, rsi
    rax = v10331;

    // 0x181376900: mov rcx, rax
    rcx = v10339;

    // 0x181376903: mov r8, rax
    r8 = v10339;

    // 0x181376906: mov r14, qword ptr [rbp - 0x10]
    r14 = v8047;

    // 0x18137690e: lea rax, [rdx + rsi]
    rax = v10307;

    // 0x181376912: mov r9, rdx
    r9 = v10307;

    // 0x181376915: add rax, rcx
    rax = v10357;

    // 0x18137691d: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v6160;

    // 0x181376924: lea rdx, [r11 + rdi]
    rdx = v10369;

    // 0x181376947: add rdx, r11
    rdx = v10407;

    // 0x18137694a: sub rdx, rsi
    rdx = v10422;

    // 0x18137694d: sub rdx, rcx
    rdx = v10430;

    // 0x181376950: sub r8, rcx
    r8 = v10349;

    // 0x181376953: mov r9, qword ptr [rbp - 0x30]
    r9 = v8100;

    // 0x18137695b: add rax, rdx
    rax = v10361;

    // 0x18137695e: sub r8, rdx
    r8 = v10446;

    // 0x181376961: mov r11, qword ptr [rbp - 0x20]
    r11 = v8503;

    // 0x181376969: add r8, rax
    r8 = v10460;

    // 0x18137697d: imul rax, qword ptr [rbp - 0xd8]
    rax = t251;

    // 0x181376985: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9966;

    // 0x181376989: imul rax, rcx
    rax = t252;

    // 0x18137698d: add rax, qword ptr [rbp - 0x168]
    rax = t253;

    // 0x1813769a5: imul rax, rcx
    rax = t254;

    // 0x1813769b3: add rcx, rax
    rcx = t255;

    // 0x1813769b6: imul rcx, qword ptr [rbp - 0x118]
    rcx = t256;

    // 0x1813769c5: mov rax, qword ptr [rbp - 0xc0]
    rax = v2844;

    // 0x1813769cc: and rax, rbx
    rax = t257;

    // 0x1813769cf: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8676;

    // 0x1813769d6: shl rcx, 0x27
    rcx = t258;

    // 0x1813769da: or rax, rcx
    rax = t259;

    // 0x1813769dd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3012;

    // 0x1813769e4: sub rcx, rax
    rcx = t260;

    // 0x1813769e7: imul rcx, qword ptr [rbp - 0x40]
    rcx = v10590;

    // 0x1813769ec: add rcx, rax
    rcx = t261;

    // 0x1813769f6: mov rax, qword ptr [rbp - 0x1b0]
    rax = v6534;

    // 0x1813769fd: shl rax, 0x16
    rax = t262;

    // 0x181376a01: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v6410;

    // 0x181376a08: or rcx, rax
    rcx = t263;

    // 0x181376a15: and rcx, rax
    rcx = t264;

    // 0x181376a18: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6815;

    // 0x181376a1f: shl rax, 0x2c
    rax = t265;

    // 0x181376a23: or rcx, rax
    rcx = t266;

    // 0x181376a26: mov rax, qword ptr [rbp - 0xb8]
    rax = v3025;

    // 0x181376a2d: sub rax, rcx
    rax = t267;

    // 0x181376a30: imul rax, r13
    rax = v10666;

    // 0x181376a34: add rax, rcx
    rax = t268;

    // 0x181376a3e: mov rcx, r15
    rcx = v10301;

    // 0x181376a41: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3989;

    // 0x181376a68: mov rcx, rdx
    rcx = v10713;

    // 0x181376a6b: sub rcx, rsi
    rcx = v10717;

    // 0x181376a6e: mov r8, qword ptr [rbp - 0x198]
    r8 = v6871;

    // 0x181376a75: add r8, rcx
    r8 = v10727;

    // 0x181376a78: add rcx, qword ptr [rbp - 0x208]
    rcx = v3038;

    // 0x181376a7f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5559;

    // 0x181376a8e: sub rdi, rsi
    rdi = v10747;

    // 0x181376a91: sub rdi, r8
    rdi = v10759;

    // 0x181376a94: add rdi, rdx
    rdi = v10767;

    // 0x181376a97: add rax, rsi
    rax = v10699;

    // 0x181376a9a: sub rcx, r8
    rcx = v10737;

    // 0x181376a9d: add rax, r8
    rax = v10755;

    // 0x181376aa0: mov rdx, rcx
    rdx = v10791;

    // 0x181376aa7: mov r13, r14
    r13 = v10351;

    // 0x181376aaa: sub rdi, rdx
    rdi = v10775;

    // 0x181376aad: sub rcx, rdx
    rcx = v10791;

    // 0x181376ab0: add rax, rdx
    rax = v10809;

    // 0x181376ab7: sub rcx, rdi
    rcx = v10823;

    // 0x181376aba: add rax, rdi
    rax = v10839;

    // 0x181376ac1: mov r15, r11
    r15 = v10476;

    // 0x181376ac4: add rax, rcx
    rax = v10859;

    // 0x181376ac7: mov rdi, qword ptr [rbp - 0x210]
    rdi = v3064;

    // 0x181376ace: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v5912;

    // 0x181376ad5: sub rdi, rbx
    rdi = v10873;

    // 0x181376ad8: mov rsi, qword ptr [rbp - 0x218]
    rsi = v3051;

    // 0x181376adf: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v5944;

    // 0x181376ae6: sbb rsi, r11
    rsi = v10885;

    // 0x181376af0: mov eax, dword ptr [rbp - 0xe0]
    rax = t269;

    // 0x181376afc: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7677;

    // 0x181376b03: and edx, dword ptr [rbp - 0xdc]
    rdx = t270;

    // 0x181376b1f: mov rax, rdx
    rax = v10928;

    // 0x181376b2d: or rax, qword ptr [rbp - 0xd0]
    rax = v10971;

    // 0x181376b34: mov rcx, rax
    rcx = v10978;

    // 0x181376b3e: add rdx, rcx
    rdx = v10987;

    // 0x181376b41: add rbx, rax
    rbx = v10991;

    // 0x181376b47: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5111;

    // 0x181376b54: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v5914;

    // 0x181376b5b: sub r9, rax
    r9 = v11031;

    // 0x181376b5e: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v5959;

    // 0x181376b65: sbb r8, rdx
    r8 = v11041;

    // 0x181376b70: add rbx, r9
    rbx = v11055;

    // 0x181376b76: mov ecx, dword ptr [rbp - 0x78]
    rcx = t271;

    // 0x181376b79: and cl, byte ptr [rbp - 1]
    rcx = t272;

    // 0x181376b7c: and cl, r14b
    rcx = t273;

    // 0x181376b82: mov r14, qword ptr [rbp - 0x170]
    r14 = v8215;

    // 0x181376b8c: mov rcx, rdi
    rcx = v10877;

    // 0x181376b8f: sub rcx, rax
    rcx = v11103;

    // 0x181376b92: mov rax, rsi
    rax = v10889;

    // 0x181376b95: sbb rax, rdx
    rax = v11113;

    // 0x181376b98: sub rcx, r9
    rcx = v11105;

    // 0x181376b9b: sbb rax, r8
    rax = v11115;

    // 0x181376ba6: add rcx, rbx
    rcx = v11059;

    // 0x181376bc4: add rax, qword ptr [rbp - 0x180]
    rax = t274;

    // 0x181376bcf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8402;

    // 0x181376bd6: sub rdx, rax
    rdx = v11199;

    // 0x181376be3: add rcx, rdx
    rcx = t275;

    // 0x181376bea: add rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x181376bfe: add rdx, rcx
    rdx = v11233;

    // 0x181376c12: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7353;

    // 0x181376c32: add rdx, rcx
    rdx = v11274;

    // 0x181376c39: sub rcx, rdx
    rcx = v11270;

    // 0x181376c46: lea rdi, [rcx + rsi]
    rdi = v11296;

    // 0x181376c4e: sub rcx, rdi
    rcx = v11288;

    // 0x181376c5b: add r8, rcx
    r8 = v11312;

    // 0x181376c63: sub rcx, r8
    rcx = v11304;

    // 0x181376c66: add rcx, rsi
    rcx = v11296;

    // 0x181376c6d: add rax, qword ptr [rbp - 0x68]
    rax = v2831;

    // 0x181376c71: add rax, rdx
    rax = v11346;

    // 0x181376c74: add rax, rdi
    rax = v11354;

    // 0x181376c77: add rax, r8
    rax = v11362;

    // 0x181376c7a: add rax, rcx
    rax = v11370;

    // 0x181376c8e: mov r12, r10
    r12 = v10231;

    // 0x181376c98: pop rbp
    rbp = v2057;

    // 0x18040b5e6: mov rsp, r12
    rsp = v11404;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10159;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10172;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9640;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10196;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9924;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10000;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10482;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10513;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10548;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10602;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10678;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10865;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18016cbfe: mov rsi, r9
    rsi = v11460;

    // 0x18016cc01: mov rbx, r8
    rbx = v11438;

    // 0x18016cc04: mov r11, rcx
    r11 = v11446;

    // 0x18016cc11: mov r8, rcx
    r8 = v11446;

    // 0x18016cc14: imul r8, rax
    r8 = t276;

    // 0x18016cc18: mov r13, r8
    r13 = v11624;

    // 0x18016cc1b: shr r13, 0x20
    r13 = t277;

    // 0x18016cc1f: mov rcx, r8
    rcx = v11624;

    // 0x18016cc22: shr rcx, 0x3c
    rcx = t278;

    // 0x18016cc26: shr r13, cl
    r13 = t279;

    // 0x18016cc29: xor r13, r8
    r13 = t280;

    // 0x18016cc2c: imul r13, rax
    r13 = t281;

    // 0x18016cc30: xor r13, r11
    r13 = t282;

    // 0x18016cc33: mov r9, qword ptr [r9]
    r9 = 0x0;

    // 0x18016cc3a: mov r15, rbx
    r15 = v11616;

    // 0x18016cc3d: sub r12, r9
    r12 = v11673;

    // 0x18016cc40: imul eax, r13d, 0x75
    rax = t283;

    // 0x18016cc44: xor al, 0x12
    rax = t284;

    // 0x18016cc46: mov ecx, eax
    rcx = t285;

    // 0x18016cc4b: sub r15, r9
    r15 = v11675;

    // 0x18016cc58: imul rcx, r13
    rcx = t286;

    // 0x18016cc66: xor r8, rcx
    r8 = t287;

    // 0x18016cc6d: sub r10, r9
    r10 = v11730;

    // 0x18016cc70: mov ecx, eax
    rcx = t288;

    // 0x18016cc72: sar r10, cl
    r10 = 0x0;

    // 0x18016cc75: mov rbp, r10
    rbp = v11743;

    // 0x18016cc78: mov ecx, r8d
    rcx = t289;

    // 0x18016cc7e: add r12, r8
    r12 = v11723;

    // 0x18016cc8b: imul rcx, r13
    rcx = t290;

    // 0x18016cc99: xor r8, rcx
    r8 = t291;

    // 0x18016cc9c: mov rcx, r8
    rcx = v11778;

    // 0x18016cc9f: sub rcx, rbp
    rcx = v11785;

    // 0x18016cca2: add rbp, r10
    rbp = v11743;

    // 0x18016cca8: cmovbe rbp, r12
    rbp = t292;

    // 0x18016ccaf: cmova rbp, r8
    rbp = t293;

    // 0x18016ccb3: mov rdi, rdx
    rdi = v11448;

    // 0x18016ccb6: mov rdx, rbp
    rdx = v11821;

    // 0x18016ccb9: mov ecx, eax
    rcx = t294;

    // 0x18016ccbb: shl rdx, cl
    rdx = t295;

    // 0x18016ccc8: imul rax, r13
    rax = t296;

    // 0x18016ccdb: xor rcx, r11
    rcx = t297;

    // 0x18016ccde: xor rcx, rax
    rcx = t298;

    // 0x18016cceb: imul rax, r13
    rax = t299;

    // 0x18016ccf6: sub r8, rax
    r8 = t300;

    // 0x18016ccf9: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee7f = t308;
    *(uint8_t*)0x7fff001fee7e = t309;
    *(uint8_t*)0x7fff001fee7d = t310;
    *(uint8_t*)0x7fff001fee7c = t311;
    *(uint8_t*)0x7fff001fee7b = t312;
    *(uint8_t*)0x7fff001fee7a = t313;
    *(uint8_t*)0x7fff001fee79 = t314;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001feebf = t322;
    *(uint8_t*)0x7fff001feebe = t323;
    *(uint8_t*)0x7fff001feebd = t324;
    *(uint8_t*)0x7fff001feebc = t325;
    *(uint8_t*)0x7fff001feebb = t326;
    *(uint8_t*)0x7fff001feeba = t327;
    *(uint8_t*)0x7fff001feeb9 = t328;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t329;
    *(uint8_t*)0x7fff001feec6 = t330;
    *(uint8_t*)0x7fff001feec5 = t331;
    *(uint8_t*)0x7fff001feec4 = t332;
    *(uint8_t*)0x7fff001feec3 = t333;
    *(uint8_t*)0x7fff001feec2 = t334;
    *(uint8_t*)0x7fff001feec1 = t335;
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
    *(uint8_t*)0x7fff001feee7 = t336;
    *(uint8_t*)0x7fff001feee6 = t337;
    *(uint8_t*)0x7fff001feee5 = t338;
    *(uint8_t*)0x7fff001feee4 = t339;
    *(uint8_t*)0x7fff001feee3 = t340;
    *(uint8_t*)0x7fff001feee2 = t341;
    *(uint8_t*)0x7fff001feee1 = t342;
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
    *(uint8_t*)0x7fff001feeff = t343;
    *(uint8_t*)0x7fff001feefe = t344;
    *(uint8_t*)0x7fff001feefd = t345;
    *(uint8_t*)0x7fff001feefc = t346;
    *(uint8_t*)0x7fff001feefb = t347;
    *(uint8_t*)0x7fff001feefa = t348;
    *(uint8_t*)0x7fff001feef9 = t349;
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
    *(uint8_t*)0x7fff001fef0f = t350;
    *(uint8_t*)0x7fff001fef0e = t351;
    *(uint8_t*)0x7fff001fef0d = t352;
    *(uint8_t*)0x7fff001fef0c = t353;
    *(uint8_t*)0x7fff001fef0b = t354;
    *(uint8_t*)0x7fff001fef0a = t355;
    *(uint8_t*)0x7fff001fef09 = t356;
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
    *(uint8_t*)0x7fff001fef37 = t357;
    *(uint8_t*)0x7fff001fef36 = t358;
    *(uint8_t*)0x7fff001fef35 = t359;
    *(uint8_t*)0x7fff001fef34 = t360;
    *(uint8_t*)0x7fff001fef33 = t361;
    *(uint8_t*)0x7fff001fef32 = t362;
    *(uint8_t*)0x7fff001fef31 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef7f = t371;
    *(uint8_t*)0x7fff001fef7e = t372;
    *(uint8_t*)0x7fff001fef7d = t373;
    *(uint8_t*)0x7fff001fef7c = t374;
    *(uint8_t*)0x7fff001fef7b = t375;
    *(uint8_t*)0x7fff001fef7a = t376;
    *(uint8_t*)0x7fff001fef79 = t377;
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
    *(uint8_t*)0x7fff001fefbf = t378;
    *(uint8_t*)0x7fff001fefbe = t379;
    *(uint8_t*)0x7fff001fefbd = t380;
    *(uint8_t*)0x7fff001fefbc = t381;
    *(uint8_t*)0x7fff001fefbb = t382;
    *(uint8_t*)0x7fff001fefba = t383;
    *(uint8_t*)0x7fff001fefb9 = t384;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b4429: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c48307: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c48318: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813751f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181375204: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x58;
    *(uint8_t*)0x7fff001fed16 = 0x27;
    *(uint8_t*)0x7fff001fed15 = 0x61;
    *(uint8_t*)0x7fff001fed14 = 0x42;
    *(uint8_t*)0x7fff001fed13 = 0x4e;
    *(uint8_t*)0x7fff001fed12 = 0x5f;
    *(uint8_t*)0x7fff001fed11 = 0x9e;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x181375210: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t385;
    *(uint8_t*)0x7fff001fedee = t386;
    *(uint8_t*)0x7fff001feded = t387;
    *(uint8_t*)0x7fff001fedec = t388;
    *(uint8_t*)0x7fff001fedeb = t389;
    *(uint8_t*)0x7fff001fedea = t390;
    *(uint8_t*)0x7fff001fede9 = t391;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x181375219: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t392;
    *(uint8_t*)0x7fff001fed96 = t393;
    *(uint8_t*)0x7fff001fed95 = t394;
    *(uint8_t*)0x7fff001fed94 = t395;
    *(uint8_t*)0x7fff001fed93 = t396;
    *(uint8_t*)0x7fff001fed92 = t397;
    *(uint8_t*)0x7fff001fed91 = t398;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x181375225: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x18137522e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t399;
    *(uint8_t*)0x7fff001fed76 = t400;
    *(uint8_t*)0x7fff001fed75 = t401;
    *(uint8_t*)0x7fff001fed74 = t402;
    *(uint8_t*)0x7fff001fed73 = t403;
    *(uint8_t*)0x7fff001fed72 = t404;
    *(uint8_t*)0x7fff001fed71 = t405;
    *(uint64_t*)0x7fff001fed70 = v2844;

    // 0x18137523d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t406;
    *(uint8_t*)0x7fff001fede6 = t407;
    *(uint8_t*)0x7fff001fede5 = t408;
    *(uint8_t*)0x7fff001fede4 = t409;
    *(uint8_t*)0x7fff001fede3 = t410;
    *(uint8_t*)0x7fff001fede2 = t411;
    *(uint8_t*)0x7fff001fede1 = t412;
    *(uint64_t*)0x7fff001fede0 = v2857;

    // 0x181375249: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t413;
    *(uint8_t*)0x7fff001fed2e = t414;
    *(uint8_t*)0x7fff001fed2d = t415;
    *(uint8_t*)0x7fff001fed2c = t416;
    *(uint8_t*)0x7fff001fed2b = t417;
    *(uint8_t*)0x7fff001fed2a = t418;
    *(uint8_t*)0x7fff001fed29 = t419;
    *(uint64_t*)0x7fff001fed28 = v2870;

    // 0x181375258: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0xd9;
    *(uint8_t*)0x7fff001fedd5 = 0x57;
    *(uint8_t*)0x7fff001fedd4 = 0x2b;
    *(uint8_t*)0x7fff001fedd3 = 0xc9;
    *(uint8_t*)0x7fff001fedd2 = 0x6c;
    *(uint8_t*)0x7fff001fedd1 = 0xec;
    *(uint64_t*)0x7fff001fedd0 = v2883;

    // 0x181375266: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xee861d9c795a7ec9;

    // 0x181375269: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18137527a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xee861d9c795a7eca;

    // 0x18137529d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t420;
    *(uint8_t*)0x7fff001fed26 = t421;
    *(uint8_t*)0x7fff001fed25 = t422;
    *(uint8_t*)0x7fff001fed24 = t423;
    *(uint8_t*)0x7fff001fed23 = t424;
    *(uint8_t*)0x7fff001fed22 = t425;
    *(uint8_t*)0x7fff001fed21 = t426;
    *(uint64_t*)0x7fff001fed20 = v2947;

    // 0x1813752ac: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2960;

    // 0x1813752bb: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t427;
    *(uint8_t*)0x7fff001fed36 = t428;
    *(uint8_t*)0x7fff001fed35 = t429;
    *(uint8_t*)0x7fff001fed34 = t430;
    *(uint8_t*)0x7fff001fed33 = t431;
    *(uint8_t*)0x7fff001fed32 = t432;
    *(uint8_t*)0x7fff001fed31 = t433;
    *(uint64_t*)0x7fff001fed30 = v2973;

    // 0x1813752ca: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t434;
    *(uint8_t*)0x7fff001fed5e = t435;
    *(uint8_t*)0x7fff001fed5d = t436;
    *(uint8_t*)0x7fff001fed5c = t437;
    *(uint8_t*)0x7fff001fed5b = t438;
    *(uint8_t*)0x7fff001fed5a = t439;
    *(uint8_t*)0x7fff001fed59 = t440;
    *(uint64_t*)0x7fff001fed58 = v2986;

    // 0x1813752d9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2999;

    // 0x1813752e8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t441;
    *(uint8_t*)0x7fff001fed6e = t442;
    *(uint8_t*)0x7fff001fed6d = t443;
    *(uint8_t*)0x7fff001fed6c = t444;
    *(uint8_t*)0x7fff001fed6b = t445;
    *(uint8_t*)0x7fff001fed6a = t446;
    *(uint8_t*)0x7fff001fed69 = t447;
    *(uint64_t*)0x7fff001fed68 = v3012;

    // 0x1813752f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t448;
    *(uint8_t*)0x7fff001fed7e = t449;
    *(uint8_t*)0x7fff001fed7d = t450;
    *(uint8_t*)0x7fff001fed7c = t451;
    *(uint8_t*)0x7fff001fed7b = t452;
    *(uint8_t*)0x7fff001fed7a = t453;
    *(uint8_t*)0x7fff001fed79 = t454;
    *(uint64_t*)0x7fff001fed78 = v3025;

    // 0x181375306: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3038;

    // 0x181375315: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3051;

    // 0x181375324: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3064;

    // 0x181375351: cmp r10d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x181375372: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813753a0: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3220;

    // 0x1813753a4: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3211;

    // 0x1813753a8: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2927;

    // 0x1813753ba: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3156;

    // 0x1813753cb: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813753d9: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3138;

    // 0x1813753ea: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813753f8: mov qword ptr [rbp - 0x200], r14
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3191;

    // 0x181375430: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x28;

    // 0x181375444: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181375478: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3522;

    // 0x18137548d: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x181375493: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3471;

    // 0x1813754af: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813754bf: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1813754c6: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813754d8: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813754f0: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813754f3: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xee;
    *(uint64_t*)0x7fff001fec50 = v2673;

    // 0x181375501: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18137552d: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x8000013f;

    // 0x18137553d: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x1813755f2: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3989;

    // 0x18137567c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4305;

    // 0x1813756c9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4348;

    // 0x1813756d3: cmp dword ptr [rbp - 0x10], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813756dc: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181375704: cmp dword ptr [rbp - 0x18], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18137570a: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181375717: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813757bd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813757c3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4751;

    // 0x1813757ca: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1813757dd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4676;

    // 0x181375806: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4732;

    // 0x18137581b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181375821: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4876;

    // 0x18137582a: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x1;
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x18137586f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181375875: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4984;

    // 0x181375881: mov dword ptr [rbp - 0xe4], edx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x1813758c3: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x92a99e44784543c1;

    // 0x1813758ca: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5081;

    // 0x1813758dd: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x92a99e44784543c2;

    // 0x18137591e: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fecf7 = t455;
    *(uint8_t*)0x7fff001fecf6 = t456;
    *(uint8_t*)0x7fff001fecf5 = t457;
    *(uint8_t*)0x7fff001fecf4 = t458;
    *(uint8_t*)0x7fff001fecf3 = t459;
    *(uint8_t*)0x7fff001fecf2 = t460;
    *(uint8_t*)0x7fff001fecf1 = t461;
    *(uint64_t*)0x7fff001fecf0 = v5158;

    // 0x18137594a: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fecf7 = t462;
    *(uint8_t*)0x7fff001fecf6 = t463;
    *(uint8_t*)0x7fff001fecf5 = t464;
    *(uint8_t*)0x7fff001fecf4 = t465;
    *(uint8_t*)0x7fff001fecf3 = t466;
    *(uint8_t*)0x7fff001fecf2 = t467;
    *(uint8_t*)0x7fff001fecf1 = t468;
    *(uint64_t*)0x7fff001fecf0 = v5202;

    // 0x181375976: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fecf7 = t469;
    *(uint8_t*)0x7fff001fecf6 = t470;
    *(uint8_t*)0x7fff001fecf5 = t471;
    *(uint8_t*)0x7fff001fecf4 = t472;
    *(uint8_t*)0x7fff001fecf3 = t473;
    *(uint8_t*)0x7fff001fecf2 = t474;
    *(uint8_t*)0x7fff001fecf1 = t475;
    *(uint64_t*)0x7fff001fecf0 = v5246;

    // 0x1813759a2: mov qword ptr [rdx + r10], rax
    *(uint64_t*)0x7fff001fecf0 = v5290;

    // 0x1813759ce: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fecf7 = t476;
    *(uint8_t*)0x7fff001fecf6 = t477;
    *(uint8_t*)0x7fff001fecf5 = t478;
    *(uint8_t*)0x7fff001fecf4 = t479;
    *(uint8_t*)0x7fff001fecf3 = t480;
    *(uint8_t*)0x7fff001fecf2 = t481;
    *(uint8_t*)0x7fff001fecf1 = t482;
    *(uint64_t*)0x7fff001fecf0 = v5334;

    // 0x1813759f3: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fecf7 = t483;
    *(uint8_t*)0x7fff001fecf6 = t484;
    *(uint8_t*)0x7fff001fecf5 = t485;
    *(uint8_t*)0x7fff001fecf4 = t486;
    *(uint8_t*)0x7fff001fecf3 = t487;
    *(uint8_t*)0x7fff001fecf2 = t488;
    *(uint8_t*)0x7fff001fecf1 = t489;
    *(uint64_t*)0x7fff001fecf0 = v5056;

    // 0x181375a1f: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fecf7 = t490;
    *(uint8_t*)0x7fff001fecf6 = t491;
    *(uint8_t*)0x7fff001fecf5 = t492;
    *(uint8_t*)0x7fff001fecf4 = t493;
    *(uint8_t*)0x7fff001fecf3 = t494;
    *(uint8_t*)0x7fff001fecf2 = t495;
    *(uint8_t*)0x7fff001fecf1 = t496;
    *(uint64_t*)0x7fff001fecf0 = v5420;

    // 0x181375a5f: mov qword ptr [rdx + r10], rsi
    *(uint64_t*)0x7fff001fecf0 = v5463;

    // 0x181375a8e: mov qword ptr [rdx + r10], rax
    *(uint64_t*)0x7fff001fecf0 = v5529;

    // 0x181375aac: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xc3;
    *(uint8_t*)0x7fff001fedde = 0x80;
    *(uint8_t*)0x7fff001feddd = 0x79;
    *(uint8_t*)0x7fff001feddc = 0x47;
    *(uint8_t*)0x7fff001feddb = 0xc7;
    *(uint8_t*)0x7fff001fedda = 0x13;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5559;

    // 0x181375ad2: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001fecf0 = v5589;

    // 0x181375af7: mov qword ptr [rsi + r10], rdx
    *(uint64_t*)0x7fff001fecf0 = v5589;

    // 0x181375b1c: mov qword ptr [rsi + r10], rdx
    *(uint64_t*)0x7fff001fecf0 = v5589;

    // 0x181375b73: movdqu xmmword ptr [rdx + r10], xmm1
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x48;
    *(uint8_t*)0x7fff001fecf6 = 0x7e;
    *(uint8_t*)0x7fff001fecf5 = 0x74;
    *(uint8_t*)0x7fff001fecf4 = 0xb8;
    *(uint8_t*)0x7fff001fecf3 = 0xb8;
    *(uint8_t*)0x7fff001fecf2 = 0xef;
    *(uint8_t*)0x7fff001fecf1 = 0x3;
    *(uint128_t*)0x7fff001fecf0 = 0x487e74b8b8ef0342;

    // 0x181375b83: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5794;

    // 0x181375be7: mov qword ptr [rbp - 0x1d0], r12
    *(uint8_t*)0x7fff001fec67 = 0x48;
    *(uint8_t*)0x7fff001fec66 = 0x7e;
    *(uint8_t*)0x7fff001fec65 = 0x74;
    *(uint8_t*)0x7fff001fec64 = 0xb8;
    *(uint8_t*)0x7fff001fec63 = 0xb8;
    *(uint8_t*)0x7fff001fec62 = 0xef;
    *(uint8_t*)0x7fff001fec61 = 0x3;
    *(uint64_t*)0x7fff001fec60 = v5914;

    // 0x181375bee: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5912;

    // 0x181375bfa: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5944;

    // 0x181375c07: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5959;

    // 0x181375c2d: movdqu xmmword ptr [rcx + rsi], xmm1
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x181375c41: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x48;
    *(uint8_t*)0x7fff001feca6 = 0x7e;
    *(uint8_t*)0x7fff001feca5 = 0x74;
    *(uint8_t*)0x7fff001feca4 = 0xb8;
    *(uint8_t*)0x7fff001feca3 = 0xb8;
    *(uint8_t*)0x7fff001feca2 = 0xef;
    *(uint8_t*)0x7fff001feca1 = 0x3;
    *(uint64_t*)0x7fff001feca0 = v6043;

    // 0x181375c99: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5111;

    // 0x181375cc2: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x5f;
    *(uint8_t*)0x7fff001fecae = 0x41;
    *(uint8_t*)0x7fff001fecad = 0x44;
    *(uint8_t*)0x7fff001fecac = 0x7e;
    *(uint8_t*)0x7fff001fecab = 0xac;
    *(uint8_t*)0x7fff001fecaa = 0xe1;
    *(uint8_t*)0x7fff001feca9 = 0xcb;
    *(uint64_t*)0x7fff001feca8 = v6173;

    // 0x181375cdd: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v6216;

    // 0x181375ceb: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6243;

    // 0x181375d05: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6160;

    // 0x181375d14: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x181375d2c: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181375d54: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t497;

    // 0x181375d5f: and edi, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x181375d61: and edx, 0xdf823
    *(bytes<0>*)<sym> = t499;

    // 0x181375d67: add edx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x181375d69: lea r9d, [r15 + 0x1f4836]
    *(bytes<0>*)<sym> = t501;

    // 0x181375d70: and r9d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x181375d73: neg edx
    *(bytes<0>*)<sym> = t503;

    // 0x181375d75: lea r11d, [r15 + rdx]
    *(bytes<0>*)<sym> = t504;

    // 0x181375d79: add r11d, 0x1f4836
    *(bytes<0>*)<sym> = t505;

    // 0x181375d80: and r11d, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x181375d8c: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t507;
    *(uint8_t*)0x7fff001fec7e = t508;
    *(uint8_t*)0x7fff001fec7d = t509;
    *(uint8_t*)0x7fff001fec7c = t510;
    *(uint8_t*)0x7fff001fec7b = t511;
    *(uint8_t*)0x7fff001fec7a = t512;
    *(uint8_t*)0x7fff001fec79 = t513;
    *(uint64_t*)0x7fff001fec78 = v6410;

    // 0x181375d93: cmp edi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x181375d98: cmp r9d, edi
    *(bytes<0>*)<sym> = t515;

    // 0x181375d9b: lea eax, [rbx + r14]
    *(bytes<0>*)<sym> = t516;

    // 0x181375d9f: adc r14d, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x181375da7: lea edx, [rax + rdi]
    *(bytes<0>*)<sym> = t518;

    // 0x181375daa: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t519;
    *(uint8_t*)0x7fff001fec86 = t520;
    *(uint8_t*)0x7fff001fec85 = t521;
    *(uint8_t*)0x7fff001fec84 = t522;
    *(uint8_t*)0x7fff001fec83 = t523;
    *(uint8_t*)0x7fff001fec82 = t524;
    *(uint8_t*)0x7fff001fec81 = t525;
    *(uint64_t*)0x7fff001fec80 = v6534;

    // 0x181375db1: and edx, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x181375db3: lea r10d, [rax*2 + 0x7f46fa]
    *(bytes<0>*)<sym> = t527;

    // 0x181375dbb: and r10d, 0x26157c
    *(bytes<0>*)<sym> = t528;

    // 0x181375dc4: cmp r11d, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x181375dcb: add r14d, 0x32ae3b
    *(bytes<0>*)<sym> = t530;

    // 0x181375dd5: and r9d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x181375dd8: sub r14d, esi
    *(bytes<0>*)<sym> = t532;

    // 0x181375ddb: sub r14d, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x181375dde: and ecx, r14d
    *(bytes<0>*)<sym> = t534;

    // 0x181375def: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t535;

    // 0x181375df8: and r14d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x181375dfd: cmp edx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x181375e02: or ebx, r14d
    *(bytes<0>*)<sym> = t538;

    // 0x181375e07: shr eax, 0x15
    *(bytes<0>*)<sym> = t539;

    // 0x181375e0a: lea edi, [rbx + r15]
    *(bytes<0>*)<sym> = t540;

    // 0x181375e0e: lea eax, [rax + rdi*2]
    *(bytes<0>*)<sym> = t541;

    // 0x181375e11: add eax, 0x1536d0
    *(bytes<0>*)<sym> = t542;

    // 0x181375e16: and eax, 0xd9689
    *(bytes<0>*)<sym> = t543;

    // 0x181375e1d: cmp ecx, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x181375e24: or r10d, esi
    *(bytes<0>*)<sym> = t545;

    // 0x181375e27: neg r10d
    *(bytes<0>*)<sym> = t546;

    // 0x181375e2c: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t547;

    // 0x181375e36: and ecx, esi
    *(bytes<0>*)<sym> = t548;

    // 0x181375e38: or ecx, edi
    *(bytes<0>*)<sym> = t549;

    // 0x181375e3a: add ecx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x181375e3c: cmp r9d, edx
    *(bytes<0>*)<sym> = t551;

    // 0x181375e3f: lea eax, [rbx + r15 + 0xa9b68]
    *(bytes<0>*)<sym> = t552;

    // 0x181375e47: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t553;
    *(uint8_t*)0x7fff001fec96 = t554;
    *(uint8_t*)0x7fff001fec95 = t555;
    *(uint8_t*)0x7fff001fec94 = t556;
    *(uint8_t*)0x7fff001fec93 = t557;
    *(uint8_t*)0x7fff001fec92 = t558;
    *(uint8_t*)0x7fff001fec91 = t559;
    *(uint64_t*)0x7fff001fec90 = v6815;

    // 0x181375e4e: adc ebx, r15d
    *(bytes<0>*)<sym> = t560;

    // 0x181375e51: sub ebx, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x181375e53: add ebx, 0x166ac
    *(bytes<0>*)<sym> = t562;

    // 0x181375e6d: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = t563;
    *(uint8_t*)0x7fff001fec9e = t564;
    *(uint8_t*)0x7fff001fec9d = t565;
    *(uint8_t*)0x7fff001fec9c = t566;
    *(uint8_t*)0x7fff001fec9b = t567;
    *(uint8_t*)0x7fff001fec9a = t568;
    *(uint8_t*)0x7fff001fec99 = t569;
    *(uint64_t*)0x7fff001fec98 = v6871;

    // 0x181375ee0: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6983;

    // 0x181375fe2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe3c8432e40666377;

    // 0x181375ff2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7310;

    // 0x181376012: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7353;

    // 0x1813760a0: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7512;

    // 0x1813760ca: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t570;
    *(uint8_t*)0x7fff001fecd6 = t571;
    *(uint8_t*)0x7fff001fecd5 = t572;
    *(uint8_t*)0x7fff001fecd4 = t573;
    *(uint8_t*)0x7fff001fecd3 = t574;
    *(uint8_t*)0x7fff001fecd2 = t575;
    *(uint8_t*)0x7fff001fecd1 = t576;
    *(uint64_t*)0x7fff001fecd0 = v7562;

    // 0x1813760d4: mov r15d, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1813760d7: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t578;
    *(uint32_t*)0x7fff001fed50 = t577;

    // 0x18137611b: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t579;
    *(uint8_t*)0x7fff001fecde = t580;
    *(uint8_t*)0x7fff001fecdd = t581;
    *(uint8_t*)0x7fff001fecdc = t582;
    *(uint8_t*)0x7fff001fecdb = t583;
    *(uint8_t*)0x7fff001fecda = t584;
    *(uint8_t*)0x7fff001fecd9 = t585;
    *(uint64_t*)0x7fff001fecd8 = v7659;

    // 0x181376128: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7677;

    // 0x18137613f: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t586;
    *(uint8_t*)0x7fff001fecce = t587;
    *(uint8_t*)0x7fff001feccd = t588;
    *(uint8_t*)0x7fff001feccc = t589;
    *(uint8_t*)0x7fff001feccb = t590;
    *(uint8_t*)0x7fff001fecca = t591;
    *(uint8_t*)0x7fff001fecc9 = t592;
    *(uint64_t*)0x7fff001fecc8 = v7435;

    // 0x181376183: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t593;
    *(uint8_t*)0x7fff001fece6 = t594;
    *(uint8_t*)0x7fff001fece5 = t595;
    *(uint8_t*)0x7fff001fece4 = t596;
    *(uint8_t*)0x7fff001fece3 = t597;
    *(uint8_t*)0x7fff001fece2 = t598;
    *(uint8_t*)0x7fff001fece1 = t599;
    *(uint64_t*)0x7fff001fece0 = v7790;

    // 0x18137618d: mov r12d, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x181376190: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t601;
    *(uint32_t*)0x7fff001fed54 = t600;

    // 0x1813761c5: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t602;
    *(uint8_t*)0x7fff001fecb6 = t603;
    *(uint8_t*)0x7fff001fecb5 = t604;
    *(uint8_t*)0x7fff001fecb4 = t605;
    *(uint8_t*)0x7fff001fecb3 = t606;
    *(uint8_t*)0x7fff001fecb2 = t607;
    *(uint8_t*)0x7fff001fecb1 = t608;
    *(uint64_t*)0x7fff001fecb0 = v7871;

    // 0x1813761d2: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x2b;
    *(uint8_t*)0x7fff001fecee = 0x16;
    *(uint8_t*)0x7fff001feced = 0x12;
    *(uint8_t*)0x7fff001fecec = 0xe6;
    *(uint8_t*)0x7fff001feceb = 0x41;
    *(uint8_t*)0x7fff001fecea = 0x4a;
    *(uint8_t*)0x7fff001fece9 = 0x5;
    *(uint64_t*)0x7fff001fece8 = v7383;

    // 0x1813761df: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7544;

    // 0x181376256: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8047;

    // 0x181376282: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8100;

    // 0x181376297: cmp rbx, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x18137629e: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t610;
    *(uint8_t*)0x7fff001fee2f = t610;

    // 0x1813762dd: cmp rbx, rax
    *(bytes<0>*)<sym> = t611;

    // 0x1813762e6: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8215;

    // 0x181376321: mov qword ptr [r14 + rcx], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8274;

    // 0x18137632c: mov esi, r12d
    *(bytes<0>*)<sym> = t612;

    // 0x181376344: cmp rbx, rax
    *(bytes<0>*)<sym> = t613;

    // 0x18137634a: mov r14d, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x18137634d: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t614;

    // 0x18137637f: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t615;
    *(uint8_t*)0x7fff001fedae = t616;
    *(uint8_t*)0x7fff001fedad = t617;
    *(uint8_t*)0x7fff001fedac = t618;
    *(uint8_t*)0x7fff001fedab = t619;
    *(uint8_t*)0x7fff001fedaa = t620;
    *(uint8_t*)0x7fff001feda9 = t621;
    *(uint64_t*)0x7fff001feda8 = v8402;

    // 0x1813763cf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x28;
    *(uint8_t*)0x7fff001fee0e = 0x5f;
    *(uint8_t*)0x7fff001fee0d = 0xbd;
    *(uint8_t*)0x7fff001fee0c = 0x99;
    *(uint8_t*)0x7fff001fee0b = 0xc4;
    *(uint8_t*)0x7fff001fee0a = 0x28;
    *(uint8_t*)0x7fff001fee09 = 0xaa;
    *(uint64_t*)0x7fff001fee08 = v8505;

    // 0x1813763d8: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8524;

    // 0x181376452: shl edi, 0x10
    *(bytes<0>*)<sym> = t622;

    // 0x181376455: lea r11d, [rdi + rdx]
    *(bytes<0>*)<sym> = t623;

    // 0x181376459: and edi, edx
    *(bytes<0>*)<sym> = t624;

    // 0x18137645b: sub r11d, edi
    *(bytes<0>*)<sym> = t625;

    // 0x18137646c: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8503;

    // 0x181376470: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8696;

    // 0x18137647b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t626;
    *(uint8_t*)0x7fff001feda6 = t627;
    *(uint8_t*)0x7fff001feda5 = t628;
    *(uint8_t*)0x7fff001feda4 = t629;
    *(uint8_t*)0x7fff001feda3 = t630;
    *(uint8_t*)0x7fff001feda2 = t631;
    *(uint8_t*)0x7fff001feda1 = t632;
    *(uint64_t*)0x7fff001feda0 = v8729;

    // 0x18137649d: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t633;
    *(uint8_t*)0x7fff001fed96 = t634;
    *(uint8_t*)0x7fff001fed95 = t635;
    *(uint8_t*)0x7fff001fed94 = t636;
    *(uint8_t*)0x7fff001fed93 = t637;
    *(uint8_t*)0x7fff001fed92 = t638;
    *(uint8_t*)0x7fff001fed91 = t639;
    *(uint64_t*)0x7fff001fed90 = v8676;

    // 0x1813764a4: and edi, 0x1711b3
    *(bytes<0>*)<sym> = t640;

    // 0x1813764b0: cmp rax, rsi
    *(bytes<0>*)<sym> = t641;

    // 0x1813764b7: cmp rsi, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x1813764bd: adc ecx, 0
    *(bytes<0>*)<sym> = t643;

    // 0x1813764c0: lea esi, [r8 + rdi*2]
    *(bytes<0>*)<sym> = t644;

    // 0x1813764c4: sub ecx, esi
    *(bytes<0>*)<sym> = t645;

    // 0x1813764c6: add ecx, 0x11711b3
    *(bytes<0>*)<sym> = t646;

    // 0x18137651a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8961;

    // 0x181376574: and ecx, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x181376577: add ecx, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x181376579: lea r13d, [rsi + r11]
    *(bytes<0>*)<sym> = t649;

    // 0x181376580: sub r13d, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x181376591: and ecx, edx
    *(bytes<0>*)<sym> = t651;

    // 0x181376593: mov edi, r11d
    *(bytes<0>*)<sym> = t652;

    // 0x18137659b: and edi, edx
    *(bytes<0>*)<sym> = t653;

    // 0x18137659d: and eax, edx
    *(bytes<0>*)<sym> = t654;

    // 0x18137659f: and r13d, edx
    *(bytes<0>*)<sym> = t655;

    // 0x1813765b0: lea r14d, [r9 + r8]
    *(bytes<0>*)<sym> = t656;

    // 0x1813765b4: and r8d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1813765b9: cmp edi, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1813765c1: cmp r13d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x1813765c8: add r14d, edx
    *(bytes<0>*)<sym> = t660;

    // 0x1813765ce: sub r14d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x1813765d1: sub r14d, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x1813765ec: and edi, esi
    *(bytes<0>*)<sym> = t663;

    // 0x1813765f3: and ebx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1813765f5: and r10d, esi
    *(bytes<0>*)<sym> = t665;

    // 0x181376603: cmp r8d, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x18137660a: add r9d, edx
    *(bytes<0>*)<sym> = t667;

    // 0x18137660d: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t668;

    // 0x18137661e: cmp r10d, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x181376624: add ecx, r15d
    *(bytes<0>*)<sym> = t670;

    // 0x181376627: neg ecx
    *(bytes<0>*)<sym> = t671;

    // 0x181376629: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t672;

    // 0x181376643: movzx eax, al
    *(bytes<0>*)<sym> = t673;
    *(bytes<0>*)<sym> = t674;

    // 0x18137674a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t675;
    *(uint8_t*)0x7fff001fede6 = t676;
    *(uint8_t*)0x7fff001fede5 = t677;
    *(uint8_t*)0x7fff001fede4 = t678;
    *(uint8_t*)0x7fff001fede3 = t679;
    *(uint8_t*)0x7fff001fede2 = t680;
    *(uint8_t*)0x7fff001fede1 = t681;
    *(uint64_t*)0x7fff001fede0 = v9798;

    // 0x1813767cd: movzx ecx, cl
    *(bytes<0>*)<sym> = t682;
    *(bytes<0>*)<sym> = t683;

    // 0x1813767d3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t684;
    *(uint8_t*)0x7fff001fedee = t685;
    *(uint8_t*)0x7fff001feded = t686;
    *(uint8_t*)0x7fff001fedec = t687;
    *(uint8_t*)0x7fff001fedeb = t688;
    *(uint8_t*)0x7fff001fedea = t689;
    *(uint8_t*)0x7fff001fede9 = t690;
    *(uint64_t*)0x7fff001fede8 = v9966;

    // 0x181376842: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181376869: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181376877: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = 0x28;
    *(uint8_t*)0x7fff001fee46 = 0x5f;
    *(uint8_t*)0x7fff001fee45 = 0xbd;
    *(uint8_t*)0x7fff001fee44 = 0x99;
    *(uint8_t*)0x7fff001fee43 = 0xc4;
    *(uint8_t*)0x7fff001fee42 = 0x28;
    *(uint8_t*)0x7fff001fee41 = 0xaa;
    *(uint64_t*)0x7fff001fee40 = v10146;

    // 0x181376881: mov qword ptr [r9 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t691;
    *(uint8_t*)0x7fff001fee4e = t692;
    *(uint8_t*)0x7fff001fee4d = t693;
    *(uint8_t*)0x7fff001fee4c = t694;
    *(uint8_t*)0x7fff001fee4b = t695;
    *(uint8_t*)0x7fff001fee4a = t696;
    *(uint8_t*)0x7fff001fee49 = t697;
    *(uint64_t*)0x7fff001fee48 = v10159;

    // 0x181376889: mov qword ptr [r9 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10172;

    // 0x18137688d: mov qword ptr [r9 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t698;
    *(uint8_t*)0x7fff001feebe = t699;
    *(uint8_t*)0x7fff001feebd = t700;
    *(uint8_t*)0x7fff001feebc = t701;
    *(uint8_t*)0x7fff001feebb = t702;
    *(uint8_t*)0x7fff001feeba = t703;
    *(uint8_t*)0x7fff001feeb9 = t704;
    *(uint64_t*)0x7fff001feeb8 = v9640;

    // 0x181376895: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t705;
    *(uint8_t*)0x7fff001feec6 = t706;
    *(uint8_t*)0x7fff001feec5 = t707;
    *(uint8_t*)0x7fff001feec4 = t708;
    *(uint8_t*)0x7fff001feec3 = t709;
    *(uint8_t*)0x7fff001feec2 = t710;
    *(uint8_t*)0x7fff001feec1 = t711;
    *(uint64_t*)0x7fff001feec0 = v10196;

    // 0x18137689c: mov qword ptr [r9 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t712;
    *(uint8_t*)0x7fff001feee6 = t713;
    *(uint8_t*)0x7fff001feee5 = t714;
    *(uint8_t*)0x7fff001feee4 = t715;
    *(uint8_t*)0x7fff001feee3 = t716;
    *(uint8_t*)0x7fff001feee2 = t717;
    *(uint8_t*)0x7fff001feee1 = t718;
    *(uint64_t*)0x7fff001feee0 = v9924;

    // 0x1813768a3: mov qword ptr [r9 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t719;
    *(uint8_t*)0x7fff001feefe = t720;
    *(uint8_t*)0x7fff001feefd = t721;
    *(uint8_t*)0x7fff001feefc = t722;
    *(uint8_t*)0x7fff001feefb = t723;
    *(uint8_t*)0x7fff001feefa = t724;
    *(uint8_t*)0x7fff001feef9 = t725;
    *(uint64_t*)0x7fff001feef8 = v10000;

    // 0x1813768b0: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181376939: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18137696c: mov qword ptr [r10 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v10482;

    // 0x181376994: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t726;
    *(uint8_t*)0x7fff001fef36 = t727;
    *(uint8_t*)0x7fff001fef35 = t728;
    *(uint8_t*)0x7fff001fef34 = t729;
    *(uint8_t*)0x7fff001fef33 = t730;
    *(uint8_t*)0x7fff001fef32 = t731;
    *(uint8_t*)0x7fff001fef31 = t732;
    *(uint64_t*)0x7fff001fef30 = v10513;

    // 0x1813769be: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t733;
    *(uint8_t*)0x7fff001fef3e = t734;
    *(uint8_t*)0x7fff001fef3d = t735;
    *(uint8_t*)0x7fff001fef3c = t736;
    *(uint8_t*)0x7fff001fef3b = t737;
    *(uint8_t*)0x7fff001fef3a = t738;
    *(uint8_t*)0x7fff001fef39 = t739;
    *(uint64_t*)0x7fff001fef38 = v10548;

    // 0x1813769ef: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t740;
    *(uint8_t*)0x7fff001fef66 = t741;
    *(uint8_t*)0x7fff001fef65 = t742;
    *(uint8_t*)0x7fff001fef64 = t743;
    *(uint8_t*)0x7fff001fef63 = t744;
    *(uint8_t*)0x7fff001fef62 = t745;
    *(uint8_t*)0x7fff001fef61 = t746;
    *(uint64_t*)0x7fff001fef60 = v10602;

    // 0x181376a37: mov qword ptr [r10 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t747;
    *(uint8_t*)0x7fff001fef7e = t748;
    *(uint8_t*)0x7fff001fef7d = t749;
    *(uint8_t*)0x7fff001fef7c = t750;
    *(uint8_t*)0x7fff001fef7b = t751;
    *(uint8_t*)0x7fff001fef7a = t752;
    *(uint8_t*)0x7fff001fef79 = t753;
    *(uint64_t*)0x7fff001fef78 = v10678;

    // 0x181376ae9: mov qword ptr [r10 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v10865;

    // 0x181376af0: mov eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t577;

    // 0x181376b03: and edx, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t754;

    // 0x181376b76: mov ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t614;

    // 0x181376bac: mov qword ptr [r10 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v11155;

    // 0x181376bb3: mov qword ptr [r10 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v11147;

    // 0x181376c01: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11241;

    // 0x18040b5e9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x18040b5ee;

    // 0x18040b5f6: call 0x18016cbee
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x18040b5fb;

    // 0x18016cbee: push r15
    *(uint8_t*)0x7fff001feff7 = t755;
    *(uint8_t*)0x7fff001feff6 = t756;
    *(uint8_t*)0x7fff001feff5 = t757;
    *(uint8_t*)0x7fff001feff4 = t758;
    *(uint8_t*)0x7fff001feff3 = t759;
    *(uint8_t*)0x7fff001feff2 = t760;
    *(uint8_t*)0x7fff001feff1 = t761;
    *(uint64_t*)0x7fff001feff0 = v11454;

    // 0x18016cbf0: push r14
    *(uint8_t*)0x7fff001fefef = t762;
    *(uint8_t*)0x7fff001fefee = t763;
    *(uint8_t*)0x7fff001fefed = t764;
    *(uint8_t*)0x7fff001fefec = t765;
    *(uint8_t*)0x7fff001fefeb = t766;
    *(uint8_t*)0x7fff001fefea = t767;
    *(uint8_t*)0x7fff001fefe9 = t768;
    *(uint64_t*)0x7fff001fefe8 = v11458;

    // 0x18016cbf2: push r13
    *(uint8_t*)0x7fff001fefe7 = t769;
    *(uint8_t*)0x7fff001fefe6 = t770;
    *(uint8_t*)0x7fff001fefe5 = t771;
    *(uint8_t*)0x7fff001fefe4 = t772;
    *(uint8_t*)0x7fff001fefe3 = t773;
    *(uint8_t*)0x7fff001fefe2 = t774;
    *(uint8_t*)0x7fff001fefe1 = t775;
    *(uint64_t*)0x7fff001fefe0 = v11478;

    // 0x18016cbf4: push r12
    *(uint8_t*)0x7fff001fefdf = t776;
    *(uint8_t*)0x7fff001fefde = t777;
    *(uint8_t*)0x7fff001fefdd = t778;
    *(uint8_t*)0x7fff001fefdc = t779;
    *(uint8_t*)0x7fff001fefdb = t780;
    *(uint8_t*)0x7fff001fefda = t781;
    *(uint8_t*)0x7fff001fefd9 = t782;
    *(uint64_t*)0x7fff001fefd8 = v11468;

    // 0x18016cbf6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t783;
    *(uint8_t*)0x7fff001fefd6 = t784;
    *(uint8_t*)0x7fff001fefd5 = t785;
    *(uint8_t*)0x7fff001fefd4 = t786;
    *(uint8_t*)0x7fff001fefd3 = t787;
    *(uint8_t*)0x7fff001fefd2 = t788;
    *(uint8_t*)0x7fff001fefd1 = t789;
    *(uint64_t*)0x7fff001fefd0 = v11474;

    // 0x18016cbf7: push rdi
    *(uint8_t*)0x7fff001fefcf = t790;
    *(uint8_t*)0x7fff001fefce = t791;
    *(uint8_t*)0x7fff001fefcd = t792;
    *(uint8_t*)0x7fff001fefcc = t793;
    *(uint8_t*)0x7fff001fefcb = t794;
    *(uint8_t*)0x7fff001fefca = t795;
    *(uint8_t*)0x7fff001fefc9 = t796;
    *(uint64_t*)0x7fff001fefc8 = v11432;

    // 0x18016cbf8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t797;
    *(uint8_t*)0x7fff001fefc6 = t798;
    *(uint8_t*)0x7fff001fefc5 = t799;
    *(uint8_t*)0x7fff001fefc4 = t800;
    *(uint8_t*)0x7fff001fefc3 = t801;
    *(uint8_t*)0x7fff001fefc2 = t802;
    *(uint8_t*)0x7fff001fefc1 = t803;
    *(uint64_t*)0x7fff001fefc0 = v11488;

    // 0x18016cbf9: push rbx
    *(uint8_t*)0x7fff001fefbf = t804;
    *(uint8_t*)0x7fff001fefbe = t805;
    *(uint8_t*)0x7fff001fefbd = t806;
    *(uint8_t*)0x7fff001fefbc = t807;
    *(uint8_t*)0x7fff001fefbb = t808;
    *(uint8_t*)0x7fff001fefba = t809;
    *(uint8_t*)0x7fff001fefb9 = t810;
    *(uint64_t*)0x7fff001fefb8 = v11466;

    // 0x18016cc40: imul eax, r13d, 0x75
    *(bytes<0>*)<sym> = t811;

    // 0x18016cc46: mov ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x18016cc70: mov ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x18016cc78: mov ecx, r8d
    *(bytes<0>*)<sym> = t813;

    // 0x18016cca5: cmp rbp, r12
    *(bytes<0>*)<sym> = t814;

    // 0x18016ccac: cmp r10, rcx
    *(bytes<0>*)<sym> = t815;

    // 0x18016ccb9: mov ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x18016ccd6: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v11618;

    // 0x18016ccf9: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x16;
    *(uint8_t*)0x7fff001fef89 = 0xcc;
    *(uint64_t*)0x7fff001fef88 = 0x18016ccfc;

    // 0xaf612729f84614f1: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t823;
    *(uint8_t*)0xf5e955e1dd534b24 = t823;

    // 0xaf612729f84614f3: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t824;
    *(uint8_t*)0xf5e955e1dd534b24 = t824;

    // 0xaf612729f84614f5: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t825;
    *(uint8_t*)0xf5e955e1dd534b24 = t825;

    // 0xaf612729f84614f7: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t826;
    *(uint8_t*)0xf5e955e1dd534b24 = t826;

    // 0xaf612729f84614f9: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t827;
    *(uint8_t*)0xf5e955e1dd534b24 = t827;

    // 0xaf612729f84614fb: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t828;
    *(uint8_t*)0xf5e955e1dd534b24 = t828;

    // 0xaf612729f84614fd: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t829;
    *(uint8_t*)0xf5e955e1dd534b24 = t829;

    // 0xaf612729f84614ff: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t830;
    *(uint8_t*)0xf5e955e1dd534b24 = t830;

    // 0xaf612729f8461501: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t831;
    *(uint8_t*)0xf5e955e1dd534b24 = t831;

    // 0xaf612729f8461503: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t832;
    *(uint8_t*)0xf5e955e1dd534b24 = t832;

    // 0xaf612729f8461505: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t833;
    *(uint8_t*)0xf5e955e1dd534b24 = t833;

    // 0xaf612729f8461507: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t834;
    *(uint8_t*)0xf5e955e1dd534b24 = t834;

    // 0xaf612729f8461509: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t835;
    *(uint8_t*)0xf5e955e1dd534b24 = t835;

    // 0xaf612729f846150b: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t836;
    *(uint8_t*)0xf5e955e1dd534b24 = t836;

    // 0xaf612729f846150d: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t837;
    *(uint8_t*)0xf5e955e1dd534b24 = t837;

    // 0xaf612729f846150f: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t838;
    *(uint8_t*)0xf5e955e1dd534b24 = t838;

    // 0xaf612729f8461511: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t839;
    *(uint8_t*)0xf5e955e1dd534b24 = t839;

    // 0xaf612729f8461513: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t840;
    *(uint8_t*)0xf5e955e1dd534b24 = t840;

    // 0xaf612729f8461515: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t841;
    *(uint8_t*)0xf5e955e1dd534b24 = t841;

    // 0xaf612729f8461517: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t842;
    *(uint8_t*)0xf5e955e1dd534b24 = t842;

    // 0xaf612729f8461519: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t843;
    *(uint8_t*)0xf5e955e1dd534b24 = t843;

    // 0xaf612729f846151b: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t844;
    *(uint8_t*)0xf5e955e1dd534b24 = t844;

    // 0xaf612729f846151d: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t845;
    *(uint8_t*)0xf5e955e1dd534b24 = t845;

    // 0xaf612729f846151f: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t846;
    *(uint8_t*)0xf5e955e1dd534b24 = t846;

    // 0xaf612729f8461521: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t847;
    *(uint8_t*)0xf5e955e1dd534b24 = t847;

    // 0xaf612729f8461523: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t848;
    *(uint8_t*)0xf5e955e1dd534b24 = t848;

    // 0xaf612729f8461525: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t849;
    *(uint8_t*)0xf5e955e1dd534b24 = t849;

    // 0xaf612729f8461527: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t850;
    *(uint8_t*)0xf5e955e1dd534b24 = t850;

    // 0xaf612729f8461529: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t851;
    *(uint8_t*)0xf5e955e1dd534b24 = t851;

    // 0xaf612729f846152b: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t852;
    *(uint8_t*)0xf5e955e1dd534b24 = t852;

    // 0xaf612729f846152d: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t853;
    *(uint8_t*)0xf5e955e1dd534b24 = t853;

    // 0xaf612729f846152f: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t854;
    *(uint8_t*)0xf5e955e1dd534b24 = t854;

    // 0xaf612729f8461531: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t855;
    *(uint8_t*)0xf5e955e1dd534b24 = t855;

    // 0xaf612729f8461533: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t856;
    *(uint8_t*)0xf5e955e1dd534b24 = t856;

    // 0xaf612729f8461535: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t857;
    *(uint8_t*)0xf5e955e1dd534b24 = t857;

    // 0xaf612729f8461537: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t858;
    *(uint8_t*)0xf5e955e1dd534b24 = t858;

    // 0xaf612729f8461539: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t859;
    *(uint8_t*)0xf5e955e1dd534b24 = t859;

    // 0xaf612729f846153b: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t860;
    *(uint8_t*)0xf5e955e1dd534b24 = t860;

    // 0xaf612729f846153d: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t861;
    *(uint8_t*)0xf5e955e1dd534b24 = t861;

    // 0xaf612729f846153f: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t862;
    *(uint8_t*)0xf5e955e1dd534b24 = t862;

    // 0xaf612729f8461541: add byte ptr [rax], al
    *(uint8_t*)0xf5e955e1dd534b24 = t863;
    *(uint8_t*)0xf5e955e1dd534b24 = t863;
```
