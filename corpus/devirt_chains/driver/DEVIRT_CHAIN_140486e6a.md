# Devirtualized pseudocode — chain driver_140486e6a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140486e6a` |
| seed | `0xa1b68612f0877abc` |
| insns_emulated | `3999` |
| expected_insns | `1307` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd41e7627547efaa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1245 |
| raw mem_writes | 6656 |
| stmts after lifting | 2779 |
| constant-only writes before fold | 1361 |
| constant-only writes after fold  | 1361 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x4f8f7fbd42f9a8c
   rcx = 0x79990cadb762f377
   rdx = 0xbd41e7627547db54
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xbd41e7627547efac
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
   t40 = (v4338 + v4346)
   t41 = (v4819 ^ v4815)
   t42 = (v4821 * v4815)
   t43 = (v4832 >> 0x3c)
   t44 = (v4841 >> 0x20)
   t45 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
   t46 = (v4850 ^ v4828)
   t47 = (v4866 ^ v4864)
   t48 = (v4870 * v4864)
   t49 = (v4881 >> 0x3c)
   t50 = (v4890 >> 0x20)
   t51 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t52 = (v4857 * v4815)
   t53 = (v4899 ^ v4877)
   t54 = (v4910 * v4864)
   t55 = (v4906 ^ v4917)
   t56 = (v4930 ^ v4928)
   t57 = (v4932 * v4928)
   t58 = (v4943 >> 0x3c)
   t59 = (v4952 >> 0x20)
   t60 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t61 = (v4968 ^ v4921)
   t62 = (v4961 ^ v4939)
   t63 = (v4977 * v4928)
   t64 = (v4984 ^ v4917)
   t65 = (v4995 ^ v4988)
   t66 = (v4997 | v4970)
   t67 = concat(0x0, ((v5026 == 1) ? 0x1 : 0x0))
   t68 = (v5032 ^ v5030)
   t69 = (v5034 * v5030)
   t70 = (v5045 >> 0x3c)
   t71 = (v5054 >> 0x20)
   t72 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t73 = (v5063 ^ v5041)
   t74 = (v5083 * v5030)
   t75 = (v5090 ^ v4917)
   t76 = concat(0x0, ((v5116 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5164)
   t78 = (v5006 * v5334)
   t79 = (v5376 - v5352)
   t80 = (v5386 + v5352)
   t81 = (v5558 - v5565)
   t82 = (v5581 + v5573)
   t83 = (v5799 - v5635)
   t84 = (v6018 - v5635)
   t85 = (v6020 - v5826)
   t86 = (v6036 + v6028)
   t87 = (v6050 ^ v6046)
   t88 = (v6052 * v6046)
   t89 = (v6063 >> 0x3c)
   t90 = (v6072 >> 0x20)
   t91 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
   t92 = (v6090 ^ v6088)
   t93 = (v6094 * v6088)
   t94 = (v6105 >> 0x3c)
   t95 = (v6114 >> 0x20)
   t96 = (v6116 >> (zext<64>(extract<7:0>(v6107)) & 0x3f))
   t97 = (v6081 ^ v6059)
   t98 = (v6130 * v6046)
   t99 = (v6123 ^ v6101)
  t100 = (v6141 * v6088)
  t101 = (v6148 ^ v6137)
  t102 = (v6159 ^ v6152)
  t103 = (v6170 ^ v6168)
  t104 = (v6172 * v6168)
  t105 = (v6183 >> 0x3c)
  t106 = (v6192 >> 0x20)
  t107 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
  t108 = (v6201 ^ v6179)
  t109 = (v6208 * v6168)
  t110 = (v6215 ^ v6137)
  t111 = (v6226 ^ v6219)
  t112 = (v6237 ^ v6235)
  t113 = (v6241 * v6235)
  t114 = (v6252 >> 0x3c)
  t115 = (v6261 >> 0x20)
  t116 = (v6263 >> (zext<64>(extract<7:0>(v6254)) & 0x3f))
  t117 = (v6228 | v6161)
  t118 = (v6270 ^ v6248)
  t119 = (v6284 * v6235)
  t120 = (v6291 ^ v6137)
  t121 = (v6302 ^ v6295)
  t122 = (v6330 + v5635)
  t123 = (v6340 - v6332)
  t124 = (v6304 | v6277)
  t125 = concat(0x0, ((v6372 == 1) ? 0x1 : 0x0))
  t126 = (v6423 ^ v6421)
  t127 = (v6425 * v6421)
  t128 = (v6436 >> 0x3c)
  t129 = (v6445 >> 0x20)
  t130 = (v6447 >> (zext<64>(extract<7:0>(v6438)) & 0x3f))
  t131 = (v6454 ^ v6432)
  t132 = (v6461 * v6421)
  t133 = (v6468 ^ v6137)
  t134 = (v6472 - v5635)
  t135 = (v6490 - v6328)
  t136 = (v6522 + v6514)
  t137 = (v6332 + v2792)
  t138 = (v6548 + v6540)
  t139 = (v6618 - v6611)
  t140 = (v6628 * v6620)
  t141 = (v6656 ^ v6664)
  t142 = (v6611 + v6630)
  t143 = (v6666 - v6673)
  t144 = (v6630 + v6689)
  t145 = (v6620 - v6693)
  t146 = (v6731 ^ v6664)
  t147 = (v6739 - v6673)
  t148 = (v6746 - v6689)
  t149 = (v6689 + v6673)
  t150 = (v6784 - v6800)
  t151 = (v6792 + v6800)
  t152 = (v6872 * v3139)
  t153 = zext<?>(v6878)
  t154 = zext<?>(v6881)
  t155 = zext<?>(v6889)
  t156 = zext<?>(v6898)
  t157 = zext<?>(v6905)
  t158 = (v6914 >> 0x18)
  t159 = (v6923 >> 0x18)
  t160 = zext<?>(v6932)
  t161 = zext<?>(v6940)
  t162 = zext<?>(v6945)
  t163 = zext<?>(v6953)
  t164 = zext<?>(v6961)
  t165 = (v6969 >> 0x19)
  t166 = (v6978 >> 0x19)
  t167 = zext<?>(v6989)
  t168 = zext<?>(v6992)
  t169 = zext<?>(v7002)
  t170 = concat(0x0, (((~(v7020) & ~(v7024)) == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, (((~(v7037) & ~(v7041)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v7045)
  t173 = zext<?>(v7056)
  t174 = zext<?>(v7065)
  t175 = (v7066 << 0x19)
  t176 = (v6962 | v7076)
  t177 = (v6664 >> 0x31)
  t178 = (v6980 >> 0x31)
  t179 = zext<?>(v7119)
  t180 = zext<?>(v7127)
  t181 = zext<?>(v7135)
  t182 = (v7090 >> 0x32)
  t183 = (v7099 >> 0x32)
  t184 = concat(0x0, (((~(v7166) & ~(v7170)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7174)
  t186 = concat(0x0, ((v7195 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7199)
  t188 = zext<?>(v7207)
  t189 = concat(0x0, (((~(v7224) & ~(v7228)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7249)
  t191 = zext<?>(v7258)
  t192 = concat(0x0, ((v7279 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7283)
  t194 = zext<?>(v7291)
  t195 = zext<?>(v7299)
  t196 = zext<?>(v7308)
  t197 = zext<?>(v7317)
  t198 = zext<?>(v7326)
  t199 = (v7327 << 0x32)
  t200 = (v7083 & v7342)
  t201 = (v7344 | v7335)
  t202 = (v7375 - v7351)
  t203 = (v7385 * v5334)
  t204 = (v7367 - v7351)
  t205 = (v7393 - v7389)
  t206 = (v7420 + v7412)
  t207 = (v7430 - v7389)
  t208 = (v7389 + v7351)
  t209 = (v7440 + v7444)
  t210 = (v7432 - v7444)
  t211 = (v7491 + v7448)
  t212 = (v7553 | v7546)
  t213 = (v7524 * v7562)
  t214 = (v7580 + v3607)
  t215 = (v7603 * v3059)
  t216 = zext<?>(v7613)
  t217 = zext<?>(v7621)
  t218 = zext<?>(v7626)
  t219 = zext<?>(v7646)
  t220 = zext<?>(v7654)
  t221 = (v7682 >> 0x19)
  t222 = zext<?>(v7691)
  t223 = zext<?>(v7694)
  t224 = concat(0x0, (((~(v7711) & ~(v7715)) == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, (((~(v7728) & ~(v7732)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v7753)
  t227 = zext<?>(v7764)
  t228 = zext<?>(v7772)
  t229 = zext<?>(v7781)
  t230 = zext<?>(v7790)
  t231 = (v7782 << 0x19)
  t232 = (v7655 | v7798)
  t233 = (v7819 >> 0x32)
  t234 = zext<?>(v7830)
  t235 = concat(0x0, (((~(v7847) & ~(v7851)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7855)
  t237 = concat(0x0, ((v7876 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v7880)
  t239 = zext<?>(v7888)
  t240 = concat(0x0, (((~(v7905) & ~(v7909)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7913)
  t242 = zext<?>(v7922)
  t243 = concat(0x0, ((v7943 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v7947)
  t245 = zext<?>(v7955)
  t246 = zext<?>(v7963)
  t247 = zext<?>(v7972)
  t248 = zext<?>(v7981)
  t249 = zext<?>(v7990)
  t250 = (v7805 & v7999)
  t251 = (v7991 << 0x32)
  t252 = (v8001 | v8008)
  t253 = (v7605 - v8015)
  t254 = (v8022 * v8030)
  t255 = (v8036 - v8015)
  t256 = (v8038 - v8032)
  t257 = (v8032 + v8015)
  t258 = (v8062 + v8054)
  t259 = (v8085 * v2831)
  t260 = (v8091 + v2846)
  t261 = (v8139 - v8015)
  t262 = (v8191 * v7562)
  t263 = (v8193 + v8015)
  t264 = (v8321 * v8030)
  t265 = (v8329 + v8298)
  t266 = (v8341 - v8333)
  t267 = (v8351 + v8343)
  t268 = -(v8333)
  t269 = (v8371 - v8363)
  t270 = (v8379 + v8387)
  t271 = (v8405 - v8333)
  t272 = (v8407 - v8363)
  t273 = (v8431 + v8423)
  t274 = (v8451 - v8447)
  t275 = (v8471 - v8363)
  t276 = (v8487 - v8447)
  t277 = (v8503 + v8387)
  t278 = (v8363 + v8333)
  t279 = (v8529 + v8447)
  t280 = (v8553 + v8545)
  t281 = (v8606 | v8030)
  t282 = (v8620 - v8622)
  t283 = (v8613 * v8624)
  t284 = (v8636 - v8632)
  t285 = (v8652 + v8644)
  t286 = (v8632 + v8622)
  t287 = (v8624 - v8632)
  t288 = (v8662 + v8672)
  t289 = (v8664 - v8672)
  t290 = (v8704 - v8706)
  t291 = (v8708 * v7562)
  t292 = (v8716 + v8706)
  t293 = (v8739 - v8741)
  t294 = (v8743 * v8030)
  t295 = (v8755 - v8741)
  t296 = (v8757 - v8751)
  t297 = (v8773 + v8751)
  t298 = (v8777 + v8741)
  t299 = (v8793 - v8795)
  t300 = (v8805 * v8797)
  t301 = (v8807 + v8795)
  t302 = (v9151 - v8923)
  t303 = (v8807 + v9183)
  t304 = (v9195 - v9187)
  t305 = (v9213 - v8923)
  t306 = (v9223 - v9183)
  t307 = (v9245 - v9241)
  t308 = (v9183 + v8923)
  t309 = (v9273 + v9241)
  t310 = (v9358 - v9336)
  t311 = (v9378 + v9376)
  t312 = (v9439 * v9447)
  t313 = (v9453 + v9449)
  t314 = (v9449 - v9463)
  t315 = (v9475 + v9467)
  t316 = (v9497 + v9489)
  t317 = (v9489 - v9507)
  t318 = (v9519 + v9511)
  t319 = (v9447 * v9533)
  t320 = (v9539 + v9533)
  t321 = (v9535 + v3074)
  t322 = (v9559 + v9463)
  t323 = (v9575 + v9507)
  t324 = (v9607 + v9599)
  t325 = (v9609 + v8957)
  t326 = (v9767 * v9765)
  t327 = (v9773 >> 0x20)
  t328 = (v9782 >> 0x3c)
  t329 = (v9775 >> (zext<64>(extract<7:0>(v9784)) & 0x3f))
  t330 = (v9791 ^ v9769)
  t331 = (v9798 * v9765)
  t332 = (v9805 ^ v9763)
  t333 = concat(extract<63:8>(v9703), 0x0)
  t334 = (v9820 * v9809)
  t335 = (v9826 ^ v9763)
  t336 = (v9828 ^ v9822)
  t337 = (v9842 * v9809)
  t338 = (v9848 - v9844)
  t339 = extract<63:56>(v2048)
  t340 = extract<55:48>(v2048)
  t341 = extract<47:40>(v2048)
  t342 = extract<39:32>(v2048)
  t343 = extract<31:24>(v2048)
  t344 = extract<23:16>(v2048)
  t345 = extract<15:8>(v2048)
  t346 = extract<63:56>(v2050)
  t347 = extract<55:48>(v2050)
  t348 = extract<47:40>(v2050)
  t349 = extract<39:32>(v2050)
  t350 = extract<31:24>(v2050)
  t351 = extract<23:16>(v2050)
  t352 = extract<15:8>(v2050)
  t353 = extract<63:56>(v2054)
  t354 = extract<55:48>(v2054)
  t355 = extract<47:40>(v2054)
  t356 = extract<39:32>(v2054)
  t357 = extract<31:24>(v2054)
  t358 = extract<23:16>(v2054)
  t359 = extract<15:8>(v2054)
  t360 = extract<63:56>(v2058)
  t361 = extract<55:48>(v2058)
  t362 = extract<47:40>(v2058)
  t363 = extract<39:32>(v2058)
  t364 = extract<31:24>(v2058)
  t365 = extract<23:16>(v2058)
  t366 = extract<15:8>(v2058)
  t367 = extract<63:56>(v2056)
  t368 = extract<55:48>(v2056)
  t369 = extract<47:40>(v2056)
  t370 = extract<39:32>(v2056)
  t371 = extract<31:24>(v2056)
  t372 = extract<23:16>(v2056)
  t373 = extract<15:8>(v2056)
  t374 = extract<63:56>(v2051)
  t375 = extract<55:48>(v2051)
  t376 = extract<47:40>(v2051)
  t377 = extract<39:32>(v2051)
  t378 = extract<31:24>(v2051)
  t379 = extract<23:16>(v2051)
  t380 = extract<15:8>(v2051)
  t381 = extract<63:56>(v2053)
  t382 = extract<55:48>(v2053)
  t383 = extract<47:40>(v2053)
  t384 = extract<39:32>(v2053)
  t385 = extract<31:24>(v2053)
  t386 = extract<23:16>(v2053)
  t387 = extract<15:8>(v2053)
  t388 = extract<63:56>(v2055)
  t389 = extract<55:48>(v2055)
  t390 = extract<47:40>(v2055)
  t391 = extract<39:32>(v2055)
  t392 = extract<31:24>(v2055)
  t393 = extract<23:16>(v2055)
  t394 = extract<15:8>(v2055)
  t395 = extract<63:56>(v2057)
  t396 = extract<55:48>(v2057)
  t397 = extract<47:40>(v2057)
  t398 = extract<39:32>(v2057)
  t399 = extract<31:24>(v2057)
  t400 = extract<23:16>(v2057)
  t401 = extract<15:8>(v2057)
  t402 = extract<63:56>(v2403)
  t403 = extract<55:48>(v2403)
  t404 = extract<47:40>(v2403)
  t405 = extract<39:32>(v2403)
  t406 = extract<31:24>(v2403)
  t407 = extract<23:16>(v2403)
  t408 = extract<15:8>(v2403)
  t409 = extract<63:56>(v2059)
  t410 = extract<55:48>(v2059)
  t411 = extract<47:40>(v2059)
  t412 = extract<39:32>(v2059)
  t413 = extract<31:24>(v2059)
  t414 = extract<23:16>(v2059)
  t415 = extract<15:8>(v2059)
  t416 = extract<63:56>(v2049)
  t417 = extract<55:48>(v2049)
  t418 = extract<47:40>(v2049)
  t419 = extract<39:32>(v2049)
  t420 = extract<31:24>(v2049)
  t421 = extract<23:16>(v2049)
  t422 = extract<15:8>(v2049)
  t423 = extract<63:56>(v2805)
  t424 = extract<55:48>(v2805)
  t425 = extract<47:40>(v2805)
  t426 = extract<39:32>(v2805)
  t427 = extract<31:24>(v2805)
  t428 = extract<23:16>(v2805)
  t429 = extract<15:8>(v2805)
  t430 = extract<63:56>(v2818)
  t431 = extract<55:48>(v2818)
  t432 = extract<47:40>(v2818)
  t433 = extract<39:32>(v2818)
  t434 = extract<31:24>(v2818)
  t435 = extract<23:16>(v2818)
  t436 = extract<15:8>(v2818)
  t437 = extract<63:56>(v2831)
  t438 = extract<55:48>(v2831)
  t439 = extract<47:40>(v2831)
  t440 = extract<39:32>(v2831)
  t441 = extract<31:24>(v2831)
  t442 = extract<23:16>(v2831)
  t443 = extract<15:8>(v2831)
  t444 = extract<31:0>(v2846)
  t445 = (v2852 & 0x1ffffff)
  t446 = extract<31:0>((0x20 + v2846))
  t447 = (v2863 & 0x1ffffff)
  t448 = extract<63:56>(v2846)
  t449 = extract<55:48>(v2846)
  t450 = extract<47:40>(v2846)
  t451 = extract<39:32>(v2846)
  t452 = extract<31:24>(v2846)
  t453 = extract<23:16>(v2846)
  t454 = extract<15:8>(v2846)
  t455 = extract<31:0>(v2889)
  t456 = (v2896 & 0x1ffffff)
  t457 = (v2866 - v2855)
  t458 = (extract<31:0>(v2889) + zext<?>(v2909))
  t459 = (v2915 & 0x1ffffff)
  t460 = (v2928 - v2899)
  t461 = (extract<15:0>(v2952) + zext<?>(v2961))
  t462 = zext<?>(v2975)
  t463 = extract<63:56>(v3059)
  t464 = extract<55:48>(v3059)
  t465 = extract<47:40>(v3059)
  t466 = extract<39:32>(v3059)
  t467 = extract<31:24>(v3059)
  t468 = extract<23:16>(v3059)
  t469 = extract<15:8>(v3059)
  t470 = extract<63:56>(v3087)
  t471 = extract<55:48>(v3087)
  t472 = extract<47:40>(v3087)
  t473 = extract<39:32>(v3087)
  t474 = extract<31:24>(v3087)
  t475 = extract<23:16>(v3087)
  t476 = extract<15:8>(v3087)
  t477 = extract<63:56>(v3113)
  t478 = extract<55:48>(v3113)
  t479 = extract<47:40>(v3113)
  t480 = extract<39:32>(v3113)
  t481 = extract<31:24>(v3113)
  t482 = extract<23:16>(v3113)
  t483 = extract<15:8>(v3113)
  t484 = extract<63:56>(v3126)
  t485 = extract<55:48>(v3126)
  t486 = extract<47:40>(v3126)
  t487 = extract<39:32>(v3126)
  t488 = extract<31:24>(v3126)
  t489 = extract<23:16>(v3126)
  t490 = extract<15:8>(v3126)
  t491 = extract<63:56>(v3139)
  t492 = extract<55:48>(v3139)
  t493 = extract<47:40>(v3139)
  t494 = extract<39:32>(v3139)
  t495 = extract<31:24>(v3139)
  t496 = extract<23:16>(v3139)
  t497 = extract<15:8>(v3139)
  t498 = extract<63:56>(v3152)
  t499 = extract<55:48>(v3152)
  t500 = extract<47:40>(v3152)
  t501 = extract<39:32>(v3152)
  t502 = extract<31:24>(v3152)
  t503 = extract<23:16>(v3152)
  t504 = extract<15:8>(v3152)
  t505 = extract<63:56>(v3165)
  t506 = extract<55:48>(v3165)
  t507 = extract<47:40>(v3165)
  t508 = extract<39:32>(v3165)
  t509 = extract<31:24>(v3165)
  t510 = extract<23:16>(v3165)
  t511 = extract<15:8>(v3165)
  t512 = extract<31:0>(v4105)
  t513 = (v4107 & 0x7ffffff)
  t514 = extract<31:0>((0x30 + v4105))
  t515 = (v4118 & 0x7ffffff)
  t516 = extract<31:0>(v4133)
  t517 = (v4140 & 0x7ffffff)
  t518 = (v4121 - v4110)
  t519 = (extract<31:0>(v4133) + zext<?>(v4153))
  t520 = (v4159 & 0x7ffffff)
  t521 = (v4184 - v4143)
  t522 = (extract<15:0>(v4194) + zext<?>(v4203))
  t523 = zext<?>(v4244)
  t524 = extract<63:56>(v4350)
  t525 = extract<55:48>(v4350)
  t526 = extract<47:40>(v4350)
  t527 = extract<39:32>(v4350)
  t528 = extract<31:24>(v4350)
  t529 = extract<23:16>(v4350)
  t530 = extract<15:8>(v4350)
  t531 = (v5094 - v5101)
  t532 = (extract<31:0>(v5120) & extract<31:0>(v5028))
  t533 = extract<63:56>(v5165)
  t534 = extract<55:48>(v5165)
  t535 = extract<47:40>(v5165)
  t536 = extract<39:32>(v5165)
  t537 = extract<31:24>(v5164)
  t538 = extract<23:16>(v5164)
  t539 = extract<15:8>(v5164)
  t540 = extract<63:56>(v5334)
  t541 = extract<55:48>(v5334)
  t542 = extract<47:40>(v5334)
  t543 = extract<39:32>(v5334)
  t544 = extract<63:56>(v5822)
  t545 = extract<55:48>(v5822)
  t546 = extract<47:40>(v5822)
  t547 = extract<39:32>(v5822)
  t548 = extract<31:24>(v5822)
  t549 = extract<23:16>(v5822)
  t550 = extract<15:8>(v5822)
  t551 = extract<63:56>(v6472)
  t552 = extract<55:48>(v6472)
  t553 = extract<47:40>(v6472)
  t554 = extract<39:32>(v6472)
  t555 = extract<31:24>(v6472)
  t556 = extract<23:16>(v6472)
  t557 = extract<15:8>(v6472)
  t558 = extract<63:56>(v6575)
  t559 = extract<55:48>(v6575)
  t560 = extract<47:40>(v6575)
  t561 = extract<39:32>(v6575)
  t562 = extract<31:24>(v6575)
  t563 = extract<23:16>(v6575)
  t564 = extract<15:8>(v6575)
  t565 = extract<63:56>(v6853)
  t566 = extract<55:48>(v6853)
  t567 = extract<47:40>(v6853)
  t568 = extract<39:32>(v6853)
  t569 = extract<31:24>(v6853)
  t570 = extract<23:16>(v6853)
  t571 = extract<15:8>(v6853)
  t572 = extract<31:0>(v6874)
  t573 = (v6878 & extract<31:0>(v6664))
  t574 = (v6881 + v6881)
  t575 = extract<31:0>((v6874 + v6664))
  t576 = (v6898 - v6889)
  t577 = (extract<31:0>(v6916) & extract<31:0>(v6925))
  t578 = extract<31:0>(v6901)
  t579 = (v6940 & 0x1ffffff)
  t580 = (v6898 & 0x1ffffff)
  t581 = (v6905 & 0x1ffffff)
  t582 = extract<31:0>(v6982)
  t583 = (v6989 & 0x1ffffff)
  t584 = (extract<31:0>(v6982) + extract<31:0>(v6971))
  t585 = (v6945 - v6953)
  t586 = (v6961 - v6953)
  t587 = (v7002 + extract<31:0>(v7026))
  t588 = (v7045 - v6932)
  t589 = (v7056 - extract<31:0>(v7043))
  t590 = extract<63:56>(v6980)
  t591 = extract<55:48>(v6980)
  t592 = extract<47:40>(v6980)
  t593 = extract<39:32>(v6980)
  t594 = extract<31:24>(v6980)
  t595 = extract<23:16>(v6980)
  t596 = extract<15:8>(v6980)
  t597 = (extract<31:0>(v7092) & extract<31:0>(v7112))
  t598 = (v7045 & 0x1ffffff)
  t599 = (v7065 & 0x1ffffff)
  t600 = (v6992 - v7127)
  t601 = (extract<31:0>(v6971) + extract<31:0>(v7026))
  t602 = (v7174 & 0x1ffffff)
  t603 = (extract<31:0>(v7197) & extract<31:0>(v7026))
  t604 = (v7199 | extract<31:0>(v7172))
  t605 = (v7135 - v7127)
  t606 = (v6932 + extract<31:0>(v7043))
  t607 = -(v7249)
  t608 = (v7258 & 0x1ffffff)
  t609 = (extract<31:0>(v7281) & extract<31:0>(v7043))
  t610 = (v7283 | extract<31:0>(v7247))
  t611 = (v7291 + v7119)
  t612 = (extract<31:0>(v7150) + extract<31:0>(v7143))
  t613 = (v7308 + v7207)
  t614 = (v7317 - v7299)
  t615 = extract<63:56>(v7351)
  t616 = extract<55:48>(v7351)
  t617 = extract<47:40>(v7351)
  t618 = extract<39:32>(v7351)
  t619 = extract<31:24>(v7351)
  t620 = extract<23:16>(v7351)
  t621 = extract<15:8>(v7351)
  t622 = extract<63:56>(v7495)
  t623 = extract<55:48>(v7495)
  t624 = extract<47:40>(v7495)
  t625 = extract<39:32>(v7495)
  t626 = extract<31:24>(v7495)
  t627 = extract<23:16>(v7495)
  t628 = extract<15:8>(v7495)
  t629 = extract<63:56>(v7562)
  t630 = extract<55:48>(v7562)
  t631 = extract<47:40>(v7562)
  t632 = extract<39:32>(v7562)
  t633 = extract<31:24>(v7562)
  t634 = extract<23:16>(v7562)
  t635 = extract<15:8>(v7562)
  t636 = extract<63:56>(v7584)
  t637 = extract<55:48>(v7584)
  t638 = extract<47:40>(v7584)
  t639 = extract<39:32>(v7584)
  t640 = extract<31:24>(v7584)
  t641 = extract<23:16>(v7584)
  t642 = extract<15:8>(v7584)
  t643 = (0xb58a9aa4 | extract<31:0>(v7605))
  t644 = extract<31:0>((v7609 + v7605))
  t645 = (v7621 - v7613)
  t646 = (v7621 & 0x1ffffff)
  t647 = (v7626 & 0x1ffffff)
  t648 = extract<31:0>((v7664 + v7684))
  t649 = (0x5a | extract<31:0>(v7684))
  t650 = (0x18a9aa4 - v7646)
  t651 = (v7654 - v7646)
  t652 = (v7691 + extract<31:0>(v7717))
  t653 = (v7753 & 0x1ffffff)
  t654 = (v7753 - v7694)
  t655 = (v7772 - extract<31:0>(v7734))
  t656 = (0x1ffffff & v7781)
  t657 = extract<31:0>(v7821)
  t658 = (0x5a - v7764)
  t659 = (extract<31:0>(v7684) + extract<31:0>(v7717))
  t660 = (v7855 & 0x1ffffff)
  t661 = (extract<31:0>(v7878) & extract<31:0>(v7717))
  t662 = (v7880 | extract<31:0>(v7853))
  t663 = (v7790 - v7764)
  t664 = (v7694 + extract<31:0>(v7734))
  t665 = -(v7913)
  t666 = (v7922 & 0x1ffffff)
  t667 = (extract<31:0>(v7945) & extract<31:0>(v7734))
  t668 = (v7947 | extract<31:0>(v7911))
  t669 = (v7955 + v7830)
  t670 = (v7972 + v7888)
  t671 = (v7981 - v7963)
  t672 = extract<63:56>(v8066)
  t673 = extract<55:48>(v8066)
  t674 = extract<47:40>(v8066)
  t675 = extract<39:32>(v8066)
  t676 = extract<31:24>(v8066)
  t677 = extract<23:16>(v8066)
  t678 = extract<15:8>(v8066)
  t679 = extract<63:56>(v8095)
  t680 = extract<55:48>(v8095)
  t681 = extract<47:40>(v8095)
  t682 = extract<39:32>(v8095)
  t683 = extract<31:24>(v8095)
  t684 = extract<23:16>(v8095)
  t685 = extract<15:8>(v8095)
  t686 = extract<63:56>(v8197)
  t687 = extract<55:48>(v8197)
  t688 = extract<47:40>(v8197)
  t689 = extract<39:32>(v8197)
  t690 = extract<31:24>(v8197)
  t691 = extract<23:16>(v8197)
  t692 = extract<15:8>(v8197)
  t693 = extract<63:56>(v8720)
  t694 = extract<55:48>(v8720)
  t695 = extract<47:40>(v8720)
  t696 = extract<39:32>(v8720)
  t697 = extract<31:24>(v8720)
  t698 = extract<23:16>(v8720)
  t699 = extract<15:8>(v8720)
  t700 = extract<63:56>(v8957)
  t701 = extract<55:48>(v8957)
  t702 = extract<47:40>(v8957)
  t703 = extract<39:32>(v8957)
  t704 = extract<31:24>(v8957)
  t705 = extract<23:16>(v8957)
  t706 = extract<15:8>(v8957)
  t707 = extract<63:56>(v8970)
  t708 = extract<55:48>(v8970)
  t709 = extract<47:40>(v8970)
  t710 = extract<39:32>(v8970)
  t711 = extract<31:24>(v8970)
  t712 = extract<23:16>(v8970)
  t713 = extract<15:8>(v8970)
  t714 = extract<63:56>(v8983)
  t715 = extract<55:48>(v8983)
  t716 = extract<47:40>(v8983)
  t717 = extract<39:32>(v8983)
  t718 = extract<31:24>(v8983)
  t719 = extract<23:16>(v8983)
  t720 = extract<15:8>(v8983)
  t721 = extract<63:56>(v8996)
  t722 = extract<55:48>(v8996)
  t723 = extract<47:40>(v8996)
  t724 = extract<39:32>(v8996)
  t725 = extract<31:24>(v8996)
  t726 = extract<23:16>(v8996)
  t727 = extract<15:8>(v8996)
  t728 = extract<63:56>(v9009)
  t729 = extract<55:48>(v9009)
  t730 = extract<47:40>(v9009)
  t731 = extract<39:32>(v9009)
  t732 = extract<31:24>(v9009)
  t733 = extract<23:16>(v9009)
  t734 = extract<15:8>(v9009)
  t735 = extract<63:56>(v9022)
  t736 = extract<55:48>(v9022)
  t737 = extract<47:40>(v9022)
  t738 = extract<39:32>(v9022)
  t739 = extract<31:24>(v9022)
  t740 = extract<23:16>(v9022)
  t741 = extract<15:8>(v9022)
  t742 = extract<63:56>(v9048)
  t743 = extract<55:48>(v9048)
  t744 = extract<47:40>(v9048)
  t745 = extract<39:32>(v9048)
  t746 = extract<31:24>(v9048)
  t747 = extract<23:16>(v9048)
  t748 = extract<15:8>(v9048)
  t749 = extract<63:56>(v8587)
  t750 = extract<55:48>(v8587)
  t751 = extract<47:40>(v8587)
  t752 = extract<39:32>(v8587)
  t753 = extract<31:24>(v8587)
  t754 = extract<23:16>(v8587)
  t755 = extract<15:8>(v8587)
  t756 = extract<63:56>(v8696)
  t757 = extract<55:48>(v8696)
  t758 = extract<47:40>(v8696)
  t759 = extract<39:32>(v8696)
  t760 = extract<31:24>(v8696)
  t761 = extract<23:16>(v8696)
  t762 = extract<15:8>(v8696)
  t763 = extract<63:56>(v9083)
  t764 = extract<55:48>(v9083)
  t765 = extract<47:40>(v9083)
  t766 = extract<39:32>(v9083)
  t767 = extract<31:24>(v9083)
  t768 = extract<23:16>(v9083)
  t769 = extract<15:8>(v9083)
  t770 = extract<63:56>(v8785)
  t771 = extract<55:48>(v8785)
  t772 = extract<47:40>(v8785)
  t773 = extract<39:32>(v8785)
  t774 = extract<31:24>(v8785)
  t775 = extract<23:16>(v8785)
  t776 = extract<15:8>(v8785)
  t777 = extract<63:56>(v9289)
  t778 = extract<55:48>(v9289)
  t779 = extract<47:40>(v9289)
  t780 = extract<39:32>(v9289)
  t781 = extract<31:24>(v9289)
  t782 = extract<23:16>(v9289)
  t783 = extract<15:8>(v9289)
  t784 = extract<63:56>(v9673)
  t785 = extract<55:48>(v9673)
  t786 = extract<47:40>(v9673)
  t787 = extract<39:32>(v9673)
  t788 = extract<31:24>(v9673)
  t789 = extract<23:16>(v9673)
  t790 = extract<15:8>(v9673)
  t791 = extract<63:56>(v9703)
  t792 = extract<55:48>(v9703)
  t793 = extract<47:40>(v9703)
  t794 = extract<39:32>(v9703)
  t795 = extract<31:24>(v9703)
  t796 = extract<23:16>(v9703)
  t797 = extract<15:8>(v9703)
  t798 = extract<7:0>(v9844)
  t799 = (0x2 * extract<7:0>(v9844))
  t800 = (0x3 * extract<7:0>(v9844))
  t801 = (0x4 * extract<7:0>(v9844))
  t802 = (0x5 * extract<7:0>(v9844))
  t803 = (0x6 * extract<7:0>(v9844))
  t804 = (0x7 * extract<7:0>(v9844))
  t805 = (0x8 * extract<7:0>(v9844))
  t806 = (0x9 * extract<7:0>(v9844))
  t807 = (0xa * extract<7:0>(v9844))
  t808 = (0xb * extract<7:0>(v9844))
  t809 = (0xc * extract<7:0>(v9844))
  t810 = (0xd * extract<7:0>(v9844))
  t811 = (0xe * extract<7:0>(v9844))
  t812 = (0xf * extract<7:0>(v9844))
  t813 = (0x10 * extract<7:0>(v9844))
  t814 = (0x11 * extract<7:0>(v9844))
  t815 = (0x12 * extract<7:0>(v9844))
  t816 = (0x13 * extract<7:0>(v9844))
  t817 = (0x14 * extract<7:0>(v9844))
  t818 = (0x15 * extract<7:0>(v9844))
  t819 = (0x16 * extract<7:0>(v9844))
  t820 = (0x17 * extract<7:0>(v9844))
  t821 = (0x18 * extract<7:0>(v9844))
  t822 = (0x19 * extract<7:0>(v9844))
  t823 = (0x1a * extract<7:0>(v9844))
  t824 = (0x1b * extract<7:0>(v9844))
  t825 = (0x1c * extract<7:0>(v9844))
  t826 = (0x1d * extract<7:0>(v9844))
  t827 = (0x1e * extract<7:0>(v9844))
  t828 = (0x1f * extract<7:0>(v9844))
  t829 = (0x20 * extract<7:0>(v9844))
  t830 = (0x21 * extract<7:0>(v9844))
  t831 = (0x22 * extract<7:0>(v9844))
  t832 = (0x23 * extract<7:0>(v9844))
  t833 = (0x24 * extract<7:0>(v9844))
  t834 = (0x25 * extract<7:0>(v9844))
  t835 = (0x26 * extract<7:0>(v9844))
  t836 = (0x27 * extract<7:0>(v9844))
  t837 = (0x28 * extract<7:0>(v9844))
  t838 = (0x29 * extract<7:0>(v9844))
  t839 = (0x2a * extract<7:0>(v9844))
  t840 = (0x2b * extract<7:0>(v9844))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f864c7: mov rax, qword ptr [r12]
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

    // 0x140746ffb: imul rbx, r9
    rbx = v4330;

    // 0x140746fff: add r8, rbx
    r8 = t40;

    // 0x14074703d: mov r14, qword ptr [rbp - 0x38]
    r14 = v3523;

    // 0x14074705e: lea rcx, [rsi + r15]
    rcx = v4390;

    // 0x140747078: imul rbx, r11
    rbx = v4448;

    // 0x14074708c: imul r12, r9
    r12 = v4487;

    // 0x1407470b8: add rsi, r15
    rsi = v4561;

    // 0x1407470c5: add rsi, r10
    rsi = v4585;

    // 0x1407470f9: imul rdx, r11
    rdx = v4644;

    // 0x14074710a: mov r12, rdi
    r12 = v4286;

    // 0x140747137: imul rsi, r9
    rsi = v4685;

    // 0x14074713b: mov rdi, r9
    rdi = v4296;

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
    rdx = t41;

    // 0x14074719d: imul rdx, rbx
    rdx = t42;

    // 0x1407471a1: mov rcx, rdx
    rcx = v4828;

    // 0x1407471a4: shr rcx, 0x3c
    rcx = t43;

    // 0x1407471a8: mov rax, rdx
    rax = v4828;

    // 0x1407471ab: shr rax, 0x20
    rax = t44;

    // 0x1407471af: shr rax, cl
    rax = t45;

    // 0x1407471b2: xor rax, rdx
    rax = t46;

    // 0x1407471bf: mov r8, rsi
    r8 = v4817;

    // 0x1407471c2: mov r10, rsi
    r10 = v4817;

    // 0x1407471c5: xor r8, rdx
    r8 = t47;

    // 0x1407471c8: imul r8, rdx
    r8 = t48;

    // 0x1407471cc: mov rcx, r8
    rcx = v4877;

    // 0x1407471cf: shr rcx, 0x3c
    rcx = t49;

    // 0x1407471d3: mov rsi, r8
    rsi = v4877;

    // 0x1407471d6: shr rsi, 0x20
    rsi = t50;

    // 0x1407471da: shr rsi, cl
    rsi = t51;

    // 0x1407471dd: imul rax, rbx
    rax = t52;

    // 0x1407471e1: xor rsi, r8
    rsi = t53;

    // 0x1407471e4: imul rsi, rdx
    rsi = t54;

    // 0x1407471e8: xor rax, rsi
    rax = t55;

    // 0x1407471f5: mov r8, r10
    r8 = v4868;

    // 0x1407471f8: xor r8, rdx
    r8 = t56;

    // 0x1407471fb: imul r8, rdx
    r8 = t57;

    // 0x1407471ff: mov rcx, r8
    rcx = v4939;

    // 0x140747202: shr rcx, 0x3c
    rcx = t58;

    // 0x140747206: mov rbx, r8
    rbx = v4939;

    // 0x140747209: shr rbx, 0x20
    rbx = t59;

    // 0x14074720d: shr rbx, cl
    rbx = t60;

    // 0x14074721a: xor rcx, rax
    rcx = t61;

    // 0x14074721d: xor rbx, r8
    rbx = t62;

    // 0x140747220: imul rbx, rdx
    rbx = t63;

    // 0x140747224: xor rbx, rsi
    rbx = t64;

    // 0x140747231: xor rdx, rbx
    rdx = t65;

    // 0x140747243: or rdx, rcx
    rdx = t66;

    // 0x140747246: sete bl
    rbx = t67;

    // 0x140747253: mov r8, r10
    r8 = v4868;

    // 0x140747256: xor r8, rdx
    r8 = t68;

    // 0x140747259: imul r8, rdx
    r8 = t69;

    // 0x14074725d: mov rcx, r8
    rcx = v5041;

    // 0x140747260: shr rcx, 0x3c
    rcx = t70;

    // 0x140747264: mov r15, r8
    r15 = v5041;

    // 0x140747267: shr r15, 0x20
    r15 = t71;

    // 0x14074726b: shr r15, cl
    r15 = t72;

    // 0x14074726e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3592;

    // 0x140747272: mov r9, qword ptr [rbp - 0x28]
    r9 = v3626;

    // 0x14074727e: xor r15, r8
    r15 = t73;

    // 0x140747281: imul r15, rdx
    r15 = t74;

    // 0x140747285: xor r15, rsi
    r15 = t75;

    // 0x140747297: sete dl
    rdx = t76;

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
    r10 = t77;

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
    rax = t78;

    // 0x140747378: sub r8, rax
    r8 = t79;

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
    r8 = t80;

    // 0x14074740c: sub rbx, r8
    rbx = t81;

    // 0x140747419: add r13, rbx
    r13 = t82;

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
    r9 = t83;

    // 0x1407474e4: imul r9, rax
    r9 = v5801;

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
    rcx = t84;

    // 0x140747588: sub rcx, rax
    rcx = t85;

    // 0x140747595: add rdi, rcx
    rdi = t86;

    // 0x1407475a2: mov r15, qword ptr [rbp - 0x40]
    r15 = v3059;

    // 0x1407475a6: mov r8, r15
    r8 = v6048;

    // 0x1407475a9: xor r8, rsi
    r8 = t87;

    // 0x1407475ac: imul r8, rsi
    r8 = t88;

    // 0x1407475b0: mov rcx, r8
    rcx = v6059;

    // 0x1407475b3: shr rcx, 0x3c
    rcx = t89;

    // 0x1407475b7: mov r9, r8
    r9 = v6059;

    // 0x1407475ba: shr r9, 0x20
    r9 = t90;

    // 0x1407475be: shr r9, cl
    r9 = t91;

    // 0x1407475cb: mov rbx, r15
    rbx = v6048;

    // 0x1407475ce: mov rax, r15
    rax = v6048;

    // 0x1407475d1: xor rbx, r10
    rbx = t92;

    // 0x1407475d4: imul rbx, r10
    rbx = t93;

    // 0x1407475d8: mov rcx, rbx
    rcx = v6101;

    // 0x1407475db: shr rcx, 0x3c
    rcx = t94;

    // 0x1407475df: mov r15, rbx
    r15 = v6101;

    // 0x1407475e2: shr r15, 0x20
    r15 = t95;

    // 0x1407475e6: shr r15, cl
    r15 = t96;

    // 0x1407475e9: xor r9, r8
    r9 = t97;

    // 0x1407475ec: imul r9, rsi
    r9 = t98;

    // 0x1407475f0: xor r15, rbx
    r15 = t99;

    // 0x1407475f3: imul r15, r10
    r15 = t100;

    // 0x1407475f7: xor r15, r9
    r15 = t101;

    // 0x140747604: xor rsi, r15
    rsi = t102;

    // 0x140747611: mov r10, rax
    r10 = v6092;

    // 0x140747614: xor r10, r8
    r10 = t103;

    // 0x140747617: imul r10, r8
    r10 = t104;

    // 0x14074761b: mov rcx, r10
    rcx = v6179;

    // 0x14074761e: shr rcx, 0x3c
    rcx = t105;

    // 0x140747622: mov rbx, r10
    rbx = v6179;

    // 0x140747625: shr rbx, 0x20
    rbx = t106;

    // 0x140747629: shr rbx, cl
    rbx = t107;

    // 0x14074762c: xor rbx, r10
    rbx = t108;

    // 0x14074762f: imul rbx, r8
    rbx = t109;

    // 0x140747633: xor rbx, r9
    rbx = t110;

    // 0x140747640: xor r8, rbx
    r8 = t111;

    // 0x14074764d: mov rbx, rax
    rbx = v6092;

    // 0x140747650: mov r12, rax
    r12 = v6092;

    // 0x140747653: xor rbx, r10
    rbx = t112;

    // 0x140747656: imul rbx, r10
    rbx = t113;

    // 0x14074765a: mov rcx, rbx
    rcx = v6248;

    // 0x14074765d: shr rcx, 0x3c
    rcx = t114;

    // 0x140747661: mov r15, rbx
    r15 = v6248;

    // 0x140747664: shr r15, 0x20
    r15 = t115;

    // 0x140747668: shr r15, cl
    r15 = t116;

    // 0x14074766b: or r8, rsi
    r8 = t117;

    // 0x14074766e: xor r15, rbx
    r15 = t118;

    // 0x140747671: imul r15, r10
    r15 = t119;

    // 0x140747675: xor r15, r9
    r15 = t120;

    // 0x140747682: xor rcx, r15
    rcx = t121;

    // 0x140747689: mov r15, qword ptr [rbp - 0x68]
    r15 = v4516;

    // 0x140747692: mov r14, rdx
    r14 = v5790;

    // 0x140747695: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5822;

    // 0x140747699: lea rsi, [rdx + rdi]
    rsi = v6328;

    // 0x14074769d: add rsi, r13
    rsi = t122;

    // 0x1407476aa: sub r10, rsi
    r10 = t123;

    // 0x1407476b8: or rcx, r8
    rcx = t124;

    // 0x1407476bb: mov rax, qword ptr [rbp - 0x78]
    rax = v4038;

    // 0x1407476bf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4057;

    // 0x1407476d7: mov rax, qword ptr [rbp - 0x50]
    rax = v3969;

    // 0x1407476eb: sete cl
    rcx = t125;

    // 0x1407476f1: mov r15, rcx
    r15 = v6412;

    // 0x1407476fe: mov rax, r12
    rax = v6239;

    // 0x140747701: xor rax, r8
    rax = t126;

    // 0x140747704: imul rax, r8
    rax = t127;

    // 0x140747708: mov rcx, rax
    rcx = v6432;

    // 0x14074770b: shr rcx, 0x3c
    rcx = t128;

    // 0x14074770f: mov r11, rax
    r11 = v6432;

    // 0x140747712: shr r11, 0x20
    r11 = t129;

    // 0x140747716: shr r11, cl
    r11 = t130;

    // 0x140747719: xor r11, rax
    r11 = t131;

    // 0x14074771c: imul r11, r8
    r11 = t132;

    // 0x140747720: xor r11, r9
    r11 = t133;

    // 0x140747727: sub r11, r13
    r11 = t134;

    // 0x14074772a: sub r11, rdx
    r11 = t135;

    // 0x14074772d: sub r11, rdi
    r11 = v6498;

    // 0x140747730: sub r11, r10
    r11 = v6506;

    // 0x14074773d: add rax, r11
    rax = t136;

    // 0x140747740: add rsi, qword ptr [rbp - 0x110]
    rsi = t137;

    // 0x140747747: add rsi, r10
    rsi = v6532;

    // 0x140747754: add rcx, rsi
    rcx = t138;

    // 0x14074775b: mov rsi, r15
    rsi = v6419;

    // 0x140747762: add rcx, rax
    rcx = v6550;

    // 0x140747775: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x140747779: sub rdx, rbx
    rdx = t139;

    // 0x14074777c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5334;

    // 0x140747780: imul rcx, rdx
    rcx = t140;

    // 0x1407477a2: mov r15, qword ptr [rbp - 0x88]
    r15 = v3152;

    // 0x1407477a9: xor rdi, r15
    rdi = t141;

    // 0x1407477ac: add rbx, rcx
    rbx = t142;

    // 0x1407477af: sub rdi, rbx
    rdi = t143;

    // 0x1407477b2: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6681;

    // 0x1407477b7: add rcx, rdi
    rcx = t144;

    // 0x1407477ba: sub rdx, rcx
    rdx = t145;

    // 0x1407477de: xor rcx, r15
    rcx = t146;

    // 0x1407477e1: sub rcx, rbx
    rcx = t147;

    // 0x1407477e4: sub rcx, rdi
    rcx = t148;

    // 0x1407477e7: add rdi, rbx
    rdi = t149;

    // 0x1407477ea: mov rax, rdx
    rax = v6701;

    // 0x1407477f2: sub rcx, rax
    rcx = v6754;

    // 0x1407477f5: sub rdx, rax
    rdx = v6701;

    // 0x1407477f8: add rdi, rax
    rdi = v6762;

    // 0x1407477fb: imul rcx, qword ptr [rbp - 8]
    rcx = v6776;

    // 0x140747800: sub rdx, rcx
    rdx = t150;

    // 0x140747803: add rdi, rcx
    rdi = t151;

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
    rcx = t152;

    // 0x140747838: mov eax, ecx
    rax = t153;

    // 0x14074783a: and eax, r15d
    rax = t154;

    // 0x14074783d: add eax, eax
    rax = t155;

    // 0x14074783f: lea ebx, [rcx + r15]
    rbx = t156;

    // 0x140747843: mov r8, rcx
    r8 = v6874;

    // 0x140747846: mov r11d, ebx
    r11 = t156;

    // 0x140747849: sub ebx, eax
    rbx = t157;

    // 0x14074784b: mov rsi, r15
    rsi = v6664;

    // 0x14074784e: shr rsi, 0x18
    rsi = t158;

    // 0x140747852: mov rdx, rcx
    rdx = v6874;

    // 0x140747855: shr rdx, 0x18
    rdx = t159;

    // 0x140747859: and esi, edx
    rsi = t160;

    // 0x14074785b: mov edx, r8d
    rdx = t161;

    // 0x140747863: and edx, edi
    rdx = t162;

    // 0x140747865: and r11d, edi
    r11 = t163;

    // 0x140747868: and ebx, edi
    rbx = t164;

    // 0x14074786a: mov rcx, r15
    rcx = v6664;

    // 0x14074786d: shr rcx, 0x19
    rcx = t165;

    // 0x140747871: mov r9, r8
    r9 = v6901;

    // 0x140747874: mov r10, r8
    r10 = v6901;

    // 0x140747877: shr r9, 0x19
    r9 = t166;

    // 0x14074787b: mov r8d, r9d
    r8 = t167;

    // 0x14074787e: and r8d, edi
    r8 = t168;

    // 0x140747886: add r9d, ecx
    r9 = t169;

    // 0x14074788e: seta dil
    rdi = t170;

    // 0x140747898: seta r14b
    r14 = t171;

    // 0x14074789c: add r9d, edi
    r9 = t172;

    // 0x14074789f: mov edx, r9d
    rdx = t172;

    // 0x1407478a2: sub r9d, esi
    r9 = t173;

    // 0x1407478a5: sub r9d, r14d
    r9 = t174;

    // 0x1407478a8: mov r12d, r9d
    r12 = t174;

    // 0x1407478ab: shl r9, 0x19
    r9 = t175;

    // 0x1407478af: or rbx, r9
    rbx = t176;

    // 0x1407478b2: mov r9, r15
    r9 = v6664;

    // 0x1407478b5: shr r15, 0x31
    r15 = t177;

    // 0x1407478b9: mov r11, r10
    r11 = v6980;

    // 0x1407478c3: shr r10, 0x31
    r10 = t178;

    // 0x1407478c7: and r15d, r10d
    r15 = t179;

    // 0x1407478ca: and edx, eax
    rdx = t180;

    // 0x1407478cc: and r12d, eax
    r12 = t181;

    // 0x1407478cf: shr r9, 0x32
    r9 = t182;

    // 0x1407478d3: shr r11, 0x32
    r11 = t183;

    // 0x1407478dd: seta r10b
    r10 = t184;

    // 0x1407478e1: add ecx, edi
    rcx = t185;

    // 0x1407478ec: sete r8b
    r8 = t186;

    // 0x1407478f0: and r8d, edi
    r8 = t187;

    // 0x1407478f3: or r8d, r10d
    r8 = t188;

    // 0x140747905: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4350;

    // 0x140747914: seta al
    rax = t189;

    // 0x140747917: add esi, r14d
    rsi = t190;

    // 0x14074791a: neg esi
    rsi = t191;

    // 0x140747924: sete cl
    rcx = t192;

    // 0x140747927: and ecx, r14d
    rcx = t193;

    // 0x14074792a: or ecx, eax
    rcx = t194;

    // 0x14074792c: add ecx, r15d
    rcx = t195;

    // 0x14074792f: add r11d, r9d
    r11 = t196;

    // 0x140747932: add r11d, r8d
    r11 = t197;

    // 0x140747935: sub r11d, ecx
    r11 = t198;

    // 0x140747938: shl r11, 0x32
    r11 = t199;

    // 0x140747946: and rbx, rax
    rbx = t200;

    // 0x140747949: or rbx, r11
    rbx = t201;

    // 0x140747964: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2818;

    // 0x14074796b: sub rdx, rbx
    rdx = t202;

    // 0x14074796e: mov rcx, rdx
    rcx = v7377;

    // 0x140747971: mov rsi, rdx
    rsi = v7377;

    // 0x140747974: imul rcx, qword ptr [rbp - 0x30]
    rcx = t203;

    // 0x140747979: sub rax, rbx
    rax = t204;

    // 0x140747980: sub rax, rcx
    rax = t205;

    // 0x14074798d: add rdx, rax
    rdx = t206;

    // 0x140747990: mov rdi, rsi
    rdi = v7387;

    // 0x140747993: sub rdi, rcx
    rdi = t207;

    // 0x140747996: lea rax, [rcx + rbx]
    rax = t208;

    // 0x14074799a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5358;

    // 0x14074799e: imul rdx, rsi
    rdx = v7422;

    // 0x1407479a2: add rax, rdx
    rax = t209;

    // 0x1407479a5: sub rdi, rdx
    rdi = t210;

    // 0x1407479a8: mov r12, qword ptr [rbp - 0x28]
    r12 = v6350;

    // 0x1407479ac: or r12, qword ptr [rbp - 8]
    r12 = v5809;

    // 0x1407479b0: mov rcx, r12
    rcx = v7466;

    // 0x1407479b3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5529;

    // 0x1407479b7: or rcx, rdx
    rcx = v7473;

    // 0x1407479ba: or rcx, r13
    rcx = v7477;

    // 0x1407479bd: imul rdi, rcx
    rdi = v7456;

    // 0x1407479c1: add rdi, rax
    rdi = t211;

    // 0x1407479cb: mov rax, qword ptr [rbp - 0xa8]
    rax = v3427;

    // 0x1407479e0: or r12, rsi
    r12 = v7466;

    // 0x1407479e3: or r12, rdx
    r12 = v7532;

    // 0x1407479e6: or r12, r13
    r12 = v7539;

    // 0x1407479e9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5165;

    // 0x1407479ed: or rcx, r12
    rcx = t212;

    // 0x1407479f0: or rcx, qword ptr [rbp - 0x38]
    rcx = v7555;

    // 0x1407479f8: imul rax, rcx
    rax = t213;

    // 0x1407479fc: add rax, qword ptr [rbp - 0x160]
    rax = t214;

    // 0x140747a14: imul rcx, qword ptr [rbp - 0x40]
    rcx = t215;

    // 0x140747a19: mov r15, qword ptr [rbp - 0x120]
    r15 = v6395;

    // 0x140747a23: or edx, ecx
    rdx = t216;

    // 0x140747a25: lea r10d, [r15 + rcx]
    r10 = t217;

    // 0x140747a29: mov r11d, r10d
    r11 = t217;

    // 0x140747a2c: sub r10d, edx
    r10 = t218;

    // 0x140747a39: and r11d, eax
    r11 = t219;

    // 0x140747a3c: and r10d, eax
    r10 = t220;

    // 0x140747a3f: mov rsi, r15
    rsi = v7609;

    // 0x140747a52: mov r9, rcx
    r9 = v7605;

    // 0x140747a55: shr r9, 0x19
    r9 = t221;

    // 0x140747a59: lea edi, [rsi + r9]
    rdi = t222;

    // 0x140747a5d: or esi, r9d
    rsi = t223;

    // 0x140747a65: seta bl
    rbx = t224;

    // 0x140747a6d: seta dl
    rdx = t225;

    // 0x140747a7a: mov rax, qword ptr [rbp - 0x150]
    rax = v4597;

    // 0x140747a81: mov r13, qword ptr [rbp - 0x140]
    r13 = v4725;

    // 0x140747a8c: add edi, ebx
    rdi = t226;

    // 0x140747a8e: mov r13d, edi
    r13 = t226;

    // 0x140747a91: and r13d, r14d
    r13 = t227;

    // 0x140747a94: sub edi, esi
    rdi = t228;

    // 0x140747a96: sub edi, edx
    rdi = t229;

    // 0x140747a98: and r14d, edi
    r14 = t230;

    // 0x140747a9b: shl rdi, 0x19
    rdi = t231;

    // 0x140747a9f: or r10, rdi
    r10 = t232;

    // 0x140747aa6: mov r11, rcx
    r11 = v7605;

    // 0x140747aa9: shr r11, 0x32
    r11 = t233;

    // 0x140747ab0: or edi, r11d
    rdi = t234;

    // 0x140747ab8: seta al
    rax = t235;

    // 0x140747abb: add r9d, ebx
    r9 = t236;

    // 0x140747ac8: sete r8b
    r8 = t237;

    // 0x140747acc: and r8d, ebx
    r8 = t238;

    // 0x140747acf: or r8d, eax
    r8 = t239;

    // 0x140747ad7: seta al
    rax = t240;

    // 0x140747ada: add esi, edx
    rsi = t241;

    // 0x140747adc: neg esi
    rsi = t242;

    // 0x140747ae6: sete bl
    rbx = t243;

    // 0x140747ae9: and ebx, edx
    rbx = t244;

    // 0x140747aeb: or ebx, eax
    rbx = t245;

    // 0x140747aed: add ebx, edi
    rbx = t246;

    // 0x140747aef: add r15d, r11d
    r15 = t247;

    // 0x140747af2: add r15d, r8d
    r15 = t248;

    // 0x140747af5: sub r15d, ebx
    r15 = t249;

    // 0x140747b02: and r10, rax
    r10 = t250;

    // 0x140747b05: shl r15, 0x32
    r15 = t251;

    // 0x140747b09: or r10, r15
    r10 = t252;

    // 0x140747b0c: sub rcx, r10
    rcx = t253;

    // 0x140747b0f: mov r14, qword ptr [rbp - 0x30]
    r14 = v5334;

    // 0x140747b13: imul rcx, r14
    rcx = t254;

    // 0x140747b17: mov rax, qword ptr [rbp - 0x40]
    rax = v3059;

    // 0x140747b1b: sub rax, r10
    rax = t255;

    // 0x140747b1e: sub rax, rcx
    rax = t256;

    // 0x140747b21: add rcx, r10
    rcx = t257;

    // 0x140747b24: imul rax, r12
    rax = v8046;

    // 0x140747b28: add rax, rcx
    rax = t258;

    // 0x140747b39: imul rax, qword ptr [rbp - 0xe0]
    rax = t259;

    // 0x140747b41: imul rax, r12
    rax = v8087;

    // 0x140747b45: add rax, qword ptr [rbp - 0x178]
    rax = t260;

    // 0x140747b50: mov rax, qword ptr [rbp - 0xa0]
    rax = v4423;

    // 0x140747b57: imul rax, r12
    rax = v8114;

    // 0x140747b66: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3087;

    // 0x140747b6d: sub rsi, r10
    rsi = t261;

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
    rcx = t262;

    // 0x140747ba4: add rcx, r10
    rcx = t263;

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
    rax = t264;

    // 0x140747c27: add rax, rdx
    rax = t265;

    // 0x140747c2a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6636;

    // 0x140747c2e: sub rdx, rax
    rdx = t266;

    // 0x140747c3b: add rcx, rdx
    rcx = t267;

    // 0x140747c3e: mov r8, qword ptr [rbp - 0x18]
    r8 = v5358;

    // 0x140747c42: imul rcx, r8
    rcx = v8353;

    // 0x140747c46: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3100;

    // 0x140747c4d: mov rdx, rsi
    rdx = v8367;

    // 0x140747c50: sub rdx, rax
    rdx = t268;

    // 0x140747c53: sub rdx, rcx
    rdx = t269;

    // 0x140747c60: add rdx, r11
    rdx = t270;

    // 0x140747c63: mov r9, rdx
    r9 = v8389;

    // 0x140747c66: mov r13, qword ptr [rbp - 0x10]
    r13 = v5529;

    // 0x140747c6e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6711;

    // 0x140747c75: sub rdi, rax
    rdi = t271;

    // 0x140747c78: sub rdi, rcx
    rdi = t272;

    // 0x140747c7b: sub rdi, r9
    rdi = v8415;

    // 0x140747c88: add rbx, rdi
    rbx = t273;

    // 0x140747c8f: mov r10, qword ptr [rbp - 8]
    r10 = v5809;

    // 0x140747c93: imul rbx, r10
    rbx = v8433;

    // 0x140747c97: sub rdx, r9
    rdx = v8389;

    // 0x140747c9a: sub rdx, rbx
    rdx = t274;

    // 0x140747ca5: sub rsi, rax
    rsi = t268;

    // 0x140747ca8: sub rsi, rcx
    rsi = t275;

    // 0x140747cab: sub rsi, r9
    rsi = v8479;

    // 0x140747cae: sub rsi, rbx
    rsi = t276;

    // 0x140747cb1: sub rsi, rdx
    rsi = v8495;

    // 0x140747cb4: add rsi, r11
    rsi = t277;

    // 0x140747cb7: mov rdi, rsi
    rdi = v8511;

    // 0x140747cba: add rcx, rax
    rcx = t278;

    // 0x140747cbd: add rcx, r9
    rcx = v8521;

    // 0x140747cc0: add rcx, rbx
    rcx = t279;

    // 0x140747cc3: add rcx, rdx
    rcx = v8537;

    // 0x140747cd0: add rsi, rcx
    rsi = t280;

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
    rdi = t281;

    // 0x140747cfc: mov r9, qword ptr [rbp - 0x108]
    r9 = v3113;

    // 0x140747d03: mov rax, qword ptr [rbp - 0x170]
    rax = v3849;

    // 0x140747d0a: sub r9, rax
    r9 = t282;

    // 0x140747d0d: imul rdi, r9
    rdi = t283;

    // 0x140747d14: sub rdx, rdi
    rdx = t284;

    // 0x140747d21: add r8, rdx
    r8 = t285;

    // 0x140747d24: lea rdx, [rdi + rax]
    rdx = t286;

    // 0x140747d28: sub r9, rdi
    r9 = t287;

    // 0x140747d2b: imul r8, r10
    r8 = v8654;

    // 0x140747d2f: add rdx, r8
    rdx = t288;

    // 0x140747d32: sub r9, r8
    r9 = t289;

    // 0x140747d3a: add r9, rdx
    r9 = v8676;

    // 0x140747d3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3126;

    // 0x140747d44: mov rax, qword ptr [rbp - 0x138]
    rax = v6378;

    // 0x140747d4b: sub rcx, rax
    rcx = t290;

    // 0x140747d4e: imul rcx, qword ptr [rbp - 0x20]
    rcx = t291;

    // 0x140747d53: add rcx, rax
    rcx = t292;

    // 0x140747d5d: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6980;

    // 0x140747d64: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7351;

    // 0x140747d68: sub rdi, rcx
    rdi = t293;

    // 0x140747d6b: imul rdi, r14
    rdi = t294;

    // 0x140747d6f: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3139;

    // 0x140747d76: sub r13, rcx
    r13 = t295;

    // 0x140747d79: sub r13, rdi
    r13 = t296;

    // 0x140747d7c: imul r13, r12
    r13 = v8765;

    // 0x140747d80: add r13, rdi
    r13 = t297;

    // 0x140747d83: add r13, rcx
    r13 = t298;

    // 0x140747d86: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3165;

    // 0x140747d8d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7234;

    // 0x140747d94: sub r12, rcx
    r12 = t299;

    // 0x140747d97: mov rdi, r14
    rdi = v8030;

    // 0x140747d9a: imul rdi, r12
    rdi = t300;

    // 0x140747d9e: mov r11, qword ptr [rbp - 0x100]
    r11 = v3046;

    // 0x140747db6: mov r10, rcx
    r10 = v8795;

    // 0x140747dbd: mov r14, r11
    r14 = v8811;

    // 0x140747deb: lea r8, [rdi + rcx]
    r8 = t301;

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
    rdx = t302;

    // 0x140747ea8: add rdx, rax
    rdx = v9165;

    // 0x140747eab: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5358;

    // 0x140747eaf: imul rdx, rbx
    rdx = v9173;

    // 0x140747eb3: add rdi, rdx
    rdi = t303;

    // 0x140747eb6: mov r9, r12
    r9 = v8797;

    // 0x140747eb9: sub r9, rdi
    r9 = t304;

    // 0x140747ebc: mov rax, r9
    rax = v9197;

    // 0x140747ebf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5529;

    // 0x140747ec7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3113;

    // 0x140747ece: sub rsi, r8
    rsi = t305;

    // 0x140747ed1: sub rsi, rax
    rsi = v9215;

    // 0x140747ed4: sub rsi, rdx
    rsi = t306;

    // 0x140747ed7: mov r14, qword ptr [rbp - 8]
    r14 = v5809;

    // 0x140747edb: imul rsi, r14
    rsi = v9231;

    // 0x140747edf: sub r9, rax
    r9 = v9197;

    // 0x140747ee2: sub r9, rsi
    r9 = t307;

    // 0x140747eea: add rdx, r8
    rdx = t308;

    // 0x140747eed: add rdx, rax
    rdx = v9265;

    // 0x140747ef0: add rdx, rsi
    rdx = t309;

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
    rsi = t310;

    // 0x140747f42: sub rsi, rdx
    rsi = v9360;

    // 0x140747f45: mov rdi, rsi
    rdi = v9368;

    // 0x140747f52: add rsi, rdi
    rsi = t311;

    // 0x140747f61: add rax, rdx
    rax = v9392;

    // 0x140747f71: add rdx, rsi
    rdx = v9410;

    // 0x140747f8c: mov r9, qword ptr [rbp - 0x30]
    r9 = v5334;

    // 0x140747f90: imul r10, r9
    r10 = t312;

    // 0x140747f9e: add rax, r10
    rax = t313;

    // 0x140747fa1: imul rax, rbx
    rax = v9455;

    // 0x140747fa5: sub r10, rax
    r10 = t314;

    // 0x140747fb2: add rdx, r10
    rdx = t315;

    // 0x140747fb9: sub r10, rdx
    r10 = v9467;

    // 0x140747fc6: add rsi, r10
    rsi = t316;

    // 0x140747fc9: imul rsi, r14
    rsi = v9499;

    // 0x140747fcd: sub r10, rsi
    r10 = t317;

    // 0x140747fda: add rdi, r10
    rdi = t318;

    // 0x140747feb: imul r9, r8
    r9 = t319;

    // 0x140747fef: sub r10, rdi
    r10 = v9511;

    // 0x140747ff2: add r10, r8
    r10 = t320;

    // 0x140747ffa: add r9, qword ptr [rbp - 0xb8]
    r9 = t321;

    // 0x140748001: add r9, rax
    r9 = t322;

    // 0x140748004: add r9, rdx
    r9 = v9567;

    // 0x140748007: add r9, rsi
    r9 = t323;

    // 0x14074800a: add r9, rdi
    r9 = v9583;

    // 0x14074800d: add r9, r10
    r9 = v9591;

    // 0x14074801a: add rax, r9
    rax = t324;

    // 0x14074801d: add rax, r11
    rax = t325;

    // 0x140748020: mov r12, r15
    r12 = v9109;

    // 0x14074802a: pop rbp
    rbp = v2057;

    // 0x140409b04: mov rsp, r12
    rsp = v9625;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8970;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8983;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8996;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9009;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9022;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9048;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8587;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8696;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9083;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8785;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9289;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v9653;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v9653;

    // 0x140016112: imul r9, r8
    r9 = t326;

    // 0x140016116: mov r10, r9
    r10 = v9769;

    // 0x140016119: shr r10, 0x20
    r10 = t327;

    // 0x14001611d: mov rcx, r9
    rcx = v9769;

    // 0x140016120: shr rcx, 0x3c
    rcx = t328;

    // 0x140016124: shr r10, cl
    r10 = t329;

    // 0x140016127: xor r10, r9
    r10 = t330;

    // 0x14001612a: imul r10, r8
    r10 = t331;

    // 0x14001612e: xor r10, rax
    r10 = t332;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t333;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t334;

    // 0x140016155: xor rcx, rax
    rcx = t335;

    // 0x140016158: xor rcx, rdx
    rcx = t336;

    // 0x140016165: imul rax, r10
    rax = t337;

    // 0x140016170: sub rdx, rax
    rdx = t338;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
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
    *(uint8_t*)0x7fff001fee77 = t346;
    *(uint8_t*)0x7fff001fee76 = t347;
    *(uint8_t*)0x7fff001fee75 = t348;
    *(uint8_t*)0x7fff001fee74 = t349;
    *(uint8_t*)0x7fff001fee73 = t350;
    *(uint8_t*)0x7fff001fee72 = t351;
    *(uint8_t*)0x7fff001fee71 = t352;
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
    *(uint8_t*)0x7fff001fee97 = t353;
    *(uint8_t*)0x7fff001fee96 = t354;
    *(uint8_t*)0x7fff001fee95 = t355;
    *(uint8_t*)0x7fff001fee94 = t356;
    *(uint8_t*)0x7fff001fee93 = t357;
    *(uint8_t*)0x7fff001fee92 = t358;
    *(uint8_t*)0x7fff001fee91 = t359;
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
    *(uint8_t*)0x7fff001feecf = t360;
    *(uint8_t*)0x7fff001feece = t361;
    *(uint8_t*)0x7fff001feecd = t362;
    *(uint8_t*)0x7fff001feecc = t363;
    *(uint8_t*)0x7fff001feecb = t364;
    *(uint8_t*)0x7fff001feeca = t365;
    *(uint8_t*)0x7fff001feec9 = t366;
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
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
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
    *(uint8_t*)0x7fff001fef2f = t374;
    *(uint8_t*)0x7fff001fef2e = t375;
    *(uint8_t*)0x7fff001fef2d = t376;
    *(uint8_t*)0x7fff001fef2c = t377;
    *(uint8_t*)0x7fff001fef2b = t378;
    *(uint8_t*)0x7fff001fef2a = t379;
    *(uint8_t*)0x7fff001fef29 = t380;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t381;
    *(uint8_t*)0x7fff001fef3e = t382;
    *(uint8_t*)0x7fff001fef3d = t383;
    *(uint8_t*)0x7fff001fef3c = t384;
    *(uint8_t*)0x7fff001fef3b = t385;
    *(uint8_t*)0x7fff001fef3a = t386;
    *(uint8_t*)0x7fff001fef39 = t387;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t388;
    *(uint8_t*)0x7fff001fef46 = t389;
    *(uint8_t*)0x7fff001fef45 = t390;
    *(uint8_t*)0x7fff001fef44 = t391;
    *(uint8_t*)0x7fff001fef43 = t392;
    *(uint8_t*)0x7fff001fef42 = t393;
    *(uint8_t*)0x7fff001fef41 = t394;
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
    *(uint8_t*)0x7fff001fef67 = t395;
    *(uint8_t*)0x7fff001fef66 = t396;
    *(uint8_t*)0x7fff001fef65 = t397;
    *(uint8_t*)0x7fff001fef64 = t398;
    *(uint8_t*)0x7fff001fef63 = t399;
    *(uint8_t*)0x7fff001fef62 = t400;
    *(uint8_t*)0x7fff001fef61 = t401;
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
    *(uint8_t*)0x7fff001fef97 = t402;
    *(uint8_t*)0x7fff001fef96 = t403;
    *(uint8_t*)0x7fff001fef95 = t404;
    *(uint8_t*)0x7fff001fef94 = t405;
    *(uint8_t*)0x7fff001fef93 = t406;
    *(uint8_t*)0x7fff001fef92 = t407;
    *(uint8_t*)0x7fff001fef91 = t408;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t409;
    *(uint8_t*)0x7fff001fef9e = t410;
    *(uint8_t*)0x7fff001fef9d = t411;
    *(uint8_t*)0x7fff001fef9c = t412;
    *(uint8_t*)0x7fff001fef9b = t413;
    *(uint8_t*)0x7fff001fef9a = t414;
    *(uint8_t*)0x7fff001fef99 = t415;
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
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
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

    // 0x140486e81: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f864d8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f864e9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140746b18: push rbp
    *(uint8_t*)0x7fff001fee37 = t395;
    *(uint8_t*)0x7fff001fee36 = t396;
    *(uint8_t*)0x7fff001fee35 = t397;
    *(uint8_t*)0x7fff001fee34 = t398;
    *(uint8_t*)0x7fff001fee33 = t399;
    *(uint8_t*)0x7fff001fee32 = t400;
    *(uint8_t*)0x7fff001fee31 = t401;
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
    *(uint8_t*)0x7fff001fedef = t423;
    *(uint8_t*)0x7fff001fedee = t424;
    *(uint8_t*)0x7fff001feded = t425;
    *(uint8_t*)0x7fff001fedec = t426;
    *(uint8_t*)0x7fff001fedeb = t427;
    *(uint8_t*)0x7fff001fedea = t428;
    *(uint8_t*)0x7fff001fede9 = t429;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x140746b3c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t430;
    *(uint8_t*)0x7fff001fed86 = t431;
    *(uint8_t*)0x7fff001fed85 = t432;
    *(uint8_t*)0x7fff001fed84 = t433;
    *(uint8_t*)0x7fff001fed83 = t434;
    *(uint8_t*)0x7fff001fed82 = t435;
    *(uint8_t*)0x7fff001fed81 = t436;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x140746b4b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t437;
    *(uint8_t*)0x7fff001fed56 = t438;
    *(uint8_t*)0x7fff001fed55 = t439;
    *(uint8_t*)0x7fff001fed54 = t440;
    *(uint8_t*)0x7fff001fed53 = t441;
    *(uint8_t*)0x7fff001fed52 = t442;
    *(uint8_t*)0x7fff001fed51 = t443;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x140746b65: mov ecx, esi
    *(bytes<0>*)<sym> = t444;

    // 0x140746b67: and ecx, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x140746b69: lea eax, [rsi + 0x20]
    *(bytes<0>*)<sym> = t446;

    // 0x140746b6c: and eax, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x140746b74: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t448;
    *(uint8_t*)0x7fff001fecbe = t449;
    *(uint8_t*)0x7fff001fecbd = t450;
    *(uint8_t*)0x7fff001fecbc = t451;
    *(uint8_t*)0x7fff001fecbb = t452;
    *(uint8_t*)0x7fff001fecba = t453;
    *(uint8_t*)0x7fff001fecb9 = t454;
    *(uint64_t*)0x7fff001fecb8 = v2846;

    // 0x140746b7f: mov esi, edx
    *(bytes<0>*)<sym> = t455;

    // 0x140746b81: and esi, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x140746b83: cmp eax, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x140746b85: adc edx, 0
    *(bytes<0>*)<sym> = t458;

    // 0x140746b92: and ecx, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x140746ba2: cmp ecx, esi
    *(bytes<0>*)<sym> = t460;

    // 0x140746ba8: movzx ecx, dx
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x140746bcb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x89339f0d29f2cc24;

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
    *(uint8_t*)0x7fff001fedf7 = t463;
    *(uint8_t*)0x7fff001fedf6 = t464;
    *(uint8_t*)0x7fff001fedf5 = t465;
    *(uint8_t*)0x7fff001fedf4 = t466;
    *(uint8_t*)0x7fff001fedf3 = t467;
    *(uint8_t*)0x7fff001fedf2 = t468;
    *(uint8_t*)0x7fff001fedf1 = t469;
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
    *(uint8_t*)0x7fff001fed77 = t470;
    *(uint8_t*)0x7fff001fed76 = t471;
    *(uint8_t*)0x7fff001fed75 = t472;
    *(uint8_t*)0x7fff001fed74 = t473;
    *(uint8_t*)0x7fff001fed73 = t474;
    *(uint8_t*)0x7fff001fed72 = t475;
    *(uint8_t*)0x7fff001fed71 = t476;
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
    *(uint8_t*)0x7fff001fed2f = t477;
    *(uint8_t*)0x7fff001fed2e = t478;
    *(uint8_t*)0x7fff001fed2d = t479;
    *(uint8_t*)0x7fff001fed2c = t480;
    *(uint8_t*)0x7fff001fed2b = t481;
    *(uint8_t*)0x7fff001fed2a = t482;
    *(uint8_t*)0x7fff001fed29 = t483;
    *(uint64_t*)0x7fff001fed28 = v3113;

    // 0x140746c44: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t484;
    *(uint8_t*)0x7fff001fed6e = t485;
    *(uint8_t*)0x7fff001fed6d = t486;
    *(uint8_t*)0x7fff001fed6c = t487;
    *(uint8_t*)0x7fff001fed6b = t488;
    *(uint8_t*)0x7fff001fed6a = t489;
    *(uint8_t*)0x7fff001fed69 = t490;
    *(uint64_t*)0x7fff001fed68 = v3126;

    // 0x140746c53: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t491;
    *(uint8_t*)0x7fff001fed3e = t492;
    *(uint8_t*)0x7fff001fed3d = t493;
    *(uint8_t*)0x7fff001fed3c = t494;
    *(uint8_t*)0x7fff001fed3b = t495;
    *(uint8_t*)0x7fff001fed3a = t496;
    *(uint8_t*)0x7fff001fed39 = t497;
    *(uint64_t*)0x7fff001fed38 = v3139;

    // 0x140746c62: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t498;
    *(uint8_t*)0x7fff001fedae = t499;
    *(uint8_t*)0x7fff001fedad = t500;
    *(uint8_t*)0x7fff001fedac = t501;
    *(uint8_t*)0x7fff001fedab = t502;
    *(uint8_t*)0x7fff001fedaa = t503;
    *(uint8_t*)0x7fff001feda9 = t504;
    *(uint64_t*)0x7fff001feda8 = v3152;

    // 0x140746c71: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t505;
    *(uint8_t*)0x7fff001fed5e = t506;
    *(uint8_t*)0x7fff001fed5d = t507;
    *(uint8_t*)0x7fff001fed5c = t508;
    *(uint8_t*)0x7fff001fed5b = t509;
    *(uint8_t*)0x7fff001fed5a = t510;
    *(uint8_t*)0x7fff001fed59 = t511;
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
    *(uint8_t*)0x7fff001fecd7 = 0x9c;
    *(uint8_t*)0x7fff001fecd6 = 0xef;
    *(uint8_t*)0x7fff001fecd5 = 0xf6;
    *(uint8_t*)0x7fff001fecd4 = 0x9a;
    *(uint8_t*)0x7fff001fecd3 = 0xd6;
    *(uint8_t*)0x7fff001fecd2 = 0x87;
    *(uint8_t*)0x7fff001fecd1 = 0x3b;
    *(uint64_t*)0x7fff001fecd0 = v3607;

    // 0x140746e15: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3626;

    // 0x140746e28: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0xb58a9aa4;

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
    *(uint8_t*)0x7fff001feda7 = 0xae;
    *(uint8_t*)0x7fff001feda6 = 0x95;
    *(uint8_t*)0x7fff001feda5 = 0xc1;
    *(uint8_t*)0x7fff001feda4 = 0xef;
    *(uint8_t*)0x7fff001feda3 = 0x95;
    *(uint8_t*)0x7fff001feda2 = 0x60;
    *(uint8_t*)0x7fff001feda1 = 0xdf;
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
    *(bytes<0>*)<sym> = t512;

    // 0x140746f6d: and eax, esi
    *(bytes<0>*)<sym> = t513;

    // 0x140746f6f: lea edi, [rcx + 0x30]
    *(bytes<0>*)<sym> = t514;

    // 0x140746f72: and edi, esi
    *(bytes<0>*)<sym> = t515;

    // 0x140746f7e: mov edx, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x140746f81: and edx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x140746f83: cmp edi, eax
    *(bytes<0>*)<sym> = t518;

    // 0x140746f85: adc r12d, 0
    *(bytes<0>*)<sym> = t519;

    // 0x140746f93: and ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x140746f9c: cmp ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x140746fb8: movzx eax, ax
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x140746fe1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1f23be3526bffe2;

    // 0x140747002: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t524;
    *(uint8_t*)0x7fff001fedb6 = t525;
    *(uint8_t*)0x7fff001fedb5 = t526;
    *(uint8_t*)0x7fff001fedb4 = t527;
    *(uint8_t*)0x7fff001fedb3 = t528;
    *(uint8_t*)0x7fff001fedb2 = t529;
    *(uint8_t*)0x7fff001fedb1 = t530;
    *(uint64_t*)0x7fff001fedb0 = v4350;

    // 0x140747057: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4423;

    // 0x14074709d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffba5a613a7b20e4;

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
    *(uint8_t*)0x7fff001fecf2 = 0x1;
    *(uint8_t*)0x7fff001fecf1 = 0x60;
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
    *(uint8_t*)0x7fff001fed1b = 0xb5;
    *(uint8_t*)0x7fff001fed1a = 0x8a;
    *(uint8_t*)0x7fff001fed19 = 0x9a;
    *(uint8_t*)0x7fff001fed18 = 0xa4;
    *(uint32_t*)0x7fff001fed18 = 0xb58a9aa4;

    // 0x140747294: cmp r15, rcx
    *(bytes<0>*)<sym> = t531;

    // 0x1407472c9: and r10d, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x1407472cf: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t533;
    *(uint8_t*)0x7fff001fee16 = t534;
    *(uint8_t*)0x7fff001fee15 = t535;
    *(uint8_t*)0x7fff001fee14 = t536;
    *(uint8_t*)0x7fff001fee13 = t537;
    *(uint8_t*)0x7fff001fee12 = t538;
    *(uint8_t*)0x7fff001fee11 = t539;
    *(uint64_t*)0x7fff001fee10 = v5165;

    // 0x14074735c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t540;
    *(uint8_t*)0x7fff001fee06 = t541;
    *(uint8_t*)0x7fff001fee05 = t542;
    *(uint8_t*)0x7fff001fee04 = t543;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v5334;

    // 0x14074736a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5358;

    // 0x1407473c6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x57fbb6a12cd44bf0;

    // 0x1407473fb: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5529;

    // 0x1407474e0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5809;

    // 0x1407474eb: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t544;
    *(uint8_t*)0x7fff001fedd6 = t545;
    *(uint8_t*)0x7fff001fedd5 = t546;
    *(uint8_t*)0x7fff001fedd4 = t547;
    *(uint8_t*)0x7fff001fedd3 = t548;
    *(uint8_t*)0x7fff001fedd2 = t549;
    *(uint8_t*)0x7fff001fedd1 = t550;
    *(uint64_t*)0x7fff001fedd0 = v5822;

    // 0x140747531: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf8bde151001c6fe;

    // 0x140747545: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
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
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6350;

    // 0x1407476c6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xb5;
    *(uint8_t*)0x7fff001fecfa = 0x8a;
    *(uint8_t*)0x7fff001fecf9 = 0x9a;
    *(uint64_t*)0x7fff001fecf8 = v6378;

    // 0x1407476df: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xb5;
    *(uint8_t*)0x7fff001fed12 = 0x8a;
    *(uint8_t*)0x7fff001fed11 = 0x9a;
    *(uint64_t*)0x7fff001fed10 = v6395;

    // 0x140747723: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t551;
    *(uint8_t*)0x7fff001fedbe = t552;
    *(uint8_t*)0x7fff001fedbd = t553;
    *(uint8_t*)0x7fff001fedbc = t554;
    *(uint8_t*)0x7fff001fedbb = t555;
    *(uint8_t*)0x7fff001fedba = t556;
    *(uint8_t*)0x7fff001fedb9 = t557;
    *(uint64_t*)0x7fff001fedb8 = v6472;

    // 0x14074775e: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6419;

    // 0x140747765: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t558;
    *(uint8_t*)0x7fff001fedc6 = t559;
    *(uint8_t*)0x7fff001fedc5 = t560;
    *(uint8_t*)0x7fff001fedc4 = t561;
    *(uint8_t*)0x7fff001fedc3 = t562;
    *(uint8_t*)0x7fff001fedc2 = t563;
    *(uint8_t*)0x7fff001fedc1 = t564;
    *(uint64_t*)0x7fff001fedc0 = v6575;

    // 0x140747791: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x39;
    *(uint8_t*)0x7fff001fedd6 = 0xdc;
    *(uint8_t*)0x7fff001fedd5 = 0x8c;
    *(uint8_t*)0x7fff001fedd4 = 0x5d;
    *(uint8_t*)0x7fff001fedd3 = 0x98;
    *(uint8_t*)0x7fff001fedd2 = 0xf3;
    *(uint8_t*)0x7fff001fedd1 = 0x94;
    *(uint64_t*)0x7fff001fedd0 = v6636;

    // 0x1407477ca: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xdb;
    *(uint8_t*)0x7fff001fed06 = 0xc0;
    *(uint8_t*)0x7fff001fed05 = 0xba;
    *(uint8_t*)0x7fff001fed04 = 0x24;
    *(uint8_t*)0x7fff001fed03 = 0x47;
    *(uint8_t*)0x7fff001fed02 = 0x65;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v6711;

    // 0x140747817: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6831;

    // 0x140747822: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t565;
    *(uint8_t*)0x7fff001fedce = t566;
    *(uint8_t*)0x7fff001fedcd = t567;
    *(uint8_t*)0x7fff001fedcc = t568;
    *(uint8_t*)0x7fff001fedcb = t569;
    *(uint8_t*)0x7fff001fedca = t570;
    *(uint8_t*)0x7fff001fedc9 = t571;
    *(uint64_t*)0x7fff001fedc8 = v6853;

    // 0x140747838: mov eax, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x14074783a: and eax, r15d
    *(bytes<0>*)<sym> = t573;

    // 0x14074783d: add eax, eax
    *(bytes<0>*)<sym> = t574;

    // 0x14074783f: lea ebx, [rcx + r15]
    *(bytes<0>*)<sym> = t575;

    // 0x140747849: sub ebx, eax
    *(bytes<0>*)<sym> = t576;

    // 0x140747859: and esi, edx
    *(bytes<0>*)<sym> = t577;

    // 0x14074785b: mov edx, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x140747863: and edx, edi
    *(bytes<0>*)<sym> = t579;

    // 0x140747865: and r11d, edi
    *(bytes<0>*)<sym> = t580;

    // 0x140747868: and ebx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x14074787b: mov r8d, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x14074787e: and r8d, edi
    *(bytes<0>*)<sym> = t583;

    // 0x140747886: add r9d, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x14074788b: cmp edx, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x140747895: cmp ebx, r11d
    *(bytes<0>*)<sym> = t586;

    // 0x14074789c: add r9d, edi
    *(bytes<0>*)<sym> = t587;

    // 0x1407478a2: sub r9d, esi
    *(bytes<0>*)<sym> = t588;

    // 0x1407478a5: sub r9d, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x1407478bc: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t590;
    *(uint8_t*)0x7fff001fed0e = t591;
    *(uint8_t*)0x7fff001fed0d = t592;
    *(uint8_t*)0x7fff001fed0c = t593;
    *(uint8_t*)0x7fff001fed0b = t594;
    *(uint8_t*)0x7fff001fed0a = t595;
    *(uint8_t*)0x7fff001fed09 = t596;
    *(uint64_t*)0x7fff001fed08 = v6980;

    // 0x1407478c7: and r15d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x1407478ca: and edx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x1407478cc: and r12d, eax
    *(bytes<0>*)<sym> = t599;

    // 0x1407478da: cmp r8d, edx
    *(bytes<0>*)<sym> = t600;

    // 0x1407478e1: add ecx, edi
    *(bytes<0>*)<sym> = t601;

    // 0x1407478e6: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t602;

    // 0x1407478f0: and r8d, edi
    *(bytes<0>*)<sym> = t603;

    // 0x1407478f3: or r8d, r10d
    *(bytes<0>*)<sym> = t604;

    // 0x1407478f8: cmp r12d, edx
    *(bytes<0>*)<sym> = t605;

    // 0x14074790d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0xb5;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0x9a;
    *(uint64_t*)0x7fff001feda8 = v7234;

    // 0x140747917: add esi, r14d
    *(bytes<0>*)<sym> = t606;

    // 0x14074791a: neg esi
    *(bytes<0>*)<sym> = t607;

    // 0x14074791e: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t608;

    // 0x140747927: and ecx, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x14074792a: or ecx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x14074792c: add ecx, r15d
    *(bytes<0>*)<sym> = t611;

    // 0x14074792f: add r11d, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x140747932: add r11d, r8d
    *(bytes<0>*)<sym> = t613;

    // 0x140747935: sub r11d, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x14074797c: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t615;
    *(uint8_t*)0x7fff001fedb6 = t616;
    *(uint8_t*)0x7fff001fedb5 = t617;
    *(uint8_t*)0x7fff001fedb4 = t618;
    *(uint8_t*)0x7fff001fedb3 = t619;
    *(uint8_t*)0x7fff001fedb2 = t620;
    *(uint8_t*)0x7fff001fedb1 = t621;
    *(uint64_t*)0x7fff001fedb0 = v7351;

    // 0x1407479c4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t622;
    *(uint8_t*)0x7fff001fed86 = t623;
    *(uint8_t*)0x7fff001fed85 = t624;
    *(uint8_t*)0x7fff001fed84 = t625;
    *(uint8_t*)0x7fff001fed83 = t626;
    *(uint8_t*)0x7fff001fed82 = t627;
    *(uint8_t*)0x7fff001fed81 = t628;
    *(uint64_t*)0x7fff001fed80 = v7495;

    // 0x1407479f4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t629;
    *(uint8_t*)0x7fff001fee16 = t630;
    *(uint8_t*)0x7fff001fee15 = t631;
    *(uint8_t*)0x7fff001fee14 = t632;
    *(uint8_t*)0x7fff001fee13 = t633;
    *(uint8_t*)0x7fff001fee12 = t634;
    *(uint8_t*)0x7fff001fee11 = t635;
    *(uint64_t*)0x7fff001fee10 = v7562;

    // 0x140747a03: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t636;
    *(uint8_t*)0x7fff001fed8e = t637;
    *(uint8_t*)0x7fff001fed8d = t638;
    *(uint8_t*)0x7fff001fed8c = t639;
    *(uint8_t*)0x7fff001fed8b = t640;
    *(uint8_t*)0x7fff001fed8a = t641;
    *(uint8_t*)0x7fff001fed89 = t642;
    *(uint64_t*)0x7fff001fed88 = v7584;

    // 0x140747a23: or edx, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x140747a25: lea r10d, [r15 + rcx]
    *(bytes<0>*)<sym> = t644;

    // 0x140747a2c: sub r10d, edx
    *(bytes<0>*)<sym> = t645;

    // 0x140747a39: and r11d, eax
    *(bytes<0>*)<sym> = t646;

    // 0x140747a3c: and r10d, eax
    *(bytes<0>*)<sym> = t647;

    // 0x140747a59: lea edi, [rsi + r9]
    *(bytes<0>*)<sym> = t648;

    // 0x140747a5d: or esi, r9d
    *(bytes<0>*)<sym> = t649;

    // 0x140747a62: cmp edx, r11d
    *(bytes<0>*)<sym> = t650;

    // 0x140747a6a: cmp r10d, r11d
    *(bytes<0>*)<sym> = t651;

    // 0x140747a88: mov qword ptr [r11 + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7740;

    // 0x140747a8c: add edi, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x140747a91: and r13d, r14d
    *(bytes<0>*)<sym> = t653;

    // 0x140747a94: sub edi, esi
    *(bytes<0>*)<sym> = t654;

    // 0x140747a96: sub edi, edx
    *(bytes<0>*)<sym> = t655;

    // 0x140747a98: and r14d, edi
    *(bytes<0>*)<sym> = t656;

    // 0x140747ab0: or edi, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x140747ab5: cmp r8d, r13d
    *(bytes<0>*)<sym> = t658;

    // 0x140747abb: add r9d, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x140747ac1: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t660;

    // 0x140747acc: and r8d, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x140747acf: or r8d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x140747ad4: cmp r14d, r13d
    *(bytes<0>*)<sym> = t663;

    // 0x140747ada: add esi, edx
    *(bytes<0>*)<sym> = t664;

    // 0x140747adc: neg esi
    *(bytes<0>*)<sym> = t665;

    // 0x140747ae0: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t666;

    // 0x140747ae9: and ebx, edx
    *(bytes<0>*)<sym> = t667;

    // 0x140747aeb: or ebx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x140747aed: add ebx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x140747aef: add r15d, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x140747af2: add r15d, r8d
    *(bytes<0>*)<sym> = t670;

    // 0x140747af5: sub r15d, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x140747b2b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t672;
    *(uint8_t*)0x7fff001fedf6 = t673;
    *(uint8_t*)0x7fff001fedf5 = t674;
    *(uint8_t*)0x7fff001fedf4 = t675;
    *(uint8_t*)0x7fff001fedf3 = t676;
    *(uint8_t*)0x7fff001fedf2 = t677;
    *(uint8_t*)0x7fff001fedf1 = t678;
    *(uint64_t*)0x7fff001fedf0 = v8066;

    // 0x140747b4c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t679;
    *(uint8_t*)0x7fff001fedfe = t680;
    *(uint8_t*)0x7fff001fedfd = t681;
    *(uint8_t*)0x7fff001fedfc = t682;
    *(uint8_t*)0x7fff001fedfb = t683;
    *(uint8_t*)0x7fff001fedfa = t684;
    *(uint8_t*)0x7fff001fedf9 = t685;
    *(uint64_t*)0x7fff001fedf8 = v8095;

    // 0x140747b5f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v8120;

    // 0x140747ba7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t686;
    *(uint8_t*)0x7fff001fed76 = t687;
    *(uint8_t*)0x7fff001fed75 = t688;
    *(uint8_t*)0x7fff001fed74 = t689;
    *(uint8_t*)0x7fff001fed73 = t690;
    *(uint8_t*)0x7fff001fed72 = t691;
    *(uint8_t*)0x7fff001fed71 = t692;
    *(uint64_t*)0x7fff001fed70 = v8197;

    // 0x140747cdb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8565;

    // 0x140747d56: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t693;
    *(uint8_t*)0x7fff001fed6e = t694;
    *(uint8_t*)0x7fff001fed6d = t695;
    *(uint8_t*)0x7fff001fed6c = t696;
    *(uint8_t*)0x7fff001fed6b = t697;
    *(uint8_t*)0x7fff001fed6a = t698;
    *(uint8_t*)0x7fff001fed69 = t699;
    *(uint64_t*)0x7fff001fed68 = v8720;

    // 0x140747dd1: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfa75655c;

    // 0x140747df9: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xffffffea;

    // 0x140747e07: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t700;
    *(uint8_t*)0x7fff001fee46 = t701;
    *(uint8_t*)0x7fff001fee45 = t702;
    *(uint8_t*)0x7fff001fee44 = t703;
    *(uint8_t*)0x7fff001fee43 = t704;
    *(uint8_t*)0x7fff001fee42 = t705;
    *(uint8_t*)0x7fff001fee41 = t706;
    *(uint64_t*)0x7fff001fee40 = v8957;

    // 0x140747e0e: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t707;
    *(uint8_t*)0x7fff001fee4e = t708;
    *(uint8_t*)0x7fff001fee4d = t709;
    *(uint8_t*)0x7fff001fee4c = t710;
    *(uint8_t*)0x7fff001fee4b = t711;
    *(uint8_t*)0x7fff001fee4a = t712;
    *(uint8_t*)0x7fff001fee49 = t713;
    *(uint64_t*)0x7fff001fee48 = v8970;

    // 0x140747e19: mov qword ptr [rax + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t714;
    *(uint8_t*)0x7fff001fee76 = t715;
    *(uint8_t*)0x7fff001fee75 = t716;
    *(uint8_t*)0x7fff001fee74 = t717;
    *(uint8_t*)0x7fff001fee73 = t718;
    *(uint8_t*)0x7fff001fee72 = t719;
    *(uint8_t*)0x7fff001fee71 = t720;
    *(uint64_t*)0x7fff001fee70 = v8983;

    // 0x140747e24: mov qword ptr [rax + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t721;
    *(uint8_t*)0x7fff001fee8e = t722;
    *(uint8_t*)0x7fff001fee8d = t723;
    *(uint8_t*)0x7fff001fee8c = t724;
    *(uint8_t*)0x7fff001fee8b = t725;
    *(uint8_t*)0x7fff001fee8a = t726;
    *(uint8_t*)0x7fff001fee89 = t727;
    *(uint64_t*)0x7fff001fee88 = v8996;

    // 0x140747e2c: mov qword ptr [rax + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t728;
    *(uint8_t*)0x7fff001fee96 = t729;
    *(uint8_t*)0x7fff001fee95 = t730;
    *(uint8_t*)0x7fff001fee94 = t731;
    *(uint8_t*)0x7fff001fee93 = t732;
    *(uint8_t*)0x7fff001fee92 = t733;
    *(uint8_t*)0x7fff001fee91 = t734;
    *(uint64_t*)0x7fff001fee90 = v9009;

    // 0x140747e34: mov qword ptr [rax + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t735;
    *(uint8_t*)0x7fff001feece = t736;
    *(uint8_t*)0x7fff001feecd = t737;
    *(uint8_t*)0x7fff001feecc = t738;
    *(uint8_t*)0x7fff001feecb = t739;
    *(uint8_t*)0x7fff001feeca = t740;
    *(uint8_t*)0x7fff001feec9 = t741;
    *(uint64_t*)0x7fff001feec8 = v9022;

    // 0x140747e42: mov qword ptr [rax + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9035;

    // 0x140747e50: mov qword ptr [rax + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t742;
    *(uint8_t*)0x7fff001fef2e = t743;
    *(uint8_t*)0x7fff001fef2d = t744;
    *(uint8_t*)0x7fff001fef2c = t745;
    *(uint8_t*)0x7fff001fef2b = t746;
    *(uint8_t*)0x7fff001fef2a = t747;
    *(uint8_t*)0x7fff001fef29 = t748;
    *(uint64_t*)0x7fff001fef28 = v9048;

    // 0x140747e57: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t749;
    *(uint8_t*)0x7fff001fef36 = t750;
    *(uint8_t*)0x7fff001fef35 = t751;
    *(uint8_t*)0x7fff001fef34 = t752;
    *(uint8_t*)0x7fff001fef33 = t753;
    *(uint8_t*)0x7fff001fef32 = t754;
    *(uint8_t*)0x7fff001fef31 = t755;
    *(uint64_t*)0x7fff001fef30 = v8587;

    // 0x140747e5e: mov qword ptr [rax + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t756;
    *(uint8_t*)0x7fff001fef46 = t757;
    *(uint8_t*)0x7fff001fef45 = t758;
    *(uint8_t*)0x7fff001fef44 = t759;
    *(uint8_t*)0x7fff001fef43 = t760;
    *(uint8_t*)0x7fff001fef42 = t761;
    *(uint8_t*)0x7fff001fef41 = t762;
    *(uint64_t*)0x7fff001fef40 = v8696;

    // 0x140747e6c: mov qword ptr [rax + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t763;
    *(uint8_t*)0x7fff001fef66 = t764;
    *(uint8_t*)0x7fff001fef65 = t765;
    *(uint8_t*)0x7fff001fef64 = t766;
    *(uint8_t*)0x7fff001fef63 = t767;
    *(uint8_t*)0x7fff001fef62 = t768;
    *(uint8_t*)0x7fff001fef61 = t769;
    *(uint64_t*)0x7fff001fef60 = v9083;

    // 0x140747e77: mov qword ptr [rax + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t770;
    *(uint8_t*)0x7fff001fef96 = t771;
    *(uint8_t*)0x7fff001fef95 = t772;
    *(uint8_t*)0x7fff001fef94 = t773;
    *(uint8_t*)0x7fff001fef93 = t774;
    *(uint8_t*)0x7fff001fef92 = t775;
    *(uint8_t*)0x7fff001fef91 = t776;
    *(uint64_t*)0x7fff001fef90 = v8785;

    // 0x140747e83: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x16;

    // 0x140747ef6: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t777;
    *(uint8_t*)0x7fff001fefb6 = t778;
    *(uint8_t*)0x7fff001fefb5 = t779;
    *(uint8_t*)0x7fff001fefb4 = t780;
    *(uint8_t*)0x7fff001fefb3 = t781;
    *(uint8_t*)0x7fff001fefb2 = t782;
    *(uint8_t*)0x7fff001fefb1 = t783;
    *(uint64_t*)0x7fff001fefb0 = v9289;

    // 0x140747f74: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x69;
    *(uint8_t*)0x7fff001fefde = 0x94;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0x78;
    *(uint8_t*)0x7fff001fefdb = 0x93;
    *(uint8_t*)0x7fff001fefda = 0xb0;
    *(uint8_t*)0x7fff001fefd9 = 0x6;
    *(uint64_t*)0x7fff001fefd8 = v9418;

    // 0x140409b07: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x140409b0c;

    // 0x140409b14: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x140409b18;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t784;
    *(uint8_t*)0x7fff001feff6 = t785;
    *(uint8_t*)0x7fff001feff5 = t786;
    *(uint8_t*)0x7fff001feff4 = t787;
    *(uint8_t*)0x7fff001feff3 = t788;
    *(uint8_t*)0x7fff001feff2 = t789;
    *(uint8_t*)0x7fff001feff1 = t790;
    *(uint64_t*)0x7fff001feff0 = v9673;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t791;
    *(uint8_t*)0x7fff001fefee = t792;
    *(uint8_t*)0x7fff001fefed = t793;
    *(uint8_t*)0x7fff001fefec = t794;
    *(uint8_t*)0x7fff001fefeb = t795;
    *(uint8_t*)0x7fff001fefea = t796;
    *(uint8_t*)0x7fff001fefe9 = t797;
    *(uint64_t*)0x7fff001fefe8 = v9703;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xbd41e7627547db54: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t798;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t798;

    // 0xbd41e7627547db56: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t799;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t799;

    // 0xbd41e7627547db58: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t800;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t800;

    // 0xbd41e7627547db5a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t801;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t801;

    // 0xbd41e7627547db5c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t802;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t802;

    // 0xbd41e7627547db5e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t803;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t803;

    // 0xbd41e7627547db60: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t804;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t804;

    // 0xbd41e7627547db62: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t805;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t805;

    // 0xbd41e7627547db64: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t806;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t806;

    // 0xbd41e7627547db66: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t807;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t807;

    // 0xbd41e7627547db68: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t808;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t808;

    // 0xbd41e7627547db6a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t809;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t809;

    // 0xbd41e7627547db6c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t810;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t810;

    // 0xbd41e7627547db6e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t811;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t811;

    // 0xbd41e7627547db70: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t812;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t812;

    // 0xbd41e7627547db72: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t813;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t813;

    // 0xbd41e7627547db74: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t814;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t814;

    // 0xbd41e7627547db76: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t815;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t815;

    // 0xbd41e7627547db78: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t816;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t816;

    // 0xbd41e7627547db7a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t817;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t817;

    // 0xbd41e7627547db7c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t818;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t818;

    // 0xbd41e7627547db7e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t819;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t819;

    // 0xbd41e7627547db80: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t820;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t820;

    // 0xbd41e7627547db82: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t821;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t821;

    // 0xbd41e7627547db84: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t822;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t822;

    // 0xbd41e7627547db86: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t823;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t823;

    // 0xbd41e7627547db88: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t824;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t824;

    // 0xbd41e7627547db8a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t825;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t825;

    // 0xbd41e7627547db8c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t826;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t826;

    // 0xbd41e7627547db8e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t827;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t827;

    // 0xbd41e7627547db90: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t828;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t828;

    // 0xbd41e7627547db92: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t829;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t829;

    // 0xbd41e7627547db94: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t830;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t830;

    // 0xbd41e7627547db96: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t831;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t831;

    // 0xbd41e7627547db98: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t832;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t832;

    // 0xbd41e7627547db9a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t833;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t833;

    // 0xbd41e7627547db9c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t834;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t834;

    // 0xbd41e7627547db9e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t835;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t835;

    // 0xbd41e7627547dba0: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t836;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t836;

    // 0xbd41e7627547dba2: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t837;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t837;

    // 0xbd41e7627547dba4: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t838;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t838;

    // 0xbd41e7627547dba6: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t839;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t839;

    // 0xbd41e7627547dba8: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t840;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t840;
```
