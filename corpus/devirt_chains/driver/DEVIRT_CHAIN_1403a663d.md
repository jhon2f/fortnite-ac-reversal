# Devirtualized pseudocode — chain driver_1403a663d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a663d` |
| seed | `0x6950a81c1688e2f6` |
| insns_emulated | `3515` |
| expected_insns | `1330` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaa14c09623951669` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1252 |
| raw mem_writes | 5620 |
| stmts after lifting | 2710 |
| constant-only writes before fold | 1600 |
| constant-only writes after fold  | 1600 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 992 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 7.59 |

## Final register state (meta.final_regs)

```
   rax = 0xaa14c096239505d3
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaa14c0962395166b
```

## CSE common sub-expressions

```
    t1 = (v6243 ^ v6239)
    t2 = (v6245 * v6239)
    t3 = (v6256 >> 0x3c)
    t4 = (v6265 >> 0x20)
    t5 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
    t6 = (v6274 ^ v6252)
    t7 = (v6303 * v6239)
    t8 = (v6316 ^ v6314)
    t9 = (v6318 * v6314)
   t10 = (v6329 >> 0x3c)
   t11 = (v6338 >> 0x20)
   t12 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
   t13 = (v6347 ^ v6325)
   t14 = (v6354 * v6314)
   t15 = (v6310 ^ v6361)
   t16 = (v6374 ^ v6372)
   t17 = (v6378 * v6372)
   t18 = (v6389 >> 0x3c)
   t19 = (v6398 >> 0x20)
   t20 = (v6400 >> (zext<64>(extract<7:0>(v6391)) & 0x3f))
   t21 = (v6414 ^ v6365)
   t22 = (v6407 ^ v6385)
   t23 = (v6423 * v6372)
   t24 = (v6430 ^ v6361)
   t25 = (v6441 ^ v6434)
   t26 = (v6443 | v6416)
   t27 = concat(0x0, ((v6554 == 1) ? 0x1 : 0x0))
   t28 = (v6560 ^ v6558)
   t29 = (v6562 * v6558)
   t30 = (v6573 >> 0x3c)
   t31 = (v6582 >> 0x20)
   t32 = (v6584 >> (zext<64>(extract<7:0>(v6575)) & 0x3f))
   t33 = concat(0x0, (((v6554 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v6591 ^ v6569)
   t35 = (v6605 * v6558)
   t36 = (v6612 ^ v6361)
   t37 = concat(0x0, ((v6638 == 1) ? 0x1 : 0x0))
   t38 = (v6646 ^ v6644)
   t39 = (v6648 * v6644)
   t40 = (v6659 >> 0x3c)
   t41 = (v6668 >> 0x20)
   t42 = (v6670 >> (zext<64>(extract<7:0>(v6661)) & 0x3f))
   t43 = zext<?>(v6685)
   t44 = zext<?>(v6688)
   t45 = (v6677 ^ v6655)
   t46 = (v6709 * v6644)
   t47 = (v6716 ^ v6361)
   t48 = (v6720 - v6450)
   t49 = (v6735 - v6547)
   t50 = (v6757 ^ v6753)
   t51 = (v6759 * v6753)
   t52 = (v6770 >> 0x3c)
   t53 = (v6779 >> 0x20)
   t54 = (v6781 >> (zext<64>(extract<7:0>(v6772)) & 0x3f))
   t55 = (v6795 + v6743)
   t56 = (v6788 ^ v6766)
   t57 = (v6805 * v6753)
   t58 = (v6818 ^ v6816)
   t59 = (v6820 * v6816)
   t60 = (v6831 >> 0x3c)
   t61 = (v6840 >> 0x20)
   t62 = (v6842 >> (zext<64>(extract<7:0>(v6833)) & 0x3f))
   t63 = (v6849 ^ v6827)
   t64 = (v6856 * v6816)
   t65 = (v6863 ^ v6812)
   t66 = (v6876 ^ v6874)
   t67 = (v6878 * v6874)
   t68 = (v6889 >> 0x3c)
   t69 = (v6898 >> 0x20)
   t70 = (v6900 >> (zext<64>(extract<7:0>(v6891)) & 0x3f))
   t71 = (v6914 ^ v6867)
   t72 = (v6907 ^ v6885)
   t73 = (v6923 * v6874)
   t74 = (v6930 ^ v6812)
   t75 = (v6941 ^ v6934)
   t76 = (v6943 | v6916)
   t77 = (v6959 ^ v6957)
   t78 = (v6961 * v6957)
   t79 = (v6972 >> 0x3c)
   t80 = (v6981 >> 0x20)
   t81 = (v6983 >> (zext<64>(extract<7:0>(v6974)) & 0x3f))
   t82 = (v6990 ^ v6968)
   t83 = (v6997 * v6957)
   t84 = (v7004 ^ v6812)
   t85 = (v7015 ^ v7008)
   t86 = (v6797 * v6696)
   t87 = (v6751 + v7024)
   t88 = (v7052 + v6494)
   t89 = (v7067 - v7065)
   t90 = (v7017 | v6950)
   t91 = concat(0x0, ((v7106 == 1) ? 0x1 : 0x0))
   t92 = (v7146 ^ v7144)
   t93 = (v7148 * v7144)
   t94 = (v7159 >> 0x3c)
   t95 = (v7168 >> 0x20)
   t96 = (v7170 >> (zext<64>(extract<7:0>(v7161)) & 0x3f))
   t97 = (v7177 ^ v7155)
   t98 = (v7219 * v7144)
   t99 = (v7226 ^ v6812)
  t100 = (v7230 - v6450)
  t101 = (v7256 - v7039)
  t102 = (v7264 - v7024)
  t103 = (v7288 + v7280)
  t104 = (v7365 - v7315)
  t105 = (v7737 - v7024)
  t106 = (v7777 + v7769)
  t107 = (v7789 + v7052)
  t108 = (v7880 - v7869)
  t109 = (v7939 - v7869)
  t110 = (v7975 | v7977)
  t111 = (v7957 * v7979)
  t112 = (v7949 + v7997)
  t113 = (v7965 - v7997)
  t114 = zext<?>(v8090)
  t115 = zext<?>(v8098)
  t116 = zext<?>(v8105)
  t117 = (v8116 - v8114)
  t118 = (v8156 | v7973)
  t119 = (v8118 * v8163)
  t120 = (v8181 + v8114)
  t121 = zext<?>(v8206)
  t122 = zext<?>(v8209)
  t123 = zext<?>(v8217)
  t124 = zext<?>(v8225)
  t125 = (v8242 >> 0x1d)
  t126 = zext<?>(v8251)
  t127 = zext<?>(v8254)
  t128 = zext<?>(v8262)
  t129 = zext<?>(v8265)
  t130 = concat(0x0, (((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((~(v8299) & ~(v8303)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v8307)
  t133 = zext<?>(v8318)
  t134 = zext<?>(v8326)
  t135 = zext<?>(v8335)
  t136 = zext<?>(v8344)
  t137 = (v8336 << 0x1d)
  t138 = (v8226 | v8352)
  t139 = (v8373 >> 0x3a)
  t140 = concat(0x0, (0x25 | extract<7:0>(v8375)))
  t141 = concat(extract<63:8>(v8255), (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v8401)
  t143 = concat(extract<63:8>(v8402), ((v8415 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, ((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) & ((v8415 == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, (((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) & ((v8415 == 1) ? 0x1 : 0x0)) | (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0)))
  t146 = (0xfffffffffff7d95d + (v8441 + v8443))
  t147 = concat(extract<63:8>(v8471), (((~(v8435) & ~(v8439)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v8499)
  t149 = zext<?>(v8508)
  t150 = concat(extract<63:8>(v8509), ((v8522 == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, (0x25 + extract<7:0>(v8375)))
  t152 = concat(0x0, ((0x25 + extract<7:0>(v8375)) + (((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) & ((v8415 == 1) ? 0x1 : 0x0)) | (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0))))
  t153 = concat(0x0, ((((~(v8299) & ~(v8303)) == 1) ? 0x1 : 0x0) & ((v8522 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, (((((~(v8299) & ~(v8303)) == 1) ? 0x1 : 0x0) & ((v8522 == 1) ? 0x1 : 0x0)) | (((~(v8435) & ~(v8439)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, ((((((~(v8299) & ~(v8303)) == 1) ? 0x1 : 0x0) & ((v8522 == 1) ? 0x1 : 0x0)) | (((~(v8435) & ~(v8439)) == 1) ? 0x1 : 0x0)) + (0x25 | extract<7:0>(v8375))))
  t156 = concat(0x0, (((0x25 + extract<7:0>(v8375)) + (((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) & ((v8415 == 1) ? 0x1 : 0x0)) | (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0))) - ((((((~(v8299) & ~(v8303)) == 1) ? 0x1 : 0x0) & ((v8522 == 1) ? 0x1 : 0x0)) | (((~(v8435) & ~(v8439)) == 1) ? 0x1 : 0x0)) + (0x25 | extract<7:0>(v8375)))))
  t157 = (v8572 & v8359)
  t158 = zext<?>(v8582)
  t159 = (v8583 << 0x3a)
  t160 = (v8574 | v8585)
  t161 = (v8599 - v8592)
  t162 = (v8601 * v8609)
  t163 = (v8611 + v8592)
  t164 = (v8709 - v8592)
  t165 = (v8711 * v8609)
  t166 = (v8719 + v8592)
  t167 = (v8843 - v8845)
  t168 = (v8847 * v8609)
  t169 = (v8855 + v8845)
  t170 = (v8918 + v7230)
  t171 = (v8938 * v7979)
  t172 = (v8920 + v8966)
  t173 = -(v8946)
  t174 = (v9071 - v8946)
  t175 = (v9195 | v6689)
  t176 = (v9209 - v9211)
  t177 = (v9213 * v9221)
  t178 = (v9228 + v9211)
  t179 = (v9255 - v9253)
  t180 = (v9221 | v9265)
  t181 = (v9267 * v9257)
  t182 = (v9274 + v9253)
  t183 = (v9541 * v7979)
  t184 = (v9531 - v9549)
  t185 = (v9561 + v9553)
  t186 = (v9575 + v9523)
  t187 = (v9603 + v9549)
  t188 = (v9635 + v9627)
  t189 = (v9637 + v8445)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v3074)
  t275 = extract<55:48>(v3074)
  t276 = extract<47:40>(v3074)
  t277 = extract<39:32>(v3074)
  t278 = extract<31:24>(v3074)
  t279 = extract<23:16>(v3074)
  t280 = extract<15:8>(v3074)
  t281 = extract<63:56>(v3087)
  t282 = extract<55:48>(v3087)
  t283 = extract<47:40>(v3087)
  t284 = extract<39:32>(v3087)
  t285 = extract<31:24>(v3087)
  t286 = extract<23:16>(v3087)
  t287 = extract<15:8>(v3087)
  t288 = extract<63:56>(v3100)
  t289 = extract<55:48>(v3100)
  t290 = extract<47:40>(v3100)
  t291 = extract<39:32>(v3100)
  t292 = extract<31:24>(v3100)
  t293 = extract<23:16>(v3100)
  t294 = extract<15:8>(v3100)
  t295 = extract<63:56>(v3115)
  t296 = extract<55:48>(v3115)
  t297 = extract<47:40>(v3115)
  t298 = extract<39:32>(v3115)
  t299 = extract<31:24>(v3115)
  t300 = extract<23:16>(v3115)
  t301 = extract<15:8>(v3115)
  t302 = extract<63:56>(v3141)
  t303 = extract<55:48>(v3141)
  t304 = extract<47:40>(v3141)
  t305 = extract<39:32>(v3141)
  t306 = extract<31:24>(v3141)
  t307 = extract<23:16>(v3141)
  t308 = extract<15:8>(v3141)
  t309 = extract<63:56>(v3154)
  t310 = extract<55:48>(v3154)
  t311 = extract<47:40>(v3154)
  t312 = extract<39:32>(v3154)
  t313 = extract<31:24>(v3154)
  t314 = extract<23:16>(v3154)
  t315 = extract<15:8>(v3154)
  t316 = extract<63:56>(v3167)
  t317 = extract<55:48>(v3167)
  t318 = extract<47:40>(v3167)
  t319 = extract<39:32>(v3167)
  t320 = extract<31:24>(v3167)
  t321 = extract<23:16>(v3167)
  t322 = extract<15:8>(v3167)
  t323 = (v6616 - v6623)
  t324 = (((v6554 == 1) ? 0x1 : 0x0) & 0x1)
  t325 = zext<?>(v6684)
  t326 = (extract<31:0>(v6642) & v6685)
  t327 = extract<63:56>(v6689)
  t328 = extract<55:48>(v6689)
  t329 = extract<47:40>(v6689)
  t330 = extract<39:32>(v6689)
  t331 = extract<31:24>(v6688)
  t332 = extract<23:16>(v6688)
  t333 = extract<15:8>(v6688)
  t334 = extract<63:56>(v7052)
  t335 = extract<55:48>(v7052)
  t336 = extract<47:40>(v7052)
  t337 = extract<39:32>(v7052)
  t338 = extract<31:24>(v7052)
  t339 = extract<23:16>(v7052)
  t340 = extract<15:8>(v7052)
  t341 = extract<63:56>(v7230)
  t342 = extract<55:48>(v7230)
  t343 = extract<47:40>(v7230)
  t344 = extract<39:32>(v7230)
  t345 = extract<31:24>(v7230)
  t346 = extract<23:16>(v7230)
  t347 = extract<15:8>(v7230)
  t348 = extract<63:56>(v7827)
  t349 = extract<55:48>(v7827)
  t350 = extract<47:40>(v7827)
  t351 = extract<39:32>(v7827)
  t352 = extract<31:24>(v7827)
  t353 = extract<23:16>(v7827)
  t354 = extract<15:8>(v7827)
  t355 = extract<63:56>(v7979)
  t356 = extract<55:48>(v7979)
  t357 = extract<47:40>(v7979)
  t358 = extract<39:32>(v7979)
  t359 = extract<31:24>(v7979)
  t360 = extract<23:16>(v7979)
  t361 = extract<15:8>(v7979)
  t362 = extract<63:56>(v8065)
  t363 = extract<55:48>(v8065)
  t364 = extract<47:40>(v8065)
  t365 = extract<39:32>(v8065)
  t366 = extract<31:24>(v8065)
  t367 = extract<23:16>(v8065)
  t368 = extract<15:8>(v8065)
  t369 = (0xe388a638 | extract<31:0>(v8088))
  t370 = extract<31:0>((v8084 + v8088))
  t371 = (v8098 - v8090)
  t372 = extract<63:56>(v8163)
  t373 = extract<55:48>(v8163)
  t374 = extract<47:40>(v8163)
  t375 = extract<39:32>(v8163)
  t376 = extract<31:24>(v8163)
  t377 = extract<23:16>(v8163)
  t378 = extract<15:8>(v8163)
  t379 = extract<63:56>(v8185)
  t380 = extract<55:48>(v8185)
  t381 = extract<47:40>(v8185)
  t382 = extract<39:32>(v8185)
  t383 = extract<31:24>(v8185)
  t384 = extract<23:16>(v8185)
  t385 = extract<15:8>(v8185)
  t386 = extract<31:0>(v8088)
  t387 = (v8206 & 0x1fffffff)
  t388 = (v8098 & 0x1fffffff)
  t389 = (v8105 & 0x1fffffff)
  t390 = extract<31:0>(v8244)
  t391 = (v8251 & 0x1fffffff)
  t392 = extract<31:0>((v8244 + v8235))
  t393 = (extract<31:0>(v8244) | 0xb81b15c7)
  t394 = (v8209 - v8217)
  t395 = (v8225 - v8217)
  t396 = (v8262 + extract<31:0>(v8288))
  t397 = (v8307 & 0x1fffffff)
  t398 = (v8307 - v8265)
  t399 = (v8326 - extract<31:0>(v8305))
  t400 = (0x1fffffff & v8335)
  t401 = (v8254 - v8318)
  t402 = (0xb81b15c7 + extract<31:0>(v8288))
  t403 = (v8401 & 0x1fffffff)
  t404 = (v8344 - v8318)
  t405 = extract<63:56>(v8445)
  t406 = extract<55:48>(v8445)
  t407 = extract<47:40>(v8445)
  t408 = extract<39:32>(v8445)
  t409 = extract<31:24>(v8445)
  t410 = extract<23:16>(v8445)
  t411 = extract<15:8>(v8445)
  t412 = extract<63:56>(v8471)
  t413 = extract<55:48>(v8471)
  t414 = extract<47:40>(v8471)
  t415 = extract<39:32>(v8471)
  t416 = extract<31:24>(v8471)
  t417 = extract<23:16>(v8471)
  t418 = extract<15:8>(v8471)
  t419 = extract<63:56>(v8486)
  t420 = extract<55:48>(v8486)
  t421 = extract<47:40>(v8486)
  t422 = extract<39:32>(v8486)
  t423 = extract<31:24>(v8486)
  t424 = extract<23:16>(v8486)
  t425 = extract<15:8>(v8486)
  t426 = (v8265 + extract<31:0>(v8305))
  t427 = -(v8499)
  t428 = (v8508 & 0x1fffffff)
  t429 = (((0x25 + extract<7:0>(v8375)) + (((((~(v8282) & ~(v8286)) == 1) ? 0x1 : 0x0) & ((v8415 == 1) ? 0x1 : 0x0)) | (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0))) - ((((((~(v8299) & ~(v8303)) == 1) ? 0x1 : 0x0) & ((v8522 == 1) ? 0x1 : 0x0)) | (((~(v8435) & ~(v8439)) == 1) ? 0x1 : 0x0)) + (0x25 | extract<7:0>(v8375))))
  t430 = zext<?>(v8581)
  t431 = extract<63:56>(v8615)
  t432 = extract<55:48>(v8615)
  t433 = extract<47:40>(v8615)
  t434 = extract<39:32>(v8615)
  t435 = extract<31:24>(v8615)
  t436 = extract<23:16>(v8615)
  t437 = extract<15:8>(v8615)
  t438 = extract<63:56>(v8723)
  t439 = extract<55:48>(v8723)
  t440 = extract<47:40>(v8723)
  t441 = extract<39:32>(v8723)
  t442 = extract<31:24>(v8723)
  t443 = extract<23:16>(v8723)
  t444 = extract<15:8>(v8723)
  t445 = extract<63:56>(v8859)
  t446 = extract<55:48>(v8859)
  t447 = extract<47:40>(v8859)
  t448 = extract<39:32>(v8859)
  t449 = extract<31:24>(v8859)
  t450 = extract<23:16>(v8859)
  t451 = extract<15:8>(v8859)
  t452 = extract<63:56>(v9163)
  t453 = extract<55:48>(v9163)
  t454 = extract<47:40>(v9163)
  t455 = extract<39:32>(v9163)
  t456 = extract<31:24>(v9163)
  t457 = extract<23:16>(v9163)
  t458 = extract<15:8>(v9163)
  t459 = extract<63:56>(v9232)
  t460 = extract<55:48>(v9232)
  t461 = extract<47:40>(v9232)
  t462 = extract<39:32>(v9232)
  t463 = extract<31:24>(v9232)
  t464 = extract<23:16>(v9232)
  t465 = extract<15:8>(v9232)
  t466 = extract<63:56>(v9278)
  t467 = extract<55:48>(v9278)
  t468 = extract<47:40>(v9278)
  t469 = extract<39:32>(v9278)
  t470 = extract<31:24>(v9278)
  t471 = extract<23:16>(v9278)
  t472 = extract<15:8>(v9278)
  t473 = extract<63:56>(v9297)
  t474 = extract<55:48>(v9297)
  t475 = extract<47:40>(v9297)
  t476 = extract<39:32>(v9297)
  t477 = extract<31:24>(v9297)
  t478 = extract<23:16>(v9297)
  t479 = extract<15:8>(v9297)
  t480 = extract<7:0>(v9713)
  t481 = (0x2 * extract<7:0>(v9713))
  t482 = (0x3 * extract<7:0>(v9713))
  t483 = (0x4 * extract<7:0>(v9713))
  t484 = (0x5 * extract<7:0>(v9713))
  t485 = (0x6 * extract<7:0>(v9713))
  t486 = (0x7 * extract<7:0>(v9713))
  t487 = (0x8 * extract<7:0>(v9713))
  t488 = (0x9 * extract<7:0>(v9713))
  t489 = (0xa * extract<7:0>(v9713))
  t490 = (0xb * extract<7:0>(v9713))
  t491 = (0xc * extract<7:0>(v9713))
  t492 = (0xd * extract<7:0>(v9713))
  t493 = (0xe * extract<7:0>(v9713))
  t494 = (0xf * extract<7:0>(v9713))
  t495 = (0x10 * extract<7:0>(v9713))
  t496 = (0x11 * extract<7:0>(v9713))
  t497 = (0x12 * extract<7:0>(v9713))
  t498 = (0x13 * extract<7:0>(v9713))
  t499 = (0x14 * extract<7:0>(v9713))
  t500 = (0x15 * extract<7:0>(v9713))
  t501 = (0x16 * extract<7:0>(v9713))
  t502 = (0x17 * extract<7:0>(v9713))
  t503 = (0x18 * extract<7:0>(v9713))
  t504 = (0x19 * extract<7:0>(v9713))
  t505 = (0x1a * extract<7:0>(v9713))
  t506 = (0x1b * extract<7:0>(v9713))
  t507 = (0x1c * extract<7:0>(v9713))
  t508 = (0x1d * extract<7:0>(v9713))
  t509 = (0x1e * extract<7:0>(v9713))
  t510 = (0x1f * extract<7:0>(v9713))
  t511 = (0x20 * extract<7:0>(v9713))
  t512 = (0x21 * extract<7:0>(v9713))
  t513 = (0x22 * extract<7:0>(v9713))
  t514 = (0x23 * extract<7:0>(v9713))
  t515 = (0x24 * extract<7:0>(v9713))
  t516 = (0x25 * extract<7:0>(v9713))
  t517 = (0x26 * extract<7:0>(v9713))
  t518 = (0x27 * extract<7:0>(v9713))
  t519 = (0x28 * extract<7:0>(v9713))
  t520 = (0x29 * extract<7:0>(v9713))
  t521 = (0x2a * extract<7:0>(v9713))
  t522 = (0x2b * extract<7:0>(v9713))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421bac92: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14163fa86: mov rbp, rsp
    rbp = v2770;

    // 0x14163fa90: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14163fb05: mov rdi, rcx
    rdi = v2931;

    // 0x14163fb25: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14163fb41: mov rbx, rdx
    rbx = v2987;

    // 0x14163fb44: mov r10, rdx
    r10 = v2987;

    // 0x14163fb4a: mov rdx, rbx
    rdx = v2993;

    // 0x14163fb5d: mov rdx, rdi
    rdx = v2933;

    // 0x14163fb60: or rdx, rcx
    rdx = v3021;

    // 0x14163fb63: imul rsi, rdx
    rsi = v3013;

    // 0x14163fb74: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14163fb7f: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14163fb8b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14163fb94: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14163fba3: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14163fbab: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14163fbba: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14163fbc6: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14163fbd5: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14163fbe1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14163fc0b: mov rsi, rbx
    rsi = v2993;

    // 0x14163fc1e: imul rdi, rdx
    rdi = v3214;

    // 0x14163fc43: mov rsi, rbx
    rsi = v2993;

    // 0x14163fc56: imul rdi, rdx
    rdi = v3276;

    // 0x14163fc7b: mov rsi, rbx
    rsi = v2993;

    // 0x14163fcb8: imul rdi, rdx
    rdi = v3338;

    // 0x14163fccd: mov rax, r10
    rax = v2991;

    // 0x14163fcd3: mov r8, rax
    r8 = v3409;

    // 0x14163fce6: imul r9, rdx
    r9 = v3429;

    // 0x14163fd0b: mov rdi, rax
    rdi = v3409;

    // 0x14163fd1e: imul r8, rdx
    r8 = v3491;

    // 0x14163fd52: mov rdi, rax
    rdi = v3409;

    // 0x14163fd65: imul r8, rdx
    r8 = v3566;

    // 0x14163fdaa: imul rsi, rdx
    rsi = v3644;

    // 0x14163fdbf: mov rax, rbx
    rax = v2993;

    // 0x14163fdd5: imul rsi, rdx
    rsi = v3688;

    // 0x14163fe27: mov rsi, rbx
    rsi = v2993;

    // 0x14163fe3a: imul r8, rdx
    r8 = v3798;

    // 0x14163fe51: mov rsi, rbx
    rsi = v2993;

    // 0x14163fe64: imul r9, rdx
    r9 = v3847;

    // 0x14163fe9a: mov r9, rbx
    r9 = v2993;

    // 0x14163fead: imul r10, rdx
    r10 = v3938;

    // 0x14163fed4: mov r9, rbx
    r9 = v2993;

    // 0x14163fee7: imul r10, rdx
    r10 = v4008;

    // 0x14163ff32: mov r14, r11
    r14 = v2792;

    // 0x14163ff35: mov rdx, rbx
    rdx = v2993;

    // 0x14163ff48: mov rdx, rax
    rdx = v4112;

    // 0x14163ff4b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2901;

    // 0x14163ff4f: imul rdx, r9
    rdx = v4120;

    // 0x14163ff7c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2871;

    // 0x14163ff84: sub rax, r8
    rax = v4163;

    // 0x14163ff87: add r10, r8
    r10 = v4179;

    // 0x14163ff8f: add r10, rax
    r10 = v4201;

    // 0x14163ffc0: add rcx, rdx
    rcx = v4250;

    // 0x14163ffdb: mov rdx, rax
    rdx = v4290;

    // 0x14163ffde: mov rcx, r15
    rcx = v2976;

    // 0x14163ffe4: mov rdi, rdx
    rdi = v4296;

    // 0x141640014: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3128;

    // 0x141640023: add r15, r11
    r15 = v4343;

    // 0x141640026: imul r15, r9
    r15 = v4366;

    // 0x14164002a: mov rsi, rbx
    rsi = v2993;

    // 0x141640046: mov r9, qword ptr [rbp - 0x30]
    r9 = v2841;

    // 0x14164004a: imul r11, r9
    r11 = v4398;

    // 0x14164006c: mov rsi, rax
    rsi = v4467;

    // 0x14164008c: mov rsi, r13
    rsi = v3113;

    // 0x14164008f: mov r13, rcx
    r13 = v4294;

    // 0x1416400b3: add r12, r15
    r12 = v4545;

    // 0x1416400b6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2901;

    // 0x1416400ba: imul r12, rcx
    r12 = v4557;

    // 0x1416400be: mov r11, rbx
    r11 = v2993;

    // 0x1416400da: imul r15, r9
    r15 = v4591;

    // 0x14164012a: add rax, r15
    rax = v4692;

    // 0x14164012d: mov rdi, rcx
    rdi = v4565;

    // 0x141640130: imul rax, rcx
    rax = v4715;

    // 0x141640147: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4294;

    // 0x141640154: imul rsi, r9
    rsi = v4747;

    // 0x14164015f: mov rax, rbx
    rax = v4755;

    // 0x14164019d: add rcx, r11
    rcx = v4845;

    // 0x1416401a0: imul rcx, rdi
    rcx = v4857;

    // 0x1416401d4: imul rsi, r9
    rsi = v4896;

    // 0x1416401ee: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2871;

    // 0x1416401f6: add rsi, rax
    rsi = v4951;

    // 0x1416401f9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3128;

    // 0x1416401fd: mov rax, rdx
    rax = v4973;

    // 0x14164022d: add rdx, rcx
    rdx = v4986;

    // 0x14164027d: mov rax, rdx
    rax = v5005;

    // 0x141640284: mov r15, rdx
    r15 = v5005;

    // 0x1416402b0: mov r8, qword ptr [rbp - 0x50]
    r8 = v4262;

    // 0x1416402db: mov r9, rdx
    r9 = v5005;

    // 0x141640317: mov r10, qword ptr [rbp - 0x48]
    r10 = v4428;

    // 0x14164031b: mov r10, qword ptr [r8 + r10]
    r10 = v5182;

    // 0x141640349: mov rax, qword ptr [rbp - 0xd8]
    rax = v3113;

    // 0x141640353: mov rcx, rdx
    rcx = v5397;

    // 0x141640370: mov rbx, r14
    rbx = v4098;

    // 0x141640379: mov r14, qword ptr [rbp - 0x30]
    r14 = v2841;

    // 0x14164037d: imul rdx, r14
    rdx = v5437;

    // 0x1416403a5: add rax, rsi
    rax = v5498;

    // 0x1416403b6: mov rsi, r10
    rsi = v5339;

    // 0x1416403c0: mov rcx, rsi
    rcx = v5540;

    // 0x1416403c7: mov rdx, rsi
    rdx = v5540;

    // 0x1416403db: mov r9, r10
    r9 = v5339;

    // 0x1416403de: mov r11, r10
    r11 = v5339;

    // 0x1416403e8: mov rcx, r9
    rcx = v5582;

    // 0x1416403ef: mov r10, r9
    r10 = v5582;

    // 0x141640421: mov rsi, r11
    rsi = v5573;

    // 0x14164042b: mov rcx, rsi
    rcx = v5661;

    // 0x141640432: mov r8, rsi
    r8 = v5661;

    // 0x14164045d: mov r8, r11
    r8 = v5573;

    // 0x14164046e: mov rcx, r8
    rcx = v5739;

    // 0x141640475: mov r10, r8
    r10 = v5739;

    // 0x1416404a8: mov r8, r11
    r8 = v5573;

    // 0x1416404b2: mov rcx, r8
    rcx = v5822;

    // 0x1416404b9: mov r10, r8
    r10 = v5822;

    // 0x1416404e8: mov r9, rcx
    r9 = v5890;

    // 0x1416404f5: mov r8, qword ptr [rbp - 0x38]
    r8 = v3128;

    // 0x1416404f9: mov rsi, r8
    rsi = v5898;

    // 0x1416404fc: xor rsi, rax
    rsi = v5896;

    // 0x141640503: mov rcx, rsi
    rcx = v5909;

    // 0x14164050a: mov rdx, rsi
    rdx = v5909;

    // 0x141640516: mov r11, qword ptr [rbp - 0x10]
    r11 = v2901;

    // 0x14164051d: mov r10, rcx
    r10 = v5942;

    // 0x141640539: mov rdi, r8
    rdi = v5898;

    // 0x14164053c: xor rdi, rsi
    rdi = v5980;

    // 0x141640543: mov rcx, rdi
    rcx = v5991;

    // 0x14164054a: mov rax, rdi
    rax = v5991;

    // 0x141640568: mov rdi, r8
    rdi = v5898;

    // 0x14164056b: mov r15, r8
    r15 = v5898;

    // 0x14164056e: xor rdi, rsi
    rdi = v6038;

    // 0x141640575: mov rcx, rdi
    rcx = v6051;

    // 0x14164057c: mov r8, rdi
    r8 = v6051;

    // 0x1416405b7: mov rdi, r15
    rdi = v6042;

    // 0x1416405ba: xor rdi, rdx
    rdi = v6123;

    // 0x1416405c1: mov rcx, rdi
    rcx = v6134;

    // 0x1416405c8: mov r8, rdi
    r8 = v6134;

    // 0x1416405f3: sub r15, r9
    r15 = v6190;

    // 0x141640604: imul r15, r10
    r15 = v6211;

    // 0x14164061a: mov r8, qword ptr [rbp - 0x80]
    r8 = v3154;

    // 0x14164061e: mov rdi, r8
    rdi = v6241;

    // 0x141640621: xor rdi, rsi
    rdi = t1;

    // 0x141640624: imul rdi, rsi
    rdi = t2;

    // 0x141640628: mov rcx, rdi
    rcx = v6252;

    // 0x14164062b: shr rcx, 0x3c
    rcx = t3;

    // 0x14164062f: mov rax, rdi
    rax = v6252;

    // 0x141640632: shr rax, 0x20
    rax = t4;

    // 0x141640636: shr rax, cl
    rax = t5;

    // 0x14164063f: mov r11, rcx
    r11 = v6283;

    // 0x141640646: xor rax, rdi
    rax = t6;

    // 0x141640649: imul rax, rsi
    rax = t7;

    // 0x141640657: mov rdi, r8
    rdi = v6241;

    // 0x14164065a: xor rdi, rsi
    rdi = t8;

    // 0x14164065d: imul rdi, rsi
    rdi = t9;

    // 0x141640661: mov rcx, rdi
    rcx = v6325;

    // 0x141640664: shr rcx, 0x3c
    rcx = t10;

    // 0x141640668: mov rdx, rdi
    rdx = v6325;

    // 0x14164066b: shr rdx, 0x20
    rdx = t11;

    // 0x14164066f: shr rdx, cl
    rdx = t12;

    // 0x141640672: xor rdx, rdi
    rdx = t13;

    // 0x141640675: imul rdx, rsi
    rdx = t14;

    // 0x141640679: xor rax, rdx
    rax = t15;

    // 0x141640686: mov rdi, r8
    rdi = v6241;

    // 0x141640689: mov r10, r8
    r10 = v6241;

    // 0x14164068c: xor rdi, rsi
    rdi = t16;

    // 0x14164068f: imul rdi, rsi
    rdi = t17;

    // 0x141640693: mov rcx, rdi
    rcx = v6385;

    // 0x141640696: shr rcx, 0x3c
    rcx = t18;

    // 0x14164069a: mov r8, rdi
    r8 = v6385;

    // 0x14164069d: shr r8, 0x20
    r8 = t19;

    // 0x1416406a1: shr r8, cl
    r8 = t20;

    // 0x1416406ae: xor rcx, rax
    rcx = t21;

    // 0x1416406b1: xor r8, rdi
    r8 = t22;

    // 0x1416406b4: imul r8, rsi
    r8 = t23;

    // 0x1416406b8: xor r8, rdx
    r8 = t24;

    // 0x1416406c5: xor rax, r8
    rax = t25;

    // 0x1416406c8: add r15, r9
    r15 = v6219;

    // 0x1416406e5: mov r9, r14
    r9 = v5464;

    // 0x1416406eb: lea r12, [r15 + r8]
    r12 = v6450;

    // 0x1416406ef: mov r14, r8
    r14 = v6468;

    // 0x14164070f: imul r8, rsi
    r8 = v6511;

    // 0x141640713: mov r11, r8
    r11 = v6543;

    // 0x141640716: or rax, rcx
    rax = t26;

    // 0x141640719: sete sil
    rsi = t27;

    // 0x141640727: mov rdi, r10
    rdi = v6376;

    // 0x14164072a: xor rdi, rax
    rdi = t28;

    // 0x14164072d: imul rdi, rax
    rdi = t29;

    // 0x141640731: mov rcx, rdi
    rcx = v6569;

    // 0x141640734: shr rcx, 0x3c
    rcx = t30;

    // 0x141640738: mov r8, rdi
    r8 = v6569;

    // 0x14164073b: shr r8, 0x20
    r8 = t31;

    // 0x14164073f: shr r8, cl
    r8 = t32;

    // 0x141640742: and sil, r9b
    rsi = t33;

    // 0x141640745: xor r8, rdi
    r8 = t34;

    // 0x141640748: imul r8, rax
    r8 = t35;

    // 0x14164074c: xor r8, rdx
    r8 = t36;

    // 0x14164075e: sete cl
    rcx = t37;

    // 0x141640761: mov r9, rcx
    r9 = v6640;

    // 0x14164076e: mov r8, r10
    r8 = v6376;

    // 0x141640771: xor r8, rdi
    r8 = t38;

    // 0x141640774: imul r8, rdi
    r8 = t39;

    // 0x141640778: mov rcx, r8
    rcx = v6655;

    // 0x14164077b: shr rcx, 0x3c
    rcx = t40;

    // 0x14164077f: mov rax, r8
    rax = v6655;

    // 0x141640782: shr rax, 0x20
    rax = t41;

    // 0x141640786: shr rax, cl
    rax = t42;

    // 0x141640789: movzx ecx, sil
    rcx = t43;

    // 0x14164078d: and r9d, ecx
    r9 = t44;

    // 0x141640790: mov r10, r9
    r10 = v6689;

    // 0x14164079a: xor rax, r8
    rax = t45;

    // 0x14164079d: imul rax, rdi
    rax = t46;

    // 0x1416407a1: xor rax, rdx
    rax = t47;

    // 0x1416407a4: sub rax, r15
    rax = t48;

    // 0x1416407a7: sub rax, r14
    rax = v6727;

    // 0x1416407aa: sub rax, r11
    rax = t49;

    // 0x1416407ad: mov r14, r11
    r14 = v6547;

    // 0x1416407ba: mov r11, qword ptr [rbp - 0x58]
    r11 = v3087;

    // 0x1416407be: mov rsi, r11
    rsi = v6755;

    // 0x1416407c1: xor rsi, rdx
    rsi = t50;

    // 0x1416407c4: imul rsi, rdx
    rsi = t51;

    // 0x1416407c8: mov rcx, rsi
    rcx = v6766;

    // 0x1416407cb: shr rcx, 0x3c
    rcx = t52;

    // 0x1416407cf: mov r9, rsi
    r9 = v6766;

    // 0x1416407d2: shr r9, 0x20
    r9 = t53;

    // 0x1416407d6: shr r9, cl
    r9 = t54;

    // 0x1416407e3: add r13, rax
    r13 = t55;

    // 0x1416407e6: xor r9, rsi
    r9 = t56;

    // 0x1416407e9: imul r9, rdx
    r9 = t57;

    // 0x1416407f7: mov rsi, r11
    rsi = v6755;

    // 0x1416407fa: xor rsi, rdx
    rsi = t58;

    // 0x1416407fd: imul rsi, rdx
    rsi = t59;

    // 0x141640801: mov rcx, rsi
    rcx = v6827;

    // 0x141640804: shr rcx, 0x3c
    rcx = t60;

    // 0x141640808: mov rax, rsi
    rax = v6827;

    // 0x14164080b: shr rax, 0x20
    rax = t61;

    // 0x14164080f: shr rax, cl
    rax = t62;

    // 0x141640812: xor rax, rsi
    rax = t63;

    // 0x141640815: imul rax, rdx
    rax = t64;

    // 0x141640819: xor rax, r9
    rax = t65;

    // 0x141640826: mov rsi, r11
    rsi = v6755;

    // 0x141640829: xor rsi, rdx
    rsi = t66;

    // 0x14164082c: imul rsi, rdx
    rsi = t67;

    // 0x141640830: mov rcx, rsi
    rcx = v6885;

    // 0x141640833: shr rcx, 0x3c
    rcx = t68;

    // 0x141640837: mov rdi, rsi
    rdi = v6885;

    // 0x14164083a: shr rdi, 0x20
    rdi = t69;

    // 0x14164083e: shr rdi, cl
    rdi = t70;

    // 0x14164084b: xor rcx, rax
    rcx = t71;

    // 0x14164084e: xor rdi, rsi
    rdi = t72;

    // 0x141640851: imul rdi, rdx
    rdi = t73;

    // 0x141640855: xor rdi, r9
    rdi = t74;

    // 0x141640862: xor rdx, rdi
    rdx = t75;

    // 0x141640865: or rdx, rcx
    rdx = t76;

    // 0x141640872: mov rsi, r11
    rsi = v6755;

    // 0x141640875: xor rsi, rax
    rsi = t77;

    // 0x141640878: imul rsi, rax
    rsi = t78;

    // 0x14164087c: mov rcx, rsi
    rcx = v6968;

    // 0x14164087f: shr rcx, 0x3c
    rcx = t79;

    // 0x141640883: mov rdi, rsi
    rdi = v6968;

    // 0x141640886: shr rdi, 0x20
    rdi = t80;

    // 0x14164088a: shr rdi, cl
    rdi = t81;

    // 0x14164088d: xor rdi, rsi
    rdi = t82;

    // 0x141640890: imul rdi, rax
    rdi = t83;

    // 0x141640894: xor rdi, r9
    rdi = t84;

    // 0x1416408a1: xor rcx, rdi
    rcx = t85;

    // 0x1416408a4: imul r13, r10
    r13 = t86;

    // 0x1416408a8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2871;

    // 0x1416408b2: mov rbx, r14
    rbx = v6751;

    // 0x1416408bc: lea rax, [r14 + r13]
    rax = t87;

    // 0x1416408c7: lea r8, [rax + r12]
    r8 = t88;

    // 0x1416408d5: sub r14, r8
    r14 = t89;

    // 0x1416408e9: or rcx, rdx
    rcx = t90;

    // 0x1416408f6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4619;

    // 0x1416408fa: mov rax, qword ptr [rcx + rdx]
    rax = v5182;

    // 0x14164090f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4777;

    // 0x141640913: mov rax, qword ptr [rcx + rdx]
    rax = v5182;

    // 0x14164091b: sete dil
    rdi = t91;

    // 0x141640929: mov rsi, r11
    rsi = v6755;

    // 0x14164092c: xor rsi, rdx
    rsi = t92;

    // 0x14164092f: imul rsi, rdx
    rsi = t93;

    // 0x141640933: mov rcx, rsi
    rcx = v7155;

    // 0x141640936: shr rcx, 0x3c
    rcx = t94;

    // 0x14164093a: mov rax, rsi
    rax = v7155;

    // 0x14164093d: shr rax, 0x20
    rax = t95;

    // 0x141640941: shr rax, cl
    rax = t96;

    // 0x141640944: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5015;

    // 0x141640948: mov r11, qword ptr [rbp - 0x68]
    r11 = v5042;

    // 0x14164094c: mov r12, qword ptr [rbp - 0x60]
    r12 = v5510;

    // 0x14164095b: xor rax, rsi
    rax = t97;

    // 0x14164095e: imul rax, rdx
    rax = t98;

    // 0x141640962: xor rax, r9
    rax = t99;

    // 0x141640969: sub rax, r15
    rax = t100;

    // 0x14164096c: sub rax, qword ptr [rbp - 0x28]
    rax = v7248;

    // 0x141640970: sub rax, rbx
    rax = t101;

    // 0x141640973: sub rax, r13
    rax = t102;

    // 0x141640976: sub rax, r14
    rax = v7272;

    // 0x141640983: add rbx, rax
    rbx = t103;

    // 0x141640992: add r8, rax
    r8 = v7065;

    // 0x14164099f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3128;

    // 0x1416409a3: mov r10, rsi
    r10 = v7325;

    // 0x1416409a6: xor r10, r9
    r10 = v7323;

    // 0x1416409ad: mov rcx, r10
    rcx = v7336;

    // 0x1416409b4: mov rdx, r10
    rdx = v7336;

    // 0x1416409c8: sub r12, r8
    r12 = t104;

    // 0x1416409dc: mov r10, rsi
    r10 = v7325;

    // 0x1416409df: xor r10, r9
    r10 = v7386;

    // 0x1416409e6: mov rcx, r10
    rcx = v7397;

    // 0x1416409ed: mov rax, r10
    rax = v7397;

    // 0x141640a18: mov r10, rsi
    r10 = v7325;

    // 0x141640a1b: xor r10, rdx
    r10 = v7453;

    // 0x141640a22: mov rcx, r10
    rcx = v7464;

    // 0x141640a29: mov r11, r10
    r11 = v7464;

    // 0x141640a4a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5447;

    // 0x141640a53: mov r10, qword ptr [rbp - 0x20]
    r10 = v2963;

    // 0x141640a78: mov r10, rsi
    r10 = v7325;

    // 0x141640a7b: xor r10, r9
    r10 = v7566;

    // 0x141640a82: mov rcx, r10
    rcx = v7577;

    // 0x141640a89: mov r11, r10
    r11 = v7577;

    // 0x141640abb: xor rsi, r9
    rsi = v7643;

    // 0x141640ac2: mov rcx, rsi
    rcx = v7652;

    // 0x141640ac9: mov r11, rsi
    r11 = v7652;

    // 0x141640ae7: mov rax, r11
    rax = v7701;

    // 0x141640aed: sub rax, qword ptr [rbp - 0x28]
    rax = v7721;

    // 0x141640af8: sub rax, r13
    rax = t105;

    // 0x141640afb: sub rax, r14
    rax = v7745;

    // 0x141640afe: sub rax, rbx
    rax = v7753;

    // 0x141640b01: sub rax, r12
    rax = v7761;

    // 0x141640b0e: add rcx, rax
    rcx = t106;

    // 0x141640b11: mov rax, qword ptr [rbp - 8]
    rax = v6494;

    // 0x141640b1c: add rax, qword ptr [rbp - 0xf0]
    rax = t107;

    // 0x141640b23: add rax, qword ptr [rbp - 0x60]
    rax = v7797;

    // 0x141640b27: add rax, r12
    rax = v7805;

    // 0x141640b2e: mov rbx, r8
    rbx = v7683;

    // 0x141640b31: add rax, rcx
    rax = v7813;

    // 0x141640b38: mov rdx, rdi
    rdx = v7520;

    // 0x141640b43: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7112;

    // 0x141640b4a: mov rax, r15
    rax = v7865;

    // 0x141640b54: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3074;

    // 0x141640b5b: sub rdi, rax
    rdi = t108;

    // 0x141640b64: mov r11, qword ptr [rbp - 0x18]
    r11 = v7201;

    // 0x141640b68: or r11, qword ptr [rbp - 0x30]
    r11 = v7533;

    // 0x141640b6c: mov r9, r11
    r9 = v7901;

    // 0x141640b6f: or r11, rcx
    r11 = v7892;

    // 0x141640b72: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2811;

    // 0x141640b79: or rcx, rsi
    rcx = v7917;

    // 0x141640b7c: mov r8, qword ptr [rbp - 0x10]
    r8 = v6283;

    // 0x141640b80: or rcx, r8
    rcx = v7926;

    // 0x141640b87: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3141;

    // 0x141640b8e: sub rdx, rax
    rdx = t109;

    // 0x141640b91: add rax, rcx
    rax = v7869;

    // 0x141640b94: sub rdx, rcx
    rdx = v7941;

    // 0x141640b97: sub rdi, rcx
    rdi = v7882;

    // 0x141640b9a: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6689;

    // 0x141640ba1: mov rcx, r14
    rcx = v7973;

    // 0x141640ba4: mov r10, qword ptr [rbp - 0x48]
    r10 = v6530;

    // 0x141640ba8: or rcx, r10
    rcx = t110;

    // 0x141640baf: imul rdx, rcx
    rdx = t111;

    // 0x141640bb3: add rax, rdx
    rax = t112;

    // 0x141640bb6: sub rdi, rdx
    rdi = t113;

    // 0x141640bb9: mov rdx, rdi
    rdx = v8009;

    // 0x141640bbc: mov rcx, r9
    rcx = v7908;

    // 0x141640bbf: or rcx, rbx
    rcx = v7825;

    // 0x141640bc6: mov r12, rbx
    r12 = v7825;

    // 0x141640bcd: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7077;

    // 0x141640bd4: or rcx, rdi
    rcx = v8052;

    // 0x141640bdb: add rdx, rax
    rdx = v8001;

    // 0x141640be5: mov rcx, r15
    rcx = v7865;

    // 0x141640bea: mov r15, qword ptr [rbp - 0x110]
    r15 = v3100;

    // 0x141640bf1: or eax, r15d
    rax = t114;

    // 0x141640bf4: lea r9d, [rcx + r15]
    r9 = t115;

    // 0x141640bf8: mov r13, rcx
    r13 = v8084;

    // 0x141640bfb: mov ebx, r9d
    rbx = t115;

    // 0x141640bfe: sub r9d, eax
    r9 = t116;

    // 0x141640c01: mov rax, qword ptr [rbp - 0x80]
    rax = v3154;

    // 0x141640c05: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3087;

    // 0x141640c09: sub rdx, rax
    rdx = t117;

    // 0x141640c0c: mov rcx, rsi
    rcx = v7917;

    // 0x141640c0f: or rcx, rdi
    rcx = v8052;

    // 0x141640c12: or rcx, r10
    rcx = v7977;

    // 0x141640c15: or rcx, r12
    rcx = v8135;

    // 0x141640c18: or rcx, r8
    rcx = v8142;

    // 0x141640c1b: or rcx, r11
    rcx = v8149;

    // 0x141640c1e: or rcx, r14
    rcx = t118;

    // 0x141640c28: imul rdx, rcx
    rdx = t119;

    // 0x141640c2c: add rdx, rax
    rdx = t120;

    // 0x141640c38: mov edx, r15d
    rdx = t121;

    // 0x141640c3b: and edx, edi
    rdx = t122;

    // 0x141640c3d: and ebx, edi
    rbx = t123;

    // 0x141640c3f: and r9d, edi
    r9 = t124;

    // 0x141640c42: mov r12, r13
    r12 = v8101;

    // 0x141640c49: mov rcx, r15
    rcx = v8088;

    // 0x141640c4c: shr rcx, 0x1d
    rcx = t125;

    // 0x141640c50: mov r10d, ecx
    r10 = t126;

    // 0x141640c53: and r10d, edi
    r10 = t127;

    // 0x141640c56: lea r8d, [rcx + r13]
    r8 = t128;

    // 0x141640c5a: or ecx, r13d
    rcx = t129;

    // 0x141640c61: seta al
    rax = t130;

    // 0x141640c69: seta sil
    rsi = t131;

    // 0x141640c6d: add r8d, eax
    r8 = t132;

    // 0x141640c70: mov edx, r8d
    rdx = t132;

    // 0x141640c73: and edx, edi
    rdx = t133;

    // 0x141640c75: sub r8d, ecx
    r8 = t134;

    // 0x141640c78: sub r8d, esi
    r8 = t135;

    // 0x141640c7b: and edi, r8d
    rdi = t136;

    // 0x141640c7e: shl r8, 0x1d
    r8 = t137;

    // 0x141640c82: or r9, r8
    r9 = t138;

    // 0x141640c89: mov r8, r15
    r8 = v8088;

    // 0x141640c8c: shr r8, 0x3a
    r8 = t139;

    // 0x141640c93: or bl, r8b
    rbx = t140;

    // 0x141640c99: seta r10b
    r10 = t141;

    // 0x141640c9d: add r13d, eax
    r13 = t142;

    // 0x141640ca7: sete r13b
    r13 = t143;

    // 0x141640cab: and al, r13b
    rax = t144;

    // 0x141640cae: or al, r10b
    rax = t145;

    // 0x141640cbd: mov rdi, qword ptr [rbp - 8]
    rdi = v7827;

    // 0x141640cc1: lea rdx, [rdx + rdi - 0x826a3]
    rdx = t146;

    // 0x141640ccd: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x141640cd7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8065;

    // 0x141640ce2: seta dl
    rdx = t147;

    // 0x141640ce5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8185;

    // 0x141640ced: add ecx, esi
    rcx = t148;

    // 0x141640cef: neg ecx
    rcx = t149;

    // 0x141640cf7: sete cl
    rcx = t150;

    // 0x141640cfa: add r12b, r8b
    r12 = t151;

    // 0x141640cfd: add r12b, al
    r12 = t152;

    // 0x141640d00: and sil, cl
    rsi = t153;

    // 0x141640d03: or sil, dl
    rsi = t154;

    // 0x141640d06: add sil, bl
    rsi = t155;

    // 0x141640d09: sub r12b, sil
    r12 = t156;

    // 0x141640d16: and rax, r9
    rax = t157;

    // 0x141640d19: movzx ecx, r12b
    rcx = t158;

    // 0x141640d1d: shl rcx, 0x3a
    rcx = t159;

    // 0x141640d21: or rax, rcx
    rax = t160;

    // 0x141640d24: mov rcx, r15
    rcx = v8088;

    // 0x141640d27: sub rcx, rax
    rcx = t161;

    // 0x141640d2a: mov r9, qword ptr [rbp - 0x90]
    r9 = v8163;

    // 0x141640d31: imul rcx, r9
    rcx = t162;

    // 0x141640d35: add rcx, rax
    rcx = t163;

    // 0x141640d49: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4294;

    // 0x141640d6f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2931;

    // 0x141640d76: or rdx, qword ptr [rbp - 0x40]
    rdx = v8658;

    // 0x141640d7a: or rdx, r11
    rdx = v8660;

    // 0x141640d7d: imul rdx, rsi
    rdx = v8650;

    // 0x141640d81: mov rsi, rdx
    rsi = v8674;

    // 0x141640d9b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3115;

    // 0x141640da2: sub rcx, rax
    rcx = t164;

    // 0x141640da5: imul rcx, r9
    rcx = t165;

    // 0x141640da9: add rcx, rax
    rcx = t166;

    // 0x141640dc1: mov r11, qword ptr [rbp - 0x38]
    r11 = v3128;

    // 0x141640dc9: mov r13, qword ptr [rbp - 0x50]
    r13 = v5942;

    // 0x141640ddb: mov rdi, r13
    rdi = v8754;

    // 0x141640de2: add rdi, rcx
    rdi = v8748;

    // 0x141640dfb: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5447;

    // 0x141640e05: add rax, r14
    rax = v8788;

    // 0x141640e15: add rcx, r13
    rcx = v8805;

    // 0x141640e18: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6283;

    // 0x141640e20: add rdi, rcx
    rdi = v8823;

    // 0x141640e23: sub r13, rcx
    r13 = v8774;

    // 0x141640e26: mov rax, qword ptr [rbp - 0x98]
    rax = v3167;

    // 0x141640e2d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7129;

    // 0x141640e31: sub rax, rbx
    rax = t167;

    // 0x141640e34: imul rax, r9
    rax = t168;

    // 0x141640e38: add rax, rbx
    rax = t169;

    // 0x141640e42: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3061;

    // 0x141640e5d: add rbx, rax
    rbx = v8845;

    // 0x141640e60: sub r12, rax
    r12 = v8880;

    // 0x141640e6d: add r10, qword ptr [rbp - 0x70]
    r10 = t170;

    // 0x141640e71: add r14, r13
    r14 = v8835;

    // 0x141640e74: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5397;

    // 0x141640e7b: add rdx, r14
    rdx = v8936;

    // 0x141640e7e: imul rdx, qword ptr [rbp - 0x20]
    rdx = t171;

    // 0x141640e90: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7077;

    // 0x141640e9b: sub r12, rax
    r12 = v8910;

    // 0x141640e9e: add r10, r12
    r10 = t172;

    // 0x141640ea1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7201;

    // 0x141640ea9: or rcx, r15
    rcx = v8960;

    // 0x141640eb0: add rsi, r13
    rsi = v8835;

    // 0x141640eb3: sub rsi, rdx
    rsi = t173;

    // 0x141640ee8: or r8, r11
    r8 = v9056;

    // 0x141640ef9: add r11, r14
    r11 = v9067;

    // 0x141640efc: add r9, r13
    r9 = v8835;

    // 0x141640eff: add rdi, rdx
    rdi = v8946;

    // 0x141640f02: sub r11, rdx
    r11 = t174;

    // 0x141640f05: sub r9, rdx
    r9 = t173;

    // 0x141640f08: add rdi, rsi
    rdi = v9087;

    // 0x141640f0b: sub r11, rsi
    r11 = v9095;

    // 0x141640f0e: sub r9, rsi
    r9 = v9103;

    // 0x141640f11: mov r14, qword ptr [rbp - 0x30]
    r14 = v7533;

    // 0x141640f19: add rdi, r11
    rdi = v9111;

    // 0x141640f1c: sub r9, r11
    r9 = v9127;

    // 0x141640f1f: mov r11, qword ptr [rbp - 0x40]
    r11 = v7825;

    // 0x141640f27: add r9, rdi
    r9 = v9141;

    // 0x141640f2a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2673;

    // 0x141640f38: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6530;

    // 0x141640f3c: or rsi, r15
    rsi = v9184;

    // 0x141640f3f: mov r13, qword ptr [rbp - 0x10]
    r13 = v6283;

    // 0x141640f43: or rsi, r13
    rsi = v9186;

    // 0x141640f46: or rsi, qword ptr [rbp - 0xc0]
    rsi = t175;

    // 0x141640f4d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3141;

    // 0x141640f54: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5573;

    // 0x141640f5b: sub rdx, rdi
    rdx = t176;

    // 0x141640f5e: or rsi, qword ptr [rbp - 0x28]
    rsi = v9202;

    // 0x141640f62: imul rdx, rsi
    rdx = t177;

    // 0x141640f66: add rdx, rdi
    rdx = t178;

    // 0x141640f70: mov r9, r8
    r9 = v9171;

    // 0x141640f73: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7112;

    // 0x141640f7a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3154;

    // 0x141640f7e: sub rdi, rdx
    rdi = t179;

    // 0x141640f81: mov r8, qword ptr [rbp - 0x50]
    r8 = v5942;

    // 0x141640f85: or rsi, r8
    rsi = t180;

    // 0x141640f88: imul rsi, rdi
    rsi = t181;

    // 0x141640f8c: add rsi, rdx
    rsi = t182;

    // 0x141640f96: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8859;

    // 0x141640fa4: add rbx, rax
    rbx = v8902;

    // 0x141640fa7: mov rax, r12
    rax = v8966;

    // 0x141640faa: sub rax, r10
    rax = v9318;

    // 0x141640fc2: add rbx, r10
    rbx = v9310;

    // 0x141640fc5: sub r12, r10
    r12 = v9342;

    // 0x141640fc8: add rbx, rax
    rbx = v9350;

    // 0x141640fcb: sub r12, rax
    r12 = v9358;

    // 0x141640fdf: add rax, rbx
    rax = v9366;

    // 0x141640fe9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3061;

    // 0x141640ff0: mov rax, rsi
    rax = v9415;

    // 0x141641014: add rax, rdx
    rax = v9439;

    // 0x14164101e: mov rcx, rsi
    rcx = v9415;

    // 0x141641021: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3113;

    // 0x141641038: add rax, qword ptr [rbp - 0xf8]
    rax = v9484;

    // 0x141641050: imul rax, r8
    rax = v9511;

    // 0x14164105e: imul r8, rcx
    r8 = v9517;

    // 0x141641074: sub r8, rcx
    r8 = v9519;

    // 0x141641084: imul rdx, qword ptr [rbp - 0x20]
    rdx = t183;

    // 0x141641089: sub r8, rdx
    r8 = t184;

    // 0x141641096: add rsi, r8
    rsi = t185;

    // 0x14164109d: sub r8, rsi
    r8 = v9553;

    // 0x1416410a0: add r8, r10
    r8 = t186;

    // 0x1416410ab: add rax, rcx
    rax = v9595;

    // 0x1416410ae: add rax, rdx
    rax = t187;

    // 0x1416410b1: add rax, rsi
    rax = v9611;

    // 0x1416410b4: add rax, r8
    rax = v9619;

    // 0x1416410c1: add rcx, rax
    rcx = t188;

    // 0x1416410c4: add rcx, qword ptr [rbp - 8]
    rcx = t189;

    // 0x1416410c8: mov r12, r9
    r12 = v9251;

    // 0x1416410d2: pop rbp
    rbp = v2057;

    // 0x140431eda: mov rsp, r12
    rsp = v9653;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8471;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8486;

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
    rsi = v8615;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8723;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9163;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9232;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9278;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9297;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140431eea: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x1403a6654: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421baca3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421bacb4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14163fa85: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14163faa4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x48bea3472f2fdc7d;

    // 0x14163faaa: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2811;

    // 0x14163fabd: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3dc4c6e693002494;

    // 0x14163fac3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2841;

    // 0x14163fad3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xefa06bcab21e1072;

    // 0x14163fad9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2871;

    // 0x14163fae9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x48bea3472f2fdc7e;

    // 0x14163faef: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x14163faff: cmp r11, rax
    *(bytes<0>*)<sym> = 0xefa06bcab21e1071;

    // 0x14163fb08: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2931;

    // 0x14163fb1b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd72a7c63a8b6efc2;

    // 0x14163fb21: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2963;

    // 0x14163fb6d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14163fb78: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x58;
    *(uint8_t*)0x7fff001fed96 = 0x85;
    *(uint8_t*)0x7fff001fed95 = 0x76;
    *(uint8_t*)0x7fff001fed94 = 0x88;
    *(uint8_t*)0x7fff001fed93 = 0xbb;
    *(uint8_t*)0x7fff001fed92 = 0xf0;
    *(uint8_t*)0x7fff001fed91 = 0x8c;
    *(uint64_t*)0x7fff001fed90 = v3061;

    // 0x14163fb84: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t274;
    *(uint8_t*)0x7fff001fedae = t275;
    *(uint8_t*)0x7fff001fedad = t276;
    *(uint8_t*)0x7fff001fedac = t277;
    *(uint8_t*)0x7fff001fedab = t278;
    *(uint8_t*)0x7fff001fedaa = t279;
    *(uint8_t*)0x7fff001feda9 = t280;
    *(uint64_t*)0x7fff001feda8 = v3074;

    // 0x14163fb90: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t281;
    *(uint8_t*)0x7fff001fedde = t282;
    *(uint8_t*)0x7fff001feddd = t283;
    *(uint8_t*)0x7fff001feddc = t284;
    *(uint8_t*)0x7fff001feddb = t285;
    *(uint8_t*)0x7fff001fedda = t286;
    *(uint8_t*)0x7fff001fedd9 = t287;
    *(uint64_t*)0x7fff001fedd8 = v3087;

    // 0x14163fb9c: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v3100;

    // 0x14163fbb3: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t295;
    *(uint8_t*)0x7fff001fed1e = t296;
    *(uint8_t*)0x7fff001fed1d = t297;
    *(uint8_t*)0x7fff001fed1c = t298;
    *(uint8_t*)0x7fff001fed1b = t299;
    *(uint8_t*)0x7fff001fed1a = t300;
    *(uint8_t*)0x7fff001fed19 = t301;
    *(uint64_t*)0x7fff001fed18 = v3115;

    // 0x14163fbc2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3128;

    // 0x14163fbce: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t302;
    *(uint8_t*)0x7fff001fed56 = t303;
    *(uint8_t*)0x7fff001fed55 = t304;
    *(uint8_t*)0x7fff001fed54 = t305;
    *(uint8_t*)0x7fff001fed53 = t306;
    *(uint8_t*)0x7fff001fed52 = t307;
    *(uint8_t*)0x7fff001fed51 = t308;
    *(uint64_t*)0x7fff001fed50 = v3141;

    // 0x14163fbdd: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t309;
    *(uint8_t*)0x7fff001fedb6 = t310;
    *(uint8_t*)0x7fff001fedb5 = t311;
    *(uint8_t*)0x7fff001fedb4 = t312;
    *(uint8_t*)0x7fff001fedb3 = t313;
    *(uint8_t*)0x7fff001fedb2 = t314;
    *(uint8_t*)0x7fff001fedb1 = t315;
    *(uint64_t*)0x7fff001fedb0 = v3154;

    // 0x14163fbe9: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t316;
    *(uint8_t*)0x7fff001fed9e = t317;
    *(uint8_t*)0x7fff001fed9d = t318;
    *(uint8_t*)0x7fff001fed9c = t319;
    *(uint8_t*)0x7fff001fed9b = t320;
    *(uint8_t*)0x7fff001fed9a = t321;
    *(uint8_t*)0x7fff001fed99 = t322;
    *(uint64_t*)0x7fff001fed98 = v3167;

    // 0x14163fbfa: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed07 = t288;
    *(uint8_t*)0x7fff001fed06 = t289;
    *(uint8_t*)0x7fff001fed05 = t290;
    *(uint8_t*)0x7fff001fed04 = t291;
    *(uint8_t*)0x7fff001fed03 = t292;
    *(uint8_t*)0x7fff001fed02 = t293;
    *(uint8_t*)0x7fff001fed01 = t294;
    *(uint64_t*)0x7fff001fed00 = v3100;

    // 0x14163fc32: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed07 = t309;
    *(uint8_t*)0x7fff001fed06 = t310;
    *(uint8_t*)0x7fff001fed05 = t311;
    *(uint8_t*)0x7fff001fed04 = t312;
    *(uint8_t*)0x7fff001fed03 = t313;
    *(uint8_t*)0x7fff001fed02 = t314;
    *(uint8_t*)0x7fff001fed01 = t315;
    *(uint64_t*)0x7fff001fed00 = v3154;

    // 0x14163fc6a: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001fed07 = t302;
    *(uint8_t*)0x7fff001fed06 = t303;
    *(uint8_t*)0x7fff001fed05 = t304;
    *(uint8_t*)0x7fff001fed04 = t305;
    *(uint8_t*)0x7fff001fed03 = t306;
    *(uint8_t*)0x7fff001fed02 = t307;
    *(uint8_t*)0x7fff001fed01 = t308;
    *(uint64_t*)0x7fff001fed00 = v3141;

    // 0x14163fcbc: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed00 = v3375;

    // 0x14163fcfa: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fed00 = v3356;

    // 0x14163fd41: mov dword ptr [r8 + rsi], edi
    *(uint32_t*)0x7fff001fed00 = 0xce88a600;

    // 0x14163fd96: mov qword ptr [r9 + rsi], r8
    *(uint64_t*)0x7fff001fed00 = v3613;

    // 0x14163fdae: mov qword ptr [rsi + r8], r8
    *(uint64_t*)0x7fff001fed00 = v3613;

    // 0x14163fec1: movdqu xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x2af4a0bcac7ada00;

    // 0x14163ff15: mov qword ptr [rdx + r8], r9
    *(uint64_t*)0x7fff001fed00 = v4047;

    // 0x14163ffc3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4262;

    // 0x141640051: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4428;

    // 0x141640062: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3113;

    // 0x141640092: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4294;

    // 0x1416400e1: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4619;

    // 0x141640126: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4355;

    // 0x14164015b: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4777;

    // 0x14164023a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5015;

    // 0x141640246: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5042;

    // 0x141640295: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164029f: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416402b4: mov qword ptr [r11 + r10], r8
    *(uint8_t*)0x7fff001fed07 = 0x97;
    *(uint8_t*)0x7fff001fed06 = 0x3;
    *(uint8_t*)0x7fff001fed05 = 0x62;
    *(uint8_t*)0x7fff001fed04 = 0xb8;
    *(uint8_t*)0x7fff001fed03 = 0xe3;
    *(uint8_t*)0x7fff001fed02 = 0x88;
    *(uint8_t*)0x7fff001fed01 = 0xa6;
    *(uint64_t*)0x7fff001fed00 = v5182;

    // 0x1416402e9: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416402f4: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141640307: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141640342: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xaa;
    *(uint8_t*)0x7fff001fed2e = 0x14;
    *(uint8_t*)0x7fff001fed2d = 0xc0;
    *(uint8_t*)0x7fff001fed2c = 0x96;
    *(uint8_t*)0x7fff001fed2b = 0x23;
    *(uint8_t*)0x7fff001fed2a = 0x95;
    *(uint8_t*)0x7fff001fed29 = 0x5;
    *(uint64_t*)0x7fff001fed28 = v5397;

    // 0x1416403a8: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5510;

    // 0x141640460: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x97;
    *(uint8_t*)0x7fff001fed36 = 0x3;
    *(uint8_t*)0x7fff001fed35 = 0x62;
    *(uint8_t*)0x7fff001fed34 = 0xb8;
    *(uint8_t*)0x7fff001fed33 = 0xe3;
    *(uint8_t*)0x7fff001fed32 = 0x88;
    *(uint8_t*)0x7fff001fed31 = 0xa6;
    *(uint64_t*)0x7fff001fed30 = v5573;

    // 0x1416404d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c9ff0c93f9fe0ec;

    // 0x141640520: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5942;

    // 0x1416405f6: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5894;

    // 0x141640642: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6283;

    // 0x1416406dc: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xa7;
    *(uint8_t*)0x7fff001fed8e = 0x89;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0x80;
    *(uint8_t*)0x7fff001fed8b = 0x1;
    *(uint8_t*)0x7fff001fed8a = 0x3c;
    *(uint8_t*)0x7fff001fed89 = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v5447;

    // 0x1416406f2: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6468;

    // 0x141640703: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v6494;

    // 0x14164070b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6530;

    // 0x14164075b: cmp r8, rax
    *(bytes<0>*)<sym> = t323;

    // 0x141640789: movzx ecx, sil
    *(bytes<0>*)<sym> = t324;
    *(bytes<0>*)<sym> = t325;

    // 0x14164078d: and r9d, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x141640793: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t327;
    *(uint8_t*)0x7fff001fed76 = t328;
    *(uint8_t*)0x7fff001fed75 = t329;
    *(uint8_t*)0x7fff001fed74 = t330;
    *(uint8_t*)0x7fff001fed73 = t331;
    *(uint8_t*)0x7fff001fed72 = t332;
    *(uint8_t*)0x7fff001fed71 = t333;
    *(uint64_t*)0x7fff001fed70 = v6689;

    // 0x1416408b5: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x2c;
    *(uint8_t*)0x7fff001fed4e = 0x1b;
    *(uint8_t*)0x7fff001fed4d = 0xeb;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x81;
    *(uint8_t*)0x7fff001fed4a = 0xfc;
    *(uint8_t*)0x7fff001fed49 = 0x37;
    *(uint64_t*)0x7fff001fed48 = v6751;

    // 0x1416408c0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t334;
    *(uint8_t*)0x7fff001fed46 = t335;
    *(uint8_t*)0x7fff001fed45 = t336;
    *(uint8_t*)0x7fff001fed44 = t337;
    *(uint8_t*)0x7fff001fed43 = t338;
    *(uint8_t*)0x7fff001fed42 = t339;
    *(uint8_t*)0x7fff001fed41 = t340;
    *(uint64_t*)0x7fff001fed40 = v7052;

    // 0x1416408dc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7077;

    // 0x1416408fe: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x97;
    *(uint8_t*)0x7fff001fed7e = 0x3;
    *(uint8_t*)0x7fff001fed7d = 0x62;
    *(uint8_t*)0x7fff001fed7c = 0xb8;
    *(uint8_t*)0x7fff001fed7b = 0xe3;
    *(uint8_t*)0x7fff001fed7a = 0x88;
    *(uint8_t*)0x7fff001fed79 = 0xa6;
    *(uint64_t*)0x7fff001fed78 = v7112;

    // 0x141640917: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x97;
    *(uint8_t*)0x7fff001fedbe = 0x3;
    *(uint8_t*)0x7fff001fedbd = 0x62;
    *(uint8_t*)0x7fff001fedbc = 0xb8;
    *(uint8_t*)0x7fff001fedbb = 0xe3;
    *(uint8_t*)0x7fff001fedba = 0x88;
    *(uint8_t*)0x7fff001fedb9 = 0xa6;
    *(uint64_t*)0x7fff001fedb8 = v7129;

    // 0x141640950: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0xaa;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0xc0;
    *(uint8_t*)0x7fff001ff00c = 0x96;
    *(uint8_t*)0x7fff001ff00b = 0x23;
    *(uint8_t*)0x7fff001ff00a = 0x95;
    *(uint8_t*)0x7fff001ff009 = 0x5;
    *(uint64_t*)0x7fff001ff008 = v7188;

    // 0x141640957: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7201;

    // 0x141640965: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v7230;

    // 0x14164098e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7302;

    // 0x141640a5d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7533;

    // 0x141640aaa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7bcdcdd25b19a8b4;

    // 0x141640ae3: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x49;
    *(uint8_t*)0x7fff001fedce = 0x9f;
    *(uint8_t*)0x7fff001fedcd = 0xb9;
    *(uint8_t*)0x7fff001fedcc = 0xcd;
    *(uint8_t*)0x7fff001fedcb = 0x77;
    *(uint8_t*)0x7fff001fedca = 0x2c;
    *(uint8_t*)0x7fff001fedc9 = 0x40;
    *(uint64_t*)0x7fff001fedc8 = v7701;

    // 0x141640b34: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t348;
    *(uint8_t*)0x7fff001fee2e = t349;
    *(uint8_t*)0x7fff001fee2d = t350;
    *(uint8_t*)0x7fff001fee2c = t351;
    *(uint8_t*)0x7fff001fee2b = t352;
    *(uint8_t*)0x7fff001fee2a = t353;
    *(uint8_t*)0x7fff001fee29 = t354;
    *(uint64_t*)0x7fff001fee28 = v7827;

    // 0x141640bab: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t355;
    *(uint8_t*)0x7fff001fee16 = t356;
    *(uint8_t*)0x7fff001fee15 = t357;
    *(uint8_t*)0x7fff001fee14 = t358;
    *(uint8_t*)0x7fff001fee13 = t359;
    *(uint8_t*)0x7fff001fee12 = t360;
    *(uint8_t*)0x7fff001fee11 = t361;
    *(uint64_t*)0x7fff001fee10 = v7979;

    // 0x141640bc2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8021;

    // 0x141640bc9: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7825;

    // 0x141640bde: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t362;
    *(uint8_t*)0x7fff001fedae = t363;
    *(uint8_t*)0x7fff001fedad = t364;
    *(uint8_t*)0x7fff001fedac = t365;
    *(uint8_t*)0x7fff001fedab = t366;
    *(uint8_t*)0x7fff001fedaa = t367;
    *(uint8_t*)0x7fff001feda9 = t368;
    *(uint64_t*)0x7fff001feda8 = v8065;

    // 0x141640bf1: or eax, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x141640bf4: lea r9d, [rcx + r15]
    *(bytes<0>*)<sym> = t370;

    // 0x141640bfe: sub r9d, eax
    *(bytes<0>*)<sym> = t371;

    // 0x141640c21: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t372;
    *(uint8_t*)0x7fff001feda6 = t373;
    *(uint8_t*)0x7fff001feda5 = t374;
    *(uint8_t*)0x7fff001feda4 = t375;
    *(uint8_t*)0x7fff001feda3 = t376;
    *(uint8_t*)0x7fff001feda2 = t377;
    *(uint8_t*)0x7fff001feda1 = t378;
    *(uint64_t*)0x7fff001feda0 = v8163;

    // 0x141640c2f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v8185;

    // 0x141640c38: mov edx, r15d
    *(bytes<0>*)<sym> = t386;

    // 0x141640c3b: and edx, edi
    *(bytes<0>*)<sym> = t387;

    // 0x141640c3d: and ebx, edi
    *(bytes<0>*)<sym> = t388;

    // 0x141640c3f: and r9d, edi
    *(bytes<0>*)<sym> = t389;

    // 0x141640c50: mov r10d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x141640c53: and r10d, edi
    *(bytes<0>*)<sym> = t391;

    // 0x141640c56: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t392;

    // 0x141640c5a: or ecx, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x141640c5f: cmp edx, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x141640c66: cmp r9d, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x141640c6d: add r8d, eax
    *(bytes<0>*)<sym> = t396;

    // 0x141640c73: and edx, edi
    *(bytes<0>*)<sym> = t397;

    // 0x141640c75: sub r8d, ecx
    *(bytes<0>*)<sym> = t398;

    // 0x141640c78: sub r8d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x141640c7b: and edi, r8d
    *(bytes<0>*)<sym> = t400;

    // 0x141640c96: cmp r10d, edx
    *(bytes<0>*)<sym> = t401;

    // 0x141640c9d: add r13d, eax
    *(bytes<0>*)<sym> = t402;

    // 0x141640ca0: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t403;

    // 0x141640cb1: cmp edi, edx
    *(bytes<0>*)<sym> = t404;

    // 0x141640cc9: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t405;
    *(uint8_t*)0x7fff001fee2e = t406;
    *(uint8_t*)0x7fff001fee2d = t407;
    *(uint8_t*)0x7fff001fee2c = t408;
    *(uint8_t*)0x7fff001fee2b = t409;
    *(uint8_t*)0x7fff001fee2a = t410;
    *(uint8_t*)0x7fff001fee29 = t411;
    *(uint64_t*)0x7fff001fee28 = v8445;

    // 0x141640cd4: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t405;
    *(uint8_t*)0x7fff001fee46 = t406;
    *(uint8_t*)0x7fff001fee45 = t407;
    *(uint8_t*)0x7fff001fee44 = t408;
    *(uint8_t*)0x7fff001fee43 = t409;
    *(uint8_t*)0x7fff001fee42 = t410;
    *(uint8_t*)0x7fff001fee41 = t411;
    *(uint64_t*)0x7fff001fee40 = v8445;

    // 0x141640cde: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t412;
    *(uint8_t*)0x7fff001fee4e = t413;
    *(uint8_t*)0x7fff001fee4d = t414;
    *(uint8_t*)0x7fff001fee4c = t415;
    *(uint8_t*)0x7fff001fee4b = t416;
    *(uint8_t*)0x7fff001fee4a = t417;
    *(uint8_t*)0x7fff001fee49 = t418;
    *(uint64_t*)0x7fff001fee48 = v8471;

    // 0x141640ce9: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t419;
    *(uint8_t*)0x7fff001fee76 = t420;
    *(uint8_t*)0x7fff001fee75 = t421;
    *(uint8_t*)0x7fff001fee74 = t422;
    *(uint8_t*)0x7fff001fee73 = t423;
    *(uint8_t*)0x7fff001fee72 = t424;
    *(uint8_t*)0x7fff001fee71 = t425;
    *(uint64_t*)0x7fff001fee70 = v8486;

    // 0x141640ced: add ecx, esi
    *(bytes<0>*)<sym> = t426;

    // 0x141640cef: neg ecx
    *(bytes<0>*)<sym> = t427;

    // 0x141640cf1: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t428;

    // 0x141640d19: movzx ecx, r12b
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x141640d38: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t431;
    *(uint8_t*)0x7fff001feece = t432;
    *(uint8_t*)0x7fff001feecd = t433;
    *(uint8_t*)0x7fff001feecc = t434;
    *(uint8_t*)0x7fff001feecb = t435;
    *(uint8_t*)0x7fff001feeca = t436;
    *(uint8_t*)0x7fff001feec9 = t437;
    *(uint64_t*)0x7fff001feec8 = v8615;

    // 0x141640d94: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8690;

    // 0x141640dac: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t438;
    *(uint8_t*)0x7fff001fef2e = t439;
    *(uint8_t*)0x7fff001fef2d = t440;
    *(uint8_t*)0x7fff001fef2c = t441;
    *(uint8_t*)0x7fff001fef2b = t442;
    *(uint8_t*)0x7fff001fef2a = t443;
    *(uint8_t*)0x7fff001fef29 = t444;
    *(uint64_t*)0x7fff001fef28 = v8723;

    // 0x141640e3b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t445;
    *(uint8_t*)0x7fff001fed9e = t446;
    *(uint8_t*)0x7fff001fed9d = t447;
    *(uint8_t*)0x7fff001fed9c = t448;
    *(uint8_t*)0x7fff001fed9b = t449;
    *(uint8_t*)0x7fff001fed9a = t450;
    *(uint8_t*)0x7fff001fed99 = t451;
    *(uint64_t*)0x7fff001fed98 = v8859;

    // 0x141640f31: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t452;
    *(uint8_t*)0x7fff001fef36 = t453;
    *(uint8_t*)0x7fff001fef35 = t454;
    *(uint8_t*)0x7fff001fef34 = t455;
    *(uint8_t*)0x7fff001fef33 = t456;
    *(uint8_t*)0x7fff001fef32 = t457;
    *(uint8_t*)0x7fff001fef31 = t458;
    *(uint64_t*)0x7fff001fef30 = v9163;

    // 0x141640f69: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t459;
    *(uint8_t*)0x7fff001fef96 = t460;
    *(uint8_t*)0x7fff001fef95 = t461;
    *(uint8_t*)0x7fff001fef94 = t462;
    *(uint8_t*)0x7fff001fef93 = t463;
    *(uint8_t*)0x7fff001fef92 = t464;
    *(uint8_t*)0x7fff001fef91 = t465;
    *(uint64_t*)0x7fff001fef90 = v9232;

    // 0x141640f8f: mov qword ptr [r9 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t466;
    *(uint8_t*)0x7fff001fef9e = t467;
    *(uint8_t*)0x7fff001fef9d = t468;
    *(uint8_t*)0x7fff001fef9c = t469;
    *(uint8_t*)0x7fff001fef9b = t470;
    *(uint8_t*)0x7fff001fef9a = t471;
    *(uint8_t*)0x7fff001fef99 = t472;
    *(uint64_t*)0x7fff001fef98 = v9278;

    // 0x141640f9d: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v9297;

    // 0x141640fe2: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x97;
    *(uint8_t*)0x7fff001fefde = 0x3;
    *(uint8_t*)0x7fff001fefdd = 0x62;
    *(uint8_t*)0x7fff001fefdc = 0xb8;
    *(uint8_t*)0x7fff001fefdb = 0xe3;
    *(uint8_t*)0x7fff001fefda = 0x88;
    *(uint8_t*)0x7fff001fefd9 = 0xa6;
    *(uint64_t*)0x7fff001fefd8 = v9396;

    // 0x141641017: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x67;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1a;
    *(uint8_t*)0x7fff001fefe4 = 0xbf;
    *(uint8_t*)0x7fff001fefe3 = 0xa3;
    *(uint8_t*)0x7fff001fefe2 = 0x7b;
    *(uint8_t*)0x7fff001fefe1 = 0xda;
    *(uint64_t*)0x7fff001fefe0 = v9451;

    // 0x14164103f: mov qword ptr [r9 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0x37;
    *(uint64_t*)0x7fff001fefe8 = v9492;

    // 0x140431edd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x140431ee2;

    // 0x140431eea: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x140431eee;

    // 0xaa14c096239505d3: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t480;
    *(uint8_t*)0xaa14c096239505d3 = t480;

    // 0xaa14c096239505d5: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t481;
    *(uint8_t*)0xaa14c096239505d3 = t481;

    // 0xaa14c096239505d7: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t482;
    *(uint8_t*)0xaa14c096239505d3 = t482;

    // 0xaa14c096239505d9: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t483;
    *(uint8_t*)0xaa14c096239505d3 = t483;

    // 0xaa14c096239505db: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t484;
    *(uint8_t*)0xaa14c096239505d3 = t484;

    // 0xaa14c096239505dd: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t485;
    *(uint8_t*)0xaa14c096239505d3 = t485;

    // 0xaa14c096239505df: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t486;
    *(uint8_t*)0xaa14c096239505d3 = t486;

    // 0xaa14c096239505e1: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t487;
    *(uint8_t*)0xaa14c096239505d3 = t487;

    // 0xaa14c096239505e3: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t488;
    *(uint8_t*)0xaa14c096239505d3 = t488;

    // 0xaa14c096239505e5: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t489;
    *(uint8_t*)0xaa14c096239505d3 = t489;

    // 0xaa14c096239505e7: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t490;
    *(uint8_t*)0xaa14c096239505d3 = t490;

    // 0xaa14c096239505e9: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t491;
    *(uint8_t*)0xaa14c096239505d3 = t491;

    // 0xaa14c096239505eb: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t492;
    *(uint8_t*)0xaa14c096239505d3 = t492;

    // 0xaa14c096239505ed: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t493;
    *(uint8_t*)0xaa14c096239505d3 = t493;

    // 0xaa14c096239505ef: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t494;
    *(uint8_t*)0xaa14c096239505d3 = t494;

    // 0xaa14c096239505f1: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t495;
    *(uint8_t*)0xaa14c096239505d3 = t495;

    // 0xaa14c096239505f3: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t496;
    *(uint8_t*)0xaa14c096239505d3 = t496;

    // 0xaa14c096239505f5: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t497;
    *(uint8_t*)0xaa14c096239505d3 = t497;

    // 0xaa14c096239505f7: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t498;
    *(uint8_t*)0xaa14c096239505d3 = t498;

    // 0xaa14c096239505f9: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t499;
    *(uint8_t*)0xaa14c096239505d3 = t499;

    // 0xaa14c096239505fb: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t500;
    *(uint8_t*)0xaa14c096239505d3 = t500;

    // 0xaa14c096239505fd: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t501;
    *(uint8_t*)0xaa14c096239505d3 = t501;

    // 0xaa14c096239505ff: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t502;
    *(uint8_t*)0xaa14c096239505d3 = t502;

    // 0xaa14c09623950601: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t503;
    *(uint8_t*)0xaa14c096239505d3 = t503;

    // 0xaa14c09623950603: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t504;
    *(uint8_t*)0xaa14c096239505d3 = t504;

    // 0xaa14c09623950605: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t505;
    *(uint8_t*)0xaa14c096239505d3 = t505;

    // 0xaa14c09623950607: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t506;
    *(uint8_t*)0xaa14c096239505d3 = t506;

    // 0xaa14c09623950609: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t507;
    *(uint8_t*)0xaa14c096239505d3 = t507;

    // 0xaa14c0962395060b: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t508;
    *(uint8_t*)0xaa14c096239505d3 = t508;

    // 0xaa14c0962395060d: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t509;
    *(uint8_t*)0xaa14c096239505d3 = t509;

    // 0xaa14c0962395060f: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t510;
    *(uint8_t*)0xaa14c096239505d3 = t510;

    // 0xaa14c09623950611: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t511;
    *(uint8_t*)0xaa14c096239505d3 = t511;

    // 0xaa14c09623950613: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t512;
    *(uint8_t*)0xaa14c096239505d3 = t512;

    // 0xaa14c09623950615: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t513;
    *(uint8_t*)0xaa14c096239505d3 = t513;

    // 0xaa14c09623950617: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t514;
    *(uint8_t*)0xaa14c096239505d3 = t514;

    // 0xaa14c09623950619: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t515;
    *(uint8_t*)0xaa14c096239505d3 = t515;

    // 0xaa14c0962395061b: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t516;
    *(uint8_t*)0xaa14c096239505d3 = t516;

    // 0xaa14c0962395061d: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t517;
    *(uint8_t*)0xaa14c096239505d3 = t517;

    // 0xaa14c0962395061f: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t518;
    *(uint8_t*)0xaa14c096239505d3 = t518;

    // 0xaa14c09623950621: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t519;
    *(uint8_t*)0xaa14c096239505d3 = t519;

    // 0xaa14c09623950623: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t520;
    *(uint8_t*)0xaa14c096239505d3 = t520;

    // 0xaa14c09623950625: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t521;
    *(uint8_t*)0xaa14c096239505d3 = t521;

    // 0xaa14c09623950627: add byte ptr [rax], al
    *(uint8_t*)0xaa14c096239505d3 = t522;
    *(uint8_t*)0xaa14c096239505d3 = t522;
```
