# Devirtualized pseudocode — chain driver_1403940f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403940f4` |
| seed | `0x7708c334c0a48147` |
| insns_emulated | `3646` |
| expected_insns | `1188` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1096 |
| raw mem_writes | 6301 |
| stmts after lifting | 2689 |
| constant-only writes before fold | 1431 |
| constant-only writes after fold  | 1431 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 840 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1403356e8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12ba
```

## CSE common sub-expressions

```
    t1 = (v4561 & v4546)
    t2 = (v4559 >> 0x1d)
    t3 = (v4584 & v4546)
    t4 = zext<?>(v4681)
    t5 = zext<?>(v4755)
    t6 = zext<?>(v4763)
    t7 = (v4771 >> 0x1e)
    t8 = concat(0x0, (((~(v4789) & ~(v4793)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v4797)
   t10 = (v4827 >> 0x3a)
   t11 = (v4982 >> 0x1d)
   t12 = (v5016 << 0x1e)
   t13 = (v4764 | v5026)
   t14 = (v5040 >> 0x3b)
   t15 = zext<?>(v5076)
   t16 = (v5086 >> 0x3c)
   t17 = concat(extract<63:8>(v4980), ((v5107 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5119)
   t19 = concat(0x0, ((((~(v4789) & ~(v4793)) == 1) ? 0x1 : 0x0) & ((v5107 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((~(v5136) & ~(v5140)) == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, ((((~(v5136) & ~(v5140)) == 1) ? 0x1 : 0x0) | ((((~(v4789) & ~(v4793)) == 1) ? 0x1 : 0x0) & ((v5107 == 1) ? 0x1 : 0x0))))
   t22 = concat(0x0, extract<7:0>(v5088))
   t23 = concat(0x0, (extract<7:0>(v5088) + ((((~(v5136) & ~(v5140)) == 1) ? 0x1 : 0x0) | ((((~(v4789) & ~(v4793)) == 1) ? 0x1 : 0x0) & ((v5107 == 1) ? 0x1 : 0x0)))))
   t24 = (v5239 & v5033)
   t25 = zext<?>(v5249)
   t26 = (v5250 << 0x3c)
   t27 = (v5241 | v5252)
   t28 = (v5287 - v5279)
   t29 = (v5297 + v5289)
   t30 = (v5309 + v5319)
   t31 = (v5746 ^ v5742)
   t32 = (v5748 * v5742)
   t33 = (v5759 >> 0x3c)
   t34 = (v5768 >> 0x20)
   t35 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
   t36 = (v5786 ^ v5784)
   t37 = (v5790 * v5784)
   t38 = (v5801 >> 0x3c)
   t39 = (v5810 >> 0x20)
   t40 = (v5812 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
   t41 = (v5777 ^ v5755)
   t42 = (v5826 * v5742)
   t43 = (v5819 ^ v5797)
   t44 = (v5837 * v5784)
   t45 = (v5844 ^ v5833)
   t46 = (v5855 ^ v5848)
   t47 = (v5866 ^ v5864)
   t48 = (v5868 * v5864)
   t49 = (v5879 >> 0x3c)
   t50 = (v5888 >> 0x20)
   t51 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
   t52 = (v5897 ^ v5875)
   t53 = (v5904 * v5864)
   t54 = (v5911 ^ v5833)
   t55 = (v5922 ^ v5915)
   t56 = (v5933 ^ v5931)
   t57 = (v5935 * v5931)
   t58 = (v5946 >> 0x3c)
   t59 = (v5955 >> 0x20)
   t60 = (v5957 >> (zext<64>(extract<7:0>(v5948)) & 0x3f))
   t61 = (v5924 | v5857)
   t62 = (v5964 ^ v5942)
   t63 = (v5978 * v5931)
   t64 = (v5985 ^ v5833)
   t65 = (v5996 ^ v5989)
   t66 = (v5998 | v5971)
   t67 = concat(0x0, ((v6061 == 1) ? 0x1 : 0x0))
   t68 = (v6069 ^ v6067)
   t69 = (v6071 * v6067)
   t70 = (v6082 >> 0x3c)
   t71 = (v6091 >> 0x20)
   t72 = (v6093 >> (zext<64>(extract<7:0>(v6084)) & 0x3f))
   t73 = zext<?>(v6107)
   t74 = (v6100 ^ v6078)
   t75 = (v6126 * v6067)
   t76 = (v6133 ^ v5833)
   t77 = (v6163 - v6155)
   t78 = (v6173 + v6165)
   t79 = (v6175 * v6108)
   t80 = (v6183 + v6155)
   t81 = (v6199 ^ v6195)
   t82 = (v6201 * v6195)
   t83 = (v6212 >> 0x3c)
   t84 = (v6221 >> 0x20)
   t85 = (v6223 >> (zext<64>(extract<7:0>(v6214)) & 0x3f))
   t86 = (v6239 ^ v6237)
   t87 = (v6243 * v6237)
   t88 = (v6254 >> 0x3c)
   t89 = (v6263 >> 0x20)
   t90 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
   t91 = (v6230 ^ v6208)
   t92 = (v6279 * v6195)
   t93 = (v6272 ^ v6250)
   t94 = (v6290 * v6237)
   t95 = (v6297 ^ v6286)
   t96 = (v6308 ^ v6301)
   t97 = (v6319 ^ v6317)
   t98 = (v6321 * v6317)
   t99 = (v6332 >> 0x3c)
  t100 = (v6341 >> 0x20)
  t101 = (v6343 >> (zext<64>(extract<7:0>(v6334)) & 0x3f))
  t102 = (v6350 ^ v6328)
  t103 = (v6357 * v6317)
  t104 = (v6364 ^ v6286)
  t105 = (v6375 ^ v6368)
  t106 = (v6386 ^ v6384)
  t107 = (v6388 * v6384)
  t108 = (v6399 >> 0x3c)
  t109 = (v6408 >> 0x20)
  t110 = (v6410 >> (zext<64>(extract<7:0>(v6401)) & 0x3f))
  t111 = (v6377 | v6310)
  t112 = (v6417 ^ v6395)
  t113 = (v6431 * v6384)
  t114 = (v6438 ^ v6286)
  t115 = (v6449 ^ v6442)
  t116 = (v6469 - v6187)
  t117 = (v6451 | v6424)
  t118 = concat(0x0, ((v6501 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6507)
  t120 = (v6530 ^ v6528)
  t121 = (v6532 * v6528)
  t122 = (v6543 >> 0x3c)
  t123 = (v6552 >> 0x20)
  t124 = (v6554 >> (zext<64>(extract<7:0>(v6545)) & 0x3f))
  t125 = (v6561 ^ v6539)
  t126 = (v6568 * v6528)
  t127 = (v6575 ^ v6286)
  t128 = (v6579 - v6187)
  t129 = (v6586 - v6492)
  t130 = (v6602 + v6594)
  t131 = (v6604 * v6515)
  t132 = (v6492 + v6799)
  t133 = (v6803 + v6187)
  t134 = (v6826 - v6805)
  t135 = (v6805 + v2805)
  t136 = (v7035 - v6187)
  t137 = (v7037 - v6492)
  t138 = (v7045 - v6799)
  t139 = (v7069 + v7061)
  t140 = (v7141 - v7132)
  t141 = (v7151 | v6032)
  t142 = (v7222 | v7160)
  t143 = (v7224 * v7143)
  t144 = (v7252 - v7231)
  t145 = (v7268 + v7260)
  t146 = (v7132 + v7231)
  t147 = (v7143 - v7231)
  t148 = (v7278 + v7294)
  t149 = (v7286 - v7294)
  t150 = (v7306 * v7334)
  t151 = (v7352 + v7298)
  t152 = zext<?>(v7364)
  t153 = zext<?>(v7367)
  t154 = zext<?>(v7375)
  t155 = zext<?>(v7384)
  t156 = zext<?>(v7389)
  t157 = zext<?>(v7397)
  t158 = zext<?>(v7406)
  t159 = zext<?>(v7409)
  t160 = zext<?>(v7418)
  t161 = (v7426 >> 0x18)
  t162 = (v7435 >> 0x17)
  t163 = zext<?>(v7444)
  t164 = concat(0x0, ((v7461 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((~(v7478) & ~(v7482)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7503)
  t167 = zext<?>(v7506)
  t168 = zext<?>(v7517)
  t169 = zext<?>(v7525)
  t170 = zext<?>(v7534)
  t171 = zext<?>(v7543)
  t172 = (v7535 << 0x18)
  t173 = (v7419 | v7551)
  t174 = zext<?>(v7565)
  t175 = (v7568 >> 0x30)
  t176 = (v7139 >> 0x2f)
  t177 = zext<?>(v7584)
  t178 = concat(0x0, ((v7604 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7608)
  t180 = concat(0x0, ((v7625 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7633)
  t182 = zext<?>(v7641)
  t183 = zext<?>(v7650)
  t184 = concat(0x0, ((v7671 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7675)
  t186 = concat(0x0, (((~(v7692) & ~(v7696)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7724)
  t188 = zext<?>(v7732)
  t189 = zext<?>(v7741)
  t190 = zext<?>(v7750)
  t191 = zext<?>(v7759)
  t192 = (v7760 << 0x30)
  t193 = (v7558 & v7775)
  t194 = (v7777 | v7768)
  t195 = (v7804 * v7835)
  t196 = (v7860 * v7835)
  t197 = (v7835 * v7816)
  t198 = (v7887 + v7883)
  t199 = (v7908 - v7889)
  t200 = -(v7868)
  t201 = (v7932 + v7924)
  t202 = (v7946 | v6108)
  t203 = (v7953 | v6508)
  t204 = (v7976 | v7983)
  t205 = (v7992 - v7791)
  t206 = (v7996 * v7985)
  t207 = (v8004 + v7791)
  t208 = (v7960 | v7983)
  t209 = (v8036 * v8029)
  t210 = (v8042 - v8038)
  t211 = (v8038 + v3614)
  t212 = (v8062 + v8060)
  t213 = (v8120 + v8112)
  t214 = (v8122 * v8029)
  t215 = (v8136 - v8130)
  t216 = (v8130 + v8103)
  t217 = (v8160 + v8152)
  t218 = (v8195 - v8193)
  t219 = (v8197 * v8029)
  t220 = (v8209 - v8193)
  t221 = (v8193 + v8205)
  t222 = (v8211 - v8205)
  t223 = (v8269 - v8262)
  t224 = (v8271 * v7985)
  t225 = (v8279 + v8262)
  t226 = (v8302 - v7883)
  t227 = (v8312 + v7920)
  t228 = (v8304 - v7920)
  t229 = (v8322 * v7334)
  t230 = (v8330 + v8314)
  t231 = (v3094 + v3692)
  t232 = (v8353 * v8029)
  t233 = (v8359 - v8355)
  t234 = (v8355 + v3672)
  t235 = (v8379 + v8377)
  t236 = (v8421 - v8414)
  t237 = (v8431 + v8423)
  t238 = (v8433 * v7985)
  t239 = (v8443 + v8451)
  t240 = (v8476 - v8474)
  t241 = (v8509 - v7994)
  t242 = (v8511 * v8029)
  t243 = (v8523 - v7994)
  t244 = (v8525 - v8519)
  t245 = (v8545 + v7994)
  t246 = (v8029 * (v3107 + v3741))
  t247 = (v8578 - v8572)
  t248 = (v8572 + v3721)
  t249 = (v8602 + v8594)
  t250 = (v8637 - v8639)
  t251 = (v8641 * v7985)
  t252 = (v8649 + v8639)
  t253 = (v8639 - v8672)
  t254 = (v8682 + v8674)
  t255 = (v8692 + v8672)
  t256 = (v8741 + v8727)
  t257 = (v8743 - v8737)
  t258 = (v8759 + v8751)
  t259 = (v8761 * v6108)
  t260 = (v8782 - v8769)
  t261 = (v8792 - v8790)
  t262 = (v8808 + v8800)
  t263 = (v8818 + v8769)
  t264 = (v8836 + v8828)
  t265 = (v7924 - v7942)
  t266 = (v8934 + v8926)
  t267 = (v8936 * v6508)
  t268 = (v8926 - v8944)
  t269 = (v8956 + v8948)
  t270 = (v8970 + v7868)
  t271 = (v8978 + v7942)
  t272 = (v8986 + v8944)
  t273 = (v9002 + v7094)
  t274 = (v8891 + v9010)
  t275 = (v9018 + 0x142b)
  t276 = extract<63:56>(v2048)
  t277 = extract<55:48>(v2048)
  t278 = extract<47:40>(v2048)
  t279 = extract<39:32>(v2048)
  t280 = extract<31:24>(v2048)
  t281 = extract<23:16>(v2048)
  t282 = extract<15:8>(v2048)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2054)
  t291 = extract<55:48>(v2054)
  t292 = extract<47:40>(v2054)
  t293 = extract<39:32>(v2054)
  t294 = extract<31:24>(v2054)
  t295 = extract<23:16>(v2054)
  t296 = extract<15:8>(v2054)
  t297 = extract<63:56>(v2058)
  t298 = extract<55:48>(v2058)
  t299 = extract<47:40>(v2058)
  t300 = extract<39:32>(v2058)
  t301 = extract<31:24>(v2058)
  t302 = extract<23:16>(v2058)
  t303 = extract<15:8>(v2058)
  t304 = extract<63:56>(v2056)
  t305 = extract<55:48>(v2056)
  t306 = extract<47:40>(v2056)
  t307 = extract<39:32>(v2056)
  t308 = extract<31:24>(v2056)
  t309 = extract<23:16>(v2056)
  t310 = extract<15:8>(v2056)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2053)
  t319 = extract<55:48>(v2053)
  t320 = extract<47:40>(v2053)
  t321 = extract<39:32>(v2053)
  t322 = extract<31:24>(v2053)
  t323 = extract<23:16>(v2053)
  t324 = extract<15:8>(v2053)
  t325 = extract<63:56>(v2055)
  t326 = extract<55:48>(v2055)
  t327 = extract<47:40>(v2055)
  t328 = extract<39:32>(v2055)
  t329 = extract<31:24>(v2055)
  t330 = extract<23:16>(v2055)
  t331 = extract<15:8>(v2055)
  t332 = extract<63:56>(v2057)
  t333 = extract<55:48>(v2057)
  t334 = extract<47:40>(v2057)
  t335 = extract<39:32>(v2057)
  t336 = extract<31:24>(v2057)
  t337 = extract<23:16>(v2057)
  t338 = extract<15:8>(v2057)
  t339 = extract<63:56>(v2403)
  t340 = extract<55:48>(v2403)
  t341 = extract<47:40>(v2403)
  t342 = extract<39:32>(v2403)
  t343 = extract<31:24>(v2403)
  t344 = extract<23:16>(v2403)
  t345 = extract<15:8>(v2403)
  t346 = extract<63:56>(v2059)
  t347 = extract<55:48>(v2059)
  t348 = extract<47:40>(v2059)
  t349 = extract<39:32>(v2059)
  t350 = extract<31:24>(v2059)
  t351 = extract<23:16>(v2059)
  t352 = extract<15:8>(v2059)
  t353 = extract<63:56>(v2049)
  t354 = extract<55:48>(v2049)
  t355 = extract<47:40>(v2049)
  t356 = extract<39:32>(v2049)
  t357 = extract<31:24>(v2049)
  t358 = extract<23:16>(v2049)
  t359 = extract<15:8>(v2049)
  t360 = extract<63:56>(v2818)
  t361 = extract<55:48>(v2818)
  t362 = extract<47:40>(v2818)
  t363 = extract<39:32>(v2818)
  t364 = extract<31:24>(v2818)
  t365 = extract<23:16>(v2818)
  t366 = extract<15:8>(v2818)
  t367 = extract<63:56>(v2831)
  t368 = extract<55:48>(v2831)
  t369 = extract<47:40>(v2831)
  t370 = extract<39:32>(v2831)
  t371 = extract<31:24>(v2831)
  t372 = extract<23:16>(v2831)
  t373 = extract<15:8>(v2831)
  t374 = extract<63:56>(v2844)
  t375 = extract<55:48>(v2844)
  t376 = extract<47:40>(v2844)
  t377 = extract<39:32>(v2844)
  t378 = extract<31:24>(v2844)
  t379 = extract<23:16>(v2844)
  t380 = extract<15:8>(v2844)
  t381 = extract<63:56>(v2960)
  t382 = extract<55:48>(v2960)
  t383 = extract<47:40>(v2960)
  t384 = extract<39:32>(v2960)
  t385 = extract<31:24>(v2960)
  t386 = extract<23:16>(v2960)
  t387 = extract<15:8>(v2960)
  t388 = extract<63:56>(v2990)
  t389 = extract<55:48>(v2990)
  t390 = extract<47:40>(v2990)
  t391 = extract<39:32>(v2990)
  t392 = extract<31:24>(v2990)
  t393 = extract<23:16>(v2990)
  t394 = extract<15:8>(v2990)
  t395 = extract<63:56>(v3016)
  t396 = extract<55:48>(v3016)
  t397 = extract<47:40>(v3016)
  t398 = extract<39:32>(v3016)
  t399 = extract<31:24>(v3016)
  t400 = extract<23:16>(v3016)
  t401 = extract<15:8>(v3016)
  t402 = extract<63:56>(v3029)
  t403 = extract<55:48>(v3029)
  t404 = extract<47:40>(v3029)
  t405 = extract<39:32>(v3029)
  t406 = extract<31:24>(v3029)
  t407 = extract<23:16>(v3029)
  t408 = extract<15:8>(v3029)
  t409 = extract<63:56>(v3042)
  t410 = extract<55:48>(v3042)
  t411 = extract<47:40>(v3042)
  t412 = extract<39:32>(v3042)
  t413 = extract<31:24>(v3042)
  t414 = extract<23:16>(v3042)
  t415 = extract<15:8>(v3042)
  t416 = extract<63:56>(v3055)
  t417 = extract<55:48>(v3055)
  t418 = extract<47:40>(v3055)
  t419 = extract<39:32>(v3055)
  t420 = extract<31:24>(v3055)
  t421 = extract<23:16>(v3055)
  t422 = extract<15:8>(v3055)
  t423 = extract<63:56>(v3094)
  t424 = extract<55:48>(v3094)
  t425 = extract<47:40>(v3094)
  t426 = extract<39:32>(v3094)
  t427 = extract<31:24>(v3094)
  t428 = extract<23:16>(v3094)
  t429 = extract<15:8>(v3094)
  t430 = extract<63:56>(v3107)
  t431 = extract<55:48>(v3107)
  t432 = extract<47:40>(v3107)
  t433 = extract<39:32>(v3107)
  t434 = extract<31:24>(v3107)
  t435 = extract<23:16>(v3107)
  t436 = extract<15:8>(v3107)
  t437 = extract<63:56>((v3094 + v3692))
  t438 = extract<55:48>((v3094 + v3692))
  t439 = extract<47:40>((v3094 + v3692))
  t440 = extract<39:32>((v3094 + v3692))
  t441 = extract<31:24>((v3094 + v3692))
  t442 = extract<23:16>((v3094 + v3692))
  t443 = extract<15:8>((v3094 + v3692))
  t444 = extract<63:56>((v3107 + v3741))
  t445 = extract<55:48>((v3107 + v3741))
  t446 = extract<47:40>((v3107 + v3741))
  t447 = extract<39:32>((v3107 + v3741))
  t448 = extract<31:24>((v3107 + v3741))
  t449 = extract<23:16>((v3107 + v3741))
  t450 = extract<15:8>((v3107 + v3741))
  t451 = (v3107 + v3741)
  t452 = extract<31:0>(v4679)
  t453 = (v4681 & 0x3fffffff)
  t454 = -(v4755)
  t455 = (extract<31:0>(v4773) + extract<31:0>(v4795))
  t456 = (v4797 & 0x3fffffff)
  t457 = -(v5119)
  t458 = (extract<7:0>(v5088) + ((((~(v5136) & ~(v5140)) == 1) ? 0x1 : 0x0) | ((((~(v4789) & ~(v4793)) == 1) ? 0x1 : 0x0) & ((v5107 == 1) ? 0x1 : 0x0))))
  t459 = zext<?>(v5248)
  t460 = extract<63:56>(v5259)
  t461 = extract<55:48>(v5259)
  t462 = extract<47:40>(v5259)
  t463 = extract<39:32>(v5259)
  t464 = extract<31:24>(v5259)
  t465 = extract<23:16>(v5259)
  t466 = extract<15:8>(v5259)
  t467 = extract<63:56>(v5323)
  t468 = extract<55:48>(v5323)
  t469 = extract<47:40>(v5323)
  t470 = extract<39:32>(v5323)
  t471 = extract<31:24>(v5323)
  t472 = extract<23:16>(v5323)
  t473 = extract<15:8>(v5323)
  t474 = (extract<31:0>(v6065) & 0x1)
  t475 = extract<63:56>(v6108)
  t476 = extract<55:48>(v6108)
  t477 = extract<47:40>(v6108)
  t478 = extract<39:32>(v6108)
  t479 = extract<31:24>(v6107)
  t480 = extract<23:16>(v6107)
  t481 = extract<15:8>(v6107)
  t482 = extract<63:56>(v6137)
  t483 = extract<55:48>(v6137)
  t484 = extract<47:40>(v6137)
  t485 = extract<39:32>(v6137)
  t486 = extract<31:24>(v6137)
  t487 = extract<23:16>(v6137)
  t488 = extract<15:8>(v6137)
  t489 = (extract<31:0>(v6505) & 0x1)
  t490 = extract<63:56>(v6508)
  t491 = extract<55:48>(v6508)
  t492 = extract<47:40>(v6508)
  t493 = extract<39:32>(v6508)
  t494 = extract<31:24>(v6507)
  t495 = extract<23:16>(v6507)
  t496 = extract<15:8>(v6507)
  t497 = extract<63:56>(v7094)
  t498 = extract<55:48>(v7094)
  t499 = extract<47:40>(v7094)
  t500 = extract<39:32>(v7094)
  t501 = extract<31:24>(v7094)
  t502 = extract<23:16>(v7094)
  t503 = extract<15:8>(v7094)
  t504 = extract<63:56>(v7153)
  t505 = extract<55:48>(v7153)
  t506 = extract<47:40>(v7153)
  t507 = extract<39:32>(v7153)
  t508 = extract<31:24>(v7153)
  t509 = extract<23:16>(v7153)
  t510 = extract<15:8>(v7153)
  t511 = extract<63:56>(v7334)
  t512 = extract<55:48>(v7334)
  t513 = extract<47:40>(v7334)
  t514 = extract<39:32>(v7334)
  t515 = extract<31:0>(v7139)
  t516 = (v7364 & 0x61b8b4)
  t517 = (v7367 + v7367)
  t518 = extract<31:0>((0xffffffffffe1b8b4 + v7139))
  t519 = (v7384 & 0xffffff)
  t520 = -(v7375)
  t521 = extract<31:0>((v7139 + v7398))
  t522 = (v7406 + 0xffe1b8b4)
  t523 = (v7409 & 0xffffff)
  t524 = (extract<31:0>(v7437) & 0x6f8dd9)
  t525 = (v7389 - 0xe1b8b4)
  t526 = (v7418 - v7389)
  t527 = extract<63:56>(v7490)
  t528 = extract<55:48>(v7490)
  t529 = extract<47:40>(v7490)
  t530 = extract<39:32>(v7490)
  t531 = extract<31:24>(v7490)
  t532 = extract<23:16>(v7490)
  t533 = extract<15:8>(v7490)
  t534 = extract<31:0>((v7467 + v7428))
  t535 = (v7503 + 0xffb7c6ec)
  t536 = (v7506 & 0xffffff)
  t537 = (v7506 - v7444)
  t538 = (v7525 - extract<31:0>(v7484))
  t539 = (0xffffff & v7534)
  t540 = (extract<31:0>(v7577) & 0x183bf)
  t541 = (v7565 & 0xffffff)
  t542 = (extract<31:0>(v7606) & extract<31:0>(v7467))
  t543 = (v7517 - 0xb7c6ec)
  t544 = (extract<31:0>(v7631) | v7608)
  t545 = (v7444 + extract<31:0>(v7484))
  t546 = -(v7641)
  t547 = (v7650 & 0xffffff)
  t548 = (extract<31:0>(v7673) & extract<31:0>(v7484))
  t549 = (v7543 - v7517)
  t550 = extract<63:56>(v7356)
  t551 = extract<55:48>(v7356)
  t552 = extract<47:40>(v7356)
  t553 = extract<39:32>(v7356)
  t554 = extract<31:24>(v7356)
  t555 = extract<23:16>(v7356)
  t556 = extract<15:8>(v7356)
  t557 = (extract<31:0>(v7722) | v7675)
  t558 = (v7724 + v7584)
  t559 = (v7633 + extract<31:0>(v7570))
  t560 = (v7741 - v7732)
  t561 = (v7750 + 0x41df)
  t562 = extract<63:56>(v7837)
  t563 = extract<55:48>(v7837)
  t564 = extract<47:40>(v7837)
  t565 = extract<39:32>(v7837)
  t566 = extract<31:24>(v7837)
  t567 = extract<23:16>(v7837)
  t568 = extract<15:8>(v7837)
  t569 = extract<63:56>(v7868)
  t570 = extract<55:48>(v7868)
  t571 = extract<47:40>(v7868)
  t572 = extract<39:32>(v7868)
  t573 = extract<31:24>(v7868)
  t574 = extract<23:16>(v7868)
  t575 = extract<15:8>(v7868)
  t576 = extract<63:56>(v7889)
  t577 = extract<55:48>(v7889)
  t578 = extract<47:40>(v7889)
  t579 = extract<39:32>(v7889)
  t580 = extract<31:24>(v7889)
  t581 = extract<23:16>(v7889)
  t582 = extract<15:8>(v7889)
  t583 = extract<63:56>(v8008)
  t584 = extract<55:48>(v8008)
  t585 = extract<47:40>(v8008)
  t586 = extract<39:32>(v8008)
  t587 = extract<31:24>(v8008)
  t588 = extract<23:16>(v8008)
  t589 = extract<15:8>(v8008)
  t590 = extract<63:56>(v8078)
  t591 = extract<55:48>(v8078)
  t592 = extract<47:40>(v8078)
  t593 = extract<39:32>(v8078)
  t594 = extract<31:24>(v8078)
  t595 = extract<23:16>(v8078)
  t596 = extract<15:8>(v8078)
  t597 = extract<63:56>(v8174)
  t598 = extract<55:48>(v8174)
  t599 = extract<47:40>(v8174)
  t600 = extract<39:32>(v8174)
  t601 = extract<31:24>(v8174)
  t602 = extract<23:16>(v8174)
  t603 = extract<15:8>(v8174)
  t604 = extract<63:56>(v8239)
  t605 = extract<55:48>(v8239)
  t606 = extract<47:40>(v8239)
  t607 = extract<39:32>(v8239)
  t608 = extract<31:24>(v8239)
  t609 = extract<23:16>(v8239)
  t610 = extract<15:8>(v8239)
  t611 = extract<63:56>(v8283)
  t612 = extract<55:48>(v8283)
  t613 = extract<47:40>(v8283)
  t614 = extract<39:32>(v8283)
  t615 = extract<31:24>(v8283)
  t616 = extract<23:16>(v8283)
  t617 = extract<15:8>(v8283)
  t618 = extract<63:56>(v8334)
  t619 = extract<55:48>(v8334)
  t620 = extract<47:40>(v8334)
  t621 = extract<39:32>(v8334)
  t622 = extract<31:24>(v8334)
  t623 = extract<23:16>(v8334)
  t624 = extract<15:8>(v8334)
  t625 = extract<63:56>(v8393)
  t626 = extract<55:48>(v8393)
  t627 = extract<47:40>(v8393)
  t628 = extract<39:32>(v8393)
  t629 = extract<31:24>(v8393)
  t630 = extract<23:16>(v8393)
  t631 = extract<15:8>(v8393)
  t632 = extract<63:56>(v8455)
  t633 = extract<55:48>(v8455)
  t634 = extract<47:40>(v8455)
  t635 = extract<39:32>(v8455)
  t636 = extract<31:24>(v8455)
  t637 = extract<23:16>(v8455)
  t638 = extract<15:8>(v8455)
  t639 = extract<63:56>(v8490)
  t640 = extract<55:48>(v8490)
  t641 = extract<47:40>(v8490)
  t642 = extract<39:32>(v8490)
  t643 = extract<31:24>(v8490)
  t644 = extract<23:16>(v8490)
  t645 = extract<15:8>(v8490)
  t646 = extract<63:56>(v8553)
  t647 = extract<55:48>(v8553)
  t648 = extract<47:40>(v8553)
  t649 = extract<39:32>(v8553)
  t650 = extract<31:24>(v8553)
  t651 = extract<23:16>(v8553)
  t652 = extract<15:8>(v8553)
  t653 = extract<63:56>(v8616)
  t654 = extract<55:48>(v8616)
  t655 = extract<47:40>(v8616)
  t656 = extract<39:32>(v8616)
  t657 = extract<31:24>(v8616)
  t658 = extract<23:16>(v8616)
  t659 = extract<15:8>(v8616)
  t660 = extract<63:56>(v8653)
  t661 = extract<55:48>(v8653)
  t662 = extract<47:40>(v8653)
  t663 = extract<39:32>(v8653)
  t664 = extract<31:24>(v8653)
  t665 = extract<23:16>(v8653)
  t666 = extract<15:8>(v8653)
  t667 = extract<63:56>(v8706)
  t668 = extract<55:48>(v8706)
  t669 = extract<47:40>(v8706)
  t670 = extract<39:32>(v8706)
  t671 = extract<31:24>(v8706)
  t672 = extract<23:16>(v8706)
  t673 = extract<15:8>(v8706)
  t674 = extract<63:56>(v8850)
  t675 = extract<55:48>(v8850)
  t676 = extract<47:40>(v8850)
  t677 = extract<39:32>(v8850)
  t678 = extract<31:24>(v8850)
  t679 = extract<23:16>(v8850)
  t680 = extract<15:8>(v8850)
  t681 = extract<7:0>(v9088)
  t682 = (0x2 * extract<7:0>(v9088))
  t683 = (0x3 * extract<7:0>(v9088))
  t684 = (0x4 * extract<7:0>(v9088))
  t685 = (0x5 * extract<7:0>(v9088))
  t686 = (0x6 * extract<7:0>(v9088))
  t687 = (0x7 * extract<7:0>(v9088))
  t688 = (0x8 * extract<7:0>(v9088))
  t689 = (0x9 * extract<7:0>(v9088))
  t690 = (0xa * extract<7:0>(v9088))
  t691 = (0xb * extract<7:0>(v9088))
  t692 = (0xc * extract<7:0>(v9088))
  t693 = (0xd * extract<7:0>(v9088))
  t694 = (0xe * extract<7:0>(v9088))
  t695 = (0xf * extract<7:0>(v9088))
  t696 = (0x10 * extract<7:0>(v9088))
  t697 = (0x11 * extract<7:0>(v9088))
  t698 = (0x12 * extract<7:0>(v9088))
  t699 = (0x13 * extract<7:0>(v9088))
  t700 = (0x14 * extract<7:0>(v9088))
  t701 = (0x15 * extract<7:0>(v9088))
  t702 = (0x16 * extract<7:0>(v9088))
  t703 = (0x17 * extract<7:0>(v9088))
  t704 = (0x18 * extract<7:0>(v9088))
  t705 = (0x19 * extract<7:0>(v9088))
  t706 = (0x1a * extract<7:0>(v9088))
  t707 = (0x1b * extract<7:0>(v9088))
  t708 = (0x1c * extract<7:0>(v9088))
  t709 = (0x1d * extract<7:0>(v9088))
  t710 = (0x1e * extract<7:0>(v9088))
  t711 = (0x1f * extract<7:0>(v9088))
  t712 = (0x20 * extract<7:0>(v9088))
  t713 = (0x21 * extract<7:0>(v9088))
  t714 = (0x22 * extract<7:0>(v9088))
  t715 = (0x23 * extract<7:0>(v9088))
  t716 = (0x24 * extract<7:0>(v9088))
  t717 = (0x25 * extract<7:0>(v9088))
  t718 = (0x26 * extract<7:0>(v9088))
  t719 = (0x27 * extract<7:0>(v9088))
  t720 = (0x28 * extract<7:0>(v9088))
  t721 = (0x29 * extract<7:0>(v9088))
  t722 = (0x2a * extract<7:0>(v9088))
  t723 = (0x2b * extract<7:0>(v9088))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019acb2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14146078d: mov rbp, rsp
    rbp = v2783;

    // 0x141460797: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414607a2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414607ae: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1414607ba: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1414607c6: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1414607e0: mov r9, rcx
    r9 = v2876;

    // 0x1414607e7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141460834: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141460847: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141460856: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141460865: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141460871: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141460880: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14146088f: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14146089e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1414608ad: mov r15, qword ptr [r12 + 0x198]
    r15 = v2729;

    // 0x1414608c8: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1414608d7: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141460907: mov rsi, rdx
    rsi = v3150;

    // 0x1414609eb: mov r12, rdx
    r12 = v3385;

    // 0x1414609f5: mov rcx, r12
    rcx = v3414;

    // 0x1414609fc: mov r15, r12
    r15 = v3414;

    // 0x141460a03: shr r15, cl
    r15 = v3429;

    // 0x141460a10: mov rax, rdx
    rax = v3385;

    // 0x141460a1a: mov rcx, rax
    rcx = v3454;

    // 0x141460a21: mov r8, rax
    r8 = v3454;

    // 0x141460a53: mov r15, rdx
    r15 = v3385;

    // 0x141460a61: mov rcx, r15
    rcx = v3543;

    // 0x141460a68: mov r12, r15
    r12 = v3543;

    // 0x141460a8d: mov r12, rax
    r12 = v3603;

    // 0x141460ae7: mov r13, rax
    r13 = v3692;

    // 0x141460b19: mov rax, qword ptr [rbp - 0x20]
    rax = v2876;

    // 0x141460b1d: mov rdi, rsi
    rdi = v3158;

    // 0x141460b24: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3179;

    // 0x141460b34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3271;

    // 0x141460b40: mov rcx, qword ptr [rbp - 8]
    rcx = v3309;

    // 0x141460b6e: mov rcx, rdx
    rcx = v3869;

    // 0x141460b75: mov r12, rdx
    r12 = v3869;

    // 0x141460b7c: shr r12, cl
    r12 = v3884;

    // 0x141460ba9: mov r14, rax
    r14 = v3940;

    // 0x141460bc2: mov rax, qword ptr [rdi + rdx]
    rax = v2952;

    // 0x141460bcd: mov rax, qword ptr [rsi + rdx]
    rax = v2952;

    // 0x141460bd8: mov rax, qword ptr [rbx + rdx]
    rax = v2952;

    // 0x141460be3: mov rax, qword ptr [r11 + rdx]
    rax = v2952;

    // 0x141460be7: mov rsi, rdx
    rsi = v3970;

    // 0x141460bf4: mov rdx, rcx
    rdx = v4026;

    // 0x141460bf7: mov rax, qword ptr [rbp - 0xb8]
    rax = v3634;

    // 0x141460bfe: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3801;

    // 0x141460c0d: mov rax, qword ptr [rbp - 8]
    rax = v3818;

    // 0x141460c1c: mov rcx, rsi
    rcx = v4013;

    // 0x141460c29: mov rax, rcx
    rax = v4078;

    // 0x141460c2c: mov rdi, rcx
    rdi = v4078;

    // 0x141460c2f: sub rax, r9
    rax = v4086;

    // 0x141460c32: mov r11, qword ptr [rbp - 0x30]
    r11 = v2891;

    // 0x141460c49: sub rcx, r9
    rcx = v4117;

    // 0x141460c4c: lea r8, [r9 + rsi]
    r8 = v4076;

    // 0x141460c50: mov r9, rdx
    r9 = v4028;

    // 0x141460c53: imul rax, rdx
    rax = v4090;

    // 0x141460c6e: mov r8, rax
    r8 = v4170;

    // 0x141460c97: mov rax, rdi
    rax = v4088;

    // 0x141460c9a: sub rax, rcx
    rax = v4222;

    // 0x141460cad: sub rdx, rcx
    rdx = v4241;

    // 0x141460cb0: add rcx, rsi
    rcx = v4076;

    // 0x141460cb3: imul rax, r9
    rax = v4224;

    // 0x141460cd2: mov rdx, rax
    rdx = v4309;

    // 0x141460cf2: mov rax, qword ptr [rbp - 0x20]
    rax = v2876;

    // 0x141460d0d: add rsi, rcx
    rsi = v4076;

    // 0x141460d10: sub rdi, rcx
    rdi = v4088;

    // 0x141460d13: mov rax, rdi
    rax = v4390;

    // 0x141460d16: imul rax, r9
    rax = v4398;

    // 0x141460d49: sub rdx, rcx
    rdx = v4462;

    // 0x141460d5f: imul rcx, r9
    rcx = v4488;

    // 0x141460d76: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3003;

    // 0x141460d7a: mov r10, rsi
    r10 = v4548;

    // 0x141460d80: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3016;

    // 0x141460d87: mov r12, r9
    r12 = v4559;

    // 0x141460d8a: and r12, rax
    r12 = t1;

    // 0x141460d94: shr r9, 0x1d
    r9 = t2;

    // 0x141460d98: and r9, rax
    r9 = t3;

    // 0x141460d9b: mov rax, r12
    rax = v4563;

    // 0x141460da9: mov r15, r12
    r15 = v4563;

    // 0x141460db0: mov r11, r15
    r11 = v4617;

    // 0x141460db7: add r11, rax
    r11 = v4600;

    // 0x141460dba: mov rcx, r9
    rcx = v4591;

    // 0x141460dc1: mov rdi, rcx
    rdi = v4640;

    // 0x141460dc8: add rdi, r11
    rdi = v4630;

    // 0x141460ddd: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2844;

    // 0x141460de4: lea r14d, [rdi + rdx]
    r14 = t4;

    // 0x141460dec: mov eax, r14d
    rax = t4;

    // 0x141460def: sub r14d, edi
    r14 = t4;

    // 0x141460df2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4527;

    // 0x141460e18: and eax, edi
    rax = t5;

    // 0x141460e1a: and r14d, edi
    r14 = t6;

    // 0x141460e1d: mov rdi, rdx
    rdi = v4679;

    // 0x141460e20: shr rdi, 0x1e
    rdi = t7;

    // 0x141460e29: seta r13b
    r13 = t8;

    // 0x141460e2d: add edi, r13d
    rdi = t9;

    // 0x141460e3c: mov rax, qword ptr [rbp - 0xa8]
    rax = v3016;

    // 0x141460e43: shr rax, 0x3a
    rax = t10;

    // 0x141460e4b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3003;

    // 0x141460e57: mov r12, r8
    r12 = v4670;

    // 0x141460e96: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2844;

    // 0x141460e9d: mov rax, r11
    rax = v4980;

    // 0x141460ea0: shr rax, 0x1d
    rax = t11;

    // 0x141460eaa: mov eax, edi
    rax = t9;

    // 0x141460eac: sub eax, r8d
    rax = t9;

    // 0x141460eaf: add eax, r12d
    rax = t9;

    // 0x141460eb2: mov ecx, eax
    rcx = t9;

    // 0x141460eb4: shl rax, 0x1e
    rax = t12;

    // 0x141460eb8: or r14, rax
    r14 = t13;

    // 0x141460ebb: mov r9, r11
    r9 = v4980;

    // 0x141460ebe: shr r9, 0x3b
    r9 = t14;

    // 0x141460ed3: and ecx, edx
    rcx = t15;

    // 0x141460edb: mov rdx, r11
    rdx = v4980;

    // 0x141460ede: shr rdx, 0x3c
    rdx = t16;

    // 0x141460eeb: sete r11b
    r11 = t17;

    // 0x141460eef: add r12d, edi
    r12 = t9;

    // 0x141460ef2: and r12d, r15d
    r12 = t18;

    // 0x141460ef5: and r13b, r11b
    r13 = t19;

    // 0x141460efb: seta sil
    rsi = t20;

    // 0x141460eff: or sil, r13b
    rsi = t21;

    // 0x141460f05: mov rcx, qword ptr [rbp - 8]
    rcx = v4141;

    // 0x141460f09: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4348;

    // 0x141460f0d: mov rcx, qword ptr [rdi + rcx]
    rcx = v2952;

    // 0x141460f15: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4280;

    // 0x141460f19: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4363;

    // 0x141460f20: mov r11, qword ptr [rdi + rcx]
    r11 = v2952;

    // 0x141460f3a: add al, dl
    rax = t22;

    // 0x141460f3c: add al, sil
    rax = t23;

    // 0x141460f3f: sub al, bl
    rax = t23;

    // 0x141460f4b: and rcx, r14
    rcx = t24;

    // 0x141460f4e: movzx eax, al
    rax = t25;

    // 0x141460f51: shl rax, 0x3c
    rax = t26;

    // 0x141460f55: or rcx, rax
    rcx = t27;

    // 0x141460f5f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4728;

    // 0x141460f6a: mov rax, rcx
    rax = v5259;

    // 0x141460f6d: sub rax, rdx
    rax = t28;

    // 0x141460f7a: add rcx, rax
    rcx = t29;

    // 0x141460f8a: mov r12, qword ptr [rbp - 0x68]
    r12 = v4440;

    // 0x141460f8e: imul rcx, r12
    rcx = v5299;

    // 0x141460f92: add rax, rcx
    rax = t30;

    // 0x141460fa6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3385;

    // 0x141460fb1: mov rcx, rsi
    rcx = v5353;

    // 0x141460fb8: mov rdx, rsi
    rdx = v5353;

    // 0x141460fe4: mov rdi, r11
    rdi = v5180;

    // 0x141460fee: mov rcx, rdi
    rcx = v5421;

    // 0x141460ff5: mov rdx, rdi
    rdx = v5421;

    // 0x141460ffc: shr rdx, cl
    rdx = v5436;

    // 0x141461009: mov r9, r11
    r9 = v5180;

    // 0x141461013: mov rcx, r9
    rcx = v5461;

    // 0x14146101a: mov rax, r9
    rax = v5461;

    // 0x141461053: mov rdi, r11
    rdi = v5180;

    // 0x14146105d: mov rcx, rdi
    rcx = v5550;

    // 0x141461064: mov r8, rdi
    r8 = v5550;

    // 0x14146109b: mov rdi, r11
    rdi = v5180;

    // 0x1414610a5: mov rcx, rdi
    rcx = v5644;

    // 0x1414610ac: mov r8, rdi
    r8 = v5644;

    // 0x1414610e1: mov r14, rax
    r14 = v5722;

    // 0x1414610f2: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2831;

    // 0x1414610f9: mov rsi, r11
    rsi = v5744;

    // 0x1414610fc: xor rsi, rdx
    rsi = t31;

    // 0x1414610ff: imul rsi, rdx
    rsi = t32;

    // 0x141461103: mov rcx, rsi
    rcx = v5755;

    // 0x141461106: shr rcx, 0x3c
    rcx = t33;

    // 0x14146110a: mov rax, rsi
    rax = v5755;

    // 0x14146110d: shr rax, 0x20
    rax = t34;

    // 0x141461111: shr rax, cl
    rax = t35;

    // 0x14146111e: mov r9, r11
    r9 = v5744;

    // 0x141461121: mov r15, r11
    r15 = v5744;

    // 0x141461124: xor r9, r8
    r9 = t36;

    // 0x141461127: imul r9, r8
    r9 = t37;

    // 0x14146112b: mov rcx, r9
    rcx = v5797;

    // 0x14146112e: shr rcx, 0x3c
    rcx = t38;

    // 0x141461132: mov r11, r9
    r11 = v5797;

    // 0x141461135: shr r11, 0x20
    r11 = t39;

    // 0x141461139: shr r11, cl
    r11 = t40;

    // 0x14146113c: xor rax, rsi
    rax = t41;

    // 0x14146113f: imul rax, rdx
    rax = t42;

    // 0x141461143: xor r11, r9
    r11 = t43;

    // 0x141461146: imul r11, r8
    r11 = t44;

    // 0x14146114a: xor r11, rax
    r11 = t45;

    // 0x141461157: xor rdx, r11
    rdx = t46;

    // 0x141461164: mov r8, r15
    r8 = v5788;

    // 0x141461167: xor r8, rsi
    r8 = t47;

    // 0x14146116a: imul r8, rsi
    r8 = t48;

    // 0x14146116e: mov rcx, r8
    rcx = v5875;

    // 0x141461171: shr rcx, 0x3c
    rcx = t49;

    // 0x141461175: mov r9, r8
    r9 = v5875;

    // 0x141461178: shr r9, 0x20
    r9 = t50;

    // 0x14146117c: shr r9, cl
    r9 = t51;

    // 0x14146117f: xor r9, r8
    r9 = t52;

    // 0x141461182: imul r9, rsi
    r9 = t53;

    // 0x141461186: xor r9, rax
    r9 = t54;

    // 0x141461193: xor rsi, r9
    rsi = t55;

    // 0x1414611a0: mov r9, r15
    r9 = v5788;

    // 0x1414611a3: xor r9, r8
    r9 = t56;

    // 0x1414611a6: imul r9, r8
    r9 = t57;

    // 0x1414611aa: mov rcx, r9
    rcx = v5942;

    // 0x1414611ad: shr rcx, 0x3c
    rcx = t58;

    // 0x1414611b1: mov r11, r9
    r11 = v5942;

    // 0x1414611b4: shr r11, 0x20
    r11 = t59;

    // 0x1414611b8: shr r11, cl
    r11 = t60;

    // 0x1414611bb: or rsi, rdx
    rsi = t61;

    // 0x1414611be: xor r11, r9
    r11 = t62;

    // 0x1414611c1: imul r11, r8
    r11 = t63;

    // 0x1414611c5: xor r11, rax
    r11 = t64;

    // 0x1414611d2: xor rcx, r11
    rcx = t65;

    // 0x1414611d9: mov r10, qword ptr [rbp - 0x18]
    r10 = v4135;

    // 0x1414611e0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2857;

    // 0x1414611f1: sub rdx, rbx
    rdx = v6022;

    // 0x1414611fc: imul rdx, r8
    rdx = v6024;

    // 0x141461203: or rcx, rsi
    rcx = t66;

    // 0x141461206: sete r8b
    r8 = t67;

    // 0x14146120a: mov r9, r8
    r9 = v6063;

    // 0x141461217: mov r8, r15
    r8 = v5788;

    // 0x14146121a: xor r8, rsi
    r8 = t68;

    // 0x14146121d: imul r8, rsi
    r8 = t69;

    // 0x141461221: mov rcx, r8
    rcx = v6078;

    // 0x141461224: shr rcx, 0x3c
    rcx = t70;

    // 0x141461228: mov r11, r8
    r11 = v6078;

    // 0x14146122b: shr r11, 0x20
    r11 = t71;

    // 0x14146122f: shr r11, cl
    r11 = t72;

    // 0x141461232: and r9d, r10d
    r9 = t73;

    // 0x141461239: xor r11, r8
    r11 = t74;

    // 0x14146123c: imul r11, rsi
    r11 = t75;

    // 0x141461240: xor r11, rax
    r11 = t76;

    // 0x141461247: add rdx, rbx
    rdx = v6045;

    // 0x14146124a: mov rax, r11
    rax = v6137;

    // 0x14146124d: sub rax, rdx
    rax = t77;

    // 0x14146125a: add r13, rax
    r13 = t78;

    // 0x14146125d: imul r13, r9
    r13 = t79;

    // 0x141461261: add r13, rdx
    r13 = t80;

    // 0x14146126e: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2960;

    // 0x141461275: mov rsi, r11
    rsi = v6197;

    // 0x141461278: xor rsi, rdx
    rsi = t81;

    // 0x14146127b: imul rsi, rdx
    rsi = t82;

    // 0x14146127f: mov rcx, rsi
    rcx = v6208;

    // 0x141461282: shr rcx, 0x3c
    rcx = t83;

    // 0x141461286: mov rax, rsi
    rax = v6208;

    // 0x141461289: shr rax, 0x20
    rax = t84;

    // 0x14146128d: shr rax, cl
    rax = t85;

    // 0x14146129a: mov r9, r11
    r9 = v6197;

    // 0x14146129d: mov r10, r11
    r10 = v6197;

    // 0x1414612a0: xor r9, r8
    r9 = t86;

    // 0x1414612a3: imul r9, r8
    r9 = t87;

    // 0x1414612a7: mov rcx, r9
    rcx = v6250;

    // 0x1414612aa: shr rcx, 0x3c
    rcx = t88;

    // 0x1414612ae: mov r11, r9
    r11 = v6250;

    // 0x1414612b1: shr r11, 0x20
    r11 = t89;

    // 0x1414612b5: shr r11, cl
    r11 = t90;

    // 0x1414612b8: xor rax, rsi
    rax = t91;

    // 0x1414612bb: imul rax, rdx
    rax = t92;

    // 0x1414612bf: xor r11, r9
    r11 = t93;

    // 0x1414612c2: imul r11, r8
    r11 = t94;

    // 0x1414612c6: xor r11, rax
    r11 = t95;

    // 0x1414612d3: xor rdx, r11
    rdx = t96;

    // 0x1414612e0: mov r8, r10
    r8 = v6241;

    // 0x1414612e3: xor r8, rsi
    r8 = t97;

    // 0x1414612e6: imul r8, rsi
    r8 = t98;

    // 0x1414612ea: mov rcx, r8
    rcx = v6328;

    // 0x1414612ed: shr rcx, 0x3c
    rcx = t99;

    // 0x1414612f1: mov r9, r8
    r9 = v6328;

    // 0x1414612f4: shr r9, 0x20
    r9 = t100;

    // 0x1414612f8: shr r9, cl
    r9 = t101;

    // 0x1414612fb: xor r9, r8
    r9 = t102;

    // 0x1414612fe: imul r9, rsi
    r9 = t103;

    // 0x141461302: xor r9, rax
    r9 = t104;

    // 0x14146130f: xor rsi, r9
    rsi = t105;

    // 0x14146131c: mov r9, r10
    r9 = v6241;

    // 0x14146131f: xor r9, r8
    r9 = t106;

    // 0x141461322: imul r9, r8
    r9 = t107;

    // 0x141461326: mov rcx, r9
    rcx = v6395;

    // 0x141461329: shr rcx, 0x3c
    rcx = t108;

    // 0x14146132d: mov r11, r9
    r11 = v6395;

    // 0x141461330: shr r11, 0x20
    r11 = t109;

    // 0x141461334: shr r11, cl
    r11 = t110;

    // 0x141461337: or rsi, rdx
    rsi = t111;

    // 0x14146133a: xor r11, r9
    r11 = t112;

    // 0x14146133d: imul r11, r8
    r11 = t113;

    // 0x141461341: xor r11, rax
    r11 = t114;

    // 0x14146134e: xor rcx, r11
    rcx = t115;

    // 0x141461351: mov r8, r12
    r8 = v5317;

    // 0x141461364: sub rbx, r13
    rbx = t116;

    // 0x14146136e: imul rbx, rdx
    rbx = v6471;

    // 0x141461372: or rcx, rsi
    rcx = t117;

    // 0x14146137a: sete cl
    rcx = t118;

    // 0x14146137d: and ecx, r8d
    rcx = t119;

    // 0x141461380: mov r12, rcx
    r12 = v6508;

    // 0x141461391: mov rsi, r10
    rsi = v6241;

    // 0x141461394: xor rsi, rdx
    rsi = t120;

    // 0x141461397: imul rsi, rdx
    rsi = t121;

    // 0x14146139b: mov rcx, rsi
    rcx = v6539;

    // 0x14146139e: shr rcx, 0x3c
    rcx = t122;

    // 0x1414613a2: mov r8, rsi
    r8 = v6539;

    // 0x1414613a5: shr r8, 0x20
    r8 = t123;

    // 0x1414613a9: shr r8, cl
    r8 = t124;

    // 0x1414613ac: xor r8, rsi
    r8 = t125;

    // 0x1414613af: imul r8, rdx
    r8 = t126;

    // 0x1414613b3: xor r8, rax
    r8 = t127;

    // 0x1414613b6: sub r8, r13
    r8 = t128;

    // 0x1414613b9: sub r8, rbx
    r8 = t129;

    // 0x1414613c6: add r9, r8
    r9 = t130;

    // 0x1414613d3: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3998;

    // 0x1414613da: mov rdx, rdi
    rdx = v6614;

    // 0x1414613e4: mov rcx, rdx
    rcx = v6625;

    // 0x1414613eb: mov rsi, rdx
    rsi = v6625;

    // 0x141461402: mov r14, rdi
    r14 = v6614;

    // 0x14146140c: mov rcx, r14
    rcx = v6672;

    // 0x141461413: mov rdx, r14
    rdx = v6672;

    // 0x141461435: mov r11, rdi
    r11 = v6614;

    // 0x14146143f: mov rcx, r11
    rcx = v6734;

    // 0x141461446: mov r14, r11
    r14 = v6734;

    // 0x141461474: imul r9, r12
    r9 = t131;

    // 0x141461478: lea r11, [rbx + r9]
    r11 = t132;

    // 0x14146147c: add r11, r13
    r11 = t133;

    // 0x14146147f: mov r10, qword ptr [rbp - 0x40]
    r10 = v2857;

    // 0x141461486: mov rax, qword ptr [rbp - 0x20]
    rax = v2876;

    // 0x141461497: sub r14, r11
    r14 = t134;

    // 0x14146149a: add r11, qword ptr [rbp - 0x100]
    r11 = t135;

    // 0x1414614ad: add r11, r14
    r11 = v6836;

    // 0x1414614c1: mov r15, rdi
    r15 = v6614;

    // 0x1414614cb: mov rcx, r15
    rcx = v6889;

    // 0x1414614d2: mov r12, r15
    r12 = v6889;

    // 0x141461504: mov r15, rax
    r15 = v6959;

    // 0x141461518: mov rcx, rdi
    rcx = v6977;

    // 0x14146151f: mov rax, rdi
    rax = v6977;

    // 0x141461537: mov rcx, rax
    rcx = v7017;

    // 0x14146153a: sub rcx, r13
    rcx = t136;

    // 0x14146153d: sub rcx, rbx
    rcx = t137;

    // 0x141461540: sub rcx, r9
    rcx = t138;

    // 0x141461543: sub rcx, r14
    rcx = v7053;

    // 0x141461550: add r13, rcx
    r13 = t139;

    // 0x14146155b: add r13, r11
    r13 = v6861;

    // 0x14146156e: mov rax, qword ptr [rbp - 0x30]
    rax = v5163;

    // 0x141461575: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2818;

    // 0x14146157c: mov r9, r14
    r9 = v7139;

    // 0x14146157f: sub r9, rax
    r9 = t140;

    // 0x141461582: mov rcx, qword ptr [rbp - 8]
    rcx = v6108;

    // 0x141461586: or rcx, qword ptr [rbp - 0x38]
    rcx = t141;

    // 0x14146158a: mov rdi, rcx
    rdi = v7153;

    // 0x141461596: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5693;

    // 0x1414615a4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3918;

    // 0x1414615bd: mov rcx, rdx
    rcx = v7204;

    // 0x1414615c0: or rcx, rdi
    rcx = t142;

    // 0x1414615c3: imul rcx, r9
    rcx = t143;

    // 0x1414615de: sub rdx, rcx
    rdx = t144;

    // 0x1414615eb: add rdi, rdx
    rdi = t145;

    // 0x1414615ee: add rax, rcx
    rax = t146;

    // 0x1414615f1: sub r9, rcx
    r9 = t147;

    // 0x1414615f4: imul rdi, qword ptr [rbp - 0x50]
    rdi = v7270;

    // 0x1414615f9: add rax, rdi
    rax = t148;

    // 0x1414615fc: sub r9, rdi
    r9 = t149;

    // 0x1414615ff: or r15, qword ptr [rbp - 0x28]
    r15 = v6844;

    // 0x141461607: mov rdx, r15
    rdx = v7314;

    // 0x14146160a: or rdx, qword ptr [rbp - 0x18]
    rdx = v6508;

    // 0x141461615: imul r9, rdx
    r9 = t150;

    // 0x141461619: add r9, rax
    r9 = t151;

    // 0x14146161c: mov eax, r14d
    rax = t152;

    // 0x14146161f: and eax, 0x61b8b4
    rax = t153;

    // 0x141461624: add eax, eax
    rax = t154;

    // 0x141461626: lea r8d, [r14 - 0x1e474c]
    r8 = t155;

    // 0x141461632: and r8d, edi
    r8 = t156;

    // 0x141461635: neg eax
    rax = t157;

    // 0x141461637: lea r15d, [r14 + rax]
    r15 = t158;

    // 0x14146163b: add r15d, 0xffe1b8b4
    r15 = t159;

    // 0x141461642: and r15d, edi
    r15 = t160;

    // 0x141461645: mov rcx, r14
    rcx = v7139;

    // 0x141461648: shr rcx, 0x18
    rcx = t161;

    // 0x14146164c: mov rdx, r14
    rdx = v7139;

    // 0x14146164f: shr rdx, 0x17
    rdx = t162;

    // 0x141461653: and edx, 0x6f8dd9
    rdx = t163;

    // 0x141461662: setb al
    rax = t164;

    // 0x14146166b: seta r11b
    r11 = t165;

    // 0x14146166f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4508;

    // 0x141461673: mov r8, qword ptr [rbp - 0x10]
    r8 = v4711;

    // 0x141461677: mov r10, qword ptr [rbp - 0x120]
    r10 = v5323;

    // 0x141461682: lea r8d, [rax + rcx]
    r8 = t166;

    // 0x141461686: add r8d, 0xffb7c6ec
    r8 = t167;

    // 0x14146168d: mov r12d, r8d
    r12 = t167;

    // 0x141461690: and r12d, edi
    r12 = t168;

    // 0x141461693: sub r8d, edx
    r8 = t169;

    // 0x141461696: sub r8d, r11d
    r8 = t170;

    // 0x141461699: and edi, r8d
    rdi = t171;

    // 0x14146169c: shl r8, 0x18
    r8 = t172;

    // 0x1414616a0: or r15, r8
    r15 = t173;

    // 0x1414616a3: lea ebx, [rax + rcx]
    rbx = t174;

    // 0x1414616a6: mov r8, r14
    r8 = v7139;

    // 0x1414616a9: shr r8, 0x30
    r8 = t175;

    // 0x1414616ad: shr r14, 0x2f
    r14 = t176;

    // 0x1414616b1: and r14d, 0x183bf
    r14 = t177;

    // 0x1414616c0: sete cl
    rcx = t178;

    // 0x1414616c3: and ecx, eax
    rcx = t179;

    // 0x1414616ce: setb al
    rax = t180;

    // 0x1414616d1: or eax, ecx
    rax = t181;

    // 0x1414616d3: add edx, r11d
    rdx = t182;

    // 0x1414616d6: neg edx
    rdx = t183;

    // 0x1414616e0: sete cl
    rcx = t184;

    // 0x1414616e3: and ecx, r11d
    rcx = t185;

    // 0x1414616eb: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2673;

    // 0x1414616f9: seta dl
    rdx = t186;

    // 0x1414616fc: or edx, ecx
    rdx = t187;

    // 0x1414616fe: add edx, r14d
    rdx = t188;

    // 0x141461701: add eax, r8d
    rax = t189;

    // 0x141461704: sub eax, edx
    rax = t190;

    // 0x141461706: add eax, 0x41df
    rax = t191;

    // 0x14146170b: shl rax, 0x30
    rax = t192;

    // 0x141461719: and r15, rcx
    r15 = t193;

    // 0x14146171c: or r15, rax
    r15 = t194;

    // 0x14146171f: mov rdi, r15
    rdi = v7784;

    // 0x14146173d: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3068;

    // 0x141461744: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3003;

    // 0x14146174f: mov r9, qword ptr [rbp - 0x108]
    r9 = v7153;

    // 0x141461756: imul rcx, r9
    rcx = t195;

    // 0x141461777: add rax, r15
    rax = v7858;

    // 0x14146177a: imul rax, r9
    rax = t196;

    // 0x141461782: imul r9, rdx
    r9 = t197;

    // 0x141461786: mov rcx, r14
    rcx = v7812;

    // 0x141461789: add rcx, r9
    rcx = t198;

    // 0x141461793: mov r13, qword ptr [rbp - 0x98]
    r13 = v5259;

    // 0x14146179a: sub r13, rcx
    r13 = t199;

    // 0x14146179d: mov r11, qword ptr [rbp - 0x50]
    r11 = v6479;

    // 0x1414617a1: imul r13, r11
    r13 = v7910;

    // 0x1414617a5: sub r15, rax
    r15 = t200;

    // 0x1414617b2: add r12, r15
    r12 = t201;

    // 0x1414617b5: imul r12, r11
    r12 = v7934;

    // 0x1414617bd: or r11, qword ptr [rbp - 8]
    r11 = t202;

    // 0x1414617c1: or r11, qword ptr [rbp - 0x18]
    r11 = t203;

    // 0x1414617c5: mov r10, qword ptr [rbp - 0x28]
    r10 = v6844;

    // 0x1414617c9: or r10, r11
    r10 = v7960;

    // 0x1414617cc: or r10, qword ptr [rbp - 0x20]
    r10 = v7969;

    // 0x1414617d0: mov rax, qword ptr [rbp - 0x80]
    rax = v7204;

    // 0x1414617d4: or r10, rax
    r10 = t204;

    // 0x1414617d7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2831;

    // 0x1414617de: mov rdx, rdi
    rdx = v7791;

    // 0x1414617e1: sub rsi, rdi
    rsi = t205;

    // 0x1414617e4: imul rsi, r10
    rsi = t206;

    // 0x1414617e8: add rsi, rdi
    rsi = t207;

    // 0x1414617eb: mov rcx, rbx
    rcx = v7698;

    // 0x1414617f2: or r11, rax
    r11 = t208;

    // 0x1414617fc: imul rsi, r11
    rsi = t209;

    // 0x141461800: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4034;

    // 0x141461807: sub r8, rsi
    r8 = t210;

    // 0x14146180a: add rsi, qword ptr [rbp - 0x148]
    rsi = t211;

    // 0x141461811: mov rdi, rsi
    rdi = v8052;

    // 0x14146181e: add rsi, rdi
    rsi = t212;

    // 0x141461821: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7314;

    // 0x141461829: add rsi, r8
    rsi = v8064;

    // 0x141461830: mov rax, rcx
    rax = v8016;

    // 0x14146183d: mov r14, qword ptr [rbp - 0x40]
    r14 = v2857;

    // 0x141461851: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2844;

    // 0x141461858: add r8, rdi
    r8 = t213;

    // 0x14146185b: imul r8, r11
    r8 = t214;

    // 0x14146185f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5163;

    // 0x141461866: sub rdi, r8
    rdi = t215;

    // 0x141461869: add r8, rsi
    r8 = t216;

    // 0x141461876: add rsi, r8
    rsi = t217;

    // 0x14146187d: add rsi, rdi
    rsi = v8162;

    // 0x141461884: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2818;

    // 0x14146188b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2960;

    // 0x141461892: sub rdi, rsi
    rdi = t218;

    // 0x141461895: imul rdi, r11
    rdi = t219;

    // 0x141461899: mov r8, qword ptr [rbp - 0x138]
    r8 = v4011;

    // 0x1414618a0: sub r8, rsi
    r8 = t220;

    // 0x1414618a3: add rsi, rdi
    rsi = t221;

    // 0x1414618a6: sub r8, rdi
    r8 = t222;

    // 0x1414618ad: add r8, rsi
    r8 = v8219;

    // 0x1414618b7: mov rdi, rcx
    rdi = v8134;

    // 0x1414618c7: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2990;

    // 0x1414618ce: sub rsi, rdi
    rsi = t223;

    // 0x1414618d1: imul rsi, r10
    rsi = t224;

    // 0x1414618d5: add rsi, rdi
    rsi = t225;

    // 0x1414618df: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7816;

    // 0x1414618e3: sub rsi, r9
    rsi = t226;

    // 0x1414618e6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7889;

    // 0x1414618ed: add rdi, r13
    rdi = t227;

    // 0x1414618f0: sub rsi, r13
    rsi = t228;

    // 0x1414618f3: imul rsi, qword ptr [rbp - 0x88]
    rsi = t229;

    // 0x1414618fb: add rsi, rdi
    rsi = t230;

    // 0x141461905: mov rsi, qword ptr [rbp - 0xf0]
    rsi = t231;

    // 0x14146190c: imul rsi, r11
    rsi = t232;

    // 0x141461910: mov r8, qword ptr [rbp - 0x130]
    r8 = v4055;

    // 0x141461917: sub r8, rsi
    r8 = t233;

    // 0x14146191a: add rsi, qword ptr [rbp - 0x158]
    rsi = t234;

    // 0x141461921: mov rdi, rsi
    rdi = v8369;

    // 0x14146192e: add rsi, rdi
    rsi = t235;

    // 0x141461935: add rsi, r8
    rsi = v8381;

    // 0x14146194c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3016;

    // 0x141461953: sub r8, rsi
    r8 = t236;

    // 0x141461960: add rdi, r8
    rdi = t237;

    // 0x141461970: imul rdi, r10
    rdi = t238;

    // 0x141461974: add r8, rdi
    r8 = t239;

    // 0x14146197e: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3029;

    // 0x141461985: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3985;

    // 0x14146198c: sub rdi, rsi
    rdi = t240;

    // 0x141461993: add rdi, rsi
    rdi = v8474;

    // 0x14146199d: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3042;

    // 0x1414619a4: sub rdi, rdx
    rdi = t241;

    // 0x1414619a7: imul rdi, r11
    rdi = t242;

    // 0x1414619ab: mov r8, qword ptr [rbp - 0x150]
    r8 = v3972;

    // 0x1414619b2: sub r8, rdx
    r8 = t243;

    // 0x1414619b5: sub r8, rdi
    r8 = t244;

    // 0x1414619bc: add r8, rdi
    r8 = v8519;

    // 0x1414619bf: add r8, rdx
    r8 = t245;

    // 0x1414619c9: imul r11, qword ptr [rbp - 0xf8]
    r11 = t246;

    // 0x1414619d1: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3741;

    // 0x1414619df: sub rdi, r11
    rdi = t247;

    // 0x1414619e2: add r11, qword ptr [rbp - 0x168]
    r11 = t248;

    // 0x1414619f3: add rsi, r11
    rsi = t249;

    // 0x1414619fa: add rsi, rdi
    rsi = v8604;

    // 0x1414619fd: mov r9, rax
    r9 = v8097;

    // 0x141461a07: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3055;

    // 0x141461a0e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5180;

    // 0x141461a15: sub rsi, rdi
    rsi = t250;

    // 0x141461a18: imul rsi, r10
    rsi = t251;

    // 0x141461a1c: add rsi, rdi
    rsi = t252;

    // 0x141461a26: mov rax, qword ptr [rbp - 0x10]
    rax = v7837;

    // 0x141461a2a: sub rdi, rax
    rdi = t253;

    // 0x141461a37: add rsi, rdi
    rsi = t254;

    // 0x141461a44: add rdi, rax
    rdi = t255;

    // 0x141461a4b: add rdi, rsi
    rdi = v8694;

    // 0x141461a5f: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2977;

    // 0x141461a69: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8729;

    // 0x141461a6e: mov rax, qword ptr [rbp - 0x70]
    rax = v6137;

    // 0x141461a72: add rax, r11
    rax = t256;

    // 0x141461a75: sub rax, rdx
    rax = t257;

    // 0x141461a82: add rsi, rax
    rsi = t258;

    // 0x141461a85: imul rsi, qword ptr [rbp - 8]
    rsi = t259;

    // 0x141461a9a: mov r10, qword ptr [rbp - 0x100]
    r10 = v2805;

    // 0x141461aa1: sub rdi, rsi
    rdi = t260;

    // 0x141461aa4: sub rdi, r10
    rdi = t261;

    // 0x141461ab1: add r8, rdi
    r8 = t262;

    // 0x141461ab7: mov rdi, r10
    rdi = v8790;

    // 0x141461aba: add rdx, rsi
    rdx = t263;

    // 0x141461ac7: add rsi, rdx
    rsi = t264;

    // 0x141461ace: add rsi, r8
    rsi = v8838;

    // 0x141461afb: add rdi, rsi
    rdi = v8893;

    // 0x141461b14: sub r15, r12
    r15 = t265;

    // 0x141461b21: add rdi, r15
    rdi = t266;

    // 0x141461b24: imul rdi, qword ptr [rbp - 0x18]
    rdi = t267;

    // 0x141461b29: sub r15, rdi
    r15 = t268;

    // 0x141461b36: add r8, r15
    r8 = t269;

    // 0x141461b3d: add rsi, r11
    rsi = v8727;

    // 0x141461b40: add rsi, qword ptr [rbp - 0x78]
    rsi = t270;

    // 0x141461b44: add rsi, r12
    rsi = t271;

    // 0x141461b47: add rsi, rdi
    rsi = t272;

    // 0x141461b4a: add rsi, r8
    rsi = v8994;

    // 0x141461b4d: add rsi, qword ptr [rbp - 0x110]
    rsi = t273;

    // 0x141461b54: lea rax, [rdx + rsi]
    rax = t274;

    // 0x141461b58: add rax, 0x142b
    rax = t275;

    // 0x141461b5e: mov r12, r9
    r12 = v8624;

    // 0x141461b68: pop rbp
    rbp = v2057;

    // 0x1403ac4ef: mov rsp, r12
    rsp = v9028;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7356;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8008;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8078;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8174;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8239;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8283;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8334;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8393;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8455;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8490;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8553;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8616;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8653;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ac4ff: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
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
    *(uint8_t*)0x7fff001fee77 = t283;
    *(uint8_t*)0x7fff001fee76 = t284;
    *(uint8_t*)0x7fff001fee75 = t285;
    *(uint8_t*)0x7fff001fee74 = t286;
    *(uint8_t*)0x7fff001fee73 = t287;
    *(uint8_t*)0x7fff001fee72 = t288;
    *(uint8_t*)0x7fff001fee71 = t289;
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
    *(uint8_t*)0x7fff001fee97 = t290;
    *(uint8_t*)0x7fff001fee96 = t291;
    *(uint8_t*)0x7fff001fee95 = t292;
    *(uint8_t*)0x7fff001fee94 = t293;
    *(uint8_t*)0x7fff001fee93 = t294;
    *(uint8_t*)0x7fff001fee92 = t295;
    *(uint8_t*)0x7fff001fee91 = t296;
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
    *(uint8_t*)0x7fff001feecf = t297;
    *(uint8_t*)0x7fff001feece = t298;
    *(uint8_t*)0x7fff001feecd = t299;
    *(uint8_t*)0x7fff001feecc = t300;
    *(uint8_t*)0x7fff001feecb = t301;
    *(uint8_t*)0x7fff001feeca = t302;
    *(uint8_t*)0x7fff001feec9 = t303;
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
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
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
    *(uint8_t*)0x7fff001fef2f = t311;
    *(uint8_t*)0x7fff001fef2e = t312;
    *(uint8_t*)0x7fff001fef2d = t313;
    *(uint8_t*)0x7fff001fef2c = t314;
    *(uint8_t*)0x7fff001fef2b = t315;
    *(uint8_t*)0x7fff001fef2a = t316;
    *(uint8_t*)0x7fff001fef29 = t317;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t318;
    *(uint8_t*)0x7fff001fef3e = t319;
    *(uint8_t*)0x7fff001fef3d = t320;
    *(uint8_t*)0x7fff001fef3c = t321;
    *(uint8_t*)0x7fff001fef3b = t322;
    *(uint8_t*)0x7fff001fef3a = t323;
    *(uint8_t*)0x7fff001fef39 = t324;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t325;
    *(uint8_t*)0x7fff001fef46 = t326;
    *(uint8_t*)0x7fff001fef45 = t327;
    *(uint8_t*)0x7fff001fef44 = t328;
    *(uint8_t*)0x7fff001fef43 = t329;
    *(uint8_t*)0x7fff001fef42 = t330;
    *(uint8_t*)0x7fff001fef41 = t331;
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
    *(uint8_t*)0x7fff001fef67 = t332;
    *(uint8_t*)0x7fff001fef66 = t333;
    *(uint8_t*)0x7fff001fef65 = t334;
    *(uint8_t*)0x7fff001fef64 = t335;
    *(uint8_t*)0x7fff001fef63 = t336;
    *(uint8_t*)0x7fff001fef62 = t337;
    *(uint8_t*)0x7fff001fef61 = t338;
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
    *(uint8_t*)0x7fff001fef97 = t339;
    *(uint8_t*)0x7fff001fef96 = t340;
    *(uint8_t*)0x7fff001fef95 = t341;
    *(uint8_t*)0x7fff001fef94 = t342;
    *(uint8_t*)0x7fff001fef93 = t343;
    *(uint8_t*)0x7fff001fef92 = t344;
    *(uint8_t*)0x7fff001fef91 = t345;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t346;
    *(uint8_t*)0x7fff001fef9e = t347;
    *(uint8_t*)0x7fff001fef9d = t348;
    *(uint8_t*)0x7fff001fef9c = t349;
    *(uint8_t*)0x7fff001fef9b = t350;
    *(uint8_t*)0x7fff001fef9a = t351;
    *(uint8_t*)0x7fff001fef99 = t352;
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
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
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

    // 0x14039410b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019acc3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019acd1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14019ace6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14146078c: push rbp
    *(uint8_t*)0x7fff001fee37 = t332;
    *(uint8_t*)0x7fff001fee36 = t333;
    *(uint8_t*)0x7fff001fee35 = t334;
    *(uint8_t*)0x7fff001fee34 = t335;
    *(uint8_t*)0x7fff001fee33 = t336;
    *(uint8_t*)0x7fff001fee32 = t337;
    *(uint8_t*)0x7fff001fee31 = t338;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14146079b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x53;
    *(uint8_t*)0x7fff001fed36 = 0xc3;
    *(uint8_t*)0x7fff001fed35 = 0xb1;
    *(uint8_t*)0x7fff001fed34 = 0x54;
    *(uint8_t*)0x7fff001fed33 = 0x3e;
    *(uint8_t*)0x7fff001fed32 = 0x47;
    *(uint8_t*)0x7fff001fed31 = 0x2d;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x1414607a7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t360;
    *(uint8_t*)0x7fff001fed56 = t361;
    *(uint8_t*)0x7fff001fed55 = t362;
    *(uint8_t*)0x7fff001fed54 = t363;
    *(uint8_t*)0x7fff001fed53 = t364;
    *(uint8_t*)0x7fff001fed52 = t365;
    *(uint8_t*)0x7fff001fed51 = t366;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x1414607b3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t367;
    *(uint8_t*)0x7fff001fed6e = t368;
    *(uint8_t*)0x7fff001fed6d = t369;
    *(uint8_t*)0x7fff001fed6c = t370;
    *(uint8_t*)0x7fff001fed6b = t371;
    *(uint8_t*)0x7fff001fed6a = t372;
    *(uint8_t*)0x7fff001fed69 = t373;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x1414607bf: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t374;
    *(uint8_t*)0x7fff001fed96 = t375;
    *(uint8_t*)0x7fff001fed95 = t376;
    *(uint8_t*)0x7fff001fed94 = t377;
    *(uint8_t*)0x7fff001fed93 = t378;
    *(uint8_t*)0x7fff001fed92 = t379;
    *(uint8_t*)0x7fff001fed91 = t380;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x1414607da: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd1bcd7f5e2d6c0f8;

    // 0x1414607e3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x1414607ef: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2891;

    // 0x14146083c: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t381;
    *(uint8_t*)0x7fff001fed5e = t382;
    *(uint8_t*)0x7fff001fed5d = t383;
    *(uint8_t*)0x7fff001fed5c = t384;
    *(uint8_t*)0x7fff001fed5b = t385;
    *(uint8_t*)0x7fff001fed5a = t386;
    *(uint8_t*)0x7fff001fed59 = t387;
    *(uint64_t*)0x7fff001fed58 = v2960;

    // 0x14146084f: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2977;

    // 0x14146085e: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t388;
    *(uint8_t*)0x7fff001fecc6 = t389;
    *(uint8_t*)0x7fff001fecc5 = t390;
    *(uint8_t*)0x7fff001fecc4 = t391;
    *(uint8_t*)0x7fff001fecc3 = t392;
    *(uint8_t*)0x7fff001fecc2 = t393;
    *(uint8_t*)0x7fff001fecc1 = t394;
    *(uint64_t*)0x7fff001fecc0 = v2990;

    // 0x14146086d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3003;

    // 0x141460879: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t395;
    *(uint8_t*)0x7fff001fed8e = t396;
    *(uint8_t*)0x7fff001fed8d = t397;
    *(uint8_t*)0x7fff001fed8c = t398;
    *(uint8_t*)0x7fff001fed8b = t399;
    *(uint8_t*)0x7fff001fed8a = t400;
    *(uint8_t*)0x7fff001fed89 = t401;
    *(uint64_t*)0x7fff001fed88 = v3016;

    // 0x141460888: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t402;
    *(uint8_t*)0x7fff001fecbe = t403;
    *(uint8_t*)0x7fff001fecbd = t404;
    *(uint8_t*)0x7fff001fecbc = t405;
    *(uint8_t*)0x7fff001fecbb = t406;
    *(uint8_t*)0x7fff001fecba = t407;
    *(uint8_t*)0x7fff001fecb9 = t408;
    *(uint64_t*)0x7fff001fecb8 = v3029;

    // 0x141460897: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t409;
    *(uint8_t*)0x7fff001fecb6 = t410;
    *(uint8_t*)0x7fff001fecb5 = t411;
    *(uint8_t*)0x7fff001fecb4 = t412;
    *(uint8_t*)0x7fff001fecb3 = t413;
    *(uint8_t*)0x7fff001fecb2 = t414;
    *(uint8_t*)0x7fff001fecb1 = t415;
    *(uint64_t*)0x7fff001fecb0 = v3042;

    // 0x1414608a6: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t416;
    *(uint8_t*)0x7fff001fecae = t417;
    *(uint8_t*)0x7fff001fecad = t418;
    *(uint8_t*)0x7fff001fecac = t419;
    *(uint8_t*)0x7fff001fecab = t420;
    *(uint8_t*)0x7fff001fecaa = t421;
    *(uint8_t*)0x7fff001feca9 = t422;
    *(uint64_t*)0x7fff001feca8 = v3055;

    // 0x1414608b5: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3068;

    // 0x1414608c1: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3081;

    // 0x1414608d0: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t423;
    *(uint8_t*)0x7fff001fed46 = t424;
    *(uint8_t*)0x7fff001fed45 = t425;
    *(uint8_t*)0x7fff001fed44 = t426;
    *(uint8_t*)0x7fff001fed43 = t427;
    *(uint8_t*)0x7fff001fed42 = t428;
    *(uint8_t*)0x7fff001fed41 = t429;
    *(uint64_t*)0x7fff001fed40 = v3094;

    // 0x1414608df: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t430;
    *(uint8_t*)0x7fff001fed3e = t431;
    *(uint8_t*)0x7fff001fed3d = t432;
    *(uint8_t*)0x7fff001fed3c = t433;
    *(uint8_t*)0x7fff001fed3b = t434;
    *(uint8_t*)0x7fff001fed3a = t435;
    *(uint8_t*)0x7fff001fed39 = t436;
    *(uint64_t*)0x7fff001fed38 = v3107;

    // 0x1414608e6: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001fec9f = 0x97;
    *(uint8_t*)0x7fff001fec9e = 0xd6;
    *(uint8_t*)0x7fff001fec9d = 0xd7;
    *(uint8_t*)0x7fff001fec9c = 0xac;
    *(uint8_t*)0x7fff001fec9b = 0xac;
    *(uint8_t*)0x7fff001fec9a = 0x92;
    *(uint8_t*)0x7fff001fec99 = 0x7b;
    *(uint64_t*)0x7fff001fec98 = v2952;

    // 0x141460927: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3179;

    // 0x141460982: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3271;

    // 0x1414609a3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3309;

    // 0x1414609b1: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3330;

    // 0x1414609e4: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141460a56: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3385;

    // 0x141460a7c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3501;

    // 0x141460a9d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x3d;
    *(uint8_t*)0x7fff001fecee = 0x51;
    *(uint8_t*)0x7fff001feced = 0x7e;
    *(uint8_t*)0x7fff001fecec = 0x3f;
    *(uint8_t*)0x7fff001feceb = 0x1a;
    *(uint8_t*)0x7fff001fecea = 0xcf;
    *(uint8_t*)0x7fff001fece9 = 0xc3;
    *(uint64_t*)0x7fff001fece8 = v3614;

    // 0x141460ab1: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3634;

    // 0x141460ab8: add qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xbd;
    *(uint8_t*)0x7fff001fed4e = 0x2f;
    *(uint8_t*)0x7fff001fed4d = 0x2e;
    *(uint8_t*)0x7fff001fed4c = 0x80;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0xad;
    *(uint8_t*)0x7fff001fed49 = 0x4f;
    *(uint64_t*)0x7fff001fed48 = 0xbd2f2e8050ad4faf;

    // 0x141460acc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xef;
    *(uint8_t*)0x7fff001fecde = 0x20;
    *(uint8_t*)0x7fff001fecdd = 0x80;
    *(uint8_t*)0x7fff001fecdc = 0x88;
    *(uint8_t*)0x7fff001fecdb = 0xc2;
    *(uint8_t*)0x7fff001fecda = 0x97;
    *(uint8_t*)0x7fff001fecd9 = 0xeb;
    *(uint64_t*)0x7fff001fecd8 = v3672;

    // 0x141460ae0: add qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t437;
    *(uint8_t*)0x7fff001fed46 = t438;
    *(uint8_t*)0x7fff001fed45 = t439;
    *(uint8_t*)0x7fff001fed44 = t440;
    *(uint8_t*)0x7fff001fed43 = t441;
    *(uint8_t*)0x7fff001fed42 = t442;
    *(uint8_t*)0x7fff001fed41 = t443;
    *(uint64_t*)0x7fff001fed40 = t231;

    // 0x141460af7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x89;
    *(uint8_t*)0x7fff001fecce = 0x5d;
    *(uint8_t*)0x7fff001feccd = 0xbf;
    *(uint8_t*)0x7fff001feccc = 0xd6;
    *(uint8_t*)0x7fff001feccb = 0x2c;
    *(uint8_t*)0x7fff001fecca = 0x36;
    *(uint8_t*)0x7fff001fecc9 = 0x91;
    *(uint64_t*)0x7fff001fecc8 = v3721;

    // 0x141460b0b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x94;
    *(uint8_t*)0x7fff001fecd6 = 0x13;
    *(uint8_t*)0x7fff001fecd5 = 0x42;
    *(uint8_t*)0x7fff001fecd4 = 0x2d;
    *(uint8_t*)0x7fff001fecd3 = 0xe0;
    *(uint8_t*)0x7fff001fecd2 = 0x26;
    *(uint8_t*)0x7fff001fecd1 = 0x9;
    *(uint64_t*)0x7fff001fecd0 = v3741;

    // 0x141460b12: add qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t444;
    *(uint8_t*)0x7fff001fed3e = t445;
    *(uint8_t*)0x7fff001fed3d = t446;
    *(uint8_t*)0x7fff001fed3c = t447;
    *(uint8_t*)0x7fff001fed3b = t448;
    *(uint8_t*)0x7fff001fed3a = t449;
    *(uint8_t*)0x7fff001fed39 = t450;
    *(uint64_t*)0x7fff001fed38 = t451;

    // 0x141460b3c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3801;

    // 0x141460b48: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3818;

    // 0x141460b52: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3840;

    // 0x141460b96: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3918;

    // 0x141460bb8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x524e5c178fe6d32e;

    // 0x141460bc6: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x97;
    *(uint8_t*)0x7fff001fece6 = 0xd6;
    *(uint8_t*)0x7fff001fece5 = 0xd7;
    *(uint8_t*)0x7fff001fece4 = 0xac;
    *(uint8_t*)0x7fff001fece3 = 0xac;
    *(uint8_t*)0x7fff001fece2 = 0x92;
    *(uint8_t*)0x7fff001fece1 = 0x7b;
    *(uint64_t*)0x7fff001fece0 = v3972;

    // 0x141460bd1: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x97;
    *(uint8_t*)0x7fff001fecf6 = 0xd6;
    *(uint8_t*)0x7fff001fecf5 = 0xd7;
    *(uint8_t*)0x7fff001fecf4 = 0xac;
    *(uint8_t*)0x7fff001fecf3 = 0xac;
    *(uint8_t*)0x7fff001fecf2 = 0x92;
    *(uint8_t*)0x7fff001fecf1 = 0x7b;
    *(uint64_t*)0x7fff001fecf0 = v3985;

    // 0x141460bdc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x97;
    *(uint8_t*)0x7fff001fed66 = 0xd6;
    *(uint8_t*)0x7fff001fed65 = 0xd7;
    *(uint8_t*)0x7fff001fed64 = 0xac;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0x92;
    *(uint8_t*)0x7fff001fed61 = 0x7b;
    *(uint64_t*)0x7fff001fed60 = v3998;

    // 0x141460bea: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x97;
    *(uint8_t*)0x7fff001fecfe = 0xd6;
    *(uint8_t*)0x7fff001fecfd = 0xd7;
    *(uint8_t*)0x7fff001fecfc = 0xac;
    *(uint8_t*)0x7fff001fecfb = 0xac;
    *(uint8_t*)0x7fff001fecfa = 0x92;
    *(uint8_t*)0x7fff001fecf9 = 0x7b;
    *(uint64_t*)0x7fff001fecf8 = v4011;

    // 0x141460c06: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x55;
    *(uint8_t*)0x7fff001fed7e = 0x5;
    *(uint8_t*)0x7fff001fed7d = 0xa6;
    *(uint8_t*)0x7fff001fed7c = 0x2c;
    *(uint8_t*)0x7fff001fed7b = 0xfd;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0xc6;
    *(uint64_t*)0x7fff001fed78 = v4034;

    // 0x141460c15: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0xd2;
    *(uint8_t*)0x7fff001fed06 = 0x6b;
    *(uint8_t*)0x7fff001fed05 = 0x8b;
    *(uint8_t*)0x7fff001fed04 = 0xae;
    *(uint8_t*)0x7fff001fed03 = 0x36;
    *(uint8_t*)0x7fff001fed02 = 0xd0;
    *(uint8_t*)0x7fff001fed01 = 0xcc;
    *(uint64_t*)0x7fff001fed00 = v4055;

    // 0x141460c5a: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4141;

    // 0x141460c8f: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3951;

    // 0x141460cb7: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4135;

    // 0x141460cbe: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4280;

    // 0x141460cfa: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4348;

    // 0x141460d02: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4363;

    // 0x141460d2a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x8e;
    *(uint8_t*)0x7fff001fedf6 = 0x2f;
    *(uint8_t*)0x7fff001fedf5 = 0x3b;
    *(uint8_t*)0x7fff001fedf4 = 0x77;
    *(uint8_t*)0x7fff001fedf3 = 0x71;
    *(uint8_t*)0x7fff001fedf2 = 0x61;
    *(uint8_t*)0x7fff001fedf1 = 0x2d;
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x141460d2e: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xae4394927d0e43e;

    // 0x141460d35: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4440;

    // 0x141460d66: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4508;

    // 0x141460d6d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4527;

    // 0x141460da2: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4600;

    // 0x141460de4: lea r14d, [rdi + rdx]
    *(bytes<0>*)<sym> = t452;

    // 0x141460dfb: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4711;

    // 0x141460e0d: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4728;

    // 0x141460e18: and eax, edi
    *(bytes<0>*)<sym> = t453;

    // 0x141460e1a: and r14d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x141460e27: cmp ebx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x141460e2d: add edi, r13d
    *(bytes<0>*)<sym> = t455;

    // 0x141460e32: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141460e68: cmp qword ptr [rbp - 0x90], r11
    *(bytes<0>*)<sym> = v4600;

    // 0x141460e7c: cmp r8, r11
    *(bytes<0>*)<sym> = v4670;

    // 0x141460ed3: and ecx, edx
    *(bytes<0>*)<sym> = t456;

    // 0x141460ee5: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t456;

    // 0x141460ef2: and r12d, r15d
    *(bytes<0>*)<sym> = t456;

    // 0x141460ef8: cmp esi, r12d
    *(bytes<0>*)<sym> = t457;

    // 0x141460f02: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141460f11: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x97;
    *(uint8_t*)0x7fff001fee06 = 0xd6;
    *(uint8_t*)0x7fff001fee05 = 0xd7;
    *(uint8_t*)0x7fff001fee04 = 0xac;
    *(uint8_t*)0x7fff001fee03 = 0xac;
    *(uint8_t*)0x7fff001fee02 = 0x92;
    *(uint8_t*)0x7fff001fee01 = 0x7b;
    *(uint64_t*)0x7fff001fee00 = v5163;

    // 0x141460f27: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141460f4e: movzx eax, al
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x141460f58: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t460;
    *(uint8_t*)0x7fff001fed9e = t461;
    *(uint8_t*)0x7fff001fed9d = t462;
    *(uint8_t*)0x7fff001fed9c = t463;
    *(uint8_t*)0x7fff001fed9b = t464;
    *(uint8_t*)0x7fff001fed9a = t465;
    *(uint8_t*)0x7fff001fed99 = t466;
    *(uint64_t*)0x7fff001fed98 = v5259;

    // 0x141460f95: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t467;
    *(uint8_t*)0x7fff001fed16 = t468;
    *(uint8_t*)0x7fff001fed15 = t469;
    *(uint8_t*)0x7fff001fed14 = t470;
    *(uint8_t*)0x7fff001fed13 = t471;
    *(uint8_t*)0x7fff001fed12 = t472;
    *(uint8_t*)0x7fff001fed11 = t473;
    *(uint64_t*)0x7fff001fed10 = v5323;

    // 0x14146104c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x97;
    *(uint8_t*)0x7fff001feda6 = 0xd6;
    *(uint8_t*)0x7fff001feda5 = 0xd7;
    *(uint8_t*)0x7fff001feda4 = 0xac;
    *(uint8_t*)0x7fff001feda3 = 0xac;
    *(uint8_t*)0x7fff001feda2 = 0x92;
    *(uint8_t*)0x7fff001feda1 = 0x7b;
    *(uint64_t*)0x7fff001feda0 = v5180;

    // 0x14146108a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5613;

    // 0x1414610cd: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xd6;
    *(uint8_t*)0x7fff001fed1e = 0x13;
    *(uint8_t*)0x7fff001fed1d = 0x44;
    *(uint8_t*)0x7fff001fed1c = 0x74;
    *(uint8_t*)0x7fff001fed1b = 0x97;
    *(uint8_t*)0x7fff001fed1a = 0x90;
    *(uint8_t*)0x7fff001fed19 = 0x8f;
    *(uint64_t*)0x7fff001fed18 = v5693;

    // 0x1414610e4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5722;

    // 0x1414611f8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6032;

    // 0x141461232: and r9d, r10d
    *(bytes<0>*)<sym> = t474;

    // 0x141461235: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t475;
    *(uint8_t*)0x7fff001fee2e = t476;
    *(uint8_t*)0x7fff001fee2d = t477;
    *(uint8_t*)0x7fff001fee2c = t478;
    *(uint8_t*)0x7fff001fee2b = t479;
    *(uint8_t*)0x7fff001fee2a = t480;
    *(uint8_t*)0x7fff001fee29 = t481;
    *(uint64_t*)0x7fff001fee28 = v6108;

    // 0x141461243: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t482;
    *(uint8_t*)0x7fff001fedc6 = t483;
    *(uint8_t*)0x7fff001fedc5 = t484;
    *(uint8_t*)0x7fff001fedc4 = t485;
    *(uint8_t*)0x7fff001fedc3 = t486;
    *(uint8_t*)0x7fff001fedc2 = t487;
    *(uint8_t*)0x7fff001fedc1 = t488;
    *(uint64_t*)0x7fff001fedc0 = v6137;

    // 0x14146136a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6479;

    // 0x14146137d: and ecx, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x141461383: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t490;
    *(uint8_t*)0x7fff001fee1e = t491;
    *(uint8_t*)0x7fff001fee1d = t492;
    *(uint8_t*)0x7fff001fee1c = t493;
    *(uint8_t*)0x7fff001fee1b = t494;
    *(uint8_t*)0x7fff001fee1a = t495;
    *(uint8_t*)0x7fff001fee19 = t496;
    *(uint64_t*)0x7fff001fee18 = v6508;

    // 0x1414614a5: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6844;

    // 0x1414614f3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x44a1499e960e666f;

    // 0x141461533: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x2f;
    *(uint8_t*)0x7fff001fedce = 0x79;
    *(uint8_t*)0x7fff001fedcd = 0x26;
    *(uint8_t*)0x7fff001fedcc = 0x46;
    *(uint8_t*)0x7fff001fedcb = 0x60;
    *(uint8_t*)0x7fff001fedca = 0x98;
    *(uint8_t*)0x7fff001fedc9 = 0x70;
    *(uint64_t*)0x7fff001fedc8 = v7017;

    // 0x141461557: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6966;

    // 0x14146155e: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t497;
    *(uint8_t*)0x7fff001fed26 = t498;
    *(uint8_t*)0x7fff001fed25 = t499;
    *(uint8_t*)0x7fff001fed24 = t500;
    *(uint8_t*)0x7fff001fed23 = t501;
    *(uint8_t*)0x7fff001fed22 = t502;
    *(uint8_t*)0x7fff001fed21 = t503;
    *(uint64_t*)0x7fff001fed20 = v7094;

    // 0x14146158d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t504;
    *(uint8_t*)0x7fff001fed2e = t505;
    *(uint8_t*)0x7fff001fed2d = t506;
    *(uint8_t*)0x7fff001fed2c = t507;
    *(uint8_t*)0x7fff001fed2b = t508;
    *(uint8_t*)0x7fff001fed2a = t509;
    *(uint8_t*)0x7fff001fed29 = t510;
    *(uint64_t*)0x7fff001fed28 = v7153;

    // 0x1414615b9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7204;

    // 0x141461603: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7314;

    // 0x14146160e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t511;
    *(uint8_t*)0x7fff001fedae = t512;
    *(uint8_t*)0x7fff001fedad = t513;
    *(uint8_t*)0x7fff001fedac = t514;
    *(uint8_t*)0x7fff001fedab = t494;
    *(uint8_t*)0x7fff001fedaa = t495;
    *(uint8_t*)0x7fff001feda9 = t496;
    *(uint64_t*)0x7fff001feda8 = v7334;

    // 0x14146161c: mov eax, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x14146161f: and eax, 0x61b8b4
    *(bytes<0>*)<sym> = t516;

    // 0x141461624: add eax, eax
    *(bytes<0>*)<sym> = t517;

    // 0x141461626: lea r8d, [r14 - 0x1e474c]
    *(bytes<0>*)<sym> = t518;

    // 0x141461632: and r8d, edi
    *(bytes<0>*)<sym> = t519;

    // 0x141461635: neg eax
    *(bytes<0>*)<sym> = t520;

    // 0x141461637: lea r15d, [r14 + rax]
    *(bytes<0>*)<sym> = t521;

    // 0x14146163b: add r15d, 0xffe1b8b4
    *(bytes<0>*)<sym> = t522;

    // 0x141461642: and r15d, edi
    *(bytes<0>*)<sym> = t523;

    // 0x141461653: and edx, 0x6f8dd9
    *(bytes<0>*)<sym> = t524;

    // 0x14146165b: cmp r8d, 0xe1b8b4
    *(bytes<0>*)<sym> = t525;

    // 0x141461668: cmp r15d, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x14146167e: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x7fff001ff00f = t527;
    *(uint8_t*)0x7fff001ff00e = t528;
    *(uint8_t*)0x7fff001ff00d = t529;
    *(uint8_t*)0x7fff001ff00c = t530;
    *(uint8_t*)0x7fff001ff00b = t531;
    *(uint8_t*)0x7fff001ff00a = t532;
    *(uint8_t*)0x7fff001ff009 = t533;
    *(uint64_t*)0x7fff001ff008 = v7490;

    // 0x141461682: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t534;

    // 0x141461686: add r8d, 0xffb7c6ec
    *(bytes<0>*)<sym> = t535;

    // 0x141461690: and r12d, edi
    *(bytes<0>*)<sym> = t536;

    // 0x141461693: sub r8d, edx
    *(bytes<0>*)<sym> = t537;

    // 0x141461696: sub r8d, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x141461699: and edi, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x1414616a3: lea ebx, [rax + rcx]
    *(bytes<0>*)<sym> = t534;

    // 0x1414616b1: and r14d, 0x183bf
    *(bytes<0>*)<sym> = t540;

    // 0x1414616ba: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t541;

    // 0x1414616c3: and ecx, eax
    *(bytes<0>*)<sym> = t542;

    // 0x1414616c7: cmp r12d, 0xb7c6ec
    *(bytes<0>*)<sym> = t543;

    // 0x1414616d1: or eax, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x1414616d3: add edx, r11d
    *(bytes<0>*)<sym> = t545;

    // 0x1414616d6: neg edx
    *(bytes<0>*)<sym> = t546;

    // 0x1414616da: test edx, 0xffffff
    *(bytes<0>*)<sym> = t547;

    // 0x1414616e3: and ecx, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x1414616e8: cmp edi, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x1414616f2: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t497;
    *(uint8_t*)0x7fff001fee46 = t498;
    *(uint8_t*)0x7fff001fee45 = t499;
    *(uint8_t*)0x7fff001fee44 = t500;
    *(uint8_t*)0x7fff001fee43 = t501;
    *(uint8_t*)0x7fff001fee42 = t502;
    *(uint8_t*)0x7fff001fee41 = t503;
    *(uint64_t*)0x7fff001fee40 = v7094;

    // 0x1414616f5: mov qword ptr [rbx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t550;
    *(uint8_t*)0x7fff001fee4e = t551;
    *(uint8_t*)0x7fff001fee4d = t552;
    *(uint8_t*)0x7fff001fee4c = t553;
    *(uint8_t*)0x7fff001fee4b = t554;
    *(uint8_t*)0x7fff001fee4a = t555;
    *(uint8_t*)0x7fff001fee49 = t556;
    *(uint64_t*)0x7fff001fee48 = v7356;

    // 0x1414616fc: or edx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x1414616fe: add edx, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x141461701: add eax, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x141461704: sub eax, edx
    *(bytes<0>*)<sym> = t560;

    // 0x141461706: add eax, 0x41df
    *(bytes<0>*)<sym> = t561;

    // 0x14146174b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x92;
    *(uint8_t*)0x7fff001fedee = 0xf4;
    *(uint8_t*)0x7fff001feded = 0xf3;
    *(uint8_t*)0x7fff001fedec = 0xae;
    *(uint8_t*)0x7fff001fedeb = 0x2a;
    *(uint8_t*)0x7fff001fedea = 0x1;
    *(uint8_t*)0x7fff001fede9 = 0xcb;
    *(uint64_t*)0x7fff001fede8 = v7816;

    // 0x14146175a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t562;
    *(uint8_t*)0x7fff001fee26 = t563;
    *(uint8_t*)0x7fff001fee25 = t564;
    *(uint8_t*)0x7fff001fee24 = t565;
    *(uint8_t*)0x7fff001fee23 = t566;
    *(uint8_t*)0x7fff001fee22 = t567;
    *(uint8_t*)0x7fff001fee21 = t568;
    *(uint64_t*)0x7fff001fee20 = v7837;

    // 0x14146177e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t569;
    *(uint8_t*)0x7fff001fedbe = t570;
    *(uint8_t*)0x7fff001fedbd = t571;
    *(uint8_t*)0x7fff001fedbc = t572;
    *(uint8_t*)0x7fff001fedbb = t573;
    *(uint8_t*)0x7fff001fedba = t574;
    *(uint8_t*)0x7fff001fedb9 = t575;
    *(uint64_t*)0x7fff001fedb8 = v7868;

    // 0x14146178c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t576;
    *(uint8_t*)0x7fff001fed86 = t577;
    *(uint8_t*)0x7fff001fed85 = t578;
    *(uint8_t*)0x7fff001fed84 = t579;
    *(uint8_t*)0x7fff001fed83 = t580;
    *(uint8_t*)0x7fff001fed82 = t581;
    *(uint8_t*)0x7fff001fed81 = t582;
    *(uint64_t*)0x7fff001fed80 = v7889;

    // 0x1414617ee: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t583;
    *(uint8_t*)0x7fff001fee76 = t584;
    *(uint8_t*)0x7fff001fee75 = t585;
    *(uint8_t*)0x7fff001fee74 = t586;
    *(uint8_t*)0x7fff001fee73 = t587;
    *(uint8_t*)0x7fff001fee72 = t588;
    *(uint8_t*)0x7fff001fee71 = t589;
    *(uint64_t*)0x7fff001fee70 = v8008;

    // 0x14146182c: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t590;
    *(uint8_t*)0x7fff001fee8e = t591;
    *(uint8_t*)0x7fff001fee8d = t592;
    *(uint8_t*)0x7fff001fee8c = t593;
    *(uint8_t*)0x7fff001fee8b = t594;
    *(uint8_t*)0x7fff001fee8a = t595;
    *(uint8_t*)0x7fff001fee89 = t596;
    *(uint64_t*)0x7fff001fee88 = v8078;

    // 0x141461880: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t597;
    *(uint8_t*)0x7fff001fee96 = t598;
    *(uint8_t*)0x7fff001fee95 = t599;
    *(uint8_t*)0x7fff001fee94 = t600;
    *(uint8_t*)0x7fff001fee93 = t601;
    *(uint8_t*)0x7fff001fee92 = t602;
    *(uint8_t*)0x7fff001fee91 = t603;
    *(uint64_t*)0x7fff001fee90 = v8174;

    // 0x1414618b0: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t604;
    *(uint8_t*)0x7fff001feece = t605;
    *(uint8_t*)0x7fff001feecd = t606;
    *(uint8_t*)0x7fff001feecc = t607;
    *(uint8_t*)0x7fff001feecb = t608;
    *(uint8_t*)0x7fff001feeca = t609;
    *(uint8_t*)0x7fff001feec9 = t610;
    *(uint64_t*)0x7fff001feec8 = v8239;

    // 0x1414618d8: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t611;
    *(uint8_t*)0x7fff001fef2e = t612;
    *(uint8_t*)0x7fff001fef2d = t613;
    *(uint8_t*)0x7fff001fef2c = t614;
    *(uint8_t*)0x7fff001fef2b = t615;
    *(uint8_t*)0x7fff001fef2a = t616;
    *(uint8_t*)0x7fff001fef29 = t617;
    *(uint64_t*)0x7fff001fef28 = v8283;

    // 0x1414618fe: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t618;
    *(uint8_t*)0x7fff001fef36 = t619;
    *(uint8_t*)0x7fff001fef35 = t620;
    *(uint8_t*)0x7fff001fef34 = t621;
    *(uint8_t*)0x7fff001fef33 = t622;
    *(uint8_t*)0x7fff001fef32 = t623;
    *(uint8_t*)0x7fff001fef31 = t624;
    *(uint64_t*)0x7fff001fef30 = v8334;

    // 0x141461938: mov qword ptr [rax + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t625;
    *(uint8_t*)0x7fff001fef3e = t626;
    *(uint8_t*)0x7fff001fef3d = t627;
    *(uint8_t*)0x7fff001fef3c = t628;
    *(uint8_t*)0x7fff001fef3b = t629;
    *(uint8_t*)0x7fff001fef3a = t630;
    *(uint8_t*)0x7fff001fef39 = t631;
    *(uint64_t*)0x7fff001fef38 = v8393;

    // 0x141461977: mov qword ptr [rax + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t632;
    *(uint8_t*)0x7fff001fef46 = t633;
    *(uint8_t*)0x7fff001fef45 = t634;
    *(uint8_t*)0x7fff001fef44 = t635;
    *(uint8_t*)0x7fff001fef43 = t636;
    *(uint8_t*)0x7fff001fef42 = t637;
    *(uint8_t*)0x7fff001fef41 = t638;
    *(uint64_t*)0x7fff001fef40 = v8455;

    // 0x141461996: mov qword ptr [rax + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t639;
    *(uint8_t*)0x7fff001fef66 = t640;
    *(uint8_t*)0x7fff001fef65 = t641;
    *(uint8_t*)0x7fff001fef64 = t642;
    *(uint8_t*)0x7fff001fef63 = t643;
    *(uint8_t*)0x7fff001fef62 = t644;
    *(uint8_t*)0x7fff001fef61 = t645;
    *(uint64_t*)0x7fff001fef60 = v8490;

    // 0x1414619c2: mov qword ptr [rax + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t646;
    *(uint8_t*)0x7fff001fef96 = t647;
    *(uint8_t*)0x7fff001fef95 = t648;
    *(uint8_t*)0x7fff001fef94 = t649;
    *(uint8_t*)0x7fff001fef93 = t650;
    *(uint8_t*)0x7fff001fef92 = t651;
    *(uint8_t*)0x7fff001fef91 = t652;
    *(uint64_t*)0x7fff001fef90 = v8553;

    // 0x141461a00: mov qword ptr [rax + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t653;
    *(uint8_t*)0x7fff001fef9e = t654;
    *(uint8_t*)0x7fff001fef9d = t655;
    *(uint8_t*)0x7fff001fef9c = t656;
    *(uint8_t*)0x7fff001fef9b = t657;
    *(uint8_t*)0x7fff001fef9a = t658;
    *(uint8_t*)0x7fff001fef99 = t659;
    *(uint64_t*)0x7fff001fef98 = v8616;

    // 0x141461a1f: mov qword ptr [rax + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
    *(uint64_t*)0x7fff001fefb0 = v8653;

    // 0x141461a4e: mov qword ptr [r9 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v8706;

    // 0x141461ad1: mov qword ptr [r9 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v8850;

    // 0x141461afe: mov qword ptr [r9 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x1f;
    *(uint64_t*)0x7fff001fefe8 = v8901;

    // 0x1403ac4f2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ac4f7;

    // 0x1403ac4ff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403ac503;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;
```
