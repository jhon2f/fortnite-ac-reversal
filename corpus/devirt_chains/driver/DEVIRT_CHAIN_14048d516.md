# Devirtualized pseudocode — chain driver_14048d516

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048d516` |
| seed | `0xa5995174b9bd6981` |
| insns_emulated | `4000` |
| expected_insns | `1489` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1430 |
| raw mem_writes | 6270 |
| stmts after lifting | 2956 |
| constant-only writes before fold | 1549 |
| constant-only writes after fold  | 1549 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 905 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258ec
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2809)
    t2 = (v5027 ^ v5023)
    t3 = (v5029 * v5023)
    t4 = (v5040 >> 0x3c)
    t5 = (v5049 >> 0x20)
    t6 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
    t7 = (v5067 ^ v5065)
    t8 = (v5071 * v5065)
    t9 = (v5082 >> 0x3c)
   t10 = (v5091 >> 0x20)
   t11 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t12 = (v5058 ^ v5036)
   t13 = (v5107 * v5023)
   t14 = (v5100 ^ v5078)
   t15 = (v5118 * v5065)
   t16 = (v5131 ^ v5129)
   t17 = (v5133 * v5129)
   t18 = (v5144 >> 0x3c)
   t19 = (v5153 >> 0x20)
   t20 = (v5155 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
   t21 = (v5162 ^ v5140)
   t22 = (v5169 * v5129)
   t23 = (v5176 ^ v5114)
   t24 = (v5189 ^ v5187)
   t25 = (v5191 * v5187)
   t26 = (v5202 >> 0x3c)
   t27 = (v5211 >> 0x20)
   t28 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
   t29 = (v5227 ^ v5180)
   t30 = (v5220 ^ v5198)
   t31 = (v5236 * v5187)
   t32 = (v5243 ^ v5114)
   t33 = (v5254 ^ v5247)
   t34 = (v5125 ^ v5114)
   t35 = (v5281 + v5263)
   t36 = (v5256 | v5229)
   t37 = concat(0x0, ((v5303 == 1) ? 0x1 : 0x0))
   t38 = (v5309 ^ v5307)
   t39 = (v5311 * v5307)
   t40 = (v5322 >> 0x3c)
   t41 = (v5331 >> 0x20)
   t42 = (v5333 >> (zext<64>(extract<7:0>(v5324)) & 0x3f))
   t43 = (v5340 ^ v5318)
   t44 = (v5347 * v5307)
   t45 = (v5354 ^ v5114)
   t46 = concat(0x0, ((v5373 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5385)
   t48 = (v5283 * v5393)
   t49 = (v5617 - v5591)
   t50 = concat(extract<63:8>(v5393), 0x0)
   t51 = (v5627 + v5591)
   t52 = (v5815 - v5822)
   t53 = (v5838 + v5830)
   t54 = (v6082 - v5894)
   t55 = (v6289 - v5894)
   t56 = (v6307 + v6299)
   t57 = (v6321 ^ v6317)
   t58 = (v6323 * v6317)
   t59 = (v6334 >> 0x3c)
   t60 = (v6343 >> 0x20)
   t61 = (v6345 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
   t62 = (v6361 ^ v6359)
   t63 = (v6363 * v6359)
   t64 = (v6374 >> 0x3c)
   t65 = (v6383 >> 0x20)
   t66 = (v6385 >> (zext<64>(extract<7:0>(v6376)) & 0x3f))
   t67 = (v6352 ^ v6330)
   t68 = (v6399 * v6317)
   t69 = (v6392 ^ v6370)
   t70 = (v6410 * v6359)
   t71 = (v6406 ^ v6417)
   t72 = (v6428 ^ v6421)
   t73 = (v6439 ^ v6437)
   t74 = (v6441 * v6437)
   t75 = (v6452 >> 0x3c)
   t76 = (v6461 >> 0x20)
   t77 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
   t78 = (v6470 ^ v6448)
   t79 = (v6477 * v6437)
   t80 = (v6484 ^ v6417)
   t81 = (v6495 ^ v6488)
   t82 = (v6506 ^ v6504)
   t83 = (v6508 * v6504)
   t84 = (v6519 >> 0x3c)
   t85 = (v6528 >> 0x20)
   t86 = (v6530 >> (zext<64>(extract<7:0>(v6521)) & 0x3f))
   t87 = (v6497 | v6430)
   t88 = (v6537 ^ v6515)
   t89 = (v6551 * v6504)
   t90 = (v6558 ^ v6417)
   t91 = (v6569 ^ v6562)
   t92 = (v6603 - v6595)
   t93 = (v6571 | v6544)
   t94 = concat(extract<63:8>(v6630), ((v6635 == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, ((v6635 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6649)
   t97 = (v6669 - v6661)
   t98 = (v5894 + v3478)
   t99 = (v6711 + v6703)
  t100 = (v6795 * v5386)
  t101 = -(v6801)
  t102 = (v6797 + v6876)
  t103 = (v6787 - v6880)
  t104 = (v6801 + v6876)
  t105 = (v6933 - v6876)
  t106 = (v6965 - v6876)
  t107 = zext<?>(v7113)
  t108 = zext<?>(v7116)
  t109 = zext<?>(v7124)
  t110 = zext<?>(v7135)
  t111 = zext<?>(v7140)
  t112 = zext<?>(v7148)
  t113 = zext<?>(v7157)
  t114 = zext<?>(v7160)
  t115 = zext<?>(v7169)
  t116 = (v7177 >> 0x19)
  t117 = (v7186 >> 0x18)
  t118 = zext<?>(v7197)
  t119 = concat(0x0, ((v7214 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((~(v7231) & ~(v7235)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7239)
  t122 = zext<?>(v7250)
  t123 = zext<?>(v7255)
  t124 = zext<?>(v7264)
  t125 = (v7265 << 0x19)
  t126 = (v7170 | v7275)
  t127 = zext<?>(v7289)
  t128 = zext<?>(v7297)
  t129 = (v7307 >> 0x32)
  t130 = (v7305 >> 0x31)
  t131 = zext<?>(v7323)
  t132 = concat(0x0, ((v7340 == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, ((v7360 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v7364)
  t135 = zext<?>(v7372)
  t136 = zext<?>(v7380)
  t137 = zext<?>(v7389)
  t138 = concat(0x0, ((v7410 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v7414)
  t140 = concat(0x0, (((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7439)
  t142 = zext<?>(v7447)
  t143 = zext<?>(v7455)
  t144 = zext<?>(v7464)
  t145 = zext<?>(v7473)
  t146 = (v7474 << 0x32)
  t147 = (v7282 & v7489)
  t148 = (v7491 | v7482)
  t149 = (v7505 - v7498)
  t150 = (v7528 * v5386)
  t151 = (v7536 - v7515)
  t152 = (v7538 - v7532)
  t153 = (v7530 - v7532)
  t154 = (v7532 + v7515)
  t155 = (v7573 + v7599)
  t156 = (v7565 - v7599)
  t157 = (v7557 - v7599)
  t158 = zext<?>(v7902)
  t159 = zext<?>(v7905)
  t160 = zext<?>(v7914)
  t161 = zext<?>(v7925)
  t162 = zext<?>(v7928)
  t163 = zext<?>(v8043)
  t164 = zext<?>(v8048)
  t165 = zext<?>(v8051)
  t166 = (v8060 * v8052)
  t167 = (v8052 - v8066)
  t168 = (v8062 - v8066)
  t169 = (v8129 - v8127)
  t170 = (v8145 | v7583)
  t171 = (v8161 * v8131)
  t172 = -(v8127)
  t173 = (v8174 - v8168)
  t174 = (v8168 + v8127)
  t175 = (v8250 - v8243)
  t176 = (v8260 + v8252)
  t177 = (v8301 | v8143)
  t178 = (v8262 * v8314)
  t179 = (v8272 + v8332)
  t180 = zext<?>(v8658)
  t181 = zext<?>(v8666)
  t182 = (v8681 * v8143)
  t183 = zext<?>(v8723)
  t184 = (v8656 >> 0x1d)
  t185 = zext<?>(v8767)
  t186 = zext<?>(v8770)
  t187 = concat(0x0, (((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, (((~(v8804) & ~(v8808)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v8812)
  t190 = zext<?>(v8823)
  t191 = zext<?>(v8831)
  t192 = zext<?>(v8840)
  t193 = zext<?>(v8849)
  t194 = (v8841 << 0x1d)
  t195 = (v8871 >> 0x3a)
  t196 = concat(0x0, extract<7:0>(v8873))
  t197 = concat(0x0, (((~(v8900) & ~(v8904)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v8908)
  t199 = concat(extract<63:8>(v8909), ((v8922 == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, ((((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0) & ((v8922 == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, (((((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0) & ((v8922 == 1) ? 0x1 : 0x0)) | (((~(v8900) & ~(v8904)) == 1) ? 0x1 : 0x0)))
  t202 = concat(extract<63:8>(v8909), (((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v8967)
  t204 = zext<?>(v8976)
  t205 = concat(extract<63:8>(v8977), ((v8990 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (extract<7:0>(v8873) + (((((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0) & ((v8922 == 1) ? 0x1 : 0x0)) | (((~(v8900) & ~(v8904)) == 1) ? 0x1 : 0x0))))
  t207 = concat(0x0, ((((~(v8804) & ~(v8808)) == 1) ? 0x1 : 0x0) & ((v8990 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v8804) & ~(v8808)) == 1) ? 0x1 : 0x0) & ((v8990 == 1) ? 0x1 : 0x0)) | (((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, ((((((~(v8804) & ~(v8808)) == 1) ? 0x1 : 0x0) & ((v8990 == 1) ? 0x1 : 0x0)) | (((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8873)))
  t210 = concat(0x0, ((extract<7:0>(v8873) + (((((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0) & ((v8922 == 1) ? 0x1 : 0x0)) | (((~(v8900) & ~(v8904)) == 1) ? 0x1 : 0x0))) - ((((((~(v8804) & ~(v8808)) == 1) ? 0x1 : 0x0) & ((v8990 == 1) ? 0x1 : 0x0)) | (((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8873))))
  t211 = (v8864 & v9040)
  t212 = zext<?>(v9050)
  t213 = (v9051 << 0x3a)
  t214 = (v9042 - v8704)
  t215 = (v9060 + v9053)
  t216 = (v9091 - v9082)
  t217 = (v9116 & v9105)
  t218 = (v9125 >> 0x29)
  t219 = zext<?>(v9145)
  t220 = zext<?>(v9161)
  t221 = (v9105 & v9093)
  t222 = zext<?>(v9185)
  t223 = (v9186 << 0x29)
  t224 = (v9170 - v8704)
  t225 = (v9201 + v9194)
  t226 = (v8700 + v9101)
  t227 = (v9225 - v9217)
  t228 = (v9209 - v9101)
  t229 = (v8704 + v9101)
  t230 = (v9089 & v9283)
  t231 = (v9080 >> 0x23)
  t232 = zext<?>(v9315)
  t233 = zext<?>(v9331)
  t234 = (v9093 & v9283)
  t235 = zext<?>(v9355)
  t236 = (v9340 - v8704)
  t237 = (v9356 << 0x23)
  t238 = (v9381 + v9389)
  t239 = (v9396 - v9101)
  t240 = zext<?>(v9548)
  t241 = (v9551 * v9549)
  t242 = (v9549 + v9537)
  t243 = (v9553 + v9537)
  t244 = concat(extract<63:8>(v8704), 0x6a)
  t245 = zext<?>(v9655)
  t246 = concat(extract<63:8>(v9316), 0x1)
  t247 = concat(extract<63:8>(v9656), 0x6b)
  t248 = concat(extract<63:8>(v9656), 0x1)
  t249 = (v9789 - v9752)
  t250 = (v9791 + v9799)
  t251 = (v9809 * v5386)
  t252 = -(v9811)
  t253 = (v9823 - v9752)
  t254 = (v9831 + v9799)
  t255 = (v9801 - v9811)
  t256 = (v9858 - v9847)
  t257 = (v9811 + v9752)
  t258 = (v9878 + v9847)
  t259 = (v9894 + v9886)
  t260 = (v9912 - v9914)
  t261 = (v9916 * v9924)
  t262 = (v9926 + v9914)
  t263 = (v9924 * v7538)
  t264 = (v9938 + v7498)
  t265 = zext<?>(v9966)
  t266 = concat(extract<63:8>(v9967), 0x6a)
  t267 = (v10252 + v10254)
  t268 = (v10258 - v10256)
  t269 = (v10282 - v10280)
  t270 = (v10300 + v10292)
  t271 = (v10364 * v10184)
  t272 = (v10376 + v10372)
  t273 = (v10372 - v10386)
  t274 = (v10398 + v10390)
  t275 = (v10420 + v10412)
  t276 = (v10442 + v10434)
  t277 = (v10464 + v10456)
  t278 = (v10184 * v10478)
  t279 = (v10484 + v10478)
  t280 = (v10480 + v3543)
  t281 = (v10504 + v10386)
  t282 = (v10552 + v9996)
  t283 = (v10568 + v10560)
  t284 = (v10744 * v10742)
  t285 = (v10750 >> 0x20)
  t286 = (v10759 >> 0x3c)
  t287 = (v10752 >> (zext<64>(extract<7:0>(v10761)) & 0x3f))
  t288 = (v10768 ^ v10746)
  t289 = (v10777 * v10742)
  t290 = (v10784 ^ v10738)
  t291 = (v10740 << 0x30)
  t292 = (v10795 | v10634)
  t293 = (v10809 * v10788)
  t294 = -(v10811)
  t295 = (v10827 * v10788)
  t296 = (v10833 ^ v10738)
  t297 = (v10835 ^ v10829)
  t298 = (v10849 * v10788)
  t299 = (v10855 - v10851)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2050)
  t308 = extract<55:48>(v2050)
  t309 = extract<47:40>(v2050)
  t310 = extract<39:32>(v2050)
  t311 = extract<31:24>(v2050)
  t312 = extract<23:16>(v2050)
  t313 = extract<15:8>(v2050)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2403)
  t364 = extract<55:48>(v2403)
  t365 = extract<47:40>(v2403)
  t366 = extract<39:32>(v2403)
  t367 = extract<31:24>(v2403)
  t368 = extract<23:16>(v2403)
  t369 = extract<15:8>(v2403)
  t370 = extract<63:56>(v2059)
  t371 = extract<55:48>(v2059)
  t372 = extract<47:40>(v2059)
  t373 = extract<39:32>(v2059)
  t374 = extract<31:24>(v2059)
  t375 = extract<23:16>(v2059)
  t376 = extract<15:8>(v2059)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2794)
  t385 = extract<55:48>(v2794)
  t386 = extract<47:40>(v2794)
  t387 = extract<39:32>(v2794)
  t388 = extract<31:24>(v2794)
  t389 = extract<23:16>(v2794)
  t390 = extract<15:8>(v2794)
  t391 = extract<63:56>(v3491)
  t392 = extract<55:48>(v3491)
  t393 = extract<47:40>(v3491)
  t394 = extract<39:32>(v3491)
  t395 = extract<31:24>(v3491)
  t396 = extract<23:16>(v3491)
  t397 = extract<15:8>(v3491)
  t398 = extract<63:56>(v3504)
  t399 = extract<55:48>(v3504)
  t400 = extract<47:40>(v3504)
  t401 = extract<39:32>(v3504)
  t402 = extract<31:24>(v3504)
  t403 = extract<23:16>(v3504)
  t404 = extract<15:8>(v3504)
  t405 = extract<63:56>(v3530)
  t406 = extract<55:48>(v3530)
  t407 = extract<47:40>(v3530)
  t408 = extract<39:32>(v3530)
  t409 = extract<31:24>(v3530)
  t410 = extract<23:16>(v3530)
  t411 = extract<15:8>(v3530)
  t412 = extract<63:56>(v3556)
  t413 = extract<55:48>(v3556)
  t414 = extract<47:40>(v3556)
  t415 = extract<39:32>(v3556)
  t416 = extract<31:24>(v3556)
  t417 = extract<23:16>(v3556)
  t418 = extract<15:8>(v3556)
  t419 = extract<63:56>(v3569)
  t420 = extract<55:48>(v3569)
  t421 = extract<47:40>(v3569)
  t422 = extract<39:32>(v3569)
  t423 = extract<31:24>(v3569)
  t424 = extract<23:16>(v3569)
  t425 = extract<15:8>(v3569)
  t426 = extract<63:56>(v3582)
  t427 = extract<55:48>(v3582)
  t428 = extract<47:40>(v3582)
  t429 = extract<39:32>(v3582)
  t430 = extract<31:24>(v3582)
  t431 = extract<23:16>(v3582)
  t432 = extract<15:8>(v3582)
  t433 = extract<63:56>(v3595)
  t434 = extract<55:48>(v3595)
  t435 = extract<47:40>(v3595)
  t436 = extract<39:32>(v3595)
  t437 = extract<31:24>(v3595)
  t438 = extract<23:16>(v3595)
  t439 = extract<15:8>(v3595)
  t440 = extract<63:56>(v3608)
  t441 = extract<55:48>(v3608)
  t442 = extract<47:40>(v3608)
  t443 = extract<39:32>(v3608)
  t444 = extract<31:24>(v3608)
  t445 = extract<23:16>(v3608)
  t446 = extract<15:8>(v3608)
  t447 = extract<63:56>(v3621)
  t448 = extract<55:48>(v3621)
  t449 = extract<47:40>(v3621)
  t450 = extract<39:32>(v3621)
  t451 = extract<31:24>(v3621)
  t452 = extract<23:16>(v3621)
  t453 = extract<15:8>(v3621)
  t454 = extract<63:56>(v3634)
  t455 = extract<55:48>(v3634)
  t456 = extract<47:40>(v3634)
  t457 = extract<39:32>(v3634)
  t458 = extract<31:24>(v3634)
  t459 = extract<23:16>(v3634)
  t460 = extract<15:8>(v3634)
  t461 = extract<63:56>(v5263)
  t462 = extract<55:48>(v5263)
  t463 = extract<47:40>(v5263)
  t464 = extract<39:32>(v5263)
  t465 = extract<31:24>(v5263)
  t466 = extract<23:16>(v5263)
  t467 = extract<15:8>(v5263)
  t468 = (v5358 - v5365)
  t469 = (extract<31:0>(v5383) & extract<31:0>(v5305))
  t470 = extract<63:56>(v5386)
  t471 = extract<55:48>(v5386)
  t472 = extract<47:40>(v5386)
  t473 = extract<39:32>(v5386)
  t474 = extract<31:24>(v5385)
  t475 = extract<23:16>(v5385)
  t476 = extract<15:8>(v5385)
  t477 = ((v6635 == 1) ? 0x1 : 0x0)
  t478 = zext<?>(v6648)
  t479 = extract<63:56>(v6738)
  t480 = extract<55:48>(v6738)
  t481 = extract<47:40>(v6738)
  t482 = extract<39:32>(v6738)
  t483 = extract<31:24>(v6738)
  t484 = extract<23:16>(v6738)
  t485 = extract<15:8>(v6738)
  t486 = extract<63:56>(v7092)
  t487 = extract<55:48>(v7092)
  t488 = extract<47:40>(v7092)
  t489 = extract<39:32>(v7092)
  t490 = extract<31:24>(v7092)
  t491 = extract<23:16>(v7092)
  t492 = extract<15:8>(v7092)
  t493 = extract<31:0>(v7111)
  t494 = (v7113 & 0xebab89)
  t495 = (v7116 + v7116)
  t496 = extract<31:0>((v6783 + v7133))
  t497 = (v7135 & 0x1ffffff)
  t498 = -(v7124)
  t499 = extract<31:0>((v6783 + v7149))
  t500 = (v7157 + 0x1ebab89)
  t501 = (v7160 & 0x1ffffff)
  t502 = (extract<31:0>(v7190) & 0xa5b06d)
  t503 = (v7140 - 0x1ebab89)
  t504 = (v7169 - v7140)
  t505 = (extract<31:0>(v7179) + extract<31:0>(v7220))
  t506 = extract<31:0>((v7240 + v7248))
  t507 = (v7250 - v7197)
  t508 = (v7255 - extract<31:0>(v7237))
  t509 = (v7250 & 0x1ffffff)
  t510 = (v7264 & 0x1ffffff)
  t511 = (extract<31:0>(v7316) & 0x3630)
  t512 = (v7289 - 0x52d836)
  t513 = (v7239 & 0x1ffffff)
  t514 = (extract<31:0>(v7362) & extract<31:0>(v7220))
  t515 = (v7364 | extract<31:0>(v7346))
  t516 = (v7197 + extract<31:0>(v7237))
  t517 = -(v7380)
  t518 = (v7389 & 0x1ffffff)
  t519 = (extract<31:0>(v7412) & extract<31:0>(v7237))
  t520 = (v7297 - v7289)
  t521 = (extract<31:0>(v7437) | v7414)
  t522 = (v7439 | v7323)
  t523 = (v7372 + extract<31:0>(v7309))
  t524 = (v7455 - v7447)
  t525 = (v7464 + 0x1b18)
  t526 = extract<63:56>(v7498)
  t527 = extract<55:48>(v7498)
  t528 = extract<47:40>(v7498)
  t529 = extract<39:32>(v7498)
  t530 = extract<31:24>(v7498)
  t531 = extract<23:16>(v7498)
  t532 = extract<15:8>(v7498)
  t533 = extract<63:56>(v7538)
  t534 = extract<55:48>(v7538)
  t535 = extract<47:40>(v7538)
  t536 = extract<39:32>(v7538)
  t537 = extract<31:24>(v7538)
  t538 = extract<23:16>(v7538)
  t539 = extract<15:8>(v7538)
  t540 = extract<63:56>(v7727)
  t541 = extract<55:48>(v7727)
  t542 = extract<47:40>(v7727)
  t543 = extract<39:32>(v7727)
  t544 = extract<31:24>(v7727)
  t545 = extract<23:16>(v7727)
  t546 = extract<15:8>(v7727)
  t547 = zext<?>(v3579)
  t548 = (v7902 - 0xc19d9280)
  t549 = (v7905 + 0x8b9db40f)
  t550 = extract<31:0>(v7923)
  t551 = (v7925 >> 0x1f)
  t552 = (v7928 * v7914)
  t553 = extract<31:0>((v7895 + v8044))
  t554 = (v8048 + 0x74624bf1)
  t555 = extract<63:56>(v8222)
  t556 = extract<55:48>(v8222)
  t557 = extract<47:40>(v8222)
  t558 = extract<39:32>(v8222)
  t559 = extract<31:24>(v8222)
  t560 = extract<23:16>(v8222)
  t561 = extract<15:8>(v8222)
  t562 = extract<63:56>(v8314)
  t563 = extract<55:48>(v8314)
  t564 = extract<47:40>(v8314)
  t565 = extract<39:32>(v8314)
  t566 = extract<31:24>(v8314)
  t567 = extract<23:16>(v8314)
  t568 = extract<15:8>(v8314)
  t569 = extract<63:56>(v8336)
  t570 = extract<55:48>(v8336)
  t571 = extract<47:40>(v8336)
  t572 = extract<39:32>(v8336)
  t573 = extract<31:24>(v8336)
  t574 = extract<23:16>(v8336)
  t575 = extract<15:8>(v8336)
  t576 = extract<31:0>(v8656)
  t577 = extract<63:56>(v8681)
  t578 = extract<55:48>(v8681)
  t579 = extract<47:40>(v8681)
  t580 = extract<39:32>(v8681)
  t581 = extract<31:24>(v8681)
  t582 = extract<23:16>(v8681)
  t583 = extract<15:8>(v8681)
  t584 = (v8666 & 0x1fffffff)
  t585 = extract<31:0>(v8742)
  t586 = -(v8723)
  t587 = (v8767 + extract<31:0>(v8793))
  t588 = (v8812 & 0x1fffffff)
  t589 = (v8812 - v8770)
  t590 = (v8831 - extract<31:0>(v8810))
  t591 = (0x1fffffff & v8840)
  t592 = -(v8823)
  t593 = (extract<31:0>(v8742) + extract<31:0>(v8793))
  t594 = (v8908 & 0x1fffffff)
  t595 = (v8849 - v8823)
  t596 = (v8770 + extract<31:0>(v8810))
  t597 = -(v8967)
  t598 = (v8976 & 0x1fffffff)
  t599 = ((extract<7:0>(v8873) + (((((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0) & ((v8922 == 1) ? 0x1 : 0x0)) | (((~(v8900) & ~(v8904)) == 1) ? 0x1 : 0x0))) - ((((((~(v8804) & ~(v8808)) == 1) ? 0x1 : 0x0) & ((v8990 == 1) ? 0x1 : 0x0)) | (((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8873)))
  t600 = zext<?>(v9049)
  t601 = extract<31:0>(v9127)
  t602 = (extract<31:0>(v9127) + zext<?>(v9155))
  t603 = (v9118 - v9170)
  t604 = (v9161 - (v9145 + zext<?>(v9179)))
  t605 = extract<31:0>(v9306)
  t606 = (extract<31:0>(v9306) + zext<?>(v9325))
  t607 = (v9292 - v9340)
  t608 = (v9331 - (v9315 + zext<?>(v9349)))
  t609 = extract<63:56>(v9466)
  t610 = extract<55:48>(v9466)
  t611 = extract<47:40>(v9466)
  t612 = extract<39:32>(v9466)
  t613 = extract<31:24>(v9466)
  t614 = extract<23:16>(v9466)
  t615 = extract<15:8>(v9466)
  t616 = extract<7:0>(v9545)
  t617 = zext<?>(v9547)
  t618 = extract<31:0>(v9653)
  t619 = extract<63:56>(v9996)
  t620 = extract<55:48>(v9996)
  t621 = extract<47:40>(v9996)
  t622 = extract<39:32>(v9996)
  t623 = extract<31:24>(v9996)
  t624 = extract<23:16>(v9996)
  t625 = extract<15:8>(v9996)
  t626 = extract<63:56>(v10009)
  t627 = extract<55:48>(v10009)
  t628 = extract<47:40>(v10009)
  t629 = extract<39:32>(v10009)
  t630 = extract<31:24>(v10009)
  t631 = extract<23:16>(v10009)
  t632 = extract<15:8>(v10009)
  t633 = extract<63:56>(v10022)
  t634 = extract<55:48>(v10022)
  t635 = extract<47:40>(v10022)
  t636 = extract<39:32>(v10022)
  t637 = extract<31:24>(v10022)
  t638 = extract<23:16>(v10022)
  t639 = extract<15:8>(v10022)
  t640 = extract<63:56>(v10048)
  t641 = extract<55:48>(v10048)
  t642 = extract<47:40>(v10048)
  t643 = extract<39:32>(v10048)
  t644 = extract<31:24>(v10048)
  t645 = extract<23:16>(v10048)
  t646 = extract<15:8>(v10048)
  t647 = extract<63:56>(v10061)
  t648 = extract<55:48>(v10061)
  t649 = extract<47:40>(v10061)
  t650 = extract<39:32>(v10061)
  t651 = extract<31:24>(v10061)
  t652 = extract<23:16>(v10061)
  t653 = extract<15:8>(v10061)
  t654 = extract<63:56>(v10087)
  t655 = extract<55:48>(v10087)
  t656 = extract<47:40>(v10087)
  t657 = extract<39:32>(v10087)
  t658 = extract<31:24>(v10087)
  t659 = extract<23:16>(v10087)
  t660 = extract<15:8>(v10087)
  t661 = extract<63:56>(v9746)
  t662 = extract<55:48>(v9746)
  t663 = extract<47:40>(v9746)
  t664 = extract<39:32>(v9746)
  t665 = extract<31:24>(v9746)
  t666 = extract<23:16>(v9746)
  t667 = extract<15:8>(v9746)
  t668 = extract<63:56>(v9904)
  t669 = extract<55:48>(v9904)
  t670 = extract<47:40>(v9904)
  t671 = extract<39:32>(v9904)
  t672 = extract<31:24>(v9904)
  t673 = extract<23:16>(v9904)
  t674 = extract<15:8>(v9904)
  t675 = extract<63:56>(v9815)
  t676 = extract<55:48>(v9815)
  t677 = extract<47:40>(v9815)
  t678 = extract<39:32>(v9815)
  t679 = extract<31:24>(v9815)
  t680 = extract<23:16>(v9815)
  t681 = extract<15:8>(v9815)
  t682 = extract<63:56>(v9930)
  t683 = extract<55:48>(v9930)
  t684 = extract<47:40>(v9930)
  t685 = extract<39:32>(v9930)
  t686 = extract<31:24>(v9930)
  t687 = extract<23:16>(v9930)
  t688 = extract<15:8>(v9930)
  t689 = extract<63:56>(v9950)
  t690 = extract<55:48>(v9950)
  t691 = extract<47:40>(v9950)
  t692 = extract<39:32>(v9950)
  t693 = extract<31:24>(v9950)
  t694 = extract<23:16>(v9950)
  t695 = extract<15:8>(v9950)
  t696 = extract<63:56>(v10314)
  t697 = extract<55:48>(v10314)
  t698 = extract<47:40>(v10314)
  t699 = extract<39:32>(v10314)
  t700 = extract<31:24>(v10314)
  t701 = extract<23:16>(v10314)
  t702 = extract<15:8>(v10314)
  t703 = extract<63:56>(v10616)
  t704 = extract<55:48>(v10616)
  t705 = extract<47:40>(v10616)
  t706 = extract<39:32>(v10616)
  t707 = extract<31:24>(v10616)
  t708 = extract<23:16>(v10616)
  t709 = extract<15:8>(v10616)
  t710 = extract<63:56>(v10624)
  t711 = extract<55:48>(v10624)
  t712 = extract<47:40>(v10624)
  t713 = extract<39:32>(v10624)
  t714 = extract<31:24>(v10624)
  t715 = extract<23:16>(v10624)
  t716 = extract<15:8>(v10624)
  t717 = extract<63:56>(v10656)
  t718 = extract<55:48>(v10656)
  t719 = extract<47:40>(v10656)
  t720 = extract<39:32>(v10656)
  t721 = extract<31:24>(v10656)
  t722 = extract<23:16>(v10656)
  t723 = extract<15:8>(v10656)
  t724 = extract<63:56>(v10654)
  t725 = extract<55:48>(v10654)
  t726 = extract<47:40>(v10654)
  t727 = extract<39:32>(v10654)
  t728 = extract<31:24>(v10654)
  t729 = extract<23:16>(v10654)
  t730 = extract<15:8>(v10654)
  t731 = extract<7:0>(v10802)
  t732 = (0x2 * extract<7:0>(v10802))
  t733 = (0x3 * extract<7:0>(v10802))
  t734 = (0x4 * extract<7:0>(v10802))
  t735 = (0x5 * extract<7:0>(v10802))
  t736 = (0x6 * extract<7:0>(v10802))
  t737 = (0x7 * extract<7:0>(v10802))
  t738 = (0x8 * extract<7:0>(v10802))
  t739 = (0x9 * extract<7:0>(v10802))
  t740 = (0xa * extract<7:0>(v10802))
  t741 = (0xb * extract<7:0>(v10802))
  t742 = (0xc * extract<7:0>(v10802))
  t743 = (0xd * extract<7:0>(v10802))
  t744 = (0xe * extract<7:0>(v10802))
  t745 = (0xf * extract<7:0>(v10802))
  t746 = (0x10 * extract<7:0>(v10802))
  t747 = (0x11 * extract<7:0>(v10802))
  t748 = (0x12 * extract<7:0>(v10802))
  t749 = (0x13 * extract<7:0>(v10802))
  t750 = (0x14 * extract<7:0>(v10802))
  t751 = (0x15 * extract<7:0>(v10802))
  t752 = (0x16 * extract<7:0>(v10802))
  t753 = (0x17 * extract<7:0>(v10802))
  t754 = (0x18 * extract<7:0>(v10802))
  t755 = (0x19 * extract<7:0>(v10802))
  t756 = (0x1a * extract<7:0>(v10802))
  t757 = (0x1b * extract<7:0>(v10802))
  t758 = (0x1c * extract<7:0>(v10802))
  t759 = (0x1d * extract<7:0>(v10802))
  t760 = (0x1e * extract<7:0>(v10802))
  t761 = (0x1f * extract<7:0>(v10802))
  t762 = (0x20 * extract<7:0>(v10802))
  t763 = (0x21 * extract<7:0>(v10802))
  t764 = (0x22 * extract<7:0>(v10802))
  t765 = (0x23 * extract<7:0>(v10802))
  t766 = (0x24 * extract<7:0>(v10802))
  t767 = (0x25 * extract<7:0>(v10802))
  t768 = (0x26 * extract<7:0>(v10802))
  t769 = (0x27 * extract<7:0>(v10802))
  t770 = (0x28 * extract<7:0>(v10802))
  t771 = (0x29 * extract<7:0>(v10802))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427471bc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a6c91e: mov rbp, rsp
    rbp = v2770;

    // 0x140a6c928: mov r13, r12
    r13 = v2673;

    // 0x140a6c92b: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x140a6c934: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140a6c943: sub r15, rax
    r15 = t1;

    // 0x140a6c998: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140a6c9b1: mov rsi, r10
    rsi = v2911;

    // 0x140a6c9c2: mov rax, rsi
    rax = v2928;

    // 0x140a6c9c8: mov rdi, rax
    rdi = v2939;

    // 0x140a6c9cb: mov r8, rdx
    r8 = v2940;

    // 0x140a6c9e1: mov rax, rcx
    rax = v2948;

    // 0x140a6c9ea: add rax, rdi
    rax = v2944;

    // 0x140a6ca1a: mov r8, rax
    r8 = v2976;

    // 0x140a6ca21: mov rcx, rax
    rcx = v2976;

    // 0x140a6ca5e: mov r10, rax
    r10 = v2976;

    // 0x140a6cae3: mov r8, qword ptr [rbp - 0x20]
    r8 = v2898;

    // 0x140a6cae7: imul r12, r8
    r12 = v3356;

    // 0x140a6cb0e: mov rdi, rdx
    rdi = v3401;

    // 0x140a6cb1e: mov rsi, qword ptr [r13 + 0xa8]
    rsi = v2315;

    // 0x140a6cb4f: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x140a6cb5a: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x140a6cb65: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x140a6cb78: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x140a6cb83: mov rbx, qword ptr [r13 + 0xc0]
    rbx = v2390;

    // 0x140a6cb91: mov rsi, qword ptr [r13 + 0xe8]
    rsi = v2051;

    // 0x140a6cb9c: mov rsi, qword ptr [r13 + 0xf8]
    rsi = v2053;

    // 0x140a6cbaa: mov rsi, qword ptr [r13 + 0x100]
    rsi = v2055;

    // 0x140a6cbb8: mov rsi, qword ptr [r13 + 0x120]
    rsi = v2057;

    // 0x140a6cbc6: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x140a6cbd4: mov rsi, qword ptr [r13 + 0x158]
    rsi = v2059;

    // 0x140a6cbdf: mov rsi, qword ptr [r13 + 0x170]
    rsi = v2049;

    // 0x140a6cc00: mov r10, rdi
    r10 = v3403;

    // 0x140a6cc07: add rsi, rcx
    rsi = v3660;

    // 0x140a6cc0a: sub rdx, rcx
    rdx = v3662;

    // 0x140a6cc4d: imul rsi, r8
    rsi = v3747;

    // 0x140a6cca4: mov rcx, rdx
    rcx = v3717;

    // 0x140a6cca7: mov r10, rdx
    r10 = v3717;

    // 0x140a6cccf: mov r15, rcx
    r15 = v3857;

    // 0x140a6ccf8: mov r12, rcx
    r12 = v3857;

    // 0x140a6ccfb: mov rax, rcx
    rax = v3857;

    // 0x140a6ccfe: xor r12, rbx
    r12 = v3947;

    // 0x140a6cd05: mov rcx, r12
    rcx = v3971;

    // 0x140a6cd0c: mov r14, r12
    r14 = v3971;

    // 0x140a6cd2a: mov r12, rax
    r12 = v3962;

    // 0x140a6cd2d: xor r12, rbx
    r12 = v4018;

    // 0x140a6cd34: mov rcx, r12
    rcx = v4029;

    // 0x140a6cd3b: mov r10, r12
    r10 = v4029;

    // 0x140a6cd66: mov r13, rax
    r13 = v3962;

    // 0x140a6cd70: xor rax, r12
    rax = v4085;

    // 0x140a6cd77: mov rcx, rax
    rcx = v4107;

    // 0x140a6cd7e: mov r14, rax
    r14 = v4107;

    // 0x140a6cd9c: mov rax, r13
    rax = v4087;

    // 0x140a6cd9f: xor rax, rsi
    rax = v4154;

    // 0x140a6cda6: mov rcx, rax
    rcx = v4165;

    // 0x140a6cdad: mov r12, rax
    r12 = v4165;

    // 0x140a6cdf0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3759;

    // 0x140a6cdf7: sub r9, r8
    r9 = v4268;

    // 0x140a6ce1b: mov r9, rax
    r9 = v4322;

    // 0x140a6ce1e: add rcx, rdi
    rcx = v4286;

    // 0x140a6ce21: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3543;

    // 0x140a6ce28: mov rax, rsi
    rax = v4266;

    // 0x140a6ce2e: add rax, r8
    rax = v4342;

    // 0x140a6ce31: mov r13, qword ptr [rbp - 0x18]
    r13 = v2850;

    // 0x140a6ce39: add rax, rcx
    rax = v4350;

    // 0x140a6ce6a: mov r15, qword ptr [rbp - 0x20]
    r15 = v2898;

    // 0x140a6ce6e: imul rdx, r15
    rdx = v4411;

    // 0x140a6ce85: mov r8, rdx
    r8 = v4425;

    // 0x140a6cea2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3816;

    // 0x140a6ceb6: mov r10, qword ptr [rbp - 0x30]
    r10 = v3403;

    // 0x140a6cec1: sub rcx, rax
    rcx = v4497;

    // 0x140a6ced9: add rsi, rdx
    rsi = v4515;

    // 0x140a6cedf: add r8, rax
    r8 = v4546;

    // 0x140a6cee6: add r8, rsi
    r8 = v4554;

    // 0x140a6cf1e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3414;

    // 0x140a6cf30: imul rax, r15
    rax = v4640;

    // 0x140a6cf62: mov r14, rdx
    r14 = v4689;

    // 0x140a6cfa0: sub rdx, rcx
    rdx = v4769;

    // 0x140a6cfb4: add rsi, r8
    rsi = v4787;

    // 0x140a6cfbd: add rbx, rcx
    rbx = v4815;

    // 0x140a6cfc0: mov rdi, r13
    rdi = v4358;

    // 0x140a6cfc7: add rbx, rsi
    rbx = v4823;

    // 0x140a6cfeb: mov r13, r11
    r13 = v2807;

    // 0x140a6cffe: imul rax, r15
    rax = v4886;

    // 0x140a6d026: mov r14, r10
    r14 = v4491;

    // 0x140a6d039: sub rcx, rdx
    rcx = v4948;

    // 0x140a6d050: add rax, rdx
    rax = v4974;

    // 0x140a6d064: add rcx, rsi
    rcx = v4992;

    // 0x140a6d078: mov r10, qword ptr [rbp - 0x90]
    r10 = v3491;

    // 0x140a6d07f: mov rdi, r10
    rdi = v5025;

    // 0x140a6d082: xor rdi, rsi
    rdi = t2;

    // 0x140a6d085: imul rdi, rsi
    rdi = t3;

    // 0x140a6d089: mov rcx, rdi
    rcx = v5036;

    // 0x140a6d08c: shr rcx, 0x3c
    rcx = t4;

    // 0x140a6d090: mov rax, rdi
    rax = v5036;

    // 0x140a6d093: shr rax, 0x20
    rax = t5;

    // 0x140a6d097: shr rax, cl
    rax = t6;

    // 0x140a6d0a4: mov r8, r10
    r8 = v5025;

    // 0x140a6d0a7: mov r9, r10
    r9 = v5025;

    // 0x140a6d0aa: xor r8, rdx
    r8 = t7;

    // 0x140a6d0ad: imul r8, rdx
    r8 = t8;

    // 0x140a6d0b1: mov rcx, r8
    rcx = v5078;

    // 0x140a6d0b4: shr rcx, 0x3c
    rcx = t9;

    // 0x140a6d0b8: mov r10, r8
    r10 = v5078;

    // 0x140a6d0bb: shr r10, 0x20
    r10 = t10;

    // 0x140a6d0bf: shr r10, cl
    r10 = t11;

    // 0x140a6d0c2: xor rax, rdi
    rax = t12;

    // 0x140a6d0c5: imul rax, rsi
    rax = t13;

    // 0x140a6d0c9: xor r10, r8
    r10 = t14;

    // 0x140a6d0cc: imul r10, rdx
    r10 = t15;

    // 0x140a6d0da: mov rdi, r9
    rdi = v5069;

    // 0x140a6d0dd: xor rdi, rdx
    rdi = t16;

    // 0x140a6d0e0: imul rdi, rdx
    rdi = t17;

    // 0x140a6d0e4: mov rcx, rdi
    rcx = v5140;

    // 0x140a6d0e7: shr rcx, 0x3c
    rcx = t18;

    // 0x140a6d0eb: mov rsi, rdi
    rsi = v5140;

    // 0x140a6d0ee: shr rsi, 0x20
    rsi = t19;

    // 0x140a6d0f2: shr rsi, cl
    rsi = t20;

    // 0x140a6d0f5: xor rsi, rdi
    rsi = t21;

    // 0x140a6d0f8: imul rsi, rdx
    rsi = t22;

    // 0x140a6d0fc: xor rsi, rax
    rsi = t23;

    // 0x140a6d109: mov rdi, r9
    rdi = v5069;

    // 0x140a6d10c: xor rdi, rdx
    rdi = t24;

    // 0x140a6d10f: imul rdi, rdx
    rdi = t25;

    // 0x140a6d113: mov rcx, rdi
    rcx = v5198;

    // 0x140a6d116: shr rcx, 0x3c
    rcx = t26;

    // 0x140a6d11a: mov r8, rdi
    r8 = v5198;

    // 0x140a6d11d: shr r8, 0x20
    r8 = t27;

    // 0x140a6d121: shr r8, cl
    r8 = t28;

    // 0x140a6d12e: xor rcx, rsi
    rcx = t29;

    // 0x140a6d131: xor r8, rdi
    r8 = t30;

    // 0x140a6d134: imul r8, rdx
    r8 = t31;

    // 0x140a6d138: xor r8, rax
    r8 = t32;

    // 0x140a6d145: xor rdx, r8
    rdx = t33;

    // 0x140a6d148: xor r10, rax
    r10 = t34;

    // 0x140a6d15c: add rsi, r10
    rsi = t35;

    // 0x140a6d161: or rdx, rcx
    rdx = t36;

    // 0x140a6d164: sete dil
    rdi = t37;

    // 0x140a6d172: mov r8, r9
    r8 = v5069;

    // 0x140a6d175: xor r8, rdx
    r8 = t38;

    // 0x140a6d178: imul r8, rdx
    r8 = t39;

    // 0x140a6d17c: mov rcx, r8
    rcx = v5318;

    // 0x140a6d17f: shr rcx, 0x3c
    rcx = t40;

    // 0x140a6d183: mov r10, r8
    r10 = v5318;

    // 0x140a6d186: shr r10, 0x20
    r10 = t41;

    // 0x140a6d18a: shr r10, cl
    r10 = t42;

    // 0x140a6d18d: xor r10, r8
    r10 = t43;

    // 0x140a6d190: imul r10, rdx
    r10 = t44;

    // 0x140a6d194: xor r10, rax
    r10 = t45;

    // 0x140a6d1ae: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4364;

    // 0x140a6d1bb: sete al
    rax = t46;

    // 0x140a6d1be: and eax, edi
    rax = t47;

    // 0x140a6d1c0: mov rbx, rax
    rbx = v5386;

    // 0x140a6d1d1: mov rdi, r9
    rdi = v5379;

    // 0x140a6d1d4: xor rdi, rdx
    rdi = v5406;

    // 0x140a6d1db: mov rcx, rdi
    rcx = v5417;

    // 0x140a6d1e2: mov rax, rdi
    rax = v5417;

    // 0x140a6d1f6: mov r10, r9
    r10 = v5379;

    // 0x140a6d1f9: xor r10, r8
    r10 = v5446;

    // 0x140a6d200: mov rcx, r10
    rcx = v5457;

    // 0x140a6d207: mov r11, r10
    r11 = v5457;

    // 0x140a6d239: mov r8, r9
    r8 = v5379;

    // 0x140a6d23c: xor r8, rdx
    r8 = v5524;

    // 0x140a6d243: mov rcx, r8
    rcx = v5535;

    // 0x140a6d24a: mov r10, r8
    r10 = v5535;

    // 0x140a6d26b: imul rsi, rbx
    rsi = t48;

    // 0x140a6d272: mov r11, r15
    r11 = v4419;

    // 0x140a6d286: sub rdx, rsi
    rdx = t49;

    // 0x140a6d289: imul rdx, rcx
    rdx = v5619;

    // 0x140a6d297: sete bl
    rbx = t50;

    // 0x140a6d2a4: mov r8, r9
    r8 = v5379;

    // 0x140a6d2a7: xor r8, rdi
    r8 = v5651;

    // 0x140a6d2ae: mov rcx, r8
    rcx = v5662;

    // 0x140a6d2b5: mov r10, r8
    r10 = v5662;

    // 0x140a6d2c6: mov r8, r15
    r8 = v4419;

    // 0x140a6d2f2: mov r11, rdi
    r11 = v5744;

    // 0x140a6d303: mov r8, r9
    r8 = v5379;

    // 0x140a6d306: xor r8, rdi
    r8 = v5764;

    // 0x140a6d30d: mov rcx, r8
    rcx = v5775;

    // 0x140a6d314: mov r10, r8
    r10 = v5775;

    // 0x140a6d328: add rdx, rsi
    rdx = t51;

    // 0x140a6d32b: sub r10, rdx
    r10 = t52;

    // 0x140a6d338: add rdi, r10
    rdi = t53;

    // 0x140a6d349: mov r10, qword ptr [rbp - 0x98]
    r10 = v3962;

    // 0x140a6d350: mov r8, r10
    r8 = v5854;

    // 0x140a6d353: xor r8, rax
    r8 = v5852;

    // 0x140a6d35a: mov rcx, r8
    rcx = v5865;

    // 0x140a6d361: mov rsi, r8
    rsi = v5865;

    // 0x140a6d36b: add rdi, rdx
    rdi = v5822;

    // 0x140a6d37f: mov r8, r10
    r8 = v5854;

    // 0x140a6d382: xor r8, rdx
    r8 = v5913;

    // 0x140a6d389: mov rcx, r8
    rcx = v5924;

    // 0x140a6d390: mov rax, r8
    rax = v5924;

    // 0x140a6d3b1: mov r11, rcx
    r11 = v5973;

    // 0x140a6d3c5: mov rsi, r10
    rsi = v5854;

    // 0x140a6d3c8: xor rsi, rdx
    rsi = v5993;

    // 0x140a6d3cf: mov rcx, rsi
    rcx = v6004;

    // 0x140a6d3d6: mov r8, rsi
    r8 = v6004;

    // 0x140a6d401: mov r8, r14
    r8 = v4937;

    // 0x140a6d411: sub rdx, rdi
    rdx = t54;

    // 0x140a6d422: mov rcx, r11
    rcx = v5980;

    // 0x140a6d428: sete bl
    rbx = t50;

    // 0x140a6d42b: and bl, r8b
    rbx = t50;

    // 0x140a6d438: mov r8, r10
    r8 = v5854;

    // 0x140a6d43b: mov r11, r10
    r11 = v5854;

    // 0x140a6d43e: xor r8, rsi
    r8 = v6127;

    // 0x140a6d445: mov rcx, r8
    rcx = v6140;

    // 0x140a6d44c: mov r10, r8
    r10 = v6140;

    // 0x140a6d48e: mov r8, r11
    r8 = v6131;

    // 0x140a6d491: xor r8, rsi
    r8 = v6220;

    // 0x140a6d498: mov rcx, r8
    rcx = v6231;

    // 0x140a6d49f: mov r10, r8
    r10 = v6231;

    // 0x140a6d4ba: mov rcx, r10
    rcx = v6271;

    // 0x140a6d4bd: sub rcx, rdi
    rcx = t55;

    // 0x140a6d4c0: sub rcx, rdx
    rcx = v6291;

    // 0x140a6d4cd: add rax, rcx
    rax = t56;

    // 0x140a6d4da: mov r15, qword ptr [rbp - 0x60]
    r15 = v3621;

    // 0x140a6d4de: mov r11, r15
    r11 = v6319;

    // 0x140a6d4e1: xor r11, r8
    r11 = t57;

    // 0x140a6d4e4: imul r11, r8
    r11 = t58;

    // 0x140a6d4e8: mov rcx, r11
    rcx = v6330;

    // 0x140a6d4eb: shr rcx, 0x3c
    rcx = t59;

    // 0x140a6d4ef: mov r10, r11
    r10 = v6330;

    // 0x140a6d4f2: shr r10, 0x20
    r10 = t60;

    // 0x140a6d4f6: shr r10, cl
    r10 = t61;

    // 0x140a6d503: mov r14, r15
    r14 = v6319;

    // 0x140a6d506: xor r14, rbx
    r14 = t62;

    // 0x140a6d509: imul r14, rbx
    r14 = t63;

    // 0x140a6d50d: mov rcx, r14
    rcx = v6370;

    // 0x140a6d510: shr rcx, 0x3c
    rcx = t64;

    // 0x140a6d514: mov rsi, r14
    rsi = v6370;

    // 0x140a6d517: shr rsi, 0x20
    rsi = t65;

    // 0x140a6d51b: shr rsi, cl
    rsi = t66;

    // 0x140a6d51e: xor r10, r11
    r10 = t67;

    // 0x140a6d521: imul r10, r8
    r10 = t68;

    // 0x140a6d525: xor rsi, r14
    rsi = t69;

    // 0x140a6d528: imul rsi, rbx
    rsi = t70;

    // 0x140a6d52c: xor r10, rsi
    r10 = t71;

    // 0x140a6d539: xor r8, r10
    r8 = t72;

    // 0x140a6d546: mov r11, r15
    r11 = v6319;

    // 0x140a6d549: xor r11, r10
    r11 = t73;

    // 0x140a6d54c: imul r11, r10
    r11 = t74;

    // 0x140a6d550: mov rcx, r11
    rcx = v6448;

    // 0x140a6d553: shr rcx, 0x3c
    rcx = t75;

    // 0x140a6d557: mov rbx, r11
    rbx = v6448;

    // 0x140a6d55a: shr rbx, 0x20
    rbx = t76;

    // 0x140a6d55e: shr rbx, cl
    rbx = t77;

    // 0x140a6d561: xor rbx, r11
    rbx = t78;

    // 0x140a6d564: imul rbx, r10
    rbx = t79;

    // 0x140a6d568: xor rbx, rsi
    rbx = t80;

    // 0x140a6d575: xor r10, rbx
    r10 = t81;

    // 0x140a6d582: mov rbx, r15
    rbx = v6319;

    // 0x140a6d585: xor rbx, r11
    rbx = t82;

    // 0x140a6d588: imul rbx, r11
    rbx = t83;

    // 0x140a6d58c: mov rcx, rbx
    rcx = v6515;

    // 0x140a6d58f: shr rcx, 0x3c
    rcx = t84;

    // 0x140a6d593: mov r14, rbx
    r14 = v6515;

    // 0x140a6d596: shr r14, 0x20
    r14 = t85;

    // 0x140a6d59a: shr r14, cl
    r14 = t86;

    // 0x140a6d59d: or r10, r8
    r10 = t87;

    // 0x140a6d5a0: xor r14, rbx
    r14 = t88;

    // 0x140a6d5a3: imul r14, r11
    r14 = t89;

    // 0x140a6d5a7: xor r14, rsi
    r14 = t90;

    // 0x140a6d5b4: xor rcx, r14
    rcx = t91;

    // 0x140a6d5bb: mov r11, qword ptr [rbp - 0x18]
    r11 = v2850;

    // 0x140a6d5c5: lea rsi, [rdi + rdx]
    rsi = v5894;

    // 0x140a6d5c9: add rsi, rax
    rsi = v6593;

    // 0x140a6d5d6: sub r8, rsi
    r8 = t92;

    // 0x140a6d5e4: or rcx, r10
    rcx = t93;

    // 0x140a6d5e7: sete cl
    rcx = t94;

    // 0x140a6d5ea: mov r10, qword ptr [rbp - 0x58]
    r10 = v4328;

    // 0x140a6d5ee: or r10b, cl
    r10 = t95;

    // 0x140a6d5f1: movzx ecx, r10b
    rcx = t96;

    // 0x140a6d5f8: mov r10, rcx
    r10 = v6652;

    // 0x140a6d5fb: add rsi, r8
    rsi = v6595;

    // 0x140a6d608: sub rcx, rsi
    rcx = t97;

    // 0x140a6d60b: add rdi, qword ptr [rbp - 0xd0]
    rdi = t98;

    // 0x140a6d612: add rdi, rdx
    rdi = v6679;

    // 0x140a6d615: add rdi, rax
    rdi = v6687;

    // 0x140a6d618: add rdi, r8
    rdi = v6695;

    // 0x140a6d625: add rax, rdi
    rax = t99;

    // 0x140a6d62c: mov r11, r10
    r11 = v6659;

    // 0x140a6d633: add rax, rcx
    rax = v6713;

    // 0x140a6d646: mov rax, r9
    rax = v5379;

    // 0x140a6d64c: mov r10, qword ptr [rbp - 0x90]
    r10 = v3491;

    // 0x140a6d653: mov r8, r10
    r8 = v6783;

    // 0x140a6d656: sub r8, rax
    r8 = v6785;

    // 0x140a6d659: mov rsi, r8
    rsi = v6787;

    // 0x140a6d65c: imul rsi, qword ptr [rbp - 0x10]
    rsi = t100;

    // 0x140a6d661: add rax, rsi
    rax = v6797;

    // 0x140a6d664: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5744;

    // 0x140a6d668: or rcx, qword ptr [rbp - 0x38]
    rcx = v5599;

    // 0x140a6d66c: mov rdi, rcx
    rdi = v6811;

    // 0x140a6d67c: mov rdx, r9
    rdx = v5379;

    // 0x140a6d689: sub rdx, rax
    rdx = t101;

    // 0x140a6d68c: imul rdx, rdi
    rdx = v6868;

    // 0x140a6d690: add rsi, rdx
    rsi = t102;

    // 0x140a6d693: sub r8, rsi
    r8 = t103;

    // 0x140a6d6a6: mov rsi, r9
    rsi = v5379;

    // 0x140a6d6ac: sub rsi, rax
    rsi = t101;

    // 0x140a6d6bb: sub r9, rax
    r9 = t101;

    // 0x140a6d6be: add rax, rdx
    rax = t104;

    // 0x140a6d6c1: sub rsi, rdx
    rsi = t105;

    // 0x140a6d6c4: sub r9, rdx
    r9 = t106;

    // 0x140a6d6c7: mov r15, qword ptr [rbp - 0x88]
    r15 = v6092;

    // 0x140a6d6d2: add rax, rsi
    rax = v6973;

    // 0x140a6d6d5: sub r8, rsi
    r8 = v6888;

    // 0x140a6d6d8: sub r9, rsi
    r9 = v6989;

    // 0x140a6d6db: mov rcx, r8
    rcx = v7011;

    // 0x140a6d6e6: add rax, rcx
    rax = v7003;

    // 0x140a6d6e9: sub r9, rcx
    r9 = v7019;

    // 0x140a6d6ec: sub r8, rcx
    r8 = v7011;

    // 0x140a6d6f3: add rax, r9
    rax = v7044;

    // 0x140a6d6f6: sub r8, r9
    r8 = v7060;

    // 0x140a6d6fd: add r8, rax
    r8 = v7072;

    // 0x140a6d707: mov rdi, r10
    rdi = v6783;

    // 0x140a6d70a: mov ecx, edi
    rcx = t107;

    // 0x140a6d70c: and ecx, 0xebab89
    rcx = t108;

    // 0x140a6d712: add ecx, ecx
    rcx = t109;

    // 0x140a6d719: lea ebx, [r10 + rdx]
    rbx = t110;

    // 0x140a6d723: and ebx, r13d
    rbx = t111;

    // 0x140a6d726: neg ecx
    rcx = t112;

    // 0x140a6d728: lea eax, [r10 + rcx]
    rax = t113;

    // 0x140a6d72c: add eax, 0x1ebab89
    rax = t114;

    // 0x140a6d731: and eax, r13d
    rax = t115;

    // 0x140a6d734: mov rsi, r10
    rsi = v6783;

    // 0x140a6d737: shr rsi, 0x19
    rsi = t116;

    // 0x140a6d73b: mov rcx, r10
    rcx = v6783;

    // 0x140a6d73e: mov r14, r10
    r14 = v6783;

    // 0x140a6d741: shr rcx, 0x18
    rcx = t117;

    // 0x140a6d745: and ecx, 0xa5b06d
    rcx = t118;

    // 0x140a6d74f: setb dil
    rdi = t119;

    // 0x140a6d757: seta dl
    rdx = t120;

    // 0x140a6d75a: add esi, edi
    rsi = t121;

    // 0x140a6d762: lea r10d, [rsi + r11]
    r10 = t122;

    // 0x140a6d766: mov r8d, r10d
    r8 = t122;

    // 0x140a6d769: sub r10d, ecx
    r10 = t123;

    // 0x140a6d76c: sub r10d, edx
    r10 = t124;

    // 0x140a6d76f: mov r9d, r10d
    r9 = t124;

    // 0x140a6d772: shl r10, 0x19
    r10 = t125;

    // 0x140a6d776: or rax, r10
    rax = t126;

    // 0x140a6d779: and r8d, r13d
    r8 = t127;

    // 0x140a6d77c: and r9d, r13d
    r9 = t128;

    // 0x140a6d77f: mov rbx, r14
    rbx = v7188;

    // 0x140a6d782: mov r10, r14
    r10 = v7188;

    // 0x140a6d785: shr r10, 0x32
    r10 = t129;

    // 0x140a6d789: shr rbx, 0x31
    rbx = t130;

    // 0x140a6d78d: and ebx, 0x3630
    rbx = t131;

    // 0x140a6d799: setb r14b
    r14 = t132;

    // 0x140a6d7a6: sete r11b
    r11 = t133;

    // 0x140a6d7aa: and r11d, edi
    r11 = t134;

    // 0x140a6d7ad: or r11d, r14d
    r11 = t135;

    // 0x140a6d7b0: add ecx, edx
    rcx = t136;

    // 0x140a6d7b2: neg ecx
    rcx = t137;

    // 0x140a6d7bc: sete sil
    rsi = t138;

    // 0x140a6d7c0: and esi, edx
    rsi = t139;

    // 0x140a6d7c7: seta cl
    rcx = t140;

    // 0x140a6d7ca: or ecx, esi
    rcx = t141;

    // 0x140a6d7cc: or ecx, ebx
    rcx = t142;

    // 0x140a6d7ce: add r11d, r10d
    r11 = t143;

    // 0x140a6d7d1: sub r11d, ecx
    r11 = t144;

    // 0x140a6d7d4: add r11d, 0x1b18
    r11 = t145;

    // 0x140a6d7db: shl r11, 0x32
    r11 = t146;

    // 0x140a6d7e9: and rax, rcx
    rax = t147;

    // 0x140a6d7ec: or rax, r11
    rax = t148;

    // 0x140a6d7ef: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3504;

    // 0x140a6d7f6: sub rcx, rax
    rcx = t149;

    // 0x140a6d7f9: mov rsi, rax
    rsi = v7498;

    // 0x140a6d803: mov rdx, rcx
    rdx = v7507;

    // 0x140a6d806: mov rax, rcx
    rax = v7507;

    // 0x140a6d809: imul rdx, qword ptr [rbp - 0x10]
    rdx = t150;

    // 0x140a6d80e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3621;

    // 0x140a6d812: sub rcx, rsi
    rcx = t151;

    // 0x140a6d819: sub rcx, rdx
    rcx = t152;

    // 0x140a6d81c: sub rax, rdx
    rax = t153;

    // 0x140a6d81f: add rdx, rsi
    rdx = t154;

    // 0x140a6d822: mov r14, qword ptr [rbp - 0x38]
    r14 = v5599;

    // 0x140a6d826: or r14, r15
    r14 = v7581;

    // 0x140a6d829: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5744;

    // 0x140a6d82d: or rsi, r14
    rsi = v7583;

    // 0x140a6d830: imul rsi, rcx
    rsi = v7557;

    // 0x140a6d834: add rdx, rsi
    rdx = t155;

    // 0x140a6d837: sub rax, rsi
    rax = t156;

    // 0x140a6d83a: sub rcx, rsi
    rcx = t157;

    // 0x140a6d83d: mov rsi, rax
    rsi = v7611;

    // 0x140a6d844: add rdx, rsi
    rdx = v7603;

    // 0x140a6d847: sub rcx, rsi
    rcx = v7619;

    // 0x140a6d84a: sub rax, rsi
    rax = v7611;

    // 0x140a6d84d: mov r12, qword ptr [rbp - 0x30]
    r12 = v6613;

    // 0x140a6d855: add rdx, rcx
    rdx = v7633;

    // 0x140a6d858: sub rax, rcx
    rax = v7649;

    // 0x140a6d865: mov r11, qword ptr [rbp - 0x68]
    r11 = v3647;

    // 0x140a6d869: mov r8, r11
    r8 = v7681;

    // 0x140a6d86c: xor r8, rdi
    r8 = v7679;

    // 0x140a6d873: mov rcx, r8
    rcx = v7692;

    // 0x140a6d87a: mov rsi, r8
    rsi = v7692;

    // 0x140a6d884: mov r15, qword ptr [rbp - 0x18]
    r15 = v6659;

    // 0x140a6d88c: add rax, rdx
    rax = v7663;

    // 0x140a6d8a7: mov r8, r11
    r8 = v7681;

    // 0x140a6d8aa: xor r8, rdi
    r8 = v7757;

    // 0x140a6d8b1: mov rcx, r8
    rcx = v7768;

    // 0x140a6d8b8: mov rdx, r8
    rdx = v7768;

    // 0x140a6d8d6: mov r8, r11
    r8 = v7681;

    // 0x140a6d8d9: xor r8, rdi
    r8 = v7815;

    // 0x140a6d8e0: mov rcx, r8
    rcx = v7826;

    // 0x140a6d8e7: mov r9, r8
    r9 = v7826;

    // 0x140a6d915: mov rax, qword ptr [rbp - 0xb0]
    rax = v4874;

    // 0x140a6d924: movzx edi, byte ptr [rbp - 0xc0]
    rdi = t158;

    // 0x140a6d92b: sub edi, esi
    rdi = t159;

    // 0x140a6d92d: add edi, 0x8b9db40f
    rdi = t160;

    // 0x140a6d933: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3595;

    // 0x140a6d93a: mov ebx, r8d
    rbx = t161;

    // 0x140a6d93d: shr ebx, 0x1f
    rbx = t162;

    // 0x140a6d954: mov r10, r11
    r10 = v7681;

    // 0x140a6d957: xor r10, r9
    r10 = v7952;

    // 0x140a6d95e: mov rcx, r10
    rcx = v7963;

    // 0x140a6d961: mov r11, r10
    r11 = v7963;

    // 0x140a6d96c: shr r10, cl
    r10 = v7978;

    // 0x140a6d98e: or edx, ebx
    rdx = t162;

    // 0x140a6d990: imul edx, edi
    rdx = t163;

    // 0x140a6d993: lea ecx, [rsi + rdx]
    rcx = t164;

    // 0x140a6d996: add ecx, 0x74624bf1
    rcx = t165;

    // 0x140a6d9a6: imul rsi, rcx
    rsi = t166;

    // 0x140a6d9aa: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3517;

    // 0x140a6d9ae: sub rcx, rdx
    rcx = t167;

    // 0x140a6d9b5: sub rsi, rdx
    rsi = t168;

    // 0x140a6d9b8: add rdx, rcx
    rdx = v8066;

    // 0x140a6d9bb: sub rsi, rcx
    rsi = v8080;

    // 0x140a6d9c2: add rsi, rdx
    rsi = v8088;

    // 0x140a6d9c9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3634;

    // 0x140a6d9d0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2794;

    // 0x140a6d9d4: sub rsi, rdx
    rsi = t169;

    // 0x140a6d9d7: mov r8, qword ptr [rbp - 0x28]
    r8 = v6213;

    // 0x140a6d9db: mov rcx, r8
    rcx = v8139;

    // 0x140a6d9de: mov r11, qword ptr [rbp - 0x10]
    r11 = v5386;

    // 0x140a6d9e2: or rcx, r11
    rcx = v8143;

    // 0x140a6d9e5: or rcx, r14
    rcx = t170;

    // 0x140a6d9e8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5744;

    // 0x140a6d9ec: or rcx, rdi
    rcx = v8152;

    // 0x140a6d9ef: imul rcx, rsi
    rcx = t171;

    // 0x140a6d9f3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3962;

    // 0x140a6d9fa: sub rsi, rdx
    rsi = t172;

    // 0x140a6d9fd: sub rsi, rcx
    rsi = t173;

    // 0x140a6da00: add rcx, rdx
    rcx = t174;

    // 0x140a6da03: mov rdx, r15
    rdx = v7721;

    // 0x140a6da06: or rdx, r12
    rdx = v7657;

    // 0x140a6da14: add rsi, rcx
    rsi = v8190;

    // 0x140a6da28: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3530;

    // 0x140a6da2c: sub rdx, rcx
    rdx = t175;

    // 0x140a6da39: add rsi, rdx
    rsi = t176;

    // 0x140a6da49: or r14, r12
    r14 = v7583;

    // 0x140a6da4c: or r14, r8
    r14 = v8280;

    // 0x140a6da4f: or r14, r15
    r14 = v8287;

    // 0x140a6da52: or r14, rdi
    r14 = v8294;

    // 0x140a6da55: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4617;

    // 0x140a6da59: imul rcx, r14
    rcx = v8308;

    // 0x140a6da5d: or r14, r11
    r14 = t177;

    // 0x140a6da67: imul rsi, r14
    rsi = t178;

    // 0x140a6da6b: add rax, rsi
    rax = t179;

    // 0x140a6da7d: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5379;

    // 0x140a6da8a: mov r8, r15
    r8 = v8374;

    // 0x140a6dad7: or r12, r10
    r12 = v8490;

    // 0x140a6db25: or r12, r8
    r12 = v8640;

    // 0x140a6db2b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3530;

    // 0x140a6db2f: or eax, ecx
    rax = t180;

    // 0x140a6db31: lea r8d, [r15 + rcx]
    r8 = t181;

    // 0x140a6db35: mov edi, r8d
    rdi = t181;

    // 0x140a6db3b: mov r13, qword ptr [rbp - 0x50]
    r13 = v3556;

    // 0x140a6db3f: sub r13, r12
    r13 = v8679;

    // 0x140a6db46: imul r13, r11
    r13 = t182;

    // 0x140a6db4a: add r12, r13
    r12 = v8700;

    // 0x140a6db57: and edi, eax
    rdi = t183;

    // 0x140a6db61: mov r10, rcx
    r10 = v8656;

    // 0x140a6db64: shr rcx, 0x1d
    rcx = t184;

    // 0x140a6db68: mov rsi, r15
    rsi = v8374;

    // 0x140a6db75: lea r9d, [rsi + rcx]
    r9 = t185;

    // 0x140a6db79: or esi, ecx
    rsi = t186;

    // 0x140a6db7f: seta al
    rax = t187;

    // 0x140a6db87: seta dl
    rdx = t188;

    // 0x140a6db8a: add r9d, eax
    r9 = t189;

    // 0x140a6db8d: mov edi, r9d
    rdi = t189;

    // 0x140a6db90: and edi, ebx
    rdi = t190;

    // 0x140a6db92: sub r9d, esi
    r9 = t191;

    // 0x140a6db95: sub r9d, edx
    r9 = t192;

    // 0x140a6db98: and ebx, r9d
    rbx = t193;

    // 0x140a6db9b: shl r9, 0x1d
    r9 = t194;

    // 0x140a6db9f: or r8, r9
    r8 = v8857;

    // 0x140a6dba2: mov r9, r10
    r9 = v8740;

    // 0x140a6dba5: shr r9, 0x3a
    r9 = t195;

    // 0x140a6dba9: mov r11, r15
    r11 = v8374;

    // 0x140a6dbb3: or r10b, r9b
    r10 = t196;

    // 0x140a6dbb9: seta r14b
    r14 = t197;

    // 0x140a6dbbd: add ecx, eax
    rcx = t198;

    // 0x140a6dbc5: sete cl
    rcx = t199;

    // 0x140a6dbc8: and al, cl
    rax = t200;

    // 0x140a6dbca: or al, r14b
    rax = t201;

    // 0x140a6dbcf: seta cl
    rcx = t202;

    // 0x140a6dbdc: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4566;

    // 0x140a6dbe8: add esi, edx
    rsi = t203;

    // 0x140a6dbea: neg esi
    rsi = t204;

    // 0x140a6dbf2: sete sil
    rsi = t205;

    // 0x140a6dbf6: add r11b, r9b
    r11 = t196;

    // 0x140a6dbf9: add r11b, al
    r11 = t206;

    // 0x140a6dbfc: and dl, sil
    rdx = t207;

    // 0x140a6dbff: or dl, cl
    rdx = t208;

    // 0x140a6dc01: add dl, r10b
    rdx = t209;

    // 0x140a6dc04: sub r11b, dl
    r11 = t210;

    // 0x140a6dc11: and r8, rax
    r8 = t211;

    // 0x140a6dc14: movzx eax, r11b
    rax = t212;

    // 0x140a6dc18: shl rax, 0x3a
    rax = t213;

    // 0x140a6dc1c: sub r8, r12
    r8 = t214;

    // 0x140a6dc1f: add r8, rax
    r8 = t215;

    // 0x140a6dc22: mov rcx, r15
    rcx = v8374;

    // 0x140a6dc25: mov rax, r15
    rax = v8374;

    // 0x140a6dc28: mov r15, qword ptr [rbp - 0x48]
    r15 = v3530;

    // 0x140a6dc2c: or rax, r15
    rax = v9080;

    // 0x140a6dc2f: lea rdx, [rcx + r15]
    rdx = v9080;

    // 0x140a6dc33: mov rsi, rdx
    rsi = v9089;

    // 0x140a6dc36: sub rsi, rax
    rsi = t216;

    // 0x140a6dc39: imul r8, qword ptr [rbp - 0x58]
    r8 = v9068;

    // 0x140a6dc48: mov r11, rcx
    r11 = v9076;

    // 0x140a6dc4e: mov rdi, rdx
    rdi = v9089;

    // 0x140a6dc51: and rdi, rax
    rdi = t217;

    // 0x140a6dc54: mov r9, r15
    r9 = v9080;

    // 0x140a6dc57: shr r9, 0x29
    r9 = t218;

    // 0x140a6dc5b: mov r10, rcx
    r10 = v9076;

    // 0x140a6dc65: or ebx, r9d
    rbx = t219;

    // 0x140a6dc6b: adc r10d, r9d
    r10 = t220;

    // 0x140a6dc6e: and rax, rsi
    rax = t221;

    // 0x140a6dc74: sbb r10d, ebx
    r10 = t222;

    // 0x140a6dc77: shl r10, 0x29
    r10 = t223;

    // 0x140a6dc7b: sub rax, r12
    rax = t224;

    // 0x140a6dc7e: add rax, r10
    rax = t225;

    // 0x140a6dc81: add r13, r8
    r13 = t226;

    // 0x140a6dc84: mov r14, qword ptr [rbp - 0x50]
    r14 = v8681;

    // 0x140a6dc88: sub r14, r13
    r14 = t227;

    // 0x140a6dc8b: sub rax, r8
    rax = t228;

    // 0x140a6dc8e: mov r13, qword ptr [rbp - 0x88]
    r13 = v6092;

    // 0x140a6dc99: lea rdi, [r12 + r8]
    rdi = t229;

    // 0x140a6dc9d: add rdi, rax
    rdi = v9249;

    // 0x140a6dca0: sub r14, rax
    r14 = v9227;

    // 0x140a6dca3: mov r11, r14
    r11 = v9259;

    // 0x140a6dcab: add rdi, r11
    rdi = v9251;

    // 0x140a6dcae: mov r9, rcx
    r9 = v9076;

    // 0x140a6dcbe: and rdx, r10
    rdx = t230;

    // 0x140a6dcc5: shr r15, 0x23
    r15 = t231;

    // 0x140a6dccb: or ebx, r15d
    rbx = t232;

    // 0x140a6dcd1: adc ecx, r15d
    rcx = t233;

    // 0x140a6dcd4: and rsi, r10
    rsi = t234;

    // 0x140a6dcda: sbb ecx, ebx
    rcx = t235;

    // 0x140a6dce6: mov r9, qword ptr [rbp - 0x148]
    r9 = v4837;

    // 0x140a6dced: mov r10, qword ptr [rbp - 0x138]
    r10 = v5004;

    // 0x140a6dcf8: sub rsi, r12
    rsi = t236;

    // 0x140a6dcfb: shl rcx, 0x23
    rcx = t237;

    // 0x140a6dcff: add rsi, rcx
    rsi = t238;

    // 0x140a6dd02: sub rsi, r8
    rsi = t239;

    // 0x140a6dd05: sub rsi, rax
    rsi = v9404;

    // 0x140a6dd08: sub rsi, r11
    rsi = v9412;

    // 0x140a6dd0b: mov rax, r14
    rax = v9259;

    // 0x140a6dd0e: sub rax, r11
    rax = v9428;

    // 0x140a6dd11: mov r10, qword ptr [rbp - 0x30]
    r10 = v6613;

    // 0x140a6dd19: add rdi, rsi
    rdi = v9273;

    // 0x140a6dd1c: sub rax, rsi
    rax = v9430;

    // 0x140a6dd1f: mov r11, qword ptr [rbp - 0x18]
    r11 = v6659;

    // 0x140a6dd27: add rax, rdi
    rax = v9444;

    // 0x140a6dd38: mov rax, qword ptr [rbp - 0x178]
    rax = v2911;

    // 0x140a6dd5f: mov rax, qword ptr [rbp - 0x158]
    rax = v3336;

    // 0x140a6dd66: add rax, rdx
    rax = v9505;

    // 0x140a6dd69: mov r15, qword ptr [rbp - 0x58]
    r15 = v6811;

    // 0x140a6dd6d: imul rax, r15
    rax = v9507;

    // 0x140a6dd71: add rcx, rax
    rcx = v9517;

    // 0x140a6dd7a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3569;

    // 0x140a6dd81: movzx edi, r9b
    rdi = t240;

    // 0x140a6dd8f: imul rax, rdi
    rax = t241;

    // 0x140a6dd93: add rdi, rdx
    rdi = t242;

    // 0x140a6dd96: add rax, rdx
    rax = t243;

    // 0x140a6dd99: mov r14, qword ptr [rbp - 0x28]
    r14 = v6213;

    // 0x140a6dd9d: mov r8, r14
    r8 = v9573;

    // 0x140a6dda0: or r8, r13
    r8 = v9243;

    // 0x140a6dda7: add rcx, rsi
    rcx = v9521;

    // 0x140a6ddaa: sub rdi, rsi
    rdi = v9557;

    // 0x140a6ddad: sub rax, rsi
    rax = v9565;

    // 0x140a6ddb4: add rcx, rdi
    rcx = v9588;

    // 0x140a6ddb7: sub rax, rdi
    rax = v9604;

    // 0x140a6ddbe: add rax, rcx
    rax = v9616;

    // 0x140a6ddc1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6189;

    // 0x140a6ddcf: mov r12b, byte ptr [rbp - 1]
    r12 = t244;

    // 0x140a6ddd3: mov ecx, r12d
    rcx = t245;

    // 0x140a6ddd6: mov bl, byte ptr [rbp - 2]
    rbx = t246;

    // 0x140a6ddd9: or cl, bl
    rcx = t247;

    // 0x140a6ddea: setne cl
    rcx = t248;

    // 0x140a6dded: or cl, bl
    rcx = t248;

    // 0x140a6ddfb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8200;

    // 0x140a6de02: or rcx, rsi
    rcx = v9714;

    // 0x140a6de0f: imul rdi, rcx
    rdi = v9730;

    // 0x140a6de20: imul rcx, r9
    rcx = v9545;

    // 0x140a6de35: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3595;

    // 0x140a6de3c: mov r11, qword ptr [rbp - 0x98]
    r11 = v3962;

    // 0x140a6de43: sub r9, r11
    r9 = v9759;

    // 0x140a6de46: or rdx, r14
    rdx = v9671;

    // 0x140a6de49: or rdx, rsi
    rdx = v9771;

    // 0x140a6de4c: imul rdx, r9
    rdx = v9763;

    // 0x140a6de50: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3582;

    // 0x140a6de57: sub rbx, rdi
    rbx = t249;

    // 0x140a6de64: add rbx, r9
    rbx = t250;

    // 0x140a6de67: mov r10, rbx
    r10 = v9801;

    // 0x140a6de6a: imul r10, qword ptr [rbp - 0x10]
    r10 = t251;

    // 0x140a6de6f: add rdx, r11
    rdx = v9785;

    // 0x140a6de72: sub r11, r10
    r11 = t252;

    // 0x140a6de75: sub r11, rdi
    r11 = t253;

    // 0x140a6de78: add r11, r9
    r11 = t254;

    // 0x140a6de7b: imul r11, r15
    r11 = v9839;

    // 0x140a6de7f: or r8, rsi
    r8 = v9721;

    // 0x140a6de82: sub rbx, r10
    rbx = t255;

    // 0x140a6de85: sub rbx, r11
    rbx = t256;

    // 0x140a6de8c: add r10, rdi
    r10 = t257;

    // 0x140a6de8f: add r10, r11
    r10 = t258;

    // 0x140a6de9c: add rdi, r10
    rdi = t259;

    // 0x140a6de9f: add rdi, rbx
    rdi = v9896;

    // 0x140a6dea2: mov r13, qword ptr [rbp - 0x170]
    r13 = v3608;

    // 0x140a6dea9: mov r9, qword ptr [rbp - 0x90]
    r9 = v3491;

    // 0x140a6deb0: sub r13, r9
    r13 = t260;

    // 0x140a6deb3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8314;

    // 0x140a6deba: imul r13, rsi
    r13 = t261;

    // 0x140a6debe: add r13, r9
    r13 = t262;

    // 0x140a6dec1: imul rsi, qword ptr [rbp - 0x60]
    rsi = t263;

    // 0x140a6dec6: add rsi, qword ptr [rbp - 0xf0]
    rsi = t264;

    // 0x140a6decd: mov r9, rsi
    r9 = v9942;

    // 0x140a6ded0: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3634;

    // 0x140a6ded7: mov r14, qword ptr [rbp - 0x70]
    r14 = v8954;

    // 0x140a6dedb: sub rsi, r14
    rsi = v9952;

    // 0x140a6dee1: mov r10d, r12d
    r10 = t265;

    // 0x140a6deeb: or r10b, r8b
    r10 = t266;

    // 0x140a6deee: mov r11, qword ptr [rbp - 0x130]
    r11 = v5720;

    // 0x140a6defc: mov r12, qword ptr [rbp - 0x160]
    r12 = v2792;

    // 0x140a6df03: mov r11, qword ptr [rbp - 0x100]
    r11 = v6738;

    // 0x140a6df0e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v7092;

    // 0x140a6df1a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7727;

    // 0x140a6df26: mov r15, qword ptr [rbp - 0x78]
    r15 = v8108;

    // 0x140a6df2f: mov r15, qword ptr [rbp - 0x80]
    r15 = v8222;

    // 0x140a6df38: mov r15, qword ptr [rbp - 0x68]
    r15 = v8336;

    // 0x140a6df44: mov r15, qword ptr [rbp - 0x40]
    r15 = v8355;

    // 0x140a6df50: mov r15, qword ptr [rbp - 0x50]
    r15 = v9466;

    // 0x140a6df99: mov r9, qword ptr [rbp - 0x10]
    r9 = v5386;

    // 0x140a6dfa5: mov r8, qword ptr [rbp - 0x28]
    r8 = v6213;

    // 0x140a6dfb1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6659;

    // 0x140a6dfbb: add rcx, r14
    rcx = v9954;

    // 0x140a6dfc6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3478;

    // 0x140a6dfcd: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5263;

    // 0x140a6dfd4: lea rax, [rsi + rdx]
    rax = t267;

    // 0x140a6dfe2: sub rcx, rax
    rcx = t268;

    // 0x140a6dfe9: add rdx, rcx
    rdx = v10254;

    // 0x140a6dfec: mov rdi, rdx
    rdi = v10272;

    // 0x140a6dff9: sub rdx, rdi
    rdx = t269;

    // 0x140a6dffc: add rcx, rax
    rcx = v10256;

    // 0x140a6e009: add rax, rcx
    rax = t270;

    // 0x140a6e010: add rax, rdx
    rax = v10302;

    // 0x140a6e048: imul r10, r9
    r10 = t271;

    // 0x140a6e056: add rax, r10
    rax = t272;

    // 0x140a6e059: imul rax, qword ptr [rbp - 0x38]
    rax = v10378;

    // 0x140a6e05e: sub r10, rax
    r10 = t273;

    // 0x140a6e06b: add rcx, r10
    rcx = t274;

    // 0x140a6e073: sub r10, rcx
    r10 = v10390;

    // 0x140a6e080: add rdx, r10
    rdx = t275;

    // 0x140a6e08b: sub r10, rdx
    r10 = v10412;

    // 0x140a6e098: add rsi, r10
    rsi = t276;

    // 0x140a6e09f: sub r10, rsi
    r10 = v10434;

    // 0x140a6e0ac: add rdi, r10
    rdi = t277;

    // 0x140a6e0be: imul r9, r8
    r9 = t278;

    // 0x140a6e0c2: sub r10, rdi
    r10 = v10456;

    // 0x140a6e0c5: add r10, r8
    r10 = t279;

    // 0x140a6e0cc: add r9, qword ptr [rbp - 0xa8]
    r9 = t280;

    // 0x140a6e0d3: add r9, rax
    r9 = t281;

    // 0x140a6e0d6: add r9, rcx
    r9 = v10512;

    // 0x140a6e0d9: add r9, rdx
    r9 = v10520;

    // 0x140a6e0dc: add r9, rsi
    r9 = v10528;

    // 0x140a6e0df: add r9, rdi
    r9 = v10536;

    // 0x140a6e0e2: add r9, r10
    r9 = v10544;

    // 0x140a6e0e5: add r9, r11
    r9 = t282;

    // 0x140a6e0f2: add rax, r9
    rax = t283;

    // 0x140a6e0fc: pop rbp
    rbp = v2057;

    // 0x1403da0a2: mov rsp, r12
    rsp = v9994;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10009;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10022;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10035;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10048;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10061;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10087;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9636;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9746;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9904;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9815;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9930;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9950;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10233;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10610;

    // 0x14014ff7b: mov rax, rcx
    rax = v10604;

    // 0x14014ff88: mov r10, rsi
    r10 = v10738;

    // 0x14014ff8b: imul r10, r8
    r10 = t284;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10746;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t285;

    // 0x14014ff96: mov rcx, r10
    rcx = v10746;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t286;

    // 0x14014ff9d: shr rbx, cl
    rbx = t287;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10660;

    // 0x14014ffa3: xor rbx, r10
    rbx = t288;

    // 0x14014ffa6: imul rbx, r8
    rbx = t289;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t290;

    // 0x14014ffad: shl rax, 0x30
    rax = t291;

    // 0x14014ffb1: or rax, r9
    rax = t292;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t293;

    // 0x14014ffc9: neg rcx
    rcx = t294;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t295;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t296;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t297;

    // 0x14014fff8: imul rdx, rbx
    rdx = t298;

    // 0x140150003: sub r9, rdx
    r9 = t299;

    // 0x140150006: mov rdx, rax
    rdx = v10802;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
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
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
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
    *(uint8_t*)0x7fff001fee97 = t314;
    *(uint8_t*)0x7fff001fee96 = t315;
    *(uint8_t*)0x7fff001fee95 = t316;
    *(uint8_t*)0x7fff001fee94 = t317;
    *(uint8_t*)0x7fff001fee93 = t318;
    *(uint8_t*)0x7fff001fee92 = t319;
    *(uint8_t*)0x7fff001fee91 = t320;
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
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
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
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t349;
    *(uint8_t*)0x7fff001fef46 = t350;
    *(uint8_t*)0x7fff001fef45 = t351;
    *(uint8_t*)0x7fff001fef44 = t352;
    *(uint8_t*)0x7fff001fef43 = t353;
    *(uint8_t*)0x7fff001fef42 = t354;
    *(uint8_t*)0x7fff001fef41 = t355;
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
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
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
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t370;
    *(uint8_t*)0x7fff001fef9e = t371;
    *(uint8_t*)0x7fff001fef9d = t372;
    *(uint8_t*)0x7fff001fef9c = t373;
    *(uint8_t*)0x7fff001fef9b = t374;
    *(uint8_t*)0x7fff001fef9a = t375;
    *(uint8_t*)0x7fff001fef99 = t376;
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
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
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

    // 0x14048d52d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427471cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427471de: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a6c91d: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a6c930: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t384;
    *(uint8_t*)0x7fff001fedb6 = t385;
    *(uint8_t*)0x7fff001fedb5 = t386;
    *(uint8_t*)0x7fff001fedb4 = t387;
    *(uint8_t*)0x7fff001fedb3 = t388;
    *(uint8_t*)0x7fff001fedb2 = t389;
    *(uint8_t*)0x7fff001fedb1 = t390;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x140a6c950: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7b4561c77e0d917f;

    // 0x140a6c953: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140a6c963: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7b4561c77e0d9180;

    // 0x140a6c969: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x140a6c97b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6facdc0b8ccc277;

    // 0x140a6c97e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140a6c98e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6facdc0b8ccc278;

    // 0x140a6c994: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2898;

    // 0x140a6c9a0: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2911;

    // 0x140a6ca30: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca38: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca77: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca8b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca99: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6caa5: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6cad2: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0xad;
    *(uint8_t*)0x7fff001fecde = 0xb2;
    *(uint8_t*)0x7fff001fecdd = 0x35;
    *(uint8_t*)0x7fff001fecdc = 0xed;
    *(uint8_t*)0x7fff001fecdb = 0x1a;
    *(uint8_t*)0x7fff001fecda = 0x76;
    *(uint8_t*)0x7fff001fecd9 = 0x57;
    *(uint64_t*)0x7fff001fecd8 = v3336;

    // 0x140a6caf5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe7ada164c935153d;

    // 0x140a6caf8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140a6cb08: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe7ada164c935153e;

    // 0x140a6cb25: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3414;

    // 0x140a6cb53: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x89;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x6a;
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0xd8;
    *(uint8_t*)0x7fff001fed61 = 0x48;
    *(uint64_t*)0x7fff001fed60 = v3478;

    // 0x140a6cb5e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t391;
    *(uint8_t*)0x7fff001feda6 = t392;
    *(uint8_t*)0x7fff001feda5 = t393;
    *(uint8_t*)0x7fff001feda4 = t394;
    *(uint8_t*)0x7fff001feda3 = t395;
    *(uint8_t*)0x7fff001feda2 = t396;
    *(uint8_t*)0x7fff001feda1 = t397;
    *(uint64_t*)0x7fff001feda0 = v3491;

    // 0x140a6cb69: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t398;
    *(uint8_t*)0x7fff001fed96 = t399;
    *(uint8_t*)0x7fff001fed95 = t400;
    *(uint8_t*)0x7fff001fed94 = t401;
    *(uint8_t*)0x7fff001fed93 = t402;
    *(uint8_t*)0x7fff001fed92 = t403;
    *(uint8_t*)0x7fff001fed91 = t404;
    *(uint64_t*)0x7fff001fed90 = v3504;

    // 0x140a6cb74: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3517;

    // 0x140a6cb7f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t405;
    *(uint8_t*)0x7fff001fedee = t406;
    *(uint8_t*)0x7fff001feded = t407;
    *(uint8_t*)0x7fff001fedec = t408;
    *(uint8_t*)0x7fff001fedeb = t409;
    *(uint8_t*)0x7fff001fedea = t410;
    *(uint8_t*)0x7fff001fede9 = t411;
    *(uint64_t*)0x7fff001fede8 = v3530;

    // 0x140a6cb8a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3543;

    // 0x140a6cb98: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t412;
    *(uint8_t*)0x7fff001fede6 = t413;
    *(uint8_t*)0x7fff001fede5 = t414;
    *(uint8_t*)0x7fff001fede4 = t415;
    *(uint8_t*)0x7fff001fede3 = t416;
    *(uint8_t*)0x7fff001fede2 = t417;
    *(uint8_t*)0x7fff001fede1 = t418;
    *(uint64_t*)0x7fff001fede0 = v3556;

    // 0x140a6cba3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t419;
    *(uint8_t*)0x7fff001fed76 = t420;
    *(uint8_t*)0x7fff001fed75 = t421;
    *(uint8_t*)0x7fff001fed74 = t422;
    *(uint8_t*)0x7fff001fed73 = t423;
    *(uint8_t*)0x7fff001fed72 = t424;
    *(uint8_t*)0x7fff001fed71 = t425;
    *(uint64_t*)0x7fff001fed70 = v3569;

    // 0x140a6cbb1: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t426;
    *(uint8_t*)0x7fff001fecce = t427;
    *(uint8_t*)0x7fff001feccd = t428;
    *(uint8_t*)0x7fff001feccc = t429;
    *(uint8_t*)0x7fff001feccb = t430;
    *(uint8_t*)0x7fff001fecca = t431;
    *(uint8_t*)0x7fff001fecc9 = t432;
    *(uint64_t*)0x7fff001fecc8 = v3582;

    // 0x140a6cbbf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t433;
    *(uint8_t*)0x7fff001fed6e = t434;
    *(uint8_t*)0x7fff001fed6d = t435;
    *(uint8_t*)0x7fff001fed6c = t436;
    *(uint8_t*)0x7fff001fed6b = t437;
    *(uint8_t*)0x7fff001fed6a = t438;
    *(uint8_t*)0x7fff001fed69 = t439;
    *(uint64_t*)0x7fff001fed68 = v3595;

    // 0x140a6cbcd: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t440;
    *(uint8_t*)0x7fff001fecc6 = t441;
    *(uint8_t*)0x7fff001fecc5 = t442;
    *(uint8_t*)0x7fff001fecc4 = t443;
    *(uint8_t*)0x7fff001fecc3 = t444;
    *(uint8_t*)0x7fff001fecc2 = t445;
    *(uint8_t*)0x7fff001fecc1 = t446;
    *(uint64_t*)0x7fff001fecc0 = v3608;

    // 0x140a6cbdb: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t447;
    *(uint8_t*)0x7fff001fedd6 = t448;
    *(uint8_t*)0x7fff001fedd5 = t449;
    *(uint8_t*)0x7fff001fedd4 = t450;
    *(uint8_t*)0x7fff001fedd3 = t451;
    *(uint8_t*)0x7fff001fedd2 = t452;
    *(uint8_t*)0x7fff001fedd1 = t453;
    *(uint64_t*)0x7fff001fedd0 = v3621;

    // 0x140a6cbe6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v3634;

    // 0x140a6cbf1: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3647;

    // 0x140a6cc03: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3403;

    // 0x140a6cc54: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3759;

    // 0x140a6cc8c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3816;

    // 0x140a6ccbf: cmp rax, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ccf1: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2792;

    // 0x140a6cd69: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3962;

    // 0x140a6cde4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x6a;

    // 0x140a6ce3c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4364;

    // 0x140a6ced5: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4328;

    // 0x140a6cee9: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4566;

    // 0x140a6cf26: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4617;

    // 0x140a6cf65: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x30;
    *(uint8_t*)0x7fff001fed16 = 0x87;
    *(uint8_t*)0x7fff001fed15 = 0xda;
    *(uint8_t*)0x7fff001fed14 = 0x91;
    *(uint8_t*)0x7fff001fed13 = 0xe8;
    *(uint8_t*)0x7fff001fed12 = 0x30;
    *(uint8_t*)0x7fff001fed11 = 0xb0;
    *(uint64_t*)0x7fff001fed10 = v4689;

    // 0x140a6cfca: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0xd1;
    *(uint8_t*)0x7fff001fecee = 0xde;
    *(uint8_t*)0x7fff001feced = 0xb0;
    *(uint8_t*)0x7fff001fecec = 0x25;
    *(uint8_t*)0x7fff001feceb = 0x4a;
    *(uint8_t*)0x7fff001fecea = 0xc3;
    *(uint8_t*)0x7fff001fece9 = 0xe9;
    *(uint64_t*)0x7fff001fece8 = v4837;

    // 0x140a6d067: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x14;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v5004;

    // 0x140a6d14b: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t461;
    *(uint8_t*)0x7fff001fece6 = t462;
    *(uint8_t*)0x7fff001fece5 = t463;
    *(uint8_t*)0x7fff001fece4 = t464;
    *(uint8_t*)0x7fff001fece3 = t465;
    *(uint8_t*)0x7fff001fece2 = t466;
    *(uint8_t*)0x7fff001fece1 = t467;
    *(uint64_t*)0x7fff001fece0 = v5263;

    // 0x140a6d1a1: cmp r10, rax
    *(bytes<0>*)<sym> = t468;

    // 0x140a6d1be: and eax, edi
    *(bytes<0>*)<sym> = t469;

    // 0x140a6d1c3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v5386;

    // 0x140a6d278: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5599;

    // 0x140a6d290: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xf9;
    *(uint8_t*)0x7fff001fecf6 = 0xe9;
    *(uint8_t*)0x7fff001fecf5 = 0x2f;
    *(uint8_t*)0x7fff001fecf4 = 0x77;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xf3;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v5631;

    // 0x140a6d2dc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb3;
    *(uint8_t*)0x7fff001fed06 = 0xa6;
    *(uint8_t*)0x7fff001fed05 = 0xe5;
    *(uint8_t*)0x7fff001fed04 = 0xd0;
    *(uint8_t*)0x7fff001fed03 = 0xf6;
    *(uint8_t*)0x7fff001fed02 = 0x78;
    *(uint8_t*)0x7fff001fed01 = 0x8d;
    *(uint64_t*)0x7fff001fed00 = v5720;

    // 0x140a6d2f5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5744;

    // 0x140a6d3b4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x14;
    *(uint8_t*)0x7fff001fed1e = 0x2e;
    *(uint8_t*)0x7fff001fed1d = 0xc5;
    *(uint8_t*)0x7fff001fed1c = 0x10;
    *(uint8_t*)0x7fff001fed1b = 0x9;
    *(uint8_t*)0x7fff001fed1a = 0xf0;
    *(uint8_t*)0x7fff001fed19 = 0xcc;
    *(uint64_t*)0x7fff001fed18 = v5973;

    // 0x140a6d3f7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x75;
    *(uint8_t*)0x7fff001fed26 = 0x6f;
    *(uint8_t*)0x7fff001fed25 = 0xe;
    *(uint8_t*)0x7fff001fed24 = 0xcf;
    *(uint8_t*)0x7fff001fed23 = 0x16;
    *(uint8_t*)0x7fff001fed22 = 0x58;
    *(uint8_t*)0x7fff001fed21 = 0xb5;
    *(uint64_t*)0x7fff001fed20 = v6053;

    // 0x140a6d417: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6092;

    // 0x140a6d46d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x7c;
    *(uint8_t*)0x7fff001fed2e = 0x2a;
    *(uint8_t*)0x7fff001fed2d = 0x96;
    *(uint8_t*)0x7fff001fed2c = 0xe1;
    *(uint8_t*)0x7fff001fed2b = 0xba;
    *(uint8_t*)0x7fff001fed2a = 0xfd;
    *(uint8_t*)0x7fff001fed29 = 0x7e;
    *(uint64_t*)0x7fff001fed28 = v6189;

    // 0x140a6d4b3: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x4;
    *(uint8_t*)0x7fff001fed0e = 0x8;
    *(uint8_t*)0x7fff001fed0d = 0xa;
    *(uint8_t*)0x7fff001fed0c = 0xd1;
    *(uint8_t*)0x7fff001fed0b = 0x52;
    *(uint8_t*)0x7fff001fed0a = 0xbc;
    *(uint8_t*)0x7fff001fed09 = 0x6e;
    *(uint64_t*)0x7fff001fed08 = v6271;

    // 0x140a6d5e0: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6613;

    // 0x140a6d5f1: movzx ecx, r10b
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x140a6d62f: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6659;

    // 0x140a6d636: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t479;
    *(uint8_t*)0x7fff001fed36 = t480;
    *(uint8_t*)0x7fff001fed35 = t481;
    *(uint8_t*)0x7fff001fed34 = t482;
    *(uint8_t*)0x7fff001fed33 = t483;
    *(uint8_t*)0x7fff001fed32 = t484;
    *(uint8_t*)0x7fff001fed31 = t485;
    *(uint64_t*)0x7fff001fed30 = v6738;

    // 0x140a6d66f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6811;

    // 0x140a6d67f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5379;

    // 0x140a6d696: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x45;
    *(uint8_t*)0x7fff001fed86 = 0x2a;
    *(uint8_t*)0x7fff001fed85 = 0x70;
    *(uint8_t*)0x7fff001fed84 = 0x5f;
    *(uint8_t*)0x7fff001fed83 = 0xa8;
    *(uint8_t*)0x7fff001fed82 = 0xb6;
    *(uint8_t*)0x7fff001fed81 = 0x1c;
    *(uint64_t*)0x7fff001fed80 = v4874;

    // 0x140a6d6e2: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6213;

    // 0x140a6d700: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t486;
    *(uint8_t*)0x7fff001fed3e = t487;
    *(uint8_t*)0x7fff001fed3d = t488;
    *(uint8_t*)0x7fff001fed3c = t489;
    *(uint8_t*)0x7fff001fed3b = t490;
    *(uint8_t*)0x7fff001fed3a = t491;
    *(uint8_t*)0x7fff001fed39 = t492;
    *(uint64_t*)0x7fff001fed38 = v7092;

    // 0x140a6d70a: mov ecx, edi
    *(bytes<0>*)<sym> = t493;

    // 0x140a6d70c: and ecx, 0xebab89
    *(bytes<0>*)<sym> = t494;

    // 0x140a6d712: add ecx, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x140a6d719: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t496;

    // 0x140a6d723: and ebx, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x140a6d726: neg ecx
    *(bytes<0>*)<sym> = t498;

    // 0x140a6d728: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t499;

    // 0x140a6d72c: add eax, 0x1ebab89
    *(bytes<0>*)<sym> = t500;

    // 0x140a6d731: and eax, r13d
    *(bytes<0>*)<sym> = t501;

    // 0x140a6d745: and ecx, 0xa5b06d
    *(bytes<0>*)<sym> = t502;

    // 0x140a6d74d: cmp ebx, edx
    *(bytes<0>*)<sym> = t503;

    // 0x140a6d755: cmp eax, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x140a6d75a: add esi, edi
    *(bytes<0>*)<sym> = t505;

    // 0x140a6d762: lea r10d, [rsi + r11]
    *(bytes<0>*)<sym> = t506;

    // 0x140a6d769: sub r10d, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x140a6d76c: sub r10d, edx
    *(bytes<0>*)<sym> = t508;

    // 0x140a6d779: and r8d, r13d
    *(bytes<0>*)<sym> = t509;

    // 0x140a6d77c: and r9d, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x140a6d78d: and ebx, 0x3630
    *(bytes<0>*)<sym> = t511;

    // 0x140a6d796: cmp r8d, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x140a6d7a0: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t513;

    // 0x140a6d7aa: and r11d, edi
    *(bytes<0>*)<sym> = t514;

    // 0x140a6d7ad: or r11d, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x140a6d7b0: add ecx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x140a6d7b2: neg ecx
    *(bytes<0>*)<sym> = t517;

    // 0x140a6d7b6: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t518;

    // 0x140a6d7c0: and esi, edx
    *(bytes<0>*)<sym> = t519;

    // 0x140a6d7c4: cmp r9d, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x140a6d7ca: or ecx, esi
    *(bytes<0>*)<sym> = t521;

    // 0x140a6d7cc: or ecx, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x140a6d7ce: add r11d, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x140a6d7d1: sub r11d, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x140a6d7d4: add r11d, 0x1b18
    *(bytes<0>*)<sym> = t525;

    // 0x140a6d7fc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t526;
    *(uint8_t*)0x7fff001fed46 = t527;
    *(uint8_t*)0x7fff001fed45 = t528;
    *(uint8_t*)0x7fff001fed44 = t529;
    *(uint8_t*)0x7fff001fed43 = t530;
    *(uint8_t*)0x7fff001fed42 = t531;
    *(uint8_t*)0x7fff001fed41 = t532;
    *(uint64_t*)0x7fff001fed40 = v7498;

    // 0x140a6d815: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t533;
    *(uint8_t*)0x7fff001fedd6 = t534;
    *(uint8_t*)0x7fff001fedd5 = t535;
    *(uint8_t*)0x7fff001fedd4 = t536;
    *(uint8_t*)0x7fff001fedd3 = t537;
    *(uint8_t*)0x7fff001fedd2 = t538;
    *(uint8_t*)0x7fff001fedd1 = t539;
    *(uint64_t*)0x7fff001fedd0 = v7538;

    // 0x140a6d88f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t540;
    *(uint8_t*)0x7fff001fed96 = t541;
    *(uint8_t*)0x7fff001fed95 = t542;
    *(uint8_t*)0x7fff001fed94 = t543;
    *(uint8_t*)0x7fff001fed93 = t544;
    *(uint8_t*)0x7fff001fed92 = t545;
    *(uint8_t*)0x7fff001fed91 = t546;
    *(uint64_t*)0x7fff001fed90 = v7727;

    // 0x140a6d924: movzx edi, byte ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t547;

    // 0x140a6d92b: sub edi, esi
    *(bytes<0>*)<sym> = t548;

    // 0x140a6d92d: add edi, 0x8b9db40f
    *(bytes<0>*)<sym> = t549;

    // 0x140a6d93a: mov ebx, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x140a6d93d: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t551;

    // 0x140a6d985: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde551e73d6b70121;

    // 0x140a6d990: imul edx, edi
    *(bytes<0>*)<sym> = t552;

    // 0x140a6d993: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t553;

    // 0x140a6d996: add ecx, 0x74624bf1
    *(bytes<0>*)<sym> = t554;

    // 0x140a6d9c5: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v8108;

    // 0x140a6da09: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8200;

    // 0x140a6da17: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t555;
    *(uint8_t*)0x7fff001fedb6 = t556;
    *(uint8_t*)0x7fff001fedb5 = t557;
    *(uint8_t*)0x7fff001fedb4 = t558;
    *(uint8_t*)0x7fff001fedb3 = t559;
    *(uint8_t*)0x7fff001fedb2 = t560;
    *(uint8_t*)0x7fff001fedb1 = t561;
    *(uint64_t*)0x7fff001fedb0 = v8222;

    // 0x140a6da60: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t562;
    *(uint8_t*)0x7fff001fed4e = t563;
    *(uint8_t*)0x7fff001fed4d = t564;
    *(uint8_t*)0x7fff001fed4c = t565;
    *(uint8_t*)0x7fff001fed4b = t566;
    *(uint8_t*)0x7fff001fed4a = t567;
    *(uint8_t*)0x7fff001fed49 = t568;
    *(uint64_t*)0x7fff001fed48 = v8314;

    // 0x140a6da6e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t569;
    *(uint8_t*)0x7fff001fedce = t570;
    *(uint8_t*)0x7fff001fedcd = t571;
    *(uint8_t*)0x7fff001fedcc = t572;
    *(uint8_t*)0x7fff001fedcb = t573;
    *(uint8_t*)0x7fff001fedca = t574;
    *(uint8_t*)0x7fff001fedc9 = t575;
    *(uint64_t*)0x7fff001fedc8 = v8336;

    // 0x140a6da79: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v8355;

    // 0x140a6daa5: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6daae: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x140a6dadc: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6daec: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6dafb: test ecx, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x140a6db09: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x140a6db2f: or eax, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x140a6db31: lea r8d, [r15 + rcx]
    *(bytes<0>*)<sym> = t576;

    // 0x140a6db42: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t577;
    *(uint8_t*)0x7fff001fede6 = t578;
    *(uint8_t*)0x7fff001fede5 = t579;
    *(uint8_t*)0x7fff001fede4 = t580;
    *(uint8_t*)0x7fff001fede3 = t581;
    *(uint8_t*)0x7fff001fede2 = t582;
    *(uint8_t*)0x7fff001fede1 = t583;
    *(uint64_t*)0x7fff001fede0 = v8681;

    // 0x140a6db57: and edi, eax
    *(bytes<0>*)<sym> = t584;

    // 0x140a6db75: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t585;

    // 0x140a6db79: or esi, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x140a6db7d: cmp edx, edi
    *(bytes<0>*)<sym> = t586;

    // 0x140a6db84: cmp r8d, edi
    *(bytes<0>*)<sym> = t586;

    // 0x140a6db8a: add r9d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x140a6db90: and edi, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x140a6db92: sub r9d, esi
    *(bytes<0>*)<sym> = t589;

    // 0x140a6db95: sub r9d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x140a6db98: and ebx, r9d
    *(bytes<0>*)<sym> = t591;

    // 0x140a6dbb6: cmp r14d, edi
    *(bytes<0>*)<sym> = t592;

    // 0x140a6dbbd: add ecx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x140a6dbbf: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t594;

    // 0x140a6dbcd: cmp ebx, edi
    *(bytes<0>*)<sym> = t595;

    // 0x140a6dbe4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8954;

    // 0x140a6dbe8: add esi, edx
    *(bytes<0>*)<sym> = t596;

    // 0x140a6dbea: neg esi
    *(bytes<0>*)<sym> = t597;

    // 0x140a6dbec: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t598;

    // 0x140a6dc14: movzx eax, r11b
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x140a6dc65: or ebx, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x140a6dc68: cmp rdi, r11
    *(bytes<0>*)<sym> = v9118;

    // 0x140a6dc6b: adc r10d, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x140a6dc71: cmp rdi, rax
    *(bytes<0>*)<sym> = t603;

    // 0x140a6dc74: sbb r10d, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x140a6dccb: or ebx, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x140a6dcce: cmp rdx, r9
    *(bytes<0>*)<sym> = v9292;

    // 0x140a6dcd1: adc ecx, r15d
    *(bytes<0>*)<sym> = t606;

    // 0x140a6dcd7: cmp rdx, rsi
    *(bytes<0>*)<sym> = t607;

    // 0x140a6dcda: sbb ecx, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x140a6dcf4: mov qword ptr [rdx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9368;

    // 0x140a6dd2a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t609;
    *(uint8_t*)0x7fff001fede6 = t610;
    *(uint8_t*)0x7fff001fede5 = t611;
    *(uint8_t*)0x7fff001fede4 = t612;
    *(uint8_t*)0x7fff001fede3 = t613;
    *(uint8_t*)0x7fff001fede2 = t614;
    *(uint8_t*)0x7fff001fede1 = t615;
    *(uint64_t*)0x7fff001fede0 = v9466;

    // 0x140a6dd81: movzx edi, r9b
    *(bytes<0>*)<sym> = t616;
    *(bytes<0>*)<sym> = t617;

    // 0x140a6ddd3: mov ecx, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x140a6ddf2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9694;

    // 0x140a6dee1: mov r10d, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x140a6df0a: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t619;
    *(uint8_t*)0x7fff001fee46 = t620;
    *(uint8_t*)0x7fff001fee45 = t621;
    *(uint8_t*)0x7fff001fee44 = t622;
    *(uint8_t*)0x7fff001fee43 = t623;
    *(uint8_t*)0x7fff001fee42 = t624;
    *(uint8_t*)0x7fff001fee41 = t625;
    *(uint64_t*)0x7fff001fee40 = v9996;

    // 0x140a6df15: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t626;
    *(uint8_t*)0x7fff001fee4e = t627;
    *(uint8_t*)0x7fff001fee4d = t628;
    *(uint8_t*)0x7fff001fee4c = t629;
    *(uint8_t*)0x7fff001fee4b = t630;
    *(uint8_t*)0x7fff001fee4a = t631;
    *(uint8_t*)0x7fff001fee49 = t632;
    *(uint64_t*)0x7fff001fee48 = v10009;

    // 0x140a6df21: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t633;
    *(uint8_t*)0x7fff001fee76 = t634;
    *(uint8_t*)0x7fff001fee75 = t635;
    *(uint8_t*)0x7fff001fee74 = t636;
    *(uint8_t*)0x7fff001fee73 = t637;
    *(uint8_t*)0x7fff001fee72 = t638;
    *(uint8_t*)0x7fff001fee71 = t639;
    *(uint64_t*)0x7fff001fee70 = v10022;

    // 0x140a6df2a: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10035;

    // 0x140a6df33: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t640;
    *(uint8_t*)0x7fff001fee96 = t641;
    *(uint8_t*)0x7fff001fee95 = t642;
    *(uint8_t*)0x7fff001fee94 = t643;
    *(uint8_t*)0x7fff001fee93 = t644;
    *(uint8_t*)0x7fff001fee92 = t645;
    *(uint8_t*)0x7fff001fee91 = t646;
    *(uint64_t*)0x7fff001fee90 = v10048;

    // 0x140a6df3c: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t647;
    *(uint8_t*)0x7fff001feece = t648;
    *(uint8_t*)0x7fff001feecd = t649;
    *(uint8_t*)0x7fff001feecc = t650;
    *(uint8_t*)0x7fff001feecb = t651;
    *(uint8_t*)0x7fff001feeca = t652;
    *(uint8_t*)0x7fff001feec9 = t653;
    *(uint64_t*)0x7fff001feec8 = v10061;

    // 0x140a6df48: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10074;

    // 0x140a6df54: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t654;
    *(uint8_t*)0x7fff001fef2e = t655;
    *(uint8_t*)0x7fff001fef2d = t656;
    *(uint8_t*)0x7fff001fef2c = t657;
    *(uint8_t*)0x7fff001fef2b = t658;
    *(uint8_t*)0x7fff001fef2a = t659;
    *(uint8_t*)0x7fff001fef29 = t660;
    *(uint64_t*)0x7fff001fef28 = v10087;

    // 0x140a6df5c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xad;
    *(uint8_t*)0x7fff001fef36 = 0xb2;
    *(uint8_t*)0x7fff001fef35 = 0x35;
    *(uint8_t*)0x7fff001fef34 = 0xed;
    *(uint8_t*)0x7fff001fef33 = 0x1a;
    *(uint8_t*)0x7fff001fef32 = 0x76;
    *(uint8_t*)0x7fff001fef31 = 0x57;
    *(uint64_t*)0x7fff001fef30 = v9636;

    // 0x140a6df64: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t661;
    *(uint8_t*)0x7fff001fef3e = t662;
    *(uint8_t*)0x7fff001fef3d = t663;
    *(uint8_t*)0x7fff001fef3c = t664;
    *(uint8_t*)0x7fff001fef3b = t665;
    *(uint8_t*)0x7fff001fef3a = t666;
    *(uint8_t*)0x7fff001fef39 = t667;
    *(uint64_t*)0x7fff001fef38 = v9746;

    // 0x140a6df6c: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t668;
    *(uint8_t*)0x7fff001fef46 = t669;
    *(uint8_t*)0x7fff001fef45 = t670;
    *(uint8_t*)0x7fff001fef44 = t671;
    *(uint8_t*)0x7fff001fef43 = t672;
    *(uint8_t*)0x7fff001fef42 = t673;
    *(uint8_t*)0x7fff001fef41 = t674;
    *(uint64_t*)0x7fff001fef40 = v9904;

    // 0x140a6df74: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t675;
    *(uint8_t*)0x7fff001fef66 = t676;
    *(uint8_t*)0x7fff001fef65 = t677;
    *(uint8_t*)0x7fff001fef64 = t678;
    *(uint8_t*)0x7fff001fef63 = t679;
    *(uint8_t*)0x7fff001fef62 = t680;
    *(uint8_t*)0x7fff001fef61 = t681;
    *(uint64_t*)0x7fff001fef60 = v9815;

    // 0x140a6df7c: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t682;
    *(uint8_t*)0x7fff001fef96 = t683;
    *(uint8_t*)0x7fff001fef95 = t684;
    *(uint8_t*)0x7fff001fef94 = t685;
    *(uint8_t*)0x7fff001fef93 = t686;
    *(uint8_t*)0x7fff001fef92 = t687;
    *(uint8_t*)0x7fff001fef91 = t688;
    *(uint64_t*)0x7fff001fef90 = v9930;

    // 0x140a6df84: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t689;
    *(uint8_t*)0x7fff001fef9e = t690;
    *(uint8_t*)0x7fff001fef9d = t691;
    *(uint8_t*)0x7fff001fef9c = t692;
    *(uint8_t*)0x7fff001fef9b = t693;
    *(uint8_t*)0x7fff001fef9a = t694;
    *(uint8_t*)0x7fff001fef99 = t695;
    *(uint64_t*)0x7fff001fef98 = v9950;

    // 0x140a6dfbe: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10233;

    // 0x140a6e013: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t696;
    *(uint8_t*)0x7fff001fefde = t697;
    *(uint8_t*)0x7fff001fefdd = t698;
    *(uint8_t*)0x7fff001fefdc = t699;
    *(uint8_t*)0x7fff001fefdb = t700;
    *(uint8_t*)0x7fff001fefda = t701;
    *(uint8_t*)0x7fff001fefd9 = t702;
    *(uint64_t*)0x7fff001fefd8 = v10314;

    // 0x140a6e02f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10343;

    // 0x1403da0a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x1403da0aa;

    // 0x1403da0b2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x1403da0b6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t703;
    *(uint8_t*)0x7fff001feff6 = t704;
    *(uint8_t*)0x7fff001feff5 = t705;
    *(uint8_t*)0x7fff001feff4 = t706;
    *(uint8_t*)0x7fff001feff3 = t707;
    *(uint8_t*)0x7fff001feff2 = t708;
    *(uint8_t*)0x7fff001feff1 = t709;
    *(uint64_t*)0x7fff001feff0 = v10616;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t710;
    *(uint8_t*)0x7fff001fefee = t711;
    *(uint8_t*)0x7fff001fefed = t712;
    *(uint8_t*)0x7fff001fefec = t713;
    *(uint8_t*)0x7fff001fefeb = t714;
    *(uint8_t*)0x7fff001fefea = t715;
    *(uint8_t*)0x7fff001fefe9 = t716;
    *(uint64_t*)0x7fff001fefe8 = v10624;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t717;
    *(uint8_t*)0x7fff001fefe6 = t718;
    *(uint8_t*)0x7fff001fefe5 = t719;
    *(uint8_t*)0x7fff001fefe4 = t720;
    *(uint8_t*)0x7fff001fefe3 = t721;
    *(uint8_t*)0x7fff001fefe2 = t722;
    *(uint8_t*)0x7fff001fefe1 = t723;
    *(uint64_t*)0x7fff001fefe0 = v10656;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t724;
    *(uint8_t*)0x7fff001fefde = t725;
    *(uint8_t*)0x7fff001fefdd = t726;
    *(uint8_t*)0x7fff001fefdc = t727;
    *(uint8_t*)0x7fff001fefdb = t728;
    *(uint8_t*)0x7fff001fefda = t729;
    *(uint8_t*)0x7fff001fefd9 = t730;
    *(uint64_t*)0x7fff001fefd8 = v10654;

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
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;
```
