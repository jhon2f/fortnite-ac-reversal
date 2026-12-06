# Devirtualized pseudocode — chain driver_1403b2224

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b2224` |
| seed | `0x701d90395c935dcf` |
| insns_emulated | `4000` |
| expected_insns | `1307` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4f101cc47fa6b0bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1437 |
| raw mem_writes | 7217 |
| stmts after lifting | 4192 |
| constant-only writes before fold | 2188 |
| constant-only writes after fold  | 2188 |
| byte-stores coalesced | 282 |
| stmts killed by DCE | 1586 |
| CSE duplicate RHS avoided | 84 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xefcc3e6a1a7a6660
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x4f101cc47fa6b0be
```

## CSE common sub-expressions

```
    t1 = (v2844 * v2831)
    t2 = zext<?>(v2852)
    t3 = zext<?>(v2855)
    t4 = zext<?>(v2863)
    t5 = zext<?>(v2866)
    t6 = (v2874 >> 0x19)
    t7 = zext<?>(v2896)
    t8 = zext<?>(v2899)
    t9 = zext<?>(v2915)
   t10 = zext<?>(v2928)
   t11 = (v2916 << 0x19)
   t12 = (v2867 | v2936)
   t13 = (v2950 >> 0x32)
   t14 = concat(extract<63:16>(v2952), (extract<15:0>(v2952) + zext<?>(v2961)))
   t15 = zext<?>(v2976)
   t16 = (v2977 << 0x32)
   t17 = (v2943 & v2986)
   t18 = (v2988 | v2979)
   t19 = (v3032 - v2995)
   t20 = zext<?>(v4107)
   t21 = zext<?>(v4110)
   t22 = zext<?>(v4118)
   t23 = zext<?>(v4121)
   t24 = (v4129 >> 0x1b)
   t25 = zext<?>(v4140)
   t26 = zext<?>(v4143)
   t27 = zext<?>(v4159)
   t28 = (v4160 << 0x1b)
   t29 = (v4122 | v4170)
   t30 = zext<?>(v4184)
   t31 = (v4192 >> 0x36)
   t32 = concat(extract<63:16>(v4194), (extract<15:0>(v4194) + zext<?>(v4203)))
   t33 = (v4177 & v4217)
   t34 = (v4228 + v4219)
   t35 = zext<?>(v4245)
   t36 = (v4246 << 0x36)
   t37 = (v4236 + v4248)
   t38 = (v4306 - v4273)
   t39 = (v4322 + v4273)
   t40 = (v4819 ^ v4815)
   t41 = (v4821 * v4815)
   t42 = (v4832 >> 0x3c)
   t43 = (v4841 >> 0x20)
   t44 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
   t45 = (v4850 ^ v4828)
   t46 = (v4866 ^ v4864)
   t47 = (v4870 * v4864)
   t48 = (v4881 >> 0x3c)
   t49 = (v4890 >> 0x20)
   t50 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t51 = (v4857 * v4815)
   t52 = (v4899 ^ v4877)
   t53 = (v4910 * v4864)
   t54 = (v4906 ^ v4917)
   t55 = (v4930 ^ v4928)
   t56 = (v4932 * v4928)
   t57 = (v4943 >> 0x3c)
   t58 = (v4952 >> 0x20)
   t59 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t60 = (v4968 ^ v4921)
   t61 = (v4961 ^ v4939)
   t62 = (v4977 * v4928)
   t63 = (v4984 ^ v4917)
   t64 = (v4995 ^ v4988)
   t65 = (v4997 | v4970)
   t66 = concat(0x0, ((v5026 == 1) ? 0x1 : 0x0))
   t67 = (v5032 ^ v5030)
   t68 = (v5034 * v5030)
   t69 = (v5045 >> 0x3c)
   t70 = (v5054 >> 0x20)
   t71 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t72 = (v5063 ^ v5041)
   t73 = (v5083 * v5030)
   t74 = (v5090 ^ v4917)
   t75 = concat(0x0, ((v5116 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v5164)
   t77 = (v5006 * v5334)
   t78 = (v5376 - v5352)
   t79 = (v5386 + v5352)
   t80 = (v5558 - v5565)
   t81 = (v5581 + v5573)
   t82 = (v5799 - v5635)
   t83 = (v6018 - v5635)
   t84 = (v6036 + v6028)
   t85 = (v6050 ^ v6046)
   t86 = (v6052 * v6046)
   t87 = (v6063 >> 0x3c)
   t88 = (v6072 >> 0x20)
   t89 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
   t90 = (v6090 ^ v6088)
   t91 = (v6094 * v6088)
   t92 = (v6105 >> 0x3c)
   t93 = (v6114 >> 0x20)
   t94 = (v6116 >> (zext<64>(extract<7:0>(v6107)) & 0x3f))
   t95 = (v6081 ^ v6059)
   t96 = (v6130 * v6046)
   t97 = (v6123 ^ v6101)
   t98 = (v6141 * v6088)
   t99 = (v6148 ^ v6137)
  t100 = (v6159 ^ v6152)
  t101 = (v6170 ^ v6168)
  t102 = (v6172 * v6168)
  t103 = (v6183 >> 0x3c)
  t104 = (v6192 >> 0x20)
  t105 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
  t106 = (v6201 ^ v6179)
  t107 = (v6208 * v6168)
  t108 = (v6215 ^ v6137)
  t109 = (v6226 ^ v6219)
  t110 = (v6237 ^ v6235)
  t111 = (v6241 * v6235)
  t112 = (v6252 >> 0x3c)
  t113 = (v6261 >> 0x20)
  t114 = (v6263 >> (zext<64>(extract<7:0>(v6254)) & 0x3f))
  t115 = (v6228 | v6161)
  t116 = (v6270 ^ v6248)
  t117 = (v6284 * v6235)
  t118 = (v6291 ^ v6137)
  t119 = (v6302 ^ v6295)
  t120 = (v6340 - v6332)
  t121 = (v6304 | v6277)
  t122 = concat(0x0, ((v6372 == 1) ? 0x1 : 0x0))
  t123 = (v6423 ^ v6421)
  t124 = (v6425 * v6421)
  t125 = (v6436 >> 0x3c)
  t126 = (v6445 >> 0x20)
  t127 = (v6447 >> (zext<64>(extract<7:0>(v6438)) & 0x3f))
  t128 = (v6454 ^ v6432)
  t129 = (v6461 * v6421)
  t130 = (v6468 ^ v6137)
  t131 = (v6472 - v5635)
  t132 = (v6522 + v6514)
  t133 = (v6332 + v2792)
  t134 = (v6548 + v6540)
  t135 = (v6628 * v6620)
  t136 = (v6656 ^ v6664)
  t137 = (v6666 - v6673)
  t138 = (v6630 + v6689)
  t139 = (v6620 - v6693)
  t140 = (v6731 ^ v6664)
  t141 = (v6739 - v6673)
  t142 = (v6746 - v6689)
  t143 = (v6689 + v6673)
  t144 = (v6872 * v3139)
  t145 = zext<?>(v6878)
  t146 = zext<?>(v6881)
  t147 = zext<?>(v6889)
  t148 = zext<?>(v6898)
  t149 = zext<?>(v6905)
  t150 = (v6914 >> 0x18)
  t151 = (v6923 >> 0x18)
  t152 = zext<?>(v6932)
  t153 = zext<?>(v6940)
  t154 = zext<?>(v6945)
  t155 = zext<?>(v6953)
  t156 = zext<?>(v6961)
  t157 = (v6969 >> 0x19)
  t158 = (v6978 >> 0x19)
  t159 = zext<?>(v6989)
  t160 = zext<?>(v6992)
  t161 = zext<?>(v7002)
  t162 = concat(0x0, (((~(v7020) & ~(v7024)) == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((~(v7037) & ~(v7041)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v7045)
  t165 = zext<?>(v7056)
  t166 = zext<?>(v7065)
  t167 = (v7066 << 0x19)
  t168 = (v6962 | v7076)
  t169 = (v6664 >> 0x31)
  t170 = (v6980 >> 0x31)
  t171 = zext<?>(v7119)
  t172 = zext<?>(v7127)
  t173 = zext<?>(v7135)
  t174 = (v7090 >> 0x32)
  t175 = (v7099 >> 0x32)
  t176 = concat(0x0, (((~(v7166) & ~(v7170)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7174)
  t178 = concat(0x0, ((v7195 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7199)
  t180 = zext<?>(v7207)
  t181 = concat(0x0, (((~(v7224) & ~(v7228)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v7249)
  t183 = zext<?>(v7258)
  t184 = concat(0x0, ((v7279 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7283)
  t186 = zext<?>(v7291)
  t187 = zext<?>(v7299)
  t188 = zext<?>(v7308)
  t189 = zext<?>(v7317)
  t190 = zext<?>(v7326)
  t191 = (v7327 << 0x32)
  t192 = (v7083 & v7342)
  t193 = (v7344 | v7335)
  t194 = (v7375 - v7351)
  t195 = (v7385 * v5334)
  t196 = (v7367 - v7351)
  t197 = (v7393 - v7389)
  t198 = (v7420 + v7412)
  t199 = (v7430 - v7389)
  t200 = (v7389 + v7351)
  t201 = (v7440 + v7444)
  t202 = (v7432 - v7444)
  t203 = (v7553 | v7546)
  t204 = (v7524 * v7562)
  t205 = (v7580 + v3607)
  t206 = (v7603 * v3059)
  t207 = zext<?>(v7613)
  t208 = zext<?>(v7621)
  t209 = zext<?>(v7626)
  t210 = zext<?>(v7646)
  t211 = zext<?>(v7654)
  t212 = (v7682 >> 0x19)
  t213 = zext<?>(v7691)
  t214 = zext<?>(v7694)
  t215 = concat(0x0, (((~(v7711) & ~(v7715)) == 1) ? 0x1 : 0x0))
  t216 = concat(0x0, (((~(v7728) & ~(v7732)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v7753)
  t218 = zext<?>(v7764)
  t219 = zext<?>(v7772)
  t220 = zext<?>(v7781)
  t221 = zext<?>(v7790)
  t222 = (v7782 << 0x19)
  t223 = (v7655 | v7798)
  t224 = (v7819 >> 0x32)
  t225 = zext<?>(v7830)
  t226 = concat(0x0, (((~(v7847) & ~(v7851)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v7855)
  t228 = concat(0x0, ((v7876 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7880)
  t230 = zext<?>(v7888)
  t231 = concat(0x0, (((~(v7905) & ~(v7909)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7913)
  t233 = zext<?>(v7922)
  t234 = concat(0x0, ((v7943 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7947)
  t236 = zext<?>(v7955)
  t237 = zext<?>(v7963)
  t238 = zext<?>(v7972)
  t239 = zext<?>(v7981)
  t240 = zext<?>(v7990)
  t241 = (v7805 & v7999)
  t242 = (v7991 << 0x32)
  t243 = (v8001 | v8008)
  t244 = (v7605 - v8015)
  t245 = (v8022 * v8030)
  t246 = (v8036 - v8015)
  t247 = (v8038 - v8032)
  t248 = (v8032 + v8015)
  t249 = (v8062 + v8054)
  t250 = (v8085 * v2831)
  t251 = (v8091 + v2846)
  t252 = (v8139 - v8015)
  t253 = (v8191 * v7562)
  t254 = (v8193 + v8015)
  t255 = (v8321 * v8030)
  t256 = (v8329 + v8298)
  t257 = (v8341 - v8333)
  t258 = (v8351 + v8343)
  t259 = -(v8333)
  t260 = (v8371 - v8363)
  t261 = (v8379 + v8387)
  t262 = (v8405 - v8333)
  t263 = (v8407 - v8363)
  t264 = (v8431 + v8423)
  t265 = (v8471 - v8363)
  t266 = (v8503 + v8387)
  t267 = (v8363 + v8333)
  t268 = (v8553 + v8545)
  t269 = (v8606 | v8030)
  t270 = (v8620 - v8622)
  t271 = (v8613 * v8624)
  t272 = (v8636 - v8632)
  t273 = (v8652 + v8644)
  t274 = (v8632 + v8622)
  t275 = (v8624 - v8632)
  t276 = (v8704 - v8706)
  t277 = (v8708 * v7562)
  t278 = (v8716 + v8706)
  t279 = (v8739 - v8741)
  t280 = (v8743 * v8030)
  t281 = (v8755 - v8741)
  t282 = (v8757 - v8751)
  t283 = (v8773 + v8751)
  t284 = (v8777 + v8741)
  t285 = (v8805 * v8797)
  t286 = (v9151 - v8923)
  t287 = (v8807 + v9183)
  t288 = (v9195 - v9187)
  t289 = (v9213 - v8923)
  t290 = (v9223 - v9183)
  t291 = (v9183 + v8923)
  t292 = (v9358 - v9336)
  t293 = (v9378 + v9376)
  t294 = (v9439 * v9447)
  t295 = (v9453 + v9449)
  t296 = (v9449 - v9463)
  t297 = (v9475 + v9467)
  t298 = (v9497 + v9489)
  t299 = (v9519 + v9511)
  t300 = (v9447 * v9533)
  t301 = (v9539 + v9533)
  t302 = (v9535 + v3074)
  t303 = (v9559 + v9463)
  t304 = (v9607 + v9599)
  t305 = (v9609 + v8957)
  t306 = zext<?>(v10433)
  t307 = zext<?>(v10510)
  t308 = zext<?>(v10587)
  t309 = zext<?>(v10740)
  t310 = zext<?>(v10969)
  t311 = zext<?>(v11008)
  t312 = zext<?>(v11085)
  t313 = zext<?>(v11200)
  t314 = zext<?>(v11239)
  t315 = zext<?>(v11278)
  t316 = (0x20 + v11447)
  t317 = ((v11560 == 1) ? v11562 : v11553)
  t318 = concat(extract<63:8>(v11479), ((v11560 == 1) ? 0x1 : 0x0))
  t319 = concat(0x140400b, ((v11560 == 1) ? 0x1 : 0x0))
  t320 = (v11434 ^ v11600)
  t321 = ((v11614 == 0) ? v11566 : v11600)
  t322 = ((v11614 == 0) ? v11620 : v11618)
  t323 = ((v11614 == 0) ? v11637 : v11635)
  t324 = ((v11614 == 0) ? v11637 : v11641)
  t325 = ((v11614 == 1) ? v11447 : v11492)
  t326 = ((v11614 == 1) ? v11602 : v11494)
  t327 = ((v11614 == 0) ? v11496 : v11653)
  t328 = ((v11673 == 0) ? v11645 : v11602)
  t329 = ((v11673 == 0) ? v11449 : v11657)
  t330 = ((v11673 == 0) ? v11462 : v11496)
  t331 = ((v11673 == 0) ? v11479 : v11661)
  t332 = ((v11695 == 0) ? v11434 : v11683)
  t333 = ((v11704 == 0) ? v11708 : v11706)
  t334 = (v12017 * v12015)
  t335 = (v12023 >> 0x20)
  t336 = (v12032 >> 0x3c)
  t337 = (v12025 >> (zext<64>(extract<7:0>(v12034)) & 0x3f))
  t338 = (v12041 ^ v12019)
  t339 = (v12050 * v12015)
  t340 = (v12057 ^ v12011)
  t341 = (v12013 << 0x30)
  t342 = (v12068 | v11907)
  t343 = (v12082 * v12061)
  t344 = -(v12084)
  t345 = (v12100 * v12061)
  t346 = (v12106 ^ v12011)
  t347 = (v12108 ^ v12102)
  t348 = (v12122 * v12061)
  t349 = (v12128 - v12124)
  t350 = extract<63:56>(v2048)
  t351 = extract<55:48>(v2048)
  t352 = extract<47:40>(v2048)
  t353 = extract<39:32>(v2048)
  t354 = extract<31:24>(v2048)
  t355 = extract<23:16>(v2048)
  t356 = extract<15:8>(v2048)
  t357 = extract<63:56>(v2050)
  t358 = extract<55:48>(v2050)
  t359 = extract<47:40>(v2050)
  t360 = extract<39:32>(v2050)
  t361 = extract<31:24>(v2050)
  t362 = extract<23:16>(v2050)
  t363 = extract<15:8>(v2050)
  t364 = extract<63:56>(v2054)
  t365 = extract<55:48>(v2054)
  t366 = extract<47:40>(v2054)
  t367 = extract<39:32>(v2054)
  t368 = extract<31:24>(v2054)
  t369 = extract<23:16>(v2054)
  t370 = extract<15:8>(v2054)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2056)
  t379 = extract<55:48>(v2056)
  t380 = extract<47:40>(v2056)
  t381 = extract<39:32>(v2056)
  t382 = extract<31:24>(v2056)
  t383 = extract<23:16>(v2056)
  t384 = extract<15:8>(v2056)
  t385 = extract<63:56>(v2051)
  t386 = extract<55:48>(v2051)
  t387 = extract<47:40>(v2051)
  t388 = extract<39:32>(v2051)
  t389 = extract<31:24>(v2051)
  t390 = extract<23:16>(v2051)
  t391 = extract<15:8>(v2051)
  t392 = extract<63:56>(v2053)
  t393 = extract<55:48>(v2053)
  t394 = extract<47:40>(v2053)
  t395 = extract<39:32>(v2053)
  t396 = extract<31:24>(v2053)
  t397 = extract<23:16>(v2053)
  t398 = extract<15:8>(v2053)
  t399 = extract<63:56>(v2055)
  t400 = extract<55:48>(v2055)
  t401 = extract<47:40>(v2055)
  t402 = extract<39:32>(v2055)
  t403 = extract<31:24>(v2055)
  t404 = extract<23:16>(v2055)
  t405 = extract<15:8>(v2055)
  t406 = extract<63:56>(v2057)
  t407 = extract<55:48>(v2057)
  t408 = extract<47:40>(v2057)
  t409 = extract<39:32>(v2057)
  t410 = extract<31:24>(v2057)
  t411 = extract<23:16>(v2057)
  t412 = extract<15:8>(v2057)
  t413 = extract<63:56>(v2403)
  t414 = extract<55:48>(v2403)
  t415 = extract<47:40>(v2403)
  t416 = extract<39:32>(v2403)
  t417 = extract<31:24>(v2403)
  t418 = extract<23:16>(v2403)
  t419 = extract<15:8>(v2403)
  t420 = extract<63:56>(v2059)
  t421 = extract<55:48>(v2059)
  t422 = extract<47:40>(v2059)
  t423 = extract<39:32>(v2059)
  t424 = extract<31:24>(v2059)
  t425 = extract<23:16>(v2059)
  t426 = extract<15:8>(v2059)
  t427 = extract<63:56>(v2049)
  t428 = extract<55:48>(v2049)
  t429 = extract<47:40>(v2049)
  t430 = extract<39:32>(v2049)
  t431 = extract<31:24>(v2049)
  t432 = extract<23:16>(v2049)
  t433 = extract<15:8>(v2049)
  t434 = extract<63:56>(v2805)
  t435 = extract<55:48>(v2805)
  t436 = extract<47:40>(v2805)
  t437 = extract<39:32>(v2805)
  t438 = extract<31:24>(v2805)
  t439 = extract<23:16>(v2805)
  t440 = extract<15:8>(v2805)
  t441 = extract<63:56>(v2818)
  t442 = extract<55:48>(v2818)
  t443 = extract<47:40>(v2818)
  t444 = extract<39:32>(v2818)
  t445 = extract<31:24>(v2818)
  t446 = extract<23:16>(v2818)
  t447 = extract<15:8>(v2818)
  t448 = extract<63:56>(v2831)
  t449 = extract<55:48>(v2831)
  t450 = extract<47:40>(v2831)
  t451 = extract<39:32>(v2831)
  t452 = extract<31:24>(v2831)
  t453 = extract<23:16>(v2831)
  t454 = extract<15:8>(v2831)
  t455 = extract<31:0>(v2846)
  t456 = (v2852 & 0x1ffffff)
  t457 = extract<31:0>((0x20 + v2846))
  t458 = (v2863 & 0x1ffffff)
  t459 = extract<63:56>(v2846)
  t460 = extract<55:48>(v2846)
  t461 = extract<47:40>(v2846)
  t462 = extract<39:32>(v2846)
  t463 = extract<31:24>(v2846)
  t464 = extract<23:16>(v2846)
  t465 = extract<15:8>(v2846)
  t466 = extract<31:0>(v2889)
  t467 = (v2896 & 0x1ffffff)
  t468 = (v2866 - v2855)
  t469 = (extract<31:0>(v2889) + zext<?>(v2909))
  t470 = (v2915 & 0x1ffffff)
  t471 = (v2928 - v2899)
  t472 = (extract<15:0>(v2952) + zext<?>(v2961))
  t473 = zext<?>(v2975)
  t474 = extract<63:56>(v3059)
  t475 = extract<55:48>(v3059)
  t476 = extract<47:40>(v3059)
  t477 = extract<39:32>(v3059)
  t478 = extract<31:24>(v3059)
  t479 = extract<23:16>(v3059)
  t480 = extract<15:8>(v3059)
  t481 = extract<63:56>(v3087)
  t482 = extract<55:48>(v3087)
  t483 = extract<47:40>(v3087)
  t484 = extract<39:32>(v3087)
  t485 = extract<31:24>(v3087)
  t486 = extract<23:16>(v3087)
  t487 = extract<15:8>(v3087)
  t488 = extract<63:56>(v3113)
  t489 = extract<55:48>(v3113)
  t490 = extract<47:40>(v3113)
  t491 = extract<39:32>(v3113)
  t492 = extract<31:24>(v3113)
  t493 = extract<23:16>(v3113)
  t494 = extract<15:8>(v3113)
  t495 = extract<63:56>(v3126)
  t496 = extract<55:48>(v3126)
  t497 = extract<47:40>(v3126)
  t498 = extract<39:32>(v3126)
  t499 = extract<31:24>(v3126)
  t500 = extract<23:16>(v3126)
  t501 = extract<15:8>(v3126)
  t502 = extract<63:56>(v3139)
  t503 = extract<55:48>(v3139)
  t504 = extract<47:40>(v3139)
  t505 = extract<39:32>(v3139)
  t506 = extract<31:24>(v3139)
  t507 = extract<23:16>(v3139)
  t508 = extract<15:8>(v3139)
  t509 = extract<63:56>(v3152)
  t510 = extract<55:48>(v3152)
  t511 = extract<47:40>(v3152)
  t512 = extract<39:32>(v3152)
  t513 = extract<31:24>(v3152)
  t514 = extract<23:16>(v3152)
  t515 = extract<15:8>(v3152)
  t516 = extract<63:56>(v3165)
  t517 = extract<55:48>(v3165)
  t518 = extract<47:40>(v3165)
  t519 = extract<39:32>(v3165)
  t520 = extract<31:24>(v3165)
  t521 = extract<23:16>(v3165)
  t522 = extract<15:8>(v3165)
  t523 = extract<31:0>(v4105)
  t524 = (v4107 & 0x7ffffff)
  t525 = extract<31:0>((0x30 + v4105))
  t526 = (v4118 & 0x7ffffff)
  t527 = extract<31:0>(v4133)
  t528 = (v4140 & 0x7ffffff)
  t529 = (v4121 - v4110)
  t530 = (extract<31:0>(v4133) + zext<?>(v4153))
  t531 = (v4159 & 0x7ffffff)
  t532 = (v4184 - v4143)
  t533 = (extract<15:0>(v4194) + zext<?>(v4203))
  t534 = zext<?>(v4244)
  t535 = extract<63:56>(v4350)
  t536 = extract<55:48>(v4350)
  t537 = extract<47:40>(v4350)
  t538 = extract<39:32>(v4350)
  t539 = extract<31:24>(v4350)
  t540 = extract<23:16>(v4350)
  t541 = extract<15:8>(v4350)
  t542 = (v5094 - v5101)
  t543 = (extract<31:0>(v5120) & extract<31:0>(v5028))
  t544 = extract<63:56>(v5165)
  t545 = extract<55:48>(v5165)
  t546 = extract<47:40>(v5165)
  t547 = extract<39:32>(v5165)
  t548 = extract<31:24>(v5164)
  t549 = extract<23:16>(v5164)
  t550 = extract<15:8>(v5164)
  t551 = extract<63:56>(v5334)
  t552 = extract<55:48>(v5334)
  t553 = extract<47:40>(v5334)
  t554 = extract<39:32>(v5334)
  t555 = extract<63:56>(v6472)
  t556 = extract<55:48>(v6472)
  t557 = extract<47:40>(v6472)
  t558 = extract<39:32>(v6472)
  t559 = extract<31:24>(v6472)
  t560 = extract<23:16>(v6472)
  t561 = extract<15:8>(v6472)
  t562 = extract<63:56>(v6575)
  t563 = extract<55:48>(v6575)
  t564 = extract<47:40>(v6575)
  t565 = extract<39:32>(v6575)
  t566 = extract<31:24>(v6575)
  t567 = extract<23:16>(v6575)
  t568 = extract<15:8>(v6575)
  t569 = extract<63:56>(v6853)
  t570 = extract<55:48>(v6853)
  t571 = extract<47:40>(v6853)
  t572 = extract<39:32>(v6853)
  t573 = extract<31:24>(v6853)
  t574 = extract<23:16>(v6853)
  t575 = extract<15:8>(v6853)
  t576 = extract<31:0>(v6874)
  t577 = (v6878 & extract<31:0>(v6664))
  t578 = (v6881 + v6881)
  t579 = extract<31:0>((v6874 + v6664))
  t580 = (v6898 - v6889)
  t581 = (extract<31:0>(v6916) & extract<31:0>(v6925))
  t582 = extract<31:0>(v6901)
  t583 = (v6940 & 0x1ffffff)
  t584 = (v6898 & 0x1ffffff)
  t585 = (v6905 & 0x1ffffff)
  t586 = extract<31:0>(v6982)
  t587 = (v6989 & 0x1ffffff)
  t588 = (extract<31:0>(v6982) + extract<31:0>(v6971))
  t589 = (v6945 - v6953)
  t590 = (v6961 - v6953)
  t591 = (v7002 + extract<31:0>(v7026))
  t592 = (v7045 - v6932)
  t593 = (v7056 - extract<31:0>(v7043))
  t594 = extract<63:56>(v6980)
  t595 = extract<55:48>(v6980)
  t596 = extract<47:40>(v6980)
  t597 = extract<39:32>(v6980)
  t598 = extract<31:24>(v6980)
  t599 = extract<23:16>(v6980)
  t600 = extract<15:8>(v6980)
  t601 = (extract<31:0>(v7092) & extract<31:0>(v7112))
  t602 = (v7045 & 0x1ffffff)
  t603 = (v7065 & 0x1ffffff)
  t604 = (v6992 - v7127)
  t605 = (extract<31:0>(v6971) + extract<31:0>(v7026))
  t606 = (v7174 & 0x1ffffff)
  t607 = (extract<31:0>(v7197) & extract<31:0>(v7026))
  t608 = (v7199 | extract<31:0>(v7172))
  t609 = (v7135 - v7127)
  t610 = (v6932 + extract<31:0>(v7043))
  t611 = -(v7249)
  t612 = (v7258 & 0x1ffffff)
  t613 = (extract<31:0>(v7281) & extract<31:0>(v7043))
  t614 = (v7283 | extract<31:0>(v7247))
  t615 = (v7291 + v7119)
  t616 = (extract<31:0>(v7150) + extract<31:0>(v7143))
  t617 = (v7308 + v7207)
  t618 = (v7317 - v7299)
  t619 = extract<63:56>(v7351)
  t620 = extract<55:48>(v7351)
  t621 = extract<47:40>(v7351)
  t622 = extract<39:32>(v7351)
  t623 = extract<31:24>(v7351)
  t624 = extract<23:16>(v7351)
  t625 = extract<15:8>(v7351)
  t626 = extract<63:56>(v7495)
  t627 = extract<55:48>(v7495)
  t628 = extract<47:40>(v7495)
  t629 = extract<39:32>(v7495)
  t630 = extract<31:24>(v7495)
  t631 = extract<23:16>(v7495)
  t632 = extract<15:8>(v7495)
  t633 = extract<63:56>(v7562)
  t634 = extract<55:48>(v7562)
  t635 = extract<47:40>(v7562)
  t636 = extract<39:32>(v7562)
  t637 = extract<31:24>(v7562)
  t638 = extract<23:16>(v7562)
  t639 = extract<15:8>(v7562)
  t640 = extract<63:56>(v7584)
  t641 = extract<55:48>(v7584)
  t642 = extract<47:40>(v7584)
  t643 = extract<39:32>(v7584)
  t644 = extract<31:24>(v7584)
  t645 = extract<23:16>(v7584)
  t646 = extract<15:8>(v7584)
  t647 = (0x2742f342 | extract<31:0>(v7605))
  t648 = extract<31:0>((v7609 + v7605))
  t649 = (v7621 - v7613)
  t650 = (v7621 & 0x1ffffff)
  t651 = (v7626 & 0x1ffffff)
  t652 = extract<31:0>((v7664 + v7684))
  t653 = (0x13 | extract<31:0>(v7684))
  t654 = (0x142f342 - v7646)
  t655 = (v7654 - v7646)
  t656 = (v7691 + extract<31:0>(v7717))
  t657 = (v7753 & 0x1ffffff)
  t658 = (v7753 - v7694)
  t659 = (v7772 - extract<31:0>(v7734))
  t660 = (0x1ffffff & v7781)
  t661 = extract<31:0>(v7821)
  t662 = (0x13 - v7764)
  t663 = (extract<31:0>(v7684) + extract<31:0>(v7717))
  t664 = (v7855 & 0x1ffffff)
  t665 = (extract<31:0>(v7878) & extract<31:0>(v7717))
  t666 = (v7880 | extract<31:0>(v7853))
  t667 = (v7790 - v7764)
  t668 = (v7694 + extract<31:0>(v7734))
  t669 = -(v7913)
  t670 = (v7922 & 0x1ffffff)
  t671 = (extract<31:0>(v7945) & extract<31:0>(v7734))
  t672 = (v7947 | extract<31:0>(v7911))
  t673 = (v7955 + v7830)
  t674 = (v7972 + v7888)
  t675 = (v7981 - v7963)
  t676 = extract<63:56>(v8066)
  t677 = extract<55:48>(v8066)
  t678 = extract<47:40>(v8066)
  t679 = extract<39:32>(v8066)
  t680 = extract<31:24>(v8066)
  t681 = extract<23:16>(v8066)
  t682 = extract<15:8>(v8066)
  t683 = extract<63:56>(v8095)
  t684 = extract<55:48>(v8095)
  t685 = extract<47:40>(v8095)
  t686 = extract<39:32>(v8095)
  t687 = extract<31:24>(v8095)
  t688 = extract<23:16>(v8095)
  t689 = extract<15:8>(v8095)
  t690 = extract<63:56>(v8197)
  t691 = extract<55:48>(v8197)
  t692 = extract<47:40>(v8197)
  t693 = extract<39:32>(v8197)
  t694 = extract<31:24>(v8197)
  t695 = extract<23:16>(v8197)
  t696 = extract<15:8>(v8197)
  t697 = extract<63:56>(v8720)
  t698 = extract<55:48>(v8720)
  t699 = extract<47:40>(v8720)
  t700 = extract<39:32>(v8720)
  t701 = extract<31:24>(v8720)
  t702 = extract<23:16>(v8720)
  t703 = extract<15:8>(v8720)
  t704 = extract<63:56>(v8957)
  t705 = extract<55:48>(v8957)
  t706 = extract<47:40>(v8957)
  t707 = extract<39:32>(v8957)
  t708 = extract<31:24>(v8957)
  t709 = extract<23:16>(v8957)
  t710 = extract<15:8>(v8957)
  t711 = extract<63:56>(v8970)
  t712 = extract<55:48>(v8970)
  t713 = extract<47:40>(v8970)
  t714 = extract<39:32>(v8970)
  t715 = extract<31:24>(v8970)
  t716 = extract<23:16>(v8970)
  t717 = extract<15:8>(v8970)
  t718 = extract<63:56>(v8983)
  t719 = extract<55:48>(v8983)
  t720 = extract<47:40>(v8983)
  t721 = extract<39:32>(v8983)
  t722 = extract<31:24>(v8983)
  t723 = extract<23:16>(v8983)
  t724 = extract<15:8>(v8983)
  t725 = extract<63:56>(v8996)
  t726 = extract<55:48>(v8996)
  t727 = extract<47:40>(v8996)
  t728 = extract<39:32>(v8996)
  t729 = extract<31:24>(v8996)
  t730 = extract<23:16>(v8996)
  t731 = extract<15:8>(v8996)
  t732 = extract<63:56>(v9009)
  t733 = extract<55:48>(v9009)
  t734 = extract<47:40>(v9009)
  t735 = extract<39:32>(v9009)
  t736 = extract<31:24>(v9009)
  t737 = extract<23:16>(v9009)
  t738 = extract<15:8>(v9009)
  t739 = extract<63:56>(v9022)
  t740 = extract<55:48>(v9022)
  t741 = extract<47:40>(v9022)
  t742 = extract<39:32>(v9022)
  t743 = extract<31:24>(v9022)
  t744 = extract<23:16>(v9022)
  t745 = extract<15:8>(v9022)
  t746 = extract<63:56>(v9048)
  t747 = extract<55:48>(v9048)
  t748 = extract<47:40>(v9048)
  t749 = extract<39:32>(v9048)
  t750 = extract<31:24>(v9048)
  t751 = extract<23:16>(v9048)
  t752 = extract<15:8>(v9048)
  t753 = extract<63:56>(v8587)
  t754 = extract<55:48>(v8587)
  t755 = extract<47:40>(v8587)
  t756 = extract<39:32>(v8587)
  t757 = extract<31:24>(v8587)
  t758 = extract<23:16>(v8587)
  t759 = extract<15:8>(v8587)
  t760 = extract<63:56>(v8696)
  t761 = extract<55:48>(v8696)
  t762 = extract<47:40>(v8696)
  t763 = extract<39:32>(v8696)
  t764 = extract<31:24>(v8696)
  t765 = extract<23:16>(v8696)
  t766 = extract<15:8>(v8696)
  t767 = extract<63:56>(v9083)
  t768 = extract<55:48>(v9083)
  t769 = extract<47:40>(v9083)
  t770 = extract<39:32>(v9083)
  t771 = extract<31:24>(v9083)
  t772 = extract<23:16>(v9083)
  t773 = extract<15:8>(v9083)
  t774 = extract<63:56>(v8785)
  t775 = extract<55:48>(v8785)
  t776 = extract<47:40>(v8785)
  t777 = extract<39:32>(v8785)
  t778 = extract<31:24>(v8785)
  t779 = extract<23:16>(v8785)
  t780 = extract<15:8>(v8785)
  t781 = extract<63:56>(v9289)
  t782 = extract<55:48>(v9289)
  t783 = extract<47:40>(v9289)
  t784 = extract<39:32>(v9289)
  t785 = extract<31:24>(v9289)
  t786 = extract<23:16>(v9289)
  t787 = extract<15:8>(v9289)
  t788 = extract<63:56>(v9653)
  t789 = extract<55:48>(v9653)
  t790 = extract<47:40>(v9653)
  t791 = extract<39:32>(v9653)
  t792 = extract<31:24>(v9653)
  t793 = extract<23:16>(v9653)
  t794 = extract<15:8>(v9653)
  t795 = extract<63:56>(v9659)
  t796 = extract<55:48>(v9659)
  t797 = extract<47:40>(v9659)
  t798 = extract<39:32>(v9659)
  t799 = extract<31:24>(v9659)
  t800 = extract<23:16>(v9659)
  t801 = extract<15:8>(v9659)
  t802 = extract<63:56>(v9663)
  t803 = extract<55:48>(v9663)
  t804 = extract<47:40>(v9663)
  t805 = extract<39:32>(v9663)
  t806 = extract<31:24>(v9663)
  t807 = extract<23:16>(v9663)
  t808 = extract<15:8>(v9663)
  t809 = extract<63:56>(v9665)
  t810 = extract<55:48>(v9665)
  t811 = extract<47:40>(v9665)
  t812 = extract<39:32>(v9665)
  t813 = extract<31:24>(v9665)
  t814 = extract<23:16>(v9665)
  t815 = extract<15:8>(v9665)
  t816 = extract<63:56>(v9673)
  t817 = extract<55:48>(v9673)
  t818 = extract<47:40>(v9673)
  t819 = extract<39:32>(v9673)
  t820 = extract<31:24>(v9673)
  t821 = extract<23:16>(v9673)
  t822 = extract<15:8>(v9673)
  t823 = extract<63:56>(v9685)
  t824 = extract<55:48>(v9685)
  t825 = extract<47:40>(v9685)
  t826 = extract<39:32>(v9685)
  t827 = extract<31:24>(v9685)
  t828 = extract<23:16>(v9685)
  t829 = extract<15:8>(v9685)
  t830 = extract<63:56>(v9953)
  t831 = extract<55:48>(v9953)
  t832 = extract<47:40>(v9953)
  t833 = extract<39:32>(v9953)
  t834 = extract<31:24>(v9953)
  t835 = extract<23:16>(v9953)
  t836 = extract<15:8>(v9953)
  t837 = extract<63:56>(v10000)
  t838 = extract<55:48>(v10000)
  t839 = extract<47:40>(v10000)
  t840 = extract<39:32>(v10000)
  t841 = extract<31:24>(v10000)
  t842 = extract<23:16>(v10000)
  t843 = extract<15:8>(v10000)
  t844 = extract<63:56>(v9703)
  t845 = extract<55:48>(v9703)
  t846 = extract<47:40>(v9703)
  t847 = extract<39:32>(v9703)
  t848 = extract<31:24>(v9703)
  t849 = extract<23:16>(v9703)
  t850 = extract<15:8>(v9703)
  t851 = extract<63:56>(v9683)
  t852 = extract<55:48>(v9683)
  t853 = extract<47:40>(v9683)
  t854 = extract<39:32>(v9683)
  t855 = extract<31:24>(v9683)
  t856 = extract<23:16>(v9683)
  t857 = extract<15:8>(v9683)
  t858 = extract<63:56>(v10078)
  t859 = extract<55:48>(v10078)
  t860 = extract<47:40>(v10078)
  t861 = extract<39:32>(v10078)
  t862 = extract<31:24>(v10078)
  t863 = extract<23:16>(v10078)
  t864 = extract<15:8>(v10078)
  t865 = extract<63:56>(v9687)
  t866 = extract<55:48>(v9687)
  t867 = extract<47:40>(v9687)
  t868 = extract<39:32>(v9687)
  t869 = extract<31:24>(v9687)
  t870 = extract<23:16>(v9687)
  t871 = extract<15:8>(v9687)
  t872 = extract<63:56>(v9689)
  t873 = extract<55:48>(v9689)
  t874 = extract<47:40>(v9689)
  t875 = extract<39:32>(v9689)
  t876 = extract<31:24>(v9689)
  t877 = extract<23:16>(v9689)
  t878 = extract<15:8>(v9689)
  t879 = extract<63:56>(v9695)
  t880 = extract<55:48>(v9695)
  t881 = extract<47:40>(v9695)
  t882 = extract<39:32>(v9695)
  t883 = extract<31:24>(v9695)
  t884 = extract<23:16>(v9695)
  t885 = extract<15:8>(v9695)
  t886 = extract<63:56>(v10075)
  t887 = extract<55:48>(v10075)
  t888 = extract<47:40>(v10075)
  t889 = extract<39:32>(v10075)
  t890 = extract<31:24>(v10075)
  t891 = extract<23:16>(v10075)
  t892 = extract<15:8>(v10075)
  t893 = extract<63:56>(v9705)
  t894 = extract<55:48>(v9705)
  t895 = extract<47:40>(v9705)
  t896 = extract<39:32>(v9705)
  t897 = extract<31:24>(v9705)
  t898 = extract<23:16>(v9705)
  t899 = extract<15:8>(v9705)
  t900 = extract<63:56>(v9709)
  t901 = extract<55:48>(v9709)
  t902 = extract<47:40>(v9709)
  t903 = extract<39:32>(v9709)
  t904 = extract<31:24>(v9709)
  t905 = extract<23:16>(v9709)
  t906 = extract<15:8>(v9709)
  t907 = concat(v9766, v9767, v9768, v9769, v9770, v9771, v9772, v9773, v9747, v9748, v9749, v9750, v9751, v9752, v9753, v9754)
  t908 = concat(v9796, v9797, v9798, v9799, v9800, v9801, v9802, v9803, v9777, v9778, v9779, v9780, v9781, v9782, v9783, v9784)
  t909 = concat(v9837, v9838, v9839, v9840, v9841, v9842, v9843, v9844, v9826, v9827, v9828, v9829, v9830, v9831, v9832, v9833)
  t910 = concat(v9943, v9944, v9945, v9946, v9947, v9948, v9949, v9950, v9905, v9906, v9907, v9908, v9909, v9910, v9911, v9912)
  t911 = concat(v10133, v10134, v10135, v10136, v10137, v10138, v10139, v10140, v10122, v10123, v10124, v10125, v10126, v10127, v10128, v10129)
  t912 = concat(v10155, v10156, v10157, v10158, v10159, v10160, v10161, v10162, v10144, v10145, v10146, v10147, v10148, v10149, v10150, v10151)
  t913 = concat(v10196, v10197, v10198, v10199, v10200, v10201, v10202, v10203, v10177, v10178, v10179, v10180, v10181, v10182, v10183, v10184)
  t914 = concat(v10256, v10257, v10258, v10259, v10260, v10261, v10262, v10263, v10237, v10238, v10239, v10240, v10241, v10242, v10243, v10244)
  t915 = concat(v10286, v10287, v10288, v10289, v10290, v10291, v10292, v10293, v10267, v10268, v10269, v10270, v10271, v10272, v10273, v10274)
  t916 = concat(v10297, v10298, v10299, v10300, v10301, v10302, v10303, v10304, v10278, v10279, v10280, v10281, v10282, v10283, v10284, v10285)
  t917 = extract<63:56>(v11434)
  t918 = extract<55:48>(v11434)
  t919 = extract<47:40>(v11434)
  t920 = extract<39:32>(v11434)
  t921 = extract<31:24>(v11434)
  t922 = extract<23:16>(v11434)
  t923 = extract<15:8>(v11434)
  t924 = extract<63:56>(v11449)
  t925 = extract<55:48>(v11449)
  t926 = extract<47:40>(v11449)
  t927 = extract<39:32>(v11449)
  t928 = extract<31:24>(v11449)
  t929 = extract<23:16>(v11449)
  t930 = extract<15:8>(v11449)
  t931 = extract<63:56>(v11462)
  t932 = extract<55:48>(v11462)
  t933 = extract<47:40>(v11462)
  t934 = extract<39:32>(v11462)
  t935 = extract<31:24>(v11462)
  t936 = extract<23:16>(v11462)
  t937 = extract<15:8>(v11462)
  t938 = extract<63:56>(v11479)
  t939 = extract<55:48>(v11479)
  t940 = extract<47:40>(v11479)
  t941 = extract<39:32>(v11479)
  t942 = extract<31:24>(v11479)
  t943 = extract<23:16>(v11479)
  t944 = extract<15:8>(v11479)
  t945 = extract<63:56>(v11494)
  t946 = extract<55:48>(v11494)
  t947 = extract<47:40>(v11494)
  t948 = extract<39:32>(v11494)
  t949 = extract<31:24>(v11494)
  t950 = extract<23:16>(v11494)
  t951 = extract<15:8>(v11494)
  t952 = extract<63:56>(v11492)
  t953 = extract<55:48>(v11492)
  t954 = extract<47:40>(v11492)
  t955 = extract<39:32>(v11492)
  t956 = extract<31:24>(v11492)
  t957 = extract<23:16>(v11492)
  t958 = extract<15:8>(v11492)
  t959 = ((v11560 == 1) ? 0x1 : 0x0)
  t960 = extract<63:56>(v11622)
  t961 = extract<55:48>(v11622)
  t962 = extract<47:40>(v11622)
  t963 = extract<39:32>(v11622)
  t964 = extract<31:24>(v11622)
  t965 = extract<23:16>(v11622)
  t966 = extract<15:8>(v11622)
  t967 = extract<63:56>(v11697)
  t968 = extract<55:48>(v11697)
  t969 = extract<47:40>(v11697)
  t970 = extract<39:32>(v11697)
  t971 = extract<31:24>(v11697)
  t972 = extract<23:16>(v11697)
  t973 = extract<15:8>(v11697)
  t974 = extract<63:56>(v11675)
  t975 = extract<55:48>(v11675)
  t976 = extract<47:40>(v11675)
  t977 = extract<39:32>(v11675)
  t978 = extract<31:24>(v11675)
  t979 = extract<23:16>(v11675)
  t980 = extract<15:8>(v11675)
  t981 = extract<63:56>(v11677)
  t982 = extract<55:48>(v11677)
  t983 = extract<47:40>(v11677)
  t984 = extract<39:32>(v11677)
  t985 = extract<31:24>(v11677)
  t986 = extract<23:16>(v11677)
  t987 = extract<15:8>(v11677)
  t988 = extract<63:56>(v11679)
  t989 = extract<55:48>(v11679)
  t990 = extract<47:40>(v11679)
  t991 = extract<39:32>(v11679)
  t992 = extract<31:24>(v11679)
  t993 = extract<23:16>(v11679)
  t994 = extract<15:8>(v11679)
  t995 = extract<63:56>(v11681)
  t996 = extract<55:48>(v11681)
  t997 = extract<47:40>(v11681)
  t998 = extract<39:32>(v11681)
  t999 = extract<31:24>(v11681)
  t1000 = extract<23:16>(v11681)
  t1001 = extract<15:8>(v11681)
  t1002 = extract<63:56>(v11616)
  t1003 = extract<55:48>(v11616)
  t1004 = extract<47:40>(v11616)
  t1005 = extract<39:32>(v11616)
  t1006 = extract<31:24>(v11616)
  t1007 = extract<23:16>(v11616)
  t1008 = extract<15:8>(v11616)
  t1009 = extract<63:56>(v11647)
  t1010 = extract<55:48>(v11647)
  t1011 = extract<47:40>(v11647)
  t1012 = extract<39:32>(v11647)
  t1013 = extract<31:24>(v11647)
  t1014 = extract<23:16>(v11647)
  t1015 = extract<15:8>(v11647)
  t1016 = extract<63:56>(v11651)
  t1017 = extract<55:48>(v11651)
  t1018 = extract<47:40>(v11651)
  t1019 = extract<39:32>(v11651)
  t1020 = extract<31:24>(v11651)
  t1021 = extract<23:16>(v11651)
  t1022 = extract<15:8>(v11651)
  t1023 = extract<63:56>(v11655)
  t1024 = extract<55:48>(v11655)
  t1025 = extract<47:40>(v11655)
  t1026 = extract<39:32>(v11655)
  t1027 = extract<31:24>(v11655)
  t1028 = extract<23:16>(v11655)
  t1029 = extract<15:8>(v11655)
  t1030 = extract<63:56>(v11889)
  t1031 = extract<55:48>(v11889)
  t1032 = extract<47:40>(v11889)
  t1033 = extract<39:32>(v11889)
  t1034 = extract<31:24>(v11889)
  t1035 = extract<23:16>(v11889)
  t1036 = extract<15:8>(v11889)
  t1037 = extract<63:56>(v11897)
  t1038 = extract<55:48>(v11897)
  t1039 = extract<47:40>(v11897)
  t1040 = extract<39:32>(v11897)
  t1041 = extract<31:24>(v11897)
  t1042 = extract<23:16>(v11897)
  t1043 = extract<15:8>(v11897)
  t1044 = extract<63:56>(v11929)
  t1045 = extract<55:48>(v11929)
  t1046 = extract<47:40>(v11929)
  t1047 = extract<39:32>(v11929)
  t1048 = extract<31:24>(v11929)
  t1049 = extract<23:16>(v11929)
  t1050 = extract<15:8>(v11929)
  t1051 = extract<63:56>(v11927)
  t1052 = extract<55:48>(v11927)
  t1053 = extract<47:40>(v11927)
  t1054 = extract<39:32>(v11927)
  t1055 = extract<31:24>(v11927)
  t1056 = extract<23:16>(v11927)
  t1057 = extract<15:8>(v11927)
  t1058 = extract<7:0>(v12075)
  t1059 = (0x2 * extract<7:0>(v12075))
  t1060 = (0x3 * extract<7:0>(v12075))
  t1061 = (0x4 * extract<7:0>(v12075))
  t1062 = (0x5 * extract<7:0>(v12075))
  t1063 = (0x6 * extract<7:0>(v12075))
  t1064 = (0x7 * extract<7:0>(v12075))
  t1065 = (0x8 * extract<7:0>(v12075))
  t1066 = (0x9 * extract<7:0>(v12075))
  t1067 = (0xa * extract<7:0>(v12075))
  t1068 = (0xb * extract<7:0>(v12075))
  t1069 = (0xc * extract<7:0>(v12075))
  t1070 = (0xd * extract<7:0>(v12075))
  t1071 = (0xe * extract<7:0>(v12075))
  t1072 = (0xf * extract<7:0>(v12075))
  t1073 = (0x10 * extract<7:0>(v12075))
  t1074 = (0x11 * extract<7:0>(v12075))
  t1075 = (0x12 * extract<7:0>(v12075))
  t1076 = (0x13 * extract<7:0>(v12075))
  t1077 = (0x14 * extract<7:0>(v12075))
  t1078 = (0x15 * extract<7:0>(v12075))
  t1079 = (0x16 * extract<7:0>(v12075))
  t1080 = (0x17 * extract<7:0>(v12075))
  t1081 = (0x18 * extract<7:0>(v12075))
  t1082 = (0x19 * extract<7:0>(v12075))
  t1083 = (0x1a * extract<7:0>(v12075))
  t1084 = (0x1b * extract<7:0>(v12075))
  t1085 = (0x1c * extract<7:0>(v12075))
  t1086 = (0x1d * extract<7:0>(v12075))
  t1087 = (0x1e * extract<7:0>(v12075))
  t1088 = (0x1f * extract<7:0>(v12075))
  t1089 = (0x20 * extract<7:0>(v12075))
  t1090 = (0x21 * extract<7:0>(v12075))
  t1091 = (0x22 * extract<7:0>(v12075))
  t1092 = (0x23 * extract<7:0>(v12075))
  t1093 = (0x24 * extract<7:0>(v12075))
  t1094 = (0x25 * extract<7:0>(v12075))
  t1095 = (0x26 * extract<7:0>(v12075))
  t1096 = (0x27 * extract<7:0>(v12075))
  t1097 = (0x28 * extract<7:0>(v12075))
  t1098 = (0x29 * extract<7:0>(v12075))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419fb169: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140746b19: mov rbp, rsp
    rbp = v2770;

    // 0x140746b23: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140746b2e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140746b37: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140746b43: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140746b5c: imul rsi, rax
    rsi = t1;

    // 0x140746b65: mov ecx, esi
    rcx = t2;

    // 0x140746b67: and ecx, ebx
    rcx = t3;

    // 0x140746b69: lea eax, [rsi + 0x20]
    rax = t4;

    // 0x140746b6c: and eax, ebx
    rax = t5;

    // 0x140746b6e: mov rdx, rsi
    rdx = v2846;

    // 0x140746b71: mov rdi, rsi
    rdi = v2846;

    // 0x140746b7b: shr rdx, 0x19
    rdx = t6;

    // 0x140746b7f: mov esi, edx
    rsi = t7;

    // 0x140746b81: and esi, ebx
    rsi = t8;

    // 0x140746b85: adc edx, 0
    rdx = t9;

    // 0x140746b88: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140746b90: mov ecx, edx
    rcx = t9;

    // 0x140746b92: and ecx, ebx
    rcx = t10;

    // 0x140746b94: shl rdx, 0x19
    rdx = t11;

    // 0x140746b98: or rax, rdx
    rax = t12;

    // 0x140746b9b: mov rdx, rdi
    rdx = v2876;

    // 0x140746b9e: shr rdx, 0x32
    rdx = t13;

    // 0x140746ba4: adc dx, 0
    rdx = t14;

    // 0x140746ba8: movzx ecx, dx
    rcx = t15;

    // 0x140746bab: shl rcx, 0x32
    rcx = t16;

    // 0x140746bb9: and rax, rdx
    rax = t17;

    // 0x140746bbc: or rax, rcx
    rax = t18;

    // 0x140746bdc: sub rcx, rax
    rcx = t19;

    // 0x140746bdf: imul rcx, rdx
    rcx = v3034;

    // 0x140746bef: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140746bf8: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140746c00: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140746c0f: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140746c1e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140746c2d: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140746c3c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140746c4b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140746c5a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140746c69: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140746c86: mov rdi, r11
    rdi = v3178;

    // 0x140746c89: xor rdi, rax
    rdi = v3180;

    // 0x140746c90: mov rcx, rdi
    rcx = v3191;

    // 0x140746c97: mov rsi, rdi
    rsi = v3191;

    // 0x140746cab: mov r9, r11
    r9 = v3178;

    // 0x140746cae: xor r9, r8
    r9 = v3220;

    // 0x140746cb5: mov rcx, r9
    rcx = v3231;

    // 0x140746cbc: mov r10, r9
    r10 = v3231;

    // 0x140746cee: mov r8, r11
    r8 = v3178;

    // 0x140746cf1: xor r8, rax
    r8 = v3298;

    // 0x140746cf8: mov rcx, r8
    rcx = v3309;

    // 0x140746cff: mov r9, r8
    r9 = v3309;

    // 0x140746d13: mov r15, rsi
    r15 = v3267;

    // 0x140746d31: mov rdx, r14
    rdx = v2924;

    // 0x140746d81: mov r8, r11
    r8 = v3178;

    // 0x140746d84: xor r8, rdi
    r8 = v3451;

    // 0x140746d8b: mov rcx, r8
    rcx = v3462;

    // 0x140746d92: mov r9, r8
    r9 = v3462;

    // 0x140746dfc: sub rax, rdi
    rax = v3582;

    // 0x140746dff: imul rax, qword ptr [rbp - 8]
    rax = v3584;

    // 0x140746e12: add rdi, rcx
    rdi = v3607;

    // 0x140746e1b: mov r8, rdx
    r8 = v3380;

    // 0x140746e30: mov rax, r11
    rax = v3178;

    // 0x140746e70: mov r14, rax
    r14 = v3673;

    // 0x140746eb9: mov r11, r8
    r11 = v3647;

    // 0x140746ec6: mov r8, r13
    r8 = v3540;

    // 0x140746ec9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3074;

    // 0x140746eef: mov rbx, r14
    rbx = v3906;

    // 0x140746efc: sub rax, rdi
    rax = v3929;

    // 0x140746f02: mov r14, rdx
    r14 = v3880;

    // 0x140746f05: add rsi, rdi
    rsi = v3945;

    // 0x140746f08: mov rdx, qword ptr [rbp - 8]
    rdx = v3019;

    // 0x140746f0c: imul rax, rdx
    rax = v3937;

    // 0x140746f2c: sub rbx, r8
    rbx = v4022;

    // 0x140746f2f: add r8, rcx
    r8 = v3849;

    // 0x140746f36: imul rbx, rdx
    rbx = v4030;

    // 0x140746f64: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2831;

    // 0x140746f6b: mov eax, ecx
    rax = t20;

    // 0x140746f6d: and eax, esi
    rax = t21;

    // 0x140746f6f: lea edi, [rcx + 0x30]
    rdi = t22;

    // 0x140746f72: and edi, esi
    rdi = t23;

    // 0x140746f74: mov r12, rcx
    r12 = v4105;

    // 0x140746f77: mov r9, rcx
    r9 = v4105;

    // 0x140746f7a: shr r12, 0x1b
    r12 = t24;

    // 0x140746f7e: mov edx, r12d
    rdx = t25;

    // 0x140746f81: and edx, esi
    rdx = t26;

    // 0x140746f85: adc r12d, 0
    r12 = t27;

    // 0x140746f89: mov ecx, r12d
    rcx = t27;

    // 0x140746f8c: shl r12, 0x1b
    r12 = t28;

    // 0x140746f90: or rdi, r12
    rdi = t29;

    // 0x140746f93: and ecx, esi
    rcx = t30;

    // 0x140746f95: mov rax, r9
    rax = v4131;

    // 0x140746f98: shr rax, 0x36
    rax = t31;

    // 0x140746f9e: adc ax, 0
    rax = t32;

    // 0x140746fac: and rdi, rcx
    rdi = t33;

    // 0x140746faf: mov r12, rbx
    r12 = v4083;

    // 0x140746fb5: add r12, rdi
    r12 = t34;

    // 0x140746fb8: movzx eax, ax
    rax = t35;

    // 0x140746fbb: shl rax, 0x36
    rax = t36;

    // 0x140746fbf: add r12, rax
    r12 = t37;

    // 0x140746fc2: sub r12, r13
    r12 = v4255;

    // 0x140746fc5: mov r11, qword ptr [rbp - 8]
    r11 = v3019;

    // 0x140746fc9: imul r12, r11
    r12 = v4263;

    // 0x140746fda: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3647;

    // 0x140746fec: sub rbx, r13
    rbx = v4298;

    // 0x140746ff2: add r8, r13
    r8 = v4314;

    // 0x140746ff5: sub rbx, r12
    rbx = t38;

    // 0x140746ff8: add r8, r12
    r8 = t39;

    // 0x140746fff: add r8, rbx
    r8 = v4338;

    // 0x14074703d: mov r14, qword ptr [rbp - 0x38]
    r14 = v3523;

    // 0x14074705e: lea rcx, [rsi + r15]
    rcx = v4390;

    // 0x140747078: imul rbx, r11
    rbx = v4448;

    // 0x1407470ae: sub r10, r12
    r10 = v4537;

    // 0x1407470b8: add rsi, r15
    rsi = v4561;

    // 0x1407470be: add rsi, r12
    rsi = v4577;

    // 0x1407470c5: add rsi, r10
    rsi = v4585;

    // 0x1407470f9: imul rdx, r11
    rdx = v4644;

    // 0x14074710a: mov r12, rdi
    r12 = v4286;

    // 0x14074713b: mov rdi, r9
    rdi = v4296;

    // 0x14074713e: add rcx, rsi
    rcx = v4711;

    // 0x140747152: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3178;

    // 0x140747159: xor rdx, rax
    rdx = v4744;

    // 0x140747160: mov rcx, rdx
    rcx = v4755;

    // 0x140747167: mov rsi, rdx
    rsi = v4755;

    // 0x14074717c: mov r9, rsi
    r9 = v4795;

    // 0x140747190: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3165;

    // 0x140747197: mov rdx, rsi
    rdx = v4817;

    // 0x14074719a: xor rdx, rbx
    rdx = t40;

    // 0x14074719d: imul rdx, rbx
    rdx = t41;

    // 0x1407471a1: mov rcx, rdx
    rcx = v4828;

    // 0x1407471a4: shr rcx, 0x3c
    rcx = t42;

    // 0x1407471a8: mov rax, rdx
    rax = v4828;

    // 0x1407471ab: shr rax, 0x20
    rax = t43;

    // 0x1407471af: shr rax, cl
    rax = t44;

    // 0x1407471b2: xor rax, rdx
    rax = t45;

    // 0x1407471bf: mov r8, rsi
    r8 = v4817;

    // 0x1407471c2: mov r10, rsi
    r10 = v4817;

    // 0x1407471c5: xor r8, rdx
    r8 = t46;

    // 0x1407471c8: imul r8, rdx
    r8 = t47;

    // 0x1407471cc: mov rcx, r8
    rcx = v4877;

    // 0x1407471cf: shr rcx, 0x3c
    rcx = t48;

    // 0x1407471d3: mov rsi, r8
    rsi = v4877;

    // 0x1407471d6: shr rsi, 0x20
    rsi = t49;

    // 0x1407471da: shr rsi, cl
    rsi = t50;

    // 0x1407471dd: imul rax, rbx
    rax = t51;

    // 0x1407471e1: xor rsi, r8
    rsi = t52;

    // 0x1407471e4: imul rsi, rdx
    rsi = t53;

    // 0x1407471e8: xor rax, rsi
    rax = t54;

    // 0x1407471f5: mov r8, r10
    r8 = v4868;

    // 0x1407471f8: xor r8, rdx
    r8 = t55;

    // 0x1407471fb: imul r8, rdx
    r8 = t56;

    // 0x1407471ff: mov rcx, r8
    rcx = v4939;

    // 0x140747202: shr rcx, 0x3c
    rcx = t57;

    // 0x140747206: mov rbx, r8
    rbx = v4939;

    // 0x140747209: shr rbx, 0x20
    rbx = t58;

    // 0x14074720d: shr rbx, cl
    rbx = t59;

    // 0x14074721a: xor rcx, rax
    rcx = t60;

    // 0x14074721d: xor rbx, r8
    rbx = t61;

    // 0x140747220: imul rbx, rdx
    rbx = t62;

    // 0x140747224: xor rbx, rsi
    rbx = t63;

    // 0x140747231: xor rdx, rbx
    rdx = t64;

    // 0x140747243: or rdx, rcx
    rdx = t65;

    // 0x140747246: sete bl
    rbx = t66;

    // 0x140747253: mov r8, r10
    r8 = v4868;

    // 0x140747256: xor r8, rdx
    r8 = t67;

    // 0x140747259: imul r8, rdx
    r8 = t68;

    // 0x14074725d: mov rcx, r8
    rcx = v5041;

    // 0x140747260: shr rcx, 0x3c
    rcx = t69;

    // 0x140747264: mov r15, r8
    r15 = v5041;

    // 0x140747267: shr r15, 0x20
    r15 = t70;

    // 0x14074726b: shr r15, cl
    r15 = t71;

    // 0x14074726e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3592;

    // 0x140747272: mov r9, qword ptr [rbp - 0x28]
    r9 = v3626;

    // 0x14074727e: xor r15, r8
    r15 = t72;

    // 0x140747281: imul r15, rdx
    r15 = t73;

    // 0x140747285: xor r15, rsi
    r15 = t74;

    // 0x140747297: sete dl
    rdx = t75;

    // 0x14074729a: mov r10, rdx
    r10 = v5118;

    // 0x1407472a7: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3100;

    // 0x1407472ae: mov r8, r9
    r8 = v5124;

    // 0x1407472b1: xor r8, rdx
    r8 = v5122;

    // 0x1407472b8: mov rcx, r8
    rcx = v5135;

    // 0x1407472bf: mov rsi, r8
    rsi = v5135;

    // 0x1407472c9: and r10d, ebx
    r10 = t76;

    // 0x1407472cc: mov rbx, r10
    rbx = v5165;

    // 0x1407472e4: mov r8, r9
    r8 = v5124;

    // 0x1407472e7: mov r14, r9
    r14 = v5124;

    // 0x1407472ea: xor r8, rdx
    r8 = v5196;

    // 0x1407472f1: mov rcx, r8
    rcx = v5209;

    // 0x1407472f8: mov r10, r8
    r10 = v5209;

    // 0x140747323: mov r8, r14
    r8 = v5200;

    // 0x140747326: xor r8, rdx
    r8 = v5265;

    // 0x14074732d: mov rcx, r8
    rcx = v5276;

    // 0x140747334: mov r10, r8
    r10 = v5276;

    // 0x140747355: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3523;

    // 0x140747359: or rdx, rbx
    rdx = v5172;

    // 0x140747360: imul rax, rdx
    rax = t77;

    // 0x140747378: sub r8, rax
    r8 = t78;

    // 0x14074737b: imul r8, rdx
    r8 = v5378;

    // 0x14074738f: mov r10, r14
    r10 = v5200;

    // 0x140747392: xor r10, r9
    r10 = v5399;

    // 0x140747399: mov rcx, r10
    rcx = v5410;

    // 0x1407473a0: mov rbx, r10
    rbx = v5410;

    // 0x1407473b1: mov r9, r11
    r9 = v4271;

    // 0x1407473cc: mov r11, rdx
    r11 = v5483;

    // 0x1407473dd: mov r10, r14
    r10 = v5200;

    // 0x1407473e0: xor r10, r9
    r10 = v5489;

    // 0x1407473e7: mov rcx, r10
    rcx = v5500;

    // 0x1407473ee: mov rbx, r10
    rbx = v5500;

    // 0x140747409: add r8, rax
    r8 = t79;

    // 0x14074740c: sub rbx, r8
    rbx = t80;

    // 0x140747419: add r13, rbx
    r13 = t81;

    // 0x140747426: mov r9, r14
    r9 = v5200;

    // 0x140747429: xor r9, rsi
    r9 = v5591;

    // 0x140747430: mov rcx, r9
    rcx = v5602;

    // 0x140747437: mov rdx, r9
    rdx = v5602;

    // 0x140747445: add r13, r8
    r13 = v5565;

    // 0x140747459: mov r9, r14
    r9 = v5200;

    // 0x14074745c: xor r9, r8
    r9 = v5654;

    // 0x140747463: mov rcx, r9
    rcx = v5665;

    // 0x14074746a: mov rsi, r9
    rsi = v5665;

    // 0x140747488: mov r9, r14
    r9 = v5200;

    // 0x14074748b: xor r9, r8
    r9 = v5712;

    // 0x140747492: mov rcx, r9
    rcx = v5723;

    // 0x140747499: mov r10, r9
    r10 = v5723;

    // 0x1407474ca: mov rdx, r12
    rdx = v4665;

    // 0x1407474da: sub r9, r13
    r9 = t82;

    // 0x1407474e8: mov rax, r9
    rax = v5822;

    // 0x140747502: mov r8, r14
    r8 = v5200;

    // 0x140747505: xor r8, rdi
    r8 = v5855;

    // 0x14074750c: mov rcx, r8
    rcx = v5866;

    // 0x140747513: mov r9, r8
    r9 = v5866;

    // 0x140747542: mov r11, rdi
    r11 = v5929;

    // 0x140747556: mov r8, r14
    r8 = v5200;

    // 0x140747559: xor r8, rdi
    r8 = v5949;

    // 0x140747560: mov rcx, r8
    rcx = v5960;

    // 0x140747567: mov r9, r8
    r9 = v5960;

    // 0x140747582: mov rcx, r9
    rcx = v6000;

    // 0x140747585: sub rcx, r13
    rcx = t83;

    // 0x140747588: sub rcx, rax
    rcx = v6020;

    // 0x140747595: add rdi, rcx
    rdi = t84;

    // 0x1407475a2: mov r15, qword ptr [rbp - 0x40]
    r15 = v3059;

    // 0x1407475a6: mov r8, r15
    r8 = v6048;

    // 0x1407475a9: xor r8, rsi
    r8 = t85;

    // 0x1407475ac: imul r8, rsi
    r8 = t86;

    // 0x1407475b0: mov rcx, r8
    rcx = v6059;

    // 0x1407475b3: shr rcx, 0x3c
    rcx = t87;

    // 0x1407475b7: mov r9, r8
    r9 = v6059;

    // 0x1407475ba: shr r9, 0x20
    r9 = t88;

    // 0x1407475be: shr r9, cl
    r9 = t89;

    // 0x1407475cb: mov rbx, r15
    rbx = v6048;

    // 0x1407475ce: mov rax, r15
    rax = v6048;

    // 0x1407475d1: xor rbx, r10
    rbx = t90;

    // 0x1407475d4: imul rbx, r10
    rbx = t91;

    // 0x1407475d8: mov rcx, rbx
    rcx = v6101;

    // 0x1407475db: shr rcx, 0x3c
    rcx = t92;

    // 0x1407475df: mov r15, rbx
    r15 = v6101;

    // 0x1407475e2: shr r15, 0x20
    r15 = t93;

    // 0x1407475e6: shr r15, cl
    r15 = t94;

    // 0x1407475e9: xor r9, r8
    r9 = t95;

    // 0x1407475ec: imul r9, rsi
    r9 = t96;

    // 0x1407475f0: xor r15, rbx
    r15 = t97;

    // 0x1407475f3: imul r15, r10
    r15 = t98;

    // 0x1407475f7: xor r15, r9
    r15 = t99;

    // 0x140747604: xor rsi, r15
    rsi = t100;

    // 0x140747611: mov r10, rax
    r10 = v6092;

    // 0x140747614: xor r10, r8
    r10 = t101;

    // 0x140747617: imul r10, r8
    r10 = t102;

    // 0x14074761b: mov rcx, r10
    rcx = v6179;

    // 0x14074761e: shr rcx, 0x3c
    rcx = t103;

    // 0x140747622: mov rbx, r10
    rbx = v6179;

    // 0x140747625: shr rbx, 0x20
    rbx = t104;

    // 0x140747629: shr rbx, cl
    rbx = t105;

    // 0x14074762c: xor rbx, r10
    rbx = t106;

    // 0x14074762f: imul rbx, r8
    rbx = t107;

    // 0x140747633: xor rbx, r9
    rbx = t108;

    // 0x140747640: xor r8, rbx
    r8 = t109;

    // 0x14074764d: mov rbx, rax
    rbx = v6092;

    // 0x140747650: mov r12, rax
    r12 = v6092;

    // 0x140747653: xor rbx, r10
    rbx = t110;

    // 0x140747656: imul rbx, r10
    rbx = t111;

    // 0x14074765a: mov rcx, rbx
    rcx = v6248;

    // 0x14074765d: shr rcx, 0x3c
    rcx = t112;

    // 0x140747661: mov r15, rbx
    r15 = v6248;

    // 0x140747664: shr r15, 0x20
    r15 = t113;

    // 0x140747668: shr r15, cl
    r15 = t114;

    // 0x14074766b: or r8, rsi
    r8 = t115;

    // 0x14074766e: xor r15, rbx
    r15 = t116;

    // 0x140747671: imul r15, r10
    r15 = t117;

    // 0x140747675: xor r15, r9
    r15 = t118;

    // 0x140747682: xor rcx, r15
    rcx = t119;

    // 0x140747689: mov r15, qword ptr [rbp - 0x68]
    r15 = v4516;

    // 0x140747692: mov r14, rdx
    r14 = v5790;

    // 0x140747695: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5822;

    // 0x14074769d: add rsi, r13
    rsi = v5635;

    // 0x1407476aa: sub r10, rsi
    r10 = t120;

    // 0x1407476b8: or rcx, r8
    rcx = t121;

    // 0x1407476bb: mov rax, qword ptr [rbp - 0x78]
    rax = v4038;

    // 0x1407476bf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4057;

    // 0x1407476d7: mov rax, qword ptr [rbp - 0x50]
    rax = v3969;

    // 0x1407476eb: sete cl
    rcx = t122;

    // 0x1407476f1: mov r15, rcx
    r15 = v6412;

    // 0x1407476fe: mov rax, r12
    rax = v6239;

    // 0x140747701: xor rax, r8
    rax = t123;

    // 0x140747704: imul rax, r8
    rax = t124;

    // 0x140747708: mov rcx, rax
    rcx = v6432;

    // 0x14074770b: shr rcx, 0x3c
    rcx = t125;

    // 0x14074770f: mov r11, rax
    r11 = v6432;

    // 0x140747712: shr r11, 0x20
    r11 = t126;

    // 0x140747716: shr r11, cl
    r11 = t127;

    // 0x140747719: xor r11, rax
    r11 = t128;

    // 0x14074771c: imul r11, r8
    r11 = t129;

    // 0x140747720: xor r11, r9
    r11 = t130;

    // 0x140747727: sub r11, r13
    r11 = t131;

    // 0x14074772a: sub r11, rdx
    r11 = v6490;

    // 0x14074772d: sub r11, rdi
    r11 = v6498;

    // 0x140747730: sub r11, r10
    r11 = v6506;

    // 0x14074773d: add rax, r11
    rax = t132;

    // 0x140747740: add rsi, qword ptr [rbp - 0x110]
    rsi = t133;

    // 0x140747747: add rsi, r10
    rsi = v6532;

    // 0x140747754: add rcx, rsi
    rcx = t134;

    // 0x14074775b: mov rsi, r15
    rsi = v6419;

    // 0x140747762: add rcx, rax
    rcx = v6550;

    // 0x140747775: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x140747779: sub rdx, rbx
    rdx = v6618;

    // 0x14074777c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5334;

    // 0x140747780: imul rcx, rdx
    rcx = t135;

    // 0x1407477a2: mov r15, qword ptr [rbp - 0x88]
    r15 = v3152;

    // 0x1407477a9: xor rdi, r15
    rdi = t136;

    // 0x1407477ac: add rbx, rcx
    rbx = v6630;

    // 0x1407477af: sub rdi, rbx
    rdi = t137;

    // 0x1407477b2: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6681;

    // 0x1407477b7: add rcx, rdi
    rcx = t138;

    // 0x1407477ba: sub rdx, rcx
    rdx = t139;

    // 0x1407477de: xor rcx, r15
    rcx = t140;

    // 0x1407477e1: sub rcx, rbx
    rcx = t141;

    // 0x1407477e4: sub rcx, rdi
    rcx = t142;

    // 0x1407477e7: add rdi, rbx
    rdi = t143;

    // 0x1407477ea: mov rax, rdx
    rax = v6701;

    // 0x1407477f2: sub rcx, rax
    rcx = v6754;

    // 0x1407477f5: sub rdx, rax
    rdx = v6701;

    // 0x1407477f8: add rdi, rax
    rdi = v6762;

    // 0x140747800: sub rdx, rcx
    rdx = v6784;

    // 0x140747803: add rdi, rcx
    rdi = v6792;

    // 0x140747806: mov r13, qword ptr [rbp - 0x98]
    r13 = v5929;

    // 0x14074780d: or r13, rsi
    r13 = v6562;

    // 0x140747810: mov rax, r13
    rax = v6822;

    // 0x140747813: or rax, qword ptr [rbp - 0x28]
    rax = v6350;

    // 0x14074781f: add rdi, rdx
    rdi = v6812;

    // 0x140747830: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t144;

    // 0x140747838: mov eax, ecx
    rax = t145;

    // 0x14074783a: and eax, r15d
    rax = t146;

    // 0x14074783d: add eax, eax
    rax = t147;

    // 0x14074783f: lea ebx, [rcx + r15]
    rbx = t148;

    // 0x140747843: mov r8, rcx
    r8 = v6874;

    // 0x140747846: mov r11d, ebx
    r11 = t148;

    // 0x140747849: sub ebx, eax
    rbx = t149;

    // 0x14074784b: mov rsi, r15
    rsi = v6664;

    // 0x14074784e: shr rsi, 0x18
    rsi = t150;

    // 0x140747852: mov rdx, rcx
    rdx = v6874;

    // 0x140747855: shr rdx, 0x18
    rdx = t151;

    // 0x140747859: and esi, edx
    rsi = t152;

    // 0x14074785b: mov edx, r8d
    rdx = t153;

    // 0x140747863: and edx, edi
    rdx = t154;

    // 0x140747865: and r11d, edi
    r11 = t155;

    // 0x140747868: and ebx, edi
    rbx = t156;

    // 0x14074786a: mov rcx, r15
    rcx = v6664;

    // 0x14074786d: shr rcx, 0x19
    rcx = t157;

    // 0x140747871: mov r9, r8
    r9 = v6901;

    // 0x140747874: mov r10, r8
    r10 = v6901;

    // 0x140747877: shr r9, 0x19
    r9 = t158;

    // 0x14074787b: mov r8d, r9d
    r8 = t159;

    // 0x14074787e: and r8d, edi
    r8 = t160;

    // 0x140747886: add r9d, ecx
    r9 = t161;

    // 0x14074788e: seta dil
    rdi = t162;

    // 0x140747898: seta r14b
    r14 = t163;

    // 0x14074789c: add r9d, edi
    r9 = t164;

    // 0x14074789f: mov edx, r9d
    rdx = t164;

    // 0x1407478a2: sub r9d, esi
    r9 = t165;

    // 0x1407478a5: sub r9d, r14d
    r9 = t166;

    // 0x1407478a8: mov r12d, r9d
    r12 = t166;

    // 0x1407478ab: shl r9, 0x19
    r9 = t167;

    // 0x1407478af: or rbx, r9
    rbx = t168;

    // 0x1407478b2: mov r9, r15
    r9 = v6664;

    // 0x1407478b5: shr r15, 0x31
    r15 = t169;

    // 0x1407478b9: mov r11, r10
    r11 = v6980;

    // 0x1407478c3: shr r10, 0x31
    r10 = t170;

    // 0x1407478c7: and r15d, r10d
    r15 = t171;

    // 0x1407478ca: and edx, eax
    rdx = t172;

    // 0x1407478cc: and r12d, eax
    r12 = t173;

    // 0x1407478cf: shr r9, 0x32
    r9 = t174;

    // 0x1407478d3: shr r11, 0x32
    r11 = t175;

    // 0x1407478dd: seta r10b
    r10 = t176;

    // 0x1407478e1: add ecx, edi
    rcx = t177;

    // 0x1407478ec: sete r8b
    r8 = t178;

    // 0x1407478f0: and r8d, edi
    r8 = t179;

    // 0x1407478f3: or r8d, r10d
    r8 = t180;

    // 0x140747905: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4350;

    // 0x140747914: seta al
    rax = t181;

    // 0x140747917: add esi, r14d
    rsi = t182;

    // 0x14074791a: neg esi
    rsi = t183;

    // 0x140747924: sete cl
    rcx = t184;

    // 0x140747927: and ecx, r14d
    rcx = t185;

    // 0x14074792a: or ecx, eax
    rcx = t186;

    // 0x14074792c: add ecx, r15d
    rcx = t187;

    // 0x14074792f: add r11d, r9d
    r11 = t188;

    // 0x140747932: add r11d, r8d
    r11 = t189;

    // 0x140747935: sub r11d, ecx
    r11 = t190;

    // 0x140747938: shl r11, 0x32
    r11 = t191;

    // 0x140747946: and rbx, rax
    rbx = t192;

    // 0x140747949: or rbx, r11
    rbx = t193;

    // 0x140747964: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2818;

    // 0x14074796b: sub rdx, rbx
    rdx = t194;

    // 0x14074796e: mov rcx, rdx
    rcx = v7377;

    // 0x140747971: mov rsi, rdx
    rsi = v7377;

    // 0x140747974: imul rcx, qword ptr [rbp - 0x30]
    rcx = t195;

    // 0x140747979: sub rax, rbx
    rax = t196;

    // 0x140747980: sub rax, rcx
    rax = t197;

    // 0x14074798d: add rdx, rax
    rdx = t198;

    // 0x140747990: mov rdi, rsi
    rdi = v7387;

    // 0x140747993: sub rdi, rcx
    rdi = t199;

    // 0x140747996: lea rax, [rcx + rbx]
    rax = t200;

    // 0x14074799a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5358;

    // 0x14074799e: imul rdx, rsi
    rdx = v7422;

    // 0x1407479a2: add rax, rdx
    rax = t201;

    // 0x1407479a5: sub rdi, rdx
    rdi = t202;

    // 0x1407479a8: mov r12, qword ptr [rbp - 0x28]
    r12 = v6350;

    // 0x1407479ac: or r12, qword ptr [rbp - 8]
    r12 = v5809;

    // 0x1407479b0: mov rcx, r12
    rcx = v7466;

    // 0x1407479b3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5529;

    // 0x1407479b7: or rcx, rdx
    rcx = v7475;

    // 0x1407479ba: or rcx, r13
    rcx = v6822;

    // 0x1407479c1: add rdi, rax
    rdi = v7448;

    // 0x1407479cb: mov rax, qword ptr [rbp - 0xa8]
    rax = v3427;

    // 0x1407479e0: or r12, rsi
    r12 = v7442;

    // 0x1407479e3: or r12, rdx
    r12 = v7532;

    // 0x1407479e6: or r12, r13
    r12 = v7539;

    // 0x1407479e9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5165;

    // 0x1407479ed: or rcx, r12
    rcx = t203;

    // 0x1407479f0: or rcx, qword ptr [rbp - 0x38]
    rcx = v7555;

    // 0x1407479f8: imul rax, rcx
    rax = t204;

    // 0x1407479fc: add rax, qword ptr [rbp - 0x160]
    rax = t205;

    // 0x140747a14: imul rcx, qword ptr [rbp - 0x40]
    rcx = t206;

    // 0x140747a19: mov r15, qword ptr [rbp - 0x120]
    r15 = v6395;

    // 0x140747a23: or edx, ecx
    rdx = t207;

    // 0x140747a25: lea r10d, [r15 + rcx]
    r10 = t208;

    // 0x140747a29: mov r11d, r10d
    r11 = t208;

    // 0x140747a2c: sub r10d, edx
    r10 = t209;

    // 0x140747a39: and r11d, eax
    r11 = t210;

    // 0x140747a3c: and r10d, eax
    r10 = t211;

    // 0x140747a3f: mov rsi, r15
    rsi = v7609;

    // 0x140747a52: mov r9, rcx
    r9 = v7605;

    // 0x140747a55: shr r9, 0x19
    r9 = t212;

    // 0x140747a59: lea edi, [rsi + r9]
    rdi = t213;

    // 0x140747a5d: or esi, r9d
    rsi = t214;

    // 0x140747a65: seta bl
    rbx = t215;

    // 0x140747a6d: seta dl
    rdx = t216;

    // 0x140747a7a: mov rax, qword ptr [rbp - 0x150]
    rax = v4597;

    // 0x140747a81: mov r13, qword ptr [rbp - 0x140]
    r13 = v4725;

    // 0x140747a8c: add edi, ebx
    rdi = t217;

    // 0x140747a8e: mov r13d, edi
    r13 = t217;

    // 0x140747a91: and r13d, r14d
    r13 = t218;

    // 0x140747a94: sub edi, esi
    rdi = t219;

    // 0x140747a96: sub edi, edx
    rdi = t220;

    // 0x140747a98: and r14d, edi
    r14 = t221;

    // 0x140747a9b: shl rdi, 0x19
    rdi = t222;

    // 0x140747a9f: or r10, rdi
    r10 = t223;

    // 0x140747aa6: mov r11, rcx
    r11 = v7605;

    // 0x140747aa9: shr r11, 0x32
    r11 = t224;

    // 0x140747ab0: or edi, r11d
    rdi = t225;

    // 0x140747ab8: seta al
    rax = t226;

    // 0x140747abb: add r9d, ebx
    r9 = t227;

    // 0x140747ac8: sete r8b
    r8 = t228;

    // 0x140747acc: and r8d, ebx
    r8 = t229;

    // 0x140747acf: or r8d, eax
    r8 = t230;

    // 0x140747ad7: seta al
    rax = t231;

    // 0x140747ada: add esi, edx
    rsi = t232;

    // 0x140747adc: neg esi
    rsi = t233;

    // 0x140747ae6: sete bl
    rbx = t234;

    // 0x140747ae9: and ebx, edx
    rbx = t235;

    // 0x140747aeb: or ebx, eax
    rbx = t236;

    // 0x140747aed: add ebx, edi
    rbx = t237;

    // 0x140747aef: add r15d, r11d
    r15 = t238;

    // 0x140747af2: add r15d, r8d
    r15 = t239;

    // 0x140747af5: sub r15d, ebx
    r15 = t240;

    // 0x140747b02: and r10, rax
    r10 = t241;

    // 0x140747b05: shl r15, 0x32
    r15 = t242;

    // 0x140747b09: or r10, r15
    r10 = t243;

    // 0x140747b0c: sub rcx, r10
    rcx = t244;

    // 0x140747b0f: mov r14, qword ptr [rbp - 0x30]
    r14 = v5334;

    // 0x140747b13: imul rcx, r14
    rcx = t245;

    // 0x140747b17: mov rax, qword ptr [rbp - 0x40]
    rax = v3059;

    // 0x140747b1b: sub rax, r10
    rax = t246;

    // 0x140747b1e: sub rax, rcx
    rax = t247;

    // 0x140747b21: add rcx, r10
    rcx = t248;

    // 0x140747b24: imul rax, r12
    rax = v8046;

    // 0x140747b28: add rax, rcx
    rax = t249;

    // 0x140747b39: imul rax, qword ptr [rbp - 0xe0]
    rax = t250;

    // 0x140747b41: imul rax, r12
    rax = v8087;

    // 0x140747b45: add rax, qword ptr [rbp - 0x178]
    rax = t251;

    // 0x140747b50: mov rax, qword ptr [rbp - 0xa0]
    rax = v4423;

    // 0x140747b57: imul rax, r12
    rax = v8114;

    // 0x140747b66: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3087;

    // 0x140747b6d: sub rsi, r10
    rsi = t252;

    // 0x140747b7a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3178;

    // 0x140747b81: mov rdi, r8
    rdi = v8151;

    // 0x140747b84: xor rdi, rax
    rdi = v8149;

    // 0x140747b8b: mov rcx, rdi
    rcx = v8162;

    // 0x140747b92: mov rdx, rdi
    rdx = v8162;

    // 0x140747b9c: mov rcx, rsi
    rcx = v8141;

    // 0x140747b9f: imul rcx, qword ptr [rbp - 0x20]
    rcx = t253;

    // 0x140747ba4: add rcx, r10
    rcx = t254;

    // 0x140747bbf: mov rsi, r8
    rsi = v8151;

    // 0x140747bc2: xor rsi, rax
    rsi = v8227;

    // 0x140747bc9: mov rcx, rsi
    rcx = v8238;

    // 0x140747bd0: mov rdi, rsi
    rdi = v8238;

    // 0x140747bfb: mov r15, qword ptr [rbp - 0x90]
    r15 = v3647;

    // 0x140747c23: imul rax, r14
    rax = t255;

    // 0x140747c27: add rax, rdx
    rax = t256;

    // 0x140747c2a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6636;

    // 0x140747c2e: sub rdx, rax
    rdx = t257;

    // 0x140747c3b: add rcx, rdx
    rcx = t258;

    // 0x140747c3e: mov r8, qword ptr [rbp - 0x18]
    r8 = v5358;

    // 0x140747c42: imul rcx, r8
    rcx = v8353;

    // 0x140747c46: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3100;

    // 0x140747c4d: mov rdx, rsi
    rdx = v8367;

    // 0x140747c50: sub rdx, rax
    rdx = t259;

    // 0x140747c53: sub rdx, rcx
    rdx = t260;

    // 0x140747c60: add rdx, r11
    rdx = t261;

    // 0x140747c63: mov r9, rdx
    r9 = v8389;

    // 0x140747c66: mov r13, qword ptr [rbp - 0x10]
    r13 = v5529;

    // 0x140747c6e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6711;

    // 0x140747c75: sub rdi, rax
    rdi = t262;

    // 0x140747c78: sub rdi, rcx
    rdi = t263;

    // 0x140747c7b: sub rdi, r9
    rdi = v8415;

    // 0x140747c88: add rbx, rdi
    rbx = t264;

    // 0x140747c8f: mov r10, qword ptr [rbp - 8]
    r10 = v5809;

    // 0x140747c97: sub rdx, r9
    rdx = v8389;

    // 0x140747c9a: sub rdx, rbx
    rdx = v8451;

    // 0x140747ca5: sub rsi, rax
    rsi = t259;

    // 0x140747ca8: sub rsi, rcx
    rsi = t265;

    // 0x140747cab: sub rsi, r9
    rsi = v8479;

    // 0x140747cae: sub rsi, rbx
    rsi = v8487;

    // 0x140747cb1: sub rsi, rdx
    rsi = v8495;

    // 0x140747cb4: add rsi, r11
    rsi = t266;

    // 0x140747cb7: mov rdi, rsi
    rdi = v8511;

    // 0x140747cba: add rcx, rax
    rcx = t267;

    // 0x140747cbd: add rcx, r9
    rcx = v8521;

    // 0x140747cc0: add rcx, rbx
    rcx = v8529;

    // 0x140747cc3: add rcx, rdx
    rcx = v8537;

    // 0x140747cd0: add rsi, rcx
    rsi = t268;

    // 0x140747cd3: mov rax, qword ptr [rbp - 0x50]
    rax = v6419;

    // 0x140747cd7: or rax, qword ptr [rbp - 0x28]
    rax = v6350;

    // 0x140747ce3: add rsi, rdi
    rsi = v8555;

    // 0x140747cf3: mov rdi, r8
    rdi = v8361;

    // 0x140747cf6: or rdi, r13
    rdi = v8604;

    // 0x140747cf9: or rdi, r14
    rdi = t269;

    // 0x140747cfc: mov r9, qword ptr [rbp - 0x108]
    r9 = v3113;

    // 0x140747d03: mov rax, qword ptr [rbp - 0x170]
    rax = v3849;

    // 0x140747d0a: sub r9, rax
    r9 = t270;

    // 0x140747d0d: imul rdi, r9
    rdi = t271;

    // 0x140747d14: sub rdx, rdi
    rdx = t272;

    // 0x140747d21: add r8, rdx
    r8 = t273;

    // 0x140747d24: lea rdx, [rdi + rax]
    rdx = t274;

    // 0x140747d28: sub r9, rdi
    r9 = t275;

    // 0x140747d2f: add rdx, r8
    rdx = v8662;

    // 0x140747d32: sub r9, r8
    r9 = v8664;

    // 0x140747d3a: add r9, rdx
    r9 = v8676;

    // 0x140747d3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3126;

    // 0x140747d44: mov rax, qword ptr [rbp - 0x138]
    rax = v6378;

    // 0x140747d4b: sub rcx, rax
    rcx = t276;

    // 0x140747d4e: imul rcx, qword ptr [rbp - 0x20]
    rcx = t277;

    // 0x140747d53: add rcx, rax
    rcx = t278;

    // 0x140747d5d: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6980;

    // 0x140747d64: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7351;

    // 0x140747d68: sub rdi, rcx
    rdi = t279;

    // 0x140747d6b: imul rdi, r14
    rdi = t280;

    // 0x140747d6f: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3139;

    // 0x140747d76: sub r13, rcx
    r13 = t281;

    // 0x140747d79: sub r13, rdi
    r13 = t282;

    // 0x140747d7c: imul r13, r12
    r13 = v8765;

    // 0x140747d80: add r13, rdi
    r13 = t283;

    // 0x140747d83: add r13, rcx
    r13 = t284;

    // 0x140747d86: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3165;

    // 0x140747d8d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7234;

    // 0x140747d94: sub r12, rcx
    r12 = v8793;

    // 0x140747d97: mov rdi, r14
    rdi = v8030;

    // 0x140747d9a: imul rdi, r12
    rdi = t285;

    // 0x140747d9e: mov r11, qword ptr [rbp - 0x100]
    r11 = v3046;

    // 0x140747db6: mov r10, rcx
    r10 = v8795;

    // 0x140747dbd: mov r14, r11
    r14 = v8811;

    // 0x140747deb: lea r8, [rdi + rcx]
    r8 = v8807;

    // 0x140747dfc: mov rax, qword ptr [rbp - 0x180]
    rax = v2673;

    // 0x140747e03: mov r11, qword ptr [rbp - 0x70]
    r11 = v6575;

    // 0x140747e0a: mov r15, qword ptr [rbp - 0x68]
    r15 = v6853;

    // 0x140747e12: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7495;

    // 0x140747e1d: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7584;

    // 0x140747e28: mov r15, qword ptr [rbp - 0x40]
    r15 = v8066;

    // 0x140747e30: mov r15, qword ptr [rbp - 0x38]
    r15 = v8095;

    // 0x140747e3b: mov r15, qword ptr [rbp - 0xa0]
    r15 = v8120;

    // 0x140747e49: mov r15, qword ptr [rbp - 0xc0]
    r15 = v8197;

    // 0x140747e65: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8720;

    // 0x140747e7e: mov r15, rax
    r15 = v8955;

    // 0x140747ea5: sub rdx, r8
    rdx = t286;

    // 0x140747ea8: add rdx, rax
    rdx = v9165;

    // 0x140747eab: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5358;

    // 0x140747eaf: imul rdx, rbx
    rdx = v9173;

    // 0x140747eb3: add rdi, rdx
    rdi = t287;

    // 0x140747eb6: mov r9, r12
    r9 = v8797;

    // 0x140747eb9: sub r9, rdi
    r9 = t288;

    // 0x140747ebc: mov rax, r9
    rax = v9197;

    // 0x140747ebf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5529;

    // 0x140747ec7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3113;

    // 0x140747ece: sub rsi, r8
    rsi = t289;

    // 0x140747ed1: sub rsi, rax
    rsi = v9215;

    // 0x140747ed4: sub rsi, rdx
    rsi = t290;

    // 0x140747ed7: mov r14, qword ptr [rbp - 8]
    r14 = v5809;

    // 0x140747edf: sub r9, rax
    r9 = v9197;

    // 0x140747ee2: sub r9, rsi
    r9 = v9245;

    // 0x140747eea: add rdx, r8
    rdx = t291;

    // 0x140747eed: add rdx, rax
    rdx = v9265;

    // 0x140747ef0: add rdx, rsi
    rdx = v9273;

    // 0x140747ef3: add rdx, r9
    rdx = v9281;

    // 0x140747efd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4795;

    // 0x140747f04: mov rsi, qword ptr [rbp - 0x148]
    rsi = v6000;

    // 0x140747f1b: mov r8, qword ptr [rbp - 0x98]
    r8 = v5929;

    // 0x140747f26: add rax, rdx
    rax = v9308;

    // 0x140747f3b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6472;

    // 0x140747f3f: sub rsi, rax
    rsi = t292;

    // 0x140747f42: sub rsi, rdx
    rsi = v9360;

    // 0x140747f45: mov rdi, rsi
    rdi = v9368;

    // 0x140747f52: add rsi, rdi
    rsi = t293;

    // 0x140747f61: add rax, rdx
    rax = v9392;

    // 0x140747f71: add rdx, rsi
    rdx = v9410;

    // 0x140747f8c: mov r9, qword ptr [rbp - 0x30]
    r9 = v5334;

    // 0x140747f90: imul r10, r9
    r10 = t294;

    // 0x140747f9e: add rax, r10
    rax = t295;

    // 0x140747fa1: imul rax, rbx
    rax = v9455;

    // 0x140747fa5: sub r10, rax
    r10 = t296;

    // 0x140747fb2: add rdx, r10
    rdx = t297;

    // 0x140747fb9: sub r10, rdx
    r10 = v9467;

    // 0x140747fc6: add rsi, r10
    rsi = t298;

    // 0x140747fcd: sub r10, rsi
    r10 = v9489;

    // 0x140747fda: add rdi, r10
    rdi = t299;

    // 0x140747feb: imul r9, r8
    r9 = t300;

    // 0x140747fef: sub r10, rdi
    r10 = v9511;

    // 0x140747ff2: add r10, r8
    r10 = t301;

    // 0x140747ffa: add r9, qword ptr [rbp - 0xb8]
    r9 = t302;

    // 0x140748001: add r9, rax
    r9 = t303;

    // 0x140748004: add r9, rdx
    r9 = v9567;

    // 0x140748007: add r9, rsi
    r9 = v9575;

    // 0x14074800a: add r9, rdi
    r9 = v9583;

    // 0x14074800d: add r9, r10
    r9 = v9591;

    // 0x14074801a: add rax, r9
    rax = t304;

    // 0x14074801d: add rax, r11
    rax = t305;

    // 0x140748020: mov r12, r15
    r12 = v9109;

    // 0x14074802a: pop rbp
    rbp = v2057;

    // 0x140425fe5: mov rsp, r12
    rsp = v9625;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8970;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8983;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8996;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9009;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9022;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9048;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8587;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8696;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9083;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8785;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9289;

    // 0x14038d2f8: pop rax
    rax = v9685;

    // 0x14038d313: pop rax
    rax = v9953;

    // 0x14038d3d5: pop rbx
    rbx = v9703;

    // 0x14038d3d6: pop rax
    rax = v10000;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v10062;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10378;

    // 0x14038efcd: mov rsp, r12
    rsp = v10345;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t306;
    zmm0 = t307;
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;

    // 0x14038f004: mov r12, rsp
    r12 = v10418;

    // 0x141407120: mov rbp, rsp
    rbp = v11412;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v9653;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v9659;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v9665;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v9673;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v9683;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v10075;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v9705;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v9709;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t316;

    // 0x1414071a0: cmove rax, rcx
    rax = t317;

    // 0x1414071b2: sete dl
    rdx = t318;

    // 0x1414071bc: or bl, dl
    rbx = t319;

    // 0x1414071c8: xor r8, r15
    r8 = t320;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t321;

    // 0x1414071df: cmovne rcx, rax
    rcx = t322;

    // 0x1414071f2: cmovne rax, rdx
    rax = t323;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t324;

    // 0x141407201: mov rdi, r10
    rdi = v11447;

    // 0x141407204: cmove r14, r10
    r14 = t325;

    // 0x14140720b: cmove r13, r8
    r13 = t326;

    // 0x141407212: cmovne r10, r11
    r10 = t327;

    // 0x141407220: mov rcx, rax
    rcx = v11649;

    // 0x141407228: cmovne r8, rdi
    r8 = t328;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t329;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t330;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t331;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t332;

    // 0x141407250: cmovne rbx, rdi
    rbx = t333;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v11622;

    // 0x1414072b0: pop rbp
    rbp = v9695;

    // 0x14040cf83: mov rsp, r12
    rsp = v11393;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11697;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11675;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v9663;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11677;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11679;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11681;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11616;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9687;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9689;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9695;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11647;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v11651;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11655;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11883;

    // 0x14014ff7b: mov rax, rcx
    rax = v11877;

    // 0x14014ff88: mov r10, rsi
    r10 = v12011;

    // 0x14014ff8b: imul r10, r8
    r10 = t334;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12019;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t335;

    // 0x14014ff96: mov rcx, r10
    rcx = v12019;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t336;

    // 0x14014ff9d: shr rbx, cl
    rbx = t337;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11933;

    // 0x14014ffa3: xor rbx, r10
    rbx = t338;

    // 0x14014ffa6: imul rbx, r8
    rbx = t339;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t340;

    // 0x14014ffad: shl rax, 0x30
    rax = t341;

    // 0x14014ffb1: or rax, r9
    rax = t342;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t343;

    // 0x14014ffc9: neg rcx
    rcx = t344;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t345;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t346;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t347;

    // 0x14014fff8: imul rdx, rbx
    rdx = t348;

    // 0x140150003: sub r9, rdx
    r9 = t349;

    // 0x140150006: mov rdx, rax
    rdx = v12075;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t364;
    *(uint8_t*)0x7fff001fee96 = t365;
    *(uint8_t*)0x7fff001fee95 = t366;
    *(uint8_t*)0x7fff001fee94 = t367;
    *(uint8_t*)0x7fff001fee93 = t368;
    *(uint8_t*)0x7fff001fee92 = t369;
    *(uint8_t*)0x7fff001fee91 = t370;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t371;
    *(uint8_t*)0x7fff001feece = t372;
    *(uint8_t*)0x7fff001feecd = t373;
    *(uint8_t*)0x7fff001feecc = t374;
    *(uint8_t*)0x7fff001feecb = t375;
    *(uint8_t*)0x7fff001feeca = t376;
    *(uint8_t*)0x7fff001feec9 = t377;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t378;
    *(uint8_t*)0x7fff001fee26 = t379;
    *(uint8_t*)0x7fff001fee25 = t380;
    *(uint8_t*)0x7fff001fee24 = t381;
    *(uint8_t*)0x7fff001fee23 = t382;
    *(uint8_t*)0x7fff001fee22 = t383;
    *(uint8_t*)0x7fff001fee21 = t384;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t385;
    *(uint8_t*)0x7fff001fef2e = t386;
    *(uint8_t*)0x7fff001fef2d = t387;
    *(uint8_t*)0x7fff001fef2c = t388;
    *(uint8_t*)0x7fff001fef2b = t389;
    *(uint8_t*)0x7fff001fef2a = t390;
    *(uint8_t*)0x7fff001fef29 = t391;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t392;
    *(uint8_t*)0x7fff001fef3e = t393;
    *(uint8_t*)0x7fff001fef3d = t394;
    *(uint8_t*)0x7fff001fef3c = t395;
    *(uint8_t*)0x7fff001fef3b = t396;
    *(uint8_t*)0x7fff001fef3a = t397;
    *(uint8_t*)0x7fff001fef39 = t398;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t399;
    *(uint8_t*)0x7fff001fef46 = t400;
    *(uint8_t*)0x7fff001fef45 = t401;
    *(uint8_t*)0x7fff001fef44 = t402;
    *(uint8_t*)0x7fff001fef43 = t403;
    *(uint8_t*)0x7fff001fef42 = t404;
    *(uint8_t*)0x7fff001fef41 = t405;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t413;
    *(uint8_t*)0x7fff001fef96 = t414;
    *(uint8_t*)0x7fff001fef95 = t415;
    *(uint8_t*)0x7fff001fef94 = t416;
    *(uint8_t*)0x7fff001fef93 = t417;
    *(uint8_t*)0x7fff001fef92 = t418;
    *(uint8_t*)0x7fff001fef91 = t419;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t420;
    *(uint8_t*)0x7fff001fef9e = t421;
    *(uint8_t*)0x7fff001fef9d = t422;
    *(uint8_t*)0x7fff001fef9c = t423;
    *(uint8_t*)0x7fff001fef9b = t424;
    *(uint8_t*)0x7fff001fef9a = t425;
    *(uint8_t*)0x7fff001fef99 = t426;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t427;
    *(uint8_t*)0x7fff001fefb6 = t428;
    *(uint8_t*)0x7fff001fefb5 = t429;
    *(uint8_t*)0x7fff001fefb4 = t430;
    *(uint8_t*)0x7fff001fefb3 = t431;
    *(uint8_t*)0x7fff001fefb2 = t432;
    *(uint8_t*)0x7fff001fefb1 = t433;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b223b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419fb17a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419fb18b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140746b18: push rbp
    *(uint8_t*)0x7fff001fee37 = t406;
    *(uint8_t*)0x7fff001fee36 = t407;
    *(uint8_t*)0x7fff001fee35 = t408;
    *(uint8_t*)0x7fff001fee34 = t409;
    *(uint8_t*)0x7fff001fee33 = t410;
    *(uint8_t*)0x7fff001fee32 = t411;
    *(uint8_t*)0x7fff001fee31 = t412;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140746b27: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xbf;
    *(uint8_t*)0x7fff001fed26 = 0x7f;
    *(uint8_t*)0x7fff001fed25 = 0x43;
    *(uint8_t*)0x7fff001fed24 = 0x74;
    *(uint8_t*)0x7fff001fed23 = 0x15;
    *(uint8_t*)0x7fff001fed22 = 0x5e;
    *(uint8_t*)0x7fff001fed21 = 0xd;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x140746b33: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t434;
    *(uint8_t*)0x7fff001fedee = t435;
    *(uint8_t*)0x7fff001feded = t436;
    *(uint8_t*)0x7fff001fedec = t437;
    *(uint8_t*)0x7fff001fedeb = t438;
    *(uint8_t*)0x7fff001fedea = t439;
    *(uint8_t*)0x7fff001fede9 = t440;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x140746b3c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t441;
    *(uint8_t*)0x7fff001fed86 = t442;
    *(uint8_t*)0x7fff001fed85 = t443;
    *(uint8_t*)0x7fff001fed84 = t444;
    *(uint8_t*)0x7fff001fed83 = t445;
    *(uint8_t*)0x7fff001fed82 = t446;
    *(uint8_t*)0x7fff001fed81 = t447;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x140746b4b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t448;
    *(uint8_t*)0x7fff001fed56 = t449;
    *(uint8_t*)0x7fff001fed55 = t450;
    *(uint8_t*)0x7fff001fed54 = t451;
    *(uint8_t*)0x7fff001fed53 = t452;
    *(uint8_t*)0x7fff001fed52 = t453;
    *(uint8_t*)0x7fff001fed51 = t454;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x140746b65: mov ecx, esi
    *(bytes<0>*)<sym> = t455;

    // 0x140746b67: and ecx, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x140746b69: lea eax, [rsi + 0x20]
    *(bytes<0>*)<sym> = t457;

    // 0x140746b6c: and eax, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x140746b74: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t459;
    *(uint8_t*)0x7fff001fecbe = t460;
    *(uint8_t*)0x7fff001fecbd = t461;
    *(uint8_t*)0x7fff001fecbc = t462;
    *(uint8_t*)0x7fff001fecbb = t463;
    *(uint8_t*)0x7fff001fecba = t464;
    *(uint8_t*)0x7fff001fecb9 = t465;
    *(uint64_t*)0x7fff001fecb8 = v2846;

    // 0x140746b7f: mov esi, edx
    *(bytes<0>*)<sym> = t466;

    // 0x140746b81: and esi, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x140746b83: cmp eax, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x140746b85: adc edx, 0
    *(bytes<0>*)<sym> = t469;

    // 0x140746b92: and ecx, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x140746ba2: cmp ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x140746ba8: movzx ecx, dx
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x140746bcb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2fd9f61fbbba2382;

    // 0x140746bd1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3019;

    // 0x140746be8: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3046;

    // 0x140746bf4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t474;
    *(uint8_t*)0x7fff001fedf6 = t475;
    *(uint8_t*)0x7fff001fedf5 = t476;
    *(uint8_t*)0x7fff001fedf4 = t477;
    *(uint8_t*)0x7fff001fedf3 = t478;
    *(uint8_t*)0x7fff001fedf2 = t479;
    *(uint8_t*)0x7fff001fedf1 = t480;
    *(uint64_t*)0x7fff001fedf0 = v3059;

    // 0x140746c08: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3074;

    // 0x140746c17: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t481;
    *(uint8_t*)0x7fff001fed76 = t482;
    *(uint8_t*)0x7fff001fed75 = t483;
    *(uint8_t*)0x7fff001fed74 = t484;
    *(uint8_t*)0x7fff001fed73 = t485;
    *(uint8_t*)0x7fff001fed72 = t486;
    *(uint8_t*)0x7fff001fed71 = t487;
    *(uint64_t*)0x7fff001fed70 = v3087;

    // 0x140746c26: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3100;

    // 0x140746c35: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t488;
    *(uint8_t*)0x7fff001fed2e = t489;
    *(uint8_t*)0x7fff001fed2d = t490;
    *(uint8_t*)0x7fff001fed2c = t491;
    *(uint8_t*)0x7fff001fed2b = t492;
    *(uint8_t*)0x7fff001fed2a = t493;
    *(uint8_t*)0x7fff001fed29 = t494;
    *(uint64_t*)0x7fff001fed28 = v3113;

    // 0x140746c44: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t495;
    *(uint8_t*)0x7fff001fed6e = t496;
    *(uint8_t*)0x7fff001fed6d = t497;
    *(uint8_t*)0x7fff001fed6c = t498;
    *(uint8_t*)0x7fff001fed6b = t499;
    *(uint8_t*)0x7fff001fed6a = t500;
    *(uint8_t*)0x7fff001fed69 = t501;
    *(uint64_t*)0x7fff001fed68 = v3126;

    // 0x140746c53: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t502;
    *(uint8_t*)0x7fff001fed3e = t503;
    *(uint8_t*)0x7fff001fed3d = t504;
    *(uint8_t*)0x7fff001fed3c = t505;
    *(uint8_t*)0x7fff001fed3b = t506;
    *(uint8_t*)0x7fff001fed3a = t507;
    *(uint8_t*)0x7fff001fed39 = t508;
    *(uint64_t*)0x7fff001fed38 = v3139;

    // 0x140746c62: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t509;
    *(uint8_t*)0x7fff001fedae = t510;
    *(uint8_t*)0x7fff001fedad = t511;
    *(uint8_t*)0x7fff001fedac = t512;
    *(uint8_t*)0x7fff001fedab = t513;
    *(uint8_t*)0x7fff001fedaa = t514;
    *(uint8_t*)0x7fff001feda9 = t515;
    *(uint64_t*)0x7fff001feda8 = v3152;

    // 0x140746c71: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t516;
    *(uint8_t*)0x7fff001fed5e = t517;
    *(uint8_t*)0x7fff001fed5d = t518;
    *(uint8_t*)0x7fff001fed5c = t519;
    *(uint8_t*)0x7fff001fed5b = t520;
    *(uint8_t*)0x7fff001fed5a = t521;
    *(uint8_t*)0x7fff001fed59 = t522;
    *(uint64_t*)0x7fff001fed58 = v3165;

    // 0x140746d16: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3267;

    // 0x140746d41: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3072;

    // 0x140746d4c: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3402;

    // 0x140746db0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd66dcf4823718913;

    // 0x140746dd4: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0xca;
    *(uint8_t*)0x7fff001fecde = 0x51;
    *(uint8_t*)0x7fff001fecdd = 0x57;
    *(uint8_t*)0x7fff001fecdc = 0xc5;
    *(uint8_t*)0x7fff001fecdb = 0xde;
    *(uint8_t*)0x7fff001fecda = 0xc4;
    *(uint8_t*)0x7fff001fecd9 = 0x90;
    *(uint64_t*)0x7fff001fecd8 = v3421;

    // 0x140746ddf: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3427;

    // 0x140746e04: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3592;

    // 0x140746e0b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x77;
    *(uint8_t*)0x7fff001fecd6 = 0x57;
    *(uint8_t*)0x7fff001fecd5 = 0xce;
    *(uint8_t*)0x7fff001fecd4 = 0x2d;
    *(uint8_t*)0x7fff001fecd3 = 0x48;
    *(uint8_t*)0x7fff001fecd2 = 0x4e;
    *(uint8_t*)0x7fff001fecd1 = 0x64;
    *(uint64_t*)0x7fff001fecd0 = v3607;

    // 0x140746e15: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3626;

    // 0x140746e28: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x2742f342;

    // 0x140746e3e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3178;

    // 0x140746e4b: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140746e5c: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x140746e79: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140746e88: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140746ebc: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3647;

    // 0x140746ef5: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3910;

    // 0x140746f13: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3969;

    // 0x140746f17: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x43;
    *(uint8_t*)0x7fff001fecc6 = 0xf7;
    *(uint8_t*)0x7fff001fecc5 = 0xb5;
    *(uint8_t*)0x7fff001fecc4 = 0x79;
    *(uint8_t*)0x7fff001fecc3 = 0xa2;
    *(uint8_t*)0x7fff001fecc2 = 0x67;
    *(uint8_t*)0x7fff001fecc1 = 0x94;
    *(uint64_t*)0x7fff001fecc0 = v3849;

    // 0x140746f21: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3523;

    // 0x140746f32: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4038;

    // 0x140746f3a: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4057;

    // 0x140746f6b: mov eax, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x140746f6d: and eax, esi
    *(bytes<0>*)<sym> = t524;

    // 0x140746f6f: lea edi, [rcx + 0x30]
    *(bytes<0>*)<sym> = t525;

    // 0x140746f72: and edi, esi
    *(bytes<0>*)<sym> = t526;

    // 0x140746f7e: mov edx, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x140746f81: and edx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x140746f83: cmp edi, eax
    *(bytes<0>*)<sym> = t529;

    // 0x140746f85: adc r12d, 0
    *(bytes<0>*)<sym> = t530;

    // 0x140746f93: and ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x140746f9c: cmp ecx, edx
    *(bytes<0>*)<sym> = t532;

    // 0x140746fb8: movzx eax, ax
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x140746fe1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa89892f5e4335740;

    // 0x140747002: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t535;
    *(uint8_t*)0x7fff001fedb6 = t536;
    *(uint8_t*)0x7fff001fedb5 = t537;
    *(uint8_t*)0x7fff001fedb4 = t538;
    *(uint8_t*)0x7fff001fedb3 = t539;
    *(uint8_t*)0x7fff001fedb2 = t540;
    *(uint8_t*)0x7fff001fedb1 = t541;
    *(uint64_t*)0x7fff001fedb0 = v4350;

    // 0x140747057: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4423;

    // 0x14074709d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xa660b173cc427842;

    // 0x1407470a4: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4516;

    // 0x1407470c8: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xe8;
    *(uint8_t*)0x7fff001fece6 = 0x10;
    *(uint8_t*)0x7fff001fece5 = 0xf3;
    *(uint8_t*)0x7fff001fece4 = 0x75;
    *(uint8_t*)0x7fff001fece3 = 0x6a;
    *(uint8_t*)0x7fff001fece2 = 0x3f;
    *(uint8_t*)0x7fff001fece1 = 0xd6;
    *(uint64_t*)0x7fff001fece0 = v4597;

    // 0x140747141: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x1b;
    *(uint8_t*)0x7fff001fecf1 = 0x8d;
    *(uint64_t*)0x7fff001fecf0 = v4725;

    // 0x14074717f: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xb9;
    *(uint8_t*)0x7fff001fecce = 0xb3;
    *(uint8_t*)0x7fff001feccd = 0xa0;
    *(uint8_t*)0x7fff001feccc = 0xc4;
    *(uint8_t*)0x7fff001feccb = 0x5a;
    *(uint8_t*)0x7fff001fecca = 0x93;
    *(uint8_t*)0x7fff001fecc9 = 0x97;
    *(uint64_t*)0x7fff001fecc8 = v4795;

    // 0x14074727a: mov dword ptr [rcx + r9], r10d
    *(uint8_t*)0x7fff001fed1b = 0x27;
    *(uint8_t*)0x7fff001fed1a = 0x42;
    *(uint8_t*)0x7fff001fed19 = 0xf3;
    *(uint8_t*)0x7fff001fed18 = 0x42;
    *(uint32_t*)0x7fff001fed18 = 0x2742f342;

    // 0x140747294: cmp r15, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x1407472c9: and r10d, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x1407472cf: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t544;
    *(uint8_t*)0x7fff001fee16 = t545;
    *(uint8_t*)0x7fff001fee15 = t546;
    *(uint8_t*)0x7fff001fee14 = t547;
    *(uint8_t*)0x7fff001fee13 = t548;
    *(uint8_t*)0x7fff001fee12 = t549;
    *(uint8_t*)0x7fff001fee11 = t550;
    *(uint64_t*)0x7fff001fee10 = v5165;

    // 0x14074735c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t551;
    *(uint8_t*)0x7fff001fee06 = t552;
    *(uint8_t*)0x7fff001fee05 = t553;
    *(uint8_t*)0x7fff001fee04 = t554;
    *(uint8_t*)0x7fff001fee03 = t548;
    *(uint8_t*)0x7fff001fee02 = t549;
    *(uint8_t*)0x7fff001fee01 = t550;
    *(uint64_t*)0x7fff001fee00 = v5334;

    // 0x14074736a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5358;

    // 0x1407473c6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x57fbb6a12cd44bf0;

    // 0x1407473fb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5529;

    // 0x1407474e0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5809;

    // 0x1407474eb: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5822;

    // 0x140747531: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf8bde151001c6fe;

    // 0x140747545: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5929;

    // 0x14074757b: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x33;
    *(uint8_t*)0x7fff001fecee = 0x4f;
    *(uint8_t*)0x7fff001feced = 0x37;
    *(uint8_t*)0x7fff001fecec = 0xf2;
    *(uint8_t*)0x7fff001feceb = 0xbf;
    *(uint8_t*)0x7fff001fecea = 0xce;
    *(uint8_t*)0x7fff001fece9 = 0x96;
    *(uint64_t*)0x7fff001fece8 = v6000;

    // 0x1407476b0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6350;

    // 0x1407476c6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x27;
    *(uint8_t*)0x7fff001fecfa = 0x42;
    *(uint8_t*)0x7fff001fecf9 = 0xf3;
    *(uint64_t*)0x7fff001fecf8 = v6378;

    // 0x1407476df: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x27;
    *(uint8_t*)0x7fff001fed12 = 0x42;
    *(uint8_t*)0x7fff001fed11 = 0xf3;
    *(uint64_t*)0x7fff001fed10 = v6395;

    // 0x140747723: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t555;
    *(uint8_t*)0x7fff001fedbe = t556;
    *(uint8_t*)0x7fff001fedbd = t557;
    *(uint8_t*)0x7fff001fedbc = t558;
    *(uint8_t*)0x7fff001fedbb = t559;
    *(uint8_t*)0x7fff001fedba = t560;
    *(uint8_t*)0x7fff001fedb9 = t561;
    *(uint64_t*)0x7fff001fedb8 = v6472;

    // 0x14074775e: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v6419;

    // 0x140747765: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t562;
    *(uint8_t*)0x7fff001fedc6 = t563;
    *(uint8_t*)0x7fff001fedc5 = t564;
    *(uint8_t*)0x7fff001fedc4 = t565;
    *(uint8_t*)0x7fff001fedc3 = t566;
    *(uint8_t*)0x7fff001fedc2 = t567;
    *(uint8_t*)0x7fff001fedc1 = t568;
    *(uint64_t*)0x7fff001fedc0 = v6575;

    // 0x140747791: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6636;

    // 0x1407477ca: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x20;
    *(uint8_t*)0x7fff001fed06 = 0x69;
    *(uint8_t*)0x7fff001fed05 = 0x62;
    *(uint8_t*)0x7fff001fed04 = 0xc9;
    *(uint8_t*)0x7fff001fed03 = 0xf5;
    *(uint8_t*)0x7fff001fed02 = 0x2d;
    *(uint8_t*)0x7fff001fed01 = 0x5f;
    *(uint64_t*)0x7fff001fed00 = v6711;

    // 0x140747817: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6831;

    // 0x140747822: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t569;
    *(uint8_t*)0x7fff001fedce = t570;
    *(uint8_t*)0x7fff001fedcd = t571;
    *(uint8_t*)0x7fff001fedcc = t572;
    *(uint8_t*)0x7fff001fedcb = t573;
    *(uint8_t*)0x7fff001fedca = t574;
    *(uint8_t*)0x7fff001fedc9 = t575;
    *(uint64_t*)0x7fff001fedc8 = v6853;

    // 0x140747838: mov eax, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x14074783a: and eax, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x14074783d: add eax, eax
    *(bytes<0>*)<sym> = t578;

    // 0x14074783f: lea ebx, [rcx + r15]
    *(bytes<0>*)<sym> = t579;

    // 0x140747849: sub ebx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x140747859: and esi, edx
    *(bytes<0>*)<sym> = t581;

    // 0x14074785b: mov edx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x140747863: and edx, edi
    *(bytes<0>*)<sym> = t583;

    // 0x140747865: and r11d, edi
    *(bytes<0>*)<sym> = t584;

    // 0x140747868: and ebx, edi
    *(bytes<0>*)<sym> = t585;

    // 0x14074787b: mov r8d, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x14074787e: and r8d, edi
    *(bytes<0>*)<sym> = t587;

    // 0x140747886: add r9d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x14074788b: cmp edx, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x140747895: cmp ebx, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x14074789c: add r9d, edi
    *(bytes<0>*)<sym> = t591;

    // 0x1407478a2: sub r9d, esi
    *(bytes<0>*)<sym> = t592;

    // 0x1407478a5: sub r9d, r14d
    *(bytes<0>*)<sym> = t593;

    // 0x1407478bc: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t594;
    *(uint8_t*)0x7fff001fed0e = t595;
    *(uint8_t*)0x7fff001fed0d = t596;
    *(uint8_t*)0x7fff001fed0c = t597;
    *(uint8_t*)0x7fff001fed0b = t598;
    *(uint8_t*)0x7fff001fed0a = t599;
    *(uint8_t*)0x7fff001fed09 = t600;
    *(uint64_t*)0x7fff001fed08 = v6980;

    // 0x1407478c7: and r15d, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x1407478ca: and edx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x1407478cc: and r12d, eax
    *(bytes<0>*)<sym> = t603;

    // 0x1407478da: cmp r8d, edx
    *(bytes<0>*)<sym> = t604;

    // 0x1407478e1: add ecx, edi
    *(bytes<0>*)<sym> = t605;

    // 0x1407478e6: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t606;

    // 0x1407478f0: and r8d, edi
    *(bytes<0>*)<sym> = t607;

    // 0x1407478f3: or r8d, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x1407478f8: cmp r12d, edx
    *(bytes<0>*)<sym> = t609;

    // 0x14074790d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7234;

    // 0x140747917: add esi, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x14074791a: neg esi
    *(bytes<0>*)<sym> = t611;

    // 0x14074791e: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t612;

    // 0x140747927: and ecx, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x14074792a: or ecx, eax
    *(bytes<0>*)<sym> = t614;

    // 0x14074792c: add ecx, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x14074792f: add r11d, r9d
    *(bytes<0>*)<sym> = t616;

    // 0x140747932: add r11d, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x140747935: sub r11d, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x14074797c: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t619;
    *(uint8_t*)0x7fff001fedb6 = t620;
    *(uint8_t*)0x7fff001fedb5 = t621;
    *(uint8_t*)0x7fff001fedb4 = t622;
    *(uint8_t*)0x7fff001fedb3 = t623;
    *(uint8_t*)0x7fff001fedb2 = t624;
    *(uint8_t*)0x7fff001fedb1 = t625;
    *(uint64_t*)0x7fff001fedb0 = v7351;

    // 0x1407479c4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t626;
    *(uint8_t*)0x7fff001fed86 = t627;
    *(uint8_t*)0x7fff001fed85 = t628;
    *(uint8_t*)0x7fff001fed84 = t629;
    *(uint8_t*)0x7fff001fed83 = t630;
    *(uint8_t*)0x7fff001fed82 = t631;
    *(uint8_t*)0x7fff001fed81 = t632;
    *(uint64_t*)0x7fff001fed80 = v7495;

    // 0x1407479f4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t633;
    *(uint8_t*)0x7fff001fee16 = t634;
    *(uint8_t*)0x7fff001fee15 = t635;
    *(uint8_t*)0x7fff001fee14 = t636;
    *(uint8_t*)0x7fff001fee13 = t637;
    *(uint8_t*)0x7fff001fee12 = t638;
    *(uint8_t*)0x7fff001fee11 = t639;
    *(uint64_t*)0x7fff001fee10 = v7562;

    // 0x140747a03: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t640;
    *(uint8_t*)0x7fff001fed8e = t641;
    *(uint8_t*)0x7fff001fed8d = t642;
    *(uint8_t*)0x7fff001fed8c = t643;
    *(uint8_t*)0x7fff001fed8b = t644;
    *(uint8_t*)0x7fff001fed8a = t645;
    *(uint8_t*)0x7fff001fed89 = t646;
    *(uint64_t*)0x7fff001fed88 = v7584;

    // 0x140747a23: or edx, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x140747a25: lea r10d, [r15 + rcx]
    *(bytes<0>*)<sym> = t648;

    // 0x140747a2c: sub r10d, edx
    *(bytes<0>*)<sym> = t649;

    // 0x140747a39: and r11d, eax
    *(bytes<0>*)<sym> = t650;

    // 0x140747a3c: and r10d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x140747a59: lea edi, [rsi + r9]
    *(bytes<0>*)<sym> = t652;

    // 0x140747a5d: or esi, r9d
    *(bytes<0>*)<sym> = t653;

    // 0x140747a62: cmp edx, r11d
    *(bytes<0>*)<sym> = t654;

    // 0x140747a6a: cmp r10d, r11d
    *(bytes<0>*)<sym> = t655;

    // 0x140747a88: mov qword ptr [r11 + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v7740;

    // 0x140747a8c: add edi, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x140747a91: and r13d, r14d
    *(bytes<0>*)<sym> = t657;

    // 0x140747a94: sub edi, esi
    *(bytes<0>*)<sym> = t658;

    // 0x140747a96: sub edi, edx
    *(bytes<0>*)<sym> = t659;

    // 0x140747a98: and r14d, edi
    *(bytes<0>*)<sym> = t660;

    // 0x140747ab0: or edi, r11d
    *(bytes<0>*)<sym> = t661;

    // 0x140747ab5: cmp r8d, r13d
    *(bytes<0>*)<sym> = t662;

    // 0x140747abb: add r9d, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x140747ac1: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t664;

    // 0x140747acc: and r8d, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x140747acf: or r8d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x140747ad4: cmp r14d, r13d
    *(bytes<0>*)<sym> = t667;

    // 0x140747ada: add esi, edx
    *(bytes<0>*)<sym> = t668;

    // 0x140747adc: neg esi
    *(bytes<0>*)<sym> = t669;

    // 0x140747ae0: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t670;

    // 0x140747ae9: and ebx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x140747aeb: or ebx, eax
    *(bytes<0>*)<sym> = t672;

    // 0x140747aed: add ebx, edi
    *(bytes<0>*)<sym> = t673;

    // 0x140747aef: add r15d, r11d
    *(bytes<0>*)<sym> = t661;

    // 0x140747af2: add r15d, r8d
    *(bytes<0>*)<sym> = t674;

    // 0x140747af5: sub r15d, ebx
    *(bytes<0>*)<sym> = t675;

    // 0x140747b2b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t676;
    *(uint8_t*)0x7fff001fedf6 = t677;
    *(uint8_t*)0x7fff001fedf5 = t678;
    *(uint8_t*)0x7fff001fedf4 = t679;
    *(uint8_t*)0x7fff001fedf3 = t680;
    *(uint8_t*)0x7fff001fedf2 = t681;
    *(uint8_t*)0x7fff001fedf1 = t682;
    *(uint64_t*)0x7fff001fedf0 = v8066;

    // 0x140747b4c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t683;
    *(uint8_t*)0x7fff001fedfe = t684;
    *(uint8_t*)0x7fff001fedfd = t685;
    *(uint8_t*)0x7fff001fedfc = t686;
    *(uint8_t*)0x7fff001fedfb = t687;
    *(uint8_t*)0x7fff001fedfa = t688;
    *(uint8_t*)0x7fff001fedf9 = t689;
    *(uint64_t*)0x7fff001fedf8 = v8095;

    // 0x140747b5f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8120;

    // 0x140747ba7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t690;
    *(uint8_t*)0x7fff001fed76 = t691;
    *(uint8_t*)0x7fff001fed75 = t692;
    *(uint8_t*)0x7fff001fed74 = t693;
    *(uint8_t*)0x7fff001fed73 = t694;
    *(uint8_t*)0x7fff001fed72 = t695;
    *(uint8_t*)0x7fff001fed71 = t696;
    *(uint64_t*)0x7fff001fed70 = v8197;

    // 0x140747cdb: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8565;

    // 0x140747d56: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t697;
    *(uint8_t*)0x7fff001fed6e = t698;
    *(uint8_t*)0x7fff001fed6d = t699;
    *(uint8_t*)0x7fff001fed6c = t700;
    *(uint8_t*)0x7fff001fed6b = t701;
    *(uint8_t*)0x7fff001fed6a = t702;
    *(uint8_t*)0x7fff001fed69 = t703;
    *(uint64_t*)0x7fff001fed68 = v8720;

    // 0x140747dd1: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140747df9: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140747e07: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v8957;

    // 0x140747e0e: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v8970;

    // 0x140747e19: mov qword ptr [rax + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t718;
    *(uint8_t*)0x7fff001fee76 = t719;
    *(uint8_t*)0x7fff001fee75 = t720;
    *(uint8_t*)0x7fff001fee74 = t721;
    *(uint8_t*)0x7fff001fee73 = t722;
    *(uint8_t*)0x7fff001fee72 = t723;
    *(uint8_t*)0x7fff001fee71 = t724;
    *(uint64_t*)0x7fff001fee70 = v8983;

    // 0x140747e24: mov qword ptr [rax + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t725;
    *(uint8_t*)0x7fff001fee8e = t726;
    *(uint8_t*)0x7fff001fee8d = t727;
    *(uint8_t*)0x7fff001fee8c = t728;
    *(uint8_t*)0x7fff001fee8b = t729;
    *(uint8_t*)0x7fff001fee8a = t730;
    *(uint8_t*)0x7fff001fee89 = t731;
    *(uint64_t*)0x7fff001fee88 = v8996;

    // 0x140747e2c: mov qword ptr [rax + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t732;
    *(uint8_t*)0x7fff001fee96 = t733;
    *(uint8_t*)0x7fff001fee95 = t734;
    *(uint8_t*)0x7fff001fee94 = t735;
    *(uint8_t*)0x7fff001fee93 = t736;
    *(uint8_t*)0x7fff001fee92 = t737;
    *(uint8_t*)0x7fff001fee91 = t738;
    *(uint64_t*)0x7fff001fee90 = v9009;

    // 0x140747e34: mov qword ptr [rax + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t739;
    *(uint8_t*)0x7fff001feece = t740;
    *(uint8_t*)0x7fff001feecd = t741;
    *(uint8_t*)0x7fff001feecc = t742;
    *(uint8_t*)0x7fff001feecb = t743;
    *(uint8_t*)0x7fff001feeca = t744;
    *(uint8_t*)0x7fff001feec9 = t745;
    *(uint64_t*)0x7fff001feec8 = v9022;

    // 0x140747e42: mov qword ptr [rax + 0xa8], r15
    *(uint64_t*)0x7fff001feee8 = v9035;

    // 0x140747e50: mov qword ptr [rax + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t746;
    *(uint8_t*)0x7fff001fef2e = t747;
    *(uint8_t*)0x7fff001fef2d = t748;
    *(uint8_t*)0x7fff001fef2c = t749;
    *(uint8_t*)0x7fff001fef2b = t750;
    *(uint8_t*)0x7fff001fef2a = t751;
    *(uint8_t*)0x7fff001fef29 = t752;
    *(uint64_t*)0x7fff001fef28 = v9048;

    // 0x140747e57: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t753;
    *(uint8_t*)0x7fff001fef36 = t754;
    *(uint8_t*)0x7fff001fef35 = t755;
    *(uint8_t*)0x7fff001fef34 = t756;
    *(uint8_t*)0x7fff001fef33 = t757;
    *(uint8_t*)0x7fff001fef32 = t758;
    *(uint8_t*)0x7fff001fef31 = t759;
    *(uint64_t*)0x7fff001fef30 = v8587;

    // 0x140747e5e: mov qword ptr [rax + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t760;
    *(uint8_t*)0x7fff001fef46 = t761;
    *(uint8_t*)0x7fff001fef45 = t762;
    *(uint8_t*)0x7fff001fef44 = t763;
    *(uint8_t*)0x7fff001fef43 = t764;
    *(uint8_t*)0x7fff001fef42 = t765;
    *(uint8_t*)0x7fff001fef41 = t766;
    *(uint64_t*)0x7fff001fef40 = v8696;

    // 0x140747e6c: mov qword ptr [rax + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t767;
    *(uint8_t*)0x7fff001fef66 = t768;
    *(uint8_t*)0x7fff001fef65 = t769;
    *(uint8_t*)0x7fff001fef64 = t770;
    *(uint8_t*)0x7fff001fef63 = t771;
    *(uint8_t*)0x7fff001fef62 = t772;
    *(uint8_t*)0x7fff001fef61 = t773;
    *(uint64_t*)0x7fff001fef60 = v9083;

    // 0x140747e77: mov qword ptr [rax + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t774;
    *(uint8_t*)0x7fff001fef96 = t775;
    *(uint8_t*)0x7fff001fef95 = t776;
    *(uint8_t*)0x7fff001fef94 = t777;
    *(uint8_t*)0x7fff001fef93 = t778;
    *(uint8_t*)0x7fff001fef92 = t779;
    *(uint8_t*)0x7fff001fef91 = t780;
    *(uint64_t*)0x7fff001fef90 = v8785;

    // 0x140747e83: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140747ef6: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t781;
    *(uint8_t*)0x7fff001fefb6 = t782;
    *(uint8_t*)0x7fff001fefb5 = t783;
    *(uint8_t*)0x7fff001fefb4 = t784;
    *(uint8_t*)0x7fff001fefb3 = t785;
    *(uint8_t*)0x7fff001fefb2 = t786;
    *(uint8_t*)0x7fff001fefb1 = t787;
    *(uint64_t*)0x7fff001fefb0 = v9289;

    // 0x140747f74: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9418;

    // 0x140425ff5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140425ff9;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t788;
    *(uint8_t*)0x7fff001fee3e = t789;
    *(uint8_t*)0x7fff001fee3d = t790;
    *(uint8_t*)0x7fff001fee3c = t791;
    *(uint8_t*)0x7fff001fee3b = t792;
    *(uint8_t*)0x7fff001fee3a = t793;
    *(uint8_t*)0x7fff001fee39 = t794;
    *(uint64_t*)0x7fff001fee38 = v9653;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t795;
    *(uint8_t*)0x7fff001fee66 = t796;
    *(uint8_t*)0x7fff001fee65 = t797;
    *(uint8_t*)0x7fff001fee64 = t798;
    *(uint8_t*)0x7fff001fee63 = t799;
    *(uint8_t*)0x7fff001fee62 = t800;
    *(uint8_t*)0x7fff001fee61 = t801;
    *(uint64_t*)0x7fff001fee60 = v9659;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t802;
    *(uint8_t*)0x7fff001fee7e = t803;
    *(uint8_t*)0x7fff001fee7d = t804;
    *(uint8_t*)0x7fff001fee7c = t805;
    *(uint8_t*)0x7fff001fee7b = t806;
    *(uint8_t*)0x7fff001fee7a = t807;
    *(uint8_t*)0x7fff001fee79 = t808;
    *(uint64_t*)0x7fff001fee78 = v9663;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t809;
    *(uint8_t*)0x7fff001fee86 = t810;
    *(uint8_t*)0x7fff001fee85 = t811;
    *(uint8_t*)0x7fff001fee84 = t812;
    *(uint8_t*)0x7fff001fee83 = t813;
    *(uint8_t*)0x7fff001fee82 = t814;
    *(uint8_t*)0x7fff001fee81 = t815;
    *(uint64_t*)0x7fff001fee80 = v9665;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t816;
    *(uint8_t*)0x7fff001feebe = t817;
    *(uint8_t*)0x7fff001feebd = t818;
    *(uint8_t*)0x7fff001feebc = t819;
    *(uint8_t*)0x7fff001feebb = t820;
    *(uint8_t*)0x7fff001feeba = t821;
    *(uint8_t*)0x7fff001feeb9 = t822;
    *(uint64_t*)0x7fff001feeb8 = v9673;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t823;
    *(uint8_t*)0x7fff001fee2e = t824;
    *(uint8_t*)0x7fff001fee2d = t825;
    *(uint8_t*)0x7fff001fee2c = t826;
    *(uint8_t*)0x7fff001fee2b = t827;
    *(uint8_t*)0x7fff001fee2a = t828;
    *(uint8_t*)0x7fff001fee29 = t829;
    *(uint64_t*)0x7fff001fee28 = v9685;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9939;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t830;
    *(uint8_t*)0x7fff001fee2e = t831;
    *(uint8_t*)0x7fff001fee2d = t832;
    *(uint8_t*)0x7fff001fee2c = t833;
    *(uint8_t*)0x7fff001fee2b = t834;
    *(uint8_t*)0x7fff001fee2a = t835;
    *(uint8_t*)0x7fff001fee29 = t836;
    *(uint64_t*)0x7fff001fee28 = v9953;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9987;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t837;
    *(uint8_t*)0x7fff001fee26 = t838;
    *(uint8_t*)0x7fff001fee25 = t839;
    *(uint8_t*)0x7fff001fee24 = t840;
    *(uint8_t*)0x7fff001fee23 = t841;
    *(uint8_t*)0x7fff001fee22 = t842;
    *(uint8_t*)0x7fff001fee21 = t843;
    *(uint64_t*)0x7fff001fee20 = v10000;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t844;
    *(uint8_t*)0x7fff001fee1e = t845;
    *(uint8_t*)0x7fff001fee1d = t846;
    *(uint8_t*)0x7fff001fee1c = t847;
    *(uint8_t*)0x7fff001fee1b = t848;
    *(uint8_t*)0x7fff001fee1a = t849;
    *(uint8_t*)0x7fff001fee19 = t850;
    *(uint64_t*)0x7fff001fee18 = v9703;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v10062;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t851;
    *(uint8_t*)0x7fff001fef1e = t852;
    *(uint8_t*)0x7fff001fef1d = t853;
    *(uint8_t*)0x7fff001fef1c = t854;
    *(uint8_t*)0x7fff001fef1b = t855;
    *(uint8_t*)0x7fff001fef1a = t856;
    *(uint8_t*)0x7fff001fef19 = t857;
    *(uint64_t*)0x7fff001fef18 = v9683;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t858;
    *(uint8_t*)0x7fff001fef26 = t859;
    *(uint8_t*)0x7fff001fef25 = t860;
    *(uint8_t*)0x7fff001fef24 = t861;
    *(uint8_t*)0x7fff001fef23 = t862;
    *(uint8_t*)0x7fff001fef22 = t863;
    *(uint8_t*)0x7fff001fef21 = t864;
    *(uint64_t*)0x7fff001fef20 = v10078;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t865;
    *(uint8_t*)0x7fff001fef2e = t866;
    *(uint8_t*)0x7fff001fef2d = t867;
    *(uint8_t*)0x7fff001fef2c = t868;
    *(uint8_t*)0x7fff001fef2b = t869;
    *(uint8_t*)0x7fff001fef2a = t870;
    *(uint8_t*)0x7fff001fef29 = t871;
    *(uint64_t*)0x7fff001fef28 = v9687;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t872;
    *(uint8_t*)0x7fff001fef36 = t873;
    *(uint8_t*)0x7fff001fef35 = t874;
    *(uint8_t*)0x7fff001fef34 = t875;
    *(uint8_t*)0x7fff001fef33 = t876;
    *(uint8_t*)0x7fff001fef32 = t877;
    *(uint8_t*)0x7fff001fef31 = t878;
    *(uint64_t*)0x7fff001fef30 = v9689;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9691;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t879;
    *(uint8_t*)0x7fff001fef56 = t880;
    *(uint8_t*)0x7fff001fef55 = t881;
    *(uint8_t*)0x7fff001fef54 = t882;
    *(uint8_t*)0x7fff001fef53 = t883;
    *(uint8_t*)0x7fff001fef52 = t884;
    *(uint8_t*)0x7fff001fef51 = t885;
    *(uint64_t*)0x7fff001fef50 = v9695;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9697;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t886;
    *(uint8_t*)0x7fff001fef86 = t887;
    *(uint8_t*)0x7fff001fef85 = t888;
    *(uint8_t*)0x7fff001fef84 = t889;
    *(uint8_t*)0x7fff001fef83 = t890;
    *(uint8_t*)0x7fff001fef82 = t891;
    *(uint8_t*)0x7fff001fef81 = t892;
    *(uint64_t*)0x7fff001fef80 = v10075;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t893;
    *(uint8_t*)0x7fff001fef8e = t894;
    *(uint8_t*)0x7fff001fef8d = t895;
    *(uint8_t*)0x7fff001fef8c = t896;
    *(uint8_t*)0x7fff001fef8b = t897;
    *(uint8_t*)0x7fff001fef8a = t898;
    *(uint8_t*)0x7fff001fef89 = t899;
    *(uint64_t*)0x7fff001fef88 = v9705;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t900;
    *(uint8_t*)0x7fff001fefa6 = t901;
    *(uint8_t*)0x7fff001fefa5 = t902;
    *(uint8_t*)0x7fff001fefa4 = t903;
    *(uint8_t*)0x7fff001fefa3 = t904;
    *(uint8_t*)0x7fff001fefa2 = t905;
    *(uint8_t*)0x7fff001fefa1 = t906;
    *(uint64_t*)0x7fff001fefa0 = v9709;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v10378;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10400;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t907;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9766;
    *(uint8_t*)0x7fff001fedde = v9767;
    *(uint8_t*)0x7fff001feddd = v9768;
    *(uint8_t*)0x7fff001feddc = v9769;
    *(uint8_t*)0x7fff001feddb = v9770;
    *(uint8_t*)0x7fff001fedda = v9771;
    *(uint8_t*)0x7fff001fedd9 = v9772;
    *(uint8_t*)0x7fff001fedd7 = v9747;
    *(uint8_t*)0x7fff001fedd6 = v9748;
    *(uint8_t*)0x7fff001fedd5 = v9749;
    *(uint8_t*)0x7fff001fedd4 = v9750;
    *(uint8_t*)0x7fff001fedd3 = v9751;
    *(uint8_t*)0x7fff001fedd2 = v9752;
    *(uint8_t*)0x7fff001fedd1 = v9753;
    *(uint128_t*)0x7fff001fedd0 = v10433;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t908;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9796;
    *(uint8_t*)0x7fff001fedfe = v9797;
    *(uint8_t*)0x7fff001fedfd = v9798;
    *(uint8_t*)0x7fff001fedfc = v9799;
    *(uint8_t*)0x7fff001fedfb = v9800;
    *(uint8_t*)0x7fff001fedfa = v9801;
    *(uint8_t*)0x7fff001fedf9 = v9802;
    *(uint8_t*)0x7fff001fedf7 = v9777;
    *(uint8_t*)0x7fff001fedf6 = v9778;
    *(uint8_t*)0x7fff001fedf5 = v9779;
    *(uint8_t*)0x7fff001fedf4 = v9780;
    *(uint8_t*)0x7fff001fedf3 = v9781;
    *(uint8_t*)0x7fff001fedf2 = v9782;
    *(uint8_t*)0x7fff001fedf1 = v9783;
    *(uint128_t*)0x7fff001fedf0 = v10510;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t909;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9837;
    *(uint8_t*)0x7fff001fee1e = v9838;
    *(uint8_t*)0x7fff001fee1d = v9839;
    *(uint8_t*)0x7fff001fee1c = v9840;
    *(uint8_t*)0x7fff001fee1b = v9841;
    *(uint8_t*)0x7fff001fee1a = v9842;
    *(uint8_t*)0x7fff001fee19 = v9843;
    *(uint8_t*)0x7fff001fee17 = v9826;
    *(uint8_t*)0x7fff001fee16 = v9827;
    *(uint8_t*)0x7fff001fee15 = v9828;
    *(uint8_t*)0x7fff001fee14 = v9829;
    *(uint8_t*)0x7fff001fee13 = v9830;
    *(uint8_t*)0x7fff001fee12 = v9831;
    *(uint8_t*)0x7fff001fee11 = v9832;
    *(uint128_t*)0x7fff001fee10 = v10587;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t910;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9943;
    *(uint8_t*)0x7fff001fee5e = v9944;
    *(uint8_t*)0x7fff001fee5d = v9945;
    *(uint8_t*)0x7fff001fee5c = v9946;
    *(uint8_t*)0x7fff001fee5b = v9947;
    *(uint8_t*)0x7fff001fee5a = v9948;
    *(uint8_t*)0x7fff001fee59 = v9949;
    *(uint8_t*)0x7fff001fee58 = v9950;
    *(uint8_t*)0x7fff001fee57 = v9905;
    *(uint8_t*)0x7fff001fee56 = v9906;
    *(uint8_t*)0x7fff001fee55 = v9907;
    *(uint8_t*)0x7fff001fee54 = v9908;
    *(uint8_t*)0x7fff001fee53 = v9909;
    *(uint8_t*)0x7fff001fee52 = v9910;
    *(uint8_t*)0x7fff001fee51 = v9911;
    *(uint128_t*)0x7fff001fee50 = v10740;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t911;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v10133;
    *(uint8_t*)0x7fff001feebe = v10134;
    *(uint8_t*)0x7fff001feebd = v10135;
    *(uint8_t*)0x7fff001feebc = v10136;
    *(uint8_t*)0x7fff001feebb = v10137;
    *(uint8_t*)0x7fff001feeba = v10138;
    *(uint8_t*)0x7fff001feeb9 = v10139;
    *(uint8_t*)0x7fff001feeb7 = v10122;
    *(uint8_t*)0x7fff001feeb6 = v10123;
    *(uint8_t*)0x7fff001feeb5 = v10124;
    *(uint8_t*)0x7fff001feeb4 = v10125;
    *(uint8_t*)0x7fff001feeb3 = v10126;
    *(uint8_t*)0x7fff001feeb2 = v10127;
    *(uint8_t*)0x7fff001feeb1 = v10128;
    *(uint128_t*)0x7fff001feeb0 = v10969;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t912;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v10155;
    *(uint8_t*)0x7fff001feece = v10156;
    *(uint8_t*)0x7fff001feecd = v10157;
    *(uint8_t*)0x7fff001feecc = v10158;
    *(uint8_t*)0x7fff001feecb = v10159;
    *(uint8_t*)0x7fff001feeca = v10160;
    *(uint8_t*)0x7fff001feec9 = v10161;
    *(uint8_t*)0x7fff001feec7 = v10144;
    *(uint8_t*)0x7fff001feec6 = v10145;
    *(uint8_t*)0x7fff001feec5 = v10146;
    *(uint8_t*)0x7fff001feec4 = v10147;
    *(uint8_t*)0x7fff001feec3 = v10148;
    *(uint8_t*)0x7fff001feec2 = v10149;
    *(uint8_t*)0x7fff001feec1 = v10150;
    *(uint128_t*)0x7fff001feec0 = v11008;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t913;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v10196;
    *(uint8_t*)0x7fff001feeee = v10197;
    *(uint8_t*)0x7fff001feeed = v10198;
    *(uint8_t*)0x7fff001feeec = v10199;
    *(uint8_t*)0x7fff001feeeb = v10200;
    *(uint8_t*)0x7fff001feeea = v10201;
    *(uint8_t*)0x7fff001feee9 = v10202;
    *(uint8_t*)0x7fff001feee7 = v10177;
    *(uint8_t*)0x7fff001feee6 = v10178;
    *(uint8_t*)0x7fff001feee5 = v10179;
    *(uint8_t*)0x7fff001feee4 = v10180;
    *(uint8_t*)0x7fff001feee3 = v10181;
    *(uint8_t*)0x7fff001feee2 = v10182;
    *(uint8_t*)0x7fff001feee1 = v10183;
    *(uint128_t*)0x7fff001feee0 = v11085;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t914;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v10256;
    *(uint8_t*)0x7fff001fef1e = v10257;
    *(uint8_t*)0x7fff001fef1d = v10258;
    *(uint8_t*)0x7fff001fef1c = v10259;
    *(uint8_t*)0x7fff001fef1b = v10260;
    *(uint8_t*)0x7fff001fef1a = v10261;
    *(uint8_t*)0x7fff001fef19 = v10262;
    *(uint8_t*)0x7fff001fef17 = v10237;
    *(uint8_t*)0x7fff001fef16 = v10238;
    *(uint8_t*)0x7fff001fef15 = v10239;
    *(uint8_t*)0x7fff001fef14 = v10240;
    *(uint8_t*)0x7fff001fef13 = v10241;
    *(uint8_t*)0x7fff001fef12 = v10242;
    *(uint8_t*)0x7fff001fef11 = v10243;
    *(uint128_t*)0x7fff001fef10 = v11200;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t915;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v10286;
    *(uint8_t*)0x7fff001fef2e = v10287;
    *(uint8_t*)0x7fff001fef2d = v10288;
    *(uint8_t*)0x7fff001fef2c = v10289;
    *(uint8_t*)0x7fff001fef2b = v10290;
    *(uint8_t*)0x7fff001fef2a = v10291;
    *(uint8_t*)0x7fff001fef29 = v10292;
    *(uint8_t*)0x7fff001fef27 = v10267;
    *(uint8_t*)0x7fff001fef26 = v10268;
    *(uint8_t*)0x7fff001fef25 = v10269;
    *(uint8_t*)0x7fff001fef24 = v10270;
    *(uint8_t*)0x7fff001fef23 = v10271;
    *(uint8_t*)0x7fff001fef22 = v10272;
    *(uint8_t*)0x7fff001fef21 = v10273;
    *(uint128_t*)0x7fff001fef20 = v11239;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t916;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v10297;
    *(uint8_t*)0x7fff001fef3e = v10298;
    *(uint8_t*)0x7fff001fef3d = v10299;
    *(uint8_t*)0x7fff001fef3c = v10300;
    *(uint8_t*)0x7fff001fef3b = v10301;
    *(uint8_t*)0x7fff001fef3a = v10302;
    *(uint8_t*)0x7fff001fef39 = v10303;
    *(uint8_t*)0x7fff001fef37 = v10278;
    *(uint8_t*)0x7fff001fef36 = v10279;
    *(uint8_t*)0x7fff001fef35 = v10280;
    *(uint8_t*)0x7fff001fef34 = v10281;
    *(uint8_t*)0x7fff001fef33 = v10282;
    *(uint8_t*)0x7fff001fef32 = v10283;
    *(uint8_t*)0x7fff001fef31 = v10284;
    *(uint128_t*)0x7fff001fef30 = v11278;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t879;
    *(uint8_t*)0x7fff001fedc6 = t880;
    *(uint8_t*)0x7fff001fedc5 = t881;
    *(uint8_t*)0x7fff001fedc4 = t882;
    *(uint8_t*)0x7fff001fedc3 = t883;
    *(uint8_t*)0x7fff001fedc2 = t884;
    *(uint8_t*)0x7fff001fedc1 = t885;
    *(uint64_t*)0x7fff001fedc0 = v9695;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t917;
    *(uint8_t*)0x7fff001fedae = t918;
    *(uint8_t*)0x7fff001fedad = t919;
    *(uint8_t*)0x7fff001fedac = t920;
    *(uint8_t*)0x7fff001fedab = t921;
    *(uint8_t*)0x7fff001fedaa = t922;
    *(uint8_t*)0x7fff001feda9 = t923;
    *(uint64_t*)0x7fff001feda8 = v11434;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t924;
    *(uint8_t*)0x7fff001feda6 = t925;
    *(uint8_t*)0x7fff001feda5 = t926;
    *(uint8_t*)0x7fff001feda4 = t927;
    *(uint8_t*)0x7fff001feda3 = t928;
    *(uint8_t*)0x7fff001feda2 = t929;
    *(uint8_t*)0x7fff001feda1 = t930;
    *(uint64_t*)0x7fff001feda0 = v11449;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t931;
    *(uint8_t*)0x7fff001fed9e = t932;
    *(uint8_t*)0x7fff001fed9d = t933;
    *(uint8_t*)0x7fff001fed9c = t934;
    *(uint8_t*)0x7fff001fed9b = t935;
    *(uint8_t*)0x7fff001fed9a = t936;
    *(uint8_t*)0x7fff001fed99 = t937;
    *(uint64_t*)0x7fff001fed98 = v11462;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t938;
    *(uint8_t*)0x7fff001fed96 = t939;
    *(uint8_t*)0x7fff001fed95 = t940;
    *(uint8_t*)0x7fff001fed94 = t941;
    *(uint8_t*)0x7fff001fed93 = t942;
    *(uint8_t*)0x7fff001fed92 = t943;
    *(uint8_t*)0x7fff001fed91 = t944;
    *(uint64_t*)0x7fff001fed90 = v11479;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t924;
    *(uint8_t*)0x7fff001feff6 = t925;
    *(uint8_t*)0x7fff001feff5 = t926;
    *(uint8_t*)0x7fff001feff4 = t927;
    *(uint8_t*)0x7fff001feff3 = t928;
    *(uint8_t*)0x7fff001feff2 = t929;
    *(uint8_t*)0x7fff001feff1 = t930;
    *(uint64_t*)0x7fff001feff0 = v11449;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t931;
    *(uint8_t*)0x7fff001fefee = t932;
    *(uint8_t*)0x7fff001fefed = t933;
    *(uint8_t*)0x7fff001fefec = t934;
    *(uint8_t*)0x7fff001fefeb = t935;
    *(uint8_t*)0x7fff001fefea = t936;
    *(uint8_t*)0x7fff001fefe9 = t937;
    *(uint64_t*)0x7fff001fefe8 = v11462;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t945;
    *(uint8_t*)0x7fff001fefe6 = t946;
    *(uint8_t*)0x7fff001fefe5 = t947;
    *(uint8_t*)0x7fff001fefe4 = t948;
    *(uint8_t*)0x7fff001fefe3 = t949;
    *(uint8_t*)0x7fff001fefe2 = t950;
    *(uint8_t*)0x7fff001fefe1 = t951;
    *(uint64_t*)0x7fff001fefe0 = v11494;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t952;
    *(uint8_t*)0x7fff001fefde = t953;
    *(uint8_t*)0x7fff001fefdd = t954;
    *(uint8_t*)0x7fff001fefdc = t955;
    *(uint8_t*)0x7fff001fefdb = t956;
    *(uint8_t*)0x7fff001fefda = t957;
    *(uint8_t*)0x7fff001fefd9 = t958;
    *(uint64_t*)0x7fff001fefd8 = v11492;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v11496;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v11566;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t959;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t960;
    *(uint8_t*)0x7fff001fedb6 = t961;
    *(uint8_t*)0x7fff001fedb5 = t962;
    *(uint8_t*)0x7fff001fedb4 = t963;
    *(uint8_t*)0x7fff001fedb3 = t964;
    *(uint8_t*)0x7fff001fedb2 = t965;
    *(uint8_t*)0x7fff001fedb1 = t966;
    *(uint64_t*)0x7fff001fedb0 = v11622;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t959;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t959;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t959;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v11712;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t967;
    *(uint8_t*)0x7fff001fedd6 = t968;
    *(uint8_t*)0x7fff001fedd5 = t969;
    *(uint8_t*)0x7fff001fedd4 = t970;
    *(uint8_t*)0x7fff001fedd3 = t971;
    *(uint8_t*)0x7fff001fedd2 = t972;
    *(uint8_t*)0x7fff001fedd1 = t973;
    *(uint64_t*)0x7fff001fedd0 = v11697;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t974;
    *(uint8_t*)0x7fff001fedfe = t975;
    *(uint8_t*)0x7fff001fedfd = t976;
    *(uint8_t*)0x7fff001fedfc = t977;
    *(uint8_t*)0x7fff001fedfb = t978;
    *(uint8_t*)0x7fff001fedfa = t979;
    *(uint8_t*)0x7fff001fedf9 = t980;
    *(uint64_t*)0x7fff001fedf8 = v11675;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t981;
    *(uint8_t*)0x7fff001fee1e = t982;
    *(uint8_t*)0x7fff001fee1d = t983;
    *(uint8_t*)0x7fff001fee1c = t984;
    *(uint8_t*)0x7fff001fee1b = t985;
    *(uint8_t*)0x7fff001fee1a = t986;
    *(uint8_t*)0x7fff001fee19 = t987;
    *(uint64_t*)0x7fff001fee18 = v11677;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t988;
    *(uint8_t*)0x7fff001fee56 = t989;
    *(uint8_t*)0x7fff001fee55 = t990;
    *(uint8_t*)0x7fff001fee54 = t991;
    *(uint8_t*)0x7fff001fee53 = t992;
    *(uint8_t*)0x7fff001fee52 = t993;
    *(uint8_t*)0x7fff001fee51 = t994;
    *(uint64_t*)0x7fff001fee50 = v11679;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v11775;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t995;
    *(uint8_t*)0x7fff001feeb6 = t996;
    *(uint8_t*)0x7fff001feeb5 = t997;
    *(uint8_t*)0x7fff001feeb4 = t998;
    *(uint8_t*)0x7fff001feeb3 = t999;
    *(uint8_t*)0x7fff001feeb2 = t1000;
    *(uint8_t*)0x7fff001feeb1 = t1001;
    *(uint64_t*)0x7fff001feeb0 = v11681;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t1002;
    *(uint8_t*)0x7fff001feebe = t1003;
    *(uint8_t*)0x7fff001feebd = t1004;
    *(uint8_t*)0x7fff001feebc = t1005;
    *(uint8_t*)0x7fff001feebb = t1006;
    *(uint8_t*)0x7fff001feeba = t1007;
    *(uint8_t*)0x7fff001feeb9 = t1008;
    *(uint64_t*)0x7fff001feeb8 = v11616;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t1009;
    *(uint8_t*)0x7fff001fef1e = t1010;
    *(uint8_t*)0x7fff001fef1d = t1011;
    *(uint8_t*)0x7fff001fef1c = t1012;
    *(uint8_t*)0x7fff001fef1b = t1013;
    *(uint8_t*)0x7fff001fef1a = t1014;
    *(uint8_t*)0x7fff001fef19 = t1015;
    *(uint64_t*)0x7fff001fef18 = v11647;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t1016;
    *(uint8_t*)0x7fff001fef26 = t1017;
    *(uint8_t*)0x7fff001fef25 = t1018;
    *(uint8_t*)0x7fff001fef24 = t1019;
    *(uint8_t*)0x7fff001fef23 = t1020;
    *(uint8_t*)0x7fff001fef22 = t1021;
    *(uint8_t*)0x7fff001fef21 = t1022;
    *(uint64_t*)0x7fff001fef20 = v11651;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t1023;
    *(uint8_t*)0x7fff001fef3e = t1024;
    *(uint8_t*)0x7fff001fef3d = t1025;
    *(uint8_t*)0x7fff001fef3c = t1026;
    *(uint8_t*)0x7fff001fef3b = t1027;
    *(uint8_t*)0x7fff001fef3a = t1028;
    *(uint8_t*)0x7fff001fef39 = t1029;
    *(uint64_t*)0x7fff001fef38 = v11655;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t1030;
    *(uint8_t*)0x7fff001fef86 = t1031;
    *(uint8_t*)0x7fff001fef85 = t1032;
    *(uint8_t*)0x7fff001fef84 = t1033;
    *(uint8_t*)0x7fff001fef83 = t1034;
    *(uint8_t*)0x7fff001fef82 = t1035;
    *(uint8_t*)0x7fff001fef81 = t1036;
    *(uint64_t*)0x7fff001fef80 = v11889;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t1037;
    *(uint8_t*)0x7fff001fef7e = t1038;
    *(uint8_t*)0x7fff001fef7d = t1039;
    *(uint8_t*)0x7fff001fef7c = t1040;
    *(uint8_t*)0x7fff001fef7b = t1041;
    *(uint8_t*)0x7fff001fef7a = t1042;
    *(uint8_t*)0x7fff001fef79 = t1043;
    *(uint64_t*)0x7fff001fef78 = v11897;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t1044;
    *(uint8_t*)0x7fff001fef76 = t1045;
    *(uint8_t*)0x7fff001fef75 = t1046;
    *(uint8_t*)0x7fff001fef74 = t1047;
    *(uint8_t*)0x7fff001fef73 = t1048;
    *(uint8_t*)0x7fff001fef72 = t1049;
    *(uint8_t*)0x7fff001fef71 = t1050;
    *(uint64_t*)0x7fff001fef70 = v11929;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t1051;
    *(uint8_t*)0x7fff001fef6e = t1052;
    *(uint8_t*)0x7fff001fef6d = t1053;
    *(uint8_t*)0x7fff001fef6c = t1054;
    *(uint8_t*)0x7fff001fef6b = t1055;
    *(uint8_t*)0x7fff001fef6a = t1056;
    *(uint8_t*)0x7fff001fef69 = t1057;
    *(uint64_t*)0x7fff001fef68 = v11927;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0x4f101cc47fa69efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x4f101cc47fa69f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x4f101cc47fa69f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x4f101cc47fa69f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x4f101cc47fa69f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x4f101cc47fa69f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x4f101cc47fa69f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x4f101cc47fa69f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x4f101cc47fa69f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x4f101cc47fa69f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x4f101cc47fa69f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x4f101cc47fa69f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x4f101cc47fa69f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x4f101cc47fa69f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x4f101cc47fa69f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x4f101cc47fa69f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x4f101cc47fa69f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x4f101cc47fa69f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x4f101cc47fa69f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x4f101cc47fa69f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x4f101cc47fa69f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x4f101cc47fa69f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x4f101cc47fa69f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x4f101cc47fa69f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x4f101cc47fa69f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x4f101cc47fa69f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x4f101cc47fa69f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x4f101cc47fa69f34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x4f101cc47fa69f36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x4f101cc47fa69f38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x4f101cc47fa69f3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x4f101cc47fa69f3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x4f101cc47fa69f3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x4f101cc47fa69f40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x4f101cc47fa69f42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x4f101cc47fa69f44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x4f101cc47fa69f46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x4f101cc47fa69f48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x4f101cc47fa69f4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x4f101cc47fa69f4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x4f101cc47fa69f4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;
```
