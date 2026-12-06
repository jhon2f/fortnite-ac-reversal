# Devirtualized pseudocode — chain driver_140396510

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140396510` |
| seed | `0xf65f5ef69f5bb16f` |
| insns_emulated | `3532` |
| expected_insns | `1098` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb3383b35d03df423` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1020 |
| raw mem_writes | 6052 |
| stmts after lifting | 2412 |
| constant-only writes before fold | 1328 |
| constant-only writes after fold  | 1328 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 698 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xb3383b35d03de19b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb3383b35d03df425
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v2953)
    t3 = concat(extract<63:8>(v2954), 0x1)
    t4 = (v4862 ^ v4858)
    t5 = (v4864 * v4858)
    t6 = (v4875 >> 0x3c)
    t7 = (v4884 >> 0x20)
    t8 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
    t9 = (v4893 ^ v4871)
   t10 = (v4909 ^ v4907)
   t11 = (v4911 * v4907)
   t12 = (v4922 >> 0x3c)
   t13 = (v4931 >> 0x20)
   t14 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t15 = (v4900 * v4858)
   t16 = (v4940 ^ v4918)
   t17 = (v4951 * v4907)
   t18 = (v4958 ^ v4947)
   t19 = (v4971 ^ v4969)
   t20 = (v4973 * v4969)
   t21 = (v4984 >> 0x3c)
   t22 = (v4993 >> 0x20)
   t23 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t24 = (v5009 + v4962)
   t25 = (v5002 ^ v4980)
   t26 = (v5019 * v4969)
   t27 = (v5026 ^ v4947)
   t28 = (v5037 ^ v5030)
   t29 = (v5048 ^ v5046)
   t30 = (v5050 * v5046)
   t31 = (v5061 >> 0x3c)
   t32 = (v5070 >> 0x20)
   t33 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t34 = (v5079 ^ v5057)
   t35 = (v5086 * v5046)
   t36 = (v5093 ^ v4947)
   t37 = (v5104 ^ v5097)
   t38 = (v5106 | v5039)
   t39 = concat(0x0, ((v5125 == 1) ? 0x1 : 0x0))
   t40 = (v5131 ^ v5129)
   t41 = (v5133 * v5129)
   t42 = (v5144 >> 0x3c)
   t43 = (v5153 >> 0x20)
   t44 = (v5155 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
   t45 = (v5162 ^ v5140)
   t46 = (v5169 * v5129)
   t47 = (v5176 ^ v4947)
   t48 = concat(0x0, ((v5202 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5212)
   t50 = (v5213 * v5011)
   t51 = (v5474 - v5260)
   t52 = (v5484 + v5260)
   t53 = (v5676 - v5683)
   t54 = (v5699 + v5691)
   t55 = (v5941 - v5753)
   t56 = (v6157 - v5753)
   t57 = (v6159 - v5964)
   t58 = (v6175 + v6167)
   t59 = (v6189 ^ v6185)
   t60 = (v6191 * v6185)
   t61 = (v6202 >> 0x3c)
   t62 = (v6211 >> 0x20)
   t63 = (v6213 >> (zext<64>(extract<7:0>(v6204)) & 0x3f))
   t64 = (v6229 ^ v6227)
   t65 = (v6231 * v6227)
   t66 = (v6242 >> 0x3c)
   t67 = (v6251 >> 0x20)
   t68 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
   t69 = (v6220 ^ v6198)
   t70 = (v6267 * v6185)
   t71 = (v6260 ^ v6238)
   t72 = (v6278 * v6227)
   t73 = (v6274 ^ v6285)
   t74 = (v6296 ^ v6289)
   t75 = (v6307 ^ v6305)
   t76 = (v6309 * v6305)
   t77 = (v6320 >> 0x3c)
   t78 = (v6329 >> 0x20)
   t79 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
   t80 = (v6338 ^ v6316)
   t81 = (v6345 * v6305)
   t82 = (v6352 ^ v6285)
   t83 = (v6363 ^ v6356)
   t84 = (v6387 + v5753)
   t85 = (v6397 - v6389)
   t86 = (v6365 | v6298)
   t87 = concat(extract<63:8>(v6298), ((v6429 == 1) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v6298), (((v6429 == 1) ? 0x1 : 0x0) & 0x1))
   t89 = (v6442 ^ v6440)
   t90 = (v6444 * v6440)
   t91 = (v6455 >> 0x3c)
   t92 = (v6464 >> 0x20)
   t93 = (v6466 >> (zext<64>(extract<7:0>(v6457)) & 0x3f))
   t94 = (v6473 ^ v6451)
   t95 = (v6480 * v6440)
   t96 = (v6487 ^ v6285)
   t97 = concat(0x0, ((v6513 == 1) ? 0x1 : 0x0))
   t98 = (v6536 ^ v6534)
   t99 = (v6538 * v6534)
  t100 = (v6549 >> 0x3c)
  t101 = (v6558 >> 0x20)
  t102 = (v6560 >> (zext<64>(extract<7:0>(v6551)) & 0x3f))
  t103 = zext<?>(v6575)
  t104 = zext<?>(v6578)
  t105 = (v6567 ^ v6545)
  t106 = (v6588 * v6534)
  t107 = (v6595 ^ v6285)
  t108 = (v6617 - v5753)
  t109 = (v6619 - v5964)
  t110 = (v6635 - v6420)
  t111 = (v6651 + v6643)
  t112 = (v6389 + v2805)
  t113 = (v6661 + v6420)
  t114 = (v6677 + v6669)
  t115 = (v6653 * v6586)
  t116 = (v6687 + v6730)
  t117 = (v6712 - v6753)
  t118 = (v6772 + v6753)
  t119 = (v6806 - v6813)
  t120 = (v6833 - v6813)
  t121 = (v6835 - v6829)
  t122 = (v6829 + v6813)
  t123 = (v6586 | v6407)
  t124 = (v6843 * v6859)
  t125 = (v6851 + v6866)
  t126 = (v6889 & v6753)
  t127 = (v6891 + v6891)
  t128 = (v6753 + v6906)
  t129 = (v6908 - v6898)
  t130 = (v6910 & v6920)
  t131 = (v6929 >> 0x29)
  t132 = (v6938 >> 0x28)
  t133 = zext<?>(v6947)
  t134 = zext<?>(v6963)
  t135 = (v6912 & v6920)
  t136 = zext<?>(v6987)
  t137 = zext<?>(v7013)
  t138 = (v7014 << 0x29)
  t139 = (v7022 | v6972)
  t140 = (v7036 - v7038)
  t141 = (v7063 - v7038)
  t142 = (v7065 - v7059)
  t143 = (v7081 + v7059)
  t144 = (v7085 + v7038)
  t145 = -(v7085)
  t146 = (v7095 * v6859)
  t147 = (v7103 + v7093)
  t148 = (v7130 - v7137)
  t149 = (v7147 + v7139)
  t150 = (v7157 | v7137)
  t151 = (v6708 + v7137)
  t152 = (v7166 - v7159)
  t153 = (v7168 & v7182)
  t154 = (v7200 >> 0x22)
  t155 = zext<?>(v7220)
  t156 = zext<?>(v7236)
  t157 = (v7170 & v7182)
  t158 = zext<?>(v7260)
  t159 = (v7261 << 0x22)
  t160 = (v7269 | v7245)
  t161 = (v7283 - v7137)
  t162 = (v7285 - v7178)
  t163 = (v7301 + v7178)
  t164 = (v7137 + v7305)
  t165 = -(v7305)
  t166 = (v7321 * v7107)
  t167 = (v7329 + v7313)
  t168 = (v7343 >> 0x7)
  t169 = (v7352 & v7345)
  t170 = zext<?>(v7361)
  t171 = zext<?>(v7364)
  t172 = zext<?>(v7372)
  t173 = (v7373 | v7354)
  t174 = (v7387 << 0x28)
  t175 = zext<?>(v7396)
  t176 = (v7397 << 0x21)
  t177 = (v7404 | v7389)
  t178 = (v7418 & v7411)
  t179 = (v7427 + v7411)
  t180 = (v7411 & v7427)
  t181 = (v7429 - v7438)
  t182 = (v7440 & v7450)
  t183 = (v7459 >> 0x29)
  t184 = (v7380 >> 0x1)
  t185 = zext<?>(v7475)
  t186 = zext<?>(v7478)
  t187 = zext<?>(v7494)
  t188 = (v7442 & v7450)
  t189 = zext<?>(v7518)
  t190 = (v7519 << 0x29)
  t191 = (v7527 | v7503)
  t192 = (v7550 | v6859)
  t193 = concat(extract<63:8>(v7420), 0xbe)
  t194 = concat(extract<63:8>(v7427), 0x0)
  t195 = concat(extract<63:8>(v7479), 0x1)
  t196 = concat(extract<63:8>(v7479), 0x0)
  t197 = (v7604 - v7534)
  t198 = (v7606 * v7597)
  t199 = (v7614 + v7534)
  t200 = (v7691 - v7729)
  t201 = (v7731 + v7722)
  t202 = (v7276 - v7729)
  t203 = (v7753 - v7749)
  t204 = (v7769 + v7749)
  t205 = (v7729 + v7773)
  t206 = -(v7773)
  t207 = (v7789 * v7797)
  t208 = (v7799 + v7781)
  t209 = (v7867 * v7797)
  t210 = (v7921 - v7905)
  t211 = (v7923 - v7917)
  t212 = (v7939 * v7552)
  t213 = (v7947 + v7931)
  t214 = (v7959 - v7029)
  t215 = (v7961 * v7597)
  t216 = (v7969 + v7029)
  t217 = (v7985 - v7983)
  t218 = (v7987 * v7597)
  t219 = (v7995 + v7983)
  t220 = (v8020 - v8018)
  t221 = concat(extract<63:8>(v7029), 0xbe)
  t222 = concat(extract<63:8>(v8007), 0x1)
  t223 = (v8195 * v8022)
  t224 = (v8202 + v8018)
  t225 = (v8227 - v8225)
  t226 = (v8237 + v8229)
  t227 = (v8239 * v8267)
  t228 = (v8259 + v8269)
  t229 = (v8396 * v8267)
  t230 = (v8440 + v8404)
  t231 = (v8456 + v8448)
  t232 = (v8458 + v6734)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v2403)
  t297 = extract<55:48>(v2403)
  t298 = extract<47:40>(v2403)
  t299 = extract<39:32>(v2403)
  t300 = extract<31:24>(v2403)
  t301 = extract<23:16>(v2403)
  t302 = extract<15:8>(v2403)
  t303 = extract<63:56>(v2059)
  t304 = extract<55:48>(v2059)
  t305 = extract<47:40>(v2059)
  t306 = extract<39:32>(v2059)
  t307 = extract<31:24>(v2059)
  t308 = extract<23:16>(v2059)
  t309 = extract<15:8>(v2059)
  t310 = extract<63:56>(v2049)
  t311 = extract<55:48>(v2049)
  t312 = extract<47:40>(v2049)
  t313 = extract<39:32>(v2049)
  t314 = extract<31:24>(v2049)
  t315 = extract<23:16>(v2049)
  t316 = extract<15:8>(v2049)
  t317 = extract<63:56>(v2818)
  t318 = extract<55:48>(v2818)
  t319 = extract<47:40>(v2818)
  t320 = extract<39:32>(v2818)
  t321 = extract<31:24>(v2818)
  t322 = extract<23:16>(v2818)
  t323 = extract<15:8>(v2818)
  t324 = extract<31:0>(v2917)
  t325 = extract<63:56>(v2987)
  t326 = extract<55:48>(v2987)
  t327 = extract<47:40>(v2987)
  t328 = extract<39:32>(v2987)
  t329 = extract<31:24>(v2987)
  t330 = extract<23:16>(v2987)
  t331 = extract<15:8>(v2987)
  t332 = extract<63:56>(v3000)
  t333 = extract<55:48>(v3000)
  t334 = extract<47:40>(v3000)
  t335 = extract<39:32>(v3000)
  t336 = extract<31:24>(v3000)
  t337 = extract<23:16>(v3000)
  t338 = extract<15:8>(v3000)
  t339 = extract<63:56>(v3013)
  t340 = extract<55:48>(v3013)
  t341 = extract<47:40>(v3013)
  t342 = extract<39:32>(v3013)
  t343 = extract<31:24>(v3013)
  t344 = extract<23:16>(v3013)
  t345 = extract<15:8>(v3013)
  t346 = extract<63:56>(v3028)
  t347 = extract<55:48>(v3028)
  t348 = extract<47:40>(v3028)
  t349 = extract<39:32>(v3028)
  t350 = extract<31:24>(v3028)
  t351 = extract<23:16>(v3028)
  t352 = extract<15:8>(v3028)
  t353 = extract<63:56>(v3054)
  t354 = extract<55:48>(v3054)
  t355 = extract<47:40>(v3054)
  t356 = extract<39:32>(v3054)
  t357 = extract<31:24>(v3054)
  t358 = extract<23:16>(v3054)
  t359 = extract<15:8>(v3054)
  t360 = extract<63:56>(v3067)
  t361 = extract<55:48>(v3067)
  t362 = extract<47:40>(v3067)
  t363 = extract<39:32>(v3067)
  t364 = extract<31:24>(v3067)
  t365 = extract<23:16>(v3067)
  t366 = extract<15:8>(v3067)
  t367 = extract<63:56>(v3080)
  t368 = extract<55:48>(v3080)
  t369 = extract<47:40>(v3080)
  t370 = extract<39:32>(v3080)
  t371 = extract<31:24>(v3080)
  t372 = extract<23:16>(v3080)
  t373 = extract<15:8>(v3080)
  t374 = extract<63:56>(v3093)
  t375 = extract<55:48>(v3093)
  t376 = extract<47:40>(v3093)
  t377 = extract<39:32>(v3093)
  t378 = extract<31:24>(v3093)
  t379 = extract<23:16>(v3093)
  t380 = extract<15:8>(v3093)
  t381 = extract<63:56>(v4368)
  t382 = extract<55:48>(v4368)
  t383 = extract<47:40>(v4368)
  t384 = extract<39:32>(v4368)
  t385 = extract<31:24>(v4368)
  t386 = extract<23:16>(v4368)
  t387 = extract<15:8>(v4368)
  t388 = (v5180 - v5187)
  t389 = (extract<31:0>(v5210) & extract<31:0>(v5127))
  t390 = (v6491 - v6498)
  t391 = (((v6429 == 1) ? 0x1 : 0x0) & 0x1)
  t392 = zext<?>(v6574)
  t393 = (extract<31:0>(v6532) & v6575)
  t394 = extract<63:56>(v6599)
  t395 = extract<55:48>(v6599)
  t396 = extract<47:40>(v6599)
  t397 = extract<39:32>(v6599)
  t398 = extract<31:24>(v6599)
  t399 = extract<23:16>(v6599)
  t400 = extract<15:8>(v6599)
  t401 = extract<63:56>(v6586)
  t402 = extract<55:48>(v6586)
  t403 = extract<47:40>(v6586)
  t404 = extract<39:32>(v6586)
  t405 = extract<31:24>(v6578)
  t406 = extract<23:16>(v6578)
  t407 = extract<15:8>(v6578)
  t408 = extract<63:56>(v6734)
  t409 = extract<55:48>(v6734)
  t410 = extract<47:40>(v6734)
  t411 = extract<39:32>(v6734)
  t412 = extract<31:24>(v6734)
  t413 = extract<23:16>(v6734)
  t414 = extract<15:8>(v6734)
  t415 = extract<63:56>(v6870)
  t416 = extract<55:48>(v6870)
  t417 = extract<47:40>(v6870)
  t418 = extract<39:32>(v6870)
  t419 = extract<31:24>(v6870)
  t420 = extract<23:16>(v6870)
  t421 = extract<15:8>(v6870)
  t422 = (extract<31:0>(v6940) & 0x2370f3)
  t423 = (v6922 - v6906)
  t424 = (extract<31:0>(v6931) + zext<?>(v6957))
  t425 = (v6922 - v6972)
  t426 = (v6963 - (v6947 + zext<?>(v6981)))
  t427 = (v6987 + 0x11b879)
  t428 = extract<63:56>(v6859)
  t429 = extract<55:48>(v6859)
  t430 = extract<47:40>(v6859)
  t431 = extract<39:32>(v6859)
  t432 = extract<31:24>(v6859)
  t433 = extract<23:16>(v6859)
  t434 = extract<15:8>(v6859)
  t435 = (0x21d76c55 | extract<31:0>(v7202))
  t436 = (v7193 - v7186)
  t437 = ((0x21d76c55 + extract<31:0>(v7202)) + zext<?>(v7230))
  t438 = (v7193 - v7245)
  t439 = (v7236 - (v7220 + zext<?>(v7254)))
  t440 = extract<31:0>(v7341)
  t441 = (v7361 & 0xfff80)
  t442 = (v7364 >> 0x7)
  t443 = (extract<31:0>(v7341) & 0x7f)
  t444 = extract<31:0>(v7461)
  t445 = (v7475 & extract<31:0>(v7468))
  t446 = (v7452 - v7420)
  t447 = ((extract<31:0>(v7461) + extract<31:0>(v7468)) + zext<?>(v7488))
  t448 = (v7452 - v7503)
  t449 = (v7494 - (v7478 + zext<?>(v7512)))
  t450 = extract<63:56>(v7618)
  t451 = extract<55:48>(v7618)
  t452 = extract<47:40>(v7618)
  t453 = extract<39:32>(v7618)
  t454 = extract<31:24>(v7618)
  t455 = extract<23:16>(v7618)
  t456 = extract<15:8>(v7618)
  t457 = extract<63:56>(v8050)
  t458 = extract<55:48>(v8050)
  t459 = extract<47:40>(v8050)
  t460 = extract<39:32>(v8050)
  t461 = extract<31:24>(v8050)
  t462 = extract<23:16>(v8050)
  t463 = extract<15:8>(v8050)
  t464 = extract<63:56>(v8063)
  t465 = extract<55:48>(v8063)
  t466 = extract<47:40>(v8063)
  t467 = extract<39:32>(v8063)
  t468 = extract<31:24>(v8063)
  t469 = extract<23:16>(v8063)
  t470 = extract<15:8>(v8063)
  t471 = extract<63:56>(v7120)
  t472 = extract<55:48>(v7120)
  t473 = extract<47:40>(v7120)
  t474 = extract<39:32>(v7120)
  t475 = extract<31:24>(v7120)
  t476 = extract<23:16>(v7120)
  t477 = extract<15:8>(v7120)
  t478 = extract<63:56>(v7333)
  t479 = extract<55:48>(v7333)
  t480 = extract<47:40>(v7333)
  t481 = extract<39:32>(v7333)
  t482 = extract<31:24>(v7333)
  t483 = extract<23:16>(v7333)
  t484 = extract<15:8>(v7333)
  t485 = extract<63:56>(v8098)
  t486 = extract<55:48>(v8098)
  t487 = extract<47:40>(v8098)
  t488 = extract<39:32>(v8098)
  t489 = extract<31:24>(v8098)
  t490 = extract<23:16>(v8098)
  t491 = extract<15:8>(v8098)
  t492 = extract<63:56>(v7803)
  t493 = extract<55:48>(v7803)
  t494 = extract<47:40>(v7803)
  t495 = extract<39:32>(v7803)
  t496 = extract<31:24>(v7803)
  t497 = extract<23:16>(v7803)
  t498 = extract<15:8>(v7803)
  t499 = extract<63:56>(v7897)
  t500 = extract<55:48>(v7897)
  t501 = extract<47:40>(v7897)
  t502 = extract<39:32>(v7897)
  t503 = extract<31:24>(v7897)
  t504 = extract<23:16>(v7897)
  t505 = extract<15:8>(v7897)
  t506 = extract<63:56>(v7951)
  t507 = extract<55:48>(v7951)
  t508 = extract<47:40>(v7951)
  t509 = extract<39:32>(v7951)
  t510 = extract<31:24>(v7951)
  t511 = extract<23:16>(v7951)
  t512 = extract<15:8>(v7951)
  t513 = extract<63:56>(v7981)
  t514 = extract<55:48>(v7981)
  t515 = extract<47:40>(v7981)
  t516 = extract<39:32>(v7981)
  t517 = extract<31:24>(v7981)
  t518 = extract<23:16>(v7981)
  t519 = extract<15:8>(v7981)
  t520 = extract<63:56>(v8007)
  t521 = extract<55:48>(v8007)
  t522 = extract<47:40>(v8007)
  t523 = extract<39:32>(v8007)
  t524 = extract<31:24>(v8007)
  t525 = extract<23:16>(v8007)
  t526 = extract<15:8>(v8007)
  t527 = extract<63:56>(v8206)
  t528 = extract<55:48>(v8206)
  t529 = extract<47:40>(v8206)
  t530 = extract<39:32>(v8206)
  t531 = extract<31:24>(v8206)
  t532 = extract<23:16>(v8206)
  t533 = extract<15:8>(v8206)
  t534 = extract<63:56>(v8273)
  t535 = extract<55:48>(v8273)
  t536 = extract<47:40>(v8273)
  t537 = extract<39:32>(v8273)
  t538 = extract<31:24>(v8273)
  t539 = extract<23:16>(v8273)
  t540 = extract<15:8>(v8273)
  t541 = extract<7:0>(v8534)
  t542 = (0x2 * extract<7:0>(v8534))
  t543 = (0x3 * extract<7:0>(v8534))
  t544 = (0x4 * extract<7:0>(v8534))
  t545 = (0x5 * extract<7:0>(v8534))
  t546 = (0x6 * extract<7:0>(v8534))
  t547 = (0x7 * extract<7:0>(v8534))
  t548 = (0x8 * extract<7:0>(v8534))
  t549 = (0x9 * extract<7:0>(v8534))
  t550 = (0xa * extract<7:0>(v8534))
  t551 = (0xb * extract<7:0>(v8534))
  t552 = (0xc * extract<7:0>(v8534))
  t553 = (0xd * extract<7:0>(v8534))
  t554 = (0xe * extract<7:0>(v8534))
  t555 = (0xf * extract<7:0>(v8534))
  t556 = (0x10 * extract<7:0>(v8534))
  t557 = (0x11 * extract<7:0>(v8534))
  t558 = (0x12 * extract<7:0>(v8534))
  t559 = (0x13 * extract<7:0>(v8534))
  t560 = (0x14 * extract<7:0>(v8534))
  t561 = (0x15 * extract<7:0>(v8534))
  t562 = (0x16 * extract<7:0>(v8534))
  t563 = (0x17 * extract<7:0>(v8534))
  t564 = (0x18 * extract<7:0>(v8534))
  t565 = (0x19 * extract<7:0>(v8534))
  t566 = (0x1a * extract<7:0>(v8534))
  t567 = (0x1b * extract<7:0>(v8534))
  t568 = (0x1c * extract<7:0>(v8534))
  t569 = (0x1d * extract<7:0>(v8534))
  t570 = (0x1e * extract<7:0>(v8534))
  t571 = (0x1f * extract<7:0>(v8534))
  t572 = (0x20 * extract<7:0>(v8534))
  t573 = (0x21 * extract<7:0>(v8534))
  t574 = (0x22 * extract<7:0>(v8534))
  t575 = (0x23 * extract<7:0>(v8534))
  t576 = (0x24 * extract<7:0>(v8534))
  t577 = (0x25 * extract<7:0>(v8534))
  t578 = (0x26 * extract<7:0>(v8534))
  t579 = (0x27 * extract<7:0>(v8534))
  t580 = (0x28 * extract<7:0>(v8534))
  t581 = (0x29 * extract<7:0>(v8534))
  t582 = (0x2a * extract<7:0>(v8534))
  t583 = (0x2b * extract<7:0>(v8534))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141697c22: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ccb8dd: mov rbp, rsp
    rbp = v2783;

    // 0x141ccb8e7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ccb8f2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ccb8fe: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141ccb938: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141ccb964: setb bl
    rbx = t1;

    // 0x141ccb974: mov rax, rdx
    rax = v2925;

    // 0x141ccb987: mov eax, ebx
    rax = t2;

    // 0x141ccb989: or al, r13b
    rax = t3;

    // 0x141ccb990: imul rsi, r11
    rsi = v2945;

    // 0x141ccb997: mov rbx, rdi
    rbx = v2875;

    // 0x141ccb99d: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141ccb9a9: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141ccb9b5: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141ccb9c1: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141ccb9c9: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141ccb9d8: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141ccb9e7: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141ccb9f6: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141ccba05: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x141ccba14: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141ccba23: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x141ccba4d: mov rsi, rdx
    rsi = v2925;

    // 0x141ccba60: imul rdi, r11
    rdi = v3153;

    // 0x141ccba85: mov rsi, rdx
    rsi = v2925;

    // 0x141ccba98: imul rdi, r11
    rdi = v3215;

    // 0x141ccbabd: mov rsi, rdx
    rsi = v2925;

    // 0x141ccbad0: imul rdi, r11
    rdi = v3277;

    // 0x141ccbae7: mov rsi, rdx
    rsi = v2925;

    // 0x141ccbafa: imul rdi, r11
    rdi = v3326;

    // 0x141ccbb78: mov rdx, r10
    rdx = v3471;

    // 0x141ccbb8e: imul rax, r11
    rax = v3384;

    // 0x141ccbb96: imul rsi, r11
    rsi = v3493;

    // 0x141ccbbb8: mov rax, r15
    rax = v3026;

    // 0x141ccbbbe: mov r8, r10
    r8 = v3471;

    // 0x141ccbbd1: mov r11, qword ptr [rbp - 0x18]
    r11 = v2894;

    // 0x141ccbbd5: imul rsi, r11
    rsi = v3589;

    // 0x141ccbbf9: mov r15, r13
    r15 = v2873;

    // 0x141ccbbfc: imul rdi, r13
    rdi = v3630;

    // 0x141ccbc52: mov r13, r11
    r13 = v3597;

    // 0x141ccbc55: imul rdx, r11
    rdx = v3703;

    // 0x141ccbc69: imul r11, r15
    r11 = v3744;

    // 0x141ccbc90: imul rdx, r13
    rdx = v3791;

    // 0x141ccbcc4: mov r14, r8
    r14 = v3577;

    // 0x141ccbcd1: imul rsi, r15
    rsi = v3830;

    // 0x141ccbcef: mov rdx, rax
    rdx = v3917;

    // 0x141ccbd27: mov rsi, rcx
    rsi = v3977;

    // 0x141ccbd2f: mov r9, qword ptr [rbp - 0x98]
    r9 = v3041;

    // 0x141ccbd36: mov r8, r9
    r8 = v3989;

    // 0x141ccbd43: mov rax, rdi
    rax = v3644;

    // 0x141ccbd5c: imul rax, r10
    rax = v4037;

    // 0x141ccbd75: imul r11, r10
    r11 = v4092;

    // 0x141ccbd80: imul rdx, r10
    rdx = v3925;

    // 0x141ccbd8b: imul rsi, r15
    rsi = v3985;

    // 0x141ccbd9a: mov rax, r10
    rax = v4145;

    // 0x141ccbdac: add rax, rcx
    rax = v4158;

    // 0x141ccbdb6: mov rcx, rdi
    rcx = v4181;

    // 0x141ccbdbd: add rcx, rax
    rcx = v4173;

    // 0x141ccbe06: mov rsi, rcx
    rsi = v4194;

    // 0x141ccbe31: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3067;

    // 0x141ccbe38: mov r12, qword ptr [rbp - 0x28]
    r12 = v3346;

    // 0x141ccbe48: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3413;

    // 0x141ccbe4f: mov rax, qword ptr [rbp - 0x90]
    rax = v3443;

    // 0x141ccbe56: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3501;

    // 0x141ccbe81: mov r12, qword ptr [rbp - 0x98]
    r12 = v3041;

    // 0x141ccbe88: mov rdx, r12
    rdx = v4483;

    // 0x141ccbead: mov rdx, r14
    rdx = v4222;

    // 0x141ccbeb6: mov rax, qword ptr [rbp - 0x58]
    rax = v4204;

    // 0x141ccbed2: mov r8, qword ptr [rbp - 0x38]
    r8 = v3539;

    // 0x141ccbf3f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3940;

    // 0x141ccbf51: mov rdx, rcx
    rdx = v4797;

    // 0x141ccbf6e: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4817;

    // 0x141ccbf84: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3000;

    // 0x141ccbf8b: mov rsi, rbx
    rsi = v4860;

    // 0x141ccbf8e: xor rsi, rdx
    rsi = t4;

    // 0x141ccbf91: imul rsi, rdx
    rsi = t5;

    // 0x141ccbf95: mov rcx, rsi
    rcx = v4871;

    // 0x141ccbf98: shr rcx, 0x3c
    rcx = t6;

    // 0x141ccbf9c: mov rax, rsi
    rax = v4871;

    // 0x141ccbf9f: shr rax, 0x20
    rax = t7;

    // 0x141ccbfa3: shr rax, cl
    rax = t8;

    // 0x141ccbfa6: xor rax, rsi
    rax = t9;

    // 0x141ccbfb3: mov r8, rbx
    r8 = v4860;

    // 0x141ccbfb6: xor r8, rdi
    r8 = t10;

    // 0x141ccbfb9: imul r8, rdi
    r8 = t11;

    // 0x141ccbfbd: mov rcx, r8
    rcx = v4918;

    // 0x141ccbfc0: shr rcx, 0x3c
    rcx = t12;

    // 0x141ccbfc4: mov rsi, r8
    rsi = v4918;

    // 0x141ccbfc7: shr rsi, 0x20
    rsi = t13;

    // 0x141ccbfcb: shr rsi, cl
    rsi = t14;

    // 0x141ccbfce: imul rax, rdx
    rax = t15;

    // 0x141ccbfd2: xor rsi, r8
    rsi = t16;

    // 0x141ccbfd5: imul rsi, rdi
    rsi = t17;

    // 0x141ccbfd9: xor rsi, rax
    rsi = t18;

    // 0x141ccbfe6: mov r8, rbx
    r8 = v4860;

    // 0x141ccbfe9: xor r8, rdi
    r8 = t19;

    // 0x141ccbfec: imul r8, rdi
    r8 = t20;

    // 0x141ccbff0: mov rcx, r8
    rcx = v4980;

    // 0x141ccbff3: shr rcx, 0x3c
    rcx = t21;

    // 0x141ccbff7: mov r9, r8
    r9 = v4980;

    // 0x141ccbffa: shr r9, 0x20
    r9 = t22;

    // 0x141ccbffe: shr r9, cl
    r9 = t23;

    // 0x141ccc00b: add rdx, rsi
    rdx = t24;

    // 0x141ccc00e: xor r9, r8
    r9 = t25;

    // 0x141ccc011: imul r9, rdi
    r9 = t26;

    // 0x141ccc015: xor r9, rax
    r9 = t27;

    // 0x141ccc022: xor rdi, r9
    rdi = t28;

    // 0x141ccc02f: mov r8, rbx
    r8 = v4860;

    // 0x141ccc032: xor r8, rsi
    r8 = t29;

    // 0x141ccc035: imul r8, rsi
    r8 = t30;

    // 0x141ccc039: mov rcx, r8
    rcx = v5057;

    // 0x141ccc03c: shr rcx, 0x3c
    rcx = t31;

    // 0x141ccc040: mov r9, r8
    r9 = v5057;

    // 0x141ccc043: shr r9, 0x20
    r9 = t32;

    // 0x141ccc047: shr r9, cl
    r9 = t33;

    // 0x141ccc04a: xor r9, r8
    r9 = t34;

    // 0x141ccc04d: imul r9, rsi
    r9 = t35;

    // 0x141ccc051: xor r9, rax
    r9 = t36;

    // 0x141ccc05e: xor rcx, r9
    rcx = t37;

    // 0x141ccc063: or rcx, rdi
    rcx = t38;

    // 0x141ccc066: sete sil
    rsi = t39;

    // 0x141ccc074: mov r8, rbx
    r8 = v4860;

    // 0x141ccc077: xor r8, rdi
    r8 = t40;

    // 0x141ccc07a: imul r8, rdi
    r8 = t41;

    // 0x141ccc07e: mov rcx, r8
    rcx = v5140;

    // 0x141ccc081: shr rcx, 0x3c
    rcx = t42;

    // 0x141ccc085: mov r9, r8
    r9 = v5140;

    // 0x141ccc088: shr r9, 0x20
    r9 = t43;

    // 0x141ccc08c: shr r9, cl
    r9 = t44;

    // 0x141ccc08f: xor r9, r8
    r9 = t45;

    // 0x141ccc092: imul r9, rdi
    r9 = t46;

    // 0x141ccc096: xor r9, rax
    r9 = t47;

    // 0x141ccc0a8: mov rax, qword ptr [rbp - 0x48]
    rax = v4018;

    // 0x141ccc0ac: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4056;

    // 0x141ccc0b0: mov r9, qword ptr [rcx + rax]
    r9 = v4399;

    // 0x141ccc0b4: sete dil
    rdi = t48;

    // 0x141ccc0b8: and edi, esi
    rdi = t49;

    // 0x141ccc0c4: mov r8, r9
    r8 = v5208;

    // 0x141ccc0ce: mov rcx, r8
    rcx = v5231;

    // 0x141ccc0d5: mov rsi, r8
    rsi = v5231;

    // 0x141ccc0df: imul rdi, rdx
    rdi = t50;

    // 0x141ccc0f4: mov r8, r9
    r8 = v5208;

    // 0x141ccc0f7: mov r10, r9
    r10 = v5208;

    // 0x141ccc101: mov rcx, r8
    rcx = v5288;

    // 0x141ccc108: mov rax, r8
    rax = v5288;

    // 0x141ccc129: mov r9, rcx
    r9 = v5337;

    // 0x141ccc13a: mov rsi, r10
    rsi = v5279;

    // 0x141ccc144: mov rcx, rsi
    rcx = v5368;

    // 0x141ccc14b: mov r8, rsi
    r8 = v5368;

    // 0x141ccc16c: mov r8, rcx
    r8 = v5417;

    // 0x141ccc173: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2831;

    // 0x141ccc186: mov r11, qword ptr [rbp - 0x18]
    r11 = v2894;

    // 0x141ccc19b: sub rsi, rdi
    rsi = t51;

    // 0x141ccc19e: imul rsi, rdx
    rsi = v5476;

    // 0x141ccc1a2: mov rcx, r9
    rcx = v5344;

    // 0x141ccc1b5: mov r9, r10
    r9 = v5279;

    // 0x141ccc1b8: mov r14, r10
    r14 = v5279;

    // 0x141ccc1c9: mov rcx, r9
    rcx = v5523;

    // 0x141ccc1d0: mov r10, r9
    r10 = v5523;

    // 0x141ccc1e1: mov rcx, r11
    rcx = v5454;

    // 0x141ccc207: mov r10, rdx
    r10 = v5605;

    // 0x141ccc218: mov r8, r14
    r8 = v5503;

    // 0x141ccc222: mov rcx, r8
    rcx = v5636;

    // 0x141ccc229: mov r9, r8
    r9 = v5636;

    // 0x141ccc23d: add rsi, rdi
    rsi = t52;

    // 0x141ccc240: sub r9, rsi
    r9 = t53;

    // 0x141ccc24d: add r15, r9
    r15 = t54;

    // 0x141ccc25e: mov r8, r12
    r8 = v4483;

    // 0x141ccc261: xor r8, rax
    r8 = v5713;

    // 0x141ccc268: mov rcx, r8
    rcx = v5724;

    // 0x141ccc26f: mov rdi, r8
    rdi = v5724;

    // 0x141ccc279: add r15, rsi
    r15 = v5683;

    // 0x141ccc28d: mov r8, r12
    r8 = v4483;

    // 0x141ccc290: xor r8, rsi
    r8 = v5772;

    // 0x141ccc297: mov rcx, r8
    rcx = v5783;

    // 0x141ccc29e: mov rax, r8
    rax = v5783;

    // 0x141ccc2bf: mov r9, rcx
    r9 = v5832;

    // 0x141ccc2d0: mov rdi, r12
    rdi = v4483;

    // 0x141ccc2d3: xor rdi, rsi
    rdi = v5852;

    // 0x141ccc2da: mov rcx, rdi
    rcx = v5863;

    // 0x141ccc2e1: mov r8, rdi
    r8 = v5863;

    // 0x141ccc309: mov r8, qword ptr [rbp - 0x30]
    r8 = v3638;

    // 0x141ccc31a: sub rdi, r15
    rdi = t55;

    // 0x141ccc324: imul rdi, rcx
    rdi = v5943;

    // 0x141ccc328: mov rcx, r9
    rcx = v5839;

    // 0x141ccc33f: mov r9, r12
    r9 = v4483;

    // 0x141ccc342: xor r9, r8
    r9 = v5986;

    // 0x141ccc349: mov rcx, r9
    rcx = v5997;

    // 0x141ccc350: mov r10, r9
    r10 = v5997;

    // 0x141ccc394: mov r8, r12
    r8 = v4483;

    // 0x141ccc397: xor r8, rsi
    r8 = v6088;

    // 0x141ccc39e: mov rcx, r8
    rcx = v6099;

    // 0x141ccc3a5: mov r9, r8
    r9 = v6099;

    // 0x141ccc3c0: mov rax, r9
    rax = v6139;

    // 0x141ccc3c3: sub rax, r15
    rax = t56;

    // 0x141ccc3c6: sub rax, rdi
    rax = t57;

    // 0x141ccc3d3: add r8, rax
    r8 = t58;

    // 0x141ccc3e0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3080;

    // 0x141ccc3e7: mov r10, rdx
    r10 = v6187;

    // 0x141ccc3ea: xor r10, r9
    r10 = t59;

    // 0x141ccc3ed: imul r10, r9
    r10 = t60;

    // 0x141ccc3f1: mov rcx, r10
    rcx = v6198;

    // 0x141ccc3f4: shr rcx, 0x3c
    rcx = t61;

    // 0x141ccc3f8: mov rsi, r10
    rsi = v6198;

    // 0x141ccc3fb: shr rsi, 0x20
    rsi = t62;

    // 0x141ccc3ff: shr rsi, cl
    rsi = t63;

    // 0x141ccc40c: mov r14, rdx
    r14 = v6187;

    // 0x141ccc40f: xor r14, r11
    r14 = t64;

    // 0x141ccc412: imul r14, r11
    r14 = t65;

    // 0x141ccc416: mov rcx, r14
    rcx = v6238;

    // 0x141ccc419: shr rcx, 0x3c
    rcx = t66;

    // 0x141ccc41d: mov rax, r14
    rax = v6238;

    // 0x141ccc420: shr rax, 0x20
    rax = t67;

    // 0x141ccc424: shr rax, cl
    rax = t68;

    // 0x141ccc427: xor rsi, r10
    rsi = t69;

    // 0x141ccc42a: imul rsi, r9
    rsi = t70;

    // 0x141ccc42e: xor rax, r14
    rax = t71;

    // 0x141ccc431: imul rax, r11
    rax = t72;

    // 0x141ccc435: xor rsi, rax
    rsi = t73;

    // 0x141ccc442: xor r10, rsi
    r10 = t74;

    // 0x141ccc44f: mov r9, rdx
    r9 = v6187;

    // 0x141ccc452: xor r9, rsi
    r9 = t75;

    // 0x141ccc455: imul r9, rsi
    r9 = t76;

    // 0x141ccc459: mov rcx, r9
    rcx = v6316;

    // 0x141ccc45c: shr rcx, 0x3c
    rcx = t77;

    // 0x141ccc460: mov r11, r9
    r11 = v6316;

    // 0x141ccc463: shr r11, 0x20
    r11 = t78;

    // 0x141ccc467: shr r11, cl
    r11 = t79;

    // 0x141ccc46a: xor r11, r9
    r11 = t80;

    // 0x141ccc46d: imul r11, rsi
    r11 = t81;

    // 0x141ccc471: xor r11, rax
    r11 = t82;

    // 0x141ccc47e: xor rcx, r11
    rcx = t83;

    // 0x141ccc488: mov r14, qword ptr [rbp - 0x10]
    r14 = v3669;

    // 0x141ccc48f: lea rsi, [rdi + r8]
    rsi = v5964;

    // 0x141ccc493: add rsi, r15
    rsi = t84;

    // 0x141ccc4a0: sub r9, rsi
    r9 = t85;

    // 0x141ccc4ab: imul r9, r11
    r9 = v6399;

    // 0x141ccc4af: or rcx, r10
    rcx = t86;

    // 0x141ccc4b2: sete r10b
    r10 = t87;

    // 0x141ccc4b6: and r10b, r14b
    r10 = t88;

    // 0x141ccc4c3: mov r14, rdx
    r14 = v6187;

    // 0x141ccc4c6: xor r14, r11
    r14 = t89;

    // 0x141ccc4c9: imul r14, r11
    r14 = t90;

    // 0x141ccc4cd: mov rcx, r14
    rcx = v6451;

    // 0x141ccc4d0: shr rcx, 0x3c
    rcx = t91;

    // 0x141ccc4d4: mov r12, r14
    r12 = v6451;

    // 0x141ccc4d7: shr r12, 0x20
    r12 = t92;

    // 0x141ccc4db: shr r12, cl
    r12 = t93;

    // 0x141ccc4de: xor r12, r14
    r12 = t94;

    // 0x141ccc4e1: imul r12, r11
    r12 = t95;

    // 0x141ccc4e5: xor r12, rax
    r12 = t96;

    // 0x141ccc4f7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4073;

    // 0x141ccc4fb: mov r11, qword ptr [rbp - 0x88]
    r11 = v4100;

    // 0x141ccc502: mov rcx, qword ptr [r11 + rcx]
    rcx = v4399;

    // 0x141ccc50d: sete bl
    rbx = t97;

    // 0x141ccc51a: mov r12, rdx
    r12 = v6187;

    // 0x141ccc51d: xor r12, r11
    r12 = t98;

    // 0x141ccc520: imul r12, r11
    r12 = t99;

    // 0x141ccc524: mov rcx, r12
    rcx = v6545;

    // 0x141ccc527: shr rcx, 0x3c
    rcx = t100;

    // 0x141ccc52b: mov rdx, r12
    rdx = v6545;

    // 0x141ccc52e: shr rdx, 0x20
    rdx = t101;

    // 0x141ccc532: shr rdx, cl
    rdx = t102;

    // 0x141ccc535: movzx ecx, r10b
    rcx = t103;

    // 0x141ccc539: and ebx, ecx
    rbx = t104;

    // 0x141ccc53b: mov r10, rbx
    r10 = v6579;

    // 0x141ccc53e: xor rdx, r12
    rdx = t105;

    // 0x141ccc541: imul rdx, r11
    rdx = t106;

    // 0x141ccc545: xor rdx, rax
    rdx = t107;

    // 0x141ccc54f: mov rax, rdx
    rax = v6599;

    // 0x141ccc552: sub rax, r15
    rax = t108;

    // 0x141ccc555: sub rax, rdi
    rax = t109;

    // 0x141ccc558: sub rax, r8
    rax = v6627;

    // 0x141ccc55b: sub rax, r9
    rax = t110;

    // 0x141ccc568: add rdx, rax
    rdx = t111;

    // 0x141ccc56b: add rsi, qword ptr [rbp - 0xf0]
    rsi = t112;

    // 0x141ccc572: add rsi, r9
    rsi = t113;

    // 0x141ccc57f: add rax, rsi
    rax = t114;

    // 0x141ccc582: mov rsi, rax
    rsi = v6679;

    // 0x141ccc585: mov rbx, r13
    rbx = v5437;

    // 0x141ccc590: mov r15, qword ptr [rbp - 0x108]
    r15 = v5279;

    // 0x141ccc597: mov rax, r15
    rax = v6708;

    // 0x141ccc5a4: imul rdx, r10
    rdx = t115;

    // 0x141ccc5a8: add rsi, rdx
    rsi = t116;

    // 0x141ccc5af: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2818;

    // 0x141ccc5b6: sub rax, rdi
    rax = t117;

    // 0x141ccc5b9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5605;

    // 0x141ccc5bd: or rcx, qword ptr [rbp - 0x40]
    rcx = v5456;

    // 0x141ccc5c1: imul rax, rcx
    rax = v6755;

    // 0x141ccc5c5: mov r8, rcx
    r8 = v6765;

    // 0x141ccc5c8: mov r13, qword ptr [rbp - 0x30]
    r13 = v6070;

    // 0x141ccc5cc: or r13, qword ptr [rbp - 0x38]
    r13 = v5951;

    // 0x141ccc5d8: mov rdx, r15
    rdx = v6708;

    // 0x141ccc5de: add rax, rdi
    rax = t118;

    // 0x141ccc5e1: sub rdx, rax
    rdx = t119;

    // 0x141ccc5e4: imul rdx, r13
    rdx = v6821;

    // 0x141ccc5e8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3013;

    // 0x141ccc5ec: sub rcx, rax
    rcx = t120;

    // 0x141ccc5ef: sub rcx, rdx
    rcx = t121;

    // 0x141ccc5f2: add rdx, rax
    rdx = t122;

    // 0x141ccc5f5: or r10, qword ptr [rbp - 0x28]
    r10 = t123;

    // 0x141ccc5f9: imul rcx, r10
    rcx = t124;

    // 0x141ccc5fd: add rdx, rcx
    rdx = t125;

    // 0x141ccc611: and rcx, rdi
    rcx = t126;

    // 0x141ccc614: add rcx, rcx
    rcx = t127;

    // 0x141ccc621: lea rax, [rdi + rdx]
    rax = t128;

    // 0x141ccc625: mov rsi, rax
    rsi = v6908;

    // 0x141ccc628: sub rax, rcx
    rax = t129;

    // 0x141ccc635: and rsi, r9
    rsi = t130;

    // 0x141ccc638: mov r14, rdi
    r14 = v6753;

    // 0x141ccc63b: shr r14, 0x29
    r14 = t131;

    // 0x141ccc63f: mov rcx, rdi
    rcx = v6753;

    // 0x141ccc642: shr rcx, 0x28
    rcx = t132;

    // 0x141ccc646: and ecx, 0x2370f3
    rcx = t133;

    // 0x141ccc64f: adc r14d, 0
    r14 = t134;

    // 0x141ccc653: and rax, r9
    rax = t135;

    // 0x141ccc659: sbb r14d, ecx
    r14 = t136;

    // 0x141ccc65c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3888;

    // 0x141ccc663: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4115;

    // 0x141ccc66a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4839;

    // 0x141ccc672: add r14d, 0x11b879
    r14 = t137;

    // 0x141ccc679: shl r14, 0x29
    r14 = t138;

    // 0x141ccc67d: or r14, rax
    r14 = t139;

    // 0x141ccc680: mov rax, r14
    rax = v7029;

    // 0x141ccc683: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2987;

    // 0x141ccc68a: sub rax, rcx
    rax = t140;

    // 0x141ccc694: imul rax, r8
    rax = v7040;

    // 0x141ccc698: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3067;

    // 0x141ccc69f: sub r11, rcx
    r11 = t141;

    // 0x141ccc6a2: sub r11, rax
    r11 = t142;

    // 0x141ccc6a5: imul r11, r13
    r11 = v7073;

    // 0x141ccc6a9: add r11, rax
    r11 = t143;

    // 0x141ccc6ac: lea rax, [r11 + rcx]
    rax = t144;

    // 0x141ccc6b0: neg r11
    r11 = t145;

    // 0x141ccc6b3: imul r11, r10
    r11 = t146;

    // 0x141ccc6b7: mov r12, r10
    r12 = v6859;

    // 0x141ccc6be: add r11, rax
    r11 = t147;

    // 0x141ccc6ce: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3000;

    // 0x141ccc6d5: sub rax, rbx
    rax = t148;

    // 0x141ccc6e2: add rsi, rax
    rsi = t149;

    // 0x141ccc6e5: mov rcx, r15
    rcx = v6708;

    // 0x141ccc6e8: or rcx, rbx
    rcx = t150;

    // 0x141ccc6eb: lea rax, [r15 + rbx]
    rax = t151;

    // 0x141ccc6ef: mov r9, rax
    r9 = v7166;

    // 0x141ccc6f2: sub rax, rcx
    rax = t152;

    // 0x141ccc6f5: imul rsi, r8
    rsi = v7149;

    // 0x141ccc703: mov r10, r15
    r10 = v6708;

    // 0x141ccc709: and r9, r8
    r9 = t153;

    // 0x141ccc70c: mov rcx, rbx
    rcx = v7137;

    // 0x141ccc70f: shr rcx, 0x22
    rcx = t154;

    // 0x141ccc713: mov rdi, r15
    rdi = v6708;

    // 0x141ccc71c: or edx, ecx
    rdx = t155;

    // 0x141ccc721: adc edi, ecx
    rdi = t156;

    // 0x141ccc723: and rax, r8
    rax = t157;

    // 0x141ccc729: sbb edi, edx
    rdi = t158;

    // 0x141ccc72b: shl rdi, 0x22
    rdi = t159;

    // 0x141ccc72f: or rdi, rax
    rdi = t160;

    // 0x141ccc732: mov r8, rdi
    r8 = v7276;

    // 0x141ccc735: sub r8, rbx
    r8 = t161;

    // 0x141ccc738: sub r8, rsi
    r8 = t162;

    // 0x141ccc73b: imul r8, r13
    r8 = v7293;

    // 0x141ccc73f: add r8, rsi
    r8 = t163;

    // 0x141ccc742: add rbx, r8
    rbx = t164;

    // 0x141ccc745: neg r8
    r8 = t165;

    // 0x141ccc748: imul r8, r12
    r8 = t166;

    // 0x141ccc74c: add r8, rbx
    r8 = t167;

    // 0x141ccc74f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2987;

    // 0x141ccc756: mov rax, r10
    rax = v7341;

    // 0x141ccc759: shr rax, 7
    rax = t168;

    // 0x141ccc767: and rdx, rax
    rdx = t169;

    // 0x141ccc76a: mov esi, r10d
    rsi = t170;

    // 0x141ccc76d: and esi, 0xfff80
    rsi = t171;

    // 0x141ccc773: shr esi, 7
    rsi = t172;

    // 0x141ccc776: or rsi, rdx
    rsi = t173;

    // 0x141ccc779: mov rax, rsi
    rax = v7380;

    // 0x141ccc77c: shl rax, 0x28
    rax = t174;

    // 0x141ccc780: and r10d, 0x7f
    r10 = t175;

    // 0x141ccc784: shl r10, 0x21
    r10 = t176;

    // 0x141ccc788: or r10, rax
    r10 = t177;

    // 0x141ccc795: and rdx, r10
    rdx = t178;

    // 0x141ccc798: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3093;

    // 0x141ccc79f: lea r9, [rcx + r10]
    r9 = t179;

    // 0x141ccc7a3: and r10, rcx
    r10 = t180;

    // 0x141ccc7a6: mov rax, r10
    rax = v7431;

    // 0x141ccc7a9: mov r10, r9
    r10 = v7429;

    // 0x141ccc7ac: sub r9, rax
    r9 = t181;

    // 0x141ccc7b9: and r10, r12
    r10 = t182;

    // 0x141ccc7bc: mov rax, rcx
    rax = v7427;

    // 0x141ccc7bf: shr rax, 0x29
    rax = t183;

    // 0x141ccc7c3: shr rsi, 1
    rsi = t184;

    // 0x141ccc7c6: mov ebx, eax
    rbx = t185;

    // 0x141ccc7c8: and ebx, esi
    rbx = t186;

    // 0x141ccc7cd: adc eax, esi
    rax = t187;

    // 0x141ccc7cf: and r9, r12
    r9 = t188;

    // 0x141ccc7d5: sbb eax, ebx
    rax = t189;

    // 0x141ccc7d7: shl rax, 0x29
    rax = t190;

    // 0x141ccc7db: or rax, r9
    rax = t191;

    // 0x141ccc7de: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5581;

    // 0x141ccc7e6: mov r9, r13
    r9 = v6780;

    // 0x141ccc7e9: or r9, qword ptr [rbp - 0x10]
    r9 = t192;

    // 0x141ccc7ed: mov dl, byte ptr [rbp - 0x48]
    rdx = t193;

    // 0x141ccc7f0: mov cl, byte ptr [rbp - 1]
    rcx = t194;

    // 0x141ccc7f3: or dl, cl
    rdx = t193;

    // 0x141ccc7f9: setne bl
    rbx = t195;

    // 0x141ccc7fc: or bl, cl
    rbx = t195;

    // 0x141ccc7fe: and bl, dl
    rbx = t196;

    // 0x141ccc804: mov r10, r12
    r10 = v7593;

    // 0x141ccc807: or r10, r9
    r10 = v7552;

    // 0x141ccc80a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3013;

    // 0x141ccc80e: sub rcx, rax
    rcx = t197;

    // 0x141ccc811: imul rcx, r10
    rcx = t198;

    // 0x141ccc815: add rcx, rax
    rcx = t199;

    // 0x141ccc81c: mov rcx, r15
    rcx = v6708;

    // 0x141ccc852: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3028;

    // 0x141ccc859: sub r15, rcx
    r15 = t200;

    // 0x141ccc85c: add r15, rax
    r15 = t201;

    // 0x141ccc85f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6776;

    // 0x141ccc866: imul r15, rsi
    r15 = v7739;

    // 0x141ccc86a: sub rdi, rcx
    rdi = t202;

    // 0x141ccc86d: sub rdi, r15
    rdi = t203;

    // 0x141ccc870: imul rdi, r13
    rdi = v7761;

    // 0x141ccc874: add rdi, r15
    rdi = t204;

    // 0x141ccc877: add rcx, rdi
    rcx = t205;

    // 0x141ccc87a: neg rdi
    rdi = t206;

    // 0x141ccc87d: mov r15, qword ptr [rbp - 0x10]
    r15 = v6859;

    // 0x141ccc881: imul rdi, r15
    rdi = t207;

    // 0x141ccc885: add rdi, rcx
    rdi = t208;

    // 0x141ccc8ad: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3041;

    // 0x141ccc8b4: add rdx, rcx
    rdx = v7830;

    // 0x141ccc8b7: or r13, r12
    r13 = v6780;

    // 0x141ccc8ba: imul r13, rdx
    r13 = v7840;

    // 0x141ccc8d8: imul rcx, r15
    rcx = t209;

    // 0x141ccc8dc: add rbx, rcx
    rbx = v7893;

    // 0x141ccc8df: mov rax, qword ptr [rbp - 0x158]
    rax = v3106;

    // 0x141ccc8e6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3413;

    // 0x141ccc8f0: imul rcx, rsi
    rcx = v7909;

    // 0x141ccc8f4: mov r15, qword ptr [rbp - 0x160]
    r15 = v3054;

    // 0x141ccc8fb: sub r15, rax
    r15 = t210;

    // 0x141ccc901: sub r15, rcx
    r15 = t211;

    // 0x141ccc904: imul r15, r9
    r15 = t212;

    // 0x141ccc908: add r15, rax
    r15 = t213;

    // 0x141ccc90b: mov rax, qword ptr [rbp - 0xa0]
    rax = v3067;

    // 0x141ccc912: sub rax, r14
    rax = t214;

    // 0x141ccc915: imul rax, r10
    rax = t215;

    // 0x141ccc919: add rax, r14
    rax = t216;

    // 0x141ccc91c: mov r9, rax
    r9 = v7973;

    // 0x141ccc91f: mov rax, qword ptr [rbp - 0xd0]
    rax = v2818;

    // 0x141ccc926: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3080;

    // 0x141ccc92d: sub rcx, rax
    rcx = t217;

    // 0x141ccc930: imul rcx, r10
    rcx = t218;

    // 0x141ccc934: add rcx, rax
    rcx = t219;

    // 0x141ccc937: mov rax, rcx
    rax = v7999;

    // 0x141ccc93a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6046;

    // 0x141ccc945: mov r13, qword ptr [rbp - 0x118]
    r13 = v6519;

    // 0x141ccc94c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3093;

    // 0x141ccc953: sub rcx, r13
    rcx = t220;

    // 0x141ccc959: mov r14b, byte ptr [rbp - 0x48]
    r14 = t221;

    // 0x141ccc95d: or r14b, dl
    r14 = t221;

    // 0x141ccc964: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2673;

    // 0x141ccc96b: mov r10, qword ptr [rbp - 0x20]
    r10 = v6734;

    // 0x141ccc972: mov r10, qword ptr [rbp - 0x100]
    r10 = v6870;

    // 0x141ccc985: mov r8, qword ptr [rbp - 0x50]
    r8 = v7618;

    // 0x141ccc9b3: mov r9, rsi
    r9 = v8048;

    // 0x141ccc9b6: setne al
    rax = t222;

    // 0x141ccc9b9: or al, dl
    rax = t222;

    // 0x141ccc9c7: or rax, qword ptr [rbp - 0x10]
    rax = v6859;

    // 0x141ccc9cb: imul rax, rcx
    rax = t223;

    // 0x141ccc9cf: add rax, r13
    rax = t224;

    // 0x141ccc9d9: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6139;

    // 0x141ccc9e0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6599;

    // 0x141ccc9e7: sub rdx, rcx
    rdx = t225;

    // 0x141ccc9f4: add rax, rdx
    rax = t226;

    // 0x141ccc9fe: mov rdx, rcx
    rdx = v8247;

    // 0x141ccca0e: mov r11, qword ptr [rbp - 0x110]
    r11 = v6586;

    // 0x141ccca15: imul rax, r11
    rax = t227;

    // 0x141ccca19: add rcx, rax
    rcx = t228;

    // 0x141ccca2d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5456;

    // 0x141ccca31: imul rax, rcx
    rax = v8292;

    // 0x141ccca46: imul r10, rcx
    r10 = v8302;

    // 0x141ccca5c: sub r10, rcx
    r10 = v8310;

    // 0x141ccca6c: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8338;

    // 0x141ccca87: sub r10, rdi
    r10 = v8350;

    // 0x141ccca97: imul r8, qword ptr [rbp - 0x28]
    r8 = v8376;

    // 0x141cccaa2: imul r10, r11
    r10 = t229;

    // 0x141cccaad: add rax, rcx
    rax = v8408;

    // 0x141cccab3: add rax, rdi
    rax = v8424;

    // 0x141cccab9: add rax, r10
    rax = t230;

    // 0x141cccac6: add rcx, rax
    rcx = t231;

    // 0x141cccac9: add rcx, qword ptr [rbp - 0x20]
    rcx = t232;

    // 0x141cccacd: mov r12, r9
    r12 = v8166;

    // 0x141cccad7: pop rbp
    rbp = v2057;

    // 0x1403e8e95: mov rsp, r12
    rsp = v8474;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8063;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7120;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7333;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8098;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7803;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7897;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7951;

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
    rbx = v7981;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8007;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8206;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e8ea5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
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
    *(uint8_t*)0x7fff001fee97 = t247;
    *(uint8_t*)0x7fff001fee96 = t248;
    *(uint8_t*)0x7fff001fee95 = t249;
    *(uint8_t*)0x7fff001fee94 = t250;
    *(uint8_t*)0x7fff001fee93 = t251;
    *(uint8_t*)0x7fff001fee92 = t252;
    *(uint8_t*)0x7fff001fee91 = t253;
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
    *(uint8_t*)0x7fff001feecf = t254;
    *(uint8_t*)0x7fff001feece = t255;
    *(uint8_t*)0x7fff001feecd = t256;
    *(uint8_t*)0x7fff001feecc = t257;
    *(uint8_t*)0x7fff001feecb = t258;
    *(uint8_t*)0x7fff001feeca = t259;
    *(uint8_t*)0x7fff001feec9 = t260;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t275;
    *(uint8_t*)0x7fff001fef3e = t276;
    *(uint8_t*)0x7fff001fef3d = t277;
    *(uint8_t*)0x7fff001fef3c = t278;
    *(uint8_t*)0x7fff001fef3b = t279;
    *(uint8_t*)0x7fff001fef3a = t280;
    *(uint8_t*)0x7fff001fef39 = t281;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t282;
    *(uint8_t*)0x7fff001fef46 = t283;
    *(uint8_t*)0x7fff001fef45 = t284;
    *(uint8_t*)0x7fff001fef44 = t285;
    *(uint8_t*)0x7fff001fef43 = t286;
    *(uint8_t*)0x7fff001fef42 = t287;
    *(uint8_t*)0x7fff001fef41 = t288;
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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef97 = t296;
    *(uint8_t*)0x7fff001fef96 = t297;
    *(uint8_t*)0x7fff001fef95 = t298;
    *(uint8_t*)0x7fff001fef94 = t299;
    *(uint8_t*)0x7fff001fef93 = t300;
    *(uint8_t*)0x7fff001fef92 = t301;
    *(uint8_t*)0x7fff001fef91 = t302;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t303;
    *(uint8_t*)0x7fff001fef9e = t304;
    *(uint8_t*)0x7fff001fef9d = t305;
    *(uint8_t*)0x7fff001fef9c = t306;
    *(uint8_t*)0x7fff001fef9b = t307;
    *(uint8_t*)0x7fff001fef9a = t308;
    *(uint8_t*)0x7fff001fef99 = t309;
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
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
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

    // 0x140396527: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141697c33: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141697c41: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141697c56: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xcd;
    *(uint8_t*)0x7fff001fefe6 = 0x8a;
    *(uint8_t*)0x7fff001fefe5 = 0xdf;
    *(uint8_t*)0x7fff001fefe4 = 0x89;
    *(uint8_t*)0x7fff001fefe3 = 0x16;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0xcb;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141ccb8dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ccb8eb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x98;
    *(uint8_t*)0x7fff001fed46 = 0x7f;
    *(uint8_t*)0x7fff001fed45 = 0xae;
    *(uint8_t*)0x7fff001fed44 = 0x43;
    *(uint8_t*)0x7fff001fed43 = 0x5e;
    *(uint8_t*)0x7fff001fed42 = 0x35;
    *(uint8_t*)0x7fff001fed41 = 0x6a;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x141ccb8f7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t317;
    *(uint8_t*)0x7fff001fed66 = t318;
    *(uint8_t*)0x7fff001fed65 = t319;
    *(uint8_t*)0x7fff001fed64 = t320;
    *(uint8_t*)0x7fff001fed63 = t321;
    *(uint8_t*)0x7fff001fed62 = t322;
    *(uint8_t*)0x7fff001fed61 = t323;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x141ccb91d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x551cb0303cff2853;

    // 0x141ccb920: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141ccb931: cmp r9, rax
    *(bytes<0>*)<sym> = 0x551cb0303cff2854;

    // 0x141ccb94c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x61962a7ff3de67e0;

    // 0x141ccb953: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2894;

    // 0x141ccb961: cmp r9, rax
    *(bytes<0>*)<sym> = 0x61962a7ff3de67df;

    // 0x141ccb967: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ccb987: mov eax, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x141ccb9a2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t325;
    *(uint8_t*)0x7fff001fed5e = t326;
    *(uint8_t*)0x7fff001fed5d = t327;
    *(uint8_t*)0x7fff001fed5c = t328;
    *(uint8_t*)0x7fff001fed5b = t329;
    *(uint8_t*)0x7fff001fed5a = t330;
    *(uint8_t*)0x7fff001fed59 = t331;
    *(uint64_t*)0x7fff001fed58 = v2987;

    // 0x141ccb9ae: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t332;
    *(uint8_t*)0x7fff001fed7e = t333;
    *(uint8_t*)0x7fff001fed7d = t334;
    *(uint8_t*)0x7fff001fed7c = t335;
    *(uint8_t*)0x7fff001fed7b = t336;
    *(uint8_t*)0x7fff001fed7a = t337;
    *(uint8_t*)0x7fff001fed79 = t338;
    *(uint64_t*)0x7fff001fed78 = v3000;

    // 0x141ccb9bd: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t339;
    *(uint8_t*)0x7fff001fede6 = t340;
    *(uint8_t*)0x7fff001fede5 = t341;
    *(uint8_t*)0x7fff001fede4 = t342;
    *(uint8_t*)0x7fff001fede3 = t343;
    *(uint8_t*)0x7fff001fede2 = t344;
    *(uint8_t*)0x7fff001fede1 = t345;
    *(uint64_t*)0x7fff001fede0 = v3013;

    // 0x141ccb9d1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t346;
    *(uint8_t*)0x7fff001fece6 = t347;
    *(uint8_t*)0x7fff001fece5 = t348;
    *(uint8_t*)0x7fff001fece4 = t349;
    *(uint8_t*)0x7fff001fece3 = t350;
    *(uint8_t*)0x7fff001fece2 = t351;
    *(uint8_t*)0x7fff001fece1 = t352;
    *(uint64_t*)0x7fff001fece0 = v3028;

    // 0x141ccb9e0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3041;

    // 0x141ccb9ef: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t353;
    *(uint8_t*)0x7fff001fecd6 = t354;
    *(uint8_t*)0x7fff001fecd5 = t355;
    *(uint8_t*)0x7fff001fecd4 = t356;
    *(uint8_t*)0x7fff001fecd3 = t357;
    *(uint8_t*)0x7fff001fecd2 = t358;
    *(uint8_t*)0x7fff001fecd1 = t359;
    *(uint64_t*)0x7fff001fecd0 = v3054;

    // 0x141ccb9fe: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t360;
    *(uint8_t*)0x7fff001fed96 = t361;
    *(uint8_t*)0x7fff001fed95 = t362;
    *(uint8_t*)0x7fff001fed94 = t363;
    *(uint8_t*)0x7fff001fed93 = t364;
    *(uint8_t*)0x7fff001fed92 = t365;
    *(uint8_t*)0x7fff001fed91 = t366;
    *(uint64_t*)0x7fff001fed90 = v3067;

    // 0x141ccba0d: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t367;
    *(uint8_t*)0x7fff001fed76 = t368;
    *(uint8_t*)0x7fff001fed75 = t369;
    *(uint8_t*)0x7fff001fed74 = t370;
    *(uint8_t*)0x7fff001fed73 = t371;
    *(uint8_t*)0x7fff001fed72 = t372;
    *(uint8_t*)0x7fff001fed71 = t373;
    *(uint64_t*)0x7fff001fed70 = v3080;

    // 0x141ccba1c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t374;
    *(uint8_t*)0x7fff001fed56 = t375;
    *(uint8_t*)0x7fff001fed55 = t376;
    *(uint8_t*)0x7fff001fed54 = t377;
    *(uint8_t*)0x7fff001fed53 = t378;
    *(uint8_t*)0x7fff001fed52 = t379;
    *(uint8_t*)0x7fff001fed51 = t380;
    *(uint64_t*)0x7fff001fed50 = v3093;

    // 0x141ccba2b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x92;
    *(uint8_t*)0x7fff001fecde = 0xb5;
    *(uint8_t*)0x7fff001fecdd = 0xc8;
    *(uint8_t*)0x7fff001fecdc = 0x56;
    *(uint8_t*)0x7fff001fecdb = 0xa8;
    *(uint8_t*)0x7fff001fecda = 0xc4;
    *(uint8_t*)0x7fff001fecd9 = 0xd0;
    *(uint64_t*)0x7fff001fecd8 = v3106;

    // 0x141ccba3c: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fed8f = t353;
    *(uint8_t*)0x7fff001fed8e = t354;
    *(uint8_t*)0x7fff001fed8d = t355;
    *(uint8_t*)0x7fff001fed8c = t356;
    *(uint8_t*)0x7fff001fed8b = t357;
    *(uint8_t*)0x7fff001fed8a = t358;
    *(uint8_t*)0x7fff001fed89 = t359;
    *(uint64_t*)0x7fff001fed88 = v3054;

    // 0x141ccba74: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed8f = t332;
    *(uint8_t*)0x7fff001fed8e = t333;
    *(uint8_t*)0x7fff001fed8d = t334;
    *(uint8_t*)0x7fff001fed8c = t335;
    *(uint8_t*)0x7fff001fed8b = t336;
    *(uint8_t*)0x7fff001fed8a = t337;
    *(uint8_t*)0x7fff001fed89 = t338;
    *(uint64_t*)0x7fff001fed88 = v3000;

    // 0x141ccbaac: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fed8f = t339;
    *(uint8_t*)0x7fff001fed8e = t340;
    *(uint8_t*)0x7fff001fed8d = t341;
    *(uint8_t*)0x7fff001fed8c = t342;
    *(uint8_t*)0x7fff001fed8b = t343;
    *(uint8_t*)0x7fff001fed8a = t344;
    *(uint8_t*)0x7fff001fed89 = t345;
    *(uint64_t*)0x7fff001fed88 = v3013;

    // 0x141ccbb04: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3346;

    // 0x141ccbb32: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2977;

    // 0x141ccbb3c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x87;
    *(uint8_t*)0x7fff001fed6e = 0x5d;
    *(uint8_t*)0x7fff001fed6d = 0xb1;
    *(uint8_t*)0x7fff001fed6c = 0x55;
    *(uint8_t*)0x7fff001fed6b = 0x15;
    *(uint8_t*)0x7fff001fed6a = 0xa7;
    *(uint8_t*)0x7fff001fed69 = 0x56;
    *(uint64_t*)0x7fff001fed68 = v3413;

    // 0x141ccbb5d: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3443;

    // 0x141ccbb92: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3501;

    // 0x141ccbb9d: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3026;

    // 0x141ccbba7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3539;

    // 0x141ccbc10: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x2c4deaccfd667ea;

    // 0x141ccbc21: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fed8f = t367;
    *(uint8_t*)0x7fff001fed8e = t368;
    *(uint8_t*)0x7fff001fed8d = t369;
    *(uint8_t*)0x7fff001fed8c = t370;
    *(uint8_t*)0x7fff001fed8b = t371;
    *(uint8_t*)0x7fff001fed8a = t372;
    *(uint8_t*)0x7fff001fed89 = t373;
    *(uint64_t*)0x7fff001fed88 = v3080;

    // 0x141ccbccd: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3638;

    // 0x141ccbcd8: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0xd5;
    *(uint8_t*)0x7fff001fecfe = 0x7c;
    *(uint8_t*)0x7fff001fecfd = 0x47;
    *(uint8_t*)0x7fff001fecfc = 0xaf;
    *(uint8_t*)0x7fff001fecfb = 0x41;
    *(uint8_t*)0x7fff001fecfa = 0x64;
    *(uint8_t*)0x7fff001fecf9 = 0xd3;
    *(uint64_t*)0x7fff001fecf8 = v3888;

    // 0x141ccbcfc: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xcd;
    *(uint8_t*)0x7fff001fed86 = 0x8a;
    *(uint8_t*)0x7fff001fed85 = 0xdf;
    *(uint8_t*)0x7fff001fed84 = 0x89;
    *(uint8_t*)0x7fff001fed83 = 0x16;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0xcb;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x141ccbd06: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3940;

    // 0x141ccbd51: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xa;
    *(uint8_t*)0x7fff001fedee = 0x83;
    *(uint8_t*)0x7fff001feded = 0xd8;
    *(uint8_t*)0x7fff001fedec = 0x31;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0x79;
    *(uint8_t*)0x7fff001fede9 = 0xf3;
    *(uint64_t*)0x7fff001fede8 = v4018;

    // 0x141ccbd58: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3669;

    // 0x141ccbd60: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4056;

    // 0x141ccbd6e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4073;

    // 0x141ccbd79: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4100;

    // 0x141ccbd84: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x2a;
    *(uint8_t*)0x7fff001fed06 = 0x84;
    *(uint8_t*)0x7fff001fed05 = 0x38;
    *(uint8_t*)0x7fff001fed04 = 0x4f;
    *(uint8_t*)0x7fff001fed03 = 0xbe;
    *(uint8_t*)0x7fff001fed02 = 0xbb;
    *(uint8_t*)0x7fff001fed01 = 0x1c;
    *(uint64_t*)0x7fff001fed00 = v4115;

    // 0x141ccbd8f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4130;

    // 0x141ccbda8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4158;

    // 0x141ccbdcd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4204;

    // 0x141ccbdd4: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x141ccbe12: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141ccbe21: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccbe3c: mov qword ptr [r15 + r12], r13
    *(uint8_t*)0x7fff001fed8f = t381;
    *(uint8_t*)0x7fff001fed8e = t382;
    *(uint8_t*)0x7fff001fed8d = t383;
    *(uint8_t*)0x7fff001fed8c = t384;
    *(uint8_t*)0x7fff001fed8b = t385;
    *(uint8_t*)0x7fff001fed8a = t386;
    *(uint8_t*)0x7fff001fed89 = t387;
    *(uint64_t*)0x7fff001fed88 = v4368;

    // 0x141ccbe40: cmp eax, edx
    *(bytes<0>*)<sym> = 0x3de19b;

    // 0x141ccbe5a: mov qword ptr [rdx + r13], rax
    *(uint64_t*)0x7fff001fed88 = v4401;

    // 0x141ccbeba: cmp qword ptr [rbp - 0x60], rax
    *(bytes<0>*)<sym> = v4158;

    // 0x141ccbec2: cmp r14, rax
    *(bytes<0>*)<sym> = v4222;

    // 0x141ccbed6: mov qword ptr [rax + r8], r13
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0x5d;
    *(uint8_t*)0x7fff001fed8d = 0xb1;
    *(uint8_t*)0x7fff001fed8c = 0x55;
    *(uint8_t*)0x7fff001fed8b = 0x15;
    *(uint8_t*)0x7fff001fed8a = 0xa7;
    *(uint8_t*)0x7fff001fed89 = 0x56;
    *(uint64_t*)0x7fff001fed88 = v4399;

    // 0x141ccbef2: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccbf00: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccbf15: cmp esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x766ba0;

    // 0x141ccbf38: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xb3;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0x3b;
    *(uint8_t*)0x7fff001feda4 = 0x35;
    *(uint8_t*)0x7fff001feda3 = 0xd0;
    *(uint8_t*)0x7fff001feda2 = 0x3d;
    *(uint8_t*)0x7fff001feda1 = 0xe1;
    *(uint64_t*)0x7fff001feda0 = v4769;

    // 0x141ccbf76: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xb3;
    *(uint8_t*)0x7fff001fedb6 = 0x38;
    *(uint8_t*)0x7fff001fedb5 = 0x3b;
    *(uint8_t*)0x7fff001fedb4 = 0x35;
    *(uint8_t*)0x7fff001fedb3 = 0xd0;
    *(uint8_t*)0x7fff001fedb2 = 0x3d;
    *(uint8_t*)0x7fff001fedb1 = 0xe1;
    *(uint64_t*)0x7fff001fedb0 = v4839;

    // 0x141ccc0a5: cmp r9, rax
    *(bytes<0>*)<sym> = t388;

    // 0x141ccc0b8: and edi, esi
    *(bytes<0>*)<sym> = t389;

    // 0x141ccc12c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x34;
    *(uint8_t*)0x7fff001fedbe = 0x4e;
    *(uint8_t*)0x7fff001fedbd = 0xdb;
    *(uint8_t*)0x7fff001fedbc = 0x88;
    *(uint8_t*)0x7fff001fedbb = 0x59;
    *(uint8_t*)0x7fff001fedba = 0x6d;
    *(uint8_t*)0x7fff001fedb9 = 0xb1;
    *(uint64_t*)0x7fff001fedb8 = v5337;

    // 0x141ccc16f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xa5;
    *(uint8_t*)0x7fff001fedc6 = 0x62;
    *(uint8_t*)0x7fff001fedc5 = 0x17;
    *(uint8_t*)0x7fff001fedc4 = 0x90;
    *(uint8_t*)0x7fff001fedc3 = 0x46;
    *(uint8_t*)0x7fff001fedc2 = 0x2e;
    *(uint8_t*)0x7fff001fedc1 = 0x25;
    *(uint64_t*)0x7fff001fedc0 = v5417;

    // 0x141ccc18d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5456;

    // 0x141ccc1bb: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x87;
    *(uint8_t*)0x7fff001fed2e = 0x5d;
    *(uint8_t*)0x7fff001fed2d = 0xb1;
    *(uint8_t*)0x7fff001fed2c = 0x55;
    *(uint8_t*)0x7fff001fed2b = 0x15;
    *(uint8_t*)0x7fff001fed2a = 0xa7;
    *(uint8_t*)0x7fff001fed29 = 0x56;
    *(uint64_t*)0x7fff001fed28 = v5279;

    // 0x141ccc1f6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x23;
    *(uint8_t*)0x7fff001fedde = 0x82;
    *(uint8_t*)0x7fff001feddd = 0xef;
    *(uint8_t*)0x7fff001feddc = 0xfe;
    *(uint8_t*)0x7fff001feddb = 0x14;
    *(uint8_t*)0x7fff001fedda = 0x26;
    *(uint8_t*)0x7fff001fedd9 = 0xea;
    *(uint64_t*)0x7fff001fedd8 = v5581;

    // 0x141ccc20a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5605;

    // 0x141ccc2c2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0x28;
    *(uint8_t*)0x7fff001fedcd = 0x78;
    *(uint8_t*)0x7fff001fedcc = 0xb1;
    *(uint8_t*)0x7fff001fedcb = 0x85;
    *(uint8_t*)0x7fff001fedca = 0xa4;
    *(uint8_t*)0x7fff001fedc9 = 0x61;
    *(uint64_t*)0x7fff001fedc8 = v5832;

    // 0x141ccc302: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0x1c;
    *(uint8_t*)0x7fff001fedd5 = 0x71;
    *(uint8_t*)0x7fff001fedd4 = 0xed;
    *(uint8_t*)0x7fff001fedd3 = 0xfe;
    *(uint8_t*)0x7fff001fedd2 = 0x31;
    *(uint8_t*)0x7fff001fedd1 = 0xd1;
    *(uint64_t*)0x7fff001fedd0 = v5912;

    // 0x141ccc320: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5951;

    // 0x141ccc371: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xe2;
    *(uint8_t*)0x7fff001fed16 = 0xf4;
    *(uint8_t*)0x7fff001fed15 = 0xa4;
    *(uint8_t*)0x7fff001fed14 = 0xd6;
    *(uint8_t*)0x7fff001fed13 = 0xcc;
    *(uint8_t*)0x7fff001fed12 = 0xb8;
    *(uint8_t*)0x7fff001fed11 = 0x75;
    *(uint64_t*)0x7fff001fed10 = v6046;

    // 0x141ccc386: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6070;

    // 0x141ccc3b9: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x7a;
    *(uint8_t*)0x7fff001fed0e = 0x85;
    *(uint8_t*)0x7fff001fed0d = 0xf7;
    *(uint8_t*)0x7fff001fed0c = 0xf0;
    *(uint8_t*)0x7fff001fed0b = 0xf6;
    *(uint8_t*)0x7fff001fed0a = 0x1e;
    *(uint8_t*)0x7fff001fed09 = 0x71;
    *(uint64_t*)0x7fff001fed08 = v6139;

    // 0x141ccc4a7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6407;

    // 0x141ccc4f4: cmp r12, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x141ccc506: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x87;
    *(uint8_t*)0x7fff001fed1e = 0x5d;
    *(uint8_t*)0x7fff001fed1d = 0xb1;
    *(uint8_t*)0x7fff001fed1c = 0x55;
    *(uint8_t*)0x7fff001fed1b = 0x15;
    *(uint8_t*)0x7fff001fed1a = 0xa7;
    *(uint8_t*)0x7fff001fed19 = 0x56;
    *(uint64_t*)0x7fff001fed18 = v6519;

    // 0x141ccc535: movzx ecx, r10b
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x141ccc539: and ebx, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x141ccc548: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t394;
    *(uint8_t*)0x7fff001fedae = t395;
    *(uint8_t*)0x7fff001fedad = t396;
    *(uint8_t*)0x7fff001fedac = t397;
    *(uint8_t*)0x7fff001fedab = t398;
    *(uint8_t*)0x7fff001fedaa = t399;
    *(uint8_t*)0x7fff001feda9 = t400;
    *(uint64_t*)0x7fff001feda8 = v6599;

    // 0x141ccc59d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t401;
    *(uint8_t*)0x7fff001fed26 = t402;
    *(uint8_t*)0x7fff001fed25 = t403;
    *(uint8_t*)0x7fff001fed24 = t404;
    *(uint8_t*)0x7fff001fed23 = t405;
    *(uint8_t*)0x7fff001fed22 = t406;
    *(uint8_t*)0x7fff001fed21 = t407;
    *(uint64_t*)0x7fff001fed20 = v6586;

    // 0x141ccc5ab: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t408;
    *(uint8_t*)0x7fff001fee16 = t409;
    *(uint8_t*)0x7fff001fee15 = t410;
    *(uint8_t*)0x7fff001fee14 = t411;
    *(uint8_t*)0x7fff001fee13 = t412;
    *(uint8_t*)0x7fff001fee12 = t413;
    *(uint8_t*)0x7fff001fee11 = t414;
    *(uint64_t*)0x7fff001fee10 = v6734;

    // 0x141ccc600: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t415;
    *(uint8_t*)0x7fff001fed36 = t416;
    *(uint8_t*)0x7fff001fed35 = t417;
    *(uint8_t*)0x7fff001fed34 = t418;
    *(uint8_t*)0x7fff001fed33 = t419;
    *(uint8_t*)0x7fff001fed32 = t420;
    *(uint8_t*)0x7fff001fed31 = t421;
    *(uint64_t*)0x7fff001fed30 = v6870;

    // 0x141ccc646: and ecx, 0x2370f3
    *(bytes<0>*)<sym> = t422;

    // 0x141ccc64c: cmp rsi, rdx
    *(bytes<0>*)<sym> = t423;

    // 0x141ccc64f: adc r14d, 0
    *(bytes<0>*)<sym> = t424;

    // 0x141ccc656: cmp rsi, rax
    *(bytes<0>*)<sym> = t425;

    // 0x141ccc659: sbb r14d, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x141ccc66e: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xb3;
    *(uint8_t*)0x7fff001ff00e = 0x38;
    *(uint8_t*)0x7fff001ff00d = 0x3b;
    *(uint8_t*)0x7fff001ff00c = 0x35;
    *(uint8_t*)0x7fff001ff00b = 0xd0;
    *(uint8_t*)0x7fff001ff00a = 0x3d;
    *(uint8_t*)0x7fff001ff009 = 0xe1;
    *(uint64_t*)0x7fff001ff008 = v7000;

    // 0x141ccc672: add r14d, 0x11b879
    *(bytes<0>*)<sym> = t427;

    // 0x141ccc68d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6776;

    // 0x141ccc6ba: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t428;
    *(uint8_t*)0x7fff001fee26 = t429;
    *(uint8_t*)0x7fff001fee25 = t430;
    *(uint8_t*)0x7fff001fee24 = t431;
    *(uint8_t*)0x7fff001fee23 = t432;
    *(uint8_t*)0x7fff001fee22 = t433;
    *(uint8_t*)0x7fff001fee21 = t434;
    *(uint64_t*)0x7fff001fee20 = v6859;

    // 0x141ccc71c: or edx, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x141ccc71e: cmp r9, r10
    *(bytes<0>*)<sym> = t436;

    // 0x141ccc721: adc edi, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x141ccc726: cmp r9, rax
    *(bytes<0>*)<sym> = t438;

    // 0x141ccc729: sbb edi, edx
    *(bytes<0>*)<sym> = t439;

    // 0x141ccc76a: mov esi, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x141ccc76d: and esi, 0xfff80
    *(bytes<0>*)<sym> = t441;

    // 0x141ccc773: shr esi, 7
    *(bytes<0>*)<sym> = t442;

    // 0x141ccc780: and r10d, 0x7f
    *(bytes<0>*)<sym> = t443;

    // 0x141ccc7c6: mov ebx, eax
    *(bytes<0>*)<sym> = t444;

    // 0x141ccc7c8: and ebx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x141ccc7ca: cmp r10, rdx
    *(bytes<0>*)<sym> = t446;

    // 0x141ccc7cd: adc eax, esi
    *(bytes<0>*)<sym> = t447;

    // 0x141ccc7d2: cmp r10, r9
    *(bytes<0>*)<sym> = t448;

    // 0x141ccc7d5: sbb eax, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x141ccc818: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t450;
    *(uint8_t*)0x7fff001fede6 = t451;
    *(uint8_t*)0x7fff001fede5 = t452;
    *(uint8_t*)0x7fff001fede4 = t453;
    *(uint8_t*)0x7fff001fede3 = t454;
    *(uint8_t*)0x7fff001fede2 = t455;
    *(uint8_t*)0x7fff001fede1 = t456;
    *(uint64_t*)0x7fff001fede0 = v7618;

    // 0x141ccc83b: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xffffff5515a756d4;

    // 0x141ccc846: cmp rbx, r15
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ccc96f: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = t457;
    *(uint8_t*)0x7fff001fee46 = t458;
    *(uint8_t*)0x7fff001fee45 = t459;
    *(uint8_t*)0x7fff001fee44 = t460;
    *(uint8_t*)0x7fff001fee43 = t461;
    *(uint8_t*)0x7fff001fee42 = t462;
    *(uint8_t*)0x7fff001fee41 = t463;
    *(uint64_t*)0x7fff001fee40 = v8050;

    // 0x141ccc979: mov qword ptr [rsi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v8063;

    // 0x141ccc97d: mov qword ptr [rsi + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t471;
    *(uint8_t*)0x7fff001fee76 = t472;
    *(uint8_t*)0x7fff001fee75 = t473;
    *(uint8_t*)0x7fff001fee74 = t474;
    *(uint8_t*)0x7fff001fee73 = t475;
    *(uint8_t*)0x7fff001fee72 = t476;
    *(uint8_t*)0x7fff001fee71 = t477;
    *(uint64_t*)0x7fff001fee70 = v7120;

    // 0x141ccc981: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t478;
    *(uint8_t*)0x7fff001fee96 = t479;
    *(uint8_t*)0x7fff001fee95 = t480;
    *(uint8_t*)0x7fff001fee94 = t481;
    *(uint8_t*)0x7fff001fee93 = t482;
    *(uint8_t*)0x7fff001fee92 = t483;
    *(uint8_t*)0x7fff001fee91 = t484;
    *(uint64_t*)0x7fff001fee90 = v7333;

    // 0x141ccc989: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t485;
    *(uint8_t*)0x7fff001feece = t486;
    *(uint8_t*)0x7fff001feecd = t487;
    *(uint8_t*)0x7fff001feecc = t488;
    *(uint8_t*)0x7fff001feecb = t489;
    *(uint8_t*)0x7fff001feeca = t490;
    *(uint8_t*)0x7fff001feec9 = t491;
    *(uint64_t*)0x7fff001feec8 = v8098;

    // 0x141ccc990: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v7803;

    // 0x141ccc997: mov qword ptr [rsi + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v7897;

    // 0x141ccc99e: mov qword ptr [rsi + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t506;
    *(uint8_t*)0x7fff001fef46 = t507;
    *(uint8_t*)0x7fff001fef45 = t508;
    *(uint8_t*)0x7fff001fef44 = t509;
    *(uint8_t*)0x7fff001fef43 = t510;
    *(uint8_t*)0x7fff001fef42 = t511;
    *(uint8_t*)0x7fff001fef41 = t512;
    *(uint64_t*)0x7fff001fef40 = v7951;

    // 0x141ccc9a5: mov qword ptr [rsi + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t513;
    *(uint8_t*)0x7fff001fef96 = t514;
    *(uint8_t*)0x7fff001fef95 = t515;
    *(uint8_t*)0x7fff001fef94 = t516;
    *(uint8_t*)0x7fff001fef93 = t517;
    *(uint8_t*)0x7fff001fef92 = t518;
    *(uint8_t*)0x7fff001fef91 = t519;
    *(uint64_t*)0x7fff001fef90 = v7981;

    // 0x141ccc9ac: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t520;
    *(uint8_t*)0x7fff001fef9e = t521;
    *(uint8_t*)0x7fff001fef9d = t522;
    *(uint8_t*)0x7fff001fef9c = t523;
    *(uint8_t*)0x7fff001fef9b = t524;
    *(uint8_t*)0x7fff001fef9a = t525;
    *(uint8_t*)0x7fff001fef99 = t526;
    *(uint64_t*)0x7fff001fef98 = v8007;

    // 0x141ccc9d2: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v8206;

    // 0x141ccca1c: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t534;
    *(uint8_t*)0x7fff001fefde = t535;
    *(uint8_t*)0x7fff001fefdd = t536;
    *(uint8_t*)0x7fff001fefdc = t537;
    *(uint8_t*)0x7fff001fefdb = t538;
    *(uint8_t*)0x7fff001fefda = t539;
    *(uint8_t*)0x7fff001fefd9 = t540;
    *(uint64_t*)0x7fff001fefd8 = v8273;

    // 0x1403e8e98: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x1403e8e9d;

    // 0x1403e8ea5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x1403e8ea9;

    // 0xb3383b35d03de19b: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t541;
    *(uint8_t*)0xb3383b35d03de19b = t541;

    // 0xb3383b35d03de19d: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t542;
    *(uint8_t*)0xb3383b35d03de19b = t542;

    // 0xb3383b35d03de19f: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t543;
    *(uint8_t*)0xb3383b35d03de19b = t543;

    // 0xb3383b35d03de1a1: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t544;
    *(uint8_t*)0xb3383b35d03de19b = t544;

    // 0xb3383b35d03de1a3: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t545;
    *(uint8_t*)0xb3383b35d03de19b = t545;

    // 0xb3383b35d03de1a5: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t546;
    *(uint8_t*)0xb3383b35d03de19b = t546;

    // 0xb3383b35d03de1a7: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t547;
    *(uint8_t*)0xb3383b35d03de19b = t547;

    // 0xb3383b35d03de1a9: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t548;
    *(uint8_t*)0xb3383b35d03de19b = t548;

    // 0xb3383b35d03de1ab: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t549;
    *(uint8_t*)0xb3383b35d03de19b = t549;

    // 0xb3383b35d03de1ad: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t550;
    *(uint8_t*)0xb3383b35d03de19b = t550;

    // 0xb3383b35d03de1af: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t551;
    *(uint8_t*)0xb3383b35d03de19b = t551;

    // 0xb3383b35d03de1b1: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t552;
    *(uint8_t*)0xb3383b35d03de19b = t552;

    // 0xb3383b35d03de1b3: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t553;
    *(uint8_t*)0xb3383b35d03de19b = t553;

    // 0xb3383b35d03de1b5: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t554;
    *(uint8_t*)0xb3383b35d03de19b = t554;

    // 0xb3383b35d03de1b7: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t555;
    *(uint8_t*)0xb3383b35d03de19b = t555;

    // 0xb3383b35d03de1b9: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t556;
    *(uint8_t*)0xb3383b35d03de19b = t556;

    // 0xb3383b35d03de1bb: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t557;
    *(uint8_t*)0xb3383b35d03de19b = t557;

    // 0xb3383b35d03de1bd: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t558;
    *(uint8_t*)0xb3383b35d03de19b = t558;

    // 0xb3383b35d03de1bf: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t559;
    *(uint8_t*)0xb3383b35d03de19b = t559;

    // 0xb3383b35d03de1c1: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t560;
    *(uint8_t*)0xb3383b35d03de19b = t560;

    // 0xb3383b35d03de1c3: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t561;
    *(uint8_t*)0xb3383b35d03de19b = t561;

    // 0xb3383b35d03de1c5: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t562;
    *(uint8_t*)0xb3383b35d03de19b = t562;

    // 0xb3383b35d03de1c7: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t563;
    *(uint8_t*)0xb3383b35d03de19b = t563;

    // 0xb3383b35d03de1c9: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t564;
    *(uint8_t*)0xb3383b35d03de19b = t564;

    // 0xb3383b35d03de1cb: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t565;
    *(uint8_t*)0xb3383b35d03de19b = t565;

    // 0xb3383b35d03de1cd: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t566;
    *(uint8_t*)0xb3383b35d03de19b = t566;

    // 0xb3383b35d03de1cf: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t567;
    *(uint8_t*)0xb3383b35d03de19b = t567;

    // 0xb3383b35d03de1d1: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t568;
    *(uint8_t*)0xb3383b35d03de19b = t568;

    // 0xb3383b35d03de1d3: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t569;
    *(uint8_t*)0xb3383b35d03de19b = t569;

    // 0xb3383b35d03de1d5: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t570;
    *(uint8_t*)0xb3383b35d03de19b = t570;

    // 0xb3383b35d03de1d7: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t571;
    *(uint8_t*)0xb3383b35d03de19b = t571;

    // 0xb3383b35d03de1d9: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t572;
    *(uint8_t*)0xb3383b35d03de19b = t572;

    // 0xb3383b35d03de1db: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t573;
    *(uint8_t*)0xb3383b35d03de19b = t573;

    // 0xb3383b35d03de1dd: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t574;
    *(uint8_t*)0xb3383b35d03de19b = t574;

    // 0xb3383b35d03de1df: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t575;
    *(uint8_t*)0xb3383b35d03de19b = t575;

    // 0xb3383b35d03de1e1: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t576;
    *(uint8_t*)0xb3383b35d03de19b = t576;

    // 0xb3383b35d03de1e3: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t577;
    *(uint8_t*)0xb3383b35d03de19b = t577;

    // 0xb3383b35d03de1e5: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t578;
    *(uint8_t*)0xb3383b35d03de19b = t578;

    // 0xb3383b35d03de1e7: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t579;
    *(uint8_t*)0xb3383b35d03de19b = t579;

    // 0xb3383b35d03de1e9: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t580;
    *(uint8_t*)0xb3383b35d03de19b = t580;

    // 0xb3383b35d03de1eb: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t581;
    *(uint8_t*)0xb3383b35d03de19b = t581;

    // 0xb3383b35d03de1ed: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t582;
    *(uint8_t*)0xb3383b35d03de19b = t582;

    // 0xb3383b35d03de1ef: add byte ptr [rax], al
    *(uint8_t*)0xb3383b35d03de19b = t583;
    *(uint8_t*)0xb3383b35d03de19b = t583;
```
