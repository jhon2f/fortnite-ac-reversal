# Devirtualized pseudocode — chain driver_1404881f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404881f5` |
| seed | `0x95ed7ba72f08ae40` |
| insns_emulated | `4000` |
| expected_insns | `2482` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25128` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2292 |
| raw mem_writes | 5126 |
| stmts after lifting | 4660 |
| constant-only writes before fold | 2782 |
| constant-only writes after fold  | 2782 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 2032 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.00 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2512a
```

## CSE common sub-expressions

```
    t1 = (v6891 ^ v6887)
    t2 = (v6893 * v6887)
    t3 = (v6904 >> 0x3c)
    t4 = (v6930 >> 0x16)
    t5 = zext<?>(v6941)
    t6 = (v6934 >> (zext<64>(extract<7:0>(v6906)) & 0x3f))
    t7 = (v6944 ^ v6900)
    t8 = (v6951 * v6887)
    t9 = (v6964 ^ v6962)
   t10 = (v6966 * v6962)
   t11 = (v6977 >> 0x3c)
   t12 = (v6986 >> 0x16)
   t13 = zext<?>(v6997)
   t14 = (v6990 >> (zext<64>(extract<7:0>(v6979)) & 0x3f))
   t15 = (v7000 ^ v6973)
   t16 = (v7007 * v6962)
   t17 = (v6958 ^ v7014)
   t18 = concat(0x0, ((v7108 == 1) ? 0x1 : 0x0))
   t19 = (v7123 ^ v7119)
   t20 = (v7125 * v7119)
   t21 = (v7136 >> 0x3c)
   t22 = (v7145 >> 0x16)
   t23 = zext<?>(v7156)
   t24 = (v7149 >> (zext<64>(extract<7:0>(v7138)) & 0x3f))
   t25 = (v7159 ^ v7132)
   t26 = (v7166 * v7119)
   t27 = zext<?>(v7177)
   t28 = (v7173 ^ v7014)
   t29 = concat(0x0, ((v7209 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v7213)
   t31 = (v7225 ^ v7223)
   t32 = (v7229 * v7223)
   t33 = (v7240 >> 0x3c)
   t34 = (v7249 >> 0x16)
   t35 = zext<?>(v7260)
   t36 = (v7253 >> (zext<64>(extract<7:0>(v7242)) & 0x3f))
   t37 = (v7263 ^ v7236)
   t38 = (v7287 * v7223)
   t39 = (v7294 ^ v7014)
   t40 = concat(0x0, ((v7313 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v7328)
   t42 = (v7227 ^ v7356)
   t43 = (v7358 * v7356)
   t44 = (v7369 >> 0x3c)
   t45 = (v7378 >> 0x16)
   t46 = zext<?>(v7389)
   t47 = (v7382 >> (zext<64>(extract<7:0>(v7371)) & 0x3f))
   t48 = (v7392 ^ v7365)
   t49 = (v7399 * v7356)
   t50 = (v7406 ^ v7014)
   t51 = (v7462 + v7454)
   t52 = zext<?>(v7582)
   t53 = zext<?>(v7585)
   t54 = zext<?>(v7593)
   t55 = zext<?>(v7602)
   t56 = zext<?>(v7607)
   t57 = zext<?>(v7615)
   t58 = zext<?>(v7624)
   t59 = zext<?>(v7627)
   t60 = zext<?>(v7636)
   t61 = (v7646 >> 0x18)
   t62 = (v7655 >> 0x17)
   t63 = zext<?>(v7664)
   t64 = concat(0x0, ((v7681 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, (((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v7706)
   t67 = zext<?>(v7709)
   t68 = zext<?>(v7720)
   t69 = zext<?>(v7728)
   t70 = zext<?>(v7737)
   t71 = zext<?>(v7746)
   t72 = (v7738 << 0x18)
   t73 = (v7637 | v7754)
   t74 = zext<?>(v7768)
   t75 = (v7771 >> 0x30)
   t76 = (v7780 >> 0x2f)
   t77 = zext<?>(v7789)
   t78 = concat(0x0, ((v7806 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, ((v7826 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v7830)
   t81 = zext<?>(v7838)
   t82 = zext<?>(v7853)
   t83 = concat(0x0, ((v7860 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v7864)
   t85 = concat(0x0, (((~(v7881) & ~(v7885)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v7889)
   t87 = zext<?>(v7897)
   t88 = zext<?>(v7906)
   t89 = zext<?>(v7915)
   t90 = (v7761 & v7924)
   t91 = zext<?>(v7933)
   t92 = (v7934 << 0x30)
   t93 = (v7926 | v7942)
   t94 = (v8023 - v7949)
   t95 = -(v7949)
   t96 = (v8080 - v8076)
   t97 = (v8076 + v7949)
   t98 = (v8140 & v8021)
   t99 = (v8142 + v8142)
  t100 = (v8157 + v8021)
  t101 = (v8159 - v8149)
  t102 = (v8179 & v8177)
  t103 = (v8167 & v8177)
  t104 = (v8195 >> 0x28)
  t105 = (v8021 >> 0x27)
  t106 = zext<?>(v8211)
  t107 = zext<?>(v8227)
  t108 = (v8169 & v8177)
  t109 = zext<?>(v8251)
  t110 = zext<?>(v8260)
  t111 = (v8261 << 0x28)
  t112 = (v8269 | v8236)
  t113 = (v8276 - v8294)
  t114 = (v8338 - v7949)
  t115 = (v7949 + v8348)
  t116 = (v8025 - v8348)
  t117 = -(v8661)
  t118 = (v8661 & 0xffffffffffffff00)
  t119 = (v8719 | v8712)
  t120 = (v8728 * v8721)
  t121 = (v8735 + v8696)
  t122 = (v8696 + v8721)
  t123 = -(v8884)
  t124 = (v9109 * v9152)
  t125 = (v9327 - v9206)
  t126 = (v9383 - v9381)
  t127 = (v9418 - v9416)
  t128 = (v9428 + v9420)
  t129 = (v9463 - v9461)
  t130 = -(v9461)
  t131 = (v9461 + v9473)
  t132 = (v9479 - v9473)
  t133 = zext<?>(v9539)
  t134 = zext<?>(v9549)
  t135 = zext<?>(v9552)
  t136 = (v9831 + v7410)
  t137 = (v10458 & v10456)
  t138 = (v10441 >> 0x15)
  t139 = (v10514 & v10456)
  t140 = (v10855 >> 0x2a)
  t141 = zext<?>(v10864)
  t142 = zext<?>(v10900)
  t143 = zext<?>(v10903)
  t144 = zext<?>(v10919)
  t145 = (v11442 ^ v11440)
  t146 = (v11446 * v11440)
  t147 = (v11457 >> 0x3c)
  t148 = (v11485 >> 0x34)
  t149 = zext<?>(v11496)
  t150 = (v11489 >> (zext<64>(extract<7:0>(v11459)) & 0x3f))
  t151 = (v11499 ^ v11453)
  t152 = (v11529 * v11440)
  t153 = (v11542 ^ v11540)
  t154 = (v11546 * v11540)
  t155 = (v11557 >> 0x3c)
  t156 = (v11566 >> 0x34)
  t157 = zext<?>(v11577)
  t158 = (v11570 >> (zext<64>(extract<7:0>(v11559)) & 0x3f))
  t159 = (v11580 ^ v11553)
  t160 = (v11587 * v11540)
  t161 = (v11602 ^ v11600)
  t162 = (v11604 * v11600)
  t163 = (v11615 >> 0x3c)
  t164 = (v11624 >> 0x34)
  t165 = zext<?>(v11635)
  t166 = (v11628 >> (zext<64>(extract<7:0>(v11617)) & 0x3f))
  t167 = (v11638 ^ v11611)
  t168 = (v11645 * v11600)
  t169 = (v11598 ^ v11536)
  t170 = (v11674 + v11656)
  t171 = (v11652 ^ v11536)
  t172 = concat(0x0, ((v11699 == 1) ? 0x1 : 0x0))
  t173 = (v11709 ^ v11707)
  t174 = (v11724 * v11707)
  t175 = (v11735 >> 0x3c)
  t176 = (v11744 >> 0x34)
  t177 = zext<?>(v11755)
  t178 = (v11748 >> (zext<64>(extract<7:0>(v11737)) & 0x3f))
  t179 = (v11758 ^ v11731)
  t180 = (v11765 * v11707)
  t181 = (v11772 ^ v11536)
  t182 = concat(0x0, ((v11798 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v11802)
  t184 = (v11814 ^ v11812)
  t185 = (v11816 * v11812)
  t186 = (v11827 >> 0x3c)
  t187 = (v11836 >> 0x34)
  t188 = zext<?>(v11847)
  t189 = (v11840 >> (zext<64>(extract<7:0>(v11829)) & 0x3f))
  t190 = (v11850 ^ v11823)
  t191 = (v11857 * v11812)
  t192 = (v11864 ^ v11536)
  t193 = concat(extract<63:8>(v11875), (((v11798 == 1) ? 0x1 : 0x0) & ((v11699 == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, ((v11892 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v12046)
  t196 = zext<?>(v12049)
  t197 = (v12050 * v11676)
  t198 = (v12231 - v12057)
  t199 = (v12233 + 0xb3a44)
  t200 = (v12249 + v12057)
  t201 = (v12628 - v12620)
  t202 = (v12638 + v12630)
  t203 = (v12652 ^ v12648)
  t204 = (v12654 * v12648)
  t205 = (v12665 >> 0x3c)
  t206 = (v12691 >> 0x24)
  t207 = zext<?>(v12702)
  t208 = (v12695 >> (zext<64>(extract<7:0>(v12667)) & 0x3f))
  t209 = (v12705 ^ v12661)
  t210 = (v12724 * v12648)
  t211 = (v12737 ^ v12735)
  t212 = (v12741 * v12735)
  t213 = (v12752 >> 0x3c)
  t214 = (v12761 >> 0x24)
  t215 = zext<?>(v12772)
  t216 = (v12765 >> (zext<64>(extract<7:0>(v12754)) & 0x3f))
  t217 = (v12775 ^ v12748)
  t218 = (v12782 * v12735)
  t219 = (v12804 - v12716)
  t220 = (v12731 ^ v12789)
  t221 = concat(0x0, ((v12855 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v12859)
  t223 = (v12873 ^ v12869)
  t224 = (v12875 * v12869)
  t225 = (v12886 >> 0x3c)
  t226 = (v12895 >> 0x24)
  t227 = zext<?>(v12906)
  t228 = (v12899 >> (zext<64>(extract<7:0>(v12888)) & 0x3f))
  t229 = (v12909 ^ v12882)
  t230 = (v12916 * v12869)
  t231 = (v12923 ^ v12789)
  t232 = concat(0x0, ((v12956 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v12960)
  t234 = (v12972 ^ v12970)
  t235 = (v12976 * v12970)
  t236 = (v12987 >> 0x3c)
  t237 = (v12996 >> 0x24)
  t238 = zext<?>(v13007)
  t239 = (v13000 >> (zext<64>(extract<7:0>(v12989)) & 0x3f))
  t240 = (v13010 ^ v12983)
  t241 = (v13051 * v12970)
  t242 = (v13058 ^ v12789)
  t243 = concat(0x0, ((v13077 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v13092)
  t245 = (v13120 ^ v13118)
  t246 = (v13122 * v13118)
  t247 = (v13133 >> 0x3c)
  t248 = (v13142 >> 0x24)
  t249 = zext<?>(v13153)
  t250 = (v13146 >> (zext<64>(extract<7:0>(v13135)) & 0x3f))
  t251 = (v13156 ^ v13129)
  t252 = (v13163 * v13118)
  t253 = (v13170 ^ v12789)
  t254 = (v13192 - v12716)
  t255 = (v13223 + v13215)
  t256 = (v13379 - v13371)
  t257 = (v13710 - v12716)
  t258 = (v13744 + v13736)
  t259 = (v13371 + v11894)
  t260 = (v13770 + v13762)
  t261 = (v13990 - v13992)
  t262 = (v14197 - v13904)
  t263 = (v14212 + v14204)
  t264 = zext<?>(v14248)
  t265 = zext<?>(v14256)
  t266 = zext<?>(v14282)
  t267 = (v14317 >> 0x1e)
  t268 = zext<?>(v14328)
  t269 = zext<?>(v14331)
  t270 = concat(0x0, (((~(v14348) & ~(v14352)) == 1) ? 0x1 : 0x0))
  t271 = concat(0x0, (((~(v14365) & ~(v14369)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v14373)
  t273 = zext<?>(v14384)
  t274 = zext<?>(v14392)
  t275 = zext<?>(v14401)
  t276 = zext<?>(v14410)
  t277 = (v14402 << 0x1e)
  t278 = (v14432 >> 0x3c)
  t279 = concat(0x0, extract<7:0>(v14434))
  t280 = concat(extract<63:8>(v14319), (((~(v14459) & ~(v14463)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v14467)
  t282 = concat(extract<63:8>(v14468), ((v14481 == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, ((((~(v14348) & ~(v14352)) == 1) ? 0x1 : 0x0) & ((v14481 == 1) ? 0x1 : 0x0)))
  t284 = concat(0x0, (((((~(v14348) & ~(v14352)) == 1) ? 0x1 : 0x0) & ((v14481 == 1) ? 0x1 : 0x0)) | (((~(v14459) & ~(v14463)) == 1) ? 0x1 : 0x0)))
  t285 = concat(extract<63:8>(v14385), (((~(v14501) & ~(v14505)) == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v14574)
  t287 = zext<?>(v14583)
  t288 = concat(extract<63:8>(v14234), ((v14597 == 1) ? 0x1 : 0x0))
  t289 = concat(0x0, (extract<7:0>(v14434) + (((((~(v14348) & ~(v14352)) == 1) ? 0x1 : 0x0) & ((v14481 == 1) ? 0x1 : 0x0)) | (((~(v14459) & ~(v14463)) == 1) ? 0x1 : 0x0))))
  t290 = concat(0x0, ((((~(v14365) & ~(v14369)) == 1) ? 0x1 : 0x0) & ((v14597 == 1) ? 0x1 : 0x0)))
  t291 = concat(0x0, (((((~(v14365) & ~(v14369)) == 1) ? 0x1 : 0x0) & ((v14597 == 1) ? 0x1 : 0x0)) | (((~(v14501) & ~(v14505)) == 1) ? 0x1 : 0x0)))
  t292 = concat(0x0, ((((((~(v14365) & ~(v14369)) == 1) ? 0x1 : 0x0) & ((v14597 == 1) ? 0x1 : 0x0)) | (((~(v14501) & ~(v14505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14434)))
  t293 = concat(0x0, ((extract<7:0>(v14434) + (((((~(v14348) & ~(v14352)) == 1) ? 0x1 : 0x0) & ((v14481 == 1) ? 0x1 : 0x0)) | (((~(v14459) & ~(v14463)) == 1) ? 0x1 : 0x0))) - ((((((~(v14365) & ~(v14369)) == 1) ? 0x1 : 0x0) & ((v14597 == 1) ? 0x1 : 0x0)) | (((~(v14501) & ~(v14505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14434))))
  t294 = (v14647 & v14425)
  t295 = zext<?>(v14657)
  t296 = (v14658 << 0x3c)
  t297 = (v14649 | v14660)
  t298 = (v14674 - v14667)
  t299 = (v14950 * v11959)
  t300 = (v14973 - v14667)
  t301 = (v15045 + v11656)
  t302 = zext<?>(v15061)
  t303 = concat(extract<63:8>(v15062), (((v11892 == 1) ? 0x1 : 0x0) & ((v11699 == 1) ? 0x1 : 0x0)))
  t304 = zext<?>(v15072)
  t305 = zext<?>(v15075)
  t306 = zext<?>(v15078)
  t307 = zext<?>(v15145)
  t308 = zext<?>(v15155)
  t309 = zext<?>(v15158)
  t310 = (v15182 + v13174)
  t311 = zext<?>(v15271)
  t312 = zext<?>(v15274)
  t313 = zext<?>(v15283)
  t314 = zext<?>(v15288)
  t315 = zext<?>(v15299)
  t316 = zext<?>(v15312)
  t317 = zext<?>(v15315)
  t318 = zext<?>(v15331)
  t319 = zext<?>(v15386)
  t320 = (v15053 >> 0x20)
  t321 = zext<?>(v15430)
  t322 = zext<?>(v15439)
  t323 = zext<?>(v15444)
  t324 = zext<?>(v15460)
  t325 = (v15190 >> 0x20)
  t326 = zext<?>(v15480)
  t327 = zext<?>(v15523)
  t328 = (v15690 + v13825)
  t329 = (v15872 * v15870)
  t330 = (v15878 >> 0x20)
  t331 = (v15887 >> 0x3c)
  t332 = (v15880 >> (zext<64>(extract<7:0>(v15889)) & 0x3f))
  t333 = (v15896 ^ v15874)
  t334 = (v15905 * v15870)
  t335 = (v15912 ^ v15866)
  t336 = (v15937 * v15916)
  t337 = -(v15939)
  t338 = (v15955 * v15916)
  t339 = (v15961 ^ v15866)
  t340 = (v15963 ^ v15957)
  t341 = (v15977 * v15916)
  t342 = (v15983 - v15979)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v3608)
  t428 = extract<55:48>(v3608)
  t429 = extract<47:40>(v3608)
  t430 = extract<39:32>(v3608)
  t431 = extract<31:24>(v3608)
  t432 = extract<23:16>(v3608)
  t433 = extract<15:8>(v3608)
  t434 = extract<63:56>(v3621)
  t435 = extract<55:48>(v3621)
  t436 = extract<47:40>(v3621)
  t437 = extract<39:32>(v3621)
  t438 = extract<31:24>(v3621)
  t439 = extract<23:16>(v3621)
  t440 = extract<15:8>(v3621)
  t441 = extract<63:56>(v3634)
  t442 = extract<55:48>(v3634)
  t443 = extract<47:40>(v3634)
  t444 = extract<39:32>(v3634)
  t445 = extract<31:24>(v3634)
  t446 = extract<23:16>(v3634)
  t447 = extract<15:8>(v3634)
  t448 = extract<63:56>(v3647)
  t449 = extract<55:48>(v3647)
  t450 = extract<47:40>(v3647)
  t451 = extract<39:32>(v3647)
  t452 = extract<31:24>(v3647)
  t453 = extract<23:16>(v3647)
  t454 = extract<15:8>(v3647)
  t455 = extract<63:56>(v3660)
  t456 = extract<55:48>(v3660)
  t457 = extract<47:40>(v3660)
  t458 = extract<39:32>(v3660)
  t459 = extract<31:24>(v3660)
  t460 = extract<23:16>(v3660)
  t461 = extract<15:8>(v3660)
  t462 = extract<63:56>(v3673)
  t463 = extract<55:48>(v3673)
  t464 = extract<47:40>(v3673)
  t465 = extract<39:32>(v3673)
  t466 = extract<31:24>(v3673)
  t467 = extract<23:16>(v3673)
  t468 = extract<15:8>(v3673)
  t469 = extract<63:56>(v3686)
  t470 = extract<55:48>(v3686)
  t471 = extract<47:40>(v3686)
  t472 = extract<39:32>(v3686)
  t473 = extract<31:24>(v3686)
  t474 = extract<23:16>(v3686)
  t475 = extract<15:8>(v3686)
  t476 = extract<63:56>(v3699)
  t477 = extract<55:48>(v3699)
  t478 = extract<47:40>(v3699)
  t479 = extract<39:32>(v3699)
  t480 = extract<31:24>(v3699)
  t481 = extract<23:16>(v3699)
  t482 = extract<15:8>(v3699)
  t483 = extract<63:56>(v3712)
  t484 = extract<55:48>(v3712)
  t485 = extract<47:40>(v3712)
  t486 = extract<39:32>(v3712)
  t487 = extract<31:24>(v3712)
  t488 = extract<23:16>(v3712)
  t489 = extract<15:8>(v3712)
  t490 = extract<63:56>(v3725)
  t491 = extract<55:48>(v3725)
  t492 = extract<47:40>(v3725)
  t493 = extract<39:32>(v3725)
  t494 = extract<31:24>(v3725)
  t495 = extract<23:16>(v3725)
  t496 = extract<15:8>(v3725)
  t497 = extract<31:0>(v6906)
  t498 = extract<31:0>(v6979)
  t499 = (v7086 - v7093)
  t500 = extract<31:0>(v7110)
  t501 = extract<31:0>(v7138)
  t502 = (v7187 - v7194)
  t503 = extract<31:0>(v7211)
  t504 = ((v7209 == 1) ? 0x1 : 0x0)
  t505 = extract<31:0>(v7242)
  t506 = (v7298 - v7305)
  t507 = extract<31:0>(v7317)
  t508 = (v7213 & extract<31:0>(v7317))
  t509 = extract<31:0>(v7371)
  t510 = extract<63:56>(v7410)
  t511 = extract<55:48>(v7410)
  t512 = extract<47:40>(v7410)
  t513 = extract<39:32>(v7410)
  t514 = extract<31:24>(v7410)
  t515 = extract<23:16>(v7410)
  t516 = extract<15:8>(v7410)
  t517 = extract<31:0>(v7580)
  t518 = (v7582 & 0xd10b5)
  t519 = (v7585 + v7585)
  t520 = extract<31:0>((0xffffffffff8d10b5 + v7580))
  t521 = (v7602 & 0xffffff)
  t522 = -(v7593)
  t523 = extract<31:0>((v7580 + v7616))
  t524 = (v7624 + 0xff8d10b5)
  t525 = (v7627 & 0xffffff)
  t526 = (extract<31:0>(v7657) & 0x1c5b17)
  t527 = (v7607 - 0x8d10b5)
  t528 = (v7636 - v7607)
  t529 = extract<31:0>((v7687 + v7648))
  t530 = (v7706 + 0xff8e2d8b)
  t531 = (v7709 & 0xffffff)
  t532 = (v7709 - v7664)
  t533 = (v7728 - extract<31:0>(v7704))
  t534 = (0xffffff & v7737)
  t535 = (extract<31:0>(v7782) & 0x19ead)
  t536 = (v7720 - 0x8e2d8b)
  t537 = (v7768 & 0xffffff)
  t538 = (extract<31:0>(v7828) & extract<31:0>(v7687))
  t539 = (v7830 | extract<31:0>(v7812))
  t540 = (v7664 + extract<31:0>(v7704))
  t541 = (extract<31:0>(v7862) & extract<31:0>(v7704))
  t542 = (v7746 - v7720)
  t543 = (extract<31:0>(v7887) | v7864)
  t544 = (v7889 + v7789)
  t545 = (v7838 + extract<31:0>(v7773))
  t546 = (v7906 - v7897)
  t547 = (v7915 + 0xffffcf56)
  t548 = extract<63:56>(v8108)
  t549 = extract<55:48>(v8108)
  t550 = extract<47:40>(v8108)
  t551 = extract<39:32>(v8108)
  t552 = extract<31:24>(v8108)
  t553 = extract<23:16>(v8108)
  t554 = extract<15:8>(v8108)
  t555 = (extract<31:0>(v8204) & 0x70cd01)
  t556 = (v8188 - v8181)
  t557 = (extract<31:0>(v8197) + zext<?>(v8221))
  t558 = (v8188 - v8236)
  t559 = (v8227 - (v8211 + zext<?>(v8245)))
  t560 = (v8251 + 0x386680)
  t561 = extract<63:56>(v8276)
  t562 = extract<55:48>(v8276)
  t563 = extract<47:40>(v8276)
  t564 = extract<39:32>(v8276)
  t565 = extract<31:24>(v8276)
  t566 = extract<23:16>(v8276)
  t567 = extract<15:8>(v8276)
  t568 = extract<63:56>(v8319)
  t569 = extract<55:48>(v8319)
  t570 = extract<47:40>(v8319)
  t571 = extract<39:32>(v8319)
  t572 = extract<31:24>(v8319)
  t573 = extract<23:16>(v8319)
  t574 = extract<15:8>(v8319)
  t575 = extract<63:56>(v8372)
  t576 = extract<55:48>(v8372)
  t577 = extract<47:40>(v8372)
  t578 = extract<39:32>(v8372)
  t579 = extract<31:24>(v8372)
  t580 = extract<23:16>(v8372)
  t581 = extract<15:8>(v8372)
  t582 = extract<63:56>(v8809)
  t583 = extract<55:48>(v8809)
  t584 = extract<47:40>(v8809)
  t585 = extract<39:32>(v8809)
  t586 = extract<31:24>(v8809)
  t587 = extract<23:16>(v8809)
  t588 = extract<15:8>(v8809)
  t589 = extract<63:56>(v8906)
  t590 = extract<55:48>(v8906)
  t591 = extract<47:40>(v8906)
  t592 = extract<39:32>(v8906)
  t593 = extract<31:24>(v8906)
  t594 = extract<23:16>(v8906)
  t595 = extract<15:8>(v8906)
  t596 = extract<63:56>(v9362)
  t597 = extract<55:48>(v9362)
  t598 = extract<47:40>(v9362)
  t599 = extract<39:32>(v9362)
  t600 = extract<31:24>(v9362)
  t601 = extract<23:16>(v9362)
  t602 = extract<15:8>(v9362)
  t603 = extract<63:56>(v9397)
  t604 = extract<55:48>(v9397)
  t605 = extract<47:40>(v9397)
  t606 = extract<39:32>(v9397)
  t607 = extract<31:24>(v9397)
  t608 = extract<23:16>(v9397)
  t609 = extract<15:8>(v9397)
  t610 = extract<63:56>(v9442)
  t611 = extract<55:48>(v9442)
  t612 = extract<47:40>(v9442)
  t613 = extract<39:32>(v9442)
  t614 = extract<31:24>(v9442)
  t615 = extract<23:16>(v9442)
  t616 = extract<15:8>(v9442)
  t617 = extract<63:56>(v9507)
  t618 = extract<55:48>(v9507)
  t619 = extract<47:40>(v9507)
  t620 = extract<39:32>(v9507)
  t621 = extract<31:24>(v9507)
  t622 = extract<23:16>(v9507)
  t623 = extract<15:8>(v9507)
  t624 = (v9549 & extract<31:0>(v7317))
  t625 = extract<63:56>(v9839)
  t626 = extract<55:48>(v9839)
  t627 = extract<47:40>(v9839)
  t628 = extract<39:32>(v9839)
  t629 = extract<31:24>(v9839)
  t630 = extract<23:16>(v9839)
  t631 = extract<15:8>(v9839)
  t632 = extract<63:56>(v9976)
  t633 = extract<55:48>(v9976)
  t634 = extract<47:40>(v9976)
  t635 = extract<39:32>(v9976)
  t636 = extract<31:24>(v9976)
  t637 = extract<23:16>(v9976)
  t638 = extract<15:8>(v9976)
  t639 = extract<63:56>(v10441)
  t640 = extract<55:48>(v10441)
  t641 = extract<47:40>(v10441)
  t642 = extract<39:32>(v10441)
  t643 = extract<31:24>(v10441)
  t644 = extract<23:16>(v10441)
  t645 = extract<15:8>(v10441)
  t646 = (0x1fffff & extract<31:0>(v10857))
  t647 = extract<31:0>(v10857)
  t648 = (v10900 >> 0x15)
  t649 = extract<31:0>(v10521)
  t650 = extract<31:0>(v11459)
  t651 = extract<31:0>(v11559)
  t652 = extract<31:0>(v11617)
  t653 = extract<63:56>(v11656)
  t654 = extract<55:48>(v11656)
  t655 = extract<47:40>(v11656)
  t656 = extract<39:32>(v11656)
  t657 = extract<31:24>(v11656)
  t658 = extract<23:16>(v11656)
  t659 = extract<15:8>(v11656)
  t660 = (v11684 - v11691)
  t661 = ((v11699 == 1) ? 0x1 : 0x0)
  t662 = extract<63:56>(v11544)
  t663 = extract<55:48>(v11544)
  t664 = extract<47:40>(v11544)
  t665 = extract<39:32>(v11544)
  t666 = extract<31:24>(v11544)
  t667 = extract<23:16>(v11544)
  t668 = extract<15:8>(v11544)
  t669 = extract<31:0>(v11737)
  t670 = (v11776 - v11783)
  t671 = extract<31:0>(v11800)
  t672 = extract<31:0>(v11829)
  t673 = (v11868 - v11884)
  t674 = extract<63:56>(v11907)
  t675 = extract<55:48>(v11907)
  t676 = extract<47:40>(v11907)
  t677 = extract<39:32>(v11907)
  t678 = extract<31:24>(v11907)
  t679 = extract<23:16>(v11907)
  t680 = extract<15:8>(v11907)
  t681 = extract<63:56>(v11920)
  t682 = extract<55:48>(v11920)
  t683 = extract<47:40>(v11920)
  t684 = extract<39:32>(v11920)
  t685 = extract<31:24>(v11920)
  t686 = extract<23:16>(v11920)
  t687 = extract<15:8>(v11920)
  t688 = extract<63:56>(v11933)
  t689 = extract<55:48>(v11933)
  t690 = extract<47:40>(v11933)
  t691 = extract<39:32>(v11933)
  t692 = extract<31:24>(v11933)
  t693 = extract<23:16>(v11933)
  t694 = extract<15:8>(v11933)
  t695 = extract<63:56>(v11946)
  t696 = extract<55:48>(v11946)
  t697 = extract<47:40>(v11946)
  t698 = extract<39:32>(v11946)
  t699 = extract<31:24>(v11946)
  t700 = extract<23:16>(v11946)
  t701 = extract<15:8>(v11946)
  t702 = extract<63:56>(v11959)
  t703 = extract<55:48>(v11959)
  t704 = extract<47:40>(v11959)
  t705 = extract<39:32>(v11959)
  t706 = extract<31:24>(v11959)
  t707 = extract<23:16>(v11959)
  t708 = extract<15:8>(v11959)
  t709 = extract<63:56>(v11972)
  t710 = extract<55:48>(v11972)
  t711 = extract<47:40>(v11972)
  t712 = extract<39:32>(v11972)
  t713 = extract<31:24>(v11972)
  t714 = extract<23:16>(v11972)
  t715 = extract<15:8>(v11972)
  t716 = extract<63:56>(v11985)
  t717 = extract<55:48>(v11985)
  t718 = extract<47:40>(v11985)
  t719 = extract<39:32>(v11985)
  t720 = extract<31:24>(v11985)
  t721 = extract<23:16>(v11985)
  t722 = extract<15:8>(v11985)
  t723 = extract<63:56>(v11998)
  t724 = extract<55:48>(v11998)
  t725 = extract<47:40>(v11998)
  t726 = extract<39:32>(v11998)
  t727 = extract<31:24>(v11998)
  t728 = extract<23:16>(v11998)
  t729 = extract<15:8>(v11998)
  t730 = ((v11892 == 1) ? 0x1 : 0x0)
  t731 = extract<31:0>(v12036)
  t732 = (((v11798 == 1) ? 0x1 : 0x0) & ((v11699 == 1) ? 0x1 : 0x0))
  t733 = zext<?>(v12045)
  t734 = (v12046 & extract<31:0>(v12036))
  t735 = extract<31:0>(v12667)
  t736 = extract<31:0>(v12754)
  t737 = (v12833 - v12840)
  t738 = extract<31:0>(v12857)
  t739 = extract<31:0>(v12888)
  t740 = (v12934 - v12941)
  t741 = extract<31:0>(v12958)
  t742 = extract<31:0>(v12989)
  t743 = (v13062 - v13069)
  t744 = ((v13077 == 1) ? 0x1 : 0x0)
  t745 = extract<31:0>(v13081)
  t746 = (v12960 & extract<31:0>(v13081))
  t747 = extract<31:0>(v13135)
  t748 = extract<63:56>(v13174)
  t749 = extract<55:48>(v13174)
  t750 = extract<47:40>(v13174)
  t751 = extract<39:32>(v13174)
  t752 = extract<31:24>(v13174)
  t753 = extract<23:16>(v13174)
  t754 = extract<15:8>(v13174)
  t755 = extract<63:56>(v13825)
  t756 = extract<55:48>(v13825)
  t757 = extract<47:40>(v13825)
  t758 = extract<39:32>(v13825)
  t759 = extract<31:24>(v13825)
  t760 = extract<23:16>(v13825)
  t761 = extract<15:8>(v13825)
  t762 = extract<63:56>(v14047)
  t763 = extract<55:48>(v14047)
  t764 = extract<47:40>(v14047)
  t765 = extract<39:32>(v14047)
  t766 = extract<31:24>(v14047)
  t767 = extract<23:16>(v14047)
  t768 = extract<15:8>(v14047)
  t769 = extract<31:0>(v14246)
  t770 = (v14256 & 0x3fffffff)
  t771 = extract<31:0>(v14321)
  t772 = -(v14282)
  t773 = (v14328 + extract<31:0>(v14354))
  t774 = (v14373 & 0x3fffffff)
  t775 = (v14373 - v14331)
  t776 = (v14392 - extract<31:0>(v14371))
  t777 = (0x3fffffff & v14401)
  t778 = -(v14384)
  t779 = (extract<31:0>(v14321) + extract<31:0>(v14354))
  t780 = (v14467 & 0x3fffffff)
  t781 = (v14410 - v14384)
  t782 = extract<63:56>(v14509)
  t783 = extract<55:48>(v14509)
  t784 = extract<47:40>(v14509)
  t785 = extract<39:32>(v14509)
  t786 = extract<31:24>(v14509)
  t787 = extract<23:16>(v14509)
  t788 = extract<15:8>(v14509)
  t789 = extract<63:56>(v14535)
  t790 = extract<55:48>(v14535)
  t791 = extract<47:40>(v14535)
  t792 = extract<39:32>(v14535)
  t793 = extract<31:24>(v14535)
  t794 = extract<23:16>(v14535)
  t795 = extract<15:8>(v14535)
  t796 = extract<63:56>(v14234)
  t797 = extract<55:48>(v14234)
  t798 = extract<47:40>(v14234)
  t799 = extract<39:32>(v14234)
  t800 = extract<31:24>(v14234)
  t801 = extract<23:16>(v14234)
  t802 = extract<15:8>(v14234)
  t803 = (v14331 + extract<31:0>(v14371))
  t804 = -(v14574)
  t805 = (v14583 & 0x3fffffff)
  t806 = ((extract<7:0>(v14434) + (((((~(v14348) & ~(v14352)) == 1) ? 0x1 : 0x0) & ((v14481 == 1) ? 0x1 : 0x0)) | (((~(v14459) & ~(v14463)) == 1) ? 0x1 : 0x0))) - ((((((~(v14365) & ~(v14369)) == 1) ? 0x1 : 0x0) & ((v14597 == 1) ? 0x1 : 0x0)) | (((~(v14501) & ~(v14505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14434)))
  t807 = zext<?>(v14656)
  t808 = extract<63:56>(v14688)
  t809 = extract<55:48>(v14688)
  t810 = extract<47:40>(v14688)
  t811 = extract<39:32>(v14688)
  t812 = extract<31:24>(v14688)
  t813 = extract<23:16>(v14688)
  t814 = extract<15:8>(v14688)
  t815 = extract<63:56>(v14958)
  t816 = extract<55:48>(v14958)
  t817 = extract<47:40>(v14958)
  t818 = extract<39:32>(v14958)
  t819 = extract<31:24>(v14958)
  t820 = extract<23:16>(v14958)
  t821 = extract<15:8>(v14958)
  t822 = extract<63:56>(v14987)
  t823 = extract<55:48>(v14987)
  t824 = extract<47:40>(v14987)
  t825 = extract<39:32>(v14987)
  t826 = extract<31:24>(v14987)
  t827 = extract<23:16>(v14987)
  t828 = extract<15:8>(v14987)
  t829 = (((v11892 == 1) ? 0x1 : 0x0) & ((v11699 == 1) ? 0x1 : 0x0))
  t830 = zext<?>(v15071)
  t831 = (v15075 & v15072)
  t832 = extract<31:24>(v15078)
  t833 = extract<23:16>(v15078)
  t834 = extract<15:8>(v15078)
  t835 = (v15155 & extract<31:0>(v12958))
  t836 = extract<31:0>(v15053)
  t837 = (v15271 - 0x48741c93)
  t838 = (v15274 * v15078)
  t839 = (v15283 + 0x48741c93)
  t840 = (0x83c6636 - v15288)
  t841 = extract<31:0>(v15190)
  t842 = (v15312 - v15288)
  t843 = (0x94e9c054 - v15288)
  t844 = (v15331 + 0x1d76122c)
  t845 = extract<31:24>(v15288)
  t846 = extract<23:16>(v15288)
  t847 = extract<15:8>(v15288)
  t848 = (extract<31:0>(v15423) - 0x3a875f53)
  t849 = (v15430 * v15078)
  t850 = (v15439 + 0x3a875f53)
  t851 = (0x20c278bf - v15444)
  t852 = (extract<31:0>(v15473) - v15444)
  t853 = (0x6a935db8 - v15444)
  t854 = extract<31:24>(v15444)
  t855 = extract<23:16>(v15444)
  t856 = extract<15:8>(v15444)
  t857 = extract<7:0>(v15444)
  t858 = extract<63:56>(v15752)
  t859 = extract<55:48>(v15752)
  t860 = extract<47:40>(v15752)
  t861 = extract<39:32>(v15752)
  t862 = extract<31:24>(v15752)
  t863 = extract<23:16>(v15752)
  t864 = extract<15:8>(v15752)
  t865 = extract<63:56>(v15784)
  t866 = extract<55:48>(v15784)
  t867 = extract<47:40>(v15784)
  t868 = extract<31:24>(v15784)
  t869 = extract<23:16>(v15784)
  t870 = extract<15:8>(v15784)
  t871 = extract<63:56>(v15782)
  t872 = extract<55:48>(v15782)
  t873 = extract<47:40>(v15782)
  t874 = extract<39:32>(v15782)
  t875 = extract<31:24>(v15782)
  t876 = extract<23:16>(v15782)
  t877 = extract<15:8>(v15782)
  t878 = extract<7:0>(v15930)
  t879 = (0x2 * extract<7:0>(v15930))
  t880 = (0x3 * extract<7:0>(v15930))
  t881 = (0x4 * extract<7:0>(v15930))
  t882 = (0x5 * extract<7:0>(v15930))
  t883 = (0x6 * extract<7:0>(v15930))
  t884 = (0x7 * extract<7:0>(v15930))
  t885 = (0x8 * extract<7:0>(v15930))
  t886 = (0x9 * extract<7:0>(v15930))
  t887 = (0xa * extract<7:0>(v15930))
  t888 = (0xb * extract<7:0>(v15930))
  t889 = (0xc * extract<7:0>(v15930))
  t890 = (0xd * extract<7:0>(v15930))
  t891 = (0xe * extract<7:0>(v15930))
  t892 = (0xf * extract<7:0>(v15930))
  t893 = (0x10 * extract<7:0>(v15930))
  t894 = (0x11 * extract<7:0>(v15930))
  t895 = (0x12 * extract<7:0>(v15930))
  t896 = (0x13 * extract<7:0>(v15930))
  t897 = (0x14 * extract<7:0>(v15930))
  t898 = (0x15 * extract<7:0>(v15930))
  t899 = (0x16 * extract<7:0>(v15930))
  t900 = (0x17 * extract<7:0>(v15930))
  t901 = (0x18 * extract<7:0>(v15930))
  t902 = (0x19 * extract<7:0>(v15930))
  t903 = (0x1a * extract<7:0>(v15930))
  t904 = (0x1b * extract<7:0>(v15930))
  t905 = (0x1c * extract<7:0>(v15930))
  t906 = (0x1d * extract<7:0>(v15930))
  t907 = (0x1e * extract<7:0>(v15930))
  t908 = (0x1f * extract<7:0>(v15930))
  t909 = (0x20 * extract<7:0>(v15930))
  t910 = (0x21 * extract<7:0>(v15930))
  t911 = (0x22 * extract<7:0>(v15930))
  t912 = (0x23 * extract<7:0>(v15930))
  t913 = (0x24 * extract<7:0>(v15930))
  t914 = (0x25 * extract<7:0>(v15930))
  t915 = (0x26 * extract<7:0>(v15930))
  t916 = (0x27 * extract<7:0>(v15930))
  t917 = (0x28 * extract<7:0>(v15930))
  t918 = (0x29 * extract<7:0>(v15930))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14160d637: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408df5f1: mov rbp, rsp
    rbp = v2796;

    // 0x1408df5fb: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1408df607: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1408df616: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2757;

    // 0x1408df639: mov rdi, rcx
    rdi = v2859;

    // 0x1408df63c: mov r9, rcx
    r9 = v2859;

    // 0x1408df63f: xor rdi, rsi
    rdi = v2861;

    // 0x1408df646: mov rdx, rdi
    rdx = v2874;

    // 0x1408df658: mov r8, rdi
    r8 = v2874;

    // 0x1408df677: mov r10, r8
    r10 = v2940;

    // 0x1408df684: mov rdi, r9
    rdi = v2865;

    // 0x1408df687: mov rbx, r9
    rbx = v2865;

    // 0x1408df68a: xor rdi, rsi
    rdi = v2946;

    // 0x1408df691: mov rdx, rdi
    rdx = v2959;

    // 0x1408df698: mov r11, rdi
    r11 = v2959;

    // 0x1408df6a6: mov r9, r15
    r9 = v2931;

    // 0x1408df6a9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2818;

    // 0x1408df6ce: mov r14, r10
    r14 = v2944;

    // 0x1408df6f4: mov r11, rbx
    r11 = v2950;

    // 0x1408df6f7: mov r15, rbx
    r15 = v2950;

    // 0x1408df701: xor r11, rdi
    r11 = v3082;

    // 0x1408df708: mov rdx, r11
    rdx = v3106;

    // 0x1408df70f: mov rbx, r11
    rbx = v3106;

    // 0x1408df71e: shr rbx, cl
    rbx = v3127;

    // 0x1408df75b: mov r11, r15
    r11 = v3086;

    // 0x1408df75e: xor r11, r10
    r11 = v3217;

    // 0x1408df765: mov rdx, r11
    rdx = v3228;

    // 0x1408df76c: mov rbx, r11
    rbx = v3228;

    // 0x1408df7a7: mov rdi, rcx
    rdi = v3313;

    // 0x1408df7aa: mov r15, rcx
    r15 = v3313;

    // 0x1408df7bd: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2844;

    // 0x1408df7d5: mov r10, rcx
    r10 = v3362;

    // 0x1408df7d8: sub r10, rdi
    r10 = v3370;

    // 0x1408df7e1: imul r10, rdx
    r10 = v3388;

    // 0x1408df7f8: mov r14, rsi
    r14 = v3417;

    // 0x1408df7fb: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1408df82e: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x1408df84a: mov r13, rsi
    r13 = v3498;

    // 0x1408df854: add r11, r9
    r11 = v3036;

    // 0x1408df85a: sub r11, rdi
    r11 = v3530;

    // 0x1408df860: add rax, rdi
    rax = v3546;

    // 0x1408df866: mov r9, r14
    r9 = v3419;

    // 0x1408df871: add rax, r11
    rax = v3562;

    // 0x1408df874: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1408df87f: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1408df88b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1408df897: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1408df8a3: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1408df8b2: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1408df8c1: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1408df8d0: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1408df8df: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1408df8ee: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1408df8fd: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1408df90c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1408df936: mov r10, qword ptr [rbp - 8]
    r10 = v2996;

    // 0x1408df94e: mov rax, r15
    rax = v3322;

    // 0x1408df955: sub rcx, rax
    rcx = v3362;

    // 0x1408df97f: add rdx, r10
    rdx = v3776;

    // 0x1408df982: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3347;

    // 0x1408df986: imul rcx, rsi
    rcx = v3817;

    // 0x1408df98d: sub rdx, rax
    rdx = v3870;

    // 0x1408df993: add r14, rax
    r14 = v3886;

    // 0x1408df99d: add r14, rdx
    r14 = v3902;

    // 0x1408df9b4: mov r9, qword ptr [rbp - 0x60]
    r9 = v3421;

    // 0x1408df9e7: sub rax, rcx
    rax = v3997;

    // 0x1408df9ed: add rdx, rcx
    rdx = v4013;

    // 0x1408df9f0: imul rax, rsi
    rax = v4005;

    // 0x1408dfa03: mov rsi, rdi
    rsi = v3753;

    // 0x1408dfa0d: mov r10, rdi
    r10 = v3753;

    // 0x1408dfa21: mov rax, rdi
    rax = v4090;

    // 0x1408dfa33: add rax, rcx
    rax = v4103;

    // 0x1408dfa3d: mov r9, rcx
    r9 = v4126;

    // 0x1408dfa44: add r9, rax
    r9 = v4118;

    // 0x1408dfa5b: mov r8, rax
    r8 = v4118;

    // 0x1408dfa72: mov r8, rax
    r8 = v4178;

    // 0x1408dfa75: mov r11, r9
    r11 = v4139;

    // 0x1408dfa94: mov r8, r9
    r8 = v4212;

    // 0x1408dfb26: mov rax, qword ptr [rbp - 0xe0]
    rax = v3753;

    // 0x1408dfb54: mov rax, qword ptr [rbp - 0x90]
    rax = v4180;

    // 0x1408dfc12: mov rax, qword ptr [rbp - 8]
    rax = v4407;

    // 0x1408dfc34: mov r10, qword ptr [rbp - 0x28]
    r10 = v2844;

    // 0x1408dfc3b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2818;

    // 0x1408dfc3f: mov rcx, r9
    rcx = v4850;

    // 0x1408dfc42: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3421;

    // 0x1408dfc69: mov rdx, r9
    rdx = v4850;

    // 0x1408dfca0: mov r9, qword ptr [rbp - 0x30]
    r9 = v3978;

    // 0x1408dfcb6: add rdx, rcx
    rdx = v4958;

    // 0x1408dfcbe: sub r9, rax
    r9 = v4950;

    // 0x1408dfcc1: sub rdx, rax
    rdx = v4970;

    // 0x1408dfcc7: add r8, rax
    r8 = v4998;

    // 0x1408dfcca: mov rax, r9
    rax = v4982;

    // 0x1408dfccd: imul rax, qword ptr [rbp - 0x20]
    rax = v5014;

    // 0x1408dfcdd: add r8, rdx
    r8 = v5028;

    // 0x1408dfce8: mov r10, r15
    r10 = v4750;

    // 0x1408dfd01: mov rcx, rdi
    rcx = v5095;

    // 0x1408dfd13: add rcx, rax
    rcx = v5108;

    // 0x1408dfd1d: mov r8, r9
    r8 = v5131;

    // 0x1408dfd24: add r8, rcx
    r8 = v5123;

    // 0x1408dfd37: mov rsi, r8
    rsi = v5144;

    // 0x1408dfd64: mov r13, r8
    r13 = v5214;

    // 0x1408dfdc8: mov rax, qword ptr [rbp - 0x50]
    rax = v4750;

    // 0x1408dfe8c: mov r14, qword ptr [rbp - 0x28]
    r14 = v2844;

    // 0x1408dfea0: mov rax, qword ptr [rbp - 0x60]
    rax = v3421;

    // 0x1408dfea7: mov rdi, r11
    rdi = v5694;

    // 0x1408dfec4: mov r11, qword ptr [rbp - 0x58]
    r11 = v3322;

    // 0x1408dfecc: sub rdx, rcx
    rdx = v5762;

    // 0x1408dfee1: add rsi, rdi
    rsi = v5732;

    // 0x1408dfee4: add rsi, rcx
    rsi = v5798;

    // 0x1408dfef5: mov r9, qword ptr [rbp - 0x100]
    r9 = v2831;

    // 0x1408dfefc: mov rsi, r9
    rsi = v5827;

    // 0x1408dfeff: xor rsi, r8
    rsi = v5825;

    // 0x1408dff06: mov rdx, rsi
    rdx = v5838;

    // 0x1408dff0d: mov rax, rsi
    rax = v5838;

    // 0x1408dff2c: mov rdi, r9
    rdi = v5827;

    // 0x1408dff2f: mov rbx, r9
    rbx = v5827;

    // 0x1408dff32: xor rdi, rsi
    rdi = v5880;

    // 0x1408dff39: mov rdx, rdi
    rdx = v5893;

    // 0x1408dff40: mov r15, rdi
    r15 = v5893;

    // 0x1408dff5c: xor r9, r8
    r9 = v5930;

    // 0x1408dff63: mov rdx, r9
    rdx = v5939;

    // 0x1408dff6a: mov r10, r9
    r10 = v5939;

    // 0x1408dffbf: mov r9, rbx
    r9 = v5884;

    // 0x1408dffc2: xor r9, rdi
    r9 = v6054;

    // 0x1408dffc9: mov rdx, r9
    rdx = v6065;

    // 0x1408dffd0: mov r10, r9
    r10 = v6065;

    // 0x1408e0010: mov r9, rbx
    r9 = v5884;

    // 0x1408e0013: xor r9, r8
    r9 = v6157;

    // 0x1408e001a: mov rdx, r9
    rdx = v6168;

    // 0x1408e0021: mov r10, r9
    r10 = v6168;

    // 0x1408e005f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2950;

    // 0x1408e0066: xor rcx, rax
    rcx = v6254;

    // 0x1408e006d: mov rdx, rcx
    rdx = v6265;

    // 0x1408e0074: mov r8, rcx
    r8 = v6265;

    // 0x1408e0077: mov r10, rcx
    r10 = v6265;

    // 0x1408e009e: sub r8, rsi
    r8 = v6329;

    // 0x1408e00b2: add r13, rsi
    r13 = v6336;

    // 0x1408e00bf: mov rdi, rbx
    rdi = v5884;

    // 0x1408e00c2: xor rdi, rsi
    rdi = v6370;

    // 0x1408e00c9: mov rdx, rdi
    rdx = v6381;

    // 0x1408e00d7: mov r9, rdi
    r9 = v6381;

    // 0x1408e00f1: mov r8, rbx
    r8 = v5884;

    // 0x1408e00f4: mov r11, rbx
    r11 = v5884;

    // 0x1408e00f7: xor r8, rdi
    r8 = v6438;

    // 0x1408e00fe: mov rdx, r8
    rdx = v6451;

    // 0x1408e0105: mov r10, r8
    r10 = v6451;

    // 0x1408e0120: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3347;

    // 0x1408e012a: mov rdx, r13
    rdx = v6362;

    // 0x1408e0134: mov r12, rdx
    r12 = v6531;

    // 0x1408e0156: mov r8, r11
    r8 = v6442;

    // 0x1408e0159: xor r8, rdi
    r8 = v6563;

    // 0x1408e0160: mov rdx, r8
    rdx = v6574;

    // 0x1408e0167: mov r10, r8
    r10 = v6574;

    // 0x1408e019d: mov rsi, r11
    rsi = v6442;

    // 0x1408e01a0: mov r10, r11
    r10 = v6442;

    // 0x1408e01a3: xor r10, r8
    r10 = v6651;

    // 0x1408e01aa: mov rdx, r10
    rdx = v6664;

    // 0x1408e01b1: mov r11, r10
    r11 = v6664;

    // 0x1408e01c8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4033;

    // 0x1408e01cf: mov r15, qword ptr [rbp - 8]
    r15 = v4821;

    // 0x1408e01f8: mov rdi, rcx
    rdi = v6746;

    // 0x1408e0205: mov r10, rsi
    r10 = v6653;

    // 0x1408e0208: xor r10, r8
    r10 = v6755;

    // 0x1408e020f: mov rdx, r10
    rdx = v6766;

    // 0x1408e0216: mov rsi, r10
    rsi = v6766;

    // 0x1408e023d: mov rax, rsi
    rax = v6828;

    // 0x1408e0240: sub rax, r13
    rax = v6846;

    // 0x1408e0243: mov r10, r12
    r10 = v6535;

    // 0x1408e024d: sub rax, r12
    rax = v6848;

    // 0x1408e0267: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3660;

    // 0x1408e026e: mov r9, rsi
    r9 = v6889;

    // 0x1408e0271: xor r9, r8
    r9 = t1;

    // 0x1408e0274: imul r9, r8
    r9 = t2;

    // 0x1408e0278: mov rdx, r9
    rdx = v6900;

    // 0x1408e027b: shr rdx, 0x3c
    rdx = t3;

    // 0x1408e0286: mov rbx, r9
    rbx = v6900;

    // 0x1408e028b: shr rbx, cl
    rbx = t4;

    // 0x1408e028e: mov ecx, edx
    rcx = t5;

    // 0x1408e0290: shr rbx, cl
    rbx = t6;

    // 0x1408e0293: xor rbx, r9
    rbx = t7;

    // 0x1408e0296: imul rbx, r8
    rbx = t8;

    // 0x1408e02a4: mov r9, rsi
    r9 = v6889;

    // 0x1408e02a7: xor r9, r8
    r9 = t9;

    // 0x1408e02aa: imul r9, r8
    r9 = t10;

    // 0x1408e02ae: mov rdx, r9
    rdx = v6973;

    // 0x1408e02b1: shr rdx, 0x3c
    rdx = t11;

    // 0x1408e02b5: mov r12, r9
    r12 = v6973;

    // 0x1408e02ba: shr r12, cl
    r12 = t12;

    // 0x1408e02bd: mov ecx, edx
    rcx = t13;

    // 0x1408e02bf: shr r12, cl
    r12 = t14;

    // 0x1408e02c2: xor r12, r9
    r12 = t15;

    // 0x1408e02c5: imul r12, r8
    r12 = t16;

    // 0x1408e02d7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3419;

    // 0x1408e02f4: sub r9, r15
    r9 = v7059;

    // 0x1408e0302: xor rbx, r12
    rbx = t17;

    // 0x1408e0314: sete dil
    rdi = t18;

    // 0x1408e0328: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3660;

    // 0x1408e032f: mov rbx, r11
    rbx = v7121;

    // 0x1408e0332: xor rbx, r8
    rbx = t19;

    // 0x1408e0335: imul rbx, r8
    rbx = t20;

    // 0x1408e0339: mov rdx, rbx
    rdx = v7132;

    // 0x1408e033c: shr rdx, 0x3c
    rdx = t21;

    // 0x1408e0340: mov r14, rbx
    r14 = v7132;

    // 0x1408e0345: shr r14, cl
    r14 = t22;

    // 0x1408e0348: mov ecx, edx
    rcx = t23;

    // 0x1408e034a: shr r14, cl
    r14 = t24;

    // 0x1408e034d: xor r14, rbx
    r14 = t25;

    // 0x1408e0350: imul r14, r8
    r14 = t26;

    // 0x1408e0354: mov ebx, edi
    rbx = t27;

    // 0x1408e0358: xor r14, r12
    r14 = t28;

    // 0x1408e036a: sete dl
    rdx = t29;

    // 0x1408e036d: mov edi, edx
    rdi = t30;

    // 0x1408e037f: mov rdx, r11
    rdx = v7121;

    // 0x1408e0382: mov rsi, r11
    rsi = v7121;

    // 0x1408e0385: xor rdx, r8
    rdx = t31;

    // 0x1408e0388: imul rdx, r8
    rdx = t32;

    // 0x1408e038c: mov r11, rdx
    r11 = v7236;

    // 0x1408e038f: shr r11, 0x3c
    r11 = t33;

    // 0x1408e0393: mov r14, rdx
    r14 = v7236;

    // 0x1408e0398: shr r14, cl
    r14 = t34;

    // 0x1408e039b: mov ecx, r11d
    rcx = t35;

    // 0x1408e039e: shr r14, cl
    r14 = t36;

    // 0x1408e03ab: mov r11, qword ptr [rbp - 0x78]
    r11 = v5040;

    // 0x1408e03af: mov r10, qword ptr [rbp - 0x70]
    r10 = v5806;

    // 0x1408e03b7: xor r14, rdx
    r14 = t37;

    // 0x1408e03ba: imul r14, r8
    r14 = t38;

    // 0x1408e03be: xor r14, r12
    r14 = t39;

    // 0x1408e03d3: sete dl
    rdx = t40;

    // 0x1408e03d9: mov ecx, edi
    rcx = t30;

    // 0x1408e03db: and ecx, edx
    rcx = t41;

    // 0x1408e03df: mov rdi, rcx
    rdi = v7336;

    // 0x1408e03f0: xor rsi, r8
    rsi = t42;

    // 0x1408e03f3: imul rsi, r8
    rsi = t43;

    // 0x1408e03f7: mov rdx, rsi
    rdx = v7365;

    // 0x1408e03fa: shr rdx, 0x3c
    rdx = t44;

    // 0x1408e03fe: mov rbx, rsi
    rbx = v7365;

    // 0x1408e0403: shr rbx, cl
    rbx = t45;

    // 0x1408e0406: mov ecx, edx
    rcx = t46;

    // 0x1408e0408: shr rbx, cl
    rbx = t47;

    // 0x1408e040b: xor rbx, rsi
    rbx = t48;

    // 0x1408e040e: imul rbx, r8
    rbx = t49;

    // 0x1408e0412: xor rbx, r12
    rbx = t50;

    // 0x1408e0419: mov rax, rbx
    rax = v7410;

    // 0x1408e041c: sub rax, r13
    rax = v7428;

    // 0x1408e041f: sub rax, qword ptr [rbp - 0x120]
    rax = v7430;

    // 0x1408e0426: sub rax, qword ptr [rbp - 0x128]
    rax = v7438;

    // 0x1408e042d: sub rax, r9
    rax = v7446;

    // 0x1408e043a: add rcx, rax
    rcx = t51;

    // 0x1408e0441: add r15, r9
    r15 = v7082;

    // 0x1408e0444: add r15, rcx
    r15 = v7472;

    // 0x1408e0451: sub rax, r15
    rax = v7492;

    // 0x1408e0454: add r13, qword ptr [rbp - 0xd8]
    r13 = v3595;

    // 0x1408e045b: add r13, qword ptr [rbp - 0x68]
    r13 = v7502;

    // 0x1408e045f: add r13, r9
    r13 = v7510;

    // 0x1408e0462: add r13, rcx
    r13 = v7518;

    // 0x1408e0480: add rdx, rax
    rdx = v7536;

    // 0x1408e0483: mov r13, rdx
    r13 = v7559;

    // 0x1408e048a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3634;

    // 0x1408e0491: mov eax, r12d
    rax = t52;

    // 0x1408e0494: and eax, 0xd10b5
    rax = t53;

    // 0x1408e0499: add eax, eax
    rax = t54;

    // 0x1408e049b: lea ebx, [r12 - 0x72ef4b]
    rbx = t55;

    // 0x1408e04a8: and ebx, ecx
    rbx = t56;

    // 0x1408e04aa: neg eax
    rax = t57;

    // 0x1408e04ac: lea r11d, [r12 + rax]
    r11 = t58;

    // 0x1408e04b0: add r11d, 0xff8d10b5
    r11 = t59;

    // 0x1408e04b7: and r11d, ecx
    r11 = t60;

    // 0x1408e04bf: mov r8, r12
    r8 = v7580;

    // 0x1408e04c2: shr r8, 0x18
    r8 = t61;

    // 0x1408e04c6: mov rcx, r12
    rcx = v7580;

    // 0x1408e04c9: shr rcx, 0x17
    rcx = t62;

    // 0x1408e04cd: and ecx, 0x1c5b17
    rcx = t63;

    // 0x1408e04db: setb sil
    rsi = t64;

    // 0x1408e04e4: seta dl
    rdx = t65;

    // 0x1408e04e7: lea r9d, [rsi + r8]
    r9 = t66;

    // 0x1408e04eb: add r9d, 0xff8e2d8b
    r9 = t67;

    // 0x1408e04f2: mov ebx, r9d
    rbx = t67;

    // 0x1408e04f5: and ebx, edi
    rbx = t68;

    // 0x1408e04f7: sub r9d, ecx
    r9 = t69;

    // 0x1408e04fa: sub r9d, edx
    r9 = t70;

    // 0x1408e04fd: and edi, r9d
    rdi = t71;

    // 0x1408e0500: shl r9, 0x18
    r9 = t72;

    // 0x1408e0504: or r11, r9
    r11 = t73;

    // 0x1408e0507: lea eax, [rsi + r8]
    rax = t74;

    // 0x1408e050b: mov r8, r12
    r8 = v7580;

    // 0x1408e050e: shr r8, 0x30
    r8 = t75;

    // 0x1408e0512: mov r10, r12
    r10 = v7580;

    // 0x1408e0515: shr r10, 0x2f
    r10 = t76;

    // 0x1408e0519: and r10d, 0x19ead
    r10 = t77;

    // 0x1408e0529: setb r14b
    r14 = t78;

    // 0x1408e0535: sete r9b
    r9 = t79;

    // 0x1408e0539: and r9d, esi
    r9 = t80;

    // 0x1408e053c: or r9d, r14d
    r9 = t81;

    // 0x1408e0541: add ecx, edx
    rcx = t82;

    // 0x1408e0543: sete sil
    rsi = t83;

    // 0x1408e0547: and esi, edx
    rsi = t84;

    // 0x1408e054d: seta cl
    rcx = t85;

    // 0x1408e0550: or ecx, esi
    rcx = t86;

    // 0x1408e0552: add ecx, r10d
    rcx = t87;

    // 0x1408e0555: add r9d, r8d
    r9 = t88;

    // 0x1408e0558: sub r9d, ecx
    r9 = t89;

    // 0x1408e0565: and r11, rcx
    r11 = t90;

    // 0x1408e0568: add r9d, 0xffffcf56
    r9 = t91;

    // 0x1408e056f: shl r9, 0x30
    r9 = t92;

    // 0x1408e0573: or r11, r9
    r11 = t93;

    // 0x1408e0576: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3069;

    // 0x1408e0581: or rcx, qword ptr [rbp - 0xc0]
    rcx = v7958;

    // 0x1408e0588: mov rbx, qword ptr [rbp - 0x130]
    rbx = v6799;

    // 0x1408e058f: mov rdx, rbx
    rdx = v7972;

    // 0x1408e0592: or rdx, qword ptr [rbp - 0x48]
    rdx = v7069;

    // 0x1408e059d: or rcx, rdx
    rcx = v7965;

    // 0x1408e05a0: mov rdx, rcx
    rdx = v7994;

    // 0x1408e05a3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3188;

    // 0x1408e05aa: or rcx, qword ptr [rbp - 8]
    rcx = v8003;

    // 0x1408e05b1: mov r8, rcx
    r8 = v8012;

    // 0x1408e05b4: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3608;

    // 0x1408e05bb: mov rdx, r9
    rdx = v8021;

    // 0x1408e05be: sub rdx, r11
    rdx = t94;

    // 0x1408e05c1: mov r10, qword ptr [rbp - 0x28]
    r10 = v2844;

    // 0x1408e05ce: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3753;

    // 0x1408e05d8: mov rcx, r8
    rcx = v8019;

    // 0x1408e05db: mov r14, r8
    r14 = v8019;

    // 0x1408e05e5: imul rcx, rdx
    rcx = v8025;

    // 0x1408e05e9: sub rsi, r11
    rsi = t95;

    // 0x1408e05ec: sub rsi, rcx
    rsi = t96;

    // 0x1408e05ef: add rcx, r11
    rcx = t97;

    // 0x1408e05f6: add rsi, rcx
    rsi = v8096;

    // 0x1408e05f9: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2673;

    // 0x1408e0611: and rsi, r9
    rsi = t98;

    // 0x1408e0614: add rsi, rsi
    rsi = t99;

    // 0x1408e0621: add rcx, r9
    rcx = t100;

    // 0x1408e0624: mov r8, rcx
    r8 = v8159;

    // 0x1408e0627: sub rcx, rsi
    rcx = t101;

    // 0x1408e0634: mov rsi, r9
    rsi = v8021;

    // 0x1408e0637: and rsi, r13
    rsi = t102;

    // 0x1408e063a: and r8, r13
    r8 = t103;

    // 0x1408e063d: mov rax, r9
    rax = v8021;

    // 0x1408e0640: shr rax, 0x28
    rax = t104;

    // 0x1408e0644: shr r9, 0x27
    r9 = t105;

    // 0x1408e0648: and r9d, 0x70cd01
    r9 = t106;

    // 0x1408e0652: adc eax, 0
    rax = t107;

    // 0x1408e0655: and rcx, r13
    rcx = t108;

    // 0x1408e065b: sbb eax, r9d
    rax = t109;

    // 0x1408e065e: add eax, 0x386680
    rax = t110;

    // 0x1408e0663: shl rax, 0x28
    rax = t111;

    // 0x1408e0667: or rax, rcx
    rax = t112;

    // 0x1408e066e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3621;

    // 0x1408e0675: sub rax, rsi
    rax = t113;

    // 0x1408e0680: add rax, rsi
    rax = v8294;

    // 0x1408e0687: mov rcx, r12
    rcx = v7580;

    // 0x1408e068a: sub rcx, r11
    rcx = t114;

    // 0x1408e068d: imul rcx, r14
    rcx = v8340;

    // 0x1408e0691: add r11, rcx
    r11 = t115;

    // 0x1408e0694: sub rdx, rcx
    rdx = t116;

    // 0x1408e069b: add rdx, r11
    rdx = v8352;

    // 0x1408e06a2: mov r11, rdi
    r11 = v8116;

    // 0x1408e06af: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3595;

    // 0x1408e06ec: mov r9, qword ptr [rbp - 0x20]
    r9 = v3347;

    // 0x1408e076e: mov r12, qword ptr [rbp - 0x140]
    r12 = v3647;

    // 0x1408e0799: mov rdi, rdx
    rdi = v8669;

    // 0x1408e079c: sub rdi, r12
    rdi = t117;

    // 0x1408e079f: add rbx, r12
    rbx = v8661;

    // 0x1408e07a2: and r12, 0xffffffffffffff00
    r12 = t118;

    // 0x1408e07ac: or rax, r12
    rax = t119;

    // 0x1408e07b2: imul rsi, rax
    rsi = t120;

    // 0x1408e07b6: add rsi, rdi
    rsi = t121;

    // 0x1408e07be: add rdi, rax
    rdi = t122;

    // 0x1408e07c1: sub rdx, rsi
    rdx = v8669;

    // 0x1408e07c4: sub rdi, rsi
    rdi = v8751;

    // 0x1408e07c7: add rbx, rsi
    rbx = v8704;

    // 0x1408e07cf: sub rdi, rdx
    rdi = v8767;

    // 0x1408e07d2: add rbx, rdx
    rbx = v8775;

    // 0x1408e07d5: mov r9, qword ptr [rbp - 0x38]
    r9 = v7553;

    // 0x1408e07dd: add rbx, rdi
    rbx = v8795;

    // 0x1408e07e7: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3753;

    // 0x1408e07ee: mov rax, rsi
    rax = v8828;

    // 0x1408e0802: mov rdx, rsi
    rdx = v8828;

    // 0x1408e0816: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3660;

    // 0x1408e081d: sub rdx, rcx
    rdx = t123;

    // 0x1408e0820: add rdx, rax
    rdx = v8886;

    // 0x1408e0827: add rdx, rcx
    rdx = v8884;

    // 0x1408e0848: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5694;

    // 0x1408e0861: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2831;

    // 0x1408e0868: lea r12, [rdx + rdi]
    r12 = v8939;

    // 0x1408e086c: mov rax, r12
    rax = v8951;

    // 0x1408e086f: mov r9, qword ptr [rbp - 0x98]
    r9 = v6300;

    // 0x1408e087a: sub rdx, rax
    rdx = v8939;

    // 0x1408e0880: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3322;

    // 0x1408e0888: add rax, rcx
    rax = v8979;

    // 0x1408e088b: add r11, rax
    r11 = v8945;

    // 0x1408e088e: sub r12, rax
    r12 = v8951;

    // 0x1408e0891: mov rax, rdi
    rax = v8949;

    // 0x1408e0894: mov r8, rdi
    r8 = v8949;

    // 0x1408e0897: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3738;

    // 0x1408e08ad: add rsi, rdx
    rsi = v8961;

    // 0x1408e08b0: add r8, rdi
    r8 = v9011;

    // 0x1408e08b6: sub rsi, rcx
    rsi = v9029;

    // 0x1408e08b9: sub r8, rcx
    r8 = v9045;

    // 0x1408e08bc: mov r14, qword ptr [rbp - 0x10]
    r14 = v6503;

    // 0x1408e08c0: imul rsi, r14
    rsi = v9053;

    // 0x1408e08da: mov rsi, r13
    rsi = v9099;

    // 0x1408e08e1: mov r10, qword ptr [rbp - 0x148]
    r10 = v3686;

    // 0x1408e08e8: lea rdx, [rsi + r10]
    rdx = v9109;

    // 0x1408e08ec: mov rdi, r9
    rdi = v8955;

    // 0x1408e08ef: mov rax, r9
    rax = v8955;

    // 0x1408e08fd: sub rcx, rdi
    rcx = v9128;

    // 0x1408e0904: add rcx, rdi
    rcx = v9117;

    // 0x1408e0911: imul r10, rdi
    r10 = t124;

    // 0x1408e0915: sub r10, rcx
    r10 = v9154;

    // 0x1408e0918: add r10, rsi
    r10 = v9158;

    // 0x1408e093a: add r15, r9
    r15 = v9188;

    // 0x1408e0942: mov rbx, rax
    rbx = v9115;

    // 0x1408e0945: mov rax, r14
    rax = v9069;

    // 0x1408e0948: imul r10, r14
    r10 = v9166;

    // 0x1408e095a: sub r9, r15
    r9 = v9184;

    // 0x1408e0965: sub r9, rax
    r9 = v9216;

    // 0x1408e0968: add r14, r9
    r14 = v9210;

    // 0x1408e096b: mov rax, qword ptr [rbp - 0xc8]
    rax = v7976;

    // 0x1408e0976: or rax, qword ptr [rbp - 8]
    rax = v7336;

    // 0x1408e097e: add r11, r12
    r11 = v9268;

    // 0x1408e0981: sub r8, r12
    r8 = v9091;

    // 0x1408e0984: mov r12, qword ptr [rbp - 0x38]
    r12 = v7553;

    // 0x1408e098c: add r8, r11
    r8 = v9272;

    // 0x1408e098f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2673;

    // 0x1408e09a1: add r13, rcx
    r13 = v9144;

    // 0x1408e09a4: sub rdx, rcx
    rdx = v9111;

    // 0x1408e09a7: add r13, r10
    r13 = v9206;

    // 0x1408e09aa: sub rdx, r10
    rdx = t125;

    // 0x1408e09ad: or rax, r12
    rax = v9288;

    // 0x1408e09b4: add rdx, r13
    rdx = v9335;

    // 0x1408e09be: mov rax, qword ptr [rbp - 0x150]
    rax = v3699;

    // 0x1408e09c5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8276;

    // 0x1408e09c9: sub rcx, rax
    rcx = t126;

    // 0x1408e09d0: add rcx, rax
    rcx = v9381;

    // 0x1408e09da: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3712;

    // 0x1408e09e1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8424;

    // 0x1408e09e8: sub rdx, rcx
    rdx = t127;

    // 0x1408e09f5: add rax, rdx
    rax = t128;

    // 0x1408e09fc: add rax, rcx
    rax = v9416;

    // 0x1408e0a06: mov rax, qword ptr [rbp - 0x168]
    rax = v3673;

    // 0x1408e0a0d: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3725;

    // 0x1408e0a14: sub rcx, rax
    rcx = t129;

    // 0x1408e0a17: imul rcx, qword ptr [rbp - 0xe8]
    rcx = v9465;

    // 0x1408e0a1f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4750;

    // 0x1408e0a23: sub rdx, rax
    rdx = t130;

    // 0x1408e0a26: add rax, rcx
    rax = t131;

    // 0x1408e0a29: sub rdx, rcx
    rdx = t132;

    // 0x1408e0a30: add rdx, rax
    rdx = v9487;

    // 0x1408e0a3a: mov r12, rsi
    r12 = v9302;

    // 0x1408e0a3d: mov rax, qword ptr [rbp - 0x40]
    rax = v3419;

    // 0x1408e0a41: mov r13, qword ptr [rbp - 0x28]
    r13 = v8444;

    // 0x1408e0a48: mov ecx, dword ptr [rbp - 0xf4]
    rcx = t133;

    // 0x1408e0a50: mov r10d, dword ptr [rbp - 0x88]
    r10 = t134;

    // 0x1408e0a57: and r10d, dword ptr [rbp - 0x78]
    r10 = t135;

    // 0x1408e0a68: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3595;

    // 0x1408e0a74: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8528;

    // 0x1408e0a7e: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3738;

    // 0x1408e0a8a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8616;

    // 0x1408e0ab4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8587;

    // 0x1408e0abd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8646;

    // 0x1408e0ae3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8556;

    // 0x1408e0aeb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3471;

    // 0x1408e0b10: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3421;

    // 0x1408e0b24: add rax, qword ptr [rbp - 0x80]
    rax = t136;

    // 0x1408e0b30: sub r9, r14
    r9 = v9239;

    // 0x1408e0b3d: add rax, r9
    rax = v9866;

    // 0x1408e0b45: sub r9, rax
    r9 = v9858;

    // 0x1408e0b52: add rcx, r9
    rcx = v9888;

    // 0x1408e0b5a: add rbx, rdx
    rbx = v9819;

    // 0x1408e0b5d: add rbx, r15
    rbx = v9902;

    // 0x1408e0b60: add rbx, qword ptr [rbp - 0x10]
    rbx = v9910;

    // 0x1408e0b64: add rbx, r14
    rbx = v9918;

    // 0x1408e0b67: add rbx, rax
    rbx = v9926;

    // 0x1408e0b6a: add rbx, rcx
    rbx = v9934;

    // 0x1408e0b85: pop rbp
    rbp = v2057;

    // 0x142654da8: mov rbp, rsp
    rbp = v9981;

    // 0x142654db2: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142654dba: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142654de1: mov rdx, rcx
    rdx = v10026;

    // 0x142654e2d: mov r11, r9
    r11 = v10098;

    // 0x142654e52: mov rdx, r9
    rdx = v10130;

    // 0x142654e55: or rdx, r8
    rdx = v10079;

    // 0x142654e58: mov r9, r8
    r9 = v10079;

    // 0x142654e66: add rbx, rsi
    rbx = v10018;

    // 0x142654e7d: mov r8, rdi
    r8 = v10005;

    // 0x142654e8a: mov rsi, rcx
    rsi = v10218;

    // 0x142654ea4: add rbx, rdi
    rbx = v10250;

    // 0x142654ecf: add rdi, rsi
    rdi = v10308;

    // 0x142654ef3: imul rdx, r11
    rdx = v10354;

    // 0x142654f1f: add rsi, rdx
    rsi = v10362;

    // 0x142654f31: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x142654f48: mov r13, r10
    r13 = v10441;

    // 0x142654f4f: and r13, rax
    r13 = t137;

    // 0x142654f52: mov r9, qword ptr [r12 + 0xf0]
    r9 = v9294;

    // 0x142654f5e: mov r15, r9
    r15 = v10478;

    // 0x142654f6b: shr r10, 0x15
    r10 = t138;

    // 0x142654f6f: and r10, rax
    r10 = t139;

    // 0x142654f72: mov rax, r13
    rax = v10471;

    // 0x142654f79: mov rcx, rax
    rcx = v10530;

    // 0x142654f80: mov r14, r13
    r14 = v10471;

    // 0x142654f87: mov rdx, r14
    rdx = v10549;

    // 0x142654f8e: mov r8, r10
    r8 = v10521;

    // 0x142654f95: mov rax, r8
    rax = v10564;

    // 0x142654f9c: add rax, rcx
    rax = v10534;

    // 0x142654f9f: mov rcx, rax
    rcx = v10577;

    // 0x142654fa2: add rax, rdx
    rax = v10555;

    // 0x142655012: mov r12, r11
    r12 = v10622;

    // 0x142655030: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10478;

    // 0x142655034: mov rax, rdx
    rax = v10827;

    // 0x142655048: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10441;

    // 0x14265504c: mov rbx, rsi
    rbx = v10853;

    // 0x14265504f: shr rbx, 0x2a
    rbx = t140;

    // 0x142655053: and ecx, ebx
    rcx = t141;

    // 0x142655065: mov ecx, ebx
    rcx = t142;

    // 0x142655067: shr ecx, 0x15
    rcx = t143;

    // 0x142655071: mov esi, r10d
    rsi = t144;

    // 0x14265507c: mov r10, rdi
    r10 = v10615;

    // 0x14265508d: mov r9, qword ptr [rbp - 0x20]
    r9 = v10597;

    // 0x1426550c9: mov rax, r11
    rax = v10622;

    // 0x1426550e7: mov r14, qword ptr [rbp - 0x38]
    r14 = v10733;

    // 0x1426550ee: mov rsi, r11
    rsi = v10622;

    // 0x142655179: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10699;

    // 0x142655184: mov rax, rcx
    rax = v11376;

    // 0x1426551a4: mov r11, rax
    r11 = v11426;

    // 0x1426551a7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9526;

    // 0x1426551ae: mov rax, qword ptr [r12 + 0x50]
    rax = v8372;

    // 0x1426551bd: mov r9, rax
    r9 = v11438;

    // 0x1426551c0: mov r10, rax
    r10 = v11438;

    // 0x1426551c3: xor r9, r8
    r9 = t145;

    // 0x1426551c6: imul r9, r8
    r9 = t146;

    // 0x1426551ca: mov rdx, r9
    rdx = v11453;

    // 0x1426551cd: shr rdx, 0x3c
    rdx = t147;

    // 0x1426551d1: mov r15, qword ptr [rbp - 0x78]
    r15 = v10007;

    // 0x1426551dc: mov rsi, r9
    rsi = v11453;

    // 0x1426551e1: shr rsi, cl
    rsi = t148;

    // 0x1426551e4: mov ecx, edx
    rcx = t149;

    // 0x1426551e6: shr rsi, cl
    rsi = t150;

    // 0x1426551f1: add r11, rdi
    r11 = v11434;

    // 0x1426551f8: xor rsi, r9
    rsi = t151;

    // 0x1426551fb: imul rsi, r8
    rsi = t152;

    // 0x142655209: mov r8, r10
    r8 = v11444;

    // 0x14265520c: mov r11, r10
    r11 = v11444;

    // 0x14265520f: xor r8, rdi
    r8 = t153;

    // 0x142655212: imul r8, rdi
    r8 = t154;

    // 0x142655216: mov rdx, r8
    rdx = v11553;

    // 0x142655219: shr rdx, 0x3c
    rdx = t155;

    // 0x14265521d: mov r9, r8
    r9 = v11553;

    // 0x142655222: shr r9, cl
    r9 = t156;

    // 0x142655225: mov ecx, edx
    rcx = t157;

    // 0x142655227: shr r9, cl
    r9 = t158;

    // 0x14265522a: xor r9, r8
    r9 = t159;

    // 0x14265522d: imul r9, rdi
    r9 = t160;

    // 0x142655231: mov r10, r9
    r10 = v11594;

    // 0x14265523e: mov r8, r11
    r8 = v11544;

    // 0x142655241: xor r8, rdi
    r8 = t161;

    // 0x142655244: imul r8, rdi
    r8 = t162;

    // 0x142655248: mov rdx, r8
    rdx = v11611;

    // 0x14265524b: shr rdx, 0x3c
    rdx = t163;

    // 0x14265524f: mov r9, r8
    r9 = v11611;

    // 0x142655254: shr r9, cl
    r9 = t164;

    // 0x142655257: mov ecx, edx
    rcx = t165;

    // 0x142655259: shr r9, cl
    r9 = t166;

    // 0x14265525c: xor r9, r8
    r9 = t167;

    // 0x14265525f: imul r9, rdi
    r9 = t168;

    // 0x142655263: xor r10, rsi
    r10 = t169;

    // 0x142655277: add rdi, r10
    rdi = t170;

    // 0x14265527a: xor r9, rsi
    r9 = t171;

    // 0x14265528a: sete bl
    rbx = t172;

    // 0x14265529a: mov r9, r11
    r9 = v11544;

    // 0x14265529d: mov r14, r11
    r14 = v11544;

    // 0x1426552a4: xor r9, r8
    r9 = t173;

    // 0x1426552a7: imul r9, r8
    r9 = t174;

    // 0x1426552ab: mov rdx, r9
    rdx = v11731;

    // 0x1426552ae: shr rdx, 0x3c
    rdx = t175;

    // 0x1426552b2: mov r10, r9
    r10 = v11731;

    // 0x1426552b7: shr r10, cl
    r10 = t176;

    // 0x1426552ba: mov ecx, edx
    rcx = t177;

    // 0x1426552bc: shr r10, cl
    r10 = t178;

    // 0x1426552bf: xor r10, r9
    r10 = t179;

    // 0x1426552c2: imul r10, r8
    r10 = t180;

    // 0x1426552c6: xor r10, rsi
    r10 = t181;

    // 0x1426552d8: sete dl
    rdx = t182;

    // 0x1426552db: mov r11d, edx
    r11 = t183;

    // 0x1426552eb: mov r9, r14
    r9 = v11711;

    // 0x1426552ee: xor r9, r8
    r9 = t184;

    // 0x1426552f1: imul r9, r8
    r9 = t185;

    // 0x1426552f5: mov rdx, r9
    rdx = v11823;

    // 0x1426552f8: shr rdx, 0x3c
    rdx = t186;

    // 0x1426552fc: mov r10, r9
    r10 = v11823;

    // 0x142655301: shr r10, cl
    r10 = t187;

    // 0x142655304: mov ecx, edx
    rcx = t188;

    // 0x142655306: shr r10, cl
    r10 = t189;

    // 0x142655309: xor r10, r9
    r10 = t190;

    // 0x14265530c: imul r10, r8
    r10 = t191;

    // 0x142655310: xor r10, rsi
    r10 = t192;

    // 0x142655313: mov eax, r11d
    rax = t183;

    // 0x142655316: and al, bl
    rax = t193;

    // 0x142655325: mov rdx, qword ptr [r12]
    rdx = v7567;

    // 0x14265532d: mov rdx, qword ptr [r12 + 8]
    rdx = v8108;

    // 0x142655336: mov rdx, qword ptr [r12 + 0x30]
    rdx = v8319;

    // 0x14265533f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v8809;

    // 0x14265534e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v8906;

    // 0x14265535d: mov rdx, qword ptr [r12 + 0x120]
    rdx = v9362;

    // 0x14265536c: mov rdx, qword ptr [r12 + 0x150]
    rdx = v9397;

    // 0x14265537b: mov rdx, qword ptr [r12 + 0x158]
    rdx = v9442;

    // 0x142655387: mov rdx, qword ptr [r12 + 0x170]
    rdx = v9507;

    // 0x1426553a0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10169;

    // 0x1426553b9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10258;

    // 0x1426553c6: sete cl
    rcx = t194;

    // 0x1426553cf: movzx esi, al
    rsi = t195;

    // 0x1426553d2: and esi, ecx
    rsi = t196;

    // 0x1426553d4: imul rsi, rdi
    rsi = t197;

    // 0x1426553e2: mov r8, rdx
    r8 = v12032;

    // 0x1426553e5: mov r11, rdx
    r11 = v12032;

    // 0x1426553e8: xor r8, rdi
    r8 = v12061;

    // 0x1426553ef: mov rdx, r8
    rdx = v12074;

    // 0x1426553fd: mov r9, r8
    r9 = v12074;

    // 0x142655417: mov rbx, r11
    rbx = v12065;

    // 0x14265541a: mov r13, r11
    r13 = v12065;

    // 0x14265541d: xor rbx, r10
    rbx = v12131;

    // 0x142655424: mov rdx, rbx
    rdx = v12144;

    // 0x14265542b: mov r8, rbx
    r8 = v12144;

    // 0x142655443: mov rcx, r15
    rcx = v11466;

    // 0x142655450: mov r12, r15
    r12 = v11466;

    // 0x142655453: mov r11, qword ptr [rbp - 0xe0]
    r11 = v10098;

    // 0x14265546e: sub rdi, rsi
    rdi = t198;

    // 0x142655471: add rdi, 0xb3a44
    rdi = t199;

    // 0x142655478: imul rdi, rdx
    rdi = v12241;

    // 0x1426554a8: mov r10, r13
    r10 = v12135;

    // 0x1426554ab: xor r10, r9
    r10 = v12298;

    // 0x1426554b2: mov rdx, r10
    rdx = v12309;

    // 0x1426554b9: mov rbx, r10
    rbx = v12309;

    // 0x142655502: mov rbx, r13
    rbx = v12135;

    // 0x14265550c: xor rbx, r10
    rbx = v12407;

    // 0x142655513: mov rdx, rbx
    rdx = v12429;

    // 0x14265551a: mov r15, rbx
    r15 = v12429;

    // 0x14265555d: mov rbx, r13
    rbx = v12135;

    // 0x142655560: xor rbx, r10
    rbx = v12518;

    // 0x142655567: mov rdx, rbx
    rdx = v12529;

    // 0x14265556e: mov r13, rbx
    r13 = v12529;

    // 0x142655584: mov r11, rax
    r11 = v12571;

    // 0x14265559f: add rdi, rsi
    rdi = t200;

    // 0x1426555a2: mov rax, r13
    rax = v12602;

    // 0x1426555a5: sub rax, rdi
    rax = t201;

    // 0x1426555b2: add r14, rax
    r14 = t202;

    // 0x1426555bf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11933;

    // 0x1426555c6: mov r10, rsi
    r10 = v12650;

    // 0x1426555c9: xor r10, r9
    r10 = t203;

    // 0x1426555cc: imul r10, r9
    r10 = t204;

    // 0x1426555d0: mov rdx, r10
    rdx = v12661;

    // 0x1426555d3: shr rdx, 0x3c
    rdx = t205;

    // 0x1426555de: mov r8, r10
    r8 = v12661;

    // 0x1426555e3: shr r8, cl
    r8 = t206;

    // 0x1426555e6: mov ecx, edx
    rcx = t207;

    // 0x1426555e8: shr r8, cl
    r8 = t208;

    // 0x1426555ef: add r14, rdi
    r14 = v12620;

    // 0x1426555f2: xor r8, r10
    r8 = t209;

    // 0x1426555f5: imul r8, r9
    r8 = t210;

    // 0x142655603: mov r10, rsi
    r10 = v12650;

    // 0x142655606: mov r15, rsi
    r15 = v12650;

    // 0x142655609: xor r10, r9
    r10 = t211;

    // 0x14265560c: imul r10, r9
    r10 = t212;

    // 0x142655610: mov rdx, r10
    rdx = v12748;

    // 0x142655613: shr rdx, 0x3c
    rdx = t213;

    // 0x142655617: mov rdi, r10
    rdi = v12748;

    // 0x14265561c: shr rdi, cl
    rdi = t214;

    // 0x14265561f: mov ecx, edx
    rcx = t215;

    // 0x142655621: shr rdi, cl
    rdi = t216;

    // 0x142655624: xor rdi, r10
    rdi = t217;

    // 0x142655627: imul rdi, r9
    rdi = t218;

    // 0x14265562b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10079;

    // 0x142655641: sub rdx, r14
    rdx = t219;

    // 0x142655652: mov r13, rdx
    r13 = v12827;

    // 0x142655655: xor r8, rdi
    r8 = t220;

    // 0x142655667: sete dl
    rdx = t221;

    // 0x14265566a: mov ebx, edx
    rbx = t222;

    // 0x142655679: mov r10, r15
    r10 = v12739;

    // 0x14265567c: mov r9, r15
    r9 = v12739;

    // 0x14265567f: xor r9, r8
    r9 = t223;

    // 0x142655682: imul r9, r8
    r9 = t224;

    // 0x142655686: mov rdx, r9
    rdx = v12882;

    // 0x142655689: shr rdx, 0x3c
    rdx = t225;

    // 0x14265568d: mov r15, r9
    r15 = v12882;

    // 0x142655692: shr r15, cl
    r15 = t226;

    // 0x142655695: mov ecx, edx
    rcx = t227;

    // 0x142655697: shr r15, cl
    r15 = t228;

    // 0x14265569a: xor r15, r9
    r15 = t229;

    // 0x14265569d: imul r15, r8
    r15 = t230;

    // 0x1426556a3: xor r15, rdi
    r15 = t231;

    // 0x1426556b5: sete dl
    rdx = t232;

    // 0x1426556b8: mov esi, edx
    rsi = t233;

    // 0x1426556ca: mov r9, r10
    r9 = v12871;

    // 0x1426556cd: mov r11, r10
    r11 = v12871;

    // 0x1426556d0: xor r9, r8
    r9 = t234;

    // 0x1426556d3: imul r9, r8
    r9 = t235;

    // 0x1426556d7: mov rdx, r9
    rdx = v12983;

    // 0x1426556da: shr rdx, 0x3c
    rdx = t236;

    // 0x1426556de: mov r15, r9
    r15 = v12983;

    // 0x1426556e3: shr r15, cl
    r15 = t237;

    // 0x1426556e6: mov ecx, edx
    rcx = t238;

    // 0x1426556e8: shr r15, cl
    r15 = t239;

    // 0x1426556f5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10316;

    // 0x142655704: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10655;

    // 0x142655708: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10682;

    // 0x14265570c: mov r10, qword ptr [rbp - 0x20]
    r10 = v11510;

    // 0x142655714: xor r15, r9
    r15 = t240;

    // 0x142655717: imul r15, r8
    r15 = t241;

    // 0x14265571b: xor r15, rdi
    r15 = t242;

    // 0x142655730: sete cl
    rcx = t243;

    // 0x142655739: mov edx, esi
    rdx = t233;

    // 0x14265573b: and edx, ecx
    rdx = t244;

    // 0x14265574d: mov r9, r11
    r9 = v12974;

    // 0x142655750: xor r9, r8
    r9 = t245;

    // 0x142655753: imul r9, r8
    r9 = t246;

    // 0x142655757: mov rdx, r9
    rdx = v13129;

    // 0x14265575a: shr rdx, 0x3c
    rdx = t247;

    // 0x14265575e: mov rsi, r9
    rsi = v13129;

    // 0x142655763: shr rsi, cl
    rsi = t248;

    // 0x142655766: mov ecx, edx
    rcx = t249;

    // 0x142655768: shr rsi, cl
    rsi = t250;

    // 0x14265576b: xor rsi, r9
    rsi = t251;

    // 0x14265576e: imul rsi, r8
    rsi = t252;

    // 0x142655772: xor rsi, rdi
    rsi = t253;

    // 0x14265577c: mov rax, rsi
    rax = v13174;

    // 0x14265577f: sub rax, r14
    rax = t254;

    // 0x142655782: mov rdi, r13
    rdi = v12831;

    // 0x14265578c: sub rax, r13
    rax = v13194;

    // 0x142655799: add r10, rax
    r10 = t255;

    // 0x1426557a6: mov r11, qword ptr [rbp - 0x50]
    r11 = v10478;

    // 0x1426557aa: mov r9, r11
    r9 = v13235;

    // 0x1426557ad: xor r9, r8
    r9 = v13233;

    // 0x1426557b4: mov rdx, r9
    rdx = v13246;

    // 0x1426557c0: mov r13, r9
    r13 = v13246;

    // 0x1426557da: mov rbx, r11
    rbx = v13235;

    // 0x1426557dd: xor rbx, r9
    rbx = v13295;

    // 0x1426557e4: mov rdx, rbx
    rdx = v13306;

    // 0x1426557eb: mov r15, rbx
    r15 = v13306;

    // 0x142655808: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10443;

    // 0x142655818: add r9, r14
    r9 = v12716;

    // 0x142655825: sub r12, r9
    r12 = t256;

    // 0x142655858: mov rbx, r11
    rbx = v13235;

    // 0x14265585b: xor rbx, rdi
    rbx = v13439;

    // 0x142655862: mov rdx, rbx
    rdx = v13450;

    // 0x142655869: mov r15, rbx
    r15 = v13450;

    // 0x1426558aa: mov rdx, r11
    rdx = v13235;

    // 0x1426558ad: xor rdx, rsi
    rdx = v13538;

    // 0x1426558b4: mov rbx, rdx
    rbx = v13549;

    // 0x1426558bb: mov r15, rdx
    r15 = v13549;

    // 0x1426558f2: mov r8, rcx
    r8 = v13623;

    // 0x1426558ff: xor r11, rsi
    r11 = v13632;

    // 0x142655906: mov rdx, r11
    rdx = v13641;

    // 0x14265590d: mov r15, r11
    r15 = v13641;

    // 0x14265592e: mov rax, r15
    rax = v13692;

    // 0x142655931: sub rax, r14
    rax = t257;

    // 0x142655934: sub rax, qword ptr [rbp - 0xf0]
    rax = v13712;

    // 0x14265593b: sub rax, r10
    rax = v13720;

    // 0x14265593e: sub rax, r12
    rax = v13728;

    // 0x14265594b: add rdx, rax
    rdx = t258;

    // 0x14265594e: add r9, qword ptr [rbp - 0x70]
    r9 = t259;

    // 0x142655952: add r9, r12
    r9 = v13754;

    // 0x14265595f: add rax, r9
    rax = t260;

    // 0x142655966: mov r14, r8
    r14 = v13674;

    // 0x142655970: mov r12, qword ptr [rbp - 0x78]
    r12 = v10007;

    // 0x14265597d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v12135;

    // 0x142655987: add rax, rdx
    rax = v13772;

    // 0x14265598e: mov r15, qword ptr [rbp - 0x38]
    r15 = v11907;

    // 0x142655992: sub r15, rsi
    r15 = v13844;

    // 0x14265599e: mov r8, qword ptr [rbp - 0x170]
    r8 = v10130;

    // 0x1426559a5: or rdx, r8
    rdx = v13865;

    // 0x1426559a8: mov r9, qword ptr [rbp - 0xc0]
    r9 = v12571;

    // 0x1426559af: mov rcx, r9
    rcx = v13874;

    // 0x1426559b2: or rcx, rdx
    rcx = v13867;

    // 0x1426559b5: mov r13, rdx
    r13 = v13867;

    // 0x1426559bc: mov r11, qword ptr [rbp - 0x30]
    r11 = v13100;

    // 0x1426559c0: mov rdx, r11
    rdx = v13891;

    // 0x1426559c3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v12814;

    // 0x1426559ca: or rdx, r10
    rdx = v13895;

    // 0x1426559cd: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v11933;

    // 0x1426559d4: mov rdi, rbx
    rdi = v13904;

    // 0x1426559d7: sub rdi, rsi
    rdi = v13906;

    // 0x1426559da: sub rdi, rcx
    rdi = v13908;

    // 0x1426559e5: mov rsi, r15
    rsi = v13846;

    // 0x1426559e8: sub rsi, rcx
    rsi = v13930;

    // 0x1426559eb: add rdx, rdi
    rdx = v13924;

    // 0x1426559ee: sub rsi, rdi
    rsi = v13932;

    // 0x1426559f1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13389;

    // 0x1426559f5: or rcx, r14
    rcx = v13784;

    // 0x1426559fc: mov rdi, rcx
    rdi = v13958;

    // 0x1426559ff: add rsi, rdx
    rsi = v13940;

    // 0x142655a06: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11920;

    // 0x142655a0a: mov rdx, qword ptr [rbp - 0x118]
    rdx = v11972;

    // 0x142655a11: sub rcx, rdx
    rcx = t261;

    // 0x142655a14: mov r15, r13
    r15 = v13885;

    // 0x142655a17: or r15, r10
    r15 = v13895;

    // 0x142655a1a: or r15, r11
    r15 = v13891;

    // 0x142655a1d: or r15, rdi
    r15 = v13969;

    // 0x142655a24: or r15, r9
    r15 = v13874;

    // 0x142655a2b: add rcx, rdx
    rcx = v13992;

    // 0x142655a32: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11544;

    // 0x142655a36: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12015;

    // 0x142655a3d: sub rcx, rdx
    rcx = v14066;

    // 0x142655a44: add rcx, rdx
    rcx = v14068;

    // 0x142655a4b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12489;

    // 0x142655a66: mov rdx, r8
    rdx = v13865;

    // 0x142655a9e: add rdx, rbx
    rdx = v13904;

    // 0x142655aae: sub rax, rbx
    rax = t262;

    // 0x142655abb: add rcx, rax
    rcx = t263;

    // 0x142655abe: add rcx, rsi
    rcx = v14214;

    // 0x142655ac5: add rcx, rdx
    rcx = v14187;

    // 0x142655ac8: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v12135;

    // 0x142655ad1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11985;

    // 0x142655ad5: or eax, esi
    rax = t264;

    // 0x142655ad7: lea edx, [rdi + rsi]
    rdx = t265;

    // 0x142655ada: mov r8, rsi
    r8 = v14246;

    // 0x142655add: mov ebx, edx
    rbx = t265;

    // 0x142655aec: and ebx, r12d
    rbx = t266;

    // 0x142655af2: mov rsi, rdi
    rsi = v14242;

    // 0x142655af5: mov r14, rdi
    r14 = v14242;

    // 0x142655b02: mov r10, r8
    r10 = v14259;

    // 0x142655b05: mov r11, r8
    r11 = v14259;

    // 0x142655b08: shr r10, 0x1e
    r10 = t267;

    // 0x142655b0c: lea r9d, [rsi + r10]
    r9 = t268;

    // 0x142655b10: or esi, r10d
    rsi = t269;

    // 0x142655b17: seta dil
    rdi = t270;

    // 0x142655b20: seta r8b
    r8 = t271;

    // 0x142655b24: add r9d, edi
    r9 = t272;

    // 0x142655b27: mov eax, r9d
    rax = t272;

    // 0x142655b2a: and eax, r12d
    rax = t273;

    // 0x142655b2d: sub r9d, esi
    r9 = t274;

    // 0x142655b30: sub r9d, r8d
    r9 = t275;

    // 0x142655b33: and r12d, r9d
    r12 = t276;

    // 0x142655b36: shl r9, 0x1e
    r9 = t277;

    // 0x142655b3a: or rdx, r9
    rdx = v14418;

    // 0x142655b3d: mov r9, r11
    r9 = v14319;

    // 0x142655b40: shr r9, 0x3c
    r9 = t278;

    // 0x142655b4b: or bl, r9b
    rbx = t279;

    // 0x142655b51: seta r11b
    r11 = t280;

    // 0x142655b55: add r10d, edi
    r10 = t281;

    // 0x142655b5f: sete r10b
    r10 = t282;

    // 0x142655b63: and dil, r10b
    rdi = t283;

    // 0x142655b66: or dil, r11b
    rdi = t284;

    // 0x142655b6c: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9526;

    // 0x142655b73: mov r10, qword ptr [rbp - 0x20]
    r10 = v13825;

    // 0x142655b7b: mov r10, qword ptr [rbp - 0x38]
    r10 = v13971;

    // 0x142655b84: mov r10, qword ptr [rbp - 0x40]
    r10 = v14047;

    // 0x142655b8d: mov r10, qword ptr [rbp - 0x10]
    r10 = v14082;

    // 0x142655b9e: seta al
    rax = t285;

    // 0x142655ba1: add esi, r8d
    rsi = t286;

    // 0x142655ba4: neg esi
    rsi = t287;

    // 0x142655bac: sete cl
    rcx = t288;

    // 0x142655baf: add r14b, r9b
    r14 = t279;

    // 0x142655bb2: add r14b, dil
    r14 = t289;

    // 0x142655bb5: and r8b, cl
    r8 = t290;

    // 0x142655bb8: or r8b, al
    r8 = t291;

    // 0x142655bbb: add r8b, bl
    r8 = t292;

    // 0x142655bbe: sub r14b, r8b
    r14 = t293;

    // 0x142655bcb: and rsi, rdx
    rsi = t294;

    // 0x142655bce: movzx eax, r14b
    rax = t295;

    // 0x142655bd2: shl rax, 0x3c
    rax = t296;

    // 0x142655bd6: or rsi, rax
    rsi = t297;

    // 0x142655bd9: mov rax, qword ptr [rbp - 0x148]
    rax = v11946;

    // 0x142655be0: sub rax, rsi
    rax = t298;

    // 0x142655be7: add rax, rsi
    rax = v14667;

    // 0x142655bf2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v12571;

    // 0x142655bf9: mov rax, r9
    rax = v14707;

    // 0x142655bfc: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12213;

    // 0x142655c03: or rax, rdx
    rax = v14711;

    // 0x142655c06: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10478;

    // 0x142655c2a: add rdi, rcx
    rdi = v14720;

    // 0x142655c2d: mov r14, r11
    r14 = v14734;

    // 0x142655c30: sub r14, rcx
    r14 = v14746;

    // 0x142655c33: add r14, qword ptr [rbp - 0x158]
    r14 = v11376;

    // 0x142655c44: mov rax, rdx
    rax = v14711;

    // 0x142655c47: imul r8, rdx
    r8 = v14764;

    // 0x142655c55: imul rax, rcx
    rax = v14772;

    // 0x142655c6a: sub rax, r13
    rax = v14774;

    // 0x142655c7a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12814;

    // 0x142655c85: sub rax, rcx
    rax = v14792;

    // 0x142655c88: mov rdx, rax
    rdx = v14816;

    // 0x142655c8b: mov r10, qword ptr [rbp - 0x30]
    r10 = v13100;

    // 0x142655c97: sub rax, rdx
    rax = v14816;

    // 0x142655ca7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13969;

    // 0x142655cb3: or rdx, r10
    rdx = v14826;

    // 0x142655cba: add rdi, r14
    rdi = v14885;

    // 0x142655cbd: sub r11, r14
    r11 = v14734;

    // 0x142655cc4: add r11, rdi
    r11 = v14889;

    // 0x142655ccf: or rdx, r9
    rdx = v14810;

    // 0x142655cd2: or rdx, qword ptr [rbp - 0x80]
    rdx = v14137;

    // 0x142655cee: add rdx, rdi
    rdx = v14948;

    // 0x142655cf1: imul rdx, qword ptr [rbp - 0x160]
    rdx = t299;

    // 0x142655d01: mov rax, qword ptr [rbp - 0x68]
    rax = v11985;

    // 0x142655d05: sub rax, rsi
    rax = t300;

    // 0x142655d0c: add rax, rsi
    rax = v14667;

    // 0x142655d17: mov rax, qword ptr [rbp - 0x168]
    rax = v11998;

    // 0x142655d1e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v13021;

    // 0x142655d25: sub rax, rdx
    rax = v15006;

    // 0x142655d2c: add rax, rdx
    rax = v15008;

    // 0x142655d41: mov rax, qword ptr [rbp - 0x70]
    rax = v11894;

    // 0x142655d48: add rdx, qword ptr [rbp - 0x178]
    rdx = t301;

    // 0x142655d4f: mov esi, dword ptr [rbp - 0xac]
    rsi = t302;

    // 0x142655d55: and sil, byte ptr [rbp - 2]
    rsi = t303;

    // 0x142655d59: movzx esi, sil
    rsi = t304;

    // 0x142655d5d: mov r14d, dword ptr [rbp - 0x18]
    r14 = t305;

    // 0x142655d61: and r14d, esi
    r14 = t306;

    // 0x142655d99: mov ebx, dword ptr [rbp - 0x9c]
    rbx = t307;

    // 0x142655da5: mov edi, dword ptr [rbp - 0x58]
    rdi = t308;

    // 0x142655da8: and edi, dword ptr [rbp - 0xa0]
    rdi = t309;

    // 0x142655dc0: add rdi, qword ptr [rbp - 0x138]
    rdi = t310;

    // 0x142655dc7: mov r10, qword ptr [rbp - 0x78]
    r10 = v10007;

    // 0x142655dce: mov r9, qword ptr [rbp - 0x88]
    r9 = v10443;

    // 0x142655e14: mov r11d, edx
    r11 = t311;

    // 0x142655e17: sub r11d, r10d
    r11 = t312;

    // 0x142655e1a: imul r11d, r14d
    r11 = t313;

    // 0x142655e1e: add r11d, r10d
    r11 = t314;

    // 0x142655e24: sub r14d, r11d
    r14 = t315;

    // 0x142655e2b: mov r15d, edi
    r15 = t316;

    // 0x142655e2e: sub r15d, r11d
    r15 = t317;

    // 0x142655e37: sub ebx, r11d
    rbx = t318;

    // 0x142655e3a: add r11d, r14d
    r11 = t314;

    // 0x142655e3d: sub r15d, r14d
    r15 = t317;

    // 0x142655e40: sub ebx, r14d
    rbx = t318;

    // 0x142655e4b: add r11d, r15d
    r11 = t314;

    // 0x142655e4e: sub ebx, r15d
    rbx = t318;

    // 0x142655e51: add ebx, 0x1d76122c
    rbx = t319;

    // 0x142655e5f: add ebx, r11d
    rbx = t314;

    // 0x142655e6e: shr rdx, 0x20
    rdx = t320;

    // 0x142655e72: sub edx, r10d
    rdx = t321;

    // 0x142655e75: imul edx, dword ptr [rbp - 0x18]
    rdx = t322;

    // 0x142655e79: add edx, r10d
    rdx = t323;

    // 0x142655e80: sub esi, edx
    rsi = t324;

    // 0x142655e86: shr rdi, 0x20
    rdi = t325;

    // 0x142655e8a: sub edi, edx
    rdi = t326;

    // 0x142655e8c: sub edi, esi
    rdi = t326;

    // 0x142655e9c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10005;

    // 0x142655eac: sub ebx, edx
    rbx = t327;

    // 0x142655eae: add edx, esi
    rdx = t323;

    // 0x142655eb0: sub ebx, esi
    rbx = t327;

    // 0x142655eb2: add edx, edi
    rdx = t323;

    // 0x142655eb4: sub ebx, edi
    rbx = t327;

    // 0x142655eba: add ebx, edx
    rbx = t323;

    // 0x142655ef9: add rsi, rdx
    rsi = v15621;

    // 0x142655f07: add r8, r13
    r8 = v15648;

    // 0x142655f0a: add r8, rcx
    r8 = v15656;

    // 0x142655f0d: add r8, qword ptr [rbp - 0x50]
    r8 = v15664;

    // 0x142655f11: add r8, qword ptr [rbp - 0x10]
    r8 = v15672;

    // 0x142655f22: add rax, qword ptr [rbp - 0x20]
    rax = t328;

    // 0x142655f2d: pop rbp
    rbp = v9976;

    // 0x14044ae08: mov rsp, r12
    rsp = v14507;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14522;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14535;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14548;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14234;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14688;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14909;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14958;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9397;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14987;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15022;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15738;

    // 0x14014ff7b: mov rax, rcx
    rax = v15732;

    // 0x14014ff88: mov r10, rsi
    r10 = v15866;

    // 0x14014ff8b: imul r10, r8
    r10 = t329;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15874;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t330;

    // 0x14014ff96: mov rcx, r10
    rcx = v15874;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t331;

    // 0x14014ff9d: shr rbx, cl
    rbx = t332;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15788;

    // 0x14014ffa3: xor rbx, r10
    rbx = t333;

    // 0x14014ffa6: imul rbx, r8
    rbx = t334;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t335;

    // 0x14014ffb1: or rax, r9
    rax = v15762;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t336;

    // 0x14014ffc9: neg rcx
    rcx = t337;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t338;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t339;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t340;

    // 0x14014fff8: imul rdx, rbx
    rdx = t341;

    // 0x140150003: sub r9, rdx
    r9 = t342;

    // 0x140150006: mov rdx, rax
    rdx = v15930;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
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
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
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

    // 0x14048820c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14160d648: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14160d656: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14160d668: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14160d67d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1408df5f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408df603: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1408df60f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x1408df61e: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x1408df6b0: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2996;

    // 0x1408df6e3: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3069;

    // 0x1408df6fa: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v2950;

    // 0x1408df72b: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3051;

    // 0x1408df741: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3188;

    // 0x1408df790: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xadac847930bb2be0;

    // 0x1408df796: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3296;

    // 0x1408df7c1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x196f2e17512b8882;

    // 0x1408df7c7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3347;

    // 0x1408df7f1: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe9b3cdf3e2700d2a;

    // 0x1408df803: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3421;

    // 0x1408df836: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v3471;

    // 0x1408df840: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x112e3b4;

    // 0x1408df84d: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3498;

    // 0x1408df869: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3419;

    // 0x1408df878: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3595;

    // 0x1408df884: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t427;
    *(uint8_t*)0x7fff001fed86 = t428;
    *(uint8_t*)0x7fff001fed85 = t429;
    *(uint8_t*)0x7fff001fed84 = t430;
    *(uint8_t*)0x7fff001fed83 = t431;
    *(uint8_t*)0x7fff001fed82 = t432;
    *(uint8_t*)0x7fff001fed81 = t433;
    *(uint64_t*)0x7fff001fed80 = v3608;

    // 0x1408df890: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t434;
    *(uint8_t*)0x7fff001fed7e = t435;
    *(uint8_t*)0x7fff001fed7d = t436;
    *(uint8_t*)0x7fff001fed7c = t437;
    *(uint8_t*)0x7fff001fed7b = t438;
    *(uint8_t*)0x7fff001fed7a = t439;
    *(uint8_t*)0x7fff001fed79 = t440;
    *(uint64_t*)0x7fff001fed78 = v3621;

    // 0x1408df89c: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t441;
    *(uint8_t*)0x7fff001fed8e = t442;
    *(uint8_t*)0x7fff001fed8d = t443;
    *(uint8_t*)0x7fff001fed8c = t444;
    *(uint8_t*)0x7fff001fed8b = t445;
    *(uint8_t*)0x7fff001fed8a = t446;
    *(uint8_t*)0x7fff001fed89 = t447;
    *(uint64_t*)0x7fff001fed88 = v3634;

    // 0x1408df8ab: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t448;
    *(uint8_t*)0x7fff001fecf6 = t449;
    *(uint8_t*)0x7fff001fecf5 = t450;
    *(uint8_t*)0x7fff001fecf4 = t451;
    *(uint8_t*)0x7fff001fecf3 = t452;
    *(uint8_t*)0x7fff001fecf2 = t453;
    *(uint8_t*)0x7fff001fecf1 = t454;
    *(uint64_t*)0x7fff001fecf0 = v3647;

    // 0x1408df8ba: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t455;
    *(uint8_t*)0x7fff001fed66 = t456;
    *(uint8_t*)0x7fff001fed65 = t457;
    *(uint8_t*)0x7fff001fed64 = t458;
    *(uint8_t*)0x7fff001fed63 = t459;
    *(uint8_t*)0x7fff001fed62 = t460;
    *(uint8_t*)0x7fff001fed61 = t461;
    *(uint64_t*)0x7fff001fed60 = v3660;

    // 0x1408df8c9: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t462;
    *(uint8_t*)0x7fff001fecce = t463;
    *(uint8_t*)0x7fff001feccd = t464;
    *(uint8_t*)0x7fff001feccc = t465;
    *(uint8_t*)0x7fff001feccb = t466;
    *(uint8_t*)0x7fff001fecca = t467;
    *(uint8_t*)0x7fff001fecc9 = t468;
    *(uint64_t*)0x7fff001fecc8 = v3673;

    // 0x1408df8d8: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t469;
    *(uint8_t*)0x7fff001fecee = t470;
    *(uint8_t*)0x7fff001feced = t471;
    *(uint8_t*)0x7fff001fecec = t472;
    *(uint8_t*)0x7fff001feceb = t473;
    *(uint8_t*)0x7fff001fecea = t474;
    *(uint8_t*)0x7fff001fece9 = t475;
    *(uint64_t*)0x7fff001fece8 = v3686;

    // 0x1408df8e7: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t476;
    *(uint8_t*)0x7fff001fece6 = t477;
    *(uint8_t*)0x7fff001fece5 = t478;
    *(uint8_t*)0x7fff001fece4 = t479;
    *(uint8_t*)0x7fff001fece3 = t480;
    *(uint8_t*)0x7fff001fece2 = t481;
    *(uint8_t*)0x7fff001fece1 = t482;
    *(uint64_t*)0x7fff001fece0 = v3699;

    // 0x1408df8f6: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t483;
    *(uint8_t*)0x7fff001fecde = t484;
    *(uint8_t*)0x7fff001fecdd = t485;
    *(uint8_t*)0x7fff001fecdc = t486;
    *(uint8_t*)0x7fff001fecdb = t487;
    *(uint8_t*)0x7fff001fecda = t488;
    *(uint8_t*)0x7fff001fecd9 = t489;
    *(uint64_t*)0x7fff001fecd8 = v3712;

    // 0x1408df905: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t490;
    *(uint8_t*)0x7fff001fecd6 = t491;
    *(uint8_t*)0x7fff001fecd5 = t492;
    *(uint8_t*)0x7fff001fecd4 = t493;
    *(uint8_t*)0x7fff001fecd3 = t494;
    *(uint8_t*)0x7fff001fecd2 = t495;
    *(uint8_t*)0x7fff001fecd1 = t496;
    *(uint64_t*)0x7fff001fecd0 = v3725;

    // 0x1408df914: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v3738;

    // 0x1408df94a: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3322;

    // 0x1408df9bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3935;

    // 0x1408df9e0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3978;

    // 0x1408df9f7: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4033;

    // 0x1408dfa06: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3753;

    // 0x1408dfa2f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4103;

    // 0x1408dfa6b: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4180;

    // 0x1408dfab2: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfabf: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1408dfacf: cmp edx, 0x950e3d
    *(bytes<0>*)<sym> = 0xffecf2d3;

    // 0x1408dfae9: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfb0d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4407;

    // 0x1408dfb5b: cmp qword ptr [rbp - 0x50], rax
    *(bytes<0>*)<sym> = v4103;

    // 0x1408dfb63: cmp r9, rax
    *(bytes<0>*)<sym> = v4212;

    // 0x1408dfb7a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfb81: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfba1: cmp r15d, 0x23c5b9
    *(bytes<0>*)<sym> = 0xa7b86c;

    // 0x1408dfbae: cmp ebx, 0x584795
    *(bytes<0>*)<sym> = 0xffa7b86c;

    // 0x1408dfbc9: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfbe8: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfc26: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4821;

    // 0x1408dfce0: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5040;

    // 0x1408dfce4: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4750;

    // 0x1408dfd0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5108;

    // 0x1408dfd75: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfd90: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfd98: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0xff950e3d;

    // 0x1408dfde6: cmp qword ptr [rbp - 0x10], rcx
    *(bytes<0>*)<sym> = v5108;

    // 0x1408dfdee: cmp r8, rcx
    *(bytes<0>*)<sym> = v5214;

    // 0x1408dfe0e: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfe16: test r13d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfe44: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfe53: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408dfe5f: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x23c5ba;

    // 0x1408dfeaa: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5694;

    // 0x1408dfee7: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5806;

    // 0x1408dff89: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v5994;

    // 0x1408dffb2: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1408e0048: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa8cc51bebd9c567d;

    // 0x1408e004e: mov dword ptr [rbp - 0x14], ecx
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x1408e0088: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v6300;

    // 0x1408e0126: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6503;

    // 0x1408e0146: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe476426669da4c87;

    // 0x1408e018c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7227674e8b8d5487;

    // 0x1408e01d3: mov qword ptr [rcx + rdx], r15
    *(uint64_t*)0x7fff001fecb8 = v6701;

    // 0x1408e01eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2defd5d940283fb2;

    // 0x1408e0225: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v6799;

    // 0x1408e0236: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v6828;

    // 0x1408e0246: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v6535;

    // 0x1408e028e: mov ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x1408e02bd: mov ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x1408e02cd: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v7018;

    // 0x1408e02e2: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7044;

    // 0x1408e02fa: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7069;

    // 0x1408e0311: cmp rbx, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x1408e0318: mov dword ptr [rbp - 0x88], edi
    *(uint32_t*)0x7fff001feda8 = t500;

    // 0x1408e0348: mov ecx, edx
    *(bytes<0>*)<sym> = t501;

    // 0x1408e0354: mov ebx, edi
    *(bytes<0>*)<sym> = t500;

    // 0x1408e0367: cmp r14, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x1408e036d: mov edi, edx
    *(bytes<0>*)<sym> = t503;

    // 0x1408e036f: mov dword ptr [rbp - 0xf4], edx
    *(uint8_t*)0x7fff001fed3c = t504;
    *(uint32_t*)0x7fff001fed3c = t503;

    // 0x1408e039b: mov ecx, r11d
    *(bytes<0>*)<sym> = t505;

    // 0x1408e03b3: mov qword ptr [rcx + r11], r10
    *(uint64_t*)0x7fff001fecb8 = v7274;

    // 0x1408e03cb: cmp r14, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x1408e03d6: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = t507;

    // 0x1408e03db: and ecx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x1408e03e2: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7336;

    // 0x1408e0406: mov ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x1408e0415: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t510;
    *(uint8_t*)0x7fff001fedb6 = t511;
    *(uint8_t*)0x7fff001fedb5 = t512;
    *(uint8_t*)0x7fff001fedb4 = t513;
    *(uint8_t*)0x7fff001fedb3 = t514;
    *(uint8_t*)0x7fff001fedb2 = t515;
    *(uint8_t*)0x7fff001fedb1 = t516;
    *(uint64_t*)0x7fff001fedb0 = v7410;

    // 0x1408e0486: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v7559;

    // 0x1408e0491: mov eax, r12d
    *(bytes<0>*)<sym> = t517;

    // 0x1408e0494: and eax, 0xd10b5
    *(bytes<0>*)<sym> = t518;

    // 0x1408e0499: add eax, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1408e049b: lea ebx, [r12 - 0x72ef4b]
    *(bytes<0>*)<sym> = t520;

    // 0x1408e04a8: and ebx, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x1408e04aa: neg eax
    *(bytes<0>*)<sym> = t522;

    // 0x1408e04ac: lea r11d, [r12 + rax]
    *(bytes<0>*)<sym> = t523;

    // 0x1408e04b0: add r11d, 0xff8d10b5
    *(bytes<0>*)<sym> = t524;

    // 0x1408e04b7: and r11d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1408e04cd: and ecx, 0x1c5b17
    *(bytes<0>*)<sym> = t526;

    // 0x1408e04d5: cmp ebx, 0x8d10b5
    *(bytes<0>*)<sym> = t527;

    // 0x1408e04e1: cmp r11d, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x1408e04e7: lea r9d, [rsi + r8]
    *(bytes<0>*)<sym> = t529;

    // 0x1408e04eb: add r9d, 0xff8e2d8b
    *(bytes<0>*)<sym> = t530;

    // 0x1408e04f5: and ebx, edi
    *(bytes<0>*)<sym> = t531;

    // 0x1408e04f7: sub r9d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x1408e04fa: sub r9d, edx
    *(bytes<0>*)<sym> = t533;

    // 0x1408e04fd: and edi, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x1408e0507: lea eax, [rsi + r8]
    *(bytes<0>*)<sym> = t529;

    // 0x1408e0519: and r10d, 0x19ead
    *(bytes<0>*)<sym> = t535;

    // 0x1408e0523: cmp ebx, 0x8e2d8b
    *(bytes<0>*)<sym> = t536;

    // 0x1408e0530: test eax, 0xffffff
    *(bytes<0>*)<sym> = t537;

    // 0x1408e0539: and r9d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x1408e053c: or r9d, r14d
    *(bytes<0>*)<sym> = t539;

    // 0x1408e0541: add ecx, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1408e0547: and esi, edx
    *(bytes<0>*)<sym> = t541;

    // 0x1408e054b: cmp edi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x1408e0550: or ecx, esi
    *(bytes<0>*)<sym> = t543;

    // 0x1408e0552: add ecx, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x1408e0555: add r9d, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x1408e0558: sub r9d, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x1408e0568: add r9d, 0xffffcf56
    *(bytes<0>*)<sym> = t547;

    // 0x1408e0596: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v7976;

    // 0x1408e05de: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v8019;

    // 0x1408e0600: mov qword ptr [rdi], r13
    *(uint64_t*)0x7fff001fee40 = v7567;

    // 0x1408e0603: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v8108;

    // 0x1408e0648: and r9d, 0x70cd01
    *(bytes<0>*)<sym> = t555;

    // 0x1408e064f: cmp r8, rsi
    *(bytes<0>*)<sym> = t556;

    // 0x1408e0652: adc eax, 0
    *(bytes<0>*)<sym> = t557;

    // 0x1408e0658: cmp r8, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x1408e065b: sbb eax, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x1408e065e: add eax, 0x386680
    *(bytes<0>*)<sym> = t560;

    // 0x1408e066a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t561;
    *(uint8_t*)0x7fff001fedce = t562;
    *(uint8_t*)0x7fff001fedcd = t563;
    *(uint8_t*)0x7fff001fedcc = t564;
    *(uint8_t*)0x7fff001fedcb = t565;
    *(uint8_t*)0x7fff001fedca = t566;
    *(uint8_t*)0x7fff001fedc9 = t567;
    *(uint64_t*)0x7fff001fedc8 = v8276;

    // 0x1408e0678: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v7553;

    // 0x1408e0683: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t568;
    *(uint8_t*)0x7fff001fee76 = t569;
    *(uint8_t*)0x7fff001fee75 = t570;
    *(uint8_t*)0x7fff001fee74 = t571;
    *(uint8_t*)0x7fff001fee73 = t572;
    *(uint8_t*)0x7fff001fee72 = t573;
    *(uint8_t*)0x7fff001fee71 = t574;
    *(uint64_t*)0x7fff001fee70 = v8319;

    // 0x1408e069e: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t575;
    *(uint8_t*)0x7fff001fee96 = t576;
    *(uint8_t*)0x7fff001fee95 = t577;
    *(uint8_t*)0x7fff001fee94 = t578;
    *(uint8_t*)0x7fff001fee93 = t579;
    *(uint8_t*)0x7fff001fee92 = t580;
    *(uint8_t*)0x7fff001fee91 = t581;
    *(uint64_t*)0x7fff001fee90 = v8372;

    // 0x1408e06da: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8424;

    // 0x1408e06e8: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v8444;

    // 0x1408e0723: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v8528;

    // 0x1408e073b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8556;

    // 0x1408e0749: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v8587;

    // 0x1408e0758: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8616;

    // 0x1408e076a: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v8646;

    // 0x1408e07e0: mov qword ptr [r11 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t582;
    *(uint8_t*)0x7fff001feece = t583;
    *(uint8_t*)0x7fff001feecd = t584;
    *(uint8_t*)0x7fff001feecc = t585;
    *(uint8_t*)0x7fff001feecb = t586;
    *(uint8_t*)0x7fff001feeca = t587;
    *(uint8_t*)0x7fff001feec9 = t588;
    *(uint64_t*)0x7fff001feec8 = v8809;

    // 0x1408e082a: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v8906;

    // 0x1408e0961: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9224;

    // 0x1408e0996: mov qword ptr [rsi + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v9294;

    // 0x1408e09b7: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t596;
    *(uint8_t*)0x7fff001fef66 = t597;
    *(uint8_t*)0x7fff001fef65 = t598;
    *(uint8_t*)0x7fff001fef64 = t599;
    *(uint8_t*)0x7fff001fef63 = t600;
    *(uint8_t*)0x7fff001fef62 = t601;
    *(uint8_t*)0x7fff001fef61 = t602;
    *(uint64_t*)0x7fff001fef60 = v9362;

    // 0x1408e09d3: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t603;
    *(uint8_t*)0x7fff001fef96 = t604;
    *(uint8_t*)0x7fff001fef95 = t605;
    *(uint8_t*)0x7fff001fef94 = t606;
    *(uint8_t*)0x7fff001fef93 = t607;
    *(uint8_t*)0x7fff001fef92 = t608;
    *(uint8_t*)0x7fff001fef91 = t609;
    *(uint64_t*)0x7fff001fef90 = v9397;

    // 0x1408e09ff: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t610;
    *(uint8_t*)0x7fff001fef9e = t611;
    *(uint8_t*)0x7fff001fef9d = t612;
    *(uint8_t*)0x7fff001fef9c = t613;
    *(uint8_t*)0x7fff001fef9b = t614;
    *(uint8_t*)0x7fff001fef9a = t615;
    *(uint8_t*)0x7fff001fef99 = t616;
    *(uint64_t*)0x7fff001fef98 = v9442;

    // 0x1408e0a33: mov qword ptr [rsi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t617;
    *(uint8_t*)0x7fff001fefb6 = t618;
    *(uint8_t*)0x7fff001fefb5 = t619;
    *(uint8_t*)0x7fff001fefb4 = t620;
    *(uint8_t*)0x7fff001fefb3 = t621;
    *(uint8_t*)0x7fff001fefb2 = t622;
    *(uint8_t*)0x7fff001fefb1 = t623;
    *(uint64_t*)0x7fff001fefb0 = v9507;

    // 0x1408e0a48: mov ecx, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t503;

    // 0x1408e0a50: mov r10d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t500;

    // 0x1408e0a57: and r10d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t624;

    // 0x1408e0b08: mov dword ptr [r12 + 0x1a4], ecx
    *(uint32_t*)0x7fff001fefe4 = 0xc608a75a;

    // 0x1408e0b28: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t625;
    *(uint8_t*)0x7fff001fefee = t626;
    *(uint8_t*)0x7fff001fefed = t627;
    *(uint8_t*)0x7fff001fefec = t628;
    *(uint8_t*)0x7fff001fefeb = t629;
    *(uint8_t*)0x7fff001fefea = t630;
    *(uint8_t*)0x7fff001fefe9 = t631;
    *(uint64_t*)0x7fff001fefe8 = v9839;

    // 0x142654da7: push rbp
    *(uint8_t*)0x7fff001fee37 = t632;
    *(uint8_t*)0x7fff001fee36 = t633;
    *(uint8_t*)0x7fff001fee35 = t634;
    *(uint8_t*)0x7fff001fee34 = t635;
    *(uint8_t*)0x7fff001fee33 = t636;
    *(uint8_t*)0x7fff001fee32 = t637;
    *(uint8_t*)0x7fff001fee31 = t638;
    *(uint64_t*)0x7fff001fee30 = v9976;

    // 0x142654dfe: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xed13bd73054dd38f;

    // 0x142654e12: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xed13bd73054dd390;

    // 0x142654e26: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd734f2a5782cef8;

    // 0x142654e30: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10098;

    // 0x142654e44: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd734f2a5782cef7;

    // 0x142654e4b: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10130;

    // 0x142654e5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10079;

    // 0x142654e69: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xb9;
    *(uint8_t*)0x7fff001fedd6 = 0xbc;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0xed;
    *(uint64_t*)0x7fff001fedd0 = v10169;

    // 0x142654e80: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v10005;

    // 0x142654ea7: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xcb;
    *(uint8_t*)0x7fff001fedde = 0x8;
    *(uint8_t*)0x7fff001feddd = 0xe8;
    *(uint8_t*)0x7fff001feddc = 0xdc;
    *(uint64_t*)0x7fff001fedd8 = v10258;

    // 0x142654ed2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xd5;
    *(uint8_t*)0x7fff001fedee = 0x98;
    *(uint8_t*)0x7fff001feded = 0x68;
    *(uint8_t*)0x7fff001fedec = 0x50;
    *(uint64_t*)0x7fff001fede8 = v10316;

    // 0x142654f04: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x4f;
    *(uint8_t*)0x7fff001fedbe = 0x13;
    *(uint8_t*)0x7fff001fedbd = 0xb3;
    *(uint8_t*)0x7fff001fedbc = 0x71;
    *(uint8_t*)0x7fff001fedbb = 0xc3;
    *(uint8_t*)0x7fff001fedba = 0x34;
    *(uint8_t*)0x7fff001fedb9 = 0x80;
    *(uint64_t*)0x7fff001fedb8 = v10007;

    // 0x142654f2e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7192a0622f63c136;

    // 0x142654f3c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10443;

    // 0x142654f4b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t639;
    *(uint8_t*)0x7fff001fee1e = t640;
    *(uint8_t*)0x7fff001fee1d = t641;
    *(uint8_t*)0x7fff001fee1c = t642;
    *(uint8_t*)0x7fff001fee1b = t643;
    *(uint8_t*)0x7fff001fee1a = t644;
    *(uint8_t*)0x7fff001fee19 = t645;
    *(uint64_t*)0x7fff001fee18 = v10441;

    // 0x142654f5a: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v10478;

    // 0x142654f7c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10530;

    // 0x142654fb2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10597;

    // 0x142654fd7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10655;

    // 0x142654fe6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10682;

    // 0x142654ff8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10699;

    // 0x142655007: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10733;

    // 0x14265500b: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v9526;

    // 0x14265501b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x142655020: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142655028: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265502d: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142655053: and ecx, ebx
    *(bytes<0>*)<sym> = t646;

    // 0x142655061: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10885;

    // 0x142655065: mov ecx, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x142655067: shr ecx, 0x15
    *(bytes<0>*)<sym> = t648;

    // 0x142655071: mov esi, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x142655091: cmp qword ptr [rbp - 0x68], r9
    *(bytes<0>*)<sym> = v10530;

    // 0x1426550ae: cmp rdi, r9
    *(bytes<0>*)<sym> = v10615;

    // 0x14265511b: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142655133: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265513f: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142655147: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142655172: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v11376;

    // 0x1426551e4: mov ecx, edx
    *(bytes<0>*)<sym> = t650;

    // 0x1426551f4: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v11510;

    // 0x142655225: mov ecx, edx
    *(bytes<0>*)<sym> = t651;

    // 0x142655257: mov ecx, edx
    *(bytes<0>*)<sym> = t652;

    // 0x142655266: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t653;
    *(uint8_t*)0x7fff001fecbe = t654;
    *(uint8_t*)0x7fff001fecbd = t655;
    *(uint8_t*)0x7fff001fecbc = t656;
    *(uint8_t*)0x7fff001fecbb = t657;
    *(uint8_t*)0x7fff001fecba = t658;
    *(uint8_t*)0x7fff001fecb9 = t659;
    *(uint64_t*)0x7fff001fecb8 = v11656;

    // 0x142655287: cmp r9, rcx
    *(bytes<0>*)<sym> = t660;

    // 0x14265528d: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t661;
    *(uint8_t*)0x7fff001fee2e = t661;

    // 0x1426552a0: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t662;
    *(uint8_t*)0x7fff001fee26 = t663;
    *(uint8_t*)0x7fff001fee25 = t664;
    *(uint8_t*)0x7fff001fee24 = t665;
    *(uint8_t*)0x7fff001fee23 = t666;
    *(uint8_t*)0x7fff001fee22 = t667;
    *(uint8_t*)0x7fff001fee21 = t668;
    *(uint64_t*)0x7fff001fee20 = v11544;

    // 0x1426552ba: mov ecx, edx
    *(bytes<0>*)<sym> = t669;

    // 0x1426552d5: cmp r10, rcx
    *(bytes<0>*)<sym> = t670;

    // 0x1426552db: mov r11d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x1426552de: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = t671;

    // 0x142655304: mov ecx, edx
    *(bytes<0>*)<sym> = t672;

    // 0x142655322: cmp r10, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x142655329: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xc1;
    *(uint8_t*)0x7fff001fedc6 = 0x36;
    *(uint8_t*)0x7fff001fedc5 = 0x86;
    *(uint8_t*)0x7fff001fedc4 = 0x53;
    *(uint8_t*)0x7fff001fedc3 = 0x8;
    *(uint8_t*)0x7fff001fedc2 = 0x79;
    *(uint8_t*)0x7fff001fedc1 = 0x50;
    *(uint64_t*)0x7fff001fedc0 = v11894;

    // 0x142655332: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t674;
    *(uint8_t*)0x7fff001fedfe = t675;
    *(uint8_t*)0x7fff001fedfd = t676;
    *(uint8_t*)0x7fff001fedfc = t677;
    *(uint8_t*)0x7fff001fedfb = t678;
    *(uint8_t*)0x7fff001fedfa = t679;
    *(uint8_t*)0x7fff001fedf9 = t680;
    *(uint64_t*)0x7fff001fedf8 = v11907;

    // 0x14265533b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t681;
    *(uint8_t*)0x7fff001fedf6 = t682;
    *(uint8_t*)0x7fff001fedf5 = t683;
    *(uint8_t*)0x7fff001fedf4 = t684;
    *(uint8_t*)0x7fff001fedf3 = t685;
    *(uint8_t*)0x7fff001fedf2 = t686;
    *(uint8_t*)0x7fff001fedf1 = t687;
    *(uint64_t*)0x7fff001fedf0 = v11920;

    // 0x142655347: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t688;
    *(uint8_t*)0x7fff001fed7e = t689;
    *(uint8_t*)0x7fff001fed7d = t690;
    *(uint8_t*)0x7fff001fed7c = t691;
    *(uint8_t*)0x7fff001fed7b = t692;
    *(uint8_t*)0x7fff001fed7a = t693;
    *(uint8_t*)0x7fff001fed79 = t694;
    *(uint64_t*)0x7fff001fed78 = v11933;

    // 0x142655356: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t695;
    *(uint8_t*)0x7fff001fecee = t696;
    *(uint8_t*)0x7fff001feced = t697;
    *(uint8_t*)0x7fff001fecec = t698;
    *(uint8_t*)0x7fff001feceb = t699;
    *(uint8_t*)0x7fff001fecea = t700;
    *(uint8_t*)0x7fff001fece9 = t701;
    *(uint64_t*)0x7fff001fece8 = v11946;

    // 0x142655365: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t702;
    *(uint8_t*)0x7fff001fecd6 = t703;
    *(uint8_t*)0x7fff001fecd5 = t704;
    *(uint8_t*)0x7fff001fecd4 = t705;
    *(uint8_t*)0x7fff001fecd3 = t706;
    *(uint8_t*)0x7fff001fecd2 = t707;
    *(uint8_t*)0x7fff001fecd1 = t708;
    *(uint64_t*)0x7fff001fecd0 = v11959;

    // 0x142655374: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t709;
    *(uint8_t*)0x7fff001fed1e = t710;
    *(uint8_t*)0x7fff001fed1d = t711;
    *(uint8_t*)0x7fff001fed1c = t712;
    *(uint8_t*)0x7fff001fed1b = t713;
    *(uint8_t*)0x7fff001fed1a = t714;
    *(uint8_t*)0x7fff001fed19 = t715;
    *(uint64_t*)0x7fff001fed18 = v11972;

    // 0x142655383: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t716;
    *(uint8_t*)0x7fff001fedce = t717;
    *(uint8_t*)0x7fff001fedcd = t718;
    *(uint8_t*)0x7fff001fedcc = t719;
    *(uint8_t*)0x7fff001fedcb = t720;
    *(uint8_t*)0x7fff001fedca = t721;
    *(uint8_t*)0x7fff001fedc9 = t722;
    *(uint64_t*)0x7fff001fedc8 = v11985;

    // 0x14265538f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t723;
    *(uint8_t*)0x7fff001fecce = t724;
    *(uint8_t*)0x7fff001feccd = t725;
    *(uint8_t*)0x7fff001feccc = t726;
    *(uint8_t*)0x7fff001feccb = t727;
    *(uint8_t*)0x7fff001fecca = t728;
    *(uint8_t*)0x7fff001fecc9 = t729;
    *(uint64_t*)0x7fff001fecc8 = v11998;

    // 0x1426553a8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12015;

    // 0x1426553c9: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t730;
    *(uint32_t*)0x7fff001fed84 = t731;

    // 0x1426553cf: movzx esi, al
    *(bytes<0>*)<sym> = t732;
    *(bytes<0>*)<sym> = t733;

    // 0x1426553d2: and esi, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x14265544b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xa6;

    // 0x14265545d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12213;

    // 0x14265548e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x1;
    *(uint8_t*)0x7fff001fed2e = 0x9e;
    *(uint8_t*)0x7fff001fed2d = 0x15;
    *(uint8_t*)0x7fff001fed2c = 0xa8;
    *(uint8_t*)0x7fff001fed2b = 0x8;
    *(uint8_t*)0x7fff001fed2a = 0x19;
    *(uint8_t*)0x7fff001fed29 = 0xac;
    *(uint64_t*)0x7fff001fed28 = v12269;

    // 0x1426554e5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x32;
    *(uint8_t*)0x7fff001fed36 = 0x2d;
    *(uint8_t*)0x7fff001fed35 = 0x86;
    *(uint8_t*)0x7fff001fed34 = 0x66;
    *(uint8_t*)0x7fff001fed33 = 0xed;
    *(uint8_t*)0x7fff001fed32 = 0x31;
    *(uint8_t*)0x7fff001fed31 = 0x9b;
    *(uint64_t*)0x7fff001fed30 = v12378;

    // 0x1426554f2: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142655505: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12135;

    // 0x142655540: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x2a;
    *(uint8_t*)0x7fff001fed3e = 0xed;
    *(uint8_t*)0x7fff001fed3d = 0x12;
    *(uint8_t*)0x7fff001fed3c = 0x4c;
    *(uint8_t*)0x7fff001fed3b = 0x93;
    *(uint8_t*)0x7fff001fed3a = 0xe2;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v12489;

    // 0x14265554d: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x142655587: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12571;

    // 0x142655598: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x9c;
    *(uint8_t*)0x7fff001fece6 = 0x1c;
    *(uint8_t*)0x7fff001fece5 = 0x67;
    *(uint8_t*)0x7fff001fece4 = 0xb3;
    *(uint8_t*)0x7fff001fece3 = 0xdc;
    *(uint8_t*)0x7fff001fece2 = 0x7b;
    *(uint8_t*)0x7fff001fece1 = 0xd5;
    *(uint64_t*)0x7fff001fece0 = v12602;

    // 0x1426555e6: mov ecx, edx
    *(bytes<0>*)<sym> = t735;

    // 0x14265561f: mov ecx, edx
    *(bytes<0>*)<sym> = t736;

    // 0x142655647: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12814;

    // 0x142655664: cmp r8, rcx
    *(bytes<0>*)<sym> = t737;

    // 0x14265566a: mov ebx, edx
    *(bytes<0>*)<sym> = t738;

    // 0x14265566c: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = t738;

    // 0x142655695: mov ecx, edx
    *(bytes<0>*)<sym> = t739;

    // 0x1426556b2: cmp r15, rcx
    *(bytes<0>*)<sym> = t740;

    // 0x1426556b8: mov esi, edx
    *(bytes<0>*)<sym> = t741;

    // 0x1426556ba: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t741;

    // 0x1426556e6: mov ecx, edx
    *(bytes<0>*)<sym> = t742;

    // 0x1426556fd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13021;

    // 0x142655710: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13038;

    // 0x142655728: cmp r15, rcx
    *(bytes<0>*)<sym> = t743;

    // 0x142655733: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t744;
    *(uint32_t*)0x7fff001fed94 = t745;

    // 0x14265573b: and edx, ecx
    *(bytes<0>*)<sym> = t746;

    // 0x14265573f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13100;

    // 0x142655766: mov ecx, edx
    *(bytes<0>*)<sym> = t747;

    // 0x142655775: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t748;
    *(uint8_t*)0x7fff001fecfe = t749;
    *(uint8_t*)0x7fff001fecfd = t750;
    *(uint8_t*)0x7fff001fecfc = t751;
    *(uint8_t*)0x7fff001fecfb = t752;
    *(uint8_t*)0x7fff001fecfa = t753;
    *(uint8_t*)0x7fff001fecf9 = t754;
    *(uint64_t*)0x7fff001fecf8 = v13174;

    // 0x142655785: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12831;

    // 0x14265582b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13389;

    // 0x142655843: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x388b89b7b9e79497;

    // 0x142655891: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe306efadb00f33da;

    // 0x14265589a: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1426558dc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x111f0860cdb14b23;

    // 0x1426558e7: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142655927: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x35;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0x8;
    *(uint8_t*)0x7fff001fed0c = 0x15;
    *(uint8_t*)0x7fff001fed0b = 0x42;
    *(uint8_t*)0x7fff001fed0a = 0x12;
    *(uint8_t*)0x7fff001fed09 = 0xf4;
    *(uint64_t*)0x7fff001fed08 = v13692;

    // 0x142655969: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13674;

    // 0x14265598a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t755;
    *(uint8_t*)0x7fff001fee16 = t756;
    *(uint8_t*)0x7fff001fee15 = t757;
    *(uint8_t*)0x7fff001fee14 = t758;
    *(uint8_t*)0x7fff001fee13 = t759;
    *(uint8_t*)0x7fff001fee12 = t760;
    *(uint8_t*)0x7fff001fee11 = t761;
    *(uint64_t*)0x7fff001fee10 = v13825;

    // 0x142655a02: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13971;

    // 0x142655a20: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13969;

    // 0x142655a2e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t762;
    *(uint8_t*)0x7fff001fedf6 = t763;
    *(uint8_t*)0x7fff001fedf5 = t764;
    *(uint8_t*)0x7fff001fedf4 = t765;
    *(uint8_t*)0x7fff001fedf3 = t766;
    *(uint8_t*)0x7fff001fedf2 = t767;
    *(uint8_t*)0x7fff001fedf1 = t768;
    *(uint64_t*)0x7fff001fedf0 = v14047;

    // 0x142655a47: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v14082;

    // 0x142655a71: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14137;

    // 0x142655ad5: or eax, esi
    *(bytes<0>*)<sym> = t769;

    // 0x142655ad7: lea edx, [rdi + rsi]
    *(bytes<0>*)<sym> = t769;

    // 0x142655aec: and ebx, r12d
    *(bytes<0>*)<sym> = t770;

    // 0x142655b0c: lea r9d, [rsi + r10]
    *(bytes<0>*)<sym> = t771;

    // 0x142655b10: or esi, r10d
    *(bytes<0>*)<sym> = t771;

    // 0x142655b15: cmp eax, ebx
    *(bytes<0>*)<sym> = t772;

    // 0x142655b1e: cmp edx, ebx
    *(bytes<0>*)<sym> = t772;

    // 0x142655b24: add r9d, edi
    *(bytes<0>*)<sym> = t773;

    // 0x142655b2a: and eax, r12d
    *(bytes<0>*)<sym> = t774;

    // 0x142655b2d: sub r9d, esi
    *(bytes<0>*)<sym> = t775;

    // 0x142655b30: sub r9d, r8d
    *(bytes<0>*)<sym> = t776;

    // 0x142655b33: and r12d, r9d
    *(bytes<0>*)<sym> = t777;

    // 0x142655b4e: cmp r13d, eax
    *(bytes<0>*)<sym> = t778;

    // 0x142655b55: add r10d, edi
    *(bytes<0>*)<sym> = t779;

    // 0x142655b58: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t780;

    // 0x142655b69: cmp r12d, eax
    *(bytes<0>*)<sym> = t781;

    // 0x142655b77: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t782;
    *(uint8_t*)0x7fff001fee46 = t783;
    *(uint8_t*)0x7fff001fee45 = t784;
    *(uint8_t*)0x7fff001fee44 = t785;
    *(uint8_t*)0x7fff001fee43 = t786;
    *(uint8_t*)0x7fff001fee42 = t787;
    *(uint8_t*)0x7fff001fee41 = t788;
    *(uint64_t*)0x7fff001fee40 = v14509;

    // 0x142655b7f: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14522;

    // 0x142655b88: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t789;
    *(uint8_t*)0x7fff001fee76 = t790;
    *(uint8_t*)0x7fff001fee75 = t791;
    *(uint8_t*)0x7fff001fee74 = t792;
    *(uint8_t*)0x7fff001fee73 = t793;
    *(uint8_t*)0x7fff001fee72 = t794;
    *(uint8_t*)0x7fff001fee71 = t795;
    *(uint64_t*)0x7fff001fee70 = v14535;

    // 0x142655b91: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14548;

    // 0x142655b96: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t796;
    *(uint8_t*)0x7fff001feece = t797;
    *(uint8_t*)0x7fff001feecd = t798;
    *(uint8_t*)0x7fff001feecc = t799;
    *(uint8_t*)0x7fff001feecb = t800;
    *(uint8_t*)0x7fff001feeca = t801;
    *(uint8_t*)0x7fff001feec9 = t802;
    *(uint64_t*)0x7fff001feec8 = v14234;

    // 0x142655ba1: add esi, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x142655ba4: neg esi
    *(bytes<0>*)<sym> = t804;

    // 0x142655ba6: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t805;

    // 0x142655bce: movzx eax, r14b
    *(bytes<0>*)<sym> = t806;
    *(bytes<0>*)<sym> = t807;

    // 0x142655bea: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t808;
    *(uint8_t*)0x7fff001fef2e = t809;
    *(uint8_t*)0x7fff001fef2d = t810;
    *(uint8_t*)0x7fff001fef2c = t811;
    *(uint8_t*)0x7fff001fef2b = t812;
    *(uint8_t*)0x7fff001fef2a = t813;
    *(uint8_t*)0x7fff001fef29 = t814;
    *(uint64_t*)0x7fff001fef28 = v14688;

    // 0x142655c93: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14828;

    // 0x142655caf: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14863;

    // 0x142655cc7: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14909;

    // 0x142655cf9: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t815;
    *(uint8_t*)0x7fff001fef66 = t816;
    *(uint8_t*)0x7fff001fef65 = t817;
    *(uint8_t*)0x7fff001fef64 = t818;
    *(uint8_t*)0x7fff001fef63 = t819;
    *(uint8_t*)0x7fff001fef62 = t820;
    *(uint8_t*)0x7fff001fef61 = t821;
    *(uint64_t*)0x7fff001fef60 = v14958;

    // 0x142655d0f: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t822;
    *(uint8_t*)0x7fff001fef9e = t823;
    *(uint8_t*)0x7fff001fef9d = t824;
    *(uint8_t*)0x7fff001fef9c = t825;
    *(uint8_t*)0x7fff001fef9b = t826;
    *(uint8_t*)0x7fff001fef9a = t827;
    *(uint8_t*)0x7fff001fef99 = t828;
    *(uint64_t*)0x7fff001fef98 = v14987;

    // 0x142655d2f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15022;

    // 0x142655d4f: mov esi, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t731;

    // 0x142655d59: movzx esi, sil
    *(bytes<0>*)<sym> = t829;
    *(bytes<0>*)<sym> = t830;

    // 0x142655d5d: mov r14d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t671;

    // 0x142655d61: and r14d, esi
    *(bytes<0>*)<sym> = t831;

    // 0x142655d64: mov dword ptr [rbp - 0x18], r14d
    *(uint8_t*)0x7fff001fee1b = t832;
    *(uint8_t*)0x7fff001fee1a = t833;
    *(uint8_t*)0x7fff001fee19 = t834;
    *(uint32_t*)0x7fff001fee18 = v15078;

    // 0x142655d82: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142655d99: mov ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t745;

    // 0x142655da5: mov edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t738;

    // 0x142655da8: and edi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t835;

    // 0x142655db0: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142655df3: mov dword ptr [rbp - 0x48], r9d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142655e14: mov r11d, edx
    *(bytes<0>*)<sym> = t836;

    // 0x142655e17: sub r11d, r10d
    *(bytes<0>*)<sym> = t837;

    // 0x142655e1a: imul r11d, r14d
    *(bytes<0>*)<sym> = t838;

    // 0x142655e1e: add r11d, r10d
    *(bytes<0>*)<sym> = t839;

    // 0x142655e24: sub r14d, r11d
    *(bytes<0>*)<sym> = t840;

    // 0x142655e2b: mov r15d, edi
    *(bytes<0>*)<sym> = t841;

    // 0x142655e2e: sub r15d, r11d
    *(bytes<0>*)<sym> = t842;

    // 0x142655e37: sub ebx, r11d
    *(bytes<0>*)<sym> = t843;

    // 0x142655e51: add ebx, 0x1d76122c
    *(bytes<0>*)<sym> = t844;

    // 0x142655e62: mov dword ptr [r12 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t845;
    *(uint8_t*)0x7fff001fefda = t846;
    *(uint8_t*)0x7fff001fefd9 = t847;
    *(uint32_t*)0x7fff001fefd8 = v15288;

    // 0x142655e72: sub edx, r10d
    *(bytes<0>*)<sym> = t848;

    // 0x142655e75: imul edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t849;

    // 0x142655e79: add edx, r10d
    *(bytes<0>*)<sym> = t850;

    // 0x142655e80: sub esi, edx
    *(bytes<0>*)<sym> = t851;

    // 0x142655e8a: sub edi, edx
    *(bytes<0>*)<sym> = t852;

    // 0x142655eac: sub ebx, edx
    *(bytes<0>*)<sym> = t853;

    // 0x142655ebc: mov dword ptr [r12 + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = t854;
    *(uint8_t*)0x7fff001fefde = t855;
    *(uint8_t*)0x7fff001fefdd = t856;
    *(uint8_t*)0x7fff001fefdc = t857;
    *(uint32_t*)0x7fff001fefdc = v15444;

    // 0x142655ec8: mov dword ptr [r12 + 0x1a0], r10d
    *(uint32_t*)0x7fff001fefe0 = 0x97d52c18;

    // 0x142655efc: mov qword ptr [r12 + 0x1a4], rsi
    *(uint64_t*)0x7fff001fefe4 = v15629;

    // 0x14044ae0b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x14044ae10;

    // 0x14044ae18: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x14044ae1c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v15744;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t858;
    *(uint8_t*)0x7fff001fefee = t859;
    *(uint8_t*)0x7fff001fefed = t860;
    *(uint8_t*)0x7fff001fefec = t861;
    *(uint8_t*)0x7fff001fefeb = t862;
    *(uint8_t*)0x7fff001fefea = t863;
    *(uint8_t*)0x7fff001fefe9 = t864;
    *(uint64_t*)0x7fff001fefe8 = v15752;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t865;
    *(uint8_t*)0x7fff001fefe6 = t866;
    *(uint8_t*)0x7fff001fefe5 = t867;
    *(uint8_t*)0x7fff001fefe3 = t868;
    *(uint8_t*)0x7fff001fefe2 = t869;
    *(uint8_t*)0x7fff001fefe1 = t870;
    *(uint64_t*)0x7fff001fefe0 = v15784;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t871;
    *(uint8_t*)0x7fff001fefde = t872;
    *(uint8_t*)0x7fff001fefdd = t873;
    *(uint8_t*)0x7fff001fefdc = t874;
    *(uint8_t*)0x7fff001fefdb = t875;
    *(uint8_t*)0x7fff001fefda = t876;
    *(uint8_t*)0x7fff001fefd9 = t877;
    *(uint64_t*)0x7fff001fefd8 = v15782;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;
```
