# Devirtualized pseudocode — chain driver_14048d0cd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048d0cd` |
| seed | `0x2f0d0e2142c3b980` |
| insns_emulated | `1501` |
| expected_insns | `1357` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1289 |
| raw mem_writes | 1894 |
| stmts after lifting | 3183 |
| constant-only writes before fold | 1888 |
| constant-only writes after fold  | 1888 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1160 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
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
   t92 = zext<?>(v7068)
   t93 = (v7059 ^ v7037)
   t94 = (v7087 * v7026)
   t95 = (v7094 ^ v6523)
   t96 = (v6589 + v6538)
   t97 = (v7124 - v7116)
   t98 = (v7134 + v7126)
   t99 = (v7136 * v7069)
  t100 = (v7144 + v7116)
  t101 = (v7240 - v7148)
  t102 = (v7267 - v7148)
  t103 = (v7269 - v7263)
  t104 = (v7338 + v7277)
  t105 = (v7285 + v7430)
  t106 = (v7445 + v7148)
  t107 = (v7455 - v7447)
  t108 = (v7915 - v7148)
  t109 = (v7922 - v7263)
  t110 = (v7930 - v7430)
  t111 = (v7938 - v7478)
  t112 = (v7954 + v7946)
  t113 = (v7447 + v6655)
  t114 = (v7964 + v7478)
  t115 = (v7980 + v7972)
  t116 = (v8033 * v8035)
  t117 = (v8035 - v8041)
  t118 = (v8051 * v8043)
  t119 = (v8057 | v7069)
  t120 = (v8041 + v8053)
  t121 = (v8037 - v8077)
  t122 = (v8079 * v8059)
  t123 = (v8053 + v8087)
  t124 = (v8043 - v8091)
  t125 = (v8118 - v8077)
  t126 = (v8120 + v8111)
  t127 = (v8145 - v8138)
  t128 = (v8147 + v8155)
  t129 = (v8207 - v8203)
  t130 = (v8209 - v8138)
  t131 = (v8217 + v8155)
  t132 = (v8157 - v8235)
  t133 = (v8239 - v8203)
  t134 = (v8203 + v8138)
  t135 = (v8138 - v8077)
  t136 = (v8263 - v8087)
  t137 = (v8271 + v8279)
  t138 = (v8099 - v8291)
  t139 = (v8128 - v8087)
  t140 = (v8309 - v8291)
  t141 = (v8317 - v8305)
  t142 = (v8333 + v8325)
  t143 = (v8087 + v8077)
  t144 = (v8343 + v8291)
  t145 = (v8295 - v8305)
  t146 = (v8351 + v8305)
  t147 = (v8359 - v8377)
  t148 = (v8367 + v8377)
  t149 = (v8255 + v8235)
  t150 = (v8437 + v8279)
  t151 = concat(0x651b376c407cbe, ((v6890 == 0) ? 0x1 : 0x0))
  t152 = zext<?>(v8478)
  t153 = concat(extract<63:8>(v8077), ((v6995 == 0) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v8479), (((v6890 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0)))
  t155 = concat(extract<63:8>(v8235), ((v6607 == 0) ? 0x1 : 0x0))
  t156 = zext<?>(v8492)
  t157 = concat(extract<63:8>(v8493), ((v6607 == 0) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v8493), (((v6607 == 0) ? 0x1 : 0x0) | (((v6890 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))))
  t159 = concat(extract<63:8>(v8493), ((((v6607 == 0) ? 0x1 : 0x0) | (((v6890 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))) & 0xba))
  t160 = zext<?>(v8567)
  t161 = (v8568 | v8539)
  t162 = (v8515 * v8570)
  t163 = (v8577 + v8513)
  t164 = (v8600 - v8602)
  t165 = (v8604 * v8570)
  t166 = (v8612 + v8602)
  t167 = zext<?>(v8749)
  t168 = concat(extract<63:8>(v8750), (((v6607 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0)))
  t169 = concat(0x651b376c407cbe, (((v6890 == 0) ? 0x1 : 0x0) | (((v6607 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))))
  t170 = concat(0x651b376c407cbe, ((((v6890 == 0) ? 0x1 : 0x0) | (((v6607 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))) & 0xba))
  t171 = zext<?>(v8781)
  t172 = (v8782 | v8747)
  t173 = (v8653 * v8784)
  t174 = (v8795 * v8641)
  t175 = extract<127:64>((zext<?>(v8795) * 0x225e26acf0590cc2))
  t176 = (v8798 + v8791)
  t177 = (v8797 + v8637)
  t178 = (v8802 + zext<?>(v8812))
  t179 = (v8848 - v8850)
  t180 = (v8852 * v8570)
  t181 = (v8860 + v8850)
  t182 = (v8887 * v8570)
  t183 = (v8891 + v2989)
  t184 = (v8940 * v8909)
  t185 = extract<127:64>((zext<?>(v8940) * 0x225e26acf0590cc2))
  t186 = (v8921 * v8784)
  t187 = (v8943 + v8949)
  t188 = (v8947 + v8905)
  t189 = (v8953 + zext<?>(v8963))
  t190 = (v9006 * v8784)
  t191 = (v9020 * v8994)
  t192 = extract<127:64>((zext<?>(v9020) * 0x225e26acf0590cc2))
  t193 = (v9023 + v9018)
  t194 = (v9022 + v8990)
  t195 = (v9027 + zext<?>(v9037))
  t196 = (v9102 * v9104)
  t197 = (v9092 + v9106)
  t198 = (v9110 - v9106)
  t199 = (v9094 - v9106)
  t200 = (v9126 * v9142)
  t201 = (v9118 + v9144)
  t202 = (v9134 - v9144)
  t203 = (v9164 + v9148)
  t204 = (v9187 - v9189)
  t205 = (v9191 * v8570)
  t206 = (v9199 + v9189)
  t207 = (v9222 - v9224)
  t208 = (v9226 * v8570)
  t209 = (v9234 + v9224)
  t210 = (v9257 - v9259)
  t211 = (v9261 * v8570)
  t212 = (v9269 + v9259)
  t213 = (v9292 - v9294)
  t214 = (v9296 * v8570)
  t215 = (v9304 + v9294)
  t216 = (v9329 - v9327)
  t217 = (v9327 + v9341)
  t218 = (v9331 - v9341)
  t219 = -(v9345)
  t220 = (v9345 + v9375)
  t221 = (v9353 - v9375)
  t222 = (v9422 + v9420)
  t223 = -(v9424)
  t224 = (v9434 + v9426)
  t225 = (v9444 - v9420)
  t226 = (v9436 * v9142)
  t227 = (v9446 - v9454)
  t228 = (v9468 + v9460)
  t229 = (v9454 + v9424)
  t230 = (v9486 + v9478)
  t231 = (v9488 + v9496)
  t232 = (v9549 + v7098)
  t233 = (v9551 * v7069)
  t234 = (v9577 + v9559)
  t235 = (v9604 * v9104)
  t236 = (v9610 * v9104)
  t237 = (v9616 + v9612)
  t238 = (v9618 * v9458)
  t239 = (v9612 - v9626)
  t240 = (v9638 + v9630)
  t241 = (v9630 - v9648)
  t242 = (v9660 + v9652)
  t243 = (v9652 - v9670)
  t244 = (v9682 + v9674)
  t245 = (v9674 - v9692)
  t246 = (v9704 + v9696)
  t247 = (v9606 + v9563)
  t248 = (v9718 + v9626)
  t249 = (v9726 + v9648)
  t250 = (v9734 + v9670)
  t251 = (v9742 + v9692)
  t252 = (v9766 + v9758)
  t253 = (v9768 + v8014)
  t254 = zext<?>(v9826)
  t255 = zext<?>(v9835)
  t256 = zext<?>(v9840)
  t257 = (v9869 * v10084)
  t258 = (v10090 >> 0x20)
  t259 = (v10099 >> 0x3c)
  t260 = (v10092 >> (zext<64>(extract<7:0>(v10101)) & 0x3f))
  t261 = (v10108 ^ v10086)
  t262 = (v10117 * v10084)
  t263 = (v10124 ^ v10080)
  t264 = (v10135 * v10128)
  t265 = (v10141 ^ v10137)
  t266 = concat(extract<63:8>(v10143), 0x0)
  t267 = concat(extract<63:8>(v10143), 0x8)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2054)
  t283 = extract<55:48>(v2054)
  t284 = extract<47:40>(v2054)
  t285 = extract<39:32>(v2054)
  t286 = extract<31:24>(v2054)
  t287 = extract<23:16>(v2054)
  t288 = extract<15:8>(v2054)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2056)
  t297 = extract<55:48>(v2056)
  t298 = extract<47:40>(v2056)
  t299 = extract<39:32>(v2056)
  t300 = extract<31:24>(v2056)
  t301 = extract<23:16>(v2056)
  t302 = extract<15:8>(v2056)
  t303 = extract<63:56>(v2051)
  t304 = extract<55:48>(v2051)
  t305 = extract<47:40>(v2051)
  t306 = extract<39:32>(v2051)
  t307 = extract<31:24>(v2051)
  t308 = extract<23:16>(v2051)
  t309 = extract<15:8>(v2051)
  t310 = extract<63:56>(v2053)
  t311 = extract<55:48>(v2053)
  t312 = extract<47:40>(v2053)
  t313 = extract<39:32>(v2053)
  t314 = extract<31:24>(v2053)
  t315 = extract<23:16>(v2053)
  t316 = extract<15:8>(v2053)
  t317 = extract<63:56>(v2055)
  t318 = extract<55:48>(v2055)
  t319 = extract<47:40>(v2055)
  t320 = extract<39:32>(v2055)
  t321 = extract<31:24>(v2055)
  t322 = extract<23:16>(v2055)
  t323 = extract<15:8>(v2055)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v2403)
  t332 = extract<55:48>(v2403)
  t333 = extract<47:40>(v2403)
  t334 = extract<39:32>(v2403)
  t335 = extract<31:24>(v2403)
  t336 = extract<23:16>(v2403)
  t337 = extract<15:8>(v2403)
  t338 = extract<63:56>(v2059)
  t339 = extract<55:48>(v2059)
  t340 = extract<47:40>(v2059)
  t341 = extract<39:32>(v2059)
  t342 = extract<31:24>(v2059)
  t343 = extract<23:16>(v2059)
  t344 = extract<15:8>(v2059)
  t345 = extract<63:56>(v2049)
  t346 = extract<55:48>(v2049)
  t347 = extract<47:40>(v2049)
  t348 = extract<39:32>(v2049)
  t349 = extract<31:24>(v2049)
  t350 = extract<23:16>(v2049)
  t351 = extract<15:8>(v2049)
  t352 = extract<63:56>(v2792)
  t353 = extract<55:48>(v2792)
  t354 = extract<47:40>(v2792)
  t355 = extract<39:32>(v2792)
  t356 = extract<31:24>(v2792)
  t357 = extract<23:16>(v2792)
  t358 = extract<15:8>(v2792)
  t359 = extract<63:56>(v2904)
  t360 = extract<55:48>(v2904)
  t361 = extract<47:40>(v2904)
  t362 = extract<39:32>(v2904)
  t363 = extract<31:24>(v2904)
  t364 = extract<23:16>(v2904)
  t365 = extract<15:8>(v2904)
  t366 = extract<63:56>(v6293)
  t367 = extract<55:48>(v6293)
  t368 = extract<47:40>(v6293)
  t369 = extract<39:32>(v6293)
  t370 = extract<31:24>(v6293)
  t371 = extract<23:16>(v6293)
  t372 = extract<15:8>(v6293)
  t373 = (v6388 - v6395)
  t374 = (extract<31:0>(v6407) & extract<31:0>(v6335))
  t375 = extract<63:56>(v6410)
  t376 = extract<55:48>(v6410)
  t377 = extract<47:40>(v6410)
  t378 = extract<39:32>(v6410)
  t379 = extract<31:24>(v6409)
  t380 = extract<23:16>(v6409)
  t381 = extract<15:8>(v6409)
  t382 = ((v6607 == 0) ? 0x1 : 0x0)
  t383 = extract<63:56>(v6668)
  t384 = extract<55:48>(v6668)
  t385 = extract<47:40>(v6668)
  t386 = extract<39:32>(v6668)
  t387 = extract<31:24>(v6668)
  t388 = extract<23:16>(v6668)
  t389 = extract<15:8>(v6668)
  t390 = extract<63:56>(v6694)
  t391 = extract<55:48>(v6694)
  t392 = extract<47:40>(v6694)
  t393 = extract<39:32>(v6694)
  t394 = extract<31:24>(v6694)
  t395 = extract<23:16>(v6694)
  t396 = extract<15:8>(v6694)
  t397 = extract<63:56>(v6733)
  t398 = extract<55:48>(v6733)
  t399 = extract<47:40>(v6733)
  t400 = extract<39:32>(v6733)
  t401 = extract<31:24>(v6733)
  t402 = extract<23:16>(v6733)
  t403 = extract<15:8>(v6733)
  t404 = extract<63:56>(v6798)
  t405 = extract<55:48>(v6798)
  t406 = extract<47:40>(v6798)
  t407 = extract<39:32>(v6798)
  t408 = extract<31:24>(v6798)
  t409 = extract<23:16>(v6798)
  t410 = extract<15:8>(v6798)
  t411 = extract<63:56>(v6811)
  t412 = extract<55:48>(v6811)
  t413 = extract<47:40>(v6811)
  t414 = extract<39:32>(v6811)
  t415 = extract<31:24>(v6811)
  t416 = extract<23:16>(v6811)
  t417 = extract<15:8>(v6811)
  t418 = extract<63:56>(v6824)
  t419 = extract<55:48>(v6824)
  t420 = extract<47:40>(v6824)
  t421 = extract<39:32>(v6824)
  t422 = extract<31:24>(v6824)
  t423 = extract<23:16>(v6824)
  t424 = extract<15:8>(v6824)
  t425 = extract<63:56>(v6837)
  t426 = extract<55:48>(v6837)
  t427 = extract<47:40>(v6837)
  t428 = extract<39:32>(v6837)
  t429 = extract<31:24>(v6837)
  t430 = extract<23:16>(v6837)
  t431 = extract<15:8>(v6837)
  t432 = ((v6890 == 0) ? 0x1 : 0x0)
  t433 = extract<63:56>(v6438)
  t434 = extract<55:48>(v6438)
  t435 = extract<47:40>(v6438)
  t436 = extract<39:32>(v6438)
  t437 = extract<31:24>(v6438)
  t438 = extract<23:16>(v6438)
  t439 = extract<15:8>(v6438)
  t440 = ((v6995 == 0) ? 0x1 : 0x0)
  t441 = (extract<31:0>(v7066) & 0x1)
  t442 = extract<63:56>(v7069)
  t443 = extract<55:48>(v7069)
  t444 = extract<47:40>(v7069)
  t445 = extract<39:32>(v7069)
  t446 = extract<31:24>(v7068)
  t447 = extract<23:16>(v7068)
  t448 = extract<15:8>(v7068)
  t449 = extract<63:56>(v7098)
  t450 = extract<55:48>(v7098)
  t451 = extract<47:40>(v7098)
  t452 = extract<39:32>(v7098)
  t453 = extract<31:24>(v7098)
  t454 = extract<23:16>(v7098)
  t455 = extract<15:8>(v7098)
  t456 = extract<63:56>(v7263)
  t457 = extract<55:48>(v7263)
  t458 = extract<47:40>(v7263)
  t459 = extract<39:32>(v7263)
  t460 = extract<31:24>(v7263)
  t461 = extract<23:16>(v7263)
  t462 = extract<15:8>(v7263)
  t463 = extract<63:56>(v8014)
  t464 = extract<55:48>(v8014)
  t465 = extract<47:40>(v8014)
  t466 = extract<39:32>(v8014)
  t467 = extract<31:24>(v8014)
  t468 = extract<23:16>(v8014)
  t469 = extract<15:8>(v8014)
  t470 = extract<63:56>(v8059)
  t471 = extract<55:48>(v8059)
  t472 = extract<47:40>(v8059)
  t473 = extract<39:32>(v8059)
  t474 = extract<31:24>(v8059)
  t475 = extract<23:16>(v8059)
  t476 = extract<15:8>(v8059)
  t477 = extract<63:56>(v8413)
  t478 = extract<55:48>(v8413)
  t479 = extract<47:40>(v8413)
  t480 = extract<39:32>(v8413)
  t481 = extract<31:24>(v8413)
  t482 = extract<23:16>(v8413)
  t483 = extract<15:8>(v8413)
  t484 = extract<63:56>(v8403)
  t485 = extract<55:48>(v8403)
  t486 = extract<47:40>(v8403)
  t487 = extract<39:32>(v8403)
  t488 = extract<31:24>(v8403)
  t489 = extract<23:16>(v8403)
  t490 = extract<15:8>(v8403)
  t491 = extract<63:56>(v8457)
  t492 = extract<55:48>(v8457)
  t493 = extract<47:40>(v8457)
  t494 = extract<39:32>(v8457)
  t495 = extract<31:24>(v8457)
  t496 = extract<23:16>(v8457)
  t497 = extract<15:8>(v8457)
  t498 = extract<31:0>(v8476)
  t499 = extract<31:0>(v8490)
  t500 = ((((v6607 == 0) ? 0x1 : 0x0) | (((v6890 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))) & 0xba)
  t501 = zext<?>(v8566)
  t502 = extract<63:56>(v8581)
  t503 = extract<55:48>(v8581)
  t504 = extract<47:40>(v8581)
  t505 = extract<39:32>(v8581)
  t506 = extract<31:24>(v8581)
  t507 = extract<23:16>(v8581)
  t508 = extract<15:8>(v8581)
  t509 = extract<63:56>(v8616)
  t510 = extract<55:48>(v8616)
  t511 = extract<47:40>(v8616)
  t512 = extract<39:32>(v8616)
  t513 = extract<31:24>(v8616)
  t514 = extract<23:16>(v8616)
  t515 = extract<15:8>(v8616)
  t516 = ((((v6890 == 0) ? 0x1 : 0x0) | (((v6607 == 0) ? 0x1 : 0x0) | ((v6995 == 0) ? 0x1 : 0x0))) & 0xba)
  t517 = zext<?>(v8780)
  t518 = extract<63:56>(v8818)
  t519 = extract<55:48>(v8818)
  t520 = extract<47:40>(v8818)
  t521 = extract<39:32>(v8818)
  t522 = extract<31:24>(v8818)
  t523 = extract<23:16>(v8818)
  t524 = extract<15:8>(v8818)
  t525 = extract<63:56>(v8810)
  t526 = extract<55:48>(v8810)
  t527 = extract<47:40>(v8810)
  t528 = extract<39:32>(v8810)
  t529 = extract<31:24>(v8810)
  t530 = extract<23:16>(v8810)
  t531 = extract<15:8>(v8810)
  t532 = extract<63:56>(v8864)
  t533 = extract<55:48>(v8864)
  t534 = extract<47:40>(v8864)
  t535 = extract<39:32>(v8864)
  t536 = extract<31:24>(v8864)
  t537 = extract<23:16>(v8864)
  t538 = extract<15:8>(v8864)
  t539 = extract<63:56>(v8895)
  t540 = extract<55:48>(v8895)
  t541 = extract<47:40>(v8895)
  t542 = extract<39:32>(v8895)
  t543 = extract<31:24>(v8895)
  t544 = extract<23:16>(v8895)
  t545 = extract<15:8>(v8895)
  t546 = extract<63:56>(v8969)
  t547 = extract<55:48>(v8969)
  t548 = extract<47:40>(v8969)
  t549 = extract<39:32>(v8969)
  t550 = extract<31:24>(v8969)
  t551 = extract<23:16>(v8969)
  t552 = extract<15:8>(v8969)
  t553 = extract<63:56>(v8961)
  t554 = extract<55:48>(v8961)
  t555 = extract<47:40>(v8961)
  t556 = extract<39:32>(v8961)
  t557 = extract<31:24>(v8961)
  t558 = extract<23:16>(v8961)
  t559 = extract<15:8>(v8961)
  t560 = extract<63:56>(v9043)
  t561 = extract<55:48>(v9043)
  t562 = extract<47:40>(v9043)
  t563 = extract<39:32>(v9043)
  t564 = extract<31:24>(v9043)
  t565 = extract<23:16>(v9043)
  t566 = extract<15:8>(v9043)
  t567 = extract<63:56>(v9035)
  t568 = extract<55:48>(v9035)
  t569 = extract<47:40>(v9035)
  t570 = extract<39:32>(v9035)
  t571 = extract<31:24>(v9035)
  t572 = extract<23:16>(v9035)
  t573 = extract<15:8>(v9035)
  t574 = extract<63:56>(v9168)
  t575 = extract<55:48>(v9168)
  t576 = extract<47:40>(v9168)
  t577 = extract<39:32>(v9168)
  t578 = extract<31:24>(v9168)
  t579 = extract<23:16>(v9168)
  t580 = extract<15:8>(v9168)
  t581 = extract<63:56>(v9203)
  t582 = extract<55:48>(v9203)
  t583 = extract<47:40>(v9203)
  t584 = extract<39:32>(v9203)
  t585 = extract<31:24>(v9203)
  t586 = extract<23:16>(v9203)
  t587 = extract<15:8>(v9203)
  t588 = extract<63:56>(v9238)
  t589 = extract<55:48>(v9238)
  t590 = extract<47:40>(v9238)
  t591 = extract<39:32>(v9238)
  t592 = extract<31:24>(v9238)
  t593 = extract<23:16>(v9238)
  t594 = extract<15:8>(v9238)
  t595 = extract<63:56>(v9273)
  t596 = extract<55:48>(v9273)
  t597 = extract<47:40>(v9273)
  t598 = extract<39:32>(v9273)
  t599 = extract<31:24>(v9273)
  t600 = extract<23:16>(v9273)
  t601 = extract<15:8>(v9273)
  t602 = extract<63:56>(v9308)
  t603 = extract<55:48>(v9308)
  t604 = extract<47:40>(v9308)
  t605 = extract<39:32>(v9308)
  t606 = extract<31:24>(v9308)
  t607 = extract<23:16>(v9308)
  t608 = extract<15:8>(v9308)
  t609 = extract<63:56>(v9401)
  t610 = extract<55:48>(v9401)
  t611 = extract<47:40>(v9401)
  t612 = extract<39:32>(v9401)
  t613 = extract<31:24>(v9401)
  t614 = extract<23:16>(v9401)
  t615 = extract<15:8>(v9401)
  t616 = extract<63:56>(v9500)
  t617 = extract<55:48>(v9500)
  t618 = extract<47:40>(v9500)
  t619 = extract<39:32>(v9500)
  t620 = extract<31:24>(v9500)
  t621 = extract<23:16>(v9500)
  t622 = extract<15:8>(v9500)
  t623 = extract<63:56>(v9585)
  t624 = extract<55:48>(v9585)
  t625 = extract<47:40>(v9585)
  t626 = extract<39:32>(v9585)
  t627 = extract<31:24>(v9585)
  t628 = extract<23:16>(v9585)
  t629 = extract<15:8>(v9585)
  t630 = concat(v8827, v8828, v8829, v8830, v8831, v8832, v8833, v8834, v8838, v8839, v8840, v8841, v8842, v8843, v8844, v8845)
  t631 = concat(v8978, v8979, v8980, v8981, v8982, v8983, v8984, v8985, v9052, v9053, v9054, v9055, v9056, v9057, v9058, v9059)
  t632 = concat(v9063, v9064, v9065, v9066, v9067, v9068, v9069, v9070, v9074, v9075, v9076, v9077, v9078, v9079, v9080, v9081)
  t633 = extract<63:56>(v9849)
  t634 = extract<55:48>(v9849)
  t635 = extract<47:40>(v9849)
  t636 = extract<39:32>(v9849)
  t637 = extract<31:24>(v9849)
  t638 = extract<23:16>(v9849)
  t639 = extract<15:8>(v9849)
  t640 = extract<63:56>(v9822)
  t641 = extract<55:48>(v9822)
  t642 = extract<47:40>(v9822)
  t643 = extract<39:32>(v9822)
  t644 = extract<31:24>(v9822)
  t645 = extract<23:16>(v9822)
  t646 = extract<15:8>(v9822)
  t647 = extract<63:56>(v9847)
  t648 = extract<55:48>(v9847)
  t649 = extract<47:40>(v9847)
  t650 = extract<39:32>(v9847)
  t651 = extract<31:24>(v9847)
  t652 = extract<23:16>(v9847)
  t653 = extract<15:8>(v9847)
  t654 = extract<63:56>(v9820)
  t655 = extract<55:48>(v9820)
  t656 = extract<47:40>(v9820)
  t657 = extract<39:32>(v9820)
  t658 = extract<31:24>(v9820)
  t659 = extract<23:16>(v9820)
  t660 = extract<15:8>(v9820)
  t661 = extract<63:56>(v9831)
  t662 = extract<55:48>(v9831)
  t663 = extract<47:40>(v9831)
  t664 = extract<39:32>(v9831)
  t665 = extract<31:24>(v9831)
  t666 = extract<23:16>(v9831)
  t667 = extract<15:8>(v9831)
  t668 = extract<63:56>(v9865)
  t669 = extract<55:48>(v9865)
  t670 = extract<47:40>(v9865)
  t671 = extract<39:32>(v9865)
  t672 = extract<31:24>(v9865)
  t673 = extract<23:16>(v9865)
  t674 = extract<15:8>(v9865)
  t675 = extract<63:56>(v9863)
  t676 = extract<55:48>(v9863)
  t677 = extract<47:40>(v9863)
  t678 = extract<39:32>(v9863)
  t679 = extract<31:24>(v9863)
  t680 = extract<23:16>(v9863)
  t681 = extract<15:8>(v9863)
  t682 = (v10143 - 0x40)
  t683 = (v10143 - 0x320)
  t684 = extract<63:56>(v10082)
  t685 = extract<55:48>(v10082)
  t686 = extract<47:40>(v10082)
  t687 = extract<39:32>(v10082)
  t688 = extract<31:24>(v10082)
  t689 = extract<23:16>(v10082)
  t690 = extract<15:8>(v10082)
  t691 = extract<63:56>(v10143)
  t692 = extract<55:48>(v10143)
  t693 = extract<47:40>(v10143)
  t694 = extract<39:32>(v10143)
  t695 = extract<31:24>(v10143)
  t696 = extract<23:16>(v10143)
  t697 = extract<15:8>(v10143)
  t698 = extract<63:56>(v10080)
  t699 = extract<55:48>(v10080)
  t700 = extract<47:40>(v10080)
  t701 = extract<39:32>(v10080)
  t702 = extract<31:24>(v10080)
  t703 = extract<23:16>(v10080)
  t704 = extract<15:8>(v10080)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14295c472: mov rax, qword ptr [r12]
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

    // 0x1429ccc82: imul rdx, r15
    rdx = v3348;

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

    // 0x1429ccd67: imul r9, rdi
    r9 = v3278;

    // 0x1429ccd7e: imul rcx, qword ptr [rbp - 0x60]
    rcx = v3631;

    // 0x1429ccd8d: imul r8, qword ptr [rbp - 0x70]
    r8 = v3669;

    // 0x1429ccd99: mov rcx, r10
    rcx = v3238;

    // 0x1429ccdaa: mov rax, rcx
    rax = v3710;

    // 0x1429ccdb0: mov rsi, rax
    rsi = v3721;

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

    // 0x1429ccf2d: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4304;

    // 0x1429ccf3f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x1429ccf46: mov r8, qword ptr [rdx + 0xc0]
    r8 = v2390;

    // 0x1429ccf74: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2866;

    // 0x1429ccf78: imul rsi, rdx
    rsi = v4377;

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

    // 0x1429cd487: imul r11, rsi
    r11 = v5942;

    // 0x1429cd492: imul rbx, rsi
    rbx = v5979;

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

    // 0x1429cd59c: imul rsi, r8
    rsi = v6581;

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

    // 0x1429cd768: and ecx, r15d
    rcx = t92;

    // 0x1429cd76f: xor r11, r8
    r11 = t93;

    // 0x1429cd772: imul r11, rdx
    r11 = t94;

    // 0x1429cd776: xor r11, rax
    r11 = t95;

    // 0x1429cd780: add rsi, rdi
    rsi = t96;

    // 0x1429cd783: mov rax, r11
    rax = v7098;

    // 0x1429cd786: sub rax, rsi
    rax = t97;

    // 0x1429cd793: add r9, rax
    r9 = t98;

    // 0x1429cd796: imul r9, rcx
    r9 = t99;

    // 0x1429cd79a: add r9, rsi
    r9 = t100;

    // 0x1429cd7a7: mov r13, r10
    r13 = v6852;

    // 0x1429cd7aa: mov rdx, r10
    rdx = v6852;

    // 0x1429cd7ad: xor rdx, rax
    rdx = v7156;

    // 0x1429cd7b4: mov rcx, rdx
    rcx = v7169;

    // 0x1429cd7bb: mov rsi, rdx
    rsi = v7169;

    // 0x1429cd7d7: mov r10, qword ptr [rbp - 0x18]
    r10 = v2815;

    // 0x1429cd7de: mov r8, qword ptr [rbp - 0x60]
    r8 = v2866;

    // 0x1429cd7ef: sub rcx, r9
    rcx = t101;

    // 0x1429cd7f9: imul rcx, rax
    rcx = v7242;

    // 0x1429cd7fd: mov rax, rsi
    rax = v7209;

    // 0x1429cd800: sub rax, r9
    rax = t102;

    // 0x1429cd803: sub rax, rcx
    rax = t103;

    // 0x1429cd806: mov rbx, rcx
    rbx = v7263;

    // 0x1429cd817: mov rsi, r13
    rsi = v7158;

    // 0x1429cd81a: xor rsi, rdx
    rsi = v7298;

    // 0x1429cd821: mov rcx, rsi
    rcx = v7309;

    // 0x1429cd828: mov r12, rsi
    r12 = v7309;

    // 0x1429cd83c: add r11, rax
    r11 = t104;

    // 0x1429cd850: mov rsi, r13
    rsi = v7158;

    // 0x1429cd853: xor rsi, rax
    rsi = v7359;

    // 0x1429cd85a: mov rcx, rsi
    rcx = v7370;

    // 0x1429cd861: mov rdi, rsi
    rdi = v7370;

    // 0x1429cd872: mov rax, qword ptr [rbp - 0xe8]
    rax = v3609;

    // 0x1429cd883: imul r11, rax
    r11 = v7340;

    // 0x1429cd88a: mov r14, qword ptr [rbp - 0x70]
    r14 = v2834;

    // 0x1429cd891: lea rsi, [rbx + r11]
    rsi = t105;

    // 0x1429cd895: add rsi, r9
    rsi = t106;

    // 0x1429cd8a2: sub r8, rsi
    r8 = t107;

    // 0x1429cd8ac: imul r8, rax
    r8 = v7457;

    // 0x1429cd8d3: mov rdx, r13
    rdx = v7158;

    // 0x1429cd8d6: xor rdx, r12
    rdx = v7519;

    // 0x1429cd8dd: mov rcx, rdx
    rcx = v7530;

    // 0x1429cd8e4: mov rax, rdx
    rax = v7530;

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
    rax = v6951;

    // 0x1429cd943: mov rax, qword ptr [rbp - 0xa8]
    rax = v5056;

    // 0x1429cd94a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5084;

    // 0x1429cd951: mov rax, qword ptr [rcx + rax]
    rax = v6951;

    // 0x1429cd95c: mov rax, qword ptr [rbp - 0x88]
    rax = v5190;

    // 0x1429cd963: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5218;

    // 0x1429cd967: mov rax, qword ptr [rcx + rax]
    rax = v6951;

    // 0x1429cd972: mov rax, qword ptr [rbp - 0x78]
    rax = v5324;

    // 0x1429cd976: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v5352;

    // 0x1429cd97d: mov rax, qword ptr [rcx + rax]
    rax = v6951;

    // 0x1429cd988: mov rax, qword ptr [rbp - 0x1d8]
    rax = v5449;

    // 0x1429cd98f: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v5477;

    // 0x1429cd996: mov rax, qword ptr [rcx + rax]
    rax = v6951;

    // 0x1429cd99e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v5574;

    // 0x1429cd9a5: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5602;

    // 0x1429cd9ac: mov rax, qword ptr [rcx + rax]
    rax = v6951;

    // 0x1429cd9b7: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5708;

    // 0x1429cd9be: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5747;

    // 0x1429cd9c5: mov rax, qword ptr [rcx + rax]
    rax = v6951;

    // 0x1429cd9d0: mov rax, qword ptr [rbp - 0x178]
    rax = v5850;

    // 0x1429cd9d7: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5878;

    // 0x1429cd9f5: mov r15, r13
    r15 = v7158;

    // 0x1429cd9f8: xor r15, r10
    r15 = v7730;

    // 0x1429cd9ff: mov rcx, r15
    rcx = v7741;

    // 0x1429cda06: mov r12, r15
    r12 = v7741;

    // 0x1429cda10: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6263;

    // 0x1429cda29: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6044;

    // 0x1429cda30: mov rbx, qword ptr [rbp - 0x160]
    rbx = v6278;

    // 0x1429cda42: mov rax, qword ptr [rbp - 0x48]
    rax = v7506;

    // 0x1429cda73: xor r13, rax
    r13 = v7866;

    // 0x1429cda7a: mov rcx, r13
    rcx = v7875;

    // 0x1429cda81: mov r12, r13
    r12 = v7875;

    // 0x1429cda95: sub r12, r9
    r12 = t108;

    // 0x1429cda98: sub r12, qword ptr [rbp - 0x10]
    r12 = t109;

    // 0x1429cda9c: sub r12, r11
    r12 = t110;

    // 0x1429cda9f: sub r12, r8
    r12 = t111;

    // 0x1429cdaac: add rax, r12
    rax = t112;

    // 0x1429cdaaf: add rsi, qword ptr [rbp - 0x58]
    rsi = t113;

    // 0x1429cdab3: add rsi, r8
    rsi = t114;

    // 0x1429cdac0: add rcx, rsi
    rcx = t115;

    // 0x1429cdad1: add rcx, rax
    rcx = v7982;

    // 0x1429cdae2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6668;

    // 0x1429cdae9: imul rcx, rdx
    rcx = t116;

    // 0x1429cdaed: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6811;

    // 0x1429cdaf4: sub rdx, rdi
    rdx = t117;

    // 0x1429cdaf7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6410;

    // 0x1429cdafb: imul rsi, rdx
    rsi = t118;

    // 0x1429cdaff: mov rax, qword ptr [rbp - 0x28]
    rax = v6561;

    // 0x1429cdb03: or rax, qword ptr [rbp - 0x20]
    rax = t119;

    // 0x1429cdb0b: lea r15, [rdi + rsi]
    r15 = t120;

    // 0x1429cdb0f: sub rcx, r15
    rcx = t121;

    // 0x1429cdb12: imul rcx, rax
    rcx = t122;

    // 0x1429cdb16: add rsi, rcx
    rsi = t123;

    // 0x1429cdb19: sub rdx, rsi
    rdx = t124;

    // 0x1429cdb26: mov rax, qword ptr [rbp - 0x18]
    rax = v2815;

    // 0x1429cdb2d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2985;

    // 0x1429cdb31: sub rsi, r15
    rsi = t125;

    // 0x1429cdb34: add rsi, rdi
    rsi = t126;

    // 0x1429cdb44: mov rbx, qword ptr [rbp - 0x150]
    rbx = v6438;

    // 0x1429cdb4b: sub rbx, rdi
    rbx = t127;

    // 0x1429cdb58: add rbx, r9
    rbx = t128;

    // 0x1429cdb6c: mov r14, qword ptr [rbp - 0xe8]
    r14 = v7412;

    // 0x1429cdb73: or r8, r14
    r8 = v8183;

    // 0x1429cdb7d: imul r8, rbx
    r8 = v8157;

    // 0x1429cdb81: mov r12, qword ptr [rbp - 0x110]
    r12 = v6798;

    // 0x1429cdb88: sub r12, r8
    r12 = t129;

    // 0x1429cdb8b: sub r12, rdi
    r12 = t130;

    // 0x1429cdb8e: add r12, r9
    r12 = t131;

    // 0x1429cdb91: mov r10, qword ptr [rbp - 0x30]
    r10 = v7465;

    // 0x1429cdb95: imul r12, r10
    r12 = v8225;

    // 0x1429cdb99: sub rbx, r12
    rbx = t132;

    // 0x1429cdb9c: sub rbx, r8
    rbx = t133;

    // 0x1429cdb9f: add r8, rdi
    r8 = t134;

    // 0x1429cdba2: sub rdi, r15
    rdi = t135;

    // 0x1429cdba5: sub rdi, rcx
    rdi = t136;

    // 0x1429cdbb2: add rdi, r13
    rdi = t137;

    // 0x1429cdbb5: mov r9, qword ptr [rbp - 0x40]
    r9 = v7250;

    // 0x1429cdbb9: imul rdi, r9
    rdi = v8281;

    // 0x1429cdbbd: sub rdx, rdi
    rdx = t138;

    // 0x1429cdbc0: mov r11, rdx
    r11 = v8295;

    // 0x1429cdbc3: imul r11, r14
    r11 = v8303;

    // 0x1429cdbc7: sub rsi, rcx
    rsi = t139;

    // 0x1429cdbca: sub rsi, rdi
    rsi = t140;

    // 0x1429cdbcd: sub rsi, r11
    rsi = t141;

    // 0x1429cdbda: add rax, rsi
    rax = t142;

    // 0x1429cdbdd: add rcx, r15
    rcx = t143;

    // 0x1429cdbe0: add rcx, rdi
    rcx = t144;

    // 0x1429cdbe3: sub rdx, r11
    rdx = t145;

    // 0x1429cdbe6: add rcx, r11
    rcx = t146;

    // 0x1429cdbe9: mov rsi, r10
    rsi = v8233;

    // 0x1429cdbec: imul rax, r10
    rax = v8335;

    // 0x1429cdbf0: sub rdx, rax
    rdx = t147;

    // 0x1429cdbf3: add rcx, rax
    rcx = t148;

    // 0x1429cdbf6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7992;

    // 0x1429cdbfe: add rcx, rdx
    rcx = v8389;

    // 0x1429cdc01: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2673;

    // 0x1429cdc08: mov rax, qword ptr [rbp - 0x10]
    rax = v8014;

    // 0x1429cdc13: add r8, r12
    r8 = t149;

    // 0x1429cdc16: add r8, r13
    r8 = t150;

    // 0x1429cdc1d: add r8, rbx
    r8 = v8445;

    // 0x1429cdc24: mov r13b, byte ptr [rbp - 3]
    r13 = t151;

    // 0x1429cdc28: mov eax, r13d
    rax = t152;

    // 0x1429cdc2b: mov r15b, byte ptr [rbp - 2]
    r15 = t153;

    // 0x1429cdc2f: or al, r15b
    rax = t154;

    // 0x1429cdc32: mov r12b, byte ptr [rbp - 4]
    r12 = t155;

    // 0x1429cdc36: mov ecx, r12d
    rcx = t156;

    // 0x1429cdc3c: or cl, dl
    rcx = t157;

    // 0x1429cdc3e: or cl, al
    rcx = t158;

    // 0x1429cdc40: mov rax, qword ptr [rbp - 0x180]
    rax = v6681;

    // 0x1429cdc47: mov r11, qword ptr [rbp - 0x80]
    r11 = v7671;

    // 0x1429cdc4e: mov r8, r9
    r8 = v8289;

    // 0x1429cdc51: or r8, rsi
    r8 = v8523;

    // 0x1429cdc54: or r8, rdi
    r8 = v8525;

    // 0x1429cdc62: and cl, bl
    rcx = t159;

    // 0x1429cdc64: movzx edi, cl
    rdi = t160;

    // 0x1429cdc67: or rdi, r8
    rdi = t161;

    // 0x1429cdc6a: imul rax, rdi
    rax = t162;

    // 0x1429cdc6e: add rax, r11
    rax = t163;

    // 0x1429cdc75: mov rax, qword ptr [rbp - 0x108]
    rax = v6694;

    // 0x1429cdc7c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7705;

    // 0x1429cdc83: sub rax, rcx
    rax = t164;

    // 0x1429cdc86: imul rax, rdi
    rax = t165;

    // 0x1429cdc8a: add rax, rcx
    rax = t166;

    // 0x1429cdc9b: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6720;

    // 0x1429cdcaa: mov r9, qword ptr [rbp - 0x190]
    r9 = v6707;

    // 0x1429cdcc0: mov rax, qword ptr [rbp - 0x60]
    rax = v2866;

    // 0x1429cdcce: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2834;

    // 0x1429cdcea: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7506;

    // 0x1429cdcf2: mov rbx, rcx
    rbx = v8740;

    // 0x1429cdcf5: mov eax, r12d
    rax = t167;

    // 0x1429cdcf8: or al, r15b
    rax = t168;

    // 0x1429cdcfb: or r13b, byte ptr [rbp - 1]
    r13 = t151;

    // 0x1429cdcff: or r13b, al
    r13 = t169;

    // 0x1429cdd02: and r13b, byte ptr [rbp - 8]
    r13 = t170;

    // 0x1429cdd06: movzx ecx, r13b
    rcx = t171;

    // 0x1429cdd0a: or rcx, rbx
    rcx = t172;

    // 0x1429cdd0d: imul r9, rcx
    r9 = t173;

    // 0x1429cdd11: mov rax, rcx
    rax = v8784;

    // 0x1429cdd14: mul rdx
    rax = t174;
    rdx = t175;

    // 0x1429cdd17: add rdx, r9
    rdx = t176;

    // 0x1429cdd1a: add rax, r11
    rax = t177;

    // 0x1429cdd1d: adc rdx, rsi
    rdx = t178;

    // 0x1429cdd28: mov rax, qword ptr [rbp - 0x1b8]
    rax = v6733;

    // 0x1429cdd2f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7654;

    // 0x1429cdd36: sub rax, rdx
    rax = t179;

    // 0x1429cdd39: imul rax, rdi
    rax = t180;

    // 0x1429cdd3d: add rax, rdx
    rax = t181;

    // 0x1429cdd47: mov r12, r10
    r12 = v8411;

    // 0x1429cdd59: imul rax, rdi
    rax = t182;

    // 0x1429cdd5d: add rax, qword ptr [rbp - 0x118]
    rax = t183;

    // 0x1429cdd6e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v6759;

    // 0x1429cdd7d: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v6746;

    // 0x1429cdd8f: mov rax, rcx
    rax = v8784;

    // 0x1429cdd92: mul rdx
    rax = t184;
    rdx = t185;

    // 0x1429cdd95: mov rsi, rax
    rsi = v8942;

    // 0x1429cdd98: imul rbx, rcx
    rbx = t186;

    // 0x1429cdd9c: add rdx, rbx
    rdx = t187;

    // 0x1429cdd9f: add rsi, r9
    rsi = t188;

    // 0x1429cdda2: adc rdx, r10
    rdx = t189;

    // 0x1429cddb7: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v6785;

    // 0x1429cddc6: mov rax, qword ptr [rbp - 0x1e8]
    rax = v6772;

    // 0x1429cddd0: imul rax, rcx
    rax = t190;

    // 0x1429cddd4: mov rbx, rax
    rbx = v9014;

    // 0x1429cddd7: mov rax, rcx
    rax = v8784;

    // 0x1429cddda: mul rdx
    rax = t191;
    rdx = t192;

    // 0x1429cdddd: add rdx, rbx
    rdx = t193;

    // 0x1429cdde0: add rax, r9
    rax = t194;

    // 0x1429cdde3: adc rdx, r10
    rdx = t195;

    // 0x1429cde08: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3238;

    // 0x1429cde13: mov rsi, qword ptr [rbp - 0x218]
    rsi = v4278;

    // 0x1429cde1d: mov rdx, rcx
    rdx = v9094;

    // 0x1429cde20: mov r9, qword ptr [rbp - 0x50]
    r9 = v6410;

    // 0x1429cde24: imul rdx, r9
    rdx = t196;

    // 0x1429cde2b: add rsi, rdx
    rsi = t197;

    // 0x1429cde2e: sub rax, rdx
    rax = t198;

    // 0x1429cde31: sub rcx, rdx
    rcx = t199;

    // 0x1429cde34: mov r10, qword ptr [rbp - 0x28]
    r10 = v8059;

    // 0x1429cde38: imul rax, r10
    rax = t200;

    // 0x1429cde3c: add rsi, rax
    rsi = t201;

    // 0x1429cde3f: sub rcx, rax
    rcx = t202;

    // 0x1429cde42: imul rcx, r8
    rcx = v9156;

    // 0x1429cde46: add rcx, rsi
    rcx = t203;

    // 0x1429cde51: mov rax, qword ptr [rbp - 0x110]
    rax = v6798;

    // 0x1429cde58: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7688;

    // 0x1429cde5f: sub rax, rcx
    rax = t204;

    // 0x1429cde62: imul rax, rdi
    rax = t205;

    // 0x1429cde66: add rax, rcx
    rax = t206;

    // 0x1429cde71: mov rax, qword ptr [rbp - 0x100]
    rax = v6811;

    // 0x1429cde78: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7620;

    // 0x1429cde7f: sub rax, rcx
    rax = t207;

    // 0x1429cde82: imul rax, rdi
    rax = t208;

    // 0x1429cde86: add rax, rcx
    rax = t209;

    // 0x1429cde91: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6824;

    // 0x1429cde98: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7603;

    // 0x1429cde9f: sub rax, rcx
    rax = t210;

    // 0x1429cdea2: imul rax, rdi
    rax = t211;

    // 0x1429cdea6: add rax, rcx
    rax = t212;

    // 0x1429cdeb1: mov rax, qword ptr [rbp - 0x128]
    rax = v2792;

    // 0x1429cdeb8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7637;

    // 0x1429cdebf: sub rax, rcx
    rax = t213;

    // 0x1429cdec2: imul rax, rdi
    rax = t214;

    // 0x1429cdec6: add rax, rcx
    rax = t215;

    // 0x1429cded1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6694;

    // 0x1429cded8: mov rdx, qword ptr [rbp - 0x200]
    rdx = v6837;

    // 0x1429cdedf: sub rdx, rcx
    rdx = t216;

    // 0x1429cdee2: mov rax, qword ptr [rbp - 0xd8]
    rax = v8185;

    // 0x1429cdee9: imul rax, rdx
    rax = v9331;

    // 0x1429cdeed: add rcx, rax
    rcx = t217;

    // 0x1429cdef0: sub rdx, rax
    rdx = t218;

    // 0x1429cdef3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7772;

    // 0x1429cdefa: mov rax, rdi
    rax = v9361;

    // 0x1429cdefd: sub rax, rcx
    rax = t219;

    // 0x1429cdf00: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7465;

    // 0x1429cdf04: imul rax, rbx
    rax = v9365;

    // 0x1429cdf08: add rcx, rax
    rcx = t220;

    // 0x1429cdf0b: sub rdx, rax
    rdx = t221;

    // 0x1429cdf0e: mov r11, qword ptr [rbp - 0x38]
    r11 = v7992;

    // 0x1429cdf16: add rdx, rcx
    rdx = v9379;

    // 0x1429cdf21: mov rdx, qword ptr [rbp - 0x208]
    rdx = v6293;

    // 0x1429cdf28: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6655;

    // 0x1429cdf2c: lea rax, [rsi + rdx]
    rax = t222;

    // 0x1429cdf30: sub rdi, rax
    rdi = t223;

    // 0x1429cdf3d: add rcx, rdi
    rcx = t224;

    // 0x1429cdf40: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7209;

    // 0x1429cdf47: sub rdi, rdx
    rdi = t225;

    // 0x1429cdf4a: imul rcx, r10
    rcx = t226;

    // 0x1429cdf4e: mov r8, r10
    r8 = v9142;

    // 0x1429cdf51: sub rdi, rcx
    rdi = t227;

    // 0x1429cdf5e: add rdx, rdi
    rdx = t228;

    // 0x1429cdf61: add rcx, rax
    rcx = t229;

    // 0x1429cdf6e: add rax, rcx
    rax = t230;

    // 0x1429cdf71: imul rdx, r14
    rdx = v9470;

    // 0x1429cdf75: add rax, rdx
    rax = t231;

    // 0x1429cdfad: add rax, qword ptr [rbp - 0x98]
    rax = t232;

    // 0x1429cdfb4: imul rax, qword ptr [rbp - 0x20]
    rax = t233;

    // 0x1429cdfb9: mov r10, qword ptr [rbp - 0x210]
    r10 = v4327;

    // 0x1429cdfc0: mov rdx, rsi
    rdx = v9422;

    // 0x1429cdfd3: add rcx, rax
    rcx = t234;

    // 0x1429cdfe8: imul rax, r9
    rax = t235;

    // 0x1429cdff6: imul rdx, r9
    rdx = t236;

    // 0x1429ce004: add rcx, rdx
    rcx = t237;

    // 0x1429ce007: imul rcx, r8
    rcx = t238;

    // 0x1429ce00b: sub rdx, rcx
    rdx = t239;

    // 0x1429ce018: add rsi, rdx
    rsi = t240;

    // 0x1429ce01b: imul rsi, qword ptr [rbp - 0x40]
    rsi = v9640;

    // 0x1429ce020: sub rdx, rsi
    rdx = t241;

    // 0x1429ce02d: add rdi, rdx
    rdi = t242;

    // 0x1429ce030: imul rdi, r14
    rdi = v9662;

    // 0x1429ce034: sub rdx, rdi
    rdx = t243;

    // 0x1429ce041: add r8, rdx
    r8 = t244;

    // 0x1429ce044: imul r8, rbx
    r8 = v9684;

    // 0x1429ce048: sub rdx, r8
    rdx = t245;

    // 0x1429ce055: add r9, rdx
    r9 = t246;

    // 0x1429ce05c: add rax, r10
    rax = t247;

    // 0x1429ce05f: add rax, rcx
    rax = t248;

    // 0x1429ce062: add rax, rsi
    rax = t249;

    // 0x1429ce065: add rax, rdi
    rax = t250;

    // 0x1429ce068: add rax, r8
    rax = t251;

    // 0x1429ce06b: add rax, r9
    rax = v9750;

    // 0x1429ce078: add rcx, rax
    rcx = t252;

    // 0x1429ce07b: add rcx, qword ptr [rbp - 0x10]
    rcx = t253;

    // 0x1429ce086: pop rbp
    rbp = v2057;

    // 0x14042ee85: mov rsp, r12
    rsp = v8883;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8403;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8457;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8581;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8616;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = t254;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8864;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = t255;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t256;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9168;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9203;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9238;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9273;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9308;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9401;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v9816;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v9869;

    // 0x14001ac30: mov rdi, rcx
    rdi = v9810;

    // 0x14001ac3d: imul rdx, rax
    rdx = t257;

    // 0x14001ac41: mov r15, rdx
    r15 = v10086;

    // 0x14001ac44: shr r15, 0x20
    r15 = t258;

    // 0x14001ac48: mov rcx, rdx
    rcx = v10086;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t259;

    // 0x14001ac4f: shr r15, cl
    r15 = t260;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t261;

    // 0x14001ac5f: imul r15, rax
    r15 = t262;

    // 0x14001ac63: xor r15, rbx
    r15 = t263;

    // 0x14001ac70: imul rax, r15
    rax = t264;

    // 0x14001ac7e: xor r8, rax
    r8 = t265;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v10157;

    // 0x14027c200: mov rax, rcx
    rax = v10159;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t266;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t267;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t275;
    *(uint8_t*)0x7fff001fee76 = t276;
    *(uint8_t*)0x7fff001fee75 = t277;
    *(uint8_t*)0x7fff001fee74 = t278;
    *(uint8_t*)0x7fff001fee73 = t279;
    *(uint8_t*)0x7fff001fee72 = t280;
    *(uint8_t*)0x7fff001fee71 = t281;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t282;
    *(uint8_t*)0x7fff001fee96 = t283;
    *(uint8_t*)0x7fff001fee95 = t284;
    *(uint8_t*)0x7fff001fee94 = t285;
    *(uint8_t*)0x7fff001fee93 = t286;
    *(uint8_t*)0x7fff001fee92 = t287;
    *(uint8_t*)0x7fff001fee91 = t288;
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
    *(uint8_t*)0x7fff001feecf = t289;
    *(uint8_t*)0x7fff001feece = t290;
    *(uint8_t*)0x7fff001feecd = t291;
    *(uint8_t*)0x7fff001feecc = t292;
    *(uint8_t*)0x7fff001feecb = t293;
    *(uint8_t*)0x7fff001feeca = t294;
    *(uint8_t*)0x7fff001feec9 = t295;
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
    *(uint8_t*)0x7fff001fee27 = t296;
    *(uint8_t*)0x7fff001fee26 = t297;
    *(uint8_t*)0x7fff001fee25 = t298;
    *(uint8_t*)0x7fff001fee24 = t299;
    *(uint8_t*)0x7fff001fee23 = t300;
    *(uint8_t*)0x7fff001fee22 = t301;
    *(uint8_t*)0x7fff001fee21 = t302;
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
    *(uint8_t*)0x7fff001fef2f = t303;
    *(uint8_t*)0x7fff001fef2e = t304;
    *(uint8_t*)0x7fff001fef2d = t305;
    *(uint8_t*)0x7fff001fef2c = t306;
    *(uint8_t*)0x7fff001fef2b = t307;
    *(uint8_t*)0x7fff001fef2a = t308;
    *(uint8_t*)0x7fff001fef29 = t309;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t310;
    *(uint8_t*)0x7fff001fef3e = t311;
    *(uint8_t*)0x7fff001fef3d = t312;
    *(uint8_t*)0x7fff001fef3c = t313;
    *(uint8_t*)0x7fff001fef3b = t314;
    *(uint8_t*)0x7fff001fef3a = t315;
    *(uint8_t*)0x7fff001fef39 = t316;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t317;
    *(uint8_t*)0x7fff001fef46 = t318;
    *(uint8_t*)0x7fff001fef45 = t319;
    *(uint8_t*)0x7fff001fef44 = t320;
    *(uint8_t*)0x7fff001fef43 = t321;
    *(uint8_t*)0x7fff001fef42 = t322;
    *(uint8_t*)0x7fff001fef41 = t323;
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
    *(uint8_t*)0x7fff001fef67 = t324;
    *(uint8_t*)0x7fff001fef66 = t325;
    *(uint8_t*)0x7fff001fef65 = t326;
    *(uint8_t*)0x7fff001fef64 = t327;
    *(uint8_t*)0x7fff001fef63 = t328;
    *(uint8_t*)0x7fff001fef62 = t329;
    *(uint8_t*)0x7fff001fef61 = t330;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t331;
    *(uint8_t*)0x7fff001fef96 = t332;
    *(uint8_t*)0x7fff001fef95 = t333;
    *(uint8_t*)0x7fff001fef94 = t334;
    *(uint8_t*)0x7fff001fef93 = t335;
    *(uint8_t*)0x7fff001fef92 = t336;
    *(uint8_t*)0x7fff001fef91 = t337;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t338;
    *(uint8_t*)0x7fff001fef9e = t339;
    *(uint8_t*)0x7fff001fef9d = t340;
    *(uint8_t*)0x7fff001fef9c = t341;
    *(uint8_t*)0x7fff001fef9b = t342;
    *(uint8_t*)0x7fff001fef9a = t343;
    *(uint8_t*)0x7fff001fef99 = t344;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t345;
    *(uint8_t*)0x7fff001fefb6 = t346;
    *(uint8_t*)0x7fff001fefb5 = t347;
    *(uint8_t*)0x7fff001fefb4 = t348;
    *(uint8_t*)0x7fff001fefb3 = t349;
    *(uint8_t*)0x7fff001fefb2 = t350;
    *(uint8_t*)0x7fff001fefb1 = t351;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048d0e4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14295c483: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14295c494: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429cca9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429ccaae: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t352;
    *(uint8_t*)0x7fff001fed0e = t353;
    *(uint8_t*)0x7fff001fed0d = t354;
    *(uint8_t*)0x7fff001fed0c = t355;
    *(uint8_t*)0x7fff001fed0b = t356;
    *(uint8_t*)0x7fff001fed0a = t357;
    *(uint8_t*)0x7fff001fed09 = t358;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1429ccad3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x191f7df6dd009ab2;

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
    *(bytes<0>*)<sym> = 0xa75361468e9badc8;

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
    *(bytes<0>*)<sym> = 0xa75361468e9badc7;

    // 0x1429ccb18: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x1429ccb33: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd4e7bd72fcdfc947;

    // 0x1429ccb46: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd4e7bd72fcdfc948;

    // 0x1429ccb49: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2815;

    // 0x1429ccb54: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2970;

    // 0x1429ccb7a: mov dword ptr [rbp - 8], edx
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
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x1;
    *(uint8_t*)0x7fff001fecc9 = 0xab;
    *(uint64_t*)0x7fff001fecc8 = v6044;

    // 0x1429cd48b: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3;
    *(uint64_t*)0x7fff001fecd8 = v6263;

    // 0x1429cd496: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3;
    *(uint64_t*)0x7fff001fecd0 = v6278;

    // 0x1429cd4a0: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t366;
    *(uint8_t*)0x7fff001fec2e = t367;
    *(uint8_t*)0x7fff001fec2d = t368;
    *(uint8_t*)0x7fff001fec2c = t369;
    *(uint8_t*)0x7fff001fec2b = t370;
    *(uint8_t*)0x7fff001fec2a = t371;
    *(uint8_t*)0x7fff001fec29 = t372;
    *(uint64_t*)0x7fff001fec28 = v6293;

    // 0x1429cd4f6: cmp r10, rax
    *(bytes<0>*)<sym> = t373;

    // 0x1429cd501: and eax, esi
    *(bytes<0>*)<sym> = t374;

    // 0x1429cd506: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t375;
    *(uint8_t*)0x7fff001fede6 = t376;
    *(uint8_t*)0x7fff001fede5 = t377;
    *(uint8_t*)0x7fff001fede4 = t378;
    *(uint8_t*)0x7fff001fede3 = t379;
    *(uint8_t*)0x7fff001fede2 = t380;
    *(uint8_t*)0x7fff001fede1 = t381;
    *(uint64_t*)0x7fff001fede0 = v6410;

    // 0x1429cd58b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6561;

    // 0x1429cd5b0: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t382;
    *(uint8_t*)0x7fff001fee2c = t382;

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
    *(uint8_t*)0x7fff001fecef = t383;
    *(uint8_t*)0x7fff001fecee = t384;
    *(uint8_t*)0x7fff001feced = t385;
    *(uint8_t*)0x7fff001fecec = t386;
    *(uint8_t*)0x7fff001feceb = t387;
    *(uint8_t*)0x7fff001fecea = t388;
    *(uint8_t*)0x7fff001fece9 = t389;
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
    *(uint8_t*)0x7fff001fed2f = t390;
    *(uint8_t*)0x7fff001fed2e = t391;
    *(uint8_t*)0x7fff001fed2d = t392;
    *(uint8_t*)0x7fff001fed2c = t393;
    *(uint8_t*)0x7fff001fed2b = t394;
    *(uint8_t*)0x7fff001fed2a = t395;
    *(uint8_t*)0x7fff001fed29 = t396;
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
    *(uint8_t*)0x7fff001fec7f = t397;
    *(uint8_t*)0x7fff001fec7e = t398;
    *(uint8_t*)0x7fff001fec7d = t399;
    *(uint8_t*)0x7fff001fec7c = t400;
    *(uint8_t*)0x7fff001fec7b = t401;
    *(uint8_t*)0x7fff001fec7a = t402;
    *(uint8_t*)0x7fff001fec79 = t403;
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
    *(uint8_t*)0x7fff001fed27 = t404;
    *(uint8_t*)0x7fff001fed26 = t405;
    *(uint8_t*)0x7fff001fed25 = t406;
    *(uint8_t*)0x7fff001fed24 = t407;
    *(uint8_t*)0x7fff001fed23 = t408;
    *(uint8_t*)0x7fff001fed22 = t409;
    *(uint8_t*)0x7fff001fed21 = t410;
    *(uint64_t*)0x7fff001fed20 = v6798;

    // 0x1429cd675: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t411;
    *(uint8_t*)0x7fff001fed36 = t412;
    *(uint8_t*)0x7fff001fed35 = t413;
    *(uint8_t*)0x7fff001fed34 = t414;
    *(uint8_t*)0x7fff001fed33 = t415;
    *(uint8_t*)0x7fff001fed32 = t416;
    *(uint8_t*)0x7fff001fed31 = t417;
    *(uint64_t*)0x7fff001fed30 = v6811;

    // 0x1429cd683: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t418;
    *(uint8_t*)0x7fff001fec3e = t419;
    *(uint8_t*)0x7fff001fec3d = t420;
    *(uint8_t*)0x7fff001fec3c = t421;
    *(uint8_t*)0x7fff001fec3b = t422;
    *(uint8_t*)0x7fff001fec3a = t423;
    *(uint8_t*)0x7fff001fec39 = t424;
    *(uint64_t*)0x7fff001fec38 = v6824;

    // 0x1429cd691: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t425;
    *(uint8_t*)0x7fff001fec36 = t426;
    *(uint8_t*)0x7fff001fec35 = t427;
    *(uint8_t*)0x7fff001fec34 = t428;
    *(uint8_t*)0x7fff001fec33 = t429;
    *(uint8_t*)0x7fff001fec32 = t430;
    *(uint8_t*)0x7fff001fec31 = t431;
    *(uint64_t*)0x7fff001fec30 = v6837;

    // 0x1429cd6a3: mov qword ptr [rcx + r12], r10
    *(uint64_t*)0x7fff001fecf0 = v6852;

    // 0x1429cd6be: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t432;
    *(uint8_t*)0x7fff001fee2d = t432;

    // 0x1429cd6cf: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t433;
    *(uint8_t*)0x7fff001fece6 = t434;
    *(uint8_t*)0x7fff001fece5 = t435;
    *(uint8_t*)0x7fff001fece4 = t436;
    *(uint8_t*)0x7fff001fece3 = t437;
    *(uint8_t*)0x7fff001fece2 = t438;
    *(uint8_t*)0x7fff001fece1 = t439;
    *(uint64_t*)0x7fff001fece0 = v6438;

    // 0x1429cd700: mov qword ptr [rcx + rdx], r13
    *(uint8_t*)0x7fff001fecf7 = 0xdd;
    *(uint8_t*)0x7fff001fecf6 = 0xa1;
    *(uint8_t*)0x7fff001fecf5 = 0xd9;
    *(uint8_t*)0x7fff001fecf4 = 0x53;
    *(uint8_t*)0x7fff001fecf3 = 0xf;
    *(uint8_t*)0x7fff001fecf2 = 0xa6;
    *(uint8_t*)0x7fff001fecf1 = 0xf3;
    *(uint64_t*)0x7fff001fecf0 = v6951;

    // 0x1429cd72e: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t440;
    *(uint8_t*)0x7fff001fee2e = t440;

    // 0x1429cd768: and ecx, r15d
    *(bytes<0>*)<sym> = t441;

    // 0x1429cd76b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t442;
    *(uint8_t*)0x7fff001fee16 = t443;
    *(uint8_t*)0x7fff001fee15 = t444;
    *(uint8_t*)0x7fff001fee14 = t445;
    *(uint8_t*)0x7fff001fee13 = t446;
    *(uint8_t*)0x7fff001fee12 = t447;
    *(uint8_t*)0x7fff001fee11 = t448;
    *(uint64_t*)0x7fff001fee10 = v7069;

    // 0x1429cd779: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t449;
    *(uint8_t*)0x7fff001fed9e = t450;
    *(uint8_t*)0x7fff001fed9d = t451;
    *(uint8_t*)0x7fff001fed9c = t452;
    *(uint8_t*)0x7fff001fed9b = t453;
    *(uint8_t*)0x7fff001fed9a = t454;
    *(uint8_t*)0x7fff001fed99 = t455;
    *(uint64_t*)0x7fff001fed98 = v7098;

    // 0x1429cd7d0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xa5;
    *(uint8_t*)0x7fff001feda6 = 0xaf;
    *(uint8_t*)0x7fff001feda5 = 0x6d;
    *(uint8_t*)0x7fff001feda4 = 0xbe;
    *(uint8_t*)0x7fff001feda3 = 0xe9;
    *(uint8_t*)0x7fff001feda2 = 0x94;
    *(uint8_t*)0x7fff001feda1 = 0x62;
    *(uint64_t*)0x7fff001feda0 = v7209;

    // 0x1429cd7f5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7250;

    // 0x1429cd809: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
    *(uint64_t*)0x7fff001fee20 = v7263;

    // 0x1429cd87c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7412;

    // 0x1429cd8a8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7465;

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
    *(uint64_t*)0x7fff001fede8 = v7506;

    // 0x1429cd927: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf955a7639554cc99;

    // 0x1429cd93c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xdd;
    *(uint8_t*)0x7fff001fed76 = 0xa1;
    *(uint8_t*)0x7fff001fed75 = 0xd9;
    *(uint8_t*)0x7fff001fed74 = 0x53;
    *(uint8_t*)0x7fff001fed73 = 0xf;
    *(uint8_t*)0x7fff001fed72 = 0xa6;
    *(uint8_t*)0x7fff001fed71 = 0xf3;
    *(uint64_t*)0x7fff001fed70 = v7603;

    // 0x1429cd955: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xdd;
    *(uint8_t*)0x7fff001fed7e = 0xa1;
    *(uint8_t*)0x7fff001fed7d = 0xd9;
    *(uint8_t*)0x7fff001fed7c = 0x53;
    *(uint8_t*)0x7fff001fed7b = 0xf;
    *(uint8_t*)0x7fff001fed7a = 0xa6;
    *(uint8_t*)0x7fff001fed79 = 0xf3;
    *(uint64_t*)0x7fff001fed78 = v7620;

    // 0x1429cd96b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xdd;
    *(uint8_t*)0x7fff001fed66 = 0xa1;
    *(uint8_t*)0x7fff001fed65 = 0xd9;
    *(uint8_t*)0x7fff001fed64 = 0x53;
    *(uint8_t*)0x7fff001fed63 = 0xf;
    *(uint8_t*)0x7fff001fed62 = 0xa6;
    *(uint8_t*)0x7fff001fed61 = 0xf3;
    *(uint64_t*)0x7fff001fed60 = v7637;

    // 0x1429cd981: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xdd;
    *(uint8_t*)0x7fff001fed8e = 0xa1;
    *(uint8_t*)0x7fff001fed8d = 0xd9;
    *(uint8_t*)0x7fff001fed8c = 0x53;
    *(uint8_t*)0x7fff001fed8b = 0xf;
    *(uint8_t*)0x7fff001fed8a = 0xa6;
    *(uint8_t*)0x7fff001fed89 = 0xf3;
    *(uint64_t*)0x7fff001fed88 = v7654;

    // 0x1429cd99a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xdd;
    *(uint8_t*)0x7fff001fedb6 = 0xa1;
    *(uint8_t*)0x7fff001fedb5 = 0xd9;
    *(uint8_t*)0x7fff001fedb4 = 0x53;
    *(uint8_t*)0x7fff001fedb3 = 0xf;
    *(uint8_t*)0x7fff001fedb2 = 0xa6;
    *(uint8_t*)0x7fff001fedb1 = 0xf3;
    *(uint64_t*)0x7fff001fedb0 = v7671;

    // 0x1429cd9b0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xdd;
    *(uint8_t*)0x7fff001fed86 = 0xa1;
    *(uint8_t*)0x7fff001fed85 = 0xd9;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0xf;
    *(uint8_t*)0x7fff001fed82 = 0xa6;
    *(uint8_t*)0x7fff001fed81 = 0xf3;
    *(uint64_t*)0x7fff001fed80 = v7688;

    // 0x1429cd9c9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xdd;
    *(uint8_t*)0x7fff001fedae = 0xa1;
    *(uint8_t*)0x7fff001fedad = 0xd9;
    *(uint8_t*)0x7fff001fedac = 0x53;
    *(uint8_t*)0x7fff001fedab = 0xf;
    *(uint8_t*)0x7fff001fedaa = 0xa6;
    *(uint8_t*)0x7fff001feda9 = 0xf3;
    *(uint64_t*)0x7fff001feda8 = v7705;

    // 0x1429cda1b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7772;

    // 0x1429cda37: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v7787;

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
    *(uint64_t*)0x7fff001fedf8 = v7992;

    // 0x1429cdad4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t463;
    *(uint8_t*)0x7fff001fee26 = t464;
    *(uint8_t*)0x7fff001fee25 = t465;
    *(uint8_t*)0x7fff001fee24 = t466;
    *(uint8_t*)0x7fff001fee23 = t467;
    *(uint8_t*)0x7fff001fee22 = t468;
    *(uint8_t*)0x7fff001fee21 = t469;
    *(uint64_t*)0x7fff001fee20 = v8014;

    // 0x1429cdb07: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t470;
    *(uint8_t*)0x7fff001fee0e = t471;
    *(uint8_t*)0x7fff001fee0d = t472;
    *(uint8_t*)0x7fff001fee0c = t473;
    *(uint8_t*)0x7fff001fee0b = t474;
    *(uint8_t*)0x7fff001fee0a = t475;
    *(uint8_t*)0x7fff001fee09 = t476;
    *(uint64_t*)0x7fff001fee08 = v8059;

    // 0x1429cdb76: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8185;

    // 0x1429cdc0c: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t477;
    *(uint8_t*)0x7fff001fee46 = t478;
    *(uint8_t*)0x7fff001fee45 = t479;
    *(uint8_t*)0x7fff001fee44 = t480;
    *(uint8_t*)0x7fff001fee43 = t481;
    *(uint8_t*)0x7fff001fee42 = t482;
    *(uint8_t*)0x7fff001fee41 = t483;
    *(uint64_t*)0x7fff001fee40 = v8413;

    // 0x1429cdc0f: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t484;
    *(uint8_t*)0x7fff001fee4e = t485;
    *(uint8_t*)0x7fff001fee4d = t486;
    *(uint8_t*)0x7fff001fee4c = t487;
    *(uint8_t*)0x7fff001fee4b = t488;
    *(uint8_t*)0x7fff001fee4a = t489;
    *(uint8_t*)0x7fff001fee49 = t490;
    *(uint64_t*)0x7fff001fee48 = v8403;

    // 0x1429cdc20: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t491;
    *(uint8_t*)0x7fff001fee76 = t492;
    *(uint8_t*)0x7fff001fee75 = t493;
    *(uint8_t*)0x7fff001fee74 = t494;
    *(uint8_t*)0x7fff001fee73 = t495;
    *(uint8_t*)0x7fff001fee72 = t496;
    *(uint8_t*)0x7fff001fee71 = t497;
    *(uint64_t*)0x7fff001fee70 = v8457;

    // 0x1429cdc28: mov eax, r13d
    *(bytes<0>*)<sym> = t498;

    // 0x1429cdc36: mov ecx, r12d
    *(bytes<0>*)<sym> = t499;

    // 0x1429cdc64: movzx edi, cl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x1429cdc71: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t502;
    *(uint8_t*)0x7fff001fee8e = t503;
    *(uint8_t*)0x7fff001fee8d = t504;
    *(uint8_t*)0x7fff001fee8c = t505;
    *(uint8_t*)0x7fff001fee8b = t506;
    *(uint8_t*)0x7fff001fee8a = t507;
    *(uint8_t*)0x7fff001fee89 = t508;
    *(uint64_t*)0x7fff001fee88 = v8581;

    // 0x1429cdc8d: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t509;
    *(uint8_t*)0x7fff001fee96 = t510;
    *(uint8_t*)0x7fff001fee95 = t511;
    *(uint8_t*)0x7fff001fee94 = t512;
    *(uint8_t*)0x7fff001fee93 = t513;
    *(uint8_t*)0x7fff001fee92 = t514;
    *(uint8_t*)0x7fff001fee91 = t515;
    *(uint64_t*)0x7fff001fee90 = v8616;

    // 0x1429cdcf5: mov eax, r12d
    *(bytes<0>*)<sym> = t499;

    // 0x1429cdd06: movzx ecx, r13b
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x1429cdd20: mov qword ptr [r10 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = t518;
    *(uint8_t*)0x7fff001feeb6 = t519;
    *(uint8_t*)0x7fff001feeb5 = t520;
    *(uint8_t*)0x7fff001feeb4 = t521;
    *(uint8_t*)0x7fff001feeb3 = t522;
    *(uint8_t*)0x7fff001feeb2 = t523;
    *(uint8_t*)0x7fff001feeb1 = t524;
    *(uint64_t*)0x7fff001feeb0 = v8818;

    // 0x1429cdd24: mov qword ptr [r10 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t525;
    *(uint8_t*)0x7fff001feeae = t526;
    *(uint8_t*)0x7fff001feead = t527;
    *(uint8_t*)0x7fff001feeac = t528;
    *(uint8_t*)0x7fff001feeab = t529;
    *(uint8_t*)0x7fff001feeaa = t530;
    *(uint8_t*)0x7fff001feea9 = t531;
    *(uint64_t*)0x7fff001feea8 = v8810;

    // 0x1429cdd40: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t532;
    *(uint8_t*)0x7fff001feece = t533;
    *(uint8_t*)0x7fff001feecd = t534;
    *(uint8_t*)0x7fff001feecc = t535;
    *(uint8_t*)0x7fff001feecb = t536;
    *(uint8_t*)0x7fff001feeca = t537;
    *(uint8_t*)0x7fff001feec9 = t538;
    *(uint64_t*)0x7fff001feec8 = v8864;

    // 0x1429cdd87: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t539;
    *(uint8_t*)0x7fff001feeee = t540;
    *(uint8_t*)0x7fff001feeed = t541;
    *(uint8_t*)0x7fff001feeec = t542;
    *(uint8_t*)0x7fff001feeeb = t543;
    *(uint8_t*)0x7fff001feeea = t544;
    *(uint8_t*)0x7fff001feee9 = t545;
    *(uint64_t*)0x7fff001feee8 = v8895;

    // 0x1429cdda5: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t546;
    *(uint8_t*)0x7fff001feefe = t547;
    *(uint8_t*)0x7fff001feefd = t548;
    *(uint8_t*)0x7fff001feefc = t549;
    *(uint8_t*)0x7fff001feefb = t550;
    *(uint8_t*)0x7fff001feefa = t551;
    *(uint8_t*)0x7fff001feef9 = t552;
    *(uint64_t*)0x7fff001feef8 = v8969;

    // 0x1429cdde6: mov qword ptr [r12 + 0xb0], rsi
    *(uint8_t*)0x7fff001feef7 = t553;
    *(uint8_t*)0x7fff001feef6 = t554;
    *(uint8_t*)0x7fff001feef5 = t555;
    *(uint8_t*)0x7fff001feef4 = t556;
    *(uint8_t*)0x7fff001feef3 = t557;
    *(uint8_t*)0x7fff001feef2 = t558;
    *(uint8_t*)0x7fff001feef1 = t559;
    *(uint64_t*)0x7fff001feef0 = v8961;

    // 0x1429cddee: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t560;
    *(uint8_t*)0x7fff001fef26 = t561;
    *(uint8_t*)0x7fff001fef25 = t562;
    *(uint8_t*)0x7fff001fef24 = t563;
    *(uint8_t*)0x7fff001fef23 = t564;
    *(uint8_t*)0x7fff001fef22 = t565;
    *(uint8_t*)0x7fff001fef21 = t566;
    *(uint64_t*)0x7fff001fef20 = v9043;

    // 0x1429cddf6: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t567;
    *(uint8_t*)0x7fff001fef1e = t568;
    *(uint8_t*)0x7fff001fef1d = t569;
    *(uint8_t*)0x7fff001fef1c = t570;
    *(uint8_t*)0x7fff001fef1b = t571;
    *(uint8_t*)0x7fff001fef1a = t572;
    *(uint8_t*)0x7fff001fef19 = t573;
    *(uint64_t*)0x7fff001fef18 = v9035;

    // 0x1429cde49: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v9168;

    // 0x1429cde69: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t581;
    *(uint8_t*)0x7fff001fef3e = t582;
    *(uint8_t*)0x7fff001fef3d = t583;
    *(uint8_t*)0x7fff001fef3c = t584;
    *(uint8_t*)0x7fff001fef3b = t585;
    *(uint8_t*)0x7fff001fef3a = t586;
    *(uint8_t*)0x7fff001fef39 = t587;
    *(uint64_t*)0x7fff001fef38 = v9203;

    // 0x1429cde89: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t588;
    *(uint8_t*)0x7fff001fef66 = t589;
    *(uint8_t*)0x7fff001fef65 = t590;
    *(uint8_t*)0x7fff001fef64 = t591;
    *(uint8_t*)0x7fff001fef63 = t592;
    *(uint8_t*)0x7fff001fef62 = t593;
    *(uint8_t*)0x7fff001fef61 = t594;
    *(uint64_t*)0x7fff001fef60 = v9238;

    // 0x1429cdea9: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t595;
    *(uint8_t*)0x7fff001fef96 = t596;
    *(uint8_t*)0x7fff001fef95 = t597;
    *(uint8_t*)0x7fff001fef94 = t598;
    *(uint8_t*)0x7fff001fef93 = t599;
    *(uint8_t*)0x7fff001fef92 = t600;
    *(uint8_t*)0x7fff001fef91 = t601;
    *(uint64_t*)0x7fff001fef90 = v9273;

    // 0x1429cdec9: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t602;
    *(uint8_t*)0x7fff001fef9e = t603;
    *(uint8_t*)0x7fff001fef9d = t604;
    *(uint8_t*)0x7fff001fef9c = t605;
    *(uint8_t*)0x7fff001fef9b = t606;
    *(uint8_t*)0x7fff001fef9a = t607;
    *(uint8_t*)0x7fff001fef99 = t608;
    *(uint64_t*)0x7fff001fef98 = v9308;

    // 0x1429cdf19: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v9401;

    // 0x1429cdf78: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v9500;

    // 0x1429cdf9b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9530;

    // 0x1429cdfd6: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t623;
    *(uint8_t*)0x7fff001fefee = t624;
    *(uint8_t*)0x7fff001fefed = t625;
    *(uint8_t*)0x7fff001fefec = t626;
    *(uint8_t*)0x7fff001fefeb = t627;
    *(uint8_t*)0x7fff001fefea = t628;
    *(uint8_t*)0x7fff001fefe9 = t629;
    *(uint64_t*)0x7fff001fefe8 = v9585;

    // 0x14042ee88: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x14042ee8d;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    *(bytes<0>*)<sym> = t630;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    *(bytes<0>*)<sym> = t631;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t632;

    // 0x14042ee95: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x14042ee99;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t633;
    *(uint8_t*)0x7fff001feff6 = t634;
    *(uint8_t*)0x7fff001feff5 = t635;
    *(uint8_t*)0x7fff001feff4 = t636;
    *(uint8_t*)0x7fff001feff3 = t637;
    *(uint8_t*)0x7fff001feff2 = t638;
    *(uint8_t*)0x7fff001feff1 = t639;
    *(uint64_t*)0x7fff001feff0 = v9849;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t640;
    *(uint8_t*)0x7fff001fefee = t641;
    *(uint8_t*)0x7fff001fefed = t642;
    *(uint8_t*)0x7fff001fefec = t643;
    *(uint8_t*)0x7fff001fefeb = t644;
    *(uint8_t*)0x7fff001fefea = t645;
    *(uint8_t*)0x7fff001fefe9 = t646;
    *(uint64_t*)0x7fff001fefe8 = v9822;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t647;
    *(uint8_t*)0x7fff001fefe6 = t648;
    *(uint8_t*)0x7fff001fefe5 = t649;
    *(uint8_t*)0x7fff001fefe4 = t650;
    *(uint8_t*)0x7fff001fefe3 = t651;
    *(uint8_t*)0x7fff001fefe2 = t652;
    *(uint8_t*)0x7fff001fefe1 = t653;
    *(uint64_t*)0x7fff001fefe0 = v9847;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v9820;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t661;
    *(uint8_t*)0x7fff001fefd6 = t662;
    *(uint8_t*)0x7fff001fefd5 = t663;
    *(uint8_t*)0x7fff001fefd4 = t664;
    *(uint8_t*)0x7fff001fefd3 = t665;
    *(uint8_t*)0x7fff001fefd2 = t666;
    *(uint8_t*)0x7fff001fefd1 = t667;
    *(uint64_t*)0x7fff001fefd0 = v9831;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t668;
    *(uint8_t*)0x7fff001fefce = t669;
    *(uint8_t*)0x7fff001fefcd = t670;
    *(uint8_t*)0x7fff001fefcc = t671;
    *(uint8_t*)0x7fff001fefcb = t672;
    *(uint8_t*)0x7fff001fefca = t673;
    *(uint8_t*)0x7fff001fefc9 = t674;
    *(uint64_t*)0x7fff001fefc8 = v9865;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t675;
    *(uint8_t*)0x7fff001fefc6 = t676;
    *(uint8_t*)0x7fff001fefc5 = t677;
    *(uint8_t*)0x7fff001fefc4 = t678;
    *(uint8_t*)0x7fff001fefc3 = t679;
    *(uint8_t*)0x7fff001fefc2 = t680;
    *(uint8_t*)0x7fff001fefc1 = t681;
    *(uint64_t*)0x7fff001fefc0 = v9863;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = v8827;
    *(uint8_t*)0x7fff001fef9e = v8828;
    *(uint8_t*)0x7fff001fef9d = v8829;
    *(uint8_t*)0x7fff001fef9c = v8830;
    *(uint8_t*)0x7fff001fef9b = v8831;
    *(uint8_t*)0x7fff001fef9a = v8832;
    *(uint8_t*)0x7fff001fef99 = v8833;
    *(uint8_t*)0x7fff001fef97 = v8838;
    *(uint8_t*)0x7fff001fef96 = v8839;
    *(uint8_t*)0x7fff001fef95 = v8840;
    *(uint8_t*)0x7fff001fef94 = v8841;
    *(uint8_t*)0x7fff001fef93 = v8842;
    *(uint8_t*)0x7fff001fef92 = v8843;
    *(uint8_t*)0x7fff001fef91 = v8844;
    *(uint128_t*)0x7fff001fef90 = v9826;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
    *(uint8_t*)0x7fff001fef8f = v8978;
    *(uint8_t*)0x7fff001fef8e = v8979;
    *(uint8_t*)0x7fff001fef8d = v8980;
    *(uint8_t*)0x7fff001fef8c = v8981;
    *(uint8_t*)0x7fff001fef8b = v8982;
    *(uint8_t*)0x7fff001fef8a = v8983;
    *(uint8_t*)0x7fff001fef89 = v8984;
    *(uint8_t*)0x7fff001fef88 = v8985;
    *(uint8_t*)0x7fff001fef87 = v9052;
    *(uint8_t*)0x7fff001fef86 = v9053;
    *(uint8_t*)0x7fff001fef85 = v9054;
    *(uint8_t*)0x7fff001fef84 = v9055;
    *(uint8_t*)0x7fff001fef83 = v9056;
    *(uint8_t*)0x7fff001fef82 = v9057;
    *(uint8_t*)0x7fff001fef81 = v9058;
    *(uint128_t*)0x7fff001fef80 = v9835;

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
    *(uint8_t*)0x7fff001fef7f = v9063;
    *(uint8_t*)0x7fff001fef7e = v9064;
    *(uint8_t*)0x7fff001fef7d = v9065;
    *(uint8_t*)0x7fff001fef7c = v9066;
    *(uint8_t*)0x7fff001fef7b = v9067;
    *(uint8_t*)0x7fff001fef7a = v9068;
    *(uint8_t*)0x7fff001fef79 = v9069;
    *(uint8_t*)0x7fff001fef78 = v9070;
    *(uint8_t*)0x7fff001fef77 = v9074;
    *(uint8_t*)0x7fff001fef76 = v9075;
    *(uint8_t*)0x7fff001fef75 = v9076;
    *(uint8_t*)0x7fff001fef74 = v9077;
    *(uint8_t*)0x7fff001fef73 = v9078;
    *(uint8_t*)0x7fff001fef72 = v9079;
    *(uint8_t*)0x7fff001fef71 = v9080;
    *(uint128_t*)0x7fff001fef70 = v9840;

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t682;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t683;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t684;
    *(uint8_t*)0x7fff001fee96 = t685;
    *(uint8_t*)0x7fff001fee95 = t686;
    *(uint8_t*)0x7fff001fee94 = t687;
    *(uint8_t*)0x7fff001fee93 = t688;
    *(uint8_t*)0x7fff001fee92 = t689;
    *(uint8_t*)0x7fff001fee91 = t690;
    *(uint64_t*)0x7fff001fee90 = v10082;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v10184;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t691;
    *(uint8_t*)0x7fff001fee7e = t692;
    *(uint8_t*)0x7fff001fee7d = t693;
    *(uint8_t*)0x7fff001fee7c = t694;
    *(uint8_t*)0x7fff001fee7b = t695;
    *(uint8_t*)0x7fff001fee7a = t696;
    *(uint8_t*)0x7fff001fee79 = t697;
    *(uint64_t*)0x7fff001fee78 = v10143;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10186;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v10159;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v10180;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t698;
    *(uint8_t*)0x7fff001fee26 = t699;
    *(uint8_t*)0x7fff001fee25 = t700;
    *(uint8_t*)0x7fff001fee24 = t701;
    *(uint8_t*)0x7fff001fee23 = t702;
    *(uint8_t*)0x7fff001fee22 = t703;
    *(uint8_t*)0x7fff001fee21 = t704;
    *(uint64_t*)0x7fff001fee20 = v10080;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
