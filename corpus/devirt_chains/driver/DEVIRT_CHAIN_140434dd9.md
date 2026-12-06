# Devirtualized pseudocode — chain driver_140434dd9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434dd9` |
| seed | `0xe6914456f1443d90` |
| insns_emulated | `3984` |
| expected_insns | `1326` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef3a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1262 |
| raw mem_writes | 6595 |
| stmts after lifting | 2813 |
| constant-only writes before fold | 1608 |
| constant-only writes after fold  | 1608 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 912 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef3c
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2805)
    t2 = (v2828 - v2811)
    t3 = (v2838 + v2830)
    t4 = (v2811 + v2805)
    t5 = (v2965 + v2961)
    t6 = (v3137 + v3402)
    t7 = (v3472 - v2805)
    t8 = (v3451 + v2820)
    t9 = (v3602 - v3610)
   t10 = (v3442 + v3474)
   t11 = (v3624 + v3610)
   t12 = (v3632 + v3640)
   t13 = concat(extract<63:8>(v3644), 0x0)
   t14 = (v4795 & v4791)
   t15 = (v4793 >> 0x18)
   t16 = (v4815 & v4791)
   t17 = zext<?>(v4947)
   t18 = (v4945 >> 0x17)
   t19 = zext<?>(v5078)
   t20 = zext<?>(v5086)
   t21 = (v5094 >> 0x18)
   t22 = concat(0x0, (((~(v5123) & ~(v5127)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v5148)
   t24 = zext<?>(v5151)
   t25 = zext<?>(v5162)
   t26 = zext<?>(v5186)
   t27 = (v5178 << 0x18)
   t28 = (v5087 | v5194)
   t29 = (v5096 >> 0x30)
   t30 = concat(0x0, (((~(v5235) & ~(v5239)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v5243)
   t32 = concat(0x0, ((v5264 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v5268)
   t34 = zext<?>(v5276)
   t35 = (v5301 >> 0x30)
   t36 = (v5395 >> 0x2f)
   t37 = zext<?>(v5512)
   t38 = zext<?>(v5521)
   t39 = (v5201 & v5538)
   t40 = (v5530 << 0x30)
   t41 = (v5540 | v5547)
   t42 = (v5554 - v5582)
   t43 = (v5600 + v5590)
   t44 = (v7012 ^ v7008)
   t45 = (v7014 * v7008)
   t46 = (v7025 >> 0x3c)
   t47 = (v7034 >> 0x20)
   t48 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
   t49 = (v7043 ^ v7021)
   t50 = (v7060 * v7008)
   t51 = (v7073 ^ v7071)
   t52 = (v7075 * v7071)
   t53 = (v7086 >> 0x3c)
   t54 = (v7095 >> 0x20)
   t55 = (v7097 >> (zext<64>(extract<7:0>(v7088)) & 0x3f))
   t56 = (v7104 ^ v7082)
   t57 = (v7111 * v7071)
   t58 = (v7118 ^ v7067)
   t59 = (v7131 ^ v7129)
   t60 = (v7135 * v7129)
   t61 = (v7146 >> 0x3c)
   t62 = (v7155 >> 0x20)
   t63 = (v7157 >> (zext<64>(extract<7:0>(v7148)) & 0x3f))
   t64 = (v7171 ^ v7122)
   t65 = (v7164 ^ v7142)
   t66 = (v7180 * v7129)
   t67 = (v7187 ^ v7067)
   t68 = (v7198 ^ v7191)
   t69 = (v7200 | v7173)
   t70 = concat(extract<63:8>(v7268), ((v7273 == 1) ? 0x1 : 0x0))
   t71 = concat(extract<63:8>(v7268), 0x0)
   t72 = (v7288 ^ v7284)
   t73 = (v7290 * v7284)
   t74 = (v7301 >> 0x3c)
   t75 = (v7310 >> 0x20)
   t76 = (v7312 >> (zext<64>(extract<7:0>(v7303)) & 0x3f))
   t77 = (v7319 ^ v7297)
   t78 = (v7326 * v7284)
   t79 = (v7333 ^ v7067)
   t80 = concat(0x0, ((v7359 == 1) ? 0x1 : 0x0))
   t81 = (v7367 ^ v7365)
   t82 = (v7369 * v7365)
   t83 = (v7380 >> 0x3c)
   t84 = (v7389 >> 0x20)
   t85 = (v7391 >> (zext<64>(extract<7:0>(v7382)) & 0x3f))
   t86 = (v7398 ^ v7376)
   t87 = (v7414 * v7365)
   t88 = (v7421 ^ v7067)
   t89 = (v7477 + v7469)
   t90 = (v7551 - v7549)
   t91 = (v7584 - v7565)
   t92 = (v7586 + v7577)
   t93 = (v7602 - v7565)
   t94 = (v7635 - v7565)
   t95 = (v7702 + v7694)
   t96 = (v7765 - v7767)
   t97 = concat(extract<63:8>(v7694), 0x1)
   t98 = (v7853 + v7767)
   t99 = (v8019 + v3020)
  t100 = (v8021 + v8015)
  t101 = (v8130 + v8124)
  t102 = (v8157 * v8159)
  t103 = (v8165 * v8159)
  t104 = zext<?>(v8173)
  t105 = zext<?>(v8181)
  t106 = zext<?>(v8186)
  t107 = (v8195 + v8161)
  t108 = zext<?>(v8220)
  t109 = zext<?>(v8223)
  t110 = zext<?>(v8231)
  t111 = zext<?>(v8239)
  t112 = (v8256 >> 0x15)
  t113 = zext<?>(v8265)
  t114 = zext<?>(v8268)
  t115 = zext<?>(v8276)
  t116 = zext<?>(v8279)
  t117 = concat(0x0, (((~(v8296) & ~(v8300)) == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (((~(v8313) & ~(v8317)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v8328)
  t120 = zext<?>(v8337)
  t121 = zext<?>(v8342)
  t122 = zext<?>(v8351)
  t123 = (v8352 << 0x15)
  t124 = (v8240 | v8362)
  t125 = zext<?>(v8376)
  t126 = zext<?>(v8384)
  t127 = (v8401 >> 0x2a)
  t128 = zext<?>(v8410)
  t129 = zext<?>(v8413)
  t130 = zext<?>(v8428)
  t131 = zext<?>(v8431)
  t132 = concat(0x0, (((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v8463)
  t134 = concat(0x0, ((v8484 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v8488)
  t136 = zext<?>(v8491)
  t137 = zext<?>(v8499)
  t138 = concat(0x0, (((~(v8516) & ~(v8520)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v8524)
  t140 = zext<?>(v8527)
  t141 = zext<?>(v8536)
  t142 = concat(0x0, ((v8557 == 1) ? 0x1 : 0x0))
  t143 = (v8561 & v8369)
  t144 = zext<?>(v8570)
  t145 = zext<?>(v8573)
  t146 = zext<?>(v8581)
  t147 = zext<?>(v8589)
  t148 = zext<?>(v8600)
  t149 = zext<?>(v8608)
  t150 = zext<?>(v8617)
  t151 = zext<?>(v8626)
  t152 = (v8618 << 0x2a)
  t153 = (v8563 | v8634)
  t154 = (v8161 >> 0x3f)
  t155 = zext<?>(v8662)
  t156 = concat(extract<63:8>(v8663), (extract<7:0>(v8655) ^ 0x1))
  t157 = concat(extract<63:8>(v8655), (extract<7:0>(v8655) | 0x1))
  t158 = concat(extract<63:8>(v8655), ((extract<7:0>(v8655) | 0x1) ^ (extract<7:0>(v8655) ^ 0x1)))
  t159 = concat(0x0, (((~(v8688) & ~(v8692)) == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((v8484 == 1) ? 0x1 : 0x0) & v8460))
  t161 = concat(0x0, ((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | (((v8484 == 1) ? 0x1 : 0x0) & v8460)))
  t162 = zext<?>(v8710)
  t163 = concat(extract<63:8>(v8663), ((v8724 == 1) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v8663), (((v8724 == 1) ? 0x1 : 0x0) & ((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | (((v8484 == 1) ? 0x1 : 0x0) & v8460))))
  t165 = concat(extract<63:8>(v8663), ((((v8724 == 1) ? 0x1 : 0x0) & ((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | (((v8484 == 1) ? 0x1 : 0x0) & v8460))) | (((~(v8688) & ~(v8692)) == 1) ? 0x1 : 0x0)))
  t166 = concat(extract<63:8>(v8663), (((((v8724 == 1) ? 0x1 : 0x0) & ((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | (((v8484 == 1) ? 0x1 : 0x0) & v8460))) | (((~(v8688) & ~(v8692)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8655) | 0x1) ^ (extract<7:0>(v8655) ^ 0x1))))
  t167 = concat(extract<63:8>(v8811), (((~(v8751) & ~(v8755)) == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, (((v8557 == 1) ? 0x1 : 0x0) & v8325))
  t169 = concat(0x0, ((((~(v8516) & ~(v8520)) == 1) ? 0x1 : 0x0) | (((v8557 == 1) ? 0x1 : 0x0) & v8325)))
  t170 = zext<?>(v8840)
  t171 = zext<?>(v8849)
  t172 = concat(extract<63:8>(v8850), ((v8863 == 1) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v8850), (((v8863 == 1) ? 0x1 : 0x0) & ((((~(v8516) & ~(v8520)) == 1) ? 0x1 : 0x0) | (((v8557 == 1) ? 0x1 : 0x0) & v8325))))
  t174 = concat(extract<63:8>(v8850), ((((v8863 == 1) ? 0x1 : 0x0) & ((((~(v8516) & ~(v8520)) == 1) ? 0x1 : 0x0) | (((v8557 == 1) ? 0x1 : 0x0) & v8325))) | (((~(v8751) & ~(v8755)) == 1) ? 0x1 : 0x0)))
  t175 = concat(extract<63:8>(v8850), (((((v8863 == 1) ? 0x1 : 0x0) & ((((~(v8516) & ~(v8520)) == 1) ? 0x1 : 0x0) | (((v8557 == 1) ? 0x1 : 0x0) & v8325))) | (((~(v8751) & ~(v8755)) == 1) ? 0x1 : 0x0)) ^ (((((v8724 == 1) ? 0x1 : 0x0) & ((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | (((v8484 == 1) ? 0x1 : 0x0) & v8460))) | (((~(v8688) & ~(v8692)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8655) | 0x1) ^ (extract<7:0>(v8655) ^ 0x1)))))
  t176 = zext<?>(v8889)
  t177 = (v8890 << 0x3f)
  t178 = ((extract<0:0>((v8641 >> 0x3f)) == 0) ? v8641 : (v8641 & (v8641 - 0x8000000000000000)))
  t179 = (v8900 | v8892)
  t180 = (v8909 - v8902)
  t181 = (v8919 + v8902)
  t182 = (v8962 + v5554)
  t183 = (v9083 - v9079)
  t184 = concat(extract<63:8>(v9144), 0x0)
  t185 = (v9150 * v9142)
  t186 = (v9142 - v9148)
  t187 = (v9152 - v9148)
  t188 = (v9148 + v9171)
  t189 = (v9175 - v9171)
  t190 = (v9156 - v9171)
  t191 = (v9308 + v9310)
  t192 = (v9310 + v3020)
  t193 = (v9485 - v9459)
  t194 = (v9505 + v9503)
  t195 = (v9868 * v9866)
  t196 = (v9874 >> 0x20)
  t197 = (v9883 >> 0x3c)
  t198 = (v9876 >> (zext<64>(extract<7:0>(v9885)) & 0x3f))
  t199 = (v9892 ^ v9870)
  t200 = (v9899 * v9866)
  t201 = (v9906 ^ v9864)
  t202 = (v9917 * v9910)
  t203 = (v9923 ^ v9864)
  t204 = (v9925 ^ v9919)
  t205 = (v9939 * v9910)
  t206 = (v9945 ^ v9941)
  t207 = (v9954 * v9910)
  t208 = (v9960 - v9956)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2403)
  t273 = extract<55:48>(v2403)
  t274 = extract<47:40>(v2403)
  t275 = extract<39:32>(v2403)
  t276 = extract<31:24>(v2403)
  t277 = extract<23:16>(v2403)
  t278 = extract<15:8>(v2403)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2981)
  t294 = extract<55:48>(v2981)
  t295 = extract<47:40>(v2981)
  t296 = extract<39:32>(v2981)
  t297 = extract<31:24>(v2981)
  t298 = extract<23:16>(v2981)
  t299 = extract<15:8>(v2981)
  t300 = extract<63:56>(v2994)
  t301 = extract<55:48>(v2994)
  t302 = extract<47:40>(v2994)
  t303 = extract<39:32>(v2994)
  t304 = extract<31:24>(v2994)
  t305 = extract<23:16>(v2994)
  t306 = extract<15:8>(v2994)
  t307 = extract<63:56>(v3020)
  t308 = extract<55:48>(v3020)
  t309 = extract<47:40>(v3020)
  t310 = extract<39:32>(v3020)
  t311 = extract<31:24>(v3020)
  t312 = extract<23:16>(v3020)
  t313 = extract<15:8>(v3020)
  t314 = extract<63:56>(v3033)
  t315 = extract<55:48>(v3033)
  t316 = extract<47:40>(v3033)
  t317 = extract<39:32>(v3033)
  t318 = extract<31:24>(v3033)
  t319 = extract<23:16>(v3033)
  t320 = extract<15:8>(v3033)
  t321 = extract<63:56>(v3072)
  t322 = extract<55:48>(v3072)
  t323 = extract<47:40>(v3072)
  t324 = extract<39:32>(v3072)
  t325 = extract<31:24>(v3072)
  t326 = extract<23:16>(v3072)
  t327 = extract<15:8>(v3072)
  t328 = extract<63:56>(v3098)
  t329 = extract<55:48>(v3098)
  t330 = extract<47:40>(v3098)
  t331 = extract<39:32>(v3098)
  t332 = extract<31:24>(v3098)
  t333 = extract<23:16>(v3098)
  t334 = extract<15:8>(v3098)
  t335 = extract<63:56>(v3111)
  t336 = extract<55:48>(v3111)
  t337 = extract<47:40>(v3111)
  t338 = extract<39:32>(v3111)
  t339 = extract<31:24>(v3111)
  t340 = extract<23:16>(v3111)
  t341 = extract<15:8>(v3111)
  t342 = extract<63:56>(v3124)
  t343 = extract<55:48>(v3124)
  t344 = extract<47:40>(v3124)
  t345 = extract<39:32>(v3124)
  t346 = extract<31:24>(v3124)
  t347 = extract<23:16>(v3124)
  t348 = extract<15:8>(v3124)
  t349 = extract<63:56>(v3421)
  t350 = extract<55:48>(v3421)
  t351 = extract<47:40>(v3421)
  t352 = extract<39:32>(v3421)
  t353 = extract<31:24>(v3421)
  t354 = extract<23:16>(v3421)
  t355 = extract<15:8>(v3421)
  t356 = extract<63:56>(v2805)
  t357 = extract<55:48>(v2805)
  t358 = extract<47:40>(v2805)
  t359 = extract<39:32>(v2805)
  t360 = extract<31:24>(v2805)
  t361 = extract<23:16>(v2805)
  t362 = extract<15:8>(v2805)
  t363 = extract<63:56>(v4822)
  t364 = extract<55:48>(v4822)
  t365 = extract<47:40>(v4822)
  t366 = extract<39:32>(v4822)
  t367 = extract<31:24>(v4822)
  t368 = extract<23:16>(v4822)
  t369 = extract<15:8>(v4822)
  t370 = extract<63:56>(v4797)
  t371 = extract<55:48>(v4797)
  t372 = extract<47:40>(v4797)
  t373 = extract<39:32>(v4797)
  t374 = extract<31:24>(v4797)
  t375 = extract<23:16>(v4797)
  t376 = extract<15:8>(v4797)
  t377 = extract<31:0>(v4945)
  t378 = (v4947 & 0xffffff)
  t379 = -(v5078)
  t380 = extract<31:0>(v5098)
  t381 = (v5148 + extract<31:0>(v5129))
  t382 = (v5151 & 0xffffff)
  t383 = (0xffffff & v5151)
  t384 = extract<63:56>(v5208)
  t385 = extract<55:48>(v5208)
  t386 = extract<47:40>(v5208)
  t387 = extract<39:32>(v5208)
  t388 = extract<31:24>(v5208)
  t389 = extract<23:16>(v5208)
  t390 = extract<15:8>(v5208)
  t391 = -(v5162)
  t392 = (extract<31:0>(v5098) + extract<31:0>(v5129))
  t393 = (v5243 & 0xffffff)
  t394 = (extract<31:0>(v5266) & extract<31:0>(v5129))
  t395 = (v5268 | extract<31:0>(v5241))
  t396 = extract<31:0>(v5208)
  t397 = (v5512 + v5276)
  t398 = extract<63:56>(v5554)
  t399 = extract<55:48>(v5554)
  t400 = extract<47:40>(v5554)
  t401 = extract<39:32>(v5554)
  t402 = extract<31:24>(v5554)
  t403 = extract<23:16>(v5554)
  t404 = extract<15:8>(v5554)
  t405 = (v7337 - v7344)
  t406 = extract<63:56>(v7425)
  t407 = extract<55:48>(v7425)
  t408 = extract<47:40>(v7425)
  t409 = extract<39:32>(v7425)
  t410 = extract<31:24>(v7425)
  t411 = extract<23:16>(v7425)
  t412 = extract<15:8>(v7425)
  t413 = extract<63:56>(v7739)
  t414 = extract<55:48>(v7739)
  t415 = extract<47:40>(v7739)
  t416 = extract<39:32>(v7739)
  t417 = extract<31:24>(v7739)
  t418 = extract<23:16>(v7739)
  t419 = extract<15:8>(v7739)
  t420 = extract<63:56>(v7870)
  t421 = extract<55:48>(v7870)
  t422 = extract<47:40>(v7870)
  t423 = extract<39:32>(v7870)
  t424 = extract<31:24>(v7870)
  t425 = extract<23:16>(v7870)
  t426 = extract<15:8>(v7870)
  t427 = extract<63:56>(v8138)
  t428 = extract<55:48>(v8138)
  t429 = extract<47:40>(v8138)
  t430 = extract<39:32>(v8138)
  t431 = extract<31:24>(v8138)
  t432 = extract<23:16>(v8138)
  t433 = extract<15:8>(v8138)
  t434 = (0x686a7f93 | extract<31:0>(v8161))
  t435 = extract<31:0>((v7631 + v8161))
  t436 = (v8181 - v8173)
  t437 = extract<63:56>(v8199)
  t438 = extract<55:48>(v8199)
  t439 = extract<47:40>(v8199)
  t440 = extract<39:32>(v8199)
  t441 = extract<31:24>(v8199)
  t442 = extract<23:16>(v8199)
  t443 = extract<15:8>(v8199)
  t444 = extract<31:0>(v8161)
  t445 = (v8220 & 0x1fffff)
  t446 = (v8181 & 0x1fffff)
  t447 = (v8186 & 0x1fffff)
  t448 = extract<31:0>(v8258)
  t449 = (v8265 & 0x1fffff)
  t450 = extract<31:0>((v8249 + v8258))
  t451 = (extract<31:0>(v8258) | 0x2941b343)
  t452 = (v8223 - v8231)
  t453 = (v8239 - v8231)
  t454 = extract<31:0>(v8319)
  t455 = (v8276 + extract<31:0>(v8302))
  t456 = extract<31:0>(v8302)
  t457 = (v8328 - v8279)
  t458 = (v8342 - extract<31:0>(v8319))
  t459 = (v8328 & 0x1fffff)
  t460 = (v8351 & 0x1fffff)
  t461 = extract<31:0>(v8403)
  t462 = (v8410 & 0x1fffff)
  t463 = extract<31:24>(v8413)
  t464 = extract<23:16>(v8413)
  t465 = extract<15:8>(v8413)
  t466 = extract<31:0>((v8403 + v8394))
  t467 = (extract<31:0>(v8403) | 0x27e94a)
  t468 = (v8268 - v8376)
  t469 = (0x2941b343 + v8337)
  t470 = (v8463 & 0x1fffff)
  t471 = extract<31:0>(v8486)
  t472 = (v8488 & v8337)
  t473 = (v8491 | extract<31:0>(v8454))
  t474 = (v8384 - v8376)
  t475 = (v8279 + v8524)
  t476 = -(v8527)
  t477 = (v8536 & 0x1fffff)
  t478 = extract<31:0>(v8559)
  t479 = (v8570 & v8524)
  t480 = (v8573 | extract<31:0>(v8522))
  t481 = (v8428 + v8499)
  t482 = (v8589 & 0x1fffff)
  t483 = (v8589 - v8431)
  t484 = (v8608 - v8581)
  t485 = (0x1fffff & v8617)
  t486 = extract<31:0>(v8655)
  t487 = (v8413 - v8600)
  t488 = (v8499 + 0x27e94a)
  t489 = (v8710 & 0x1fffff)
  t490 = (v8626 - v8600)
  t491 = extract<63:56>(v8772)
  t492 = extract<55:48>(v8772)
  t493 = extract<47:40>(v8772)
  t494 = extract<39:32>(v8772)
  t495 = extract<31:24>(v8772)
  t496 = extract<23:16>(v8772)
  t497 = extract<15:8>(v8772)
  t498 = extract<63:56>(v8785)
  t499 = extract<55:48>(v8785)
  t500 = extract<47:40>(v8785)
  t501 = extract<39:32>(v8785)
  t502 = extract<31:24>(v8785)
  t503 = extract<23:16>(v8785)
  t504 = extract<15:8>(v8785)
  t505 = extract<63:56>(v8798)
  t506 = extract<55:48>(v8798)
  t507 = extract<47:40>(v8798)
  t508 = extract<39:32>(v8798)
  t509 = extract<31:24>(v8798)
  t510 = extract<23:16>(v8798)
  t511 = extract<15:8>(v8798)
  t512 = extract<63:56>(v8811)
  t513 = extract<55:48>(v8811)
  t514 = extract<47:40>(v8811)
  t515 = extract<39:32>(v8811)
  t516 = extract<31:24>(v8811)
  t517 = extract<23:16>(v8811)
  t518 = extract<15:8>(v8811)
  t519 = (v8581 + v8431)
  t520 = -(v8840)
  t521 = (v8849 & 0x1fffff)
  t522 = (((((v8863 == 1) ? 0x1 : 0x0) & ((((~(v8516) & ~(v8520)) == 1) ? 0x1 : 0x0) | (((v8557 == 1) ? 0x1 : 0x0) & v8325))) | (((~(v8751) & ~(v8755)) == 1) ? 0x1 : 0x0)) ^ (((((v8724 == 1) ? 0x1 : 0x0) & ((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | (((v8484 == 1) ? 0x1 : 0x0) & v8460))) | (((~(v8688) & ~(v8692)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8655) | 0x1) ^ (extract<7:0>(v8655) ^ 0x1))))
  t523 = zext<?>(v8888)
  t524 = extract<63:56>(v8923)
  t525 = extract<55:48>(v8923)
  t526 = extract<47:40>(v8923)
  t527 = extract<39:32>(v8923)
  t528 = extract<31:24>(v8923)
  t529 = extract<23:16>(v8923)
  t530 = extract<15:8>(v8923)
  t531 = extract<63:56>(v9233)
  t532 = extract<55:48>(v9233)
  t533 = extract<47:40>(v9233)
  t534 = extract<39:32>(v9233)
  t535 = extract<31:24>(v9233)
  t536 = extract<23:16>(v9233)
  t537 = extract<15:8>(v9233)
  t538 = extract<63:56>(v9289)
  t539 = extract<55:48>(v9289)
  t540 = extract<47:40>(v9289)
  t541 = extract<39:32>(v9289)
  t542 = extract<31:24>(v9289)
  t543 = extract<23:16>(v9289)
  t544 = extract<15:8>(v9289)
  t545 = extract<63:56>(v9760)
  t546 = extract<55:48>(v9760)
  t547 = extract<47:40>(v9760)
  t548 = extract<39:32>(v9760)
  t549 = extract<31:24>(v9760)
  t550 = extract<23:16>(v9760)
  t551 = extract<15:8>(v9760)
  t552 = extract<63:56>(v9792)
  t553 = extract<55:48>(v9792)
  t554 = extract<47:40>(v9792)
  t555 = extract<39:32>(v9792)
  t556 = extract<31:24>(v9792)
  t557 = extract<23:16>(v9792)
  t558 = extract<15:8>(v9792)
  t559 = extract<63:56>(v9790)
  t560 = extract<55:48>(v9790)
  t561 = extract<47:40>(v9790)
  t562 = extract<39:32>(v9790)
  t563 = extract<31:24>(v9790)
  t564 = extract<23:16>(v9790)
  t565 = extract<15:8>(v9790)
  t566 = extract<7:0>(v9956)
  t567 = (0x2 * extract<7:0>(v9956))
  t568 = (0x3 * extract<7:0>(v9956))
  t569 = (0x4 * extract<7:0>(v9956))
  t570 = (0x5 * extract<7:0>(v9956))
  t571 = (0x6 * extract<7:0>(v9956))
  t572 = (0x7 * extract<7:0>(v9956))
  t573 = (0x8 * extract<7:0>(v9956))
  t574 = (0x9 * extract<7:0>(v9956))
  t575 = (0xa * extract<7:0>(v9956))
  t576 = (0xb * extract<7:0>(v9956))
  t577 = (0xc * extract<7:0>(v9956))
  t578 = (0xd * extract<7:0>(v9956))
  t579 = (0xe * extract<7:0>(v9956))
  t580 = (0xf * extract<7:0>(v9956))
  t581 = (0x10 * extract<7:0>(v9956))
  t582 = (0x11 * extract<7:0>(v9956))
  t583 = (0x12 * extract<7:0>(v9956))
  t584 = (0x13 * extract<7:0>(v9956))
  t585 = (0x14 * extract<7:0>(v9956))
  t586 = (0x15 * extract<7:0>(v9956))
  t587 = (0x16 * extract<7:0>(v9956))
  t588 = (0x17 * extract<7:0>(v9956))
  t589 = (0x18 * extract<7:0>(v9956))
  t590 = (0x19 * extract<7:0>(v9956))
  t591 = (0x1a * extract<7:0>(v9956))
  t592 = (0x1b * extract<7:0>(v9956))
  t593 = (0x1c * extract<7:0>(v9956))
  t594 = (0x1d * extract<7:0>(v9956))
  t595 = (0x1e * extract<7:0>(v9956))
  t596 = (0x1f * extract<7:0>(v9956))
  t597 = (0x20 * extract<7:0>(v9956))
  t598 = (0x21 * extract<7:0>(v9956))
  t599 = (0x22 * extract<7:0>(v9956))
  t600 = (0x23 * extract<7:0>(v9956))
  t601 = (0x24 * extract<7:0>(v9956))
  t602 = (0x25 * extract<7:0>(v9956))
  t603 = (0x26 * extract<7:0>(v9956))
  t604 = (0x27 * extract<7:0>(v9956))
  t605 = (0x28 * extract<7:0>(v9956))
  t606 = (0x29 * extract<7:0>(v9956))
  t607 = (0x2a * extract<7:0>(v9956))
  t608 = (0x2b * extract<7:0>(v9956))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d9443a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427e9c3c: mov rbp, rsp
    rbp = v2770;

    // 0x1427e9c46: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427e9c51: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1427e9c59: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1427e9c75: sub r10, rbx
    r10 = t1;

    // 0x1427e9c78: mov rdx, r10
    rdx = v2820;

    // 0x1427e9c7b: sub rdx, rax
    rdx = t2;

    // 0x1427e9c88: add rcx, rdx
    rcx = t3;

    // 0x1427e9caf: mov r9, rsi
    r9 = v2879;

    // 0x1427e9ce8: or r8, r9
    r8 = v2941;

    // 0x1427e9ceb: imul rcx, r8
    rcx = v2840;

    // 0x1427e9cef: add rax, rbx
    rax = t4;

    // 0x1427e9cf2: add rax, rcx
    rax = t5;

    // 0x1427e9cf5: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1427e9d01: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1427e9d16: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1427e9d22: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1427e9d2e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1427e9d3a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1427e9d46: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1427e9d55: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1427e9d64: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1427e9d73: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1427e9d82: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1427e9d8e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1427e9dae: mov r9, rax
    r9 = v3141;

    // 0x1427e9db1: mov r14, rax
    r14 = v3141;

    // 0x1427e9db4: xor r9, rdx
    r9 = v3143;

    // 0x1427e9dbb: mov rcx, r9
    rcx = v3156;

    // 0x1427e9dc2: mov rax, r9
    rax = v3156;

    // 0x1427e9dc9: shr rax, cl
    rax = v3171;

    // 0x1427e9dd9: mov r11, r14
    r11 = v3147;

    // 0x1427e9ddc: xor r11, r9
    r11 = v3192;

    // 0x1427e9de3: mov rcx, r11
    rcx = v3203;

    // 0x1427e9dea: mov rdi, r11
    rdi = v3203;

    // 0x1427e9e0c: mov r9, r14
    r9 = v3147;

    // 0x1427e9e0f: mov r15, r14
    r15 = v3147;

    // 0x1427e9e16: xor r9, rdx
    r9 = v3254;

    // 0x1427e9e1d: mov rcx, r9
    rcx = v3278;

    // 0x1427e9e24: mov r11, r9
    r11 = v3278;

    // 0x1427e9e3b: mov r14, rcx
    r14 = v3309;

    // 0x1427e9e60: mov r11, rax
    r11 = v3360;

    // 0x1427e9e92: add rsi, rcx
    rsi = t6;

    // 0x1427e9ec8: mov rsi, rbx
    rsi = v2805;

    // 0x1427e9ed2: sub r9, rbx
    r9 = t7;

    // 0x1427e9ed7: mov rcx, r11
    rcx = v3367;

    // 0x1427e9eda: or rcx, r14
    rcx = v3316;

    // 0x1427e9eea: mov r14, r15
    r14 = v3258;

    // 0x1427e9eed: xor r14, r11
    r14 = v3513;

    // 0x1427e9ef4: mov rcx, r14
    rcx = v3524;

    // 0x1427e9efb: mov r15, r14
    r15 = v3524;

    // 0x1427e9f2d: add rdx, r10
    rdx = t8;

    // 0x1427e9f30: imul r9, rcx
    r9 = v3487;

    // 0x1427e9f34: mov rdi, rcx
    rdi = v3595;

    // 0x1427e9f37: sub rdx, r9
    rdx = t9;

    // 0x1427e9f3a: add rax, rsi
    rax = t10;

    // 0x1427e9f3d: add rax, r9
    rax = t11;

    // 0x1427e9f40: imul rdx, r8
    rdx = v3616;

    // 0x1427e9f44: add rax, rdx
    rax = t12;

    // 0x1427e9f51: mov al, byte ptr [rcx + rax]
    rax = t13;

    // 0x1427e9f64: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3046;

    // 0x1427e9f80: imul rdx, rdi
    rdx = v3689;

    // 0x1427e9f94: imul rcx, r8
    rcx = v3724;

    // 0x1427e9fbc: mov rcx, r12
    rcx = v3671;

    // 0x1427e9fcf: mov rcx, rsi
    rcx = v3669;

    // 0x1427e9fe5: imul rdx, rdi
    rdx = v3785;

    // 0x1427ea001: sub rax, rsi
    rax = v3842;

    // 0x1427ea016: add rdx, rsi
    rdx = v3850;

    // 0x1427ea02c: lea rax, [rdx + rbp]
    rax = v2782;

    // 0x1427ea04b: mov rsi, r8
    rsi = v3762;

    // 0x1427ea074: mov r10, r8
    r10 = v3762;

    // 0x1427ea07b: mov rsi, r10
    rsi = v4010;

    // 0x1427ea0bb: mov r15, r10
    r15 = v4010;

    // 0x1427ea0c5: mov r9, r10
    r9 = v4010;

    // 0x1427ea15a: mov r11, r13
    r11 = v2807;

    // 0x1427ea15d: mov r13, qword ptr [rbp - 0x78]
    r13 = v3059;

    // 0x1427ea16b: mov rax, rcx
    rax = v4366;

    // 0x1427ea16e: mov rsi, rcx
    rsi = v4366;

    // 0x1427ea191: imul rcx, rax
    rcx = v4388;

    // 0x1427ea1bf: imul rcx, rax
    rcx = v4468;

    // 0x1427ea20a: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4526;

    // 0x1427ea212: mov r8, qword ptr [rbp - 0x28]
    r8 = v2911;

    // 0x1427ea227: lea rdx, [r9 + rax]
    rdx = v4536;

    // 0x1427ea250: sub rcx, rsi
    rcx = v4617;

    // 0x1427ea264: add r9, rax
    r9 = v4647;

    // 0x1427ea267: add r9, rsi
    r9 = v4655;

    // 0x1427ea26e: add r9, rdx
    r9 = v4663;

    // 0x1427ea2aa: add rsi, rax
    rsi = v4696;

    // 0x1427ea2d6: mov r9, qword ptr [rbp - 0x30]
    r9 = v3033;

    // 0x1427ea2da: mov rdx, r9
    rdx = v4793;

    // 0x1427ea2dd: and rdx, rax
    rdx = t14;

    // 0x1427ea2e0: mov r8, qword ptr [rbp - 0x88]
    r8 = v3085;

    // 0x1427ea2e7: mov r13, r8
    r13 = v4804;

    // 0x1427ea2ed: shr r9, 0x18
    r9 = t15;

    // 0x1427ea2f1: and r9, rax
    r9 = t16;

    // 0x1427ea309: mov rax, r13
    rax = v4808;

    // 0x1427ea317: mov rsi, rax
    rsi = v4878;

    // 0x1427ea325: mov rax, r13
    rax = v4895;

    // 0x1427ea32c: mov rdi, r8
    rdi = v4847;

    // 0x1427ea333: mov rcx, rdi
    rcx = v4910;

    // 0x1427ea33a: add rcx, rsi
    rcx = v4882;

    // 0x1427ea33d: mov rdx, rcx
    rdx = v4923;

    // 0x1427ea340: add rcx, rax
    rcx = v4901;

    // 0x1427ea343: mov r14, rcx
    r14 = v4933;

    // 0x1427ea348: mov rax, qword ptr [rbp - 0x80]
    rax = v3124;

    // 0x1427ea34c: lea r15d, [rcx + rax]
    r15 = t17;

    // 0x1427ea354: mov r11d, r15d
    r11 = t17;

    // 0x1427ea357: sub r15d, ecx
    r15 = t17;

    // 0x1427ea367: mov rcx, rax
    rcx = v4945;

    // 0x1427ea36a: shr rax, 0x17
    rax = t18;

    // 0x1427ea36e: mov r12, r14
    r12 = v4977;

    // 0x1427ea378: mov rax, qword ptr [rbp - 0x20]
    rax = v2879;

    // 0x1427ea37c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4332;

    // 0x1427ea384: add rsi, qword ptr [rbp - 0x58]
    rsi = v4295;

    // 0x1427ea3a2: and r11d, esi
    r11 = t19;

    // 0x1427ea3a5: and r15d, esi
    r15 = t20;

    // 0x1427ea3a8: mov rax, rcx
    rax = v4984;

    // 0x1427ea3ab: mov r9, rcx
    r9 = v4984;

    // 0x1427ea3ae: shr rax, 0x18
    rax = t21;

    // 0x1427ea3b2: mov r10, r14
    r10 = v4977;

    // 0x1427ea3be: seta cl
    rcx = t22;

    // 0x1427ea3c9: lea edx, [r10 + rax]
    rdx = t23;

    // 0x1427ea3cd: add edx, ecx
    rdx = t24;

    // 0x1427ea3cf: mov r11d, edx
    r11 = t24;

    // 0x1427ea3d2: and r11d, esi
    r11 = t25;

    // 0x1427ea3d5: sub edx, r12d
    rdx = t24;

    // 0x1427ea3d8: sub edx, ebx
    rdx = t24;

    // 0x1427ea3da: and esi, edx
    rsi = t26;

    // 0x1427ea3dc: shl rdx, 0x18
    rdx = t27;

    // 0x1427ea3e0: or r15, rdx
    r15 = t28;

    // 0x1427ea3e3: shr r9, 0x30
    r9 = t29;

    // 0x1427ea3f3: seta dl
    rdx = t30;

    // 0x1427ea3f6: add eax, ecx
    rax = t31;

    // 0x1427ea400: sete r10b
    r10 = t32;

    // 0x1427ea404: and r10d, ecx
    r10 = t33;

    // 0x1427ea407: or r10d, edx
    r10 = t34;

    // 0x1427ea412: mov rax, qword ptr [rbp - 0x88]
    rax = v3085;

    // 0x1427ea424: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3033;

    // 0x1427ea428: shr rcx, 0x30
    rcx = t35;

    // 0x1427ea43e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5051;

    // 0x1427ea45e: mov rax, qword ptr [rbp - 0x80]
    rax = v3124;

    // 0x1427ea462: shr rax, 0x2f
    rax = t36;

    // 0x1427ea470: mov rax, qword ptr [rbp - 0x70]
    rax = v4360;

    // 0x1427ea4a2: add r9d, dword ptr [rbp - 0x90]
    r9 = t37;

    // 0x1427ea4a9: add r9d, r10d
    r9 = t38;

    // 0x1427ea4ac: add r9d, esi
    r9 = t38;

    // 0x1427ea4b9: and r15, rax
    r15 = t39;

    // 0x1427ea4bc: shl r9, 0x30
    r9 = t40;

    // 0x1427ea4c0: or r15, r9
    r15 = t41;

    // 0x1427ea4ca: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4745;

    // 0x1427ea4d5: add rcx, qword ptr [rbp - 0x10]
    rcx = v5574;

    // 0x1427ea4d9: sub r15, rcx
    r15 = t42;

    // 0x1427ea4dc: mov rdx, rcx
    rdx = v5582;

    // 0x1427ea4e9: add rcx, r15
    rcx = t43;

    // 0x1427ea4f9: mov r15, qword ptr [rbp - 0x130]
    r15 = v3901;

    // 0x1427ea504: add rsi, rcx
    rsi = v5612;

    // 0x1427ea511: mov r13, qword ptr [rbp - 0x50]
    r13 = v3007;

    // 0x1427ea515: mov rdi, r13
    rdi = v5636;

    // 0x1427ea51f: mov rcx, rdi
    rcx = v5647;

    // 0x1427ea526: mov rax, rdi
    rax = v5647;

    // 0x1427ea53a: mov r9, r13
    r9 = v5636;

    // 0x1427ea544: mov rcx, r9
    rcx = v5687;

    // 0x1427ea54b: mov r10, r9
    r10 = v5687;

    // 0x1427ea56d: mov r8, r13
    r8 = v5636;

    // 0x1427ea577: mov rcx, r8
    rcx = v5749;

    // 0x1427ea57e: mov rdx, r8
    rdx = v5749;

    // 0x1427ea59c: mov r8, r13
    r8 = v5636;

    // 0x1427ea5a6: mov rcx, r8
    rcx = v5807;

    // 0x1427ea5ad: mov r9, r8
    r9 = v5807;

    // 0x1427ea604: mov r8, r13
    r8 = v5636;

    // 0x1427ea60e: mov rcx, r8
    rcx = v5927;

    // 0x1427ea615: mov r9, r8
    r9 = v5927;

    // 0x1427ea61f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3905;

    // 0x1427ea626: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3932;

    // 0x1427ea62d: mov r11, qword ptr [rbp - 0x18]
    r11 = v5017;

    // 0x1427ea658: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4430;

    // 0x1427ea65f: mov rax, qword ptr [rax + rdi]
    rax = v5960;

    // 0x1427ea66d: mov r11, rcx
    r11 = v6025;

    // 0x1427ea67a: mov r9, qword ptr [rbp - 0x88]
    r9 = v3085;

    // 0x1427ea681: mov r8, r9
    r8 = v6031;

    // 0x1427ea684: xor r8, rax
    r8 = v6029;

    // 0x1427ea68b: mov rcx, r8
    rcx = v6042;

    // 0x1427ea692: mov rdi, r8
    rdi = v6042;

    // 0x1427ea6a6: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4488;

    // 0x1427ea6ad: mov r10, qword ptr [rcx + r10]
    r10 = v5960;

    // 0x1427ea6b4: mov rbx, r11
    rbx = v6077;

    // 0x1427ea6cf: mov r8, r9
    r8 = v6031;

    // 0x1427ea6d2: mov r11, r9
    r11 = v6031;

    // 0x1427ea6d5: xor r8, rdx
    r8 = v6108;

    // 0x1427ea6dc: mov rcx, r8
    rcx = v6121;

    // 0x1427ea6e3: mov rax, r8
    rax = v6121;

    // 0x1427ea701: xor r9, r8
    r9 = v6168;

    // 0x1427ea708: mov rcx, r9
    rcx = v6177;

    // 0x1427ea70f: mov rdx, r9
    rdx = v6177;

    // 0x1427ea726: mov r14, rcx
    r14 = v6208;

    // 0x1427ea744: mov r8, r11
    r8 = v6112;

    // 0x1427ea747: xor r8, rdi
    r8 = v6246;

    // 0x1427ea74e: mov rcx, r8
    rcx = v6257;

    // 0x1427ea755: mov r9, r8
    r9 = v6257;

    // 0x1427ea76c: mov r11, rcx
    r11 = v6288;

    // 0x1427ea78d: mov rdi, rax
    rdi = v6328;

    // 0x1427ea79b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4360;

    // 0x1427ea7a1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2911;

    // 0x1427ea7b5: sub rdx, r12
    rdx = v6376;

    // 0x1427ea7bc: mov rax, r11
    rax = v6295;

    // 0x1427ea7d2: mov r11, rax
    r11 = v6417;

    // 0x1427ea7e3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3147;

    // 0x1427ea7e7: xor rdi, rax
    rdi = v6437;

    // 0x1427ea7ee: mov rcx, rdi
    rcx = v6448;

    // 0x1427ea7f5: mov r8, rdi
    r8 = v6448;

    // 0x1427ea811: add rdx, r12
    rdx = v6348;

    // 0x1427ea814: mov rcx, r8
    rcx = v6488;

    // 0x1427ea817: sub rcx, rdx
    rcx = v6514;

    // 0x1427ea831: mov r9, r10
    r9 = v6075;

    // 0x1427ea83b: mov rcx, r9
    rcx = v6545;

    // 0x1427ea842: mov rdi, r9
    rdi = v6545;

    // 0x1427ea849: shr rdi, cl
    rdi = v6560;

    // 0x1427ea850: add r13, rdx
    r13 = v6506;

    // 0x1427ea864: mov r9, r10
    r9 = v6075;

    // 0x1427ea86e: mov rcx, r9
    rcx = v6608;

    // 0x1427ea875: mov r8, r9
    r8 = v6608;

    // 0x1427ea893: mov r9, r10
    r9 = v6075;

    // 0x1427ea896: mov r11, r10
    r11 = v6075;

    // 0x1427ea8a0: mov rcx, r9
    rcx = v6668;

    // 0x1427ea8a7: mov r10, r9
    r10 = v6668;

    // 0x1427ea8e2: mov rdx, rbx
    rdx = v6352;

    // 0x1427ea8e5: mov r12, qword ptr [rbp - 0x20]
    r12 = v2879;

    // 0x1427ea8f6: sub r9, r13
    r9 = v6768;

    // 0x1427ea904: mov rcx, rax
    rcx = v6699;

    // 0x1427ea917: mov r14, r11
    r14 = v6659;

    // 0x1427ea921: mov r10, r11
    r10 = v6659;

    // 0x1427ea92b: mov rcx, r10
    rcx = v6830;

    // 0x1427ea932: mov r11, r10
    r11 = v6830;

    // 0x1427ea939: shr r11, cl
    r11 = v6845;

    // 0x1427ea946: mov rax, qword ptr [rbp - 0xb8]
    rax = v4675;

    // 0x1427ea979: mov rax, rsi
    rax = v6914;

    // 0x1427ea98a: mov r11, r14
    r11 = v6808;

    // 0x1427ea994: mov rcx, r11
    rcx = v6945;

    // 0x1427ea99b: mov rsi, r11
    rsi = v6945;

    // 0x1427ea9af: sub rsi, r13
    rsi = v6985;

    // 0x1427ea9b2: sub rsi, r9
    rsi = v6992;

    // 0x1427ea9bf: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3124;

    // 0x1427ea9c3: mov r11, rbx
    r11 = v7010;

    // 0x1427ea9c6: xor r11, r10
    r11 = t44;

    // 0x1427ea9c9: imul r11, r10
    r11 = t45;

    // 0x1427ea9cd: mov rcx, r11
    rcx = v7021;

    // 0x1427ea9d0: shr rcx, 0x3c
    rcx = t46;

    // 0x1427ea9d4: mov r14, r11
    r14 = v7021;

    // 0x1427ea9d7: shr r14, 0x20
    r14 = t47;

    // 0x1427ea9db: shr r14, cl
    r14 = t48;

    // 0x1427ea9eb: xor r14, r11
    r14 = t49;

    // 0x1427ea9ee: imul r14, r10
    r14 = t50;

    // 0x1427ea9fc: mov r11, rbx
    r11 = v7010;

    // 0x1427ea9ff: xor r11, r10
    r11 = t51;

    // 0x1427eaa02: imul r11, r10
    r11 = t52;

    // 0x1427eaa06: mov rcx, r11
    rcx = v7082;

    // 0x1427eaa09: shr rcx, 0x3c
    rcx = t53;

    // 0x1427eaa0d: mov rsi, r11
    rsi = v7082;

    // 0x1427eaa10: shr rsi, 0x20
    rsi = t54;

    // 0x1427eaa14: shr rsi, cl
    rsi = t55;

    // 0x1427eaa17: xor rsi, r11
    rsi = t56;

    // 0x1427eaa1a: imul rsi, r10
    rsi = t57;

    // 0x1427eaa1e: xor rsi, r14
    rsi = t58;

    // 0x1427eaa2b: mov r11, rbx
    r11 = v7010;

    // 0x1427eaa2e: mov r12, rbx
    r12 = v7010;

    // 0x1427eaa31: xor r11, r10
    r11 = t59;

    // 0x1427eaa34: imul r11, r10
    r11 = t60;

    // 0x1427eaa38: mov rcx, r11
    rcx = v7142;

    // 0x1427eaa3b: shr rcx, 0x3c
    rcx = t61;

    // 0x1427eaa3f: mov rbx, r11
    rbx = v7142;

    // 0x1427eaa42: shr rbx, 0x20
    rbx = t62;

    // 0x1427eaa46: shr rbx, cl
    rbx = t63;

    // 0x1427eaa53: xor rcx, rsi
    rcx = t64;

    // 0x1427eaa56: xor rbx, r11
    rbx = t65;

    // 0x1427eaa59: imul rbx, r10
    rbx = t66;

    // 0x1427eaa5d: xor rbx, r14
    rbx = t67;

    // 0x1427eaa6a: xor r10, rbx
    r10 = t68;

    // 0x1427eaa71: mov rax, rdx
    rax = v6757;

    // 0x1427eaa83: add rdx, r13
    rdx = v6578;

    // 0x1427eaa90: sub rsi, rdx
    rsi = v7241;

    // 0x1427eaa9f: or r10, rcx
    r10 = t69;

    // 0x1427eaaa2: sete r10b
    r10 = t70;

    // 0x1427eaaa6: and r10b, r15b
    r10 = t71;

    // 0x1427eaab3: mov rax, r12
    rax = v7133;

    // 0x1427eaab6: mov r15, r12
    r15 = v7133;

    // 0x1427eaab9: xor r15, r11
    r15 = t72;

    // 0x1427eaabc: imul r15, r11
    r15 = t73;

    // 0x1427eaac0: mov rcx, r15
    rcx = v7297;

    // 0x1427eaac3: shr rcx, 0x3c
    rcx = t74;

    // 0x1427eaac7: mov r12, r15
    r12 = v7297;

    // 0x1427eaaca: shr r12, 0x20
    r12 = t75;

    // 0x1427eaace: shr r12, cl
    r12 = t76;

    // 0x1427eaad1: xor r12, r15
    r12 = t77;

    // 0x1427eaad4: imul r12, r11
    r12 = t78;

    // 0x1427eaad8: xor r12, r14
    r12 = t79;

    // 0x1427eaaeb: sete r11b
    r11 = t80;

    // 0x1427eaaef: mov r12, r11
    r12 = v7361;

    // 0x1427eaafc: mov r15, rax
    r15 = v7286;

    // 0x1427eaaff: xor r15, r11
    r15 = t81;

    // 0x1427eab02: imul r15, r11
    r15 = t82;

    // 0x1427eab06: mov rcx, r15
    rcx = v7376;

    // 0x1427eab09: shr rcx, 0x3c
    rcx = t83;

    // 0x1427eab0d: mov rax, r15
    rax = v7376;

    // 0x1427eab10: shr rax, 0x20
    rax = t84;

    // 0x1427eab14: shr rax, cl
    rax = t85;

    // 0x1427eab1e: xor rax, r15
    rax = t86;

    // 0x1427eab21: imul rax, r11
    rax = t87;

    // 0x1427eab25: xor rax, r14
    rax = t88;

    // 0x1427eab2f: mov rcx, rax
    rcx = v7425;

    // 0x1427eab32: sub rcx, r13
    rcx = v7443;

    // 0x1427eab35: sub rcx, r9
    rcx = v7445;

    // 0x1427eab38: sub rcx, r8
    rcx = v7453;

    // 0x1427eab3b: sub rcx, rsi
    rcx = v7461;

    // 0x1427eab48: add rax, rcx
    rax = t89;

    // 0x1427eab4b: add rdx, qword ptr [rbp - 0x128]
    rdx = v2792;

    // 0x1427eab52: add rdx, rsi
    rdx = v7487;

    // 0x1427eab59: mov r9, r12
    r9 = v7407;

    // 0x1427eab70: add rdx, rax
    rdx = v7522;

    // 0x1427eab77: mov rax, qword ptr [rbp - 0xe8]
    rax = v3098;

    // 0x1427eab7e: mov r8, qword ptr [rbp - 0x58]
    r8 = v4295;

    // 0x1427eab82: sub r8, rax
    r8 = t90;

    // 0x1427eab8a: add r8, rax
    r8 = v7549;

    // 0x1427eab97: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4360;

    // 0x1427eab9e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3059;

    // 0x1427eaba2: sub rdx, r8
    rdx = t91;

    // 0x1427eaba5: add rdx, rax
    rdx = t92;

    // 0x1427eaba8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2981;

    // 0x1427eabaf: sub rsi, r8
    rsi = t93;

    // 0x1427eabbd: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6012;

    // 0x1427eabc4: mov rax, r12
    rax = v7631;

    // 0x1427eabca: mov r11, qword ptr [rbp - 0x48]
    r11 = v6914;

    // 0x1427eabce: mov rcx, r11
    rcx = v7642;

    // 0x1427eabd1: mov r10, qword ptr [rbp - 0x10]
    r10 = v6778;

    // 0x1427eabd5: or rcx, r10
    rcx = v7646;

    // 0x1427eabdc: sub rax, r8
    rax = t94;

    // 0x1427eabdf: sub rax, rsi
    rax = v7666;

    // 0x1427eabe6: sub rdx, rsi
    rdx = v7594;

    // 0x1427eabe9: sub rdx, rax
    rdx = v7686;

    // 0x1427eabf6: add rcx, rdx
    rcx = t95;

    // 0x1427eabf9: add rsi, r8
    rsi = v7565;

    // 0x1427eabfc: add rsi, rax
    rsi = v7712;

    // 0x1427eabff: or r9, qword ptr [rbp - 0x20]
    r9 = v7251;

    // 0x1427eac07: add rsi, rcx
    rsi = v7720;

    // 0x1427eac15: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2994;

    // 0x1427eac1c: mov r8, qword ptr [rbp - 0x50]
    r8 = v3007;

    // 0x1427eac20: sub rsi, r8
    rsi = t96;

    // 0x1427eac2f: mov dl, byte ptr [rbp - 0x68]
    rdx = t97;

    // 0x1427eac45: or rcx, r9
    rcx = v7831;

    // 0x1427eac4f: mov rax, rsi
    rax = v7769;

    // 0x1427eac52: imul rax, rcx
    rax = v7851;

    // 0x1427eac56: mov rbx, rcx
    rbx = v7833;

    // 0x1427eac5d: add rax, r8
    rax = t98;

    // 0x1427eac71: mov r8, qword ptr [rbp - 0x60]
    r8 = v3147;

    // 0x1427eac75: mov rsi, r8
    rsi = v7891;

    // 0x1427eac78: xor rsi, rax
    rsi = v7889;

    // 0x1427eac7f: mov rcx, rsi
    rcx = v7902;

    // 0x1427eac86: mov rdx, rsi
    rdx = v7902;

    // 0x1427eac9d: xor r8, rsi
    r8 = v7938;

    // 0x1427eaca4: mov rcx, r8
    rcx = v7947;

    // 0x1427eacab: mov rdi, r8
    rdi = v7947;

    // 0x1427eacf6: add rcx, qword ptr [rbp - 0x120]
    rcx = t99;

    // 0x1427eacfd: add rcx, rdx
    rcx = t100;

    // 0x1427ead00: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6328;

    // 0x1427ead1a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3573;

    // 0x1427ead21: or rdi, qword ptr [rbp - 0xf0]
    rdi = v3309;

    // 0x1427ead2a: or rdi, qword ptr [rbp - 0xf8]
    rdi = v3360;

    // 0x1427ead37: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2941;

    // 0x1427ead3e: or rsi, r10
    rsi = v8094;

    // 0x1427ead41: or rsi, r9
    rsi = v8096;

    // 0x1427ead44: or rsi, rdx
    rsi = v8103;

    // 0x1427ead47: or rsi, r11
    rsi = v8110;

    // 0x1427ead4a: imul rsi, rcx
    rsi = v8029;

    // 0x1427ead5b: add rcx, rsi
    rcx = t101;

    // 0x1427ead6c: mov rax, qword ptr [rbp - 0x30]
    rax = v3033;

    // 0x1427ead70: imul r9, rax
    r9 = t102;

    // 0x1427ead7e: imul rsi, rax
    rsi = t103;

    // 0x1427ead85: or edx, r9d
    rdx = t104;

    // 0x1427ead88: lea ecx, [r12 + r9]
    rcx = t105;

    // 0x1427ead8c: mov eax, ecx
    rax = t105;

    // 0x1427ead8e: sub ecx, edx
    rcx = t106;

    // 0x1427ead90: imul rsi, rbx
    rsi = v8167;

    // 0x1427ead94: add rsi, r9
    rsi = t107;

    // 0x1427eada0: mov r8d, r9d
    r8 = t108;

    // 0x1427eada3: and r8d, ebx
    r8 = t109;

    // 0x1427eada6: and eax, ebx
    rax = t110;

    // 0x1427eada8: and ecx, ebx
    rcx = t111;

    // 0x1427eadaa: mov rdx, r12
    rdx = v7631;

    // 0x1427eadb1: mov rdi, r9
    rdi = v8161;

    // 0x1427eadb4: shr rdi, 0x15
    rdi = t112;

    // 0x1427eadb8: mov esi, edi
    rsi = t113;

    // 0x1427eadba: and esi, ebx
    rsi = t114;

    // 0x1427eadbc: lea r10d, [rdx + rdi]
    r10 = t115;

    // 0x1427eadc0: or edi, edx
    rdi = t116;

    // 0x1427eadc8: seta r14b
    r14 = t117;

    // 0x1427eadd1: seta r11b
    r11 = t118;

    // 0x1427eadd9: add r10d, r14d
    r10 = t119;

    // 0x1427eaddc: mov r15d, r14d
    r15 = t120;

    // 0x1427eaddf: mov r8d, r10d
    r8 = t119;

    // 0x1427eade2: sub r10d, edi
    r10 = t121;

    // 0x1427eade5: sub r10d, r11d
    r10 = t122;

    // 0x1427eade8: mov r11d, r10d
    r11 = t122;

    // 0x1427eadeb: shl r10, 0x15
    r10 = t123;

    // 0x1427eadef: or rcx, r10
    rcx = t124;

    // 0x1427eadf2: and r8d, ebx
    r8 = t125;

    // 0x1427eadf5: and r11d, ebx
    r11 = t126;

    // 0x1427eadf8: mov r13, r12
    r13 = v7631;

    // 0x1427eadff: mov r10, r9
    r10 = v8161;

    // 0x1427eae02: shr r10, 0x2a
    r10 = t127;

    // 0x1427eae06: mov eax, r10d
    rax = t128;

    // 0x1427eae09: and eax, ebx
    rax = t129;

    // 0x1427eae11: lea eax, [r10 + r13]
    rax = t130;

    // 0x1427eae15: or r10d, r13d
    r10 = t131;

    // 0x1427eae1e: seta r14b
    r14 = t132;

    // 0x1427eae29: add edx, r15d
    rdx = t133;

    // 0x1427eae34: sete sil
    rsi = t134;

    // 0x1427eae38: mov edx, esi
    rdx = t135;

    // 0x1427eae3a: and edx, r15d
    rdx = t136;

    // 0x1427eae3d: or edx, r14d
    rdx = t137;

    // 0x1427eae46: seta r15b
    r15 = t138;

    // 0x1427eae4a: mov r11d, dword ptr [rbp - 0x30]
    r11 = t139;

    // 0x1427eae4e: add edi, r11d
    rdi = t140;

    // 0x1427eae51: neg edi
    rdi = t141;

    // 0x1427eae5c: sete r8b
    r8 = t142;

    // 0x1427eae6a: and rdi, rcx
    rdi = t143;

    // 0x1427eae6d: mov ecx, r8d
    rcx = t144;

    // 0x1427eae70: and ecx, r11d
    rcx = t145;

    // 0x1427eae73: or ecx, r15d
    rcx = t146;

    // 0x1427eae76: add eax, edx
    rax = t147;

    // 0x1427eae78: mov r11d, eax
    r11 = t147;

    // 0x1427eae7b: and r11d, ebx
    r11 = t148;

    // 0x1427eae7e: sub eax, r10d
    rax = t149;

    // 0x1427eae81: sub eax, ecx
    rax = t150;

    // 0x1427eae83: and ebx, eax
    rbx = t151;

    // 0x1427eae85: shl rax, 0x2a
    rax = t152;

    // 0x1427eae89: or rdi, rax
    rdi = t153;

    // 0x1427eae90: shr r9, 0x3f
    r9 = t154;

    // 0x1427eae94: mov eax, r9d
    rax = t155;

    // 0x1427eae97: xor al, r12b
    rax = t156;

    // 0x1427eae9a: or r9b, r12b
    r9 = t157;

    // 0x1427eae9d: xor r9b, al
    r9 = t158;

    // 0x1427eaea7: seta r12b
    r12 = t159;

    // 0x1427eaeab: and sil, byte ptr [rbp - 0xf0]
    rsi = t160;

    // 0x1427eaeb2: or r14b, sil
    r14 = t161;

    // 0x1427eaeb5: add edx, r13d
    rdx = t162;

    // 0x1427eaebe: sete al
    rax = t163;

    // 0x1427eaec1: and al, r14b
    rax = t164;

    // 0x1427eaec4: or al, r12b
    rax = t165;

    // 0x1427eaec7: xor al, r9b
    rax = t166;

    // 0x1427eaecd: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x1427eaed4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7530;

    // 0x1427eaedc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7739;

    // 0x1427eaee8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7870;

    // 0x1427eaef4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8138;

    // 0x1427eaefd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8199;

    // 0x1427eaf09: seta dl
    rdx = t167;

    // 0x1427eaf0c: and r8b, byte ptr [rbp - 0x30]
    r8 = t168;

    // 0x1427eaf10: or r15b, r8b
    r15 = t169;

    // 0x1427eaf13: add ecx, r10d
    rcx = t170;

    // 0x1427eaf16: neg ecx
    rcx = t171;

    // 0x1427eaf1e: sete cl
    rcx = t172;

    // 0x1427eaf21: and cl, r15b
    rcx = t173;

    // 0x1427eaf24: or cl, dl
    rcx = t174;

    // 0x1427eaf26: xor cl, al
    rcx = t175;

    // 0x1427eaf28: movzx eax, cl
    rax = t176;

    // 0x1427eaf2b: shl rax, 0x3f
    rax = t177;

    // 0x1427eaf2f: btr rdi, 0x3f
    rdi = t178;

    // 0x1427eaf34: or rdi, rax
    rdi = t179;

    // 0x1427eaf37: mov rax, qword ptr [rbp - 0x158]
    rax = v3072;

    // 0x1427eaf3e: sub rax, rdi
    rax = t180;

    // 0x1427eaf41: imul rax, qword ptr [rbp - 0x68]
    rax = v8911;

    // 0x1427eaf46: add rax, rdi
    rax = t181;

    // 0x1427eaf5f: mov r14, qword ptr [rbp - 0x38]
    r14 = v7781;

    // 0x1427eaf63: or r14, qword ptr [rbp - 0x118]
    r14 = v2941;

    // 0x1427eaf77: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3085;

    // 0x1427eaf7e: add rsi, rdx
    rsi = v8962;

    // 0x1427eaf8b: mov rax, qword ptr [rbp - 0xc8]
    rax = v6077;

    // 0x1427eafae: add r11, r8
    r11 = v8994;

    // 0x1427eafb6: sub r8, r11
    r8 = v8984;

    // 0x1427eafb9: add rdi, r8
    rdi = v8988;

    // 0x1427eafbc: mov r15, qword ptr [rbp - 0x28]
    r15 = v6417;

    // 0x1427eafc4: sub r8, rdi
    r8 = v9008;

    // 0x1427eafd1: add rbx, r8
    rbx = v9038;

    // 0x1427eafd4: mov r9, qword ptr [rbp - 0x10]
    r9 = v6778;

    // 0x1427eafdc: or r9, r14
    r9 = v8953;

    // 0x1427eafdf: mov r10, r9
    r10 = v9054;

    // 0x1427eafe2: mov r13, qword ptr [rbp - 0x48]
    r13 = v6914;

    // 0x1427eafe6: or r10, r13
    r10 = v9061;

    // 0x1427eafe9: or r10, r15
    r10 = v9065;

    // 0x1427eafec: imul r10, rsi
    r10 = v8972;

    // 0x1427eaff0: add rdx, qword ptr [rbp - 0xe0]
    rdx = t182;

    // 0x1427eaff7: sub rdx, r10
    rdx = t183;

    // 0x1427eb00a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7728;

    // 0x1427eb015: add rcx, rdx
    rcx = v9119;

    // 0x1427eb020: mov r10, qword ptr [rbp - 0x180]
    r10 = v3111;

    // 0x1427eb027: mov rcx, r10
    rcx = v9142;

    // 0x1427eb02d: mov cl, dl
    rcx = t184;

    // 0x1427eb039: imul rdx, r10
    rdx = t185;

    // 0x1427eb03d: sub r10, rcx
    r10 = t186;

    // 0x1427eb040: or r14, r15
    r14 = v8953;

    // 0x1427eb043: imul r14, r10
    r14 = v9156;

    // 0x1427eb047: sub rdx, rcx
    rdx = t187;

    // 0x1427eb04a: add rcx, r14
    rcx = t188;

    // 0x1427eb04d: sub rdx, r14
    rdx = t189;

    // 0x1427eb050: sub r10, r14
    r10 = t190;

    // 0x1427eb053: mov r14, qword ptr [rbp - 0x58]
    r14 = v7648;

    // 0x1427eb05b: add rcx, rdx
    rcx = v9183;

    // 0x1427eb05e: sub r10, rdx
    r10 = v9199;

    // 0x1427eb065: add r10, rcx
    r10 = v9213;

    // 0x1427eb070: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4010;

    // 0x1427eb077: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3124;

    // 0x1427eb07b: sub rdx, rcx
    rdx = v9254;

    // 0x1427eb07e: or r9, rsi
    r9 = v9054;

    // 0x1427eb081: or r9, r13
    r9 = v9264;

    // 0x1427eb084: or r9, r15
    r9 = v9271;

    // 0x1427eb087: imul r9, rdx
    r9 = v9256;

    // 0x1427eb08b: add r9, rcx
    r9 = v9285;

    // 0x1427eb096: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2805;

    // 0x1427eb09d: mov r9, qword ptr [rbp - 0x168]
    r9 = v3402;

    // 0x1427eb0a4: add rcx, r9
    rcx = t191;

    // 0x1427eb0ac: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3421;

    // 0x1427eb0b3: sub rdx, rcx
    rdx = v9324;

    // 0x1427eb0ba: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6659;

    // 0x1427eb0c4: sub r10, rcx
    r10 = v9340;

    // 0x1427eb0c7: sub r10, rdx
    r10 = v9348;

    // 0x1427eb0ce: add r9, qword ptr [rbp - 0x120]
    r9 = t192;

    // 0x1427eb0d5: sub r9, rcx
    r9 = v9368;

    // 0x1427eb0d8: sub r9, rdx
    r9 = v9376;

    // 0x1427eb0db: sub r9, r10
    r9 = v9384;

    // 0x1427eb0e2: add rcx, qword ptr [rbp - 0x178]
    rcx = v3382;

    // 0x1427eb0e9: add rcx, rdx
    rcx = v9404;

    // 0x1427eb0ec: add rcx, r10
    rcx = v9412;

    // 0x1427eb0ef: mov rdx, rcx
    rdx = v9420;

    // 0x1427eb0ff: add rcx, r9
    rcx = v9432;

    // 0x1427eb10a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5872;

    // 0x1427eb111: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6488;

    // 0x1427eb12c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7425;

    // 0x1427eb133: sub rdx, r9
    rdx = t193;

    // 0x1427eb136: sub rdx, rcx
    rdx = v9487;

    // 0x1427eb139: mov r10, rdx
    r10 = v9495;

    // 0x1427eb146: add rdx, r10
    rdx = t194;

    // 0x1427eb150: add r9, rcx
    r9 = v9515;

    // 0x1427eb160: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7407;

    // 0x1427eb16b: add rcx, rdx
    rcx = v9533;

    // 0x1427eb176: sub r8, rbx
    r8 = v9030;

    // 0x1427eb183: add rcx, r8
    rcx = v9574;

    // 0x1427eb18a: sub r8, rcx
    r8 = v9566;

    // 0x1427eb197: add rdx, r8
    rdx = v9596;

    // 0x1427eb19f: sub r8, rdx
    r8 = v9588;

    // 0x1427eb1ac: add r8, r10
    r8 = v9618;

    // 0x1427eb1ba: add rax, qword ptr [rbp - 0x78]
    rax = v3059;

    // 0x1427eb1be: add rax, r11
    rax = v9640;

    // 0x1427eb1c1: add rax, rdi
    rax = v9648;

    // 0x1427eb1c4: add rax, rbx
    rax = v9656;

    // 0x1427eb1c7: add rax, rcx
    rax = v9664;

    // 0x1427eb1ca: add rax, rdx
    rax = v9672;

    // 0x1427eb1cd: add rax, r8
    rax = v9680;

    // 0x1427eb1e8: pop rbp
    rbp = v2057;

    // 0x1403b3104: mov rsp, r12
    rsp = v8757;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8772;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8785;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8798;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8811;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8923;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9123;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9233;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9289;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9440;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9796;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9740;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9740;

    // 0x1401b0898: imul rdx, rax
    rdx = t195;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9870;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t196;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9870;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t197;

    // 0x1401b08aa: shr rbx, cl
    rbx = t198;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t199;

    // 0x1401b08b0: imul rbx, rax
    rbx = t200;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t201;

    // 0x1401b08c1: imul rax, rbx
    rax = t202;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t203;

    // 0x1401b08d2: xor rcx, rax
    rcx = t204;

    // 0x1401b08df: imul rax, rbx
    rax = t205;

    // 0x1401b08ed: xor r8, rax
    r8 = t206;

    // 0x1401b08fa: imul rax, rbx
    rax = t207;

    // 0x1401b0905: sub r9, rax
    r9 = t208;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee77 = t216;
    *(uint8_t*)0x7fff001fee76 = t217;
    *(uint8_t*)0x7fff001fee75 = t218;
    *(uint8_t*)0x7fff001fee74 = t219;
    *(uint8_t*)0x7fff001fee73 = t220;
    *(uint8_t*)0x7fff001fee72 = t221;
    *(uint8_t*)0x7fff001fee71 = t222;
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
    *(uint8_t*)0x7fff001fee97 = t223;
    *(uint8_t*)0x7fff001fee96 = t224;
    *(uint8_t*)0x7fff001fee95 = t225;
    *(uint8_t*)0x7fff001fee94 = t226;
    *(uint8_t*)0x7fff001fee93 = t227;
    *(uint8_t*)0x7fff001fee92 = t228;
    *(uint8_t*)0x7fff001fee91 = t229;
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
    *(uint8_t*)0x7fff001feecf = t230;
    *(uint8_t*)0x7fff001feece = t231;
    *(uint8_t*)0x7fff001feecd = t232;
    *(uint8_t*)0x7fff001feecc = t233;
    *(uint8_t*)0x7fff001feecb = t234;
    *(uint8_t*)0x7fff001feeca = t235;
    *(uint8_t*)0x7fff001feec9 = t236;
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
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t258;
    *(uint8_t*)0x7fff001fef46 = t259;
    *(uint8_t*)0x7fff001fef45 = t260;
    *(uint8_t*)0x7fff001fef44 = t261;
    *(uint8_t*)0x7fff001fef43 = t262;
    *(uint8_t*)0x7fff001fef42 = t263;
    *(uint8_t*)0x7fff001fef41 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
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
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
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

    // 0x140434df0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d9444b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d9445c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427e9c3b: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427e9c4a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xa9;
    *(uint8_t*)0x7fff001fed0e = 0xc3;
    *(uint8_t*)0x7fff001fed0d = 0x72;
    *(uint8_t*)0x7fff001fed0c = 0x78;
    *(uint8_t*)0x7fff001fed0b = 0x2e;
    *(uint8_t*)0x7fff001fed0a = 0xee;
    *(uint8_t*)0x7fff001fed09 = 0x63;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1427e9c95: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xea1435d8976725f9;

    // 0x1427e9ca8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xea1435d8976725fa;

    // 0x1427e9cb2: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2879;

    // 0x1427e9cc2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfd1b0a81fef7aae8;

    // 0x1427e9cc9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x1427e9cda: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfd1b0a81fef7aae7;

    // 0x1427e9ce1: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2941;

    // 0x1427e9cfa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t293;
    *(uint8_t*)0x7fff001fed36 = t294;
    *(uint8_t*)0x7fff001fed35 = t295;
    *(uint8_t*)0x7fff001fed34 = t296;
    *(uint8_t*)0x7fff001fed33 = t297;
    *(uint8_t*)0x7fff001fed32 = t298;
    *(uint8_t*)0x7fff001fed31 = t299;
    *(uint64_t*)0x7fff001fed30 = v2981;

    // 0x1427e9d06: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t300;
    *(uint8_t*)0x7fff001fed2e = t301;
    *(uint8_t*)0x7fff001fed2d = t302;
    *(uint8_t*)0x7fff001fed2c = t303;
    *(uint8_t*)0x7fff001fed2b = t304;
    *(uint8_t*)0x7fff001fed2a = t305;
    *(uint8_t*)0x7fff001fed29 = t306;
    *(uint64_t*)0x7fff001fed28 = v2994;

    // 0x1427e9d12: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3007;

    // 0x1427e9d1b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t307;
    *(uint8_t*)0x7fff001fed16 = t308;
    *(uint8_t*)0x7fff001fed15 = t309;
    *(uint8_t*)0x7fff001fed14 = t310;
    *(uint8_t*)0x7fff001fed13 = t311;
    *(uint8_t*)0x7fff001fed12 = t312;
    *(uint8_t*)0x7fff001fed11 = t313;
    *(uint64_t*)0x7fff001fed10 = v3020;

    // 0x1427e9d2a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t314;
    *(uint8_t*)0x7fff001fee06 = t315;
    *(uint8_t*)0x7fff001fee05 = t316;
    *(uint8_t*)0x7fff001fee04 = t317;
    *(uint8_t*)0x7fff001fee03 = t318;
    *(uint8_t*)0x7fff001fee02 = t319;
    *(uint8_t*)0x7fff001fee01 = t320;
    *(uint64_t*)0x7fff001fee00 = v3033;

    // 0x1427e9d36: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3046;

    // 0x1427e9d42: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3059;

    // 0x1427e9d4e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t321;
    *(uint8_t*)0x7fff001fecde = t322;
    *(uint8_t*)0x7fff001fecdd = t323;
    *(uint8_t*)0x7fff001fecdc = t324;
    *(uint8_t*)0x7fff001fecdb = t325;
    *(uint8_t*)0x7fff001fecda = t326;
    *(uint8_t*)0x7fff001fecd9 = t327;
    *(uint64_t*)0x7fff001fecd8 = v3072;

    // 0x1427e9d5d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3085;

    // 0x1427e9d6c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t328;
    *(uint8_t*)0x7fff001fed4e = t329;
    *(uint8_t*)0x7fff001fed4d = t330;
    *(uint8_t*)0x7fff001fed4c = t331;
    *(uint8_t*)0x7fff001fed4b = t332;
    *(uint8_t*)0x7fff001fed4a = t333;
    *(uint8_t*)0x7fff001fed49 = t334;
    *(uint64_t*)0x7fff001fed48 = v3098;

    // 0x1427e9d7b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t335;
    *(uint8_t*)0x7fff001fecb6 = t336;
    *(uint8_t*)0x7fff001fecb5 = t337;
    *(uint8_t*)0x7fff001fecb4 = t338;
    *(uint8_t*)0x7fff001fecb3 = t339;
    *(uint8_t*)0x7fff001fecb2 = t340;
    *(uint8_t*)0x7fff001fecb1 = t341;
    *(uint64_t*)0x7fff001fecb0 = v3111;

    // 0x1427e9d8a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t342;
    *(uint8_t*)0x7fff001fedb6 = t343;
    *(uint8_t*)0x7fff001fedb5 = t344;
    *(uint8_t*)0x7fff001fedb4 = t345;
    *(uint8_t*)0x7fff001fedb3 = t346;
    *(uint8_t*)0x7fff001fedb2 = t347;
    *(uint8_t*)0x7fff001fedb1 = t348;
    *(uint64_t*)0x7fff001fedb0 = v3124;

    // 0x1427e9e12: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3147;

    // 0x1427e9e3e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3309;

    // 0x1427e9e4f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3243;

    // 0x1427e9e63: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3360;

    // 0x1427e9e77: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xb8;
    *(uint8_t*)0x7fff001fecbe = 0xb4;
    *(uint8_t*)0x7fff001fecbd = 0x11;
    *(uint8_t*)0x7fff001fecbc = 0xe2;
    *(uint8_t*)0x7fff001fecbb = 0xe5;
    *(uint8_t*)0x7fff001fecba = 0x3b;
    *(uint8_t*)0x7fff001fecb9 = 0xe7;
    *(uint64_t*)0x7fff001fecb8 = v3382;

    // 0x1427e9e8b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v3402;

    // 0x1427e9e95: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t349;
    *(uint8_t*)0x7fff001fecc6 = t350;
    *(uint8_t*)0x7fff001fecc5 = t351;
    *(uint8_t*)0x7fff001fecc4 = t352;
    *(uint8_t*)0x7fff001fecc3 = t353;
    *(uint8_t*)0x7fff001fecc2 = t354;
    *(uint8_t*)0x7fff001fecc1 = t355;
    *(uint64_t*)0x7fff001fecc0 = v3421;

    // 0x1427e9eb6: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1427e9ecb: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t356;
    *(uint8_t*)0x7fff001fecd6 = t357;
    *(uint8_t*)0x7fff001fecd5 = t358;
    *(uint8_t*)0x7fff001fecd4 = t359;
    *(uint8_t*)0x7fff001fecd3 = t360;
    *(uint8_t*)0x7fff001fecd2 = t361;
    *(uint8_t*)0x7fff001fecd1 = t362;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x1427e9f1c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3573;

    // 0x1427e9f54: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1427e9f7c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3614;

    // 0x1427ea025: cmp r13, rax
    *(bytes<0>*)<sym> = 0xadf17af741298710;

    // 0x1427ea036: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3905;

    // 0x1427ea044: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3932;

    // 0x1427ea08a: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea092: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea0be: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4010;

    // 0x1427ea0d4: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea0e2: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea0ec: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea0f6: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea128: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4295;

    // 0x1427ea149: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4332;

    // 0x1427ea184: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3901;

    // 0x1427ea19b: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4430;

    // 0x1427ea1c9: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4488;

    // 0x1427ea271: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4675;

    // 0x1427ea292: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x40;
    *(uint8_t*)0x7fff001fedc6 = 0x49;
    *(uint8_t*)0x7fff001fedc5 = 0xcd;
    *(uint8_t*)0x7fff001fedc4 = 0x2f;
    *(uint8_t*)0x7fff001fedc3 = 0x5;
    *(uint8_t*)0x7fff001fedc2 = 0x99;
    *(uint8_t*)0x7fff001fedc1 = 0xba;
    *(uint64_t*)0x7fff001fedc0 = v4360;

    // 0x1427ea2ad: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4745;

    // 0x1427ea2f4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t363;
    *(uint8_t*)0x7fff001fed9e = t364;
    *(uint8_t*)0x7fff001fed9d = t365;
    *(uint8_t*)0x7fff001fed9c = t366;
    *(uint8_t*)0x7fff001fed9b = t367;
    *(uint8_t*)0x7fff001fed9a = t368;
    *(uint8_t*)0x7fff001fed99 = t369;
    *(uint64_t*)0x7fff001fed98 = v4822;

    // 0x1427ea302: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v4808;

    // 0x1427ea30c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t370;
    *(uint8_t*)0x7fff001fed96 = t371;
    *(uint8_t*)0x7fff001fed95 = t372;
    *(uint8_t*)0x7fff001fed94 = t373;
    *(uint8_t*)0x7fff001fed93 = t374;
    *(uint8_t*)0x7fff001fed92 = t375;
    *(uint8_t*)0x7fff001fed91 = t376;
    *(uint64_t*)0x7fff001fed90 = v4797;

    // 0x1427ea31a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4878;

    // 0x1427ea34c: lea r15d, [rcx + rax]
    *(bytes<0>*)<sym> = t377;

    // 0x1427ea388: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5017;

    // 0x1427ea390: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5036;

    // 0x1427ea397: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5051;

    // 0x1427ea3a2: and r11d, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1427ea3a5: and r15d, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1427ea3bb: cmp ebx, r11d
    *(bytes<0>*)<sym> = t379;

    // 0x1427ea3c3: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea3c9: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t380;

    // 0x1427ea3cd: add edx, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x1427ea3d2: and r11d, esi
    *(bytes<0>*)<sym> = t382;

    // 0x1427ea3da: and esi, edx
    *(bytes<0>*)<sym> = t383;

    // 0x1427ea3e7: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t384;
    *(uint8_t*)0x7fff001feda6 = t385;
    *(uint8_t*)0x7fff001feda5 = t386;
    *(uint8_t*)0x7fff001feda4 = t387;
    *(uint8_t*)0x7fff001feda3 = t388;
    *(uint8_t*)0x7fff001feda2 = t389;
    *(uint8_t*)0x7fff001feda1 = t390;
    *(uint64_t*)0x7fff001feda0 = v5208;

    // 0x1427ea3f0: cmp r10d, r11d
    *(bytes<0>*)<sym> = t391;

    // 0x1427ea3f6: add eax, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x1427ea3fb: test eax, 0xffffff
    *(bytes<0>*)<sym> = t393;

    // 0x1427ea404: and r10d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x1427ea407: or r10d, edx
    *(bytes<0>*)<sym> = t395;

    // 0x1427ea442: cmp qword ptr [rbp - 0xd8], rdx
    *(bytes<0>*)<sym> = v4878;

    // 0x1427ea458: cmp r14, rdx
    *(bytes<0>*)<sym> = v4977;

    // 0x1427ea480: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea48e: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea4a2: add r9d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t396;

    // 0x1427ea4a9: add r9d, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x1427ea4c3: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t398;
    *(uint8_t*)0x7fff001fed56 = t399;
    *(uint8_t*)0x7fff001fed55 = t400;
    *(uint8_t*)0x7fff001fed54 = t401;
    *(uint8_t*)0x7fff001fed53 = t402;
    *(uint8_t*)0x7fff001fed52 = t403;
    *(uint8_t*)0x7fff001fed51 = t404;
    *(uint64_t*)0x7fff001fed50 = v5554;

    // 0x1427ea5de: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x4;
    *(uint8_t*)0x7fff001fed5e = 0xbe;
    *(uint8_t*)0x7fff001fed5d = 0x5d;
    *(uint8_t*)0x7fff001fed5c = 0x1b;
    *(uint8_t*)0x7fff001fed5b = 0xee;
    *(uint8_t*)0x7fff001fed5a = 0x5b;
    *(uint8_t*)0x7fff001fed59 = 0xe4;
    *(uint64_t*)0x7fff001fed58 = v5872;

    // 0x1427ea631: mov qword ptr [r10 + rcx], r11
    *(uint8_t*)0x7fff001fed27 = 0x9f;
    *(uint8_t*)0x7fff001fed26 = 0xa5;
    *(uint8_t*)0x7fff001fed25 = 0x28;
    *(uint8_t*)0x7fff001fed24 = 0x36;
    *(uint8_t*)0x7fff001fed23 = 0x68;
    *(uint8_t*)0x7fff001fed22 = 0x6a;
    *(uint8_t*)0x7fff001fed21 = 0x7f;
    *(uint64_t*)0x7fff001fed20 = v5960;

    // 0x1427ea64b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x204bcc5d2e72f673;

    // 0x1427ea663: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9f;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x28;
    *(uint8_t*)0x7fff001fed8c = 0x36;
    *(uint8_t*)0x7fff001fed8b = 0x68;
    *(uint8_t*)0x7fff001fed8a = 0x6a;
    *(uint8_t*)0x7fff001fed89 = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v6012;

    // 0x1427ea6b7: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6077;

    // 0x1427ea729: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x9;
    *(uint8_t*)0x7fff001fed9e = 0x96;
    *(uint8_t*)0x7fff001fed9d = 0x23;
    *(uint8_t*)0x7fff001fed9c = 0xd6;
    *(uint8_t*)0x7fff001fed9b = 0x2c;
    *(uint8_t*)0x7fff001fed9a = 0xec;
    *(uint8_t*)0x7fff001fed99 = 0xbe;
    *(uint64_t*)0x7fff001fed98 = v6208;

    // 0x1427ea76f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4e;
    *(uint8_t*)0x7fff001fed96 = 0xec;
    *(uint8_t*)0x7fff001fed95 = 0xb9;
    *(uint8_t*)0x7fff001fed94 = 0xf5;
    *(uint8_t*)0x7fff001fed93 = 0xd7;
    *(uint8_t*)0x7fff001fed92 = 0xc6;
    *(uint8_t*)0x7fff001fed91 = 0xdc;
    *(uint64_t*)0x7fff001fed90 = v6288;

    // 0x1427ea790: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x3c;
    *(uint8_t*)0x7fff001feda6 = 0x68;
    *(uint8_t*)0x7fff001feda5 = 0x95;
    *(uint8_t*)0x7fff001feda4 = 0x5d;
    *(uint8_t*)0x7fff001feda3 = 0x3f;
    *(uint8_t*)0x7fff001feda2 = 0x83;
    *(uint8_t*)0x7fff001feda1 = 0x4a;
    *(uint64_t*)0x7fff001feda0 = v6328;

    // 0x1427ea7a7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6358;

    // 0x1427ea7d5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6417;

    // 0x1427ea80a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xf9;
    *(uint8_t*)0x7fff001fed66 = 0xf8;
    *(uint8_t*)0x7fff001fed65 = 0xea;
    *(uint8_t*)0x7fff001fed64 = 0x23;
    *(uint8_t*)0x7fff001fed63 = 0xb5;
    *(uint8_t*)0x7fff001fed62 = 0xc7;
    *(uint8_t*)0x7fff001fed61 = 0x90;
    *(uint64_t*)0x7fff001fed60 = v6488;

    // 0x1427ea8be: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xdc;
    *(uint8_t*)0x7fff001fecfe = 0xfc;
    *(uint8_t*)0x7fff001fecfd = 0xb4;
    *(uint8_t*)0x7fff001fecfc = 0x32;
    *(uint8_t*)0x7fff001fecfb = 0xc4;
    *(uint8_t*)0x7fff001fecfa = 0x3f;
    *(uint8_t*)0x7fff001fecf9 = 0x47;
    *(uint64_t*)0x7fff001fecf8 = v6699;

    // 0x1427ea8dc: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6737;

    // 0x1427ea8fc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6778;

    // 0x1427ea91a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x9f;
    *(uint8_t*)0x7fff001fed76 = 0xa5;
    *(uint8_t*)0x7fff001fed75 = 0x28;
    *(uint8_t*)0x7fff001fed74 = 0x36;
    *(uint8_t*)0x7fff001fed73 = 0x68;
    *(uint8_t*)0x7fff001fed72 = 0x6a;
    *(uint8_t*)0x7fff001fed71 = 0x7f;
    *(uint64_t*)0x7fff001fed70 = v6659;

    // 0x1427ea94d: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5626;

    // 0x1427ea97c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6914;

    // 0x1427eaa97: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7251;

    // 0x1427eaae8: cmp r12, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x1427eab28: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t406;
    *(uint8_t*)0x7fff001fed7e = t407;
    *(uint8_t*)0x7fff001fed7d = t408;
    *(uint8_t*)0x7fff001fed7c = t409;
    *(uint8_t*)0x7fff001fed7b = t410;
    *(uint8_t*)0x7fff001fed7a = t411;
    *(uint8_t*)0x7fff001fed79 = t412;
    *(uint64_t*)0x7fff001fed78 = v7425;

    // 0x1427eab5c: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7407;

    // 0x1427eab73: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x4e;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0xea;
    *(uint8_t*)0x7fff001fedf4 = 0xeb;
    *(uint8_t*)0x7fff001fedf3 = 0xc7;
    *(uint8_t*)0x7fff001fedf2 = 0x69;
    *(uint8_t*)0x7fff001fedf1 = 0x53;
    *(uint64_t*)0x7fff001fedf0 = v7530;

    // 0x1427eabd8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7648;

    // 0x1427eac0a: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t413;
    *(uint8_t*)0x7fff001fed36 = t414;
    *(uint8_t*)0x7fff001fed35 = t415;
    *(uint8_t*)0x7fff001fed34 = t416;
    *(uint8_t*)0x7fff001fed33 = t417;
    *(uint8_t*)0x7fff001fed32 = t418;
    *(uint8_t*)0x7fff001fed31 = t419;
    *(uint64_t*)0x7fff001fed30 = v7739;

    // 0x1427eac2b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7781;

    // 0x1427eac48: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7728;

    // 0x1427eac59: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7833;

    // 0x1427eac60: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t420;
    *(uint8_t*)0x7fff001fed2e = t421;
    *(uint8_t*)0x7fff001fed2d = t422;
    *(uint8_t*)0x7fff001fed2c = t423;
    *(uint8_t*)0x7fff001fed2b = t424;
    *(uint8_t*)0x7fff001fed2a = t425;
    *(uint8_t*)0x7fff001fed29 = t426;
    *(uint64_t*)0x7fff001fed28 = v7870;

    // 0x1427ead5e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t427;
    *(uint8_t*)0x7fff001fedd6 = t428;
    *(uint8_t*)0x7fff001fedd5 = t429;
    *(uint8_t*)0x7fff001fedd4 = t430;
    *(uint8_t*)0x7fff001fedd3 = t431;
    *(uint8_t*)0x7fff001fedd2 = t432;
    *(uint8_t*)0x7fff001fedd1 = t433;
    *(uint64_t*)0x7fff001fedd0 = v8138;

    // 0x1427ead85: or edx, r9d
    *(bytes<0>*)<sym> = t434;

    // 0x1427ead88: lea ecx, [r12 + r9]
    *(bytes<0>*)<sym> = t435;

    // 0x1427ead8e: sub ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1427ead97: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t437;
    *(uint8_t*)0x7fff001fede6 = t438;
    *(uint8_t*)0x7fff001fede5 = t439;
    *(uint8_t*)0x7fff001fede4 = t440;
    *(uint8_t*)0x7fff001fede3 = t441;
    *(uint8_t*)0x7fff001fede2 = t442;
    *(uint8_t*)0x7fff001fede1 = t443;
    *(uint64_t*)0x7fff001fede0 = v8199;

    // 0x1427eada0: mov r8d, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x1427eada3: and r8d, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x1427eada6: and eax, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x1427eada8: and ecx, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x1427eadb8: mov esi, edi
    *(bytes<0>*)<sym> = t448;

    // 0x1427eadba: and esi, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x1427eadbc: lea r10d, [rdx + rdi]
    *(bytes<0>*)<sym> = t450;

    // 0x1427eadc0: or edi, edx
    *(bytes<0>*)<sym> = t451;

    // 0x1427eadc5: cmp r8d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1427eadcf: cmp ecx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x1427eadd5: mov dword ptr [rbp - 0x30], r11d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t454;

    // 0x1427eadd9: add r10d, r14d
    *(bytes<0>*)<sym> = t455;

    // 0x1427eaddc: mov r15d, r14d
    *(bytes<0>*)<sym> = t456;

    // 0x1427eade2: sub r10d, edi
    *(bytes<0>*)<sym> = t457;

    // 0x1427eade5: sub r10d, r11d
    *(bytes<0>*)<sym> = t458;

    // 0x1427eadf2: and r8d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x1427eadf5: and r11d, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x1427eae06: mov eax, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x1427eae09: and eax, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x1427eae0b: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = t463;
    *(uint8_t*)0x7fff001fed3a = t464;
    *(uint8_t*)0x7fff001fed39 = t465;
    *(uint32_t*)0x7fff001fed38 = v8413;

    // 0x1427eae11: lea eax, [r10 + r13]
    *(bytes<0>*)<sym> = t466;

    // 0x1427eae15: or r10d, r13d
    *(bytes<0>*)<sym> = t467;

    // 0x1427eae1b: cmp esi, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x1427eae22: mov dword ptr [rbp - 0xf0], r15d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = v8337;

    // 0x1427eae29: add edx, r15d
    *(bytes<0>*)<sym> = t469;

    // 0x1427eae2e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t470;

    // 0x1427eae38: mov edx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1427eae3a: and edx, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x1427eae3d: or edx, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x1427eae43: cmp r11d, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x1427eae4a: mov r11d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t454;

    // 0x1427eae4e: add edi, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x1427eae51: neg edi
    *(bytes<0>*)<sym> = t476;

    // 0x1427eae56: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t477;

    // 0x1427eae6d: mov ecx, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1427eae70: and ecx, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x1427eae73: or ecx, r15d
    *(bytes<0>*)<sym> = t480;

    // 0x1427eae76: add eax, edx
    *(bytes<0>*)<sym> = t481;

    // 0x1427eae7b: and r11d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x1427eae7e: sub eax, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x1427eae81: sub eax, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x1427eae83: and ebx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1427eae94: mov eax, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x1427eaea0: cmp dword ptr [rbp - 0xf8], r11d
    *(bytes<0>*)<sym> = t487;

    // 0x1427eaeb5: add edx, r13d
    *(bytes<0>*)<sym> = t488;

    // 0x1427eaeb8: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t489;

    // 0x1427eaeca: cmp ebx, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x1427eaed8: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x4e;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0xeb;
    *(uint8_t*)0x7fff001fee43 = 0xc7;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v8759;

    // 0x1427eaee3: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v8772;

    // 0x1427eaeef: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v8785;

    // 0x1427eaef8: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
    *(uint64_t*)0x7fff001fee90 = v8798;

    // 0x1427eaf01: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t512;
    *(uint8_t*)0x7fff001feece = t513;
    *(uint8_t*)0x7fff001feecd = t514;
    *(uint8_t*)0x7fff001feecc = t515;
    *(uint8_t*)0x7fff001feecb = t516;
    *(uint8_t*)0x7fff001feeca = t517;
    *(uint8_t*)0x7fff001feec9 = t518;
    *(uint64_t*)0x7fff001feec8 = v8811;

    // 0x1427eaf13: add ecx, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x1427eaf16: neg ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1427eaf18: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t521;

    // 0x1427eaf28: movzx eax, cl
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x1427eaf49: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t524;
    *(uint8_t*)0x7fff001fef2e = t525;
    *(uint8_t*)0x7fff001fef2d = t526;
    *(uint8_t*)0x7fff001fef2c = t527;
    *(uint8_t*)0x7fff001fef2b = t528;
    *(uint8_t*)0x7fff001fef2a = t529;
    *(uint8_t*)0x7fff001fef29 = t530;
    *(uint64_t*)0x7fff001fef28 = v8923;

    // 0x1427eb018: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9123;

    // 0x1427eb068: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t531;
    *(uint8_t*)0x7fff001fef66 = t532;
    *(uint8_t*)0x7fff001fef65 = t533;
    *(uint8_t*)0x7fff001fef64 = t534;
    *(uint8_t*)0x7fff001fef63 = t535;
    *(uint8_t*)0x7fff001fef62 = t536;
    *(uint8_t*)0x7fff001fef61 = t537;
    *(uint64_t*)0x7fff001fef60 = v9233;

    // 0x1427eb08e: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t538;
    *(uint8_t*)0x7fff001fef9e = t539;
    *(uint8_t*)0x7fff001fef9d = t540;
    *(uint8_t*)0x7fff001fef9c = t541;
    *(uint8_t*)0x7fff001fef9b = t542;
    *(uint8_t*)0x7fff001fef9a = t543;
    *(uint8_t*)0x7fff001fef99 = t544;
    *(uint64_t*)0x7fff001fef98 = v9289;

    // 0x1427eb102: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9440;

    // 0x1427eb16e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x13;
    *(uint8_t*)0x7fff001fefde = 0x46;
    *(uint8_t*)0x7fff001fefdd = 0xc1;
    *(uint8_t*)0x7fff001fefdc = 0x79;
    *(uint8_t*)0x7fff001fefdb = 0x87;
    *(uint8_t*)0x7fff001fefda = 0x74;
    *(uint8_t*)0x7fff001fefd9 = 0x55;
    *(uint64_t*)0x7fff001fefd8 = v9547;

    // 0x1403b3107: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1403b310c;

    // 0x1403b3114: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3118;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t545;
    *(uint8_t*)0x7fff001feff6 = t546;
    *(uint8_t*)0x7fff001feff5 = t547;
    *(uint8_t*)0x7fff001feff4 = t548;
    *(uint8_t*)0x7fff001feff3 = t549;
    *(uint8_t*)0x7fff001feff2 = t550;
    *(uint8_t*)0x7fff001feff1 = t551;
    *(uint64_t*)0x7fff001feff0 = v9760;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t552;
    *(uint8_t*)0x7fff001fefee = t553;
    *(uint8_t*)0x7fff001fefed = t554;
    *(uint8_t*)0x7fff001fefec = t555;
    *(uint8_t*)0x7fff001fefeb = t556;
    *(uint8_t*)0x7fff001fefea = t557;
    *(uint8_t*)0x7fff001fefe9 = t558;
    *(uint64_t*)0x7fff001fefe8 = v9792;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v9790;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;
```
