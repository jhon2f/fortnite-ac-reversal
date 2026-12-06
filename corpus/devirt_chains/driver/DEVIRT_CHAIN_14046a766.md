# Devirtualized pseudocode — chain driver_14046a766

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046a766` |
| seed | `0x9f14ed29e2a10026` |
| insns_emulated | `3704` |
| expected_insns | `1034` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b3d6333f4072b5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 946 |
| raw mem_writes | 6638 |
| stmts after lifting | 2452 |
| constant-only writes before fold | 1251 |
| constant-only writes after fold  | 1251 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 632 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x8b3d6333f405e55
   rcx = 0x200
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8b3d6333f4072b7
```

## CSE common sub-expressions

```
    t1 = (v4669 ^ v4665)
    t2 = (v4671 * v4665)
    t3 = (v4682 >> 0x3c)
    t4 = (v4691 >> 0x20)
    t5 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
    t6 = (v4700 ^ v4678)
    t7 = (v4716 ^ v4714)
    t8 = (v4718 * v4714)
    t9 = (v4729 >> 0x3c)
   t10 = (v4738 >> 0x20)
   t11 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t12 = (v4707 * v4665)
   t13 = (v4747 ^ v4725)
   t14 = (v4758 * v4714)
   t15 = (v4754 ^ v4765)
   t16 = (v4778 ^ v4776)
   t17 = (v4780 * v4776)
   t18 = (v4791 >> 0x3c)
   t19 = (v4800 >> 0x20)
   t20 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t21 = (v4816 + v4769)
   t22 = (v4809 ^ v4787)
   t23 = (v4826 * v4776)
   t24 = (v4833 ^ v4765)
   t25 = (v4844 ^ v4837)
   t26 = (v4855 ^ v4853)
   t27 = (v4857 * v4853)
   t28 = (v4868 >> 0x3c)
   t29 = (v4877 >> 0x20)
   t30 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t31 = (v4886 ^ v4864)
   t32 = (v4893 * v4853)
   t33 = (v4900 ^ v4765)
   t34 = (v4911 ^ v4904)
   t35 = (v4913 | v4846)
   t36 = concat(0x0, ((v4932 == 1) ? 0x1 : 0x0))
   t37 = (v4938 ^ v4936)
   t38 = (v4940 * v4936)
   t39 = (v4951 >> 0x3c)
   t40 = (v4960 >> 0x20)
   t41 = (v4962 >> (zext<64>(extract<7:0>(v4953)) & 0x3f))
   t42 = (v4969 ^ v4947)
   t43 = (v4976 * v4936)
   t44 = (v4983 ^ v4765)
   t45 = concat(0x0, ((v5009 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5013)
   t47 = (v5014 * v4818)
   t48 = (v5029 ^ v5025)
   t49 = (v5031 * v5025)
   t50 = (v5042 >> 0x3c)
   t51 = (v5051 >> 0x20)
   t52 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
   t53 = (v5069 ^ v5067)
   t54 = (v5071 * v5067)
   t55 = (v5082 >> 0x3c)
   t56 = (v5091 >> 0x20)
   t57 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t58 = (v5060 ^ v5038)
   t59 = (v5107 * v5025)
   t60 = (v5100 ^ v5078)
   t61 = (v5118 * v5067)
   t62 = (v5125 ^ v5114)
   t63 = (v5136 ^ v5129)
   t64 = (v5160 ^ v5158)
   t65 = (v5162 * v5158)
   t66 = (v5173 >> 0x3c)
   t67 = (v5182 >> 0x20)
   t68 = (v5184 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
   t69 = (v5191 ^ v5169)
   t70 = (v5198 * v5158)
   t71 = (v5205 ^ v5114)
   t72 = (v5216 ^ v5209)
   t73 = (v5282 - v5021)
   t74 = (v5284 + 0x2895e)
   t75 = (v5304 | v5225)
   t76 = concat(extract<63:8>(v5145), ((v5311 == 1) ? 0x1 : 0x0))
   t77 = (v5317 ^ v5315)
   t78 = (v5319 * v5315)
   t79 = (v5330 >> 0x3c)
   t80 = (v5339 >> 0x20)
   t81 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
   t82 = (v5348 ^ v5326)
   t83 = (v5355 * v5315)
   t84 = concat(extract<63:8>(v5145), (((v5311 == 1) ? 0x1 : 0x0) & 0x1))
   t85 = (v5362 ^ v5114)
   t86 = (v5380 ^ v5373)
   t87 = concat(0x0, ((v5387 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5405)
   t89 = zext<?>(v5408)
   t90 = (v5429 ^ v5427)
   t91 = (v5431 * v5427)
   t92 = (v5442 >> 0x3c)
   t93 = (v5451 >> 0x20)
   t94 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t95 = (v5460 ^ v5438)
   t96 = (v5467 * v5427)
   t97 = (v5474 ^ v5114)
   t98 = (v5485 + v5021)
   t99 = (v5021 + v5300)
  t100 = (v5478 - v5506)
  t101 = (v5522 + v5514)
  t102 = (v5524 * v5409)
  t103 = (v5506 + v5636)
  t104 = (v5670 - v5662)
  t105 = concat(extract<63:8>(v5636), 0x0)
  t106 = (v5945 - v5662)
  t107 = (v5952 - v5960)
  t108 = (v5970 + v5962)
  t109 = zext<?>(v5980)
  t110 = concat(extract<63:8>(v5981), 0x0)
  t111 = (v6001 ^ v5997)
  t112 = (v6003 * v5997)
  t113 = (v6014 >> 0x3c)
  t114 = (v6023 >> 0x20)
  t115 = (v6025 >> (zext<64>(extract<7:0>(v6016)) & 0x3f))
  t116 = (v6074 + v5662)
  t117 = (v6095 - v6087)
  t118 = (v6032 ^ v6010)
  t119 = (v6105 * v5997)
  t120 = (v6118 ^ v6116)
  t121 = (v6122 * v6116)
  t122 = (v6133 >> 0x3c)
  t123 = (v6142 >> 0x20)
  t124 = (v6144 >> (zext<64>(extract<7:0>(v6135)) & 0x3f))
  t125 = (v6151 ^ v6129)
  t126 = (v6158 * v6116)
  t127 = (v6112 ^ v6165)
  t128 = concat(0x0, ((v6221 == 1) ? 0x1 : 0x0))
  t129 = (v6227 ^ v6225)
  t130 = (v6229 * v6225)
  t131 = (v6240 >> 0x3c)
  t132 = (v6249 >> 0x20)
  t133 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
  t134 = (v6258 ^ v6236)
  t135 = (v6271 * v6225)
  t136 = (v6278 ^ v6165)
  t137 = concat(0x9b8e18f090533b, ((v6297 == 1) ? 0x1 : 0x0))
  t138 = (v6307 ^ v6305)
  t139 = (v6309 * v6305)
  t140 = (v6320 >> 0x3c)
  t141 = (v6329 >> 0x20)
  t142 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
  t143 = (v6338 ^ v6316)
  t144 = (v6345 * v6305)
  t145 = zext<?>(v6356)
  t146 = concat(extract<63:8>(v6357), (((v6221 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v6357), ((((v6221 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & 0x1))
  t148 = (v6352 ^ v6165)
  t149 = concat(0x0, ((v6395 == 1) ? 0x1 : 0x0))
  t150 = (v6120 ^ v6518)
  t151 = (v6520 * v6518)
  t152 = (v6531 >> 0x3c)
  t153 = (v6540 >> 0x20)
  t154 = (v6542 >> (zext<64>(extract<7:0>(v6533)) & 0x3f))
  t155 = (v6549 ^ v6527)
  t156 = (v6556 * v6518)
  t157 = (v6563 ^ v6165)
  t158 = (v6574 - v5662)
  t159 = (v6576 - v5693)
  t160 = (v6592 - v6195)
  t161 = (v6608 + v6600)
  t162 = (v5300 + v5487)
  t163 = (v6618 + v5636)
  t164 = (v6626 + v6074)
  t165 = (v6634 + v6195)
  t166 = (v6650 + v6642)
  t167 = zext<?>(v6661)
  t168 = zext<?>(v6664)
  t169 = (v6610 * v6665)
  t170 = (v6652 + v6672)
  t171 = (v6699 - v6697)
  t172 = concat(extract<63:8>(v6665), 0x0)
  t173 = concat(extract<63:8>(v6665), 0xf4)
  t174 = (v6744 - v6697)
  t175 = (v6767 + v6759)
  t176 = (v6777 | v6792)
  t177 = (v6769 * v6794)
  t178 = (v6809 + v6801)
  t179 = (v6845 - v6852)
  t180 = (v6862 + v6854)
  t181 = (v6864 * v6794)
  t182 = (v6872 + v6852)
  t183 = (v6945 | v5409)
  t184 = (v6947 | v6779)
  t185 = (v6965 | v6927)
  t186 = (v6899 * v6972)
  t187 = (v6995 * v6972)
  t188 = (v7030 * v6972)
  t189 = concat(extract<63:8>(v6779), 0x0)
  t190 = zext<?>(v7103)
  t191 = concat(0x0, (((v6395 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)))
  t192 = concat(0x0, ((((v6395 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & 0x1))
  t193 = zext<?>(v7168)
  t194 = zext<?>(v7171)
  t195 = zext<?>(v7179)
  t196 = zext<?>(v7187)
  t197 = -(v7275)
  t198 = (v7277 * v6794)
  t199 = (v7285 + v7275)
  t200 = (v7309 * v7301)
  t201 = (v7297 + v7311)
  t202 = (v7323 - v7315)
  t203 = (v7301 - v7311)
  t204 = (v7345 - v7315)
  t205 = (v7315 + v7333)
  t206 = (v7363 - v7333)
  t207 = (v7347 - v7333)
  t208 = (v7387 + v7411)
  t209 = (v7403 - v7411)
  t210 = (v7423 * v7431)
  t211 = (v7433 + v7415)
  t212 = (v7449 * v6972)
  t213 = (v7471 | v5218)
  t214 = (v7480 - v7482)
  t215 = (v7473 | v5138)
  t216 = concat(extract<63:8>(v7469), ((v7508 == 0) ? 0x1 : 0x0))
  t217 = concat(extract<63:8>(v7469), (((v7508 == 0) ? 0x1 : 0x0) & 0xf4))
  t218 = zext<?>(v7683)
  t219 = (v7684 | v7431)
  t220 = (v7686 | v6927)
  t221 = (v7693 * v7484)
  t222 = (v7700 + v7482)
  t223 = (v7727 * v6972)
  t224 = (v7762 * v6972)
  t225 = (v7797 * v6972)
  t226 = -(v7828)
  t227 = (v7830 * v6794)
  t228 = (v7838 + v7828)
  t229 = (v6567 + v2805)
  t230 = (v7879 + v7871)
  t231 = (v7881 * v7431)
  t232 = (v7948 + v5487)
  t233 = (v7975 * v7977)
  t234 = (v7977 * v7983)
  t235 = (v7989 + v7985)
  t236 = (v7985 - v7999)
  t237 = (v8011 + v8003)
  t238 = (v8003 - v8021)
  t239 = (v8035 + v8033)
  t240 = (v8037 * v7893)
  t241 = (v7979 + v7946)
  t242 = (v8049 + v7999)
  t243 = (v8057 + v8021)
  t244 = (v8065 + v8045)
  t245 = (v8081 + v8073)
  t246 = (v8083 + v6678)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v2818)
  t332 = extract<55:48>(v2818)
  t333 = extract<47:40>(v2818)
  t334 = extract<39:32>(v2818)
  t335 = extract<31:24>(v2818)
  t336 = extract<23:16>(v2818)
  t337 = extract<15:8>(v2818)
  t338 = extract<63:56>(v2831)
  t339 = extract<55:48>(v2831)
  t340 = extract<47:40>(v2831)
  t341 = extract<39:32>(v2831)
  t342 = extract<31:24>(v2831)
  t343 = extract<23:16>(v2831)
  t344 = extract<15:8>(v2831)
  t345 = extract<63:56>(v2857)
  t346 = extract<55:48>(v2857)
  t347 = extract<47:40>(v2857)
  t348 = extract<39:32>(v2857)
  t349 = extract<31:24>(v2857)
  t350 = extract<23:16>(v2857)
  t351 = extract<15:8>(v2857)
  t352 = extract<63:56>(v2957)
  t353 = extract<55:48>(v2957)
  t354 = extract<47:40>(v2957)
  t355 = extract<39:32>(v2957)
  t356 = extract<31:24>(v2957)
  t357 = extract<23:16>(v2957)
  t358 = extract<15:8>(v2957)
  t359 = extract<63:56>(v3009)
  t360 = extract<55:48>(v3009)
  t361 = extract<47:40>(v3009)
  t362 = extract<39:32>(v3009)
  t363 = extract<31:24>(v3009)
  t364 = extract<23:16>(v3009)
  t365 = extract<15:8>(v3009)
  t366 = extract<63:56>(v3024)
  t367 = extract<55:48>(v3024)
  t368 = extract<47:40>(v3024)
  t369 = extract<39:32>(v3024)
  t370 = extract<31:24>(v3024)
  t371 = extract<23:16>(v3024)
  t372 = extract<15:8>(v3024)
  t373 = extract<63:56>(v3037)
  t374 = extract<55:48>(v3037)
  t375 = extract<47:40>(v3037)
  t376 = extract<39:32>(v3037)
  t377 = extract<31:24>(v3037)
  t378 = extract<23:16>(v3037)
  t379 = extract<15:8>(v3037)
  t380 = extract<63:56>(v3050)
  t381 = extract<55:48>(v3050)
  t382 = extract<47:40>(v3050)
  t383 = extract<39:32>(v3050)
  t384 = extract<31:24>(v3050)
  t385 = extract<23:16>(v3050)
  t386 = extract<15:8>(v3050)
  t387 = extract<63:56>(v3063)
  t388 = extract<55:48>(v3063)
  t389 = extract<47:40>(v3063)
  t390 = extract<39:32>(v3063)
  t391 = extract<31:24>(v3063)
  t392 = extract<23:16>(v3063)
  t393 = extract<15:8>(v3063)
  t394 = extract<63:56>(v3076)
  t395 = extract<55:48>(v3076)
  t396 = extract<47:40>(v3076)
  t397 = extract<39:32>(v3076)
  t398 = extract<31:24>(v3076)
  t399 = extract<23:16>(v3076)
  t400 = extract<15:8>(v3076)
  t401 = extract<63:56>(v3089)
  t402 = extract<55:48>(v3089)
  t403 = extract<47:40>(v3089)
  t404 = extract<39:32>(v3089)
  t405 = extract<31:24>(v3089)
  t406 = extract<23:16>(v3089)
  t407 = extract<15:8>(v3089)
  t408 = (v4987 - v4994)
  t409 = (extract<31:0>(v5011) & extract<31:0>(v4934))
  t410 = extract<63:56>(v5138)
  t411 = extract<55:48>(v5138)
  t412 = extract<47:40>(v5138)
  t413 = extract<39:32>(v5138)
  t414 = extract<31:24>(v5138)
  t415 = extract<23:16>(v5138)
  t416 = extract<15:8>(v5138)
  t417 = extract<63:56>(v5218)
  t418 = extract<55:48>(v5218)
  t419 = extract<47:40>(v5218)
  t420 = extract<39:32>(v5218)
  t421 = extract<31:24>(v5218)
  t422 = extract<23:16>(v5218)
  t423 = extract<15:8>(v5218)
  t424 = extract<63:56>(v5382)
  t425 = extract<55:48>(v5382)
  t426 = extract<47:40>(v5382)
  t427 = extract<39:32>(v5382)
  t428 = extract<31:24>(v5382)
  t429 = extract<23:16>(v5382)
  t430 = extract<15:8>(v5382)
  t431 = (((v5311 == 1) ? 0x1 : 0x0) & 0x1)
  t432 = zext<?>(v5404)
  t433 = (extract<31:0>(v5402) & v5405)
  t434 = extract<63:56>(v5409)
  t435 = extract<55:48>(v5409)
  t436 = extract<47:40>(v5409)
  t437 = extract<39:32>(v5409)
  t438 = extract<31:24>(v5408)
  t439 = extract<23:16>(v5408)
  t440 = extract<15:8>(v5408)
  t441 = extract<63:56>(v5487)
  t442 = extract<55:48>(v5487)
  t443 = extract<47:40>(v5487)
  t444 = extract<39:32>(v5487)
  t445 = extract<31:24>(v5487)
  t446 = extract<23:16>(v5487)
  t447 = extract<15:8>(v5487)
  t448 = extract<63:56>(v5636)
  t449 = extract<55:48>(v5636)
  t450 = extract<47:40>(v5636)
  t451 = extract<39:32>(v5636)
  t452 = extract<31:24>(v5636)
  t453 = extract<23:16>(v5636)
  t454 = extract<15:8>(v5636)
  t455 = extract<63:56>(v5693)
  t456 = extract<55:48>(v5693)
  t457 = extract<47:40>(v5693)
  t458 = extract<39:32>(v5693)
  t459 = extract<31:24>(v5693)
  t460 = extract<23:16>(v5693)
  t461 = extract<15:8>(v5693)
  t462 = extract<31:0>(v5799)
  t463 = extract<63:56>(v6074)
  t464 = extract<55:48>(v6074)
  t465 = extract<47:40>(v6074)
  t466 = extract<39:32>(v6074)
  t467 = extract<31:24>(v6074)
  t468 = extract<23:16>(v6074)
  t469 = extract<15:8>(v6074)
  t470 = (v6199 - v6206)
  t471 = (v6282 - v6289)
  t472 = ((v6297 == 1) ? 0x1 : 0x0)
  t473 = extract<31:0>(v6223)
  t474 = (v6373 - v6380)
  t475 = ((((v6221 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & 0x1)
  t476 = zext<?>(v6660)
  t477 = (v6661 & extract<31:0>(v6516))
  t478 = extract<63:56>(v6678)
  t479 = extract<55:48>(v6678)
  t480 = extract<47:40>(v6678)
  t481 = extract<39:32>(v6678)
  t482 = extract<31:24>(v6678)
  t483 = extract<23:16>(v6678)
  t484 = extract<15:8>(v6678)
  t485 = extract<63:56>(v6676)
  t486 = extract<55:48>(v6676)
  t487 = extract<47:40>(v6676)
  t488 = extract<39:32>(v6676)
  t489 = extract<31:24>(v6664)
  t490 = extract<23:16>(v6664)
  t491 = extract<15:8>(v6664)
  t492 = extract<63:56>(v6794)
  t493 = extract<55:48>(v6794)
  t494 = extract<47:40>(v6794)
  t495 = extract<39:32>(v6794)
  t496 = extract<31:24>(v6794)
  t497 = extract<23:16>(v6794)
  t498 = extract<15:8>(v6794)
  t499 = extract<63:56>(v6824)
  t500 = extract<55:48>(v6824)
  t501 = extract<47:40>(v6824)
  t502 = extract<39:32>(v6824)
  t503 = extract<31:24>(v6824)
  t504 = extract<23:16>(v6824)
  t505 = extract<15:8>(v6824)
  t506 = extract<63:56>(v6876)
  t507 = extract<55:48>(v6876)
  t508 = extract<47:40>(v6876)
  t509 = extract<39:32>(v6876)
  t510 = extract<31:24>(v6876)
  t511 = extract<23:16>(v6876)
  t512 = extract<15:8>(v6876)
  t513 = extract<63:56>(v6947)
  t514 = extract<55:48>(v6947)
  t515 = extract<47:40>(v6947)
  t516 = extract<39:32>(v6947)
  t517 = extract<31:24>(v6947)
  t518 = extract<23:16>(v6947)
  t519 = extract<15:8>(v6947)
  t520 = extract<63:56>(v7007)
  t521 = extract<55:48>(v7007)
  t522 = extract<47:40>(v7007)
  t523 = extract<39:32>(v7007)
  t524 = extract<31:24>(v7007)
  t525 = extract<23:16>(v7007)
  t526 = extract<15:8>(v7007)
  t527 = extract<63:56>(v7042)
  t528 = extract<55:48>(v7042)
  t529 = extract<47:40>(v7042)
  t530 = extract<39:32>(v7042)
  t531 = extract<31:24>(v7042)
  t532 = extract<23:16>(v7042)
  t533 = extract<15:8>(v7042)
  t534 = extract<31:0>(v7096)
  t535 = ((((v6395 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & 0x1)
  t536 = zext<?>(v7167)
  t537 = (extract<31:0>(v6223) & v7168)
  t538 = (v7171 | v5408)
  t539 = (v7179 | 0x1)
  t540 = extract<63:56>(v7529)
  t541 = extract<55:48>(v7529)
  t542 = extract<47:40>(v7529)
  t543 = extract<39:32>(v7529)
  t544 = extract<31:24>(v7529)
  t545 = extract<23:16>(v7529)
  t546 = extract<15:8>(v7529)
  t547 = extract<63:56>(v7542)
  t548 = extract<55:48>(v7542)
  t549 = extract<47:40>(v7542)
  t550 = extract<39:32>(v7542)
  t551 = extract<31:24>(v7542)
  t552 = extract<23:16>(v7542)
  t553 = extract<15:8>(v7542)
  t554 = extract<63:56>(v7555)
  t555 = extract<55:48>(v7555)
  t556 = extract<47:40>(v7555)
  t557 = extract<39:32>(v7555)
  t558 = extract<31:24>(v7555)
  t559 = extract<23:16>(v7555)
  t560 = extract<15:8>(v7555)
  t561 = extract<63:56>(v6983)
  t562 = extract<55:48>(v6983)
  t563 = extract<47:40>(v6983)
  t564 = extract<39:32>(v6983)
  t565 = extract<31:24>(v6983)
  t566 = extract<23:16>(v6983)
  t567 = extract<15:8>(v6983)
  t568 = extract<63:56>(v7579)
  t569 = extract<55:48>(v7579)
  t570 = extract<47:40>(v7579)
  t571 = extract<39:32>(v7579)
  t572 = extract<31:24>(v7579)
  t573 = extract<23:16>(v7579)
  t574 = extract<15:8>(v7579)
  t575 = extract<63:56>(v7592)
  t576 = extract<55:48>(v7592)
  t577 = extract<47:40>(v7592)
  t578 = extract<39:32>(v7592)
  t579 = extract<31:24>(v7592)
  t580 = extract<23:16>(v7592)
  t581 = extract<15:8>(v7592)
  t582 = extract<63:56>(v7289)
  t583 = extract<55:48>(v7289)
  t584 = extract<47:40>(v7289)
  t585 = extract<39:32>(v7289)
  t586 = extract<31:24>(v7289)
  t587 = extract<23:16>(v7289)
  t588 = extract<15:8>(v7289)
  t589 = extract<63:56>(v7437)
  t590 = extract<55:48>(v7437)
  t591 = extract<47:40>(v7437)
  t592 = extract<39:32>(v7437)
  t593 = extract<31:24>(v7437)
  t594 = extract<23:16>(v7437)
  t595 = extract<15:8>(v7437)
  t596 = extract<63:56>(v7469)
  t597 = extract<55:48>(v7469)
  t598 = extract<47:40>(v7469)
  t599 = extract<39:32>(v7469)
  t600 = extract<31:24>(v7469)
  t601 = extract<23:16>(v7469)
  t602 = extract<15:8>(v7469)
  t603 = (((v7508 == 0) ? 0x1 : 0x0) & 0xf4)
  t604 = zext<?>(v7682)
  t605 = extract<63:56>(v7704)
  t606 = extract<55:48>(v7704)
  t607 = extract<47:40>(v7704)
  t608 = extract<39:32>(v7704)
  t609 = extract<31:24>(v7704)
  t610 = extract<23:16>(v7704)
  t611 = extract<15:8>(v7704)
  t612 = extract<63:56>(v7739)
  t613 = extract<55:48>(v7739)
  t614 = extract<47:40>(v7739)
  t615 = extract<39:32>(v7739)
  t616 = extract<31:24>(v7739)
  t617 = extract<23:16>(v7739)
  t618 = extract<15:8>(v7739)
  t619 = extract<63:56>(v7774)
  t620 = extract<55:48>(v7774)
  t621 = extract<47:40>(v7774)
  t622 = extract<39:32>(v7774)
  t623 = extract<31:24>(v7774)
  t624 = extract<23:16>(v7774)
  t625 = extract<15:8>(v7774)
  t626 = extract<63:56>(v7809)
  t627 = extract<55:48>(v7809)
  t628 = extract<47:40>(v7809)
  t629 = extract<39:32>(v7809)
  t630 = extract<31:24>(v7809)
  t631 = extract<23:16>(v7809)
  t632 = extract<15:8>(v7809)
  t633 = extract<63:56>(v7842)
  t634 = extract<55:48>(v7842)
  t635 = extract<47:40>(v7842)
  t636 = extract<39:32>(v7842)
  t637 = extract<31:24>(v7842)
  t638 = extract<23:16>(v7842)
  t639 = extract<15:8>(v7842)
  t640 = extract<63:56>(v7895)
  t641 = extract<55:48>(v7895)
  t642 = extract<47:40>(v7895)
  t643 = extract<39:32>(v7895)
  t644 = extract<31:24>(v7895)
  t645 = extract<23:16>(v7895)
  t646 = extract<15:8>(v7895)
  t647 = extract<63:56>(v7956)
  t648 = extract<55:48>(v7956)
  t649 = extract<47:40>(v7956)
  t650 = extract<39:32>(v7956)
  t651 = extract<31:24>(v7956)
  t652 = extract<23:16>(v7956)
  t653 = extract<15:8>(v7956)
  t654 = extract<7:0>(v8157)
  t655 = (0x2 * extract<7:0>(v8157))
  t656 = (0x3 * extract<7:0>(v8157))
  t657 = (0x4 * extract<7:0>(v8157))
  t658 = (0x5 * extract<7:0>(v8157))
  t659 = (0x6 * extract<7:0>(v8157))
  t660 = (0x7 * extract<7:0>(v8157))
  t661 = (0x8 * extract<7:0>(v8157))
  t662 = (0x9 * extract<7:0>(v8157))
  t663 = (0xa * extract<7:0>(v8157))
  t664 = (0xb * extract<7:0>(v8157))
  t665 = (0xc * extract<7:0>(v8157))
  t666 = (0xd * extract<7:0>(v8157))
  t667 = (0xe * extract<7:0>(v8157))
  t668 = (0xf * extract<7:0>(v8157))
  t669 = (0x10 * extract<7:0>(v8157))
  t670 = (0x11 * extract<7:0>(v8157))
  t671 = (0x12 * extract<7:0>(v8157))
  t672 = (0x13 * extract<7:0>(v8157))
  t673 = (0x14 * extract<7:0>(v8157))
  t674 = (0x15 * extract<7:0>(v8157))
  t675 = (0x16 * extract<7:0>(v8157))
  t676 = (0x17 * extract<7:0>(v8157))
  t677 = (0x18 * extract<7:0>(v8157))
  t678 = (0x19 * extract<7:0>(v8157))
  t679 = (0x1a * extract<7:0>(v8157))
  t680 = (0x1b * extract<7:0>(v8157))
  t681 = (0x1c * extract<7:0>(v8157))
  t682 = (0x1d * extract<7:0>(v8157))
  t683 = (0x1e * extract<7:0>(v8157))
  t684 = (0x1f * extract<7:0>(v8157))
  t685 = (0x20 * extract<7:0>(v8157))
  t686 = (0x21 * extract<7:0>(v8157))
  t687 = (0x22 * extract<7:0>(v8157))
  t688 = (0x23 * extract<7:0>(v8157))
  t689 = (0x24 * extract<7:0>(v8157))
  t690 = (0x25 * extract<7:0>(v8157))
  t691 = (0x26 * extract<7:0>(v8157))
  t692 = (0x27 * extract<7:0>(v8157))
  t693 = (0x28 * extract<7:0>(v8157))
  t694 = (0x29 * extract<7:0>(v8157))
  t695 = (0x2a * extract<7:0>(v8157))
  t696 = (0x2b * extract<7:0>(v8157))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b1e7a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420c3fb5: mov rbp, rsp
    rbp = v2783;

    // 0x1420c3fbf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1420c3fca: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1420c3fd3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1420c3feb: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1420c3ff4: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1420c3ffc: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1420c4016: mov r8, rcx
    r8 = v2891;

    // 0x1420c4020: mov rax, r9
    rax = v2870;

    // 0x1420c4043: imul rdx, r8
    rdx = v2926;

    // 0x1420c4047: mov r11, r8
    r11 = v2893;

    // 0x1420c4059: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1420c4068: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1420c4095: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1420c40a4: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1420c40ac: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1420c40bb: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1420c40ca: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1420c40d9: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1420c40e8: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1420c40f7: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1420c4106: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x1420c4135: imul rax, r11
    rax = v3141;

    // 0x1420c4189: mov rcx, rsi
    rcx = v3241;

    // 0x1420c419c: imul rdi, rdx
    rdi = v3261;

    // 0x1420c41ea: imul rcx, rdx
    rcx = v3344;

    // 0x1420c4214: imul rdx, r11
    rdx = v3383;

    // 0x1420c4224: mov rdx, rbx
    rdx = v3022;

    // 0x1420c4227: mov r15, rbx
    r15 = v3022;

    // 0x1420c4234: mov r12, rbx
    r12 = v3022;

    // 0x1420c4245: mov rax, r8
    rax = v3470;

    // 0x1420c4253: mov r11, r14
    r11 = v3483;

    // 0x1420c4261: add r11, rdi
    r11 = v3496;

    // 0x1420c4264: mov rbx, r11
    rbx = v3500;

    // 0x1420c4267: add r11, rax
    r11 = v3476;

    // 0x1420c4287: add r13, r13
    r13 = v3536;

    // 0x1420c4294: add r11, rcx
    r11 = v3551;

    // 0x1420c4297: mov rcx, r11
    rcx = v3553;

    // 0x1420c429a: sub r11, r13
    r11 = v3553;

    // 0x1420c42b9: mov r15, rdx
    r15 = v3432;

    // 0x1420c42d7: mov r13, r10
    r13 = v2872;

    // 0x1420c42ea: mov r10, rax
    r10 = v3527;

    // 0x1420c433b: mov r14, rdx
    r14 = v3432;

    // 0x1420c4345: mov rcx, rdx
    rcx = v3432;

    // 0x1420c4356: mov rax, rcx
    rax = v3808;

    // 0x1420c435c: mov rdi, rax
    rdi = v3819;

    // 0x1420c4382: imul r11, qword ptr [rbp - 0x18]
    r11 = v3866;

    // 0x1420c43a1: add rax, rdi
    rax = v3824;

    // 0x1420c43b8: add r10, rax
    r10 = v3913;

    // 0x1420c43bb: add rdi, rdi
    rdi = v3906;

    // 0x1420c43be: mov rbx, r10
    rbx = v3915;

    // 0x1420c43c1: sub r10, rdi
    r10 = v3915;

    // 0x1420c43c4: mov rdi, rax
    rdi = v3888;

    // 0x1420c43da: mov r14, rax
    r14 = v3888;

    // 0x1420c4424: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4076;

    // 0x1420c443d: mov rcx, rsi
    rcx = v3241;

    // 0x1420c4450: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3228;

    // 0x1420c4457: imul rdx, r14
    rdx = v4146;

    // 0x1420c4472: mov rcx, rsi
    rcx = v3241;

    // 0x1420c4485: imul rdx, r14
    rdx = v4208;

    // 0x1420c44a3: mov rcx, rsi
    rcx = v3241;

    // 0x1420c44b6: imul rdx, r14
    rdx = v4268;

    // 0x1420c44d1: mov rcx, rsi
    rcx = v3241;

    // 0x1420c44e4: imul rdx, r14
    rdx = v4328;

    // 0x1420c44ff: mov rcx, rsi
    rcx = v3241;

    // 0x1420c4512: imul rdx, r14
    rdx = v4388;

    // 0x1420c452d: mov rcx, rsi
    rcx = v3241;

    // 0x1420c4540: imul rdx, r14
    rdx = v4448;

    // 0x1420c455b: mov rcx, rsi
    rcx = v3241;

    // 0x1420c456e: imul rdx, r14
    rdx = v4508;

    // 0x1420c4589: mov rcx, rsi
    rcx = v3241;

    // 0x1420c459c: imul rdx, r14
    rdx = v4568;

    // 0x1420c45ca: imul rcx, r14
    rcx = v4626;

    // 0x1420c45e2: mov r10, qword ptr [rbp - 0x48]
    r10 = v2857;

    // 0x1420c45e6: mov rdx, r10
    rdx = v4667;

    // 0x1420c45e9: xor rdx, rsi
    rdx = t1;

    // 0x1420c45ec: imul rdx, rsi
    rdx = t2;

    // 0x1420c45f0: mov rcx, rdx
    rcx = v4678;

    // 0x1420c45f3: shr rcx, 0x3c
    rcx = t3;

    // 0x1420c45f7: mov rdi, rdx
    rdi = v4678;

    // 0x1420c45fa: shr rdi, 0x20
    rdi = t4;

    // 0x1420c45fe: shr rdi, cl
    rdi = t5;

    // 0x1420c4601: xor rdi, rdx
    rdi = t6;

    // 0x1420c460e: mov r9, r10
    r9 = v4667;

    // 0x1420c4611: xor r9, r8
    r9 = t7;

    // 0x1420c4614: imul r9, r8
    r9 = t8;

    // 0x1420c4618: mov rcx, r9
    rcx = v4725;

    // 0x1420c461b: shr rcx, 0x3c
    rcx = t9;

    // 0x1420c461f: mov rdx, r9
    rdx = v4725;

    // 0x1420c4622: shr rdx, 0x20
    rdx = t10;

    // 0x1420c4626: shr rdx, cl
    rdx = t11;

    // 0x1420c4629: imul rdi, rsi
    rdi = t12;

    // 0x1420c462d: xor rdx, r9
    rdx = t13;

    // 0x1420c4630: imul rdx, r8
    rdx = t14;

    // 0x1420c4634: xor rdi, rdx
    rdi = t15;

    // 0x1420c4641: mov r9, r10
    r9 = v4667;

    // 0x1420c4644: xor r9, r8
    r9 = t16;

    // 0x1420c4647: imul r9, r8
    r9 = t17;

    // 0x1420c464b: mov rcx, r9
    rcx = v4787;

    // 0x1420c464e: shr rcx, 0x3c
    rcx = t18;

    // 0x1420c4652: mov r11, r9
    r11 = v4787;

    // 0x1420c4655: shr r11, 0x20
    r11 = t19;

    // 0x1420c4659: shr r11, cl
    r11 = t20;

    // 0x1420c4666: add rsi, rdi
    rsi = t21;

    // 0x1420c4669: xor r11, r9
    r11 = t22;

    // 0x1420c466c: imul r11, r8
    r11 = t23;

    // 0x1420c4670: xor r11, rdx
    r11 = t24;

    // 0x1420c467d: xor r8, r11
    r8 = t25;

    // 0x1420c468a: mov r9, r10
    r9 = v4667;

    // 0x1420c468d: xor r9, rdi
    r9 = t26;

    // 0x1420c4690: imul r9, rdi
    r9 = t27;

    // 0x1420c4694: mov rcx, r9
    rcx = v4864;

    // 0x1420c4697: shr rcx, 0x3c
    rcx = t28;

    // 0x1420c469b: mov r11, r9
    r11 = v4864;

    // 0x1420c469e: shr r11, 0x20
    r11 = t29;

    // 0x1420c46a2: shr r11, cl
    r11 = t30;

    // 0x1420c46a5: xor r11, r9
    r11 = t31;

    // 0x1420c46a8: imul r11, rdi
    r11 = t32;

    // 0x1420c46ac: xor r11, rdx
    r11 = t33;

    // 0x1420c46b9: xor rcx, r11
    rcx = t34;

    // 0x1420c46be: or rcx, r8
    rcx = t35;

    // 0x1420c46c1: sete dil
    rdi = t36;

    // 0x1420c46cf: mov r9, r10
    r9 = v4667;

    // 0x1420c46d2: xor r9, r8
    r9 = t37;

    // 0x1420c46d5: imul r9, r8
    r9 = t38;

    // 0x1420c46d9: mov rcx, r9
    rcx = v4947;

    // 0x1420c46dc: shr rcx, 0x3c
    rcx = t39;

    // 0x1420c46e0: mov r11, r9
    r11 = v4947;

    // 0x1420c46e3: shr r11, 0x20
    r11 = t40;

    // 0x1420c46e7: shr r11, cl
    r11 = t41;

    // 0x1420c46ea: xor r11, r9
    r11 = t42;

    // 0x1420c46ed: imul r11, r8
    r11 = t43;

    // 0x1420c46f1: xor r11, rdx
    r11 = t44;

    // 0x1420c4704: sete r15b
    r15 = t45;

    // 0x1420c4708: and r15d, edi
    r15 = t46;

    // 0x1420c470b: imul r15, rsi
    r15 = t47;

    // 0x1420c4719: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3063;

    // 0x1420c4720: mov rdi, r8
    rdi = v5027;

    // 0x1420c4723: xor rdi, rsi
    rdi = t48;

    // 0x1420c4726: imul rdi, rsi
    rdi = t49;

    // 0x1420c472a: mov rcx, rdi
    rcx = v5038;

    // 0x1420c472d: shr rcx, 0x3c
    rcx = t50;

    // 0x1420c4731: mov rdx, rdi
    rdx = v5038;

    // 0x1420c4734: shr rdx, 0x20
    rdx = t51;

    // 0x1420c4738: shr rdx, cl
    rdx = t52;

    // 0x1420c4745: mov r11, r8
    r11 = v5027;

    // 0x1420c4748: xor r11, r9
    r11 = t53;

    // 0x1420c474b: imul r11, r9
    r11 = t54;

    // 0x1420c474f: mov rcx, r11
    rcx = v5078;

    // 0x1420c4752: shr rcx, 0x3c
    rcx = t55;

    // 0x1420c4756: mov rbx, r11
    rbx = v5078;

    // 0x1420c4759: shr rbx, 0x20
    rbx = t56;

    // 0x1420c475d: shr rbx, cl
    rbx = t57;

    // 0x1420c4760: xor rdx, rdi
    rdx = t58;

    // 0x1420c4763: imul rdx, rsi
    rdx = t59;

    // 0x1420c4767: xor rbx, r11
    rbx = t60;

    // 0x1420c476a: imul rbx, r9
    rbx = t61;

    // 0x1420c476e: xor rbx, rdx
    rbx = t62;

    // 0x1420c477b: xor rcx, rbx
    rcx = t63;

    // 0x1420c477e: mov rbx, rcx
    rbx = v5138;

    // 0x1420c4792: mov rdi, r8
    rdi = v5027;

    // 0x1420c4795: xor rdi, rsi
    rdi = t64;

    // 0x1420c4798: imul rdi, rsi
    rdi = t65;

    // 0x1420c479c: mov rcx, rdi
    rcx = v5169;

    // 0x1420c479f: shr rcx, 0x3c
    rcx = t66;

    // 0x1420c47a3: mov r9, rdi
    r9 = v5169;

    // 0x1420c47a6: shr r9, 0x20
    r9 = t67;

    // 0x1420c47aa: shr r9, cl
    r9 = t68;

    // 0x1420c47ad: xor r9, rdi
    r9 = t69;

    // 0x1420c47b0: imul r9, rsi
    r9 = t70;

    // 0x1420c47b4: xor r9, rdx
    r9 = t71;

    // 0x1420c47c1: xor rcx, r9
    rcx = t72;

    // 0x1420c47c4: mov rdi, rcx
    rdi = v5218;

    // 0x1420c47f4: sub r11, r15
    r11 = t73;

    // 0x1420c47f7: add r11, 0x2895e
    r11 = t74;

    // 0x1420c47fe: imul r11, rax
    r11 = v5292;

    // 0x1420c4802: mov rcx, rbx
    rcx = v5145;

    // 0x1420c4805: or rcx, rdi
    rcx = t75;

    // 0x1420c4808: sete bl
    rbx = t76;

    // 0x1420c4815: mov rdi, r8
    rdi = v5027;

    // 0x1420c4818: xor rdi, rsi
    rdi = t77;

    // 0x1420c481b: imul rdi, rsi
    rdi = t78;

    // 0x1420c481f: mov rcx, rdi
    rcx = v5326;

    // 0x1420c4822: shr rcx, 0x3c
    rcx = t79;

    // 0x1420c4826: mov r9, rdi
    r9 = v5326;

    // 0x1420c4829: shr r9, 0x20
    r9 = t80;

    // 0x1420c482d: shr r9, cl
    r9 = t81;

    // 0x1420c4830: xor r9, rdi
    r9 = t82;

    // 0x1420c4833: imul r9, rsi
    r9 = t83;

    // 0x1420c4837: and bl, r14b
    rbx = t84;

    // 0x1420c483a: xor r9, rdx
    r9 = t85;

    // 0x1420c4847: xor rcx, r9
    rcx = t86;

    // 0x1420c4856: sete al
    rax = t87;

    // 0x1420c4859: movzx ecx, bl
    rcx = t88;

    // 0x1420c485c: and eax, ecx
    rax = t89;

    // 0x1420c486f: mov rdi, r8
    rdi = v5027;

    // 0x1420c4872: xor rdi, rsi
    rdi = t90;

    // 0x1420c4875: imul rdi, rsi
    rdi = t91;

    // 0x1420c4879: mov rcx, rdi
    rcx = v5438;

    // 0x1420c487c: shr rcx, 0x3c
    rcx = t92;

    // 0x1420c4880: mov r9, rdi
    r9 = v5438;

    // 0x1420c4883: shr r9, 0x20
    r9 = t93;

    // 0x1420c4887: shr r9, cl
    r9 = t94;

    // 0x1420c488a: xor r9, rdi
    r9 = t95;

    // 0x1420c488d: imul r9, rsi
    r9 = t96;

    // 0x1420c4891: xor r9, rdx
    r9 = t97;

    // 0x1420c4894: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2805;

    // 0x1420c489b: add rcx, r15
    rcx = t98;

    // 0x1420c48a5: add r15, r11
    r15 = t99;

    // 0x1420c48a8: sub r9, r15
    r9 = t100;

    // 0x1420c48b5: add r10, r9
    r10 = t101;

    // 0x1420c48c2: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3432;

    // 0x1420c48c9: mov rdi, r8
    rdi = v5534;

    // 0x1420c48cc: xor rdi, rsi
    rdi = v5532;

    // 0x1420c48d3: mov rcx, rdi
    rcx = v5545;

    // 0x1420c48da: mov rdx, rdi
    rdx = v5545;

    // 0x1420c48ee: mov rbx, r8
    rbx = v5534;

    // 0x1420c48f1: xor rbx, r9
    rbx = v5574;

    // 0x1420c48f8: mov rcx, rbx
    rcx = v5585;

    // 0x1420c48ff: mov r14, rbx
    r14 = v5585;

    // 0x1420c4917: imul r10, rax
    r10 = t102;

    // 0x1420c4925: mov r13, qword ptr [rbp - 0x18]
    r13 = v3304;

    // 0x1420c492c: add r15, r10
    r15 = t103;

    // 0x1420c4939: sub rsi, r15
    rsi = t104;

    // 0x1420c4946: imul rsi, rax
    rsi = v5672;

    // 0x1420c4970: mov rdi, r8
    rdi = v5534;

    // 0x1420c4973: xor rdi, rsi
    rdi = v5731;

    // 0x1420c497a: mov rcx, rdi
    rcx = v5742;

    // 0x1420c4981: mov r9, rdi
    r9 = v5742;

    // 0x1420c49a2: sete r10b
    r10 = t105;

    // 0x1420c49b4: mov rdi, r8
    rdi = v5534;

    // 0x1420c49b7: xor rdi, rsi
    rdi = v5805;

    // 0x1420c49be: mov rcx, rdi
    rcx = v5816;

    // 0x1420c49c5: mov r9, rdi
    r9 = v5816;

    // 0x1420c49cc: shr r9, cl
    r9 = v5831;

    // 0x1420c49f6: xor r8, rsi
    r8 = v5879;

    // 0x1420c49fd: mov rcx, r8
    rcx = v5888;

    // 0x1420c4a04: mov r14, r8
    r14 = v5888;

    // 0x1420c4a18: mov r9, qword ptr [rbp - 0x20]
    r9 = v3411;

    // 0x1420c4a1c: mov rax, qword ptr [rbp - 0x30]
    rax = v4106;

    // 0x1420c4a2e: sub r14, r15
    r14 = t106;

    // 0x1420c4a31: mov r8, qword ptr [rbp - 0x10]
    r8 = v5693;

    // 0x1420c4a35: sub r14, r8
    r14 = t107;

    // 0x1420c4a42: add r9, r14
    r9 = t108;

    // 0x1420c4a45: mov eax, r10d
    rax = t109;

    // 0x1420c4a48: and al, r12b
    rax = t110;

    // 0x1420c4a4b: and al, bl
    rax = t110;

    // 0x1420c4a57: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3076;

    // 0x1420c4a5e: mov r14, rdi
    r14 = v5999;

    // 0x1420c4a61: xor r14, rsi
    r14 = t111;

    // 0x1420c4a64: imul r14, rsi
    r14 = t112;

    // 0x1420c4a68: mov rcx, r14
    rcx = v6010;

    // 0x1420c4a6b: shr rcx, 0x3c
    rcx = t113;

    // 0x1420c4a6f: mov rdx, r14
    rdx = v6010;

    // 0x1420c4a72: shr rdx, 0x20
    rdx = t114;

    // 0x1420c4a76: shr rdx, cl
    rdx = t115;

    // 0x1420c4a8e: lea rax, [r8 + r9]
    rax = v5960;

    // 0x1420c4a99: add rax, r15
    rax = t116;

    // 0x1420c4aa6: sub r10, rax
    r10 = t117;

    // 0x1420c4aa9: xor rdx, r14
    rdx = t118;

    // 0x1420c4aac: imul rdx, rsi
    rdx = t119;

    // 0x1420c4aba: mov rsi, rdi
    rsi = v5999;

    // 0x1420c4abd: mov r9, rdi
    r9 = v5999;

    // 0x1420c4ac0: xor rsi, rax
    rsi = t120;

    // 0x1420c4ac3: imul rsi, rax
    rsi = t121;

    // 0x1420c4ac7: mov rcx, rsi
    rcx = v6129;

    // 0x1420c4aca: shr rcx, 0x3c
    rcx = t122;

    // 0x1420c4ace: mov r12, rsi
    r12 = v6129;

    // 0x1420c4ad1: shr r12, 0x20
    r12 = t123;

    // 0x1420c4ad5: shr r12, cl
    r12 = t124;

    // 0x1420c4ad8: xor r12, rsi
    r12 = t125;

    // 0x1420c4adb: imul r12, rax
    r12 = t126;

    // 0x1420c4adf: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3640;

    // 0x1420c4ae8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2938;

    // 0x1420c4af6: imul r10, rax
    r10 = v6097;

    // 0x1420c4afa: xor rdx, r12
    rdx = t127;

    // 0x1420c4b0d: sete r8b
    r8 = t128;

    // 0x1420c4b1b: mov rsi, r9
    rsi = v6120;

    // 0x1420c4b1e: xor rsi, rdx
    rsi = t129;

    // 0x1420c4b21: imul rsi, rdx
    rsi = t130;

    // 0x1420c4b25: mov rcx, rsi
    rcx = v6236;

    // 0x1420c4b28: shr rcx, 0x3c
    rcx = t131;

    // 0x1420c4b2c: mov r14, rsi
    r14 = v6236;

    // 0x1420c4b2f: shr r14, 0x20
    r14 = t132;

    // 0x1420c4b33: shr r14, cl
    r14 = t133;

    // 0x1420c4b40: mov rax, qword ptr [rbp - 0x78]
    rax = v4168;

    // 0x1420c4b49: xor r14, rsi
    r14 = t134;

    // 0x1420c4b4c: imul r14, rdx
    r14 = t135;

    // 0x1420c4b50: xor r14, r12
    r14 = t136;

    // 0x1420c4b60: sete al
    rax = t137;

    // 0x1420c4b70: mov rsi, r9
    rsi = v6120;

    // 0x1420c4b73: xor rsi, rdx
    rsi = t138;

    // 0x1420c4b76: imul rsi, rdx
    rsi = t139;

    // 0x1420c4b7a: mov rcx, rsi
    rcx = v6316;

    // 0x1420c4b7d: shr rcx, 0x3c
    rcx = t140;

    // 0x1420c4b81: mov r13, rsi
    r13 = v6316;

    // 0x1420c4b84: shr r13, 0x20
    r13 = t141;

    // 0x1420c4b88: shr r13, cl
    r13 = t142;

    // 0x1420c4b8b: xor r13, rsi
    r13 = t143;

    // 0x1420c4b8e: imul r13, rdx
    r13 = t144;

    // 0x1420c4b92: mov r14d, r8d
    r14 = t145;

    // 0x1420c4b95: and r14b, al
    r14 = t146;

    // 0x1420c4b98: and r14b, dil
    r14 = t147;

    // 0x1420c4b9b: xor r13, r12
    r13 = t148;

    // 0x1420c4bb7: mov rax, qword ptr [rbp - 0x88]
    rax = v4228;

    // 0x1420c4bd0: mov rax, qword ptr [rbp - 0x80]
    rax = v4288;

    // 0x1420c4be6: mov rax, qword ptr [rbp - 0x70]
    rax = v4348;

    // 0x1420c4bff: mov rax, qword ptr [rbp - 0x68]
    rax = v4408;

    // 0x1420c4c18: mov rax, qword ptr [rbp - 0x60]
    rax = v4468;

    // 0x1420c4c31: mov rax, qword ptr [rbp - 0x58]
    rax = v4528;

    // 0x1420c4c47: mov rax, qword ptr [rbp - 0x50]
    rax = v4588;

    // 0x1420c4c53: sete dl
    rdx = t149;

    // 0x1420c4c60: xor r9, r13
    r9 = t150;

    // 0x1420c4c63: imul r9, r13
    r9 = t151;

    // 0x1420c4c67: mov rcx, r9
    rcx = v6527;

    // 0x1420c4c6a: shr rcx, 0x3c
    rcx = t152;

    // 0x1420c4c6e: mov rdi, r9
    rdi = v6527;

    // 0x1420c4c71: shr rdi, 0x20
    rdi = t153;

    // 0x1420c4c75: shr rdi, cl
    rdi = t154;

    // 0x1420c4c78: xor rdi, r9
    rdi = t155;

    // 0x1420c4c7b: imul rdi, r13
    rdi = t156;

    // 0x1420c4c7f: xor rdi, r12
    rdi = t157;

    // 0x1420c4c82: mov rcx, rdi
    rcx = v6567;

    // 0x1420c4c85: sub rcx, r15
    rcx = t158;

    // 0x1420c4c88: sub rcx, qword ptr [rbp - 0x10]
    rcx = t159;

    // 0x1420c4c8c: sub rcx, qword ptr [rbp - 0x108]
    rcx = v6584;

    // 0x1420c4c93: sub rcx, r10
    rcx = t160;

    // 0x1420c4ca0: add rsi, rcx
    rsi = t161;

    // 0x1420c4ca3: add r11, qword ptr [rbp - 0xe0]
    r11 = t162;

    // 0x1420c4caa: add r11, qword ptr [rbp - 0x120]
    r11 = t163;

    // 0x1420c4cb1: add r11, qword ptr [rbp - 0x118]
    r11 = t164;

    // 0x1420c4cb8: add r11, r10
    r11 = t165;

    // 0x1420c4cc5: add rax, r11
    rax = t166;

    // 0x1420c4cc8: movzx ecx, r14b
    rcx = t167;

    // 0x1420c4ccc: and ecx, edx
    rcx = t168;

    // 0x1420c4cce: imul rsi, rcx
    rsi = t169;

    // 0x1420c4cd2: mov r9, rcx
    r9 = v6665;

    // 0x1420c4cd5: add rax, rsi
    rax = t170;

    // 0x1420c4cdc: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2957;

    // 0x1420c4ce3: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x1420c4ce7: sub rax, r10
    rax = t171;

    // 0x1420c4cea: mov cl, byte ptr [rbp - 0x90]
    rcx = t172;

    // 0x1420c4cf0: or cl, byte ptr [rbp - 1]
    rcx = t173;

    // 0x1420c4cf9: mov r11, qword ptr [rbp - 0x30]
    r11 = v6041;

    // 0x1420c4cfd: or rcx, r11
    rcx = v6727;

    // 0x1420c4d0e: mov rax, rbx
    rax = v6169;

    // 0x1420c4d14: sub rsi, r10
    rsi = t174;

    // 0x1420c4d17: sub rsi, rcx
    rsi = v6751;

    // 0x1420c4d24: add r14, rsi
    r14 = t175;

    // 0x1420c4d27: mov rsi, r9
    rsi = v6676;

    // 0x1420c4d2a: mov rbx, r9
    rbx = v6676;

    // 0x1420c4d31: mov r9, qword ptr [rbp - 0x20]
    r9 = v6182;

    // 0x1420c4d35: or rsi, r9
    rsi = t176;

    // 0x1420c4d38: add rcx, r10
    rcx = v6697;

    // 0x1420c4d3b: imul r14, rsi
    r14 = t177;

    // 0x1420c4d43: add r14, rcx
    r14 = t178;

    // 0x1420c4d5a: mov rax, qword ptr [rbp - 0x98]
    rax = v2831;

    // 0x1420c4d61: sub rcx, rax
    rcx = t179;

    // 0x1420c4d6e: add r14, rcx
    r14 = t180;

    // 0x1420c4d71: imul r14, rsi
    r14 = t181;

    // 0x1420c4d75: add r14, rax
    r14 = t182;

    // 0x1420c4d7c: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2844;

    // 0x1420c4d83: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6469;

    // 0x1420c4d8a: sub r15, rcx
    r15 = v6895;

    // 0x1420c4d8d: mov rax, r11
    rax = v6727;

    // 0x1420c4d90: or rax, qword ptr [rbp - 0xc0]
    rax = v5680;

    // 0x1420c4d9e: or rax, r9
    rax = v6909;

    // 0x1420c4da5: mov r11, qword ptr [rbp - 0x40]
    r11 = v5264;

    // 0x1420c4da9: or r11, qword ptr [rbp - 0xb8]
    r11 = t183;

    // 0x1420c4db4: or r11, rbx
    r11 = t184;

    // 0x1420c4db7: or r11, rax
    r11 = t185;

    // 0x1420c4dba: imul r15, r11
    r15 = t186;

    // 0x1420c4dbe: add r15, rcx
    r15 = v6979;

    // 0x1420c4dc1: mov rax, qword ptr [rbp - 0x48]
    rax = v2857;

    // 0x1420c4dc5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6503;

    // 0x1420c4dc9: sub rax, rcx
    rax = v6991;

    // 0x1420c4dcc: imul rax, r11
    rax = t187;

    // 0x1420c4dd0: add rax, rcx
    rax = v7003;

    // 0x1420c4dd7: mov rax, r10
    rax = v6697;

    // 0x1420c4dda: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6452;

    // 0x1420c4de1: sub rax, rcx
    rax = v7026;

    // 0x1420c4de4: imul rax, r11
    rax = t188;

    // 0x1420c4de8: add rax, rcx
    rax = v7038;

    // 0x1420c4dfc: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2996;

    // 0x1420c4e03: sub rcx, r14
    rcx = v7065;

    // 0x1420c4e0b: mov rax, qword ptr [rbp - 0xb0]
    rax = v2983;

    // 0x1420c4e12: sbb rax, r12
    rax = v7077;

    // 0x1420c4e15: mov bl, byte ptr [rbp - 4]
    rbx = t189;

    // 0x1420c4e18: and bl, byte ptr [rbp - 3]
    rbx = t189;

    // 0x1420c4e1b: and bl, byte ptr [rbp - 5]
    rbx = t189;

    // 0x1420c4e1e: mov r10d, ebx
    r10 = t190;

    // 0x1420c4e21: mov r13, qword ptr [rbp - 0x28]
    r13 = v2938;

    // 0x1420c4e25: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3228;

    // 0x1420c4e2f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3304;

    // 0x1420c4e41: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3640;

    // 0x1420c4e4e: and dl, byte ptr [rbp - 2]
    rdx = t191;

    // 0x1420c4e51: and dl, r13b
    rdx = t192;

    // 0x1420c4e54: movzx edx, dl
    rdx = t193;

    // 0x1420c4e57: and r8d, edx
    r8 = t194;

    // 0x1420c4e5a: or r8d, dword ptr [rbp - 0xb8]
    r8 = t195;

    // 0x1420c4e61: or r8d, r10d
    r8 = t196;

    // 0x1420c4e64: mov r9, rax
    r9 = v7079;

    // 0x1420c4e6b: mov rax, r8
    rax = v7188;

    // 0x1420c4e71: add r9, rdx
    r9 = v7204;

    // 0x1420c4e74: add rax, r14
    rax = v7063;

    // 0x1420c4e9f: mov r12, rdx
    r12 = v7265;

    // 0x1420c4ea2: mov rax, qword ptr [rbp - 0x168]
    rax = v3009;

    // 0x1420c4ea9: sub r12, rax
    r12 = t197;

    // 0x1420c4eac: imul r12, qword ptr [rbp - 0x38]
    r12 = t198;

    // 0x1420c4eb1: add r12, rax
    r12 = t199;

    // 0x1420c4ebb: mov rax, qword ptr [rbp - 0xd0]
    rax = v3432;

    // 0x1420c4ec5: mov r10, qword ptr [rbp - 0x40]
    r10 = v6947;

    // 0x1420c4ec9: imul r10, rax
    r10 = t200;

    // 0x1420c4ecd: add r9, r10
    r9 = t201;

    // 0x1420c4ed0: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3826;

    // 0x1420c4ed7: sub rcx, r9
    rcx = t202;

    // 0x1420c4eda: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v7325;

    // 0x1420c4ee2: sub rax, r10
    rax = t203;

    // 0x1420c4ee5: mov r8, qword ptr [rbp - 0x148]
    r8 = v4050;

    // 0x1420c4eec: sub r8, r9
    r8 = t204;

    // 0x1420c4eef: add r9, rcx
    r9 = t205;

    // 0x1420c4ef2: mov r10, rax
    r10 = v7337;

    // 0x1420c4ef5: sub r10, rcx
    r10 = t206;

    // 0x1420c4ef8: sub r8, rcx
    r8 = t207;

    // 0x1420c4efb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6041;

    // 0x1420c4f03: add r9, rcx
    r9 = v7355;

    // 0x1420c4f06: sub r8, rcx
    r8 = v7373;

    // 0x1420c4f09: sub r10, rcx
    r10 = v7365;

    // 0x1420c4f0c: imul r8, qword ptr [rbp - 0x20]
    r8 = v7395;

    // 0x1420c4f11: add r9, r8
    r9 = t208;

    // 0x1420c4f14: sub r10, r8
    r10 = t209;

    // 0x1420c4f17: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6676;

    // 0x1420c4f1b: imul r10, rsi
    r10 = t210;

    // 0x1420c4f1f: add r10, r9
    r10 = t211;

    // 0x1420c4f22: mov r9, qword ptr [rbp - 0x170]
    r9 = v3024;

    // 0x1420c4f29: mov rax, qword ptr [rbp - 0x70]
    rax = v6486;

    // 0x1420c4f2d: sub r9, rax
    r9 = v7445;

    // 0x1420c4f30: imul r9, r11
    r9 = t212;

    // 0x1420c4f34: add r9, rax
    r9 = v7457;

    // 0x1420c4f37: mov rax, r9
    rax = v7461;

    // 0x1420c4f3a: mov r8, qword ptr [rbp - 0x128]
    r8 = v5382;

    // 0x1420c4f41: or r8, qword ptr [rbp - 0x130]
    r8 = t213;

    // 0x1420c4f48: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3037;

    // 0x1420c4f4f: mov r14, qword ptr [rbp - 0x178]
    r14 = v3102;

    // 0x1420c4f56: sub rbx, r14
    rbx = t214;

    // 0x1420c4f63: or r8, qword ptr [rbp - 0x138]
    r8 = t215;

    // 0x1420c4f74: mov r8, qword ptr [rbp - 0x140]
    r8 = v4646;

    // 0x1420c4f83: mov r9, qword ptr [rbp - 0x160]
    r9 = v2673;

    // 0x1420c4f8a: mov r8, qword ptr [rbp - 0x10]
    r8 = v6678;

    // 0x1420c4f91: mov r8, qword ptr [rbp - 0x90]
    r8 = v6824;

    // 0x1420c4f9c: mov r8, qword ptr [rbp - 0x60]
    r8 = v6876;

    // 0x1420c4fa8: mov r8, qword ptr [rbp - 0x48]
    r8 = v7007;

    // 0x1420c4fb0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7042;

    // 0x1420c4fbe: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7235;

    // 0x1420c4fcc: mov r8, qword ptr [rbp - 0x28]
    r8 = v7216;

    // 0x1420c4fec: mov r12, r9
    r12 = v7527;

    // 0x1420c4fef: setne al
    rax = t216;

    // 0x1420c4ff2: or al, cl
    rax = t216;

    // 0x1420c4ff4: and al, r13b
    rax = t217;

    // 0x1420c4ff7: movzx eax, al
    rax = t218;

    // 0x1420c4ffa: or rax, rsi
    rax = t219;

    // 0x1420c4ffd: or rax, qword ptr [rbp - 0x68]
    rax = t220;

    // 0x1420c5001: imul rax, rbx
    rax = t221;

    // 0x1420c5005: add rax, r14
    rax = t222;

    // 0x1420c500f: mov rax, qword ptr [rbp - 0x188]
    rax = v3050;

    // 0x1420c5016: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6418;

    // 0x1420c501a: sub rax, rcx
    rax = v7723;

    // 0x1420c501d: imul rax, r11
    rax = t223;

    // 0x1420c5021: add rax, rcx
    rax = v7735;

    // 0x1420c502b: mov rax, qword ptr [rbp - 0xd8]
    rax = v3063;

    // 0x1420c5032: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6401;

    // 0x1420c5036: sub rax, rcx
    rax = v7758;

    // 0x1420c5039: imul rax, r11
    rax = t224;

    // 0x1420c503d: add rax, rcx
    rax = v7770;

    // 0x1420c5047: mov rax, qword ptr [rbp - 0xe8]
    rax = v3076;

    // 0x1420c504e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6435;

    // 0x1420c5055: sub rax, rcx
    rax = v7793;

    // 0x1420c5058: imul rax, r11
    rax = t225;

    // 0x1420c505c: add rax, rcx
    rax = v7805;

    // 0x1420c5066: mov rax, qword ptr [rbp - 0x190]
    rax = v3089;

    // 0x1420c506d: sub rdx, rax
    rdx = t226;

    // 0x1420c5070: imul rdx, qword ptr [rbp - 0x38]
    rdx = t227;

    // 0x1420c5075: add rdx, rax
    rdx = t228;

    // 0x1420c507f: add rdi, qword ptr [rbp - 0xf8]
    rdi = t229;

    // 0x1420c5086: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7514;

    // 0x1420c508a: sub rdi, rcx
    rdi = v7861;

    // 0x1420c5097: add rax, rdi
    rax = t230;

    // 0x1420c509a: imul rax, rsi
    rax = t231;

    // 0x1420c509e: mov r9, rsi
    r9 = v7431;

    // 0x1420c50a1: add rax, rcx
    rax = v7889;

    // 0x1420c50dc: mov rdi, qword ptr [rbp - 0x198]
    rdi = v2970;

    // 0x1420c50e6: add rax, qword ptr [rbp - 0xe0]
    rax = t232;

    // 0x1420c50ff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6947;

    // 0x1420c5103: imul rax, rsi
    rax = t233;

    // 0x1420c5111: imul rsi, rcx
    rsi = t234;

    // 0x1420c511f: add rcx, rsi
    rcx = t235;

    // 0x1420c5122: imul rcx, qword ptr [rbp - 0x98]
    rcx = v7991;

    // 0x1420c512a: sub rsi, rcx
    rsi = t236;

    // 0x1420c5137: add rdx, rsi
    rdx = t237;

    // 0x1420c513a: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8013;

    // 0x1420c513f: sub rsi, rdx
    rsi = t238;

    // 0x1420c5142: mov r8, rsi
    r8 = v8025;

    // 0x1420c514f: add rsi, r8
    rsi = t239;

    // 0x1420c5152: imul rsi, r9
    rsi = t240;

    // 0x1420c5156: add rax, rdi
    rax = t241;

    // 0x1420c5159: add rax, rcx
    rax = t242;

    // 0x1420c515c: add rax, rdx
    rax = t243;

    // 0x1420c515f: add rax, rsi
    rax = t244;

    // 0x1420c516c: add rcx, rax
    rcx = t245;

    // 0x1420c516f: add rcx, qword ptr [rbp - 0x10]
    rcx = t246;

    // 0x1420c517a: pop rbp
    rbp = v2057;

    // 0x1404418b7: mov rsp, r12
    rsp = v7664;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7542;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7555;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6983;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7579;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7592;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7289;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7437;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7469;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7704;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7739;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7774;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7809;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7842;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404418c7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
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
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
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
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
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
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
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

    // 0x14046a77d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b1e7b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b1e7c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141b1e7da: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1420c3fb4: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420c3fc3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x29;
    *(uint8_t*)0x7fff001fed3e = 0x78;
    *(uint8_t*)0x7fff001fed3d = 0x80;
    *(uint8_t*)0x7fff001fed3c = 0x17;
    *(uint8_t*)0x7fff001fed3b = 0x87;
    *(uint8_t*)0x7fff001fed3a = 0xcd;
    *(uint8_t*)0x7fff001fed39 = 0xfd;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x1420c3fcf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t331;
    *(uint8_t*)0x7fff001fedfe = t332;
    *(uint8_t*)0x7fff001fedfd = t333;
    *(uint8_t*)0x7fff001fedfc = t334;
    *(uint8_t*)0x7fff001fedfb = t335;
    *(uint8_t*)0x7fff001fedfa = t336;
    *(uint8_t*)0x7fff001fedf9 = t337;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1420c3fd8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t338;
    *(uint8_t*)0x7fff001fed9e = t339;
    *(uint8_t*)0x7fff001fed9d = t340;
    *(uint8_t*)0x7fff001fed9c = t341;
    *(uint8_t*)0x7fff001fed9b = t342;
    *(uint8_t*)0x7fff001fed9a = t343;
    *(uint8_t*)0x7fff001fed99 = t344;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1420c3fe4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x1420c3ff0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t345;
    *(uint8_t*)0x7fff001fedee = t346;
    *(uint8_t*)0x7fff001feded = t347;
    *(uint8_t*)0x7fff001fedec = t348;
    *(uint8_t*)0x7fff001fedeb = t349;
    *(uint8_t*)0x7fff001fedea = t350;
    *(uint8_t*)0x7fff001fede9 = t351;
    *(uint64_t*)0x7fff001fede8 = v2857;

    // 0x1420c4010: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4795bd797c3689a;

    // 0x1420c4061: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t352;
    *(uint8_t*)0x7fff001fed8e = t353;
    *(uint8_t*)0x7fff001fed8d = t354;
    *(uint8_t*)0x7fff001fed8c = t355;
    *(uint8_t*)0x7fff001fed8b = t356;
    *(uint8_t*)0x7fff001fed8a = t357;
    *(uint8_t*)0x7fff001fed89 = t358;
    *(uint64_t*)0x7fff001fed88 = v2957;

    // 0x1420c4070: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v2970;

    // 0x1420c407f: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v2983;

    // 0x1420c408e: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2996;

    // 0x1420c409d: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t359;
    *(uint8_t*)0x7fff001fecce = t360;
    *(uint8_t*)0x7fff001feccd = t361;
    *(uint8_t*)0x7fff001feccc = t362;
    *(uint8_t*)0x7fff001feccb = t363;
    *(uint8_t*)0x7fff001fecca = t364;
    *(uint8_t*)0x7fff001fecc9 = t365;
    *(uint64_t*)0x7fff001fecc8 = v3009;

    // 0x1420c40b4: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t366;
    *(uint8_t*)0x7fff001fecc6 = t367;
    *(uint8_t*)0x7fff001fecc5 = t368;
    *(uint8_t*)0x7fff001fecc4 = t369;
    *(uint8_t*)0x7fff001fecc3 = t370;
    *(uint8_t*)0x7fff001fecc2 = t371;
    *(uint8_t*)0x7fff001fecc1 = t372;
    *(uint64_t*)0x7fff001fecc0 = v3024;

    // 0x1420c40c3: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t373;
    *(uint8_t*)0x7fff001fecb6 = t374;
    *(uint8_t*)0x7fff001fecb5 = t375;
    *(uint8_t*)0x7fff001fecb4 = t376;
    *(uint8_t*)0x7fff001fecb3 = t377;
    *(uint8_t*)0x7fff001fecb2 = t378;
    *(uint8_t*)0x7fff001fecb1 = t379;
    *(uint64_t*)0x7fff001fecb0 = v3037;

    // 0x1420c40d2: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t380;
    *(uint8_t*)0x7fff001fecae = t381;
    *(uint8_t*)0x7fff001fecad = t382;
    *(uint8_t*)0x7fff001fecac = t383;
    *(uint8_t*)0x7fff001fecab = t384;
    *(uint8_t*)0x7fff001fecaa = t385;
    *(uint8_t*)0x7fff001feca9 = t386;
    *(uint64_t*)0x7fff001feca8 = v3050;

    // 0x1420c40e1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t387;
    *(uint8_t*)0x7fff001fed5e = t388;
    *(uint8_t*)0x7fff001fed5d = t389;
    *(uint8_t*)0x7fff001fed5c = t390;
    *(uint8_t*)0x7fff001fed5b = t391;
    *(uint8_t*)0x7fff001fed5a = t392;
    *(uint8_t*)0x7fff001fed59 = t393;
    *(uint64_t*)0x7fff001fed58 = v3063;

    // 0x1420c40f0: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t394;
    *(uint8_t*)0x7fff001fed4e = t395;
    *(uint8_t*)0x7fff001fed4d = t396;
    *(uint8_t*)0x7fff001fed4c = t397;
    *(uint8_t*)0x7fff001fed4b = t398;
    *(uint8_t*)0x7fff001fed4a = t399;
    *(uint8_t*)0x7fff001fed49 = t400;
    *(uint64_t*)0x7fff001fed48 = v3076;

    // 0x1420c40ff: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t401;
    *(uint8_t*)0x7fff001feca6 = t402;
    *(uint8_t*)0x7fff001feca5 = t403;
    *(uint8_t*)0x7fff001feca4 = t404;
    *(uint8_t*)0x7fff001feca3 = t405;
    *(uint8_t*)0x7fff001feca2 = t406;
    *(uint8_t*)0x7fff001feca1 = t407;
    *(uint64_t*)0x7fff001feca0 = v3089;

    // 0x1420c410e: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x14;
    *(uint8_t*)0x7fff001fecbe = 0x6c;
    *(uint8_t*)0x7fff001fecbd = 0x66;
    *(uint8_t*)0x7fff001fecbc = 0xc8;
    *(uint8_t*)0x7fff001fecbb = 0xbf;
    *(uint8_t*)0x7fff001fecba = 0xc3;
    *(uint8_t*)0x7fff001fecb9 = 0x66;
    *(uint64_t*)0x7fff001fecb8 = v3102;

    // 0x1420c4115: mov dword ptr [rdx + rsi], ecx
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x80000000;

    // 0x1420c4139: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2938;

    // 0x1420c414c: mov dword ptr [rax + rsi], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x2;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x204;

    // 0x1420c4166: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x51eaa69b0ea201b5;

    // 0x1420c4169: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1420c4179: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x51eaa69b0ea201b6;

    // 0x1420c417f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3228;

    // 0x1420c41aa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3b5b2c14691a871b;

    // 0x1420c41c0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3b5b2c14691a871c;

    // 0x1420c41c6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3304;

    // 0x1420c421b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3411;

    // 0x1420c422d: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1420c42f4: cmp rdi, rbx
    *(bytes<0>*)<sym> = v3496;

    // 0x1420c42fb: cmp rax, rbx
    *(bytes<0>*)<sym> = v3527;

    // 0x1420c4321: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420c432a: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420c433e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3432;

    // 0x1420c4362: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xd7;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0xbe;
    *(uint8_t*)0x7fff001fece4 = 0x32;
    *(uint8_t*)0x7fff001fece3 = 0x15;
    *(uint8_t*)0x7fff001fece2 = 0x90;
    *(uint8_t*)0x7fff001fece1 = 0xb5;
    *(uint64_t*)0x7fff001fece0 = v3826;

    // 0x1420c43ec: cmp rbx, r14
    *(bytes<0>*)<sym> = v3975;

    // 0x1420c43f5: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420c4407: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x8;
    *(uint8_t*)0x7fff001fecee = 0xb3;
    *(uint8_t*)0x7fff001feced = 0xd6;
    *(uint8_t*)0x7fff001fecec = 0x33;
    *(uint8_t*)0x7fff001feceb = 0x3f;
    *(uint8_t*)0x7fff001fecea = 0x40;
    *(uint8_t*)0x7fff001fece9 = 0x5e;
    *(uint64_t*)0x7fff001fece8 = v4050;

    // 0x1420c442c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4106;

    // 0x1420c4461: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4168;

    // 0x1420c448f: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v4228;

    // 0x1420c44c0: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4288;

    // 0x1420c44ee: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4348;

    // 0x1420c451c: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4408;

    // 0x1420c454a: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4468;

    // 0x1420c4578: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4528;

    // 0x1420c45a6: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4588;

    // 0x1420c45d1: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x37;
    *(uint8_t*)0x7fff001fecf6 = 0x44;
    *(uint8_t*)0x7fff001fecf5 = 0x28;
    *(uint8_t*)0x7fff001fecf4 = 0x46;
    *(uint8_t*)0x7fff001fecf3 = 0x13;
    *(uint8_t*)0x7fff001fecf2 = 0xd7;
    *(uint8_t*)0x7fff001fecf1 = 0x15;
    *(uint64_t*)0x7fff001fecf0 = v4646;

    // 0x1420c4701: cmp r11, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x1420c4708: and r15d, edi
    *(bytes<0>*)<sym> = t409;

    // 0x1420c4781: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t410;
    *(uint8_t*)0x7fff001fecfe = t411;
    *(uint8_t*)0x7fff001fecfd = t412;
    *(uint8_t*)0x7fff001fecfc = t413;
    *(uint8_t*)0x7fff001fecfb = t414;
    *(uint8_t*)0x7fff001fecfa = t415;
    *(uint8_t*)0x7fff001fecf9 = t416;
    *(uint64_t*)0x7fff001fecf8 = v5138;

    // 0x1420c47c7: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t417;
    *(uint8_t*)0x7fff001fed06 = t418;
    *(uint8_t*)0x7fff001fed05 = t419;
    *(uint8_t*)0x7fff001fed04 = t420;
    *(uint8_t*)0x7fff001fed03 = t421;
    *(uint8_t*)0x7fff001fed02 = t422;
    *(uint8_t*)0x7fff001fed01 = t423;
    *(uint64_t*)0x7fff001fed00 = v5218;

    // 0x1420c47d5: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xf4;

    // 0x1420c47dc: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xd5;
    *(uint8_t*)0x7fff001fed96 = 0x9e;
    *(uint8_t*)0x7fff001fed95 = 0xc;
    *(uint8_t*)0x7fff001fed94 = 0x27;
    *(uint8_t*)0x7fff001fed93 = 0x72;
    *(uint8_t*)0x7fff001fed92 = 0x87;
    *(uint8_t*)0x7fff001fed91 = 0x62;
    *(uint64_t*)0x7fff001fed90 = v3640;

    // 0x1420c47e6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5264;

    // 0x1420c484a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t424;
    *(uint8_t*)0x7fff001fed0e = t425;
    *(uint8_t*)0x7fff001fed0d = t426;
    *(uint8_t*)0x7fff001fed0c = t427;
    *(uint8_t*)0x7fff001fed0b = t428;
    *(uint8_t*)0x7fff001fed0a = t429;
    *(uint8_t*)0x7fff001fed09 = t430;
    *(uint64_t*)0x7fff001fed08 = v5382;

    // 0x1420c4859: movzx ecx, bl
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x1420c485c: and eax, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x1420c485e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t434;
    *(uint8_t*)0x7fff001fed7e = t435;
    *(uint8_t*)0x7fff001fed7d = t436;
    *(uint8_t*)0x7fff001fed7c = t437;
    *(uint8_t*)0x7fff001fed7b = t438;
    *(uint8_t*)0x7fff001fed7a = t439;
    *(uint8_t*)0x7fff001fed79 = t440;
    *(uint64_t*)0x7fff001fed78 = v5409;

    // 0x1420c489e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t441;
    *(uint8_t*)0x7fff001fed56 = t442;
    *(uint8_t*)0x7fff001fed55 = t443;
    *(uint8_t*)0x7fff001fed54 = t444;
    *(uint8_t*)0x7fff001fed53 = t445;
    *(uint8_t*)0x7fff001fed52 = t446;
    *(uint8_t*)0x7fff001fed51 = t447;
    *(uint64_t*)0x7fff001fed50 = v5487;

    // 0x1420c491b: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t448;
    *(uint8_t*)0x7fff001fed16 = t449;
    *(uint8_t*)0x7fff001fed15 = t450;
    *(uint8_t*)0x7fff001fed14 = t451;
    *(uint8_t*)0x7fff001fed13 = t452;
    *(uint8_t*)0x7fff001fed12 = t453;
    *(uint8_t*)0x7fff001fed11 = t454;
    *(uint64_t*)0x7fff001fed10 = v5636;

    // 0x1420c493f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5680;

    // 0x1420c494a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t455;
    *(uint8_t*)0x7fff001fee26 = t456;
    *(uint8_t*)0x7fff001fee25 = t457;
    *(uint8_t*)0x7fff001fee24 = t458;
    *(uint8_t*)0x7fff001fee23 = t459;
    *(uint8_t*)0x7fff001fee22 = t460;
    *(uint8_t*)0x7fff001fee21 = t461;
    *(uint64_t*)0x7fff001fee20 = v5693;

    // 0x1420c495b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec536d9c1fe95fc7;

    // 0x1420c4962: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1420c499f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe9c28f89f9a0c475;

    // 0x1420c49a6: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1420c49e3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3f7020a3e550664c;

    // 0x1420c49e9: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1420c4a20: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x8;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0xd6;
    *(uint8_t*)0x7fff001ff00c = 0x33;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x40;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v5921;

    // 0x1420c4a45: mov eax, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x1420c4a7f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6041;

    // 0x1420c4a87: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6059;

    // 0x1420c4a92: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t463;
    *(uint8_t*)0x7fff001fed1e = t464;
    *(uint8_t*)0x7fff001fed1d = t465;
    *(uint8_t*)0x7fff001fed1c = t466;
    *(uint8_t*)0x7fff001fed1b = t467;
    *(uint8_t*)0x7fff001fed1a = t468;
    *(uint8_t*)0x7fff001fed19 = t469;
    *(uint64_t*)0x7fff001fed18 = v6074;

    // 0x1420c4af2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6182;

    // 0x1420c4b0a: cmp rdx, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x1420c4b5d: cmp r14, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x1420c4b63: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t472;
    *(uint8_t*)0x7fff001fee2e = t472;

    // 0x1420c4b92: mov r14d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x1420c4baa: cmp r13, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x1420c4bc2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6401;

    // 0x1420c4bd8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6418;

    // 0x1420c4bee: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6435;

    // 0x1420c4c07: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6452;

    // 0x1420c4c20: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6469;

    // 0x1420c4c39: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6486;

    // 0x1420c4c4f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6503;

    // 0x1420c4cc8: movzx ecx, r14b
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x1420c4ccc: and ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1420c4cd8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v6678;

    // 0x1420c4d2d: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t485;
    *(uint8_t*)0x7fff001fedde = t486;
    *(uint8_t*)0x7fff001feddd = t487;
    *(uint8_t*)0x7fff001feddc = t488;
    *(uint8_t*)0x7fff001feddb = t489;
    *(uint8_t*)0x7fff001fedda = t490;
    *(uint8_t*)0x7fff001fedd9 = t491;
    *(uint64_t*)0x7fff001fedd8 = v6676;

    // 0x1420c4d3f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = t498;
    *(uint64_t*)0x7fff001fedf8 = v6794;

    // 0x1420c4d46: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t499;
    *(uint8_t*)0x7fff001feda6 = t500;
    *(uint8_t*)0x7fff001feda5 = t501;
    *(uint8_t*)0x7fff001feda4 = t502;
    *(uint8_t*)0x7fff001feda3 = t503;
    *(uint8_t*)0x7fff001feda2 = t504;
    *(uint8_t*)0x7fff001feda1 = t505;
    *(uint64_t*)0x7fff001feda0 = v6824;

    // 0x1420c4d78: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t506;
    *(uint8_t*)0x7fff001fedd6 = t507;
    *(uint8_t*)0x7fff001fedd5 = t508;
    *(uint8_t*)0x7fff001fedd4 = t509;
    *(uint8_t*)0x7fff001fedd3 = t510;
    *(uint8_t*)0x7fff001fedd2 = t511;
    *(uint8_t*)0x7fff001fedd1 = t512;
    *(uint64_t*)0x7fff001fedd0 = v6876;

    // 0x1420c4d97: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6909;

    // 0x1420c4da1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6927;

    // 0x1420c4db0: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v6947;

    // 0x1420c4dd3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t520;
    *(uint8_t*)0x7fff001fedee = t521;
    *(uint8_t*)0x7fff001feded = t522;
    *(uint8_t*)0x7fff001fedec = t523;
    *(uint8_t*)0x7fff001fedeb = t524;
    *(uint8_t*)0x7fff001fedea = t525;
    *(uint8_t*)0x7fff001fede9 = t526;
    *(uint64_t*)0x7fff001fede8 = v7007;

    // 0x1420c4deb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t527;
    *(uint8_t*)0x7fff001fed8e = t528;
    *(uint8_t*)0x7fff001fed8d = t529;
    *(uint8_t*)0x7fff001fed8c = t530;
    *(uint8_t*)0x7fff001fed8b = t531;
    *(uint8_t*)0x7fff001fed8a = t532;
    *(uint8_t*)0x7fff001fed89 = t533;
    *(uint64_t*)0x7fff001fed88 = v7042;

    // 0x1420c4e1e: mov r10d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x1420c4e54: movzx edx, dl
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x1420c4e57: and r8d, edx
    *(bytes<0>*)<sym> = t537;

    // 0x1420c4e5a: or r8d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t538;

    // 0x1420c4e61: or r8d, r10d
    *(bytes<0>*)<sym> = t539;

    // 0x1420c4e77: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7216;

    // 0x1420c4e7e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7235;

    // 0x1420c4f7f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7514;

    // 0x1420c4f8e: mov qword ptr [r9], r8
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v7529;

    // 0x1420c4f98: mov qword ptr [r9 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v7542;

    // 0x1420c4fa0: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v7555;

    // 0x1420c4fa4: mov qword ptr [r9 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t561;
    *(uint8_t*)0x7fff001fee8e = t562;
    *(uint8_t*)0x7fff001fee8d = t563;
    *(uint8_t*)0x7fff001fee8c = t564;
    *(uint8_t*)0x7fff001fee8b = t565;
    *(uint8_t*)0x7fff001fee8a = t566;
    *(uint8_t*)0x7fff001fee89 = t567;
    *(uint64_t*)0x7fff001fee88 = v6983;

    // 0x1420c4fac: mov qword ptr [r9 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t568;
    *(uint8_t*)0x7fff001fee96 = t569;
    *(uint8_t*)0x7fff001fee95 = t570;
    *(uint8_t*)0x7fff001fee94 = t571;
    *(uint8_t*)0x7fff001fee93 = t572;
    *(uint8_t*)0x7fff001fee92 = t573;
    *(uint8_t*)0x7fff001fee91 = t574;
    *(uint64_t*)0x7fff001fee90 = v7579;

    // 0x1420c4fb7: mov qword ptr [r9 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t575;
    *(uint8_t*)0x7fff001feece = t576;
    *(uint8_t*)0x7fff001feecd = t577;
    *(uint8_t*)0x7fff001feecc = t578;
    *(uint8_t*)0x7fff001feecb = t579;
    *(uint8_t*)0x7fff001feeca = t580;
    *(uint8_t*)0x7fff001feec9 = t581;
    *(uint64_t*)0x7fff001feec8 = v7592;

    // 0x1420c4fc5: mov qword ptr [r9 + 0xe0], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7605;

    // 0x1420c4fd0: mov qword ptr [r9 + 0xd8], r8
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7618;

    // 0x1420c4fd7: mov qword ptr [r9 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t582;
    *(uint8_t*)0x7fff001fef2e = t583;
    *(uint8_t*)0x7fff001fef2d = t584;
    *(uint8_t*)0x7fff001fef2c = t585;
    *(uint8_t*)0x7fff001fef2b = t586;
    *(uint8_t*)0x7fff001fef2a = t587;
    *(uint8_t*)0x7fff001fef29 = t588;
    *(uint64_t*)0x7fff001fef28 = v7289;

    // 0x1420c4fde: mov qword ptr [r9 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t589;
    *(uint8_t*)0x7fff001fef36 = t590;
    *(uint8_t*)0x7fff001fef35 = t591;
    *(uint8_t*)0x7fff001fef34 = t592;
    *(uint8_t*)0x7fff001fef33 = t593;
    *(uint8_t*)0x7fff001fef32 = t594;
    *(uint8_t*)0x7fff001fef31 = t595;
    *(uint64_t*)0x7fff001fef30 = v7437;

    // 0x1420c4fe5: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t596;
    *(uint8_t*)0x7fff001fef3e = t597;
    *(uint8_t*)0x7fff001fef3d = t598;
    *(uint8_t*)0x7fff001fef3c = t599;
    *(uint8_t*)0x7fff001fef3b = t600;
    *(uint8_t*)0x7fff001fef3a = t601;
    *(uint8_t*)0x7fff001fef39 = t602;
    *(uint64_t*)0x7fff001fef38 = v7469;

    // 0x1420c4ff7: movzx eax, al
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x1420c5008: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t605;
    *(uint8_t*)0x7fff001fef46 = t606;
    *(uint8_t*)0x7fff001fef45 = t607;
    *(uint8_t*)0x7fff001fef44 = t608;
    *(uint8_t*)0x7fff001fef43 = t609;
    *(uint8_t*)0x7fff001fef42 = t610;
    *(uint8_t*)0x7fff001fef41 = t611;
    *(uint64_t*)0x7fff001fef40 = v7704;

    // 0x1420c5024: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
    *(uint64_t*)0x7fff001fef60 = v7739;

    // 0x1420c5040: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t619;
    *(uint8_t*)0x7fff001fef96 = t620;
    *(uint8_t*)0x7fff001fef95 = t621;
    *(uint8_t*)0x7fff001fef94 = t622;
    *(uint8_t*)0x7fff001fef93 = t623;
    *(uint8_t*)0x7fff001fef92 = t624;
    *(uint8_t*)0x7fff001fef91 = t625;
    *(uint64_t*)0x7fff001fef90 = v7774;

    // 0x1420c505f: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t626;
    *(uint8_t*)0x7fff001fef9e = t627;
    *(uint8_t*)0x7fff001fef9d = t628;
    *(uint8_t*)0x7fff001fef9c = t629;
    *(uint8_t*)0x7fff001fef9b = t630;
    *(uint8_t*)0x7fff001fef9a = t631;
    *(uint8_t*)0x7fff001fef99 = t632;
    *(uint64_t*)0x7fff001fef98 = v7809;

    // 0x1420c5078: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
    *(uint64_t*)0x7fff001fefb0 = v7842;

    // 0x1420c50a4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v7895;

    // 0x1420c50ca: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x96;
    *(uint8_t*)0x7fff001fefe6 = 0x1b;
    *(uint8_t*)0x7fff001fefe5 = 0xfc;
    *(uint8_t*)0x7fff001fefe4 = 0x8f;
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0xe3;
    *(uint8_t*)0x7fff001fefe1 = 0xcd;
    *(uint64_t*)0x7fff001fefe0 = v7925;

    // 0x1420c50ed: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t647;
    *(uint8_t*)0x7fff001fefee = t648;
    *(uint8_t*)0x7fff001fefed = t649;
    *(uint8_t*)0x7fff001fefec = t650;
    *(uint8_t*)0x7fff001fefeb = t651;
    *(uint8_t*)0x7fff001fefea = t652;
    *(uint8_t*)0x7fff001fefe9 = t653;
    *(uint64_t*)0x7fff001fefe8 = v7956;

    // 0x1404418ba: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1404418bf;

    // 0x1404418c7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1404418cb;

    // 0x8b3d6333f405e55: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t654;
    *(uint8_t*)0x8b3d6333f405e55 = t654;

    // 0x8b3d6333f405e57: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t655;
    *(uint8_t*)0x8b3d6333f405e55 = t655;

    // 0x8b3d6333f405e59: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t656;
    *(uint8_t*)0x8b3d6333f405e55 = t656;

    // 0x8b3d6333f405e5b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t657;
    *(uint8_t*)0x8b3d6333f405e55 = t657;

    // 0x8b3d6333f405e5d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t658;
    *(uint8_t*)0x8b3d6333f405e55 = t658;

    // 0x8b3d6333f405e5f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t659;
    *(uint8_t*)0x8b3d6333f405e55 = t659;

    // 0x8b3d6333f405e61: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t660;
    *(uint8_t*)0x8b3d6333f405e55 = t660;

    // 0x8b3d6333f405e63: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t661;
    *(uint8_t*)0x8b3d6333f405e55 = t661;

    // 0x8b3d6333f405e65: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t662;
    *(uint8_t*)0x8b3d6333f405e55 = t662;

    // 0x8b3d6333f405e67: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t663;
    *(uint8_t*)0x8b3d6333f405e55 = t663;

    // 0x8b3d6333f405e69: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t664;
    *(uint8_t*)0x8b3d6333f405e55 = t664;

    // 0x8b3d6333f405e6b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t665;
    *(uint8_t*)0x8b3d6333f405e55 = t665;

    // 0x8b3d6333f405e6d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t666;
    *(uint8_t*)0x8b3d6333f405e55 = t666;

    // 0x8b3d6333f405e6f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t667;
    *(uint8_t*)0x8b3d6333f405e55 = t667;

    // 0x8b3d6333f405e71: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t668;
    *(uint8_t*)0x8b3d6333f405e55 = t668;

    // 0x8b3d6333f405e73: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t669;
    *(uint8_t*)0x8b3d6333f405e55 = t669;

    // 0x8b3d6333f405e75: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t670;
    *(uint8_t*)0x8b3d6333f405e55 = t670;

    // 0x8b3d6333f405e77: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t671;
    *(uint8_t*)0x8b3d6333f405e55 = t671;

    // 0x8b3d6333f405e79: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t672;
    *(uint8_t*)0x8b3d6333f405e55 = t672;

    // 0x8b3d6333f405e7b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t673;
    *(uint8_t*)0x8b3d6333f405e55 = t673;

    // 0x8b3d6333f405e7d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t674;
    *(uint8_t*)0x8b3d6333f405e55 = t674;

    // 0x8b3d6333f405e7f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t675;
    *(uint8_t*)0x8b3d6333f405e55 = t675;

    // 0x8b3d6333f405e81: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t676;
    *(uint8_t*)0x8b3d6333f405e55 = t676;

    // 0x8b3d6333f405e83: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t677;
    *(uint8_t*)0x8b3d6333f405e55 = t677;

    // 0x8b3d6333f405e85: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t678;
    *(uint8_t*)0x8b3d6333f405e55 = t678;

    // 0x8b3d6333f405e87: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t679;
    *(uint8_t*)0x8b3d6333f405e55 = t679;

    // 0x8b3d6333f405e89: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t680;
    *(uint8_t*)0x8b3d6333f405e55 = t680;

    // 0x8b3d6333f405e8b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t681;
    *(uint8_t*)0x8b3d6333f405e55 = t681;

    // 0x8b3d6333f405e8d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t682;
    *(uint8_t*)0x8b3d6333f405e55 = t682;

    // 0x8b3d6333f405e8f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t683;
    *(uint8_t*)0x8b3d6333f405e55 = t683;

    // 0x8b3d6333f405e91: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t684;
    *(uint8_t*)0x8b3d6333f405e55 = t684;

    // 0x8b3d6333f405e93: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t685;
    *(uint8_t*)0x8b3d6333f405e55 = t685;

    // 0x8b3d6333f405e95: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t686;
    *(uint8_t*)0x8b3d6333f405e55 = t686;

    // 0x8b3d6333f405e97: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t687;
    *(uint8_t*)0x8b3d6333f405e55 = t687;

    // 0x8b3d6333f405e99: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t688;
    *(uint8_t*)0x8b3d6333f405e55 = t688;

    // 0x8b3d6333f405e9b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t689;
    *(uint8_t*)0x8b3d6333f405e55 = t689;

    // 0x8b3d6333f405e9d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t690;
    *(uint8_t*)0x8b3d6333f405e55 = t690;

    // 0x8b3d6333f405e9f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t691;
    *(uint8_t*)0x8b3d6333f405e55 = t691;

    // 0x8b3d6333f405ea1: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t692;
    *(uint8_t*)0x8b3d6333f405e55 = t692;

    // 0x8b3d6333f405ea3: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t693;
    *(uint8_t*)0x8b3d6333f405e55 = t693;

    // 0x8b3d6333f405ea5: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t694;
    *(uint8_t*)0x8b3d6333f405e55 = t694;

    // 0x8b3d6333f405ea7: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t695;
    *(uint8_t*)0x8b3d6333f405e55 = t695;

    // 0x8b3d6333f405ea9: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t696;
    *(uint8_t*)0x8b3d6333f405e55 = t696;
```
