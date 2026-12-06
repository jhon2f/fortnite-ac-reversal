# Devirtualized pseudocode — chain driver_14048311a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048311a` |
| seed | `0x41a29889f2bb19a` |
| insns_emulated | `4000` |
| expected_insns | `1694` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1412c8cb4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3354 |
| raw mem_writes | 5047 |
| stmts after lifting | 8401 |
| constant-only writes before fold | 5468 |
| constant-only writes after fold  | 5468 |
| byte-stores coalesced | 559 |
| stmts killed by DCE | 4525 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xc1038358293e3000
   rcx = 0x0
   rdx = 0x7fff001ff000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fecc0
   rip = 0x1412c8cb8
```

## CSE common sub-expressions

```
    t1 = (v2971 * v2049)
    t2 = (v4937 * v4944)
    t3 = (v4946 - v4950)
    t4 = (v4960 * v4944)
    t5 = (v4962 + v4966)
    t6 = concat(0x0, extract<7:0>(v5837))
    t7 = zext<?>(v5847)
    t8 = zext<?>(v5850)
    t9 = (v5851 * v5827)
   t10 = (v5858 + v3152)
   t11 = zext<?>(v5909)
   t12 = concat(extract<63:8>(v5910), ~(extract<7:0>(v5837)))
   t13 = zext<?>(v5922)
   t14 = zext<?>(v5925)
   t15 = (v5926 * v5901)
   t16 = (v5933 + v5941)
   t17 = concat(0x5413e6b0e2d32c, v2985)
   t18 = concat(0x9256c1c6474e6d, v2985)
   t19 = zext<?>(v7258)
   t20 = zext<?>(v7261)
   t21 = (v7262 * v7269)
   t22 = (v7681 - v7271)
   t23 = (v7689 + v7271)
   t24 = (v7729 ^ v7725)
   t25 = (v7731 * v7725)
   t26 = (v7742 >> 0x3c)
   t27 = (v7751 >> 0x20)
   t28 = (v7753 >> (zext<64>(extract<7:0>(v7744)) & 0x3f))
   t29 = (v7769 ^ v7767)
   t30 = (v7771 * v7767)
   t31 = (v7782 >> 0x3c)
   t32 = (v7791 >> 0x20)
   t33 = (v7793 >> (zext<64>(extract<7:0>(v7784)) & 0x3f))
   t34 = (v7760 ^ v7738)
   t35 = (v7807 * v7725)
   t36 = (v7800 ^ v7778)
   t37 = (v7818 * v7767)
   t38 = (v7814 ^ v7825)
   t39 = (v7836 + v7829)
   t40 = (v7848 ^ v7846)
   t41 = (v7850 * v7846)
   t42 = (v7861 >> 0x3c)
   t43 = (v7870 >> 0x20)
   t44 = (v7872 >> (zext<64>(extract<7:0>(v7863)) & 0x3f))
   t45 = (v7879 ^ v7857)
   t46 = (v7886 * v7846)
   t47 = (v7893 ^ v7825)
   t48 = (v7904 ^ v7897)
   t49 = (v7915 ^ v7913)
   t50 = (v7917 * v7913)
   t51 = (v7928 >> 0x3c)
   t52 = (v7937 >> 0x20)
   t53 = (v7939 >> (zext<64>(extract<7:0>(v7930)) & 0x3f))
   t54 = (v7946 ^ v7924)
   t55 = (v7953 * v7913)
   t56 = (v7960 ^ v7825)
   t57 = (v7971 ^ v7964)
   t58 = (v7973 | v7906)
   t59 = concat(0x0, ((v7996 == 1) ? 0x1 : 0x0))
   t60 = (v8002 ^ v8000)
   t61 = (v8004 * v8000)
   t62 = (v8015 >> 0x3c)
   t63 = (v8024 >> 0x20)
   t64 = (v8026 >> (zext<64>(extract<7:0>(v8017)) & 0x3f))
   t65 = (v8033 ^ v8011)
   t66 = (v8040 * v8000)
   t67 = (v8047 ^ v7825)
   t68 = concat(0x0, ((v8066 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v8072)
   t70 = (v8095 ^ v8091)
   t71 = (v8097 * v8091)
   t72 = (v8108 >> 0x3c)
   t73 = (v8117 >> 0x20)
   t74 = (v8119 >> (zext<64>(extract<7:0>(v8110)) & 0x3f))
   t75 = (v8135 ^ v8133)
   t76 = (v8137 * v8133)
   t77 = (v8148 >> 0x3c)
   t78 = (v8157 >> 0x20)
   t79 = (v8159 >> (zext<64>(extract<7:0>(v8150)) & 0x3f))
   t80 = (v8126 ^ v8104)
   t81 = (v8173 * v8091)
   t82 = (v8166 ^ v8144)
   t83 = (v8184 * v8133)
   t84 = (v8180 ^ v8191)
   t85 = (v8202 ^ v8195)
   t86 = (v8213 ^ v8211)
   t87 = (v8215 * v8211)
   t88 = (v8226 >> 0x3c)
   t89 = (v8235 >> 0x20)
   t90 = (v8237 >> (zext<64>(extract<7:0>(v8228)) & 0x3f))
   t91 = (v8244 ^ v8222)
   t92 = (v8251 * v8211)
   t93 = (v8258 ^ v8191)
   t94 = (v8269 ^ v8262)
   t95 = (v8280 ^ v8278)
   t96 = (v8282 * v8278)
   t97 = (v8293 >> 0x3c)
   t98 = (v8302 >> 0x20)
   t99 = (v8304 >> (zext<64>(extract<7:0>(v8295)) & 0x3f))
  t100 = (v8271 | v8204)
  t101 = (v8311 ^ v8289)
  t102 = (v8325 * v8278)
  t103 = (v8332 ^ v8191)
  t104 = (v8343 ^ v8336)
  t105 = (v7838 * v8073)
  t106 = (v8380 - v8352)
  t107 = (v8345 | v8318)
  t108 = concat(0x0, ((v8406 == 1) ? 0x1 : 0x0))
  t109 = (v8093 ^ v8410)
  t110 = (v8412 * v8410)
  t111 = (v8423 >> 0x3c)
  t112 = (v8432 >> 0x20)
  t113 = (v8434 >> (zext<64>(extract<7:0>(v8425)) & 0x3f))
  t114 = (v8441 ^ v8419)
  t115 = (v8448 * v8410)
  t116 = (v8455 ^ v8191)
  t117 = (v8459 - v8477)
  t118 = (v8493 + v8485)
  t119 = (v8604 - v8525)
  t120 = (v8614 + v8606)
  t121 = concat(extract<63:8>(v8686), 0x0)
  t122 = (v8704 - v8678)
  t123 = (v8378 - v8678)
  t124 = (v8740 * v2818)
  t125 = (v8742 & 0xffffffffffffff00)
  t126 = (v8535 | v8746)
  t127 = (v8853 - v8678)
  t128 = (v8879 + v8871)
  t129 = (v8678 + v2792)
  t130 = (v8905 + v8937)
  t131 = (v8985 - v8977)
  t132 = (v8987 + v8995)
  t133 = (v9163 * v9161)
  t134 = (v9165 - v9169)
  t135 = (v8738 * v9169)
  t136 = (v8773 * v9161)
  t137 = -(v9169)
  t138 = (v9231 + v9223)
  t139 = (v9207 + v9223)
  t140 = (v9354 * v9169)
  t141 = (v9356 - v9360)
  t142 = (v9374 * v9360)
  t143 = (v9410 * v9169)
  t144 = (v9438 - v9436)
  t145 = (v9412 - v9436)
  t146 = (v9456 * v9360)
  t147 = (v9440 + v9470)
  t148 = zext<?>(v10499)
  t149 = zext<?>(v10502)
  t150 = zext<?>(v10510)
  t151 = zext<?>(v10521)
  t152 = zext<?>(v10526)
  t153 = zext<?>(v10534)
  t154 = zext<?>(v10543)
  t155 = zext<?>(v10546)
  t156 = zext<?>(v10555)
  t157 = (v10563 >> 0x1e)
  t158 = (v10572 >> 0x1d)
  t159 = zext<?>(v10581)
  t160 = concat(0x0, ((v10598 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, (((~(v10615) & ~(v10619)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v10623)
  t163 = zext<?>(v10634)
  t164 = zext<?>(v10639)
  t165 = zext<?>(v10647)
  t166 = zext<?>(v10656)
  t167 = zext<?>(v10665)
  t168 = (v10657 << 0x1e)
  t169 = (v10556 | v10673)
  t170 = (v10687 >> 0x3c)
  t171 = (v10497 >> 0x3b)
  t172 = concat(extract<63:8>(v10696), (extract<7:0>(v10696) & 0x5))
  t173 = concat(extract<63:8>(v10624), ((v10715 == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, (((v10598 == 1) ? 0x1 : 0x0) & ((v10715 == 1) ? 0x1 : 0x0)))
  t175 = concat(extract<63:8>(v10624), ((v10728 == 1) ? 0x1 : 0x0))
  t176 = concat(extract<63:8>(v10624), (((v10728 == 1) ? 0x1 : 0x0) | (((v10598 == 1) ? 0x1 : 0x0) & ((v10715 == 1) ? 0x1 : 0x0))))
  t177 = concat(0x7fff001fee, (((~(v10745) & ~(v10749)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v10838)
  t179 = zext<?>(v10847)
  t180 = concat(0x0, ((v10861 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, ((((~(v10615) & ~(v10619)) == 1) ? 0x1 : 0x0) & ((v10861 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, (((((~(v10615) & ~(v10619)) == 1) ? 0x1 : 0x0) & ((v10861 == 1) ? 0x1 : 0x0)) | (((~(v10745) & ~(v10749)) == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, ((((((~(v10615) & ~(v10619)) == 1) ? 0x1 : 0x0) & ((v10861 == 1) ? 0x1 : 0x0)) | (((~(v10745) & ~(v10749)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10696) & 0x5)))
  t184 = concat(extract<63:8>(v10624), ((((v10728 == 1) ? 0x1 : 0x0) | (((v10598 == 1) ? 0x1 : 0x0) & ((v10715 == 1) ? 0x1 : 0x0))) + extract<7:0>(v10689)))
  t185 = concat(extract<63:8>(v10624), (((((v10728 == 1) ? 0x1 : 0x0) | (((v10598 == 1) ? 0x1 : 0x0) & ((v10715 == 1) ? 0x1 : 0x0))) + extract<7:0>(v10689)) - ((((((~(v10615) & ~(v10619)) == 1) ? 0x1 : 0x0) & ((v10861 == 1) ? 0x1 : 0x0)) | (((~(v10745) & ~(v10749)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10696) & 0x5))))
  t186 = (v10903 & v10680)
  t187 = concat(extract<63:8>(v10624), ((((((v10728 == 1) ? 0x1 : 0x0) | (((v10598 == 1) ? 0x1 : 0x0) & ((v10715 == 1) ? 0x1 : 0x0))) + extract<7:0>(v10689)) - ((((((~(v10615) & ~(v10619)) == 1) ? 0x1 : 0x0) & ((v10861 == 1) ? 0x1 : 0x0)) | (((~(v10745) & ~(v10749)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10696) & 0x5))) + 0xa))
  t188 = zext<?>(v10921)
  t189 = (v10922 << 0x3c)
  t190 = (v10905 | v10924)
  t191 = (v10944 + v8459)
  t192 = (v10980 * v8073)
  t193 = (v10982 + v10986)
  t194 = (v11013 + v11005)
  t195 = (v11027 - v10931)
  t196 = (v10940 - v11043)
  t197 = (v11065 + v11073)
  t198 = (v11085 - v11043)
  t199 = (v11095 + v11103)
  t200 = (v11339 * v8073)
  t201 = (v11353 + v11345)
  t202 = (v11355 + 0x10414)
  t203 = (v10986 + v11375)
  t204 = (v11395 + v11403)
  t205 = (v11341 + v2833)
  t206 = (v11465 + v8947)
  t207 = (v11481 + v11473)
  t208 = zext<?>(v12373)
  t209 = zext<?>(v12450)
  t210 = zext<?>(v12603)
  t211 = zext<?>(v12832)
  t212 = zext<?>(v12871)
  t213 = zext<?>(v12948)
  t214 = zext<?>(v13063)
  t215 = zext<?>(v13102)
  t216 = zext<?>(v13141)
  t217 = concat(extract<63:8>(v11529), 0x1)
  t218 = (v13491 ^ v13489)
  t219 = (v13679 ^ v13319)
  t220 = (v13886 ^ v13319)
  t221 = (v14093 ^ v13319)
  t222 = (v14300 ^ v13319)
  t223 = (v14507 ^ v13319)
  t224 = (v14714 ^ v13319)
  t225 = (v14921 ^ v13319)
  t226 = (v15128 ^ v13319)
  t227 = (v15335 ^ v13319)
  t228 = (v15542 ^ v13319)
  t229 = (v15749 ^ v13319)
  t230 = (v15956 ^ v13319)
  t231 = (v16163 ^ v13319)
  t232 = (v16370 ^ v13319)
  t233 = (v16577 ^ v13319)
  t234 = (v16784 ^ v13319)
  t235 = (v16991 ^ v13319)
  t236 = (v17198 ^ v13319)
  t237 = (v17383 ^ v17371)
  t238 = zext<?>(v17650)
  t239 = zext<?>(v17771)
  t240 = zext<?>(v17802)
  t241 = zext<?>(v17983)
  t242 = zext<?>(v18164)
  t243 = zext<?>(v18285)
  t244 = (v23716 & v23718)
  t245 = (v23720 + v23720)
  t246 = (v23735 + v23718)
  t247 = (v23737 - v23727)
  t248 = (v23757 & v23755)
  t249 = (v23745 & v23755)
  t250 = (v23773 >> 0x27)
  t251 = (v23718 >> 0x26)
  t252 = zext<?>(v23789)
  t253 = zext<?>(v23805)
  t254 = (v23747 & v23755)
  t255 = zext<?>(v23829)
  t256 = zext<?>(v23838)
  t257 = (v23839 << 0x27)
  t258 = (v23847 | v23814)
  t259 = (v23922 - v23854)
  t260 = (v23932 + v23854)
  t261 = (v23969 * v23971)
  t262 = (v23973 + v23965)
  t263 = (v23977 + v23985)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v2805)
  t349 = extract<55:48>(v2805)
  t350 = extract<47:40>(v2805)
  t351 = extract<39:32>(v2805)
  t352 = extract<31:24>(v2805)
  t353 = extract<23:16>(v2805)
  t354 = extract<15:8>(v2805)
  t355 = extract<63:56>(v2818)
  t356 = extract<55:48>(v2818)
  t357 = extract<47:40>(v2818)
  t358 = extract<39:32>(v2818)
  t359 = extract<31:24>(v2818)
  t360 = extract<23:16>(v2818)
  t361 = extract<15:8>(v2818)
  t362 = extract<63:56>(v2973)
  t363 = extract<55:48>(v2973)
  t364 = extract<47:40>(v2973)
  t365 = extract<39:32>(v2973)
  t366 = extract<31:24>(v2973)
  t367 = extract<23:16>(v2973)
  t368 = extract<15:8>(v2973)
  t369 = extract<63:56>(v2988)
  t370 = extract<55:48>(v2988)
  t371 = extract<47:40>(v2988)
  t372 = extract<39:32>(v2988)
  t373 = extract<31:24>(v2988)
  t374 = extract<23:16>(v2988)
  t375 = extract<15:8>(v2988)
  t376 = extract<63:56>(v3001)
  t377 = extract<55:48>(v3001)
  t378 = extract<47:40>(v3001)
  t379 = extract<39:32>(v3001)
  t380 = extract<31:24>(v3001)
  t381 = extract<23:16>(v3001)
  t382 = extract<15:8>(v3001)
  t383 = extract<63:56>(v3053)
  t384 = extract<55:48>(v3053)
  t385 = extract<47:40>(v3053)
  t386 = extract<39:32>(v3053)
  t387 = extract<31:24>(v3053)
  t388 = extract<23:16>(v3053)
  t389 = extract<15:8>(v3053)
  t390 = extract<7:0>(v5837)
  t391 = zext<?>(v5846)
  t392 = (v5847 & 0x1)
  t393 = extract<31:0>(v5837)
  t394 = ~(extract<7:0>(v5837))
  t395 = zext<?>(v5921)
  t396 = (v5922 & 0x1)
  t397 = zext<?>(v2985)
  t398 = (v7258 & 0x1)
  t399 = (v8051 - v8058)
  t400 = (extract<31:0>(v8070) & extract<31:0>(v7998))
  t401 = extract<63:56>(v8073)
  t402 = extract<55:48>(v8073)
  t403 = extract<47:40>(v8073)
  t404 = extract<39:32>(v8073)
  t405 = extract<31:24>(v8072)
  t406 = extract<23:16>(v8072)
  t407 = extract<15:8>(v8072)
  t408 = extract<63:56>(v8459)
  t409 = extract<55:48>(v8459)
  t410 = extract<47:40>(v8459)
  t411 = extract<39:32>(v8459)
  t412 = extract<31:24>(v8459)
  t413 = extract<23:16>(v8459)
  t414 = extract<15:8>(v8459)
  t415 = extract<63:56>(v8753)
  t416 = extract<55:48>(v8753)
  t417 = extract<47:40>(v8753)
  t418 = extract<39:32>(v8753)
  t419 = extract<31:24>(v8753)
  t420 = extract<23:16>(v8753)
  t421 = extract<15:8>(v8753)
  t422 = extract<63:56>(v8947)
  t423 = extract<55:48>(v8947)
  t424 = extract<47:40>(v8947)
  t425 = extract<39:32>(v8947)
  t426 = extract<31:24>(v8947)
  t427 = extract<23:16>(v8947)
  t428 = extract<15:8>(v8947)
  t429 = extract<63:56>(v9335)
  t430 = extract<55:48>(v9335)
  t431 = extract<47:40>(v9335)
  t432 = extract<39:32>(v9335)
  t433 = extract<31:24>(v9335)
  t434 = extract<23:16>(v9335)
  t435 = extract<15:8>(v9335)
  t436 = extract<31:0>(v10497)
  t437 = (v10499 & 0x57663d0)
  t438 = (v10502 + v10502)
  t439 = extract<31:0>((v10497 + v10519))
  t440 = (v10521 & 0x3fffffff)
  t441 = -(v10510)
  t442 = extract<31:0>((v10497 + v10535))
  t443 = (v10543 + 0x257663d0)
  t444 = (v10546 & 0x3fffffff)
  t445 = (extract<31:0>(v10574) & 0x207b1ed9)
  t446 = (v10526 - 0x257663d0)
  t447 = (v10555 - v10526)
  t448 = (extract<31:0>(v10565) + extract<31:0>(v10604))
  t449 = extract<31:0>((v10624 + v10632))
  t450 = (v10634 & 0x3fffffff)
  t451 = (v10634 - v10581)
  t452 = (v10647 - extract<31:0>(v10621))
  t453 = (0x3fffffff & v10656)
  t454 = (v10623 & 0x3fffffff)
  t455 = (v10639 - 0x303d8f6c)
  t456 = (v10665 - v10639)
  t457 = extract<63:56>(v10753)
  t458 = extract<55:48>(v10753)
  t459 = extract<47:40>(v10753)
  t460 = extract<39:32>(v10753)
  t461 = extract<31:24>(v10753)
  t462 = extract<23:16>(v10753)
  t463 = extract<15:8>(v10753)
  t464 = extract<63:56>(v10779)
  t465 = extract<55:48>(v10779)
  t466 = extract<47:40>(v10779)
  t467 = extract<39:32>(v10779)
  t468 = extract<31:24>(v10779)
  t469 = extract<23:16>(v10779)
  t470 = extract<15:8>(v10779)
  t471 = extract<63:56>(v9581)
  t472 = extract<55:48>(v9581)
  t473 = extract<47:40>(v9581)
  t474 = extract<39:32>(v9581)
  t475 = extract<31:24>(v9581)
  t476 = extract<23:16>(v9581)
  t477 = extract<15:8>(v9581)
  t478 = (v10581 + extract<31:0>(v10621))
  t479 = -(v10838)
  t480 = (v10847 & 0x3fffffff)
  t481 = ((((((v10728 == 1) ? 0x1 : 0x0) | (((v10598 == 1) ? 0x1 : 0x0) & ((v10715 == 1) ? 0x1 : 0x0))) + extract<7:0>(v10689)) - ((((((~(v10615) & ~(v10619)) == 1) ? 0x1 : 0x0) & ((v10861 == 1) ? 0x1 : 0x0)) | (((~(v10745) & ~(v10749)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10696) & 0x5))) + 0xa)
  t482 = zext<?>(v10920)
  t483 = extract<63:56>(v11191)
  t484 = extract<55:48>(v11191)
  t485 = extract<47:40>(v11191)
  t486 = extract<39:32>(v11191)
  t487 = extract<31:24>(v11191)
  t488 = extract<23:16>(v11191)
  t489 = extract<15:8>(v11191)
  t490 = extract<63:56>(v11523)
  t491 = extract<55:48>(v11523)
  t492 = extract<47:40>(v11523)
  t493 = extract<39:32>(v11523)
  t494 = extract<31:24>(v11523)
  t495 = extract<23:16>(v11523)
  t496 = extract<15:8>(v11523)
  t497 = extract<63:56>(v11529)
  t498 = extract<55:48>(v11529)
  t499 = extract<47:40>(v11529)
  t500 = extract<39:32>(v11529)
  t501 = extract<31:24>(v11529)
  t502 = extract<23:16>(v11529)
  t503 = extract<15:8>(v11529)
  t504 = extract<63:56>(v11537)
  t505 = extract<55:48>(v11537)
  t506 = extract<47:40>(v11537)
  t507 = extract<39:32>(v11537)
  t508 = extract<31:24>(v11537)
  t509 = extract<23:16>(v11537)
  t510 = extract<15:8>(v11537)
  t511 = extract<63:56>(v11567)
  t512 = extract<55:48>(v11567)
  t513 = extract<47:40>(v11567)
  t514 = extract<39:32>(v11567)
  t515 = extract<31:24>(v11567)
  t516 = extract<23:16>(v11567)
  t517 = extract<15:8>(v11567)
  t518 = extract<63:56>(v11547)
  t519 = extract<55:48>(v11547)
  t520 = extract<47:40>(v11547)
  t521 = extract<39:32>(v11547)
  t522 = extract<31:24>(v11547)
  t523 = extract<23:16>(v11547)
  t524 = extract<15:8>(v11547)
  t525 = extract<63:56>(v11551)
  t526 = extract<55:48>(v11551)
  t527 = extract<47:40>(v11551)
  t528 = extract<39:32>(v11551)
  t529 = extract<31:24>(v11551)
  t530 = extract<23:16>(v11551)
  t531 = extract<15:8>(v11551)
  t532 = extract<63:56>(v11553)
  t533 = extract<55:48>(v11553)
  t534 = extract<47:40>(v11553)
  t535 = extract<39:32>(v11553)
  t536 = extract<31:24>(v11553)
  t537 = extract<23:16>(v11553)
  t538 = extract<15:8>(v11553)
  t539 = extract<63:56>(v11559)
  t540 = extract<55:48>(v11559)
  t541 = extract<47:40>(v11559)
  t542 = extract<39:32>(v11559)
  t543 = extract<31:24>(v11559)
  t544 = extract<23:16>(v11559)
  t545 = extract<15:8>(v11559)
  t546 = extract<63:56>(v11939)
  t547 = extract<55:48>(v11939)
  t548 = extract<47:40>(v11939)
  t549 = extract<39:32>(v11939)
  t550 = extract<31:24>(v11939)
  t551 = extract<23:16>(v11939)
  t552 = extract<15:8>(v11939)
  t553 = extract<63:56>(v11569)
  t554 = extract<55:48>(v11569)
  t555 = extract<47:40>(v11569)
  t556 = extract<39:32>(v11569)
  t557 = extract<31:24>(v11569)
  t558 = extract<23:16>(v11569)
  t559 = extract<15:8>(v11569)
  t560 = extract<63:56>(v11573)
  t561 = extract<55:48>(v11573)
  t562 = extract<47:40>(v11573)
  t563 = extract<39:32>(v11573)
  t564 = extract<31:24>(v11573)
  t565 = extract<23:16>(v11573)
  t566 = extract<15:8>(v11573)
  t567 = concat(v11660, v11661, v11662, v11663, v11664, v11665, v11666, v11667, v11641, v11642, v11643, v11644, v11645, v11646, v11647, v11648)
  t568 = concat(v11701, v11702, v11703, v11704, v11705, v11706, v11707, v11708, v11690, v11691, v11692, v11693, v11694, v11695, v11696, v11697)
  t569 = concat(v11807, v11808, v11809, v11810, v11811, v11812, v11813, v11814, v11769, v11770, v11771, v11772, v11773, v11774, v11775, v11776)
  t570 = concat(v11997, v11998, v11999, v12000, v12001, v12002, v12003, v12004, v11986, v11987, v11988, v11989, v11990, v11991, v11992, v11993)
  t571 = concat(v12019, v12020, v12021, v12022, v12023, v12024, v12025, v12026, v12008, v12009, v12010, v12011, v12012, v12013, v12014, v12015)
  t572 = concat(v12060, v12061, v12062, v12063, v12064, v12065, v12066, v12067, v12041, v12042, v12043, v12044, v12045, v12046, v12047, v12048)
  t573 = concat(v12120, v12121, v12122, v12123, v12124, v12125, v12126, v12127, v12101, v12102, v12103, v12104, v12105, v12106, v12107, v12108)
  t574 = concat(v12150, v12151, v12152, v12153, v12154, v12155, v12156, v12157, v12131, v12132, v12133, v12134, v12135, v12136, v12137, v12138)
  t575 = concat(v12161, v12162, v12163, v12164, v12165, v12166, v12167, v12168, v12142, v12143, v12144, v12145, v12146, v12147, v12148, v12149)
  t576 = extract<63:56>(v13313)
  t577 = extract<55:48>(v13313)
  t578 = extract<47:40>(v13313)
  t579 = extract<39:32>(v13313)
  t580 = extract<31:24>(v13313)
  t581 = extract<23:16>(v13313)
  t582 = extract<15:8>(v13313)
  t583 = extract<63:56>(v13303)
  t584 = extract<55:48>(v13303)
  t585 = extract<47:40>(v13303)
  t586 = extract<39:32>(v13303)
  t587 = extract<31:24>(v13303)
  t588 = extract<23:16>(v13303)
  t589 = extract<15:8>(v13303)
  t590 = extract<63:56>(v13305)
  t591 = extract<55:48>(v13305)
  t592 = extract<47:40>(v13305)
  t593 = extract<39:32>(v13305)
  t594 = extract<31:24>(v13305)
  t595 = extract<23:16>(v13305)
  t596 = extract<15:8>(v13305)
  t597 = extract<63:56>(v13317)
  t598 = extract<55:48>(v13317)
  t599 = extract<47:40>(v13317)
  t600 = extract<39:32>(v13317)
  t601 = extract<31:24>(v13317)
  t602 = extract<23:16>(v13317)
  t603 = extract<15:8>(v13317)
  t604 = extract<63:56>(v13315)
  t605 = extract<55:48>(v13315)
  t606 = extract<47:40>(v13315)
  t607 = extract<39:32>(v13315)
  t608 = extract<31:24>(v13315)
  t609 = extract<23:16>(v13315)
  t610 = extract<15:8>(v13315)
  t611 = extract<63:56>(v13470)
  t612 = extract<55:48>(v13470)
  t613 = extract<47:40>(v13470)
  t614 = extract<39:32>(v13470)
  t615 = extract<31:24>(v13470)
  t616 = extract<23:16>(v13470)
  t617 = extract<15:8>(v13470)
  t618 = extract<63:56>(v13319)
  t619 = extract<55:48>(v13319)
  t620 = extract<47:40>(v13319)
  t621 = extract<39:32>(v13319)
  t622 = extract<31:24>(v13319)
  t623 = extract<23:16>(v13319)
  t624 = extract<15:8>(v13319)
  t625 = extract<63:56>(v13440)
  t626 = extract<55:48>(v13440)
  t627 = extract<47:40>(v13440)
  t628 = extract<39:32>(v13440)
  t629 = extract<31:24>(v13440)
  t630 = extract<23:16>(v13440)
  t631 = extract<15:8>(v13440)
  t632 = extract<63:56>(v13642)
  t633 = extract<55:48>(v13642)
  t634 = extract<47:40>(v13642)
  t635 = extract<39:32>(v13642)
  t636 = extract<31:24>(v13642)
  t637 = extract<23:16>(v13642)
  t638 = extract<15:8>(v13642)
  t639 = extract<63:56>(v13753)
  t640 = extract<55:48>(v13753)
  t641 = extract<47:40>(v13753)
  t642 = extract<39:32>(v13753)
  t643 = extract<31:24>(v13753)
  t644 = extract<23:16>(v13753)
  t645 = extract<15:8>(v13753)
  t646 = extract<63:56>(v13717)
  t647 = extract<55:48>(v13717)
  t648 = extract<47:40>(v13717)
  t649 = extract<39:32>(v13717)
  t650 = extract<31:24>(v13717)
  t651 = extract<23:16>(v13717)
  t652 = extract<15:8>(v13717)
  t653 = extract<63:56>(v13849)
  t654 = extract<55:48>(v13849)
  t655 = extract<47:40>(v13849)
  t656 = extract<39:32>(v13849)
  t657 = extract<31:24>(v13849)
  t658 = extract<23:16>(v13849)
  t659 = extract<15:8>(v13849)
  t660 = extract<63:56>(v13960)
  t661 = extract<55:48>(v13960)
  t662 = extract<47:40>(v13960)
  t663 = extract<39:32>(v13960)
  t664 = extract<31:24>(v13960)
  t665 = extract<23:16>(v13960)
  t666 = extract<15:8>(v13960)
  t667 = extract<63:56>(v13924)
  t668 = extract<55:48>(v13924)
  t669 = extract<47:40>(v13924)
  t670 = extract<39:32>(v13924)
  t671 = extract<31:24>(v13924)
  t672 = extract<23:16>(v13924)
  t673 = extract<15:8>(v13924)
  t674 = extract<63:56>(v14056)
  t675 = extract<55:48>(v14056)
  t676 = extract<47:40>(v14056)
  t677 = extract<39:32>(v14056)
  t678 = extract<31:24>(v14056)
  t679 = extract<23:16>(v14056)
  t680 = extract<15:8>(v14056)
  t681 = extract<63:56>(v14167)
  t682 = extract<55:48>(v14167)
  t683 = extract<47:40>(v14167)
  t684 = extract<39:32>(v14167)
  t685 = extract<31:24>(v14167)
  t686 = extract<23:16>(v14167)
  t687 = extract<15:8>(v14167)
  t688 = extract<63:56>(v14131)
  t689 = extract<55:48>(v14131)
  t690 = extract<47:40>(v14131)
  t691 = extract<39:32>(v14131)
  t692 = extract<31:24>(v14131)
  t693 = extract<23:16>(v14131)
  t694 = extract<15:8>(v14131)
  t695 = extract<63:56>(v14263)
  t696 = extract<55:48>(v14263)
  t697 = extract<47:40>(v14263)
  t698 = extract<39:32>(v14263)
  t699 = extract<31:24>(v14263)
  t700 = extract<23:16>(v14263)
  t701 = extract<15:8>(v14263)
  t702 = extract<63:56>(v14374)
  t703 = extract<55:48>(v14374)
  t704 = extract<47:40>(v14374)
  t705 = extract<39:32>(v14374)
  t706 = extract<31:24>(v14374)
  t707 = extract<23:16>(v14374)
  t708 = extract<15:8>(v14374)
  t709 = extract<63:56>(v14338)
  t710 = extract<55:48>(v14338)
  t711 = extract<47:40>(v14338)
  t712 = extract<39:32>(v14338)
  t713 = extract<31:24>(v14338)
  t714 = extract<23:16>(v14338)
  t715 = extract<15:8>(v14338)
  t716 = extract<63:56>(v14470)
  t717 = extract<55:48>(v14470)
  t718 = extract<47:40>(v14470)
  t719 = extract<39:32>(v14470)
  t720 = extract<31:24>(v14470)
  t721 = extract<23:16>(v14470)
  t722 = extract<15:8>(v14470)
  t723 = extract<63:56>(v14581)
  t724 = extract<55:48>(v14581)
  t725 = extract<47:40>(v14581)
  t726 = extract<39:32>(v14581)
  t727 = extract<31:24>(v14581)
  t728 = extract<23:16>(v14581)
  t729 = extract<15:8>(v14581)
  t730 = extract<63:56>(v14545)
  t731 = extract<55:48>(v14545)
  t732 = extract<47:40>(v14545)
  t733 = extract<39:32>(v14545)
  t734 = extract<31:24>(v14545)
  t735 = extract<23:16>(v14545)
  t736 = extract<15:8>(v14545)
  t737 = extract<63:56>(v14677)
  t738 = extract<55:48>(v14677)
  t739 = extract<47:40>(v14677)
  t740 = extract<39:32>(v14677)
  t741 = extract<31:24>(v14677)
  t742 = extract<23:16>(v14677)
  t743 = extract<15:8>(v14677)
  t744 = extract<63:56>(v14788)
  t745 = extract<55:48>(v14788)
  t746 = extract<47:40>(v14788)
  t747 = extract<39:32>(v14788)
  t748 = extract<31:24>(v14788)
  t749 = extract<23:16>(v14788)
  t750 = extract<15:8>(v14788)
  t751 = extract<63:56>(v14752)
  t752 = extract<55:48>(v14752)
  t753 = extract<47:40>(v14752)
  t754 = extract<39:32>(v14752)
  t755 = extract<31:24>(v14752)
  t756 = extract<23:16>(v14752)
  t757 = extract<15:8>(v14752)
  t758 = extract<63:56>(v14884)
  t759 = extract<55:48>(v14884)
  t760 = extract<47:40>(v14884)
  t761 = extract<39:32>(v14884)
  t762 = extract<31:24>(v14884)
  t763 = extract<23:16>(v14884)
  t764 = extract<15:8>(v14884)
  t765 = extract<63:56>(v14995)
  t766 = extract<55:48>(v14995)
  t767 = extract<47:40>(v14995)
  t768 = extract<39:32>(v14995)
  t769 = extract<31:24>(v14995)
  t770 = extract<23:16>(v14995)
  t771 = extract<15:8>(v14995)
  t772 = extract<63:56>(v14959)
  t773 = extract<55:48>(v14959)
  t774 = extract<47:40>(v14959)
  t775 = extract<39:32>(v14959)
  t776 = extract<31:24>(v14959)
  t777 = extract<23:16>(v14959)
  t778 = extract<15:8>(v14959)
  t779 = extract<63:56>(v15091)
  t780 = extract<55:48>(v15091)
  t781 = extract<47:40>(v15091)
  t782 = extract<39:32>(v15091)
  t783 = extract<31:24>(v15091)
  t784 = extract<23:16>(v15091)
  t785 = extract<15:8>(v15091)
  t786 = extract<63:56>(v15202)
  t787 = extract<55:48>(v15202)
  t788 = extract<47:40>(v15202)
  t789 = extract<39:32>(v15202)
  t790 = extract<31:24>(v15202)
  t791 = extract<23:16>(v15202)
  t792 = extract<15:8>(v15202)
  t793 = extract<63:56>(v15166)
  t794 = extract<55:48>(v15166)
  t795 = extract<47:40>(v15166)
  t796 = extract<39:32>(v15166)
  t797 = extract<31:24>(v15166)
  t798 = extract<23:16>(v15166)
  t799 = extract<15:8>(v15166)
  t800 = extract<63:56>(v15298)
  t801 = extract<55:48>(v15298)
  t802 = extract<47:40>(v15298)
  t803 = extract<39:32>(v15298)
  t804 = extract<31:24>(v15298)
  t805 = extract<23:16>(v15298)
  t806 = extract<15:8>(v15298)
  t807 = extract<63:56>(v15409)
  t808 = extract<55:48>(v15409)
  t809 = extract<47:40>(v15409)
  t810 = extract<39:32>(v15409)
  t811 = extract<31:24>(v15409)
  t812 = extract<23:16>(v15409)
  t813 = extract<15:8>(v15409)
  t814 = extract<63:56>(v15373)
  t815 = extract<55:48>(v15373)
  t816 = extract<47:40>(v15373)
  t817 = extract<39:32>(v15373)
  t818 = extract<31:24>(v15373)
  t819 = extract<23:16>(v15373)
  t820 = extract<15:8>(v15373)
  t821 = extract<63:56>(v15505)
  t822 = extract<55:48>(v15505)
  t823 = extract<47:40>(v15505)
  t824 = extract<39:32>(v15505)
  t825 = extract<31:24>(v15505)
  t826 = extract<23:16>(v15505)
  t827 = extract<15:8>(v15505)
  t828 = extract<63:56>(v15616)
  t829 = extract<55:48>(v15616)
  t830 = extract<47:40>(v15616)
  t831 = extract<39:32>(v15616)
  t832 = extract<31:24>(v15616)
  t833 = extract<23:16>(v15616)
  t834 = extract<15:8>(v15616)
  t835 = extract<63:56>(v15580)
  t836 = extract<55:48>(v15580)
  t837 = extract<47:40>(v15580)
  t838 = extract<39:32>(v15580)
  t839 = extract<31:24>(v15580)
  t840 = extract<23:16>(v15580)
  t841 = extract<15:8>(v15580)
  t842 = extract<63:56>(v15712)
  t843 = extract<55:48>(v15712)
  t844 = extract<47:40>(v15712)
  t845 = extract<39:32>(v15712)
  t846 = extract<31:24>(v15712)
  t847 = extract<23:16>(v15712)
  t848 = extract<15:8>(v15712)
  t849 = extract<63:56>(v15823)
  t850 = extract<55:48>(v15823)
  t851 = extract<47:40>(v15823)
  t852 = extract<39:32>(v15823)
  t853 = extract<31:24>(v15823)
  t854 = extract<23:16>(v15823)
  t855 = extract<15:8>(v15823)
  t856 = extract<63:56>(v15787)
  t857 = extract<55:48>(v15787)
  t858 = extract<47:40>(v15787)
  t859 = extract<39:32>(v15787)
  t860 = extract<31:24>(v15787)
  t861 = extract<23:16>(v15787)
  t862 = extract<15:8>(v15787)
  t863 = extract<63:56>(v15919)
  t864 = extract<55:48>(v15919)
  t865 = extract<47:40>(v15919)
  t866 = extract<39:32>(v15919)
  t867 = extract<31:24>(v15919)
  t868 = extract<23:16>(v15919)
  t869 = extract<15:8>(v15919)
  t870 = extract<63:56>(v16030)
  t871 = extract<55:48>(v16030)
  t872 = extract<47:40>(v16030)
  t873 = extract<39:32>(v16030)
  t874 = extract<31:24>(v16030)
  t875 = extract<23:16>(v16030)
  t876 = extract<15:8>(v16030)
  t877 = extract<63:56>(v15994)
  t878 = extract<55:48>(v15994)
  t879 = extract<47:40>(v15994)
  t880 = extract<39:32>(v15994)
  t881 = extract<31:24>(v15994)
  t882 = extract<23:16>(v15994)
  t883 = extract<15:8>(v15994)
  t884 = extract<63:56>(v16126)
  t885 = extract<55:48>(v16126)
  t886 = extract<47:40>(v16126)
  t887 = extract<39:32>(v16126)
  t888 = extract<31:24>(v16126)
  t889 = extract<23:16>(v16126)
  t890 = extract<15:8>(v16126)
  t891 = extract<63:56>(v16237)
  t892 = extract<55:48>(v16237)
  t893 = extract<47:40>(v16237)
  t894 = extract<39:32>(v16237)
  t895 = extract<31:24>(v16237)
  t896 = extract<23:16>(v16237)
  t897 = extract<15:8>(v16237)
  t898 = extract<63:56>(v16201)
  t899 = extract<55:48>(v16201)
  t900 = extract<47:40>(v16201)
  t901 = extract<39:32>(v16201)
  t902 = extract<31:24>(v16201)
  t903 = extract<23:16>(v16201)
  t904 = extract<15:8>(v16201)
  t905 = extract<63:56>(v16333)
  t906 = extract<55:48>(v16333)
  t907 = extract<47:40>(v16333)
  t908 = extract<39:32>(v16333)
  t909 = extract<31:24>(v16333)
  t910 = extract<23:16>(v16333)
  t911 = extract<15:8>(v16333)
  t912 = extract<63:56>(v16444)
  t913 = extract<55:48>(v16444)
  t914 = extract<47:40>(v16444)
  t915 = extract<39:32>(v16444)
  t916 = extract<31:24>(v16444)
  t917 = extract<23:16>(v16444)
  t918 = extract<15:8>(v16444)
  t919 = extract<63:56>(v16408)
  t920 = extract<55:48>(v16408)
  t921 = extract<47:40>(v16408)
  t922 = extract<39:32>(v16408)
  t923 = extract<31:24>(v16408)
  t924 = extract<23:16>(v16408)
  t925 = extract<15:8>(v16408)
  t926 = extract<63:56>(v16540)
  t927 = extract<55:48>(v16540)
  t928 = extract<47:40>(v16540)
  t929 = extract<39:32>(v16540)
  t930 = extract<31:24>(v16540)
  t931 = extract<23:16>(v16540)
  t932 = extract<15:8>(v16540)
  t933 = extract<63:56>(v16651)
  t934 = extract<55:48>(v16651)
  t935 = extract<47:40>(v16651)
  t936 = extract<39:32>(v16651)
  t937 = extract<31:24>(v16651)
  t938 = extract<23:16>(v16651)
  t939 = extract<15:8>(v16651)
  t940 = extract<63:56>(v16615)
  t941 = extract<55:48>(v16615)
  t942 = extract<47:40>(v16615)
  t943 = extract<39:32>(v16615)
  t944 = extract<31:24>(v16615)
  t945 = extract<23:16>(v16615)
  t946 = extract<15:8>(v16615)
  t947 = extract<63:56>(v16747)
  t948 = extract<55:48>(v16747)
  t949 = extract<47:40>(v16747)
  t950 = extract<39:32>(v16747)
  t951 = extract<31:24>(v16747)
  t952 = extract<23:16>(v16747)
  t953 = extract<15:8>(v16747)
  t954 = extract<63:56>(v16858)
  t955 = extract<55:48>(v16858)
  t956 = extract<47:40>(v16858)
  t957 = extract<39:32>(v16858)
  t958 = extract<31:24>(v16858)
  t959 = extract<23:16>(v16858)
  t960 = extract<15:8>(v16858)
  t961 = extract<63:56>(v16822)
  t962 = extract<55:48>(v16822)
  t963 = extract<47:40>(v16822)
  t964 = extract<39:32>(v16822)
  t965 = extract<31:24>(v16822)
  t966 = extract<23:16>(v16822)
  t967 = extract<15:8>(v16822)
  t968 = extract<63:56>(v16954)
  t969 = extract<55:48>(v16954)
  t970 = extract<47:40>(v16954)
  t971 = extract<39:32>(v16954)
  t972 = extract<31:24>(v16954)
  t973 = extract<23:16>(v16954)
  t974 = extract<15:8>(v16954)
  t975 = extract<63:56>(v17065)
  t976 = extract<55:48>(v17065)
  t977 = extract<47:40>(v17065)
  t978 = extract<39:32>(v17065)
  t979 = extract<31:24>(v17065)
  t980 = extract<23:16>(v17065)
  t981 = extract<15:8>(v17065)
  t982 = extract<63:56>(v17029)
  t983 = extract<55:48>(v17029)
  t984 = extract<47:40>(v17029)
  t985 = extract<39:32>(v17029)
  t986 = extract<31:24>(v17029)
  t987 = extract<23:16>(v17029)
  t988 = extract<15:8>(v17029)
  t989 = extract<63:56>(v17161)
  t990 = extract<55:48>(v17161)
  t991 = extract<47:40>(v17161)
  t992 = extract<39:32>(v17161)
  t993 = extract<31:24>(v17161)
  t994 = extract<23:16>(v17161)
  t995 = extract<15:8>(v17161)
  t996 = extract<63:56>(v17270)
  t997 = extract<55:48>(v17270)
  t998 = extract<47:40>(v17270)
  t999 = extract<39:32>(v17270)
  t1000 = extract<31:24>(v17270)
  t1001 = extract<23:16>(v17270)
  t1002 = extract<15:8>(v17270)
  t1003 = extract<63:56>(v17409)
  t1004 = extract<55:48>(v17409)
  t1005 = extract<47:40>(v17409)
  t1006 = extract<39:32>(v17409)
  t1007 = extract<31:24>(v17409)
  t1008 = extract<23:16>(v17409)
  t1009 = extract<15:8>(v17409)
  t1010 = extract<63:56>(v17422)
  t1011 = extract<55:48>(v17422)
  t1012 = extract<47:40>(v17422)
  t1013 = extract<39:32>(v17422)
  t1014 = extract<31:24>(v17422)
  t1015 = extract<23:16>(v17422)
  t1016 = extract<15:8>(v17422)
  t1017 = extract<63:56>(v17513)
  t1018 = extract<55:48>(v17513)
  t1019 = extract<47:40>(v17513)
  t1020 = extract<39:32>(v17513)
  t1021 = extract<31:24>(v17513)
  t1022 = extract<23:16>(v17513)
  t1023 = extract<15:8>(v17513)
  t1024 = extract<63:56>(v17511)
  t1025 = extract<55:48>(v17511)
  t1026 = extract<47:40>(v17511)
  t1027 = extract<39:32>(v17511)
  t1028 = extract<31:24>(v17511)
  t1029 = extract<23:16>(v17511)
  t1030 = extract<15:8>(v17511)
  t1031 = extract<63:56>(v17507)
  t1032 = extract<55:48>(v17507)
  t1033 = extract<47:40>(v17507)
  t1034 = extract<39:32>(v17507)
  t1035 = extract<31:24>(v17507)
  t1036 = extract<23:16>(v17507)
  t1037 = extract<15:8>(v17507)
  t1038 = extract<63:56>(v17509)
  t1039 = extract<55:48>(v17509)
  t1040 = extract<47:40>(v17509)
  t1041 = extract<39:32>(v17509)
  t1042 = extract<31:24>(v17509)
  t1043 = extract<23:16>(v17509)
  t1044 = extract<15:8>(v17509)
  t1045 = extract<63:56>(v17515)
  t1046 = extract<55:48>(v17515)
  t1047 = extract<47:40>(v17515)
  t1048 = extract<39:32>(v17515)
  t1049 = extract<31:24>(v17515)
  t1050 = extract<23:16>(v17515)
  t1051 = extract<15:8>(v17515)
  t1052 = concat(v17592, v17593, v17594, v17595, v17596, v17597, v17598, v17599, v17581, v17582, v17583, v17584, v17585, v17586, v17587, v17588)
  t1053 = concat(v13106, v13107, v13108, v13109, v13110, v13111, v13112, v13113, v17570, v17571, v17572, v17573, v17574, v17575, v17576, v17577)
  t1054 = concat(v17559, v17560, v17561, v17562, v17563, v17564, v17565, v17566, v13075, v13076, v13077, v13078, v13079, v13080, v13081, v13082)
  t1055 = concat(v13589, v13590, v13591, v13592, v13593, v13594, v13595, v13596, v12844, v12845, v12846, v12847, v12848, v12849, v12850, v12851)
  t1056 = concat(v12607, v12608, v12609, v12610, v12611, v12612, v12613, v12614, v17529, v17530, v17531, v17532, v17533, v17534, v17535, v17536)
  t1057 = concat(v17518, v17519, v17520, v17521, v17522, v17523, v17524, v17525, v12462, v12463, v12464, v12465, v12466, v12467, v12468, v12469)
  t1058 = extract<63:56>(v18456)
  t1059 = extract<55:48>(v18456)
  t1060 = extract<47:40>(v18456)
  t1061 = extract<39:32>(v18456)
  t1062 = extract<31:24>(v18456)
  t1063 = extract<23:16>(v18456)
  t1064 = extract<15:8>(v18456)
  t1065 = extract<63:56>(v18500)
  t1066 = extract<55:48>(v18500)
  t1067 = extract<47:40>(v18500)
  t1068 = extract<39:32>(v18500)
  t1069 = extract<31:24>(v18500)
  t1070 = extract<23:16>(v18500)
  t1071 = extract<15:8>(v18500)
  t1072 = extract<63:56>(v18506)
  t1073 = extract<55:48>(v18506)
  t1074 = extract<47:40>(v18506)
  t1075 = extract<39:32>(v18506)
  t1076 = extract<31:24>(v18506)
  t1077 = extract<23:16>(v18506)
  t1078 = extract<15:8>(v18506)
  t1079 = extract<63:56>(v18514)
  t1080 = extract<55:48>(v18514)
  t1081 = extract<47:40>(v18514)
  t1082 = extract<39:32>(v18514)
  t1083 = extract<31:24>(v18514)
  t1084 = extract<23:16>(v18514)
  t1085 = extract<15:8>(v18514)
  t1086 = extract<63:56>(v18544)
  t1087 = extract<55:48>(v18544)
  t1088 = extract<47:40>(v18544)
  t1089 = extract<39:32>(v18544)
  t1090 = extract<31:24>(v18544)
  t1091 = extract<23:16>(v18544)
  t1092 = extract<15:8>(v18544)
  t1093 = extract<63:56>(v18524)
  t1094 = extract<55:48>(v18524)
  t1095 = extract<47:40>(v18524)
  t1096 = extract<39:32>(v18524)
  t1097 = extract<31:24>(v18524)
  t1098 = extract<23:16>(v18524)
  t1099 = extract<15:8>(v18524)
  t1100 = extract<63:56>(v18528)
  t1101 = extract<55:48>(v18528)
  t1102 = extract<47:40>(v18528)
  t1103 = extract<39:32>(v18528)
  t1104 = extract<31:24>(v18528)
  t1105 = extract<23:16>(v18528)
  t1106 = extract<15:8>(v18528)
  t1107 = extract<63:56>(v18530)
  t1108 = extract<55:48>(v18530)
  t1109 = extract<47:40>(v18530)
  t1110 = extract<39:32>(v18530)
  t1111 = extract<31:24>(v18530)
  t1112 = extract<23:16>(v18530)
  t1113 = extract<15:8>(v18530)
  t1114 = extract<63:56>(v18536)
  t1115 = extract<55:48>(v18536)
  t1116 = extract<47:40>(v18536)
  t1117 = extract<39:32>(v18536)
  t1118 = extract<31:24>(v18536)
  t1119 = extract<23:16>(v18536)
  t1120 = extract<15:8>(v18536)
  t1121 = extract<63:56>(v18905)
  t1122 = extract<55:48>(v18905)
  t1123 = extract<47:40>(v18905)
  t1124 = extract<39:32>(v18905)
  t1125 = extract<31:24>(v18905)
  t1126 = extract<23:16>(v18905)
  t1127 = extract<15:8>(v18905)
  t1128 = extract<63:56>(v18546)
  t1129 = extract<55:48>(v18546)
  t1130 = extract<47:40>(v18546)
  t1131 = extract<39:32>(v18546)
  t1132 = extract<31:24>(v18546)
  t1133 = extract<23:16>(v18546)
  t1134 = extract<15:8>(v18546)
  t1135 = extract<63:56>(v19320)
  t1136 = extract<55:48>(v19320)
  t1137 = extract<47:40>(v19320)
  t1138 = extract<39:32>(v19320)
  t1139 = extract<31:24>(v19320)
  t1140 = extract<23:16>(v19320)
  t1141 = extract<15:8>(v19320)
  t1142 = extract<63:56>(v19434)
  t1143 = extract<55:48>(v19434)
  t1144 = extract<47:40>(v19434)
  t1145 = extract<39:32>(v19434)
  t1146 = extract<31:24>(v19434)
  t1147 = extract<23:16>(v19434)
  t1148 = extract<15:8>(v19434)
  t1149 = extract<63:56>(v19482)
  t1150 = extract<55:48>(v19482)
  t1151 = extract<47:40>(v19482)
  t1152 = extract<39:32>(v19482)
  t1153 = extract<31:24>(v19482)
  t1154 = extract<23:16>(v19482)
  t1155 = extract<15:8>(v19482)
  t1156 = (extract<31:0>(v23782) & 0x51dc9)
  t1157 = (v23766 - v23759)
  t1158 = (extract<31:0>(v23775) + zext<?>(v23799))
  t1159 = (v23766 - v23814)
  t1160 = (v23805 - (v23789 + zext<?>(v23823)))
  t1161 = (v23829 + 0x28ee4)
  t1162 = extract<63:56>(v23936)
  t1163 = extract<55:48>(v23936)
  t1164 = extract<47:40>(v23936)
  t1165 = extract<39:32>(v23936)
  t1166 = extract<31:24>(v23936)
  t1167 = extract<23:16>(v23936)
  t1168 = extract<15:8>(v23936)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14113d14a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ee4056: mov rbp, rsp
    rbp = v2770;

    // 0x140ee4060: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ee406b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ee4077: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140ee4083: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140ee408b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140ee409a: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140ee40d8: mov rcx, rdx
    rcx = v2890;

    // 0x140ee40db: mov r10, rdx
    r10 = v2890;

    // 0x140ee40f5: mov r11, r9
    r11 = v2888;

    // 0x140ee40fb: add rax, rdx
    rax = v2928;

    // 0x140ee4125: imul rcx, qword ptr [r12 + 0x170]
    rcx = t1;

    // 0x140ee4132: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140ee4141: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140ee4150: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140ee417d: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140ee419b: mov rbx, r8
    rbx = v2831;

    // 0x140ee41ca: mov rdx, rcx
    rdx = v3152;

    // 0x140ee41ec: mov rax, rcx
    rax = v3184;

    // 0x140ee4206: mov r12, rdx
    r12 = v3160;

    // 0x140ee420d: mov r10, r11
    r10 = v2926;

    // 0x140ee4238: mov rsi, rdx
    rsi = v3257;

    // 0x140ee4271: mov rdi, r14
    rdi = v3369;

    // 0x140ee4274: xor rdi, rsi
    rdi = v3371;

    // 0x140ee427b: mov rcx, rdi
    rcx = v3382;

    // 0x140ee4282: mov r13, rdi
    r13 = v3382;

    // 0x140ee42a0: mov rsi, r14
    rsi = v3369;

    // 0x140ee42a3: xor rsi, rdx
    rsi = v3429;

    // 0x140ee42aa: mov rcx, rsi
    rcx = v3440;

    // 0x140ee42b1: mov rdi, rsi
    rdi = v3440;

    // 0x140ee42dc: mov rdi, r14
    rdi = v3369;

    // 0x140ee42df: xor rdi, rsi
    rdi = v3496;

    // 0x140ee42e6: mov rcx, rdi
    rcx = v3507;

    // 0x140ee42ed: mov r8, rdi
    r8 = v3507;

    // 0x140ee4318: xor r14, rdi
    r14 = v3563;

    // 0x140ee431f: mov rcx, r14
    rcx = v3572;

    // 0x140ee4326: mov r8, r14
    r8 = v3572;

    // 0x140ee4379: add rsi, r15
    rsi = v3679;

    // 0x140ee4679: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3001;

    // 0x140ee4680: imul rax, rdx
    rax = t2;

    // 0x140ee4688: sub rax, rcx
    rax = t3;

    // 0x140ee4695: imul rcx, rdx
    rcx = t4;

    // 0x140ee46a0: add rcx, rdx
    rcx = t5;

    // 0x140ee46a8: add rcx, rax
    rcx = v4952;

    // 0x140ee46ab: mov r13, qword ptr [rbp - 0x40]
    r13 = v2926;

    // 0x140ee46b3: mov r14, qword ptr [rbp - 0x98]
    r14 = v3721;

    // 0x140ee46bf: mov r12, qword ptr [rbp - 0x30]
    r12 = v3283;

    // 0x140ee46ca: mov rsi, r14
    rsi = v4994;

    // 0x140ee46ed: or r9, rsi
    r9 = v5073;

    // 0x140ee46f7: mov r10, r14
    r10 = v4994;

    // 0x140ee473a: or r9, r11
    r9 = v5177;

    // 0x140ee476c: btr r9, 0x3f
    r9 = v5193;

    // 0x140ee4771: or r9, rax
    r9 = v5279;

    // 0x140ee477b: sub r11, r9
    r11 = v5296;

    // 0x140ee4785: mov r15, qword ptr [rbp - 0x20]
    r15 = v3694;

    // 0x140ee478d: add r11, r9
    r11 = v5308;

    // 0x140ee4790: mov r10, qword ptr [rbp - 0x28]
    r10 = v3734;

    // 0x140ee4794: mov r14, qword ptr [rbp - 0x58]
    r14 = v4917;

    // 0x140ee47a0: mov r9, rax
    r9 = v5306;

    // 0x140ee47de: mov r8, rsi
    r8 = v5341;

    // 0x140ee4863: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2846;

    // 0x140ee486a: mov r11, qword ptr [rbp - 0x18]
    r11 = v3184;

    // 0x140ee486e: mov rcx, r11
    rcx = v5693;

    // 0x140ee4896: add rcx, rdx
    rcx = v5725;

    // 0x140ee48c0: mov rax, r11
    rax = v5693;

    // 0x140ee48d7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2973;

    // 0x140ee48db: or al, sil
    rax = t6;

    // 0x140ee48de: movzx ecx, al
    rcx = t7;

    // 0x140ee48e1: and ecx, 1
    rcx = t8;

    // 0x140ee48e4: imul rcx, rdx
    rcx = t9;

    // 0x140ee48e8: add rcx, qword ptr [rbp - 0x50]
    rcx = t10;

    // 0x140ee48ec: mov r12, qword ptr [rbp - 0x70]
    r12 = v2831;

    // 0x140ee4917: mov eax, esi
    rax = t11;

    // 0x140ee4919: not al
    rax = t12;

    // 0x140ee491b: or al, r15b
    rax = t12;

    // 0x140ee491e: movzx eax, al
    rax = t13;

    // 0x140ee4921: and eax, 1
    rax = t14;

    // 0x140ee4924: imul rax, rdx
    rax = t15;

    // 0x140ee4928: mov r10, r9
    r10 = v5343;

    // 0x140ee492b: mov rdx, rbx
    rdx = v5872;

    // 0x140ee4931: add rax, rdx
    rax = t16;

    // 0x140ee4949: mov r9, r11
    r9 = v5693;

    // 0x140ee4959: mov r8, rcx
    r8 = v5961;

    // 0x140ee495c: mov r11, rcx
    r11 = v5961;

    // 0x140ee4966: mov rcx, r8
    rcx = v5995;

    // 0x140ee496d: mov rdi, r8
    rdi = v5995;

    // 0x140ee4999: mov r9, r11
    r9 = v5986;

    // 0x140ee49a3: mov rcx, r9
    rcx = v6067;

    // 0x140ee49aa: mov rdx, r9
    rdx = v6067;

    // 0x140ee49c8: mov r9, r11
    r9 = v5986;

    // 0x140ee49cb: mov rbx, r11
    rbx = v5986;

    // 0x140ee49dc: mov rcx, r9
    rcx = v6138;

    // 0x140ee49e3: mov r11, r9
    r11 = v6138;

    // 0x140ee4a1e: mov r9, rbx
    r9 = v6118;

    // 0x140ee4a28: mov rcx, r9
    rcx = v6221;

    // 0x140ee4a2f: mov r11, r9
    r11 = v6221;

    // 0x140ee4a69: mov r11, rcx
    r11 = v6288;

    // 0x140ee4a6c: mov r9, rcx
    r9 = v6288;

    // 0x140ee4a76: mov rcx, r11
    rcx = v6305;

    // 0x140ee4a7d: mov rdi, r11
    rdi = v6305;

    // 0x140ee4a91: mov rbx, r9
    rbx = v6296;

    // 0x140ee4a9b: mov rcx, rbx
    rcx = v6345;

    // 0x140ee4aa2: mov r14, rbx
    r14 = v6345;

    // 0x140ee4ad4: mov rbx, r9
    rbx = v6296;

    // 0x140ee4ae2: mov rcx, rbx
    rcx = v6434;

    // 0x140ee4ae9: mov r14, rbx
    r14 = v6434;

    // 0x140ee4b14: mov r14, r9
    r14 = v6296;

    // 0x140ee4b1e: mov rcx, r14
    rcx = v6501;

    // 0x140ee4b25: mov r15, r14
    r15 = v6501;

    // 0x140ee4b7c: mov rdx, rcx
    rdx = v6641;

    // 0x140ee4b7f: mov r8, rcx
    r8 = v6641;

    // 0x140ee4b89: mov rcx, rdx
    rcx = v6656;

    // 0x140ee4b90: mov r15, rdx
    r15 = v6656;

    // 0x140ee4ba4: mov r11, r8
    r11 = v6647;

    // 0x140ee4bae: mov rcx, r11
    rcx = v6696;

    // 0x140ee4bb5: mov rbx, r11
    rbx = v6696;

    // 0x140ee4bf3: mov rdx, r8
    rdx = v6647;

    // 0x140ee4bfd: mov rcx, rdx
    rcx = v6798;

    // 0x140ee4c04: mov rdi, rdx
    rdi = v6798;

    // 0x140ee4c15: or r11b, byte ptr [rbp - 0x78]
    r11 = t17;

    // 0x140ee4c3e: mov rdx, r8
    rdx = v6647;

    // 0x140ee4c48: mov rcx, rdx
    rcx = v6887;

    // 0x140ee4c4f: mov rdi, rdx
    rdi = v6887;

    // 0x140ee4c93: mov r8, qword ptr [rbp - 0x98]
    r8 = v3721;

    // 0x140ee4c9a: mov rax, r8
    rax = v6978;

    // 0x140ee4c9d: xor rax, rdi
    rax = v6976;

    // 0x140ee4ca4: mov rcx, rax
    rcx = v6989;

    // 0x140ee4cab: mov rsi, rax
    rsi = v6989;

    // 0x140ee4cb8: mov rdx, r8
    rdx = v6978;

    // 0x140ee4cc5: xor rdx, r9
    rdx = v7027;

    // 0x140ee4ccc: mov rcx, rdx
    rcx = v7036;

    // 0x140ee4cd3: mov rax, rdx
    rax = v7036;

    // 0x140ee4cf5: mov rdx, r8
    rdx = v6978;

    // 0x140ee4cf8: xor rdx, r9
    rdx = v7087;

    // 0x140ee4cff: mov rcx, rdx
    rcx = v7098;

    // 0x140ee4d06: mov rdi, rdx
    rdi = v7098;

    // 0x140ee4d34: or rax, rcx
    rax = v7129;

    // 0x140ee4d41: mov rdi, r8
    rdi = v6978;

    // 0x140ee4d44: xor rdi, rdx
    rdi = v7170;

    // 0x140ee4d4b: mov rcx, rdi
    rcx = v7181;

    // 0x140ee4d52: mov r8, rdi
    r8 = v7181;

    // 0x140ee4d73: or rcx, rax
    rcx = v7163;

    // 0x140ee4d79: or bl, r11b
    rbx = t18;

    // 0x140ee4d7c: movzx eax, bl
    rax = t19;

    // 0x140ee4d7f: and eax, 1
    rax = t20;

    // 0x140ee4d82: mov r11, qword ptr [rbp - 0x30]
    r11 = v6026;

    // 0x140ee4d86: imul rax, r11
    rax = t21;

    // 0x140ee4d97: or rcx, r10
    rcx = v6564;

    // 0x140ee4dc1: mov rsi, rcx
    rsi = v7367;

    // 0x140ee4dc4: mov rdi, rcx
    rdi = v7367;

    // 0x140ee4dc7: xor rsi, rdx
    rsi = v7369;

    // 0x140ee4dce: mov rcx, rsi
    rcx = v7382;

    // 0x140ee4dd5: mov r14, rsi
    r14 = v7382;

    // 0x140ee4df0: mov rsi, rdi
    rsi = v7373;

    // 0x140ee4df3: mov r8, rdi
    r8 = v7373;

    // 0x140ee4df6: xor rsi, rdx
    rsi = v7422;

    // 0x140ee4dfd: mov rcx, rsi
    rcx = v7435;

    // 0x140ee4e04: mov rdi, rsi
    rdi = v7435;

    // 0x140ee4e2f: mov rdi, r8
    rdi = v7426;

    // 0x140ee4e32: mov r9, r8
    r9 = v7426;

    // 0x140ee4e3c: xor rdi, rdx
    rdi = v7491;

    // 0x140ee4e43: mov rcx, rdi
    rcx = v7515;

    // 0x140ee4e4a: mov r8, rdi
    r8 = v7515;

    // 0x140ee4e7d: mov rdi, r9
    rdi = v7495;

    // 0x140ee4e80: xor rdi, rsi
    rdi = v7587;

    // 0x140ee4e87: mov rcx, rdi
    rcx = v7598;

    // 0x140ee4e8e: mov r8, rdi
    r8 = v7598;

    // 0x140ee4ec1: add r12, r11
    r12 = v7269;

    // 0x140ee4ec8: sub r12, rax
    r12 = t22;

    // 0x140ee4ecb: add r13, rax
    r13 = t23;

    // 0x140ee4ed3: add r13, r12
    r13 = v7705;

    // 0x140ee4ee0: mov r11, qword ptr [rbp - 0x60]
    r11 = v3053;

    // 0x140ee4ee4: mov rdi, r11
    rdi = v7727;

    // 0x140ee4ee7: xor rdi, rsi
    rdi = t24;

    // 0x140ee4eea: imul rdi, rsi
    rdi = t25;

    // 0x140ee4eee: mov rcx, rdi
    rcx = v7738;

    // 0x140ee4ef1: shr rcx, 0x3c
    rcx = t26;

    // 0x140ee4ef5: mov rdx, rdi
    rdx = v7738;

    // 0x140ee4ef8: shr rdx, 0x20
    rdx = t27;

    // 0x140ee4efc: shr rdx, cl
    rdx = t28;

    // 0x140ee4f09: mov r10, r11
    r10 = v7727;

    // 0x140ee4f0c: xor r10, r8
    r10 = t29;

    // 0x140ee4f0f: imul r10, r8
    r10 = t30;

    // 0x140ee4f13: mov rcx, r10
    rcx = v7778;

    // 0x140ee4f16: shr rcx, 0x3c
    rcx = t31;

    // 0x140ee4f1a: mov rax, r10
    rax = v7778;

    // 0x140ee4f1d: shr rax, 0x20
    rax = t32;

    // 0x140ee4f21: shr rax, cl
    rax = t33;

    // 0x140ee4f24: xor rdx, rdi
    rdx = t34;

    // 0x140ee4f27: imul rdx, rsi
    rdx = t35;

    // 0x140ee4f2b: xor rax, r10
    rax = t36;

    // 0x140ee4f2e: imul rax, r8
    rax = t37;

    // 0x140ee4f32: xor rdx, rax
    rdx = t38;

    // 0x140ee4f3f: add rbx, rdx
    rbx = t39;

    // 0x140ee4f4c: mov rdi, r11
    rdi = v7727;

    // 0x140ee4f4f: xor rdi, rdx
    rdi = t40;

    // 0x140ee4f52: imul rdi, rdx
    rdi = t41;

    // 0x140ee4f56: mov rcx, rdi
    rcx = v7857;

    // 0x140ee4f59: shr rcx, 0x3c
    rcx = t42;

    // 0x140ee4f5d: mov r8, rdi
    r8 = v7857;

    // 0x140ee4f60: shr r8, 0x20
    r8 = t43;

    // 0x140ee4f64: shr r8, cl
    r8 = t44;

    // 0x140ee4f67: xor r8, rdi
    r8 = t45;

    // 0x140ee4f6a: imul r8, rdx
    r8 = t46;

    // 0x140ee4f6e: xor r8, rax
    r8 = t47;

    // 0x140ee4f7b: xor rdi, r8
    rdi = t48;

    // 0x140ee4f88: mov r8, r11
    r8 = v7727;

    // 0x140ee4f8b: xor r8, rdx
    r8 = t49;

    // 0x140ee4f8e: imul r8, rdx
    r8 = t50;

    // 0x140ee4f92: mov rcx, r8
    rcx = v7924;

    // 0x140ee4f95: shr rcx, 0x3c
    rcx = t51;

    // 0x140ee4f99: mov r10, r8
    r10 = v7924;

    // 0x140ee4f9c: shr r10, 0x20
    r10 = t52;

    // 0x140ee4fa0: shr r10, cl
    r10 = t53;

    // 0x140ee4fa3: xor r10, r8
    r10 = t54;

    // 0x140ee4fa6: imul r10, rdx
    r10 = t55;

    // 0x140ee4faa: xor r10, rax
    r10 = t56;

    // 0x140ee4fb7: xor rcx, r10
    rcx = t57;

    // 0x140ee4fc1: or rcx, rdi
    rcx = t58;

    // 0x140ee4fc4: sete dl
    rdx = t59;

    // 0x140ee4fd1: mov r10, r11
    r10 = v7727;

    // 0x140ee4fd4: xor r10, rdi
    r10 = t60;

    // 0x140ee4fd7: imul r10, rdi
    r10 = t61;

    // 0x140ee4fdb: mov rcx, r10
    rcx = v8011;

    // 0x140ee4fde: shr rcx, 0x3c
    rcx = t62;

    // 0x140ee4fe2: mov r8, r10
    r8 = v8011;

    // 0x140ee4fe5: shr r8, 0x20
    r8 = t63;

    // 0x140ee4fe9: shr r8, cl
    r8 = t64;

    // 0x140ee4fec: xor r8, r10
    r8 = t65;

    // 0x140ee4fef: imul r8, rdi
    r8 = t66;

    // 0x140ee4ff3: xor r8, rax
    r8 = t67;

    // 0x140ee5009: sete r9b
    r9 = t68;

    // 0x140ee500d: and r9d, edx
    r9 = t69;

    // 0x140ee501e: mov rax, qword ptr [rbp - 0xb8]
    rax = v2988;

    // 0x140ee5025: mov r8, rax
    r8 = v8093;

    // 0x140ee5028: xor r8, rdx
    r8 = t70;

    // 0x140ee502b: imul r8, rdx
    r8 = t71;

    // 0x140ee502f: mov rcx, r8
    rcx = v8104;

    // 0x140ee5032: shr rcx, 0x3c
    rcx = t72;

    // 0x140ee5036: mov rdi, r8
    rdi = v8104;

    // 0x140ee5039: shr rdi, 0x20
    rdi = t73;

    // 0x140ee503d: shr rdi, cl
    rdi = t74;

    // 0x140ee504a: mov r11, rax
    r11 = v8093;

    // 0x140ee504d: xor r11, r10
    r11 = t75;

    // 0x140ee5050: imul r11, r10
    r11 = t76;

    // 0x140ee5054: mov rcx, r11
    rcx = v8144;

    // 0x140ee5057: shr rcx, 0x3c
    rcx = t77;

    // 0x140ee505b: mov rsi, r11
    rsi = v8144;

    // 0x140ee505e: shr rsi, 0x20
    rsi = t78;

    // 0x140ee5062: shr rsi, cl
    rsi = t79;

    // 0x140ee5065: xor rdi, r8
    rdi = t80;

    // 0x140ee5068: imul rdi, rdx
    rdi = t81;

    // 0x140ee506c: xor rsi, r11
    rsi = t82;

    // 0x140ee506f: imul rsi, r10
    rsi = t83;

    // 0x140ee5073: xor rdi, rsi
    rdi = t84;

    // 0x140ee5080: xor rdx, rdi
    rdx = t85;

    // 0x140ee508d: mov r8, rax
    r8 = v8093;

    // 0x140ee5090: xor r8, rdi
    r8 = t86;

    // 0x140ee5093: imul r8, rdi
    r8 = t87;

    // 0x140ee5097: mov rcx, r8
    rcx = v8222;

    // 0x140ee509a: shr rcx, 0x3c
    rcx = t88;

    // 0x140ee509e: mov r11, r8
    r11 = v8222;

    // 0x140ee50a1: shr r11, 0x20
    r11 = t89;

    // 0x140ee50a5: shr r11, cl
    r11 = t90;

    // 0x140ee50a8: xor r11, r8
    r11 = t91;

    // 0x140ee50ab: imul r11, rdi
    r11 = t92;

    // 0x140ee50af: xor r11, rsi
    r11 = t93;

    // 0x140ee50bc: xor r10, r11
    r10 = t94;

    // 0x140ee50c9: mov r8, rax
    r8 = v8093;

    // 0x140ee50cc: xor r8, rdi
    r8 = t95;

    // 0x140ee50cf: imul r8, rdi
    r8 = t96;

    // 0x140ee50d3: mov rcx, r8
    rcx = v8289;

    // 0x140ee50d6: shr rcx, 0x3c
    rcx = t97;

    // 0x140ee50da: mov r11, r8
    r11 = v8289;

    // 0x140ee50dd: shr r11, 0x20
    r11 = t98;

    // 0x140ee50e1: shr r11, cl
    r11 = t99;

    // 0x140ee50e4: or r10, rdx
    r10 = t100;

    // 0x140ee50e7: xor r11, r8
    r11 = t101;

    // 0x140ee50ea: imul r11, rdi
    r11 = t102;

    // 0x140ee50ee: xor r11, rsi
    r11 = t103;

    // 0x140ee50fb: xor rcx, r11
    rcx = t104;

    // 0x140ee50fe: imul rbx, r9
    rbx = t105;

    // 0x140ee5102: mov r8, qword ptr [rbp - 0x48]
    r8 = v2846;

    // 0x140ee5106: mov r11, qword ptr [rbp - 0x40]
    r11 = v2926;

    // 0x140ee511b: mov rdx, rdi
    rdx = v8378;

    // 0x140ee511e: sub rdx, rbx
    rdx = t106;

    // 0x140ee5128: or rcx, r10
    rcx = t107;

    // 0x140ee512b: sete r9b
    r9 = t108;

    // 0x140ee5139: xor rax, r8
    rax = t109;

    // 0x140ee513c: imul rax, r8
    rax = t110;

    // 0x140ee5140: mov rcx, rax
    rcx = v8419;

    // 0x140ee5143: shr rcx, 0x3c
    rcx = t111;

    // 0x140ee5147: mov r10, rax
    r10 = v8419;

    // 0x140ee514a: shr r10, 0x20
    r10 = t112;

    // 0x140ee514e: shr r10, cl
    r10 = t113;

    // 0x140ee5151: xor r10, rax
    r10 = t114;

    // 0x140ee5154: imul r10, r8
    r10 = t115;

    // 0x140ee5158: xor r10, rsi
    r10 = t116;

    // 0x140ee5162: add rdx, rbx
    rdx = v8352;

    // 0x140ee5165: sub r10, rdx
    r10 = t117;

    // 0x140ee5172: add rax, r10
    rax = t118;

    // 0x140ee5183: add rax, rdx
    rax = v8477;

    // 0x140ee5190: mov r10, qword ptr [rbp - 0x18]
    r10 = v6647;

    // 0x140ee5194: mov rsi, r10
    rsi = v8535;

    // 0x140ee519e: mov rcx, rsi
    rcx = v8546;

    // 0x140ee51a5: mov r9, rsi
    r9 = v8546;

    // 0x140ee51c0: mov rcx, r9
    rcx = v8586;

    // 0x140ee51c3: sub rcx, rax
    rcx = t119;

    // 0x140ee51d0: add r15, rcx
    r15 = t120;

    // 0x140ee51d3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6854;

    // 0x140ee51da: or rcx, qword ptr [rbp - 0x28]
    rcx = v6756;

    // 0x140ee51f9: mov rdx, r11
    rdx = v8358;

    // 0x140ee5201: mov r12, qword ptr [rbp - 0x50]
    r12 = v6951;

    // 0x140ee520c: add r15, rax
    r15 = v8525;

    // 0x140ee520f: mov rax, qword ptr [rbp - 0x78]
    rax = v2973;

    // 0x140ee5213: and al, dl
    rax = t121;

    // 0x140ee5215: mov r9, qword ptr [rbp - 0x20]
    r9 = v3694;

    // 0x140ee5226: sub rsi, r15
    rsi = t122;

    // 0x140ee5230: mov r13, rax
    r13 = v8714;

    // 0x140ee5233: sub rdi, r15
    rdi = t123;

    // 0x140ee5236: sub rdi, rsi
    rdi = v8722;

    // 0x140ee5247: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t124;

    // 0x140ee524f: and rdx, 0xffffffffffffff00
    rdx = t125;

    // 0x140ee5256: or r10, rdx
    r10 = t126;

    // 0x140ee525d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7426;

    // 0x140ee5264: or rdx, r8
    rdx = v8746;

    // 0x140ee5271: xor r8, r10
    r8 = v8780;

    // 0x140ee5278: mov rcx, r8
    rcx = v8789;

    // 0x140ee527f: mov rbx, r8
    rbx = v8789;

    // 0x140ee52a2: mov rcx, rbx
    rcx = v8829;

    // 0x140ee52a5: sub rcx, r15
    rcx = t127;

    // 0x140ee52a8: sub rcx, rsi
    rcx = v8855;

    // 0x140ee52ab: sub rcx, rdi
    rcx = v8863;

    // 0x140ee52b8: add r8, rcx
    r8 = t128;

    // 0x140ee52bb: add r15, qword ptr [rbp - 0xd0]
    r15 = t129;

    // 0x140ee52c2: add r15, rsi
    r15 = v8889;

    // 0x140ee52c5: add r15, rdi
    r15 = v8897;

    // 0x140ee52c8: mov r11, qword ptr [rbp - 0x10]
    r11 = v7659;

    // 0x140ee52e1: add r15, rcx
    r15 = t130;

    // 0x140ee52e4: add r15, r8
    r15 = v8939;

    // 0x140ee52f5: mov r15, qword ptr [rbp - 0x48]
    r15 = v2846;

    // 0x140ee5300: mov r9, qword ptr [rbp - 0x90]
    r9 = v2805;

    // 0x140ee5307: sub r9, rcx
    r9 = t131;

    // 0x140ee5314: add r9, rsi
    r9 = t132;

    // 0x140ee5317: mov r14, qword ptr [rbp - 0xa8]
    r14 = v8503;

    // 0x140ee531e: mov rdi, r14
    rdi = v9005;

    // 0x140ee5321: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8360;

    // 0x140ee5325: or rdi, rbx
    rdi = v9009;

    // 0x140ee533f: add rcx, rdi
    rcx = v8977;

    // 0x140ee5348: sub r9, rdi
    r9 = v8997;

    // 0x140ee534b: mov rsi, r12
    rsi = v8667;

    // 0x140ee5352: or r10, r13
    r10 = v8720;

    // 0x140ee5355: sub r9, rsi
    r9 = v9063;

    // 0x140ee535c: sub r8, rsi
    r8 = v9055;

    // 0x140ee535f: add rsi, rcx
    rsi = v9039;

    // 0x140ee5362: sub r8, r9
    r8 = v9096;

    // 0x140ee5365: add rsi, r9
    rsi = v9104;

    // 0x140ee5379: add rcx, r8
    rcx = v9130;

    // 0x140ee538d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8753;

    // 0x140ee5391: imul rsi, rcx
    rsi = t133;

    // 0x140ee5395: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2818;

    // 0x140ee539c: sub rsi, rdi
    rsi = t134;

    // 0x140ee53a3: imul rax, rdi
    rax = t135;

    // 0x140ee53a7: sub rax, rsi
    rax = v9183;

    // 0x140ee53ae: add rax, rsi
    rax = v9179;

    // 0x140ee53b1: imul rdx, rcx
    rdx = t136;

    // 0x140ee53b5: lea rcx, [rax + rdi]
    rcx = v9169;

    // 0x140ee53bc: mov rsi, rax
    rsi = v9213;

    // 0x140ee53bf: sub rsi, rdi
    rsi = t137;

    // 0x140ee53c2: mov r8, qword ptr [rbp - 0x38]
    r8 = v8639;

    // 0x140ee53c6: add r8, rsi
    r8 = t138;

    // 0x140ee53c9: add rdx, rsi
    rdx = t139;

    // 0x140ee53cc: mov rsi, r12
    rsi = v8667;

    // 0x140ee53d3: sub rax, rsi
    rax = v9213;

    // 0x140ee53da: sub rdx, rsi
    rdx = v9241;

    // 0x140ee53dd: add rsi, rax
    rsi = v9263;

    // 0x140ee53e0: sub rdx, rax
    rdx = v9267;

    // 0x140ee53e3: add rcx, rsi
    rcx = v9211;

    // 0x140ee53e6: mov rax, r8
    rax = v9233;

    // 0x140ee53e9: sub rax, rsi
    rax = v9299;

    // 0x140ee53ec: mov r10, qword ptr [rbp - 0x40]
    r10 = v8847;

    // 0x140ee53f4: add rcx, rdx
    rcx = v9291;

    // 0x140ee53f7: sub rax, rdx
    rax = v9301;

    // 0x140ee53fe: add rax, rcx
    rax = v9315;

    // 0x140ee540f: imul rcx, rdi
    rcx = t140;

    // 0x140ee5413: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3001;

    // 0x140ee541a: sub rcx, rsi
    rcx = t141;

    // 0x140ee542b: imul r8, rsi
    r8 = t142;

    // 0x140ee542f: sub r8, rcx
    r8 = v9376;

    // 0x140ee5436: lea rax, [rcx + rsi]
    rax = v9360;

    // 0x140ee543a: add rax, r8
    rax = v9392;

    // 0x140ee543d: add r8, rcx
    r8 = v9370;

    // 0x140ee544a: imul rcx, rdi
    rcx = t143;

    // 0x140ee545f: lea rdx, [r8 + rsi]
    rdx = v9360;

    // 0x140ee5463: mov r15, rdi
    r15 = v9418;

    // 0x140ee5466: sub r15, rdx
    r15 = t144;

    // 0x140ee5469: sub rcx, rdx
    rcx = t145;

    // 0x140ee5476: imul rdx, rsi
    rdx = t146;

    // 0x140ee547a: sub rdx, r8
    rdx = v9458;

    // 0x140ee5487: add r15, rsi
    r15 = t147;

    // 0x140ee548a: mov rsi, r12
    rsi = v8667;

    // 0x140ee5491: add rax, rsi
    rax = v9394;

    // 0x140ee5494: sub rcx, rsi
    rcx = v9448;

    // 0x140ee5497: sub rdx, rsi
    rdx = v9462;

    // 0x140ee549a: sub r15, rsi
    r15 = v9472;

    // 0x140ee54a5: add rax, rcx
    rax = v9486;

    // 0x140ee54a8: sub rdx, rcx
    rdx = v9502;

    // 0x140ee54ab: sub r15, rcx
    r15 = v9510;

    // 0x140ee54b2: add rax, rdx
    rax = v9533;

    // 0x140ee54b5: sub r15, rdx
    r15 = v9549;

    // 0x140ee54bc: add r15, rax
    r15 = v9561;

    // 0x140ee54c9: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5790;

    // 0x140ee54d4: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3014;

    // 0x140ee54db: sub rax, rdi
    rax = v9593;

    // 0x140ee54e2: mov r9, rbx
    r9 = v9009;

    // 0x140ee54f3: sub r8, rax
    r8 = v9615;

    // 0x140ee54fe: add rdx, r8
    rdx = v9627;

    // 0x140ee5501: add r8, rax
    r8 = v9607;

    // 0x140ee5524: sub rax, rsi
    rax = v9651;

    // 0x140ee5527: sub rcx, rsi
    rcx = v9657;

    // 0x140ee5546: sub rsi, r8
    rsi = v9681;

    // 0x140ee5549: sub rbx, r8
    rbx = v9687;

    // 0x140ee5550: add rdx, rax
    rdx = v9707;

    // 0x140ee5553: sub rcx, rax
    rcx = v9671;

    // 0x140ee5556: sub rsi, rax
    rsi = v9691;

    // 0x140ee5559: sub rbx, rax
    rbx = v9699;

    // 0x140ee5560: add rdx, rcx
    rdx = v9743;

    // 0x140ee5563: sub rsi, rcx
    rsi = v9727;

    // 0x140ee5566: sub rbx, rcx
    rbx = v9735;

    // 0x140ee556d: add rdx, rsi
    rdx = v9771;

    // 0x140ee5570: sub rbx, rsi
    rbx = v9763;

    // 0x140ee5577: mov r13, r11
    r13 = v8915;

    // 0x140ee557e: add rbx, rdx
    rbx = v9775;

    // 0x140ee5581: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5421;

    // 0x140ee5587: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5450;

    // 0x140ee5595: mov rdi, rcx
    rdi = v9820;

    // 0x140ee55b5: mov r8, rsi
    r8 = v9891;

    // 0x140ee55bb: mov rsi, rcx
    rsi = v9911;

    // 0x140ee55e5: mov rdi, rcx
    rdi = v9968;

    // 0x140ee55ec: or rdx, rdi
    rdx = v9978;

    // 0x140ee5607: btr rdx, 0x3f
    rdx = v9994;

    // 0x140ee560c: or rdx, rax
    rdx = v10044;

    // 0x140ee561d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3027;

    // 0x140ee5624: sub rcx, rdi
    rcx = v10055;

    // 0x140ee5639: sub rax, rcx
    rax = v10075;

    // 0x140ee563c: mov r11, r14
    r11 = v9005;

    // 0x140ee5647: add rsi, rax
    rsi = v10089;

    // 0x140ee564a: add rax, rcx
    rax = v10069;

    // 0x140ee566d: sub r14, rdx
    r14 = v10113;

    // 0x140ee5670: sub rcx, rdx
    rcx = v10119;

    // 0x140ee568f: sub rdx, rax
    rdx = v10143;

    // 0x140ee5692: sub r9, rax
    r9 = v10149;

    // 0x140ee569d: add rsi, r14
    rsi = v10180;

    // 0x140ee56a0: sub rcx, r14
    rcx = v10133;

    // 0x140ee56a3: sub rdx, r14
    rdx = v10153;

    // 0x140ee56a6: sub r9, r14
    r9 = v10161;

    // 0x140ee56a9: mov r8, qword ptr [rbp - 0x28]
    r8 = v8720;

    // 0x140ee56b1: add rsi, rcx
    rsi = v10218;

    // 0x140ee56b4: sub rdx, rcx
    rdx = v10200;

    // 0x140ee56b7: sub r9, rcx
    r9 = v10208;

    // 0x140ee56be: add rsi, rdx
    rsi = v10246;

    // 0x140ee56c1: sub r9, rdx
    r9 = v10238;

    // 0x140ee56c8: add r9, rsi
    r9 = v10250;

    // 0x140ee56cb: mov rax, qword ptr [rbp - 0x48]
    rax = v2846;

    // 0x140ee56de: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5986;

    // 0x140ee56e9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3040;

    // 0x140ee56f0: add rdx, rsi
    rdx = v10293;

    // 0x140ee56f9: or rcx, r11
    rcx = v10309;

    // 0x140ee56fc: imul rcx, rdx
    rcx = v10299;

    // 0x140ee570a: mov rax, rdi
    rax = v10291;

    // 0x140ee5728: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3721;

    // 0x140ee5741: add rcx, rsi
    rcx = v10357;

    // 0x140ee5744: add r14, rsi
    r14 = v10357;

    // 0x140ee5747: add rdx, rsi
    rdx = v10357;

    // 0x140ee574e: add rax, r13
    rax = v10401;

    // 0x140ee5751: sub rcx, r13
    rcx = v10377;

    // 0x140ee5754: sub r14, r13
    r14 = v10385;

    // 0x140ee5757: sub rdx, r13
    rdx = v10393;

    // 0x140ee575e: add rax, rcx
    rax = v10437;

    // 0x140ee5761: sub r14, rcx
    r14 = v10421;

    // 0x140ee5764: sub rdx, rcx
    rdx = v10429;

    // 0x140ee576b: add rax, r14
    rax = v10465;

    // 0x140ee576e: sub rdx, r14
    rdx = v10457;

    // 0x140ee5776: add rdx, rax
    rdx = v10469;

    // 0x140ee5779: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2988;

    // 0x140ee5780: mov eax, r10d
    rax = t148;

    // 0x140ee5783: and eax, 0x57663d0
    rax = t149;

    // 0x140ee5788: add eax, eax
    rax = t150;

    // 0x140ee578f: lea r8d, [r10 + rsi]
    r8 = t151;

    // 0x140ee5798: and r8d, edi
    r8 = t152;

    // 0x140ee579b: neg eax
    rax = t153;

    // 0x140ee579d: lea r11d, [r10 + rax]
    r11 = t154;

    // 0x140ee57a1: add r11d, 0x257663d0
    r11 = t155;

    // 0x140ee57a8: and r11d, edi
    r11 = t156;

    // 0x140ee57ab: mov rax, r10
    rax = v10497;

    // 0x140ee57ae: shr rax, 0x1e
    rax = t157;

    // 0x140ee57b2: mov r13, r10
    r13 = v10497;

    // 0x140ee57b5: shr r13, 0x1d
    r13 = t158;

    // 0x140ee57b9: and r13d, 0x207b1ed9
    r13 = t159;

    // 0x140ee57c5: setb cl
    rcx = t160;

    // 0x140ee57ce: seta r14b
    r14 = t161;

    // 0x140ee57d2: add eax, ecx
    rax = t162;

    // 0x140ee57da: lea r8d, [rax + r12]
    r8 = t163;

    // 0x140ee57de: mov esi, r8d
    rsi = t163;

    // 0x140ee57e1: and esi, edi
    rsi = t164;

    // 0x140ee57e3: sub r8d, r13d
    r8 = t165;

    // 0x140ee57e6: sub r8d, r14d
    r8 = t166;

    // 0x140ee57e9: and edi, r8d
    rdi = t167;

    // 0x140ee57ec: shl r8, 0x1e
    r8 = t168;

    // 0x140ee57f0: or r11, r8
    r11 = t169;

    // 0x140ee57f3: mov r8, r10
    r8 = v10497;

    // 0x140ee57f6: shr r8, 0x3c
    r8 = t170;

    // 0x140ee57fa: shr r10, 0x3b
    r10 = t171;

    // 0x140ee57fe: and r10b, 5
    r10 = t172;

    // 0x140ee5807: sete al
    rax = t173;

    // 0x140ee580a: and cl, al
    rcx = t174;

    // 0x140ee580f: setb al
    rax = t175;

    // 0x140ee5812: or al, cl
    rax = t176;

    // 0x140ee5816: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x140ee581d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8947;

    // 0x140ee5824: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9142;

    // 0x140ee582f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9335;

    // 0x140ee5853: seta cl
    rcx = t177;

    // 0x140ee5856: add r13d, r14d
    r13 = t178;

    // 0x140ee5859: neg r13d
    r13 = t179;

    // 0x140ee5863: sete dl
    rdx = t180;

    // 0x140ee5866: and r14b, dl
    r14 = t181;

    // 0x140ee5869: or r14b, cl
    r14 = t182;

    // 0x140ee586c: add r14b, r10b
    r14 = t183;

    // 0x140ee586f: add al, r8b
    rax = t184;

    // 0x140ee5872: sub al, r14b
    rax = t185;

    // 0x140ee587f: and r10, r11
    r10 = t186;

    // 0x140ee5882: add al, 0xa
    rax = t187;

    // 0x140ee5884: movzx eax, al
    rax = t188;

    // 0x140ee5887: shl rax, 0x3c
    rax = t189;

    // 0x140ee588b: or r10, rax
    r10 = t190;

    // 0x140ee58a7: add rbx, qword ptr [rbp - 0xe8]
    rbx = t191;

    // 0x140ee58ae: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8503;

    // 0x140ee58b9: mov rax, qword ptr [rbp - 0xe0]
    rax = v8586;

    // 0x140ee58c0: sub rax, rbx
    rax = v10960;

    // 0x140ee58da: imul rsi, qword ptr [rbp - 0x60]
    rsi = t192;

    // 0x140ee58e9: lea rax, [rsi + r9]
    rax = t193;

    // 0x140ee58f6: sub rsi, rax
    rsi = v10982;

    // 0x140ee5903: add r15, rsi
    r15 = t194;

    // 0x140ee590a: mov r13, qword ptr [rbp - 0x78]
    r13 = v2973;

    // 0x140ee590e: sub r13, r10
    r13 = t195;

    // 0x140ee5911: mov r12, qword ptr [rbp - 0x70]
    r12 = v9011;

    // 0x140ee5919: add r10, r12
    r10 = v10931;

    // 0x140ee591c: sub rdx, r10
    rdx = t196;

    // 0x140ee591f: mov rax, qword ptr [rbp - 0x50]
    rax = v8667;

    // 0x140ee5927: sub rsi, r15
    rsi = v11005;

    // 0x140ee5934: lea r14, [rsi + rcx]
    r14 = t197;

    // 0x140ee5940: mov r8, qword ptr [rbp - 0x18]
    r8 = v9418;

    // 0x140ee5944: sub r8, r10
    r8 = t198;

    // 0x140ee5947: sub r8, rax
    r8 = v11087;

    // 0x140ee5954: add r8, rcx
    r8 = t199;

    // 0x140ee5957: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8720;

    // 0x140ee5963: add rax, r12
    rax = v11039;

    // 0x140ee5966: sub r13, rax
    r13 = v11029;

    // 0x140ee5969: mov rax, r13
    rax = v11129;

    // 0x140ee596c: sub rax, r8
    rax = v11137;

    // 0x140ee596f: add r10, rcx
    r10 = v11043;

    // 0x140ee5972: sub rdx, rcx
    rdx = v11051;

    // 0x140ee5975: mov r8, qword ptr [rbp - 0x40]
    r8 = v8847;

    // 0x140ee597d: add r10, rax
    r10 = v11147;

    // 0x140ee5980: sub rdx, rax
    rdx = v11155;

    // 0x140ee5983: mov r13, qword ptr [rbp - 0x10]
    r13 = v8915;

    // 0x140ee598b: add rdx, r10
    rdx = v11169;

    // 0x140ee598e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x140ee599d: add r11, rbx
    r11 = v10956;

    // 0x140ee59aa: sub rax, r11
    rax = v11220;

    // 0x140ee59b1: mov rcx, rdi
    rcx = v11113;

    // 0x140ee59b4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8829;

    // 0x140ee59bb: sub rdi, r11
    rdi = v11236;

    // 0x140ee59c2: sub rdi, rax
    rdi = v11238;

    // 0x140ee59c5: mov rax, rdx
    rax = v11246;

    // 0x140ee59cf: sub rdi, rax
    rdi = v11248;

    // 0x140ee59d2: mov r10, rdi
    r10 = v11270;

    // 0x140ee59e2: add rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x140ee59e9: add rdx, rax
    rdx = v11290;

    // 0x140ee59fd: add rax, rdi
    rax = v11308;

    // 0x140ee5a12: imul rax, qword ptr [rbp - 0x60]
    rax = t200;

    // 0x140ee5a17: sub rsi, r14
    rsi = v11065;

    // 0x140ee5a24: add rdx, rsi
    rdx = t201;

    // 0x140ee5a27: add rdx, 0x10414
    rdx = t202;

    // 0x140ee5a32: sub rsi, rdx
    rsi = v11345;

    // 0x140ee5a35: add r9, rsi
    r9 = t203;

    // 0x140ee5a3c: sub rsi, r9
    rsi = v11375;

    // 0x140ee5a49: add rsi, rcx
    rsi = t204;

    // 0x140ee5a50: add rax, qword ptr [rbp - 0x120]
    rax = t205;

    // 0x140ee5a57: add rax, qword ptr [rbp - 0x48]
    rax = v11417;

    // 0x140ee5a5b: add rax, r15
    rax = v11425;

    // 0x140ee5a5e: add rax, r14
    rax = v11433;

    // 0x140ee5a61: add rax, rdx
    rax = v11441;

    // 0x140ee5a64: add rax, r9
    rax = v11449;

    // 0x140ee5a67: add rax, rsi
    rax = v11457;

    // 0x140ee5a6a: add rax, qword ptr [rbp - 0x20]
    rax = t206;

    // 0x140ee5a78: add rcx, rax
    rcx = t207;

    // 0x140ee5a82: pop rbp
    rbp = v2057;

    // 0x1403ca626: mov rsp, r12
    rsp = v11199;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10766;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10779;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9581;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9808;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10270;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10489;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11191;

    // 0x14038d2f8: pop rax
    rax = v11549;

    // 0x14038d313: pop rax
    rax = v11817;

    // 0x14038d3d5: pop rbx
    rbx = v11567;

    // 0x14038d3d6: pop rax
    rax = v11864;

    // 0x1401ffbe7: mov rax, qword ptr [r12 + 0xb8]
    rax = v11926;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12242;

    // 0x14038efcd: mov rsp, r12
    rsp = v12209;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;
    zmm0 = t211;
    zmm0 = t212;
    zmm0 = t213;
    zmm0 = t214;
    zmm0 = t215;
    zmm0 = t216;

    // 0x14038f004: mov r12, rsp
    r12 = v12282;

    // 0x141dbc31b: mov rbp, rsp
    rbp = v13275;

    // 0x141dbc323: mov r10, qword ptr [r12 + 0x48]
    r10 = v11529;

    // 0x141dbc328: mov rdi, qword ptr [r12 + 0x80]
    rdi = v11537;

    // 0x141dbc349: mov r8, qword ptr [r12 + 0xf8]
    r8 = v11553;

    // 0x141dbc351: mov r9, qword ptr [r12 + 0x148]
    r9 = v11939;

    // 0x141dbc359: mov r11, qword ptr [r12 + 0x150]
    r11 = v11569;

    // 0x141dbc361: mov rsi, qword ptr [r12 + 0x168]
    rsi = v11573;

    // 0x141dbc3a3: sete r14b
    r14 = t217;

    // 0x141dbc3ab: mov r15, r9
    r15 = v13421;

    // 0x141dbc3ae: cmove r15, rdi
    r15 = v13434;

    // 0x141dbc3b2: cmove r8, rsi
    r8 = v13319;

    // 0x141dbc3c9: cmovne rbx, rdi
    rbx = v13434;

    // 0x141dbc3cd: cmovne r9, r10
    r9 = v13303;

    // 0x141dbc3e5: mov r15, rsi
    r15 = v13319;

    // 0x141dbc3e8: xor r15, r10
    r15 = t218;

    // 0x141dbc40c: cmovne r14, rbx
    r14 = v13527;

    // 0x141dbc410: cmovne r15, rcx
    r15 = v13301;

    // 0x141dbc450: cmove rax, rdi
    rax = v13512;

    // 0x141dbc458: pop rbp
    rbp = v11559;

    // 0x142a19aae: mov rbp, rsp
    rbp = v13647;

    // 0x142a19ab2: mov rcx, qword ptr [r12]
    rcx = v13531;

    // 0x142a19ab6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x142a19ac6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x142a19ace: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x142a19ad6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t219;

    // 0x142a19af1: mov r11, r8
    r11 = v13692;

    // 0x142a19af4: cmove r11, r10
    r11 = v13709;

    // 0x142a19afb: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v13440;

    // 0x142a19b17: cmovne r9, r10
    r9 = v13709;

    // 0x142a19b1b: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v13470;

    // 0x142a19b42: cmovne rsi, r10
    rsi = v13709;

    // 0x142a19b49: cmovne rdx, rcx
    rdx = v13673;

    // 0x142a19b5e: cmove rax, r11
    rax = v13776;

    // 0x142a19b66: pop rbp
    rbp = v13642;

    // 0x1401dd1be: mov rbp, rsp
    rbp = v13854;

    // 0x1401dd1c2: mov rcx, qword ptr [r12]
    rcx = v13804;

    // 0x1401dd1c6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x1401dd1d6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x1401dd1de: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x1401dd1e6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t220;

    // 0x1401dd201: mov r11, r8
    r11 = v13899;

    // 0x1401dd204: cmove r11, r10
    r11 = v13916;

    // 0x1401dd20b: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v13717;

    // 0x1401dd227: cmovne r9, r10
    r9 = v13916;

    // 0x1401dd22b: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v13753;

    // 0x1401dd252: cmovne rsi, r10
    rsi = v13916;

    // 0x1401dd259: cmovne rdx, rcx
    rdx = v13880;

    // 0x1401dd26e: cmove rax, r11
    rax = v13983;

    // 0x1401dd276: pop rbp
    rbp = v13849;

    // 0x1417f5b5a: mov rbp, rsp
    rbp = v14061;

    // 0x1417f5b5e: mov rcx, qword ptr [r12]
    rcx = v14011;

    // 0x1417f5b62: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x1417f5b72: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x1417f5b7a: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x1417f5b82: xor rdx, qword ptr [r12 + 0x80]
    rdx = t221;

    // 0x1417f5b9d: mov r11, r8
    r11 = v14106;

    // 0x1417f5ba0: cmove r11, r10
    r11 = v14123;

    // 0x1417f5ba7: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v13924;

    // 0x1417f5bc3: cmovne r9, r10
    r9 = v14123;

    // 0x1417f5bc7: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v13960;

    // 0x1417f5bee: cmovne rsi, r10
    rsi = v14123;

    // 0x1417f5bf5: cmovne rdx, rcx
    rdx = v14087;

    // 0x1417f5c0a: cmove rax, r11
    rax = v14190;

    // 0x1417f5c12: pop rbp
    rbp = v14056;

    // 0x141ed6c7e: mov rbp, rsp
    rbp = v14268;

    // 0x141ed6c82: mov rcx, qword ptr [r12]
    rcx = v14218;

    // 0x141ed6c86: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x141ed6c96: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x141ed6c9e: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x141ed6ca6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t222;

    // 0x141ed6cc1: mov r11, r8
    r11 = v14313;

    // 0x141ed6cc4: cmove r11, r10
    r11 = v14330;

    // 0x141ed6ccb: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v14131;

    // 0x141ed6ce7: cmovne r9, r10
    r9 = v14330;

    // 0x141ed6ceb: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v14167;

    // 0x141ed6d12: cmovne rsi, r10
    rsi = v14330;

    // 0x141ed6d19: cmovne rdx, rcx
    rdx = v14294;

    // 0x141ed6d2e: cmove rax, r11
    rax = v14397;

    // 0x141ed6d36: pop rbp
    rbp = v14263;

    // 0x1417864ba: mov rbp, rsp
    rbp = v14475;

    // 0x1417864be: mov rcx, qword ptr [r12]
    rcx = v14425;

    // 0x1417864c2: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x1417864d2: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x1417864da: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x1417864e2: xor rdx, qword ptr [r12 + 0x80]
    rdx = t223;

    // 0x1417864fd: mov r11, r8
    r11 = v14520;

    // 0x141786500: cmove r11, r10
    r11 = v14537;

    // 0x141786507: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v14338;

    // 0x141786523: cmovne r9, r10
    r9 = v14537;

    // 0x141786527: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v14374;

    // 0x14178654e: cmovne rsi, r10
    rsi = v14537;

    // 0x141786555: cmovne rdx, rcx
    rdx = v14501;

    // 0x14178656a: cmove rax, r11
    rax = v14604;

    // 0x141786572: pop rbp
    rbp = v14470;

    // 0x1429ed1b8: mov rbp, rsp
    rbp = v14682;

    // 0x1429ed1bc: mov rcx, qword ptr [r12]
    rcx = v14632;

    // 0x1429ed1c0: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x1429ed1d0: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x1429ed1d8: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x1429ed1e0: xor rdx, qword ptr [r12 + 0x80]
    rdx = t224;

    // 0x1429ed1fb: mov r11, r8
    r11 = v14727;

    // 0x1429ed1fe: cmove r11, r10
    r11 = v14744;

    // 0x1429ed205: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v14545;

    // 0x1429ed221: cmovne r9, r10
    r9 = v14744;

    // 0x1429ed225: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v14581;

    // 0x1429ed24c: cmovne rsi, r10
    rsi = v14744;

    // 0x1429ed253: cmovne rdx, rcx
    rdx = v14708;

    // 0x1429ed268: cmove rax, r11
    rax = v14811;

    // 0x1429ed270: pop rbp
    rbp = v14677;

    // 0x142b49f3e: mov rbp, rsp
    rbp = v14889;

    // 0x142b49f42: mov rcx, qword ptr [r12]
    rcx = v14839;

    // 0x142b49f46: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x142b49f56: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x142b49f5e: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x142b49f66: xor rdx, qword ptr [r12 + 0x80]
    rdx = t225;

    // 0x142b49f8a: mov r11, r8
    r11 = v14934;

    // 0x142b49f8d: cmove r11, r10
    r11 = v14951;

    // 0x142b49f94: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v14752;

    // 0x142b49fb0: cmovne r9, r10
    r9 = v14951;

    // 0x142b49fb4: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v14788;

    // 0x142b49fdb: cmovne rsi, r10
    rsi = v14951;

    // 0x142b49fe2: cmovne rdx, rcx
    rdx = v14915;

    // 0x142b49ff7: cmove rax, r11
    rax = v15018;

    // 0x142b49fff: pop rbp
    rbp = v14884;

    // 0x140236ec4: mov rbp, rsp
    rbp = v15096;

    // 0x140236ec8: mov rcx, qword ptr [r12]
    rcx = v15046;

    // 0x140236ecc: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x140236edc: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x140236ee4: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x140236eec: xor rdx, qword ptr [r12 + 0x80]
    rdx = t226;

    // 0x140236f10: mov r11, r8
    r11 = v15141;

    // 0x140236f13: cmove r11, r10
    r11 = v15158;

    // 0x140236f1a: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v14959;

    // 0x140236f36: cmovne r9, r10
    r9 = v15158;

    // 0x140236f3a: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v14995;

    // 0x140236f61: cmovne rsi, r10
    rsi = v15158;

    // 0x140236f68: cmovne rdx, rcx
    rdx = v15122;

    // 0x140236f7d: cmove rax, r11
    rax = v15225;

    // 0x140236f85: pop rbp
    rbp = v15091;

    // 0x1429a779e: mov rbp, rsp
    rbp = v15303;

    // 0x1429a77a2: mov rcx, qword ptr [r12]
    rcx = v15253;

    // 0x1429a77a6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x1429a77b6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x1429a77be: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x1429a77c6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t227;

    // 0x1429a77ea: mov r11, r8
    r11 = v15348;

    // 0x1429a77ed: cmove r11, r10
    r11 = v15365;

    // 0x1429a77f4: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15166;

    // 0x1429a7810: cmovne r9, r10
    r9 = v15365;

    // 0x1429a7814: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15202;

    // 0x1429a783b: cmovne rsi, r10
    rsi = v15365;

    // 0x1429a7842: cmovne rdx, rcx
    rdx = v15329;

    // 0x1429a7857: cmove rax, r11
    rax = v15432;

    // 0x1429a785f: pop rbp
    rbp = v15298;

    // 0x141077536: mov rbp, rsp
    rbp = v15510;

    // 0x14107753a: mov rcx, qword ptr [r12]
    rcx = v15460;

    // 0x14107753e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x14107754e: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x141077556: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x14107755e: xor rdx, qword ptr [r12 + 0x80]
    rdx = t228;

    // 0x141077582: mov r11, r8
    r11 = v15555;

    // 0x141077585: cmove r11, r10
    r11 = v15572;

    // 0x14107758c: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15373;

    // 0x1410775a8: cmovne r9, r10
    r9 = v15572;

    // 0x1410775ac: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15409;

    // 0x1410775d3: cmovne rsi, r10
    rsi = v15572;

    // 0x1410775da: cmovne rdx, rcx
    rdx = v15536;

    // 0x1410775ef: cmove rax, r11
    rax = v15639;

    // 0x1410775f7: pop rbp
    rbp = v15505;

    // 0x14018e73d: mov rbp, rsp
    rbp = v15717;

    // 0x14018e741: mov rcx, qword ptr [r12]
    rcx = v15667;

    // 0x14018e745: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x14018e755: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x14018e75d: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x14018e765: xor rdx, qword ptr [r12 + 0x80]
    rdx = t229;

    // 0x14018e789: mov r11, r8
    r11 = v15762;

    // 0x14018e78c: cmove r11, r10
    r11 = v15779;

    // 0x14018e793: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15580;

    // 0x14018e7af: cmovne r9, r10
    r9 = v15779;

    // 0x14018e7b3: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15616;

    // 0x14018e7da: cmovne rsi, r10
    rsi = v15779;

    // 0x14018e7e1: cmovne rdx, rcx
    rdx = v15743;

    // 0x14018e7f6: cmove rax, r11
    rax = v15846;

    // 0x14018e7fe: pop rbp
    rbp = v15712;

    // 0x14014e38e: mov rbp, rsp
    rbp = v15924;

    // 0x14014e392: mov rcx, qword ptr [r12]
    rcx = v15874;

    // 0x14014e396: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x14014e3a6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x14014e3ae: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x14014e3b6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t230;

    // 0x14014e3da: mov r11, r8
    r11 = v15969;

    // 0x14014e3dd: cmove r11, r10
    r11 = v15986;

    // 0x14014e3e4: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15787;

    // 0x14014e400: cmovne r9, r10
    r9 = v15986;

    // 0x14014e404: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15823;

    // 0x14014e42b: cmovne rsi, r10
    rsi = v15986;

    // 0x14014e432: cmovne rdx, rcx
    rdx = v15950;

    // 0x14014e447: cmove rax, r11
    rax = v16053;

    // 0x14014e44f: pop rbp
    rbp = v15919;

    // 0x14011357c: mov rbp, rsp
    rbp = v16131;

    // 0x140113580: mov rcx, qword ptr [r12]
    rcx = v16081;

    // 0x140113584: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x140113594: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x14011359c: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x1401135a4: xor rdx, qword ptr [r12 + 0x80]
    rdx = t231;

    // 0x1401135c8: mov r11, r8
    r11 = v16176;

    // 0x1401135cb: cmove r11, r10
    r11 = v16193;

    // 0x1401135d2: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15994;

    // 0x1401135ee: cmovne r9, r10
    r9 = v16193;

    // 0x1401135f2: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16030;

    // 0x140113619: cmovne rsi, r10
    rsi = v16193;

    // 0x140113620: cmovne rdx, rcx
    rdx = v16157;

    // 0x140113635: cmove rax, r11
    rax = v16260;

    // 0x14011363d: pop rbp
    rbp = v16126;

    // 0x14013f4ec: mov rbp, rsp
    rbp = v16338;

    // 0x14013f4f0: mov rcx, qword ptr [r12]
    rcx = v16288;

    // 0x14013f4f4: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x14013f504: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x14013f50c: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x14013f514: xor rdx, qword ptr [r12 + 0x80]
    rdx = t232;

    // 0x14013f538: mov r11, r8
    r11 = v16383;

    // 0x14013f53b: cmove r11, r10
    r11 = v16400;

    // 0x14013f542: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16201;

    // 0x14013f55e: cmovne r9, r10
    r9 = v16400;

    // 0x14013f562: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16237;

    // 0x14013f589: cmovne rsi, r10
    rsi = v16400;

    // 0x14013f590: cmovne rdx, rcx
    rdx = v16364;

    // 0x14013f5a5: cmove rax, r11
    rax = v16467;

    // 0x14013f5ad: pop rbp
    rbp = v16333;

    // 0x142543a1e: mov rbp, rsp
    rbp = v16545;

    // 0x142543a22: mov rcx, qword ptr [r12]
    rcx = v16495;

    // 0x142543a26: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x142543a36: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x142543a3e: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x142543a46: xor rdx, qword ptr [r12 + 0x80]
    rdx = t233;

    // 0x142543a6a: mov r11, r8
    r11 = v16590;

    // 0x142543a6d: cmove r11, r10
    r11 = v16607;

    // 0x142543a74: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16408;

    // 0x142543a90: cmovne r9, r10
    r9 = v16607;

    // 0x142543a94: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16444;

    // 0x142543abb: cmovne rsi, r10
    rsi = v16607;

    // 0x142543ac2: cmovne rdx, rcx
    rdx = v16571;

    // 0x142543ad7: cmove rax, r11
    rax = v16674;

    // 0x142543adf: pop rbp
    rbp = v16540;

    // 0x142b1ce23: mov rbp, rsp
    rbp = v16752;

    // 0x142b1ce27: mov rcx, qword ptr [r12]
    rcx = v16702;

    // 0x142b1ce2b: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x142b1ce3b: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x142b1ce43: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x142b1ce4b: xor rdx, qword ptr [r12 + 0x80]
    rdx = t234;

    // 0x142b1ce6f: mov r11, r8
    r11 = v16797;

    // 0x142b1ce72: cmove r11, r10
    r11 = v16814;

    // 0x142b1ce79: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16615;

    // 0x142b1ce95: cmovne r9, r10
    r9 = v16814;

    // 0x142b1ce99: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16651;

    // 0x142b1cec0: cmovne rsi, r10
    rsi = v16814;

    // 0x142b1cec7: cmovne rdx, rcx
    rdx = v16778;

    // 0x142b1cedc: cmove rax, r11
    rax = v16881;

    // 0x142b1cee4: pop rbp
    rbp = v16747;

    // 0x141358b94: mov rbp, rsp
    rbp = v16959;

    // 0x141358b98: mov rcx, qword ptr [r12]
    rcx = v16909;

    // 0x141358b9c: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x141358bac: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x141358bb4: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x141358bbc: xor rdx, qword ptr [r12 + 0x80]
    rdx = t235;

    // 0x141358be0: mov r11, r8
    r11 = v17004;

    // 0x141358be3: cmove r11, r10
    r11 = v17021;

    // 0x141358bea: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16822;

    // 0x141358c06: cmovne r9, r10
    r9 = v17021;

    // 0x141358c0a: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16858;

    // 0x141358c31: cmovne rsi, r10
    rsi = v17021;

    // 0x141358c38: cmovne rdx, rcx
    rdx = v16985;

    // 0x141358c4d: cmove rax, r11
    rax = v17088;

    // 0x141358c55: pop rbp
    rbp = v16954;

    // 0x14015a20f: mov rbp, rsp
    rbp = v17166;

    // 0x14015a213: mov rcx, qword ptr [r12]
    rcx = v17116;

    // 0x14015a217: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v13500;

    // 0x14015a227: mov rdx, qword ptr [r12 + 0x148]
    rdx = v13489;

    // 0x14015a22f: mov r9, qword ptr [r12 + 0x150]
    r9 = v13301;

    // 0x14015a237: xor rdx, qword ptr [r12 + 0x80]
    rdx = t236;

    // 0x14015a257: mov r11, r8
    r11 = v17211;

    // 0x14015a25a: cmove r11, r10
    r11 = v17222;

    // 0x14015a278: cmovne r9, r10
    r9 = v17222;

    // 0x14015a27c: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17065;

    // 0x14015a2a3: cmovne rsi, r10
    rsi = v17222;

    // 0x14015a2aa: cmovne rdx, rcx
    rdx = v17192;

    // 0x14015a2bf: cmove rax, r11
    rax = v17293;

    // 0x14015a2c7: pop rbp
    rbp = v17161;

    // 0x140ef9648: mov rcx, qword ptr [r12 + 0x80]
    rcx = v13319;

    // 0x140ef9668: mov rdi, qword ptr [r12 + 0x148]
    rdi = v13489;

    // 0x140ef9670: mov r8, qword ptr [r12 + 0x150]
    r8 = v13301;

    // 0x140ef9678: mov r9, rdi
    r9 = v17379;

    // 0x140ef967b: xor r9, rcx
    r9 = t237;

    // 0x140ef9690: cmove r8, qword ptr [r12 + 0x48]
    r8 = v17270;

    // 0x140ef969b: cmove r9, rcx
    r9 = v17371;

    // 0x140ef969f: cmovne rsi, r10
    rsi = v17377;

    // 0x140ef96a3: cmovne rdx, r10
    rdx = v17375;

    // 0x140ef96b7: cmove r10, rdi
    r10 = v17379;

    // 0x140ef96d5: cmove rdx, rcx
    rdx = v17474;

    // 0x141200e79: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v13500;

    // 0x141200e95: mov rdx, qword ptr [rcx + 0x60]
    rdx = v13315;

    // 0x141200e99: mov rsi, qword ptr [rcx + 0x68]
    rsi = v13317;

    // 0x141200e9d: mov rdi, qword ptr [rcx + 0x70]
    rdi = v13305;

    // 0x141200ea1: mov r8, qword ptr [rcx + 0x78]
    r8 = v13303;

    // 0x141200ea5: mov rcx, qword ptr [rcx + 0x80]
    rcx = v13313;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v17602;

    // 0x14038d534: mov rsp, r12
    rsp = v13256;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t213;
    zmm0 = t212;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t208;

    // 0x14038d56b: mov r12, rsp
    r12 = v18428;

    // 0x1400102ba: mov rax, qword ptr [r12 + 0x190]
    rax = v17515;

    // 0x14047480c: mov rsp, r12
    rsp = v18437;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11523;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v17513;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v17511;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11547;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v11551;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v18456;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11559;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v17507;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v17509;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v18526;

    // 0x14038d0c9: pop rax
    rax = v18783;

    // 0x14038d18b: pop rbx
    rbx = v18544;

    // 0x14038d18c: pop rax
    rax = v18830;

    // 0x14221a547: mov rax, qword ptr [r12]
    rax = v19179;

    // 0x1412c7d0c: mov rbp, rsp
    rbp = v19272;

    // 0x1412c7d0f: sub rsp, 0x170
    rsp = 0x7fff001fecc0;

    // 0x1412c7d16: mov rax, qword ptr [r12]
    rax = v19212;

    // 0x1412c7d21: mov rax, qword ptr [r12 + 8]
    rax = v18494;

    // 0x1412c7d2d: mov rax, qword ptr [r12 + 0x30]
    rax = v18500;

    // 0x1412c7d39: mov r13, qword ptr [r12 + 0xa8]
    r13 = v18817;

    // 0x1412c7d41: mov r14, qword ptr [r12 + 0x198]
    r14 = v19233;

    // 0x1412c7da1: mov rcx, qword ptr [r12 + 0x88]
    rcx = v18514;

    // 0x1412c7db0: imul rdx, rsi
    rdx = v19426;

    // 0x1412c7db4: mov r15, rsi
    r15 = v19393;

    // 0x1412c7dbd: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v18892;

    // 0x1412c7dcc: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v18524;

    // 0x1412c7ddb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v18908;

    // 0x1412c7dea: mov rcx, qword ptr [r12 + 0x108]
    rcx = v18532;

    // 0x1412c7df9: mov rcx, qword ptr [r12 + 0x128]
    rcx = v18538;

    // 0x1412c7e08: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18550;

    // 0x1412c7e21: mov rax, qword ptr [rcx + rax]
    rax = v8586;

    // 0x1412c7e2f: mov rdi, rax
    rdi = v19549;

    // 0x1412c7e39: mov rcx, rdi
    rcx = v19562;

    // 0x1412c7e40: mov rdx, rdi
    rdx = v19562;

    // 0x1412c7e57: mov r9, rax
    r9 = v19549;

    // 0x1412c7e61: mov rcx, r9
    rcx = v19609;

    // 0x1412c7e68: mov rdi, r9
    rdi = v19609;

    // 0x1412c7e8a: mov r8, rax
    r8 = v19549;

    // 0x1412c7e94: mov rcx, r8
    rcx = v19671;

    // 0x1412c7e9b: mov r9, r8
    r9 = v19671;

    // 0x1412c7ee4: mov r10, rdi
    r10 = v19758;

    // 0x1412c7f11: mov rcx, rax
    rcx = v19814;

    // 0x1412c7f18: mov r9, rax
    r9 = v19814;

    // 0x1412c7f4b: mov r10, qword ptr [rbp - 0x18]
    r10 = v19397;

    // 0x1412c7f52: sub rdi, rcx
    rdi = v19895;

    // 0x1412c7f5c: add rsi, rcx
    rsi = v19911;

    // 0x1412c7f5f: imul rdi, r15
    rdi = v19903;

    // 0x1412c7f82: mov rdi, rax
    rdi = v19963;

    // 0x1412c7f8c: mov rcx, rdi
    rcx = v19976;

    // 0x1412c7f93: mov rdx, rdi
    rdx = v19976;

    // 0x1412c7fae: mov rdi, rax
    rdi = v19963;

    // 0x1412c7fb8: mov rcx, rdi
    rcx = v20027;

    // 0x1412c7fbf: mov r9, rdi
    r9 = v20027;

    // 0x1412c7fea: mov rdi, rax
    rdi = v19963;

    // 0x1412c7ff8: mov rcx, rdi
    rcx = v20105;

    // 0x1412c7fff: mov r9, rdi
    r9 = v20105;

    // 0x1412c8053: mov rcx, rax
    rcx = v20205;

    // 0x1412c805a: mov r14, rax
    r14 = v20205;

    // 0x1412c8088: mov rax, qword ptr [rbp - 8]
    rax = v19758;

    // 0x1412c8093: mov r11, rcx
    r11 = v20273;

    // 0x1412c809d: sub rdi, rax
    rdi = v20307;

    // 0x1412c80a3: add rsi, rax
    rsi = v20323;

    // 0x1412c80a6: imul rdi, r15
    rdi = v20315;

    // 0x1412c80c5: mov rdx, rcx
    rdx = v20353;

    // 0x1412c80c8: mov r8, rcx
    r8 = v20353;

    // 0x1412c80d2: mov rcx, rdx
    rcx = v20368;

    // 0x1412c80d9: mov r9, rdx
    r9 = v20368;

    // 0x1412c80ed: mov rdi, r8
    rdi = v20359;

    // 0x1412c80f0: mov rbx, r8
    rbx = v20359;

    // 0x1412c80fa: mov rcx, rdi
    rcx = v20410;

    // 0x1412c8101: mov r8, rdi
    r8 = v20410;

    // 0x1412c811c: mov r14, r9
    r14 = v20446;

    // 0x1412c8136: mov r8, rbx
    r8 = v20401;

    // 0x1412c813d: mov rdx, rbx
    rdx = v20401;

    // 0x1412c8147: mov rcx, rdx
    rcx = v20503;

    // 0x1412c814e: mov rsi, rdx
    rsi = v20503;

    // 0x1412c8155: shr rsi, cl
    rsi = v20518;

    // 0x1412c817d: mov r15, qword ptr [rbp - 0x60]
    r15 = v19335;

    // 0x1412c81af: mov rcx, r8
    rcx = v20627;

    // 0x1412c81b6: mov r9, r8
    r9 = v20627;

    // 0x1412c81f9: mov r13, r11
    r13 = v20294;

    // 0x1412c81fc: or r13, rcx
    r13 = v20698;

    // 0x1412c81ff: mov r11, qword ptr [rbp - 8]
    r11 = v19758;

    // 0x1412c820b: mov r9, qword ptr [rbp - 0x18]
    r9 = v19397;

    // 0x1412c8212: sub rax, rcx
    rax = v20745;

    // 0x1412c8215: mov rdi, qword ptr [rbp - 0x38]
    rdi = v19333;

    // 0x1412c8219: add rcx, r10
    rcx = v20718;

    // 0x1412c821f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v19451;

    // 0x1412c8223: imul rax, rsi
    rax = v20753;

    // 0x1412c8227: mov rbx, qword ptr [rbp - 0x70]
    rbx = v19963;

    // 0x1412c8260: sub rax, rcx
    rax = v20826;

    // 0x1412c8263: add rcx, r8
    rcx = v20812;

    // 0x1412c8269: imul rax, rsi
    rax = v20834;

    // 0x1412c827d: mov r14, r15
    r14 = v20572;

    // 0x1412c829e: mov rbx, r11
    rbx = v20735;

    // 0x1412c82a8: sub rcx, rax
    rcx = v20905;

    // 0x1412c82ab: add rax, r15
    rax = v20889;

    // 0x1412c82b1: imul rcx, rsi
    rcx = v20913;

    // 0x1412c82c3: mov rdx, r11
    rdx = v20941;

    // 0x1412c82cd: mov rcx, rdx
    rcx = v20954;

    // 0x1412c82d4: mov rsi, rdx
    rsi = v20954;

    // 0x1412c82ef: mov r12, r11
    r12 = v20941;

    // 0x1412c82f9: mov rcx, r12
    rcx = v21012;

    // 0x1412c8300: mov rdx, r12
    rdx = v21012;

    // 0x1412c8322: mov r9, r11
    r9 = v20941;

    // 0x1412c8333: mov rcx, r9
    rcx = v21085;

    // 0x1412c833a: mov r12, r9
    r12 = v21085;

    // 0x1412c835b: mov rdi, rsi
    rdi = v21041;

    // 0x1412c837c: mov r12, rbx
    r12 = v20899;

    // 0x1412c83a9: mov rcx, r11
    rcx = v21217;

    // 0x1412c83b0: mov r14, r11
    r14 = v21217;

    // 0x1412c83db: mov rcx, rax
    rcx = v21278;

    // 0x1412c83e2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v19397;

    // 0x1412c83f6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v19333;

    // 0x1412c8400: mov rax, r13
    rax = v20728;

    // 0x1412c8403: or rax, rcx
    rax = v21285;

    // 0x1412c840a: mov rcx, rbx
    rcx = v21308;

    // 0x1412c840d: sub rcx, rax
    rcx = v21349;

    // 0x1412c8410: mov r14, qword ptr [rbp - 0x10]
    r14 = v19451;

    // 0x1412c8414: imul rcx, r14
    rcx = v21351;

    // 0x1412c8418: add rax, r9
    rax = v21328;

    // 0x1412c8425: mov rax, rsi
    rax = v21318;

    // 0x1412c8443: mov rdx, rcx
    rdx = v21412;

    // 0x1412c8446: sub rdx, r10
    rdx = v21420;

    // 0x1412c8449: add r10, rdi
    r10 = v21388;

    // 0x1412c844c: imul rdx, r14
    rdx = v21422;

    // 0x1412c8450: mov r11, qword ptr [rbp - 0x60]
    r11 = v19335;

    // 0x1412c846a: sub rcx, r8
    rcx = v21412;

    // 0x1412c846d: add r8, rdi
    r8 = v21388;

    // 0x1412c8470: mov rdx, r14
    rdx = v21359;

    // 0x1412c8473: imul rcx, r14
    rcx = v21477;

    // 0x1412c848f: mov r14, r11
    r14 = v21442;

    // 0x1412c8495: add rdi, r15
    rdi = v21388;

    // 0x1412c8498: sub rcx, r15
    rcx = v21526;

    // 0x1412c84a8: imul rax, rdx
    rax = v21552;

    // 0x1412c84ba: mov rsi, rax
    rsi = v21564;

    // 0x1412c84bd: mov r11, rax
    r11 = v21564;

    // 0x1412c84c0: xor rsi, rdx
    rsi = v21566;

    // 0x1412c84c7: mov rcx, rsi
    rcx = v21579;

    // 0x1412c84ce: mov rax, rsi
    rax = v21579;

    // 0x1412c84e2: mov r8, r11
    r8 = v21570;

    // 0x1412c84e5: xor r8, rdi
    r8 = v21608;

    // 0x1412c84ec: mov rcx, r8
    rcx = v21619;

    // 0x1412c84f3: mov r15, r8
    r15 = v21619;

    // 0x1412c84fa: shr r15, cl
    r15 = v21634;

    // 0x1412c8525: mov rsi, r11
    rsi = v21570;

    // 0x1412c8528: xor rsi, rax
    rsi = v21686;

    // 0x1412c852f: mov rcx, rsi
    rcx = v21697;

    // 0x1412c8536: mov rdi, rsi
    rdi = v21697;

    // 0x1412c8559: or rcx, rdx
    rcx = v21679;

    // 0x1412c8569: mov rsi, r11
    rsi = v21570;

    // 0x1412c856c: xor rsi, rdx
    rsi = v21769;

    // 0x1412c8573: mov rcx, rsi
    rcx = v21780;

    // 0x1412c857a: mov rdi, rsi
    rdi = v21780;

    // 0x1412c85a7: mov rax, qword ptr [rbp - 0x90]
    rax = v20676;

    // 0x1412c85b5: or rdx, r13
    rdx = v21869;

    // 0x1412c85b8: imul rdx, r12
    rdx = v21184;

    // 0x1412c85bc: imul r12, r13
    r12 = v21184;

    // 0x1412c85ce: sub rbx, r12
    rbx = v21894;

    // 0x1412c85d1: add rdx, r12
    rdx = v21902;

    // 0x1412c85e1: mov rax, qword ptr [rbp - 8]
    rax = v19758;

    // 0x1412c85ff: mov r12, r11
    r12 = v21570;

    // 0x1412c8602: mov r9, r11
    r9 = v21570;

    // 0x1412c8605: xor r9, r8
    r9 = v21959;

    // 0x1412c860c: mov rcx, r9
    rcx = v21972;

    // 0x1412c8613: mov rax, r9
    rax = v21972;

    // 0x1412c8627: mov r14, r12
    r14 = v21961;

    // 0x1412c862a: mov rdi, r12
    rdi = v21961;

    // 0x1412c862d: xor r14, r11
    r14 = v22001;

    // 0x1412c8634: mov rcx, r14
    rcx = v22014;

    // 0x1412c863b: mov r12, r14
    r12 = v22014;

    // 0x1412c866d: mov r12, rdi
    r12 = v22005;

    // 0x1412c8677: mov r11, rdi
    r11 = v22005;

    // 0x1412c867a: xor r11, r8
    r11 = v22081;

    // 0x1412c8681: mov rcx, r11
    rcx = v22105;

    // 0x1412c8688: mov r14, r11
    r14 = v22105;

    // 0x1412c86ad: mov rdi, qword ptr [rbp - 0x10]
    rdi = v19451;

    // 0x1412c86b1: imul rbx, rdi
    rbx = v21914;

    // 0x1412c86b8: or rcx, r9
    rcx = v22074;

    // 0x1412c86c9: mov r11, r12
    r11 = v22083;

    // 0x1412c86cc: xor r11, r9
    r11 = v22194;

    // 0x1412c86d3: mov rcx, r11
    rcx = v22205;

    // 0x1412c86da: mov r14, r11
    r14 = v22205;

    // 0x1412c870d: mov r8, rcx
    r8 = v22279;

    // 0x1412c8714: mov rcx, qword ptr [rbp - 0x38]
    rcx = v19333;

    // 0x1412c8732: imul rsi, r8
    rsi = v21951;

    // 0x1412c8743: mov r12, qword ptr [rbp - 0x60]
    r12 = v19335;

    // 0x1412c875e: imul rdx, rdi
    rdx = v22333;

    // 0x1412c8770: mov rax, qword ptr [rbp - 0x88]
    rax = v20941;

    // 0x1412c877e: mov rcx, rax
    rcx = v22396;

    // 0x1412c8785: mov rsi, rax
    rsi = v22396;

    // 0x1412c8792: mov rdi, rsi
    rdi = v22425;

    // 0x1412c879f: mov rax, qword ptr [rbp - 0x28]
    rax = v20401;

    // 0x1412c87aa: mov rcx, rax
    rcx = v22445;

    // 0x1412c87b1: mov r8, rax
    r8 = v22445;

    // 0x1412c87eb: mov rcx, r8
    rcx = v22507;

    // 0x1412c87ee: sub rcx, rdx
    rcx = v22539;

    // 0x1412c8808: mov rax, qword ptr [rbp - 0xb0]
    rax = v21373;

    // 0x1412c880f: mov r11, rax
    r11 = v22561;

    // 0x1412c8819: mov rcx, r11
    rcx = v22572;

    // 0x1412c8820: mov r8, r11
    r8 = v22572;

    // 0x1412c8834: mov r14, rax
    r14 = v22561;

    // 0x1412c883e: mov rcx, r14
    rcx = v22612;

    // 0x1412c8845: mov rdi, r14
    rdi = v22612;

    // 0x1412c8877: mov r11, rax
    r11 = v22561;

    // 0x1412c8881: mov rcx, r11
    rcx = v22690;

    // 0x1412c8888: mov rbx, r11
    rbx = v22690;

    // 0x1412c88a9: mov r14, qword ptr [rbp - 0x50]
    r14 = v20698;

    // 0x1412c88c3: mov r9, rax
    r9 = v22561;

    // 0x1412c88cd: mov rcx, r9
    rcx = v22779;

    // 0x1412c88d4: mov r11, r9
    r11 = v22779;

    // 0x1412c88ff: mov rbx, rcx
    rbx = v22840;

    // 0x1412c8917: mov rcx, rax
    rcx = v22869;

    // 0x1412c891e: mov r11, rax
    r11 = v22869;

    // 0x1412c8939: add rsi, rdx
    rsi = v22535;

    // 0x1412c893c: mov rcx, r11
    rcx = v22909;

    // 0x1412c893f: sub rcx, rsi
    rcx = v22935;

    // 0x1412c8959: mov r10, qword ptr [rbp - 0xb8]
    r10 = v22005;

    // 0x1412c8960: mov r8, r10
    r8 = v22957;

    // 0x1412c8963: xor r8, rdx
    r8 = v22955;

    // 0x1412c896a: mov rcx, r8
    rcx = v22968;

    // 0x1412c8971: mov r9, r8
    r9 = v22968;

    // 0x1412c8978: shr r9, cl
    r9 = v22983;

    // 0x1412c89a2: mov rax, qword ptr [rbp - 0x68]
    rax = v22507;

    // 0x1412c89ad: add rdi, rsi
    rdi = v22927;

    // 0x1412c89c1: mov rcx, rax
    rcx = v23063;

    // 0x1412c89c4: sub rcx, rdi
    rcx = v23093;

    // 0x1412c89de: mov r12, rax
    r12 = v23115;

    // 0x1412c89e1: add rsi, rdi
    rsi = v23055;

    // 0x1412c89ee: sub rdi, rsi
    rdi = v23136;

    // 0x1412c89f1: mov rax, qword ptr [rbp - 0x20]
    rax = v20273;

    // 0x1412c89f9: mov rcx, r9
    rcx = v23008;

    // 0x1412c89fc: sub rcx, rsi
    rcx = v23152;

    // 0x1412c89ff: sub rcx, rdi
    rcx = v23154;

    // 0x1412c8a19: mov rdx, r10
    rdx = v22957;

    // 0x1412c8a1c: xor r10, r11
    r10 = v23180;

    // 0x1412c8a23: mov rcx, r10
    rcx = v23191;

    // 0x1412c8a2a: mov r8, r10
    r8 = v23191;

    // 0x1412c8a41: mov r14, rdx
    r14 = v23182;

    // 0x1412c8a44: xor r14, rbx
    r14 = v23227;

    // 0x1412c8a4b: mov rcx, r14
    rcx = v23238;

    // 0x1412c8a52: mov r10, r14
    r10 = v23238;

    // 0x1412c8a74: mov rbx, rdx
    rbx = v23182;

    // 0x1412c8a77: xor rbx, r11
    rbx = v23289;

    // 0x1412c8a7e: mov rcx, rbx
    rcx = v23300;

    // 0x1412c8a85: mov r14, rbx
    r14 = v23300;

    // 0x1412c8ac0: mov rbx, rdx
    rbx = v23182;

    // 0x1412c8ac3: xor rbx, r11
    rbx = v23372;

    // 0x1412c8aca: mov rcx, rbx
    rcx = v23383;

    // 0x1412c8ad1: mov r14, rbx
    r14 = v23383;

    // 0x1412c8b0c: mov r14, rax
    r14 = v23484;

    // 0x1412c8b19: mov r11, rdx
    r11 = v23182;

    // 0x1412c8b1c: xor r11, r10
    r11 = v23488;

    // 0x1412c8b1f: imul r11, r10
    r11 = 0xe1c563b0c9dedba9;

    // 0x1412c8b23: mov rcx, r11
    rcx = v23499;

    // 0x1412c8b2a: mov rbx, r11
    rbx = v23499;

    // 0x1412c8b34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19451;

    // 0x1412c8b42: mov rdx, qword ptr [rbp - 8]
    rdx = v22279;

    // 0x1412c8b4f: xor rbx, qword ptr [rbp - 0x80]
    rbx = 0x5f06d5265d670273;

    // 0x1412c8b5b: add rax, rsi
    rax = v23128;

    // 0x1412c8b5e: mov rcx, rbx
    rcx = v23568;

    // 0x1412c8b61: sub rcx, rsi
    rcx = v23596;

    // 0x1412c8b64: sub rcx, rdi
    rcx = v23598;

    // 0x1412c8b67: sub rcx, r9
    rcx = v23606;

    // 0x1412c8b74: sub rsi, rax
    rsi = v23622;

    // 0x1412c8b77: imul rsi, r14
    rsi = v23624;

    // 0x1412c8b8b: add rax, qword ptr [rbp - 0xd8]
    rax = v19294;

    // 0x1412c8ba2: imul rdi, rdx
    rdi = v23646;

    // 0x1412c8bad: mov r10, rcx
    r10 = v23695;

    // 0x1412c8bc1: mov r9, qword ptr [rbp - 0xc0]
    r9 = v19434;

    // 0x1412c8bc8: and rcx, r9
    rcx = t244;

    // 0x1412c8bcb: add rcx, rcx
    rcx = t245;

    // 0x1412c8bd8: add rax, r9
    rax = t246;

    // 0x1412c8bdb: mov rsi, rax
    rsi = v23737;

    // 0x1412c8bde: sub rax, rcx
    rax = t247;

    // 0x1412c8beb: mov rdi, r9
    rdi = v23718;

    // 0x1412c8bee: and rdi, rcx
    rdi = t248;

    // 0x1412c8bf1: and rsi, rcx
    rsi = t249;

    // 0x1412c8bf4: mov r15, r9
    r15 = v23718;

    // 0x1412c8bf7: shr r15, 0x27
    r15 = t250;

    // 0x1412c8bfb: shr r9, 0x26
    r9 = t251;

    // 0x1412c8bff: and r9d, 0x51dc9
    r9 = t252;

    // 0x1412c8c09: adc r15d, 0
    r15 = t253;

    // 0x1412c8c0d: and rax, rcx
    rax = t254;

    // 0x1412c8c13: sbb r15d, r9d
    r15 = t255;

    // 0x1412c8c16: add r15d, 0x28ee4
    r15 = t256;

    // 0x1412c8c1d: shl r15, 0x27
    r15 = t257;

    // 0x1412c8c21: or r15, rax
    r15 = t258;

    // 0x1412c8c2f: or r13, qword ptr [rbp - 0x98]
    r13 = v19363;

    // 0x1412c8c36: mov rcx, qword ptr [rbp - 0x40]
    rcx = v19175;

    // 0x1412c8c3d: or r13, rdx
    r13 = v23550;

    // 0x1412c8c47: mov rax, qword ptr [rbp - 0xa0]
    rax = v19307;

    // 0x1412c8c4e: sub rax, r15
    rax = t259;

    // 0x1412c8c51: imul rax, r13
    rax = v23924;

    // 0x1412c8c55: add rax, r15
    rax = t260;

    // 0x1412c8c75: mov rdx, qword ptr [rbp - 0x38]
    rdx = v19333;

    // 0x1412c8c79: imul r8, rdx
    r8 = 0xc1038358293e3000;

    // 0x1412c8c87: mov r14, qword ptr [rbp - 0xa8]
    r14 = v19320;

    // 0x1412c8c8e: imul rax, r14
    rax = t261;

    // 0x1412c8c92: add rax, r8
    rax = t262;

    // 0x1412c8c95: movabs r10, 0x2c545c4903084e6b
    r10 = 0x2c545c4903084e6b;

    // 0x1412c8c9f: lea rcx, [rax + r10]
    rcx = t263;

    // 0x1412c8ca3: mov r13, qword ptr [rbp - 0x58]
    r13 = v21278;

    // 0x1412c8ca7: imul rcx, r13
    rcx = 0x0;

    // 0x1412c8cab: mov rsi, r8
    rsi = v23965;

    // 0x1412c8cae: sub rsi, rcx
    rsi = v23995;

    // 0x1412c8cb1: add rsi, rdi
    rsi = 0xd684e4e1eb8ee4f2;

    // 0x1412c8cb4: lea rdi, [rsi + r10]
    rdi = 0x2d9412aee97335d;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140483131: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14113d15b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14113d16c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ee4055: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ee4064: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140ee4070: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t348;
    *(uint8_t*)0x7fff001feda6 = t349;
    *(uint8_t*)0x7fff001feda5 = t350;
    *(uint8_t*)0x7fff001feda4 = t351;
    *(uint8_t*)0x7fff001feda3 = t352;
    *(uint8_t*)0x7fff001feda2 = t353;
    *(uint8_t*)0x7fff001feda1 = t354;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x140ee407c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t355;
    *(uint8_t*)0x7fff001fed76 = t356;
    *(uint8_t*)0x7fff001fed75 = t357;
    *(uint8_t*)0x7fff001fed74 = t358;
    *(uint8_t*)0x7fff001fed73 = t359;
    *(uint8_t*)0x7fff001fed72 = t360;
    *(uint8_t*)0x7fff001fed71 = t361;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x140ee4093: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v2833;

    // 0x140ee40b9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x951d86978cd3eee7;

    // 0x140ee40cd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x951d86978cd3eee8;

    // 0x140ee412e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t362;
    *(uint8_t*)0x7fff001fedbe = t363;
    *(uint8_t*)0x7fff001fedbd = t364;
    *(uint8_t*)0x7fff001fedbc = t365;
    *(uint8_t*)0x7fff001fedbb = t366;
    *(uint8_t*)0x7fff001fedba = t367;
    *(uint8_t*)0x7fff001fedb9 = t368;
    *(uint64_t*)0x7fff001fedb8 = v2973;

    // 0x140ee413a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t369;
    *(uint8_t*)0x7fff001fed7e = t370;
    *(uint8_t*)0x7fff001fed7d = t371;
    *(uint8_t*)0x7fff001fed7c = t372;
    *(uint8_t*)0x7fff001fed7b = t373;
    *(uint8_t*)0x7fff001fed7a = t374;
    *(uint8_t*)0x7fff001fed79 = t375;
    *(uint64_t*)0x7fff001fed78 = v2988;

    // 0x140ee4149: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t376;
    *(uint8_t*)0x7fff001fed86 = t377;
    *(uint8_t*)0x7fff001fed85 = t378;
    *(uint8_t*)0x7fff001fed84 = t379;
    *(uint8_t*)0x7fff001fed83 = t380;
    *(uint8_t*)0x7fff001fed82 = t381;
    *(uint8_t*)0x7fff001fed81 = t382;
    *(uint64_t*)0x7fff001fed80 = v3001;

    // 0x140ee4158: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3014;

    // 0x140ee4167: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3027;

    // 0x140ee4176: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3040;

    // 0x140ee4185: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t383;
    *(uint8_t*)0x7fff001fedd6 = t384;
    *(uint8_t*)0x7fff001fedd5 = t385;
    *(uint8_t*)0x7fff001fedd4 = t386;
    *(uint8_t*)0x7fff001fedd3 = t387;
    *(uint8_t*)0x7fff001fedd2 = t388;
    *(uint8_t*)0x7fff001fedd1 = t389;
    *(uint64_t*)0x7fff001fedd0 = v3053;

    // 0x140ee4193: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x17;
    *(uint8_t*)0x7fff001ff009 = 0x2a;
    *(uint64_t*)0x7fff001ff008 = v2963;

    // 0x140ee4197: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140ee41ab: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2846;

    // 0x140ee41b2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3113;

    // 0x140ee41b9: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3092;

    // 0x140ee41cd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3152;

    // 0x140ee41e8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3184;

    // 0x140ee41ff: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140ee4210: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2926;

    // 0x140ee422d: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140ee4242: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4252: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3283;

    // 0x140ee4371: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3694;

    // 0x140ee4384: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3721;

    // 0x140ee438f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3734;

    // 0x140ee43a2: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe8;

    // 0x140ee43a7: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ee442b: mov dword ptr [rbp - 0x58], r8d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140ee4439: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4450: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4457: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee448f: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee44bf: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4510: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xc5b47;

    // 0x140ee4515: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x8308a;

    // 0x140ee459c: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x42400;

    // 0x140ee45b4: cmp edi, r14d
    *(bytes<0>*)<sym> = 0xe;

    // 0x140ee45bd: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x4;

    // 0x140ee45fb: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xfffc8000;

    // 0x140ee462b: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfffb634d;

    // 0x140ee4668: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4917;

    // 0x140ee46d7: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4705: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4711: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4752: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee475a: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee47b7: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee47c1: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140ee47da: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v5421;

    // 0x140ee47fd: cmp bl, al
    *(bytes<0>*)<sym> = 0xd;

    // 0x140ee4805: cmp bl, dl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x140ee481b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5450;

    // 0x140ee4842: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xd;

    // 0x140ee484a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee48a9: cmp eax, 1
    *(bytes<0>*)<sym> = 0xf0b0d;

    // 0x140ee48b5: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x81;
    *(uint8_t*)0x7fff001fed42 = 0xef;
    *(uint8_t*)0x7fff001fed41 = 0xb;
    *(uint64_t*)0x7fff001fed40 = v5790;

    // 0x140ee48bc: mov dword ptr [rcx + r9], edx
    *(uint32_t*)0x7fff001fedb0 = 0x81ef0b0e;

    // 0x140ee48de: movzx ecx, al
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x140ee48e1: and ecx, 1
    *(bytes<0>*)<sym> = t392;

    // 0x140ee4917: mov eax, esi
    *(bytes<0>*)<sym> = t393;

    // 0x140ee491e: movzx eax, al
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x140ee4921: and eax, 1
    *(bytes<0>*)<sym> = t396;

    // 0x140ee4984: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6026;

    // 0x140ee49ce: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x81;
    *(uint8_t*)0x7fff001fed3a = 0xef;
    *(uint8_t*)0x7fff001fed39 = 0xb;
    *(uint64_t*)0x7fff001fed38 = v5986;

    // 0x140ee4ad7: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6296;

    // 0x140ee4b5e: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ee4b63: cmp dl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ee4bdd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6756;

    // 0x140ee4bef: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6647;

    // 0x140ee4c29: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6854;

    // 0x140ee4c6f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4c75: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6951;

    // 0x140ee4d7c: movzx eax, bl
    *(bytes<0>*)<sym> = t397;

    // 0x140ee4d7f: and eax, 1
    *(bytes<0>*)<sym> = t398;

    // 0x140ee4d8d: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140ee4da1: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee4da7: cmp dl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ee4e35: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v7426;

    // 0x140ee4eac: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x77d8c721306547db;

    // 0x140ee4eb9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7659;

    // 0x140ee5000: cmp r8, rax
    *(bytes<0>*)<sym> = t399;

    // 0x140ee500d: and r9d, edx
    *(bytes<0>*)<sym> = t400;

    // 0x140ee5010: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t401;
    *(uint8_t*)0x7fff001fedd6 = t402;
    *(uint8_t*)0x7fff001fedd5 = t403;
    *(uint8_t*)0x7fff001fedd4 = t404;
    *(uint8_t*)0x7fff001fedd3 = t405;
    *(uint8_t*)0x7fff001fedd2 = t406;
    *(uint8_t*)0x7fff001fedd1 = t407;
    *(uint64_t*)0x7fff001fedd0 = v8073;

    // 0x140ee510d: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8360;

    // 0x140ee515b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t408;
    *(uint8_t*)0x7fff001fed4e = t409;
    *(uint8_t*)0x7fff001fed4d = t410;
    *(uint8_t*)0x7fff001fed4c = t411;
    *(uint8_t*)0x7fff001fed4b = t412;
    *(uint8_t*)0x7fff001fed4a = t413;
    *(uint8_t*)0x7fff001fed49 = t414;
    *(uint64_t*)0x7fff001fed48 = v8459;

    // 0x140ee5178: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v8503;

    // 0x140ee51b9: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x71;
    *(uint8_t*)0x7fff001fed56 = 0xaf;
    *(uint8_t*)0x7fff001fed55 = 0x97;
    *(uint8_t*)0x7fff001fed54 = 0xd6;
    *(uint8_t*)0x7fff001fed53 = 0x53;
    *(uint8_t*)0x7fff001fed52 = 0x1e;
    *(uint8_t*)0x7fff001fed51 = 0x1c;
    *(uint64_t*)0x7fff001fed50 = v8586;

    // 0x140ee51f5: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v8639;

    // 0x140ee5259: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t415;
    *(uint8_t*)0x7fff001fee1e = t416;
    *(uint8_t*)0x7fff001fee1d = t417;
    *(uint8_t*)0x7fff001fee1c = t418;
    *(uint8_t*)0x7fff001fee1b = t419;
    *(uint8_t*)0x7fff001fee1a = t420;
    *(uint8_t*)0x7fff001fee19 = t421;
    *(uint64_t*)0x7fff001fee18 = v8753;

    // 0x140ee5293: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v8829;

    // 0x140ee52cf: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v8847;

    // 0x140ee52e7: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t422;
    *(uint8_t*)0x7fff001fee16 = t423;
    *(uint8_t*)0x7fff001fee15 = t424;
    *(uint8_t*)0x7fff001fee14 = t425;
    *(uint8_t*)0x7fff001fee13 = t426;
    *(uint8_t*)0x7fff001fee12 = t427;
    *(uint8_t*)0x7fff001fee11 = t428;
    *(uint64_t*)0x7fff001fee10 = v8947;

    // 0x140ee5328: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v9011;

    // 0x140ee537c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9142;

    // 0x140ee5401: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t429;
    *(uint8_t*)0x7fff001fedfe = t430;
    *(uint8_t*)0x7fff001fedfd = t431;
    *(uint8_t*)0x7fff001fedfc = t432;
    *(uint8_t*)0x7fff001fedfb = t433;
    *(uint8_t*)0x7fff001fedfa = t434;
    *(uint8_t*)0x7fff001fedf9 = t435;
    *(uint64_t*)0x7fff001fedf8 = v9335;

    // 0x140ee545b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9418;

    // 0x140ee54a1: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v8720;

    // 0x140ee557a: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v8915;

    // 0x140ee55aa: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfff0f4f3;

    // 0x140ee55b1: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x1a;

    // 0x140ee55c7: test r8d, r8d
    *(bytes<0>*)<sym> = 0x40f;

    // 0x140ee55d0: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee55f9: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ee5695: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v8667;

    // 0x140ee5780: mov eax, r10d
    *(bytes<0>*)<sym> = t436;

    // 0x140ee5783: and eax, 0x57663d0
    *(bytes<0>*)<sym> = t437;

    // 0x140ee5788: add eax, eax
    *(bytes<0>*)<sym> = t438;

    // 0x140ee578f: lea r8d, [r10 + rsi]
    *(bytes<0>*)<sym> = t439;

    // 0x140ee5798: and r8d, edi
    *(bytes<0>*)<sym> = t440;

    // 0x140ee579b: neg eax
    *(bytes<0>*)<sym> = t441;

    // 0x140ee579d: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t442;

    // 0x140ee57a1: add r11d, 0x257663d0
    *(bytes<0>*)<sym> = t443;

    // 0x140ee57a8: and r11d, edi
    *(bytes<0>*)<sym> = t444;

    // 0x140ee57b9: and r13d, 0x207b1ed9
    *(bytes<0>*)<sym> = t445;

    // 0x140ee57c2: cmp r8d, esi
    *(bytes<0>*)<sym> = t446;

    // 0x140ee57cb: cmp r11d, r8d
    *(bytes<0>*)<sym> = t447;

    // 0x140ee57d2: add eax, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x140ee57da: lea r8d, [rax + r12]
    *(bytes<0>*)<sym> = t449;

    // 0x140ee57e1: and esi, edi
    *(bytes<0>*)<sym> = t450;

    // 0x140ee57e3: sub r8d, r13d
    *(bytes<0>*)<sym> = t451;

    // 0x140ee57e6: sub r8d, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x140ee57e9: and edi, r8d
    *(bytes<0>*)<sym> = t453;

    // 0x140ee5802: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t454;

    // 0x140ee580c: cmp esi, r12d
    *(bytes<0>*)<sym> = t455;

    // 0x140ee5814: cmp edi, esi
    *(bytes<0>*)<sym> = t456;

    // 0x140ee5821: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t457;
    *(uint8_t*)0x7fff001fee46 = t458;
    *(uint8_t*)0x7fff001fee45 = t459;
    *(uint8_t*)0x7fff001fee44 = t460;
    *(uint8_t*)0x7fff001fee43 = t461;
    *(uint8_t*)0x7fff001fee42 = t462;
    *(uint8_t*)0x7fff001fee41 = t463;
    *(uint64_t*)0x7fff001fee40 = v10753;

    // 0x140ee582b: mov qword ptr [rcx + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v10766;

    // 0x140ee5833: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v10779;

    // 0x140ee5837: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t471;
    *(uint8_t*)0x7fff001fef2e = t472;
    *(uint8_t*)0x7fff001fef2d = t473;
    *(uint8_t*)0x7fff001fef2c = t474;
    *(uint8_t*)0x7fff001fef2b = t475;
    *(uint8_t*)0x7fff001fef2a = t476;
    *(uint8_t*)0x7fff001fef29 = t477;
    *(uint64_t*)0x7fff001fef28 = v9581;

    // 0x140ee583e: mov qword ptr [rcx + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v9808;

    // 0x140ee5845: mov qword ptr [rcx + 0x108], r9
    *(uint64_t*)0x7fff001fef48 = v10270;

    // 0x140ee584c: mov qword ptr [rcx + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v10489;

    // 0x140ee5856: add r13d, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x140ee5859: neg r13d
    *(bytes<0>*)<sym> = t479;

    // 0x140ee585c: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t480;

    // 0x140ee5884: movzx eax, al
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x140ee58f2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10990;

    // 0x140ee5995: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
    *(uint64_t*)0x7fff001fefb0 = v11191;

    // 0x140ee5a00: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11320;

    // 0x1403ca636: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca63a;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v11517;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t490;
    *(uint8_t*)0x7fff001fee66 = t491;
    *(uint8_t*)0x7fff001fee65 = t492;
    *(uint8_t*)0x7fff001fee64 = t493;
    *(uint8_t*)0x7fff001fee63 = t494;
    *(uint8_t*)0x7fff001fee62 = t495;
    *(uint8_t*)0x7fff001fee61 = t496;
    *(uint64_t*)0x7fff001fee60 = v11523;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v11527;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t497;
    *(uint8_t*)0x7fff001fee86 = t498;
    *(uint8_t*)0x7fff001fee85 = t499;
    *(uint8_t*)0x7fff001fee84 = t500;
    *(uint8_t*)0x7fff001fee83 = t501;
    *(uint8_t*)0x7fff001fee82 = t502;
    *(uint8_t*)0x7fff001fee81 = t503;
    *(uint64_t*)0x7fff001fee80 = v11529;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t504;
    *(uint8_t*)0x7fff001feebe = t505;
    *(uint8_t*)0x7fff001feebd = t506;
    *(uint8_t*)0x7fff001feebc = t507;
    *(uint8_t*)0x7fff001feebb = t508;
    *(uint8_t*)0x7fff001feeba = t509;
    *(uint8_t*)0x7fff001feeb9 = t510;
    *(uint64_t*)0x7fff001feeb8 = v11537;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v11549;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v11803;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v11817;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v11851;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v11864;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t511;
    *(uint8_t*)0x7fff001fee1e = t512;
    *(uint8_t*)0x7fff001fee1d = t513;
    *(uint8_t*)0x7fff001fee1c = t514;
    *(uint8_t*)0x7fff001fee1b = t515;
    *(uint8_t*)0x7fff001fee1a = t516;
    *(uint8_t*)0x7fff001fee19 = t517;
    *(uint64_t*)0x7fff001fee18 = v11567;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v11926;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t518;
    *(uint8_t*)0x7fff001fef1e = t519;
    *(uint8_t*)0x7fff001fef1d = t520;
    *(uint8_t*)0x7fff001fef1c = t521;
    *(uint8_t*)0x7fff001fef1b = t522;
    *(uint8_t*)0x7fff001fef1a = t523;
    *(uint8_t*)0x7fff001fef19 = t524;
    *(uint64_t*)0x7fff001fef18 = v11547;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v11942;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t525;
    *(uint8_t*)0x7fff001fef2e = t526;
    *(uint8_t*)0x7fff001fef2d = t527;
    *(uint8_t*)0x7fff001fef2c = t528;
    *(uint8_t*)0x7fff001fef2b = t529;
    *(uint8_t*)0x7fff001fef2a = t530;
    *(uint8_t*)0x7fff001fef29 = t531;
    *(uint64_t*)0x7fff001fef28 = v11551;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t532;
    *(uint8_t*)0x7fff001fef36 = t533;
    *(uint8_t*)0x7fff001fef35 = t534;
    *(uint8_t*)0x7fff001fef34 = t535;
    *(uint8_t*)0x7fff001fef33 = t536;
    *(uint8_t*)0x7fff001fef32 = t537;
    *(uint8_t*)0x7fff001fef31 = t538;
    *(uint64_t*)0x7fff001fef30 = v11553;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v11555;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t539;
    *(uint8_t*)0x7fff001fef56 = t540;
    *(uint8_t*)0x7fff001fef55 = t541;
    *(uint8_t*)0x7fff001fef54 = t542;
    *(uint8_t*)0x7fff001fef53 = t543;
    *(uint8_t*)0x7fff001fef52 = t544;
    *(uint8_t*)0x7fff001fef51 = t545;
    *(uint64_t*)0x7fff001fef50 = v11559;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v11561;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t546;
    *(uint8_t*)0x7fff001fef86 = t547;
    *(uint8_t*)0x7fff001fef85 = t548;
    *(uint8_t*)0x7fff001fef84 = t549;
    *(uint8_t*)0x7fff001fef83 = t550;
    *(uint8_t*)0x7fff001fef82 = t551;
    *(uint8_t*)0x7fff001fef81 = t552;
    *(uint64_t*)0x7fff001fef80 = v11939;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t553;
    *(uint8_t*)0x7fff001fef8e = t554;
    *(uint8_t*)0x7fff001fef8d = t555;
    *(uint8_t*)0x7fff001fef8c = t556;
    *(uint8_t*)0x7fff001fef8b = t557;
    *(uint8_t*)0x7fff001fef8a = t558;
    *(uint8_t*)0x7fff001fef89 = t559;
    *(uint64_t*)0x7fff001fef88 = v11569;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t560;
    *(uint8_t*)0x7fff001fefa6 = t561;
    *(uint8_t*)0x7fff001fefa5 = t562;
    *(uint8_t*)0x7fff001fefa4 = t563;
    *(uint8_t*)0x7fff001fefa3 = t564;
    *(uint8_t*)0x7fff001fefa2 = t565;
    *(uint8_t*)0x7fff001fefa1 = t566;
    *(uint64_t*)0x7fff001fefa0 = v11573;

    // 0x1401ffbef: mov qword ptr [r12 + 0x190], 0xffffffffffffff78
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff78;

    // 0x1401ffc02: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v12242;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v12264;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x7fff001ff048;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t567;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v11660;
    *(uint8_t*)0x7fff001fedde = v11661;
    *(uint8_t*)0x7fff001feddd = v11662;
    *(uint8_t*)0x7fff001feddc = v11663;
    *(uint8_t*)0x7fff001feddb = v11664;
    *(uint8_t*)0x7fff001fedda = v11665;
    *(uint8_t*)0x7fff001fedd9 = v11666;
    *(uint8_t*)0x7fff001fedd7 = v11641;
    *(uint8_t*)0x7fff001fedd6 = v11642;
    *(uint8_t*)0x7fff001fedd5 = v11643;
    *(uint8_t*)0x7fff001fedd4 = v11644;
    *(uint8_t*)0x7fff001fedd3 = v11645;
    *(uint8_t*)0x7fff001fedd2 = v11646;
    *(uint8_t*)0x7fff001fedd1 = v11647;
    *(uint128_t*)0x7fff001fedd0 = v12373;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t568;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v11701;
    *(uint8_t*)0x7fff001fedfe = v11702;
    *(uint8_t*)0x7fff001fedfd = v11703;
    *(uint8_t*)0x7fff001fedfc = v11704;
    *(uint8_t*)0x7fff001fedfb = v11705;
    *(uint8_t*)0x7fff001fedfa = v11706;
    *(uint8_t*)0x7fff001fedf9 = v11707;
    *(uint8_t*)0x7fff001fedf7 = v11690;
    *(uint8_t*)0x7fff001fedf6 = v11691;
    *(uint8_t*)0x7fff001fedf5 = v11692;
    *(uint8_t*)0x7fff001fedf4 = v11693;
    *(uint8_t*)0x7fff001fedf3 = v11694;
    *(uint8_t*)0x7fff001fedf2 = v11695;
    *(uint8_t*)0x7fff001fedf1 = v11696;
    *(uint128_t*)0x7fff001fedf0 = v12450;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t569;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v11807;
    *(uint8_t*)0x7fff001fee3e = v11808;
    *(uint8_t*)0x7fff001fee3d = v11809;
    *(uint8_t*)0x7fff001fee3c = v11810;
    *(uint8_t*)0x7fff001fee3b = v11811;
    *(uint8_t*)0x7fff001fee3a = v11812;
    *(uint8_t*)0x7fff001fee39 = v11813;
    *(uint8_t*)0x7fff001fee37 = v11769;
    *(uint8_t*)0x7fff001fee36 = v11770;
    *(uint8_t*)0x7fff001fee35 = v11771;
    *(uint8_t*)0x7fff001fee34 = v11772;
    *(uint8_t*)0x7fff001fee33 = v11773;
    *(uint8_t*)0x7fff001fee32 = v11774;
    *(uint8_t*)0x7fff001fee31 = v11775;
    *(uint128_t*)0x7fff001fee30 = v12603;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t570;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v11997;
    *(uint8_t*)0x7fff001fee9e = v11998;
    *(uint8_t*)0x7fff001fee9d = v11999;
    *(uint8_t*)0x7fff001fee9c = v12000;
    *(uint8_t*)0x7fff001fee9b = v12001;
    *(uint8_t*)0x7fff001fee9a = v12002;
    *(uint8_t*)0x7fff001fee99 = v12003;
    *(uint8_t*)0x7fff001fee97 = v11986;
    *(uint8_t*)0x7fff001fee96 = v11987;
    *(uint8_t*)0x7fff001fee95 = v11988;
    *(uint8_t*)0x7fff001fee94 = v11989;
    *(uint8_t*)0x7fff001fee93 = v11990;
    *(uint8_t*)0x7fff001fee92 = v11991;
    *(uint8_t*)0x7fff001fee91 = v11992;
    *(uint128_t*)0x7fff001fee90 = v12832;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t571;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v12019;
    *(uint8_t*)0x7fff001feeae = v12020;
    *(uint8_t*)0x7fff001feead = v12021;
    *(uint8_t*)0x7fff001feeac = v12022;
    *(uint8_t*)0x7fff001feeab = v12023;
    *(uint8_t*)0x7fff001feeaa = v12024;
    *(uint8_t*)0x7fff001feea9 = v12025;
    *(uint8_t*)0x7fff001feea7 = v12008;
    *(uint8_t*)0x7fff001feea6 = v12009;
    *(uint8_t*)0x7fff001feea5 = v12010;
    *(uint8_t*)0x7fff001feea4 = v12011;
    *(uint8_t*)0x7fff001feea3 = v12012;
    *(uint8_t*)0x7fff001feea2 = v12013;
    *(uint8_t*)0x7fff001feea1 = v12014;
    *(uint128_t*)0x7fff001feea0 = v12871;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t572;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v12060;
    *(uint8_t*)0x7fff001feece = v12061;
    *(uint8_t*)0x7fff001feecd = v12062;
    *(uint8_t*)0x7fff001feecc = v12063;
    *(uint8_t*)0x7fff001feecb = v12064;
    *(uint8_t*)0x7fff001feeca = v12065;
    *(uint8_t*)0x7fff001feec9 = v12066;
    *(uint8_t*)0x7fff001feec7 = v12041;
    *(uint8_t*)0x7fff001feec6 = v12042;
    *(uint8_t*)0x7fff001feec5 = v12043;
    *(uint8_t*)0x7fff001feec4 = v12044;
    *(uint8_t*)0x7fff001feec3 = v12045;
    *(uint8_t*)0x7fff001feec2 = v12046;
    *(uint8_t*)0x7fff001feec1 = v12047;
    *(uint128_t*)0x7fff001feec0 = v12948;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t573;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v12120;
    *(uint8_t*)0x7fff001feefe = v12121;
    *(uint8_t*)0x7fff001feefd = v12122;
    *(uint8_t*)0x7fff001feefc = v12123;
    *(uint8_t*)0x7fff001feefb = v12124;
    *(uint8_t*)0x7fff001feefa = v12125;
    *(uint8_t*)0x7fff001feef9 = v12126;
    *(uint8_t*)0x7fff001feef7 = v12101;
    *(uint8_t*)0x7fff001feef6 = v12102;
    *(uint8_t*)0x7fff001feef5 = v12103;
    *(uint8_t*)0x7fff001feef4 = v12104;
    *(uint8_t*)0x7fff001feef3 = v12105;
    *(uint8_t*)0x7fff001feef2 = v12106;
    *(uint8_t*)0x7fff001feef1 = v12107;
    *(uint128_t*)0x7fff001feef0 = v13063;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t574;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v12150;
    *(uint8_t*)0x7fff001fef0e = v12151;
    *(uint8_t*)0x7fff001fef0d = v12152;
    *(uint8_t*)0x7fff001fef0c = v12153;
    *(uint8_t*)0x7fff001fef0b = v12154;
    *(uint8_t*)0x7fff001fef0a = v12155;
    *(uint8_t*)0x7fff001fef09 = v12156;
    *(uint8_t*)0x7fff001fef07 = v12131;
    *(uint8_t*)0x7fff001fef06 = v12132;
    *(uint8_t*)0x7fff001fef05 = v12133;
    *(uint8_t*)0x7fff001fef04 = v12134;
    *(uint8_t*)0x7fff001fef03 = v12135;
    *(uint8_t*)0x7fff001fef02 = v12136;
    *(uint8_t*)0x7fff001fef01 = v12137;
    *(uint128_t*)0x7fff001fef00 = v13102;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t575;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v12161;
    *(uint8_t*)0x7fff001fef1e = v12162;
    *(uint8_t*)0x7fff001fef1d = v12163;
    *(uint8_t*)0x7fff001fef1c = v12164;
    *(uint8_t*)0x7fff001fef1b = v12165;
    *(uint8_t*)0x7fff001fef1a = v12166;
    *(uint8_t*)0x7fff001fef19 = v12167;
    *(uint8_t*)0x7fff001fef17 = v12142;
    *(uint8_t*)0x7fff001fef16 = v12143;
    *(uint8_t*)0x7fff001fef15 = v12144;
    *(uint8_t*)0x7fff001fef14 = v12145;
    *(uint8_t*)0x7fff001fef13 = v12146;
    *(uint8_t*)0x7fff001fef12 = v12147;
    *(uint8_t*)0x7fff001fef11 = v12148;
    *(uint128_t*)0x7fff001fef10 = v13141;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbc31a: push rbp
    *(uint8_t*)0x7fff001feda7 = t539;
    *(uint8_t*)0x7fff001feda6 = t540;
    *(uint8_t*)0x7fff001feda5 = t541;
    *(uint8_t*)0x7fff001feda4 = t542;
    *(uint8_t*)0x7fff001feda3 = t543;
    *(uint8_t*)0x7fff001feda2 = t544;
    *(uint8_t*)0x7fff001feda1 = t545;
    *(uint64_t*)0x7fff001feda0 = v11559;

    // 0x141dbc31e: push rax
    *(uint64_t*)0x7fff001fed98 = v12264;

    // 0x141dbc369: mov qword ptr [rdx - 8], r8
    *(uint8_t*)0x7fff001feff7 = t576;
    *(uint8_t*)0x7fff001feff6 = t577;
    *(uint8_t*)0x7fff001feff5 = t578;
    *(uint8_t*)0x7fff001feff4 = t579;
    *(uint8_t*)0x7fff001feff3 = t580;
    *(uint8_t*)0x7fff001feff2 = t581;
    *(uint8_t*)0x7fff001feff1 = t582;
    *(uint64_t*)0x7fff001feff0 = v13313;

    // 0x141dbc36d: mov qword ptr [rdx - 0x10], r10
    *(uint8_t*)0x7fff001fefef = t583;
    *(uint8_t*)0x7fff001fefee = t584;
    *(uint8_t*)0x7fff001fefed = t585;
    *(uint8_t*)0x7fff001fefec = t586;
    *(uint8_t*)0x7fff001fefeb = t587;
    *(uint8_t*)0x7fff001fefea = t588;
    *(uint8_t*)0x7fff001fefe9 = t589;
    *(uint64_t*)0x7fff001fefe8 = v13303;

    // 0x141dbc371: mov qword ptr [rdx - 0x18], rdi
    *(uint8_t*)0x7fff001fefe7 = t590;
    *(uint8_t*)0x7fff001fefe6 = t591;
    *(uint8_t*)0x7fff001fefe5 = t592;
    *(uint8_t*)0x7fff001fefe4 = t593;
    *(uint8_t*)0x7fff001fefe3 = t594;
    *(uint8_t*)0x7fff001fefe2 = t595;
    *(uint8_t*)0x7fff001fefe1 = t596;
    *(uint64_t*)0x7fff001fefe0 = v13305;

    // 0x141dbc375: mov qword ptr [rdx - 0x20], r11
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v13317;

    // 0x141dbc379: mov qword ptr [rdx - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t604;
    *(uint8_t*)0x7fff001fefd6 = t605;
    *(uint8_t*)0x7fff001fefd5 = t606;
    *(uint8_t*)0x7fff001fefd4 = t607;
    *(uint8_t*)0x7fff001fefd3 = t608;
    *(uint8_t*)0x7fff001fefd2 = t609;
    *(uint8_t*)0x7fff001fefd1 = t610;
    *(uint64_t*)0x7fff001fefd0 = v13315;

    // 0x141dbc37d: movups xmmword ptr [rdx - 0x38], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x141dbc38d: mov qword ptr [rax + 0x373f55], r11
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v13395;

    // 0x141dbc3a0: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbc3b6: cmp word ptr [r15], 0
    *(bytes<0>*)<sym> = 0xff78;

    // 0x141dbc3c6: test r15b, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141dbc3d1: cmp word ptr [rbx], 0
    *(bytes<0>*)<sym> = 0xff78;

    // 0x141dbc406: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141dbc414: mov qword ptr [r14], r13
    *(uint64_t*)0x7fff001fed98 = v13508;

    // 0x141dbc417: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fedb0 = v13531;

    // 0x141dbc41b: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fedff = t611;
    *(uint8_t*)0x7fff001fedfe = t612;
    *(uint8_t*)0x7fff001fedfd = t613;
    *(uint8_t*)0x7fff001fedfc = t614;
    *(uint8_t*)0x7fff001fedfb = t615;
    *(uint8_t*)0x7fff001fedfa = t616;
    *(uint8_t*)0x7fff001fedf9 = t617;
    *(uint64_t*)0x7fff001fedf8 = v13470;

    // 0x141dbc420: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001fee37 = t618;
    *(uint8_t*)0x7fff001fee36 = t619;
    *(uint8_t*)0x7fff001fee35 = t620;
    *(uint8_t*)0x7fff001fee34 = t621;
    *(uint8_t*)0x7fff001fee33 = t622;
    *(uint8_t*)0x7fff001fee32 = t623;
    *(uint8_t*)0x7fff001fee31 = t624;
    *(uint64_t*)0x7fff001fee30 = v13319;

    // 0x141dbc428: mov qword ptr [r12 + 0xa0], rdx
    *(uint64_t*)0x7fff001fee50 = v13500;

    // 0x141dbc430: mov qword ptr [r12 + 0xe8], r11
    *(uint64_t*)0x7fff001fee98 = v13395;

    // 0x141dbc438: mov qword ptr [r12 + 0x148], r10
    *(uint64_t*)0x7fff001feef8 = v13489;

    // 0x141dbc440: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef00 = v13301;

    // 0x141dbc448: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fef1f = t625;
    *(uint8_t*)0x7fff001fef1e = t626;
    *(uint8_t*)0x7fff001fef1d = t627;
    *(uint8_t*)0x7fff001fef1c = t628;
    *(uint8_t*)0x7fff001fef1b = t629;
    *(uint8_t*)0x7fff001fef1a = t630;
    *(uint8_t*)0x7fff001fef19 = t631;
    *(uint64_t*)0x7fff001fef18 = v13440;

    // 0x142a19aad: push rbp
    *(uint8_t*)0x7fff001feda7 = t632;
    *(uint8_t*)0x7fff001feda6 = t633;
    *(uint8_t*)0x7fff001feda5 = t634;
    *(uint8_t*)0x7fff001feda4 = t635;
    *(uint8_t*)0x7fff001feda3 = t636;
    *(uint8_t*)0x7fff001feda2 = t637;
    *(uint8_t*)0x7fff001feda1 = t638;
    *(uint64_t*)0x7fff001feda0 = v13642;

    // 0x142a19ab1: push rax
    *(uint64_t*)0x7fff001fed98 = v13632;

    // 0x142a19aea: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a19b04: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x3b78;

    // 0x142a19b14: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142a19b21: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x3b78;

    // 0x142a19b40: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142a19b46: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v13772;

    // 0x142a19b4d: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v13804;

    // 0x142a19b51: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t639;
    *(uint8_t*)0x7fff001fedfe = t640;
    *(uint8_t*)0x7fff001fedfd = t641;
    *(uint8_t*)0x7fff001fedfc = t642;
    *(uint8_t*)0x7fff001fedfb = t643;
    *(uint8_t*)0x7fff001fedfa = t644;
    *(uint8_t*)0x7fff001fedf9 = t645;
    *(uint64_t*)0x7fff001fedf8 = v13753;

    // 0x142a19b56: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t646;
    *(uint8_t*)0x7fff001fef1e = t647;
    *(uint8_t*)0x7fff001fef1d = t648;
    *(uint8_t*)0x7fff001fef1c = t649;
    *(uint8_t*)0x7fff001fef1b = t650;
    *(uint8_t*)0x7fff001fef1a = t651;
    *(uint8_t*)0x7fff001fef19 = t652;
    *(uint64_t*)0x7fff001fef18 = v13717;

    // 0x1401dd1bd: push rbp
    *(uint8_t*)0x7fff001feda7 = t653;
    *(uint8_t*)0x7fff001feda6 = t654;
    *(uint8_t*)0x7fff001feda5 = t655;
    *(uint8_t*)0x7fff001feda4 = t656;
    *(uint8_t*)0x7fff001feda3 = t657;
    *(uint8_t*)0x7fff001feda2 = t658;
    *(uint8_t*)0x7fff001feda1 = t659;
    *(uint64_t*)0x7fff001feda0 = v13849;

    // 0x1401dd1c1: push rax
    *(uint64_t*)0x7fff001fed98 = v13839;

    // 0x1401dd1fa: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401dd214: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xb8f6;

    // 0x1401dd224: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401dd231: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xb8f6;

    // 0x1401dd250: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401dd256: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v13979;

    // 0x1401dd25d: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v14011;

    // 0x1401dd261: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t660;
    *(uint8_t*)0x7fff001fedfe = t661;
    *(uint8_t*)0x7fff001fedfd = t662;
    *(uint8_t*)0x7fff001fedfc = t663;
    *(uint8_t*)0x7fff001fedfb = t664;
    *(uint8_t*)0x7fff001fedfa = t665;
    *(uint8_t*)0x7fff001fedf9 = t666;
    *(uint64_t*)0x7fff001fedf8 = v13960;

    // 0x1401dd266: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t667;
    *(uint8_t*)0x7fff001fef1e = t668;
    *(uint8_t*)0x7fff001fef1d = t669;
    *(uint8_t*)0x7fff001fef1c = t670;
    *(uint8_t*)0x7fff001fef1b = t671;
    *(uint8_t*)0x7fff001fef1a = t672;
    *(uint8_t*)0x7fff001fef19 = t673;
    *(uint64_t*)0x7fff001fef18 = v13924;

    // 0x1417f5b59: push rbp
    *(uint8_t*)0x7fff001feda7 = t674;
    *(uint8_t*)0x7fff001feda6 = t675;
    *(uint8_t*)0x7fff001feda5 = t676;
    *(uint8_t*)0x7fff001feda4 = t677;
    *(uint8_t*)0x7fff001feda3 = t678;
    *(uint8_t*)0x7fff001feda2 = t679;
    *(uint8_t*)0x7fff001feda1 = t680;
    *(uint64_t*)0x7fff001feda0 = v14056;

    // 0x1417f5b5d: push rax
    *(uint64_t*)0x7fff001fed98 = v14046;

    // 0x1417f5b96: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417f5bb0: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xb7fa;

    // 0x1417f5bc0: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417f5bcd: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xb7fa;

    // 0x1417f5bec: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417f5bf2: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v14186;

    // 0x1417f5bf9: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v14218;

    // 0x1417f5bfd: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t681;
    *(uint8_t*)0x7fff001fedfe = t682;
    *(uint8_t*)0x7fff001fedfd = t683;
    *(uint8_t*)0x7fff001fedfc = t684;
    *(uint8_t*)0x7fff001fedfb = t685;
    *(uint8_t*)0x7fff001fedfa = t686;
    *(uint8_t*)0x7fff001fedf9 = t687;
    *(uint64_t*)0x7fff001fedf8 = v14167;

    // 0x1417f5c02: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t688;
    *(uint8_t*)0x7fff001fef1e = t689;
    *(uint8_t*)0x7fff001fef1d = t690;
    *(uint8_t*)0x7fff001fef1c = t691;
    *(uint8_t*)0x7fff001fef1b = t692;
    *(uint8_t*)0x7fff001fef1a = t693;
    *(uint8_t*)0x7fff001fef19 = t694;
    *(uint64_t*)0x7fff001fef18 = v14131;

    // 0x141ed6c7d: push rbp
    *(uint8_t*)0x7fff001feda7 = t695;
    *(uint8_t*)0x7fff001feda6 = t696;
    *(uint8_t*)0x7fff001feda5 = t697;
    *(uint8_t*)0x7fff001feda4 = t698;
    *(uint8_t*)0x7fff001feda3 = t699;
    *(uint8_t*)0x7fff001feda2 = t700;
    *(uint8_t*)0x7fff001feda1 = t701;
    *(uint64_t*)0x7fff001feda0 = v14263;

    // 0x141ed6c81: push rax
    *(uint64_t*)0x7fff001fed98 = v14253;

    // 0x141ed6cba: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed6cd4: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x6e08;

    // 0x141ed6ce4: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ed6cf1: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x6e08;

    // 0x141ed6d10: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ed6d16: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v14393;

    // 0x141ed6d1d: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v14425;

    // 0x141ed6d21: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t702;
    *(uint8_t*)0x7fff001fedfe = t703;
    *(uint8_t*)0x7fff001fedfd = t704;
    *(uint8_t*)0x7fff001fedfc = t705;
    *(uint8_t*)0x7fff001fedfb = t706;
    *(uint8_t*)0x7fff001fedfa = t707;
    *(uint8_t*)0x7fff001fedf9 = t708;
    *(uint64_t*)0x7fff001fedf8 = v14374;

    // 0x141ed6d26: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t709;
    *(uint8_t*)0x7fff001fef1e = t710;
    *(uint8_t*)0x7fff001fef1d = t711;
    *(uint8_t*)0x7fff001fef1c = t712;
    *(uint8_t*)0x7fff001fef1b = t713;
    *(uint8_t*)0x7fff001fef1a = t714;
    *(uint8_t*)0x7fff001fef19 = t715;
    *(uint64_t*)0x7fff001fef18 = v14338;

    // 0x1417864b9: push rbp
    *(uint8_t*)0x7fff001feda7 = t716;
    *(uint8_t*)0x7fff001feda6 = t717;
    *(uint8_t*)0x7fff001feda5 = t718;
    *(uint8_t*)0x7fff001feda4 = t719;
    *(uint8_t*)0x7fff001feda3 = t720;
    *(uint8_t*)0x7fff001feda2 = t721;
    *(uint8_t*)0x7fff001feda1 = t722;
    *(uint64_t*)0x7fff001feda0 = v14470;

    // 0x1417864bd: push rax
    *(uint64_t*)0x7fff001fed98 = v14460;

    // 0x1417864f6: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141786510: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x900c;

    // 0x141786520: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14178652d: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x900c;

    // 0x14178654c: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141786552: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v14600;

    // 0x141786559: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v14632;

    // 0x14178655d: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t723;
    *(uint8_t*)0x7fff001fedfe = t724;
    *(uint8_t*)0x7fff001fedfd = t725;
    *(uint8_t*)0x7fff001fedfc = t726;
    *(uint8_t*)0x7fff001fedfb = t727;
    *(uint8_t*)0x7fff001fedfa = t728;
    *(uint8_t*)0x7fff001fedf9 = t729;
    *(uint64_t*)0x7fff001fedf8 = v14581;

    // 0x141786562: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t730;
    *(uint8_t*)0x7fff001fef1e = t731;
    *(uint8_t*)0x7fff001fef1d = t732;
    *(uint8_t*)0x7fff001fef1c = t733;
    *(uint8_t*)0x7fff001fef1b = t734;
    *(uint8_t*)0x7fff001fef1a = t735;
    *(uint8_t*)0x7fff001fef19 = t736;
    *(uint64_t*)0x7fff001fef18 = v14545;

    // 0x1429ed1b7: push rbp
    *(uint8_t*)0x7fff001feda7 = t737;
    *(uint8_t*)0x7fff001feda6 = t738;
    *(uint8_t*)0x7fff001feda5 = t739;
    *(uint8_t*)0x7fff001feda4 = t740;
    *(uint8_t*)0x7fff001feda3 = t741;
    *(uint8_t*)0x7fff001feda2 = t742;
    *(uint8_t*)0x7fff001feda1 = t743;
    *(uint64_t*)0x7fff001feda0 = v14677;

    // 0x1429ed1bb: push rax
    *(uint64_t*)0x7fff001fed98 = v14667;

    // 0x1429ed1f4: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ed20e: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x289d;

    // 0x1429ed21e: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429ed22b: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x289d;

    // 0x1429ed24a: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429ed250: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v14807;

    // 0x1429ed257: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v14839;

    // 0x1429ed25b: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t744;
    *(uint8_t*)0x7fff001fedfe = t745;
    *(uint8_t*)0x7fff001fedfd = t746;
    *(uint8_t*)0x7fff001fedfc = t747;
    *(uint8_t*)0x7fff001fedfb = t748;
    *(uint8_t*)0x7fff001fedfa = t749;
    *(uint8_t*)0x7fff001fedf9 = t750;
    *(uint64_t*)0x7fff001fedf8 = v14788;

    // 0x1429ed260: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t751;
    *(uint8_t*)0x7fff001fef1e = t752;
    *(uint8_t*)0x7fff001fef1d = t753;
    *(uint8_t*)0x7fff001fef1c = t754;
    *(uint8_t*)0x7fff001fef1b = t755;
    *(uint8_t*)0x7fff001fef1a = t756;
    *(uint8_t*)0x7fff001fef19 = t757;
    *(uint64_t*)0x7fff001fef18 = v14752;

    // 0x142b49f3d: push rbp
    *(uint8_t*)0x7fff001feda7 = t758;
    *(uint8_t*)0x7fff001feda6 = t759;
    *(uint8_t*)0x7fff001feda5 = t760;
    *(uint8_t*)0x7fff001feda4 = t761;
    *(uint8_t*)0x7fff001feda3 = t762;
    *(uint8_t*)0x7fff001feda2 = t763;
    *(uint8_t*)0x7fff001feda1 = t764;
    *(uint64_t*)0x7fff001feda0 = v14884;

    // 0x142b49f41: push rax
    *(uint64_t*)0x7fff001fed98 = v14874;

    // 0x142b49f83: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b49f9d: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x9975;

    // 0x142b49fad: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b49fba: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x9975;

    // 0x142b49fd9: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b49fdf: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15014;

    // 0x142b49fe6: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15046;

    // 0x142b49fea: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t765;
    *(uint8_t*)0x7fff001fedfe = t766;
    *(uint8_t*)0x7fff001fedfd = t767;
    *(uint8_t*)0x7fff001fedfc = t768;
    *(uint8_t*)0x7fff001fedfb = t769;
    *(uint8_t*)0x7fff001fedfa = t770;
    *(uint8_t*)0x7fff001fedf9 = t771;
    *(uint64_t*)0x7fff001fedf8 = v14995;

    // 0x142b49fef: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t772;
    *(uint8_t*)0x7fff001fef1e = t773;
    *(uint8_t*)0x7fff001fef1d = t774;
    *(uint8_t*)0x7fff001fef1c = t775;
    *(uint8_t*)0x7fff001fef1b = t776;
    *(uint8_t*)0x7fff001fef1a = t777;
    *(uint8_t*)0x7fff001fef19 = t778;
    *(uint64_t*)0x7fff001fef18 = v14959;

    // 0x140236ec3: push rbp
    *(uint8_t*)0x7fff001feda7 = t779;
    *(uint8_t*)0x7fff001feda6 = t780;
    *(uint8_t*)0x7fff001feda5 = t781;
    *(uint8_t*)0x7fff001feda4 = t782;
    *(uint8_t*)0x7fff001feda3 = t783;
    *(uint8_t*)0x7fff001feda2 = t784;
    *(uint8_t*)0x7fff001feda1 = t785;
    *(uint64_t*)0x7fff001feda0 = v15091;

    // 0x140236ec7: push rax
    *(uint64_t*)0x7fff001fed98 = v15081;

    // 0x140236f09: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140236f23: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x7c65;

    // 0x140236f33: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140236f40: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x7c65;

    // 0x140236f5f: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140236f65: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15221;

    // 0x140236f6c: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15253;

    // 0x140236f70: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t786;
    *(uint8_t*)0x7fff001fedfe = t787;
    *(uint8_t*)0x7fff001fedfd = t788;
    *(uint8_t*)0x7fff001fedfc = t789;
    *(uint8_t*)0x7fff001fedfb = t790;
    *(uint8_t*)0x7fff001fedfa = t791;
    *(uint8_t*)0x7fff001fedf9 = t792;
    *(uint64_t*)0x7fff001fedf8 = v15202;

    // 0x140236f75: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t793;
    *(uint8_t*)0x7fff001fef1e = t794;
    *(uint8_t*)0x7fff001fef1d = t795;
    *(uint8_t*)0x7fff001fef1c = t796;
    *(uint8_t*)0x7fff001fef1b = t797;
    *(uint8_t*)0x7fff001fef1a = t798;
    *(uint8_t*)0x7fff001fef19 = t799;
    *(uint64_t*)0x7fff001fef18 = v15166;

    // 0x1429a779d: push rbp
    *(uint8_t*)0x7fff001feda7 = t800;
    *(uint8_t*)0x7fff001feda6 = t801;
    *(uint8_t*)0x7fff001feda5 = t802;
    *(uint8_t*)0x7fff001feda4 = t803;
    *(uint8_t*)0x7fff001feda3 = t804;
    *(uint8_t*)0x7fff001feda2 = t805;
    *(uint8_t*)0x7fff001feda1 = t806;
    *(uint64_t*)0x7fff001feda0 = v15298;

    // 0x1429a77a1: push rax
    *(uint64_t*)0x7fff001fed98 = v15288;

    // 0x1429a77e3: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a77fd: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xce6;

    // 0x1429a780d: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429a781a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xce6;

    // 0x1429a7839: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429a783f: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15428;

    // 0x1429a7846: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15460;

    // 0x1429a784a: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t807;
    *(uint8_t*)0x7fff001fedfe = t808;
    *(uint8_t*)0x7fff001fedfd = t809;
    *(uint8_t*)0x7fff001fedfc = t810;
    *(uint8_t*)0x7fff001fedfb = t811;
    *(uint8_t*)0x7fff001fedfa = t812;
    *(uint8_t*)0x7fff001fedf9 = t813;
    *(uint64_t*)0x7fff001fedf8 = v15409;

    // 0x1429a784f: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t814;
    *(uint8_t*)0x7fff001fef1e = t815;
    *(uint8_t*)0x7fff001fef1d = t816;
    *(uint8_t*)0x7fff001fef1c = t817;
    *(uint8_t*)0x7fff001fef1b = t818;
    *(uint8_t*)0x7fff001fef1a = t819;
    *(uint8_t*)0x7fff001fef19 = t820;
    *(uint64_t*)0x7fff001fef18 = v15373;

    // 0x141077535: push rbp
    *(uint8_t*)0x7fff001feda7 = t821;
    *(uint8_t*)0x7fff001feda6 = t822;
    *(uint8_t*)0x7fff001feda5 = t823;
    *(uint8_t*)0x7fff001feda4 = t824;
    *(uint8_t*)0x7fff001feda3 = t825;
    *(uint8_t*)0x7fff001feda2 = t826;
    *(uint8_t*)0x7fff001feda1 = t827;
    *(uint64_t*)0x7fff001feda0 = v15505;

    // 0x141077539: push rax
    *(uint64_t*)0x7fff001fed98 = v15495;

    // 0x14107757b: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141077595: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x6a81;

    // 0x1410775a5: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410775b2: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x6a81;

    // 0x1410775d1: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410775d7: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15635;

    // 0x1410775de: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15667;

    // 0x1410775e2: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t828;
    *(uint8_t*)0x7fff001fedfe = t829;
    *(uint8_t*)0x7fff001fedfd = t830;
    *(uint8_t*)0x7fff001fedfc = t831;
    *(uint8_t*)0x7fff001fedfb = t832;
    *(uint8_t*)0x7fff001fedfa = t833;
    *(uint8_t*)0x7fff001fedf9 = t834;
    *(uint64_t*)0x7fff001fedf8 = v15616;

    // 0x1410775e7: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t835;
    *(uint8_t*)0x7fff001fef1e = t836;
    *(uint8_t*)0x7fff001fef1d = t837;
    *(uint8_t*)0x7fff001fef1c = t838;
    *(uint8_t*)0x7fff001fef1b = t839;
    *(uint8_t*)0x7fff001fef1a = t840;
    *(uint8_t*)0x7fff001fef19 = t841;
    *(uint64_t*)0x7fff001fef18 = v15580;

    // 0x14018e73c: push rbp
    *(uint8_t*)0x7fff001feda7 = t842;
    *(uint8_t*)0x7fff001feda6 = t843;
    *(uint8_t*)0x7fff001feda5 = t844;
    *(uint8_t*)0x7fff001feda4 = t845;
    *(uint8_t*)0x7fff001feda3 = t846;
    *(uint8_t*)0x7fff001feda2 = t847;
    *(uint8_t*)0x7fff001feda1 = t848;
    *(uint64_t*)0x7fff001feda0 = v15712;

    // 0x14018e740: push rax
    *(uint64_t*)0x7fff001fed98 = v15702;

    // 0x14018e782: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14018e79c: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x48f;

    // 0x14018e7ac: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14018e7b9: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x48f;

    // 0x14018e7d8: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14018e7de: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15842;

    // 0x14018e7e5: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15874;

    // 0x14018e7e9: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t849;
    *(uint8_t*)0x7fff001fedfe = t850;
    *(uint8_t*)0x7fff001fedfd = t851;
    *(uint8_t*)0x7fff001fedfc = t852;
    *(uint8_t*)0x7fff001fedfb = t853;
    *(uint8_t*)0x7fff001fedfa = t854;
    *(uint8_t*)0x7fff001fedf9 = t855;
    *(uint64_t*)0x7fff001fedf8 = v15823;

    // 0x14018e7ee: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t856;
    *(uint8_t*)0x7fff001fef1e = t857;
    *(uint8_t*)0x7fff001fef1d = t858;
    *(uint8_t*)0x7fff001fef1c = t859;
    *(uint8_t*)0x7fff001fef1b = t860;
    *(uint8_t*)0x7fff001fef1a = t861;
    *(uint8_t*)0x7fff001fef19 = t862;
    *(uint64_t*)0x7fff001fef18 = v15787;

    // 0x14014e38d: push rbp
    *(uint8_t*)0x7fff001feda7 = t863;
    *(uint8_t*)0x7fff001feda6 = t864;
    *(uint8_t*)0x7fff001feda5 = t865;
    *(uint8_t*)0x7fff001feda4 = t866;
    *(uint8_t*)0x7fff001feda3 = t867;
    *(uint8_t*)0x7fff001feda2 = t868;
    *(uint8_t*)0x7fff001feda1 = t869;
    *(uint64_t*)0x7fff001feda0 = v15919;

    // 0x14014e391: push rax
    *(uint64_t*)0x7fff001fed98 = v15909;

    // 0x14014e3d3: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014e3ed: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x51c8;

    // 0x14014e3fd: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14014e40a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x51c8;

    // 0x14014e429: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14014e42f: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16049;

    // 0x14014e436: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16081;

    // 0x14014e43a: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t870;
    *(uint8_t*)0x7fff001fedfe = t871;
    *(uint8_t*)0x7fff001fedfd = t872;
    *(uint8_t*)0x7fff001fedfc = t873;
    *(uint8_t*)0x7fff001fedfb = t874;
    *(uint8_t*)0x7fff001fedfa = t875;
    *(uint8_t*)0x7fff001fedf9 = t876;
    *(uint64_t*)0x7fff001fedf8 = v16030;

    // 0x14014e43f: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t877;
    *(uint8_t*)0x7fff001fef1e = t878;
    *(uint8_t*)0x7fff001fef1d = t879;
    *(uint8_t*)0x7fff001fef1c = t880;
    *(uint8_t*)0x7fff001fef1b = t881;
    *(uint8_t*)0x7fff001fef1a = t882;
    *(uint8_t*)0x7fff001fef19 = t883;
    *(uint64_t*)0x7fff001fef18 = v15994;

    // 0x14011357b: push rbp
    *(uint8_t*)0x7fff001feda7 = t884;
    *(uint8_t*)0x7fff001feda6 = t885;
    *(uint8_t*)0x7fff001feda5 = t886;
    *(uint8_t*)0x7fff001feda4 = t887;
    *(uint8_t*)0x7fff001feda3 = t888;
    *(uint8_t*)0x7fff001feda2 = t889;
    *(uint8_t*)0x7fff001feda1 = t890;
    *(uint64_t*)0x7fff001feda0 = v16126;

    // 0x14011357f: push rax
    *(uint64_t*)0x7fff001fed98 = v16116;

    // 0x1401135c1: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401135db: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x443;

    // 0x1401135eb: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401135f8: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x443;

    // 0x140113617: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14011361d: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16256;

    // 0x140113624: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16288;

    // 0x140113628: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t891;
    *(uint8_t*)0x7fff001fedfe = t892;
    *(uint8_t*)0x7fff001fedfd = t893;
    *(uint8_t*)0x7fff001fedfc = t894;
    *(uint8_t*)0x7fff001fedfb = t895;
    *(uint8_t*)0x7fff001fedfa = t896;
    *(uint8_t*)0x7fff001fedf9 = t897;
    *(uint64_t*)0x7fff001fedf8 = v16237;

    // 0x14011362d: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t898;
    *(uint8_t*)0x7fff001fef1e = t899;
    *(uint8_t*)0x7fff001fef1d = t900;
    *(uint8_t*)0x7fff001fef1c = t901;
    *(uint8_t*)0x7fff001fef1b = t902;
    *(uint8_t*)0x7fff001fef1a = t903;
    *(uint8_t*)0x7fff001fef19 = t904;
    *(uint64_t*)0x7fff001fef18 = v16201;

    // 0x14013f4eb: push rbp
    *(uint8_t*)0x7fff001feda7 = t905;
    *(uint8_t*)0x7fff001feda6 = t906;
    *(uint8_t*)0x7fff001feda5 = t907;
    *(uint8_t*)0x7fff001feda4 = t908;
    *(uint8_t*)0x7fff001feda3 = t909;
    *(uint8_t*)0x7fff001feda2 = t910;
    *(uint8_t*)0x7fff001feda1 = t911;
    *(uint64_t*)0x7fff001feda0 = v16333;

    // 0x14013f4ef: push rax
    *(uint64_t*)0x7fff001fed98 = v16323;

    // 0x14013f531: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013f54b: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x3d28;

    // 0x14013f55b: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14013f568: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x3d28;

    // 0x14013f587: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14013f58d: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16463;

    // 0x14013f594: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16495;

    // 0x14013f598: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t912;
    *(uint8_t*)0x7fff001fedfe = t913;
    *(uint8_t*)0x7fff001fedfd = t914;
    *(uint8_t*)0x7fff001fedfc = t915;
    *(uint8_t*)0x7fff001fedfb = t916;
    *(uint8_t*)0x7fff001fedfa = t917;
    *(uint8_t*)0x7fff001fedf9 = t918;
    *(uint64_t*)0x7fff001fedf8 = v16444;

    // 0x14013f59d: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t919;
    *(uint8_t*)0x7fff001fef1e = t920;
    *(uint8_t*)0x7fff001fef1d = t921;
    *(uint8_t*)0x7fff001fef1c = t922;
    *(uint8_t*)0x7fff001fef1b = t923;
    *(uint8_t*)0x7fff001fef1a = t924;
    *(uint8_t*)0x7fff001fef19 = t925;
    *(uint64_t*)0x7fff001fef18 = v16408;

    // 0x142543a1d: push rbp
    *(uint8_t*)0x7fff001feda7 = t926;
    *(uint8_t*)0x7fff001feda6 = t927;
    *(uint8_t*)0x7fff001feda5 = t928;
    *(uint8_t*)0x7fff001feda4 = t929;
    *(uint8_t*)0x7fff001feda3 = t930;
    *(uint8_t*)0x7fff001feda2 = t931;
    *(uint8_t*)0x7fff001feda1 = t932;
    *(uint64_t*)0x7fff001feda0 = v16540;

    // 0x142543a21: push rax
    *(uint64_t*)0x7fff001fed98 = v16530;

    // 0x142543a63: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142543a7d: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xfb51;

    // 0x142543a8d: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142543a9a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xfb51;

    // 0x142543ab9: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142543abf: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16670;

    // 0x142543ac6: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16702;

    // 0x142543aca: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t933;
    *(uint8_t*)0x7fff001fedfe = t934;
    *(uint8_t*)0x7fff001fedfd = t935;
    *(uint8_t*)0x7fff001fedfc = t936;
    *(uint8_t*)0x7fff001fedfb = t937;
    *(uint8_t*)0x7fff001fedfa = t938;
    *(uint8_t*)0x7fff001fedf9 = t939;
    *(uint64_t*)0x7fff001fedf8 = v16651;

    // 0x142543acf: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t940;
    *(uint8_t*)0x7fff001fef1e = t941;
    *(uint8_t*)0x7fff001fef1d = t942;
    *(uint8_t*)0x7fff001fef1c = t943;
    *(uint8_t*)0x7fff001fef1b = t944;
    *(uint8_t*)0x7fff001fef1a = t945;
    *(uint8_t*)0x7fff001fef19 = t946;
    *(uint64_t*)0x7fff001fef18 = v16615;

    // 0x142b1ce22: push rbp
    *(uint8_t*)0x7fff001feda7 = t947;
    *(uint8_t*)0x7fff001feda6 = t948;
    *(uint8_t*)0x7fff001feda5 = t949;
    *(uint8_t*)0x7fff001feda4 = t950;
    *(uint8_t*)0x7fff001feda3 = t951;
    *(uint8_t*)0x7fff001feda2 = t952;
    *(uint8_t*)0x7fff001feda1 = t953;
    *(uint64_t*)0x7fff001feda0 = v16747;

    // 0x142b1ce26: push rax
    *(uint64_t*)0x7fff001fed98 = v16737;

    // 0x142b1ce68: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b1ce82: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x8eee;

    // 0x142b1ce92: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b1ce9f: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x8eee;

    // 0x142b1cebe: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b1cec4: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16877;

    // 0x142b1cecb: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16909;

    // 0x142b1cecf: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t954;
    *(uint8_t*)0x7fff001fedfe = t955;
    *(uint8_t*)0x7fff001fedfd = t956;
    *(uint8_t*)0x7fff001fedfc = t957;
    *(uint8_t*)0x7fff001fedfb = t958;
    *(uint8_t*)0x7fff001fedfa = t959;
    *(uint8_t*)0x7fff001fedf9 = t960;
    *(uint64_t*)0x7fff001fedf8 = v16858;

    // 0x142b1ced4: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t961;
    *(uint8_t*)0x7fff001fef1e = t962;
    *(uint8_t*)0x7fff001fef1d = t963;
    *(uint8_t*)0x7fff001fef1c = t964;
    *(uint8_t*)0x7fff001fef1b = t965;
    *(uint8_t*)0x7fff001fef1a = t966;
    *(uint8_t*)0x7fff001fef19 = t967;
    *(uint64_t*)0x7fff001fef18 = v16822;

    // 0x141358b93: push rbp
    *(uint8_t*)0x7fff001feda7 = t968;
    *(uint8_t*)0x7fff001feda6 = t969;
    *(uint8_t*)0x7fff001feda5 = t970;
    *(uint8_t*)0x7fff001feda4 = t971;
    *(uint8_t*)0x7fff001feda3 = t972;
    *(uint8_t*)0x7fff001feda2 = t973;
    *(uint8_t*)0x7fff001feda1 = t974;
    *(uint64_t*)0x7fff001feda0 = v16954;

    // 0x141358b97: push rax
    *(uint64_t*)0x7fff001fed98 = v16944;

    // 0x141358bd9: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141358bf3: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xc125;

    // 0x141358c03: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141358c10: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xc125;

    // 0x141358c2f: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141358c35: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17084;

    // 0x141358c3c: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v17116;

    // 0x141358c40: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t975;
    *(uint8_t*)0x7fff001fedfe = t976;
    *(uint8_t*)0x7fff001fedfd = t977;
    *(uint8_t*)0x7fff001fedfc = t978;
    *(uint8_t*)0x7fff001fedfb = t979;
    *(uint8_t*)0x7fff001fedfa = t980;
    *(uint8_t*)0x7fff001fedf9 = t981;
    *(uint64_t*)0x7fff001fedf8 = v17065;

    // 0x141358c45: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t982;
    *(uint8_t*)0x7fff001fef1e = t983;
    *(uint8_t*)0x7fff001fef1d = t984;
    *(uint8_t*)0x7fff001fef1c = t985;
    *(uint8_t*)0x7fff001fef1b = t986;
    *(uint8_t*)0x7fff001fef1a = t987;
    *(uint8_t*)0x7fff001fef19 = t988;
    *(uint64_t*)0x7fff001fef18 = v17029;

    // 0x14015a20e: push rbp
    *(uint8_t*)0x7fff001feda7 = t989;
    *(uint8_t*)0x7fff001feda6 = t990;
    *(uint8_t*)0x7fff001feda5 = t991;
    *(uint8_t*)0x7fff001feda4 = t992;
    *(uint8_t*)0x7fff001feda3 = t993;
    *(uint8_t*)0x7fff001feda2 = t994;
    *(uint8_t*)0x7fff001feda1 = t995;
    *(uint64_t*)0x7fff001feda0 = v17161;

    // 0x14015a212: push rax
    *(uint64_t*)0x7fff001fed98 = v17151;

    // 0x14015a24d: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14015a265: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x5e2d;

    // 0x14015a275: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14015a282: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x5e2d;

    // 0x14015a2a1: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14015a2a7: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17289;

    // 0x14015a2ae: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v17321;

    // 0x14015a2b2: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t996;
    *(uint8_t*)0x7fff001fedfe = t997;
    *(uint8_t*)0x7fff001fedfd = t998;
    *(uint8_t*)0x7fff001fedfc = t999;
    *(uint8_t*)0x7fff001fedfb = t1000;
    *(uint8_t*)0x7fff001fedfa = t1001;
    *(uint8_t*)0x7fff001fedf9 = t1002;
    *(uint64_t*)0x7fff001fedf8 = v17270;

    // 0x14015a2b7: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fef18 = v17209;

    // 0x140ef9681: cmp dword ptr [r8 + 0x128], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef9696: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1003;
    *(uint8_t*)0x7fff001fedfe = t1004;
    *(uint8_t*)0x7fff001fedfd = t1005;
    *(uint8_t*)0x7fff001fedfc = t1006;
    *(uint8_t*)0x7fff001fedfb = t1007;
    *(uint8_t*)0x7fff001fedfa = t1008;
    *(uint8_t*)0x7fff001fedf9 = t1009;
    *(uint64_t*)0x7fff001fedf8 = v17409;

    // 0x140ef96a7: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee37 = t1010;
    *(uint8_t*)0x7fff001fee36 = t1011;
    *(uint8_t*)0x7fff001fee35 = t1012;
    *(uint8_t*)0x7fff001fee34 = t1013;
    *(uint8_t*)0x7fff001fee33 = t1014;
    *(uint8_t*)0x7fff001fee32 = t1015;
    *(uint8_t*)0x7fff001fee31 = t1016;
    *(uint64_t*)0x7fff001fee30 = v17422;

    // 0x140ef96af: mov qword ptr [r12 + 0xd0], rdx
    *(uint64_t*)0x7fff001fee80 = v17426;

    // 0x140ef96bb: mov qword ptr [r12 + 0xd8], rsi
    *(uint64_t*)0x7fff001fee88 = v17424;

    // 0x140ef96c3: mov qword ptr [r12 + 0x148], r10
    *(uint64_t*)0x7fff001feef8 = v17450;

    // 0x141200e89: mov qword ptr [rcx + 0x48], 0
    *(uint64_t*)0x7fff001fefb8 = 0x0;

    // 0x141200eac: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1017;
    *(uint8_t*)0x7fff001fedfe = t1018;
    *(uint8_t*)0x7fff001fedfd = t1019;
    *(uint8_t*)0x7fff001fedfc = t1020;
    *(uint8_t*)0x7fff001fedfb = t1021;
    *(uint8_t*)0x7fff001fedfa = t1022;
    *(uint8_t*)0x7fff001fedf9 = t1023;
    *(uint64_t*)0x7fff001fedf8 = v17513;

    // 0x141200eb1: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001fee37 = t1024;
    *(uint8_t*)0x7fff001fee36 = t1025;
    *(uint8_t*)0x7fff001fee35 = t1026;
    *(uint8_t*)0x7fff001fee34 = t1027;
    *(uint8_t*)0x7fff001fee33 = t1028;
    *(uint8_t*)0x7fff001fee32 = t1029;
    *(uint8_t*)0x7fff001fee31 = t1030;
    *(uint64_t*)0x7fff001fee30 = v17511;

    // 0x141200eb9: movups xmmword ptr [r12 + 0xd0], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x141200ec2: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001feeff = t1031;
    *(uint8_t*)0x7fff001feefe = t1032;
    *(uint8_t*)0x7fff001feefd = t1033;
    *(uint8_t*)0x7fff001feefc = t1034;
    *(uint8_t*)0x7fff001feefb = t1035;
    *(uint8_t*)0x7fff001feefa = t1036;
    *(uint8_t*)0x7fff001feef9 = t1037;
    *(uint64_t*)0x7fff001feef8 = v17507;

    // 0x141200eca: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef07 = t1038;
    *(uint8_t*)0x7fff001fef06 = t1039;
    *(uint8_t*)0x7fff001fef05 = t1040;
    *(uint8_t*)0x7fff001fef04 = t1041;
    *(uint8_t*)0x7fff001fef03 = t1042;
    *(uint8_t*)0x7fff001fef02 = t1043;
    *(uint8_t*)0x7fff001fef01 = t1044;
    *(uint64_t*)0x7fff001fef00 = v17509;

    // 0x141200ed2: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fef47 = t1045;
    *(uint8_t*)0x7fff001fef46 = t1046;
    *(uint8_t*)0x7fff001fef45 = t1047;
    *(uint8_t*)0x7fff001fef44 = t1048;
    *(uint8_t*)0x7fff001fef43 = t1049;
    *(uint8_t*)0x7fff001fef42 = t1050;
    *(uint8_t*)0x7fff001fef41 = t1051;
    *(uint64_t*)0x7fff001fef40 = v17515;

    // 0x141200eed: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fef50 = v17602;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v17624;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1052;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v17592;
    *(uint8_t*)0x7fff001fefd6 = v17593;
    *(uint8_t*)0x7fff001fefd5 = v17594;
    *(uint8_t*)0x7fff001fefd4 = v17595;
    *(uint8_t*)0x7fff001fefd3 = v17596;
    *(uint8_t*)0x7fff001fefd2 = v17597;
    *(uint8_t*)0x7fff001fefd1 = v17598;
    *(uint8_t*)0x7fff001fefcf = v17581;
    *(uint8_t*)0x7fff001fefce = v17582;
    *(uint8_t*)0x7fff001fefcd = v17583;
    *(uint8_t*)0x7fff001fefcc = v17584;
    *(uint8_t*)0x7fff001fefcb = v17585;
    *(uint8_t*)0x7fff001fefca = v17586;
    *(uint8_t*)0x7fff001fefc9 = v17587;
    *(uint128_t*)0x7fff001fefc8 = v17650;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1053;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v13106;
    *(uint8_t*)0x7fff001fef96 = v13107;
    *(uint8_t*)0x7fff001fef95 = v13108;
    *(uint8_t*)0x7fff001fef94 = v13109;
    *(uint8_t*)0x7fff001fef93 = v13110;
    *(uint8_t*)0x7fff001fef92 = v13111;
    *(uint8_t*)0x7fff001fef91 = v13112;
    *(uint8_t*)0x7fff001fef8f = v17570;
    *(uint8_t*)0x7fff001fef8e = v17571;
    *(uint8_t*)0x7fff001fef8d = v17572;
    *(uint8_t*)0x7fff001fef8c = v17573;
    *(uint8_t*)0x7fff001fef8b = v17574;
    *(uint8_t*)0x7fff001fef8a = v17575;
    *(uint8_t*)0x7fff001fef89 = v17576;
    *(uint128_t*)0x7fff001fef88 = v17771;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1054;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v17559;
    *(uint8_t*)0x7fff001fef86 = v17560;
    *(uint8_t*)0x7fff001fef85 = v17561;
    *(uint8_t*)0x7fff001fef84 = v17562;
    *(uint8_t*)0x7fff001fef83 = v17563;
    *(uint8_t*)0x7fff001fef82 = v17564;
    *(uint8_t*)0x7fff001fef81 = v17565;
    *(uint8_t*)0x7fff001fef7f = v13075;
    *(uint8_t*)0x7fff001fef7e = v13076;
    *(uint8_t*)0x7fff001fef7d = v13077;
    *(uint8_t*)0x7fff001fef7c = v13078;
    *(uint8_t*)0x7fff001fef7b = v13079;
    *(uint8_t*)0x7fff001fef7a = v13080;
    *(uint8_t*)0x7fff001fef79 = v13081;
    *(uint128_t*)0x7fff001fef78 = v17802;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = v12060;
    *(uint8_t*)0x7fff001fef56 = v12061;
    *(uint8_t*)0x7fff001fef55 = v12062;
    *(uint8_t*)0x7fff001fef54 = v12063;
    *(uint8_t*)0x7fff001fef53 = v12064;
    *(uint8_t*)0x7fff001fef52 = v12065;
    *(uint8_t*)0x7fff001fef51 = v12066;
    *(uint8_t*)0x7fff001fef4f = v12041;
    *(uint8_t*)0x7fff001fef4e = v12042;
    *(uint8_t*)0x7fff001fef4d = v12043;
    *(uint8_t*)0x7fff001fef4c = v12044;
    *(uint8_t*)0x7fff001fef4b = v12045;
    *(uint8_t*)0x7fff001fef4a = v12046;
    *(uint8_t*)0x7fff001fef49 = v12047;
    *(uint128_t*)0x7fff001fef48 = v12948;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = v12019;
    *(uint8_t*)0x7fff001fef36 = v12020;
    *(uint8_t*)0x7fff001fef35 = v12021;
    *(uint8_t*)0x7fff001fef34 = v12022;
    *(uint8_t*)0x7fff001fef33 = v12023;
    *(uint8_t*)0x7fff001fef32 = v12024;
    *(uint8_t*)0x7fff001fef31 = v12025;
    *(uint8_t*)0x7fff001fef2f = v12008;
    *(uint8_t*)0x7fff001fef2e = v12009;
    *(uint8_t*)0x7fff001fef2d = v12010;
    *(uint8_t*)0x7fff001fef2c = v12011;
    *(uint8_t*)0x7fff001fef2b = v12012;
    *(uint8_t*)0x7fff001fef2a = v12013;
    *(uint8_t*)0x7fff001fef29 = v12014;
    *(uint128_t*)0x7fff001fef28 = v12871;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1055;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v13589;
    *(uint8_t*)0x7fff001fef26 = v13590;
    *(uint8_t*)0x7fff001fef25 = v13591;
    *(uint8_t*)0x7fff001fef24 = v13592;
    *(uint8_t*)0x7fff001fef23 = v13593;
    *(uint8_t*)0x7fff001fef22 = v13594;
    *(uint8_t*)0x7fff001fef21 = v13595;
    *(uint8_t*)0x7fff001fef1f = v12844;
    *(uint8_t*)0x7fff001fef1e = v12845;
    *(uint8_t*)0x7fff001fef1d = v12846;
    *(uint8_t*)0x7fff001fef1c = v12847;
    *(uint8_t*)0x7fff001fef1b = v12848;
    *(uint8_t*)0x7fff001fef1a = v12849;
    *(uint8_t*)0x7fff001fef19 = v12850;
    *(uint128_t*)0x7fff001fef18 = v17983;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1056;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v12607;
    *(uint8_t*)0x7fff001feec6 = v12608;
    *(uint8_t*)0x7fff001feec5 = v12609;
    *(uint8_t*)0x7fff001feec4 = v12610;
    *(uint8_t*)0x7fff001feec3 = v12611;
    *(uint8_t*)0x7fff001feec2 = v12612;
    *(uint8_t*)0x7fff001feec1 = v12613;
    *(uint8_t*)0x7fff001feebf = v17529;
    *(uint8_t*)0x7fff001feebe = v17530;
    *(uint8_t*)0x7fff001feebd = v17531;
    *(uint8_t*)0x7fff001feebc = v17532;
    *(uint8_t*)0x7fff001feebb = v17533;
    *(uint8_t*)0x7fff001feeba = v17534;
    *(uint8_t*)0x7fff001feeb9 = v17535;
    *(uint128_t*)0x7fff001feeb8 = v18164;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1057;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v17518;
    *(uint8_t*)0x7fff001fee86 = v17519;
    *(uint8_t*)0x7fff001fee85 = v17520;
    *(uint8_t*)0x7fff001fee84 = v17521;
    *(uint8_t*)0x7fff001fee83 = v17522;
    *(uint8_t*)0x7fff001fee82 = v17523;
    *(uint8_t*)0x7fff001fee81 = v17524;
    *(uint8_t*)0x7fff001fee7f = v12462;
    *(uint8_t*)0x7fff001fee7e = v12463;
    *(uint8_t*)0x7fff001fee7d = v12464;
    *(uint8_t*)0x7fff001fee7c = v12465;
    *(uint8_t*)0x7fff001fee7b = v12466;
    *(uint8_t*)0x7fff001fee7a = v12467;
    *(uint8_t*)0x7fff001fee79 = v12468;
    *(uint128_t*)0x7fff001fee78 = v18285;
    *(uint128_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = v11660;
    *(uint8_t*)0x7fff001fee66 = v11661;
    *(uint8_t*)0x7fff001fee65 = v11662;
    *(uint8_t*)0x7fff001fee64 = v11663;
    *(uint8_t*)0x7fff001fee63 = v11664;
    *(uint8_t*)0x7fff001fee62 = v11665;
    *(uint8_t*)0x7fff001fee61 = v11666;
    *(uint8_t*)0x7fff001fee5f = v11641;
    *(uint8_t*)0x7fff001fee5e = v11642;
    *(uint8_t*)0x7fff001fee5d = v11643;
    *(uint8_t*)0x7fff001fee5c = v11644;
    *(uint8_t*)0x7fff001fee5b = v11645;
    *(uint8_t*)0x7fff001fee5a = v11646;
    *(uint8_t*)0x7fff001fee59 = v11647;
    *(uint128_t*)0x7fff001fee58 = v12373;
    *(uint128_t*)0x7fff001fee48 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x7fff001ff048;

    // 0x1400102c2: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t1058;
    *(uint8_t*)0x7fff001fef36 = t1059;
    *(uint8_t*)0x7fff001fef35 = t1060;
    *(uint8_t*)0x7fff001fef34 = t1061;
    *(uint8_t*)0x7fff001fef33 = t1062;
    *(uint8_t*)0x7fff001fef32 = t1063;
    *(uint8_t*)0x7fff001fef31 = t1064;
    *(uint64_t*)0x7fff001fef30 = v18456;

    // 0x1403ca642: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca647;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v18494;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t1065;
    *(uint8_t*)0x7fff001fee76 = t1066;
    *(uint8_t*)0x7fff001fee75 = t1067;
    *(uint8_t*)0x7fff001fee74 = t1068;
    *(uint8_t*)0x7fff001fee73 = t1069;
    *(uint8_t*)0x7fff001fee72 = t1070;
    *(uint8_t*)0x7fff001fee71 = t1071;
    *(uint64_t*)0x7fff001fee70 = v18500;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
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
    *(uint64_t*)0x7fff001fee88 = v18504;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1072;
    *(uint8_t*)0x7fff001fee96 = t1073;
    *(uint8_t*)0x7fff001fee95 = t1074;
    *(uint8_t*)0x7fff001fee94 = t1075;
    *(uint8_t*)0x7fff001fee93 = t1076;
    *(uint8_t*)0x7fff001fee92 = t1077;
    *(uint8_t*)0x7fff001fee91 = t1078;
    *(uint64_t*)0x7fff001fee90 = v18506;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t1079;
    *(uint8_t*)0x7fff001feece = t1080;
    *(uint8_t*)0x7fff001feecd = t1081;
    *(uint8_t*)0x7fff001feecc = t1082;
    *(uint8_t*)0x7fff001feecb = t1083;
    *(uint8_t*)0x7fff001feeca = t1084;
    *(uint8_t*)0x7fff001feec9 = t1085;
    *(uint64_t*)0x7fff001feec8 = v18514;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v18526;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v18769;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v18783;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v18817;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v18830;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1086;
    *(uint8_t*)0x7fff001fee26 = t1087;
    *(uint8_t*)0x7fff001fee25 = t1088;
    *(uint8_t*)0x7fff001fee24 = t1089;
    *(uint8_t*)0x7fff001fee23 = t1090;
    *(uint8_t*)0x7fff001fee22 = t1091;
    *(uint8_t*)0x7fff001fee21 = t1092;
    *(uint64_t*)0x7fff001fee20 = v18544;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v18892;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t1093;
    *(uint8_t*)0x7fff001fef2e = t1094;
    *(uint8_t*)0x7fff001fef2d = t1095;
    *(uint8_t*)0x7fff001fef2c = t1096;
    *(uint8_t*)0x7fff001fef2b = t1097;
    *(uint8_t*)0x7fff001fef2a = t1098;
    *(uint8_t*)0x7fff001fef29 = t1099;
    *(uint64_t*)0x7fff001fef28 = v18524;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xef;
    *(uint64_t*)0x7fff001fef30 = v18908;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1100;
    *(uint8_t*)0x7fff001fef3e = t1101;
    *(uint8_t*)0x7fff001fef3d = t1102;
    *(uint8_t*)0x7fff001fef3c = t1103;
    *(uint8_t*)0x7fff001fef3b = t1104;
    *(uint8_t*)0x7fff001fef3a = t1105;
    *(uint8_t*)0x7fff001fef39 = t1106;
    *(uint64_t*)0x7fff001fef38 = v18528;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1107;
    *(uint8_t*)0x7fff001fef46 = t1108;
    *(uint8_t*)0x7fff001fef45 = t1109;
    *(uint8_t*)0x7fff001fef44 = t1110;
    *(uint8_t*)0x7fff001fef43 = t1111;
    *(uint8_t*)0x7fff001fef42 = t1112;
    *(uint8_t*)0x7fff001fef41 = t1113;
    *(uint64_t*)0x7fff001fef40 = v18530;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v18532;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t1114;
    *(uint8_t*)0x7fff001fef66 = t1115;
    *(uint8_t*)0x7fff001fef65 = t1116;
    *(uint8_t*)0x7fff001fef64 = t1117;
    *(uint8_t*)0x7fff001fef63 = t1118;
    *(uint8_t*)0x7fff001fef62 = t1119;
    *(uint8_t*)0x7fff001fef61 = t1120;
    *(uint64_t*)0x7fff001fef60 = v18536;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v18538;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1121;
    *(uint8_t*)0x7fff001fef96 = t1122;
    *(uint8_t*)0x7fff001fef95 = t1123;
    *(uint8_t*)0x7fff001fef94 = t1124;
    *(uint8_t*)0x7fff001fef93 = t1125;
    *(uint8_t*)0x7fff001fef92 = t1126;
    *(uint8_t*)0x7fff001fef91 = t1127;
    *(uint64_t*)0x7fff001fef90 = v18905;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1128;
    *(uint8_t*)0x7fff001fef9e = t1129;
    *(uint8_t*)0x7fff001fef9d = t1130;
    *(uint8_t*)0x7fff001fef9c = t1131;
    *(uint8_t*)0x7fff001fef9b = t1132;
    *(uint8_t*)0x7fff001fef9a = t1133;
    *(uint8_t*)0x7fff001fef99 = t1134;
    *(uint64_t*)0x7fff001fef98 = v18546;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18550;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ca651: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v19179;

    // 0x14221a558: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v19212;

    // 0x14221a569: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xec;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0xb0;
    *(uint8_t*)0x7fff001fefdc = 0x34;
    *(uint8_t*)0x7fff001fefdb = 0x91;
    *(uint8_t*)0x7fff001fefda = 0xbe;
    *(uint8_t*)0x7fff001fefd9 = 0x9e;
    *(uint64_t*)0x7fff001fefd8 = v19233;

    // 0x1412c7d0b: push rbp
    *(uint8_t*)0x7fff001fee37 = t1114;
    *(uint8_t*)0x7fff001fee36 = t1115;
    *(uint8_t*)0x7fff001fee35 = t1116;
    *(uint8_t*)0x7fff001fee34 = t1117;
    *(uint8_t*)0x7fff001fee33 = t1118;
    *(uint8_t*)0x7fff001fee32 = t1119;
    *(uint8_t*)0x7fff001fee31 = t1120;
    *(uint64_t*)0x7fff001fee30 = v18536;

    // 0x1412c7d1a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xd4;
    *(uint8_t*)0x7fff001fed5e = 0xa1;
    *(uint8_t*)0x7fff001fed5d = 0x28;
    *(uint8_t*)0x7fff001fed5c = 0xd8;
    *(uint8_t*)0x7fff001fed5b = 0xe0;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0x5;
    *(uint64_t*)0x7fff001fed58 = v19294;

    // 0x1412c7d26: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v19307;

    // 0x1412c7d32: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1135;
    *(uint8_t*)0x7fff001fed8e = t1136;
    *(uint8_t*)0x7fff001fed8d = t1137;
    *(uint8_t*)0x7fff001fed8c = t1138;
    *(uint8_t*)0x7fff001fed8b = t1139;
    *(uint8_t*)0x7fff001fed8a = t1140;
    *(uint8_t*)0x7fff001fed89 = t1141;
    *(uint64_t*)0x7fff001fed88 = v19320;

    // 0x1412c7d62: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x97506d6453542447;

    // 0x1412c7d69: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v19363;

    // 0x1412c7d7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x97506d6453542448;

    // 0x1412c7d8d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xfd;
    *(uint64_t*)0x7fff001fee18 = v19397;

    // 0x1412c7da9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t1142;
    *(uint8_t*)0x7fff001fed76 = t1143;
    *(uint8_t*)0x7fff001fed75 = t1144;
    *(uint8_t*)0x7fff001fed74 = t1145;
    *(uint8_t*)0x7fff001fed73 = t1146;
    *(uint8_t*)0x7fff001fed72 = t1147;
    *(uint8_t*)0x7fff001fed71 = t1148;
    *(uint64_t*)0x7fff001fed70 = v19434;

    // 0x1412c7dc5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v19469;

    // 0x1412c7dd4: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t1149;
    *(uint8_t*)0x7fff001fece6 = t1150;
    *(uint8_t*)0x7fff001fece5 = t1151;
    *(uint8_t*)0x7fff001fece4 = t1152;
    *(uint8_t*)0x7fff001fece3 = t1153;
    *(uint8_t*)0x7fff001fece2 = t1154;
    *(uint8_t*)0x7fff001fece1 = t1155;
    *(uint64_t*)0x7fff001fece0 = v19482;

    // 0x1412c7de3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xef;
    *(uint64_t*)0x7fff001fed68 = v19495;

    // 0x1412c7df2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v19508;

    // 0x1412c7e01: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v19521;

    // 0x1412c7e10: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v19534;

    // 0x1412c7ed6: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0xec;
    *(uint8_t*)0x7fff001fedd6 = 0xa8;
    *(uint8_t*)0x7fff001fedd5 = 0xb0;
    *(uint8_t*)0x7fff001fedd4 = 0x34;
    *(uint8_t*)0x7fff001fedd3 = 0x91;
    *(uint8_t*)0x7fff001fedd2 = 0xbe;
    *(uint8_t*)0x7fff001fedd1 = 0x9e;
    *(uint64_t*)0x7fff001fedd0 = v19335;

    // 0x1412c7ee7: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v19758;

    // 0x1412c7f39: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa896d656435c5ef5;

    // 0x1412c7f58: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v19333;

    // 0x1412c7f63: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19451;

    // 0x1412c7fed: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x1c;
    *(uint64_t*)0x7fff001fedc0 = v19963;

    // 0x1412c8078: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5a1939f431aff87d;

    // 0x1412c8096: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20273;

    // 0x1412c8139: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v20401;

    // 0x1412c8162: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v20446;

    // 0x1412c8196: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v20598;

    // 0x1412c81d7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v20676;

    // 0x1412c81e8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20698;

    // 0x1412c82eb: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v19175;

    // 0x1412c8325: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v20941;

    // 0x1412c835e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v21041;

    // 0x1412c83ce: cmp r14, rax
    *(bytes<0>*)<sym> = 0x334c079c75e846b6;

    // 0x1412c83de: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21278;

    // 0x1412c841e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x53;
    *(uint8_t*)0x7fff001fed82 = 0x1e;
    *(uint8_t*)0x7fff001fed81 = 0x1c;
    *(uint64_t*)0x7fff001fed80 = v21373;

    // 0x1412c859b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c8670: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22005;

    // 0x1412c8699: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v22050;

    // 0x1412c86f8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c86fe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x53;
    *(uint8_t*)0x7fff001fedba = 0x1e;
    *(uint8_t*)0x7fff001fedb9 = 0x1c;
    *(uint64_t*)0x7fff001fedb8 = v22262;

    // 0x1412c8710: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v22279;

    // 0x1412c8762: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x1b;
    *(uint8_t*)0x7fff001fecc1 = 0xd;
    *(uint64_t*)0x7fff001fecc0 = v22362;

    // 0x1412c87c3: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x88;
    *(uint8_t*)0x7fff001feda6 = 0x1;
    *(uint8_t*)0x7fff001feda5 = 0xcb;
    *(uint8_t*)0x7fff001feda4 = 0x6c;
    *(uint8_t*)0x7fff001feda3 = 0x4a;
    *(uint8_t*)0x7fff001feda2 = 0xce;
    *(uint8_t*)0x7fff001feda1 = 0x9e;
    *(uint64_t*)0x7fff001feda0 = v22478;

    // 0x1412c87d5: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xbe;
    *(uint8_t*)0x7fff001fedce = 0xd7;
    *(uint8_t*)0x7fff001fedcd = 0xe;
    *(uint8_t*)0x7fff001fedcc = 0x3c;
    *(uint8_t*)0x7fff001fedcb = 0x20;
    *(uint8_t*)0x7fff001fedca = 0x3;
    *(uint8_t*)0x7fff001fedc9 = 0x86;
    *(uint64_t*)0x7fff001fedc8 = v22507;

    // 0x1412c88f2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe8796f0588558345;

    // 0x1412c8902: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22840;

    // 0x1412c8932: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xee;
    *(uint8_t*)0x7fff001fedae = 0xcc;
    *(uint8_t*)0x7fff001fedad = 0x68;
    *(uint8_t*)0x7fff001fedac = 0x72;
    *(uint8_t*)0x7fff001fedab = 0xcd;
    *(uint8_t*)0x7fff001fedaa = 0x5f;
    *(uint8_t*)0x7fff001feda9 = 0x13;
    *(uint64_t*)0x7fff001feda8 = v22909;

    // 0x1412c8992: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x2;
    *(uint8_t*)0x7fff001fedee = 0x5a;
    *(uint8_t*)0x7fff001feded = 0xf;
    *(uint8_t*)0x7fff001fedec = 0xe8;
    *(uint8_t*)0x7fff001fedeb = 0xcf;
    *(uint8_t*)0x7fff001fedea = 0xfc;
    *(uint8_t*)0x7fff001fede9 = 0xb3;
    *(uint64_t*)0x7fff001fede8 = v23017;

    // 0x1412c89b3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xae;
    *(uint8_t*)0x7fff001fecf6 = 0x14;
    *(uint8_t*)0x7fff001fecf5 = 0x65;
    *(uint8_t*)0x7fff001fecf4 = 0xca;
    *(uint8_t*)0x7fff001fecf3 = 0x65;
    *(uint8_t*)0x7fff001fecf2 = 0x72;
    *(uint8_t*)0x7fff001fecf1 = 0xdb;
    *(uint64_t*)0x7fff001fecf0 = v23063;

    // 0x1412c89ba: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0xad;
    *(uint8_t*)0x7fff001fecee = 0xf8;
    *(uint8_t*)0x7fff001feced = 0x34;
    *(uint8_t*)0x7fff001fecec = 0x54;
    *(uint8_t*)0x7fff001feceb = 0x6e;
    *(uint8_t*)0x7fff001fecea = 0xba;
    *(uint8_t*)0x7fff001fece9 = 0x69;
    *(uint64_t*)0x7fff001fece8 = v23008;

    // 0x1412c8ae8: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23430;

    // 0x1412c8b3b: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v23530;

    // 0x1412c8b53: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x5f;
    *(uint8_t*)0x7fff001fedb6 = 0x6;
    *(uint8_t*)0x7fff001fedb5 = 0xd5;
    *(uint8_t*)0x7fff001fedb4 = 0x26;
    *(uint8_t*)0x7fff001fedb3 = 0x5d;
    *(uint8_t*)0x7fff001fedb2 = 0x67;
    *(uint8_t*)0x7fff001fedb1 = 0x2;
    *(uint64_t*)0x7fff001fedb0 = v23568;

    // 0x1412c8ba6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23550;

    // 0x1412c8bb0: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x30;
    *(uint8_t*)0x7fff001fecfe = 0x49;
    *(uint8_t*)0x7fff001fecfd = 0xd1;
    *(uint8_t*)0x7fff001fecfc = 0xbf;
    *(uint8_t*)0x7fff001fecfb = 0x4b;
    *(uint8_t*)0x7fff001fecfa = 0x6;
    *(uint8_t*)0x7fff001fecf9 = 0x81;
    *(uint64_t*)0x7fff001fecf8 = v23695;

    // 0x1412c8bff: and r9d, 0x51dc9
    *(bytes<0>*)<sym> = t1156;

    // 0x1412c8c06: cmp rsi, rdi
    *(bytes<0>*)<sym> = t1157;

    // 0x1412c8c09: adc r15d, 0
    *(bytes<0>*)<sym> = t1158;

    // 0x1412c8c10: cmp rsi, rax
    *(bytes<0>*)<sym> = t1159;

    // 0x1412c8c13: sbb r15d, r9d
    *(bytes<0>*)<sym> = t1160;

    // 0x1412c8c16: add r15d, 0x28ee4
    *(bytes<0>*)<sym> = t1161;

    // 0x1412c8c26: test r8, r8
    *(bytes<0>*)<sym> = v23365;

    // 0x1412c8c3a: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = 0x30;
    *(uint8_t*)0x7fff001fee46 = 0x49;
    *(uint8_t*)0x7fff001fee45 = 0xd1;
    *(uint8_t*)0x7fff001fee44 = 0xbf;
    *(uint8_t*)0x7fff001fee43 = 0x4b;
    *(uint8_t*)0x7fff001fee42 = 0x6;
    *(uint8_t*)0x7fff001fee41 = 0x81;
    *(uint64_t*)0x7fff001fee40 = v23703;

    // 0x1412c8c40: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v23904;

    // 0x1412c8c58: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1162;
    *(uint8_t*)0x7fff001fee4e = t1163;
    *(uint8_t*)0x7fff001fee4d = t1164;
    *(uint8_t*)0x7fff001fee4c = t1165;
    *(uint8_t*)0x7fff001fee4b = t1166;
    *(uint8_t*)0x7fff001fee4a = t1167;
    *(uint8_t*)0x7fff001fee49 = t1168;
    *(uint64_t*)0x7fff001fee48 = v23936;
```
