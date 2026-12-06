# Devirtualized pseudocode — chain driver_140411422

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140411422` |
| seed | `0xb94f8159ea98e0cc` |
| insns_emulated | `3782` |
| expected_insns | `1113` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760ee3e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1054 |
| raw mem_writes | 6345 |
| stmts after lifting | 2269 |
| constant-only writes before fold | 1287 |
| constant-only writes after fold  | 1287 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 744 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x14032df24
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760ee40
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3466)
    t2 = (v5626 ^ v5622)
    t3 = (v5628 * v5622)
    t4 = (v5639 >> 0x3c)
    t5 = (v5648 >> 0x20)
    t6 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
    t7 = (v5657 ^ v5635)
    t8 = (v5673 ^ v5671)
    t9 = (v5675 * v5671)
   t10 = (v5686 >> 0x3c)
   t11 = (v5695 >> 0x20)
   t12 = (v5697 >> (zext<64>(extract<7:0>(v5688)) & 0x3f))
   t13 = (v5664 * v5622)
   t14 = (v5704 ^ v5682)
   t15 = (v5715 * v5671)
   t16 = (v5711 ^ v5722)
   t17 = (v5735 ^ v5733)
   t18 = (v5737 * v5733)
   t19 = (v5748 >> 0x3c)
   t20 = (v5757 >> 0x20)
   t21 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
   t22 = (v5773 ^ v5726)
   t23 = (v5766 ^ v5744)
   t24 = (v5782 * v5733)
   t25 = (v5789 ^ v5722)
   t26 = (v5800 ^ v5793)
   t27 = (v5802 | v5775)
   t28 = concat(0x0, ((v5852 == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, (((v5852 == 1) ? 0x1 : 0x0) & 0x1))
   t30 = (v5865 ^ v5863)
   t31 = (v5867 * v5863)
   t32 = (v5878 >> 0x3c)
   t33 = (v5887 >> 0x20)
   t34 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
   t35 = (v5896 ^ v5874)
   t36 = (v5903 * v5863)
   t37 = (v5910 ^ v5722)
   t38 = concat(0x0, ((v5929 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5942)
   t40 = zext<?>(v5945)
   t41 = (v5968 ^ v5966)
   t42 = (v5970 * v5966)
   t43 = (v5981 >> 0x3c)
   t44 = (v5990 >> 0x20)
   t45 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
   t46 = (v5999 ^ v5977)
   t47 = (v6006 * v5966)
   t48 = (v6013 ^ v5722)
   t49 = (v6017 - v5614)
   t50 = (v6024 - v5843)
   t51 = (v6080 + v6032)
   t52 = (v6082 * v5953)
   t53 = (v5843 + v6154)
   t54 = (v6449 + v5614)
   t55 = (v6469 - v6154)
   t56 = (v6485 - v6451)
   t57 = (v6518 + v6510)
   t58 = (v6451 + v3386)
   t59 = (v6544 + v6536)
   t60 = (v6661 - v6679)
   t61 = (v6702 + v6694)
   t62 = (v6616 - v6712)
   t63 = -(v6679)
   t64 = (v6780 | v5830)
   t65 = (v6704 * v6782)
   t66 = (v6764 - v6789)
   t67 = (v6814 - v6789)
   t68 = (v6772 + v6789)
   t69 = (v6866 - v6868)
   t70 = (v6579 | v6793)
   t71 = zext<?>(v6935)
   t72 = (v6943 * v6870)
   t73 = (v6950 + v6868)
   t74 = zext<?>(v6979)
   t75 = zext<?>(v6987)
   t76 = zext<?>(v7020)
   t77 = zext<?>(v7023)
   t78 = zext<?>(v7033)
   t79 = (v7057 >> 0x1c)
   t80 = zext<?>(v7066)
   t81 = zext<?>(v7069)
   t82 = zext<?>(v7077)
   t83 = zext<?>(v7080)
   t84 = concat(0x0, (((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v7149)
   t86 = zext<?>(v7165)
   t87 = zext<?>(v7174)
   t88 = (v7166 << 0x1c)
   t89 = (v7196 >> 0x38)
   t90 = concat(0x0, extract<7:0>(v7198))
   t91 = concat(extract<63:8>(v7070), 0x0)
   t92 = concat(extract<63:8>(v7150), (((~(v7266) & ~(v7270)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7274)
   t94 = zext<?>(v7283)
   t95 = concat(extract<63:8>(v7175), ((v7297 == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, ((((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0) & ((v7297 == 1) ? 0x1 : 0x0)))
   t97 = concat(0x0, (((((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0) & ((v7297 == 1) ? 0x1 : 0x0)) | (((~(v7266) & ~(v7270)) == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, ((((((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0) & ((v7297 == 1) ? 0x1 : 0x0)) | (((~(v7266) & ~(v7270)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7198)))
   t99 = concat(0x0, (extract<7:0>(v7198) - ((((((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0) & ((v7297 == 1) ? 0x1 : 0x0)) | (((~(v7266) & ~(v7270)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7198))))
  t100 = (v7347 & v7189)
  t101 = zext<?>(v7357)
  t102 = (v7358 << 0x38)
  t103 = (v7349 | v7360)
  t104 = (v7374 - v7367)
  t105 = (v7395 * v7376)
  t106 = zext<?>(v7427)
  t107 = (v7446 >> 0x1a)
  t108 = zext<?>(v7473)
  t109 = zext<?>(v7476)
  t110 = concat(0x0, (((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, (((~(v7514) & ~(v7518)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7522)
  t113 = zext<?>(v7533)
  t114 = zext<?>(v7541)
  t115 = zext<?>(v7550)
  t116 = zext<?>(v7559)
  t117 = (v7551 << 0x1a)
  t118 = (v7592 >> 0x34)
  t119 = zext<?>(v7612)
  t120 = concat(0x0, (((~(v7631) & ~(v7635)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7639)
  t122 = concat(0x0, ((v7660 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v7664)
  t124 = zext<?>(v7672)
  t125 = concat(0x0, (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v7736)
  t127 = zext<?>(v7745)
  t128 = concat(0x0, ((v7766 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v7770)
  t130 = zext<?>(v7778)
  t131 = zext<?>(v7786)
  t132 = zext<?>(v7795)
  t133 = zext<?>(v7804)
  t134 = zext<?>(v7813)
  t135 = (v7822 & v7574)
  t136 = (v7814 << 0x34)
  t137 = (v7824 | v7831)
  t138 = (v7838 - v7367)
  t139 = (v7853 + v7367)
  t140 = (v7845 - v7853)
  t141 = (v7865 - v7853)
  t142 = (v7950 * v7958)
  t143 = (v7960 + v7936)
  t144 = -(v7964)
  t145 = -(v7972)
  t146 = (v8167 - v8171)
  t147 = (v8181 + v8173)
  t148 = (v8263 - v8257)
  t149 = (v8271 * v7958)
  t150 = (v8279 + v8257)
  t151 = (v8299 - v8283)
  t152 = -(v8283)
  t153 = (v8427 * v5946)
  t154 = (v8417 - v8435)
  t155 = (v8447 + v8439)
  t156 = (v8469 + v8461)
  t157 = (v8499 + v8435)
  t158 = (v8531 + v8523)
  t159 = (v8533 + v7697)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2050)
  t168 = extract<55:48>(v2050)
  t169 = extract<47:40>(v2050)
  t170 = extract<39:32>(v2050)
  t171 = extract<31:24>(v2050)
  t172 = extract<23:16>(v2050)
  t173 = extract<15:8>(v2050)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2058)
  t182 = extract<55:48>(v2058)
  t183 = extract<47:40>(v2058)
  t184 = extract<39:32>(v2058)
  t185 = extract<31:24>(v2058)
  t186 = extract<23:16>(v2058)
  t187 = extract<15:8>(v2058)
  t188 = extract<63:56>(v2056)
  t189 = extract<55:48>(v2056)
  t190 = extract<47:40>(v2056)
  t191 = extract<39:32>(v2056)
  t192 = extract<31:24>(v2056)
  t193 = extract<23:16>(v2056)
  t194 = extract<15:8>(v2056)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2055)
  t210 = extract<55:48>(v2055)
  t211 = extract<47:40>(v2055)
  t212 = extract<39:32>(v2055)
  t213 = extract<31:24>(v2055)
  t214 = extract<23:16>(v2055)
  t215 = extract<15:8>(v2055)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v2403)
  t224 = extract<55:48>(v2403)
  t225 = extract<47:40>(v2403)
  t226 = extract<39:32>(v2403)
  t227 = extract<31:24>(v2403)
  t228 = extract<23:16>(v2403)
  t229 = extract<15:8>(v2403)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2049)
  t238 = extract<55:48>(v2049)
  t239 = extract<47:40>(v2049)
  t240 = extract<39:32>(v2049)
  t241 = extract<31:24>(v2049)
  t242 = extract<23:16>(v2049)
  t243 = extract<15:8>(v2049)
  t244 = extract<63:56>(v3399)
  t245 = extract<55:48>(v3399)
  t246 = extract<47:40>(v3399)
  t247 = extract<39:32>(v3399)
  t248 = extract<31:24>(v3399)
  t249 = extract<23:16>(v3399)
  t250 = extract<15:8>(v3399)
  t251 = extract<63:56>(v3412)
  t252 = extract<55:48>(v3412)
  t253 = extract<47:40>(v3412)
  t254 = extract<39:32>(v3412)
  t255 = extract<31:24>(v3412)
  t256 = extract<23:16>(v3412)
  t257 = extract<15:8>(v3412)
  t258 = extract<63:56>(v3425)
  t259 = extract<55:48>(v3425)
  t260 = extract<47:40>(v3425)
  t261 = extract<39:32>(v3425)
  t262 = extract<31:24>(v3425)
  t263 = extract<23:16>(v3425)
  t264 = extract<15:8>(v3425)
  t265 = extract<63:56>(v3440)
  t266 = extract<55:48>(v3440)
  t267 = extract<47:40>(v3440)
  t268 = extract<39:32>(v3440)
  t269 = extract<31:24>(v3440)
  t270 = extract<23:16>(v3440)
  t271 = extract<15:8>(v3440)
  t272 = extract<63:56>(v3453)
  t273 = extract<55:48>(v3453)
  t274 = extract<47:40>(v3453)
  t275 = extract<39:32>(v3453)
  t276 = extract<31:24>(v3453)
  t277 = extract<23:16>(v3453)
  t278 = extract<15:8>(v3453)
  t279 = extract<31:0>(v2057)
  t280 = extract<63:56>(v3467)
  t281 = extract<55:48>(v3467)
  t282 = extract<47:40>(v3467)
  t283 = extract<39:32>(v3467)
  t284 = extract<63:56>(v3480)
  t285 = extract<55:48>(v3480)
  t286 = extract<47:40>(v3480)
  t287 = extract<39:32>(v3480)
  t288 = extract<31:24>(v3480)
  t289 = extract<23:16>(v3480)
  t290 = extract<15:8>(v3480)
  t291 = extract<63:56>(v3493)
  t292 = extract<55:48>(v3493)
  t293 = extract<47:40>(v3493)
  t294 = extract<39:32>(v3493)
  t295 = extract<31:24>(v3493)
  t296 = extract<23:16>(v3493)
  t297 = extract<15:8>(v3493)
  t298 = (v5914 - v5921)
  t299 = (((v5852 == 1) ? 0x1 : 0x0) & 0x1)
  t300 = zext<?>(v5941)
  t301 = (extract<31:0>(v5939) & v5942)
  t302 = extract<63:56>(v5946)
  t303 = extract<55:48>(v5946)
  t304 = extract<47:40>(v5946)
  t305 = extract<39:32>(v5946)
  t306 = extract<31:24>(v5945)
  t307 = extract<23:16>(v5945)
  t308 = extract<15:8>(v5945)
  t309 = extract<63:56>(v6558)
  t310 = extract<55:48>(v6558)
  t311 = extract<47:40>(v6558)
  t312 = extract<39:32>(v6558)
  t313 = extract<31:24>(v6558)
  t314 = extract<23:16>(v6558)
  t315 = extract<15:8>(v6558)
  t316 = extract<63:56>(v6782)
  t317 = extract<55:48>(v6782)
  t318 = extract<47:40>(v6782)
  t319 = extract<39:32>(v6782)
  t320 = extract<31:24>(v6782)
  t321 = extract<23:16>(v6782)
  t322 = extract<15:8>(v6782)
  t323 = extract<63:56>(v6917)
  t324 = extract<55:48>(v6917)
  t325 = extract<47:40>(v6917)
  t326 = extract<39:32>(v6917)
  t327 = extract<31:24>(v6917)
  t328 = extract<23:16>(v6917)
  t329 = extract<15:8>(v6917)
  t330 = (0x1 & extract<31:0>(v6917))
  t331 = extract<63:56>(v6954)
  t332 = extract<55:48>(v6954)
  t333 = extract<47:40>(v6954)
  t334 = extract<39:32>(v6954)
  t335 = extract<31:24>(v6954)
  t336 = extract<23:16>(v6954)
  t337 = extract<15:8>(v6954)
  t338 = extract<31:0>(v6977)
  t339 = extract<31:24>(v6977)
  t340 = extract<23:16>(v6977)
  t341 = extract<15:8>(v6977)
  t342 = (v7020 & 0xfffffff)
  t343 = (v6987 & 0xfffffff)
  t344 = extract<31:0>(v7059)
  t345 = (v7066 & 0xfffffff)
  t346 = -(v7033)
  t347 = (v7077 & 0xfffffff)
  t348 = -(extract<31:0>(v7120))
  t349 = (0xfffffff & v7165)
  t350 = (v7174 - v7149)
  t351 = (v7080 + extract<31:0>(v7120))
  t352 = -(v7274)
  t353 = (v7283 & 0xfffffff)
  t354 = (extract<7:0>(v7198) - ((((((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0) & ((v7297 == 1) ? 0x1 : 0x0)) | (((~(v7266) & ~(v7270)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7198)))
  t355 = zext<?>(v7356)
  t356 = extract<63:56>(v7376)
  t357 = extract<55:48>(v7376)
  t358 = extract<47:40>(v7376)
  t359 = extract<39:32>(v7376)
  t360 = extract<31:24>(v7376)
  t361 = extract<23:16>(v7376)
  t362 = extract<15:8>(v7376)
  t363 = extract<63:56>(v7397)
  t364 = extract<55:48>(v7397)
  t365 = extract<47:40>(v7397)
  t366 = extract<39:32>(v7397)
  t367 = extract<31:24>(v7397)
  t368 = extract<23:16>(v7397)
  t369 = extract<15:8>(v7397)
  t370 = (v6987 & 0x3ffffff)
  t371 = extract<31:0>(v7448)
  t372 = -(v7427)
  t373 = (v7473 + extract<31:0>(v7501))
  t374 = (v7522 & 0x3ffffff)
  t375 = (v7522 - v7476)
  t376 = (v7541 - extract<31:0>(v7520))
  t377 = (0x3ffffff & v7550)
  t378 = extract<63:56>(v7574)
  t379 = extract<55:48>(v7574)
  t380 = extract<47:40>(v7574)
  t381 = extract<39:32>(v7574)
  t382 = extract<31:24>(v7574)
  t383 = extract<23:16>(v7574)
  t384 = extract<15:8>(v7574)
  t385 = extract<31:0>(v7594)
  t386 = -(v7533)
  t387 = (extract<31:0>(v7448) + extract<31:0>(v7501))
  t388 = (v7639 & 0x3ffffff)
  t389 = (extract<31:0>(v7662) & extract<31:0>(v7501))
  t390 = (v7664 | extract<31:0>(v7637))
  t391 = (v7559 - v7533)
  t392 = extract<63:56>(v7697)
  t393 = extract<55:48>(v7697)
  t394 = extract<47:40>(v7697)
  t395 = extract<39:32>(v7697)
  t396 = extract<31:24>(v7697)
  t397 = extract<23:16>(v7697)
  t398 = extract<15:8>(v7697)
  t399 = extract<63:56>(v6858)
  t400 = extract<55:48>(v6858)
  t401 = extract<47:40>(v6858)
  t402 = extract<39:32>(v6858)
  t403 = extract<31:24>(v6858)
  t404 = extract<23:16>(v6858)
  t405 = extract<15:8>(v6858)
  t406 = extract<63:56>(v7723)
  t407 = extract<55:48>(v7723)
  t408 = extract<47:40>(v7723)
  t409 = extract<39:32>(v7723)
  t410 = extract<31:24>(v7723)
  t411 = extract<23:16>(v7723)
  t412 = extract<15:8>(v7723)
  t413 = (v7476 + extract<31:0>(v7520))
  t414 = -(v7736)
  t415 = (v7745 & 0x3ffffff)
  t416 = (extract<31:0>(v7768) & extract<31:0>(v7520))
  t417 = (v7770 | extract<31:0>(v7721))
  t418 = (v7778 + v7612)
  t419 = extract<31:0>(v7620)
  t420 = (v7795 + v7672)
  t421 = (v7804 - v7786)
  t422 = extract<63:56>(v7903)
  t423 = extract<55:48>(v7903)
  t424 = extract<47:40>(v7903)
  t425 = extract<39:32>(v7903)
  t426 = extract<31:24>(v7903)
  t427 = extract<23:16>(v7903)
  t428 = extract<15:8>(v7903)
  t429 = extract<63:56>(v8028)
  t430 = extract<55:48>(v8028)
  t431 = extract<47:40>(v8028)
  t432 = extract<39:32>(v8028)
  t433 = extract<31:24>(v8028)
  t434 = extract<23:16>(v8028)
  t435 = extract<15:8>(v8028)
  t436 = extract<63:56>(v8195)
  t437 = extract<55:48>(v8195)
  t438 = extract<47:40>(v8195)
  t439 = extract<39:32>(v8195)
  t440 = extract<31:24>(v8195)
  t441 = extract<23:16>(v8195)
  t442 = extract<15:8>(v8195)
  t443 = extract<63:56>(v8341)
  t444 = extract<55:48>(v8341)
  t445 = extract<47:40>(v8341)
  t446 = extract<39:32>(v8341)
  t447 = extract<31:24>(v8341)
  t448 = extract<23:16>(v8341)
  t449 = extract<15:8>(v8341)
  t450 = extract<7:0>(v8609)
  t451 = (0x2 * extract<7:0>(v8609))
  t452 = (0x3 * extract<7:0>(v8609))
  t453 = (0x4 * extract<7:0>(v8609))
  t454 = (0x5 * extract<7:0>(v8609))
  t455 = (0x6 * extract<7:0>(v8609))
  t456 = (0x7 * extract<7:0>(v8609))
  t457 = (0x8 * extract<7:0>(v8609))
  t458 = (0x9 * extract<7:0>(v8609))
  t459 = (0xa * extract<7:0>(v8609))
  t460 = (0xb * extract<7:0>(v8609))
  t461 = (0xc * extract<7:0>(v8609))
  t462 = (0xd * extract<7:0>(v8609))
  t463 = (0xe * extract<7:0>(v8609))
  t464 = (0xf * extract<7:0>(v8609))
  t465 = (0x10 * extract<7:0>(v8609))
  t466 = (0x11 * extract<7:0>(v8609))
  t467 = (0x12 * extract<7:0>(v8609))
  t468 = (0x13 * extract<7:0>(v8609))
  t469 = (0x14 * extract<7:0>(v8609))
  t470 = (0x15 * extract<7:0>(v8609))
  t471 = (0x16 * extract<7:0>(v8609))
  t472 = (0x17 * extract<7:0>(v8609))
  t473 = (0x18 * extract<7:0>(v8609))
  t474 = (0x19 * extract<7:0>(v8609))
  t475 = (0x1a * extract<7:0>(v8609))
  t476 = (0x1b * extract<7:0>(v8609))
  t477 = (0x1c * extract<7:0>(v8609))
  t478 = (0x1d * extract<7:0>(v8609))
  t479 = (0x1e * extract<7:0>(v8609))
  t480 = (0x1f * extract<7:0>(v8609))
  t481 = (0x20 * extract<7:0>(v8609))
  t482 = (0x21 * extract<7:0>(v8609))
  t483 = (0x22 * extract<7:0>(v8609))
  t484 = (0x23 * extract<7:0>(v8609))
  t485 = (0x24 * extract<7:0>(v8609))
  t486 = (0x25 * extract<7:0>(v8609))
  t487 = (0x26 * extract<7:0>(v8609))
  t488 = (0x27 * extract<7:0>(v8609))
  t489 = (0x28 * extract<7:0>(v8609))
  t490 = (0x29 * extract<7:0>(v8609))
  t491 = (0x2a * extract<7:0>(v8609))
  t492 = (0x2b * extract<7:0>(v8609))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d21a4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142655f84: mov rbp, rsp
    rbp = v2770;

    // 0x142655f95: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142655f9d: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142655fa9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142655ff2: imul r8, rdx
    r8 = v2890;

    // 0x14265603a: mov r11, r12
    r11 = v2973;

    // 0x14265604e: mov r14, rsi
    r14 = v2991;

    // 0x142656051: xor r14, rbx
    r14 = v2993;

    // 0x142656058: mov rcx, r14
    rcx = v3004;

    // 0x14265605f: mov rax, r14
    rax = v3004;

    // 0x142656087: mov rbx, rsi
    rbx = v2991;

    // 0x14265608a: xor rbx, r11
    rbx = v3054;

    // 0x142656091: mov rcx, rbx
    rcx = v3065;

    // 0x142656098: mov rdx, rbx
    rdx = v3065;

    // 0x1426560c3: mov rbx, rsi
    rbx = v2991;

    // 0x1426560cd: xor rbx, rax
    rbx = v3121;

    // 0x1426560d4: mov rcx, rbx
    rcx = v3143;

    // 0x1426560db: mov r14, rbx
    r14 = v3143;

    // 0x142656102: or rcx, r11
    rcx = v3114;

    // 0x142656112: xor rsi, r11
    rsi = v3226;

    // 0x142656119: mov rcx, rsi
    rcx = v3235;

    // 0x142656120: mov r14, rsi
    r14 = v3235;

    // 0x14265615e: imul r10, rcx
    r10 = v3035;

    // 0x142656162: mov r9, rcx
    r9 = v3296;

    // 0x142656172: mov r8, qword ptr [rbp - 0x10]
    r8 = v2949;

    // 0x14265617a: add rdi, rax
    rdi = v3362;

    // 0x14265617d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x142656184: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x14265618e: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x142656196: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x14265619e: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x1426561ac: mov rcx, qword ptr [rdx + 0xa8]
    rcx = v2315;

    // 0x1426561b3: mov rax, qword ptr [rdx + 0xe8]
    rax = v2051;

    // 0x1426561be: mov rax, qword ptr [rdx + 0x100]
    rax = v2055;

    // 0x1426561cc: mov eax, dword ptr [rdx + 0x120]
    rax = t1;

    // 0x1426561d9: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x1426561e4: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x142656211: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2861;

    // 0x142656242: mov r11, qword ptr [rbp - 8]
    r11 = v2846;

    // 0x142656246: imul rax, r11
    rax = v3542;

    // 0x142656261: imul rsi, r9
    rsi = v3569;

    // 0x142656268: mov rdx, r10
    rdx = v3523;

    // 0x142656275: mov r10, r8
    r10 = v3370;

    // 0x142656278: add rdx, rdi
    rdx = v3642;

    // 0x1426562a9: imul r8, r11
    r8 = v3703;

    // 0x1426562c0: mov r11, rsi
    r11 = v3732;

    // 0x142656319: imul rax, r11
    rax = v3774;

    // 0x142656330: imul rdi, r9
    rdi = v3830;

    // 0x142656341: add r8, rsi
    r8 = v3888;

    // 0x142656350: mov r12, qword ptr [rbp - 0x80]
    r12 = v2805;

    // 0x142656354: mov r10, r12
    r10 = v3921;

    // 0x14265635a: mov rbx, r12
    rbx = v3921;

    // 0x14265636b: mov r9, r11
    r9 = v3948;

    // 0x142656379: add r9, r8
    r9 = v3961;

    // 0x142656383: mov rdx, rcx
    rdx = v3973;

    // 0x14265638a: add rdx, r9
    rdx = v3965;

    // 0x1426563aa: add r14, r14
    r14 = v4012;

    // 0x1426563b7: add rdx, rdi
    rdx = v4027;

    // 0x1426563ba: mov rax, rdx
    rax = v4029;

    // 0x1426563bd: sub rdx, r14
    rdx = v4029;

    // 0x1426563d4: mov rbx, r12
    rbx = v3921;

    // 0x14265640b: mov r11, rsi
    r11 = v4003;

    // 0x14265645c: mov rcx, r12
    rcx = v3921;

    // 0x142656462: mov rax, r12
    rax = v3921;

    // 0x142656473: mov r10, r8
    r10 = v4321;

    // 0x142656481: add r10, r13
    r10 = v4334;

    // 0x14265648b: mov rdx, r9
    rdx = v4346;

    // 0x142656492: add rdx, r10
    rdx = v4338;

    // 0x1426564af: mov rdi, rdx
    rdi = v4359;

    // 0x1426564b5: add rdx, rsi
    rdx = v4383;

    // 0x1426564b8: add rdi, rdi
    rdi = v4387;

    // 0x1426564bb: mov r14, rdx
    r14 = v4394;

    // 0x1426564be: sub rdx, rdi
    rdx = v4394;

    // 0x1426564d1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2803;

    // 0x1426564ed: imul rsi, qword ptr [rbp - 8]
    rsi = v4467;

    // 0x1426564f2: mov r15, r14
    r15 = v4422;

    // 0x14265651c: mov rax, r12
    rax = v3921;

    // 0x14265651f: mov r14, r12
    r14 = v3921;

    // 0x142656532: mov r8, rbx
    r8 = v4376;

    // 0x142656589: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2818;

    // 0x14265659d: imul rdi, qword ptr [rbp - 0x28]
    rdi = v4738;

    // 0x1426565ce: add rax, rcx
    rax = v4794;

    // 0x1426565e2: mov r12, qword ptr [rbp - 0x78]
    r12 = v3508;

    // 0x1426565e6: mov rdi, r12
    rdi = v4827;

    // 0x1426565e9: xor rdi, rsi
    rdi = v4825;

    // 0x1426565f0: mov rcx, rdi
    rcx = v4838;

    // 0x1426565f7: mov rax, rdi
    rax = v4838;

    // 0x14265660b: mov r9, r12
    r9 = v4827;

    // 0x14265660e: xor r9, r8
    r9 = v4867;

    // 0x142656615: mov rcx, r9
    rcx = v4878;

    // 0x14265661c: mov rdx, r9
    rdx = v4878;

    // 0x14265664e: mov rdi, r12
    rdi = v4827;

    // 0x142656651: xor rdi, rax
    rdi = v4946;

    // 0x142656658: mov rcx, rdi
    rcx = v4957;

    // 0x14265665f: mov r8, rdi
    r8 = v4957;

    // 0x14265668a: mov r8, r12
    r8 = v4827;

    // 0x14265668d: xor r8, rax
    r8 = v5013;

    // 0x142656694: mov rcx, r8
    rcx = v5024;

    // 0x14265669b: mov r9, r8
    r9 = v5024;

    // 0x1426566ce: mov r8, r12
    r8 = v4827;

    // 0x1426566d1: xor r8, rdi
    r8 = v5096;

    // 0x1426566d8: mov rcx, r8
    rcx = v5107;

    // 0x1426566df: mov r9, r8
    r9 = v5107;

    // 0x14265670a: mov rbx, rcx
    rbx = v5168;

    // 0x14265671b: mov rdi, r14
    rdi = v4539;

    // 0x14265671e: xor rdi, rax
    rdi = v5188;

    // 0x142656725: mov rcx, rdi
    rcx = v5199;

    // 0x14265672c: mov rdx, rdi
    rdx = v5199;

    // 0x142656740: mov r9, r14
    r9 = v4539;

    // 0x142656743: xor r9, r8
    r9 = v5228;

    // 0x14265674a: mov rcx, r9
    rcx = v5239;

    // 0x142656751: mov r10, r9
    r10 = v5239;

    // 0x142656783: mov r8, r14
    r8 = v4539;

    // 0x142656786: xor r8, rdi
    r8 = v5306;

    // 0x14265678d: mov rcx, r8
    rcx = v5317;

    // 0x142656794: mov r9, r8
    r9 = v5317;

    // 0x1426567bc: mov r11, qword ptr [rbp - 8]
    r11 = v2846;

    // 0x1426567d4: sub rdi, rsi
    rdi = v5399;

    // 0x1426567d7: imul rdi, r8
    rdi = v5401;

    // 0x1426567eb: mov r9, r14
    r9 = v4539;

    // 0x1426567ee: xor r9, r8
    r9 = v5422;

    // 0x1426567f5: mov rcx, r9
    rcx = v5433;

    // 0x1426567fc: mov r10, r9
    r10 = v5433;

    // 0x142656825: mov r10, rcx
    r10 = v5504;

    // 0x142656832: xor r14, rax
    r14 = v5508;

    // 0x142656839: mov rcx, r14
    rcx = v5517;

    // 0x142656840: mov r9, r14
    r9 = v5517;

    // 0x14265685f: add rdi, rsi
    rdi = v5409;

    // 0x142656876: add rdx, rdi
    rdx = v5584;

    // 0x142656883: mov r13, qword ptr [rbp - 0x20]
    r13 = v3480;

    // 0x142656887: mov rax, r13
    rax = v5624;

    // 0x14265688a: xor rax, rdi
    rax = t2;

    // 0x14265688d: imul rax, rdi
    rax = t3;

    // 0x142656891: mov rcx, rax
    rcx = v5635;

    // 0x142656894: shr rcx, 0x3c
    rcx = t4;

    // 0x142656898: mov rsi, rax
    rsi = v5635;

    // 0x14265689b: shr rsi, 0x20
    rsi = t5;

    // 0x14265689f: shr rsi, cl
    rsi = t6;

    // 0x1426568a2: xor rsi, rax
    rsi = t7;

    // 0x1426568af: mov r9, r13
    r9 = v5624;

    // 0x1426568b2: xor r9, r8
    r9 = t8;

    // 0x1426568b5: imul r9, r8
    r9 = t9;

    // 0x1426568b9: mov rcx, r9
    rcx = v5682;

    // 0x1426568bc: shr rcx, 0x3c
    rcx = t10;

    // 0x1426568c0: mov rax, r9
    rax = v5682;

    // 0x1426568c3: shr rax, 0x20
    rax = t11;

    // 0x1426568c7: shr rax, cl
    rax = t12;

    // 0x1426568ca: imul rsi, rdi
    rsi = t13;

    // 0x1426568ce: xor rax, r9
    rax = t14;

    // 0x1426568d1: imul rax, r8
    rax = t15;

    // 0x1426568d5: xor rsi, rax
    rsi = t16;

    // 0x1426568e2: mov r8, r13
    r8 = v5624;

    // 0x1426568e5: xor r8, rdi
    r8 = t17;

    // 0x1426568e8: imul r8, rdi
    r8 = t18;

    // 0x1426568ec: mov rcx, r8
    rcx = v5744;

    // 0x1426568ef: shr rcx, 0x3c
    rcx = t19;

    // 0x1426568f3: mov r9, r8
    r9 = v5744;

    // 0x1426568f6: shr r9, 0x20
    r9 = t20;

    // 0x1426568fa: shr r9, cl
    r9 = t21;

    // 0x142656907: xor rcx, rsi
    rcx = t22;

    // 0x14265690a: xor r9, r8
    r9 = t23;

    // 0x14265690d: imul r9, rdi
    r9 = t24;

    // 0x142656911: xor r9, rax
    r9 = t25;

    // 0x14265691e: xor rdi, r9
    rdi = t26;

    // 0x142656921: mov r9, qword ptr [rbp - 0x28]
    r9 = v3732;

    // 0x142656940: imul rsi, r8
    rsi = v5822;

    // 0x142656944: or rdi, rcx
    rdi = t27;

    // 0x142656947: sete bl
    rbx = t28;

    // 0x14265694a: and bl, r9b
    rbx = t29;

    // 0x142656957: mov r8, r13
    r8 = v5624;

    // 0x14265695a: xor r8, rdi
    r8 = t30;

    // 0x14265695d: imul r8, rdi
    r8 = t31;

    // 0x142656961: mov rcx, r8
    rcx = v5874;

    // 0x142656964: shr rcx, 0x3c
    rcx = t32;

    // 0x142656968: mov r9, r8
    r9 = v5874;

    // 0x14265696b: shr r9, 0x20
    r9 = t33;

    // 0x14265696f: shr r9, cl
    r9 = t34;

    // 0x142656972: xor r9, r8
    r9 = t35;

    // 0x142656975: imul r9, rdi
    r9 = t36;

    // 0x142656979: xor r9, rax
    r9 = t37;

    // 0x142656993: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3656;

    // 0x1426569a0: sete dil
    rdi = t38;

    // 0x1426569a4: movzx ecx, bl
    rcx = t39;

    // 0x1426569a7: and edi, ecx
    rdi = t40;

    // 0x1426569a9: mov rbx, rdi
    rbx = v5946;

    // 0x1426569ba: mov r9, r13
    r9 = v5624;

    // 0x1426569bd: xor r9, rdi
    r9 = t41;

    // 0x1426569c0: imul r9, rdi
    r9 = t42;

    // 0x1426569c4: mov rcx, r9
    rcx = v5977;

    // 0x1426569c7: shr rcx, 0x3c
    rcx = t43;

    // 0x1426569cb: mov r8, r9
    r8 = v5977;

    // 0x1426569ce: shr r8, 0x20
    r8 = t44;

    // 0x1426569d2: shr r8, cl
    r8 = t45;

    // 0x1426569d5: xor r8, r9
    r8 = t46;

    // 0x1426569d8: imul r8, rdi
    r8 = t47;

    // 0x1426569dc: xor r8, rax
    r8 = t48;

    // 0x1426569df: sub r8, rdx
    r8 = t49;

    // 0x1426569e2: sub r8, rsi
    r8 = t50;

    // 0x1426569ef: mov r10, r11
    r10 = v5935;

    // 0x1426569f2: xor r10, r9
    r10 = v6040;

    // 0x1426569f9: mov rcx, r10
    rcx = v6051;

    // 0x142656a00: mov rdi, r10
    rdi = v6051;

    // 0x142656a14: add rax, r8
    rax = t51;

    // 0x142656a28: mov r9, r11
    r9 = v5935;

    // 0x142656a2b: mov r14, r11
    r14 = v5935;

    // 0x142656a2e: xor r9, r8
    r9 = v6101;

    // 0x142656a35: mov rcx, r9
    rcx = v6114;

    // 0x142656a3c: mov r11, r9
    r11 = v6114;

    // 0x142656a4d: imul rax, rbx
    rax = t52;

    // 0x142656a70: mov r9, r14
    r9 = v6105;

    // 0x142656a77: xor r9, r8
    r9 = v6183;

    // 0x142656a7e: mov rcx, r9
    rcx = v6205;

    // 0x142656a85: mov r11, r9
    r11 = v6205;

    // 0x142656ab0: mov r11, r14
    r11 = v6105;

    // 0x142656ab3: xor r11, r8
    r11 = v6261;

    // 0x142656aba: mov rcx, r11
    rcx = v6272;

    // 0x142656ac1: mov r14, r11
    r14 = v6272;

    // 0x142656af9: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2991;

    // 0x142656b00: xor r10, r8
    r10 = v6351;

    // 0x142656b07: mov rcx, r10
    rcx = v6362;

    // 0x142656b0e: mov rdi, r10
    rdi = v6362;

    // 0x142656b18: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2949;

    // 0x142656b1f: mov r11, qword ptr [rbp - 0x38]
    r11 = v3333;

    // 0x142656b39: lea rcx, [rsi + rax]
    rcx = t53;

    // 0x142656b3d: add rcx, rdx
    rcx = t54;

    // 0x142656b40: mov r8, rdi
    r8 = v6431;

    // 0x142656b49: sub r8, rax
    r8 = t55;

    // 0x142656b56: sub rax, rcx
    rax = t56;

    // 0x142656b64: sub r8, rax
    r8 = v6477;

    // 0x142656b71: add rdx, r8
    rdx = t57;

    // 0x142656b74: add rcx, qword ptr [rbp - 0xa8]
    rcx = t58;

    // 0x142656b7b: add rcx, rax
    rcx = v6528;

    // 0x142656b88: add rax, rcx
    rax = t59;

    // 0x142656b8f: add rax, rdx
    rax = v6546;

    // 0x142656b99: mov rdi, qword ptr [rbp - 8]
    rdi = v5548;

    // 0x142656b9d: or rdi, qword ptr [rbp - 0xc8]
    rdi = v5381;

    // 0x142656bad: mov r8, qword ptr [rbp - 0x78]
    r8 = v3508;

    // 0x142656bb1: mov rax, r8
    rax = v6603;

    // 0x142656bb7: mov r10, qword ptr [rbp - 0x50]
    r10 = v3399;

    // 0x142656bbb: sub r10, rax
    r10 = v6614;

    // 0x142656bbe: mov r11, qword ptr [rbp - 0x30]
    r11 = v5168;

    // 0x142656bc2: mov rcx, r11
    rcx = v6624;

    // 0x142656bc9: add rax, rcx
    rax = v6628;

    // 0x142656bd9: mov r14, r15
    r14 = v4713;

    // 0x142656bdc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2803;

    // 0x142656be0: sub rsi, rax
    rsi = v6651;

    // 0x142656be6: mov r15, qword ptr [rbp - 0x98]
    r15 = v3453;

    // 0x142656bed: sub r15, rax
    r15 = v6669;

    // 0x142656bf0: imul r15, rdi
    r15 = v6671;

    // 0x142656bf8: sub rsi, r15
    rsi = t60;

    // 0x142656c05: add rdx, rsi
    rdx = t61;

    // 0x142656c08: add rcx, r15
    rcx = v6679;

    // 0x142656c0b: sub r10, rcx
    r10 = t62;

    // 0x142656c0e: mov rcx, r14
    rcx = v6649;

    // 0x142656c17: mov rsi, r8
    rsi = v6603;

    // 0x142656c1a: mov r14, r8
    r14 = v6603;

    // 0x142656c20: sub rsi, rax
    rsi = v6749;

    // 0x142656c23: sub rsi, r15
    rsi = t63;

    // 0x142656c26: add r15, rax
    r15 = v6679;

    // 0x142656c29: mov rax, qword ptr [rbp - 0x28]
    rax = v5946;

    // 0x142656c2d: or rax, qword ptr [rbp - 0x18]
    rax = t64;

    // 0x142656c31: imul rdx, rax
    rdx = t65;

    // 0x142656c35: mov r8, rax
    r8 = v6782;

    // 0x142656c3c: sub rsi, rdx
    rsi = t66;

    // 0x142656c3f: mov rax, r10
    rax = v6720;

    // 0x142656c42: sub rax, rdx
    rax = t67;

    // 0x142656c45: add r15, rdx
    r15 = t68;

    // 0x142656c4c: sub rax, rsi
    rax = v6816;

    // 0x142656c4f: add r15, rsi
    r15 = v6824;

    // 0x142656c52: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6402;

    // 0x142656c5a: add r15, rax
    r15 = v6844;

    // 0x142656c5d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3412;

    // 0x142656c61: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3480;

    // 0x142656c65: sub rdx, rsi
    rdx = t69;

    // 0x142656c72: mov rax, qword ptr [rbp - 0x68]
    rax = v2919;

    // 0x142656c78: or rdi, r8
    rdi = t70;

    // 0x142656c7b: or rdi, r11
    rdi = v6910;

    // 0x142656c82: and eax, edi
    rax = t71;

    // 0x142656c84: or eax, ecx
    rax = t71;

    // 0x142656c86: imul rax, rdx
    rax = t72;

    // 0x142656c8a: add rax, rsi
    rax = t73;

    // 0x142656c91: mov r12, r14
    r12 = v6747;

    // 0x142656c97: mov r10, qword ptr [rbp - 0x90]
    r10 = v3425;

    // 0x142656c9e: or eax, r10d
    rax = t74;

    // 0x142656ca1: lea esi, [r14 + r10]
    rsi = t75;

    // 0x142656ca8: mov r9d, esi
    r9 = t75;

    // 0x142656cb7: mov ecx, r10d
    rcx = t76;

    // 0x142656cba: and ecx, edi
    rcx = t77;

    // 0x142656cbc: mov edx, esi
    rdx = t75;

    // 0x142656cbe: and edx, edi
    rdx = t78;

    // 0x142656cc3: mov r13, r14
    r13 = v6747;

    // 0x142656cca: mov r11, r10
    r11 = v6977;

    // 0x142656ccd: shr r11, 0x1c
    r11 = t79;

    // 0x142656cd1: mov r8d, r11d
    r8 = t80;

    // 0x142656cd4: and r8d, edi
    r8 = t81;

    // 0x142656cd7: lea eax, [r11 + r13]
    rax = t82;

    // 0x142656cdb: or r11d, r13d
    r11 = t83;

    // 0x142656ceb: seta r14b
    r14 = t84;

    // 0x142656cf9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3900;

    // 0x142656d00: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4806;

    // 0x142656d0b: add eax, ebx
    rax = t82;

    // 0x142656d0d: mov ecx, eax
    rcx = t82;

    // 0x142656d0f: and ecx, edi
    rcx = t85;

    // 0x142656d14: sub eax, r14d
    rax = t86;

    // 0x142656d17: and edi, eax
    rdi = t87;

    // 0x142656d19: shl rax, 0x1c
    rax = t88;

    // 0x142656d1d: or r9, rax
    r9 = v7182;

    // 0x142656d20: mov rdx, r10
    rdx = v6977;

    // 0x142656d23: shr rdx, 0x38
    rdx = t89;

    // 0x142656d27: mov rax, r12
    rax = v6973;

    // 0x142656d30: or sil, dl
    rsi = t90;

    // 0x142656d36: seta r8b
    r8 = t91;

    // 0x142656d50: seta cl
    rcx = t92;

    // 0x142656d53: add r11d, r14d
    r11 = t93;

    // 0x142656d56: neg r11d
    r11 = t94;

    // 0x142656d60: sete dil
    rdi = t95;

    // 0x142656d64: add al, dl
    rax = t90;

    // 0x142656d66: add al, bl
    rax = t90;

    // 0x142656d68: and r14b, dil
    r14 = t96;

    // 0x142656d6b: or r14b, cl
    r14 = t97;

    // 0x142656d6e: add r14b, sil
    r14 = t98;

    // 0x142656d71: sub al, r14b
    rax = t99;

    // 0x142656d7e: and rdi, r9
    rdi = t100;

    // 0x142656d81: movzx eax, al
    rax = t101;

    // 0x142656d84: shl rax, 0x38
    rax = t102;

    // 0x142656d88: or rdi, rax
    rdi = t103;

    // 0x142656d8b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3440;

    // 0x142656d8f: sub rcx, rdi
    rcx = t104;

    // 0x142656d96: mov rax, qword ptr [rbp - 0x10]
    rax = v6917;

    // 0x142656d9a: imul rax, rcx
    rax = t105;

    // 0x142656da7: mov r8, r12
    r8 = v6973;

    // 0x142656daf: mov r11d, dword ptr [rbp - 0x58]
    r11 = t75;

    // 0x142656db3: and r11d, ebx
    r11 = t106;

    // 0x142656db6: mov r10, qword ptr [rbp - 0x20]
    r10 = v6999;

    // 0x142656dbd: mov r12, qword ptr [rbp - 0x90]
    r12 = v3425;

    // 0x142656dc4: mov r14, r12
    r14 = v7444;

    // 0x142656dc7: shr r14, 0x1a
    r14 = t107;

    // 0x142656dcb: mov r9, r8
    r9 = v7414;

    // 0x142656dd7: lea esi, [r9 + r14]
    rsi = t108;

    // 0x142656ddb: or r9d, r14d
    r9 = t109;

    // 0x142656de3: mov r13d, r11d
    r13 = t106;

    // 0x142656de6: seta al
    rax = t110;

    // 0x142656dec: mov rdx, r10
    rdx = v7437;

    // 0x142656df2: seta r11b
    r11 = t111;

    // 0x142656df6: add esi, eax
    rsi = t112;

    // 0x142656df8: mov r13d, esi
    r13 = t112;

    // 0x142656dfb: and r13d, ebx
    r13 = t113;

    // 0x142656dfe: sub esi, r9d
    rsi = t114;

    // 0x142656e01: sub esi, r11d
    rsi = t115;

    // 0x142656e04: and ebx, esi
    rbx = t116;

    // 0x142656e06: shl rsi, 0x1a
    rsi = t117;

    // 0x142656e0a: or rdx, rsi
    rdx = v7567;

    // 0x142656e11: mov rsi, r12
    rsi = v7444;

    // 0x142656e14: shr rsi, 0x34
    rsi = t118;

    // 0x142656e18: mov r12, r8
    r12 = v7414;

    // 0x142656e22: or edx, esi
    rdx = t119;

    // 0x142656e24: mov r8, rsi
    r8 = v7594;

    // 0x142656e2c: seta sil
    rsi = t120;

    // 0x142656e30: add r14d, eax
    r14 = t121;

    // 0x142656e3c: sete cl
    rcx = t122;

    // 0x142656e3f: and ecx, eax
    rcx = t123;

    // 0x142656e41: or ecx, esi
    rcx = t124;

    // 0x142656e48: mov r10, qword ptr [rbp - 0x88]
    r10 = v2673;

    // 0x142656e4f: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6558;

    // 0x142656e5d: seta al
    rax = t125;

    // 0x142656e60: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6954;

    // 0x142656e68: add r9d, r11d
    r9 = t126;

    // 0x142656e6b: neg r9d
    r9 = t127;

    // 0x142656e77: sete sil
    rsi = t128;

    // 0x142656e7b: and esi, r11d
    rsi = t129;

    // 0x142656e7e: or esi, eax
    rsi = t130;

    // 0x142656e80: add esi, edx
    rsi = t131;

    // 0x142656e82: add r12d, r8d
    r12 = t132;

    // 0x142656e85: add r12d, ecx
    r12 = t133;

    // 0x142656e88: sub r12d, esi
    r12 = t134;

    // 0x142656e95: and rax, qword ptr [rbp - 0x20]
    rax = t135;

    // 0x142656e99: shl r12, 0x34
    r12 = t136;

    // 0x142656e9d: or rax, r12
    rax = t137;

    // 0x142656ea0: sub rax, rdi
    rax = t138;

    // 0x142656ea3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7397;

    // 0x142656ea7: lea rcx, [rsi + rdi]
    rcx = t139;

    // 0x142656eab: sub rax, rsi
    rax = t140;

    // 0x142656eae: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7376;

    // 0x142656eb2: sub rdx, rsi
    rdx = t141;

    // 0x142656eb5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6393;

    // 0x142656ec0: add rcx, rax
    rcx = v7855;

    // 0x142656ec3: sub rdx, rax
    rdx = v7867;

    // 0x142656ec6: mov r15, qword ptr [rbp - 0x38]
    r15 = v6402;

    // 0x142656ece: add rdx, rcx
    rdx = v7881;

    // 0x142656ed8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2805;

    // 0x142656edc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4276;

    // 0x142656ee3: sub rdx, rcx
    rdx = v7924;

    // 0x142656ee6: mov r14, qword ptr [rbp - 8]
    r14 = v6579;

    // 0x142656eea: imul rdx, r14
    rdx = v7926;

    // 0x142656eee: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4693;

    // 0x142656ef5: sub rsi, rcx
    rsi = v7940;

    // 0x142656efb: mov r12, qword ptr [rbp - 0x50]
    r12 = v6782;

    // 0x142656eff: imul rsi, r12
    rsi = t142;

    // 0x142656f03: add rsi, rdx
    rsi = t143;

    // 0x142656f06: mov rdx, rsi
    rdx = v7964;

    // 0x142656f17: add rcx, rsi
    rcx = v7964;

    // 0x142656f1a: sub rax, rsi
    rax = t144;

    // 0x142656f1d: neg rdx
    rdx = t145;

    // 0x142656f24: add rcx, rdx
    rcx = v7980;

    // 0x142656f27: sub rax, rdx
    rax = v7988;

    // 0x142656f2e: add rax, rcx
    rax = v8008;

    // 0x142656f42: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2991;

    // 0x142656f49: mov rsi, r8
    rsi = v8049;

    // 0x142656f4c: xor rsi, rax
    rsi = v8047;

    // 0x142656f53: mov rcx, rsi
    rcx = v8060;

    // 0x142656f5a: mov rdx, rsi
    rdx = v8060;

    // 0x142656f71: xor r8, rsi
    r8 = v8096;

    // 0x142656f78: mov rcx, r8
    rcx = v8105;

    // 0x142656f7f: mov rdi, r8
    rdi = v8105;

    // 0x142656fb2: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3453;

    // 0x142656fb9: sub rcx, rdx
    rcx = t146;

    // 0x142656fc6: add rax, rcx
    rax = t147;

    // 0x142656fcd: add rax, rdx
    rax = v8171;

    // 0x142656fd7: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3493;

    // 0x142656fde: mov r9, qword ptr [rbp - 0x40]
    r9 = v6105;

    // 0x142656fe2: sub rdi, r9
    rdi = v8214;

    // 0x142656fef: mov r8, qword ptr [rbp - 0x30]
    r8 = v5168;

    // 0x142657001: add rcx, rdx
    rcx = v8234;

    // 0x142657004: mov rax, r14
    rax = v7934;

    // 0x142657007: imul rcx, r14
    rcx = v8236;

    // 0x14265700b: or rax, r8
    rax = v8244;

    // 0x14265700e: imul rax, rdi
    rax = v8218;

    // 0x142657012: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3467;

    // 0x142657019: sub rsi, r9
    rsi = v8261;

    // 0x14265701c: sub rsi, rax
    rsi = t148;

    // 0x14265701f: imul rsi, r12
    rsi = t149;

    // 0x142657023: add rsi, rax
    rsi = t150;

    // 0x142657026: add r9, rsi
    r9 = v8283;

    // 0x142657029: mov rax, rdi
    rax = v8218;

    // 0x14265702c: sub rax, rsi
    rax = t151;

    // 0x14265702f: neg rsi
    rsi = t152;

    // 0x142657036: add r9, rsi
    r9 = v8291;

    // 0x142657039: sub rax, rsi
    rax = v8301;

    // 0x142657040: add rax, r9
    rax = v8321;

    // 0x142657084: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8405;

    // 0x142657099: imul rdi, qword ptr [rbp - 0x28]
    rdi = t153;

    // 0x14265709e: sub rdx, rdi
    rdx = t154;

    // 0x1426570ab: add r8, rdx
    r8 = t155;

    // 0x1426570b2: sub rdx, r8
    rdx = v8439;

    // 0x1426570bf: add r9, rdx
    r9 = t156;

    // 0x1426570c6: add rax, qword ptr [rbp - 0x70]
    rax = v2803;

    // 0x1426570d0: add rax, rdi
    rax = t157;

    // 0x1426570d3: add rax, r8
    rax = v8507;

    // 0x1426570d6: add rax, r9
    rax = v8515;

    // 0x1426570e3: add rcx, rax
    rcx = t158;

    // 0x1426570e6: add rcx, rbx
    rcx = t159;

    // 0x1426570e9: mov r12, r10
    r12 = v7695;

    // 0x1426570f3: pop rbp
    rbp = v2057;

    // 0x140462cfe: mov rsp, r12
    rsp = v8549;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6858;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7723;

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
    r9 = v7903;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8028;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8195;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8341;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140462d0e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee77 = t167;
    *(uint8_t*)0x7fff001fee76 = t168;
    *(uint8_t*)0x7fff001fee75 = t169;
    *(uint8_t*)0x7fff001fee74 = t170;
    *(uint8_t*)0x7fff001fee73 = t171;
    *(uint8_t*)0x7fff001fee72 = t172;
    *(uint8_t*)0x7fff001fee71 = t173;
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
    *(uint8_t*)0x7fff001fee97 = t174;
    *(uint8_t*)0x7fff001fee96 = t175;
    *(uint8_t*)0x7fff001fee95 = t176;
    *(uint8_t*)0x7fff001fee94 = t177;
    *(uint8_t*)0x7fff001fee93 = t178;
    *(uint8_t*)0x7fff001fee92 = t179;
    *(uint8_t*)0x7fff001fee91 = t180;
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
    *(uint8_t*)0x7fff001feecf = t181;
    *(uint8_t*)0x7fff001feece = t182;
    *(uint8_t*)0x7fff001feecd = t183;
    *(uint8_t*)0x7fff001feecc = t184;
    *(uint8_t*)0x7fff001feecb = t185;
    *(uint8_t*)0x7fff001feeca = t186;
    *(uint8_t*)0x7fff001feec9 = t187;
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
    *(uint8_t*)0x7fff001fee27 = t188;
    *(uint8_t*)0x7fff001fee26 = t189;
    *(uint8_t*)0x7fff001fee25 = t190;
    *(uint8_t*)0x7fff001fee24 = t191;
    *(uint8_t*)0x7fff001fee23 = t192;
    *(uint8_t*)0x7fff001fee22 = t193;
    *(uint8_t*)0x7fff001fee21 = t194;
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
    *(uint8_t*)0x7fff001fef2f = t195;
    *(uint8_t*)0x7fff001fef2e = t196;
    *(uint8_t*)0x7fff001fef2d = t197;
    *(uint8_t*)0x7fff001fef2c = t198;
    *(uint8_t*)0x7fff001fef2b = t199;
    *(uint8_t*)0x7fff001fef2a = t200;
    *(uint8_t*)0x7fff001fef29 = t201;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t202;
    *(uint8_t*)0x7fff001fef3e = t203;
    *(uint8_t*)0x7fff001fef3d = t204;
    *(uint8_t*)0x7fff001fef3c = t205;
    *(uint8_t*)0x7fff001fef3b = t206;
    *(uint8_t*)0x7fff001fef3a = t207;
    *(uint8_t*)0x7fff001fef39 = t208;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t209;
    *(uint8_t*)0x7fff001fef46 = t210;
    *(uint8_t*)0x7fff001fef45 = t211;
    *(uint8_t*)0x7fff001fef44 = t212;
    *(uint8_t*)0x7fff001fef43 = t213;
    *(uint8_t*)0x7fff001fef42 = t214;
    *(uint8_t*)0x7fff001fef41 = t215;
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
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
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
    *(uint8_t*)0x7fff001fef97 = t223;
    *(uint8_t*)0x7fff001fef96 = t224;
    *(uint8_t*)0x7fff001fef95 = t225;
    *(uint8_t*)0x7fff001fef94 = t226;
    *(uint8_t*)0x7fff001fef93 = t227;
    *(uint8_t*)0x7fff001fef92 = t228;
    *(uint8_t*)0x7fff001fef91 = t229;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t230;
    *(uint8_t*)0x7fff001fef9e = t231;
    *(uint8_t*)0x7fff001fef9d = t232;
    *(uint8_t*)0x7fff001fef9c = t233;
    *(uint8_t*)0x7fff001fef9b = t234;
    *(uint8_t*)0x7fff001fef9a = t235;
    *(uint8_t*)0x7fff001fef99 = t236;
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
    *(uint8_t*)0x7fff001fefb7 = t237;
    *(uint8_t*)0x7fff001fefb6 = t238;
    *(uint8_t*)0x7fff001fefb5 = t239;
    *(uint8_t*)0x7fff001fefb4 = t240;
    *(uint8_t*)0x7fff001fefb3 = t241;
    *(uint8_t*)0x7fff001fefb2 = t242;
    *(uint8_t*)0x7fff001fefb1 = t243;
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

    // 0x140411439: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d21b5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d21c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142655f83: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142655f8e: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142655fa5: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x142655fca: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3c76d9d17ce92dd8;

    // 0x142655fd0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2846;

    // 0x142655fde: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2861;

    // 0x142656002: cmp r13, rax
    *(bytes<0>*)<sym> = 0xded20c9235e272fb;

    // 0x142656009: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2919;

    // 0x142656019: cmp r13, rax
    *(bytes<0>*)<sym> = 0xded20c9235e272fc;

    // 0x14265601f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2949;

    // 0x1426560c6: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2991;

    // 0x1426560ef: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3101;

    // 0x14265613e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656168: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2803;

    // 0x142656187: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x45;
    *(uint8_t*)0x7fff001fed8e = 0xb2;
    *(uint8_t*)0x7fff001fed8d = 0x86;
    *(uint8_t*)0x7fff001fed8c = 0xe2;
    *(uint8_t*)0x7fff001fed8b = 0x5b;
    *(uint8_t*)0x7fff001fed8a = 0xe9;
    *(uint8_t*)0x7fff001fed89 = 0x6f;
    *(uint64_t*)0x7fff001fed88 = v3386;

    // 0x142656192: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t244;
    *(uint8_t*)0x7fff001fede6 = t245;
    *(uint8_t*)0x7fff001fede5 = t246;
    *(uint8_t*)0x7fff001fede4 = t247;
    *(uint8_t*)0x7fff001fede3 = t248;
    *(uint8_t*)0x7fff001fede2 = t249;
    *(uint8_t*)0x7fff001fede1 = t250;
    *(uint64_t*)0x7fff001fede0 = v3399;

    // 0x14265619a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t251;
    *(uint8_t*)0x7fff001fedde = t252;
    *(uint8_t*)0x7fff001feddd = t253;
    *(uint8_t*)0x7fff001feddc = t254;
    *(uint8_t*)0x7fff001feddb = t255;
    *(uint8_t*)0x7fff001fedda = t256;
    *(uint8_t*)0x7fff001fedd9 = t257;
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x1426561a5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t258;
    *(uint8_t*)0x7fff001feda6 = t259;
    *(uint8_t*)0x7fff001feda5 = t260;
    *(uint8_t*)0x7fff001feda4 = t261;
    *(uint8_t*)0x7fff001feda3 = t262;
    *(uint8_t*)0x7fff001feda2 = t263;
    *(uint8_t*)0x7fff001feda1 = t264;
    *(uint64_t*)0x7fff001feda0 = v3425;

    // 0x1426561ba: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t265;
    *(uint8_t*)0x7fff001fedd6 = t266;
    *(uint8_t*)0x7fff001fedd5 = t267;
    *(uint8_t*)0x7fff001fedd4 = t268;
    *(uint8_t*)0x7fff001fedd3 = t269;
    *(uint8_t*)0x7fff001fedd2 = t270;
    *(uint8_t*)0x7fff001fedd1 = t271;
    *(uint64_t*)0x7fff001fedd0 = v3440;

    // 0x1426561c5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t272;
    *(uint8_t*)0x7fff001fed9e = t273;
    *(uint8_t*)0x7fff001fed9d = t274;
    *(uint8_t*)0x7fff001fed9c = t275;
    *(uint8_t*)0x7fff001fed9b = t276;
    *(uint8_t*)0x7fff001fed9a = t277;
    *(uint8_t*)0x7fff001fed99 = t278;
    *(uint64_t*)0x7fff001fed98 = v3453;

    // 0x1426561cc: mov eax, dword ptr [rdx + 0x120]
    *(bytes<0>*)<sym> = t279;

    // 0x1426561d2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t280;
    *(uint8_t*)0x7fff001fed3e = t281;
    *(uint8_t*)0x7fff001fed3d = t282;
    *(uint8_t*)0x7fff001fed3c = t283;
    *(uint8_t*)0x7fff001fed3b = t220;
    *(uint8_t*)0x7fff001fed3a = t221;
    *(uint8_t*)0x7fff001fed39 = t222;
    *(uint64_t*)0x7fff001fed38 = v3467;

    // 0x1426561e0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t284;
    *(uint8_t*)0x7fff001fee16 = t285;
    *(uint8_t*)0x7fff001fee15 = t286;
    *(uint8_t*)0x7fff001fee14 = t287;
    *(uint8_t*)0x7fff001fee13 = t288;
    *(uint8_t*)0x7fff001fee12 = t289;
    *(uint8_t*)0x7fff001fee11 = t290;
    *(uint64_t*)0x7fff001fee10 = v3480;

    // 0x1426561eb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t291;
    *(uint8_t*)0x7fff001fed46 = t292;
    *(uint8_t*)0x7fff001fed45 = t293;
    *(uint8_t*)0x7fff001fed44 = t294;
    *(uint8_t*)0x7fff001fed43 = t295;
    *(uint8_t*)0x7fff001fed42 = t296;
    *(uint8_t*)0x7fff001fed41 = t297;
    *(uint64_t*)0x7fff001fed40 = v3493;

    // 0x142656200: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3508;

    // 0x14265625d: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3333;

    // 0x14265627b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3656;

    // 0x1426562b9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3ac9319512586b4;

    // 0x1426562c3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3732;

    // 0x1426562f4: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xaa;
    *(uint8_t*)0x7fff001fed86 = 0x85;
    *(uint8_t*)0x7fff001fed85 = 0x53;
    *(uint8_t*)0x7fff001fed84 = 0x6a;
    *(uint8_t*)0x7fff001fed83 = 0x94;
    *(uint8_t*)0x7fff001fed82 = 0x4a;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x142656344: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0x94;
    *(uint8_t*)0x7fff001fed55 = 0x30;
    *(uint8_t*)0x7fff001fed54 = 0x51;
    *(uint8_t*)0x7fff001fed53 = 0xbf;
    *(uint8_t*)0x7fff001fed52 = 0x45;
    *(uint8_t*)0x7fff001fed51 = 0xcd;
    *(uint64_t*)0x7fff001fed50 = v3900;

    // 0x1426563fa: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4116;

    // 0x142656414: cmp r8, r9
    *(bytes<0>*)<sym> = v3961;

    // 0x14265641a: cmp rsi, r9
    *(bytes<0>*)<sym> = v4003;

    // 0x142656433: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265643c: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656450: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xd7;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x15;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0xb5;
    *(uint64_t*)0x7fff001fed48 = v4276;

    // 0x1426564d8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4438;

    // 0x1426564fc: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265653b: cmp r13, r10
    *(bytes<0>*)<sym> = v4334;

    // 0x142656541: cmp rbx, r10
    *(bytes<0>*)<sym> = v4376;

    // 0x14265655d: cmp r15d, 0xd3b06cf
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656578: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x95;
    *(uint8_t*)0x7fff001fed5e = 0x37;
    *(uint8_t*)0x7fff001fed5d = 0x66;
    *(uint8_t*)0x7fff001fed5c = 0x91;
    *(uint8_t*)0x7fff001fed5b = 0xa7;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xd9;
    *(uint64_t*)0x7fff001fed58 = v4693;

    // 0x1426565d1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x95;
    *(uint8_t*)0x7fff001fed66 = 0x37;
    *(uint8_t*)0x7fff001fed65 = 0x66;
    *(uint8_t*)0x7fff001fed64 = 0x91;
    *(uint8_t*)0x7fff001fed63 = 0xa7;
    *(uint8_t*)0x7fff001fed62 = 0x60;
    *(uint8_t*)0x7fff001fed61 = 0xd9;
    *(uint64_t*)0x7fff001fed60 = v4806;

    // 0x1426566fd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x92705ffeda1a798a;

    // 0x14265670d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5168;

    // 0x1426567c3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5381;

    // 0x14265681f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7db1f97bda7dedde;

    // 0x142656851: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5548;

    // 0x14265693c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5830;

    // 0x142656986: cmp r9, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x1426569a4: movzx ecx, bl
    *(bytes<0>*)<sym> = t299;
    *(bytes<0>*)<sym> = t300;

    // 0x1426569a7: and edi, ecx
    *(bytes<0>*)<sym> = t301;

    // 0x1426569ac: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t302;
    *(uint8_t*)0x7fff001fee0e = t303;
    *(uint8_t*)0x7fff001fee0d = t304;
    *(uint8_t*)0x7fff001fee0c = t305;
    *(uint8_t*)0x7fff001fee0b = t306;
    *(uint8_t*)0x7fff001fee0a = t307;
    *(uint8_t*)0x7fff001fee09 = t308;
    *(uint64_t*)0x7fff001fee08 = v5946;

    // 0x142656a73: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6105;

    // 0x142656b26: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6402;

    // 0x142656b35: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xe2;
    *(uint8_t*)0x7fff001fedee = 0x6;
    *(uint8_t*)0x7fff001feded = 0xa4;
    *(uint8_t*)0x7fff001fedec = 0xf0;
    *(uint8_t*)0x7fff001fedeb = 0x48;
    *(uint8_t*)0x7fff001fedea = 0x8d;
    *(uint8_t*)0x7fff001fede9 = 0x34;
    *(uint64_t*)0x7fff001fede8 = v6431;

    // 0x142656b5d: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6393;

    // 0x142656b92: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t309;
    *(uint8_t*)0x7fff001fed76 = t310;
    *(uint8_t*)0x7fff001fed75 = t311;
    *(uint8_t*)0x7fff001fed74 = t312;
    *(uint8_t*)0x7fff001fed73 = t313;
    *(uint8_t*)0x7fff001fed72 = t314;
    *(uint8_t*)0x7fff001fed71 = t315;
    *(uint64_t*)0x7fff001fed70 = v6558;

    // 0x142656bf4: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6579;

    // 0x142656c38: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t316;
    *(uint8_t*)0x7fff001fede6 = t317;
    *(uint8_t*)0x7fff001fede5 = t318;
    *(uint8_t*)0x7fff001fede4 = t319;
    *(uint8_t*)0x7fff001fede3 = t320;
    *(uint8_t*)0x7fff001fede2 = t321;
    *(uint8_t*)0x7fff001fede1 = t322;
    *(uint64_t*)0x7fff001fede0 = v6782;

    // 0x142656c7e: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
    *(uint64_t*)0x7fff001fee20 = v6917;

    // 0x142656c82: and eax, edi
    *(bytes<0>*)<sym> = t330;

    // 0x142656c8d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t331;
    *(uint8_t*)0x7fff001fedce = t332;
    *(uint8_t*)0x7fff001fedcd = t333;
    *(uint8_t*)0x7fff001fedcc = t334;
    *(uint8_t*)0x7fff001fedcb = t335;
    *(uint8_t*)0x7fff001fedca = t336;
    *(uint8_t*)0x7fff001fedc9 = t337;
    *(uint64_t*)0x7fff001fedc8 = v6954;

    // 0x142656c9e: or eax, r10d
    *(bytes<0>*)<sym> = t338;

    // 0x142656ca1: lea esi, [r14 + r10]
    *(bytes<0>*)<sym> = t338;

    // 0x142656ca5: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint32_t*)0x7fff001fedd8 = v6987;

    // 0x142656cae: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6999;

    // 0x142656cb7: mov ecx, r10d
    *(bytes<0>*)<sym> = t338;

    // 0x142656cba: and ecx, edi
    *(bytes<0>*)<sym> = t342;

    // 0x142656cbe: and edx, edi
    *(bytes<0>*)<sym> = t343;

    // 0x142656cd1: mov r8d, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x142656cd4: and r8d, edi
    *(bytes<0>*)<sym> = t345;

    // 0x142656cd7: lea eax, [r11 + r13]
    *(bytes<0>*)<sym> = t344;

    // 0x142656cdb: or r11d, r13d
    *(bytes<0>*)<sym> = t344;

    // 0x142656ce0: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656ce8: cmp r9d, edx
    *(bytes<0>*)<sym> = t346;

    // 0x142656d07: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v7126;

    // 0x142656d0f: and ecx, edi
    *(bytes<0>*)<sym> = t347;

    // 0x142656d14: sub eax, r14d
    *(bytes<0>*)<sym> = t348;

    // 0x142656d17: and edi, eax
    *(bytes<0>*)<sym> = t349;

    // 0x142656d33: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656d3d: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656d4e: cmp edi, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x142656d53: add r11d, r14d
    *(bytes<0>*)<sym> = t351;

    // 0x142656d56: neg r11d
    *(bytes<0>*)<sym> = t352;

    // 0x142656d59: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t353;

    // 0x142656d81: movzx eax, al
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x142656d92: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t356;
    *(uint8_t*)0x7fff001fedd6 = t357;
    *(uint8_t*)0x7fff001fedd5 = t358;
    *(uint8_t*)0x7fff001fedd4 = t359;
    *(uint8_t*)0x7fff001fedd3 = t360;
    *(uint8_t*)0x7fff001fedd2 = t361;
    *(uint8_t*)0x7fff001fedd1 = t362;
    *(uint64_t*)0x7fff001fedd0 = v7376;

    // 0x142656d9e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v7397;

    // 0x142656db3: and r11d, ebx
    *(bytes<0>*)<sym> = t370;

    // 0x142656dd7: lea esi, [r9 + r14]
    *(bytes<0>*)<sym> = t371;

    // 0x142656ddb: or r9d, r14d
    *(bytes<0>*)<sym> = t371;

    // 0x142656de0: cmp edx, r11d
    *(bytes<0>*)<sym> = t372;

    // 0x142656def: cmp edx, r13d
    *(bytes<0>*)<sym> = t372;

    // 0x142656df6: add esi, eax
    *(bytes<0>*)<sym> = t373;

    // 0x142656dfb: and r13d, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x142656dfe: sub esi, r9d
    *(bytes<0>*)<sym> = t375;

    // 0x142656e01: sub esi, r11d
    *(bytes<0>*)<sym> = t376;

    // 0x142656e04: and ebx, esi
    *(bytes<0>*)<sym> = t377;

    // 0x142656e0d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t378;
    *(uint8_t*)0x7fff001fee16 = t379;
    *(uint8_t*)0x7fff001fee15 = t380;
    *(uint8_t*)0x7fff001fee14 = t381;
    *(uint8_t*)0x7fff001fee13 = t382;
    *(uint8_t*)0x7fff001fee12 = t383;
    *(uint8_t*)0x7fff001fee11 = t384;
    *(uint64_t*)0x7fff001fee10 = v7574;

    // 0x142656e22: or edx, esi
    *(bytes<0>*)<sym> = t385;

    // 0x142656e29: cmp ecx, r13d
    *(bytes<0>*)<sym> = t386;

    // 0x142656e30: add r14d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x142656e35: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t388;

    // 0x142656e3f: and ecx, eax
    *(bytes<0>*)<sym> = t389;

    // 0x142656e41: or ecx, esi
    *(bytes<0>*)<sym> = t390;

    // 0x142656e45: cmp ebx, r13d
    *(bytes<0>*)<sym> = t391;

    // 0x142656e56: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t392;
    *(uint8_t*)0x7fff001fee46 = t393;
    *(uint8_t*)0x7fff001fee45 = t394;
    *(uint8_t*)0x7fff001fee44 = t395;
    *(uint8_t*)0x7fff001fee43 = t396;
    *(uint8_t*)0x7fff001fee42 = t397;
    *(uint8_t*)0x7fff001fee41 = t398;
    *(uint64_t*)0x7fff001fee40 = v7697;

    // 0x142656e59: mov qword ptr [r10 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v6858;

    // 0x142656e64: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v7723;

    // 0x142656e68: add r9d, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x142656e6b: neg r9d
    *(bytes<0>*)<sym> = t414;

    // 0x142656e70: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t415;

    // 0x142656e7b: and esi, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x142656e7e: or esi, eax
    *(bytes<0>*)<sym> = t417;

    // 0x142656e80: add esi, edx
    *(bytes<0>*)<sym> = t418;

    // 0x142656e82: add r12d, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x142656e85: add r12d, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x142656e88: sub r12d, esi
    *(bytes<0>*)<sym> = t421;

    // 0x142656ed1: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t422;
    *(uint8_t*)0x7fff001fef2e = t423;
    *(uint8_t*)0x7fff001fef2d = t424;
    *(uint8_t*)0x7fff001fef2c = t425;
    *(uint8_t*)0x7fff001fef2b = t426;
    *(uint8_t*)0x7fff001fef2a = t427;
    *(uint8_t*)0x7fff001fef29 = t428;
    *(uint64_t*)0x7fff001fef28 = v7903;

    // 0x142656f31: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t429;
    *(uint8_t*)0x7fff001fef36 = t430;
    *(uint8_t*)0x7fff001fef35 = t431;
    *(uint8_t*)0x7fff001fef34 = t432;
    *(uint8_t*)0x7fff001fef33 = t433;
    *(uint8_t*)0x7fff001fef32 = t434;
    *(uint8_t*)0x7fff001fef31 = t435;
    *(uint64_t*)0x7fff001fef30 = v8028;

    // 0x142656fd0: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t436;
    *(uint8_t*)0x7fff001fef46 = t437;
    *(uint8_t*)0x7fff001fef45 = t438;
    *(uint8_t*)0x7fff001fef44 = t439;
    *(uint8_t*)0x7fff001fef43 = t440;
    *(uint8_t*)0x7fff001fef42 = t441;
    *(uint8_t*)0x7fff001fef41 = t442;
    *(uint64_t*)0x7fff001fef40 = v8195;

    // 0x142657043: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v8341;

    // 0x14265705f: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc6;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0xa3;
    *(uint8_t*)0x7fff001fefdc = 0x6c;
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x12;
    *(uint8_t*)0x7fff001fefd9 = 0x44;
    *(uint64_t*)0x7fff001fefd8 = v8370;

    // 0x140462d01: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x140462d06;

    // 0x140462d0e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x140462d12;

    // 0x95376691a760d9e0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t450;
    *(uint8_t*)0x95376691a760d9e0 = t450;

    // 0x95376691a760d9e2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t451;
    *(uint8_t*)0x95376691a760d9e0 = t451;

    // 0x95376691a760d9e4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t452;
    *(uint8_t*)0x95376691a760d9e0 = t452;

    // 0x95376691a760d9e6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t453;
    *(uint8_t*)0x95376691a760d9e0 = t453;

    // 0x95376691a760d9e8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t454;
    *(uint8_t*)0x95376691a760d9e0 = t454;

    // 0x95376691a760d9ea: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t455;
    *(uint8_t*)0x95376691a760d9e0 = t455;

    // 0x95376691a760d9ec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t456;
    *(uint8_t*)0x95376691a760d9e0 = t456;

    // 0x95376691a760d9ee: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t457;
    *(uint8_t*)0x95376691a760d9e0 = t457;

    // 0x95376691a760d9f0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t458;
    *(uint8_t*)0x95376691a760d9e0 = t458;

    // 0x95376691a760d9f2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t459;
    *(uint8_t*)0x95376691a760d9e0 = t459;

    // 0x95376691a760d9f4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t460;
    *(uint8_t*)0x95376691a760d9e0 = t460;

    // 0x95376691a760d9f6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t461;
    *(uint8_t*)0x95376691a760d9e0 = t461;

    // 0x95376691a760d9f8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t462;
    *(uint8_t*)0x95376691a760d9e0 = t462;

    // 0x95376691a760d9fa: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t463;
    *(uint8_t*)0x95376691a760d9e0 = t463;

    // 0x95376691a760d9fc: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t464;
    *(uint8_t*)0x95376691a760d9e0 = t464;

    // 0x95376691a760d9fe: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t465;
    *(uint8_t*)0x95376691a760d9e0 = t465;

    // 0x95376691a760da00: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t466;
    *(uint8_t*)0x95376691a760d9e0 = t466;

    // 0x95376691a760da02: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t467;
    *(uint8_t*)0x95376691a760d9e0 = t467;

    // 0x95376691a760da04: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t468;
    *(uint8_t*)0x95376691a760d9e0 = t468;

    // 0x95376691a760da06: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t469;
    *(uint8_t*)0x95376691a760d9e0 = t469;

    // 0x95376691a760da08: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t470;
    *(uint8_t*)0x95376691a760d9e0 = t470;

    // 0x95376691a760da0a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t471;
    *(uint8_t*)0x95376691a760d9e0 = t471;

    // 0x95376691a760da0c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t472;
    *(uint8_t*)0x95376691a760d9e0 = t472;

    // 0x95376691a760da0e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t473;
    *(uint8_t*)0x95376691a760d9e0 = t473;

    // 0x95376691a760da10: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t474;
    *(uint8_t*)0x95376691a760d9e0 = t474;

    // 0x95376691a760da12: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t475;
    *(uint8_t*)0x95376691a760d9e0 = t475;

    // 0x95376691a760da14: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t476;
    *(uint8_t*)0x95376691a760d9e0 = t476;

    // 0x95376691a760da16: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t477;
    *(uint8_t*)0x95376691a760d9e0 = t477;

    // 0x95376691a760da18: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t478;
    *(uint8_t*)0x95376691a760d9e0 = t478;

    // 0x95376691a760da1a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t479;
    *(uint8_t*)0x95376691a760d9e0 = t479;

    // 0x95376691a760da1c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t480;
    *(uint8_t*)0x95376691a760d9e0 = t480;

    // 0x95376691a760da1e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t481;
    *(uint8_t*)0x95376691a760d9e0 = t481;

    // 0x95376691a760da20: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t482;
    *(uint8_t*)0x95376691a760d9e0 = t482;

    // 0x95376691a760da22: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t483;
    *(uint8_t*)0x95376691a760d9e0 = t483;

    // 0x95376691a760da24: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t484;
    *(uint8_t*)0x95376691a760d9e0 = t484;

    // 0x95376691a760da26: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t485;
    *(uint8_t*)0x95376691a760d9e0 = t485;

    // 0x95376691a760da28: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t486;
    *(uint8_t*)0x95376691a760d9e0 = t486;

    // 0x95376691a760da2a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t487;
    *(uint8_t*)0x95376691a760d9e0 = t487;

    // 0x95376691a760da2c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t488;
    *(uint8_t*)0x95376691a760d9e0 = t488;

    // 0x95376691a760da2e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t489;
    *(uint8_t*)0x95376691a760d9e0 = t489;

    // 0x95376691a760da30: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t490;
    *(uint8_t*)0x95376691a760d9e0 = t490;

    // 0x95376691a760da32: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t491;
    *(uint8_t*)0x95376691a760d9e0 = t491;

    // 0x95376691a760da34: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t492;
    *(uint8_t*)0x95376691a760d9e0 = t492;
```
