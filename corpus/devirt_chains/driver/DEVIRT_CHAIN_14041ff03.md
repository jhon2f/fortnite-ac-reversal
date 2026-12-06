# Devirtualized pseudocode — chain driver_14041ff03

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041ff03` |
| seed | `0xd9ea4b2b53921f09` |
| insns_emulated | `4000` |
| expected_insns | `1472` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9b95dd6d661649d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1389 |
| raw mem_writes | 6405 |
| stmts after lifting | 3006 |
| constant-only writes before fold | 1860 |
| constant-only writes after fold  | 1860 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 1094 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0xf3da66eb3ff6a464
   rcx = 0x66f6c6bfe5b4ea34
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x9b95dd6d661649d4
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2831)
    t2 = (v2950 ^ v2055)
    t3 = (v3052 - v3104)
    t4 = (v3097 + v3106)
    t5 = (v3164 + v3114)
    t6 = (v3091 + v3258)
    t7 = (v3576 - v3558)
    t8 = (v3558 + v3566)
    t9 = (v3613 + v3106)
   t10 = (v3628 + v3620)
   t11 = (v3642 - v3638)
   t12 = (v3638 + v3566)
   t13 = (v3668 + v3106)
   t14 = (v3683 + v3675)
   t15 = (v3697 - v3693)
   t16 = (v3693 + v3566)
   t17 = (v3723 + v3106)
   t18 = (v3738 + v3730)
   t19 = (v3752 - v3748)
   t20 = (v3748 + v3566)
   t21 = (v3793 - v3789)
   t22 = (v3789 + v3566)
   t23 = (v3908 + v3106)
   t24 = (v3923 + v3915)
   t25 = (v3937 - v3933)
   t26 = (v3933 + v3566)
   t27 = (v6965 ^ v6961)
   t28 = (v6967 * v6961)
   t29 = (v6978 >> 0x3c)
   t30 = (v6987 >> 0x20)
   t31 = (v6989 >> (zext<64>(extract<7:0>(v6980)) & 0x3f))
   t32 = (v6996 ^ v6974)
   t33 = (v7012 ^ v7010)
   t34 = (v7014 * v7010)
   t35 = (v7025 >> 0x3c)
   t36 = (v7034 >> 0x20)
   t37 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
   t38 = (v7003 * v6961)
   t39 = (v7043 ^ v7021)
   t40 = (v7054 * v7010)
   t41 = (v7069 ^ v7067)
   t42 = (v7071 * v7067)
   t43 = (v7082 >> 0x3c)
   t44 = (v7091 >> 0x20)
   t45 = (v7093 >> (zext<64>(extract<7:0>(v7084)) & 0x3f))
   t46 = (v7100 ^ v7078)
   t47 = (v7107 * v7067)
   t48 = (v7114 ^ v7050)
   t49 = (v7125 ^ v7118)
   t50 = (v7136 ^ v7134)
   t51 = (v7138 * v7134)
   t52 = (v7149 >> 0x3c)
   t53 = (v7158 >> 0x20)
   t54 = (v7160 >> (zext<64>(extract<7:0>(v7151)) & 0x3f))
   t55 = (v7167 ^ v7145)
   t56 = (v7174 * v7134)
   t57 = (v7181 ^ v7050)
   t58 = (v7192 ^ v7185)
   t59 = (v7065 ^ v7050)
   t60 = (v7219 + v7201)
   t61 = (v7194 | v7127)
   t62 = concat(0x0, ((v7241 == 1) ? 0x1 : 0x0))
   t63 = (v7247 ^ v7245)
   t64 = (v7249 * v7245)
   t65 = (v7260 >> 0x3c)
   t66 = (v7269 >> 0x20)
   t67 = (v7271 >> (zext<64>(extract<7:0>(v7262)) & 0x3f))
   t68 = (v7278 ^ v7256)
   t69 = (v7285 * v7245)
   t70 = (v7292 ^ v7050)
   t71 = concat(0x0, ((v7311 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v7317)
   t73 = (v7221 * v7325)
   t74 = (v7719 - v7597)
   t75 = (v7729 + v7597)
   t76 = (v7712 - v7733)
   t77 = (v7749 + v7741)
   t78 = (v7759 + v7733)
   t79 = (v7886 - v7763)
   t80 = (v7900 - v7763)
   t81 = (v7918 + v7910)
   t82 = (v7930 ^ v7928)
   t83 = (v7932 * v7928)
   t84 = (v7943 >> 0x3c)
   t85 = (v7952 >> 0x20)
   t86 = (v7954 >> (zext<64>(extract<7:0>(v7945)) & 0x3f))
   t87 = (v7961 ^ v7939)
   t88 = (v7977 ^ v7975)
   t89 = (v7979 * v7975)
   t90 = (v7990 >> 0x3c)
   t91 = (v7999 >> 0x20)
   t92 = (v8001 >> (zext<64>(extract<7:0>(v7992)) & 0x3f))
   t93 = (v7968 * v7928)
   t94 = (v8008 ^ v7986)
   t95 = (v8019 * v7975)
   t96 = (v8026 ^ v8015)
   t97 = (v8039 ^ v8037)
   t98 = (v8041 * v8037)
   t99 = (v8052 >> 0x3c)
  t100 = (v8061 >> 0x20)
  t101 = (v8063 >> (zext<64>(extract<7:0>(v8054)) & 0x3f))
  t102 = (v8077 ^ v8030)
  t103 = (v8070 ^ v8048)
  t104 = (v8086 * v8037)
  t105 = (v8093 ^ v8015)
  t106 = (v8104 ^ v8097)
  t107 = (v8106 | v8079)
  t108 = (v8122 ^ v8120)
  t109 = (v8124 * v8120)
  t110 = (v8135 >> 0x3c)
  t111 = (v8144 >> 0x20)
  t112 = (v8146 >> (zext<64>(extract<7:0>(v8137)) & 0x3f))
  t113 = (v8153 ^ v8131)
  t114 = (v8160 * v8120)
  t115 = (v8167 ^ v8015)
  t116 = (v8178 ^ v8171)
  t117 = (v8210 - v8202)
  t118 = (v8180 | v8113)
  t119 = concat(0x0, ((v8238 == 1) ? 0x1 : 0x0))
  t120 = (v6963 ^ v8244)
  t121 = (v8246 * v8244)
  t122 = (v8257 >> 0x3c)
  t123 = (v8266 >> 0x20)
  t124 = (v8268 >> (zext<64>(extract<7:0>(v8259)) & 0x3f))
  t125 = (v8275 ^ v8253)
  t126 = (v8289 * v8244)
  t127 = (v8296 ^ v8015)
  t128 = (v8318 - v7763)
  t129 = (v8352 + v8344)
  t130 = (v8202 + v2792)
  t131 = (v8401 + v8403)
  t132 = (v8403 + v3052)
  t133 = (v8405 - v8427)
  t134 = (v8413 - v8427)
  t135 = (v8427 + v8441)
  t136 = (v8445 - v8441)
  t137 = (v8425 - v8453)
  t138 = (v8477 + v8453)
  t139 = (v8561 + v8553)
  t140 = (v8616 - v8609)
  t141 = (v8626 + v8618)
  t142 = (v8638 + v8694)
  t143 = (v8737 - v8719)
  t144 = (v8739 + v8747)
  t145 = (0x45ad1 + (v9767 + v9769))
  t146 = (v8757 + v9226)
  t147 = (v10044 - v10046)
  t148 = (v10048 + v10056)
  t149 = (v10075 - v7201)
  t150 = (v10091 * v10093)
  t151 = (v10099 + v10095)
  t152 = (v10046 + v10113)
  t153 = (v10068 - v10117)
  t154 = (v10135 + v10125)
  t155 = (v10113 + v10147)
  t156 = (v10147 + v10133)
  t157 = (v10058 - v10151)
  t158 = (v10191 - v10183)
  t159 = (v10151 + v9226)
  t160 = (v10087 + v7201)
  t161 = (v10276 - v10268)
  t162 = (v10290 - v10268)
  t163 = (v10308 + v10300)
  t164 = (v10322 - v10268)
  t165 = (v10348 + v10340)
  t166 = (v10268 + v2792)
  t167 = (v10382 + v10374)
  t168 = (v9767 * v10093)
  t169 = (v10095 - v10109)
  t170 = (v10429 + v10421)
  t171 = (v10421 - v10439)
  t172 = (v10443 + v10451)
  t173 = (v10467 + v10459)
  t174 = (v10489 + v10481)
  t175 = (v10503 + v10451)
  t176 = (v10417 + v3013)
  t177 = (v10523 + v10109)
  t178 = (v10531 + v10439)
  t179 = (v10579 + v10571)
  t180 = (v10581 + v9771)
  t181 = (v10751 * v10749)
  t182 = (v10757 >> 0x20)
  t183 = (v10766 >> 0x3c)
  t184 = (v10759 >> (zext<64>(extract<7:0>(v10768)) & 0x3f))
  t185 = (v10775 ^ v10753)
  t186 = (v10782 * v10749)
  t187 = (v10789 ^ v10747)
  t188 = (v10800 * v10793)
  t189 = (v10806 ^ v10747)
  t190 = (v10808 ^ v10802)
  t191 = (v10822 * v10793)
  t192 = (v10828 ^ v10824)
  t193 = (v10837 * v10793)
  t194 = (v10843 - v10839)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2805)
  t280 = extract<55:48>(v2805)
  t281 = extract<47:40>(v2805)
  t282 = extract<39:32>(v2805)
  t283 = extract<31:24>(v2805)
  t284 = extract<23:16>(v2805)
  t285 = extract<15:8>(v2805)
  t286 = extract<63:56>(v2969)
  t287 = extract<55:48>(v2969)
  t288 = extract<47:40>(v2969)
  t289 = extract<39:32>(v2969)
  t290 = extract<31:24>(v2969)
  t291 = extract<23:16>(v2969)
  t292 = extract<15:8>(v2969)
  t293 = extract<63:56>(v2987)
  t294 = extract<55:48>(v2987)
  t295 = extract<47:40>(v2987)
  t296 = extract<39:32>(v2987)
  t297 = extract<31:24>(v2987)
  t298 = extract<23:16>(v2987)
  t299 = extract<15:8>(v2987)
  t300 = extract<63:56>(v3026)
  t301 = extract<55:48>(v3026)
  t302 = extract<47:40>(v3026)
  t303 = extract<39:32>(v3026)
  t304 = extract<31:24>(v3026)
  t305 = extract<23:16>(v3026)
  t306 = extract<15:8>(v3026)
  t307 = extract<63:56>(v3052)
  t308 = extract<55:48>(v3052)
  t309 = extract<47:40>(v3052)
  t310 = extract<39:32>(v3052)
  t311 = extract<31:24>(v3052)
  t312 = extract<23:16>(v3052)
  t313 = extract<15:8>(v3052)
  t314 = extract<63:56>(v3078)
  t315 = extract<55:48>(v3078)
  t316 = extract<47:40>(v3078)
  t317 = extract<39:32>(v3078)
  t318 = extract<31:24>(v3078)
  t319 = extract<23:16>(v3078)
  t320 = extract<15:8>(v3078)
  t321 = extract<63:56>(v3277)
  t322 = extract<55:48>(v3277)
  t323 = extract<47:40>(v3277)
  t324 = extract<39:32>(v3277)
  t325 = extract<31:24>(v3277)
  t326 = extract<23:16>(v3277)
  t327 = extract<15:8>(v3277)
  t328 = extract<63:56>(v7201)
  t329 = extract<55:48>(v7201)
  t330 = extract<47:40>(v7201)
  t331 = extract<39:32>(v7201)
  t332 = extract<31:24>(v7201)
  t333 = extract<23:16>(v7201)
  t334 = extract<15:8>(v7201)
  t335 = (v7296 - v7303)
  t336 = (extract<31:0>(v7315) & extract<31:0>(v7243))
  t337 = extract<63:56>(v7318)
  t338 = extract<55:48>(v7318)
  t339 = extract<47:40>(v7318)
  t340 = extract<39:32>(v7318)
  t341 = extract<31:24>(v7317)
  t342 = extract<23:16>(v7317)
  t343 = extract<15:8>(v7317)
  t344 = extract<63:56>(v8300)
  t345 = extract<55:48>(v8300)
  t346 = extract<47:40>(v8300)
  t347 = extract<39:32>(v8300)
  t348 = extract<31:24>(v8300)
  t349 = extract<23:16>(v8300)
  t350 = extract<15:8>(v8300)
  t351 = extract<63:56>(v8382)
  t352 = extract<55:48>(v8382)
  t353 = extract<47:40>(v8382)
  t354 = extract<39:32>(v8382)
  t355 = extract<31:24>(v8382)
  t356 = extract<23:16>(v8382)
  t357 = extract<15:8>(v8382)
  t358 = extract<63:56>(v8586)
  t359 = extract<55:48>(v8586)
  t360 = extract<47:40>(v8586)
  t361 = extract<39:32>(v8586)
  t362 = extract<31:24>(v8586)
  t363 = extract<23:16>(v8586)
  t364 = extract<15:8>(v8586)
  t365 = extract<63:56>(v8698)
  t366 = extract<55:48>(v8698)
  t367 = extract<47:40>(v8698)
  t368 = extract<39:32>(v8698)
  t369 = extract<31:24>(v8698)
  t370 = extract<23:16>(v8698)
  t371 = extract<15:8>(v8698)
  t372 = extract<63:56>(v8757)
  t373 = extract<55:48>(v8757)
  t374 = extract<47:40>(v8757)
  t375 = extract<39:32>(v8757)
  t376 = extract<31:24>(v8757)
  t377 = extract<23:16>(v8757)
  t378 = extract<15:8>(v8757)
  t379 = extract<63:56>((v8757 + v9226))
  t380 = extract<55:48>((v8757 + v9226))
  t381 = extract<47:40>((v8757 + v9226))
  t382 = extract<39:32>((v8757 + v9226))
  t383 = extract<31:24>((v8757 + v9226))
  t384 = extract<23:16>((v8757 + v9226))
  t385 = extract<15:8>((v8757 + v9226))
  t386 = extract<63:56>(v9771)
  t387 = extract<55:48>(v9771)
  t388 = extract<47:40>(v9771)
  t389 = extract<39:32>(v9771)
  t390 = extract<31:24>(v9771)
  t391 = extract<23:16>(v9771)
  t392 = extract<15:8>(v9771)
  t393 = extract<63:56>(v9797)
  t394 = extract<55:48>(v9797)
  t395 = extract<47:40>(v9797)
  t396 = extract<39:32>(v9797)
  t397 = extract<31:24>(v9797)
  t398 = extract<23:16>(v9797)
  t399 = extract<15:8>(v9797)
  t400 = extract<63:56>(v9810)
  t401 = extract<55:48>(v9810)
  t402 = extract<47:40>(v9810)
  t403 = extract<39:32>(v9810)
  t404 = extract<31:24>(v9810)
  t405 = extract<23:16>(v9810)
  t406 = extract<15:8>(v9810)
  t407 = extract<63:56>(v9823)
  t408 = extract<55:48>(v9823)
  t409 = extract<47:40>(v9823)
  t410 = extract<39:32>(v9823)
  t411 = extract<31:24>(v9823)
  t412 = extract<23:16>(v9823)
  t413 = extract<15:8>(v9823)
  t414 = extract<63:56>(v10249)
  t415 = extract<55:48>(v10249)
  t416 = extract<47:40>(v10249)
  t417 = extract<39:32>(v10249)
  t418 = extract<31:24>(v10249)
  t419 = extract<23:16>(v10249)
  t420 = extract<15:8>(v10249)
  t421 = extract<63:56>(v10398)
  t422 = extract<55:48>(v10398)
  t423 = extract<47:40>(v10398)
  t424 = extract<39:32>(v10398)
  t425 = extract<31:24>(v10398)
  t426 = extract<23:16>(v10398)
  t427 = extract<15:8>(v10398)
  t428 = extract<63:56>(v10643)
  t429 = extract<55:48>(v10643)
  t430 = extract<47:40>(v10643)
  t431 = extract<39:32>(v10643)
  t432 = extract<31:24>(v10643)
  t433 = extract<23:16>(v10643)
  t434 = extract<15:8>(v10643)
  t435 = extract<63:56>(v10675)
  t436 = extract<55:48>(v10675)
  t437 = extract<47:40>(v10675)
  t438 = extract<39:32>(v10675)
  t439 = extract<31:24>(v10675)
  t440 = extract<23:16>(v10675)
  t441 = extract<15:8>(v10675)
  t442 = extract<63:56>(v10673)
  t443 = extract<55:48>(v10673)
  t444 = extract<47:40>(v10673)
  t445 = extract<39:32>(v10673)
  t446 = extract<31:24>(v10673)
  t447 = extract<23:16>(v10673)
  t448 = extract<15:8>(v10673)
  t449 = extract<7:0>(v10839)
  t450 = (0x2 * extract<7:0>(v10839))
  t451 = (0x3 * extract<7:0>(v10839))
  t452 = (0x4 * extract<7:0>(v10839))
  t453 = (0x5 * extract<7:0>(v10839))
  t454 = (0x6 * extract<7:0>(v10839))
  t455 = (0x7 * extract<7:0>(v10839))
  t456 = (0x8 * extract<7:0>(v10839))
  t457 = (0x9 * extract<7:0>(v10839))
  t458 = (0xa * extract<7:0>(v10839))
  t459 = (0xb * extract<7:0>(v10839))
  t460 = (0xc * extract<7:0>(v10839))
  t461 = (0xd * extract<7:0>(v10839))
  t462 = (0xe * extract<7:0>(v10839))
  t463 = (0xf * extract<7:0>(v10839))
  t464 = (0x10 * extract<7:0>(v10839))
  t465 = (0x11 * extract<7:0>(v10839))
  t466 = (0x12 * extract<7:0>(v10839))
  t467 = (0x13 * extract<7:0>(v10839))
  t468 = (0x14 * extract<7:0>(v10839))
  t469 = (0x15 * extract<7:0>(v10839))
  t470 = (0x16 * extract<7:0>(v10839))
  t471 = (0x17 * extract<7:0>(v10839))
  t472 = (0x18 * extract<7:0>(v10839))
  t473 = (0x19 * extract<7:0>(v10839))
  t474 = (0x1a * extract<7:0>(v10839))
  t475 = (0x1b * extract<7:0>(v10839))
  t476 = (0x1c * extract<7:0>(v10839))
  t477 = (0x1d * extract<7:0>(v10839))
  t478 = (0x1e * extract<7:0>(v10839))
  t479 = (0x1f * extract<7:0>(v10839))
  t480 = (0x20 * extract<7:0>(v10839))
  t481 = (0x21 * extract<7:0>(v10839))
  t482 = (0x22 * extract<7:0>(v10839))
  t483 = (0x23 * extract<7:0>(v10839))
  t484 = (0x24 * extract<7:0>(v10839))
  t485 = (0x25 * extract<7:0>(v10839))
  t486 = (0x26 * extract<7:0>(v10839))
  t487 = (0x27 * extract<7:0>(v10839))
  t488 = (0x28 * extract<7:0>(v10839))
  t489 = (0x29 * extract<7:0>(v10839))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414ca30a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14219eb01: mov rbp, rsp
    rbp = v2770;

    // 0x14219eb0b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14219eb16: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14219eb28: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14219eb30: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14219eb3f: sub rdx, rcx
    rdx = t1;

    // 0x14219eb55: mov rdi, rsi
    rdi = v2862;

    // 0x14219eb86: mov r9, rsi
    r9 = v2924;

    // 0x14219ebaa: or r9, rdi
    r9 = v2926;

    // 0x14219ebad: imul rdx, r9
    rdx = v2837;

    // 0x14219ebb1: xor rsi, qword ptr [r12 + 0x100]
    rsi = t2;

    // 0x14219ebc0: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14219ebcc: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14219ebd8: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14219ebe7: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14219ebf3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14219ebff: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x14219ec1d: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14219ec2c: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14219ec49: sub r8, rdx
    r8 = t3;

    // 0x14219ec4c: add rax, r8
    rax = t4;

    // 0x14219ec59: mov r14, rcx
    r14 = v3093;

    // 0x14219ec5c: mov rdx, rcx
    rdx = v3093;

    // 0x14219ec5f: xor r14, rbx
    r14 = v3122;

    // 0x14219ec66: mov rcx, r14
    rcx = v3135;

    // 0x14219ec6d: mov r11, r14
    r11 = v3135;

    // 0x14219ec81: add r10, rax
    r10 = t5;

    // 0x14219ec95: mov rbx, rdx
    rbx = v3126;

    // 0x14219ec98: xor rbx, rax
    rbx = v3185;

    // 0x14219ec9f: mov rcx, rbx
    rcx = v3196;

    // 0x14219eca6: mov rdi, rbx
    rdi = v3196;

    // 0x14219ecdf: add rsi, rcx
    rsi = t6;

    // 0x14219ed0f: mov rbx, rdx
    rbx = v3126;

    // 0x14219ed12: mov rsi, rdx
    rsi = v3126;

    // 0x14219ed1c: xor rbx, r11
    rbx = v3332;

    // 0x14219ed23: mov rcx, rbx
    rcx = v3356;

    // 0x14219ed2a: mov r14, rbx
    r14 = v3356;

    // 0x14219ed60: or rcx, rax
    rcx = v3312;

    // 0x14219ed70: mov r11, rsi
    r11 = v3336;

    // 0x14219ed73: xor r11, rax
    r11 = v3459;

    // 0x14219ed7a: mov rcx, r11
    rcx = v3470;

    // 0x14219ed81: mov r14, r11
    r14 = v3470;

    // 0x14219edb8: imul r10, rax
    r10 = v3166;

    // 0x14219edbc: mov rdx, rax
    rdx = v3551;

    // 0x14219edd0: mov rax, r14
    rax = v3568;

    // 0x14219edd3: sub rax, r10
    rax = t7;

    // 0x14219edd6: add r10, rdi
    r10 = t8;

    // 0x14219edd9: imul rax, r9
    rax = v3578;

    // 0x14219edf5: add rax, r8
    rax = t9;

    // 0x14219ee02: add rcx, rax
    rcx = t10;

    // 0x14219ee05: imul rcx, rdx
    rcx = v3630;

    // 0x14219ee09: mov rax, r14
    rax = v3568;

    // 0x14219ee0c: sub rax, rcx
    rax = t11;

    // 0x14219ee0f: add rcx, rdi
    rcx = t12;

    // 0x14219ee12: imul rax, r9
    rax = v3644;

    // 0x14219ee27: add rax, r8
    rax = t13;

    // 0x14219ee34: add rcx, rax
    rcx = t14;

    // 0x14219ee37: imul rcx, rdx
    rcx = v3685;

    // 0x14219ee3b: mov rax, r14
    rax = v3568;

    // 0x14219ee3e: sub rax, rcx
    rax = t15;

    // 0x14219ee41: add rcx, rdi
    rcx = t16;

    // 0x14219ee44: imul rax, r9
    rax = v3699;

    // 0x14219ee58: add rax, r8
    rax = t17;

    // 0x14219ee65: add rcx, rax
    rcx = t18;

    // 0x14219ee68: imul rcx, rdx
    rcx = v3740;

    // 0x14219ee6c: mov rax, r14
    rax = v3568;

    // 0x14219ee6f: sub rax, rcx
    rax = t19;

    // 0x14219ee72: add rcx, rdi
    rcx = t20;

    // 0x14219ee75: imul rax, r9
    rax = v3754;

    // 0x14219ee80: mov rax, rdx
    rax = v3562;

    // 0x14219ee83: imul rax, r8
    rax = v3106;

    // 0x14219ee87: mov rcx, r14
    rcx = v3568;

    // 0x14219ee8a: sub rcx, rax
    rcx = t21;

    // 0x14219ee8d: add rax, rdi
    rax = t22;

    // 0x14219ee90: imul rcx, r9
    rcx = v3795;

    // 0x14219ee9e: mov rcx, r13
    rcx = v3000;

    // 0x14219eeb4: mov r11, rcx
    r11 = v3830;

    // 0x14219eec4: imul rcx, rdx
    rcx = v3859;

    // 0x14219eec8: mov rax, r14
    rax = v3568;

    // 0x14219eed1: imul rax, r9
    rax = v3873;

    // 0x14219eeec: add rax, r8
    rax = t23;

    // 0x14219eef9: add rcx, rax
    rcx = t24;

    // 0x14219eefc: imul rcx, rdx
    rcx = v3925;

    // 0x14219ef00: mov rax, r14
    rax = v3568;

    // 0x14219ef03: sub rax, rcx
    rax = t25;

    // 0x14219ef06: add rcx, rdi
    rcx = t26;

    // 0x14219ef09: imul rax, r9
    rax = v3939;

    // 0x14219ef35: imul rcx, rdx
    rcx = v4002;

    // 0x14219ef39: mov rax, r14
    rax = v3568;

    // 0x14219ef42: imul rax, r9
    rax = v4016;

    // 0x14219ef7c: mov rcx, r15
    rcx = v2833;

    // 0x14219efe8: imul r15, rdx
    r15 = v4131;

    // 0x14219efec: mov r11, r14
    r11 = v3568;

    // 0x14219effc: mov r8, qword ptr [rbp - 0x20]
    r8 = v2958;

    // 0x14219f000: imul r11, r8
    r11 = v4275;

    // 0x14219f004: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2833;

    // 0x14219f014: imul r9, rdx
    r9 = v4158;

    // 0x14219f018: mov r10, r14
    r10 = v3568;

    // 0x14219f025: imul r10, r8
    r10 = v4322;

    // 0x14219f029: mov r9, r8
    r9 = v4293;

    // 0x14219f0a0: mov r11, qword ptr [rbp - 0x68]
    r11 = v2833;

    // 0x14219f0a7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3855;

    // 0x14219f0bb: imul r12, qword ptr [rbp - 0x18]
    r12 = v4564;

    // 0x14219f0c3: imul r14, r9
    r14 = v4576;

    // 0x14219f0c7: mov rax, qword ptr [rbp - 0x60]
    rax = v3774;

    // 0x14219f0ce: mov rsi, qword ptr [rbp - 8]
    rsi = v2818;

    // 0x14219f0d9: mov rdx, rax
    rdx = v4588;

    // 0x14219f119: mov rcx, rsi
    rcx = v4663;

    // 0x14219f11f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4330;

    // 0x14219f150: mov r10, r11
    r10 = v4543;

    // 0x14219f156: mov rsi, rdx
    rsi = v4786;

    // 0x14219f17a: mov r11, qword ptr [rbp - 0x40]
    r11 = v3000;

    // 0x14219f19c: mov rdx, rdi
    rdx = v4861;

    // 0x14219f19f: imul rdx, rsi
    rdx = v4869;

    // 0x14219f1ba: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4820;

    // 0x14219f1d0: sub rdi, rsi
    rdi = v4932;

    // 0x14219f1d3: add r9, rsi
    r9 = v4948;

    // 0x14219f1db: add r9, rdi
    r9 = v4968;

    // 0x14219f1de: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3815;

    // 0x14219f1e8: mov rax, qword ptr [rbp - 0xe0]
    rax = v3598;

    // 0x14219f1f6: mov rdx, rax
    rdx = v4992;

    // 0x14219f20a: mov rdi, rax
    rdi = v5025;

    // 0x14219f2c8: mov r14, r10
    r14 = v4784;

    // 0x14219f2cb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4832;

    // 0x14219f2df: mov rdx, rsi
    rdx = v5315;

    // 0x14219f2e2: mov rdi, rsi
    rdi = v5315;

    // 0x14219f2e5: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5323;

    // 0x14219f2ea: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4877;

    // 0x14219f2f7: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5284;

    // 0x14219f302: mov r10, qword ptr [rbp - 0x40]
    r10 = v3000;

    // 0x14219f30c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2894;

    // 0x14219f314: sub rdi, rsi
    rdi = v5369;

    // 0x14219f317: add r11, rsi
    r11 = v5387;

    // 0x14219f31f: add r11, rdi
    r11 = v5409;

    // 0x14219f329: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3970;

    // 0x14219f35a: mov r15, rdx
    r15 = v5395;

    // 0x14219f366: mov r11, rcx
    r11 = v5505;

    // 0x14219f3b1: mov rcx, r10
    rcx = v5377;

    // 0x14219f3d5: mov r11, rcx
    r11 = v5654;

    // 0x14219f3d8: mov rbx, rcx
    rbx = v5654;

    // 0x14219f3db: xor r11, rax
    r11 = v5656;

    // 0x14219f3e2: mov rcx, r11
    rcx = v5669;

    // 0x14219f3e9: mov r13, r11
    r13 = v5669;

    // 0x14219f3f0: shr r13, cl
    r13 = v5684;

    // 0x14219f3fd: mov r10, rbx
    r10 = v5660;

    // 0x14219f400: mov r12, rbx
    r12 = v5660;

    // 0x14219f403: xor r10, rdx
    r10 = v5698;

    // 0x14219f40a: mov rcx, r10
    rcx = v5711;

    // 0x14219f411: mov rbx, r10
    rbx = v5711;

    // 0x14219f418: shr rbx, cl
    rbx = v5726;

    // 0x14219f443: mov r10, r12
    r10 = v5702;

    // 0x14219f44a: xor r10, rdx
    r10 = v5778;

    // 0x14219f451: mov rcx, r10
    rcx = v5800;

    // 0x14219f458: mov r11, r10
    r11 = v5800;

    // 0x14219f480: mov r10, r15
    r10 = v5501;

    // 0x14219f49d: or rcx, rax
    rcx = v5771;

    // 0x14219f4a0: mov rax, qword ptr [rbp - 8]
    rax = v5025;

    // 0x14219f4b9: mov rdi, r12
    rdi = v5702;

    // 0x14219f4bc: xor rdi, rdx
    rdi = v5913;

    // 0x14219f4c3: mov rcx, rdi
    rcx = v5924;

    // 0x14219f4ca: mov r8, rdi
    r8 = v5924;

    // 0x14219f507: imul rsi, rax
    rsi = v5646;

    // 0x14219f522: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3000;

    // 0x14219f52c: mov rsi, rax
    rsi = v6046;

    // 0x14219f551: mov r15, qword ptr [rbp - 0x10]
    r15 = v4786;

    // 0x14219f555: imul rsi, r15
    rsi = v6054;

    // 0x14219f559: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6075;

    // 0x14219f56b: mov r12, r10
    r12 = v5867;

    // 0x14219f57e: sub rax, rcx
    rax = v6140;

    // 0x14219f591: add rsi, rcx
    rsi = v6166;

    // 0x14219f594: mov r13, qword ptr [rbp - 0x48]
    r13 = v2862;

    // 0x14219f59c: add rsi, rdx
    rsi = v6174;

    // 0x14219f5a6: mov r11, qword ptr [rbp - 0x70]
    r11 = v3039;

    // 0x14219f5aa: mov rax, r11
    rax = v6207;

    // 0x14219f5da: add rax, rcx
    rax = v6220;

    // 0x14219f608: mov rdx, rax
    rdx = v6239;

    // 0x14219f613: mov r8, rax
    r8 = v6239;

    // 0x14219f64a: mov rsi, rax
    rsi = v6239;

    // 0x14219f6c0: imul rdi, r15
    rdi = v6594;

    // 0x14219f6d4: mov r9, rdx
    r9 = v6560;

    // 0x14219f6e7: mov rsi, r11
    rsi = v6207;

    // 0x14219f6f8: mov rax, rsi
    rax = v6645;

    // 0x14219f6fe: mov rcx, rax
    rcx = v6656;

    // 0x14219f713: mov rdx, r11
    rdx = v6207;

    // 0x14219f720: mov r15, r11
    r15 = v6207;

    // 0x14219f73a: mov r14, r9
    r14 = v6623;

    // 0x14219f741: add rsi, r8
    rsi = v6724;

    // 0x14219f744: add rax, rcx
    rax = v6661;

    // 0x14219f756: add r9, r9
    r9 = v6765;

    // 0x14219f763: lea rcx, [rax + r10]
    rcx = v6780;

    // 0x14219f767: mov r11, rcx
    r11 = v6782;

    // 0x14219f76a: sub rcx, r9
    rcx = v6782;

    // 0x14219f770: mov r9, rax
    r9 = v6747;

    // 0x14219f7bb: sub r9, r8
    r9 = v6920;

    // 0x14219f7be: mov rbx, r13
    rbx = v6182;

    // 0x14219f7c5: add r9, rsi
    r9 = v6739;

    // 0x14219f7d9: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2987;

    // 0x14219f7e0: mov rsi, r13
    rsi = v6963;

    // 0x14219f7e3: xor rsi, rax
    rsi = t27;

    // 0x14219f7e6: imul rsi, rax
    rsi = t28;

    // 0x14219f7ea: mov rcx, rsi
    rcx = v6974;

    // 0x14219f7ed: shr rcx, 0x3c
    rcx = t29;

    // 0x14219f7f1: mov rdx, rsi
    rdx = v6974;

    // 0x14219f7f4: shr rdx, 0x20
    rdx = t30;

    // 0x14219f7f8: shr rdx, cl
    rdx = t31;

    // 0x14219f7fb: xor rdx, rsi
    rdx = t32;

    // 0x14219f808: mov rdi, r13
    rdi = v6963;

    // 0x14219f80b: xor rdi, rsi
    rdi = t33;

    // 0x14219f80e: imul rdi, rsi
    rdi = t34;

    // 0x14219f812: mov rcx, rdi
    rcx = v7021;

    // 0x14219f815: shr rcx, 0x3c
    rcx = t35;

    // 0x14219f819: mov r8, rdi
    r8 = v7021;

    // 0x14219f81c: shr r8, 0x20
    r8 = t36;

    // 0x14219f820: shr r8, cl
    r8 = t37;

    // 0x14219f823: imul rdx, rax
    rdx = t38;

    // 0x14219f827: xor r8, rdi
    r8 = t39;

    // 0x14219f82a: imul r8, rsi
    r8 = t40;

    // 0x14219f82e: mov r9, r8
    r9 = v7061;

    // 0x14219f83b: mov rsi, r13
    rsi = v6963;

    // 0x14219f83e: xor rsi, rax
    rsi = t41;

    // 0x14219f841: imul rsi, rax
    rsi = t42;

    // 0x14219f845: mov rcx, rsi
    rcx = v7078;

    // 0x14219f848: shr rcx, 0x3c
    rcx = t43;

    // 0x14219f84c: mov r8, rsi
    r8 = v7078;

    // 0x14219f84f: shr r8, 0x20
    r8 = t44;

    // 0x14219f853: shr r8, cl
    r8 = t45;

    // 0x14219f856: xor r8, rsi
    r8 = t46;

    // 0x14219f859: imul r8, rax
    r8 = t47;

    // 0x14219f85d: xor r8, rdx
    r8 = t48;

    // 0x14219f86a: xor rdi, r8
    rdi = t49;

    // 0x14219f877: mov rsi, r13
    rsi = v6963;

    // 0x14219f87a: xor rsi, rax
    rsi = t50;

    // 0x14219f87d: imul rsi, rax
    rsi = t51;

    // 0x14219f881: mov rcx, rsi
    rcx = v7145;

    // 0x14219f884: shr rcx, 0x3c
    rcx = t52;

    // 0x14219f888: mov r8, rsi
    r8 = v7145;

    // 0x14219f88b: shr r8, 0x20
    r8 = t53;

    // 0x14219f88f: shr r8, cl
    r8 = t54;

    // 0x14219f892: xor r8, rsi
    r8 = t55;

    // 0x14219f895: imul r8, rax
    r8 = t56;

    // 0x14219f899: xor r8, rdx
    r8 = t57;

    // 0x14219f8a6: xor rcx, r8
    rcx = t58;

    // 0x14219f8a9: xor r9, rdx
    r9 = t59;

    // 0x14219f8ba: add rax, r9
    rax = t60;

    // 0x14219f8bf: or rcx, rdi
    rcx = t61;

    // 0x14219f8c2: sete sil
    rsi = t62;

    // 0x14219f8d0: mov r8, r13
    r8 = v6963;

    // 0x14219f8d3: xor r8, rdi
    r8 = t63;

    // 0x14219f8d6: imul r8, rdi
    r8 = t64;

    // 0x14219f8da: mov rcx, r8
    rcx = v7256;

    // 0x14219f8dd: shr rcx, 0x3c
    rcx = t65;

    // 0x14219f8e1: mov r9, r8
    r9 = v7256;

    // 0x14219f8e4: shr r9, 0x20
    r9 = t66;

    // 0x14219f8e8: shr r9, cl
    r9 = t67;

    // 0x14219f8eb: xor r9, r8
    r9 = t68;

    // 0x14219f8ee: imul r9, rdi
    r9 = t69;

    // 0x14219f8f2: xor r9, rdx
    r9 = t70;

    // 0x14219f907: sete cl
    rcx = t71;

    // 0x14219f90a: and ecx, esi
    rcx = t72;

    // 0x14219f90c: mov r10, rcx
    r10 = v7318;

    // 0x14219f920: mov rdi, r15
    rdi = v6703;

    // 0x14219f923: xor rdi, rsi
    rdi = v7338;

    // 0x14219f92a: mov rcx, rdi
    rcx = v7349;

    // 0x14219f931: mov rdx, rdi
    rdx = v7349;

    // 0x14219f948: mov r9, r15
    r9 = v6703;

    // 0x14219f94b: xor r9, r8
    r9 = v7385;

    // 0x14219f952: mov rcx, r9
    rcx = v7396;

    // 0x14219f959: mov rdi, r9
    rdi = v7396;

    // 0x14219f97b: mov r8, r15
    r8 = v6703;

    // 0x14219f97e: xor r8, rsi
    r8 = v7447;

    // 0x14219f985: mov rcx, r8
    rcx = v7458;

    // 0x14219f98c: mov r9, r8
    r9 = v7458;

    // 0x14219f9c7: mov r8, r15
    r8 = v6703;

    // 0x14219f9ca: xor r8, rdi
    r8 = v7530;

    // 0x14219f9d1: mov rcx, r8
    rcx = v7541;

    // 0x14219f9d8: mov r9, r8
    r9 = v7541;

    // 0x14219f9f9: imul rax, r10
    rax = t73;

    // 0x14219fa05: mov r8, rdx
    r8 = v7615;

    // 0x14219fa12: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5702;

    // 0x14219fa16: xor rdi, rdx
    rdi = v7619;

    // 0x14219fa1d: mov rcx, rdi
    rcx = v7630;

    // 0x14219fa24: mov rsi, rdi
    rsi = v7630;

    // 0x14219fa27: mov r9, rdi
    r9 = v7630;

    // 0x14219fa31: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4786;

    // 0x14219fa3f: mov rdi, qword ptr [rbp - 8]
    rdi = v5994;

    // 0x14219fa61: sub rcx, rax
    rcx = t74;

    // 0x14219fa64: imul rcx, r8
    rcx = v7721;

    // 0x14219fa68: add rcx, rax
    rcx = t75;

    // 0x14219fa6b: sub rsi, rcx
    rsi = t76;

    // 0x14219fa78: add rax, rsi
    rax = t77;

    // 0x14219fa7b: imul rax, rdi
    rax = v7751;

    // 0x14219fa7f: add rax, rcx
    rax = t78;

    // 0x14219fa82: mov r12, qword ptr [rbp - 0x68]
    r12 = v2833;

    // 0x14219fa89: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2894;

    // 0x14219fa8f: mov r8, rdx
    r8 = v7777;

    // 0x14219fa96: mov r15, qword ptr [rbp - 0x18]
    r15 = v3562;

    // 0x14219faab: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3126;

    // 0x14219fab2: xor rsi, rdx
    rsi = v7817;

    // 0x14219fab9: mov rcx, rsi
    rcx = v7828;

    // 0x14219fac0: mov rdi, rsi
    rdi = v7828;

    // 0x14219fae9: sub r9, rax
    r9 = t79;

    // 0x14219faf0: mov rcx, rdi
    rcx = v7868;

    // 0x14219faf3: sub rcx, rax
    rcx = t80;

    // 0x14219faf6: sub rcx, r9
    rcx = v7902;

    // 0x14219fb03: add r14, rcx
    r14 = t81;

    // 0x14219fb10: mov r8, r13
    r8 = v6963;

    // 0x14219fb13: xor r8, rdi
    r8 = t82;

    // 0x14219fb16: imul r8, rdi
    r8 = t83;

    // 0x14219fb1a: mov rcx, r8
    rcx = v7939;

    // 0x14219fb1d: shr rcx, 0x3c
    rcx = t84;

    // 0x14219fb21: mov rsi, r8
    rsi = v7939;

    // 0x14219fb24: shr rsi, 0x20
    rsi = t85;

    // 0x14219fb28: shr rsi, cl
    rsi = t86;

    // 0x14219fb2b: xor rsi, r8
    rsi = t87;

    // 0x14219fb38: mov r11, r13
    r11 = v6963;

    // 0x14219fb3b: xor r11, r10
    r11 = t88;

    // 0x14219fb3e: imul r11, r10
    r11 = t89;

    // 0x14219fb42: mov rcx, r11
    rcx = v7986;

    // 0x14219fb45: shr rcx, 0x3c
    rcx = t90;

    // 0x14219fb49: mov r8, r11
    r8 = v7986;

    // 0x14219fb4c: shr r8, 0x20
    r8 = t91;

    // 0x14219fb50: shr r8, cl
    r8 = t92;

    // 0x14219fb53: imul rsi, rdi
    rsi = t93;

    // 0x14219fb57: xor r8, r11
    r8 = t94;

    // 0x14219fb5a: imul r8, r10
    r8 = t95;

    // 0x14219fb5e: xor r8, rsi
    r8 = t96;

    // 0x14219fb6b: mov r10, r13
    r10 = v6963;

    // 0x14219fb6e: xor r10, rdi
    r10 = t97;

    // 0x14219fb71: imul r10, rdi
    r10 = t98;

    // 0x14219fb75: mov rcx, r10
    rcx = v8048;

    // 0x14219fb78: shr rcx, 0x3c
    rcx = t99;

    // 0x14219fb7c: mov r11, r10
    r11 = v8048;

    // 0x14219fb7f: shr r11, 0x20
    r11 = t100;

    // 0x14219fb83: shr r11, cl
    r11 = t101;

    // 0x14219fb90: xor rcx, r8
    rcx = t102;

    // 0x14219fb93: xor r11, r10
    r11 = t103;

    // 0x14219fb96: imul r11, rdi
    r11 = t104;

    // 0x14219fb9a: xor r11, rsi
    r11 = t105;

    // 0x14219fba7: xor r8, r11
    r8 = t106;

    // 0x14219fbaa: or r8, rcx
    r8 = t107;

    // 0x14219fbb7: mov r10, r13
    r10 = v6963;

    // 0x14219fbba: xor r10, rdi
    r10 = t108;

    // 0x14219fbbd: imul r10, rdi
    r10 = t109;

    // 0x14219fbc1: mov rcx, r10
    rcx = v8131;

    // 0x14219fbc4: shr rcx, 0x3c
    rcx = t110;

    // 0x14219fbc8: mov r11, r10
    r11 = v8131;

    // 0x14219fbcb: shr r11, 0x20
    r11 = t111;

    // 0x14219fbcf: shr r11, cl
    r11 = t112;

    // 0x14219fbd2: xor r11, r10
    r11 = t113;

    // 0x14219fbd5: imul r11, rdi
    r11 = t114;

    // 0x14219fbd9: xor r11, rsi
    r11 = t115;

    // 0x14219fbe6: xor rcx, r11
    rcx = t116;

    // 0x14219fbed: mov r10, rbx
    r10 = v6936;

    // 0x14219fbf7: add rdx, rax
    rdx = v7763;

    // 0x14219fc04: sub rdi, rdx
    rdi = t117;

    // 0x14219fc12: or rcx, r8
    rcx = t118;

    // 0x14219fc15: sete r11b
    r11 = t119;

    // 0x14219fc19: mov rbx, r11
    rbx = v8240;

    // 0x14219fc26: xor r13, r8
    r13 = t120;

    // 0x14219fc29: imul r13, r8
    r13 = t121;

    // 0x14219fc2d: mov rcx, r13
    rcx = v8253;

    // 0x14219fc30: shr rcx, 0x3c
    rcx = t122;

    // 0x14219fc34: mov r12, r13
    r12 = v8253;

    // 0x14219fc37: shr r12, 0x20
    r12 = t123;

    // 0x14219fc3b: shr r12, cl
    r12 = t124;

    // 0x14219fc41: xor r12, r13
    r12 = t125;

    // 0x14219fc44: imul r12, r8
    r12 = t126;

    // 0x14219fc48: xor r12, rsi
    r12 = t127;

    // 0x14219fc52: mov rcx, r12
    rcx = v8300;

    // 0x14219fc55: sub rcx, rax
    rcx = t128;

    // 0x14219fc58: sub rcx, r9
    rcx = v8320;

    // 0x14219fc5b: sub rcx, r14
    rcx = v8328;

    // 0x14219fc5e: sub rcx, rdi
    rcx = v8336;

    // 0x14219fc6b: add rax, rcx
    rax = t129;

    // 0x14219fc6e: add rdx, qword ptr [rbp - 0x110]
    rdx = t130;

    // 0x14219fc75: add rdx, rdi
    rdx = v8362;

    // 0x14219fc7c: add rdx, rax
    rdx = v8370;

    // 0x14219fc86: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2969;

    // 0x14219fc8d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3258;

    // 0x14219fc94: add rdx, rdi
    rdx = t131;

    // 0x14219fc97: add rdi, qword ptr [rbp - 0xd0]
    rdi = t132;

    // 0x14219fc9e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7663;

    // 0x14219fca5: mov rax, r9
    rax = v8421;

    // 0x14219fca8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3277;

    // 0x14219fcaf: imul rax, rcx
    rax = v8425;

    // 0x14219fcb3: sub rdx, rax
    rdx = t133;

    // 0x14219fcb6: mov r8, qword ptr [rbp - 8]
    r8 = v7683;

    // 0x14219fcba: imul rdx, r8
    rdx = v8431;

    // 0x14219fcbe: sub rdi, rax
    rdi = t134;

    // 0x14219fcc1: add rax, rdx
    rax = t135;

    // 0x14219fcc4: sub rdi, rdx
    rdi = t136;

    // 0x14219fcc7: sub rcx, rax
    rcx = t137;

    // 0x14219fcca: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3238;

    // 0x14219fcd1: add rsi, rax
    rsi = t138;

    // 0x14219fcd4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7799;

    // 0x14219fcd8: mov rax, rdx
    rax = v8487;

    // 0x14219fcdb: mov r12, qword ptr [rbp - 0x38]
    r12 = v7777;

    // 0x14219fcdf: or rax, r12
    rax = v8491;

    // 0x14219fce6: sub rdi, rax
    rdi = v8461;

    // 0x14219fce9: sub rcx, rax
    rcx = v8469;

    // 0x14219fcec: add rsi, rax
    rsi = v8479;

    // 0x14219fcef: mov rax, rdi
    rax = v8504;

    // 0x14219fcfa: sub rcx, rax
    rcx = v8512;

    // 0x14219fcfd: add rsi, rax
    rsi = v8520;

    // 0x14219fd0a: add rax, rsi
    rax = t139;

    // 0x14219fd15: add rax, rcx
    rax = v8563;

    // 0x14219fd29: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2833;

    // 0x14219fd30: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2805;

    // 0x14219fd34: sub rsi, rax
    rsi = t140;

    // 0x14219fd41: add rcx, rsi
    rcx = t141;

    // 0x14219fd51: mov rax, rbx
    rax = v8282;

    // 0x14219fd54: or rax, r15
    rax = v8220;

    // 0x14219fd5b: or r12, r9
    r12 = v8421;

    // 0x14219fd5e: or rax, r12
    rax = v8666;

    // 0x14219fd64: or rax, rdx
    rax = v8680;

    // 0x14219fd67: imul rcx, rax
    rcx = v8628;

    // 0x14219fd6b: add rsi, rcx
    rsi = t142;

    // 0x14219fd86: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3026;

    // 0x14219fd8a: sub rcx, rdx
    rcx = t143;

    // 0x14219fd97: add rcx, rdx
    rcx = t144;

    // 0x14219fd9a: imul rcx, rax
    rcx = v8749;

    // 0x14219fda2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3774;

    // 0x14219fda6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3598;

    // 0x14219fdb1: mov r13, qword ptr [rbp - 0x58]
    r13 = v3970;

    // 0x14219fdb5: add r15, r13
    r15 = v8778;

    // 0x14219fdbc: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3719;

    // 0x14219fdc3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3815;

    // 0x14219fdca: add r15, r10
    r15 = v8799;

    // 0x14219fdcd: add r15, rdi
    r15 = v8801;

    // 0x14219fdd0: mov r8, qword ptr [rbp - 0x50]
    r8 = v3664;

    // 0x14219fdd8: add rdx, r8
    rdx = v8819;

    // 0x14219fddb: add rdx, r9
    rdx = v8774;

    // 0x14219fdde: mov r11, qword ptr [rbp - 0x100]
    r11 = v3893;

    // 0x14219fde9: mov rax, r13
    rax = v8778;

    // 0x14219fdec: add rcx, r13
    rcx = v8778;

    // 0x14219fdef: add rcx, rdx
    rcx = v8831;

    // 0x14219fdf2: mov rdx, r9
    rdx = v8774;

    // 0x14219fe02: add rax, rax
    rax = v8876;

    // 0x14219fe05: mov rdx, r14
    rdx = v8863;

    // 0x14219fe08: sub rdx, rax
    rdx = v8891;

    // 0x14219fe12: mov r9, qword ptr [rbp - 0x28]
    r9 = v8780;

    // 0x14219fe16: sub r9, rax
    r9 = v8912;

    // 0x14219fe1d: sub r15, rax
    r15 = v8811;

    // 0x14219fe20: sub rcx, rax
    rcx = v8853;

    // 0x14219fe25: add rdx, rdx
    rdx = v8949;

    // 0x14219fe28: mov rsi, r9
    rsi = v8914;

    // 0x14219fe2b: sub rsi, rdx
    rsi = v8964;

    // 0x14219fe32: sub rax, rdx
    rax = v8974;

    // 0x14219fe35: sub r15, rdx
    r15 = v8933;

    // 0x14219fe38: sub rcx, rdx
    rcx = v8941;

    // 0x14219fe45: add rsi, rsi
    rsi = v9011;

    // 0x14219fe4c: sub rax, rsi
    rax = v8976;

    // 0x14219fe4f: sub r15, rsi
    r15 = v8984;

    // 0x14219fe52: sub rcx, rsi
    rcx = v8992;

    // 0x14219fe55: mov r13, rax
    r13 = v9037;

    // 0x14219fe5a: add rax, rax
    rax = v9063;

    // 0x14219fe5d: mov rdx, r15
    rdx = v9045;

    // 0x14219fe60: sub rdx, rax
    rdx = v9078;

    // 0x14219fe63: mov r9, rdx
    r9 = v9080;

    // 0x14219fe69: mov r14, r15
    r14 = v9045;

    // 0x14219fe6c: add r15, r8
    r15 = v8819;

    // 0x14219fe6f: sub rcx, rax
    rcx = v9053;

    // 0x14219fe72: sub r15, rax
    r15 = v9099;

    // 0x14219fe75: add rdx, rdx
    rdx = v9090;

    // 0x14219fe78: sub rcx, rdx
    rcx = v9107;

    // 0x14219fe7b: mov rbx, r15
    rbx = v9115;

    // 0x14219fe7e: sub r15, rdx
    r15 = v9115;

    // 0x14219fe81: mov r10, r15
    r10 = v9141;

    // 0x14219fe87: add r15, r15
    r15 = v9151;

    // 0x14219fe8e: sub rcx, r15
    rcx = v9131;

    // 0x14219fe9a: mov r15, rcx
    r15 = v9177;

    // 0x14219fea2: add rcx, rdx
    rcx = v9204;

    // 0x14219fea5: mov rdx, rcx
    rdx = v9206;

    // 0x14219fea8: sub rcx, rax
    rcx = v9206;

    // 0x14219fec8: mov rax, qword ptr [rbp - 0x30]
    rax = v6623;

    // 0x14219fecc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3039;

    // 0x14219fed7: imul r12, rsi
    r12 = v9273;

    // 0x14219fef3: mov r8, qword ptr [rbp - 0x28]
    r8 = v8914;

    // 0x14219fef7: mov rsi, r8
    rsi = v9328;

    // 0x14219fefd: mov r11, qword ptr [rbp - 0x90]
    r11 = v8966;

    // 0x14219ff1f: mov r13, r9
    r13 = v9088;

    // 0x14219ff2c: mov r9, qword ptr [rbp - 0x50]
    r9 = v9131;

    // 0x14219ff54: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8863;

    // 0x14219ff88: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9382;

    // 0x14219ffb6: mov r8, qword ptr [rbp - 0x168]
    r8 = v5505;

    // 0x14219ffbd: mov r15, qword ptr [rbp - 0x160]
    r15 = v5869;

    // 0x14219ffd9: mov r13, qword ptr [rbp - 0x170]
    r13 = v5421;

    // 0x14219fff2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9429;

    // 0x1421a0006: mov r15, qword ptr [rbp - 0x50]
    r15 = v9472;

    // 0x1421a001a: mov rsi, qword ptr [rbp - 0x158]
    rsi = v6188;

    // 0x1421a0021: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6942;

    // 0x1421a0052: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8382;

    // 0x1421a0059: lea rdx, [r11 + rdx + 0x45ad1]
    rdx = t145;

    // 0x1421a0065: mov r12, qword ptr [rbp - 0x178]
    r12 = v2673;

    // 0x1421a0070: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8586;

    // 0x1421a007c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8698;

    // 0x1421a0088: mov rdx, qword ptr [rbp - 0x80]
    rdx = t146;

    // 0x1421a009e: or rax, rcx
    rax = v9683;

    // 0x1421a00af: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9307;

    // 0x1421a00b3: sub rcx, rdx
    rcx = v9868;

    // 0x1421a00b6: mov r14, qword ptr [rbp - 0x18]
    r14 = v7799;

    // 0x1421a00be: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9292;

    // 0x1421a00c5: add rsi, rcx
    rsi = v9888;

    // 0x1421a00c8: mov rax, qword ptr [rbp - 0x150]
    rax = v6901;

    // 0x1421a00d2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9273;

    // 0x1421a00d9: add rcx, rdx
    rcx = v9872;

    // 0x1421a00e1: sub rdi, rax
    rdi = v9910;

    // 0x1421a00e4: add rcx, rax
    rcx = v9926;

    // 0x1421a00ec: add rcx, rdi
    rcx = v9946;

    // 0x1421a00f7: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3065;

    // 0x1421a0112: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3430;

    // 0x1421a0119: or rdx, qword ptr [rbp - 0x1a0]
    rdx = v3319;

    // 0x1421a0120: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v2924;

    // 0x1421a0127: or rcx, qword ptr [rbp - 0x20]
    rcx = v9998;

    // 0x1421a012b: or rcx, qword ptr [rbp - 0x190]
    rcx = v10000;

    // 0x1421a0132: or rcx, rdx
    rcx = v10007;

    // 0x1421a0135: imul rcx, rax
    rcx = v9981;

    // 0x1421a0148: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3078;

    // 0x1421a014f: mov r9, qword ptr [rbp - 0x78]
    r9 = v8719;

    // 0x1421a0153: sub rdi, r9
    rdi = t147;

    // 0x1421a0160: add rdi, rax
    rdi = t148;

    // 0x1421a017b: sub rsi, qword ptr [rbp - 0x40]
    rsi = t149;

    // 0x1421a017f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7663;

    // 0x1421a0186: imul rsi, r8
    rsi = v10077;

    // 0x1421a0194: mov r13, qword ptr [rbp - 0x140]
    r13 = v7318;

    // 0x1421a019b: imul rcx, r13
    rcx = t150;

    // 0x1421a01a9: add rdx, rcx
    rdx = t151;

    // 0x1421a01ac: imul rdx, r8
    rdx = v10101;

    // 0x1421a01b0: imul r8, rdi
    r8 = v10058;

    // 0x1421a01b4: add r9, r8
    r9 = t152;

    // 0x1421a01b7: sub rax, r9
    rax = t153;

    // 0x1421a01ba: mov r10, r9
    r10 = v10117;

    // 0x1421a01c7: add r9, rax
    r9 = t154;

    // 0x1421a01ca: mov r15, qword ptr [rbp - 8]
    r15 = v7683;

    // 0x1421a01ce: imul r9, r15
    r9 = v10137;

    // 0x1421a01d2: add r8, r9
    r8 = t155;

    // 0x1421a01d5: add r9, r10
    r9 = t156;

    // 0x1421a01d8: sub rdi, r8
    rdi = t157;

    // 0x1421a01db: mov rax, rdi
    rax = v10167;

    // 0x1421a01de: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7777;

    // 0x1421a01e6: add r9, rax
    r9 = v10159;

    // 0x1421a01f3: sub r10, r9
    r10 = t158;

    // 0x1421a01fa: sub rdi, rax
    rdi = v10167;

    // 0x1421a01fd: sub rdi, r10
    rdi = v10205;

    // 0x1421a0205: add r8, qword ptr [rbp - 0xd0]
    r8 = t159;

    // 0x1421a020c: add r8, rax
    r8 = v10225;

    // 0x1421a020f: add r8, r10
    r8 = v10233;

    // 0x1421a0212: add r8, rdi
    r8 = v10241;

    // 0x1421a021d: add rsi, qword ptr [rbp - 0x40]
    rsi = t160;

    // 0x1421a022b: sub rax, rsi
    rax = t161;

    // 0x1421a0232: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7868;

    // 0x1421a0239: sub rdi, rsi
    rdi = t162;

    // 0x1421a023c: sub rdi, rax
    rdi = v10292;

    // 0x1421a0249: add r8, rdi
    r8 = t163;

    // 0x1421a0250: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8300;

    // 0x1421a0257: sub rdi, rsi
    rdi = t164;

    // 0x1421a025a: sub rdi, rax
    rdi = v10324;

    // 0x1421a025d: sub rdi, r8
    rdi = v10332;

    // 0x1421a026a: add r9, rdi
    r9 = t165;

    // 0x1421a026d: add rsi, qword ptr [rbp - 0x110]
    rsi = t166;

    // 0x1421a0274: add rsi, rax
    rsi = v10358;

    // 0x1421a0277: add rsi, r8
    rsi = v10366;

    // 0x1421a0284: add rax, rsi
    rax = t167;

    // 0x1421a0287: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8282;

    // 0x1421a028f: add rax, r9
    rax = v10384;

    // 0x1421a029a: imul r11, r13
    r11 = t168;

    // 0x1421a029e: sub rcx, rdx
    rcx = t169;

    // 0x1421a02ab: add rax, rcx
    rax = t170;

    // 0x1421a02ae: imul rax, r15
    rax = v10431;

    // 0x1421a02b2: sub rcx, rax
    rcx = t171;

    // 0x1421a02bf: lea rsi, [rcx + r8]
    rsi = t172;

    // 0x1421a02c7: sub rcx, rsi
    rcx = v10443;

    // 0x1421a02d4: add r9, rcx
    r9 = t173;

    // 0x1421a02db: sub rcx, r9
    rcx = v10459;

    // 0x1421a02e8: add r10, rcx
    r10 = t174;

    // 0x1421a02f0: sub rcx, r10
    rcx = v10481;

    // 0x1421a02f3: add rcx, r8
    rcx = t175;

    // 0x1421a02fa: add r11, qword ptr [rbp - 0x108]
    r11 = t176;

    // 0x1421a0301: add r11, rdx
    r11 = t177;

    // 0x1421a0304: add r11, rax
    r11 = t178;

    // 0x1421a0307: add r11, rsi
    r11 = v10539;

    // 0x1421a030a: add r11, r9
    r11 = v10547;

    // 0x1421a030d: add r11, r10
    r11 = v10555;

    // 0x1421a0310: add r11, rcx
    r11 = v10563;

    // 0x1421a031d: add rax, r11
    rax = t179;

    // 0x1421a0320: add rax, qword ptr [rbp - 0x60]
    rax = t180;

    // 0x1421a032b: pop rbp
    rbp = v2057;

    // 0x14049bb12: mov rsp, r12
    rsp = v9784;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9797;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9810;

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
    r9 = v9823;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9950;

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
    r10 = v10025;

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
    rdx = v10249;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10679;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10623;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10623;

    // 0x1401b0898: imul rdx, rax
    rdx = t181;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10753;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t182;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10753;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t183;

    // 0x1401b08aa: shr rbx, cl
    rbx = t184;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t185;

    // 0x1401b08b0: imul rbx, rax
    rbx = t186;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t187;

    // 0x1401b08c1: imul rax, rbx
    rax = t188;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t189;

    // 0x1401b08d2: xor rcx, rax
    rcx = t190;

    // 0x1401b08df: imul rax, rbx
    rax = t191;

    // 0x1401b08ed: xor r8, rax
    r8 = t192;

    // 0x1401b08fa: imul rax, rbx
    rax = t193;

    // 0x1401b0905: sub r9, rax
    r9 = t194;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x14041ff1a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414ca31b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414ca32c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14219eb00: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14219eb0f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x33;
    *(uint8_t*)0x7fff001fed26 = 0xd8;
    *(uint8_t*)0x7fff001fed25 = 0x6a;
    *(uint8_t*)0x7fff001fed24 = 0xd3;
    *(uint8_t*)0x7fff001fed23 = 0x3a;
    *(uint8_t*)0x7fff001fed22 = 0xd8;
    *(uint8_t*)0x7fff001fed21 = 0x43;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x14219eb1b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t279;
    *(uint8_t*)0x7fff001fedbe = t280;
    *(uint8_t*)0x7fff001fedbd = t281;
    *(uint8_t*)0x7fff001fedbc = t282;
    *(uint8_t*)0x7fff001fedbb = t283;
    *(uint8_t*)0x7fff001fedba = t284;
    *(uint8_t*)0x7fff001fedb9 = t285;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x14219eb24: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x14219eb4e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4b82d6627d2468b4;

    // 0x14219eb58: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2862;

    // 0x14219eb68: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf3493a2dd1568b10;

    // 0x14219eb6f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2894;

    // 0x14219eb7f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf3493a2dd1568b0f;

    // 0x14219eb89: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2924;

    // 0x14219ebb9: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t286;
    *(uint8_t*)0x7fff001fed5e = t287;
    *(uint8_t*)0x7fff001fed5d = t288;
    *(uint8_t*)0x7fff001fed5c = t289;
    *(uint8_t*)0x7fff001fed5b = t290;
    *(uint8_t*)0x7fff001fed5a = t291;
    *(uint8_t*)0x7fff001fed59 = t292;
    *(uint64_t*)0x7fff001fed58 = v2969;

    // 0x14219ebc5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t293;
    *(uint8_t*)0x7fff001fed96 = t294;
    *(uint8_t*)0x7fff001fed95 = t295;
    *(uint8_t*)0x7fff001fed94 = t296;
    *(uint8_t*)0x7fff001fed93 = t297;
    *(uint8_t*)0x7fff001fed92 = t298;
    *(uint8_t*)0x7fff001fed91 = t299;
    *(uint64_t*)0x7fff001fed90 = v2987;

    // 0x14219ebd4: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3000;

    // 0x14219ebe0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3013;

    // 0x14219ebef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t300;
    *(uint8_t*)0x7fff001fedb6 = t301;
    *(uint8_t*)0x7fff001fedb5 = t302;
    *(uint8_t*)0x7fff001fedb4 = t303;
    *(uint8_t*)0x7fff001fedb3 = t304;
    *(uint8_t*)0x7fff001fedb2 = t305;
    *(uint8_t*)0x7fff001fedb1 = t306;
    *(uint64_t*)0x7fff001fedb0 = v3026;

    // 0x14219ebfb: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3039;

    // 0x14219ec07: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t307;
    *(uint8_t*)0x7fff001fed66 = t308;
    *(uint8_t*)0x7fff001fed65 = t309;
    *(uint8_t*)0x7fff001fed64 = t310;
    *(uint8_t*)0x7fff001fed63 = t311;
    *(uint8_t*)0x7fff001fed62 = t312;
    *(uint8_t*)0x7fff001fed61 = t313;
    *(uint64_t*)0x7fff001fed60 = v3052;

    // 0x14219ec16: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3065;

    // 0x14219ec25: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t314;
    *(uint8_t*)0x7fff001fec86 = t315;
    *(uint8_t*)0x7fff001fec85 = t316;
    *(uint8_t*)0x7fff001fec84 = t317;
    *(uint8_t*)0x7fff001fec83 = t318;
    *(uint8_t*)0x7fff001fec82 = t319;
    *(uint8_t*)0x7fff001fec81 = t320;
    *(uint64_t*)0x7fff001fec80 = v3078;

    // 0x14219ecc4: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3238;

    // 0x14219ecd8: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3258;

    // 0x14219ece2: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t321;
    *(uint8_t*)0x7fff001fed76 = t322;
    *(uint8_t*)0x7fff001fed75 = t323;
    *(uint8_t*)0x7fff001fed74 = t324;
    *(uint8_t*)0x7fff001fed73 = t325;
    *(uint8_t*)0x7fff001fed72 = t326;
    *(uint8_t*)0x7fff001fed71 = t327;
    *(uint64_t*)0x7fff001fed70 = v3277;

    // 0x14219ecfe: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3319;

    // 0x14219ed15: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3126;

    // 0x14219ed3e: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3232;

    // 0x14219ed57: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3430;

    // 0x14219eda1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219eda7: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3534;

    // 0x14219ede1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3598;

    // 0x14219ee7c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3774;

    // 0x14219ee97: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3815;

    // 0x14219eed8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3893;

    // 0x14219ef0d: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2958;

    // 0x14219ef14: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3970;

    // 0x14219ef53: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x13;
    *(uint8_t*)0x7fff001fecb6 = 0x18;
    *(uint8_t*)0x7fff001fecb5 = 0xcc;
    *(uint8_t*)0x7fff001fecb4 = 0xa5;
    *(uint8_t*)0x7fff001fecb3 = 0x57;
    *(uint8_t*)0x7fff001fecb2 = 0x91;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v4038;

    // 0x14219ef67: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x52;
    *(uint8_t*)0x7fff001fecae = 0xc;
    *(uint8_t*)0x7fff001fecad = 0x52;
    *(uint8_t*)0x7fff001fecac = 0xea;
    *(uint8_t*)0x7fff001fecab = 0x53;
    *(uint8_t*)0x7fff001fecaa = 0x39;
    *(uint8_t*)0x7fff001feca9 = 0x1d;
    *(uint64_t*)0x7fff001feca8 = v4058;

    // 0x14219ef6e: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fed1f = 0x52;
    *(uint8_t*)0x7fff001fed1e = 0xc;
    *(uint8_t*)0x7fff001fed1d = 0x52;
    *(uint8_t*)0x7fff001fed1c = 0xea;
    *(uint64_t*)0x7fff001fed18 = v4058;

    // 0x14219ef7f: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x24;
    *(uint8_t*)0x7fff001fedce = 0x82;
    *(uint8_t*)0x7fff001fedcd = 0xc5;
    *(uint8_t*)0x7fff001fedcc = 0x52;
    *(uint8_t*)0x7fff001fedcb = 0xa1;
    *(uint8_t*)0x7fff001fedca = 0xaf;
    *(uint8_t*)0x7fff001fedc9 = 0x2;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x14219ef86: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3855;

    // 0x14219efc0: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3664;

    // 0x14219efd3: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3719;

    // 0x14219efe4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3562;

    // 0x14219f021: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4330;

    // 0x14219f03d: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x14219f05a: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f065: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f084: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f08b: cmp eax, edx
    *(bytes<0>*)<sym> = 0x40a86;

    // 0x14219f107: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f10f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f14d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcb583d76be0b46c;

    // 0x14219f159: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4786;

    // 0x14219f188: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4832;

    // 0x14219f1ad: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4877;

    // 0x14219f20d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5025;

    // 0x14219f24e: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f256: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f27c: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f283: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f322: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0xe1;
    *(uint8_t*)0x7fff001fecc6 = 0x63;
    *(uint8_t*)0x7fff001fecc5 = 0x2e;
    *(uint8_t*)0x7fff001fecc4 = 0x33;
    *(uint8_t*)0x7fff001fecc3 = 0xc0;
    *(uint8_t*)0x7fff001fecc2 = 0x85;
    *(uint8_t*)0x7fff001fecc1 = 0x43;
    *(uint64_t*)0x7fff001fecc0 = v5421;

    // 0x14219f369: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xe0;
    *(uint8_t*)0x7fff001fecca = 0x80;
    *(uint8_t*)0x7fff001fecc9 = 0xfa;
    *(uint64_t*)0x7fff001fecc8 = v5505;

    // 0x14219f380: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f386: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f446: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5702;

    // 0x14219f46c: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v5747;

    // 0x14219f487: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5869;

    // 0x14219f4f6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f503: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5994;

    // 0x14219f59f: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xdf;
    *(uint8_t*)0x7fff001fecde = 0x42;
    *(uint8_t*)0x7fff001fecdd = 0x51;
    *(uint8_t*)0x7fff001fecdc = 0xae;
    *(uint8_t*)0x7fff001fecdb = 0x77;
    *(uint8_t*)0x7fff001fecda = 0x75;
    *(uint8_t*)0x7fff001fecd9 = 0x2d;
    *(uint64_t*)0x7fff001fecd8 = v6188;

    // 0x14219f623: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f629: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xf405e55;

    // 0x14219f657: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f664: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f677: cmp edx, edi
    *(bytes<0>*)<sym> = 0xb3d6333;

    // 0x14219f73d: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6623;

    // 0x14219f790: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f79a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219f7b1: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xf8;
    *(uint8_t*)0x7fff001fece6 = 0x9e;
    *(uint8_t*)0x7fff001fece5 = 0xd5;
    *(uint8_t*)0x7fff001fece4 = 0xb4;
    *(uint8_t*)0x7fff001fece3 = 0x5e;
    *(uint8_t*)0x7fff001fece2 = 0x78;
    *(uint8_t*)0x7fff001fece1 = 0x8a;
    *(uint64_t*)0x7fff001fece0 = v6901;

    // 0x14219f7c8: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x1b;
    *(uint8_t*)0x7fff001fece9 = 0x8;
    *(uint64_t*)0x7fff001fece8 = v6942;

    // 0x14219f8ac: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t328;
    *(uint8_t*)0x7fff001fedf6 = t329;
    *(uint8_t*)0x7fff001fedf5 = t330;
    *(uint8_t*)0x7fff001fedf4 = t331;
    *(uint8_t*)0x7fff001fedf3 = t332;
    *(uint8_t*)0x7fff001fedf2 = t333;
    *(uint8_t*)0x7fff001fedf1 = t334;
    *(uint64_t*)0x7fff001fedf0 = v7201;

    // 0x14219f8ff: cmp r9, rcx
    *(bytes<0>*)<sym> = t335;

    // 0x14219f90a: and ecx, esi
    *(bytes<0>*)<sym> = t336;

    // 0x14219f90f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t337;
    *(uint8_t*)0x7fff001fecf6 = t338;
    *(uint8_t*)0x7fff001fecf5 = t339;
    *(uint8_t*)0x7fff001fecf4 = t340;
    *(uint8_t*)0x7fff001fecf3 = t341;
    *(uint8_t*)0x7fff001fecf2 = t342;
    *(uint8_t*)0x7fff001fecf1 = t343;
    *(uint64_t*)0x7fff001fecf0 = v7318;

    // 0x14219fa38: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7663;

    // 0x14219fa45: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7683;

    // 0x14219fa92: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7777;

    // 0x14219fa9d: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7799;

    // 0x14219fad8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xe4;
    *(uint8_t*)0x7fff001fed86 = 0x96;
    *(uint8_t*)0x7fff001fed85 = 0x8c;
    *(uint8_t*)0x7fff001fed84 = 0x6c;
    *(uint8_t*)0x7fff001fed83 = 0x60;
    *(uint8_t*)0x7fff001fed82 = 0xf7;
    *(uint8_t*)0x7fff001fed81 = 0xb2;
    *(uint64_t*)0x7fff001fed80 = v7868;

    // 0x14219fc4b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t344;
    *(uint8_t*)0x7fff001fed8e = t345;
    *(uint8_t*)0x7fff001fed8d = t346;
    *(uint8_t*)0x7fff001fed8c = t347;
    *(uint8_t*)0x7fff001fed8b = t348;
    *(uint8_t*)0x7fff001fed8a = t349;
    *(uint8_t*)0x7fff001fed89 = t350;
    *(uint64_t*)0x7fff001fed88 = v8300;

    // 0x14219fc7f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t351;
    *(uint8_t*)0x7fff001fed96 = t352;
    *(uint8_t*)0x7fff001fed95 = t353;
    *(uint8_t*)0x7fff001fed94 = t354;
    *(uint8_t*)0x7fff001fed93 = t355;
    *(uint8_t*)0x7fff001fed92 = t356;
    *(uint8_t*)0x7fff001fed91 = t357;
    *(uint64_t*)0x7fff001fed90 = v8382;

    // 0x14219fcf2: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8220;

    // 0x14219fd0d: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8282;

    // 0x14219fd18: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t358;
    *(uint8_t*)0x7fff001fed5e = t359;
    *(uint8_t*)0x7fff001fed5d = t360;
    *(uint8_t*)0x7fff001fed5c = t361;
    *(uint8_t*)0x7fff001fed5b = t362;
    *(uint8_t*)0x7fff001fed5a = t363;
    *(uint8_t*)0x7fff001fed59 = t364;
    *(uint64_t*)0x7fff001fed58 = v8586;

    // 0x14219fd57: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8648;

    // 0x14219fd6e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t365;
    *(uint8_t*)0x7fff001fed6e = t366;
    *(uint8_t*)0x7fff001fed6d = t367;
    *(uint8_t*)0x7fff001fed6c = t368;
    *(uint8_t*)0x7fff001fed6b = t369;
    *(uint8_t*)0x7fff001fed6a = t370;
    *(uint8_t*)0x7fff001fed69 = t371;
    *(uint64_t*)0x7fff001fed68 = v8698;

    // 0x14219fd82: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x88;
    *(uint8_t*)0x7fff001fedbe = 0x2b;
    *(uint8_t*)0x7fff001fedbd = 0x32;
    *(uint8_t*)0x7fff001fedbc = 0x56;
    *(uint8_t*)0x7fff001fedbb = 0xb2;
    *(uint8_t*)0x7fff001fedba = 0x88;
    *(uint8_t*)0x7fff001fedb9 = 0x51;
    *(uint64_t*)0x7fff001fedb8 = v8719;

    // 0x14219fd9e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v8757;

    // 0x14219fdb8: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v8780;

    // 0x14219fdf9: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8863;

    // 0x14219fe0b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8893;

    // 0x14219fe19: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8914;

    // 0x14219fe3b: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v8966;

    // 0x14219fe48: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8976;

    // 0x14219fe8a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9131;

    // 0x14219feb9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe2;
    *(uint8_t*)0x7fff001fed66 = 0x1e;
    *(uint8_t*)0x7fff001fed65 = 0x54;
    *(uint8_t*)0x7fff001fed64 = 0xb1;
    *(uint8_t*)0x7fff001fed63 = 0x3a;
    *(uint8_t*)0x7fff001fed62 = 0x9a;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v9226;

    // 0x14219fec0: add qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t379;
    *(uint8_t*)0x7fff001fedb6 = t380;
    *(uint8_t*)0x7fff001fedb5 = t381;
    *(uint8_t*)0x7fff001fedb4 = t382;
    *(uint8_t*)0x7fff001fedb3 = t383;
    *(uint8_t*)0x7fff001fedb2 = t384;
    *(uint8_t*)0x7fff001fedb1 = t385;
    *(uint64_t*)0x7fff001fedb0 = t146;

    // 0x14219fed3: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xf7;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0x29;
    *(uint8_t*)0x7fff001fedc4 = 0xcc;
    *(uint8_t*)0x7fff001fedc3 = 0xc0;
    *(uint8_t*)0x7fff001fedc2 = 0xbf;
    *(uint8_t*)0x7fff001fedc1 = 0xa1;
    *(uint64_t*)0x7fff001fedc0 = v9273;

    // 0x14219fedb: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0xf7;
    *(uint8_t*)0x7fff001fed76 = 0x4c;
    *(uint8_t*)0x7fff001fed75 = 0x29;
    *(uint8_t*)0x7fff001fed74 = 0xcc;
    *(uint8_t*)0x7fff001fed73 = 0xc0;
    *(uint8_t*)0x7fff001fed72 = 0xbf;
    *(uint8_t*)0x7fff001fed71 = 0xa1;
    *(uint64_t*)0x7fff001fed70 = v9292;

    // 0x14219fee5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9307;

    // 0x14219ff07: and qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = 0x0;

    // 0x14219ff0e: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9364;

    // 0x14219ff18: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9382;

    // 0x14219ff25: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9402;

    // 0x14219ff36: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9429;

    // 0x14219ff40: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9447;

    // 0x14219ff4d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x3b;
    *(uint8_t*)0x7fff001fede2 = 0x4d;
    *(uint8_t*)0x7fff001fede1 = 0x13;
    *(uint64_t*)0x7fff001fede0 = v9472;

    // 0x14219ff5b: cmp qword ptr [rbp - 0xe0], r10
    *(bytes<0>*)<sym> = v3598;

    // 0x14219ff68: cmp qword ptr [rbp - 0x60], r8
    *(bytes<0>*)<sym> = v3774;

    // 0x14219ff71: cmp qword ptr [rbp - 0x98], r10
    *(bytes<0>*)<sym> = v8893;

    // 0x14219ff7e: cmp r11, rsi
    *(bytes<0>*)<sym> = v9341;

    // 0x14219ff8f: cmp qword ptr [rbp - 0xe8], rdx
    *(bytes<0>*)<sym> = v3815;

    // 0x14219ff9c: cmp r13, rdx
    *(bytes<0>*)<sym> = v9402;

    // 0x14219ffa6: cmp qword ptr [rbp - 0x100], r9
    *(bytes<0>*)<sym> = v3893;

    // 0x14219ffb3: cmp r15, r9
    *(bytes<0>*)<sym> = v9465;

    // 0x14219ffe0: mov dword ptr [r15 + r13], r8d
    *(uint8_t*)0x7fff001fed1b = 0xba;
    *(uint8_t*)0x7fff001fed1a = 0x9a;
    *(uint8_t*)0x7fff001fed19 = 0xd;
    *(uint32_t*)0x7fff001fed18 = 0xba9a0d40;

    // 0x14219ffe8: cmp r8, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = v9647;

    // 0x14219fff9: cmp rbx, qword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = v9665;

    // 0x1421a000a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a0028: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v9712;

    // 0x1421a002c: cmp r8, qword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = v9647;

    // 0x1421a0036: cmp rbx, qword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = v9665;

    // 0x1421a0045: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a0061: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t386;
    *(uint8_t*)0x7fff001fedd6 = t387;
    *(uint8_t*)0x7fff001fedd5 = t388;
    *(uint8_t*)0x7fff001fedd4 = t389;
    *(uint8_t*)0x7fff001fedd3 = t390;
    *(uint8_t*)0x7fff001fedd2 = t391;
    *(uint8_t*)0x7fff001fedd1 = t392;
    *(uint64_t*)0x7fff001fedd0 = v9771;

    // 0x1421a006c: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v9771;

    // 0x1421a0077: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v9797;

    // 0x1421a0083: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
    *(uint64_t*)0x7fff001fee70 = v9810;

    // 0x1421a008c: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t407;
    *(uint8_t*)0x7fff001fef2e = t408;
    *(uint8_t*)0x7fff001fef2d = t409;
    *(uint8_t*)0x7fff001fef2c = t410;
    *(uint8_t*)0x7fff001fef2b = t411;
    *(uint8_t*)0x7fff001fef2a = t412;
    *(uint8_t*)0x7fff001fef29 = t413;
    *(uint64_t*)0x7fff001fef28 = v9823;

    // 0x1421a00ef: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9950;

    // 0x1421a0140: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10025;

    // 0x1421a0215: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
    *(uint64_t*)0x7fff001fefb0 = v10249;

    // 0x1421a0292: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t421;
    *(uint8_t*)0x7fff001fefde = t422;
    *(uint8_t*)0x7fff001fefdd = t423;
    *(uint8_t*)0x7fff001fefdc = t424;
    *(uint8_t*)0x7fff001fefdb = t425;
    *(uint8_t*)0x7fff001fefda = t426;
    *(uint8_t*)0x7fff001fefd9 = t427;
    *(uint64_t*)0x7fff001fefd8 = v10398;

    // 0x14049bb15: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x14049bb1a;

    // 0x14049bb22: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x14049bb26;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t428;
    *(uint8_t*)0x7fff001feff6 = t429;
    *(uint8_t*)0x7fff001feff5 = t430;
    *(uint8_t*)0x7fff001feff4 = t431;
    *(uint8_t*)0x7fff001feff3 = t432;
    *(uint8_t*)0x7fff001feff2 = t433;
    *(uint8_t*)0x7fff001feff1 = t434;
    *(uint64_t*)0x7fff001feff0 = v10643;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t435;
    *(uint8_t*)0x7fff001fefee = t436;
    *(uint8_t*)0x7fff001fefed = t437;
    *(uint8_t*)0x7fff001fefec = t438;
    *(uint8_t*)0x7fff001fefeb = t439;
    *(uint8_t*)0x7fff001fefea = t440;
    *(uint8_t*)0x7fff001fefe9 = t441;
    *(uint64_t*)0x7fff001fefe8 = v10675;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t442;
    *(uint8_t*)0x7fff001fefe6 = t443;
    *(uint8_t*)0x7fff001fefe5 = t444;
    *(uint8_t*)0x7fff001fefe4 = t445;
    *(uint8_t*)0x7fff001fefe3 = t446;
    *(uint8_t*)0x7fff001fefe2 = t447;
    *(uint8_t*)0x7fff001fefe1 = t448;
    *(uint64_t*)0x7fff001fefe0 = v10673;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x9b95dd6d661636ce: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t449;
    *(uint8_t*)0xf3da66eb3ff6a464 = t449;

    // 0x9b95dd6d661636d0: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t450;
    *(uint8_t*)0xf3da66eb3ff6a464 = t450;

    // 0x9b95dd6d661636d2: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t451;
    *(uint8_t*)0xf3da66eb3ff6a464 = t451;

    // 0x9b95dd6d661636d4: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t452;
    *(uint8_t*)0xf3da66eb3ff6a464 = t452;

    // 0x9b95dd6d661636d6: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t453;
    *(uint8_t*)0xf3da66eb3ff6a464 = t453;

    // 0x9b95dd6d661636d8: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t454;
    *(uint8_t*)0xf3da66eb3ff6a464 = t454;

    // 0x9b95dd6d661636da: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t455;
    *(uint8_t*)0xf3da66eb3ff6a464 = t455;

    // 0x9b95dd6d661636dc: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t456;
    *(uint8_t*)0xf3da66eb3ff6a464 = t456;

    // 0x9b95dd6d661636de: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t457;
    *(uint8_t*)0xf3da66eb3ff6a464 = t457;

    // 0x9b95dd6d661636e0: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t458;
    *(uint8_t*)0xf3da66eb3ff6a464 = t458;

    // 0x9b95dd6d661636e2: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t459;
    *(uint8_t*)0xf3da66eb3ff6a464 = t459;

    // 0x9b95dd6d661636e4: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t460;
    *(uint8_t*)0xf3da66eb3ff6a464 = t460;

    // 0x9b95dd6d661636e6: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t461;
    *(uint8_t*)0xf3da66eb3ff6a464 = t461;

    // 0x9b95dd6d661636e8: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t462;
    *(uint8_t*)0xf3da66eb3ff6a464 = t462;

    // 0x9b95dd6d661636ea: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t463;
    *(uint8_t*)0xf3da66eb3ff6a464 = t463;

    // 0x9b95dd6d661636ec: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t464;
    *(uint8_t*)0xf3da66eb3ff6a464 = t464;

    // 0x9b95dd6d661636ee: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t465;
    *(uint8_t*)0xf3da66eb3ff6a464 = t465;

    // 0x9b95dd6d661636f0: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t466;
    *(uint8_t*)0xf3da66eb3ff6a464 = t466;

    // 0x9b95dd6d661636f2: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t467;
    *(uint8_t*)0xf3da66eb3ff6a464 = t467;

    // 0x9b95dd6d661636f4: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t468;
    *(uint8_t*)0xf3da66eb3ff6a464 = t468;

    // 0x9b95dd6d661636f6: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t469;
    *(uint8_t*)0xf3da66eb3ff6a464 = t469;

    // 0x9b95dd6d661636f8: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t470;
    *(uint8_t*)0xf3da66eb3ff6a464 = t470;

    // 0x9b95dd6d661636fa: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t471;
    *(uint8_t*)0xf3da66eb3ff6a464 = t471;

    // 0x9b95dd6d661636fc: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t472;
    *(uint8_t*)0xf3da66eb3ff6a464 = t472;

    // 0x9b95dd6d661636fe: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t473;
    *(uint8_t*)0xf3da66eb3ff6a464 = t473;

    // 0x9b95dd6d66163700: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t474;
    *(uint8_t*)0xf3da66eb3ff6a464 = t474;

    // 0x9b95dd6d66163702: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t475;
    *(uint8_t*)0xf3da66eb3ff6a464 = t475;

    // 0x9b95dd6d66163704: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t476;
    *(uint8_t*)0xf3da66eb3ff6a464 = t476;

    // 0x9b95dd6d66163706: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t477;
    *(uint8_t*)0xf3da66eb3ff6a464 = t477;

    // 0x9b95dd6d66163708: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t478;
    *(uint8_t*)0xf3da66eb3ff6a464 = t478;

    // 0x9b95dd6d6616370a: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t479;
    *(uint8_t*)0xf3da66eb3ff6a464 = t479;

    // 0x9b95dd6d6616370c: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t480;
    *(uint8_t*)0xf3da66eb3ff6a464 = t480;

    // 0x9b95dd6d6616370e: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t481;
    *(uint8_t*)0xf3da66eb3ff6a464 = t481;

    // 0x9b95dd6d66163710: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t482;
    *(uint8_t*)0xf3da66eb3ff6a464 = t482;

    // 0x9b95dd6d66163712: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t483;
    *(uint8_t*)0xf3da66eb3ff6a464 = t483;

    // 0x9b95dd6d66163714: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t484;
    *(uint8_t*)0xf3da66eb3ff6a464 = t484;

    // 0x9b95dd6d66163716: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t485;
    *(uint8_t*)0xf3da66eb3ff6a464 = t485;

    // 0x9b95dd6d66163718: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t486;
    *(uint8_t*)0xf3da66eb3ff6a464 = t486;

    // 0x9b95dd6d6616371a: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t487;
    *(uint8_t*)0xf3da66eb3ff6a464 = t487;

    // 0x9b95dd6d6616371c: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t488;
    *(uint8_t*)0xf3da66eb3ff6a464 = t488;

    // 0x9b95dd6d6616371e: add byte ptr [rax], al
    *(uint8_t*)0xf3da66eb3ff6a464 = t489;
    *(uint8_t*)0xf3da66eb3ff6a464 = t489;
```
