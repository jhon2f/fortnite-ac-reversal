# Devirtualized pseudocode — chain driver_14040e440

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e440` |
| seed | `0x8fd9584320997965` |
| insns_emulated | `4000` |
| expected_insns | `1559` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2585e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1466 |
| raw mem_writes | 6371 |
| stmts after lifting | 3233 |
| constant-only writes before fold | 1759 |
| constant-only writes after fold  | 1759 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 1129 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25860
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
   t21 = (v4894 + v2782)
   t22 = (v4902 + 0xffffffffffffffc8)
   t23 = -(v4894)
   t24 = (v7221 ^ v7217)
   t25 = (v7223 * v7217)
   t26 = (v7234 >> 0x3c)
   t27 = (v7243 >> 0x20)
   t28 = (v7245 >> (zext<64>(extract<7:0>(v7236)) & 0x3f))
   t29 = (v7252 ^ v7230)
   t30 = (v7270 * v7217)
   t31 = (v7283 ^ v7281)
   t32 = (v7285 * v7281)
   t33 = (v7296 >> 0x3c)
   t34 = (v7305 >> 0x20)
   t35 = (v7307 >> (zext<64>(extract<7:0>(v7298)) & 0x3f))
   t36 = (v7314 ^ v7292)
   t37 = (v7321 * v7281)
   t38 = (v7328 ^ v7277)
   t39 = (v7341 ^ v7339)
   t40 = (v7345 * v7339)
   t41 = (v7356 >> 0x3c)
   t42 = (v7365 >> 0x20)
   t43 = (v7367 >> (zext<64>(extract<7:0>(v7358)) & 0x3f))
   t44 = (v7381 ^ v7332)
   t45 = (v7374 ^ v7352)
   t46 = (v7390 * v7339)
   t47 = (v7397 ^ v7277)
   t48 = (v7408 ^ v7401)
   t49 = (v7410 | v7383)
   t50 = (v7426 ^ v7424)
   t51 = (v7428 * v7424)
   t52 = (v7439 >> 0x3c)
   t53 = (v7448 >> 0x20)
   t54 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
   t55 = (v7457 ^ v7435)
   t56 = (v7464 * v7424)
   t57 = (v7471 ^ v7277)
   t58 = (v7482 ^ v7475)
   t59 = (v7484 | v7417)
   t60 = concat(0x0, ((v7553 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v7559)
   t62 = (v7582 ^ v7580)
   t63 = (v7584 * v7580)
   t64 = (v7595 >> 0x3c)
   t65 = (v7604 >> 0x20)
   t66 = (v7606 >> (zext<64>(extract<7:0>(v7597)) & 0x3f))
   t67 = (v7613 ^ v7591)
   t68 = (v7620 * v7580)
   t69 = (v7627 ^ v7277)
   t70 = (v7631 - v7659)
   t71 = (v7675 + v7667)
   t72 = (v7689 ^ v7685)
   t73 = (v7691 * v7685)
   t74 = (v7702 >> 0x3c)
   t75 = (v7711 >> 0x20)
   t76 = (v7713 >> (zext<64>(extract<7:0>(v7704)) & 0x3f))
   t77 = (v7720 ^ v7698)
   t78 = (v7736 ^ v7734)
   t79 = (v7740 * v7734)
   t80 = (v7751 >> 0x3c)
   t81 = (v7760 >> 0x20)
   t82 = (v7762 >> (zext<64>(extract<7:0>(v7753)) & 0x3f))
   t83 = (v7727 * v7685)
   t84 = (v7769 ^ v7747)
   t85 = (v7780 * v7734)
   t86 = (v7787 ^ v7776)
   t87 = (v7800 ^ v7798)
   t88 = (v7802 * v7798)
   t89 = (v7813 >> 0x3c)
   t90 = (v7822 >> 0x20)
   t91 = (v7824 >> (zext<64>(extract<7:0>(v7815)) & 0x3f))
   t92 = (v7838 ^ v7791)
   t93 = (v7831 ^ v7809)
   t94 = (v7860 * v7798)
   t95 = (v7867 ^ v7776)
   t96 = (v7878 ^ v7871)
   t97 = (v7677 * v7567)
   t98 = (v7659 + v7898)
   t99 = (v7932 - v7924)
  t100 = (v7959 | v7880)
  t101 = concat(0x4bec571e8cc64b, ((v7966 == 1) ? 0x1 : 0x0))
  t102 = (v7979 ^ v7977)
  t103 = (v7981 * v7977)
  t104 = (v7992 >> 0x3c)
  t105 = (v8001 >> 0x20)
  t106 = (v8003 >> (zext<64>(extract<7:0>(v7994)) & 0x3f))
  t107 = (v8010 ^ v7988)
  t108 = (v8017 * v7977)
  t109 = (v8024 ^ v7776)
  t110 = (v8035 ^ v8028)
  t111 = concat(0x0, ((v8042 == 1) ? 0x1 : 0x0))
  t112 = (v8083 ^ v8081)
  t113 = (v8085 * v8081)
  t114 = (v8096 >> 0x3c)
  t115 = (v8105 >> 0x20)
  t116 = (v8107 >> (zext<64>(extract<7:0>(v8098)) & 0x3f))
  t117 = (v8114 ^ v8092)
  t118 = (v8121 * v8081)
  t119 = (v8128 ^ v7776)
  t120 = (v8150 - v7924)
  t121 = (v8168 + v8160)
  t122 = (v8182 ^ v8178)
  t123 = (v8184 * v8178)
  t124 = (v8195 >> 0x3c)
  t125 = (v8204 >> 0x20)
  t126 = (v8206 >> (zext<64>(extract<7:0>(v8197)) & 0x3f))
  t127 = (v8226 - v7924)
  t128 = (v8213 ^ v8191)
  t129 = (v8244 * v8178)
  t130 = (v8257 ^ v8255)
  t131 = (v8259 * v8255)
  t132 = (v8270 >> 0x3c)
  t133 = (v8279 >> 0x20)
  t134 = (v8281 >> (zext<64>(extract<7:0>(v8272)) & 0x3f))
  t135 = (v8288 ^ v8266)
  t136 = (v8295 * v8255)
  t137 = (v8251 ^ v8302)
  t138 = (v8313 ^ v8306)
  t139 = (v7343 ^ v8322)
  t140 = (v8324 * v8322)
  t141 = (v8335 >> 0x3c)
  t142 = (v8344 >> 0x20)
  t143 = (v8346 >> (zext<64>(extract<7:0>(v8337)) & 0x3f))
  t144 = (v8353 ^ v8331)
  t145 = (v8360 * v8322)
  t146 = (v8367 ^ v8302)
  t147 = (v8380 ^ v8378)
  t148 = (v8382 * v8378)
  t149 = (v8393 >> 0x3c)
  t150 = (v8402 >> 0x20)
  t151 = (v8404 >> (zext<64>(extract<7:0>(v8395)) & 0x3f))
  t152 = (v8418 ^ v8371)
  t153 = (v8420 | v8315)
  t154 = (v8411 ^ v8389)
  t155 = (v8434 * v8378)
  t156 = (v8441 ^ v8302)
  t157 = (v8452 ^ v8445)
  t158 = (v8454 | v8427)
  t159 = concat(0x0, ((v8485 == 1) ? 0x1 : 0x0))
  t160 = (v8180 ^ v8500)
  t161 = (v8502 * v8500)
  t162 = (v8513 >> 0x3c)
  t163 = (v8522 >> 0x20)
  t164 = (v8524 >> (zext<64>(extract<7:0>(v8515)) & 0x3f))
  t165 = (v8531 ^ v8509)
  t166 = (v8538 * v8500)
  t167 = (v8545 ^ v8302)
  t168 = (v8549 - v7924)
  t169 = (v8599 + v8591)
  t170 = (v8611 + v7898)
  t171 = (v8635 + v8647)
  t172 = (v8739 * v8735)
  t173 = (v8755 | v7497)
  t174 = (v8747 * v8757)
  t175 = (v8770 - v8764)
  t176 = (v8727 + v8772)
  t177 = (v8741 - v8805)
  t178 = (v8815 + v8807)
  t179 = (v8831 * v8737)
  t180 = (v8838 - v8805)
  t181 = (v8864 + v8856)
  t182 = (v8874 * v8737)
  t183 = (v8882 * v8880)
  t184 = (v8884 - v8805)
  t185 = (v8780 + v8876)
  t186 = (v8971 - v8973)
  t187 = (v8975 * v8768)
  t188 = (v9022 - v8973)
  t189 = (v9024 - v8994)
  t190 = (v8973 + v9044)
  t191 = -(v9044)
  t192 = (v9126 * v9157)
  t193 = (v9164 + v9124)
  t194 = (v9202 - v9204)
  t195 = (v9206 * v9148)
  t196 = (v9218 * v9200)
  t197 = (v9220 - v9204)
  t198 = (v9224 - v9214)
  t199 = (v9255 + v9204)
  t200 = (v9148 * v8715)
  t201 = (v9286 * v9282)
  t202 = (v9288 + v3835)
  t203 = (v9282 * v9306)
  t204 = (v9308 + v9302)
  t205 = zext<?>(v9338)
  t206 = zext<?>(v9346)
  t207 = (v9363 * v9168)
  t208 = (v9394 * v9396)
  t209 = (v9396 * v9413)
  t210 = zext<?>(v9430)
  t211 = (v9467 >> 0x1f)
  t212 = zext<?>(v9478)
  t213 = zext<?>(v9481)
  t214 = concat(0x0, (((~(v9498) & ~(v9502)) == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, (((~(v9515) & ~(v9519)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v9523)
  t217 = zext<?>(v9534)
  t218 = zext<?>(v9542)
  t219 = zext<?>(v9551)
  t220 = zext<?>(v9560)
  t221 = (v9552 << 0x1f)
  t222 = (v9589 >> 0x3e)
  t223 = concat(0x0, extract<7:0>(v9591))
  t224 = concat(0x0, (((~(v9609) & ~(v9613)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v9617)
  t226 = concat(extract<63:8>(v9618), ((v9631 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, ((((~(v9498) & ~(v9502)) == 1) ? 0x1 : 0x0) & ((v9631 == 1) ? 0x1 : 0x0)))
  t228 = concat(0x0, (((((~(v9498) & ~(v9502)) == 1) ? 0x1 : 0x0) & ((v9631 == 1) ? 0x1 : 0x0)) | (((~(v9609) & ~(v9613)) == 1) ? 0x1 : 0x0)))
  t229 = concat(extract<63:8>(v9618), (((~(v9651) & ~(v9655)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v9659)
  t231 = zext<?>(v9668)
  t232 = concat(extract<63:8>(v9535), ((v9682 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (extract<7:0>(v9591) + (((((~(v9498) & ~(v9502)) == 1) ? 0x1 : 0x0) & ((v9631 == 1) ? 0x1 : 0x0)) | (((~(v9609) & ~(v9613)) == 1) ? 0x1 : 0x0))))
  t234 = concat(0x0, ((((~(v9515) & ~(v9519)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, (((((~(v9515) & ~(v9519)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9651) & ~(v9655)) == 1) ? 0x1 : 0x0)))
  t236 = concat(0x0, ((((((~(v9515) & ~(v9519)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9651) & ~(v9655)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9591)))
  t237 = concat(0x0, ((extract<7:0>(v9591) + (((((~(v9498) & ~(v9502)) == 1) ? 0x1 : 0x0) & ((v9631 == 1) ? 0x1 : 0x0)) | (((~(v9609) & ~(v9613)) == 1) ? 0x1 : 0x0))) - ((((((~(v9515) & ~(v9519)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9651) & ~(v9655)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9591))))
  t238 = zext<?>(v9733)
  t239 = (v9734 << 0x3e)
  t240 = (v9575 & v9743)
  t241 = (v9745 + v9415)
  t242 = (v9752 + v9736)
  t243 = (v9760 * v9768)
  t244 = (v9415 + v9774)
  t245 = (v9776 - v9770)
  t246 = (v9806 * v9813)
  t247 = (v9819 * v9813)
  t248 = (v9825 + v9798)
  t249 = (v9815 - v9798)
  t250 = (v9821 - v9798)
  t251 = (v9887 * v9889)
  t252 = (v9895 * v9889)
  t253 = (v9919 + v9897)
  t254 = (v9945 + v9938)
  t255 = (v9953 * v9768)
  t256 = (v9891 + v9961)
  t257 = (v9973 + v9897)
  t258 = (v9975 - v9961)
  t259 = (v9897 - v9961)
  t260 = (v9999 + v9991)
  t261 = (v10083 * v10091)
  t262 = (v10107 - v10109)
  t263 = (v10111 * v10091)
  t264 = (v10119 + v10109)
  t265 = (v10133 | v7880)
  t266 = concat(extract<63:8>(v9768), 0x1)
  t267 = (v10135 | v7840)
  t268 = concat(extract<63:8>(v9879), ((v10162 == 0) ? 0x1 : 0x0))
  t269 = concat(extract<63:8>(v9879), (((v10162 == 0) ? 0x1 : 0x0) | 0x1))
  t270 = concat(extract<63:8>(v9879), ((((v10162 == 0) ? 0x1 : 0x0) | 0x1) & 0x9))
  t271 = zext<?>(v10328)
  t272 = (v10305 * v10333)
  t273 = (v10358 + v10340)
  t274 = (v10385 - v10387)
  t275 = (v10389 * v10091)
  t276 = (v10397 + v10387)
  t277 = (v10420 - v10422)
  t278 = (v10424 * v10091)
  t279 = (v10432 + v10422)
  t280 = -(v10459)
  t281 = (v10461 * v8768)
  t282 = (v10475 - v10459)
  t283 = (v10482 - v10469)
  t284 = (v10498 + v10490)
  t285 = (v10459 + v10512)
  t286 = -(v10512)
  t287 = (v10559 + v8132)
  t288 = (v10561 + v10573)
  t289 = (v10573 + v8549)
  t290 = (v10619 + v10611)
  t291 = (v10731 * v7560)
  t292 = (v10725 - v10733)
  t293 = (v10745 + v10737)
  t294 = (v10767 + v10759)
  t295 = (v10729 + v10781)
  t296 = (v10801 + v10809)
  t297 = (v10811 + 0x504ec)
  t298 = (v10831 + v10733)
  t299 = (v10879 + v10871)
  t300 = (v10881 + v10166)
  t301 = (v11063 * v11061)
  t302 = (v11069 >> 0x20)
  t303 = (v11078 >> 0x3c)
  t304 = (v11071 >> (zext<64>(extract<7:0>(v11080)) & 0x3f))
  t305 = (v11087 ^ v11065)
  t306 = (v11096 * v11061)
  t307 = (v11103 ^ v11057)
  t308 = (v11059 << 0x30)
  t309 = (v11114 | v10953)
  t310 = (v11128 * v11107)
  t311 = -(v11130)
  t312 = (v11146 * v11107)
  t313 = (v11152 ^ v11057)
  t314 = (v11154 ^ v11148)
  t315 = (v11168 * v11107)
  t316 = (v11174 - v11170)
  t317 = extract<63:56>(v2048)
  t318 = extract<55:48>(v2048)
  t319 = extract<47:40>(v2048)
  t320 = extract<39:32>(v2048)
  t321 = extract<31:24>(v2048)
  t322 = extract<23:16>(v2048)
  t323 = extract<15:8>(v2048)
  t324 = extract<63:56>(v2050)
  t325 = extract<55:48>(v2050)
  t326 = extract<47:40>(v2050)
  t327 = extract<39:32>(v2050)
  t328 = extract<31:24>(v2050)
  t329 = extract<23:16>(v2050)
  t330 = extract<15:8>(v2050)
  t331 = extract<63:56>(v2054)
  t332 = extract<55:48>(v2054)
  t333 = extract<47:40>(v2054)
  t334 = extract<39:32>(v2054)
  t335 = extract<31:24>(v2054)
  t336 = extract<23:16>(v2054)
  t337 = extract<15:8>(v2054)
  t338 = extract<63:56>(v2058)
  t339 = extract<55:48>(v2058)
  t340 = extract<47:40>(v2058)
  t341 = extract<39:32>(v2058)
  t342 = extract<31:24>(v2058)
  t343 = extract<23:16>(v2058)
  t344 = extract<15:8>(v2058)
  t345 = extract<63:56>(v2056)
  t346 = extract<55:48>(v2056)
  t347 = extract<47:40>(v2056)
  t348 = extract<39:32>(v2056)
  t349 = extract<31:24>(v2056)
  t350 = extract<23:16>(v2056)
  t351 = extract<15:8>(v2056)
  t352 = extract<63:56>(v2051)
  t353 = extract<55:48>(v2051)
  t354 = extract<47:40>(v2051)
  t355 = extract<39:32>(v2051)
  t356 = extract<31:24>(v2051)
  t357 = extract<23:16>(v2051)
  t358 = extract<15:8>(v2051)
  t359 = extract<63:56>(v2053)
  t360 = extract<55:48>(v2053)
  t361 = extract<47:40>(v2053)
  t362 = extract<39:32>(v2053)
  t363 = extract<31:24>(v2053)
  t364 = extract<23:16>(v2053)
  t365 = extract<15:8>(v2053)
  t366 = extract<63:56>(v2055)
  t367 = extract<55:48>(v2055)
  t368 = extract<47:40>(v2055)
  t369 = extract<39:32>(v2055)
  t370 = extract<31:24>(v2055)
  t371 = extract<23:16>(v2055)
  t372 = extract<15:8>(v2055)
  t373 = extract<63:56>(v2057)
  t374 = extract<55:48>(v2057)
  t375 = extract<47:40>(v2057)
  t376 = extract<39:32>(v2057)
  t377 = extract<31:24>(v2057)
  t378 = extract<23:16>(v2057)
  t379 = extract<15:8>(v2057)
  t380 = extract<63:56>(v2403)
  t381 = extract<55:48>(v2403)
  t382 = extract<47:40>(v2403)
  t383 = extract<39:32>(v2403)
  t384 = extract<31:24>(v2403)
  t385 = extract<23:16>(v2403)
  t386 = extract<15:8>(v2403)
  t387 = extract<63:56>(v2059)
  t388 = extract<55:48>(v2059)
  t389 = extract<47:40>(v2059)
  t390 = extract<39:32>(v2059)
  t391 = extract<31:24>(v2059)
  t392 = extract<23:16>(v2059)
  t393 = extract<15:8>(v2059)
  t394 = extract<63:56>(v2049)
  t395 = extract<55:48>(v2049)
  t396 = extract<47:40>(v2049)
  t397 = extract<39:32>(v2049)
  t398 = extract<31:24>(v2049)
  t399 = extract<23:16>(v2049)
  t400 = extract<15:8>(v2049)
  t401 = extract<63:56>(v3489)
  t402 = extract<55:48>(v3489)
  t403 = extract<47:40>(v3489)
  t404 = extract<39:32>(v3489)
  t405 = extract<31:24>(v3489)
  t406 = extract<23:16>(v3489)
  t407 = extract<15:8>(v3489)
  t408 = extract<63:56>(v3502)
  t409 = extract<55:48>(v3502)
  t410 = extract<47:40>(v3502)
  t411 = extract<39:32>(v3502)
  t412 = extract<31:24>(v3502)
  t413 = extract<23:16>(v3502)
  t414 = extract<15:8>(v3502)
  t415 = extract<63:56>(v3528)
  t416 = extract<55:48>(v3528)
  t417 = extract<47:40>(v3528)
  t418 = extract<39:32>(v3528)
  t419 = extract<31:24>(v3528)
  t420 = extract<23:16>(v3528)
  t421 = extract<15:8>(v3528)
  t422 = extract<63:56>(v3541)
  t423 = extract<55:48>(v3541)
  t424 = extract<47:40>(v3541)
  t425 = extract<39:32>(v3541)
  t426 = extract<31:24>(v3541)
  t427 = extract<23:16>(v3541)
  t428 = extract<15:8>(v3541)
  t429 = extract<63:56>(v3554)
  t430 = extract<55:48>(v3554)
  t431 = extract<47:40>(v3554)
  t432 = extract<39:32>(v3554)
  t433 = extract<31:24>(v3554)
  t434 = extract<23:16>(v3554)
  t435 = extract<15:8>(v3554)
  t436 = extract<63:56>(v3567)
  t437 = extract<55:48>(v3567)
  t438 = extract<47:40>(v3567)
  t439 = extract<39:32>(v3567)
  t440 = extract<31:24>(v3567)
  t441 = extract<23:16>(v3567)
  t442 = extract<15:8>(v3567)
  t443 = extract<63:56>(v3580)
  t444 = extract<55:48>(v3580)
  t445 = extract<47:40>(v3580)
  t446 = extract<39:32>(v3580)
  t447 = extract<31:24>(v3580)
  t448 = extract<23:16>(v3580)
  t449 = extract<15:8>(v3580)
  t450 = extract<63:56>(v3593)
  t451 = extract<55:48>(v3593)
  t452 = extract<47:40>(v3593)
  t453 = extract<39:32>(v3593)
  t454 = extract<31:24>(v3593)
  t455 = extract<23:16>(v3593)
  t456 = extract<15:8>(v3593)
  t457 = extract<63:56>(v3606)
  t458 = extract<55:48>(v3606)
  t459 = extract<47:40>(v3606)
  t460 = extract<39:32>(v3606)
  t461 = extract<31:24>(v3606)
  t462 = extract<23:16>(v3606)
  t463 = extract<15:8>(v3606)
  t464 = extract<63:56>(v3619)
  t465 = extract<55:48>(v3619)
  t466 = extract<47:40>(v3619)
  t467 = extract<39:32>(v3619)
  t468 = extract<31:24>(v3619)
  t469 = extract<23:16>(v3619)
  t470 = extract<15:8>(v3619)
  t471 = extract<63:56>(v4268)
  t472 = extract<55:48>(v4268)
  t473 = extract<47:40>(v4268)
  t474 = extract<39:32>(v4268)
  t475 = extract<31:24>(v4268)
  t476 = extract<23:16>(v4268)
  t477 = extract<15:8>(v4268)
  t478 = extract<31:0>(v4603)
  t479 = (v4605 & 0x7fffffff)
  t480 = extract<31:0>((0x68 + v4603))
  t481 = (v4616 & 0x7fffffff)
  t482 = extract<31:0>(v4629)
  t483 = (v4636 & 0x7fffffff)
  t484 = (v4619 - v4608)
  t485 = (extract<31:0>(v4629) + zext<?>(v4651))
  t486 = (v4657 & 0x7fffffff)
  t487 = (v4682 - v4641)
  t488 = (extract<7:0>(v4690) + zext<?>(v4699))
  t489 = zext<?>(v4792)
  t490 = extract<63:56>(v4904)
  t491 = extract<55:48>(v4904)
  t492 = extract<47:40>(v4904)
  t493 = extract<39:32>(v4904)
  t494 = extract<31:24>(v4904)
  t495 = extract<23:16>(v4904)
  t496 = extract<15:8>(v4904)
  t497 = (extract<31:0>(v7557) & 0x1)
  t498 = extract<63:56>(v7560)
  t499 = extract<55:48>(v7560)
  t500 = extract<47:40>(v7560)
  t501 = extract<39:32>(v7560)
  t502 = extract<31:24>(v7559)
  t503 = extract<23:16>(v7559)
  t504 = extract<15:8>(v7559)
  t505 = extract<63:56>(v7840)
  t506 = extract<55:48>(v7840)
  t507 = extract<47:40>(v7840)
  t508 = extract<39:32>(v7840)
  t509 = extract<31:24>(v7840)
  t510 = extract<23:16>(v7840)
  t511 = extract<15:8>(v7840)
  t512 = extract<63:56>(v7880)
  t513 = extract<55:48>(v7880)
  t514 = extract<47:40>(v7880)
  t515 = extract<39:32>(v7880)
  t516 = extract<31:24>(v7880)
  t517 = extract<23:16>(v7880)
  t518 = extract<15:8>(v7880)
  t519 = extract<63:56>(v7898)
  t520 = extract<55:48>(v7898)
  t521 = extract<47:40>(v7898)
  t522 = extract<39:32>(v7898)
  t523 = extract<31:24>(v7898)
  t524 = extract<23:16>(v7898)
  t525 = extract<15:8>(v7898)
  t526 = extract<63:56>(v8037)
  t527 = extract<55:48>(v8037)
  t528 = extract<47:40>(v8037)
  t529 = extract<39:32>(v8037)
  t530 = extract<31:24>(v8037)
  t531 = extract<23:16>(v8037)
  t532 = extract<15:8>(v8037)
  t533 = extract<63:56>(v8132)
  t534 = extract<55:48>(v8132)
  t535 = extract<47:40>(v8132)
  t536 = extract<39:32>(v8132)
  t537 = extract<31:24>(v8132)
  t538 = extract<23:16>(v8132)
  t539 = extract<15:8>(v8132)
  t540 = extract<63:56>(v8549)
  t541 = extract<55:48>(v8549)
  t542 = extract<47:40>(v8549)
  t543 = extract<39:32>(v8549)
  t544 = extract<31:24>(v8549)
  t545 = extract<23:16>(v8549)
  t546 = extract<15:8>(v8549)
  t547 = extract<63:56>(v8685)
  t548 = extract<55:48>(v8685)
  t549 = extract<47:40>(v8685)
  t550 = extract<39:32>(v8685)
  t551 = extract<31:24>(v8685)
  t552 = extract<23:16>(v8685)
  t553 = extract<15:8>(v8685)
  t554 = extract<63:56>(v8952)
  t555 = extract<55:48>(v8952)
  t556 = extract<47:40>(v8952)
  t557 = extract<39:32>(v8952)
  t558 = extract<31:24>(v8952)
  t559 = extract<23:16>(v8952)
  t560 = extract<15:8>(v8952)
  t561 = extract<63:56>(v8768)
  t562 = extract<55:48>(v8768)
  t563 = extract<47:40>(v8768)
  t564 = extract<39:32>(v8768)
  t565 = extract<31:24>(v8768)
  t566 = extract<23:16>(v8768)
  t567 = extract<15:8>(v8768)
  t568 = extract<63:56>(v9103)
  t569 = extract<55:48>(v9103)
  t570 = extract<47:40>(v9103)
  t571 = extract<39:32>(v9103)
  t572 = extract<31:24>(v9103)
  t573 = extract<23:16>(v9103)
  t574 = extract<15:8>(v9103)
  t575 = extract<63:56>(v9157)
  t576 = extract<55:48>(v9157)
  t577 = extract<47:40>(v9157)
  t578 = extract<39:32>(v9157)
  t579 = extract<31:24>(v9157)
  t580 = extract<23:16>(v9157)
  t581 = extract<15:8>(v9157)
  t582 = extract<63:56>(v9181)
  t583 = extract<55:48>(v9181)
  t584 = extract<47:40>(v9181)
  t585 = extract<39:32>(v9181)
  t586 = extract<31:24>(v9181)
  t587 = extract<23:16>(v9181)
  t588 = extract<15:8>(v9181)
  t589 = extract<63:56>(v9263)
  t590 = extract<55:48>(v9263)
  t591 = extract<47:40>(v9263)
  t592 = extract<39:32>(v9263)
  t593 = extract<31:24>(v9263)
  t594 = extract<23:16>(v9263)
  t595 = extract<15:8>(v9263)
  t596 = extract<31:0>(v9336)
  t597 = extract<63:56>(v9375)
  t598 = extract<55:48>(v9375)
  t599 = extract<47:40>(v9375)
  t600 = extract<39:32>(v9375)
  t601 = extract<31:24>(v9375)
  t602 = extract<23:16>(v9375)
  t603 = extract<15:8>(v9375)
  t604 = extract<63:56>(v9398)
  t605 = extract<55:48>(v9398)
  t606 = extract<47:40>(v9398)
  t607 = extract<39:32>(v9398)
  t608 = extract<31:24>(v9398)
  t609 = extract<23:16>(v9398)
  t610 = extract<15:8>(v9398)
  t611 = (v9346 & 0x7fffffff)
  t612 = extract<31:0>(v9471)
  t613 = -(v9430)
  t614 = (v9478 + extract<31:0>(v9504))
  t615 = (v9523 & 0x7fffffff)
  t616 = (v9523 - v9481)
  t617 = (v9542 - extract<31:0>(v9521))
  t618 = (0x7fffffff & v9551)
  t619 = -(v9534)
  t620 = (extract<31:0>(v9471) + extract<31:0>(v9504))
  t621 = (v9617 & 0x7fffffff)
  t622 = (v9560 - v9534)
  t623 = (v9481 + extract<31:0>(v9521))
  t624 = -(v9659)
  t625 = (v9668 & 0x7fffffff)
  t626 = ((extract<7:0>(v9591) + (((((~(v9498) & ~(v9502)) == 1) ? 0x1 : 0x0) & ((v9631 == 1) ? 0x1 : 0x0)) | (((~(v9609) & ~(v9613)) == 1) ? 0x1 : 0x0))) - ((((((~(v9515) & ~(v9519)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9651) & ~(v9655)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9591)))
  t627 = zext<?>(v9732)
  t628 = extract<63:56>(v10166)
  t629 = extract<55:48>(v10166)
  t630 = extract<47:40>(v10166)
  t631 = extract<39:32>(v10166)
  t632 = extract<31:24>(v10166)
  t633 = extract<23:16>(v10166)
  t634 = extract<15:8>(v10166)
  t635 = extract<63:56>(v10179)
  t636 = extract<55:48>(v10179)
  t637 = extract<47:40>(v10179)
  t638 = extract<39:32>(v10179)
  t639 = extract<31:24>(v10179)
  t640 = extract<23:16>(v10179)
  t641 = extract<15:8>(v10179)
  t642 = extract<63:56>(v10192)
  t643 = extract<55:48>(v10192)
  t644 = extract<47:40>(v10192)
  t645 = extract<39:32>(v10192)
  t646 = extract<31:24>(v10192)
  t647 = extract<23:16>(v10192)
  t648 = extract<15:8>(v10192)
  t649 = extract<63:56>(v10205)
  t650 = extract<55:48>(v10205)
  t651 = extract<47:40>(v10205)
  t652 = extract<39:32>(v10205)
  t653 = extract<31:24>(v10205)
  t654 = extract<23:16>(v10205)
  t655 = extract<15:8>(v10205)
  t656 = extract<63:56>(v10218)
  t657 = extract<55:48>(v10218)
  t658 = extract<47:40>(v10218)
  t659 = extract<39:32>(v10218)
  t660 = extract<31:24>(v10218)
  t661 = extract<23:16>(v10218)
  t662 = extract<15:8>(v10218)
  t663 = extract<63:56>(v10231)
  t664 = extract<55:48>(v10231)
  t665 = extract<47:40>(v10231)
  t666 = extract<39:32>(v10231)
  t667 = extract<31:24>(v10231)
  t668 = extract<23:16>(v10231)
  t669 = extract<15:8>(v10231)
  t670 = extract<63:56>(v9324)
  t671 = extract<55:48>(v9324)
  t672 = extract<47:40>(v9324)
  t673 = extract<39:32>(v9324)
  t674 = extract<31:24>(v9324)
  t675 = extract<23:16>(v9324)
  t676 = extract<15:8>(v9324)
  t677 = extract<63:56>(v9879)
  t678 = extract<55:48>(v9879)
  t679 = extract<47:40>(v9879)
  t680 = extract<39:32>(v9879)
  t681 = extract<31:24>(v9879)
  t682 = extract<23:16>(v9879)
  t683 = extract<15:8>(v9879)
  t684 = extract<63:56>(v10071)
  t685 = extract<55:48>(v10071)
  t686 = extract<47:40>(v10071)
  t687 = extract<39:32>(v10071)
  t688 = extract<31:24>(v10071)
  t689 = extract<23:16>(v10071)
  t690 = extract<15:8>(v10071)
  t691 = extract<63:56>(v10105)
  t692 = extract<55:48>(v10105)
  t693 = extract<47:40>(v10105)
  t694 = extract<39:32>(v10105)
  t695 = extract<31:24>(v10105)
  t696 = extract<23:16>(v10105)
  t697 = extract<15:8>(v10105)
  t698 = extract<63:56>(v10131)
  t699 = extract<55:48>(v10131)
  t700 = extract<47:40>(v10131)
  t701 = extract<39:32>(v10131)
  t702 = extract<31:24>(v10131)
  t703 = extract<23:16>(v10131)
  t704 = extract<15:8>(v10131)
  t705 = ((((v10162 == 0) ? 0x1 : 0x0) | 0x1) & 0x9)
  t706 = zext<?>(v10327)
  t707 = extract<63:56>(v10366)
  t708 = extract<55:48>(v10366)
  t709 = extract<47:40>(v10366)
  t710 = extract<39:32>(v10366)
  t711 = extract<31:24>(v10366)
  t712 = extract<23:16>(v10366)
  t713 = extract<15:8>(v10366)
  t714 = extract<63:56>(v10401)
  t715 = extract<55:48>(v10401)
  t716 = extract<47:40>(v10401)
  t717 = extract<39:32>(v10401)
  t718 = extract<31:24>(v10401)
  t719 = extract<23:16>(v10401)
  t720 = extract<15:8>(v10401)
  t721 = extract<63:56>(v10436)
  t722 = extract<55:48>(v10436)
  t723 = extract<47:40>(v10436)
  t724 = extract<39:32>(v10436)
  t725 = extract<31:24>(v10436)
  t726 = extract<23:16>(v10436)
  t727 = extract<15:8>(v10436)
  t728 = extract<63:56>(v10540)
  t729 = extract<55:48>(v10540)
  t730 = extract<47:40>(v10540)
  t731 = extract<39:32>(v10540)
  t732 = extract<31:24>(v10540)
  t733 = extract<23:16>(v10540)
  t734 = extract<15:8>(v10540)
  t735 = extract<63:56>(v10935)
  t736 = extract<55:48>(v10935)
  t737 = extract<47:40>(v10935)
  t738 = extract<39:32>(v10935)
  t739 = extract<31:24>(v10935)
  t740 = extract<23:16>(v10935)
  t741 = extract<15:8>(v10935)
  t742 = extract<63:56>(v10943)
  t743 = extract<55:48>(v10943)
  t744 = extract<47:40>(v10943)
  t745 = extract<39:32>(v10943)
  t746 = extract<31:24>(v10943)
  t747 = extract<23:16>(v10943)
  t748 = extract<15:8>(v10943)
  t749 = extract<63:56>(v10975)
  t750 = extract<55:48>(v10975)
  t751 = extract<47:40>(v10975)
  t752 = extract<39:32>(v10975)
  t753 = extract<31:24>(v10975)
  t754 = extract<23:16>(v10975)
  t755 = extract<15:8>(v10975)
  t756 = extract<63:56>(v10973)
  t757 = extract<55:48>(v10973)
  t758 = extract<47:40>(v10973)
  t759 = extract<39:32>(v10973)
  t760 = extract<31:24>(v10973)
  t761 = extract<23:16>(v10973)
  t762 = extract<15:8>(v10973)
  t763 = extract<7:0>(v11121)
  t764 = (0x2 * extract<7:0>(v11121))
  t765 = (0x3 * extract<7:0>(v11121))
  t766 = (0x4 * extract<7:0>(v11121))
  t767 = (0x5 * extract<7:0>(v11121))
  t768 = (0x6 * extract<7:0>(v11121))
  t769 = (0x7 * extract<7:0>(v11121))
  t770 = (0x8 * extract<7:0>(v11121))
  t771 = (0x9 * extract<7:0>(v11121))
  t772 = (0xa * extract<7:0>(v11121))
  t773 = (0xb * extract<7:0>(v11121))
  t774 = (0xc * extract<7:0>(v11121))
  t775 = (0xd * extract<7:0>(v11121))
  t776 = (0xe * extract<7:0>(v11121))
  t777 = (0xf * extract<7:0>(v11121))
  t778 = (0x10 * extract<7:0>(v11121))
  t779 = (0x11 * extract<7:0>(v11121))
  t780 = (0x12 * extract<7:0>(v11121))
  t781 = (0x13 * extract<7:0>(v11121))
  t782 = (0x14 * extract<7:0>(v11121))
  t783 = (0x15 * extract<7:0>(v11121))
  t784 = (0x16 * extract<7:0>(v11121))
  t785 = (0x17 * extract<7:0>(v11121))
  t786 = (0x18 * extract<7:0>(v11121))
  t787 = (0x19 * extract<7:0>(v11121))
  t788 = (0x1a * extract<7:0>(v11121))
  t789 = (0x1b * extract<7:0>(v11121))
  t790 = (0x1c * extract<7:0>(v11121))
  t791 = (0x1d * extract<7:0>(v11121))
  t792 = (0x1e * extract<7:0>(v11121))
  t793 = (0x1f * extract<7:0>(v11121))
  t794 = (0x20 * extract<7:0>(v11121))
  t795 = (0x21 * extract<7:0>(v11121))
  t796 = (0x22 * extract<7:0>(v11121))
  t797 = (0x23 * extract<7:0>(v11121))
  t798 = (0x24 * extract<7:0>(v11121))
  t799 = (0x25 * extract<7:0>(v11121))
  t800 = (0x26 * extract<7:0>(v11121))
  t801 = (0x27 * extract<7:0>(v11121))
  t802 = (0x28 * extract<7:0>(v11121))
  t803 = (0x29 * extract<7:0>(v11121))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f323f: mov rax, qword ptr [r12]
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

    // 0x140f42c7a: imul rsi, r8
    rsi = v2927;

    // 0x140f42c7e: mov rbx, r8
    rbx = v2901;

    // 0x140f42c88: mov r10, rdi
    r10 = v2907;

    // 0x140f42c9f: mov rdx, rcx
    rdx = v2903;

    // 0x140f42ca9: mov rdi, rdx
    rdi = v3003;

    // 0x140f42cbc: imul r8, rbx
    r8 = v3023;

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

    // 0x140f42f0e: imul rsi, qword ptr [rbp - 0x70]
    rsi = v3747;

    // 0x140f42f13: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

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

    // 0x140f42fc8: add rcx, rdi
    rcx = v3958;

    // 0x140f42fd2: sub r8, rdi
    r8 = v3966;

    // 0x140f43014: add r13, rsi
    r13 = v4053;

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

    // 0x140f431e2: mov rdx, qword ptr [rdx + rsi]
    rdx = v4065;

    // 0x140f431ed: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4211;

    // 0x140f431f4: mov rdx, qword ptr [rdx + r14]
    rdx = v4065;

    // 0x140f431ff: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4309;

    // 0x140f43206: mov rdx, qword ptr [rdx + r12]
    rdx = v4065;

    // 0x140f43211: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4377;

    // 0x140f43218: mov rdx, qword ptr [rdx + r9]
    rdx = v4065;

    // 0x140f43223: mov rdx, qword ptr [rbx + rdi]
    rdx = v4065;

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

    // 0x140f43293: add rcx, r8
    rcx = v4830;

    // 0x140f43296: lea rax, [rcx + rbp]
    rax = t21;

    // 0x140f4329a: add rax, -0x38
    rax = t22;

    // 0x140f432a5: neg rcx
    rcx = t23;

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

    // 0x140f43425: add rcx, rdi
    rcx = v5398;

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

    // 0x140f43567: add rdi, rcx
    rdi = v5766;

    // 0x140f43571: sub rax, rcx
    rax = v5814;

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

    // 0x140f4364b: imul r12, r10
    r12 = v5702;

    // 0x140f43653: mov rax, qword ptr [rbp - 0x10]
    rax = v5597;

    // 0x140f43665: mov r13, r9
    r13 = v5822;

    // 0x140f43697: mov rcx, rbx
    rcx = v6202;

    // 0x140f4369e: mov rdi, rbx
    rdi = v6202;

    // 0x140f436d4: mov rax, qword ptr [rbp - 0x128]
    rax = v3677;

    // 0x140f436db: add rax, rcx
    rax = v6285;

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

    // 0x140f43822: sub rax, r11
    rax = v6736;

    // 0x140f43825: mov rcx, rax
    rcx = v6744;

    // 0x140f4383c: add r10, r11
    r10 = v6772;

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
    rdi = t24;

    // 0x140f439e7: imul rdi, rsi
    rdi = t25;

    // 0x140f439eb: mov rcx, rdi
    rcx = v7230;

    // 0x140f439ee: shr rcx, 0x3c
    rcx = t26;

    // 0x140f439f2: mov rdx, rdi
    rdx = v7230;

    // 0x140f439f5: shr rdx, 0x20
    rdx = t27;

    // 0x140f439f9: shr rdx, cl
    rdx = t28;

    // 0x140f43a03: xor rdx, rdi
    rdx = t29;

    // 0x140f43a06: imul rdx, rsi
    rdx = t30;

    // 0x140f43a14: mov rdi, r13
    rdi = v7219;

    // 0x140f43a17: xor rdi, rsi
    rdi = t31;

    // 0x140f43a1a: imul rdi, rsi
    rdi = t32;

    // 0x140f43a1e: mov rcx, rdi
    rcx = v7292;

    // 0x140f43a21: shr rcx, 0x3c
    rcx = t33;

    // 0x140f43a25: mov rax, rdi
    rax = v7292;

    // 0x140f43a28: shr rax, 0x20
    rax = t34;

    // 0x140f43a2c: shr rax, cl
    rax = t35;

    // 0x140f43a2f: xor rax, rdi
    rax = t36;

    // 0x140f43a32: imul rax, rsi
    rax = t37;

    // 0x140f43a36: xor rax, rdx
    rax = t38;

    // 0x140f43a43: mov rdi, r13
    rdi = v7219;

    // 0x140f43a46: mov r15, r13
    r15 = v7219;

    // 0x140f43a49: xor rdi, rsi
    rdi = t39;

    // 0x140f43a4c: imul rdi, rsi
    rdi = t40;

    // 0x140f43a50: mov rcx, rdi
    rcx = v7352;

    // 0x140f43a53: shr rcx, 0x3c
    rcx = t41;

    // 0x140f43a57: mov r8, rdi
    r8 = v7352;

    // 0x140f43a5a: shr r8, 0x20
    r8 = t42;

    // 0x140f43a5e: shr r8, cl
    r8 = t43;

    // 0x140f43a6b: xor rcx, rax
    rcx = t44;

    // 0x140f43a6e: xor r8, rdi
    r8 = t45;

    // 0x140f43a71: imul r8, rsi
    r8 = t46;

    // 0x140f43a75: xor r8, rdx
    r8 = t47;

    // 0x140f43a82: xor rax, r8
    rax = t48;

    // 0x140f43a85: or rax, rcx
    rax = t49;

    // 0x140f43a92: mov rdi, r13
    rdi = v7219;

    // 0x140f43a95: xor rdi, rsi
    rdi = t50;

    // 0x140f43a98: imul rdi, rsi
    rdi = t51;

    // 0x140f43a9c: mov rcx, rdi
    rcx = v7435;

    // 0x140f43a9f: shr rcx, 0x3c
    rcx = t52;

    // 0x140f43aa3: mov r8, rdi
    r8 = v7435;

    // 0x140f43aa6: shr r8, 0x20
    r8 = t53;

    // 0x140f43aaa: shr r8, cl
    r8 = t54;

    // 0x140f43aad: xor r8, rdi
    r8 = t55;

    // 0x140f43ab0: imul r8, rsi
    r8 = t56;

    // 0x140f43ab4: xor r8, rdx
    r8 = t57;

    // 0x140f43ac1: xor rcx, r8
    rcx = t58;

    // 0x140f43ac4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2796;

    // 0x140f43aca: mov r8, qword ptr [rbp - 0x58]
    r8 = v3895;

    // 0x140f43adf: sub r13, r14
    r13 = v7515;

    // 0x140f43ae9: imul r13, rsi
    r13 = v7525;

    // 0x140f43af1: or rcx, rax
    rcx = t59;

    // 0x140f43af9: sete al
    rax = t60;

    // 0x140f43afc: and eax, r8d
    rax = t61;

    // 0x140f43aff: mov r11, rax
    r11 = v7560;

    // 0x140f43b10: mov rsi, r15
    rsi = v7343;

    // 0x140f43b13: xor rsi, rax
    rsi = t62;

    // 0x140f43b16: imul rsi, rax
    rsi = t63;

    // 0x140f43b1a: mov rcx, rsi
    rcx = v7591;

    // 0x140f43b1d: shr rcx, 0x3c
    rcx = t64;

    // 0x140f43b21: mov rdi, rsi
    rdi = v7591;

    // 0x140f43b24: shr rdi, 0x20
    rdi = t65;

    // 0x140f43b28: shr rdi, cl
    rdi = t66;

    // 0x140f43b2b: xor rdi, rsi
    rdi = t67;

    // 0x140f43b2e: imul rdi, rax
    rdi = t68;

    // 0x140f43b32: xor rdi, rdx
    rdi = t69;

    // 0x140f43b35: mov rax, qword ptr [rbp - 0x150]
    rax = v3476;

    // 0x140f43b3c: add rax, r14
    rax = v7638;

    // 0x140f43b43: add r14, r13
    r14 = v7533;

    // 0x140f43b46: sub rdi, r14
    rdi = t70;

    // 0x140f43b53: add r12, rdi
    r12 = t71;

    // 0x140f43b60: mov r10, qword ptr [rbp - 0x120]
    r10 = v3606;

    // 0x140f43b67: mov rdi, r10
    rdi = v7687;

    // 0x140f43b6a: xor rdi, rdx
    rdi = t72;

    // 0x140f43b6d: imul rdi, rdx
    rdi = t73;

    // 0x140f43b71: mov rcx, rdi
    rcx = v7698;

    // 0x140f43b74: shr rcx, 0x3c
    rcx = t74;

    // 0x140f43b78: mov rsi, rdi
    rsi = v7698;

    // 0x140f43b7b: shr rsi, 0x20
    rsi = t75;

    // 0x140f43b7f: shr rsi, cl
    rsi = t76;

    // 0x140f43b82: xor rsi, rdi
    rsi = t77;

    // 0x140f43b8f: mov r9, r10
    r9 = v7687;

    // 0x140f43b92: mov rax, r10
    rax = v7687;

    // 0x140f43b95: xor r9, r8
    r9 = t78;

    // 0x140f43b98: imul r9, r8
    r9 = t79;

    // 0x140f43b9c: mov rcx, r9
    rcx = v7747;

    // 0x140f43b9f: shr rcx, 0x3c
    rcx = t80;

    // 0x140f43ba3: mov rdi, r9
    rdi = v7747;

    // 0x140f43ba6: shr rdi, 0x20
    rdi = t81;

    // 0x140f43baa: shr rdi, cl
    rdi = t82;

    // 0x140f43bad: imul rsi, rdx
    rsi = t83;

    // 0x140f43bb1: xor rdi, r9
    rdi = t84;

    // 0x140f43bb4: imul rdi, r8
    rdi = t85;

    // 0x140f43bb8: xor rdi, rsi
    rdi = t86;

    // 0x140f43bc5: mov r8, r10
    r8 = v7687;

    // 0x140f43bc8: xor r8, rdx
    r8 = t87;

    // 0x140f43bcb: imul r8, rdx
    r8 = t88;

    // 0x140f43bcf: mov rcx, r8
    rcx = v7809;

    // 0x140f43bd2: shr rcx, 0x3c
    rcx = t89;

    // 0x140f43bd6: mov r9, r8
    r9 = v7809;

    // 0x140f43bd9: shr r9, 0x20
    r9 = t90;

    // 0x140f43bdd: shr r9, cl
    r9 = t91;

    // 0x140f43bea: xor rcx, rdi
    rcx = t92;

    // 0x140f43bed: mov r10, rcx
    r10 = v7840;

    // 0x140f43bf7: xor r9, r8
    r9 = t93;

    // 0x140f43bfa: imul r9, rdx
    r9 = t94;

    // 0x140f43bfe: xor r9, rsi
    r9 = t95;

    // 0x140f43c0b: xor r8, r9
    r8 = t96;

    // 0x140f43c15: imul r12, r11
    r12 = t97;

    // 0x140f43c20: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2854;

    // 0x140f43c28: add r14, r12
    r14 = t98;

    // 0x140f43c35: sub r13, r14
    r13 = t99;

    // 0x140f43c43: mov rcx, r10
    rcx = v7847;

    // 0x140f43c46: or rcx, r8
    rcx = t100;

    // 0x140f43c49: sete bl
    rbx = t101;

    // 0x140f43c59: mov r8, rax
    r8 = v7738;

    // 0x140f43c5c: xor r8, rdi
    r8 = t102;

    // 0x140f43c5f: imul r8, rdi
    r8 = t103;

    // 0x140f43c63: mov rcx, r8
    rcx = v7988;

    // 0x140f43c66: shr rcx, 0x3c
    rcx = t104;

    // 0x140f43c6a: mov r9, r8
    r9 = v7988;

    // 0x140f43c6d: shr r9, 0x20
    r9 = t105;

    // 0x140f43c71: shr r9, cl
    r9 = t106;

    // 0x140f43c74: xor r9, r8
    r9 = t107;

    // 0x140f43c77: imul r9, rdi
    r9 = t108;

    // 0x140f43c7b: xor r9, rsi
    r9 = t109;

    // 0x140f43c88: xor rcx, r9
    rcx = t110;

    // 0x140f43c97: sete dil
    rdi = t111;

    // 0x140f43ca0: mov rdx, rdi
    rdx = v8061;

    // 0x140f43cb1: mov r8, rax
    r8 = v7738;

    // 0x140f43cb4: xor r8, rdi
    r8 = t112;

    // 0x140f43cb7: imul r8, rdi
    r8 = t113;

    // 0x140f43cbb: mov rcx, r8
    rcx = v8092;

    // 0x140f43cbe: shr rcx, 0x3c
    rcx = t114;

    // 0x140f43cc2: mov r9, r8
    r9 = v8092;

    // 0x140f43cc5: shr r9, 0x20
    r9 = t115;

    // 0x140f43cc9: shr r9, cl
    r9 = t116;

    // 0x140f43ccc: xor r9, r8
    r9 = t117;

    // 0x140f43ccf: imul r9, rdi
    r9 = t118;

    // 0x140f43cd3: xor r9, rsi
    r9 = t119;

    // 0x140f43cdd: mov rcx, r9
    rcx = v8132;

    // 0x140f43ce0: sub rcx, r14
    rcx = t120;

    // 0x140f43ce3: sub rcx, r13
    rcx = v8152;

    // 0x140f43cf0: add rsi, rcx
    rsi = t121;

    // 0x140f43cfd: mov rax, r15
    rax = v7343;

    // 0x140f43d00: mov r10, r15
    r10 = v7343;

    // 0x140f43d03: xor r10, r9
    r10 = t122;

    // 0x140f43d06: imul r10, r9
    r10 = t123;

    // 0x140f43d0a: mov rcx, r10
    rcx = v8191;

    // 0x140f43d0d: shr rcx, 0x3c
    rcx = t124;

    // 0x140f43d11: mov r11, r10
    r11 = v8191;

    // 0x140f43d14: shr r11, 0x20
    r11 = t125;

    // 0x140f43d18: shr r11, cl
    r11 = t126;

    // 0x140f43d2d: sub r8, r14
    r8 = t127;

    // 0x140f43d30: sub r8, rdi
    r8 = v8228;

    // 0x140f43d33: xor r11, r10
    r11 = t128;

    // 0x140f43d36: imul r11, r9
    r11 = t129;

    // 0x140f43d44: mov rbx, r15
    rbx = v7343;

    // 0x140f43d47: xor rbx, r10
    rbx = t130;

    // 0x140f43d4a: imul rbx, r10
    rbx = t131;

    // 0x140f43d4e: mov rcx, rbx
    rcx = v8266;

    // 0x140f43d51: shr rcx, 0x3c
    rcx = t132;

    // 0x140f43d55: mov r9, rbx
    r9 = v8266;

    // 0x140f43d58: shr r9, 0x20
    r9 = t133;

    // 0x140f43d5c: shr r9, cl
    r9 = t134;

    // 0x140f43d5f: xor r9, rbx
    r9 = t135;

    // 0x140f43d62: imul r9, r10
    r9 = t136;

    // 0x140f43d66: xor r11, r9
    r11 = t137;

    // 0x140f43d73: xor r10, r11
    r10 = t138;

    // 0x140f43d80: xor r15, rbx
    r15 = t139;

    // 0x140f43d83: imul r15, rbx
    r15 = t140;

    // 0x140f43d87: mov rcx, r15
    rcx = v8331;

    // 0x140f43d8a: shr rcx, 0x3c
    rcx = t141;

    // 0x140f43d8e: mov r11, r15
    r11 = v8331;

    // 0x140f43d91: shr r11, 0x20
    r11 = t142;

    // 0x140f43d95: shr r11, cl
    r11 = t143;

    // 0x140f43d98: xor r11, r15
    r11 = t144;

    // 0x140f43d9b: imul r11, rbx
    r11 = t145;

    // 0x140f43d9f: xor r11, r9
    r11 = t146;

    // 0x140f43dac: mov r15, rax
    r15 = v8180;

    // 0x140f43daf: xor r15, rbx
    r15 = t147;

    // 0x140f43db2: imul r15, rbx
    r15 = t148;

    // 0x140f43db6: mov rcx, r15
    rcx = v8389;

    // 0x140f43db9: shr rcx, 0x3c
    rcx = t149;

    // 0x140f43dbd: mov r12, r15
    r12 = v8389;

    // 0x140f43dc0: shr r12, 0x20
    r12 = t150;

    // 0x140f43dc4: shr r12, cl
    r12 = t151;

    // 0x140f43dd1: xor rcx, r11
    rcx = t152;

    // 0x140f43dd4: or rcx, r10
    rcx = t153;

    // 0x140f43dd7: xor r12, r15
    r12 = t154;

    // 0x140f43dda: imul r12, rbx
    r12 = t155;

    // 0x140f43dde: xor r12, r9
    r12 = t156;

    // 0x140f43deb: xor r10, r12
    r10 = t157;

    // 0x140f43dee: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x140f43df5: mov r11, qword ptr [rbp - 0x20]
    r11 = v2824;

    // 0x140f43e03: or r10, rcx
    r10 = t158;

    // 0x140f43e0b: sete cl
    rcx = t159;

    // 0x140f43e11: mov r12, rcx
    r12 = v8491;

    // 0x140f43e1e: xor rax, r10
    rax = t160;

    // 0x140f43e21: imul rax, r10
    rax = t161;

    // 0x140f43e25: mov rcx, rax
    rcx = v8509;

    // 0x140f43e28: shr rcx, 0x3c
    rcx = t162;

    // 0x140f43e2c: mov r11, rax
    r11 = v8509;

    // 0x140f43e2f: shr r11, 0x20
    r11 = t163;

    // 0x140f43e33: shr r11, cl
    r11 = t164;

    // 0x140f43e36: xor r11, rax
    r11 = t165;

    // 0x140f43e39: imul r11, r10
    r11 = t166;

    // 0x140f43e3d: xor r11, r9
    r11 = t167;

    // 0x140f43e47: sub r11, r14
    r11 = t168;

    // 0x140f43e4a: sub r11, r13
    r11 = v8567;

    // 0x140f43e4d: sub r11, rsi
    r11 = v8575;

    // 0x140f43e50: sub r11, r8
    r11 = v8583;

    // 0x140f43e5d: add rdx, r11
    rdx = t169;

    // 0x140f43e60: mov r13, qword ptr [rbp - 0x28]
    r13 = v7533;

    // 0x140f43e68: add r13, qword ptr [rbp - 0x90]
    r13 = t170;

    // 0x140f43e6f: add r13, rdi
    r13 = v8619;

    // 0x140f43e72: add r13, r8
    r13 = v8627;

    // 0x140f43e83: add r13, rax
    r13 = t171;

    // 0x140f43e86: mov rax, r15
    rax = v8461;

    // 0x140f43e91: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7089;

    // 0x140f43e98: add r13, rdx
    r13 = v8649;

    // 0x140f43eac: mov rdi, r15
    rdi = v8461;

    // 0x140f43eaf: mov r11, qword ptr [rbp - 0x60]
    r11 = v2792;

    // 0x140f43ecd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3489;

    // 0x140f43ed4: mov rdx, r8
    rdx = v8737;

    // 0x140f43ed7: imul rdx, rcx
    rdx = t172;

    // 0x140f43edb: mov r9, rsi
    r9 = v8678;

    // 0x140f43ede: add r9, rdx
    r9 = v8741;

    // 0x140f43ee1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7560;

    // 0x140f43ee5: or rsi, qword ptr [rbp - 0x10]
    rsi = t173;

    // 0x140f43ee9: imul r9, rsi
    r9 = t174;

    // 0x140f43eed: mov r14, rsi
    r14 = v8757;

    // 0x140f43ef0: mov rsi, rdx
    rsi = v8741;

    // 0x140f43ef3: sub rsi, r9
    rsi = t175;

    // 0x140f43ef6: mov r15, r9
    r15 = v8764;

    // 0x140f43ef9: add rax, rsi
    rax = t176;

    // 0x140f43efc: mov r13, qword ptr [rbp - 0x48]
    r13 = v7942;

    // 0x140f43f11: lea rdi, [r9 + rax]
    rdi = v8764;

    // 0x140f43f15: sub rdx, rdi
    rdx = t177;

    // 0x140f43f1c: add rsi, rdx
    rsi = t178;

    // 0x140f43f22: imul rcx, r8
    rcx = t179;

    // 0x140f43f26: sub rcx, rdi
    rcx = t180;

    // 0x140f43f29: mov r10, qword ptr [rbp - 0x18]
    r10 = v8061;

    // 0x140f43f31: sub rsi, rcx
    rsi = v8823;

    // 0x140f43f3e: add rdx, rsi
    rdx = t181;

    // 0x140f43f4b: imul rsi, r8
    rsi = t182;

    // 0x140f43f4f: mov r9, r8
    r9 = v8737;

    // 0x140f43f5c: imul r8, r9
    r8 = t183;

    // 0x140f43f60: sub r8, rdi
    r8 = t184;

    // 0x140f43f63: add r15, rsi
    r15 = t185;

    // 0x140f43f66: add r15, rax
    r15 = v8896;

    // 0x140f43f69: sub r8, rcx
    r8 = v8888;

    // 0x140f43f6c: add r15, rcx
    r15 = v8904;

    // 0x140f43f73: sub r8, rdx
    r8 = v8912;

    // 0x140f43f76: add r15, rdx
    r15 = v8920;

    // 0x140f43f7d: add r15, r8
    r15 = v8940;

    // 0x140f43f87: mov rax, qword ptr [rbp - 0x148]
    rax = v3593;

    // 0x140f43f8e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3502;

    // 0x140f43f95: sub rax, rdx
    rax = t186;

    // 0x140f43f9c: imul rax, r14
    rax = t187;

    // 0x140f43fa0: mov rsi, r10
    rsi = v8850;

    // 0x140f43fa3: mov r15, r13
    r15 = v8790;

    // 0x140f43fa6: or rsi, r13
    rsi = v8790;

    // 0x140f43fb0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3515;

    // 0x140f43fb7: mov r8, rcx
    r8 = v9020;

    // 0x140f43fba: sub r8, rdx
    r8 = t188;

    // 0x140f43fbd: sub r8, rax
    r8 = t189;

    // 0x140f43fc4: add r8, rax
    r8 = v8994;

    // 0x140f43fc7: add rdx, r8
    rdx = t190;

    // 0x140f43fca: mov rax, r12
    rax = v8498;

    // 0x140f43fd1: or rax, rbx
    rax = v8474;

    // 0x140f43fdb: neg r8
    r8 = t191;

    // 0x140f43fe2: add r8, rdx
    r8 = v9052;

    // 0x140f43fec: mov rax, rcx
    rax = v9020;

    // 0x140f43fef: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4767;

    // 0x140f43ff9: or r15, rbx
    r15 = v8474;

    // 0x140f43ffc: or r15, r10
    r15 = v8850;

    // 0x140f43fff: or r15, r14
    r15 = v8768;

    // 0x140f44002: mov rdx, r15
    rdx = v9148;

    // 0x140f44005: or rdx, r12
    rdx = v9155;

    // 0x140f44008: imul rax, rdx
    rax = t192;

    // 0x140f4400c: mov rdi, rdx
    rdi = v9157;

    // 0x140f44016: add rax, rcx
    rax = t193;

    // 0x140f44020: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3541;

    // 0x140f44027: mov rax, rcx
    rax = v9200;

    // 0x140f4402a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4754;

    // 0x140f44031: sub rax, rdx
    rax = t194;

    // 0x140f44034: imul rax, r15
    rax = t195;

    // 0x140f44042: imul rsi, rcx
    rsi = t196;

    // 0x140f44046: sub rsi, rdx
    rsi = t197;

    // 0x140f44049: sub rsi, rax
    rsi = t198;

    // 0x140f44057: add rsi, rax
    rsi = v9214;

    // 0x140f4405a: add rsi, rdx
    rsi = t199;

    // 0x140f44064: imul r15, r11
    r15 = t200;

    // 0x140f44072: imul rax, r15
    rax = t201;

    // 0x140f44076: add rax, qword ptr [rbp - 0x70]
    rax = t202;

    // 0x140f44092: imul r15, rdx
    r15 = t203;

    // 0x140f44096: add r15, rcx
    r15 = t204;

    // 0x140f4409d: add r15, rax
    r15 = v9292;

    // 0x140f440a0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7089;

    // 0x140f440a6: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3606;

    // 0x140f440ad: or eax, edx
    rax = t205;

    // 0x140f440af: lea ecx, [rsi + rdx]
    rcx = t206;

    // 0x140f440b2: mov r8, rdx
    r8 = v9336;

    // 0x140f440b5: mov ebx, ecx
    rbx = t206;

    // 0x140f440b9: mov rax, qword ptr [rbp - 0x80]
    rax = v3528;

    // 0x140f440bd: sub rax, rsi
    rax = v9361;

    // 0x140f440c0: imul rax, rdi
    rax = t207;

    // 0x140f440c4: add rax, rsi
    rax = v9371;

    // 0x140f440d5: mov r9, qword ptr [rbp - 0x140]
    r9 = v3554;

    // 0x140f440dc: imul rdx, r9
    rdx = t208;

    // 0x140f440ee: imul r9, r10
    r9 = t209;

    // 0x140f440fb: and ebx, edx
    rbx = t210;

    // 0x140f440ff: mov r13, rsi
    r13 = v9332;

    // 0x140f44102: mov rdi, rsi
    rdi = v9332;

    // 0x140f44115: mov rdx, r8
    rdx = v9349;

    // 0x140f44118: mov r11, r8
    r11 = v9349;

    // 0x140f4411b: shr rdx, 0x1f
    rdx = t211;

    // 0x140f4411f: lea r8d, [rdx + r13]
    r8 = t212;

    // 0x140f44123: or r13d, edx
    r13 = t213;

    // 0x140f4412a: seta sil
    rsi = t214;

    // 0x140f44132: seta al
    rax = t215;

    // 0x140f44135: add r8d, esi
    r8 = t216;

    // 0x140f44138: mov ebx, r8d
    rbx = t216;

    // 0x140f4413b: and ebx, r14d
    rbx = t217;

    // 0x140f4413e: sub r8d, r13d
    r8 = t218;

    // 0x140f44141: sub r8d, eax
    r8 = t219;

    // 0x140f44144: and r14d, r8d
    r14 = t220;

    // 0x140f44147: shl r8, 0x1f
    r8 = t221;

    // 0x140f4414b: or rcx, r8
    rcx = v9568;

    // 0x140f44152: mov r8, r11
    r8 = v9469;

    // 0x140f44155: shr r8, 0x3e
    r8 = t222;

    // 0x140f4415c: or r11b, r8b
    r11 = t223;

    // 0x140f44162: seta r12b
    r12 = t224;

    // 0x140f44166: add edx, esi
    rdx = t225;

    // 0x140f4416e: sete dl
    rdx = t226;

    // 0x140f44171: and sil, dl
    rsi = t227;

    // 0x140f44174: or sil, r12b
    rsi = t228;

    // 0x140f4417a: seta dl
    rdx = t229;

    // 0x140f4417d: add r13d, eax
    r13 = t230;

    // 0x140f44180: neg r13d
    r13 = t231;

    // 0x140f4418a: sete bl
    rbx = t232;

    // 0x140f4418d: add dil, r8b
    rdi = t223;

    // 0x140f44190: add dil, sil
    rdi = t233;

    // 0x140f44193: and al, bl
    rax = t234;

    // 0x140f44195: or al, dl
    rax = t235;

    // 0x140f44197: add al, r11b
    rax = t236;

    // 0x140f4419a: sub dil, al
    rdi = t237;

    // 0x140f4419d: movzx eax, dil
    rax = t238;

    // 0x140f441a1: shl rax, 0x3e
    rax = t239;

    // 0x140f441af: and rcx, rsi
    rcx = t240;

    // 0x140f441b2: add rcx, r9
    rcx = t241;

    // 0x140f441b5: add rcx, rax
    rcx = t242;

    // 0x140f441b8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8768;

    // 0x140f441bc: imul rcx, rbx
    rcx = t243;

    // 0x140f441c0: mov r11, qword ptr [rbp - 0x178]
    r11 = v5418;

    // 0x140f441c7: add r9, r11
    r9 = t244;

    // 0x140f441ca: sub r9, rcx
    r9 = t245;

    // 0x140f441cd: mov r13, qword ptr [rbp - 0x160]
    r13 = v9002;

    // 0x140f441d8: add r9, rcx
    r9 = v9770;

    // 0x140f441de: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3554;

    // 0x140f441e5: imul r10, rcx
    r10 = t246;

    // 0x140f441f3: imul rax, rcx
    rax = t247;

    // 0x140f441f7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9398;

    // 0x140f441fb: add rcx, r9
    rcx = t248;

    // 0x140f441fe: sub r10, r9
    r10 = t249;

    // 0x140f44201: sub rax, r9
    rax = t250;

    // 0x140f44204: mov r9, qword ptr [rbp - 0x40]
    r9 = v8474;

    // 0x140f4420c: add rcx, r10
    rcx = v9827;

    // 0x140f4420f: sub rax, r10
    rax = v9843;

    // 0x140f44212: mov r14, qword ptr [rbp - 0x158]
    r14 = v8498;

    // 0x140f4421d: add rax, rcx
    rax = v9857;

    // 0x140f4422a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3541;

    // 0x140f44231: imul rdx, rdi
    rdx = t251;

    // 0x140f4423f: imul rcx, rdi
    rcx = t252;

    // 0x140f44243: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5102;

    // 0x140f4424e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4954;

    // 0x140f4425b: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5246;

    // 0x140f4426d: add rdi, rcx
    rdi = t253;

    // 0x140f44270: add rdi, rsi
    rdi = t254;

    // 0x140f44273: imul rdi, rbx
    rdi = t255;

    // 0x140f44277: add rdx, rdi
    rdx = t256;

    // 0x140f4427a: mov rsi, r11
    rsi = v9774;

    // 0x140f4427d: add rsi, rcx
    rsi = t257;

    // 0x140f44280: sub rsi, rdi
    rsi = t258;

    // 0x140f44283: sub rcx, rdi
    rcx = t259;

    // 0x140f44286: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6716;

    // 0x140f4428d: add rdi, rcx
    rdi = t260;

    // 0x140f44290: add rcx, qword ptr [rbp - 0x138]
    rcx = v9991;

    // 0x140f4429b: add rdx, rsi
    rdx = v9965;

    // 0x140f4429e: sub rdi, rsi
    rdi = v10001;

    // 0x140f442a1: sub rcx, rsi
    rcx = v10009;

    // 0x140f442a8: add rdx, rdi
    rdx = v10021;

    // 0x140f442ab: sub rcx, rdi
    rcx = v10037;

    // 0x140f442b2: mov r11, r14
    r11 = v9873;

    // 0x140f442b5: add rcx, rdx
    rcx = v10049;

    // 0x140f442b8: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3567;

    // 0x140f442bf: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4782;

    // 0x140f442c6: sub rdx, rsi
    rdx = v10079;

    // 0x140f442c9: mov r10, qword ptr [rbp - 0x168]
    r10 = v9157;

    // 0x140f442d0: imul rdx, r10
    rdx = t261;

    // 0x140f442d4: add rdx, rsi
    rdx = v10093;

    // 0x140f442d7: mov rdi, rdx
    rdi = v10097;

    // 0x140f442da: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3580;

    // 0x140f442e1: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4724;

    // 0x140f442e8: sub rdx, rsi
    rdx = t262;

    // 0x140f442eb: imul rdx, r10
    rdx = t263;

    // 0x140f442ef: add rdx, rsi
    rdx = t264;

    // 0x140f442f2: mov r8, rdx
    r8 = v10123;

    // 0x140f442f5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8037;

    // 0x140f442fc: or rsi, qword ptr [rbp - 0xa8]
    rsi = t265;

    // 0x140f44303: mov r9, qword ptr [rbp - 0x30]
    r9 = v2796;

    // 0x140f4430c: mov bl, byte ptr [rbp - 1]
    rbx = t266;

    // 0x140f44311: or rsi, qword ptr [rbp - 0xb0]
    rsi = t267;

    // 0x140f44318: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3253;

    // 0x140f4431f: mov r14, qword ptr [rbp - 0x28]
    r14 = v8685;

    // 0x140f44326: mov r12, qword ptr [rbp - 0xf8]
    r12 = v8952;

    // 0x140f44331: mov r12, qword ptr [rbp - 0x90]
    r12 = v9103;

    // 0x140f4433c: mov r12, qword ptr [rbp - 0x130]
    r12 = v9181;

    // 0x140f44347: mov r12, qword ptr [rbp - 0x80]
    r12 = v9375;

    // 0x140f4434f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9263;

    // 0x140f44380: mov r12, rsi
    r12 = v10164;

    // 0x140f44383: setne al
    rax = t268;

    // 0x140f44386: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3777;

    // 0x140f4438d: sub rcx, qword ptr [rbp - 0xd0]
    rcx = v10303;

    // 0x140f44394: or al, bl
    rax = t269;

    // 0x140f44396: and al, dl
    rax = t270;

    // 0x140f44398: movzx eax, al
    rax = t271;

    // 0x140f4439b: mov rbx, qword ptr [rbp - 0x100]
    rbx = v9073;

    // 0x140f443a2: or rax, rbx
    rax = v10329;

    // 0x140f443a5: imul rcx, rax
    rcx = t272;

    // 0x140f443a9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2907;

    // 0x140f443ad: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6287;

    // 0x140f443c4: add rax, rcx
    rax = t273;

    // 0x140f443ce: mov rax, qword ptr [rbp - 0x148]
    rax = v3593;

    // 0x140f443d5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4709;

    // 0x140f443dc: sub rax, rcx
    rax = t274;

    // 0x140f443df: imul rax, r10
    rax = t275;

    // 0x140f443e3: add rax, rcx
    rax = t276;

    // 0x140f443ed: mov rax, qword ptr [rbp - 0x120]
    rax = v3606;

    // 0x140f443f4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4739;

    // 0x140f443fb: sub rax, rcx
    rax = t277;

    // 0x140f443fe: imul rax, r10
    rax = t278;

    // 0x140f44402: add rax, rcx
    rax = t279;

    // 0x140f4440c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7110;

    // 0x140f44413: mov rax, r8
    rax = v10455;

    // 0x140f44416: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3619;

    // 0x140f4441d: sub rax, rsi
    rax = t280;

    // 0x140f44420: imul rax, qword ptr [rbp - 0x20]
    rax = t281;

    // 0x140f44432: sub rcx, rsi
    rcx = t282;

    // 0x140f44435: sub rcx, rax
    rcx = t283;

    // 0x140f44442: add rdx, rcx
    rdx = t284;

    // 0x140f44449: add rdx, rax
    rdx = v10469;

    // 0x140f4444c: add rsi, rdx
    rsi = t285;

    // 0x140f4444f: neg rdx
    rdx = t286;

    // 0x140f44456: add rdx, rsi
    rdx = v10520;

    // 0x140f4446b: add rax, qword ptr [rbp - 0xb8]
    rax = t287;

    // 0x140f44472: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3476;

    // 0x140f44479: mov rdx, r8
    rdx = v10455;

    // 0x140f4447c: sub rcx, r8
    rcx = v10569;

    // 0x140f4447f: add rax, rcx
    rax = t288;

    // 0x140f44482: add rcx, qword ptr [rbp - 0x98]
    rcx = t289;

    // 0x140f44489: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8061;

    // 0x140f44491: add rdx, rax
    rdx = v10599;

    // 0x140f44494: sub rcx, rax
    rcx = v10589;

    // 0x140f444a1: add rax, rcx
    rax = t290;

    // 0x140f444a4: mov r10, r11
    r10 = v10069;

    // 0x140f444ab: add rax, rdx
    rax = v10603;

    // 0x140f444e5: mov r9, rdi
    r9 = v10344;

    // 0x140f444fe: mov r8, qword ptr [rbp - 0x10]
    r8 = v7497;

    // 0x140f44502: imul rax, r8
    rax = v10715;

    // 0x140f44510: imul r8, rcx
    r8 = v10723;

    // 0x140f44522: imul rdx, qword ptr [rbp - 0x68]
    rdx = t291;

    // 0x140f44527: sub r8, rdx
    r8 = t292;

    // 0x140f44534: add rsi, r8
    rsi = t293;

    // 0x140f4453c: sub r8, rsi
    r8 = v10737;

    // 0x140f44549: add rdi, r8
    rdi = t294;

    // 0x140f44550: sub r8, rdi
    r8 = v10759;

    // 0x140f44553: add rcx, r8
    rcx = t295;

    // 0x140f4455b: sub r8, rcx
    r8 = v10781;

    // 0x140f44568: add r8, r11
    r8 = t296;

    // 0x140f4456b: add r8, 0x504ec
    r8 = t297;

    // 0x140f44579: add rax, rdx
    rax = t298;

    // 0x140f4457c: add rax, rsi
    rax = v10839;

    // 0x140f4457f: add rax, rdi
    rax = v10847;

    // 0x140f44582: add rax, rcx
    rax = v10855;

    // 0x140f44585: add rax, r8
    rax = v10863;

    // 0x140f44592: add rcx, rax
    rcx = t299;

    // 0x140f44595: add rcx, r14
    rcx = t300;

    // 0x140f4459f: pop rbp
    rbp = v2057;

    // 0x14046871a: mov rsp, r12
    rsp = v10299;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10179;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10192;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10205;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10218;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10231;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9879;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10071;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10105;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10131;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10366;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10401;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10436;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10540;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10929;

    // 0x14014ff7b: mov rax, rcx
    rax = v10923;

    // 0x14014ff88: mov r10, rsi
    r10 = v11057;

    // 0x14014ff8b: imul r10, r8
    r10 = t301;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11065;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t302;

    // 0x14014ff96: mov rcx, r10
    rcx = v11065;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t303;

    // 0x14014ff9d: shr rbx, cl
    rbx = t304;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10979;

    // 0x14014ffa3: xor rbx, r10
    rbx = t305;

    // 0x14014ffa6: imul rbx, r8
    rbx = t306;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t307;

    // 0x14014ffad: shl rax, 0x30
    rax = t308;

    // 0x14014ffb1: or rax, r9
    rax = t309;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t310;

    // 0x14014ffc9: neg rcx
    rcx = t311;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t312;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t313;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t314;

    // 0x14014fff8: imul rdx, rbx
    rdx = t315;

    // 0x140150003: sub r9, rdx
    r9 = t316;

    // 0x140150006: mov rdx, rax
    rdx = v11121;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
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
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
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
    *(uint8_t*)0x7fff001fee97 = t331;
    *(uint8_t*)0x7fff001fee96 = t332;
    *(uint8_t*)0x7fff001fee95 = t333;
    *(uint8_t*)0x7fff001fee94 = t334;
    *(uint8_t*)0x7fff001fee93 = t335;
    *(uint8_t*)0x7fff001fee92 = t336;
    *(uint8_t*)0x7fff001fee91 = t337;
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
    *(uint8_t*)0x7fff001feecf = t338;
    *(uint8_t*)0x7fff001feece = t339;
    *(uint8_t*)0x7fff001feecd = t340;
    *(uint8_t*)0x7fff001feecc = t341;
    *(uint8_t*)0x7fff001feecb = t342;
    *(uint8_t*)0x7fff001feeca = t343;
    *(uint8_t*)0x7fff001feec9 = t344;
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
    *(uint8_t*)0x7fff001fee27 = t345;
    *(uint8_t*)0x7fff001fee26 = t346;
    *(uint8_t*)0x7fff001fee25 = t347;
    *(uint8_t*)0x7fff001fee24 = t348;
    *(uint8_t*)0x7fff001fee23 = t349;
    *(uint8_t*)0x7fff001fee22 = t350;
    *(uint8_t*)0x7fff001fee21 = t351;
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
    *(uint8_t*)0x7fff001fef2f = t352;
    *(uint8_t*)0x7fff001fef2e = t353;
    *(uint8_t*)0x7fff001fef2d = t354;
    *(uint8_t*)0x7fff001fef2c = t355;
    *(uint8_t*)0x7fff001fef2b = t356;
    *(uint8_t*)0x7fff001fef2a = t357;
    *(uint8_t*)0x7fff001fef29 = t358;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t359;
    *(uint8_t*)0x7fff001fef3e = t360;
    *(uint8_t*)0x7fff001fef3d = t361;
    *(uint8_t*)0x7fff001fef3c = t362;
    *(uint8_t*)0x7fff001fef3b = t363;
    *(uint8_t*)0x7fff001fef3a = t364;
    *(uint8_t*)0x7fff001fef39 = t365;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t366;
    *(uint8_t*)0x7fff001fef46 = t367;
    *(uint8_t*)0x7fff001fef45 = t368;
    *(uint8_t*)0x7fff001fef44 = t369;
    *(uint8_t*)0x7fff001fef43 = t370;
    *(uint8_t*)0x7fff001fef42 = t371;
    *(uint8_t*)0x7fff001fef41 = t372;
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
    *(uint8_t*)0x7fff001fef67 = t373;
    *(uint8_t*)0x7fff001fef66 = t374;
    *(uint8_t*)0x7fff001fef65 = t375;
    *(uint8_t*)0x7fff001fef64 = t376;
    *(uint8_t*)0x7fff001fef63 = t377;
    *(uint8_t*)0x7fff001fef62 = t378;
    *(uint8_t*)0x7fff001fef61 = t379;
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
    *(uint8_t*)0x7fff001fef97 = t380;
    *(uint8_t*)0x7fff001fef96 = t381;
    *(uint8_t*)0x7fff001fef95 = t382;
    *(uint8_t*)0x7fff001fef94 = t383;
    *(uint8_t*)0x7fff001fef93 = t384;
    *(uint8_t*)0x7fff001fef92 = t385;
    *(uint8_t*)0x7fff001fef91 = t386;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t387;
    *(uint8_t*)0x7fff001fef9e = t388;
    *(uint8_t*)0x7fff001fef9d = t389;
    *(uint8_t*)0x7fff001fef9c = t390;
    *(uint8_t*)0x7fff001fef9b = t391;
    *(uint8_t*)0x7fff001fef9a = t392;
    *(uint8_t*)0x7fff001fef99 = t393;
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
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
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

    // 0x14040e457: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f3250: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f3261: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f42be0: push rbp
    *(uint8_t*)0x7fff001fee37 = t373;
    *(uint8_t*)0x7fff001fee36 = t374;
    *(uint8_t*)0x7fff001fee35 = t375;
    *(uint8_t*)0x7fff001fee34 = t376;
    *(uint8_t*)0x7fff001fee33 = t377;
    *(uint8_t*)0x7fff001fee32 = t378;
    *(uint8_t*)0x7fff001fee31 = t379;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f42c1c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9076bdb6f4aa1898;

    // 0x140f42c23: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2824;

    // 0x140f42c34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd74877545e184d34;

    // 0x140f42c3b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x140f42c49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd74877545e184d33;

    // 0x140f42c4c: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x4b;
    *(uint8_t*)0x7fff001fee06 = 0xec;
    *(uint8_t*)0x7fff001fee05 = 0x57;
    *(uint8_t*)0x7fff001fee04 = 0x1e;
    *(uint8_t*)0x7fff001fee03 = 0x8c;
    *(uint8_t*)0x7fff001fee02 = 0xc6;
    *(uint8_t*)0x7fff001fee01 = 0x4b;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x140f42c53: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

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
    *(uint8_t*)0x7fff001fed3f = t401;
    *(uint8_t*)0x7fff001fed3e = t402;
    *(uint8_t*)0x7fff001fed3d = t403;
    *(uint8_t*)0x7fff001fed3c = t404;
    *(uint8_t*)0x7fff001fed3b = t405;
    *(uint8_t*)0x7fff001fed3a = t406;
    *(uint8_t*)0x7fff001fed39 = t407;
    *(uint64_t*)0x7fff001fed38 = v3489;

    // 0x140f42e14: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t408;
    *(uint8_t*)0x7fff001fed36 = t409;
    *(uint8_t*)0x7fff001fed35 = t410;
    *(uint8_t*)0x7fff001fed34 = t411;
    *(uint8_t*)0x7fff001fed33 = t412;
    *(uint8_t*)0x7fff001fed32 = t413;
    *(uint8_t*)0x7fff001fed31 = t414;
    *(uint64_t*)0x7fff001fed30 = v3502;

    // 0x140f42e1f: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3515;

    // 0x140f42e2a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t415;
    *(uint8_t*)0x7fff001fedb6 = t416;
    *(uint8_t*)0x7fff001fedb5 = t417;
    *(uint8_t*)0x7fff001fedb4 = t418;
    *(uint8_t*)0x7fff001fedb3 = t419;
    *(uint8_t*)0x7fff001fedb2 = t420;
    *(uint8_t*)0x7fff001fedb1 = t421;
    *(uint64_t*)0x7fff001fedb0 = v3528;

    // 0x140f42e35: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t422;
    *(uint8_t*)0x7fff001fedae = t423;
    *(uint8_t*)0x7fff001fedad = t424;
    *(uint8_t*)0x7fff001fedac = t425;
    *(uint8_t*)0x7fff001fedab = t426;
    *(uint8_t*)0x7fff001fedaa = t427;
    *(uint8_t*)0x7fff001feda9 = t428;
    *(uint64_t*)0x7fff001feda8 = v3541;

    // 0x140f42e43: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t429;
    *(uint8_t*)0x7fff001fecf6 = t430;
    *(uint8_t*)0x7fff001fecf5 = t431;
    *(uint8_t*)0x7fff001fecf4 = t432;
    *(uint8_t*)0x7fff001fecf3 = t433;
    *(uint8_t*)0x7fff001fecf2 = t434;
    *(uint8_t*)0x7fff001fecf1 = t435;
    *(uint64_t*)0x7fff001fecf0 = v3554;

    // 0x140f42e51: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t436;
    *(uint8_t*)0x7fff001fecae = t437;
    *(uint8_t*)0x7fff001fecad = t438;
    *(uint8_t*)0x7fff001fecac = t439;
    *(uint8_t*)0x7fff001fecab = t440;
    *(uint8_t*)0x7fff001fecaa = t441;
    *(uint8_t*)0x7fff001feca9 = t442;
    *(uint64_t*)0x7fff001feca8 = v3567;

    // 0x140f42e5f: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t443;
    *(uint8_t*)0x7fff001fec9e = t444;
    *(uint8_t*)0x7fff001fec9d = t445;
    *(uint8_t*)0x7fff001fec9c = t446;
    *(uint8_t*)0x7fff001fec9b = t447;
    *(uint8_t*)0x7fff001fec9a = t448;
    *(uint8_t*)0x7fff001fec99 = t449;
    *(uint64_t*)0x7fff001fec98 = v3580;

    // 0x140f42e6d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t450;
    *(uint8_t*)0x7fff001fecee = t451;
    *(uint8_t*)0x7fff001feced = t452;
    *(uint8_t*)0x7fff001fecec = t453;
    *(uint8_t*)0x7fff001feceb = t454;
    *(uint8_t*)0x7fff001fecea = t455;
    *(uint8_t*)0x7fff001fece9 = t456;
    *(uint64_t*)0x7fff001fece8 = v3593;

    // 0x140f42e7b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t457;
    *(uint8_t*)0x7fff001fed16 = t458;
    *(uint8_t*)0x7fff001fed15 = t459;
    *(uint8_t*)0x7fff001fed14 = t460;
    *(uint8_t*)0x7fff001fed13 = t461;
    *(uint8_t*)0x7fff001fed12 = t462;
    *(uint8_t*)0x7fff001fed11 = t463;
    *(uint64_t*)0x7fff001fed10 = v3606;

    // 0x140f42e89: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t464;
    *(uint8_t*)0x7fff001fec8e = t465;
    *(uint8_t*)0x7fff001fec8d = t466;
    *(uint8_t*)0x7fff001fec8c = t467;
    *(uint8_t*)0x7fff001fec8b = t468;
    *(uint8_t*)0x7fff001fec8a = t469;
    *(uint8_t*)0x7fff001fec89 = t470;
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
    *(uint64_t*)0x7fff001fedf8 = v3458;

    // 0x140f42ecf: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v3677;

    // 0x140f42eed: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3707;

    // 0x140f42f20: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xcb;
    *(uint8_t*)0x7fff001feca6 = 0x88;
    *(uint8_t*)0x7fff001feca5 = 0x1e;
    *(uint8_t*)0x7fff001feca4 = 0xd7;
    *(uint8_t*)0x7fff001feca3 = 0x81;
    *(uint8_t*)0x7fff001feca2 = 0x3a;
    *(uint8_t*)0x7fff001feca1 = 0x9c;
    *(uint64_t*)0x7fff001feca0 = v3777;

    // 0x140f42f5f: cmp rdx, 0x70
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f42f7f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x558995c0deef7f4;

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
    *(uint8_t*)0x7fff001fedff = t471;
    *(uint8_t*)0x7fff001fedfe = t472;
    *(uint8_t*)0x7fff001fedfd = t473;
    *(uint8_t*)0x7fff001fedfc = t474;
    *(uint8_t*)0x7fff001fedfb = t475;
    *(uint8_t*)0x7fff001fedfa = t476;
    *(uint8_t*)0x7fff001fedf9 = t477;
    *(uint64_t*)0x7fff001fedf8 = v4268;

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
    *(uint8_t*)0x7fff001fedff = 0x34;
    *(uint8_t*)0x7fff001fedfe = 0xe7;
    *(uint8_t*)0x7fff001fedfd = 0x54;
    *(uint8_t*)0x7fff001fedfc = 0x5a;
    *(uint8_t*)0x7fff001fedfb = 0x6d;
    *(uint8_t*)0x7fff001fedfa = 0x1;
    *(uint8_t*)0x7fff001fedf9 = 0x6a;
    *(uint64_t*)0x7fff001fedf8 = v4065;

    // 0x140f4319e: mov edx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x140f431a0: and edx, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x140f431a3: lea r8d, [rax + 0x68]
    *(bytes<0>*)<sym> = t480;

    // 0x140f431a7: and r8d, r10d
    *(bytes<0>*)<sym> = t481;

    // 0x140f431b1: mov esi, eax
    *(bytes<0>*)<sym> = t482;

    // 0x140f431b9: and esi, r15d
    *(bytes<0>*)<sym> = t483;

    // 0x140f431bc: cmp r8d, edx
    *(bytes<0>*)<sym> = t484;

    // 0x140f431bf: adc eax, 0
    *(bytes<0>*)<sym> = t485;

    // 0x140f431cb: and edx, r15d
    *(bytes<0>*)<sym> = t486;

    // 0x140f431d2: cmp edx, esi
    *(bytes<0>*)<sym> = t487;

    // 0x140f431e6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x34;
    *(uint8_t*)0x7fff001fed26 = 0xe7;
    *(uint8_t*)0x7fff001fed25 = 0x54;
    *(uint8_t*)0x7fff001fed24 = 0x5a;
    *(uint8_t*)0x7fff001fed23 = 0x6d;
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0x6a;
    *(uint64_t*)0x7fff001fed20 = v4709;

    // 0x140f431f8: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x34;
    *(uint8_t*)0x7fff001fed2e = 0xe7;
    *(uint8_t*)0x7fff001fed2d = 0x54;
    *(uint8_t*)0x7fff001fed2c = 0x5a;
    *(uint8_t*)0x7fff001fed2b = 0x6d;
    *(uint8_t*)0x7fff001fed2a = 0x1;
    *(uint8_t*)0x7fff001fed29 = 0x6a;
    *(uint64_t*)0x7fff001fed28 = v4724;

    // 0x140f4320a: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x34;
    *(uint8_t*)0x7fff001fed1e = 0xe7;
    *(uint8_t*)0x7fff001fed1d = 0x54;
    *(uint8_t*)0x7fff001fed1c = 0x5a;
    *(uint8_t*)0x7fff001fed1b = 0x6d;
    *(uint8_t*)0x7fff001fed1a = 0x1;
    *(uint8_t*)0x7fff001fed19 = 0x6a;
    *(uint64_t*)0x7fff001fed18 = v4739;

    // 0x140f4321c: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4754;

    // 0x140f43227: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x34;
    *(uint8_t*)0x7fff001fecc6 = 0xe7;
    *(uint8_t*)0x7fff001fecc5 = 0x54;
    *(uint8_t*)0x7fff001fecc4 = 0x5a;
    *(uint8_t*)0x7fff001fecc3 = 0x6d;
    *(uint8_t*)0x7fff001fecc2 = 0x1;
    *(uint8_t*)0x7fff001fecc1 = 0x6a;
    *(uint64_t*)0x7fff001fecc0 = v4767;

    // 0x140f4323b: movzx eax, r10b
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x140f43266: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4836;

    // 0x140f4329e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t490;
    *(uint8_t*)0x7fff001fed6e = t491;
    *(uint8_t*)0x7fff001fed6d = t492;
    *(uint8_t*)0x7fff001fed6c = t493;
    *(uint8_t*)0x7fff001fed6b = t494;
    *(uint8_t*)0x7fff001fed6a = t495;
    *(uint8_t*)0x7fff001fed69 = t496;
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
    *(uint8_t*)0x7fff001fecbf = 0xf3;
    *(uint8_t*)0x7fff001fecbe = 0x78;
    *(uint8_t*)0x7fff001fecbd = 0x1d;
    *(uint8_t*)0x7fff001fecbc = 0x25;
    *(uint8_t*)0x7fff001fecbb = 0x41;
    *(uint8_t*)0x7fff001fecba = 0x49;
    *(uint8_t*)0x7fff001fecb9 = 0x41;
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
    *(bytes<0>*)<sym> = 0xffd75c7444e416ec;

    // 0x140f436cd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6270;

    // 0x140f436de: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xb9;
    *(uint8_t*)0x7fff001fed0e = 0xa4;
    *(uint8_t*)0x7fff001fed0d = 0x4c;
    *(uint8_t*)0x7fff001fed0c = 0x87;
    *(uint8_t*)0x7fff001fed0b = 0xc4;
    *(uint8_t*)0x7fff001fed0a = 0x60;
    *(uint8_t*)0x7fff001fed09 = 0x26;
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
    *(uint8_t*)0x6f = 0x3c;
    *(uint8_t*)0x6e = 0xd3;
    *(uint8_t*)0x6d = 0x91;
    *(uint8_t*)0x6c = 0x2d;
    *(uint8_t*)0x6b = 0x58;
    *(uint8_t*)0x6a = 0xab;
    *(uint8_t*)0x69 = 0x3d;
    *(uint64_t*)0x68 = v6680;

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
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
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
    *(bytes<0>*)<sym> = t497;

    // 0x140f43b02: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t498;
    *(uint8_t*)0x7fff001fedce = t499;
    *(uint8_t*)0x7fff001fedcd = t500;
    *(uint8_t*)0x7fff001fedcc = t501;
    *(uint8_t*)0x7fff001fedcb = t502;
    *(uint8_t*)0x7fff001fedca = t503;
    *(uint8_t*)0x7fff001fedc9 = t504;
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
    *(uint8_t*)0x7fff001fed87 = t505;
    *(uint8_t*)0x7fff001fed86 = t506;
    *(uint8_t*)0x7fff001fed85 = t507;
    *(uint8_t*)0x7fff001fed84 = t508;
    *(uint8_t*)0x7fff001fed83 = t509;
    *(uint8_t*)0x7fff001fed82 = t510;
    *(uint8_t*)0x7fff001fed81 = t511;
    *(uint64_t*)0x7fff001fed80 = v7840;

    // 0x140f43c0e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v7880;

    // 0x140f43c19: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t519;
    *(uint8_t*)0x7fff001feda6 = t520;
    *(uint8_t*)0x7fff001feda5 = t521;
    *(uint8_t*)0x7fff001feda4 = t522;
    *(uint8_t*)0x7fff001feda3 = t523;
    *(uint8_t*)0x7fff001feda2 = t524;
    *(uint8_t*)0x7fff001feda1 = t525;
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
    *(uint8_t*)0x7fff001fed97 = t526;
    *(uint8_t*)0x7fff001fed96 = t527;
    *(uint8_t*)0x7fff001fed95 = t528;
    *(uint8_t*)0x7fff001fed94 = t529;
    *(uint8_t*)0x7fff001fed93 = t530;
    *(uint8_t*)0x7fff001fed92 = t531;
    *(uint8_t*)0x7fff001fed91 = t532;
    *(uint64_t*)0x7fff001fed90 = v8037;

    // 0x140f43ca3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8061;

    // 0x140f43cd6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t533;
    *(uint8_t*)0x7fff001fed7e = t534;
    *(uint8_t*)0x7fff001fed7d = t535;
    *(uint8_t*)0x7fff001fed7c = t536;
    *(uint8_t*)0x7fff001fed7b = t537;
    *(uint8_t*)0x7fff001fed7a = t538;
    *(uint8_t*)0x7fff001fed79 = t539;
    *(uint64_t*)0x7fff001fed78 = v8132;

    // 0x140f43e40: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t540;
    *(uint8_t*)0x7fff001fed9e = t541;
    *(uint8_t*)0x7fff001fed9d = t542;
    *(uint8_t*)0x7fff001fed9c = t543;
    *(uint8_t*)0x7fff001fed9b = t544;
    *(uint8_t*)0x7fff001fed9a = t545;
    *(uint8_t*)0x7fff001fed99 = t546;
    *(uint64_t*)0x7fff001fed98 = v8549;

    // 0x140f43e9b: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t547;
    *(uint8_t*)0x7fff001fee0e = t548;
    *(uint8_t*)0x7fff001fee0d = t549;
    *(uint8_t*)0x7fff001fee0c = t550;
    *(uint8_t*)0x7fff001fee0b = t551;
    *(uint8_t*)0x7fff001fee0a = t552;
    *(uint8_t*)0x7fff001fee09 = t553;
    *(uint64_t*)0x7fff001fee08 = v8685;

    // 0x140f43f80: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t554;
    *(uint8_t*)0x7fff001fed3e = t555;
    *(uint8_t*)0x7fff001fed3d = t556;
    *(uint8_t*)0x7fff001fed3c = t557;
    *(uint8_t*)0x7fff001fed3b = t558;
    *(uint8_t*)0x7fff001fed3a = t559;
    *(uint8_t*)0x7fff001fed39 = t560;
    *(uint64_t*)0x7fff001fed38 = v8952;

    // 0x140f43f98: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t561;
    *(uint8_t*)0x7fff001fee16 = t562;
    *(uint8_t*)0x7fff001fee15 = t563;
    *(uint8_t*)0x7fff001fee14 = t564;
    *(uint8_t*)0x7fff001fee13 = t565;
    *(uint8_t*)0x7fff001fee12 = t566;
    *(uint8_t*)0x7fff001fee11 = t567;
    *(uint64_t*)0x7fff001fee10 = v8768;

    // 0x140f43fa9: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9002;

    // 0x140f43fcd: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8474;

    // 0x140f43fd4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9073;

    // 0x140f43fe5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t568;
    *(uint8_t*)0x7fff001feda6 = t569;
    *(uint8_t*)0x7fff001feda5 = t570;
    *(uint8_t*)0x7fff001feda4 = t571;
    *(uint8_t*)0x7fff001feda3 = t572;
    *(uint8_t*)0x7fff001feda2 = t573;
    *(uint8_t*)0x7fff001feda1 = t574;
    *(uint64_t*)0x7fff001feda0 = v9103;

    // 0x140f4400f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t575;
    *(uint8_t*)0x7fff001fecce = t576;
    *(uint8_t*)0x7fff001feccd = t577;
    *(uint8_t*)0x7fff001feccc = t578;
    *(uint8_t*)0x7fff001feccb = t579;
    *(uint8_t*)0x7fff001fecca = t580;
    *(uint8_t*)0x7fff001fecc9 = t581;
    *(uint64_t*)0x7fff001fecc8 = v9157;

    // 0x140f44019: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t582;
    *(uint8_t*)0x7fff001fed06 = t583;
    *(uint8_t*)0x7fff001fed05 = t584;
    *(uint8_t*)0x7fff001fed04 = t585;
    *(uint8_t*)0x7fff001fed03 = t586;
    *(uint8_t*)0x7fff001fed02 = t587;
    *(uint8_t*)0x7fff001fed01 = t588;
    *(uint64_t*)0x7fff001fed00 = v9181;

    // 0x140f44050: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8498;

    // 0x140f4405d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t589;
    *(uint8_t*)0x7fff001fed5e = t590;
    *(uint8_t*)0x7fff001fed5d = t591;
    *(uint8_t*)0x7fff001fed5c = t592;
    *(uint8_t*)0x7fff001fed5b = t593;
    *(uint8_t*)0x7fff001fed5a = t594;
    *(uint8_t*)0x7fff001fed59 = t595;
    *(uint64_t*)0x7fff001fed58 = v9263;

    // 0x140f440ad: or eax, edx
    *(bytes<0>*)<sym> = t596;

    // 0x140f440af: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t596;

    // 0x140f440c7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t597;
    *(uint8_t*)0x7fff001fedb6 = t598;
    *(uint8_t*)0x7fff001fedb5 = t599;
    *(uint8_t*)0x7fff001fedb4 = t600;
    *(uint8_t*)0x7fff001fedb3 = t601;
    *(uint8_t*)0x7fff001fedb2 = t602;
    *(uint8_t*)0x7fff001fedb1 = t603;
    *(uint64_t*)0x7fff001fedb0 = v9375;

    // 0x140f440e0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t604;
    *(uint8_t*)0x7fff001fedd6 = t605;
    *(uint8_t*)0x7fff001fedd5 = t606;
    *(uint8_t*)0x7fff001fedd4 = t607;
    *(uint8_t*)0x7fff001fedd3 = t608;
    *(uint8_t*)0x7fff001fedd2 = t609;
    *(uint8_t*)0x7fff001fedd1 = t610;
    *(uint64_t*)0x7fff001fedd0 = v9398;

    // 0x140f440fb: and ebx, edx
    *(bytes<0>*)<sym> = t611;

    // 0x140f4411f: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t612;

    // 0x140f44123: or r13d, edx
    *(bytes<0>*)<sym> = t612;

    // 0x140f44128: cmp eax, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x140f44130: cmp ecx, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x140f44135: add r8d, esi
    *(bytes<0>*)<sym> = t614;

    // 0x140f4413b: and ebx, r14d
    *(bytes<0>*)<sym> = t615;

    // 0x140f4413e: sub r8d, r13d
    *(bytes<0>*)<sym> = t616;

    // 0x140f44141: sub r8d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x140f44144: and r14d, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x140f4415f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t619;

    // 0x140f44166: add edx, esi
    *(bytes<0>*)<sym> = t620;

    // 0x140f44168: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t621;

    // 0x140f44177: cmp r14d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x140f4417d: add r13d, eax
    *(bytes<0>*)<sym> = t623;

    // 0x140f44180: neg r13d
    *(bytes<0>*)<sym> = t624;

    // 0x140f44183: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t625;

    // 0x140f4419d: movzx eax, dil
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x140f44323: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = t628;
    *(uint8_t*)0x7fff001fee46 = t629;
    *(uint8_t*)0x7fff001fee45 = t630;
    *(uint8_t*)0x7fff001fee44 = t631;
    *(uint8_t*)0x7fff001fee43 = t632;
    *(uint8_t*)0x7fff001fee42 = t633;
    *(uint8_t*)0x7fff001fee41 = t634;
    *(uint64_t*)0x7fff001fee40 = v10166;

    // 0x140f4432d: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t635;
    *(uint8_t*)0x7fff001fee4e = t636;
    *(uint8_t*)0x7fff001fee4d = t637;
    *(uint8_t*)0x7fff001fee4c = t638;
    *(uint8_t*)0x7fff001fee4b = t639;
    *(uint8_t*)0x7fff001fee4a = t640;
    *(uint8_t*)0x7fff001fee49 = t641;
    *(uint64_t*)0x7fff001fee48 = v10179;

    // 0x140f44338: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t642;
    *(uint8_t*)0x7fff001fee76 = t643;
    *(uint8_t*)0x7fff001fee75 = t644;
    *(uint8_t*)0x7fff001fee74 = t645;
    *(uint8_t*)0x7fff001fee73 = t646;
    *(uint8_t*)0x7fff001fee72 = t647;
    *(uint8_t*)0x7fff001fee71 = t648;
    *(uint64_t*)0x7fff001fee70 = v10192;

    // 0x140f44343: mov qword ptr [rsi + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t649;
    *(uint8_t*)0x7fff001fee8e = t650;
    *(uint8_t*)0x7fff001fee8d = t651;
    *(uint8_t*)0x7fff001fee8c = t652;
    *(uint8_t*)0x7fff001fee8b = t653;
    *(uint8_t*)0x7fff001fee8a = t654;
    *(uint8_t*)0x7fff001fee89 = t655;
    *(uint64_t*)0x7fff001fee88 = v10205;

    // 0x140f4434b: mov qword ptr [rsi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t656;
    *(uint8_t*)0x7fff001fee96 = t657;
    *(uint8_t*)0x7fff001fee95 = t658;
    *(uint8_t*)0x7fff001fee94 = t659;
    *(uint8_t*)0x7fff001fee93 = t660;
    *(uint8_t*)0x7fff001fee92 = t661;
    *(uint8_t*)0x7fff001fee91 = t662;
    *(uint64_t*)0x7fff001fee90 = v10218;

    // 0x140f44356: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t663;
    *(uint8_t*)0x7fff001feece = t664;
    *(uint8_t*)0x7fff001feecd = t665;
    *(uint8_t*)0x7fff001feecc = t666;
    *(uint8_t*)0x7fff001feecb = t667;
    *(uint8_t*)0x7fff001feeca = t668;
    *(uint8_t*)0x7fff001feec9 = t669;
    *(uint64_t*)0x7fff001feec8 = v10231;

    // 0x140f4435d: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t670;
    *(uint8_t*)0x7fff001feeee = t671;
    *(uint8_t*)0x7fff001feeed = t672;
    *(uint8_t*)0x7fff001feeec = t673;
    *(uint8_t*)0x7fff001feeeb = t674;
    *(uint8_t*)0x7fff001feeea = t675;
    *(uint8_t*)0x7fff001feee9 = t676;
    *(uint64_t*)0x7fff001feee8 = v9324;

    // 0x140f44364: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t677;
    *(uint8_t*)0x7fff001fef2e = t678;
    *(uint8_t*)0x7fff001fef2d = t679;
    *(uint8_t*)0x7fff001fef2c = t680;
    *(uint8_t*)0x7fff001fef2b = t681;
    *(uint8_t*)0x7fff001fef2a = t682;
    *(uint8_t*)0x7fff001fef29 = t683;
    *(uint64_t*)0x7fff001fef28 = v9879;

    // 0x140f4436b: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t684;
    *(uint8_t*)0x7fff001fef36 = t685;
    *(uint8_t*)0x7fff001fef35 = t686;
    *(uint8_t*)0x7fff001fef34 = t687;
    *(uint8_t*)0x7fff001fef33 = t688;
    *(uint8_t*)0x7fff001fef32 = t689;
    *(uint8_t*)0x7fff001fef31 = t690;
    *(uint64_t*)0x7fff001fef30 = v10071;

    // 0x140f44372: mov qword ptr [rsi + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t691;
    *(uint8_t*)0x7fff001fef3e = t692;
    *(uint8_t*)0x7fff001fef3d = t693;
    *(uint8_t*)0x7fff001fef3c = t694;
    *(uint8_t*)0x7fff001fef3b = t695;
    *(uint8_t*)0x7fff001fef3a = t696;
    *(uint8_t*)0x7fff001fef39 = t697;
    *(uint64_t*)0x7fff001fef38 = v10105;

    // 0x140f44379: mov qword ptr [rsi + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t698;
    *(uint8_t*)0x7fff001fef66 = t699;
    *(uint8_t*)0x7fff001fef65 = t700;
    *(uint8_t*)0x7fff001fef64 = t701;
    *(uint8_t*)0x7fff001fef63 = t702;
    *(uint8_t*)0x7fff001fef62 = t703;
    *(uint8_t*)0x7fff001fef61 = t704;
    *(uint64_t*)0x7fff001fef60 = v10131;

    // 0x140f44398: movzx eax, al
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x140f443c7: mov qword ptr [rsi + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t707;
    *(uint8_t*)0x7fff001fef6e = t708;
    *(uint8_t*)0x7fff001fef6d = t709;
    *(uint8_t*)0x7fff001fef6c = t710;
    *(uint8_t*)0x7fff001fef6b = t711;
    *(uint8_t*)0x7fff001fef6a = t712;
    *(uint8_t*)0x7fff001fef69 = t713;
    *(uint64_t*)0x7fff001fef68 = v10366;

    // 0x140f443e6: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t714;
    *(uint8_t*)0x7fff001fef96 = t715;
    *(uint8_t*)0x7fff001fef95 = t716;
    *(uint8_t*)0x7fff001fef94 = t717;
    *(uint8_t*)0x7fff001fef93 = t718;
    *(uint8_t*)0x7fff001fef92 = t719;
    *(uint8_t*)0x7fff001fef91 = t720;
    *(uint64_t*)0x7fff001fef90 = v10401;

    // 0x140f44405: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t721;
    *(uint8_t*)0x7fff001fef9e = t722;
    *(uint8_t*)0x7fff001fef9d = t723;
    *(uint8_t*)0x7fff001fef9c = t724;
    *(uint8_t*)0x7fff001fef9b = t725;
    *(uint8_t*)0x7fff001fef9a = t726;
    *(uint8_t*)0x7fff001fef99 = t727;
    *(uint64_t*)0x7fff001fef98 = v10436;

    // 0x140f44459: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t728;
    *(uint8_t*)0x7fff001fefb6 = t729;
    *(uint8_t*)0x7fff001fefb5 = t730;
    *(uint8_t*)0x7fff001fefb4 = t731;
    *(uint8_t*)0x7fff001fefb3 = t732;
    *(uint8_t*)0x7fff001fefb2 = t733;
    *(uint8_t*)0x7fff001fefb1 = t734;
    *(uint64_t*)0x7fff001fefb0 = v10540;

    // 0x140f444ae: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10635;

    // 0x140f444d0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10665;

    // 0x140f444ec: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10696;

    // 0x14046871d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x140468722;

    // 0x14046872a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x14046872e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t735;
    *(uint8_t*)0x7fff001feff6 = t736;
    *(uint8_t*)0x7fff001feff5 = t737;
    *(uint8_t*)0x7fff001feff4 = t738;
    *(uint8_t*)0x7fff001feff3 = t739;
    *(uint8_t*)0x7fff001feff2 = t740;
    *(uint8_t*)0x7fff001feff1 = t741;
    *(uint64_t*)0x7fff001feff0 = v10935;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t742;
    *(uint8_t*)0x7fff001fefee = t743;
    *(uint8_t*)0x7fff001fefed = t744;
    *(uint8_t*)0x7fff001fefec = t745;
    *(uint8_t*)0x7fff001fefeb = t746;
    *(uint8_t*)0x7fff001fefea = t747;
    *(uint8_t*)0x7fff001fefe9 = t748;
    *(uint64_t*)0x7fff001fefe8 = v10943;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t749;
    *(uint8_t*)0x7fff001fefe6 = t750;
    *(uint8_t*)0x7fff001fefe5 = t751;
    *(uint8_t*)0x7fff001fefe4 = t752;
    *(uint8_t*)0x7fff001fefe3 = t753;
    *(uint8_t*)0x7fff001fefe2 = t754;
    *(uint8_t*)0x7fff001fefe1 = t755;
    *(uint64_t*)0x7fff001fefe0 = v10975;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v10973;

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
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;
```
