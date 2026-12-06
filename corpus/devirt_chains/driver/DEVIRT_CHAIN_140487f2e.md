# Devirtualized pseudocode — chain driver_140487f2e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487f2e` |
| seed | `0xb1b00f8cfcc7eed9` |
| insns_emulated | `4000` |
| expected_insns | `1413` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25604` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1325 |
| raw mem_writes | 6466 |
| stmts after lifting | 2821 |
| constant-only writes before fold | 1512 |
| constant-only writes after fold  | 1512 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 887 |
| CSE duplicate RHS avoided | 84 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25606
```

## CSE common sub-expressions

```
    t1 = (v5719 ^ v5715)
    t2 = (v5721 * v5715)
    t3 = (v5732 >> 0x3c)
    t4 = (v5741 >> 0x20)
    t5 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
    t6 = (v5750 ^ v5728)
    t7 = (v5779 * v5715)
    t8 = (v5792 ^ v5790)
    t9 = (v5794 * v5790)
   t10 = (v5805 >> 0x3c)
   t11 = (v5814 >> 0x20)
   t12 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
   t13 = (v5823 ^ v5801)
   t14 = (v5830 * v5790)
   t15 = (v5837 ^ v5786)
   t16 = (v5850 ^ v5848)
   t17 = (v5854 * v5848)
   t18 = (v5865 >> 0x3c)
   t19 = (v5874 >> 0x20)
   t20 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
   t21 = (v5890 ^ v5841)
   t22 = (v5883 ^ v5861)
   t23 = (v5899 * v5848)
   t24 = (v5906 ^ v5786)
   t25 = (v5917 ^ v5910)
   t26 = (v5919 | v5892)
   t27 = concat(0x0, ((v5948 == 1) ? 0x1 : 0x0))
   t28 = (v5965 ^ v5963)
   t29 = (v5967 * v5963)
   t30 = (v5978 >> 0x3c)
   t31 = (v5987 >> 0x20)
   t32 = (v5989 >> (zext<64>(extract<7:0>(v5980)) & 0x3f))
   t33 = (v5996 ^ v5974)
   t34 = (v6003 * v5963)
   t35 = (v6010 ^ v5786)
   t36 = (v6021 ^ v6014)
   t37 = concat(0x0, ((v6028 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6045)
   t39 = (v6077 ^ v6073)
   t40 = (v6079 * v6073)
   t41 = (v6090 >> 0x3c)
   t42 = (v6099 >> 0x20)
   t43 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
   t44 = (v6117 ^ v6115)
   t45 = (v6119 * v6115)
   t46 = (v6130 >> 0x3c)
   t47 = (v6139 >> 0x20)
   t48 = (v6141 >> (zext<64>(extract<7:0>(v6132)) & 0x3f))
   t49 = (v6108 ^ v6086)
   t50 = (v6155 * v6073)
   t51 = (v6148 ^ v6126)
   t52 = (v6166 * v6115)
   t53 = (v6162 ^ v6173)
   t54 = (v6184 ^ v6177)
   t55 = (v6195 ^ v6193)
   t56 = (v6197 * v6193)
   t57 = (v6208 >> 0x3c)
   t58 = (v6217 >> 0x20)
   t59 = (v6219 >> (zext<64>(extract<7:0>(v6210)) & 0x3f))
   t60 = (v6226 ^ v6204)
   t61 = (v6233 * v6193)
   t62 = (v6240 ^ v6173)
   t63 = (v6251 ^ v6244)
   t64 = (v6262 ^ v6260)
   t65 = (v6264 * v6260)
   t66 = (v6275 >> 0x3c)
   t67 = (v6284 >> 0x20)
   t68 = (v6286 >> (zext<64>(extract<7:0>(v6277)) & 0x3f))
   t69 = (v6253 | v6186)
   t70 = (v6293 ^ v6271)
   t71 = (v6307 * v6260)
   t72 = (v6314 ^ v6173)
   t73 = (v6325 ^ v6318)
   t74 = (v5928 * v6060)
   t75 = (v6362 - v6334)
   t76 = (v6327 | v6300)
   t77 = concat(0x0, ((v6381 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6387)
   t79 = (v6410 ^ v6408)
   t80 = (v6412 * v6408)
   t81 = (v6423 >> 0x3c)
   t82 = (v6432 >> 0x20)
   t83 = (v6434 >> (zext<64>(extract<7:0>(v6425)) & 0x3f))
   t84 = (v6441 ^ v6419)
   t85 = (v6448 * v6408)
   t86 = (v6455 ^ v6173)
   t87 = (v6372 + v6334)
   t88 = (v6485 - v6477)
   t89 = (v6495 + v6487)
   t90 = (v6497 * v6395)
   t91 = (v6547 + v6477)
   t92 = (v6713 - v6551)
   t93 = (v6917 - v6551)
   t94 = (v6935 + v6927)
   t95 = (v6949 ^ v6945)
   t96 = (v6951 * v6945)
   t97 = (v6962 >> 0x3c)
   t98 = (v6971 >> 0x20)
   t99 = (v6973 >> (zext<64>(extract<7:0>(v6964)) & 0x3f))
  t100 = (v6989 ^ v6987)
  t101 = (v6991 * v6987)
  t102 = (v7002 >> 0x3c)
  t103 = (v7011 >> 0x20)
  t104 = (v7013 >> (zext<64>(extract<7:0>(v7004)) & 0x3f))
  t105 = (v6980 ^ v6958)
  t106 = (v7027 * v6945)
  t107 = (v7020 ^ v6998)
  t108 = (v7038 * v6987)
  t109 = (v7034 ^ v7045)
  t110 = (v7056 ^ v7049)
  t111 = (v7067 ^ v7065)
  t112 = (v7069 * v7065)
  t113 = (v7080 >> 0x3c)
  t114 = (v7089 >> 0x20)
  t115 = (v7091 >> (zext<64>(extract<7:0>(v7082)) & 0x3f))
  t116 = (v7098 ^ v7076)
  t117 = (v7105 * v7065)
  t118 = (v7112 ^ v7045)
  t119 = (v7123 ^ v7116)
  t120 = (v7134 ^ v7132)
  t121 = (v7136 * v7132)
  t122 = (v7147 >> 0x3c)
  t123 = (v7156 >> 0x20)
  t124 = (v7158 >> (zext<64>(extract<7:0>(v7149)) & 0x3f))
  t125 = (v7125 | v7058)
  t126 = (v7165 ^ v7143)
  t127 = (v7179 * v7132)
  t128 = (v7186 ^ v7045)
  t129 = (v7197 ^ v7190)
  t130 = (v7233 - v7225)
  t131 = (v7199 | v7172)
  t132 = concat(0x0, ((v7265 == 1) ? 0x1 : 0x0))
  t133 = (v6947 ^ v7280)
  t134 = (v7282 * v7280)
  t135 = (v7293 >> 0x3c)
  t136 = (v7302 >> 0x20)
  t137 = (v7304 >> (zext<64>(extract<7:0>(v7295)) & 0x3f))
  t138 = (v7311 ^ v7289)
  t139 = (v7318 * v7280)
  t140 = (v7325 ^ v7045)
  t141 = (v7329 - v6551)
  t142 = (v7368 + v7360)
  t143 = (v7225 + v2818)
  t144 = (v7394 + v7386)
  t145 = (v7457 * v7459)
  t146 = (v7461 - v7425)
  t147 = (v7465 * v6053)
  t148 = (v7473 + v7425)
  t149 = (v7489 & v7485)
  t150 = (v7491 + v7491)
  t151 = (v7487 + v7485)
  t152 = (v7506 - v7498)
  t153 = (v7510 & v7520)
  t154 = (v7512 & v7520)
  t155 = (v7536 - v7477)
  t156 = (v7459 - v7477)
  t157 = (v7550 - v7546)
  t158 = (v7566 * v6388)
  t159 = (v7574 >> 0x26)
  t160 = (v7572 >> 0x25)
  t161 = zext<?>(v7590)
  t162 = concat(0x0, (((~(v7607) & ~(v7611)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v7615)
  t164 = zext<?>(v7631)
  t165 = zext<?>(v7640)
  t166 = zext<?>(v7649)
  t167 = (v7650 << 0x26)
  t168 = (v7529 - v7477)
  t169 = (v7665 + v7658)
  t170 = (v7673 - v7546)
  t171 = (v7546 + v7477)
  t172 = (v7681 - v7568)
  t173 = (v7558 - v7568)
  t174 = (v7689 + v7568)
  t175 = (v7810 & v7812)
  t176 = (v7814 + v7814)
  t177 = (v7812 + v7829)
  t178 = (v7831 - v7821)
  t179 = (v7833 & v7843)
  t180 = (v7852 >> 0x27)
  t181 = (v7861 >> 0x26)
  t182 = zext<?>(v7870)
  t183 = zext<?>(v7886)
  t184 = (v7835 & v7843)
  t185 = zext<?>(v7910)
  t186 = zext<?>(v7919)
  t187 = (v7920 << 0x27)
  t188 = (v7928 | v7895)
  t189 = (v7963 * v7965)
  t190 = (v7967 - v7935)
  t191 = (v7971 * v7979)
  t192 = -(v7935)
  t193 = (v7985 - v7981)
  t194 = (v7981 + v7935)
  t195 = (v7965 - v8001)
  t196 = (v8023 - v8001)
  t197 = (v8001 + v8011)
  t198 = (v8015 - v8011)
  t199 = (v8025 - v8011)
  t200 = (v8057 * v8059)
  t201 = (v8049 - v8061)
  t202 = (v8073 + v8065)
  t203 = (v8033 + v8061)
  t204 = (v8091 - v8061)
  t205 = (v8144 - v7935)
  t206 = (v8172 | v8059)
  t207 = (v8179 | v7979)
  t208 = (v8146 * v8193)
  t209 = (v8200 + v7935)
  t210 = (v8353 - v8355)
  t211 = (v8357 * v8204)
  t212 = (v8365 + v8355)
  t213 = (v8476 | v5943)
  t214 = concat(0x0, ((v8483 == 0) ? 0x1 : 0x0))
  t215 = zext<?>(v8550)
  t216 = (v8163 | v8558)
  t217 = (v8560 | v8551)
  t218 = (v8587 * v8574)
  t219 = (v8595 + v8447)
  t220 = (v8721 - v8714)
  t221 = (v8731 * v8733)
  t222 = (v8735 + v8714)
  t223 = (v8741 - v8735)
  t224 = (v8735 + v8761)
  t225 = (v8723 - v8765)
  t226 = (v8781 - v8749)
  t227 = (v8749 + v8761)
  t228 = (v8783 - v8761)
  t229 = (v8801 * v8558)
  t230 = (v8793 - v8803)
  t231 = (v8815 + v8807)
  t232 = (v8791 + v8803)
  t233 = (v8773 - v8803)
  t234 = (v8982 * v8733)
  t235 = (v8994 - v8990)
  t236 = (v8998 + v5520)
  t237 = (v9022 - v8990)
  t238 = (v9032 - v8990)
  t239 = (v9034 - v8990)
  t240 = (v8990 + v3515)
  t241 = (v9042 - v9074)
  t242 = (v9050 - v9074)
  t243 = (v9058 - v9074)
  t244 = (v9066 + v9074)
  t245 = (v9080 * v9112)
  t246 = (v9088 - v9114)
  t247 = (v9096 - v9114)
  t248 = (v9104 + v9114)
  t249 = (v9185 * v9187)
  t250 = (v9187 - v9193)
  t251 = (v9203 * v3045)
  t252 = (v9205 - v9030)
  t253 = (v9209 * v8733)
  t254 = (v9232 * v8733)
  t255 = (v9238 * v8733)
  t256 = (v8733 | v8759)
  t257 = (v9251 * v9195)
  t258 = (v9193 + v9253)
  t259 = (v9189 - v9257)
  t260 = (v9265 * v9112)
  t261 = (v9253 + v9275)
  t262 = (v9195 - v9279)
  t263 = (v9234 + v9295)
  t264 = (v9346 * v9273)
  t265 = (v9315 - v9354)
  t266 = (v9366 + v9358)
  t267 = (v9393 + v9240)
  t268 = (v9240 - v9403)
  t269 = (v9426 + v9418)
  t270 = (v9428 * v9273)
  t271 = (v9418 - v9436)
  t272 = (v9461 + v9453)
  t273 = (v9485 + v9477)
  t274 = (v9530 - v9257)
  t275 = (v9257 + v9275)
  t276 = (v9532 - v9275)
  t277 = (v9602 - v9595)
  t278 = (v9612 + v9604)
  t279 = (v9244 | v9451)
  t280 = (v9622 * v9614)
  t281 = (v9635 - v9629)
  t282 = (v9651 + v9643)
  t283 = (v9614 - v9629)
  t284 = (v9629 + v9595)
  t285 = (v9699 + v9691)
  t286 = (v9743 - v9745)
  t287 = (v9747 - v9736)
  t288 = (v9765 + v9763)
  t289 = (v9767 * v8193)
  t290 = (v9789 + v9775)
  t291 = (v9818 + v5338)
  t292 = -(v9820)
  t293 = (v9842 * v9844)
  t294 = (v9846 - v9820)
  t295 = (v9850 - v9838)
  t296 = (v9860 * v6388)
  t297 = (v9891 & 0xffffffffffffff00)
  t298 = (v9893 - v9858)
  t299 = (v9902 + v9900)
  t300 = (v9910 - v9838)
  t301 = (v9918 - v9868)
  t302 = (v9844 - v9858)
  t303 = (v9938 - v9838)
  t304 = (v9946 - v9868)
  t305 = (v9838 + v9858)
  t306 = (v9974 + v9868)
  t307 = (v9354 + v9325)
  t308 = (v10025 + v10017)
  t309 = (v10082 + v6459)
  t310 = (v10117 + v10109)
  t311 = (v9297 + v9403)
  t312 = (v10131 + v9436)
  t313 = (v10171 + v10163)
  t314 = (v10173 + v7438)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2403)
  t379 = extract<55:48>(v2403)
  t380 = extract<47:40>(v2403)
  t381 = extract<39:32>(v2403)
  t382 = extract<31:24>(v2403)
  t383 = extract<23:16>(v2403)
  t384 = extract<15:8>(v2403)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = extract<63:56>(v2831)
  t400 = extract<55:48>(v2831)
  t401 = extract<47:40>(v2831)
  t402 = extract<39:32>(v2831)
  t403 = extract<31:24>(v2831)
  t404 = extract<23:16>(v2831)
  t405 = extract<15:8>(v2831)
  t406 = extract<63:56>(v2844)
  t407 = extract<55:48>(v2844)
  t408 = extract<47:40>(v2844)
  t409 = extract<39:32>(v2844)
  t410 = extract<31:24>(v2844)
  t411 = extract<23:16>(v2844)
  t412 = extract<15:8>(v2844)
  t413 = extract<63:56>(v2857)
  t414 = extract<55:48>(v2857)
  t415 = extract<47:40>(v2857)
  t416 = extract<39:32>(v2857)
  t417 = extract<31:24>(v2857)
  t418 = extract<23:16>(v2857)
  t419 = extract<15:8>(v2857)
  t420 = extract<63:56>(v2934)
  t421 = extract<55:48>(v2934)
  t422 = extract<47:40>(v2934)
  t423 = extract<39:32>(v2934)
  t424 = extract<31:24>(v2934)
  t425 = extract<23:16>(v2934)
  t426 = extract<15:8>(v2934)
  t427 = extract<63:56>(v2980)
  t428 = extract<55:48>(v2980)
  t429 = extract<47:40>(v2980)
  t430 = extract<39:32>(v2980)
  t431 = extract<31:24>(v2980)
  t432 = extract<23:16>(v2980)
  t433 = extract<15:8>(v2980)
  t434 = extract<63:56>(v3006)
  t435 = extract<55:48>(v3006)
  t436 = extract<47:40>(v3006)
  t437 = extract<39:32>(v3006)
  t438 = extract<31:24>(v3006)
  t439 = extract<23:16>(v3006)
  t440 = extract<15:8>(v3006)
  t441 = extract<63:56>(v3019)
  t442 = extract<55:48>(v3019)
  t443 = extract<47:40>(v3019)
  t444 = extract<39:32>(v3019)
  t445 = extract<31:24>(v3019)
  t446 = extract<23:16>(v3019)
  t447 = extract<15:8>(v3019)
  t448 = extract<63:56>(v3032)
  t449 = extract<55:48>(v3032)
  t450 = extract<47:40>(v3032)
  t451 = extract<39:32>(v3032)
  t452 = extract<31:24>(v3032)
  t453 = extract<23:16>(v3032)
  t454 = extract<15:8>(v3032)
  t455 = extract<63:56>(v3045)
  t456 = extract<55:48>(v3045)
  t457 = extract<47:40>(v3045)
  t458 = extract<39:32>(v3045)
  t459 = extract<31:24>(v3045)
  t460 = extract<23:16>(v3045)
  t461 = extract<15:8>(v3045)
  t462 = extract<63:56>(v5943)
  t463 = extract<55:48>(v5943)
  t464 = extract<47:40>(v5943)
  t465 = extract<39:32>(v5943)
  t466 = extract<31:24>(v5943)
  t467 = extract<23:16>(v5943)
  t468 = extract<15:8>(v5943)
  t469 = extract<63:56>(v6023)
  t470 = extract<55:48>(v6023)
  t471 = extract<47:40>(v6023)
  t472 = extract<39:32>(v6023)
  t473 = extract<31:24>(v6023)
  t474 = extract<23:16>(v6023)
  t475 = extract<15:8>(v6023)
  t476 = (extract<31:0>(v6043) & extract<31:0>(v5961))
  t477 = extract<63:56>(v6053)
  t478 = extract<55:48>(v6053)
  t479 = extract<47:40>(v6053)
  t480 = extract<39:32>(v6053)
  t481 = extract<31:24>(v6045)
  t482 = extract<23:16>(v6045)
  t483 = extract<15:8>(v6045)
  t484 = (extract<31:0>(v6385) & 0x1)
  t485 = extract<63:56>(v6388)
  t486 = extract<55:48>(v6388)
  t487 = extract<47:40>(v6388)
  t488 = extract<39:32>(v6388)
  t489 = extract<31:24>(v6387)
  t490 = extract<23:16>(v6387)
  t491 = extract<15:8>(v6387)
  t492 = extract<63:56>(v6459)
  t493 = extract<55:48>(v6459)
  t494 = extract<47:40>(v6459)
  t495 = extract<39:32>(v6459)
  t496 = extract<31:24>(v6459)
  t497 = extract<23:16>(v6459)
  t498 = extract<15:8>(v6459)
  t499 = extract<63:56>(v7438)
  t500 = extract<55:48>(v7438)
  t501 = extract<47:40>(v7438)
  t502 = extract<39:32>(v7438)
  t503 = extract<31:24>(v7438)
  t504 = extract<23:16>(v7438)
  t505 = extract<15:8>(v7438)
  t506 = (extract<31:0>(v7583) & 0x3bd05da)
  t507 = (v7529 - v7522)
  t508 = (extract<31:0>(v7613) | v7590)
  t509 = (v7522 - v7485)
  t510 = (extract<31:0>(v7576) + zext<?>(v7625))
  t511 = (v7631 - v7615)
  t512 = (v7640 + 0x1de82ed)
  t513 = (extract<31:0>(v7863) & 0x73f0c1)
  t514 = (v7845 - v7829)
  t515 = (extract<31:0>(v7854) + zext<?>(v7880))
  t516 = (v7845 - v7895)
  t517 = (v7886 - (v7870 + zext<?>(v7904)))
  t518 = (v7910 + 0x139f860)
  t519 = extract<63:56>(v8125)
  t520 = extract<55:48>(v8125)
  t521 = extract<47:40>(v8125)
  t522 = extract<39:32>(v8125)
  t523 = extract<31:24>(v8125)
  t524 = extract<23:16>(v8125)
  t525 = extract<15:8>(v8125)
  t526 = extract<63:56>(v8193)
  t527 = extract<55:48>(v8193)
  t528 = extract<47:40>(v8193)
  t529 = extract<39:32>(v8193)
  t530 = extract<31:24>(v8193)
  t531 = extract<23:16>(v8193)
  t532 = extract<15:8>(v8193)
  t533 = extract<63:56>(v8487)
  t534 = extract<55:48>(v8487)
  t535 = extract<47:40>(v8487)
  t536 = extract<39:32>(v8487)
  t537 = extract<31:24>(v8487)
  t538 = extract<23:16>(v8487)
  t539 = extract<15:8>(v8487)
  t540 = extract<63:56>(v7802)
  t541 = extract<55:48>(v7802)
  t542 = extract<47:40>(v7802)
  t543 = extract<39:32>(v7802)
  t544 = extract<31:24>(v7802)
  t545 = extract<23:16>(v7802)
  t546 = extract<15:8>(v7802)
  t547 = extract<63:56>(v8511)
  t548 = extract<55:48>(v8511)
  t549 = extract<47:40>(v8511)
  t550 = extract<39:32>(v8511)
  t551 = extract<31:24>(v8511)
  t552 = extract<23:16>(v8511)
  t553 = extract<15:8>(v8511)
  t554 = extract<63:56>(v8259)
  t555 = extract<55:48>(v8259)
  t556 = extract<47:40>(v8259)
  t557 = extract<39:32>(v8259)
  t558 = extract<31:24>(v8259)
  t559 = extract<23:16>(v8259)
  t560 = extract<15:8>(v8259)
  t561 = extract<63:56>(v8369)
  t562 = extract<55:48>(v8369)
  t563 = extract<47:40>(v8369)
  t564 = extract<39:32>(v8369)
  t565 = extract<31:24>(v8369)
  t566 = extract<23:16>(v8369)
  t567 = extract<15:8>(v8369)
  t568 = (extract<31:0>(v8548) & 0x1)
  t569 = extract<63:56>(v8599)
  t570 = extract<55:48>(v8599)
  t571 = extract<47:40>(v8599)
  t572 = extract<39:32>(v8599)
  t573 = extract<31:24>(v8599)
  t574 = extract<23:16>(v8599)
  t575 = extract<15:8>(v8599)
  t576 = extract<63:56>(v8871)
  t577 = extract<55:48>(v8871)
  t578 = extract<47:40>(v8871)
  t579 = extract<39:32>(v8871)
  t580 = extract<31:24>(v8871)
  t581 = extract<23:16>(v8871)
  t582 = extract<15:8>(v8871)
  t583 = extract<63:56>(v9166)
  t584 = extract<55:48>(v9166)
  t585 = extract<47:40>(v9166)
  t586 = extract<39:32>(v9166)
  t587 = extract<31:24>(v9166)
  t588 = extract<23:16>(v9166)
  t589 = extract<15:8>(v9166)
  t590 = extract<63:56>(v9217)
  t591 = extract<55:48>(v9217)
  t592 = extract<47:40>(v9217)
  t593 = extract<39:32>(v9217)
  t594 = extract<31:24>(v9217)
  t595 = extract<23:16>(v9217)
  t596 = extract<15:8>(v9217)
  t597 = extract<63:56>(v9403)
  t598 = extract<55:48>(v9403)
  t599 = extract<47:40>(v9403)
  t600 = extract<39:32>(v9403)
  t601 = extract<31:24>(v9403)
  t602 = extract<23:16>(v9403)
  t603 = extract<15:8>(v9403)
  t604 = extract<63:56>(v9436)
  t605 = extract<55:48>(v9436)
  t606 = extract<47:40>(v9436)
  t607 = extract<39:32>(v9436)
  t608 = extract<31:24>(v9436)
  t609 = extract<23:16>(v9436)
  t610 = extract<15:8>(v9436)
  t611 = extract<63:56>(v9570)
  t612 = extract<55:48>(v9570)
  t613 = extract<47:40>(v9570)
  t614 = extract<39:32>(v9570)
  t615 = extract<31:24>(v9570)
  t616 = extract<23:16>(v9570)
  t617 = extract<15:8>(v9570)
  t618 = extract<63:56>(v9713)
  t619 = extract<55:48>(v9713)
  t620 = extract<47:40>(v9713)
  t621 = extract<39:32>(v9713)
  t622 = extract<31:24>(v9713)
  t623 = extract<23:16>(v9713)
  t624 = extract<15:8>(v9713)
  t625 = extract<63:56>(v9797)
  t626 = extract<55:48>(v9797)
  t627 = extract<47:40>(v9797)
  t628 = extract<39:32>(v9797)
  t629 = extract<31:24>(v9797)
  t630 = extract<23:16>(v9797)
  t631 = extract<15:8>(v9797)
  t632 = extract<63:56>(v9998)
  t633 = extract<55:48>(v9998)
  t634 = extract<47:40>(v9998)
  t635 = extract<39:32>(v9998)
  t636 = extract<31:24>(v9998)
  t637 = extract<23:16>(v9998)
  t638 = extract<15:8>(v9998)
  t639 = extract<63:56>(v10035)
  t640 = extract<55:48>(v10035)
  t641 = extract<47:40>(v10035)
  t642 = extract<39:32>(v10035)
  t643 = extract<31:24>(v10035)
  t644 = extract<23:16>(v10035)
  t645 = extract<15:8>(v10035)
  t646 = extract<63:56>(v10090)
  t647 = extract<55:48>(v10090)
  t648 = extract<47:40>(v10090)
  t649 = extract<39:32>(v10090)
  t650 = extract<31:24>(v10090)
  t651 = extract<23:16>(v10090)
  t652 = extract<15:8>(v10090)
  t653 = extract<7:0>(v10249)
  t654 = (0x2 * extract<7:0>(v10249))
  t655 = (0x3 * extract<7:0>(v10249))
  t656 = (0x4 * extract<7:0>(v10249))
  t657 = (0x5 * extract<7:0>(v10249))
  t658 = (0x6 * extract<7:0>(v10249))
  t659 = (0x7 * extract<7:0>(v10249))
  t660 = (0x8 * extract<7:0>(v10249))
  t661 = (0x9 * extract<7:0>(v10249))
  t662 = (0xa * extract<7:0>(v10249))
  t663 = (0xb * extract<7:0>(v10249))
  t664 = (0xc * extract<7:0>(v10249))
  t665 = (0xd * extract<7:0>(v10249))
  t666 = (0xe * extract<7:0>(v10249))
  t667 = (0xf * extract<7:0>(v10249))
  t668 = (0x10 * extract<7:0>(v10249))
  t669 = (0x11 * extract<7:0>(v10249))
  t670 = (0x12 * extract<7:0>(v10249))
  t671 = (0x13 * extract<7:0>(v10249))
  t672 = (0x14 * extract<7:0>(v10249))
  t673 = (0x15 * extract<7:0>(v10249))
  t674 = (0x16 * extract<7:0>(v10249))
  t675 = (0x17 * extract<7:0>(v10249))
  t676 = (0x18 * extract<7:0>(v10249))
  t677 = (0x19 * extract<7:0>(v10249))
  t678 = (0x1a * extract<7:0>(v10249))
  t679 = (0x1b * extract<7:0>(v10249))
  t680 = (0x1c * extract<7:0>(v10249))
  t681 = (0x1d * extract<7:0>(v10249))
  t682 = (0x1e * extract<7:0>(v10249))
  t683 = (0x1f * extract<7:0>(v10249))
  t684 = (0x20 * extract<7:0>(v10249))
  t685 = (0x21 * extract<7:0>(v10249))
  t686 = (0x22 * extract<7:0>(v10249))
  t687 = (0x23 * extract<7:0>(v10249))
  t688 = (0x24 * extract<7:0>(v10249))
  t689 = (0x25 * extract<7:0>(v10249))
  t690 = (0x26 * extract<7:0>(v10249))
  t691 = (0x27 * extract<7:0>(v10249))
  t692 = (0x28 * extract<7:0>(v10249))
  t693 = (0x29 * extract<7:0>(v10249))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14239c46e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a77e02: mov rbp, rsp
    rbp = v2783;

    // 0x141a77e0c: mov r10, r12
    r10 = v2673;

    // 0x141a77e16: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a77e21: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a77e2a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a77e33: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x141a77e3c: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141a77e44: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x141a77e77: mov rcx, rdx
    rcx = v2904;

    // 0x141a77e7a: mov r15, rdx
    r15 = v2904;

    // 0x141a77e8d: mov rdi, qword ptr [r10 + 0x88]
    rdi = v2058;

    // 0x141a77e9b: imul rdx, r12
    rdx = v2926;

    // 0x141a77ea5: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x141a77eb0: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x141a77ebe: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v2406;

    // 0x141a77ec9: mov rdx, qword ptr [r10 + 0x100]
    rdx = v2055;

    // 0x141a77ed7: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x141a77ee5: mov rsi, qword ptr [r10 + 0x158]
    rsi = v2059;

    // 0x141a77ef3: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x141a77f01: mov rcx, qword ptr [r10 + 0x198]
    rcx = v2729;

    // 0x141a77f2a: mov rcx, r15
    rcx = v2914;

    // 0x141a77f3d: imul rdx, r12
    rdx = v3105;

    // 0x141a77f62: mov rcx, r15
    rcx = v2914;

    // 0x141a77f75: imul rdx, r12
    rdx = v3167;

    // 0x141a77f9a: mov rcx, r15
    rcx = v2914;

    // 0x141a77fad: imul rdx, r12
    rdx = v3229;

    // 0x141a77fb4: mov r10, r13
    r10 = v2870;

    // 0x141a77fd5: mov rsi, r15
    rsi = v2914;

    // 0x141a77fdc: mov rax, r15
    rax = v2914;

    // 0x141a77fef: imul rdx, r12
    rdx = v3306;

    // 0x141a78016: mov rdi, rsi
    rdi = v3353;

    // 0x141a78019: imul rdi, r12
    rdi = v3361;

    // 0x141a78090: sub rsi, r8
    rsi = v3482;

    // 0x141a78093: mov r9, r10
    r9 = v3249;

    // 0x141a780b8: add rdi, r8
    rdi = v3534;

    // 0x141a780d8: mov rax, r9
    rax = v3498;

    // 0x141a780e2: mov r9, r10
    r9 = v3568;

    // 0x141a780e5: mov r15, r10
    r15 = v3568;

    // 0x141a78110: add r9, r10
    r9 = v3624;

    // 0x141a78113: mov r10, rbx
    r10 = v3480;

    // 0x141a7813c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2967;

    // 0x141a78140: mov r9, rbx
    r9 = v3690;

    // 0x141a78160: imul rsi, r12
    rsi = v3739;

    // 0x141a7818c: mov rdi, rdx
    rdi = v3802;

    // 0x141a78196: sub rdi, r8
    rdi = v3823;

    // 0x141a781a9: mov r15, rbx
    r15 = v3690;

    // 0x141a781ac: add rsi, r8
    rsi = v3849;

    // 0x141a781b3: add rsi, r9
    rsi = v3859;

    // 0x141a781de: imul r8, r12
    r8 = v3909;

    // 0x141a781fd: add r8, rax
    r8 = v3947;

    // 0x141a7821b: mov r13, r11
    r13 = v2872;

    // 0x141a7822e: imul rsi, r12
    rsi = v4001;

    // 0x141a78242: mov rcx, qword ptr [rcx + rax]
    rcx = v3636;

    // 0x141a78250: mov rsi, rcx
    rsi = v4031;

    // 0x141a78253: mov rdx, rcx
    rdx = v4031;

    // 0x141a7825d: mov rcx, rsi
    rcx = v4046;

    // 0x141a78264: mov r11, rsi
    r11 = v4046;

    // 0x141a7827f: mov rdi, rdx
    rdi = v4037;

    // 0x141a78289: mov rcx, rdi
    rcx = v4097;

    // 0x141a78290: mov rax, rdi
    rax = v4097;

    // 0x141a78297: shr rax, cl
    rax = v4112;

    // 0x141a782ae: mov rdi, rdx
    rdi = v4037;

    // 0x141a782b1: mov r9, rdx
    r9 = v4037;

    // 0x141a782c2: mov rcx, rdi
    rcx = v4168;

    // 0x141a782c9: mov r8, rdi
    r8 = v4168;

    // 0x141a7830f: mov rdi, rax
    rdi = v4253;

    // 0x141a78342: mov rcx, r9
    rcx = v4311;

    // 0x141a78349: mov r10, r9
    r10 = v4311;

    // 0x141a78383: mov r8, qword ptr [rbp - 0x28]
    r8 = v3802;

    // 0x141a7838a: sub rsi, rcx
    rsi = v4397;

    // 0x141a78390: add r14, rcx
    r14 = v4413;

    // 0x141a78393: imul rsi, r12
    rsi = v4405;

    // 0x141a783c2: mov r9, rdx
    r9 = v4382;

    // 0x141a783c9: lea rsi, [r10 + rdi]
    rsi = v4454;

    // 0x141a783cd: mov rdx, r8
    rdx = v4395;

    // 0x141a783e6: mov rsi, rdx
    rsi = v4508;

    // 0x141a783e9: imul rsi, r12
    rsi = v4533;

    // 0x141a78404: add r10, rdi
    r10 = v4568;

    // 0x141a78407: mov rcx, rdx
    rcx = v4508;

    // 0x141a78410: mov r15, qword ptr [rbp - 0x30]
    r15 = v3398;

    // 0x141a78418: sub rcx, r8
    rcx = v4586;

    // 0x141a7841b: add r10, r8
    r10 = v4594;

    // 0x141a7841e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3480;

    // 0x141a78426: add r10, rcx
    r10 = v4616;

    // 0x141a78436: mov rbx, qword ptr [rbp - 8]
    rbx = v2914;

    // 0x141a7843a: mov rcx, rbx
    rcx = v4647;

    // 0x141a78452: mov r8, rdx
    r8 = v4624;

    // 0x141a78458: imul rcx, rsi
    rcx = v4661;

    // 0x141a7845c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3498;

    // 0x141a78470: mov rdi, rdx
    rdi = v4686;

    // 0x141a7848c: sub rdx, rax
    rdx = v4741;

    // 0x141a7849c: imul r14, r12
    r14 = v4758;

    // 0x141a784a0: add r14, rax
    r14 = v4766;

    // 0x141a784cb: mov rax, rbx
    rax = v4647;

    // 0x141a784d1: sub rax, rdx
    rax = v4822;

    // 0x141a784d7: mov rcx, rax
    rcx = v4838;

    // 0x141a784dd: add r14, rdx
    r14 = v4848;

    // 0x141a784e5: mov r11, qword ptr [rbp - 0x58]
    r11 = v2993;

    // 0x141a784e9: mov rdi, r11
    rdi = v4866;

    // 0x141a78516: mov rcx, r12
    rcx = v4926;

    // 0x141a78528: add rcx, rax
    rcx = v4939;

    // 0x141a78532: mov rax, r9
    rax = v4962;

    // 0x141a78539: add rax, rcx
    rax = v4954;

    // 0x141a7857e: mov r8, rax
    r8 = v4975;

    // 0x141a78590: mov rcx, rax
    rcx = v4975;

    // 0x141a785d5: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2993;

    // 0x141a785fc: mov rsi, r15
    rsi = v5003;

    // 0x141a78605: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4985;

    // 0x141a78621: mov r9, qword ptr [rbp - 0x88]
    r9 = v4433;

    // 0x141a78628: mov rdx, qword ptr [rdx + r9]
    rdx = v3636;

    // 0x141a7863d: mov r10, qword ptr [rdx + r10]
    r10 = v3636;

    // 0x141a7867b: mov r11, qword ptr [rbp - 0x28]
    r11 = v4696;

    // 0x141a786b6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3694;

    // 0x141a786ba: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4908;

    // 0x141a786d1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2900;

    // 0x141a786d5: imul rax, rbx
    rax = v5560;

    // 0x141a786e3: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3989;

    // 0x141a78700: mov rcx, rsi
    rcx = v5540;

    // 0x141a78717: mov r15, qword ptr [rbp - 0x30]
    r15 = v3398;

    // 0x141a7871f: add rax, rdx
    rax = v5631;

    // 0x141a78722: mov rcx, qword ptr [rbp - 8]
    rcx = v4891;

    // 0x141a78738: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4037;

    // 0x141a78746: mov rcx, rdx
    rcx = v5677;

    // 0x141a7874d: mov rsi, rdx
    rsi = v5677;

    // 0x141a7875a: mov r9, rsi
    r9 = v5706;

    // 0x141a78767: mov r8, qword ptr [rbp - 0x50]
    r8 = v2831;

    // 0x141a7876b: mov rdi, r8
    rdi = v5717;

    // 0x141a7876e: xor rdi, rsi
    rdi = t1;

    // 0x141a78771: imul rdi, rsi
    rdi = t2;

    // 0x141a78775: mov rcx, rdi
    rcx = v5728;

    // 0x141a78778: shr rcx, 0x3c
    rcx = t3;

    // 0x141a7877c: mov rdx, rdi
    rdx = v5728;

    // 0x141a7877f: shr rdx, 0x20
    rdx = t4;

    // 0x141a78783: shr rdx, cl
    rdx = t5;

    // 0x141a78795: xor rdx, rdi
    rdx = t6;

    // 0x141a78798: imul rdx, rsi
    rdx = t7;

    // 0x141a787a6: mov rdi, r8
    rdi = v5717;

    // 0x141a787a9: xor rdi, rsi
    rdi = t8;

    // 0x141a787ac: imul rdi, rsi
    rdi = t9;

    // 0x141a787b0: mov rcx, rdi
    rcx = v5801;

    // 0x141a787b3: shr rcx, 0x3c
    rcx = t10;

    // 0x141a787b7: mov rax, rdi
    rax = v5801;

    // 0x141a787ba: shr rax, 0x20
    rax = t11;

    // 0x141a787be: shr rax, cl
    rax = t12;

    // 0x141a787c1: xor rax, rdi
    rax = t13;

    // 0x141a787c4: imul rax, rsi
    rax = t14;

    // 0x141a787c8: xor rax, rdx
    rax = t15;

    // 0x141a787d5: mov rdi, r8
    rdi = v5717;

    // 0x141a787d8: mov r10, r8
    r10 = v5717;

    // 0x141a787db: xor rdi, rsi
    rdi = t16;

    // 0x141a787de: imul rdi, rsi
    rdi = t17;

    // 0x141a787e2: mov rcx, rdi
    rcx = v5861;

    // 0x141a787e5: shr rcx, 0x3c
    rcx = t18;

    // 0x141a787e9: mov r8, rdi
    r8 = v5861;

    // 0x141a787ec: shr r8, 0x20
    r8 = t19;

    // 0x141a787f0: shr r8, cl
    r8 = t20;

    // 0x141a787fd: xor rcx, rax
    rcx = t21;

    // 0x141a78800: xor r8, rdi
    r8 = t22;

    // 0x141a78803: imul r8, rsi
    r8 = t23;

    // 0x141a78807: xor r8, rdx
    r8 = t24;

    // 0x141a78814: xor rdi, r8
    rdi = t25;

    // 0x141a78826: or rdi, rcx
    rdi = t26;

    // 0x141a78830: sete sil
    rsi = t27;

    // 0x141a7883e: mov r8, r10
    r8 = v5852;

    // 0x141a78841: xor r8, rdi
    r8 = t28;

    // 0x141a78844: imul r8, rdi
    r8 = t29;

    // 0x141a78848: mov rcx, r8
    rcx = v5974;

    // 0x141a7884b: shr rcx, 0x3c
    rcx = t30;

    // 0x141a7884f: mov r10, r8
    r10 = v5974;

    // 0x141a78852: shr r10, 0x20
    r10 = t31;

    // 0x141a78856: shr r10, cl
    r10 = t32;

    // 0x141a78859: xor r10, r8
    r10 = t33;

    // 0x141a7885c: imul r10, rdi
    r10 = t34;

    // 0x141a78860: xor r10, rdx
    r10 = t35;

    // 0x141a7886d: xor rcx, r10
    rcx = t36;

    // 0x141a7887c: sete cl
    rcx = t37;

    // 0x141a7887f: and ecx, esi
    rcx = t38;

    // 0x141a78881: or ecx, dword ptr [rbp - 0x48]
    rcx = t38;

    // 0x141a78884: mov r9, rcx
    r9 = v6053;

    // 0x141a78895: mov r12, qword ptr [rbp - 0x78]
    r12 = v2857;

    // 0x141a78899: mov r8, r12
    r8 = v6075;

    // 0x141a7889c: xor r8, rsi
    r8 = t39;

    // 0x141a7889f: imul r8, rsi
    r8 = t40;

    // 0x141a788a3: mov rcx, r8
    rcx = v6086;

    // 0x141a788a6: shr rcx, 0x3c
    rcx = t41;

    // 0x141a788aa: mov rdi, r8
    rdi = v6086;

    // 0x141a788ad: shr rdi, 0x20
    rdi = t42;

    // 0x141a788b1: shr rdi, cl
    rdi = t43;

    // 0x141a788be: mov r11, r12
    r11 = v6075;

    // 0x141a788c1: xor r11, r10
    r11 = t44;

    // 0x141a788c4: imul r11, r10
    r11 = t45;

    // 0x141a788c8: mov rcx, r11
    rcx = v6126;

    // 0x141a788cb: shr rcx, 0x3c
    rcx = t46;

    // 0x141a788cf: mov rdx, r11
    rdx = v6126;

    // 0x141a788d2: shr rdx, 0x20
    rdx = t47;

    // 0x141a788d6: shr rdx, cl
    rdx = t48;

    // 0x141a788d9: xor rdi, r8
    rdi = t49;

    // 0x141a788dc: imul rdi, rsi
    rdi = t50;

    // 0x141a788e0: xor rdx, r11
    rdx = t51;

    // 0x141a788e3: imul rdx, r10
    rdx = t52;

    // 0x141a788e7: xor rdi, rdx
    rdi = t53;

    // 0x141a788f4: xor rsi, rdi
    rsi = t54;

    // 0x141a78901: mov r8, r12
    r8 = v6075;

    // 0x141a78904: xor r8, rdi
    r8 = t55;

    // 0x141a78907: imul r8, rdi
    r8 = t56;

    // 0x141a7890b: mov rcx, r8
    rcx = v6204;

    // 0x141a7890e: shr rcx, 0x3c
    rcx = t57;

    // 0x141a78912: mov r10, r8
    r10 = v6204;

    // 0x141a78915: shr r10, 0x20
    r10 = t58;

    // 0x141a78919: shr r10, cl
    r10 = t59;

    // 0x141a7891c: xor r10, r8
    r10 = t60;

    // 0x141a7891f: imul r10, rdi
    r10 = t61;

    // 0x141a78923: xor r10, rdx
    r10 = t62;

    // 0x141a78930: xor r8, r10
    r8 = t63;

    // 0x141a7893d: mov r10, r12
    r10 = v6075;

    // 0x141a78940: xor r10, rdi
    r10 = t64;

    // 0x141a78943: imul r10, rdi
    r10 = t65;

    // 0x141a78947: mov rcx, r10
    rcx = v6271;

    // 0x141a7894a: shr rcx, 0x3c
    rcx = t66;

    // 0x141a7894e: mov r11, r10
    r11 = v6271;

    // 0x141a78951: shr r11, 0x20
    r11 = t67;

    // 0x141a78955: shr r11, cl
    r11 = t68;

    // 0x141a78958: or r8, rsi
    r8 = t69;

    // 0x141a7895b: xor r11, r10
    r11 = t70;

    // 0x141a7895e: imul r11, rdi
    r11 = t71;

    // 0x141a78962: xor r11, rdx
    r11 = t72;

    // 0x141a7896f: xor rcx, r11
    rcx = t73;

    // 0x141a78972: imul rax, r9
    rax = t74;

    // 0x141a78976: mov r11, r13
    r11 = v5576;

    // 0x141a7897c: mov r9, rbx
    r9 = v5568;

    // 0x141a78990: sub rdi, rax
    rdi = t75;

    // 0x141a78993: imul rdi, rsi
    rdi = v6364;

    // 0x141a78997: or rcx, r8
    rcx = t76;

    // 0x141a7899f: sete cl
    rcx = t77;

    // 0x141a789a2: and ecx, r9d
    rcx = t78;

    // 0x141a789a5: mov r10, rcx
    r10 = v6388;

    // 0x141a789b6: mov r8, r12
    r8 = v6075;

    // 0x141a789b9: xor r8, rsi
    r8 = t79;

    // 0x141a789bc: imul r8, rsi
    r8 = t80;

    // 0x141a789c0: mov rcx, r8
    rcx = v6419;

    // 0x141a789c3: shr rcx, 0x3c
    rcx = t81;

    // 0x141a789c7: mov r9, r8
    r9 = v6419;

    // 0x141a789ca: shr r9, 0x20
    r9 = t82;

    // 0x141a789ce: shr r9, cl
    r9 = t83;

    // 0x141a789d1: xor r9, r8
    r9 = t84;

    // 0x141a789d4: imul r9, rsi
    r9 = t85;

    // 0x141a789d8: xor r9, rdx
    r9 = t86;

    // 0x141a789e2: add rdi, rax
    rdi = t87;

    // 0x141a789e5: mov rcx, r9
    rcx = v6459;

    // 0x141a789e8: sub rcx, rdi
    rcx = t88;

    // 0x141a789f5: add r12, rcx
    r12 = t89;

    // 0x141a78a02: mov r9, qword ptr [rbp - 0x18]
    r9 = v5338;

    // 0x141a78a06: mov r8, r9
    r8 = v6507;

    // 0x141a78a10: mov rcx, r8
    rcx = v6518;

    // 0x141a78a17: mov rsi, r8
    rsi = v6518;

    // 0x141a78a21: imul r12, r10
    r12 = t90;

    // 0x141a78a25: add r12, rdi
    r12 = t91;

    // 0x141a78a39: mov r8, r9
    r8 = v6507;

    // 0x141a78a43: mov rcx, r8
    rcx = v6581;

    // 0x141a78a4a: mov rdx, r8
    rdx = v6581;

    // 0x141a78a68: mov r8, r9
    r8 = v6507;

    // 0x141a78a72: mov rcx, r8
    rcx = v6639;

    // 0x141a78a79: mov r10, r8
    r10 = v6639;

    // 0x141a78ab7: sub rdx, r12
    rdx = t92;

    // 0x141a78ad9: mov r8, r9
    r8 = v6507;

    // 0x141a78ae3: mov rcx, r8
    rcx = v6767;

    // 0x141a78aea: mov r10, r8
    r10 = v6767;

    // 0x141a78b29: mov r8, r9
    r8 = v6507;

    // 0x141a78b33: mov rcx, r8
    rcx = v6859;

    // 0x141a78b3a: mov r9, r8
    r9 = v6859;

    // 0x141a78b55: mov rcx, r9
    rcx = v6899;

    // 0x141a78b58: sub rcx, r12
    rcx = t93;

    // 0x141a78b5b: sub rcx, rdx
    rcx = v6919;

    // 0x141a78b68: add rsi, rcx
    rsi = t94;

    // 0x141a78b75: mov rax, qword ptr [rbp - 0x40]
    rax = v2844;

    // 0x141a78b79: mov rbx, rax
    rbx = v6947;

    // 0x141a78b7c: xor rbx, r8
    rbx = t95;

    // 0x141a78b7f: imul rbx, r8
    rbx = t96;

    // 0x141a78b83: mov rcx, rbx
    rcx = v6958;

    // 0x141a78b86: shr rcx, 0x3c
    rcx = t97;

    // 0x141a78b8a: mov r11, rbx
    r11 = v6958;

    // 0x141a78b8d: shr r11, 0x20
    r11 = t98;

    // 0x141a78b91: shr r11, cl
    r11 = t99;

    // 0x141a78b9e: mov r15, rax
    r15 = v6947;

    // 0x141a78ba1: xor r15, r14
    r15 = t100;

    // 0x141a78ba4: imul r15, r14
    r15 = t101;

    // 0x141a78ba8: mov rcx, r15
    rcx = v6998;

    // 0x141a78bab: shr rcx, 0x3c
    rcx = t102;

    // 0x141a78baf: mov rdi, r15
    rdi = v6998;

    // 0x141a78bb2: shr rdi, 0x20
    rdi = t103;

    // 0x141a78bb6: shr rdi, cl
    rdi = t104;

    // 0x141a78bb9: xor r11, rbx
    r11 = t105;

    // 0x141a78bbc: imul r11, r8
    r11 = t106;

    // 0x141a78bc0: xor rdi, r15
    rdi = t107;

    // 0x141a78bc3: imul rdi, r14
    rdi = t108;

    // 0x141a78bc7: xor r11, rdi
    r11 = t109;

    // 0x141a78bd4: xor r8, r11
    r8 = t110;

    // 0x141a78be1: mov rbx, rax
    rbx = v6947;

    // 0x141a78be4: xor rbx, r11
    rbx = t111;

    // 0x141a78be7: imul rbx, r11
    rbx = t112;

    // 0x141a78beb: mov rcx, rbx
    rcx = v7076;

    // 0x141a78bee: shr rcx, 0x3c
    rcx = t113;

    // 0x141a78bf2: mov r14, rbx
    r14 = v7076;

    // 0x141a78bf5: shr r14, 0x20
    r14 = t114;

    // 0x141a78bf9: shr r14, cl
    r14 = t115;

    // 0x141a78bfc: xor r14, rbx
    r14 = t116;

    // 0x141a78bff: imul r14, r11
    r14 = t117;

    // 0x141a78c03: xor r14, rdi
    r14 = t118;

    // 0x141a78c10: xor rbx, r14
    rbx = t119;

    // 0x141a78c1d: mov r14, rax
    r14 = v6947;

    // 0x141a78c20: xor r14, r11
    r14 = t120;

    // 0x141a78c23: imul r14, r11
    r14 = t121;

    // 0x141a78c27: mov rcx, r14
    rcx = v7143;

    // 0x141a78c2a: shr rcx, 0x3c
    rcx = t122;

    // 0x141a78c2e: mov r15, r14
    r15 = v7143;

    // 0x141a78c31: shr r15, 0x20
    r15 = t123;

    // 0x141a78c35: shr r15, cl
    r15 = t124;

    // 0x141a78c38: or rbx, r8
    rbx = t125;

    // 0x141a78c3b: xor r15, r14
    r15 = t126;

    // 0x141a78c3e: imul r15, r11
    r15 = t127;

    // 0x141a78c42: xor r15, rdi
    r15 = t128;

    // 0x141a78c4f: xor rcx, r15
    rcx = t129;

    // 0x141a78c56: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3989;

    // 0x141a78c60: mov r10, qword ptr [rbp - 0x20]
    r10 = v3480;

    // 0x141a78c6b: add r8, r12
    r8 = v6551;

    // 0x141a78c78: sub r11, r8
    r11 = t130;

    // 0x141a78c87: or rcx, rbx
    rcx = t131;

    // 0x141a78c8f: sete cl
    rcx = t132;

    // 0x141a78c95: mov r10, rcx
    r10 = v7271;

    // 0x141a78ca2: xor rax, rbx
    rax = t133;

    // 0x141a78ca5: imul rax, rbx
    rax = t134;

    // 0x141a78ca9: mov rcx, rax
    rcx = v7289;

    // 0x141a78cac: shr rcx, 0x3c
    rcx = t135;

    // 0x141a78cb0: mov r15, rax
    r15 = v7289;

    // 0x141a78cb3: shr r15, 0x20
    r15 = t136;

    // 0x141a78cb7: shr r15, cl
    r15 = t137;

    // 0x141a78cba: xor r15, rax
    r15 = t138;

    // 0x141a78cbd: imul r15, rbx
    r15 = t139;

    // 0x141a78cc1: xor r15, rdi
    r15 = t140;

    // 0x141a78cc4: sub r15, r12
    r15 = t141;

    // 0x141a78cc7: sub r15, rdx
    r15 = v7336;

    // 0x141a78cca: sub r15, rsi
    r15 = v7344;

    // 0x141a78ccd: sub r15, r11
    r15 = v7352;

    // 0x141a78cda: add rax, r15
    rax = t142;

    // 0x141a78cdd: add r8, qword ptr [rbp - 0xc0]
    r8 = t143;

    // 0x141a78ce4: add r8, r11
    r8 = v7378;

    // 0x141a78cf1: add rcx, r8
    rcx = t144;

    // 0x141a78cf4: mov rsi, rcx
    rsi = v7396;

    // 0x141a78d00: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5323;

    // 0x141a78d0e: mov r12, r10
    r12 = v7278;

    // 0x141a78d11: add rsi, rax
    rsi = v7404;

    // 0x141a78d22: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2831;

    // 0x141a78d26: imul rcx, rsi
    rcx = t145;

    // 0x141a78d2a: sub rcx, rdx
    rcx = t146;

    // 0x141a78d2d: imul rcx, qword ptr [rbp - 0x10]
    rcx = t147;

    // 0x141a78d32: add rcx, rdx
    rcx = t148;

    // 0x141a78d3f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2934;

    // 0x141a78d46: mov rax, r9
    rax = v7487;

    // 0x141a78d49: and rax, r8
    rax = t149;

    // 0x141a78d4c: add rax, rax
    rax = t150;

    // 0x141a78d4f: lea rdx, [r9 + r8]
    rdx = t151;

    // 0x141a78d53: mov r10, r9
    r10 = v7487;

    // 0x141a78d56: mov r11, rdx
    r11 = v7506;

    // 0x141a78d59: sub rdx, rax
    rdx = t152;

    // 0x141a78d66: and r11, rax
    r11 = t153;

    // 0x141a78d69: and rdx, rax
    rdx = t154;

    // 0x141a78d6c: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3006;

    // 0x141a78d73: sub r9, rcx
    r9 = t155;

    // 0x141a78d76: imul r9, qword ptr [rbp - 0x38]
    r9 = v7538;

    // 0x141a78d7b: sub rsi, rcx
    rsi = t156;

    // 0x141a78d7e: sub rsi, r9
    rsi = t157;

    // 0x141a78d81: mov rdi, rsi
    rdi = v7558;

    // 0x141a78d84: imul rdi, qword ptr [rbp - 8]
    rdi = t158;

    // 0x141a78d89: mov r14, r10
    r14 = v7508;

    // 0x141a78d8c: mov rbx, r10
    rbx = v7508;

    // 0x141a78d8f: shr rbx, 0x26
    rbx = t159;

    // 0x141a78d93: shr r14, 0x25
    r14 = t160;

    // 0x141a78d97: and r14d, 0x3bd05da
    r14 = t161;

    // 0x141a78da4: seta r15b
    r15 = t162;

    // 0x141a78da8: or r15d, r14d
    r15 = t163;

    // 0x141a78dae: adc ebx, 0
    rbx = t164;

    // 0x141a78db1: sub ebx, r15d
    rbx = t165;

    // 0x141a78db4: add ebx, 0x1de82ed
    rbx = t166;

    // 0x141a78dba: shl rbx, 0x26
    rbx = t167;

    // 0x141a78dbe: sub rdx, rcx
    rdx = t168;

    // 0x141a78dc1: add rdx, rbx
    rdx = t169;

    // 0x141a78dc4: sub rdx, r9
    rdx = t170;

    // 0x141a78dc7: add r9, rcx
    r9 = t171;

    // 0x141a78dca: sub rdx, rdi
    rdx = t172;

    // 0x141a78dcd: sub rsi, rdi
    rsi = t173;

    // 0x141a78dd0: add r9, rdi
    r9 = t174;

    // 0x141a78dd3: mov r13, qword ptr [rbp - 0x48]
    r13 = v6723;

    // 0x141a78ddb: sub rsi, rdx
    rsi = v7705;

    // 0x141a78dde: add r9, rdx
    r9 = v7713;

    // 0x141a78de1: mov r15, qword ptr [rbp - 0x68]
    r15 = v6830;

    // 0x141a78de5: mov rax, r15
    rax = v7743;

    // 0x141a78de8: mov r10, r12
    r10 = v7436;

    // 0x141a78def: or rax, r12
    rax = v7436;

    // 0x141a78df9: mov r12, qword ptr [rbp - 0x28]
    r12 = v7243;

    // 0x141a78dfd: or rax, r12
    rax = v7778;

    // 0x141a78e08: add r9, rsi
    r9 = v7735;

    // 0x141a78e15: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3045;

    // 0x141a78e1c: and rdx, rdi
    rdx = t175;

    // 0x141a78e1f: add rdx, rdx
    rdx = t176;

    // 0x141a78e2c: lea rcx, [rdi + rsi]
    rcx = t177;

    // 0x141a78e30: mov r8, rcx
    r8 = v7831;

    // 0x141a78e33: sub rcx, rdx
    rcx = t178;

    // 0x141a78e40: and r8, rax
    r8 = t179;

    // 0x141a78e43: mov rbx, rdi
    rbx = v7812;

    // 0x141a78e46: shr rbx, 0x27
    rbx = t180;

    // 0x141a78e4a: mov rdx, rdi
    rdx = v7812;

    // 0x141a78e4d: shr rdx, 0x26
    rdx = t181;

    // 0x141a78e51: and edx, 0x73f0c1
    rdx = t182;

    // 0x141a78e5a: adc ebx, 0
    rbx = t183;

    // 0x141a78e5d: and rcx, rax
    rcx = t184;

    // 0x141a78e63: sbb ebx, edx
    rbx = t185;

    // 0x141a78e65: add ebx, 0x139f860
    rbx = t186;

    // 0x141a78e6b: shl rbx, 0x27
    rbx = t187;

    // 0x141a78e6f: or rbx, rcx
    rbx = t188;

    // 0x141a78e8e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2844;

    // 0x141a78e92: imul rcx, rdi
    rcx = t189;

    // 0x141a78e96: sub rcx, rbx
    rcx = t190;

    // 0x141a78e99: mov r14, qword ptr [rbp - 0x10]
    r14 = v6053;

    // 0x141a78e9d: imul rcx, r14
    rcx = t191;

    // 0x141a78ea1: sub rdx, rbx
    rdx = t192;

    // 0x141a78ea4: sub rdx, rcx
    rdx = t193;

    // 0x141a78ea7: add rcx, rbx
    rcx = t194;

    // 0x141a78eaa: mov r8, qword ptr [rbp - 0x38]
    r8 = v6344;

    // 0x141a78eae: imul rdx, r8
    rdx = v7993;

    // 0x141a78eb2: sub rdi, rcx
    rdi = t195;

    // 0x141a78eb5: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3568;

    // 0x141a78ebc: sub rsi, rcx
    rsi = t196;

    // 0x141a78ebf: add rcx, rdx
    rcx = t197;

    // 0x141a78ec2: sub rdi, rdx
    rdi = t198;

    // 0x141a78ec5: sub rsi, rdx
    rsi = t199;

    // 0x141a78ec8: mov rdx, rdi
    rdx = v8041;

    // 0x141a78ecb: mov rax, qword ptr [rbp - 8]
    rax = v6388;

    // 0x141a78ecf: imul rdx, rax
    rdx = t200;

    // 0x141a78ed3: sub rsi, rdx
    rsi = t201;

    // 0x141a78ee0: add r11, rsi
    r11 = t202;

    // 0x141a78ee3: add rcx, rdx
    rcx = t203;

    // 0x141a78ee6: mov rsi, rdi
    rsi = v8041;

    // 0x141a78ee9: sub rsi, rdx
    rsi = t204;

    // 0x141a78ef0: add rcx, r11
    rcx = v8083;

    // 0x141a78ef3: sub rsi, r11
    rsi = v8093;

    // 0x141a78efb: add rsi, rcx
    rsi = v8105;

    // 0x141a78f02: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2857;

    // 0x141a78f06: sub rdi, rbx
    rdi = t205;

    // 0x141a78f09: mov r11, r12
    r11 = v7778;

    // 0x141a78f0c: or r11, r8
    r11 = v8009;

    // 0x141a78f0f: or r11, r13
    r11 = v8156;

    // 0x141a78f12: mov rcx, r11
    rcx = v8163;

    // 0x141a78f15: or rcx, r10
    rcx = v8170;

    // 0x141a78f18: or rcx, rax
    rcx = t206;

    // 0x141a78f1b: or rcx, r14
    rcx = t207;

    // 0x141a78f1e: or rcx, r15
    rcx = v8186;

    // 0x141a78f21: imul rdi, rcx
    rdi = t208;

    // 0x141a78f25: mov r10, rcx
    r10 = v8193;

    // 0x141a78f36: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4037;

    // 0x141a78f3d: mov r14, r8
    r14 = v8219;

    // 0x141a78f47: mov rcx, r14
    rcx = v8230;

    // 0x141a78f4e: mov rsi, r14
    rsi = v8230;

    // 0x141a78f58: add rdi, rbx
    rdi = t209;

    // 0x141a78f6c: mov rcx, r8
    rcx = v8276;

    // 0x141a78f73: mov rbx, r8
    rbx = v8276;

    // 0x141a78fa8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2934;

    // 0x141a78faf: mov rax, qword ptr [rbp - 0x90]
    rax = v3045;

    // 0x141a78fb6: sub rcx, rax
    rcx = t210;

    // 0x141a78fb9: imul rcx, r10
    rcx = t211;

    // 0x141a78fbd: add rcx, rax
    rcx = t212;

    // 0x141a78fc0: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3498;

    // 0x141a78fc7: mov rsi, r15
    rsi = v8377;

    // 0x141a78fde: mov r10, r15
    r10 = v8377;

    // 0x141a79007: mov r8, qword ptr [rbp - 0x120]
    r8 = v4360;

    // 0x141a7901c: mov rax, qword ptr [rbp - 0x108]
    rax = v6023;

    // 0x141a79023: or rax, qword ptr [rbp - 0x110]
    rax = t213;

    // 0x141a7902a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x141a79031: mov rax, qword ptr [rbp - 0x80]
    rax = v7438;

    // 0x141a7903c: mov rax, qword ptr [rbp - 0x40]
    rax = v8125;

    // 0x141a7904f: mov r9, r8
    r9 = v8485;

    // 0x141a79052: setne r12b
    r12 = t214;

    // 0x141a79056: and r12d, r14d
    r12 = t215;

    // 0x141a79059: mov rdi, qword ptr [rbp - 8]
    rdi = v6388;

    // 0x141a7905d: or r11, rdi
    r11 = t216;

    // 0x141a79060: or r11, r12
    r11 = t217;

    // 0x141a79063: or r11, qword ptr [rbp - 0x100]
    r11 = v8567;

    // 0x141a7907b: imul rax, r11
    rax = t218;

    // 0x141a7907f: add rax, rsi
    rax = t219;

    // 0x141a79089: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5323;

    // 0x141a79090: mov rax, rcx
    rax = v8618;

    // 0x141a790b4: mov rax, rcx
    rax = v8618;

    // 0x141a790ca: mov r8, qword ptr [rbp - 0x138]
    r8 = v2980;

    // 0x141a790d1: sub r8, r14
    r8 = t220;

    // 0x141a790d4: mov rax, r8
    rax = v8723;

    // 0x141a790d7: mov r13, qword ptr [rbp - 0x10]
    r13 = v6053;

    // 0x141a790db: imul rax, r13
    rax = t221;

    // 0x141a790df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7944;

    // 0x141a790e6: lea rsi, [rax + r14]
    rsi = t222;

    // 0x141a790ea: sub rdx, rax
    rdx = t223;

    // 0x141a790ed: mov r14, qword ptr [rbp - 0x38]
    r14 = v6344;

    // 0x141a790f1: imul rdx, r14
    rdx = v8751;

    // 0x141a790f5: add rax, rdx
    rax = t224;

    // 0x141a790f8: sub r8, rax
    r8 = t225;

    // 0x141a790fb: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3415;

    // 0x141a79102: sub rcx, rsi
    rcx = t226;

    // 0x141a79105: lea rax, [rsi + rdx]
    rax = t227;

    // 0x141a79109: sub rcx, rdx
    rcx = t228;

    // 0x141a7910c: mov rdx, r8
    rdx = v8773;

    // 0x141a7910f: imul rdx, rdi
    rdx = t229;

    // 0x141a79113: sub rcx, rdx
    rcx = t230;

    // 0x141a79120: add rsi, rcx
    rsi = t231;

    // 0x141a79123: add rax, rdx
    rax = t232;

    // 0x141a79126: sub r8, rdx
    r8 = t233;

    // 0x141a79129: mov r12, qword ptr [rbp - 0x48]
    r12 = v6723;

    // 0x141a79131: add rax, rsi
    rax = v8825;

    // 0x141a79134: mov rdx, r8
    rdx = v8833;

    // 0x141a79137: sub rdx, rsi
    rdx = v8855;

    // 0x141a7913a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7780;

    // 0x141a79142: add rdx, rax
    rdx = v8847;

    // 0x141a79166: mov rax, rdx
    rax = v8901;

    // 0x141a791b0: imul rax, r13
    rax = t234;

    // 0x141a791b4: mov rcx, rdx
    rcx = v8974;

    // 0x141a791b7: mov rdi, rdx
    rdi = v8974;

    // 0x141a791ba: sub rcx, rax
    rcx = t235;

    // 0x141a791bd: add rcx, qword ptr [rbp - 0x98]
    rcx = t236;

    // 0x141a791ce: mov r8, qword ptr [rbp - 0x58]
    r8 = v2993;

    // 0x141a791d6: add rdx, rdi
    rdx = v8996;

    // 0x141a791d9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5338;

    // 0x141a791e1: add rdi, r8
    rdi = v8996;

    // 0x141a791e4: sub rdx, rax
    rdx = t237;

    // 0x141a791e7: sub rsi, rax
    rsi = t238;

    // 0x141a791ea: sub rdi, rax
    rdi = t239;

    // 0x141a791ed: add rax, qword ptr [rbp - 0xe8]
    rax = t240;

    // 0x141a791f4: imul rcx, r14
    rcx = v9006;

    // 0x141a791f8: mov r10, r14
    r10 = v8759;

    // 0x141a791fb: sub rdx, rcx
    rdx = t241;

    // 0x141a791fe: sub rsi, rcx
    rsi = t242;

    // 0x141a79201: sub rdi, rcx
    rdi = t243;

    // 0x141a79204: add rax, rcx
    rax = t244;

    // 0x141a79207: mov rcx, qword ptr [rbp - 8]
    rcx = v6388;

    // 0x141a7920b: imul rdx, rcx
    rdx = t245;

    // 0x141a7920f: sub rsi, rdx
    rsi = t246;

    // 0x141a79212: sub rdi, rdx
    rdi = t247;

    // 0x141a79215: add rax, rdx
    rax = t248;

    // 0x141a7921c: sub rdi, rsi
    rdi = v9126;

    // 0x141a7921f: add rax, rsi
    rax = v9134;

    // 0x141a79226: add rax, rdi
    rax = v9154;

    // 0x141a7923a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3006;

    // 0x141a79241: imul rsi, rdx
    rsi = t249;

    // 0x141a79245: mov r8, qword ptr [rbp - 0x50]
    r8 = v2831;

    // 0x141a79249: sub rdx, r8
    rdx = t250;

    // 0x141a79256: imul rax, qword ptr [rbp - 0x90]
    rax = t251;

    // 0x141a7925e: sub rax, rbx
    rax = t252;

    // 0x141a79261: imul rax, r13
    rax = t253;

    // 0x141a79273: imul rbx, r13
    rbx = t254;

    // 0x141a79281: imul r15, r13
    r15 = t255;

    // 0x141a79285: or r13, r14
    r13 = t256;

    // 0x141a79288: mov rax, r13
    rax = v9244;

    // 0x141a7928b: imul rax, rdx
    rax = t257;

    // 0x141a7928f: add r8, rax
    r8 = t258;

    // 0x141a79292: sub rsi, r8
    rsi = t259;

    // 0x141a79295: mov r11, rcx
    r11 = v9112;

    // 0x141a79298: imul rsi, rcx
    rsi = t260;

    // 0x141a7929c: add rax, rsi
    rax = t261;

    // 0x141a7929f: sub rdx, rax
    rdx = t262;

    // 0x141a792a2: mov r9, qword ptr [rbp - 0x60]
    r9 = v2967;

    // 0x141a792a6: add rbx, r9
    rbx = t263;

    // 0x141a792a9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5761;

    // 0x141a792ba: mov rax, qword ptr [rbp - 0xc0]
    rax = v2818;

    // 0x141a792d5: imul rdi, r11
    rdi = t264;

    // 0x141a792d9: sub r9, rdi
    r9 = t265;

    // 0x141a792e6: add rcx, r9
    rcx = t266;

    // 0x141a792e9: mov r14, qword ptr [rbp - 0x68]
    r14 = v6830;

    // 0x141a792ff: add rcx, r15
    rcx = t267;

    // 0x141a79302: imul rcx, r10
    rcx = v9395;

    // 0x141a7930a: sub r15, rcx
    r15 = t268;

    // 0x141a79317: add rcx, r15
    rcx = t269;

    // 0x141a7931a: imul rcx, r11
    rcx = t270;

    // 0x141a79322: mov r10, r11
    r10 = v9273;

    // 0x141a79325: sub r15, rcx
    r15 = t271;

    // 0x141a79332: add r11, r15
    r11 = t272;

    // 0x141a79335: mov rax, r12
    rax = v8841;

    // 0x141a7933c: sub r15, r11
    r15 = v9453;

    // 0x141a79349: add r12, r15
    r12 = t273;

    // 0x141a79350: or r14, rax
    r14 = v9471;

    // 0x141a79357: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7436;

    // 0x141a7935b: or rcx, qword ptr [rbp - 0x28]
    rcx = v7243;

    // 0x141a79363: mov rax, qword ptr [rbp - 0x150]
    rax = v3058;

    // 0x141a7936a: sub rax, r8
    rax = t274;

    // 0x141a7936d: lea r14, [r8 + rsi]
    r14 = t275;

    // 0x141a79371: sub rax, rsi
    rax = t276;

    // 0x141a79374: add r14, rdx
    r14 = v9540;

    // 0x141a79377: sub rax, rdx
    rax = v9542;

    // 0x141a7937e: add rax, r14
    rax = v9550;

    // 0x141a79381: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2673;

    // 0x141a79399: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3989;

    // 0x141a793a3: mov r8, qword ptr [rbp - 0x140]
    r8 = v3019;

    // 0x141a793aa: sub r8, rdx
    r8 = t277;

    // 0x141a793b7: add rsi, r8
    rsi = t278;

    // 0x141a793ba: or r13, r10
    r13 = t279;

    // 0x141a793bd: imul r13, rsi
    r13 = t280;

    // 0x141a793c1: mov rax, qword ptr [rbp - 0xf8]
    rax = v3568;

    // 0x141a793cb: sub rax, r13
    rax = t281;

    // 0x141a793d8: add r14, rax
    r14 = t282;

    // 0x141a793db: sub rsi, r13
    rsi = t283;

    // 0x141a793de: add r13, rdx
    r13 = t284;

    // 0x141a793e1: mov r10, qword ptr [rbp - 0x48]
    r10 = v6723;

    // 0x141a793e9: sub rsi, r14
    rsi = v9661;

    // 0x141a793ec: add r13, r14
    r13 = v9669;

    // 0x141a793f9: add rdx, r13
    rdx = t285;

    // 0x141a79401: add rdx, rsi
    rdx = v9701;

    // 0x141a79415: mov rax, rcx
    rax = v9593;

    // 0x141a7941b: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3032;

    // 0x141a79422: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3498;

    // 0x141a79429: sub rsi, rcx
    rsi = t286;

    // 0x141a7942c: sub rsi, rdx
    rsi = t287;

    // 0x141a7942f: mov r8, rsi
    r8 = v9755;

    // 0x141a7943c: add rsi, r8
    rsi = t288;

    // 0x141a7943f: imul rsi, qword ptr [rbp - 0x78]
    rsi = t289;

    // 0x141a79454: add r14, rsi
    r14 = t290;

    // 0x141a7945e: mov r8, r9
    r8 = v9578;

    // 0x141a79461: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9217;

    // 0x141a79465: add rsi, qword ptr [rbp - 0x18]
    rsi = t291;

    // 0x141a79469: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7944;

    // 0x141a7946d: sub rcx, rsi
    rcx = t292;

    // 0x141a79470: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9830;

    // 0x141a7947f: mov r13, qword ptr [rbp - 0x90]
    r13 = v3045;

    // 0x141a79486: imul rdx, r13
    rdx = t293;

    // 0x141a7948a: sub rdx, rsi
    rdx = t294;

    // 0x141a7948d: mov r9, rsi
    r9 = v9820;

    // 0x141a79490: sub rdx, rcx
    rdx = t295;

    // 0x141a79493: imul rdx, qword ptr [rbp - 8]
    rdx = t296;

    // 0x141a79498: mov rsi, rax
    rsi = v9734;

    // 0x141a794a3: mov r14, rsi
    r14 = v9881;

    // 0x141a794a6: mov rsi, r13
    rsi = v9844;

    // 0x141a794a9: and rsi, 0xffffffffffffff00
    rsi = t297;

    // 0x141a794b4: sub rsi, r9
    rsi = t298;

    // 0x141a794b7: add rsi, r14
    rsi = t299;

    // 0x141a794ba: sub rsi, rcx
    rsi = t300;

    // 0x141a794bd: sub rsi, rdx
    rsi = t301;

    // 0x141a794c4: sub r13, r9
    r13 = t302;

    // 0x141a794c7: sub r13, rcx
    r13 = t303;

    // 0x141a794ca: sub r13, rdx
    r13 = t304;

    // 0x141a794cd: sub r13, rsi
    r13 = v9954;

    // 0x141a794d5: add rcx, r9
    rcx = t305;

    // 0x141a794d8: add rcx, rdx
    rcx = t306;

    // 0x141a794db: add rcx, rsi
    rcx = v9982;

    // 0x141a794de: add rcx, r13
    rcx = v9990;

    // 0x141a794e8: add rdi, qword ptr [rbp - 0x58]
    rdi = t307;

    // 0x141a794f6: add rdx, rdi
    rdx = t308;

    // 0x141a794f9: add rdx, qword ptr [rbp - 0x50]
    rdx = v10027;

    // 0x141a79537: add rax, qword ptr [rbp - 0xa0]
    rax = t309;

    // 0x141a79545: sub r15, r12
    r15 = v9477;

    // 0x141a79552: add rax, r15
    rax = t310;

    // 0x141a7955a: add rbx, qword ptr [rbp - 0x60]
    rbx = t311;

    // 0x141a7955e: add rbx, qword ptr [rbp - 0x10]
    rbx = t312;

    // 0x141a79562: add rbx, r11
    rbx = v10139;

    // 0x141a79565: add rbx, r12
    rbx = v10147;

    // 0x141a79568: add rbx, rax
    rbx = v10155;

    // 0x141a79575: add rax, rbx
    rax = t313;

    // 0x141a79578: add rax, qword ptr [rbp - 0x80]
    rax = t314;

    // 0x141a7957c: mov r12, r8
    r12 = v9816;

    // 0x141a79586: pop rbp
    rbp = v2057;

    // 0x140434fd1: mov rsp, r12
    rsp = v10189;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7802;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8511;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8259;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8369;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8871;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9166;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9570;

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
    rbx = v9713;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9797;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9998;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140434fe1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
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
    *(uint8_t*)0x7fff001fee77 = t322;
    *(uint8_t*)0x7fff001fee76 = t323;
    *(uint8_t*)0x7fff001fee75 = t324;
    *(uint8_t*)0x7fff001fee74 = t325;
    *(uint8_t*)0x7fff001fee73 = t326;
    *(uint8_t*)0x7fff001fee72 = t327;
    *(uint8_t*)0x7fff001fee71 = t328;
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
    *(uint8_t*)0x7fff001fee97 = t329;
    *(uint8_t*)0x7fff001fee96 = t330;
    *(uint8_t*)0x7fff001fee95 = t331;
    *(uint8_t*)0x7fff001fee94 = t332;
    *(uint8_t*)0x7fff001fee93 = t333;
    *(uint8_t*)0x7fff001fee92 = t334;
    *(uint8_t*)0x7fff001fee91 = t335;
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
    *(uint8_t*)0x7fff001feecf = t336;
    *(uint8_t*)0x7fff001feece = t337;
    *(uint8_t*)0x7fff001feecd = t338;
    *(uint8_t*)0x7fff001feecc = t339;
    *(uint8_t*)0x7fff001feecb = t340;
    *(uint8_t*)0x7fff001feeca = t341;
    *(uint8_t*)0x7fff001feec9 = t342;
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
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001fef2f = t350;
    *(uint8_t*)0x7fff001fef2e = t351;
    *(uint8_t*)0x7fff001fef2d = t352;
    *(uint8_t*)0x7fff001fef2c = t353;
    *(uint8_t*)0x7fff001fef2b = t354;
    *(uint8_t*)0x7fff001fef2a = t355;
    *(uint8_t*)0x7fff001fef29 = t356;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t357;
    *(uint8_t*)0x7fff001fef3e = t358;
    *(uint8_t*)0x7fff001fef3d = t359;
    *(uint8_t*)0x7fff001fef3c = t360;
    *(uint8_t*)0x7fff001fef3b = t361;
    *(uint8_t*)0x7fff001fef3a = t362;
    *(uint8_t*)0x7fff001fef39 = t363;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef97 = t378;
    *(uint8_t*)0x7fff001fef96 = t379;
    *(uint8_t*)0x7fff001fef95 = t380;
    *(uint8_t*)0x7fff001fef94 = t381;
    *(uint8_t*)0x7fff001fef93 = t382;
    *(uint8_t*)0x7fff001fef92 = t383;
    *(uint8_t*)0x7fff001fef91 = t384;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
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
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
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

    // 0x140487f45: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14239c47f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14239c48d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14239c4a2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141a77e01: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a77e0f: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x141a77e1a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x38;
    *(uint8_t*)0x7fff001fed76 = 0xd4;
    *(uint8_t*)0x7fff001fed75 = 0x16;
    *(uint8_t*)0x7fff001fed74 = 0x18;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0x68;
    *(uint8_t*)0x7fff001fed71 = 0x79;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x141a77e26: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t399;
    *(uint8_t*)0x7fff001fede6 = t400;
    *(uint8_t*)0x7fff001fede5 = t401;
    *(uint8_t*)0x7fff001fede4 = t402;
    *(uint8_t*)0x7fff001fede3 = t403;
    *(uint8_t*)0x7fff001fede2 = t404;
    *(uint8_t*)0x7fff001fede1 = t405;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x141a77e2f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t406;
    *(uint8_t*)0x7fff001fedf6 = t407;
    *(uint8_t*)0x7fff001fedf5 = t408;
    *(uint8_t*)0x7fff001fedf4 = t409;
    *(uint8_t*)0x7fff001fedf3 = t410;
    *(uint8_t*)0x7fff001fedf2 = t411;
    *(uint8_t*)0x7fff001fedf1 = t412;
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x141a77e38: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t413;
    *(uint8_t*)0x7fff001fedbe = t414;
    *(uint8_t*)0x7fff001fedbd = t415;
    *(uint8_t*)0x7fff001fedbc = t416;
    *(uint8_t*)0x7fff001fedbb = t417;
    *(uint8_t*)0x7fff001fedba = t418;
    *(uint8_t*)0x7fff001fedb9 = t419;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x141a77e66: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6b50b84c9715d76;

    // 0x141a77e94: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t420;
    *(uint8_t*)0x7fff001fed5e = t421;
    *(uint8_t*)0x7fff001fed5d = t422;
    *(uint8_t*)0x7fff001fed5c = t423;
    *(uint8_t*)0x7fff001fed5b = t424;
    *(uint8_t*)0x7fff001fed5a = t425;
    *(uint8_t*)0x7fff001fed59 = t426;
    *(uint64_t*)0x7fff001fed58 = v2934;

    // 0x141a77eac: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2967;

    // 0x141a77eb7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t427;
    *(uint8_t*)0x7fff001fecfe = t428;
    *(uint8_t*)0x7fff001fecfd = t429;
    *(uint8_t*)0x7fff001fecfc = t430;
    *(uint8_t*)0x7fff001fecfb = t431;
    *(uint8_t*)0x7fff001fecfa = t432;
    *(uint8_t*)0x7fff001fecf9 = t433;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x141a77ec5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2993;

    // 0x141a77ed0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t434;
    *(uint8_t*)0x7fff001fed46 = t435;
    *(uint8_t*)0x7fff001fed45 = t436;
    *(uint8_t*)0x7fff001fed44 = t437;
    *(uint8_t*)0x7fff001fed43 = t438;
    *(uint8_t*)0x7fff001fed42 = t439;
    *(uint8_t*)0x7fff001fed41 = t440;
    *(uint64_t*)0x7fff001fed40 = v3006;

    // 0x141a77ede: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t441;
    *(uint8_t*)0x7fff001fecf6 = t442;
    *(uint8_t*)0x7fff001fecf5 = t443;
    *(uint8_t*)0x7fff001fecf4 = t444;
    *(uint8_t*)0x7fff001fecf3 = t445;
    *(uint8_t*)0x7fff001fecf2 = t446;
    *(uint8_t*)0x7fff001fecf1 = t447;
    *(uint64_t*)0x7fff001fecf0 = v3019;

    // 0x141a77eec: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t448;
    *(uint8_t*)0x7fff001fecee = t449;
    *(uint8_t*)0x7fff001feced = t450;
    *(uint8_t*)0x7fff001fecec = t451;
    *(uint8_t*)0x7fff001feceb = t452;
    *(uint8_t*)0x7fff001fecea = t453;
    *(uint8_t*)0x7fff001fece9 = t454;
    *(uint64_t*)0x7fff001fece8 = v3032;

    // 0x141a77efa: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t455;
    *(uint8_t*)0x7fff001feda6 = t456;
    *(uint8_t*)0x7fff001feda5 = t457;
    *(uint8_t*)0x7fff001feda4 = t458;
    *(uint8_t*)0x7fff001feda3 = t459;
    *(uint8_t*)0x7fff001feda2 = t460;
    *(uint8_t*)0x7fff001feda1 = t461;
    *(uint64_t*)0x7fff001feda0 = v3045;

    // 0x141a77f08: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x16;
    *(uint8_t*)0x7fff001fece6 = 0xfc;
    *(uint8_t*)0x7fff001fece5 = 0xe8;
    *(uint8_t*)0x7fff001fece4 = 0x74;
    *(uint8_t*)0x7fff001fece3 = 0x99;
    *(uint8_t*)0x7fff001fece2 = 0x6b;
    *(uint8_t*)0x7fff001fece1 = 0xb2;
    *(uint64_t*)0x7fff001fece0 = v3058;

    // 0x141a77f19: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecdf = t434;
    *(uint8_t*)0x7fff001fecde = t435;
    *(uint8_t*)0x7fff001fecdd = t436;
    *(uint8_t*)0x7fff001fecdc = t437;
    *(uint8_t*)0x7fff001fecdb = t438;
    *(uint8_t*)0x7fff001fecda = t439;
    *(uint8_t*)0x7fff001fecd9 = t440;
    *(uint64_t*)0x7fff001fecd8 = v3006;

    // 0x141a77f51: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fecdf = t413;
    *(uint8_t*)0x7fff001fecde = t414;
    *(uint8_t*)0x7fff001fecdd = t415;
    *(uint8_t*)0x7fff001fecdc = t416;
    *(uint8_t*)0x7fff001fecdb = t417;
    *(uint8_t*)0x7fff001fecda = t418;
    *(uint8_t*)0x7fff001fecd9 = t419;
    *(uint64_t*)0x7fff001fecd8 = v2857;

    // 0x141a77f89: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fecdf = t420;
    *(uint8_t*)0x7fff001fecde = t421;
    *(uint8_t*)0x7fff001fecdd = t422;
    *(uint8_t*)0x7fff001fecdc = t423;
    *(uint8_t*)0x7fff001fecdb = t424;
    *(uint8_t*)0x7fff001fecda = t425;
    *(uint8_t*)0x7fff001fecd9 = t426;
    *(uint64_t*)0x7fff001fecd8 = v2934;

    // 0x141a77fc4: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecdf = t448;
    *(uint8_t*)0x7fff001fecde = t449;
    *(uint8_t*)0x7fff001fecdd = t450;
    *(uint8_t*)0x7fff001fecdc = t451;
    *(uint8_t*)0x7fff001fecdb = t452;
    *(uint8_t*)0x7fff001fecda = t453;
    *(uint8_t*)0x7fff001fecd9 = t454;
    *(uint64_t*)0x7fff001fecd8 = v3032;

    // 0x141a77fd8: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x141a78027: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe1c650c7a9a4ff59;

    // 0x141a7803b: cmp r11, r8
    *(bytes<0>*)<sym> = 0xe1c650c7a9a4ff5a;

    // 0x141a7804c: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001fecdf = t441;
    *(uint8_t*)0x7fff001fecde = t442;
    *(uint8_t*)0x7fff001fecdd = t443;
    *(uint8_t*)0x7fff001fecdc = t444;
    *(uint8_t*)0x7fff001fecdb = t445;
    *(uint8_t*)0x7fff001fecda = t446;
    *(uint8_t*)0x7fff001fecd9 = t447;
    *(uint64_t*)0x7fff001fecd8 = v3019;

    // 0x141a7805d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb8;
    *(uint8_t*)0x7fff001fed06 = 0x7;
    *(uint8_t*)0x7fff001fed05 = 0x3c;
    *(uint8_t*)0x7fff001fed04 = 0xfa;
    *(uint8_t*)0x7fff001fed03 = 0x5b;
    *(uint8_t*)0x7fff001fed02 = 0x31;
    *(uint8_t*)0x7fff001fed01 = 0x8;
    *(uint64_t*)0x7fff001fed00 = v3415;

    // 0x141a78087: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9e6af62b7742cf8e;

    // 0x141a7809a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x8e;
    *(uint8_t*)0x7fff001fed56 = 0xcb;
    *(uint8_t*)0x7fff001fed55 = 0x94;
    *(uint8_t*)0x7fff001fed54 = 0x6b;
    *(uint8_t*)0x7fff001fed53 = 0xa8;
    *(uint8_t*)0x7fff001fed52 = 0x52;
    *(uint8_t*)0x7fff001fed51 = 0x17;
    *(uint64_t*)0x7fff001fed50 = v3500;

    // 0x141a780ae: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xb2;
    *(uint8_t*)0x7fff001fed4e = 0xab;
    *(uint8_t*)0x7fff001fed4d = 0xfc;
    *(uint8_t*)0x7fff001fed4c = 0xf0;
    *(uint8_t*)0x7fff001fed4b = 0x7c;
    *(uint8_t*)0x7fff001fed4a = 0x34;
    *(uint8_t*)0x7fff001fed49 = 0xe4;
    *(uint64_t*)0x7fff001fed48 = v3515;

    // 0x141a780db: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3498;

    // 0x141a780e8: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x1d;
    *(uint8_t*)0x7fff001fed3e = 0xcc;
    *(uint8_t*)0x7fff001fed3d = 0x8c;
    *(uint8_t*)0x7fff001fed3c = 0xda;
    *(uint8_t*)0x7fff001fed3b = 0x7a;
    *(uint8_t*)0x7fff001fed3a = 0xbb;
    *(uint8_t*)0x7fff001fed39 = 0x8d;
    *(uint64_t*)0x7fff001fed38 = v3568;

    // 0x141a78116: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3480;

    // 0x141a7811e: mov qword ptr [rsi + rdi], r9
    *(uint64_t*)0x7fff001fecd8 = v3636;

    // 0x141a78146: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3694;

    // 0x141a7817a: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3398;

    // 0x141a7818f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3802;

    // 0x141a781c3: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3881;

    // 0x141a7820a: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3959;

    // 0x141a782b4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xb2;
    *(uint8_t*)0x7fff001fed66 = 0x34;
    *(uint8_t*)0x7fff001fed65 = 0x80;
    *(uint8_t*)0x7fff001fed64 = 0xee;
    *(uint8_t*)0x7fff001fed63 = 0x8a;
    *(uint8_t*)0x7fff001fed62 = 0xcb;
    *(uint8_t*)0x7fff001fed61 = 0x72;
    *(uint64_t*)0x7fff001fed60 = v4037;

    // 0x141a782ea: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4082;

    // 0x141a78327: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x5b;
    *(uint8_t*)0x7fff001fed0e = 0xdf;
    *(uint8_t*)0x7fff001fed0d = 0xe6;
    *(uint8_t*)0x7fff001fed0c = 0xe7;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xd5;
    *(uint8_t*)0x7fff001fed09 = 0xe7;
    *(uint64_t*)0x7fff001fed08 = v4282;

    // 0x141a7836a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x7d;
    *(uint8_t*)0x7fff001fed16 = 0x95;
    *(uint8_t*)0x7fff001fed15 = 0x80;
    *(uint8_t*)0x7fff001fed14 = 0x7;
    *(uint8_t*)0x7fff001fed13 = 0x87;
    *(uint8_t*)0x7fff001fed12 = 0xbf;
    *(uint8_t*)0x7fff001fed11 = 0x6a;
    *(uint64_t*)0x7fff001fed10 = v4360;

    // 0x141a7839a: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4433;

    // 0x141a783c5: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4382;

    // 0x141a783ed: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2900;

    // 0x141a78469: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4696;

    // 0x141a784b0: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x5b;
    *(uint8_t*)0x7fff001fed86 = 0x5b;
    *(uint8_t*)0x7fff001fed85 = 0x96;
    *(uint8_t*)0x7fff001fed84 = 0x4b;
    *(uint8_t*)0x7fff001fed83 = 0xe2;
    *(uint8_t*)0x7fff001fed82 = 0xf8;
    *(uint8_t*)0x7fff001fed81 = 0xe1;
    *(uint64_t*)0x7fff001fed80 = v3989;

    // 0x141a784fa: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4891;

    // 0x141a7850b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4908;

    // 0x141a78524: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4939;

    // 0x141a78549: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4985;

    // 0x141a7858a: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141a7859f: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a785a5: cmp edx, esi
    *(bytes<0>*)<sym> = 0x52424a;

    // 0x141a785c5: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x2a3c71;

    // 0x141a7860c: cmp qword ptr [rbp - 0x18], rdx
    *(bytes<0>*)<sym> = v4939;

    // 0x141a78614: cmp r15, rdx
    *(bytes<0>*)<sym> = v5003;

    // 0x141a7862c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xb2;
    *(uint8_t*)0x7fff001fedae = 0x34;
    *(uint8_t*)0x7fff001fedad = 0x80;
    *(uint8_t*)0x7fff001fedac = 0xee;
    *(uint8_t*)0x7fff001fedab = 0x8a;
    *(uint8_t*)0x7fff001fedaa = 0xcb;
    *(uint8_t*)0x7fff001feda9 = 0x72;
    *(uint64_t*)0x7fff001feda8 = v5323;

    // 0x141a78641: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0xb2;
    *(uint8_t*)0x7fff001fee1e = 0x34;
    *(uint8_t*)0x7fff001fee1d = 0x80;
    *(uint8_t*)0x7fff001fee1c = 0xee;
    *(uint8_t*)0x7fff001fee1b = 0x8a;
    *(uint8_t*)0x7fff001fee1a = 0xcb;
    *(uint8_t*)0x7fff001fee19 = 0x72;
    *(uint64_t*)0x7fff001fee18 = v5338;

    // 0x141a7865a: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a78667: cmp dword ptr [rbp - 0x98], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a7867f: mov qword ptr [r9 + r11], r10
    *(uint8_t*)0x7fff001fecdf = 0xb2;
    *(uint8_t*)0x7fff001fecde = 0x34;
    *(uint8_t*)0x7fff001fecdd = 0x80;
    *(uint8_t*)0x7fff001fecdc = 0xee;
    *(uint8_t*)0x7fff001fecdb = 0x8a;
    *(uint8_t*)0x7fff001fecda = 0xcb;
    *(uint8_t*)0x7fff001fecd9 = 0x72;
    *(uint64_t*)0x7fff001fecd8 = v5338;

    // 0x141a78689: cmp r8d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x2a3c71;

    // 0x141a786af: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x13;
    *(uint8_t*)0x7fff001fed9e = 0xd7;
    *(uint8_t*)0x7fff001fed9d = 0x55;
    *(uint8_t*)0x7fff001fed9c = 0x1e;
    *(uint8_t*)0x7fff001fed9b = 0x38;
    *(uint8_t*)0x7fff001fed9a = 0xd2;
    *(uint8_t*)0x7fff001fed99 = 0x42;
    *(uint64_t*)0x7fff001fed98 = v5520;

    // 0x141a78726: mov qword ptr [rcx + r14 - 0x1c0], rax
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v5645;

    // 0x141a7878e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xdc;
    *(uint8_t*)0x7fff001fed8e = 0x84;
    *(uint8_t*)0x7fff001fed8d = 0xf;
    *(uint8_t*)0x7fff001fed8c = 0xe1;
    *(uint8_t*)0x7fff001fed8b = 0x10;
    *(uint8_t*)0x7fff001fed8a = 0xc2;
    *(uint8_t*)0x7fff001fed89 = 0x82;
    *(uint64_t*)0x7fff001fed88 = v5761;

    // 0x141a78829: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t462;
    *(uint8_t*)0x7fff001fed26 = t463;
    *(uint8_t*)0x7fff001fed25 = t464;
    *(uint8_t*)0x7fff001fed24 = t465;
    *(uint8_t*)0x7fff001fed23 = t466;
    *(uint8_t*)0x7fff001fed22 = t467;
    *(uint8_t*)0x7fff001fed21 = t468;
    *(uint64_t*)0x7fff001fed20 = v5943;

    // 0x141a78870: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t469;
    *(uint8_t*)0x7fff001fed2e = t470;
    *(uint8_t*)0x7fff001fed2d = t471;
    *(uint8_t*)0x7fff001fed2c = t472;
    *(uint8_t*)0x7fff001fed2b = t473;
    *(uint8_t*)0x7fff001fed2a = t474;
    *(uint8_t*)0x7fff001fed29 = t475;
    *(uint64_t*)0x7fff001fed28 = v6023;

    // 0x141a7887f: and ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x141a78887: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t477;
    *(uint8_t*)0x7fff001fee26 = t478;
    *(uint8_t*)0x7fff001fee25 = t479;
    *(uint8_t*)0x7fff001fee24 = t480;
    *(uint8_t*)0x7fff001fee23 = t481;
    *(uint8_t*)0x7fff001fee22 = t482;
    *(uint8_t*)0x7fff001fee21 = t483;
    *(uint64_t*)0x7fff001fee20 = v6053;

    // 0x141a78982: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6344;

    // 0x141a789a2: and ecx, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x141a789a8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t485;
    *(uint8_t*)0x7fff001fee2e = t486;
    *(uint8_t*)0x7fff001fee2d = t487;
    *(uint8_t*)0x7fff001fee2c = t488;
    *(uint8_t*)0x7fff001fee2b = t489;
    *(uint8_t*)0x7fff001fee2a = t490;
    *(uint8_t*)0x7fff001fee29 = t491;
    *(uint64_t*)0x7fff001fee28 = v6388;

    // 0x141a789db: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t492;
    *(uint8_t*)0x7fff001fed96 = t493;
    *(uint8_t*)0x7fff001fed95 = t494;
    *(uint8_t*)0x7fff001fed94 = t495;
    *(uint8_t*)0x7fff001fed93 = t496;
    *(uint8_t*)0x7fff001fed92 = t497;
    *(uint8_t*)0x7fff001fed91 = t498;
    *(uint64_t*)0x7fff001fed90 = v6459;

    // 0x141a78abe: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6723;

    // 0x141a78b08: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa76b6c82e964deb8;

    // 0x141a78b1b: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6830;

    // 0x141a78b4e: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x11;
    *(uint8_t*)0x7fff001fed1e = 0xa6;
    *(uint8_t*)0x7fff001fed1d = 0x4a;
    *(uint8_t*)0x7fff001fed1c = 0x2c;
    *(uint8_t*)0x7fff001fed1b = 0x58;
    *(uint8_t*)0x7fff001fed1a = 0x52;
    *(uint8_t*)0x7fff001fed19 = 0xd3;
    *(uint64_t*)0x7fff001fed18 = v6899;

    // 0x141a78c7f: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7243;

    // 0x141a78d14: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t499;
    *(uint8_t*)0x7fff001fedb6 = t500;
    *(uint8_t*)0x7fff001fedb5 = t501;
    *(uint8_t*)0x7fff001fedb4 = t502;
    *(uint8_t*)0x7fff001fedb3 = t503;
    *(uint8_t*)0x7fff001fedb2 = t504;
    *(uint8_t*)0x7fff001fedb1 = t505;
    *(uint64_t*)0x7fff001fedb0 = v7438;

    // 0x141a78d97: and r14d, 0x3bd05da
    *(bytes<0>*)<sym> = t506;

    // 0x141a78da1: cmp rdx, r11
    *(bytes<0>*)<sym> = t507;

    // 0x141a78da8: or r15d, r14d
    *(bytes<0>*)<sym> = t508;

    // 0x141a78dab: cmp r11, r8
    *(bytes<0>*)<sym> = t509;

    // 0x141a78dae: adc ebx, 0
    *(bytes<0>*)<sym> = t510;

    // 0x141a78db1: sub ebx, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x141a78db4: add ebx, 0x1de82ed
    *(bytes<0>*)<sym> = t512;

    // 0x141a78deb: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v7436;

    // 0x141a78df2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7760;

    // 0x141a78e00: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7780;

    // 0x141a78e51: and edx, 0x73f0c1
    *(bytes<0>*)<sym> = t513;

    // 0x141a78e57: cmp r8, rsi
    *(bytes<0>*)<sym> = t514;

    // 0x141a78e5a: adc ebx, 0
    *(bytes<0>*)<sym> = t515;

    // 0x141a78e60: cmp r8, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x141a78e63: sbb ebx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x141a78e65: add ebx, 0x139f860
    *(bytes<0>*)<sym> = t518;

    // 0x141a78e80: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7944;

    // 0x141a78efe: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t519;
    *(uint8_t*)0x7fff001fedf6 = t520;
    *(uint8_t*)0x7fff001fedf5 = t521;
    *(uint8_t*)0x7fff001fedf4 = t522;
    *(uint8_t*)0x7fff001fedf3 = t523;
    *(uint8_t*)0x7fff001fedf2 = t524;
    *(uint8_t*)0x7fff001fedf1 = t525;
    *(uint64_t*)0x7fff001fedf0 = v8125;

    // 0x141a78f28: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t526;
    *(uint8_t*)0x7fff001fedbe = t527;
    *(uint8_t*)0x7fff001fedbd = t528;
    *(uint8_t*)0x7fff001fedbc = t529;
    *(uint8_t*)0x7fff001fedbb = t530;
    *(uint8_t*)0x7fff001fedba = t531;
    *(uint8_t*)0x7fff001fedb9 = t532;
    *(uint64_t*)0x7fff001fedb8 = v8193;

    // 0x141a78fe9: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xfffffff99d5a3df2;

    // 0x141a79035: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t533;
    *(uint8_t*)0x7fff001fee46 = t534;
    *(uint8_t*)0x7fff001fee45 = t535;
    *(uint8_t*)0x7fff001fee44 = t536;
    *(uint8_t*)0x7fff001fee43 = t537;
    *(uint8_t*)0x7fff001fee42 = t538;
    *(uint8_t*)0x7fff001fee41 = t539;
    *(uint64_t*)0x7fff001fee40 = v8487;

    // 0x141a79038: mov qword ptr [r8 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t540;
    *(uint8_t*)0x7fff001fee4e = t541;
    *(uint8_t*)0x7fff001fee4d = t542;
    *(uint8_t*)0x7fff001fee4c = t543;
    *(uint8_t*)0x7fff001fee4b = t544;
    *(uint8_t*)0x7fff001fee4a = t545;
    *(uint8_t*)0x7fff001fee49 = t546;
    *(uint64_t*)0x7fff001fee48 = v7802;

    // 0x141a79040: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t547;
    *(uint8_t*)0x7fff001fee76 = t548;
    *(uint8_t*)0x7fff001fee75 = t549;
    *(uint8_t*)0x7fff001fee74 = t550;
    *(uint8_t*)0x7fff001fee73 = t551;
    *(uint8_t*)0x7fff001fee72 = t552;
    *(uint8_t*)0x7fff001fee71 = t553;
    *(uint64_t*)0x7fff001fee70 = v8511;

    // 0x141a79044: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t554;
    *(uint8_t*)0x7fff001fee96 = t555;
    *(uint8_t*)0x7fff001fee95 = t556;
    *(uint8_t*)0x7fff001fee94 = t557;
    *(uint8_t*)0x7fff001fee93 = t558;
    *(uint8_t*)0x7fff001fee92 = t559;
    *(uint8_t*)0x7fff001fee91 = t560;
    *(uint64_t*)0x7fff001fee90 = v8259;

    // 0x141a79048: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t561;
    *(uint8_t*)0x7fff001feece = t562;
    *(uint8_t*)0x7fff001feecd = t563;
    *(uint8_t*)0x7fff001feecc = t564;
    *(uint8_t*)0x7fff001feecb = t565;
    *(uint8_t*)0x7fff001feeca = t566;
    *(uint8_t*)0x7fff001feec9 = t567;
    *(uint64_t*)0x7fff001feec8 = v8369;

    // 0x141a79056: and r12d, r14d
    *(bytes<0>*)<sym> = t568;

    // 0x141a79082: mov qword ptr [r8 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t569;
    *(uint8_t*)0x7fff001feeee = t570;
    *(uint8_t*)0x7fff001feeed = t571;
    *(uint8_t*)0x7fff001feeec = t572;
    *(uint8_t*)0x7fff001feeeb = t573;
    *(uint8_t*)0x7fff001feeea = t574;
    *(uint8_t*)0x7fff001feee9 = t575;
    *(uint64_t*)0x7fff001feee8 = v8599;

    // 0x141a790aa: cmp r11, r13
    *(bytes<0>*)<sym> = 0xffffffee8acb7269;

    // 0x141a790ba: cmp r11, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141a79145: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t576;
    *(uint8_t*)0x7fff001fef2e = t577;
    *(uint8_t*)0x7fff001fef2d = t578;
    *(uint8_t*)0x7fff001fef2c = t579;
    *(uint8_t*)0x7fff001fef2b = t580;
    *(uint8_t*)0x7fff001fef2a = t581;
    *(uint8_t*)0x7fff001fef29 = t582;
    *(uint64_t*)0x7fff001fef28 = v8871;

    // 0x141a79181: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x141a79229: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t583;
    *(uint8_t*)0x7fff001fef36 = t584;
    *(uint8_t*)0x7fff001fef35 = t585;
    *(uint8_t*)0x7fff001fef34 = t586;
    *(uint8_t*)0x7fff001fef33 = t587;
    *(uint8_t*)0x7fff001fef32 = t588;
    *(uint8_t*)0x7fff001fef31 = t589;
    *(uint64_t*)0x7fff001fef30 = v9166;

    // 0x141a79265: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t590;
    *(uint8_t*)0x7fff001fedf6 = t591;
    *(uint8_t*)0x7fff001fedf5 = t592;
    *(uint8_t*)0x7fff001fedf4 = t593;
    *(uint8_t*)0x7fff001fedf3 = t594;
    *(uint8_t*)0x7fff001fedf2 = t595;
    *(uint8_t*)0x7fff001fedf1 = t596;
    *(uint64_t*)0x7fff001fedf0 = v9217;

    // 0x141a792c4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x15;
    *(uint8_t*)0x7fff001fedde = 0x58;
    *(uint8_t*)0x7fff001feddd = 0x25;
    *(uint8_t*)0x7fff001feddc = 0xf9;
    *(uint8_t*)0x7fff001feddb = 0x44;
    *(uint8_t*)0x7fff001fedda = 0x2a;
    *(uint8_t*)0x7fff001fedd9 = 0xfb;
    *(uint64_t*)0x7fff001fedd8 = v9325;

    // 0x141a792f1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9378;

    // 0x141a79306: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t597;
    *(uint8_t*)0x7fff001fedd6 = t598;
    *(uint8_t*)0x7fff001fedd5 = t599;
    *(uint8_t*)0x7fff001fedd4 = t600;
    *(uint8_t*)0x7fff001fedd3 = t601;
    *(uint8_t*)0x7fff001fedd2 = t602;
    *(uint8_t*)0x7fff001fedd1 = t603;
    *(uint64_t*)0x7fff001fedd0 = v9403;

    // 0x141a7931e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t604;
    *(uint8_t*)0x7fff001fee26 = t605;
    *(uint8_t*)0x7fff001fee25 = t606;
    *(uint8_t*)0x7fff001fee24 = t607;
    *(uint8_t*)0x7fff001fee23 = t608;
    *(uint8_t*)0x7fff001fee22 = t609;
    *(uint8_t*)0x7fff001fee21 = t610;
    *(uint64_t*)0x7fff001fee20 = v9436;

    // 0x141a7935f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9512;

    // 0x141a79388: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t611;
    *(uint8_t*)0x7fff001fef46 = t612;
    *(uint8_t*)0x7fff001fef45 = t613;
    *(uint8_t*)0x7fff001fef44 = t614;
    *(uint8_t*)0x7fff001fef43 = t615;
    *(uint8_t*)0x7fff001fef42 = t616;
    *(uint8_t*)0x7fff001fef41 = t617;
    *(uint64_t*)0x7fff001fef40 = v9570;

    // 0x141a79404: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t618;
    *(uint8_t*)0x7fff001fef96 = t619;
    *(uint8_t*)0x7fff001fef95 = t620;
    *(uint8_t*)0x7fff001fef94 = t621;
    *(uint8_t*)0x7fff001fef93 = t622;
    *(uint8_t*)0x7fff001fef92 = t623;
    *(uint8_t*)0x7fff001fef91 = t624;
    *(uint64_t*)0x7fff001fef90 = v9713;

    // 0x141a79457: mov qword ptr [r9 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t625;
    *(uint8_t*)0x7fff001fef9e = t626;
    *(uint8_t*)0x7fff001fef9d = t627;
    *(uint8_t*)0x7fff001fef9c = t628;
    *(uint8_t*)0x7fff001fef9b = t629;
    *(uint8_t*)0x7fff001fef9a = t630;
    *(uint8_t*)0x7fff001fef99 = t631;
    *(uint64_t*)0x7fff001fef98 = v9797;

    // 0x141a794e1: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t632;
    *(uint8_t*)0x7fff001fefb6 = t633;
    *(uint8_t*)0x7fff001fefb5 = t634;
    *(uint8_t*)0x7fff001fefb4 = t635;
    *(uint8_t*)0x7fff001fefb3 = t636;
    *(uint8_t*)0x7fff001fefb2 = t637;
    *(uint8_t*)0x7fff001fefb1 = t638;
    *(uint64_t*)0x7fff001fefb0 = v9998;

    // 0x141a794fd: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v10035;

    // 0x141a7950e: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xfd;
    *(uint8_t*)0x7fff001fefe6 = 0xe3;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x7a;
    *(uint8_t*)0x7fff001fefe3 = 0xe9;
    *(uint8_t*)0x7fff001fefe2 = 0x2c;
    *(uint8_t*)0x7fff001fefe1 = 0xe7;
    *(uint64_t*)0x7fff001fefe0 = v10054;

    // 0x141a7951f: mov qword ptr [r8 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x78;
    *(uint8_t*)0x7fff001fefee = 0xe7;
    *(uint8_t*)0x7fff001fefed = 0xbb;
    *(uint8_t*)0x7fff001fefec = 0x32;
    *(uint8_t*)0x7fff001fefeb = 0xb9;
    *(uint8_t*)0x7fff001fefea = 0xa5;
    *(uint8_t*)0x7fff001fefe9 = 0x2b;
    *(uint64_t*)0x7fff001fefe8 = v10067;

    // 0x141a7953e: mov qword ptr [r8 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t646;
    *(uint8_t*)0x7fff001feff6 = t647;
    *(uint8_t*)0x7fff001feff5 = t648;
    *(uint8_t*)0x7fff001feff4 = t649;
    *(uint8_t*)0x7fff001feff3 = t650;
    *(uint8_t*)0x7fff001feff2 = t651;
    *(uint8_t*)0x7fff001feff1 = t652;
    *(uint64_t*)0x7fff001feff0 = v10090;

    // 0x140434fd4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x140434fd9;

    // 0x140434fe1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x140434fe5;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t653;
    *(uint8_t*)0x13d7551e38d2424a = t653;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t654;
    *(uint8_t*)0x13d7551e38d2424a = t654;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t655;
    *(uint8_t*)0x13d7551e38d2424a = t655;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t656;
    *(uint8_t*)0x13d7551e38d2424a = t656;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t657;
    *(uint8_t*)0x13d7551e38d2424a = t657;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t658;
    *(uint8_t*)0x13d7551e38d2424a = t658;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t659;
    *(uint8_t*)0x13d7551e38d2424a = t659;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t660;
    *(uint8_t*)0x13d7551e38d2424a = t660;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t661;
    *(uint8_t*)0x13d7551e38d2424a = t661;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t662;
    *(uint8_t*)0x13d7551e38d2424a = t662;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t663;
    *(uint8_t*)0x13d7551e38d2424a = t663;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t664;
    *(uint8_t*)0x13d7551e38d2424a = t664;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t665;
    *(uint8_t*)0x13d7551e38d2424a = t665;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t666;
    *(uint8_t*)0x13d7551e38d2424a = t666;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t667;
    *(uint8_t*)0x13d7551e38d2424a = t667;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t668;
    *(uint8_t*)0x13d7551e38d2424a = t668;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t669;
    *(uint8_t*)0x13d7551e38d2424a = t669;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t670;
    *(uint8_t*)0x13d7551e38d2424a = t670;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t671;
    *(uint8_t*)0x13d7551e38d2424a = t671;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t672;
    *(uint8_t*)0x13d7551e38d2424a = t672;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t673;
    *(uint8_t*)0x13d7551e38d2424a = t673;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t674;
    *(uint8_t*)0x13d7551e38d2424a = t674;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t675;
    *(uint8_t*)0x13d7551e38d2424a = t675;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t676;
    *(uint8_t*)0x13d7551e38d2424a = t676;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t677;
    *(uint8_t*)0x13d7551e38d2424a = t677;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t678;
    *(uint8_t*)0x13d7551e38d2424a = t678;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t679;
    *(uint8_t*)0x13d7551e38d2424a = t679;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t680;
    *(uint8_t*)0x13d7551e38d2424a = t680;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t681;
    *(uint8_t*)0x13d7551e38d2424a = t681;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t682;
    *(uint8_t*)0x13d7551e38d2424a = t682;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t683;
    *(uint8_t*)0x13d7551e38d2424a = t683;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t684;
    *(uint8_t*)0x13d7551e38d2424a = t684;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t685;
    *(uint8_t*)0x13d7551e38d2424a = t685;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t686;
    *(uint8_t*)0x13d7551e38d2424a = t686;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t687;
    *(uint8_t*)0x13d7551e38d2424a = t687;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t688;
    *(uint8_t*)0x13d7551e38d2424a = t688;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t689;
    *(uint8_t*)0x13d7551e38d2424a = t689;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t690;
    *(uint8_t*)0x13d7551e38d2424a = t690;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t691;
    *(uint8_t*)0x13d7551e38d2424a = t691;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t692;
    *(uint8_t*)0x13d7551e38d2424a = t692;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t693;
    *(uint8_t*)0x13d7551e38d2424a = t693;
```
