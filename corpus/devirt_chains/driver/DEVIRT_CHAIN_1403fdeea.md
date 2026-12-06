# Devirtualized pseudocode — chain driver_1403fdeea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fdeea` |
| seed | `0x2853de425e39d2c7` |
| insns_emulated | `3763` |
| expected_insns | `1206` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc114` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1172 |
| raw mem_writes | 6207 |
| stmts after lifting | 2547 |
| constant-only writes before fold | 1534 |
| constant-only writes after fold  | 1534 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 848 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc116
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3324 - v3033)
    t4 = (v3326 + v3317)
    t5 = (v3342 + v3334)
    t6 = (v3511 - v3033)
    t7 = (v4421 - v4423)
    t8 = (v4425 + v4414)
    t9 = (v4441 - v4423)
   t10 = (v4433 - v4453)
   t11 = (v4465 + v4457)
   t12 = (v4443 - v4453)
   t13 = (v4453 + v4423)
   t14 = (v4483 + v4487)
   t15 = (v4475 - v4487)
   t16 = (v6231 ^ v6227)
   t17 = (v6233 * v6227)
   t18 = (v6244 >> 0x3c)
   t19 = (v6272 >> 0x12)
   t20 = zext<?>(v6283)
   t21 = (v6276 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
   t22 = (v6286 ^ v6240)
   t23 = (v6302 ^ v6300)
   t24 = (v6306 * v6300)
   t25 = (v6317 >> 0x3c)
   t26 = (v6326 >> 0x12)
   t27 = zext<?>(v6337)
   t28 = (v6330 >> (zext<64>(extract<7:0>(v6319)) & 0x3f))
   t29 = (v6293 * v6227)
   t30 = (v6340 ^ v6313)
   t31 = (v6351 * v6300)
   t32 = (v6347 ^ v6358)
   t33 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
   t34 = (v6444 ^ v6442)
   t35 = (v6448 * v6442)
   t36 = (v6459 >> 0x3c)
   t37 = (v6468 >> 0x12)
   t38 = zext<?>(v6479)
   t39 = (v6472 >> (zext<64>(extract<7:0>(v6461)) & 0x3f))
   t40 = (v6482 ^ v6455)
   t41 = (v6496 * v6442)
   t42 = (v6503 ^ v6358)
   t43 = concat(0x0, ((v6529 == 1) ? 0x1 : 0x0))
   t44 = (v6535 ^ v6533)
   t45 = (v6537 * v6533)
   t46 = (v6548 >> 0x3c)
   t47 = (v6557 >> 0x12)
   t48 = zext<?>(v6568)
   t49 = (v6561 >> (zext<64>(extract<7:0>(v6550)) & 0x3f))
   t50 = (v6571 ^ v6544)
   t51 = (v6578 * v6533)
   t52 = (v6585 ^ v6358)
   t53 = concat(0x0, ((v6604 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v6610)
   t55 = (v6629 ^ v6627)
   t56 = (v6631 * v6627)
   t57 = (v6642 >> 0x3c)
   t58 = (v6651 >> 0x12)
   t59 = zext<?>(v6662)
   t60 = (v6655 >> (zext<64>(extract<7:0>(v6644)) & 0x3f))
   t61 = (v6665 ^ v6638)
   t62 = (v6672 * v6627)
   t63 = (v6679 ^ v6358)
   t64 = (v6683 - v5636)
   t65 = (v6690 - v6377)
   t66 = (v6722 + v6714)
   t67 = (v6802 - v6804)
   t68 = (v6837 - v6820)
   t69 = (v6794 + v6858)
   t70 = (v6806 - v6878)
   t71 = (v6874 + v6820)
   t72 = -(v6894)
   t73 = (v6974 - v6962)
   t74 = (v6992 - v6894)
   t75 = (v7002 - v6962)
   t76 = (v7026 - v7018)
   t77 = (v7018 + v6894)
   t78 = (v7108 - v6990)
   t79 = (v7177 - v7167)
   t80 = (v7110 - v7195)
   t81 = (v7179 - v7167)
   t82 = (v7211 - v7191)
   t83 = (v7236 - v7167)
   t84 = (v7238 - v7191)
   t85 = (v7191 + v7167)
   t86 = (v7266 + v7290)
   t87 = (v7345 - v7229)
   t88 = (v7366 + v7358)
   t89 = (v7403 + v7399)
   t90 = zext<?>(v7436)
   t91 = zext<?>(v7444)
   t92 = (v7457 - v6839)
   t93 = (v7459 + v7478)
   t94 = zext<?>(v7514)
   t95 = (v7434 >> 0x1c)
   t96 = zext<?>(v7554)
   t97 = zext<?>(v7557)
   t98 = concat(0x0, (((~(v7574) & ~(v7578)) == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((~(v7591) & ~(v7595)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7599)
  t101 = zext<?>(v7610)
  t102 = zext<?>(v7618)
  t103 = zext<?>(v7627)
  t104 = zext<?>(v7636)
  t105 = (v7628 << 0x1c)
  t106 = (v7676 >> 0x38)
  t107 = concat(0x0, extract<7:0>(v7678))
  t108 = concat(0x0, (((~(v7711) & ~(v7715)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7736)
  t110 = concat(extract<63:8>(v7737), ((v7750 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, ((((~(v7574) & ~(v7578)) == 1) ? 0x1 : 0x0) & ((v7750 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, (((((~(v7574) & ~(v7578)) == 1) ? 0x1 : 0x0) & ((v7750 == 1) ? 0x1 : 0x0)) | (((~(v7711) & ~(v7715)) == 1) ? 0x1 : 0x0)))
  t113 = concat(extract<63:8>(v7337), (((~(v7770) & ~(v7774)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v7830)
  t115 = zext<?>(v7839)
  t116 = concat(0x0, ((v7853 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, v7693)
  t118 = concat(0x0, (v7693 + (((((~(v7574) & ~(v7578)) == 1) ? 0x1 : 0x0) & ((v7750 == 1) ? 0x1 : 0x0)) | (((~(v7711) & ~(v7715)) == 1) ? 0x1 : 0x0))))
  t119 = concat(0x0, ((((~(v7591) & ~(v7595)) == 1) ? 0x1 : 0x0) & ((v7853 == 1) ? 0x1 : 0x0)))
  t120 = concat(0x0, (((((~(v7591) & ~(v7595)) == 1) ? 0x1 : 0x0) & ((v7853 == 1) ? 0x1 : 0x0)) | (((~(v7770) & ~(v7774)) == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, ((((((~(v7591) & ~(v7595)) == 1) ? 0x1 : 0x0) & ((v7853 == 1) ? 0x1 : 0x0)) | (((~(v7770) & ~(v7774)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7678)))
  t122 = concat(0x0, ((v7693 + (((((~(v7574) & ~(v7578)) == 1) ? 0x1 : 0x0) & ((v7750 == 1) ? 0x1 : 0x0)) | (((~(v7711) & ~(v7715)) == 1) ? 0x1 : 0x0))) - ((((((~(v7591) & ~(v7595)) == 1) ? 0x1 : 0x0) & ((v7853 == 1) ? 0x1 : 0x0)) | (((~(v7770) & ~(v7774)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7678))))
  t123 = (v7905 & v7651)
  t124 = zext<?>(v7915)
  t125 = (v7916 << 0x38)
  t126 = (v7907 | v7918)
  t127 = (v7954 * v7925)
  t128 = (v7925 + v7946)
  t129 = (v7956 + v7946)
  t130 = (v7968 - v7978)
  t131 = (v8006 - v7978)
  t132 = (v8030 + v8022)
  t133 = (v7934 + v7459)
  t134 = (v8040 - v7978)
  t135 = (v8050 + v7978)
  t136 = (v8112 + v8104)
  t137 = (v8323 - v8316)
  t138 = (v8325 + v8344)
  t139 = -(v8543)
  t140 = (v8559 - v8543)
  t141 = (v8561 - v8555)
  t142 = (v8543 + v8583)
  t143 = -(v8583)
  t144 = (v8352 + v8325)
  t145 = (v8678 - v8461)
  t146 = (v9102 * v9100)
  t147 = (v9108 >> 0x20)
  t148 = (v9117 >> 0x3c)
  t149 = (v9110 >> (zext<64>(extract<7:0>(v9119)) & 0x3f))
  t150 = (v9126 ^ v9104)
  t151 = (v9135 * v9100)
  t152 = (v9142 ^ v9096)
  t153 = (v9098 << 0x30)
  t154 = (v9153 | v8992)
  t155 = (v9167 * v9146)
  t156 = -(v9169)
  t157 = (v9185 * v9146)
  t158 = (v9191 ^ v9096)
  t159 = (v9193 ^ v9187)
  t160 = (v9207 * v9146)
  t161 = (v9213 - v9209)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2403)
  t226 = extract<55:48>(v2403)
  t227 = extract<47:40>(v2403)
  t228 = extract<39:32>(v2403)
  t229 = extract<31:24>(v2403)
  t230 = extract<23:16>(v2403)
  t231 = extract<15:8>(v2403)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v2994)
  t247 = extract<55:48>(v2994)
  t248 = extract<47:40>(v2994)
  t249 = extract<39:32>(v2994)
  t250 = extract<31:24>(v2994)
  t251 = extract<23:16>(v2994)
  t252 = extract<15:8>(v2994)
  t253 = extract<63:56>(v3007)
  t254 = extract<55:48>(v3007)
  t255 = extract<47:40>(v3007)
  t256 = extract<39:32>(v3007)
  t257 = extract<31:24>(v3007)
  t258 = extract<23:16>(v3007)
  t259 = extract<15:8>(v3007)
  t260 = extract<63:56>(v3048)
  t261 = extract<55:48>(v3048)
  t262 = extract<47:40>(v3048)
  t263 = extract<39:32>(v3048)
  t264 = extract<31:24>(v3048)
  t265 = extract<23:16>(v3048)
  t266 = extract<15:8>(v3048)
  t267 = extract<63:56>(v3074)
  t268 = extract<55:48>(v3074)
  t269 = extract<47:40>(v3074)
  t270 = extract<39:32>(v3074)
  t271 = extract<31:24>(v3074)
  t272 = extract<23:16>(v3074)
  t273 = extract<15:8>(v3074)
  t274 = extract<63:56>(v3087)
  t275 = extract<55:48>(v3087)
  t276 = extract<47:40>(v3087)
  t277 = extract<39:32>(v3087)
  t278 = extract<31:24>(v3087)
  t279 = extract<23:16>(v3087)
  t280 = extract<15:8>(v3087)
  t281 = extract<63:56>(v3100)
  t282 = extract<55:48>(v3100)
  t283 = extract<47:40>(v3100)
  t284 = extract<39:32>(v3100)
  t285 = extract<31:24>(v3100)
  t286 = extract<23:16>(v3100)
  t287 = extract<15:8>(v3100)
  t288 = extract<63:56>(v3113)
  t289 = extract<55:48>(v3113)
  t290 = extract<47:40>(v3113)
  t291 = extract<39:32>(v3113)
  t292 = extract<31:24>(v3113)
  t293 = extract<23:16>(v3113)
  t294 = extract<15:8>(v3113)
  t295 = extract<63:56>(v3126)
  t296 = extract<55:48>(v3126)
  t297 = extract<47:40>(v3126)
  t298 = extract<39:32>(v3126)
  t299 = extract<31:24>(v3126)
  t300 = extract<23:16>(v3126)
  t301 = extract<15:8>(v3126)
  t302 = extract<63:56>(v3139)
  t303 = extract<55:48>(v3139)
  t304 = extract<47:40>(v3139)
  t305 = extract<39:32>(v3139)
  t306 = extract<31:24>(v3139)
  t307 = extract<23:16>(v3139)
  t308 = extract<15:8>(v3139)
  t309 = extract<63:56>(v3356)
  t310 = extract<55:48>(v3356)
  t311 = extract<47:40>(v3356)
  t312 = extract<39:32>(v3356)
  t313 = extract<31:24>(v3356)
  t314 = extract<23:16>(v3356)
  t315 = extract<15:8>(v3356)
  t316 = extract<63:56>(v3033)
  t317 = extract<55:48>(v3033)
  t318 = extract<47:40>(v3033)
  t319 = extract<39:32>(v3033)
  t320 = extract<31:24>(v3033)
  t321 = extract<23:16>(v3033)
  t322 = extract<15:8>(v3033)
  t323 = extract<63:56>(v3536)
  t324 = extract<55:48>(v3536)
  t325 = extract<47:40>(v3536)
  t326 = extract<39:32>(v3536)
  t327 = extract<31:24>(v3536)
  t328 = extract<23:16>(v3536)
  t329 = extract<15:8>(v3536)
  t330 = extract<31:0>(v6246)
  t331 = extract<31:0>(v6319)
  t332 = (v6416 - v6423)
  t333 = extract<31:0>(v6461)
  t334 = (v6507 - v6514)
  t335 = extract<31:0>(v6550)
  t336 = (v6589 - v6596)
  t337 = (extract<31:0>(v6608) & extract<31:0>(v6531))
  t338 = extract<31:0>(v6644)
  t339 = extract<63:56>(v7411)
  t340 = extract<55:48>(v7411)
  t341 = extract<47:40>(v7411)
  t342 = extract<39:32>(v7411)
  t343 = extract<31:24>(v7411)
  t344 = extract<23:16>(v7411)
  t345 = extract<15:8>(v7411)
  t346 = extract<31:0>(v7434)
  t347 = extract<63:56>(v7459)
  t348 = extract<55:48>(v7459)
  t349 = extract<47:40>(v7459)
  t350 = extract<39:32>(v7459)
  t351 = extract<31:24>(v7459)
  t352 = extract<23:16>(v7459)
  t353 = extract<15:8>(v7459)
  t354 = (v7444 & 0xfffffff)
  t355 = extract<31:0>(v7529)
  t356 = -(v7514)
  t357 = (v7554 + extract<31:0>(v7580))
  t358 = (v7599 & 0xfffffff)
  t359 = (v7599 - v7557)
  t360 = (v7618 - extract<31:0>(v7597))
  t361 = (0xfffffff & v7627)
  t362 = extract<63:56>(v7678)
  t363 = extract<55:48>(v7678)
  t364 = extract<47:40>(v7678)
  t365 = extract<39:32>(v7678)
  t366 = extract<31:24>(v7678)
  t367 = extract<23:16>(v7678)
  t368 = extract<15:8>(v7678)
  t369 = extract<7:0>(v7678)
  t370 = -(v7610)
  t371 = (extract<31:0>(v7529) + extract<31:0>(v7580))
  t372 = (v7736 & 0xfffffff)
  t373 = (v7636 - v7610)
  t374 = extract<63:56>(v7100)
  t375 = extract<55:48>(v7100)
  t376 = extract<47:40>(v7100)
  t377 = extract<39:32>(v7100)
  t378 = extract<31:24>(v7100)
  t379 = extract<23:16>(v7100)
  t380 = extract<15:8>(v7100)
  t381 = extract<63:56>(v7337)
  t382 = extract<55:48>(v7337)
  t383 = extract<47:40>(v7337)
  t384 = extract<39:32>(v7337)
  t385 = extract<31:24>(v7337)
  t386 = extract<23:16>(v7337)
  t387 = extract<15:8>(v7337)
  t388 = extract<63:56>(v7815)
  t389 = extract<55:48>(v7815)
  t390 = extract<47:40>(v7815)
  t391 = extract<39:32>(v7815)
  t392 = extract<31:24>(v7815)
  t393 = extract<23:16>(v7815)
  t394 = extract<15:8>(v7815)
  t395 = (v7557 + extract<31:0>(v7597))
  t396 = -(v7830)
  t397 = (v7839 & 0xfffffff)
  t398 = ((v7693 + (((((~(v7574) & ~(v7578)) == 1) ? 0x1 : 0x0) & ((v7750 == 1) ? 0x1 : 0x0)) | (((~(v7711) & ~(v7715)) == 1) ? 0x1 : 0x0))) - ((((((~(v7591) & ~(v7595)) == 1) ? 0x1 : 0x0) & ((v7853 == 1) ? 0x1 : 0x0)) | (((~(v7770) & ~(v7774)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7678)))
  t399 = zext<?>(v7914)
  t400 = extract<63:56>(v8128)
  t401 = extract<55:48>(v8128)
  t402 = extract<47:40>(v8128)
  t403 = extract<39:32>(v8128)
  t404 = extract<31:24>(v8128)
  t405 = extract<23:16>(v8128)
  t406 = extract<15:8>(v8128)
  t407 = extract<63:56>(v8299)
  t408 = extract<55:48>(v8299)
  t409 = extract<47:40>(v8299)
  t410 = extract<39:32>(v8299)
  t411 = extract<31:24>(v8299)
  t412 = extract<23:16>(v8299)
  t413 = extract<15:8>(v8299)
  t414 = extract<63:56>(v8325)
  t415 = extract<55:48>(v8325)
  t416 = extract<47:40>(v8325)
  t417 = extract<39:32>(v8325)
  t418 = extract<31:24>(v8325)
  t419 = extract<23:16>(v8325)
  t420 = extract<15:8>(v8325)
  t421 = extract<63:56>(v8613)
  t422 = extract<55:48>(v8613)
  t423 = extract<47:40>(v8613)
  t424 = extract<39:32>(v8613)
  t425 = extract<31:24>(v8613)
  t426 = extract<23:16>(v8613)
  t427 = extract<15:8>(v8613)
  t428 = extract<63:56>(v8974)
  t429 = extract<55:48>(v8974)
  t430 = extract<47:40>(v8974)
  t431 = extract<39:32>(v8974)
  t432 = extract<31:24>(v8974)
  t433 = extract<23:16>(v8974)
  t434 = extract<15:8>(v8974)
  t435 = extract<63:56>(v8982)
  t436 = extract<55:48>(v8982)
  t437 = extract<47:40>(v8982)
  t438 = extract<39:32>(v8982)
  t439 = extract<31:24>(v8982)
  t440 = extract<23:16>(v8982)
  t441 = extract<15:8>(v8982)
  t442 = extract<63:56>(v9014)
  t443 = extract<55:48>(v9014)
  t444 = extract<47:40>(v9014)
  t445 = extract<39:32>(v9014)
  t446 = extract<31:24>(v9014)
  t447 = extract<23:16>(v9014)
  t448 = extract<15:8>(v9014)
  t449 = extract<63:56>(v9012)
  t450 = extract<55:48>(v9012)
  t451 = extract<47:40>(v9012)
  t452 = extract<39:32>(v9012)
  t453 = extract<31:24>(v9012)
  t454 = extract<23:16>(v9012)
  t455 = extract<15:8>(v9012)
  t456 = extract<7:0>(v9160)
  t457 = (0x2 * extract<7:0>(v9160))
  t458 = (0x3 * extract<7:0>(v9160))
  t459 = (0x4 * extract<7:0>(v9160))
  t460 = (0x5 * extract<7:0>(v9160))
  t461 = (0x6 * extract<7:0>(v9160))
  t462 = (0x7 * extract<7:0>(v9160))
  t463 = (0x8 * extract<7:0>(v9160))
  t464 = (0x9 * extract<7:0>(v9160))
  t465 = (0xa * extract<7:0>(v9160))
  t466 = (0xb * extract<7:0>(v9160))
  t467 = (0xc * extract<7:0>(v9160))
  t468 = (0xd * extract<7:0>(v9160))
  t469 = (0xe * extract<7:0>(v9160))
  t470 = (0xf * extract<7:0>(v9160))
  t471 = (0x10 * extract<7:0>(v9160))
  t472 = (0x11 * extract<7:0>(v9160))
  t473 = (0x12 * extract<7:0>(v9160))
  t474 = (0x13 * extract<7:0>(v9160))
  t475 = (0x14 * extract<7:0>(v9160))
  t476 = (0x15 * extract<7:0>(v9160))
  t477 = (0x16 * extract<7:0>(v9160))
  t478 = (0x17 * extract<7:0>(v9160))
  t479 = (0x18 * extract<7:0>(v9160))
  t480 = (0x19 * extract<7:0>(v9160))
  t481 = (0x1a * extract<7:0>(v9160))
  t482 = (0x1b * extract<7:0>(v9160))
  t483 = (0x1c * extract<7:0>(v9160))
  t484 = (0x1d * extract<7:0>(v9160))
  t485 = (0x1e * extract<7:0>(v9160))
  t486 = (0x1f * extract<7:0>(v9160))
  t487 = (0x20 * extract<7:0>(v9160))
  t488 = (0x21 * extract<7:0>(v9160))
  t489 = (0x22 * extract<7:0>(v9160))
  t490 = (0x23 * extract<7:0>(v9160))
  t491 = (0x24 * extract<7:0>(v9160))
  t492 = (0x25 * extract<7:0>(v9160))
  t493 = (0x26 * extract<7:0>(v9160))
  t494 = (0x27 * extract<7:0>(v9160))
  t495 = (0x28 * extract<7:0>(v9160))
  t496 = (0x29 * extract<7:0>(v9160))
  t497 = (0x2a * extract<7:0>(v9160))
  t498 = (0x2b * extract<7:0>(v9160))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412dcaaf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141993472: mov rbp, rsp
    rbp = v2770;

    // 0x14199347c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1419934a9: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1419934c5: mov r13, rdx
    r13 = v2827;

    // 0x1419934fc: mov r8, rdi
    r8 = v2891;

    // 0x14199353e: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141993551: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14199355a: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14199356c: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141993571: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141993580: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14199358c: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14199359b: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1419935aa: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1419935b9: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1419935c5: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1419935d4: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1419935e0: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141993614: setb bl
    rbx = t1;

    // 0x14199361a: mov rsi, r11
    rsi = v2838;

    // 0x141993620: mov rdi, rsi
    rdi = v3211;

    // 0x141993633: or bl, r10b
    rbx = t2;

    // 0x141993639: imul r8, rdi
    r8 = v3231;

    // 0x141993667: add rax, r14
    rax = v3295;

    // 0x141993677: mov rbx, rdx
    rbx = v2827;

    // 0x14199367a: sub rbx, r15
    rbx = t3;

    // 0x14199367d: add rbx, r8
    rbx = t4;

    // 0x14199368a: add r8, rbx
    r8 = t5;

    // 0x141993691: add r8, r15
    r8 = v3033;

    // 0x1419936af: mov r8, rsi
    r8 = v3211;

    // 0x1419936c2: imul rbx, rdi
    rbx = v3398;

    // 0x1419936f0: add rax, r14
    rax = v3453;

    // 0x141993717: mov r8, rbx
    r8 = v3492;

    // 0x141993721: sub r8, r15
    r8 = t6;

    // 0x141993728: add r8, r15
    r8 = v3033;

    // 0x141993746: mov r8, rsi
    r8 = v3211;

    // 0x141993759: imul rbx, rdi
    rbx = v3578;

    // 0x14199375d: mov r10, rdx
    r10 = v2827;

    // 0x14199378f: mov rax, rsi
    rax = v3211;

    // 0x1419937a2: imul rbx, rdi
    rbx = v3655;

    // 0x1419937d8: mov rbx, rsi
    rbx = v3211;

    // 0x1419937eb: imul r14, rdi
    r14 = v3735;

    // 0x141993819: add r8, r15
    r8 = v3790;

    // 0x141993860: mov rbx, rsi
    rbx = v3211;

    // 0x141993873: imul r14, rdi
    r14 = v3894;

    // 0x1419938a1: add r8, rbx
    r8 = v3949;

    // 0x1419938ae: mov r15, rcx
    r15 = v2792;

    // 0x1419938f6: mov rax, qword ptr [rbp - 0x18]
    rax = v3180;

    // 0x1419938fa: imul r8, rax
    r8 = v4053;

    // 0x141993935: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2981;

    // 0x141993939: imul rbx, rcx
    rbx = v4094;

    // 0x141993959: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3061;

    // 0x1419939ba: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2938;

    // 0x1419939c1: or rdx, r9
    rdx = v2825;

    // 0x1419939d2: add rdi, r8
    rdi = v4309;

    // 0x1419939f7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3035;

    // 0x141993a18: add rsi, rdi
    rsi = v4381;

    // 0x141993a3a: mov rsi, r13
    rsi = v4349;

    // 0x141993a3d: mov r11, qword ptr [rbp - 0x10]
    r11 = v3126;

    // 0x141993a41: sub rsi, r11
    rsi = t7;

    // 0x141993a44: add rsi, rcx
    rsi = t8;

    // 0x141993a47: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3074;

    // 0x141993a4e: sub rcx, r11
    rcx = t9;

    // 0x141993a51: mov rdi, rax
    rdi = v4061;

    // 0x141993a54: imul rdi, rcx
    rdi = v4443;

    // 0x141993a58: sub rsi, rdi
    rsi = t10;

    // 0x141993a65: add r8, rsi
    r8 = t11;

    // 0x141993a68: sub rcx, rdi
    rcx = t12;

    // 0x141993a6b: lea rsi, [rdi + r11]
    rsi = t13;

    // 0x141993a6f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2981;

    // 0x141993a73: imul r8, rdi
    r8 = v4467;

    // 0x141993a77: add rsi, r8
    rsi = t14;

    // 0x141993a7a: sub rcx, r8
    rcx = t15;

    // 0x141993a81: mov r11, r9
    r11 = v2825;

    // 0x141993ab6: imul r9, rax
    r9 = v4554;

    // 0x141993ada: imul rsi, rdi
    rsi = v4593;

    // 0x141993b08: add r9, rdi
    r9 = v4648;

    // 0x141993b22: mov rsi, r8
    rsi = v4524;

    // 0x141993b46: add rdx, rdi
    rdx = v4722;

    // 0x141993b5a: mov rdi, r8
    rdi = v4524;

    // 0x141993b5d: mov r11, r8
    r11 = v4524;

    // 0x141993b60: xor rdi, rbx
    rdi = v4749;

    // 0x141993b67: mov rsi, rdi
    rsi = v4762;

    // 0x141993b71: mov r13, r15
    r13 = v3980;

    // 0x141993b7a: mov r8, rdi
    r8 = v4762;

    // 0x141993b84: shr r8, cl
    r8 = v4798;

    // 0x141993b94: mov r14, r11
    r14 = v4753;

    // 0x141993b97: xor r14, rdi
    r14 = v4821;

    // 0x141993b9e: mov rsi, r14
    rsi = v4832;

    // 0x141993ba5: mov r9, r14
    r9 = v4832;

    // 0x141993bc7: mov r12, r11
    r12 = v4753;

    // 0x141993bca: xor r12, r15
    r12 = v4869;

    // 0x141993bd1: mov rsi, r12
    rsi = v4891;

    // 0x141993bd8: mov rbx, r12
    rbx = v4891;

    // 0x141993c07: mov r14, r11
    r14 = v4753;

    // 0x141993c0a: xor r14, rdi
    r14 = v4953;

    // 0x141993c11: mov rsi, r14
    rsi = v4975;

    // 0x141993c18: mov r15, r14
    r15 = v4975;

    // 0x141993c32: xor r15, r14
    r15 = v4975;

    // 0x141993c72: mov r15, r11
    r15 = v4753;

    // 0x141993c75: xor r15, r14
    r15 = v5088;

    // 0x141993c7c: mov rsi, r15
    rsi = v5099;

    // 0x141993c83: mov r12, r15
    r12 = v5099;

    // 0x141993c90: xor r12, r15
    r12 = v5099;

    // 0x141993cb1: mov r10, rcx
    r10 = v5164;

    // 0x141993cc2: mov rax, qword ptr [rbp - 0x30]
    rax = v3020;

    // 0x141993cc6: mov rbx, rax
    rbx = v5186;

    // 0x141993cd0: mov rdx, rbx
    rdx = v5197;

    // 0x141993cd7: mov rsi, rbx
    rsi = v5197;

    // 0x141993cda: mov r11, qword ptr [rbp - 0x48]
    r11 = v3685;

    // 0x141993cfa: mov rbx, rax
    rbx = v5186;

    // 0x141993d04: mov rdx, rbx
    rdx = v5254;

    // 0x141993d0b: mov r14, rbx
    r14 = v5254;

    // 0x141993d16: shr r14, cl
    r14 = v5271;

    // 0x141993d3a: mov r14, rax
    r14 = v5186;

    // 0x141993d44: mov rdx, r14
    rdx = v5325;

    // 0x141993d4b: mov r15, r14
    r15 = v5325;

    // 0x141993d77: mov r10, qword ptr [rbp - 0x18]
    r10 = v3180;

    // 0x141993d8f: sub r8, rdi
    r8 = v5411;

    // 0x141993d92: imul r8, rdx
    r8 = v5413;

    // 0x141993da6: mov r15, rax
    r15 = v5186;

    // 0x141993db0: mov rdx, r15
    rdx = v5445;

    // 0x141993db7: mov r12, r15
    r12 = v5445;

    // 0x141993de4: mov r9, rdx
    r9 = v5520;

    // 0x141993df5: mov r14, rax
    r14 = v5186;

    // 0x141993dff: mov rdx, r14
    rdx = v5537;

    // 0x141993e06: mov r15, r14
    r15 = v5537;

    // 0x141993e25: add r8, rdi
    r8 = v5421;

    // 0x141993e3c: add rsi, r8
    rsi = v5606;

    // 0x141993e49: mov r9, rax
    r9 = v5186;

    // 0x141993e4c: mov r10, rax
    r10 = v5186;

    // 0x141993e56: mov rdx, r10
    rdx = v5657;

    // 0x141993e68: mov rdi, r10
    rdi = v5657;

    // 0x141993e82: mov rbx, r9
    rbx = v5646;

    // 0x141993e85: mov r11, r9
    r11 = v5646;

    // 0x141993e8f: mov rdx, rbx
    rdx = v5738;

    // 0x141993e96: mov r14, rbx
    r14 = v5738;

    // 0x141993eae: mov r9, qword ptr [rbp - 0x20]
    r9 = v2981;

    // 0x141993ecf: imul r13, rcx
    r13 = v5799;

    // 0x141993f0a: mov rbx, r11
    rbx = v5729;

    // 0x141993f14: mov rdx, rbx
    rdx = v5899;

    // 0x141993f1b: mov r14, rbx
    r14 = v5899;

    // 0x141993f5a: mov r14, r11
    r14 = v5729;

    // 0x141993f64: mov rdx, r14
    rdx = v6000;

    // 0x141993f6b: mov r15, r14
    r15 = v6000;

    // 0x141993fac: mov r14, r11
    r14 = v5729;

    // 0x141993fb6: mov rdx, r14
    rdx = v6101;

    // 0x141993fbd: mov r15, r14
    r15 = v6101;

    // 0x141993fe8: mov rax, r15
    rax = v6170;

    // 0x14199400c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3126;

    // 0x141994010: mov r10, r11
    r10 = v6229;

    // 0x141994013: xor r10, r9
    r10 = t16;

    // 0x141994016: imul r10, r9
    r10 = t17;

    // 0x14199401a: mov rdx, r10
    rdx = v6240;

    // 0x14199401d: shr rdx, 0x3c
    rdx = t18;

    // 0x141994021: mov r13, qword ptr [rbp - 0x68]
    r13 = v4777;

    // 0x14199402c: mov r14, r10
    r14 = v6240;

    // 0x141994031: shr r14, cl
    r14 = t19;

    // 0x141994034: mov ecx, edx
    rcx = t20;

    // 0x141994036: shr r14, cl
    r14 = t21;

    // 0x141994039: xor r14, r10
    r14 = t22;

    // 0x141994046: mov r15, r11
    r15 = v6229;

    // 0x141994049: mov r12, r11
    r12 = v6229;

    // 0x14199404c: xor r15, rbx
    r15 = t23;

    // 0x14199404f: imul r15, rbx
    r15 = t24;

    // 0x141994053: mov rdx, r15
    rdx = v6313;

    // 0x141994056: shr rdx, 0x3c
    rdx = t25;

    // 0x14199405a: mov r10, r15
    r10 = v6313;

    // 0x14199405f: shr r10, cl
    r10 = t26;

    // 0x141994062: mov ecx, edx
    rcx = t27;

    // 0x141994064: shr r10, cl
    r10 = t28;

    // 0x141994067: imul r14, r9
    r14 = t29;

    // 0x14199406b: xor r10, r15
    r10 = t30;

    // 0x14199406e: imul r10, rbx
    r10 = t31;

    // 0x141994076: mov r11, qword ptr [rbp - 0x50]
    r11 = v2825;

    // 0x141994080: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5820;

    // 0x141994087: lea r9, [r8 + rdi]
    r9 = v6377;

    // 0x1419940a6: xor r14, r10
    r14 = t32;

    // 0x1419940b8: sete bl
    rbx = t33;

    // 0x1419940c5: mov r15, r12
    r15 = v6304;

    // 0x1419940c8: mov rsi, r12
    rsi = v6304;

    // 0x1419940cb: xor r15, r14
    r15 = t34;

    // 0x1419940ce: imul r15, r14
    r15 = t35;

    // 0x1419940d2: mov rdx, r15
    rdx = v6455;

    // 0x1419940d5: shr rdx, 0x3c
    rdx = t36;

    // 0x1419940d9: mov r12, r15
    r12 = v6455;

    // 0x1419940de: shr r12, cl
    r12 = t37;

    // 0x1419940e1: mov ecx, edx
    rcx = t38;

    // 0x1419940e3: shr r12, cl
    r12 = t39;

    // 0x1419940e9: xor r12, r15
    r12 = t40;

    // 0x1419940ec: imul r12, r14
    r12 = t41;

    // 0x1419940f0: xor r12, r10
    r12 = t42;

    // 0x141994103: sete r11b
    r11 = t43;

    // 0x141994111: mov r15, rsi
    r15 = v6446;

    // 0x141994114: xor r15, r14
    r15 = t44;

    // 0x141994117: imul r15, r14
    r15 = t45;

    // 0x14199411b: mov rdx, r15
    rdx = v6544;

    // 0x14199411e: shr rdx, 0x3c
    rdx = t46;

    // 0x141994122: mov r12, r15
    r12 = v6544;

    // 0x141994127: shr r12, cl
    r12 = t47;

    // 0x14199412a: mov ecx, edx
    rcx = t48;

    // 0x14199412c: shr r12, cl
    r12 = t49;

    // 0x14199412f: xor r12, r15
    r12 = t50;

    // 0x141994132: imul r12, r14
    r12 = t51;

    // 0x141994136: xor r12, r10
    r12 = t52;

    // 0x14199414b: sete cl
    rcx = t53;

    // 0x14199414e: and ecx, r11d
    rcx = t54;

    // 0x141994153: mov r15, rcx
    r15 = v6618;

    // 0x141994160: mov rbx, rsi
    rbx = v6446;

    // 0x141994163: xor rbx, r11
    rbx = t55;

    // 0x141994166: imul rbx, r11
    rbx = t56;

    // 0x14199416a: mov rdx, rbx
    rdx = v6638;

    // 0x14199416d: shr rdx, 0x3c
    rdx = t57;

    // 0x141994171: mov r14, rbx
    r14 = v6638;

    // 0x141994176: shr r14, cl
    r14 = t58;

    // 0x141994179: mov ecx, edx
    rcx = t59;

    // 0x14199417b: shr r14, cl
    r14 = t60;

    // 0x14199417e: xor r14, rbx
    r14 = t61;

    // 0x141994181: imul r14, r11
    r14 = t62;

    // 0x141994185: xor r14, r10
    r14 = t63;

    // 0x141994188: sub r14, qword ptr [rbp - 0x18]
    r14 = t64;

    // 0x14199418c: sub r14, r8
    r14 = t65;

    // 0x14199418f: sub r14, rdi
    r14 = v6698;

    // 0x141994192: sub r14, r13
    r14 = v6706;

    // 0x14199419f: add rax, r14
    rax = t66;

    // 0x1419941a9: add r9, r13
    r9 = v6732;

    // 0x1419941bd: add rcx, rax
    rcx = v6750;

    // 0x1419941ce: mov r8, qword ptr [rbp - 0x68]
    r8 = v4777;

    // 0x1419941e2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2994;

    // 0x1419941e6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3087;

    // 0x1419941ed: sub rdi, rsi
    rdi = t67;

    // 0x1419941f0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5164;

    // 0x1419941f8: add rsi, rcx
    rsi = v6804;

    // 0x141994208: mov rax, qword ptr [rbp - 0x100]
    rax = v3590;

    // 0x141994216: sub rax, rsi
    rax = t68;

    // 0x141994219: add rdx, rax
    rdx = t69;

    // 0x14199421c: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v6866;

    // 0x141994224: add rcx, rdx
    rcx = v6874;

    // 0x141994227: sub rdi, rcx
    rdi = t70;

    // 0x14199422a: add rdx, rsi
    rdx = t71;

    // 0x14199422d: mov rax, rdi
    rax = v6886;

    // 0x141994230: mov r11, qword ptr [rbp - 0x48]
    r11 = v5570;

    // 0x14199423b: mov r13, r8
    r13 = v6783;

    // 0x141994244: mov r8, qword ptr [rbp - 0x28]
    r8 = v4399;

    // 0x141994259: sub r8, rdx
    r8 = t72;

    // 0x14199425c: sub r8, rax
    r8 = v6944;

    // 0x14199425f: mov r10, qword ptr [rbp - 0x90]
    r10 = v5807;

    // 0x141994266: imul r8, r10
    r8 = v6952;

    // 0x14199426a: sub rcx, rdx
    rcx = t72;

    // 0x14199426d: sub rcx, rax
    rcx = v6966;

    // 0x141994270: sub rcx, r8
    rcx = t73;

    // 0x141994273: mov r9, qword ptr [rbp - 0x58]
    r9 = v3100;

    // 0x141994277: mov rsi, r9
    rsi = v6990;

    // 0x14199427a: sub rsi, rdx
    rsi = t74;

    // 0x14199427d: sub rsi, rax
    rsi = v6994;

    // 0x141994280: sub rsi, r8
    rsi = t75;

    // 0x141994283: add r8, rax
    r8 = v6962;

    // 0x141994286: mov rax, rdi
    rax = v6886;

    // 0x141994289: sub rax, r8
    rax = t76;

    // 0x14199428c: add r8, rdx
    r8 = t77;

    // 0x14199428f: mov r14, qword ptr [rbp - 0x88]
    r14 = v6141;

    // 0x14199429a: sub rsi, rcx
    rsi = v7010;

    // 0x14199429d: sub rax, rcx
    rax = v7028;

    // 0x1419942a0: add r8, rcx
    r8 = v7036;

    // 0x1419942a3: mov r12, qword ptr [rbp - 0x20]
    r12 = v6399;

    // 0x1419942ab: sub rax, rsi
    rax = v7058;

    // 0x1419942ae: add r8, rsi
    r8 = v7066;

    // 0x1419942b5: add r8, rax
    r8 = v7088;

    // 0x1419942b8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3007;

    // 0x1419942bc: sub rdi, r9
    rdi = t78;

    // 0x1419942cf: or rcx, r11
    rcx = v6904;

    // 0x1419942da: add r9, rcx
    r9 = v6990;

    // 0x1419942e7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3020;

    // 0x1419942ef: sub rbx, r9
    rbx = t79;

    // 0x1419942f2: imul rbx, r10
    rbx = v7183;

    // 0x1419942f6: add rcx, rbx
    rcx = v7191;

    // 0x1419942f9: sub rdi, rcx
    rdi = t80;

    // 0x1419942fc: sub rsi, r9
    rsi = t81;

    // 0x1419942ff: sub rsi, rbx
    rsi = t82;

    // 0x14199430f: mov rcx, r11
    rcx = v7229;

    // 0x141994312: sub rcx, r9
    rcx = t83;

    // 0x141994315: sub rcx, rbx
    rcx = t84;

    // 0x141994318: add rbx, r9
    rbx = t85;

    // 0x14199431f: sub rcx, rsi
    rcx = v7246;

    // 0x141994322: sub rdi, rsi
    rdi = v7203;

    // 0x141994325: add rbx, rsi
    rbx = v7254;

    // 0x141994332: add rcx, r9
    rcx = t86;

    // 0x141994339: mov rsi, rdi
    rsi = v7274;

    // 0x14199433c: sub rsi, rcx
    rsi = v7304;

    // 0x14199433f: add rbx, rcx
    rbx = v7282;

    // 0x14199434a: add rbx, rsi
    rbx = v7314;

    // 0x14199434d: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3033;

    // 0x141994358: sub rsi, r11
    rsi = t87;

    // 0x141994365: add rcx, rsi
    rcx = t88;

    // 0x141994371: or rax, r15
    rax = v7385;

    // 0x141994374: imul rax, rcx
    rax = v7368;

    // 0x14199437b: add r9, rax
    r9 = t89;

    // 0x141994382: mov r12, qword ptr [rbp - 0x28]
    r12 = v4399;

    // 0x141994389: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3126;

    // 0x14199438d: or eax, edi
    rax = t90;

    // 0x14199438f: lea r13d, [r12 + rdi]
    r13 = t91;

    // 0x141994393: mov r10d, r13d
    r10 = t91;

    // 0x141994399: mov rax, qword ptr [rbp - 0x78]
    rax = v3048;

    // 0x14199439d: sub rax, qword ptr [rbp - 0x38]
    rax = t92;

    // 0x1419943af: add rax, r11
    rax = t93;

    // 0x1419943c7: and r10d, r9d
    r10 = t94;

    // 0x1419943cd: shr rdi, 0x1c
    rdi = t95;

    // 0x1419943d1: mov rcx, r12
    rcx = v7430;

    // 0x1419943de: lea r14d, [rcx + rdi]
    r14 = t96;

    // 0x1419943e2: or ecx, edi
    rcx = t97;

    // 0x1419943e9: seta sil
    rsi = t98;

    // 0x1419943f2: seta dl
    rdx = t99;

    // 0x1419943f5: add r14d, esi
    r14 = t100;

    // 0x1419943f8: mov r10d, r14d
    r10 = t100;

    // 0x1419943fb: and r10d, r9d
    r10 = t101;

    // 0x1419943fe: sub r14d, ecx
    r14 = t102;

    // 0x141994401: sub r14d, edx
    r14 = t103;

    // 0x141994404: and r9d, r14d
    r9 = t104;

    // 0x141994407: shl r14, 0x1c
    r14 = t105;

    // 0x14199440b: or r13, r14
    r13 = v7644;

    // 0x141994416: mov r14, qword ptr [rbp - 0x10]
    r14 = v3126;

    // 0x14199441a: shr r14, 0x38
    r14 = t106;

    // 0x141994425: or al, r14b
    rax = t107;

    // 0x14199442e: seta al
    rax = t108;

    // 0x14199443b: mov r15, qword ptr [rbp - 0x110]
    r15 = v4660;

    // 0x141994442: mov r14, qword ptr [rbp - 0x108]
    r14 = v4730;

    // 0x14199444d: add edi, esi
    rdi = t109;

    // 0x141994455: sete dil
    rdi = t110;

    // 0x141994459: and sil, dil
    rsi = t111;

    // 0x14199445c: or sil, al
    rsi = t112;

    // 0x141994462: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x141994469: mov r10, qword ptr [rbp - 0x18]
    r10 = v6762;

    // 0x141994478: seta bl
    rbx = t113;

    // 0x14199447b: mov r8, qword ptr [rbp - 0x60]
    r8 = v7411;

    // 0x141994483: mov r8, rdi
    r8 = v7776;

    // 0x141994486: add ecx, edx
    rcx = t114;

    // 0x141994488: neg ecx
    rcx = t115;

    // 0x141994490: sete al
    rax = t116;

    // 0x141994493: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7658;

    // 0x141994497: add dil, byte ptr [rbp - 0x10]
    rdi = t117;

    // 0x14199449b: add dil, sil
    rdi = t118;

    // 0x14199449e: and dl, al
    rdx = t119;

    // 0x1419944a0: or dl, bl
    rdx = t120;

    // 0x1419944a2: add dl, byte ptr [rbp - 1]
    rdx = t121;

    // 0x1419944a5: sub dil, dl
    rdi = t122;

    // 0x1419944b2: and rcx, r13
    rcx = t123;

    // 0x1419944b5: movzx eax, dil
    rax = t124;

    // 0x1419944b9: shl rax, 0x38
    rax = t125;

    // 0x1419944bd: or rcx, rax
    rcx = t126;

    // 0x1419944c0: mov r9, qword ptr [rbp - 0x58]
    r9 = v7488;

    // 0x1419944c4: sub r11, r9
    r11 = v7478;

    // 0x1419944c7: mov rdx, r11
    rdx = v7934;

    // 0x1419944ca: mov r10, qword ptr [rbp - 0x38]
    r10 = v6839;

    // 0x1419944db: imul rax, rcx
    rax = t127;

    // 0x1419944df: add rcx, rdx
    rcx = t128;

    // 0x1419944e2: add rax, rdx
    rax = t129;

    // 0x1419944e5: mov r15, qword ptr [rbp - 0x90]
    r15 = v5807;

    // 0x1419944ec: imul rcx, r15
    rcx = v7960;

    // 0x1419944f0: sub rax, rcx
    rax = t130;

    // 0x1419944f3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6141;

    // 0x1419944fe: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7229;

    // 0x141994505: sub rdx, r9
    rdx = v7998;

    // 0x141994508: sub rdx, rcx
    rdx = t131;

    // 0x14199450b: sub rdx, rax
    rdx = v8014;

    // 0x141994518: add rsi, rdx
    rsi = t132;

    // 0x14199451b: add r11, qword ptr [rbp - 0x78]
    r11 = t133;

    // 0x14199451f: mov rdx, r9
    rdx = v7932;

    // 0x141994522: add rdx, r10
    rdx = v7944;

    // 0x141994525: sub r11, rcx
    r11 = t134;

    // 0x141994528: add rdx, rcx
    rdx = t135;

    // 0x14199452b: sub r11, rax
    r11 = v8058;

    // 0x14199452e: add rdx, rax
    rdx = v8066;

    // 0x141994531: mov r10, qword ptr [rbp - 0x20]
    r10 = v6399;

    // 0x141994539: sub r11, rsi
    r11 = v8074;

    // 0x14199453c: add rdx, rsi
    rdx = v8082;

    // 0x141994549: add rax, rdx
    rax = t136;

    // 0x14199454c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6625;

    // 0x141994554: add rax, r11
    rax = v8114;

    // 0x14199455e: mov rax, rdi
    rax = v7990;

    // 0x141994561: mov r11, rdi
    r11 = v7990;

    // 0x141994564: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3061;

    // 0x14199458b: add rcx, rsi
    rcx = v8151;

    // 0x14199458e: mov rax, qword ptr [rbp - 0x138]
    rax = v3492;

    // 0x141994595: sub rax, rsi
    rax = v8177;

    // 0x141994598: add rax, rdx
    rax = v8179;

    // 0x14199459f: add rcx, rax
    rcx = v8195;

    // 0x1419945a2: sub rdx, rax
    rdx = v8165;

    // 0x1419945a9: add rdx, rcx
    rdx = v8199;

    // 0x1419945b3: mov rax, qword ptr [rbp - 0xc0]
    rax = v2938;

    // 0x1419945ba: or rax, r10
    rax = v8090;

    // 0x1419945bd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5866;

    // 0x1419945c4: or rcx, rax
    rcx = v8247;

    // 0x1419945c7: mov rax, qword ptr [rbp - 0xe8]
    rax = v5974;

    // 0x1419945d8: or rax, rbx
    rax = v8265;

    // 0x1419945db: mov r10, rbx
    r10 = v8122;

    // 0x1419945de: mov rcx, rax
    rcx = v8272;

    // 0x1419945eb: imul rax, rcx
    rax = v8283;

    // 0x1419945fc: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v3074;

    // 0x141994619: mov rax, qword ptr [rbp - 0x80]
    rax = v3139;

    // 0x14199461d: sub rax, rcx
    rax = t137;

    // 0x14199462e: lea rsi, [rax + rdx]
    rsi = t138;

    // 0x141994637: sub rdx, rsi
    rdx = v8344;

    // 0x14199463a: mov r8, rdx
    r8 = v8352;

    // 0x14199464a: mov rax, qword ptr [rbp - 0x118]
    rax = v4753;

    // 0x141994655: lea r13, [r8 + rax]
    r13 = v8362;

    // 0x141994659: add rdi, r8
    rdi = v8362;

    // 0x14199465c: mov rax, qword ptr [rbp - 0xf8]
    rax = v6170;

    // 0x141994690: add rax, rbx
    rax = v8414;

    // 0x141994693: imul rax, qword ptr [rbp - 0xa0]
    rax = v8416;

    // 0x1419946b4: imul r13, r15
    r13 = v8378;

    // 0x1419946c7: sub rbx, r14
    rbx = v8439;

    // 0x1419946d7: imul r12, r15
    r12 = v8502;

    // 0x1419946ef: or r11, r15
    r11 = v7976;

    // 0x1419946f2: mov rax, qword ptr [rbp - 0x148]
    rax = v3113;

    // 0x1419946f9: mov r15, qword ptr [rbp - 0x130]
    r15 = v4327;

    // 0x141994700: sub r15, rax
    r15 = t139;

    // 0x141994703: imul r11, r15
    r11 = v8547;

    // 0x141994707: mov r15, qword ptr [rbp - 0x140]
    r15 = v2891;

    // 0x14199470e: sub r15, rax
    r15 = t140;

    // 0x141994711: sub r15, r11
    r15 = t141;

    // 0x141994714: mov r8, qword ptr [rbp - 0x20]
    r8 = v6399;

    // 0x14199471c: add r15, r11
    r15 = v8555;

    // 0x14199471f: add rax, r15
    rax = t142;

    // 0x141994722: neg r15
    r15 = t143;

    // 0x141994725: mov r11, r10
    r11 = v8279;

    // 0x14199472c: add r15, rax
    r15 = v8591;

    // 0x14199472f: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x14199473d: add rsi, rcx
    rsi = v8316;

    // 0x141994740: mov rax, qword ptr [rbp - 0x30]
    rax = v7229;

    // 0x14199474a: sub rax, rdi
    rax = v8652;

    // 0x14199475a: add rdx, qword ptr [rbp - 0x80]
    rdx = t144;

    // 0x14199475e: sub rdx, r13
    rdx = t145;

    // 0x141994764: sub rdx, rdi
    rdx = v8686;

    // 0x141994767: add rsi, rdi
    rsi = v8694;

    // 0x14199476e: sub rdx, rcx
    rdx = v8702;

    // 0x141994771: add rsi, rcx
    rsi = v8710;

    // 0x141994785: add rcx, rdx
    rcx = v8748;

    // 0x14199478f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5044;

    // 0x1419947aa: add rax, qword ptr [rbp - 0x28]
    rax = v8783;

    // 0x1419947c4: sub rbx, r9
    rbx = v8514;

    // 0x1419947d8: sub rbx, rcx
    rbx = v8816;

    // 0x1419947ec: add rax, qword ptr [rbp - 0xb8]
    rax = v3035;

    // 0x1419947f7: add rax, r14
    rax = v8868;

    // 0x1419947fd: add rax, r9
    rax = v8884;

    // 0x141994800: add rax, rcx
    rax = v8892;

    // 0x141994803: add rax, rdx
    rax = v8900;

    // 0x141994817: mov r12, r10
    r12 = v8621;

    // 0x141994821: pop rbp
    rbp = v2057;

    // 0x1403c4c81: mov rsp, r12
    rsp = v8934;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7100;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7337;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7815;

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
    r9 = v8128;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8219;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8299;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8613;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8752;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8968;

    // 0x14014ff7b: mov rax, rcx
    rax = v8962;

    // 0x14014ff88: mov r10, rsi
    r10 = v9096;

    // 0x14014ff8b: imul r10, r8
    r10 = t146;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9104;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t147;

    // 0x14014ff96: mov rcx, r10
    rcx = v9104;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t148;

    // 0x14014ff9d: shr rbx, cl
    rbx = t149;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9018;

    // 0x14014ffa3: xor rbx, r10
    rbx = t150;

    // 0x14014ffa6: imul rbx, r8
    rbx = t151;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t152;

    // 0x14014ffad: shl rax, 0x30
    rax = t153;

    // 0x14014ffb1: or rax, r9
    rax = t154;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t155;

    // 0x14014ffc9: neg rcx
    rcx = t156;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t157;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t158;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t159;

    // 0x14014fff8: imul rdx, rbx
    rdx = t160;

    // 0x140150003: sub r9, rdx
    r9 = t161;

    // 0x140150006: mov rdx, rax
    rdx = v9160;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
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
    *(uint8_t*)0x7fff001fee97 = t176;
    *(uint8_t*)0x7fff001fee96 = t177;
    *(uint8_t*)0x7fff001fee95 = t178;
    *(uint8_t*)0x7fff001fee94 = t179;
    *(uint8_t*)0x7fff001fee93 = t180;
    *(uint8_t*)0x7fff001fee92 = t181;
    *(uint8_t*)0x7fff001fee91 = t182;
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
    *(uint8_t*)0x7fff001feecf = t183;
    *(uint8_t*)0x7fff001feece = t184;
    *(uint8_t*)0x7fff001feecd = t185;
    *(uint8_t*)0x7fff001feecc = t186;
    *(uint8_t*)0x7fff001feecb = t187;
    *(uint8_t*)0x7fff001feeca = t188;
    *(uint8_t*)0x7fff001feec9 = t189;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001fef2f = t197;
    *(uint8_t*)0x7fff001fef2e = t198;
    *(uint8_t*)0x7fff001fef2d = t199;
    *(uint8_t*)0x7fff001fef2c = t200;
    *(uint8_t*)0x7fff001fef2b = t201;
    *(uint8_t*)0x7fff001fef2a = t202;
    *(uint8_t*)0x7fff001fef29 = t203;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t204;
    *(uint8_t*)0x7fff001fef3e = t205;
    *(uint8_t*)0x7fff001fef3d = t206;
    *(uint8_t*)0x7fff001fef3c = t207;
    *(uint8_t*)0x7fff001fef3b = t208;
    *(uint8_t*)0x7fff001fef3a = t209;
    *(uint8_t*)0x7fff001fef39 = t210;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t211;
    *(uint8_t*)0x7fff001fef46 = t212;
    *(uint8_t*)0x7fff001fef45 = t213;
    *(uint8_t*)0x7fff001fef44 = t214;
    *(uint8_t*)0x7fff001fef43 = t215;
    *(uint8_t*)0x7fff001fef42 = t216;
    *(uint8_t*)0x7fff001fef41 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t232;
    *(uint8_t*)0x7fff001fef9e = t233;
    *(uint8_t*)0x7fff001fef9d = t234;
    *(uint8_t*)0x7fff001fef9c = t235;
    *(uint8_t*)0x7fff001fef9b = t236;
    *(uint8_t*)0x7fff001fef9a = t237;
    *(uint8_t*)0x7fff001fef99 = t238;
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
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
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

    // 0x1403fdf01: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412dcac0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412dcad1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141993471: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14199348e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc42b79faa0e470f;

    // 0x1419934a2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc42b79faa0e4710;

    // 0x1419934ff: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x26;
    *(uint8_t*)0x7fff001fecf6 = 0x35;
    *(uint8_t*)0x7fff001fecf5 = 0x66;
    *(uint8_t*)0x7fff001fecf4 = 0x33;
    *(uint8_t*)0x7fff001fecf3 = 0x4f;
    *(uint8_t*)0x7fff001fecf2 = 0x7f;
    *(uint8_t*)0x7fff001fecf1 = 0x88;
    *(uint64_t*)0x7fff001fecf0 = v2891;

    // 0x141993520: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x2acbd4cbae381cd;

    // 0x141993527: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2938;

    // 0x14199353b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x2acbd4cbae381ce;

    // 0x141993542: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x9b;
    *(uint8_t*)0x7fff001fed66 = 0x4b;
    *(uint8_t*)0x7fff001fed65 = 0x91;
    *(uint8_t*)0x7fff001fed64 = 0xf0;
    *(uint8_t*)0x7fff001fed63 = 0xe2;
    *(uint8_t*)0x7fff001fed62 = 0xba;
    *(uint8_t*)0x7fff001fed61 = 0xbb;
    *(uint64_t*)0x7fff001fed60 = v2968;

    // 0x14199354d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2981;

    // 0x141993556: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t246;
    *(uint8_t*)0x7fff001fedfe = t247;
    *(uint8_t*)0x7fff001fedfd = t248;
    *(uint8_t*)0x7fff001fedfc = t249;
    *(uint8_t*)0x7fff001fedfb = t250;
    *(uint8_t*)0x7fff001fedfa = t251;
    *(uint8_t*)0x7fff001fedf9 = t252;
    *(uint64_t*)0x7fff001fedf8 = v2994;

    // 0x14199355f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t253;
    *(uint8_t*)0x7fff001fedf6 = t254;
    *(uint8_t*)0x7fff001fedf5 = t255;
    *(uint8_t*)0x7fff001fedf4 = t256;
    *(uint8_t*)0x7fff001fedf3 = t257;
    *(uint8_t*)0x7fff001fedf2 = t258;
    *(uint8_t*)0x7fff001fedf1 = t259;
    *(uint64_t*)0x7fff001fedf0 = v3007;

    // 0x141993568: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3020;

    // 0x141993579: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3035;

    // 0x141993588: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t260;
    *(uint8_t*)0x7fff001fedbe = t261;
    *(uint8_t*)0x7fff001fedbd = t262;
    *(uint8_t*)0x7fff001fedbc = t263;
    *(uint8_t*)0x7fff001fedbb = t264;
    *(uint8_t*)0x7fff001fedba = t265;
    *(uint8_t*)0x7fff001fedb9 = t266;
    *(uint64_t*)0x7fff001fedb8 = v3048;

    // 0x141993594: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3061;

    // 0x1419935a3: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t267;
    *(uint8_t*)0x7fff001fed6e = t268;
    *(uint8_t*)0x7fff001fed6d = t269;
    *(uint8_t*)0x7fff001fed6c = t270;
    *(uint8_t*)0x7fff001fed6b = t271;
    *(uint8_t*)0x7fff001fed6a = t272;
    *(uint8_t*)0x7fff001fed69 = t273;
    *(uint64_t*)0x7fff001fed68 = v3074;

    // 0x1419935b2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t274;
    *(uint8_t*)0x7fff001fed16 = t275;
    *(uint8_t*)0x7fff001fed15 = t276;
    *(uint8_t*)0x7fff001fed14 = t277;
    *(uint8_t*)0x7fff001fed13 = t278;
    *(uint8_t*)0x7fff001fed12 = t279;
    *(uint8_t*)0x7fff001fed11 = t280;
    *(uint64_t*)0x7fff001fed10 = v3087;

    // 0x1419935c1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t281;
    *(uint8_t*)0x7fff001fedde = t282;
    *(uint8_t*)0x7fff001feddd = t283;
    *(uint8_t*)0x7fff001feddc = t284;
    *(uint8_t*)0x7fff001feddb = t285;
    *(uint8_t*)0x7fff001fedda = t286;
    *(uint8_t*)0x7fff001fedd9 = t287;
    *(uint64_t*)0x7fff001fedd8 = v3100;

    // 0x1419935cd: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t288;
    *(uint8_t*)0x7fff001fecee = t289;
    *(uint8_t*)0x7fff001feced = t290;
    *(uint8_t*)0x7fff001fecec = t291;
    *(uint8_t*)0x7fff001feceb = t292;
    *(uint8_t*)0x7fff001fecea = t293;
    *(uint8_t*)0x7fff001fece9 = t294;
    *(uint64_t*)0x7fff001fece8 = v3113;

    // 0x1419935dc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
    *(uint64_t*)0x7fff001fee20 = v3126;

    // 0x1419935e8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t302;
    *(uint8_t*)0x7fff001fedb6 = t303;
    *(uint8_t*)0x7fff001fedb5 = t304;
    *(uint8_t*)0x7fff001fedb4 = t305;
    *(uint8_t*)0x7fff001fedb3 = t306;
    *(uint8_t*)0x7fff001fedb2 = t307;
    *(uint8_t*)0x7fff001fedb1 = t308;
    *(uint64_t*)0x7fff001fedb0 = v3139;

    // 0x1419935ec: mov qword ptr [rsi + r11], r8
    *(uint64_t*)0x7fff001fece0 = v2899;

    // 0x1419935fc: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x222c815b054d59a8;

    // 0x141993603: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3180;

    // 0x141993611: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x222c815b054d59a7;

    // 0x14199369e: mov qword ptr [rbx + rax], r8
    *(uint8_t*)0x7fff001fece7 = t309;
    *(uint8_t*)0x7fff001fece6 = t310;
    *(uint8_t*)0x7fff001fece5 = t311;
    *(uint8_t*)0x7fff001fece4 = t312;
    *(uint8_t*)0x7fff001fece3 = t313;
    *(uint8_t*)0x7fff001fece2 = t314;
    *(uint8_t*)0x7fff001fece1 = t315;
    *(uint64_t*)0x7fff001fece0 = v3356;

    // 0x141993710: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0xe5;
    *(uint8_t*)0x7fff001fecfe = 0xf3;
    *(uint8_t*)0x7fff001fecfd = 0x93;
    *(uint8_t*)0x7fff001fecfc = 0x72;
    *(uint8_t*)0x7fff001fecfb = 0xc3;
    *(uint8_t*)0x7fff001fecfa = 0x7f;
    *(uint8_t*)0x7fff001fecf9 = 0x58;
    *(uint64_t*)0x7fff001fecf8 = v3492;

    // 0x14199371a: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t316;
    *(uint8_t*)0x7fff001fed0e = t317;
    *(uint8_t*)0x7fff001fed0d = t318;
    *(uint8_t*)0x7fff001fed0c = t319;
    *(uint8_t*)0x7fff001fed0b = t320;
    *(uint8_t*)0x7fff001fed0a = t321;
    *(uint8_t*)0x7fff001fed09 = t322;
    *(uint64_t*)0x7fff001fed08 = v3033;

    // 0x141993735: mov qword ptr [rbx + rax], r8
    *(uint8_t*)0x7fff001fece7 = t323;
    *(uint8_t*)0x7fff001fece6 = t324;
    *(uint8_t*)0x7fff001fece5 = t325;
    *(uint8_t*)0x7fff001fece4 = t326;
    *(uint8_t*)0x7fff001fece3 = t327;
    *(uint8_t*)0x7fff001fece2 = t328;
    *(uint8_t*)0x7fff001fece1 = t329;
    *(uint64_t*)0x7fff001fece0 = v3536;

    // 0x1419937b3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3685;

    // 0x1419938d5: mov dword ptr [rbx + r8], edi
    *(uint8_t*)0x7fff001fece3 = 0x92;
    *(uint8_t*)0x7fff001fece2 = 0x43;
    *(uint8_t*)0x7fff001fece1 = 0xea;
    *(uint32_t*)0x7fff001fece0 = 0x9243eaf9;

    // 0x14199399a: mov dword ptr [rdi + rdx], ebx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint32_t*)0x7fff001ff07c = 0x0;

    // 0x1419939c8: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3590;

    // 0x1419939e3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4327;

    // 0x141993a29: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4399;

    // 0x141993a84: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2825;

    // 0x141993b0b: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x55;
    *(uint8_t*)0x7fff001fed26 = 0xe5;
    *(uint8_t*)0x7fff001fed25 = 0x71;
    *(uint8_t*)0x7fff001fed24 = 0xc9;
    *(uint8_t*)0x7fff001fed23 = 0xbd;
    *(uint8_t*)0x7fff001fed22 = 0xd5;
    *(uint8_t*)0x7fff001fed21 = 0x6a;
    *(uint64_t*)0x7fff001fed20 = v4660;

    // 0x141993b49: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v4730;

    // 0x141993bc0: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141993c00: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4753;

    // 0x141993c4c: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xda;
    *(uint8_t*)0x7fff001fed8e = 0xe0;
    *(uint8_t*)0x7fff001fed8d = 0x6a;
    *(uint8_t*)0x7fff001fed8c = 0xc3;
    *(uint8_t*)0x7fff001fed8b = 0x36;
    *(uint8_t*)0x7fff001fed8a = 0x8c;
    *(uint8_t*)0x7fff001fed89 = 0x7e;
    *(uint64_t*)0x7fff001fed88 = v5044;

    // 0x141993ca4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x271d7f1f395a3475;

    // 0x141993cb4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5164;

    // 0x141993d7e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5393;

    // 0x141993dde: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8bd298b35790da2e;

    // 0x141993e17: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5570;

    // 0x141993e5d: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xda;
    *(uint8_t*)0x7fff001fedce = 0x78;
    *(uint8_t*)0x7fff001fedcd = 0x9;
    *(uint8_t*)0x7fff001fedcc = 0xa;
    *(uint8_t*)0x7fff001fedcb = 0x55;
    *(uint8_t*)0x7fff001fedca = 0x50;
    *(uint8_t*)0x7fff001fedc9 = 0xa6;
    *(uint64_t*)0x7fff001fedc8 = v4777;

    // 0x141993ec8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5807;

    // 0x141993ed3: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x68;
    *(uint8_t*)0x7fff001fed5e = 0x42;
    *(uint8_t*)0x7fff001fed5d = 0x99;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0xca;
    *(uint8_t*)0x7fff001fed5a = 0x92;
    *(uint8_t*)0x7fff001fed59 = 0xbe;
    *(uint64_t*)0x7fff001fed58 = v5820;

    // 0x141993eec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8bba65d806350d74;

    // 0x141993ef2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5866;

    // 0x141993f40: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x543ff29cae3c12ea;

    // 0x141993f46: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5974;

    // 0x141993f91: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x36e157c29e778e32;

    // 0x141993f97: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6075;

    // 0x141993fd0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6141;

    // 0x141993fe1: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xeb;
    *(uint8_t*)0x7fff001fed3e = 0xd3;
    *(uint8_t*)0x7fff001fed3d = 0xe6;
    *(uint8_t*)0x7fff001fed3c = 0x19;
    *(uint8_t*)0x7fff001fed3b = 0x28;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xeb;
    *(uint64_t*)0x7fff001fed38 = v6170;

    // 0x141993feb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5636;

    // 0x141994034: mov ecx, edx
    *(bytes<0>*)<sym> = t330;

    // 0x141994062: mov ecx, edx
    *(bytes<0>*)<sym> = t331;

    // 0x14199409e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6399;

    // 0x1419940b5: cmp r14, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x1419940e1: mov ecx, edx
    *(bytes<0>*)<sym> = t333;

    // 0x141994100: cmp r12, rcx
    *(bytes<0>*)<sym> = t334;

    // 0x14199412a: mov ecx, edx
    *(bytes<0>*)<sym> = t335;

    // 0x141994143: cmp r12, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x14199414e: and ecx, r11d
    *(bytes<0>*)<sym> = t337;

    // 0x141994179: mov ecx, edx
    *(bytes<0>*)<sym> = t338;

    // 0x1419941c0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x6c;
    *(uint8_t*)0x7fff001fee1e = 0xf;
    *(uint8_t*)0x7fff001fee1d = 0x36;
    *(uint8_t*)0x7fff001fee1c = 0xa9;
    *(uint8_t*)0x7fff001fee1b = 0x29;
    *(uint8_t*)0x7fff001fee1a = 0x7f;
    *(uint8_t*)0x7fff001fee19 = 0x20;
    *(uint64_t*)0x7fff001fee18 = v6762;

    // 0x141994212: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xc0;
    *(uint8_t*)0x7fff001fedfe = 0x9c;
    *(uint8_t*)0x7fff001fedfd = 0xc0;
    *(uint8_t*)0x7fff001fedfc = 0x9;
    *(uint8_t*)0x7fff001fedfb = 0x2e;
    *(uint8_t*)0x7fff001fedfa = 0x74;
    *(uint8_t*)0x7fff001fedf9 = 0x33;
    *(uint64_t*)0x7fff001fedf8 = v6839;

    // 0x1419942d2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7145;

    // 0x141994342: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6625;

    // 0x141994354: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x5b;
    *(uint8_t*)0x7fff001fee06 = 0xc4;
    *(uint8_t*)0x7fff001fee05 = 0x62;
    *(uint8_t*)0x7fff001fee04 = 0xc6;
    *(uint8_t*)0x7fff001fee03 = 0xbb;
    *(uint8_t*)0x7fff001fee02 = 0xad;
    *(uint8_t*)0x7fff001fee01 = 0x41;
    *(uint64_t*)0x7fff001fee00 = v7229;

    // 0x14199437e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t339;
    *(uint8_t*)0x7fff001fedd6 = t340;
    *(uint8_t*)0x7fff001fedd5 = t341;
    *(uint8_t*)0x7fff001fedd4 = t342;
    *(uint8_t*)0x7fff001fedd3 = t343;
    *(uint8_t*)0x7fff001fedd2 = t344;
    *(uint8_t*)0x7fff001fedd1 = t345;
    *(uint64_t*)0x7fff001fedd0 = v7411;

    // 0x14199438d: or eax, edi
    *(bytes<0>*)<sym> = t346;

    // 0x14199438f: lea r13d, [r12 + rdi]
    *(bytes<0>*)<sym> = t346;

    // 0x1419943a1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t347;
    *(uint8_t*)0x7fff001fedbe = t348;
    *(uint8_t*)0x7fff001fedbd = t349;
    *(uint8_t*)0x7fff001fedbc = t350;
    *(uint8_t*)0x7fff001fedbb = t351;
    *(uint8_t*)0x7fff001fedba = t352;
    *(uint8_t*)0x7fff001fedb9 = t353;
    *(uint64_t*)0x7fff001fedb8 = v7459;

    // 0x1419943b7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7488;

    // 0x1419943c7: and r10d, r9d
    *(bytes<0>*)<sym> = t354;

    // 0x1419943de: lea r14d, [rcx + rdi]
    *(bytes<0>*)<sym> = t355;

    // 0x1419943e2: or ecx, edi
    *(bytes<0>*)<sym> = t355;

    // 0x1419943e6: cmp eax, r10d
    *(bytes<0>*)<sym> = t356;

    // 0x1419943ef: cmp r13d, r10d
    *(bytes<0>*)<sym> = t356;

    // 0x1419943f5: add r14d, esi
    *(bytes<0>*)<sym> = t357;

    // 0x1419943fb: and r10d, r9d
    *(bytes<0>*)<sym> = t358;

    // 0x1419943fe: sub r14d, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x141994401: sub r14d, edx
    *(bytes<0>*)<sym> = t360;

    // 0x141994404: and r9d, r14d
    *(bytes<0>*)<sym> = t361;

    // 0x141994412: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v7658;

    // 0x14199441e: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v7678;

    // 0x141994428: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t369;
    *(uint8_t*)0x7fff001fee2f = t369;

    // 0x14199442b: cmp r15d, r10d
    *(bytes<0>*)<sym> = t370;

    // 0x141994449: mov qword ptr [r12 + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7723;

    // 0x14199444d: add edi, esi
    *(bytes<0>*)<sym> = t371;

    // 0x14199444f: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t372;

    // 0x14199445f: cmp r9d, r10d
    *(bytes<0>*)<sym> = t373;

    // 0x14199446d: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = 0x6c;
    *(uint8_t*)0x7fff001fee46 = 0xf;
    *(uint8_t*)0x7fff001fee45 = 0x36;
    *(uint8_t*)0x7fff001fee44 = 0xa9;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0x7f;
    *(uint8_t*)0x7fff001fee41 = 0x20;
    *(uint64_t*)0x7fff001fee40 = v7778;

    // 0x141994470: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
    *(uint64_t*)0x7fff001fee48 = v7100;

    // 0x141994474: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t381;
    *(uint8_t*)0x7fff001fee76 = t382;
    *(uint8_t*)0x7fff001fee75 = t383;
    *(uint8_t*)0x7fff001fee74 = t384;
    *(uint8_t*)0x7fff001fee73 = t385;
    *(uint8_t*)0x7fff001fee72 = t386;
    *(uint8_t*)0x7fff001fee71 = t387;
    *(uint64_t*)0x7fff001fee70 = v7337;

    // 0x14199447f: mov qword ptr [rdi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t388;
    *(uint8_t*)0x7fff001fee96 = t389;
    *(uint8_t*)0x7fff001fee95 = t390;
    *(uint8_t*)0x7fff001fee94 = t391;
    *(uint8_t*)0x7fff001fee93 = t392;
    *(uint8_t*)0x7fff001fee92 = t393;
    *(uint8_t*)0x7fff001fee91 = t394;
    *(uint64_t*)0x7fff001fee90 = v7815;

    // 0x141994486: add ecx, edx
    *(bytes<0>*)<sym> = t395;

    // 0x141994488: neg ecx
    *(bytes<0>*)<sym> = t396;

    // 0x14199448a: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t397;

    // 0x1419944b5: movzx eax, dil
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x141994557: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v8128;

    // 0x1419945ac: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8219;

    // 0x141994604: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v8299;

    // 0x141994620: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t414;
    *(uint8_t*)0x7fff001fedb6 = t415;
    *(uint8_t*)0x7fff001fedb5 = t416;
    *(uint8_t*)0x7fff001fedb4 = t417;
    *(uint8_t*)0x7fff001fedb3 = t418;
    *(uint8_t*)0x7fff001fedb2 = t419;
    *(uint8_t*)0x7fff001fedb1 = t420;
    *(uint64_t*)0x7fff001fedb0 = v8325;

    // 0x14199469b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xb3;
    *(uint8_t*)0x7fff001fee26 = 0x65;
    *(uint8_t*)0x7fff001fee25 = 0x97;
    *(uint8_t*)0x7fff001fee24 = 0xd3;
    *(uint8_t*)0x7fff001fee23 = 0x1d;
    *(uint8_t*)0x7fff001fee22 = 0x8c;
    *(uint8_t*)0x7fff001fee21 = 0x4f;
    *(uint64_t*)0x7fff001fee20 = v8424;

    // 0x1419946c3: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8477;

    // 0x141994736: mov qword ptr [r10 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t421;
    *(uint8_t*)0x7fff001fef96 = t422;
    *(uint8_t*)0x7fff001fef95 = t423;
    *(uint8_t*)0x7fff001fef94 = t424;
    *(uint8_t*)0x7fff001fef93 = t425;
    *(uint8_t*)0x7fff001fef92 = t426;
    *(uint8_t*)0x7fff001fef91 = t427;
    *(uint64_t*)0x7fff001fef90 = v8613;

    // 0x141994788: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8752;

    // 0x1419947ae: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8791;

    // 0x1403c4c84: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x1403c4c89;

    // 0x1403c4c91: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4c95;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t428;
    *(uint8_t*)0x7fff001feff6 = t429;
    *(uint8_t*)0x7fff001feff5 = t430;
    *(uint8_t*)0x7fff001feff4 = t431;
    *(uint8_t*)0x7fff001feff3 = t432;
    *(uint8_t*)0x7fff001feff2 = t433;
    *(uint8_t*)0x7fff001feff1 = t434;
    *(uint64_t*)0x7fff001feff0 = v8974;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t435;
    *(uint8_t*)0x7fff001fefee = t436;
    *(uint8_t*)0x7fff001fefed = t437;
    *(uint8_t*)0x7fff001fefec = t438;
    *(uint8_t*)0x7fff001fefeb = t439;
    *(uint8_t*)0x7fff001fefea = t440;
    *(uint8_t*)0x7fff001fefe9 = t441;
    *(uint64_t*)0x7fff001fefe8 = v8982;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t442;
    *(uint8_t*)0x7fff001fefe6 = t443;
    *(uint8_t*)0x7fff001fefe5 = t444;
    *(uint8_t*)0x7fff001fefe4 = t445;
    *(uint8_t*)0x7fff001fefe3 = t446;
    *(uint8_t*)0x7fff001fefe2 = t447;
    *(uint8_t*)0x7fff001fefe1 = t448;
    *(uint64_t*)0x7fff001fefe0 = v9014;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint8_t*)0x7fff001fefdb = t453;
    *(uint8_t*)0x7fff001fefda = t454;
    *(uint8_t*)0x7fff001fefd9 = t455;
    *(uint64_t*)0x7fff001fefd8 = v9012;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;
```
