# Devirtualized pseudocode — chain driver_1403f085c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f085c` |
| seed | `0x4bf82decc2329bf7` |
| insns_emulated | `3908` |
| expected_insns | `1357` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ce05` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1224 |
| raw mem_writes | 6591 |
| stmts after lifting | 2921 |
| constant-only writes before fold | 1817 |
| constant-only writes after fold  | 1817 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 993 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.97 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ce07
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2792)
    t2 = (v6006 ^ v6002)
    t3 = (v6008 * v6002)
    t4 = (v6019 >> 0x3c)
    t5 = (v6028 >> 0x20)
    t6 = (v6030 >> (zext<64>(extract<7:0>(v6021)) & 0x3f))
    t7 = (v6037 ^ v6015)
    t8 = (v6063 * v6002)
    t9 = (v6078 ^ v6076)
   t10 = (v6080 * v6076)
   t11 = (v6091 >> 0x3c)
   t12 = (v6100 >> 0x20)
   t13 = (v6102 >> (zext<64>(extract<7:0>(v6093)) & 0x3f))
   t14 = (v6109 ^ v6087)
   t15 = (v6125 ^ v6123)
   t16 = (v6127 * v6123)
   t17 = (v6138 >> 0x3c)
   t18 = (v6147 >> 0x20)
   t19 = (v6149 >> (zext<64>(extract<7:0>(v6140)) & 0x3f))
   t20 = (v6116 * v6076)
   t21 = (v6156 ^ v6134)
   t22 = (v6167 * v6123)
   t23 = (v6174 ^ v6163)
   t24 = (v6187 ^ v6185)
   t25 = (v6189 * v6185)
   t26 = (v6200 >> 0x3c)
   t27 = (v6209 >> 0x20)
   t28 = (v6211 >> (zext<64>(extract<7:0>(v6202)) & 0x3f))
   t29 = (v6225 ^ v6178)
   t30 = (v6218 ^ v6196)
   t31 = (v6234 * v6185)
   t32 = (v6241 ^ v6163)
   t33 = (v6252 ^ v6245)
   t34 = (v6074 ^ v6163)
   t35 = (v6311 + v6293)
   t36 = (v6254 | v6227)
   t37 = concat(0x0, ((v6333 == 1) ? 0x1 : 0x0))
   t38 = (v6339 ^ v6337)
   t39 = (v6341 * v6337)
   t40 = (v6352 >> 0x3c)
   t41 = (v6361 >> 0x20)
   t42 = (v6363 >> (zext<64>(extract<7:0>(v6354)) & 0x3f))
   t43 = (v6370 ^ v6348)
   t44 = (v6377 * v6337)
   t45 = (v6384 ^ v6163)
   t46 = concat(0x0, ((v6403 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v6409)
   t48 = (v6436 ^ v6434)
   t49 = (v6440 * v6434)
   t50 = (v6451 >> 0x3c)
   t51 = (v6460 >> 0x20)
   t52 = (v6462 >> (zext<64>(extract<7:0>(v6453)) & 0x3f))
   t53 = (v6478 ^ v6476)
   t54 = (v6480 * v6476)
   t55 = (v6491 >> 0x3c)
   t56 = (v6500 >> 0x20)
   t57 = (v6502 >> (zext<64>(extract<7:0>(v6493)) & 0x3f))
   t58 = (v6469 ^ v6447)
   t59 = (v6516 * v6434)
   t60 = (v6509 ^ v6487)
   t61 = (v6527 * v6476)
   t62 = (v6313 * v6417)
   t63 = (v6579 - v6538)
   t64 = (v6534 ^ v6523)
   t65 = (v6600 ^ v6593)
   t66 = (v6615 ^ v6613)
   t67 = (v6617 * v6613)
   t68 = (v6628 >> 0x3c)
   t69 = (v6637 >> 0x20)
   t70 = (v6639 >> (zext<64>(extract<7:0>(v6630)) & 0x3f))
   t71 = (v6646 ^ v6624)
   t72 = (v6865 * v6613)
   t73 = (v6872 ^ v6523)
   t74 = (v6883 ^ v6876)
   t75 = (v6898 ^ v6896)
   t76 = (v6911 * v6896)
   t77 = (v6922 >> 0x3c)
   t78 = (v6931 >> 0x20)
   t79 = (v6933 >> (zext<64>(extract<7:0>(v6924)) & 0x3f))
   t80 = (v6940 ^ v6918)
   t81 = (v6970 * v6896)
   t82 = (v6977 ^ v6523)
   t83 = (v6988 ^ v6981)
   t84 = (v6885 | v6602)
   t85 = (v7001 | v6990)
   t86 = concat(0x0, ((v7020 == 1) ? 0x1 : 0x0))
   t87 = (v7028 ^ v7026)
   t88 = (v7030 * v7026)
   t89 = (v7041 >> 0x3c)
   t90 = (v7050 >> 0x20)
   t91 = (v7052 >> (zext<64>(extract<7:0>(v7043)) & 0x3f))
   t92 = (v7059 ^ v7037)
   t93 = (v7086 * v7026)
   t94 = (v7093 ^ v6523)
   t95 = (v7123 - v7115)
   t96 = (v7133 + v7125)
   t97 = (v7239 - v7147)
   t98 = (v7266 - v7147)
   t99 = (v7337 + v7276)
  t100 = (v7454 - v7446)
  t101 = (v7914 - v7147)
  t102 = (v7953 + v7945)
  t103 = (v7446 + v6655)
  t104 = (v7979 + v7971)
  t105 = (v8032 * v8034)
  t106 = (v8034 - v8040)
  t107 = (v8050 * v8042)
  t108 = (v8040 + v8052)
  t109 = (v8036 - v8076)
  t110 = (v8042 - v8090)
  t111 = (v8117 - v8076)
  t112 = (v8119 + v8110)
  t113 = (v8144 - v8137)
  t114 = (v8146 + v8154)
  t115 = (v8206 - v8202)
  t116 = (v8208 - v8137)
  t117 = (v8216 + v8154)
  t118 = (v8202 + v8137)
  t119 = (v8137 - v8076)
  t120 = (v8270 + v8278)
  t121 = (v8332 + v8324)
  t122 = (v8436 + v8278)
  t123 = concat(0x651b376c407cbe, ((v6890 == 0) ? 0x1 : 0x0))
  t124 = zext<?>(v8477)
  t125 = concat(extract<63:8>(v8076), ((v6995 == 0) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v8478), (((v6890 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0)))
  t127 = concat(0x0, ((v6607 == 0) ? 0x1 : 0x0))
  t128 = zext<?>(v8491)
  t129 = concat(extract<63:8>(v8492), (((v6607 == 0) ? 0x1 : 0x0) | 0x1))
  t130 = concat(extract<63:8>(v8492), ((((v6607 == 0) ? 0x1 : 0x0) | 0x1) | (((v6890 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))))
  t131 = concat(extract<63:8>(v8492), (((((v6607 == 0) ? 0x1 : 0x0) | 0x1) | (((v6890 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))) & 0x97))
  t132 = zext<?>(v8566)
  t133 = (v8514 * v8569)
  t134 = (v8603 * v8569)
  t135 = zext<?>(v8748)
  t136 = concat(extract<63:8>(v8749), (((v6607 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0)))
  t137 = concat(0x651b376c407cbe, (((v6890 == 0) ? 0x1 : 0x0) | 0x1))
  t138 = concat(0x651b376c407cbe, ((((v6890 == 0) ? 0x1 : 0x0) | 0x1) | (((v6607 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))))
  t139 = concat(0x651b376c407cbe, (((((v6890 == 0) ? 0x1 : 0x0) | 0x1) | (((v6607 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))) & 0x97))
  t140 = zext<?>(v8780)
  t141 = (v8851 * v8569)
  t142 = (v8886 * v8569)
  t143 = (v8890 + v2989)
  t144 = (v9101 * v9103)
  t145 = (v9091 + v9105)
  t146 = (v9109 - v9105)
  t147 = (v9093 - v9105)
  t148 = (v9190 * v8569)
  t149 = (v9225 * v8569)
  t150 = (v9260 * v8569)
  t151 = (v9295 * v8569)
  t152 = (v9328 - v9326)
  t153 = (v9326 + v9340)
  t154 = (v9330 - v9340)
  t155 = -(v9344)
  t156 = (v9421 + v9419)
  t157 = -(v9423)
  t158 = (v9433 + v9425)
  t159 = (v9443 - v9419)
  t160 = (v9467 + v9459)
  t161 = (v9485 + v9477)
  t162 = (v9548 + v7097)
  t163 = (v9603 * v9103)
  t164 = (v9609 * v9103)
  t165 = (v9615 + v9611)
  t166 = (v9637 + v9629)
  t167 = (v9659 + v9651)
  t168 = (v9681 + v9673)
  t169 = (v9703 + v9695)
  t170 = (v9605 + v9562)
  t171 = (v9765 + v9757)
  t172 = (v9767 + v8013)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2051)
  t209 = extract<55:48>(v2051)
  t210 = extract<47:40>(v2051)
  t211 = extract<39:32>(v2051)
  t212 = extract<31:24>(v2051)
  t213 = extract<23:16>(v2051)
  t214 = extract<15:8>(v2051)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2403)
  t237 = extract<55:48>(v2403)
  t238 = extract<47:40>(v2403)
  t239 = extract<39:32>(v2403)
  t240 = extract<31:24>(v2403)
  t241 = extract<23:16>(v2403)
  t242 = extract<15:8>(v2403)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v2792)
  t258 = extract<55:48>(v2792)
  t259 = extract<47:40>(v2792)
  t260 = extract<39:32>(v2792)
  t261 = extract<31:24>(v2792)
  t262 = extract<23:16>(v2792)
  t263 = extract<15:8>(v2792)
  t264 = extract<63:56>(v2904)
  t265 = extract<55:48>(v2904)
  t266 = extract<47:40>(v2904)
  t267 = extract<39:32>(v2904)
  t268 = extract<31:24>(v2904)
  t269 = extract<23:16>(v2904)
  t270 = extract<15:8>(v2904)
  t271 = extract<63:56>(v6293)
  t272 = extract<55:48>(v6293)
  t273 = extract<47:40>(v6293)
  t274 = extract<39:32>(v6293)
  t275 = extract<31:24>(v6293)
  t276 = extract<23:16>(v6293)
  t277 = extract<15:8>(v6293)
  t278 = (v6388 - v6395)
  t279 = (extract<31:0>(v6407) & extract<31:0>(v6335))
  t280 = extract<63:56>(v6410)
  t281 = extract<55:48>(v6410)
  t282 = extract<47:40>(v6410)
  t283 = extract<39:32>(v6410)
  t284 = extract<31:24>(v6409)
  t285 = extract<23:16>(v6409)
  t286 = extract<15:8>(v6409)
  t287 = ((v6607 == 0) ? 0x1 : 0x0)
  t288 = extract<63:56>(v6668)
  t289 = extract<55:48>(v6668)
  t290 = extract<47:40>(v6668)
  t291 = extract<39:32>(v6668)
  t292 = extract<31:24>(v6668)
  t293 = extract<23:16>(v6668)
  t294 = extract<15:8>(v6668)
  t295 = extract<63:56>(v6694)
  t296 = extract<55:48>(v6694)
  t297 = extract<47:40>(v6694)
  t298 = extract<39:32>(v6694)
  t299 = extract<31:24>(v6694)
  t300 = extract<23:16>(v6694)
  t301 = extract<15:8>(v6694)
  t302 = extract<63:56>(v6733)
  t303 = extract<55:48>(v6733)
  t304 = extract<47:40>(v6733)
  t305 = extract<39:32>(v6733)
  t306 = extract<31:24>(v6733)
  t307 = extract<23:16>(v6733)
  t308 = extract<15:8>(v6733)
  t309 = extract<63:56>(v6798)
  t310 = extract<55:48>(v6798)
  t311 = extract<47:40>(v6798)
  t312 = extract<39:32>(v6798)
  t313 = extract<31:24>(v6798)
  t314 = extract<23:16>(v6798)
  t315 = extract<15:8>(v6798)
  t316 = extract<63:56>(v6811)
  t317 = extract<55:48>(v6811)
  t318 = extract<47:40>(v6811)
  t319 = extract<39:32>(v6811)
  t320 = extract<31:24>(v6811)
  t321 = extract<23:16>(v6811)
  t322 = extract<15:8>(v6811)
  t323 = extract<63:56>(v6824)
  t324 = extract<55:48>(v6824)
  t325 = extract<47:40>(v6824)
  t326 = extract<39:32>(v6824)
  t327 = extract<31:24>(v6824)
  t328 = extract<23:16>(v6824)
  t329 = extract<15:8>(v6824)
  t330 = extract<63:56>(v6837)
  t331 = extract<55:48>(v6837)
  t332 = extract<47:40>(v6837)
  t333 = extract<39:32>(v6837)
  t334 = extract<31:24>(v6837)
  t335 = extract<23:16>(v6837)
  t336 = extract<15:8>(v6837)
  t337 = ((v6890 == 0) ? 0x1 : 0x0)
  t338 = extract<63:56>(v6438)
  t339 = extract<55:48>(v6438)
  t340 = extract<47:40>(v6438)
  t341 = extract<39:32>(v6438)
  t342 = extract<31:24>(v6438)
  t343 = extract<23:16>(v6438)
  t344 = extract<15:8>(v6438)
  t345 = ((v6995 == 0) ? 0x1 : 0x0)
  t346 = extract<63:56>(v7097)
  t347 = extract<55:48>(v7097)
  t348 = extract<47:40>(v7097)
  t349 = extract<39:32>(v7097)
  t350 = extract<31:24>(v7097)
  t351 = extract<23:16>(v7097)
  t352 = extract<15:8>(v7097)
  t353 = extract<63:56>(v8013)
  t354 = extract<55:48>(v8013)
  t355 = extract<47:40>(v8013)
  t356 = extract<39:32>(v8013)
  t357 = extract<31:24>(v8013)
  t358 = extract<23:16>(v8013)
  t359 = extract<15:8>(v8013)
  t360 = extract<63:56>(v8412)
  t361 = extract<55:48>(v8412)
  t362 = extract<47:40>(v8412)
  t363 = extract<39:32>(v8412)
  t364 = extract<31:24>(v8412)
  t365 = extract<23:16>(v8412)
  t366 = extract<15:8>(v8412)
  t367 = extract<63:56>(v8402)
  t368 = extract<55:48>(v8402)
  t369 = extract<47:40>(v8402)
  t370 = extract<39:32>(v8402)
  t371 = extract<31:24>(v8402)
  t372 = extract<23:16>(v8402)
  t373 = extract<15:8>(v8402)
  t374 = extract<63:56>(v8456)
  t375 = extract<55:48>(v8456)
  t376 = extract<47:40>(v8456)
  t377 = extract<39:32>(v8456)
  t378 = extract<31:24>(v8456)
  t379 = extract<23:16>(v8456)
  t380 = extract<15:8>(v8456)
  t381 = extract<31:0>(v8475)
  t382 = extract<31:0>(v8489)
  t383 = (((((v6607 == 0) ? 0x1 : 0x0) | 0x1) | (((v6890 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))) & 0x97)
  t384 = zext<?>(v8565)
  t385 = extract<63:56>(v8580)
  t386 = extract<55:48>(v8580)
  t387 = extract<47:40>(v8580)
  t388 = extract<39:32>(v8580)
  t389 = extract<31:24>(v8580)
  t390 = extract<23:16>(v8580)
  t391 = extract<15:8>(v8580)
  t392 = extract<63:56>(v8615)
  t393 = extract<55:48>(v8615)
  t394 = extract<47:40>(v8615)
  t395 = extract<39:32>(v8615)
  t396 = extract<31:24>(v8615)
  t397 = extract<23:16>(v8615)
  t398 = extract<15:8>(v8615)
  t399 = (((((v6890 == 0) ? 0x1 : 0x0) | 0x1) | (((v6607 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))) & 0x97)
  t400 = zext<?>(v8779)
  t401 = extract<63:56>(v8863)
  t402 = extract<55:48>(v8863)
  t403 = extract<47:40>(v8863)
  t404 = extract<39:32>(v8863)
  t405 = extract<31:24>(v8863)
  t406 = extract<23:16>(v8863)
  t407 = extract<15:8>(v8863)
  t408 = extract<63:56>(v8894)
  t409 = extract<55:48>(v8894)
  t410 = extract<47:40>(v8894)
  t411 = extract<39:32>(v8894)
  t412 = extract<31:24>(v8894)
  t413 = extract<23:16>(v8894)
  t414 = extract<15:8>(v8894)
  t415 = extract<63:56>(v9167)
  t416 = extract<55:48>(v9167)
  t417 = extract<47:40>(v9167)
  t418 = extract<39:32>(v9167)
  t419 = extract<31:24>(v9167)
  t420 = extract<23:16>(v9167)
  t421 = extract<15:8>(v9167)
  t422 = extract<63:56>(v9202)
  t423 = extract<55:48>(v9202)
  t424 = extract<47:40>(v9202)
  t425 = extract<39:32>(v9202)
  t426 = extract<31:24>(v9202)
  t427 = extract<23:16>(v9202)
  t428 = extract<15:8>(v9202)
  t429 = extract<63:56>(v9237)
  t430 = extract<55:48>(v9237)
  t431 = extract<47:40>(v9237)
  t432 = extract<39:32>(v9237)
  t433 = extract<31:24>(v9237)
  t434 = extract<23:16>(v9237)
  t435 = extract<15:8>(v9237)
  t436 = extract<63:56>(v9272)
  t437 = extract<55:48>(v9272)
  t438 = extract<47:40>(v9272)
  t439 = extract<39:32>(v9272)
  t440 = extract<31:24>(v9272)
  t441 = extract<23:16>(v9272)
  t442 = extract<15:8>(v9272)
  t443 = extract<63:56>(v9307)
  t444 = extract<55:48>(v9307)
  t445 = extract<47:40>(v9307)
  t446 = extract<39:32>(v9307)
  t447 = extract<31:24>(v9307)
  t448 = extract<23:16>(v9307)
  t449 = extract<15:8>(v9307)
  t450 = extract<63:56>(v9400)
  t451 = extract<55:48>(v9400)
  t452 = extract<47:40>(v9400)
  t453 = extract<39:32>(v9400)
  t454 = extract<31:24>(v9400)
  t455 = extract<23:16>(v9400)
  t456 = extract<15:8>(v9400)
  t457 = extract<63:56>(v9499)
  t458 = extract<55:48>(v9499)
  t459 = extract<47:40>(v9499)
  t460 = extract<39:32>(v9499)
  t461 = extract<31:24>(v9499)
  t462 = extract<23:16>(v9499)
  t463 = extract<15:8>(v9499)
  t464 = extract<7:0>(v9841)
  t465 = (0x2 * extract<7:0>(v9841))
  t466 = (0x3 * extract<7:0>(v9841))
  t467 = (0x4 * extract<7:0>(v9841))
  t468 = (0x5 * extract<7:0>(v9841))
  t469 = (0x6 * extract<7:0>(v9841))
  t470 = (0x7 * extract<7:0>(v9841))
  t471 = (0x8 * extract<7:0>(v9841))
  t472 = (0x9 * extract<7:0>(v9841))
  t473 = (0xa * extract<7:0>(v9841))
  t474 = (0xb * extract<7:0>(v9841))
  t475 = (0xc * extract<7:0>(v9841))
  t476 = (0xd * extract<7:0>(v9841))
  t477 = (0xe * extract<7:0>(v9841))
  t478 = (0xf * extract<7:0>(v9841))
  t479 = (0x10 * extract<7:0>(v9841))
  t480 = (0x11 * extract<7:0>(v9841))
  t481 = (0x12 * extract<7:0>(v9841))
  t482 = (0x13 * extract<7:0>(v9841))
  t483 = (0x14 * extract<7:0>(v9841))
  t484 = (0x15 * extract<7:0>(v9841))
  t485 = (0x16 * extract<7:0>(v9841))
  t486 = (0x17 * extract<7:0>(v9841))
  t487 = (0x18 * extract<7:0>(v9841))
  t488 = (0x19 * extract<7:0>(v9841))
  t489 = (0x1a * extract<7:0>(v9841))
  t490 = (0x1b * extract<7:0>(v9841))
  t491 = (0x1c * extract<7:0>(v9841))
  t492 = (0x1d * extract<7:0>(v9841))
  t493 = (0x1e * extract<7:0>(v9841))
  t494 = (0x1f * extract<7:0>(v9841))
  t495 = (0x20 * extract<7:0>(v9841))
  t496 = (0x21 * extract<7:0>(v9841))
  t497 = (0x22 * extract<7:0>(v9841))
  t498 = (0x23 * extract<7:0>(v9841))
  t499 = (0x24 * extract<7:0>(v9841))
  t500 = (0x25 * extract<7:0>(v9841))
  t501 = (0x26 * extract<7:0>(v9841))
  t502 = (0x27 * extract<7:0>(v9841))
  t503 = (0x28 * extract<7:0>(v9841))
  t504 = (0x29 * extract<7:0>(v9841))
  t505 = (0x2a * extract<7:0>(v9841))
  t506 = (0x2b * extract<7:0>(v9841))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429f09ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429cca9c: mov rbp, rsp
    rbp = v2770;

    // 0x1429ccaa6: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1429ccabc: sub rax, rcx
    rax = t1;

    // 0x1429ccabf: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1429ccada: mov rdi, rsi
    rdi = v2834;

    // 0x1429ccb14: imul rcx, rax
    rcx = v2807;

    // 0x1429ccb51: mov r15, rsi
    r15 = v2970;

    // 0x1429ccb58: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1429ccb85: mov rsi, rcx
    rsi = v2989;

    // 0x1429ccb88: mov rdi, rcx
    rdi = v2989;

    // 0x1429ccbbd: mov rcx, rdi
    rcx = v3024;

    // 0x1429ccc0f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1429ccc21: mov r14, rcx
    r14 = v3232;

    // 0x1429ccc24: mov r10, rcx
    r10 = v3232;

    // 0x1429ccc27: xor r14, rbx
    r14 = v3234;

    // 0x1429ccc2e: mov rcx, r14
    rcx = v3247;

    // 0x1429ccc35: mov rdi, r14
    rdi = v3247;

    // 0x1429ccc5d: mov rbx, r10
    rbx = v3238;

    // 0x1429ccc60: xor rbx, r11
    rbx = v3297;

    // 0x1429ccc67: mov rcx, rbx
    rcx = v3308;

    // 0x1429ccc6e: mov r14, rbx
    r14 = v3308;

    // 0x1429ccc89: mov r15, r14
    r15 = v3344;

    // 0x1429cccb1: mov r11, r10
    r11 = v3238;

    // 0x1429cccb4: xor r11, rdi
    r11 = v3397;

    // 0x1429cccbb: mov rcx, r11
    rcx = v3408;

    // 0x1429cccc2: mov rbx, r11
    rbx = v3408;

    // 0x1429cccd6: mov r13, r15
    r13 = v3367;

    // 0x1429ccd03: mov r11, r10
    r11 = v3238;

    // 0x1429ccd06: xor r11, rdi
    r11 = v3496;

    // 0x1429ccd0d: mov rcx, r11
    rcx = v3507;

    // 0x1429ccd14: mov rbx, r11
    rbx = v3507;

    // 0x1429ccd49: lea rbx, [rax + rdx]
    rbx = v2921;

    // 0x1429ccd67: imul r9, rdi
    r9 = v3278;

    // 0x1429ccd7b: sub r8, rdx
    r8 = v3649;

    // 0x1429ccd83: sub r8, rcx
    r8 = v3657;

    // 0x1429ccd8a: add rbx, rcx
    rbx = v3677;

    // 0x1429ccd99: mov rcx, r10
    rcx = v3238;

    // 0x1429ccdaa: mov rax, rcx
    rax = v3710;

    // 0x1429ccdb0: mov rsi, rax
    rsi = v3721;

    // 0x1429ccdb3: add rbx, r8
    rbx = v3685;

    // 0x1429ccddc: mov r10, rdx
    r10 = v3771;

    // 0x1429ccddf: add rax, rsi
    rax = v3726;

    // 0x1429cce18: mov r11, rax
    r11 = v3777;

    // 0x1429cce25: mov rcx, rax
    rcx = v3777;

    // 0x1429cce58: mov rdx, rax
    rdx = v3777;

    // 0x1429cce70: mov r8, rax
    r8 = v3777;

    // 0x1429ccece: mov r10, qword ptr [rbp - 0x18]
    r10 = v2815;

    // 0x1429ccf08: btr r15, 0x3f
    r15 = v4140;

    // 0x1429ccf3f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x1429ccf46: mov r8, qword ptr [rdx + 0xc0]
    r8 = v2390;

    // 0x1429ccf61: sub rax, rcx
    rax = v4359;

    // 0x1429ccf71: add rcx, r15
    rcx = v4278;

    // 0x1429ccf74: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2866;

    // 0x1429ccf7c: add rsi, rcx
    rsi = v4385;

    // 0x1429ccf88: mov r13, qword ptr [rbp - 0x118]
    r13 = v2989;

    // 0x1429ccfa3: mov r11, qword ptr [rbp - 0x58]
    r11 = v3037;

    // 0x1429ccfab: mov rsi, rax
    rsi = v4452;

    // 0x1429ccfc2: mov r10, qword ptr [rbp - 0x50]
    r10 = v3118;

    // 0x1429ccff0: mov rcx, r9
    rcx = v4546;

    // 0x1429ccff9: imul rcx, rax
    rcx = v4550;

    // 0x1429cd01c: mov rdi, rcx
    rdi = v4603;

    // 0x1429cd045: mov rcx, r9
    rcx = v4546;

    // 0x1429cd04b: imul rcx, rax
    rcx = v4686;

    // 0x1429cd06e: mov rdi, rcx
    rdi = v4737;

    // 0x1429cd09a: mov rcx, r9
    rcx = v4546;

    // 0x1429cd0a0: imul rcx, rax
    rcx = v4820;

    // 0x1429cd0ef: mov rcx, r9
    rcx = v4546;

    // 0x1429cd0f5: imul rcx, rax
    rcx = v4951;

    // 0x1429cd139: mov rcx, r9
    rcx = v4546;

    // 0x1429cd13f: imul rcx, rax
    rcx = v5076;

    // 0x1429cd162: mov rdi, rcx
    rdi = v5127;

    // 0x1429cd18e: mov rcx, r9
    rcx = v4546;

    // 0x1429cd194: imul rcx, rax
    rcx = v5210;

    // 0x1429cd1b4: mov rdi, rcx
    rdi = v5261;

    // 0x1429cd1dd: mov rcx, r9
    rcx = v4546;

    // 0x1429cd1e3: imul rcx, rax
    rcx = v5344;

    // 0x1429cd227: mov rcx, r9
    rcx = v4546;

    // 0x1429cd22d: imul rcx, rax
    rcx = v5469;

    // 0x1429cd271: mov rcx, r9
    rcx = v4546;

    // 0x1429cd277: imul rcx, rax
    rcx = v5594;

    // 0x1429cd29b: mov rdi, rcx
    rdi = v5645;

    // 0x1429cd2d3: mov rdx, r9
    rdx = v4546;

    // 0x1429cd2d9: imul rdx, rax
    rdx = v5739;

    // 0x1429cd2ed: mov rdx, r11
    rdx = v4450;

    // 0x1429cd2f2: mov rcx, rdx
    rcx = v5781;

    // 0x1429cd316: mov rcx, r9
    rcx = v4546;

    // 0x1429cd323: imul rcx, rax
    rcx = v5859;

    // 0x1429cd327: mov rdx, rcx
    rdx = v5878;

    // 0x1429cd33b: mov r15, qword ptr [rbp - 0x18]
    r15 = v2815;

    // 0x1429cd342: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2985;

    // 0x1429cd35c: mov r11, rdx
    r11 = v5934;

    // 0x1429cd37f: mov rbx, rax
    rbx = v5971;

    // 0x1429cd39c: mov rdx, rcx
    rdx = v5992;

    // 0x1429cd3a9: mov r12, qword ptr [rbp - 0x128]
    r12 = v2792;

    // 0x1429cd3b0: mov rdi, r12
    rdi = v6004;

    // 0x1429cd3b3: xor rdi, rsi
    rdi = t2;

    // 0x1429cd3b6: imul rdi, rsi
    rdi = t3;

    // 0x1429cd3ba: mov rcx, rdi
    rcx = v6015;

    // 0x1429cd3bd: shr rcx, 0x3c
    rcx = t4;

    // 0x1429cd3c1: mov r9, rdi
    r9 = v6015;

    // 0x1429cd3c4: shr r9, 0x20
    r9 = t5;

    // 0x1429cd3c8: shr r9, cl
    r9 = t6;

    // 0x1429cd3d5: xor r9, rdi
    r9 = t7;

    // 0x1429cd3d8: imul r9, rsi
    r9 = t8;

    // 0x1429cd3dc: mov rdx, r9
    rdx = v6070;

    // 0x1429cd3e9: mov rdi, r12
    rdi = v6004;

    // 0x1429cd3ec: xor rdi, rsi
    rdi = t9;

    // 0x1429cd3ef: imul rdi, rsi
    rdi = t10;

    // 0x1429cd3f3: mov rcx, rdi
    rcx = v6087;

    // 0x1429cd3f6: shr rcx, 0x3c
    rcx = t11;

    // 0x1429cd3fa: mov rax, rdi
    rax = v6087;

    // 0x1429cd3fd: shr rax, 0x20
    rax = t12;

    // 0x1429cd401: shr rax, cl
    rax = t13;

    // 0x1429cd404: xor rax, rdi
    rax = t14;

    // 0x1429cd411: mov r9, r12
    r9 = v6004;

    // 0x1429cd414: xor r9, r8
    r9 = t15;

    // 0x1429cd417: imul r9, r8
    r9 = t16;

    // 0x1429cd41b: mov rcx, r9
    rcx = v6134;

    // 0x1429cd41e: shr rcx, 0x3c
    rcx = t17;

    // 0x1429cd422: mov rdi, r9
    rdi = v6134;

    // 0x1429cd425: shr rdi, 0x20
    rdi = t18;

    // 0x1429cd429: shr rdi, cl
    rdi = t19;

    // 0x1429cd42c: imul rax, rsi
    rax = t20;

    // 0x1429cd430: xor rdi, r9
    rdi = t21;

    // 0x1429cd433: imul rdi, r8
    rdi = t22;

    // 0x1429cd437: xor rdi, rax
    rdi = t23;

    // 0x1429cd444: mov r8, r12
    r8 = v6004;

    // 0x1429cd447: xor r8, rsi
    r8 = t24;

    // 0x1429cd44a: imul r8, rsi
    r8 = t25;

    // 0x1429cd44e: mov rcx, r8
    rcx = v6196;

    // 0x1429cd451: shr rcx, 0x3c
    rcx = t26;

    // 0x1429cd455: mov r9, r8
    r9 = v6196;

    // 0x1429cd458: shr r9, 0x20
    r9 = t27;

    // 0x1429cd45c: shr r9, cl
    r9 = t28;

    // 0x1429cd469: xor rcx, rdi
    rcx = t29;

    // 0x1429cd46c: xor r9, r8
    r9 = t30;

    // 0x1429cd46f: imul r9, rsi
    r9 = t31;

    // 0x1429cd473: xor r9, rax
    r9 = t32;

    // 0x1429cd480: xor r8, r9
    r8 = t33;

    // 0x1429cd483: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2834;

    // 0x1429cd49d: xor rdx, rax
    rdx = t34;

    // 0x1429cd4b1: add rdi, rdx
    rdi = t35;

    // 0x1429cd4b6: or r8, rcx
    r8 = t36;

    // 0x1429cd4b9: sete sil
    rsi = t37;

    // 0x1429cd4c7: mov r9, r12
    r9 = v6004;

    // 0x1429cd4ca: xor r9, r8
    r9 = t38;

    // 0x1429cd4cd: imul r9, r8
    r9 = t39;

    // 0x1429cd4d1: mov rcx, r9
    rcx = v6348;

    // 0x1429cd4d4: shr rcx, 0x3c
    rcx = t40;

    // 0x1429cd4d8: mov r10, r9
    r10 = v6348;

    // 0x1429cd4db: shr r10, 0x20
    r10 = t41;

    // 0x1429cd4df: shr r10, cl
    r10 = t42;

    // 0x1429cd4e2: xor r10, r9
    r10 = t43;

    // 0x1429cd4e5: imul r10, r8
    r10 = t44;

    // 0x1429cd4e9: xor r10, rax
    r10 = t45;

    // 0x1429cd4fe: sete al
    rax = t46;

    // 0x1429cd501: and eax, esi
    rax = t47;

    // 0x1429cd503: mov r10, rax
    r10 = v6410;

    // 0x1429cd50a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x1429cd511: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x1429cd51f: mov r8, rax
    r8 = v6432;

    // 0x1429cd522: mov rbx, rax
    rbx = v6432;

    // 0x1429cd525: xor r8, rsi
    r8 = t48;

    // 0x1429cd528: imul r8, rsi
    r8 = t49;

    // 0x1429cd52c: mov rcx, r8
    rcx = v6447;

    // 0x1429cd52f: shr rcx, 0x3c
    rcx = t50;

    // 0x1429cd533: mov rax, r8
    rax = v6447;

    // 0x1429cd536: shr rax, 0x20
    rax = t51;

    // 0x1429cd53a: shr rax, cl
    rax = t52;

    // 0x1429cd547: mov r11, rbx
    r11 = v6438;

    // 0x1429cd54a: xor r11, r9
    r11 = t53;

    // 0x1429cd54d: imul r11, r9
    r11 = t54;

    // 0x1429cd551: mov rcx, r11
    rcx = v6487;

    // 0x1429cd554: shr rcx, 0x3c
    rcx = t55;

    // 0x1429cd558: mov r14, r11
    r14 = v6487;

    // 0x1429cd55b: shr r14, 0x20
    r14 = t56;

    // 0x1429cd55f: shr r14, cl
    r14 = t57;

    // 0x1429cd562: xor rax, r8
    rax = t58;

    // 0x1429cd565: imul rax, rsi
    rax = t59;

    // 0x1429cd569: xor r14, r11
    r14 = t60;

    // 0x1429cd56c: imul r14, r9
    r14 = t61;

    // 0x1429cd570: imul rdi, r10
    rdi = t62;

    // 0x1429cd574: mov rcx, r15
    rcx = v5897;

    // 0x1429cd584: mov r15, qword ptr [rbp - 0x20]
    r15 = v2970;

    // 0x1429cd599: sub rsi, rdi
    rsi = t63;

    // 0x1429cd5a0: xor r14, rax
    r14 = t64;

    // 0x1429cd5ad: xor r8, r14
    r8 = t65;

    // 0x1429cd5be: mov r14, rbx
    r14 = v6438;

    // 0x1429cd5c1: xor r14, r9
    r14 = t66;

    // 0x1429cd5c4: imul r14, r9
    r14 = t67;

    // 0x1429cd5c8: mov rcx, r14
    rcx = v6624;

    // 0x1429cd5cb: shr rcx, 0x3c
    rcx = t68;

    // 0x1429cd5cf: mov r11, r14
    r11 = v6624;

    // 0x1429cd5d2: shr r11, 0x20
    r11 = t69;

    // 0x1429cd5d6: shr r11, cl
    r11 = t70;

    // 0x1429cd5d9: mov rcx, rdx
    rcx = v6430;

    // 0x1429cd5dc: mov rdx, qword ptr [rdx]
    rdx = v2710;

    // 0x1429cd5e3: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1429cd5f9: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x1429cd61a: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x1429cd660: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x1429cd66e: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x1429cd67c: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1429cd68a: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1429cd698: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2904;

    // 0x1429cd69c: mov r10, qword ptr [rbp - 0x120]
    r10 = v3238;

    // 0x1429cd6a7: xor r11, r14
    r11 = t71;

    // 0x1429cd6aa: imul r11, r9
    r11 = t72;

    // 0x1429cd6ae: xor r11, rax
    r11 = t73;

    // 0x1429cd6bb: xor r9, r11
    r9 = t74;

    // 0x1429cd6cc: mov r14, rbx
    r14 = v6438;

    // 0x1429cd6d6: xor r14, r11
    r14 = t75;

    // 0x1429cd6d9: imul r14, r11
    r14 = t76;

    // 0x1429cd6dd: mov rcx, r14
    rcx = v6918;

    // 0x1429cd6e0: shr rcx, 0x3c
    rcx = t77;

    // 0x1429cd6e4: mov r12, r14
    r12 = v6918;

    // 0x1429cd6e7: shr r12, 0x20
    r12 = t78;

    // 0x1429cd6eb: shr r12, cl
    r12 = t79;

    // 0x1429cd6f8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3728;

    // 0x1429cd6fc: mov r13, qword ptr [rbp - 0x30]
    r13 = v4399;

    // 0x1429cd704: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4519;

    // 0x1429cd70b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4560;

    // 0x1429cd717: xor r12, r14
    r12 = t80;

    // 0x1429cd71a: imul r12, r11
    r12 = t81;

    // 0x1429cd71e: xor r12, rax
    r12 = t82;

    // 0x1429cd72b: xor rcx, r12
    rcx = t83;

    // 0x1429cd732: or r9, r8
    r9 = t84;

    // 0x1429cd737: or r9, rcx
    r9 = t85;

    // 0x1429cd73a: sete dl
    rdx = t86;

    // 0x1429cd73d: mov r9, rdx
    r9 = v7022;

    // 0x1429cd74a: mov r8, rbx
    r8 = v6438;

    // 0x1429cd74d: xor r8, rdx
    r8 = t87;

    // 0x1429cd750: imul r8, rdx
    r8 = t88;

    // 0x1429cd754: mov rcx, r8
    rcx = v7037;

    // 0x1429cd757: shr rcx, 0x3c
    rcx = t89;

    // 0x1429cd75b: mov r11, r8
    r11 = v7037;

    // 0x1429cd75e: shr r11, 0x20
    r11 = t90;

    // 0x1429cd762: shr r11, cl
    r11 = t91;

    // 0x1429cd765: mov rcx, r9
    rcx = v7024;

    // 0x1429cd76f: xor r11, r8
    r11 = t92;

    // 0x1429cd772: imul r11, rdx
    r11 = t93;

    // 0x1429cd776: xor r11, rax
    r11 = t94;

    // 0x1429cd780: add rsi, rdi
    rsi = v6538;

    // 0x1429cd783: mov rax, r11
    rax = v7097;

    // 0x1429cd786: sub rax, rsi
    rax = t95;

    // 0x1429cd793: add r9, rax
    r9 = t96;

    // 0x1429cd79a: add r9, rsi
    r9 = v7115;

    // 0x1429cd7a7: mov r13, r10
    r13 = v6852;

    // 0x1429cd7aa: mov rdx, r10
    rdx = v6852;

    // 0x1429cd7ad: xor rdx, rax
    rdx = v7155;

    // 0x1429cd7b4: mov rcx, rdx
    rcx = v7168;

    // 0x1429cd7bb: mov rsi, rdx
    rsi = v7168;

    // 0x1429cd7d7: mov r10, qword ptr [rbp - 0x18]
    r10 = v2815;

    // 0x1429cd7de: mov r8, qword ptr [rbp - 0x60]
    r8 = v2866;

    // 0x1429cd7ef: sub rcx, r9
    rcx = t97;

    // 0x1429cd7fd: mov rax, rsi
    rax = v7208;

    // 0x1429cd800: sub rax, r9
    rax = t98;

    // 0x1429cd803: sub rax, rcx
    rax = v7268;

    // 0x1429cd806: mov rbx, rcx
    rbx = v7262;

    // 0x1429cd817: mov rsi, r13
    rsi = v7157;

    // 0x1429cd81a: xor rsi, rdx
    rsi = v7297;

    // 0x1429cd821: mov rcx, rsi
    rcx = v7308;

    // 0x1429cd828: mov r12, rsi
    r12 = v7308;

    // 0x1429cd83c: add r11, rax
    r11 = t99;

    // 0x1429cd850: mov rsi, r13
    rsi = v7157;

    // 0x1429cd853: xor rsi, rax
    rsi = v7358;

    // 0x1429cd85a: mov rcx, rsi
    rcx = v7369;

    // 0x1429cd861: mov rdi, rsi
    rdi = v7369;

    // 0x1429cd872: mov rax, qword ptr [rbp - 0xe8]
    rax = v3609;

    // 0x1429cd88a: mov r14, qword ptr [rbp - 0x70]
    r14 = v2834;

    // 0x1429cd895: add rsi, r9
    rsi = v7147;

    // 0x1429cd8a2: sub r8, rsi
    r8 = t100;

    // 0x1429cd8d3: mov rdx, r13
    rdx = v7157;

    // 0x1429cd8d6: xor rdx, r12
    rdx = v7518;

    // 0x1429cd8dd: mov rcx, rdx
    rcx = v7529;

    // 0x1429cd8e4: mov rax, rdx
    rax = v7529;

    // 0x1429cd8ee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4666;

    // 0x1429cd8f2: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4694;

    // 0x1429cd8ff: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4800;

    // 0x1429cd906: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4828;

    // 0x1429cd92a: mov rax, qword ptr [rbp - 0xb8]
    rax = v4931;

    // 0x1429cd931: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4959;

    // 0x1429cd938: mov rax, qword ptr [rcx + rax]
    rax = v6852;

    // 0x1429cd943: mov rax, qword ptr [rbp - 0xa8]
    rax = v5056;

    // 0x1429cd94a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5084;

    // 0x1429cd951: mov rax, qword ptr [rcx + rax]
    rax = v6852;

    // 0x1429cd95c: mov rax, qword ptr [rbp - 0x88]
    rax = v5190;

    // 0x1429cd963: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5218;

    // 0x1429cd967: mov rax, qword ptr [rcx + rax]
    rax = v6852;

    // 0x1429cd972: mov rax, qword ptr [rbp - 0x78]
    rax = v5324;

    // 0x1429cd976: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v5352;

    // 0x1429cd97d: mov rax, qword ptr [rcx + rax]
    rax = v6852;

    // 0x1429cd988: mov rax, qword ptr [rbp - 0x1d8]
    rax = v5449;

    // 0x1429cd98f: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v5477;

    // 0x1429cd996: mov rax, qword ptr [rcx + rax]
    rax = v6852;

    // 0x1429cd99e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v5574;

    // 0x1429cd9a5: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5602;

    // 0x1429cd9ac: mov rax, qword ptr [rcx + rax]
    rax = v6852;

    // 0x1429cd9b7: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5708;

    // 0x1429cd9be: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5747;

    // 0x1429cd9c5: mov rax, qword ptr [rcx + rax]
    rax = v6852;

    // 0x1429cd9d0: mov rax, qword ptr [rbp - 0x178]
    rax = v5850;

    // 0x1429cd9d7: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5878;

    // 0x1429cd9f5: mov r15, r13
    r15 = v7157;

    // 0x1429cd9f8: xor r15, r10
    r15 = v7729;

    // 0x1429cd9ff: mov rcx, r15
    rcx = v7740;

    // 0x1429cda06: mov r12, r15
    r12 = v7740;

    // 0x1429cda10: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6263;

    // 0x1429cda17: mov rax, qword ptr [rcx + rax]
    rax = v6852;

    // 0x1429cda29: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6044;

    // 0x1429cda30: mov rbx, qword ptr [rbp - 0x160]
    rbx = v6278;

    // 0x1429cda42: mov rax, qword ptr [rbp - 0x48]
    rax = v7505;

    // 0x1429cda73: xor r13, rax
    r13 = v7865;

    // 0x1429cda7a: mov rcx, r13
    rcx = v7874;

    // 0x1429cda81: mov r12, r13
    r12 = v7874;

    // 0x1429cda95: sub r12, r9
    r12 = t101;

    // 0x1429cda98: sub r12, qword ptr [rbp - 0x10]
    r12 = v7921;

    // 0x1429cda9c: sub r12, r11
    r12 = v7929;

    // 0x1429cda9f: sub r12, r8
    r12 = v7937;

    // 0x1429cdaac: add rax, r12
    rax = t102;

    // 0x1429cdaaf: add rsi, qword ptr [rbp - 0x58]
    rsi = t103;

    // 0x1429cdab3: add rsi, r8
    rsi = v7963;

    // 0x1429cdac0: add rcx, rsi
    rcx = t104;

    // 0x1429cdad1: add rcx, rax
    rcx = v7981;

    // 0x1429cdae2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6668;

    // 0x1429cdae9: imul rcx, rdx
    rcx = t105;

    // 0x1429cdaed: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6811;

    // 0x1429cdaf4: sub rdx, rdi
    rdx = t106;

    // 0x1429cdaf7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6410;

    // 0x1429cdafb: imul rsi, rdx
    rsi = t107;

    // 0x1429cdaff: mov rax, qword ptr [rbp - 0x28]
    rax = v6561;

    // 0x1429cdb03: or rax, qword ptr [rbp - 0x20]
    rax = v7068;

    // 0x1429cdb0b: lea r15, [rdi + rsi]
    r15 = t108;

    // 0x1429cdb0f: sub rcx, r15
    rcx = t109;

    // 0x1429cdb16: add rsi, rcx
    rsi = v8052;

    // 0x1429cdb19: sub rdx, rsi
    rdx = t110;

    // 0x1429cdb26: mov rax, qword ptr [rbp - 0x18]
    rax = v2815;

    // 0x1429cdb2d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2985;

    // 0x1429cdb31: sub rsi, r15
    rsi = t111;

    // 0x1429cdb34: add rsi, rdi
    rsi = t112;

    // 0x1429cdb44: mov rbx, qword ptr [rbp - 0x150]
    rbx = v6438;

    // 0x1429cdb4b: sub rbx, rdi
    rbx = t113;

    // 0x1429cdb58: add rbx, r9
    rbx = t114;

    // 0x1429cdb6c: mov r14, qword ptr [rbp - 0xe8]
    r14 = v7411;

    // 0x1429cdb73: or r8, r14
    r8 = v8175;

    // 0x1429cdb7d: imul r8, rbx
    r8 = v8156;

    // 0x1429cdb81: mov r12, qword ptr [rbp - 0x110]
    r12 = v6798;

    // 0x1429cdb88: sub r12, r8
    r12 = t115;

    // 0x1429cdb8b: sub r12, rdi
    r12 = t116;

    // 0x1429cdb8e: add r12, r9
    r12 = t117;

    // 0x1429cdb91: mov r10, qword ptr [rbp - 0x30]
    r10 = v7464;

    // 0x1429cdb99: sub rbx, r12
    rbx = v8156;

    // 0x1429cdb9f: add r8, rdi
    r8 = t118;

    // 0x1429cdba2: sub rdi, r15
    rdi = t119;

    // 0x1429cdba5: sub rdi, rcx
    rdi = v8262;

    // 0x1429cdbb2: add rdi, r13
    rdi = t120;

    // 0x1429cdbb5: mov r9, qword ptr [rbp - 0x40]
    r9 = v7249;

    // 0x1429cdbbd: sub rdx, rdi
    rdx = v8098;

    // 0x1429cdbc0: mov r11, rdx
    r11 = v8294;

    // 0x1429cdbc7: sub rsi, rcx
    rsi = v8127;

    // 0x1429cdbca: sub rsi, rdi
    rsi = v8308;

    // 0x1429cdbcd: sub rsi, r11
    rsi = v8316;

    // 0x1429cdbda: add rax, rsi
    rax = t121;

    // 0x1429cdbdd: add rcx, r15
    rcx = v8076;

    // 0x1429cdbe0: add rcx, rdi
    rcx = v8342;

    // 0x1429cdbe3: sub rdx, r11
    rdx = v8294;

    // 0x1429cdbe6: add rcx, r11
    rcx = v8350;

    // 0x1429cdbe9: mov rsi, r10
    rsi = v8232;

    // 0x1429cdbf0: sub rdx, rax
    rdx = v8358;

    // 0x1429cdbf3: add rcx, rax
    rcx = v8366;

    // 0x1429cdbf6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7991;

    // 0x1429cdbfe: add rcx, rdx
    rcx = v8388;

    // 0x1429cdc01: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2673;

    // 0x1429cdc08: mov rax, qword ptr [rbp - 0x10]
    rax = v8013;

    // 0x1429cdc13: add r8, r12
    r8 = v8254;

    // 0x1429cdc16: add r8, r13
    r8 = t122;

    // 0x1429cdc1d: add r8, rbx
    r8 = v8444;

    // 0x1429cdc24: mov r13b, byte ptr [rbp - 3]
    r13 = t123;

    // 0x1429cdc28: mov eax, r13d
    rax = t124;

    // 0x1429cdc2b: mov r15b, byte ptr [rbp - 2]
    r15 = t125;

    // 0x1429cdc2f: or al, r15b
    rax = t126;

    // 0x1429cdc32: mov r12b, byte ptr [rbp - 4]
    r12 = t127;

    // 0x1429cdc36: mov ecx, r12d
    rcx = t128;

    // 0x1429cdc3c: or cl, dl
    rcx = t129;

    // 0x1429cdc3e: or cl, al
    rcx = t130;

    // 0x1429cdc40: mov rax, qword ptr [rbp - 0x180]
    rax = v6681;

    // 0x1429cdc47: mov r11, qword ptr [rbp - 0x80]
    r11 = v7670;

    // 0x1429cdc4b: sub rax, r11
    rax = v8510;

    // 0x1429cdc4e: mov r8, r9
    r8 = v8288;

    // 0x1429cdc51: or r8, rsi
    r8 = v8374;

    // 0x1429cdc54: or r8, rdi
    r8 = v8396;

    // 0x1429cdc57: or r8, r14
    r8 = v8182;

    // 0x1429cdc62: and cl, bl
    rcx = t131;

    // 0x1429cdc64: movzx edi, cl
    rdi = t132;

    // 0x1429cdc67: or rdi, r8
    rdi = v8567;

    // 0x1429cdc6a: imul rax, rdi
    rax = t133;

    // 0x1429cdc6e: add rax, r11
    rax = v8576;

    // 0x1429cdc75: mov rax, qword ptr [rbp - 0x108]
    rax = v6694;

    // 0x1429cdc7c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7704;

    // 0x1429cdc83: sub rax, rcx
    rax = v8599;

    // 0x1429cdc86: imul rax, rdi
    rax = t134;

    // 0x1429cdc8a: add rax, rcx
    rax = v8611;

    // 0x1429cdc9b: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6720;

    // 0x1429cdca2: sub rdx, r11
    rdx = v8638;

    // 0x1429cdcaa: mov r9, qword ptr [rbp - 0x190]
    r9 = v6707;

    // 0x1429cdcb1: sbb r9, rsi
    r9 = v8650;

    // 0x1429cdcc0: mov rax, qword ptr [rbp - 0x60]
    rax = v2866;

    // 0x1429cdcce: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2834;

    // 0x1429cdcea: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7505;

    // 0x1429cdcf2: mov rbx, rcx
    rbx = v8739;

    // 0x1429cdcf5: mov eax, r12d
    rax = t135;

    // 0x1429cdcf8: or al, r15b
    rax = t136;

    // 0x1429cdcfb: or r13b, byte ptr [rbp - 1]
    r13 = t137;

    // 0x1429cdcff: or r13b, al
    r13 = t138;

    // 0x1429cdd02: and r13b, byte ptr [rbp - 8]
    r13 = t139;

    // 0x1429cdd06: movzx ecx, r13b
    rcx = t140;

    // 0x1429cdd0a: or rcx, rbx
    rcx = v8781;

    // 0x1429cdd11: mov rax, rcx
    rax = v8783;

    // 0x1429cdd17: add rdx, r9
    rdx = v8790;

    // 0x1429cdd1a: add rax, r11
    rax = v8636;

    // 0x1429cdd28: mov rax, qword ptr [rbp - 0x1b8]
    rax = v6733;

    // 0x1429cdd2f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7653;

    // 0x1429cdd36: sub rax, rdx
    rax = v8847;

    // 0x1429cdd39: imul rax, rdi
    rax = t141;

    // 0x1429cdd3d: add rax, rdx
    rax = v8859;

    // 0x1429cdd47: mov r12, r10
    r12 = v8410;

    // 0x1429cdd59: imul rax, rdi
    rax = t142;

    // 0x1429cdd5d: add rax, qword ptr [rbp - 0x118]
    rax = t143;

    // 0x1429cdd6e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v6759;

    // 0x1429cdd75: sub rdx, r9
    rdx = v8906;

    // 0x1429cdd7d: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v6746;

    // 0x1429cdd84: sbb rbx, r10
    rbx = v8918;

    // 0x1429cdd8f: mov rax, rcx
    rax = v8783;

    // 0x1429cdd95: mov rsi, rax
    rsi = v8941;

    // 0x1429cdd9c: add rdx, rbx
    rdx = v8948;

    // 0x1429cdd9f: add rsi, r9
    rsi = v8904;

    // 0x1429cddb7: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v6785;

    // 0x1429cddbe: sub rdx, r9
    rdx = v8991;

    // 0x1429cddc6: mov rax, qword ptr [rbp - 0x1e8]
    rax = v6772;

    // 0x1429cddcd: sbb rax, r10
    rax = v9003;

    // 0x1429cddd4: mov rbx, rax
    rbx = v9013;

    // 0x1429cddd7: mov rax, rcx
    rax = v8783;

    // 0x1429cdddd: add rdx, rbx
    rdx = v9017;

    // 0x1429cdde0: add rax, r9
    rax = v8989;

    // 0x1429cde08: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3238;

    // 0x1429cde13: mov rsi, qword ptr [rbp - 0x218]
    rsi = v4278;

    // 0x1429cde1d: mov rdx, rcx
    rdx = v9093;

    // 0x1429cde20: mov r9, qword ptr [rbp - 0x50]
    r9 = v6410;

    // 0x1429cde24: imul rdx, r9
    rdx = t144;

    // 0x1429cde2b: add rsi, rdx
    rsi = t145;

    // 0x1429cde2e: sub rax, rdx
    rax = t146;

    // 0x1429cde31: sub rcx, rdx
    rcx = t147;

    // 0x1429cde34: mov r10, qword ptr [rbp - 0x28]
    r10 = v8058;

    // 0x1429cde3c: add rsi, rax
    rsi = v9117;

    // 0x1429cde3f: sub rcx, rax
    rcx = v9133;

    // 0x1429cde46: add rcx, rsi
    rcx = v9147;

    // 0x1429cde51: mov rax, qword ptr [rbp - 0x110]
    rax = v6798;

    // 0x1429cde58: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7687;

    // 0x1429cde5f: sub rax, rcx
    rax = v9186;

    // 0x1429cde62: imul rax, rdi
    rax = t148;

    // 0x1429cde66: add rax, rcx
    rax = v9198;

    // 0x1429cde71: mov rax, qword ptr [rbp - 0x100]
    rax = v6811;

    // 0x1429cde78: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7619;

    // 0x1429cde7f: sub rax, rcx
    rax = v9221;

    // 0x1429cde82: imul rax, rdi
    rax = t149;

    // 0x1429cde86: add rax, rcx
    rax = v9233;

    // 0x1429cde91: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6824;

    // 0x1429cde98: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7602;

    // 0x1429cde9f: sub rax, rcx
    rax = v9256;

    // 0x1429cdea2: imul rax, rdi
    rax = t150;

    // 0x1429cdea6: add rax, rcx
    rax = v9268;

    // 0x1429cdeb1: mov rax, qword ptr [rbp - 0x128]
    rax = v2792;

    // 0x1429cdeb8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7636;

    // 0x1429cdebf: sub rax, rcx
    rax = v9291;

    // 0x1429cdec2: imul rax, rdi
    rax = t151;

    // 0x1429cdec6: add rax, rcx
    rax = v9303;

    // 0x1429cded1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6694;

    // 0x1429cded8: mov rdx, qword ptr [rbp - 0x200]
    rdx = v6837;

    // 0x1429cdedf: sub rdx, rcx
    rdx = t152;

    // 0x1429cdee2: mov rax, qword ptr [rbp - 0xd8]
    rax = v8184;

    // 0x1429cdee9: imul rax, rdx
    rax = v9330;

    // 0x1429cdeed: add rcx, rax
    rcx = t153;

    // 0x1429cdef0: sub rdx, rax
    rdx = t154;

    // 0x1429cdef3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7771;

    // 0x1429cdefa: mov rax, rdi
    rax = v9360;

    // 0x1429cdefd: sub rax, rcx
    rax = t155;

    // 0x1429cdf00: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7464;

    // 0x1429cdf08: add rcx, rax
    rcx = v9344;

    // 0x1429cdf0b: sub rdx, rax
    rdx = v9352;

    // 0x1429cdf0e: mov r11, qword ptr [rbp - 0x38]
    r11 = v7991;

    // 0x1429cdf16: add rdx, rcx
    rdx = v9378;

    // 0x1429cdf21: mov rdx, qword ptr [rbp - 0x208]
    rdx = v6293;

    // 0x1429cdf28: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6655;

    // 0x1429cdf2c: lea rax, [rsi + rdx]
    rax = t156;

    // 0x1429cdf30: sub rdi, rax
    rdi = t157;

    // 0x1429cdf3d: add rcx, rdi
    rcx = t158;

    // 0x1429cdf40: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7208;

    // 0x1429cdf47: sub rdi, rdx
    rdi = t159;

    // 0x1429cdf4e: mov r8, r10
    r8 = v9141;

    // 0x1429cdf51: sub rdi, rcx
    rdi = v9445;

    // 0x1429cdf5e: add rdx, rdi
    rdx = t160;

    // 0x1429cdf61: add rcx, rax
    rcx = v9423;

    // 0x1429cdf6e: add rax, rcx
    rax = t161;

    // 0x1429cdf75: add rax, rdx
    rax = v9487;

    // 0x1429cdfad: add rax, qword ptr [rbp - 0x98]
    rax = t162;

    // 0x1429cdfb9: mov r10, qword ptr [rbp - 0x210]
    r10 = v4327;

    // 0x1429cdfc0: mov rdx, rsi
    rdx = v9421;

    // 0x1429cdfd3: add rcx, rax
    rcx = v9576;

    // 0x1429cdfe8: imul rax, r9
    rax = t163;

    // 0x1429cdff6: imul rdx, r9
    rdx = t164;

    // 0x1429ce004: add rcx, rdx
    rcx = t165;

    // 0x1429ce00b: sub rdx, rcx
    rdx = v9611;

    // 0x1429ce018: add rsi, rdx
    rsi = t166;

    // 0x1429ce020: sub rdx, rsi
    rdx = v9629;

    // 0x1429ce02d: add rdi, rdx
    rdi = t167;

    // 0x1429ce034: sub rdx, rdi
    rdx = v9651;

    // 0x1429ce041: add r8, rdx
    r8 = t168;

    // 0x1429ce048: sub rdx, r8
    rdx = v9673;

    // 0x1429ce055: add r9, rdx
    r9 = t169;

    // 0x1429ce05c: add rax, r10
    rax = t170;

    // 0x1429ce05f: add rax, rcx
    rax = v9717;

    // 0x1429ce062: add rax, rsi
    rax = v9725;

    // 0x1429ce065: add rax, rdi
    rax = v9733;

    // 0x1429ce068: add rax, r8
    rax = v9741;

    // 0x1429ce06b: add rax, r9
    rax = v9749;

    // 0x1429ce078: add rcx, rax
    rcx = t171;

    // 0x1429ce07b: add rcx, qword ptr [rbp - 0x10]
    rcx = t172;

    // 0x1429ce086: pop rbp
    rbp = v2057;

    // 0x14048e236: mov rsp, r12
    rsp = v8882;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8402;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8456;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8580;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8615;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8863;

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
    rax = v9167;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9202;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9237;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9272;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9307;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9400;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048e246: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feecf = t194;
    *(uint8_t*)0x7fff001feece = t195;
    *(uint8_t*)0x7fff001feecd = t196;
    *(uint8_t*)0x7fff001feecc = t197;
    *(uint8_t*)0x7fff001feecb = t198;
    *(uint8_t*)0x7fff001feeca = t199;
    *(uint8_t*)0x7fff001feec9 = t200;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001fef2f = t208;
    *(uint8_t*)0x7fff001fef2e = t209;
    *(uint8_t*)0x7fff001fef2d = t210;
    *(uint8_t*)0x7fff001fef2c = t211;
    *(uint8_t*)0x7fff001fef2b = t212;
    *(uint8_t*)0x7fff001fef2a = t213;
    *(uint8_t*)0x7fff001fef29 = t214;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t215;
    *(uint8_t*)0x7fff001fef3e = t216;
    *(uint8_t*)0x7fff001fef3d = t217;
    *(uint8_t*)0x7fff001fef3c = t218;
    *(uint8_t*)0x7fff001fef3b = t219;
    *(uint8_t*)0x7fff001fef3a = t220;
    *(uint8_t*)0x7fff001fef39 = t221;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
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
    *(uint8_t*)0x7fff001fefb7 = t250;
    *(uint8_t*)0x7fff001fefb6 = t251;
    *(uint8_t*)0x7fff001fefb5 = t252;
    *(uint8_t*)0x7fff001fefb4 = t253;
    *(uint8_t*)0x7fff001fefb3 = t254;
    *(uint8_t*)0x7fff001fefb2 = t255;
    *(uint8_t*)0x7fff001fefb1 = t256;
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

    // 0x1403f0873: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429f09fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429f0a0f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429cca9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429ccaae: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t257;
    *(uint8_t*)0x7fff001fed0e = t258;
    *(uint8_t*)0x7fff001fed0d = t259;
    *(uint8_t*)0x7fff001fed0c = t260;
    *(uint8_t*)0x7fff001fed0b = t261;
    *(uint8_t*)0x7fff001fed0a = t262;
    *(uint8_t*)0x7fff001fed09 = t263;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1429ccad3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x36aee9e0a76c598e;

    // 0x1429ccadd: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2834;

    // 0x1429ccaed: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc4e2cd3059076ca4;

    // 0x1429ccaf4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2866;

    // 0x1429ccb02: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc4e2cd3059076ca3;

    // 0x1429ccb18: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x1429ccb33: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf277295cc74b8823;

    // 0x1429ccb36: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1429ccb46: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf277295cc74b8824;

    // 0x1429ccb49: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0xa;
    *(uint8_t*)0x7fff001fee1e = 0xa7;
    *(uint8_t*)0x7fff001fee1d = 0x2c;
    *(uint8_t*)0x7fff001fee1c = 0x79;
    *(uint8_t*)0x7fff001fee1b = 0xf8;
    *(uint8_t*)0x7fff001fee1a = 0x59;
    *(uint8_t*)0x7fff001fee19 = 0x1b;
    *(uint64_t*)0x7fff001fee18 = v2815;

    // 0x1429ccb54: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2970;

    // 0x1429ccb7a: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x49;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint32_t*)0x7fff001fee28 = 0x49f000;

    // 0x1429ccb8b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x9e;
    *(uint8_t*)0x7fff001fed1e = 0xc3;
    *(uint8_t*)0x7fff001fed1d = 0x35;
    *(uint8_t*)0x7fff001fed1c = 0x9e;
    *(uint8_t*)0x7fff001fed1b = 0x58;
    *(uint8_t*)0x7fff001fed1a = 0xc9;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2989;

    // 0x1429ccb96: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3037;

    // 0x1429ccba0: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x6b3cb1;

    // 0x1429ccba9: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x168;

    // 0x1429ccbc4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3118;

    // 0x1429ccbc8: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ccbe8: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2985;

    // 0x1429ccc98: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ccca1: mov dword ptr [rbp - 0xf4], ebx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x1429cccd9: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3367;

    // 0x1429ccce9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429cccf3: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x1;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1429ccd3b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ccd42: mov dword ptr [rbp - 0xec], r11d
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x1429ccd60: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3609;

    // 0x1429ccd92: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3238;

    // 0x1429ccdb6: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3728;

    // 0x1429ccde5: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1429cce34: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429cce3b: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x8ba93;

    // 0x1429cce84: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429cce99: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x13d63e;

    // 0x1429cced5: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0xfff2e305;

    // 0x1429cceea: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ccef6: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ccf50: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x40;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x3d;
    *(uint64_t*)0x7fff001fec20 = v4327;

    // 0x1429ccf57: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0xb4;
    *(uint8_t*)0x7fff001fec1e = 0x73;
    *(uint8_t*)0x7fff001fec1d = 0xee;
    *(uint8_t*)0x7fff001fec1c = 0x7a;
    *(uint8_t*)0x7fff001fec1b = 0xc7;
    *(uint8_t*)0x7fff001fec1a = 0xc8;
    *(uint8_t*)0x7fff001fec19 = 0xba;
    *(uint64_t*)0x7fff001fec18 = v4278;

    // 0x1429ccf7f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4399;

    // 0x1429ccf9e: cmp edi, eax
    *(bytes<0>*)<sym> = 0x49f000;

    // 0x1429ccfb7: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x6b3cb1;

    // 0x1429ccfdd: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4519;

    // 0x1429ccffd: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4560;

    // 0x1429cd012: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x49f000;

    // 0x1429cd028: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x6b3cb1;

    // 0x1429cd041: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4666;

    // 0x1429cd04f: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4694;

    // 0x1429cd064: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x49f000;

    // 0x1429cd07a: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x6b3cb1;

    // 0x1429cd093: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4800;

    // 0x1429cd0a4: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4828;

    // 0x1429cd0bd: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x1c8;

    // 0x1429cd0d5: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429cd0e8: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4931;

    // 0x1429cd0f9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4959;

    // 0x1429cd10a: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x1d0;

    // 0x1429cd11f: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429cd132: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v5056;

    // 0x1429cd143: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x61;
    *(uint8_t*)0x7fff001fed96 = 0x3d;
    *(uint8_t*)0x7fff001fed95 = 0x4a;
    *(uint8_t*)0x7fff001fed94 = 0x60;
    *(uint8_t*)0x7fff001fed93 = 0xa7;
    *(uint8_t*)0x7fff001fed92 = 0x55;
    *(uint8_t*)0x7fff001fed91 = 0xfb;
    *(uint64_t*)0x7fff001fed90 = v5084;

    // 0x1429cd158: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x49f000;

    // 0x1429cd16e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x6b3cb1;

    // 0x1429cd187: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5190;

    // 0x1429cd198: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5218;

    // 0x1429cd1aa: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x49f000;

    // 0x1429cd1c0: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x6b3cb1;

    // 0x1429cd1d9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x9e;
    *(uint8_t*)0x7fff001fedbe = 0xc3;
    *(uint8_t*)0x7fff001fedbd = 0x35;
    *(uint8_t*)0x7fff001fedbc = 0x9e;
    *(uint64_t*)0x7fff001fedb8 = v5324;

    // 0x1429cd1e7: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x61;
    *(uint8_t*)0x7fff001fec46 = 0x3d;
    *(uint8_t*)0x7fff001fec45 = 0x4a;
    *(uint8_t*)0x7fff001fec44 = 0x60;
    *(uint8_t*)0x7fff001fec43 = 0xa7;
    *(uint8_t*)0x7fff001fec42 = 0x55;
    *(uint8_t*)0x7fff001fec41 = 0xfb;
    *(uint64_t*)0x7fff001fec40 = v5352;

    // 0x1429cd1f8: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x1e8;

    // 0x1429cd20d: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429cd220: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x9e;
    *(uint8_t*)0x7fff001fec5e = 0xc3;
    *(uint8_t*)0x7fff001fec5d = 0x35;
    *(uint8_t*)0x7fff001fec5c = 0x9e;
    *(uint8_t*)0x7fff001fec5b = 0x58;
    *(uint8_t*)0x7fff001fec5a = 0xc9;
    *(uint8_t*)0x7fff001fec59 = 0xf1;
    *(uint64_t*)0x7fff001fec58 = v5449;

    // 0x1429cd231: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x61;
    *(uint8_t*)0x7fff001fec66 = 0x3d;
    *(uint8_t*)0x7fff001fec65 = 0x4a;
    *(uint8_t*)0x7fff001fec64 = 0x60;
    *(uint8_t*)0x7fff001fec63 = 0xa7;
    *(uint8_t*)0x7fff001fec62 = 0x55;
    *(uint8_t*)0x7fff001fec61 = 0xfb;
    *(uint64_t*)0x7fff001fec60 = v5477;

    // 0x1429cd242: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x1f0;

    // 0x1429cd257: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429cd26a: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x9e;
    *(uint8_t*)0x7fff001fec86 = 0xc3;
    *(uint8_t*)0x7fff001fec85 = 0x35;
    *(uint8_t*)0x7fff001fec84 = 0x9e;
    *(uint8_t*)0x7fff001fec83 = 0x58;
    *(uint8_t*)0x7fff001fec82 = 0xc9;
    *(uint8_t*)0x7fff001fec81 = 0xf1;
    *(uint64_t*)0x7fff001fec80 = v5574;

    // 0x1429cd27b: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x61;
    *(uint8_t*)0x7fff001fec8e = 0x3d;
    *(uint8_t*)0x7fff001fec8d = 0x4a;
    *(uint8_t*)0x7fff001fec8c = 0x60;
    *(uint8_t*)0x7fff001fec8b = 0xa7;
    *(uint8_t*)0x7fff001fec8a = 0x55;
    *(uint8_t*)0x7fff001fec89 = 0xfb;
    *(uint64_t*)0x7fff001fec88 = v5602;

    // 0x1429cd290: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x49f000;

    // 0x1429cd2a7: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x6b3cb1;

    // 0x1429cd2c0: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = 0x9e;
    *(uint8_t*)0x7fff001fec96 = 0xc3;
    *(uint8_t*)0x7fff001fec95 = 0x35;
    *(uint8_t*)0x7fff001fec94 = 0x9e;
    *(uint8_t*)0x7fff001fec93 = 0x58;
    *(uint8_t*)0x7fff001fec92 = 0xc9;
    *(uint8_t*)0x7fff001fec91 = 0xf1;
    *(uint64_t*)0x7fff001fec90 = v5708;

    // 0x1429cd2dd: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x61;
    *(uint8_t*)0x7fff001fec9e = 0x3d;
    *(uint8_t*)0x7fff001fec9d = 0x4a;
    *(uint8_t*)0x7fff001fec9c = 0x60;
    *(uint8_t*)0x7fff001fec9b = 0xa7;
    *(uint8_t*)0x7fff001fec9a = 0x55;
    *(uint8_t*)0x7fff001fec99 = 0xfa;
    *(uint64_t*)0x7fff001fec98 = v5747;

    // 0x1429cd2e6: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x49f000;

    // 0x1429cd2fe: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x6b3cb1;

    // 0x1429cd31c: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x9e;
    *(uint8_t*)0x7fff001fecbe = 0xc3;
    *(uint8_t*)0x7fff001fecbd = 0x35;
    *(uint8_t*)0x7fff001fecbc = 0x9e;
    *(uint8_t*)0x7fff001fecbb = 0x58;
    *(uint8_t*)0x7fff001fecba = 0xc9;
    *(uint8_t*)0x7fff001fecb9 = 0xf2;
    *(uint64_t*)0x7fff001fecb8 = v5850;

    // 0x1429cd32a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x61;
    *(uint8_t*)0x7fff001fecc6 = 0x3d;
    *(uint8_t*)0x7fff001fecc5 = 0x4a;
    *(uint8_t*)0x7fff001fecc4 = 0x60;
    *(uint8_t*)0x7fff001fecc3 = 0xa7;
    *(uint8_t*)0x7fff001fecc2 = 0x55;
    *(uint8_t*)0x7fff001fecc1 = 0xfa;
    *(uint64_t*)0x7fff001fecc0 = v5878;

    // 0x1429cd3ce: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0xd9;
    *(uint8_t*)0x7fff001fecce = 0x6f;
    *(uint8_t*)0x7fff001feccd = 0x5b;
    *(uint8_t*)0x7fff001feccc = 0x67;
    *(uint8_t*)0x7fff001feccb = 0x6c;
    *(uint8_t*)0x7fff001fecca = 0x95;
    *(uint8_t*)0x7fff001fecc9 = 0x65;
    *(uint64_t*)0x7fff001fecc8 = v6044;

    // 0x1429cd48b: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6263;

    // 0x1429cd496: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6278;

    // 0x1429cd4a0: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t271;
    *(uint8_t*)0x7fff001fec2e = t272;
    *(uint8_t*)0x7fff001fec2d = t273;
    *(uint8_t*)0x7fff001fec2c = t274;
    *(uint8_t*)0x7fff001fec2b = t275;
    *(uint8_t*)0x7fff001fec2a = t276;
    *(uint8_t*)0x7fff001fec29 = t277;
    *(uint64_t*)0x7fff001fec28 = v6293;

    // 0x1429cd4f6: cmp r10, rax
    *(bytes<0>*)<sym> = t278;

    // 0x1429cd501: and eax, esi
    *(bytes<0>*)<sym> = t279;

    // 0x1429cd506: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t280;
    *(uint8_t*)0x7fff001fede6 = t281;
    *(uint8_t*)0x7fff001fede5 = t282;
    *(uint8_t*)0x7fff001fede4 = t283;
    *(uint8_t*)0x7fff001fede3 = t284;
    *(uint8_t*)0x7fff001fede2 = t285;
    *(uint8_t*)0x7fff001fede1 = t286;
    *(uint64_t*)0x7fff001fede0 = v6410;

    // 0x1429cd58b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6561;

    // 0x1429cd5b0: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t287;
    *(uint8_t*)0x7fff001fee2c = t287;

    // 0x1429cd5df: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x7f;
    *(uint8_t*)0x7fff001fedde = 0xd5;
    *(uint8_t*)0x7fff001feddd = 0xf2;
    *(uint8_t*)0x7fff001feddc = 0x5;
    *(uint8_t*)0x7fff001feddb = 0xbc;
    *(uint8_t*)0x7fff001fedda = 0x89;
    *(uint8_t*)0x7fff001fedd9 = 0xf4;
    *(uint64_t*)0x7fff001fedd8 = v6655;

    // 0x1429cd5e7: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t288;
    *(uint8_t*)0x7fff001fecee = t289;
    *(uint8_t*)0x7fff001feced = t290;
    *(uint8_t*)0x7fff001fecec = t291;
    *(uint8_t*)0x7fff001feceb = t292;
    *(uint8_t*)0x7fff001fecea = t293;
    *(uint8_t*)0x7fff001fece9 = t294;
    *(uint64_t*)0x7fff001fece8 = v6668;

    // 0x1429cd5f2: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v6681;

    // 0x1429cd5fd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t295;
    *(uint8_t*)0x7fff001fed2e = t296;
    *(uint8_t*)0x7fff001fed2d = t297;
    *(uint8_t*)0x7fff001fed2c = t298;
    *(uint8_t*)0x7fff001fed2b = t299;
    *(uint8_t*)0x7fff001fed2a = t300;
    *(uint8_t*)0x7fff001fed29 = t301;
    *(uint64_t*)0x7fff001fed28 = v6694;

    // 0x1429cd608: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6707;

    // 0x1429cd613: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6720;

    // 0x1429cd621: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t302;
    *(uint8_t*)0x7fff001fec7e = t303;
    *(uint8_t*)0x7fff001fec7d = t304;
    *(uint8_t*)0x7fff001fec7c = t305;
    *(uint8_t*)0x7fff001fec7b = t306;
    *(uint8_t*)0x7fff001fec7a = t307;
    *(uint8_t*)0x7fff001fec79 = t308;
    *(uint64_t*)0x7fff001fec78 = v6733;

    // 0x1429cd62f: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6746;

    // 0x1429cd63d: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6759;

    // 0x1429cd64b: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6772;

    // 0x1429cd659: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6785;

    // 0x1429cd667: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t309;
    *(uint8_t*)0x7fff001fed26 = t310;
    *(uint8_t*)0x7fff001fed25 = t311;
    *(uint8_t*)0x7fff001fed24 = t312;
    *(uint8_t*)0x7fff001fed23 = t313;
    *(uint8_t*)0x7fff001fed22 = t314;
    *(uint8_t*)0x7fff001fed21 = t315;
    *(uint64_t*)0x7fff001fed20 = v6798;

    // 0x1429cd675: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t316;
    *(uint8_t*)0x7fff001fed36 = t317;
    *(uint8_t*)0x7fff001fed35 = t318;
    *(uint8_t*)0x7fff001fed34 = t319;
    *(uint8_t*)0x7fff001fed33 = t320;
    *(uint8_t*)0x7fff001fed32 = t321;
    *(uint8_t*)0x7fff001fed31 = t322;
    *(uint64_t*)0x7fff001fed30 = v6811;

    // 0x1429cd683: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t323;
    *(uint8_t*)0x7fff001fec3e = t324;
    *(uint8_t*)0x7fff001fec3d = t325;
    *(uint8_t*)0x7fff001fec3c = t326;
    *(uint8_t*)0x7fff001fec3b = t327;
    *(uint8_t*)0x7fff001fec3a = t328;
    *(uint8_t*)0x7fff001fec39 = t329;
    *(uint64_t*)0x7fff001fec38 = v6824;

    // 0x1429cd691: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t330;
    *(uint8_t*)0x7fff001fec36 = t331;
    *(uint8_t*)0x7fff001fec35 = t332;
    *(uint8_t*)0x7fff001fec34 = t333;
    *(uint8_t*)0x7fff001fec33 = t334;
    *(uint8_t*)0x7fff001fec32 = t335;
    *(uint8_t*)0x7fff001fec31 = t336;
    *(uint64_t*)0x7fff001fec30 = v6837;

    // 0x1429cd6a3: mov qword ptr [rcx + r12], r10
    *(uint64_t*)0x7fff001fecf0 = v6852;

    // 0x1429cd6be: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t337;
    *(uint8_t*)0x7fff001fee2d = t337;

    // 0x1429cd6cf: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t338;
    *(uint8_t*)0x7fff001fece6 = t339;
    *(uint8_t*)0x7fff001fece5 = t340;
    *(uint8_t*)0x7fff001fece4 = t341;
    *(uint8_t*)0x7fff001fece3 = t342;
    *(uint8_t*)0x7fff001fece2 = t343;
    *(uint8_t*)0x7fff001fece1 = t344;
    *(uint64_t*)0x7fff001fece0 = v6438;

    // 0x1429cd700: mov qword ptr [rcx + rdx], r13
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6951;

    // 0x1429cd72e: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t345;
    *(uint8_t*)0x7fff001fee2e = t345;

    // 0x1429cd76b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7068;

    // 0x1429cd779: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t346;
    *(uint8_t*)0x7fff001fed9e = t347;
    *(uint8_t*)0x7fff001fed9d = t348;
    *(uint8_t*)0x7fff001fed9c = t349;
    *(uint8_t*)0x7fff001fed9b = t350;
    *(uint8_t*)0x7fff001fed9a = t351;
    *(uint8_t*)0x7fff001fed99 = t352;
    *(uint64_t*)0x7fff001fed98 = v7097;

    // 0x1429cd7d0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xa5;
    *(uint8_t*)0x7fff001feda6 = 0xaf;
    *(uint8_t*)0x7fff001feda5 = 0x6d;
    *(uint8_t*)0x7fff001feda4 = 0xbe;
    *(uint8_t*)0x7fff001feda3 = 0xe9;
    *(uint8_t*)0x7fff001feda2 = 0x94;
    *(uint8_t*)0x7fff001feda1 = 0x62;
    *(uint64_t*)0x7fff001feda0 = v7208;

    // 0x1429cd7f5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7249;

    // 0x1429cd809: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7262;

    // 0x1429cd87c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7411;

    // 0x1429cd8a8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7464;

    // 0x1429cd8bf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x96613db2340ff63a;

    // 0x1429cd8c5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7505;

    // 0x1429cd927: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf955a7639554cc99;

    // 0x1429cd93c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7602;

    // 0x1429cd955: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7619;

    // 0x1429cd96b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7636;

    // 0x1429cd981: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7653;

    // 0x1429cd99a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7670;

    // 0x1429cd9b0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7687;

    // 0x1429cd9c9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7704;

    // 0x1429cda1b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7771;

    // 0x1429cda37: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xd9;
    *(uint8_t*)0x7fff001fecf6 = 0x6f;
    *(uint8_t*)0x7fff001fecf5 = 0x5b;
    *(uint8_t*)0x7fff001fecf4 = 0x67;
    *(uint8_t*)0x7fff001fecf3 = 0x6c;
    *(uint8_t*)0x7fff001fecf2 = 0x95;
    *(uint8_t*)0x7fff001fecf1 = 0x65;
    *(uint64_t*)0x7fff001fecf0 = v7786;

    // 0x1429cda5e: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4d91224a1fbe9e02;

    // 0x1429cda66: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1429cdac9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7991;

    // 0x1429cdad4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t353;
    *(uint8_t*)0x7fff001fee26 = t354;
    *(uint8_t*)0x7fff001fee25 = t355;
    *(uint8_t*)0x7fff001fee24 = t356;
    *(uint8_t*)0x7fff001fee23 = t357;
    *(uint8_t*)0x7fff001fee22 = t358;
    *(uint8_t*)0x7fff001fee21 = t359;
    *(uint64_t*)0x7fff001fee20 = v8013;

    // 0x1429cdb07: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8058;

    // 0x1429cdb76: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8184;

    // 0x1429cdc0c: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t360;
    *(uint8_t*)0x7fff001fee46 = t361;
    *(uint8_t*)0x7fff001fee45 = t362;
    *(uint8_t*)0x7fff001fee44 = t363;
    *(uint8_t*)0x7fff001fee43 = t364;
    *(uint8_t*)0x7fff001fee42 = t365;
    *(uint8_t*)0x7fff001fee41 = t366;
    *(uint64_t*)0x7fff001fee40 = v8412;

    // 0x1429cdc0f: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v8402;

    // 0x1429cdc20: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
    *(uint64_t*)0x7fff001fee70 = v8456;

    // 0x1429cdc28: mov eax, r13d
    *(bytes<0>*)<sym> = t381;

    // 0x1429cdc36: mov ecx, r12d
    *(bytes<0>*)<sym> = t382;

    // 0x1429cdc64: movzx edi, cl
    *(bytes<0>*)<sym> = t383;
    *(bytes<0>*)<sym> = t384;

    // 0x1429cdc71: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t385;
    *(uint8_t*)0x7fff001fee8e = t386;
    *(uint8_t*)0x7fff001fee8d = t387;
    *(uint8_t*)0x7fff001fee8c = t388;
    *(uint8_t*)0x7fff001fee8b = t389;
    *(uint8_t*)0x7fff001fee8a = t390;
    *(uint8_t*)0x7fff001fee89 = t391;
    *(uint64_t*)0x7fff001fee88 = v8580;

    // 0x1429cdc8d: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t392;
    *(uint8_t*)0x7fff001fee96 = t393;
    *(uint8_t*)0x7fff001fee95 = t394;
    *(uint8_t*)0x7fff001fee94 = t395;
    *(uint8_t*)0x7fff001fee93 = t396;
    *(uint8_t*)0x7fff001fee92 = t397;
    *(uint8_t*)0x7fff001fee91 = t398;
    *(uint64_t*)0x7fff001fee90 = v8615;

    // 0x1429cdcf5: mov eax, r12d
    *(bytes<0>*)<sym> = t382;

    // 0x1429cdd06: movzx ecx, r13b
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x1429cdd20: mov qword ptr [r10 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8817;

    // 0x1429cdd24: mov qword ptr [r10 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8809;

    // 0x1429cdd40: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
    *(uint64_t*)0x7fff001feec8 = v8863;

    // 0x1429cdd87: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t408;
    *(uint8_t*)0x7fff001feeee = t409;
    *(uint8_t*)0x7fff001feeed = t410;
    *(uint8_t*)0x7fff001feeec = t411;
    *(uint8_t*)0x7fff001feeeb = t412;
    *(uint8_t*)0x7fff001feeea = t413;
    *(uint8_t*)0x7fff001feee9 = t414;
    *(uint64_t*)0x7fff001feee8 = v8894;

    // 0x1429cdda5: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8968;

    // 0x1429cdde6: mov qword ptr [r12 + 0xb0], rsi
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8960;

    // 0x1429cddee: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9042;

    // 0x1429cddf6: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9034;

    // 0x1429cde49: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t415;
    *(uint8_t*)0x7fff001fef36 = t416;
    *(uint8_t*)0x7fff001fef35 = t417;
    *(uint8_t*)0x7fff001fef34 = t418;
    *(uint8_t*)0x7fff001fef33 = t419;
    *(uint8_t*)0x7fff001fef32 = t420;
    *(uint8_t*)0x7fff001fef31 = t421;
    *(uint64_t*)0x7fff001fef30 = v9167;

    // 0x1429cde69: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v9202;

    // 0x1429cde89: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
    *(uint64_t*)0x7fff001fef60 = v9237;

    // 0x1429cdea9: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v9272;

    // 0x1429cdec9: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
    *(uint64_t*)0x7fff001fef98 = v9307;

    // 0x1429cdf19: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v9400;

    // 0x1429cdf78: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v9499;

    // 0x1429cdf9b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x29;
    *(uint8_t*)0x7fff001fefe6 = 0xa;
    *(uint8_t*)0x7fff001fefe5 = 0xd9;
    *(uint8_t*)0x7fff001fefe4 = 0x3c;
    *(uint8_t*)0x7fff001fefe3 = 0xa5;
    *(uint8_t*)0x7fff001fefe2 = 0x7b;
    *(uint8_t*)0x7fff001fefe1 = 0x6c;
    *(uint64_t*)0x7fff001fefe0 = v9529;

    // 0x1429cdfd6: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint8_t*)0x7fff001fefe9 = 0x8d;
    *(uint64_t*)0x7fff001fefe8 = v9584;

    // 0x14048e239: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x14048e23e;

    // 0x14048e246: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14048e24a;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t494;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t494;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t495;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t495;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t496;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t496;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t497;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t497;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t498;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t498;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t499;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t499;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t500;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t500;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t501;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t501;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t502;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t502;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t503;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t503;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;
```
