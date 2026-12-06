# Devirtualized pseudocode — chain driver_140489677

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140489677` |
| seed | `0x9d2da41a657e9c9b` |
| insns_emulated | `4000` |
| expected_insns | `3062` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6d8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2666 |
| raw mem_writes | 5132 |
| stmts after lifting | 7798 |
| constant-only writes before fold | 3810 |
| constant-only writes after fold  | 3810 |
| byte-stores coalesced | 298 |
| stmts killed by DCE | 3177 |
| CSE duplicate RHS avoided | 262 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa5
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6da
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2794)
    t2 = zext<?>(v2885)
    t3 = zext<?>(v2899)
    t4 = (v2927 * v2900)
    t5 = (v2975 - v2929)
    t6 = (v2991 + v2929)
    t7 = (v2999 + v3016)
    t8 = (v3058 * v2933)
    t9 = (v3070 - v3066)
   t10 = (v3090 + v3066)
   t11 = (v3098 + v3086)
   t12 = (v3524 * v3386)
   t13 = (v3516 + v3526)
   t14 = (v3478 + v3541)
   t15 = (v3510 + v3541)
   t16 = (v3680 * v3295)
   t17 = concat(0x30127e, (0xd8 & extract<7:0>(v3682)))
   t18 = concat(0x424000, (0xd8 & extract<7:0>(v3682)))
   t19 = zext<?>(v6806)
   t20 = concat(extract<63:8>(v6848), 0x0)
   t21 = zext<?>(v6861)
   t22 = concat(extract<63:8>(v6857), (extract<7:0>(v6806) - extract<7:0>((v6850 + v6850))))
   t23 = concat(extract<63:8>(v6872), (extract<7:0>(v6806) & 0x1f))
   t24 = concat(extract<63:8>(v6859), (extract<7:0>(v6806) & 0x1f))
   t25 = concat(extract<63:8>(v6807), (extract<7:0>(v6806) >> 0x5))
   t26 = concat(extract<63:8>(v6857), ((extract<7:0>(v6806) - extract<7:0>((v6850 + v6850))) & 0x1f))
   t27 = concat(extract<63:8>(v6807), ((extract<7:0>(v6806) >> 0x5) - zext<?>(v6936)))
   t28 = concat(extract<63:8>(v6807), (((extract<7:0>(v6806) >> 0x5) - zext<?>(v6936)) << 0x5))
   t29 = concat(extract<63:8>(v6807), ((((extract<7:0>(v6806) >> 0x5) - zext<?>(v6936)) << 0x5) | ((extract<7:0>(v6806) - extract<7:0>((v6850 + v6850))) & 0x1f)))
   t30 = (v6979 ^ v6975)
   t31 = (v6981 * v6975)
   t32 = (v6992 >> 0x3c)
   t33 = (v7001 >> 0x20)
   t34 = (v7003 >> (zext<64>(extract<7:0>(v6994)) & 0x3f))
   t35 = (v7019 ^ v7017)
   t36 = (v7021 * v7017)
   t37 = (v7032 >> 0x3c)
   t38 = (v7041 >> 0x20)
   t39 = (v7043 >> (zext<64>(extract<7:0>(v7034)) & 0x3f))
   t40 = (v7010 ^ v6988)
   t41 = (v7057 * v6975)
   t42 = (v7050 ^ v7028)
   t43 = (v7068 * v7017)
   t44 = (v7081 ^ v7079)
   t45 = (v7083 * v7079)
   t46 = (v7094 >> 0x3c)
   t47 = (v7103 >> 0x20)
   t48 = (v7105 >> (zext<64>(extract<7:0>(v7096)) & 0x3f))
   t49 = (v7112 ^ v7090)
   t50 = (v7119 * v7079)
   t51 = (v7126 ^ v7064)
   t52 = (v7139 ^ v7137)
   t53 = (v7141 * v7137)
   t54 = (v7152 >> 0x3c)
   t55 = (v7161 >> 0x20)
   t56 = (v7163 >> (zext<64>(extract<7:0>(v7154)) & 0x3f))
   t57 = (v7177 ^ v7130)
   t58 = (v7170 ^ v7148)
   t59 = (v7186 * v7137)
   t60 = (v7193 ^ v7064)
   t61 = (v7204 ^ v7197)
   t62 = (v7075 ^ v7064)
   t63 = (v7231 + v7213)
   t64 = (v7206 | v7179)
   t65 = concat(0x0, ((v7253 == 1) ? 0x1 : 0x0))
   t66 = (v7259 ^ v7257)
   t67 = (v7261 * v7257)
   t68 = (v7272 >> 0x3c)
   t69 = (v7281 >> 0x20)
   t70 = (v7283 >> (zext<64>(extract<7:0>(v7274)) & 0x3f))
   t71 = (v7290 ^ v7268)
   t72 = (v7297 * v7257)
   t73 = (v7304 ^ v7064)
   t74 = concat(0x0, ((v7323 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v7329)
   t76 = (v7233 * v7337)
   t77 = (v7641 - v7611)
   t78 = (v7746 - v7738)
   t79 = (v7756 + v7748)
   t80 = (v7822 ^ v7818)
   t81 = (v7824 * v7818)
   t82 = (v7835 >> 0x3c)
   t83 = (v7844 >> 0x20)
   t84 = (v7846 >> (zext<64>(extract<7:0>(v7837)) & 0x3f))
   t85 = (v7639 - v7797)
   t86 = (v7872 - v7797)
   t87 = (v7853 ^ v7831)
   t88 = (v7890 * v7818)
   t89 = (v7903 ^ v7901)
   t90 = (v7905 * v7901)
   t91 = (v7916 >> 0x3c)
   t92 = (v7925 >> 0x20)
   t93 = (v7927 >> (zext<64>(extract<7:0>(v7918)) & 0x3f))
   t94 = (v7934 ^ v7912)
   t95 = (v7941 * v7901)
   t96 = (v7897 ^ v7948)
   t97 = (v7959 ^ v7952)
   t98 = (v7970 ^ v7968)
   t99 = (v7972 * v7968)
  t100 = (v7983 >> 0x3c)
  t101 = (v7992 >> 0x20)
  t102 = (v7994 >> (zext<64>(extract<7:0>(v7985)) & 0x3f))
  t103 = (v8001 ^ v7979)
  t104 = (v8008 * v7968)
  t105 = (v8015 ^ v7948)
  t106 = (v8026 ^ v8019)
  t107 = (v8028 | v7961)
  t108 = concat(0x30127e, ((v8068 == 1) ? 0x1 : 0x0))
  t109 = (v8074 ^ v8072)
  t110 = (v8076 * v8072)
  t111 = (v8087 >> 0x3c)
  t112 = (v8096 >> 0x20)
  t113 = (v8098 >> (zext<64>(extract<7:0>(v8089)) & 0x3f))
  t114 = (v8105 ^ v8083)
  t115 = (v8112 * v8072)
  t116 = (v8119 ^ v7948)
  t117 = concat(0x0, ((v8152 == 1) ? 0x1 : 0x0))
  t118 = (v8160 ^ v8158)
  t119 = (v8162 * v8158)
  t120 = (v8173 >> 0x3c)
  t121 = (v8182 >> 0x20)
  t122 = (v8184 >> (zext<64>(extract<7:0>(v8175)) & 0x3f))
  t123 = (v8191 ^ v8169)
  t124 = (v8220 * v8158)
  t125 = (v8227 ^ v7948)
  t126 = (v8249 - v7797)
  t127 = (v8279 ^ v8275)
  t128 = (v8281 * v8275)
  t129 = (v8292 >> 0x3c)
  t130 = (v8301 >> 0x20)
  t131 = (v8303 >> (zext<64>(extract<7:0>(v8294)) & 0x3f))
  t132 = (v8317 + v8267)
  t133 = (v8310 ^ v8288)
  t134 = (v8327 * v8275)
  t135 = (v8340 ^ v8338)
  t136 = (v8342 * v8338)
  t137 = (v8353 >> 0x3c)
  t138 = (v8362 >> 0x20)
  t139 = (v8364 >> (zext<64>(extract<7:0>(v8355)) & 0x3f))
  t140 = (v8371 ^ v8349)
  t141 = (v8378 * v8338)
  t142 = (v8334 ^ v8385)
  t143 = (v8398 ^ v8396)
  t144 = (v8400 * v8396)
  t145 = (v8411 >> 0x3c)
  t146 = (v8420 >> 0x20)
  t147 = (v8422 >> (zext<64>(extract<7:0>(v8413)) & 0x3f))
  t148 = (v8436 ^ v8389)
  t149 = (v8429 ^ v8407)
  t150 = (v8445 * v8396)
  t151 = (v8452 ^ v8385)
  t152 = (v8463 ^ v8456)
  t153 = (v8465 | v8438)
  t154 = (v8481 ^ v8479)
  t155 = (v8483 * v8479)
  t156 = (v8494 >> 0x3c)
  t157 = (v8503 >> 0x20)
  t158 = (v8505 >> (zext<64>(extract<7:0>(v8496)) & 0x3f))
  t159 = (v8512 ^ v8490)
  t160 = (v8519 * v8479)
  t161 = (v8526 ^ v8385)
  t162 = (v8537 ^ v8530)
  t163 = (v8539 | v8472)
  t164 = concat(0x0, ((v8562 == 1) ? 0x1 : 0x0))
  t165 = (v8568 ^ v8566)
  t166 = (v8570 * v8566)
  t167 = (v8581 >> 0x3c)
  t168 = (v8590 >> 0x20)
  t169 = (v8592 >> (zext<64>(extract<7:0>(v8583)) & 0x3f))
  t170 = (v8599 ^ v8577)
  t171 = (v8613 * v8566)
  t172 = (v8620 ^ v8385)
  t173 = (v8642 - v7797)
  t174 = (v8676 + v8668)
  t175 = (v7797 + v3243)
  t176 = (v8710 + v8733)
  t177 = (v8771 - v8764)
  t178 = (v8781 + v8773)
  t179 = (v8783 * v7330)
  t180 = zext<?>(v8797)
  t181 = zext<?>(v8800)
  t182 = zext<?>(v8808)
  t183 = zext<?>(v8811)
  t184 = zext<?>(v8819)
  t185 = zext<?>(v8828)
  t186 = zext<?>(v8831)
  t187 = zext<?>(v8839)
  t188 = zext<?>(v8848)
  t189 = zext<?>(v8857)
  t190 = zext<?>(v8866)
  t191 = (v8874 >> 0x1b)
  t192 = zext<?>(v8883)
  t193 = zext<?>(v8886)
  t194 = (v8894 >> 0x1a)
  t195 = zext<?>(v8903)
  t196 = concat(0x0, (((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v8936)
  t198 = zext<?>(v8947)
  t199 = zext<?>(v8956)
  t200 = (v8957 << 0x1b)
  t201 = (v8867 | v8967)
  t202 = zext<?>(v8981)
  t203 = zext<?>(v8989)
  t204 = (v8997 >> 0x36)
  t205 = (v8277 >> 0x35)
  t206 = zext<?>(v9013)
  t207 = concat(0x0, (((~(v9030) & ~(v9034)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v9045)
  t209 = concat(0x0, ((v9052 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v9056)
  t211 = zext<?>(v9064)
  t212 = zext<?>(v9072)
  t213 = concat(extract<63:16>(v8999), (extract<15:0>(v8999) + zext<?>(v9082)))
  t214 = zext<?>(v9096)
  t215 = (v9105 & v8974)
  t216 = zext<?>(v9114)
  t217 = (v9115 << 0x36)
  t218 = (v9107 - v8764)
  t219 = (v9130 - v8791)
  t220 = (v9123 + v9146)
  t221 = (v9148 + v9138)
  t222 = (v8773 - v8791)
  t223 = (v9180 + v9146)
  t224 = (v8791 + v8764)
  t225 = (v9276 + v9268)
  t226 = (v9353 - v9346)
  t227 = (v9363 + v9355)
  t228 = (v9365 * v9398)
  t229 = (v9407 + v9415)
  t230 = zext<?>(v9449)
  t231 = zext<?>(v9458)
  t232 = (v9467 * v9459)
  t233 = (v9469 - v9473)
  t234 = (v9487 ^ v9483)
  t235 = (v9489 * v9483)
  t236 = (v9500 >> 0x3c)
  t237 = (v9509 >> 0x20)
  t238 = (v9511 >> (zext<64>(extract<7:0>(v9502)) & 0x3f))
  t239 = (v9518 ^ v9496)
  t240 = (v9537 * v9483)
  t241 = (v9550 ^ v9548)
  t242 = (v9552 * v9548)
  t243 = (v9563 >> 0x3c)
  t244 = (v9559 >> 0x20)
  t245 = (v9574 >> (zext<64>(extract<7:0>(v9567)) & 0x3f))
  t246 = (v9581 ^ v9565)
  t247 = (v9588 * v9548)
  t248 = zext<?>(v9599)
  t249 = zext<?>(v9602)
  t250 = zext<?>(v9614)
  t251 = zext<?>(v9622)
  t252 = zext<?>(v9631)
  t253 = (v9640 * v9632)
  t254 = (v9642 - v9529)
  t255 = (v9688 - v9681)
  t256 = (v9698 + v9690)
  t257 = (v9700 * v9398)
  t258 = (v9595 ^ v9544)
  t259 = (v10008 ^ v10001)
  t260 = (v10017 + v10010)
  t261 = (v10027 ^ v10001)
  t262 = (v10036 + v10029)
  t263 = zext<?>(v10046)
  t264 = concat(extract<63:8>(v10047), (extract<7:0>(v10001) ^ 0x34))
  t265 = concat(extract<63:8>(v10047), ((extract<7:0>(v10001) ^ 0x34) + 0x7a))
  t266 = zext<?>(v10064)
  t267 = concat(extract<63:8>(v10065), (extract<7:0>(v10001) ^ 0xf6))
  t268 = concat(extract<63:8>(v10065), ((extract<7:0>(v10001) ^ 0xf6) + 0x9c))
  t269 = zext<?>(v10095)
  t270 = zext<?>(v10100)
  t271 = concat(extract<63:8>(v10096), (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) | ((extract<7:0>(v10001) ^ 0x34) + 0x7a)))
  t272 = concat(extract<63:8>(v10101), (extract<7:0>((v10096 + v10056)) - (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) | ((extract<7:0>(v10001) ^ 0x34) + 0x7a))))
  t273 = zext<?>(v10129)
  t274 = concat(extract<63:8>(v10130), (extract<7:0>(v10001) ^ 0x15))
  t275 = concat(extract<63:8>(v10130), ((extract<7:0>(v10001) ^ 0x15) + 0x7))
  t276 = concat(extract<63:8>(v10130), (((extract<7:0>(v10001) ^ 0x15) + 0x7) + 0x89))
  t277 = zext<?>(v10161)
  t278 = zext<?>(v10191)
  t279 = zext<?>(v10196)
  t280 = zext<?>(v10211)
  t281 = zext<?>(v10216)
  t282 = zext<?>(v10231)
  t283 = zext<?>(v10261)
  t284 = zext<?>(v10264)
  t285 = zext<?>(v10279)
  t286 = zext<?>(v10282)
  t287 = concat(extract<63:8>(v10098), (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) & 0x1f))
  t288 = concat(extract<63:8>(v10110), (extract<7:0>((v10096 + v10056)) & 0x1f))
  t289 = concat(extract<63:8>(v10047), (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5))
  t290 = concat(extract<63:8>(v10065), (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5))
  t291 = concat(extract<63:8>(v10065), ((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)))
  t292 = zext<?>(v10334)
  t293 = concat(extract<63:8>(v10335), (((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)) | (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5)))
  t294 = concat(extract<63:8>(v10065), ((((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)) + (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5)) + zext<?>(v10346)))
  t295 = concat(extract<63:8>(v10101), ((extract<7:0>((v10096 + v10056)) - (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) | ((extract<7:0>(v10001) ^ 0x34) + 0x7a))) & 0x1f))
  t296 = concat(extract<63:8>(v10065), (((((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)) + (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5)) + zext<?>(v10346)) - ((((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)) | (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5)) + zext<?>(v10369))))
  t297 = concat(extract<63:8>(v10065), ((((((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)) + (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5)) + zext<?>(v10346)) - ((((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)) | (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5)) + zext<?>(v10369))) << 0x5))
  t298 = concat(extract<63:8>(v10065), (((((((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)) + (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5)) + zext<?>(v10346)) - ((((((extract<7:0>(v10001) ^ 0xf6) + 0x9c) >> 0x5) + zext<?>(v10320)) | (((extract<7:0>(v10001) ^ 0x34) + 0x7a) >> 0x5)) + zext<?>(v10369))) << 0x5) | ((extract<7:0>((v10096 + v10056)) - (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) | ((extract<7:0>(v10001) ^ 0x34) + 0x7a))) & 0x1f)))
  t299 = zext<?>(v10852)
  t300 = zext<?>(v10935)
  t301 = zext<?>(v10940)
  t302 = zext<?>(v10951)
  t303 = concat(extract<63:8>(v10961), (extract<7:0>(v10961) ^ 0x63))
  t304 = concat(extract<63:8>(v10961), ((extract<7:0>(v10961) ^ 0x63) + 0x15))
  t305 = zext<?>(v10986)
  t306 = concat(0x0, (((~(v11019) & ~(v11023)) == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v11038)
  t308 = zext<?>(v11068)
  t309 = zext<?>(v11089)
  t310 = zext<?>(v11097)
  t311 = zext<?>(v11105)
  t312 = concat(0x0, (((~(v11129) & ~(v11133)) == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, ((v11149 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v11153)
  t315 = zext<?>(v11161)
  t316 = (v11175 >> 0x1e)
  t317 = zext<?>(v11340)
  t318 = zext<?>(v11362)
  t319 = zext<?>(v11372)
  t320 = zext<?>(v11380)
  t321 = concat(0x3fff, ((extract<7:0>(v10961) ^ 0x63) + 0x15))
  t322 = zext<?>(v11390)
  t323 = zext<?>(v11409)
  t324 = zext<?>(v11412)
  t325 = zext<?>(v11420)
  t326 = zext<?>(v11436)
  t327 = zext<?>(v11447)
  t328 = concat(extract<63:8>(v11448), (extract<7:0>(v11445) ^ 0xd9))
  t329 = concat(extract<63:8>(v11448), ((extract<7:0>(v11445) ^ 0xd9) + 0xc1))
  t330 = zext<?>(v11467)
  t331 = zext<?>(v11479)
  t332 = zext<?>(v11496)
  t333 = zext<?>(v11508)
  t334 = zext<?>(v11515)
  t335 = zext<?>(v11523)
  t336 = zext<?>(v11533)
  t337 = zext<?>(v11547)
  t338 = zext<?>(v11557)
  t339 = zext<?>(v11565)
  t340 = zext<?>(v11575)
  t341 = zext<?>(v11591)
  t342 = zext<?>(v11599)
  t343 = zext<?>(v11610)
  t344 = zext<?>(v11621)
  t345 = zext<?>(v11629)
  t346 = zext<?>(v11640)
  t347 = zext<?>(v11669)
  t348 = zext<?>(v11677)
  t349 = zext<?>(v11694)
  t350 = zext<?>(v11728)
  t351 = zext<?>(v11746)
  t352 = zext<?>(v11754)
  t353 = zext<?>(v11771)
  t354 = zext<?>(v11783)
  t355 = zext<?>(v11791)
  t356 = zext<?>(v11794)
  t357 = zext<?>(v11805)
  t358 = zext<?>(v11823)
  t359 = zext<?>(v11842)
  t360 = zext<?>(v11861)
  t361 = zext<?>(v11870)
  t362 = zext<?>(v11885)
  t363 = zext<?>(v11895)
  t364 = zext<?>(v11905)
  t365 = zext<?>(v11917)
  t366 = zext<?>(v11925)
  t367 = zext<?>(v11935)
  t368 = zext<?>(v11950)
  t369 = concat(0x0, (((~(v11968) & ~(v11972)) == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v11983)
  t371 = concat(0x0, (((~(v12001) & ~(v12005)) == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v12011)
  t373 = zext<?>(v12023)
  t374 = zext<?>(v12033)
  t375 = zext<?>(v12038)
  t376 = zext<?>(v12046)
  t377 = zext<?>(v12061)
  t378 = zext<?>(v12072)
  t379 = zext<?>(v12082)
  t380 = zext<?>(v12092)
  t381 = zext<?>(v12107)
  t382 = concat(0x0, (((~(v12125) & ~(v12129)) == 1) ? 0x1 : 0x0))
  t383 = concat(0x0, (((~(v12149) & ~(v12153)) == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v12164)
  t385 = zext<?>(v12175)
  t386 = zext<?>(v12184)
  t387 = zext<?>(v12193)
  t388 = zext<?>(v12205)
  t389 = zext<?>(v12224)
  t390 = zext<?>(v12238)
  t391 = zext<?>(v12256)
  t392 = zext<?>(v12264)
  t393 = zext<?>(v12284)
  t394 = zext<?>(v12295)
  t395 = zext<?>(v12303)
  t396 = zext<?>(v12318)
  t397 = zext<?>(v12327)
  t398 = zext<?>(v12346)
  t399 = zext<?>(v12357)
  t400 = zext<?>(v12365)
  t401 = zext<?>(v12375)
  t402 = zext<?>(v12395)
  t403 = zext<?>(v12406)
  t404 = zext<?>(v12423)
  t405 = zext<?>(v12444)
  t406 = zext<?>(v12459)
  t407 = zext<?>(v12480)
  t408 = concat(extract<63:8>(v12481), (extract<7:0>(v12478) ^ 0x2c))
  t409 = concat(extract<63:8>(v12481), ((extract<7:0>(v12478) ^ 0x2c) + 0x50))
  t410 = zext<?>(v12502)
  t411 = concat(0x0, (((~(v12519) & ~(v12523)) == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v12534)
  t413 = concat(0x0, (((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0))
  t414 = zext<?>(v12582)
  t415 = zext<?>(v12590)
  t416 = zext<?>(v12602)
  t417 = zext<?>(v12635)
  t418 = zext<?>(v12653)
  t419 = zext<?>(v12667)
  t420 = zext<?>(v12682)
  t421 = zext<?>(v12685)
  t422 = zext<?>(v12696)
  t423 = zext<?>(v12704)
  t424 = zext<?>(v12721)
  t425 = zext<?>(v12733)
  t426 = zext<?>(v12754)
  t427 = zext<?>(v12773)
  t428 = zext<?>(v12782)
  t429 = zext<?>(v12791)
  t430 = zext<?>(v12808)
  t431 = zext<?>(v12823)
  t432 = zext<?>(v12834)
  t433 = zext<?>(v12847)
  t434 = concat(0x0, (((~(v12864) & ~(v12868)) == 1) ? 0x1 : 0x0))
  t435 = zext<?>(v12879)
  t436 = zext<?>(v12888)
  t437 = zext<?>(v12897)
  t438 = zext<?>(v12918)
  t439 = concat(0x0, (((~(v12943) & ~(v12947)) == 1) ? 0x1 : 0x0))
  t440 = zext<?>(v12962)
  t441 = zext<?>(v12978)
  t442 = zext<?>(v12990)
  t443 = zext<?>(v13000)
  t444 = zext<?>(v13019)
  t445 = zext<?>(v13026)
  t446 = zext<?>(v13045)
  t447 = zext<?>(v13070)
  t448 = concat(0x0, (((~(v13087) & ~(v13091)) == 1) ? 0x1 : 0x0))
  t449 = zext<?>(v13104)
  t450 = zext<?>(v13107)
  t451 = concat(0x0, (((~(v13124) & ~(v13128)) == 1) ? 0x1 : 0x0))
  t452 = zext<?>(v13141)
  t453 = zext<?>(v13151)
  t454 = zext<?>(v13158)
  t455 = zext<?>(v13166)
  t456 = zext<?>(v13189)
  t457 = zext<?>(v13197)
  t458 = concat(0x0, (((~(v13216) & ~(v13220)) == 1) ? 0x1 : 0x0))
  t459 = zext<?>(v13226)
  t460 = zext<?>(v13229)
  t461 = concat(0x0, ((v13250 == 1) ? 0x1 : 0x0))
  t462 = zext<?>(v13254)
  t463 = zext<?>(v13262)
  t464 = concat(0x0, (((~(v13279) & ~(v13283)) == 1) ? 0x1 : 0x0))
  t465 = zext<?>(v13289)
  t466 = zext<?>(v13292)
  t467 = zext<?>(v13301)
  t468 = concat(0x0, ((v13324 == 1) ? 0x1 : 0x0))
  t469 = zext<?>(v13328)
  t470 = zext<?>(v13336)
  t471 = zext<?>(v13344)
  t472 = zext<?>(v13353)
  t473 = zext<?>(v13362)
  t474 = zext<?>(v13371)
  t475 = zext<?>(v13393)
  t476 = zext<?>(v13402)
  t477 = zext<?>(v13411)
  t478 = zext<?>(v13420)
  t479 = zext<?>(v13429)
  t480 = zext<?>(v13438)
  t481 = zext<?>(v13449)
  t482 = zext<?>(v13452)
  t483 = zext<?>(v13471)
  t484 = zext<?>(v13489)
  t485 = zext<?>(v13499)
  t486 = zext<?>(v13511)
  t487 = concat(0x0, (((~(v13541) & ~(v13545)) == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v13549)
  t489 = zext<?>(v13561)
  t490 = zext<?>(v13569)
  t491 = zext<?>(v13584)
  t492 = zext<?>(v13591)
  t493 = concat(0x0, (((~(v13623) & ~(v13627)) == 1) ? 0x1 : 0x0))
  t494 = zext<?>(v13644)
  t495 = zext<?>(v13657)
  t496 = zext<?>(v13660)
  t497 = zext<?>(v13669)
  t498 = zext<?>(v13682)
  t499 = zext<?>(v13704)
  t500 = zext<?>(v13713)
  t501 = zext<?>(v13722)
  t502 = zext<?>(v13731)
  t503 = zext<?>(v13740)
  t504 = zext<?>(v13749)
  t505 = zext<?>(v13759)
  t506 = zext<?>(v13768)
  t507 = zext<?>(v13778)
  t508 = zext<?>(v13789)
  t509 = zext<?>(v13797)
  t510 = zext<?>(v13808)
  t511 = zext<?>(v13816)
  t512 = zext<?>(v13824)
  t513 = zext<?>(v13834)
  t514 = zext<?>(v13849)
  t515 = zext<?>(v13852)
  t516 = zext<?>(v13863)
  t517 = zext<?>(v13866)
  t518 = zext<?>(v13875)
  t519 = zext<?>(v13899)
  t520 = zext<?>(v13920)
  t521 = zext<?>(v13928)
  t522 = zext<?>(v13937)
  t523 = concat(0x0, (((~(v13954) & ~(v13958)) == 1) ? 0x1 : 0x0))
  t524 = zext<?>(v13962)
  t525 = zext<?>(v13965)
  t526 = concat(0x0, ((v13979 == 1) ? 0x1 : 0x0))
  t527 = zext<?>(v13985)
  t528 = zext<?>(v13993)
  t529 = concat(0x0, (((~(v14017) & ~(v14021)) == 1) ? 0x1 : 0x0))
  t530 = concat(0x0, ((v14030 == 1) ? 0x1 : 0x0))
  t531 = zext<?>(v14036)
  t532 = zext<?>(v14044)
  t533 = zext<?>(v14061)
  t534 = zext<?>(v14069)
  t535 = zext<?>(v14076)
  t536 = zext<?>(v14081)
  t537 = zext<?>(v14092)
  t538 = zext<?>(v14100)
  t539 = zext<?>(v14113)
  t540 = zext<?>(v14121)
  t541 = zext<?>(v14134)
  t542 = zext<?>(v14157)
  t543 = zext<?>(v14170)
  t544 = concat(0x0, (((~(v14187) & ~(v14191)) == 1) ? 0x1 : 0x0))
  t545 = zext<?>(v14195)
  t546 = zext<?>(v14204)
  t547 = concat(0x0, ((extract<15:0>(v14193) + extract<15:0>(v14121)) + zext<?>(v14227)))
  t548 = zext<?>(v14243)
  t549 = zext<?>(v14250)
  t550 = zext<?>(v14255)
  t551 = zext<?>(v14264)
  t552 = zext<?>(v14272)
  t553 = zext<?>(v14281)
  t554 = zext<?>(v14292)
  t555 = zext<?>(v14300)
  t556 = zext<?>(v14315)
  t557 = zext<?>(v14320)
  t558 = concat(0x0, (((~(v14337) & ~(v14341)) == 1) ? 0x1 : 0x0))
  t559 = zext<?>(v14345)
  t560 = zext<?>(v14354)
  t561 = concat(0x0, ((extract<15:0>(v14343) + extract<15:0>(v14300)) + zext<?>(v14364)))
  t562 = zext<?>(v14380)
  t563 = zext<?>(v14396)
  t564 = zext<?>(v14404)
  t565 = zext<?>(v14412)
  t566 = zext<?>(v14419)
  t567 = zext<?>(v14431)
  t568 = zext<?>(v14453)
  t569 = zext<?>(v14477)
  t570 = zext<?>(v14487)
  t571 = zext<?>(v14490)
  t572 = concat(0x0, (((~(v14516) & ~(v14520)) == 1) ? 0x1 : 0x0))
  t573 = zext<?>(v14533)
  t574 = zext<?>(v14542)
  t575 = zext<?>(v14551)
  t576 = zext<?>(v14560)
  t577 = zext<?>(v14569)
  t578 = zext<?>(v14585)
  t579 = zext<?>(v14594)
  t580 = zext<?>(v14603)
  t581 = zext<?>(v14612)
  t582 = concat(0x0, (((~(v14629) & ~(v14633)) == 1) ? 0x1 : 0x0))
  t583 = zext<?>(v14641)
  t584 = zext<?>(v14652)
  t585 = zext<?>(v14661)
  t586 = zext<?>(v14664)
  t587 = zext<?>(v14673)
  t588 = zext<?>(v14676)
  t589 = zext<?>(v14685)
  t590 = zext<?>(v14688)
  t591 = zext<?>(v14697)
  t592 = zext<?>(v14706)
  t593 = zext<?>(v14715)
  t594 = zext<?>(v14724)
  t595 = zext<?>(v14733)
  t596 = zext<?>(v14742)
  t597 = zext<?>(v14751)
  t598 = zext<?>(v14760)
  t599 = zext<?>(v14769)
  t600 = zext<?>(v14778)
  t601 = zext<?>(v14787)
  t602 = zext<?>(v14798)
  t603 = zext<?>(v14806)
  t604 = concat(0x0, (((~(v14823) & ~(v14827)) == 1) ? 0x1 : 0x0))
  t605 = zext<?>(v14831)
  t606 = zext<?>(v14840)
  t607 = zext<?>(v14849)
  t608 = zext<?>(v14858)
  t609 = zext<?>(v14867)
  t610 = concat(extract<63:16>(v14868), ((extract<15:0>(v14867) + extract<15:0>(v14635)) + zext<?>(v14878)))
  t611 = concat(extract<63:16>(v14868), ((((extract<15:0>(v14867) + extract<15:0>(v14635)) + zext<?>(v14878)) + concat(v14527, v14528)) + zext<?>(v14894)))
  t612 = concat(extract<63:16>(v14868), ((((((extract<15:0>(v14867) + extract<15:0>(v14635)) + zext<?>(v14878)) + concat(v14527, v14528)) + zext<?>(v14894)) + extract<15:0>(v14829)) + zext<?>(v14912)))
  t613 = zext<?>(v14926)
  t614 = zext<?>(v14934)
  t615 = zext<?>(v14937)
  t616 = zext<?>(v14945)
  t617 = zext<?>(v14955)
  t618 = zext<?>(v14965)
  t619 = zext<?>(v14968)
  t620 = zext<?>(v14976)
  t621 = zext<?>(v14987)
  t622 = zext<?>(v14996)
  t623 = zext<?>(v15005)
  t624 = zext<?>(v15013)
  t625 = zext<?>(v15022)
  t626 = zext<?>(v15033)
  t627 = zext<?>(v15043)
  t628 = zext<?>(v15051)
  t629 = concat(extract<63:8>(v14977), ((extract<7:0>(v12478) ^ 0x2c) + 0x50))
  t630 = zext<?>(v15061)
  t631 = zext<?>(v15071)
  t632 = zext<?>(v15074)
  t633 = zext<?>(v15082)
  t634 = zext<?>(v15093)
  t635 = zext<?>(v15104)
  t636 = zext<?>(v15114)
  t637 = zext<?>(v15119)
  t638 = zext<?>(v15127)
  t639 = zext<?>(v15139)
  t640 = zext<?>(v15147)
  t641 = zext<?>(v15155)
  t642 = zext<?>(v15165)
  t643 = zext<?>(v15175)
  t644 = zext<?>(v15183)
  t645 = concat(0x0, (((~(v15201) & ~(v15205)) == 1) ? 0x1 : 0x0))
  t646 = concat(0x0, (((~(v15218) & ~(v15222)) == 1) ? 0x1 : 0x0))
  t647 = zext<?>(v15226)
  t648 = zext<?>(v15237)
  t649 = zext<?>(v15246)
  t650 = zext<?>(v15257)
  t651 = zext<?>(v15265)
  t652 = zext<?>(v15275)
  t653 = zext<?>(v15283)
  t654 = zext<?>(v15288)
  t655 = zext<?>(v15296)
  t656 = zext<?>(v15306)
  t657 = zext<?>(v15314)
  t658 = zext<?>(v15322)
  t659 = concat(0x0, (((~(v15339) & ~(v15343)) == 1) ? 0x1 : 0x0))
  t660 = zext<?>(v15347)
  t661 = concat(0x0, ((v15368 == 1) ? 0x1 : 0x0))
  t662 = zext<?>(v15372)
  t663 = zext<?>(v15380)
  t664 = concat(0x0, (((~(v15397) & ~(v15401)) == 1) ? 0x1 : 0x0))
  t665 = zext<?>(v15405)
  t666 = zext<?>(v15414)
  t667 = concat(0x0, ((v15435 == 1) ? 0x1 : 0x0))
  t668 = zext<?>(v15439)
  t669 = zext<?>(v15447)
  t670 = zext<?>(v15455)
  t671 = zext<?>(v15464)
  t672 = zext<?>(v15473)
  t673 = zext<?>(v15482)
  t674 = zext<?>(v15493)
  t675 = zext<?>(v15501)
  t676 = zext<?>(v15509)
  t677 = zext<?>(v15519)
  t678 = zext<?>(v15529)
  t679 = zext<?>(v15541)
  t680 = zext<?>(v15555)
  t681 = zext<?>(v15572)
  t682 = zext<?>(v15579)
  t683 = zext<?>(v15587)
  t684 = zext<?>(v15596)
  t685 = zext<?>(v15611)
  t686 = zext<?>(v15618)
  t687 = zext<?>(v15626)
  t688 = zext<?>(v15637)
  t689 = zext<?>(v15647)
  t690 = zext<?>(v15659)
  t691 = zext<?>(v15669)
  t692 = zext<?>(v15672)
  t693 = zext<?>(v15681)
  t694 = zext<?>(v15699)
  t695 = zext<?>(v15711)
  t696 = zext<?>(v15719)
  t697 = zext<?>(v15729)
  t698 = concat(0x0, (((~(v15746) & ~(v15750)) == 1) ? 0x1 : 0x0))
  t699 = zext<?>(v15765)
  t700 = zext<?>(v15774)
  t701 = zext<?>(v15796)
  t702 = zext<?>(v15815)
  t703 = zext<?>(v15823)
  t704 = zext<?>(v15831)
  t705 = concat(0x0, (((~(v15848) & ~(v15852)) == 1) ? 0x1 : 0x0))
  t706 = concat(0x0, ((v15868 == 1) ? 0x1 : 0x0))
  t707 = zext<?>(v15872)
  t708 = zext<?>(v15880)
  t709 = zext<?>(v15890)
  t710 = zext<?>(v15895)
  t711 = zext<?>(v15903)
  t712 = zext<?>(v15911)
  t713 = (v15916 >> 0x1e)
  t714 = zext<?>(v15925)
  t715 = zext<?>(v15930)
  t716 = zext<?>(v15939)
  t717 = zext<?>(v15948)
  t718 = zext<?>(v15956)
  t719 = zext<?>(v15965)
  t720 = zext<?>(v15973)
  t721 = zext<?>(v15984)
  t722 = concat(0x0, (((~(v16001) & ~(v16005)) == 1) ? 0x1 : 0x0))
  t723 = zext<?>(v16009)
  t724 = concat(0x0, (((~(v16027) & ~(v16031)) == 1) ? 0x1 : 0x0))
  t725 = zext<?>(v16035)
  t726 = zext<?>(v16044)
  t727 = zext<?>(v16053)
  t728 = zext<?>(v16061)
  t729 = zext<?>(v16070)
  t730 = zext<?>(v16092)
  t731 = zext<?>(v16102)
  t732 = zext<?>(v16110)
  t733 = concat(extract<63:8>(v16093), (((extract<7:0>(v10001) ^ 0x15) + 0x7) + 0x89))
  t734 = zext<?>(v16120)
  t735 = concat(extract<63:8>(v16121), ((((extract<7:0>(v10001) ^ 0x15) + 0x7) + 0x89) & 0x1f))
  t736 = concat(extract<63:8>(v16121), -(((((extract<7:0>(v10001) ^ 0x15) + 0x7) + 0x89) & 0x1f)))
  t737 = zext<?>(v16138)
  t738 = zext<?>(v16150)
  t739 = zext<?>(v16153)
  t740 = zext<?>(v16163)
  t741 = zext<?>(v16177)
  t742 = zext<?>(v16189)
  t743 = zext<?>(v16197)
  t744 = zext<?>(v16209)
  t745 = zext<?>(v16214)
  t746 = zext<?>(v16222)
  t747 = zext<?>(v16232)
  t748 = zext<?>(v16248)
  t749 = zext<?>(v16282)
  t750 = zext<?>(v16290)
  t751 = zext<?>(v16300)
  t752 = zext<?>(v16327)
  t753 = zext<?>(v16335)
  t754 = zext<?>(v16338)
  t755 = zext<?>(v16349)
  t756 = zext<?>(v16367)
  t757 = zext<?>(v16388)
  t758 = zext<?>(v16407)
  t759 = zext<?>(v16416)
  t760 = zext<?>(v16429)
  t761 = zext<?>(v16453)
  t762 = zext<?>(v16458)
  t763 = zext<?>(v16466)
  t764 = zext<?>(v16475)
  t765 = zext<?>(v16483)
  t766 = zext<?>(v16494)
  t767 = zext<?>(v16502)
  t768 = zext<?>(v16512)
  t769 = zext<?>(v16520)
  t770 = zext<?>(v16537)
  t771 = zext<?>(v16544)
  t772 = zext<?>(v16559)
  t773 = zext<?>(v16570)
  t774 = zext<?>(v16580)
  t775 = zext<?>(v16583)
  t776 = zext<?>(v16602)
  t777 = concat(0x0, (((~(v16623) & ~(v16627)) == 1) ? 0x1 : 0x0))
  t778 = zext<?>(v16631)
  t779 = concat(0x0, (((~(v16650) & ~(v16654)) == 1) ? 0x1 : 0x0))
  t780 = zext<?>(v16658)
  t781 = zext<?>(v16668)
  t782 = zext<?>(v16676)
  t783 = zext<?>(v16697)
  t784 = zext<?>(v16704)
  t785 = zext<?>(v16727)
  t786 = zext<?>(v16745)
  t787 = zext<?>(v16753)
  t788 = zext<?>(v16762)
  t789 = zext<?>(v16771)
  t790 = zext<?>(v16780)
  t791 = zext<?>(v16789)
  t792 = zext<?>(v16800)
  t793 = zext<?>(v16808)
  t794 = zext<?>(v16816)
  t795 = zext<?>(v16819)
  t796 = zext<?>(v16840)
  t797 = zext<?>(v16851)
  t798 = zext<?>(v16868)
  t799 = zext<?>(v16876)
  t800 = zext<?>(v16893)
  t801 = zext<?>(v16914)
  t802 = concat(0x0, (((~(v16938) & ~(v16942)) == 1) ? 0x1 : 0x0))
  t803 = concat(0x0, (((~(v16966) & ~(v16970)) == 1) ? 0x1 : 0x0))
  t804 = zext<?>(v16987)
  t805 = zext<?>(v17009)
  t806 = zext<?>(v17017)
  t807 = zext<?>(v17036)
  t808 = zext<?>(v17054)
  t809 = zext<?>(v17066)
  t810 = zext<?>(v17081)
  t811 = zext<?>(v17084)
  t812 = zext<?>(v17093)
  t813 = zext<?>(v17103)
  t814 = zext<?>(v17122)
  t815 = zext<?>(v17131)
  t816 = zext<?>(v17142)
  t817 = zext<?>(v17157)
  t818 = zext<?>(v17165)
  t819 = zext<?>(v17182)
  t820 = zext<?>(v17196)
  t821 = zext<?>(v17211)
  t822 = zext<?>(v17226)
  t823 = zext<?>(v17251)
  t824 = zext<?>(v17271)
  t825 = zext<?>(v17286)
  t826 = concat(0x0, (((~(v17303) & ~(v17307)) == 1) ? 0x1 : 0x0))
  t827 = zext<?>(v17318)
  t828 = zext<?>(v17329)
  t829 = zext<?>(v17343)
  t830 = zext<?>(v17362)
  t831 = zext<?>(v17370)
  t832 = zext<?>(v17384)
  t833 = zext<?>(v17405)
  t834 = zext<?>(v17426)
  t835 = concat(0x0, (((~(v17443) & ~(v17447)) == 1) ? 0x1 : 0x0))
  t836 = zext<?>(v17464)
  t837 = zext<?>(v17475)
  t838 = concat(0x0, (((~(v17494) & ~(v17498)) == 1) ? 0x1 : 0x0))
  t839 = zext<?>(v17511)
  t840 = zext<?>(v17514)
  t841 = concat(0x0, (((~(v17531) & ~(v17535)) == 1) ? 0x1 : 0x0))
  t842 = zext<?>(v17546)
  t843 = zext<?>(v17555)
  t844 = zext<?>(v17564)
  t845 = zext<?>(v17573)
  t846 = zext<?>(v17582)
  t847 = zext<?>(v17591)
  t848 = zext<?>(v17602)
  t849 = zext<?>(v17612)
  t850 = zext<?>(v17615)
  t851 = zext<?>(v17627)
  t852 = zext<?>(v17641)
  t853 = zext<?>(v17655)
  t854 = zext<?>(v17665)
  t855 = zext<?>(v17673)
  t856 = zext<?>(v17688)
  t857 = zext<?>(v17700)
  t858 = zext<?>(v17710)
  t859 = concat(0x0, (((~(v17727) & ~(v17731)) == 1) ? 0x1 : 0x0))
  t860 = concat(0x0, (((~(v17744) & ~(v17748)) == 1) ? 0x1 : 0x0))
  t861 = zext<?>(v17765)
  t862 = zext<?>(v17774)
  t863 = zext<?>(v17787)
  t864 = zext<?>(v17803)
  t865 = zext<?>(v17814)
  t866 = zext<?>(v17830)
  t867 = zext<?>(v17841)
  t868 = zext<?>(v17857)
  t869 = zext<?>(v17866)
  t870 = zext<?>(v17875)
  t871 = zext<?>(v17884)
  t872 = zext<?>(v17900)
  t873 = zext<?>(v17909)
  t874 = zext<?>(v17929)
  t875 = zext<?>(v17939)
  t876 = zext<?>(v17950)
  t877 = zext<?>(v17958)
  t878 = zext<?>(v17971)
  t879 = zext<?>(v17974)
  t880 = zext<?>(v17982)
  t881 = zext<?>(v17985)
  t882 = zext<?>(v17994)
  t883 = zext<?>(v17997)
  t884 = zext<?>(v18006)
  t885 = zext<?>(v18017)
  t886 = zext<?>(v18025)
  t887 = zext<?>(v18036)
  t888 = zext<?>(v18044)
  t889 = zext<?>(v18054)
  t890 = zext<?>(v18073)
  t891 = concat(0x0, (((~(v18101) & ~(v18105)) == 1) ? 0x1 : 0x0))
  t892 = zext<?>(v18109)
  t893 = concat(0x0, ((v18123 == 1) ? 0x1 : 0x0))
  t894 = zext<?>(v18129)
  t895 = zext<?>(v18137)
  t896 = concat(0x0, (((~(v18161) & ~(v18165)) == 1) ? 0x1 : 0x0))
  t897 = concat(0x0, ((v18181 == 1) ? 0x1 : 0x0))
  t898 = zext<?>(v18185)
  t899 = zext<?>(v18193)
  t900 = zext<?>(v18210)
  t901 = zext<?>(v18218)
  t902 = zext<?>(v18225)
  t903 = zext<?>(v18230)
  t904 = zext<?>(v18241)
  t905 = zext<?>(v18249)
  t906 = zext<?>(v18267)
  t907 = zext<?>(v18285)
  t908 = zext<?>(v18299)
  t909 = zext<?>(v18310)
  t910 = zext<?>(v18321)
  t911 = zext<?>(v18329)
  t912 = zext<?>(v18337)
  t913 = zext<?>(v18355)
  t914 = zext<?>(v18367)
  t915 = zext<?>(v18374)
  t916 = zext<?>(v18403)
  t917 = zext<?>(v18418)
  t918 = zext<?>(v18459)
  t919 = zext<?>(v18470)
  t920 = zext<?>(v18480)
  t921 = zext<?>(v18485)
  t922 = zext<?>(v18521)
  t923 = concat(0x0, (((~(v18538) & ~(v18542)) == 1) ? 0x1 : 0x0))
  t924 = zext<?>(v18553)
  t925 = zext<?>(v18564)
  t926 = concat(0x0, (((~(v18581) & ~(v18585)) == 1) ? 0x1 : 0x0))
  t927 = zext<?>(v18596)
  t928 = zext<?>(v18605)
  t929 = zext<?>(v18614)
  t930 = zext<?>(v18625)
  t931 = zext<?>(v18634)
  t932 = zext<?>(v18643)
  t933 = zext<?>(v18652)
  t934 = zext<?>(v18663)
  t935 = zext<?>(v18672)
  t936 = zext<?>(v18681)
  t937 = zext<?>(v18684)
  t938 = zext<?>(v18693)
  t939 = zext<?>(v18696)
  t940 = zext<?>(v18705)
  t941 = zext<?>(v18714)
  t942 = zext<?>(v18723)
  t943 = zext<?>(v18731)
  t944 = concat(0x0, (((~(v18748) & ~(v18752)) == 1) ? 0x1 : 0x0))
  t945 = zext<?>(v18756)
  t946 = zext<?>(v18765)
  t947 = zext<?>(v18774)
  t948 = zext<?>(v18783)
  t949 = zext<?>(v18792)
  t950 = zext<?>(v18801)
  t951 = zext<?>(v18810)
  t952 = zext<?>(v18819)
  t953 = zext<?>(v18828)
  t954 = concat(0x0, (((~(v18845) & ~(v18849)) == 1) ? 0x1 : 0x0))
  t955 = concat(0x0, (((~(v18864) & ~(v18868)) == 1) ? 0x1 : 0x0))
  t956 = zext<?>(v18882)
  t957 = concat(extract<63:16>(v18883), ((extract<15:0>(v18882) + extract<15:0>(v18249)) + zext<?>(v18876)))
  t958 = zext<?>(v18893)
  t959 = concat(extract<63:16>(v18894), ((extract<15:0>(v18893) + extract<15:0>(v18285)) + zext<?>(v18904)))
  t960 = zext<?>(v18918)
  t961 = concat(extract<63:16>(v18919), ((extract<15:0>(v18918) + extract<15:0>((v17329 >> 0x5))) + zext<?>(v18929)))
  t962 = zext<?>(v18943)
  t963 = concat(extract<63:16>(v18964), ((extract<15:0>(v18337) + ((extract<15:0>(v18918) + extract<15:0>((v17329 >> 0x5))) + zext<?>(v18929))) + zext<?>(v18958)))
  t964 = zext<?>(v18974)
  t965 = zext<?>(v18983)
  t966 = zext<?>(v18992)
  t967 = zext<?>(v19001)
  t968 = concat(extract<63:16>(v19002), ((extract<15:0>(v19001) + concat(v18549, v18550)) + zext<?>(v19012)))
  t969 = zext<?>(v19093)
  t970 = zext<?>(v19102)
  t971 = zext<?>(v19111)
  t972 = zext<?>(v19120)
  t973 = zext<?>(v19129)
  t974 = zext<?>(v19137)
  t975 = zext<?>(v19150)
  t976 = zext<?>(v19158)
  t977 = zext<?>(v19167)
  t978 = zext<?>(v19176)
  t979 = zext<?>(v19185)
  t980 = zext<?>(v19196)
  t981 = zext<?>(v19206)
  t982 = zext<?>(v19224)
  t983 = zext<?>(v19260)
  t984 = zext<?>(v19268)
  t985 = zext<?>(v19276)
  t986 = zext<?>(v19284)
  t987 = zext<?>(v19300)
  t988 = (v19317 << 0x1e)
  t989 = (v19269 | v19325)
  t990 = (v19332 & v19339)
  t991 = (v19356 * v19348)
  t992 = (v19397 * v19399)
  t993 = (v19428 * v19430)
  t994 = (v19480 - v19478)
  t995 = (v19490 * v19492)
  t996 = (v19498 * v19492)
  t997 = (v19492 * v19482)
  t998 = (v19478 + v19504)
  t999 = (v19516 - v19508)
  t1000 = (v19470 + v19518)
  t1001 = (v19482 - v19542)
  t1002 = (v19608 + v19606)
  t1003 = (v19618 ^ v10001)
  t1004 = (v19627 * v19620)
  t1005 = (v19629 - v19641)
  t1006 = (v19687 + v19679)
  t1007 = (v19722 - v19720)
  t1008 = (v19732 + v19724)
  t1009 = (v19754 - v19746)
  t1010 = (v19770 - v19746)
  t1011 = (v19790 + v19788)
  t1012 = (v19804 - v19746)
  t1013 = (v19832 + v19830)
  t1014 = (v19746 + v3243)
  t1015 = (v19870 + v19862)
  t1016 = (v19500 + v19899)
  t1017 = (v19915 + v19907)
  t1018 = (v19899 + v19929)
  t1019 = (v19957 + v19949)
  t1020 = (v19959 + 0xc037c)
  t1021 = (v19987 + v19979)
  t1022 = (v19494 + v3321)
  t1023 = (v20049 + v20041)
  t1024 = (v20051 + v8743)
  t1025 = extract<63:56>(v2048)
  t1026 = extract<55:48>(v2048)
  t1027 = extract<47:40>(v2048)
  t1028 = extract<39:32>(v2048)
  t1029 = extract<31:24>(v2048)
  t1030 = extract<23:16>(v2048)
  t1031 = extract<15:8>(v2048)
  t1032 = extract<63:56>(v2050)
  t1033 = extract<55:48>(v2050)
  t1034 = extract<47:40>(v2050)
  t1035 = extract<39:32>(v2050)
  t1036 = extract<31:24>(v2050)
  t1037 = extract<23:16>(v2050)
  t1038 = extract<15:8>(v2050)
  t1039 = extract<63:56>(v2054)
  t1040 = extract<55:48>(v2054)
  t1041 = extract<47:40>(v2054)
  t1042 = extract<39:32>(v2054)
  t1043 = extract<31:24>(v2054)
  t1044 = extract<23:16>(v2054)
  t1045 = extract<15:8>(v2054)
  t1046 = extract<63:56>(v2058)
  t1047 = extract<55:48>(v2058)
  t1048 = extract<47:40>(v2058)
  t1049 = extract<39:32>(v2058)
  t1050 = extract<31:24>(v2058)
  t1051 = extract<23:16>(v2058)
  t1052 = extract<15:8>(v2058)
  t1053 = extract<63:56>(v2056)
  t1054 = extract<55:48>(v2056)
  t1055 = extract<47:40>(v2056)
  t1056 = extract<39:32>(v2056)
  t1057 = extract<31:24>(v2056)
  t1058 = extract<23:16>(v2056)
  t1059 = extract<15:8>(v2056)
  t1060 = extract<63:56>(v2051)
  t1061 = extract<55:48>(v2051)
  t1062 = extract<47:40>(v2051)
  t1063 = extract<39:32>(v2051)
  t1064 = extract<31:24>(v2051)
  t1065 = extract<23:16>(v2051)
  t1066 = extract<15:8>(v2051)
  t1067 = extract<63:56>(v2053)
  t1068 = extract<55:48>(v2053)
  t1069 = extract<47:40>(v2053)
  t1070 = extract<39:32>(v2053)
  t1071 = extract<31:24>(v2053)
  t1072 = extract<23:16>(v2053)
  t1073 = extract<15:8>(v2053)
  t1074 = extract<63:56>(v2055)
  t1075 = extract<55:48>(v2055)
  t1076 = extract<47:40>(v2055)
  t1077 = extract<39:32>(v2055)
  t1078 = extract<31:24>(v2055)
  t1079 = extract<23:16>(v2055)
  t1080 = extract<15:8>(v2055)
  t1081 = extract<63:56>(v2057)
  t1082 = extract<55:48>(v2057)
  t1083 = extract<47:40>(v2057)
  t1084 = extract<39:32>(v2057)
  t1085 = extract<31:24>(v2057)
  t1086 = extract<23:16>(v2057)
  t1087 = extract<15:8>(v2057)
  t1088 = extract<63:56>(v2403)
  t1089 = extract<55:48>(v2403)
  t1090 = extract<47:40>(v2403)
  t1091 = extract<39:32>(v2403)
  t1092 = extract<31:24>(v2403)
  t1093 = extract<23:16>(v2403)
  t1094 = extract<15:8>(v2403)
  t1095 = extract<63:56>(v2059)
  t1096 = extract<55:48>(v2059)
  t1097 = extract<47:40>(v2059)
  t1098 = extract<39:32>(v2059)
  t1099 = extract<31:24>(v2059)
  t1100 = extract<23:16>(v2059)
  t1101 = extract<15:8>(v2059)
  t1102 = extract<63:56>(v2049)
  t1103 = extract<55:48>(v2049)
  t1104 = extract<47:40>(v2049)
  t1105 = extract<39:32>(v2049)
  t1106 = extract<31:24>(v2049)
  t1107 = extract<23:16>(v2049)
  t1108 = extract<15:8>(v2049)
  t1109 = extract<31:0>(v2794)
  t1110 = extract<63:56>(v2794)
  t1111 = extract<55:48>(v2794)
  t1112 = extract<47:40>(v2794)
  t1113 = extract<39:32>(v2794)
  t1114 = extract<31:24>(v2794)
  t1115 = extract<23:16>(v2794)
  t1116 = extract<15:8>(v2794)
  t1117 = (v2885 >> 0x1f)
  t1118 = extract<63:56>(v2900)
  t1119 = extract<55:48>(v2900)
  t1120 = extract<47:40>(v2900)
  t1121 = extract<39:32>(v2900)
  t1122 = extract<31:24>(v2899)
  t1123 = extract<23:16>(v2899)
  t1124 = extract<15:8>(v2899)
  t1125 = extract<63:56>(v3020)
  t1126 = extract<55:48>(v3020)
  t1127 = extract<47:40>(v3020)
  t1128 = extract<39:32>(v3020)
  t1129 = extract<31:24>(v3020)
  t1130 = extract<23:16>(v3020)
  t1131 = extract<15:8>(v3020)
  t1132 = extract<63:56>(v3106)
  t1133 = extract<55:48>(v3106)
  t1134 = extract<47:40>(v3106)
  t1135 = extract<39:32>(v3106)
  t1136 = extract<31:24>(v3106)
  t1137 = extract<23:16>(v3106)
  t1138 = extract<15:8>(v3106)
  t1139 = extract<63:56>(v3256)
  t1140 = extract<55:48>(v3256)
  t1141 = extract<47:40>(v3256)
  t1142 = extract<39:32>(v3256)
  t1143 = extract<31:24>(v3256)
  t1144 = extract<23:16>(v3256)
  t1145 = extract<15:8>(v3256)
  t1146 = extract<63:56>(v3269)
  t1147 = extract<55:48>(v3269)
  t1148 = extract<47:40>(v3269)
  t1149 = extract<39:32>(v3269)
  t1150 = extract<31:24>(v3269)
  t1151 = extract<23:16>(v3269)
  t1152 = extract<15:8>(v3269)
  t1153 = extract<63:56>(v3295)
  t1154 = extract<55:48>(v3295)
  t1155 = extract<47:40>(v3295)
  t1156 = extract<39:32>(v3295)
  t1157 = extract<31:24>(v3295)
  t1158 = extract<23:16>(v3295)
  t1159 = extract<15:8>(v3295)
  t1160 = extract<63:56>(v3308)
  t1161 = extract<55:48>(v3308)
  t1162 = extract<47:40>(v3308)
  t1163 = extract<39:32>(v3308)
  t1164 = extract<31:24>(v3308)
  t1165 = extract<23:16>(v3308)
  t1166 = extract<15:8>(v3308)
  t1167 = extract<63:56>(v3334)
  t1168 = extract<55:48>(v3334)
  t1169 = extract<47:40>(v3334)
  t1170 = extract<39:32>(v3334)
  t1171 = extract<31:24>(v3334)
  t1172 = extract<23:16>(v3334)
  t1173 = extract<15:8>(v3334)
  t1174 = extract<63:56>(v3360)
  t1175 = extract<55:48>(v3360)
  t1176 = extract<47:40>(v3360)
  t1177 = extract<39:32>(v3360)
  t1178 = extract<31:24>(v3360)
  t1179 = extract<23:16>(v3360)
  t1180 = extract<15:8>(v3360)
  t1181 = extract<63:56>(v3373)
  t1182 = extract<55:48>(v3373)
  t1183 = extract<47:40>(v3373)
  t1184 = extract<39:32>(v3373)
  t1185 = extract<31:24>(v3373)
  t1186 = extract<23:16>(v3373)
  t1187 = extract<15:8>(v3373)
  t1188 = extract<63:56>(v3386)
  t1189 = extract<55:48>(v3386)
  t1190 = extract<47:40>(v3386)
  t1191 = extract<39:32>(v3386)
  t1192 = extract<31:24>(v3386)
  t1193 = extract<23:16>(v3386)
  t1194 = extract<15:8>(v3386)
  t1195 = extract<63:56>(v3526)
  t1196 = extract<55:48>(v3526)
  t1197 = extract<47:40>(v3526)
  t1198 = extract<39:32>(v3526)
  t1199 = extract<31:24>(v3526)
  t1200 = extract<23:16>(v3526)
  t1201 = extract<15:8>(v3526)
  t1202 = extract<63:56>(v3682)
  t1203 = extract<55:48>(v3682)
  t1204 = extract<47:40>(v3682)
  t1205 = extract<39:32>(v3682)
  t1206 = extract<31:24>(v3682)
  t1207 = extract<23:16>(v3682)
  t1208 = extract<15:8>(v3682)
  t1209 = (0x425c2027 >> (zext<32>((0xd8 & extract<7:0>(v3682))) & 0x1f))
  t1210 = extract<31:0>((v6850 + v6850))
  t1211 = ((extract<7:0>(v6806) & 0x1f) - ((extract<7:0>(v6806) - extract<7:0>((v6850 + v6850))) & 0x1f))
  t1212 = extract<63:56>(v6807)
  t1213 = extract<55:48>(v6807)
  t1214 = extract<47:40>(v6807)
  t1215 = extract<39:32>(v6807)
  t1216 = extract<31:24>(v6806)
  t1217 = extract<23:16>(v6806)
  t1218 = extract<15:8>(v6806)
  t1219 = extract<63:56>(v7213)
  t1220 = extract<55:48>(v7213)
  t1221 = extract<47:40>(v7213)
  t1222 = extract<39:32>(v7213)
  t1223 = extract<31:24>(v7213)
  t1224 = extract<23:16>(v7213)
  t1225 = extract<15:8>(v7213)
  t1226 = (v7308 - v7315)
  t1227 = (extract<31:0>(v7327) & extract<31:0>(v7255))
  t1228 = extract<63:56>(v7330)
  t1229 = extract<55:48>(v7330)
  t1230 = extract<47:40>(v7330)
  t1231 = extract<39:32>(v7330)
  t1232 = extract<31:24>(v7329)
  t1233 = extract<23:16>(v7329)
  t1234 = extract<15:8>(v7329)
  t1235 = (v8130 - v8137)
  t1236 = extract<63:56>(v8231)
  t1237 = extract<55:48>(v8231)
  t1238 = extract<47:40>(v8231)
  t1239 = extract<39:32>(v8231)
  t1240 = extract<31:24>(v8231)
  t1241 = extract<23:16>(v8231)
  t1242 = extract<15:8>(v8231)
  t1243 = extract<63:56>(v8624)
  t1244 = extract<55:48>(v8624)
  t1245 = extract<47:40>(v8624)
  t1246 = extract<39:32>(v8624)
  t1247 = extract<31:24>(v8624)
  t1248 = extract<23:16>(v8624)
  t1249 = extract<15:8>(v8624)
  t1250 = extract<63:56>(v8743)
  t1251 = extract<55:48>(v8743)
  t1252 = extract<47:40>(v8743)
  t1253 = extract<39:32>(v8743)
  t1254 = extract<31:24>(v8743)
  t1255 = extract<23:16>(v8743)
  t1256 = extract<15:8>(v8743)
  t1257 = extract<31:0>(v8277)
  t1258 = (v8797 & 0x7ffffff)
  t1259 = (v8808 & 0x1bd213e)
  t1260 = (v8811 + v8811)
  t1261 = extract<31:0>((0x5bd213e + v8277))
  t1262 = (v8828 & 0x7ffffff)
  t1263 = -(v8819)
  t1264 = (v8839 + extract<31:0>(v8277))
  t1265 = (v8848 + 0x5bd213e)
  t1266 = (v8857 & 0x7ffffff)
  t1267 = extract<31:0>(v8876)
  t1268 = (v8883 & 0x7ffffff)
  t1269 = (extract<31:0>(v8896) & 0x101a7a3)
  t1270 = (v8866 - v8831)
  t1271 = (v8831 - v8800)
  t1272 = ((extract<31:0>(v8876) + 0x80d3d1) + zext<?>(v8930))
  t1273 = (v8936 - v8903)
  t1274 = (v8947 - extract<31:0>(v8926))
  t1275 = (v8956 & 0x7ffffff)
  t1276 = (v8936 & 0x7ffffff)
  t1277 = (extract<31:0>(v9006) & 0xee)
  t1278 = (v8981 - v8989)
  t1279 = (v8903 + extract<31:0>(v8926))
  t1280 = (extract<31:0>(v9054) & extract<31:0>(v8926))
  t1281 = (v9056 | extract<31:0>(v9036))
  t1282 = (v9064 | v9013)
  t1283 = (v8989 - v8886)
  t1284 = (extract<31:0>(v9088) - v9072)
  t1285 = (v9096 + 0x77)
  t1286 = extract<63:56>(v9323)
  t1287 = extract<55:48>(v9323)
  t1288 = extract<47:40>(v9323)
  t1289 = extract<39:32>(v9323)
  t1290 = extract<31:24>(v9323)
  t1291 = extract<23:16>(v9323)
  t1292 = extract<15:8>(v9323)
  t1293 = extract<63:56>(v9419)
  t1294 = extract<55:48>(v9419)
  t1295 = extract<47:40>(v9419)
  t1296 = extract<39:32>(v9419)
  t1297 = extract<31:24>(v9419)
  t1298 = extract<23:16>(v9419)
  t1299 = extract<15:8>(v9419)
  t1300 = (0x32cc3d17 + extract<31:0>(v9447))
  t1301 = (v9449 + 0x99b423b1)
  t1302 = extract<31:0>(v9595)
  t1303 = (v9599 ^ extract<31:0>(v9544))
  t1304 = (v9602 ^ 0x643272b8)
  t1305 = (v9614 + extract<31:0>(v9447))
  t1306 = (v9622 + 0x7e47fedf)
  t1307 = extract<63:56>(v9658)
  t1308 = extract<55:48>(v9658)
  t1309 = extract<47:40>(v9658)
  t1310 = extract<39:32>(v9658)
  t1311 = extract<31:24>(v9658)
  t1312 = extract<23:16>(v9658)
  t1313 = extract<15:8>(v9658)
  t1314 = extract<63:56>(v9722)
  t1315 = extract<55:48>(v9722)
  t1316 = extract<47:40>(v9722)
  t1317 = extract<39:32>(v9722)
  t1318 = extract<31:24>(v9722)
  t1319 = extract<23:16>(v9722)
  t1320 = extract<15:8>(v9722)
  t1321 = extract<31:0>(v10001)
  t1322 = extract<63:56>(v10001)
  t1323 = extract<55:48>(v10001)
  t1324 = extract<47:40>(v10001)
  t1325 = extract<39:32>(v10001)
  t1326 = extract<31:24>(v10001)
  t1327 = extract<23:16>(v10001)
  t1328 = extract<15:8>(v10001)
  t1329 = extract<31:0>(v10085)
  t1330 = extract<31:0>((v10096 + v10056))
  t1331 = (((extract<7:0>(v10001) ^ 0x15) + 0x7) + 0x89)
  t1332 = (v9602 ^ 0x269489b5)
  t1333 = extract<63:56>(v10162)
  t1334 = extract<55:48>(v10162)
  t1335 = extract<47:40>(v10162)
  t1336 = extract<39:32>(v10162)
  t1337 = extract<31:24>(v10161)
  t1338 = extract<23:16>(v10161)
  t1339 = extract<15:8>(v10161)
  t1340 = extract<63:56>(v10019)
  t1341 = extract<55:48>(v10019)
  t1342 = extract<47:40>(v10019)
  t1343 = extract<39:32>(v10019)
  t1344 = extract<31:24>(v10019)
  t1345 = extract<23:16>(v10019)
  t1346 = extract<15:8>(v10019)
  t1347 = extract<31:0>(v10019)
  t1348 = (v10191 & 0x3fff8000)
  t1349 = extract<31:24>(v10196)
  t1350 = extract<23:16>(v10196)
  t1351 = extract<15:8>(v10196)
  t1352 = (v10211 & 0x7fff)
  t1353 = extract<31:24>(v10216)
  t1354 = extract<23:16>(v10216)
  t1355 = extract<15:8>(v10216)
  t1356 = (v9602 ^ 0x3547ff9d)
  t1357 = extract<63:56>(v10232)
  t1358 = extract<55:48>(v10232)
  t1359 = extract<47:40>(v10232)
  t1360 = extract<39:32>(v10232)
  t1361 = extract<31:24>(v10231)
  t1362 = extract<23:16>(v10231)
  t1363 = extract<15:8>(v10231)
  t1364 = extract<63:56>(v10038)
  t1365 = extract<55:48>(v10038)
  t1366 = extract<47:40>(v10038)
  t1367 = extract<39:32>(v10038)
  t1368 = extract<31:24>(v10038)
  t1369 = extract<23:16>(v10038)
  t1370 = extract<15:8>(v10038)
  t1371 = extract<31:0>(v10038)
  t1372 = (v10261 & 0x3fff8000)
  t1373 = extract<31:24>(v10264)
  t1374 = extract<23:16>(v10264)
  t1375 = extract<15:8>(v10264)
  t1376 = (v10279 & 0x7fff)
  t1377 = (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) & 0x1f)
  t1378 = extract<31:0>(v10326)
  t1379 = ((extract<7:0>((v10096 + v10056)) & 0x1f) - (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) & 0x1f))
  t1380 = ((extract<7:0>((v10096 + v10056)) & 0x1f) - ((extract<7:0>((v10096 + v10056)) - (((extract<7:0>(v10001) ^ 0xf6) + 0x9c) | ((extract<7:0>(v10001) ^ 0x34) + 0x7a))) & 0x1f))
  t1381 = extract<31:24>(v10282)
  t1382 = extract<23:16>(v10282)
  t1383 = extract<15:8>(v10282)
  t1384 = (v10264 >> 0xf)
  t1385 = extract<31:24>(v10852)
  t1386 = extract<23:16>(v10852)
  t1387 = extract<15:8>(v10852)
  t1388 = extract<31:0>((0xffffffffec0ec311 + v10933))
  t1389 = (v10231 + 0xec0ec311)
  t1390 = (v10940 & 0x7ff)
  t1391 = (v10935 >> 0xb)
  t1392 = -(extract<15:0>(v10951))
  t1393 = extract<63:56>(v10952)
  t1394 = extract<55:48>(v10952)
  t1395 = extract<47:40>(v10952)
  t1396 = extract<39:32>(v10952)
  t1397 = extract<31:24>(v10951)
  t1398 = extract<23:16>(v10951)
  t1399 = extract<15:8>(v10951)
  t1400 = (v10986 + extract<31:0>(v11036))
  t1401 = extract<63:56>(v11047)
  t1402 = extract<55:48>(v11047)
  t1403 = extract<47:40>(v11047)
  t1404 = extract<39:32>(v11047)
  t1405 = extract<31:24>(v11038)
  t1406 = extract<23:16>(v11038)
  t1407 = extract<15:8>(v11038)
  t1408 = (v11038 & 0x7ff)
  t1409 = extract<63:56>(v11069)
  t1410 = extract<55:48>(v11069)
  t1411 = extract<47:40>(v11069)
  t1412 = extract<39:32>(v11069)
  t1413 = extract<31:24>(v11068)
  t1414 = extract<23:16>(v11068)
  t1415 = extract<15:8>(v11068)
  t1416 = (v11038 << 0xb)
  t1417 = (v11089 | v10951)
  t1418 = (v10935 >> 0x16)
  t1419 = extract<31:24>(v11105)
  t1420 = extract<23:16>(v11105)
  t1421 = extract<15:8>(v11105)
  t1422 = -(extract<15:0>(v11068))
  t1423 = (extract<31:0>(v11151) & extract<31:0>(v11036))
  t1424 = (v11153 | extract<31:0>(v11135))
  t1425 = (v11105 + v11161)
  t1426 = extract<63:56>(v11341)
  t1427 = extract<55:48>(v11341)
  t1428 = extract<47:40>(v11341)
  t1429 = extract<39:32>(v11341)
  t1430 = extract<31:24>(v11340)
  t1431 = extract<23:16>(v11340)
  t1432 = extract<15:8>(v11340)
  t1433 = (v11340 << 0x16)
  t1434 = (v11097 & 0x3fffff)
  t1435 = (v11372 | v11362)
  t1436 = (v11380 >> (zext<32>(((extract<7:0>(v10961) ^ 0x63) + 0x15)) & 0x1f))
  t1437 = extract<63:56>(v11391)
  t1438 = extract<55:48>(v11391)
  t1439 = extract<47:40>(v11391)
  t1440 = extract<39:32>(v11391)
  t1441 = extract<31:24>(v11390)
  t1442 = extract<23:16>(v11390)
  t1443 = extract<15:8>(v11390)
  t1444 = extract<31:0>((v11391 + v10941))
  t1445 = (v10940 & v11390)
  t1446 = (v11412 + v11412)
  t1447 = extract<31:24>((v11391 + v10941))
  t1448 = extract<23:16>((v11391 + v10941))
  t1449 = extract<15:8>((v11391 + v10941))
  t1450 = (v11409 - v11420)
  t1451 = extract<31:0>(v11445)
  t1452 = (0x1 << (zext<32>(((extract<7:0>(v11445) ^ 0xd9) + 0xc1)) & 0x1f))
  t1453 = (v11467 & 0x1f)
  t1454 = extract<31:24>(v11479)
  t1455 = extract<23:16>(v11479)
  t1456 = extract<15:8>(v11479)
  t1457 = (v11436 & 0x1f)
  t1458 = (v11496 * v11479)
  t1459 = (v11436 >> 0x5)
  t1460 = (v11515 & 0x1f)
  t1461 = (v11523 * v11479)
  t1462 = extract<31:24>(v11533)
  t1463 = extract<23:16>(v11533)
  t1464 = extract<15:8>(v11533)
  t1465 = extract<7:0>(v11533)
  t1466 = (v11533 << 0x5)
  t1467 = (v11467 >> 0x5)
  t1468 = (v11557 & 0x1f)
  t1469 = (v11496 * v11565)
  t1470 = extract<31:24>(v11565)
  t1471 = extract<23:16>(v11565)
  t1472 = extract<15:8>(v11565)
  t1473 = (v11575 << 0x5)
  t1474 = (v11591 + v11508)
  t1475 = (v11599 + v11547)
  t1476 = (v11610 & v11436)
  t1477 = (v11621 + v11621)
  t1478 = (v11436 - v11629)
  t1479 = extract<63:56>(v11641)
  t1480 = extract<55:48>(v11641)
  t1481 = extract<47:40>(v11641)
  t1482 = extract<39:32>(v11641)
  t1483 = extract<31:24>(v11640)
  t1484 = extract<23:16>(v11640)
  t1485 = extract<15:8>(v11640)
  t1486 = extract<31:24>(v11467)
  t1487 = extract<23:16>(v11467)
  t1488 = extract<15:8>(v11467)
  t1489 = (v11467 >> 0xa)
  t1490 = (v11669 & 0x1f)
  t1491 = extract<31:24>(v11496)
  t1492 = extract<23:16>(v11496)
  t1493 = extract<15:8>(v11496)
  t1494 = (v11496 * v11677)
  t1495 = extract<63:56>(v11695)
  t1496 = extract<55:48>(v11695)
  t1497 = extract<47:40>(v11695)
  t1498 = extract<39:32>(v11695)
  t1499 = extract<31:24>(v11694)
  t1500 = extract<23:16>(v11694)
  t1501 = extract<15:8>(v11694)
  t1502 = extract<31:24>(v11677)
  t1503 = extract<23:16>(v11677)
  t1504 = extract<15:8>(v11677)
  t1505 = extract<31:24>(v11523)
  t1506 = extract<23:16>(v11523)
  t1507 = extract<15:8>(v11523)
  t1508 = (v11523 * v11565)
  t1509 = extract<63:56>(v11729)
  t1510 = extract<55:48>(v11729)
  t1511 = extract<47:40>(v11729)
  t1512 = extract<39:32>(v11729)
  t1513 = extract<31:24>(v11728)
  t1514 = extract<23:16>(v11728)
  t1515 = extract<15:8>(v11728)
  t1516 = (v11467 >> 0xf)
  t1517 = (v11746 & 0x1f)
  t1518 = extract<31:24>(v11754)
  t1519 = extract<23:16>(v11754)
  t1520 = extract<15:8>(v11754)
  t1521 = extract<7:0>(v11754)
  t1522 = (v11496 * v11754)
  t1523 = extract<31:24>(v11771)
  t1524 = extract<23:16>(v11771)
  t1525 = extract<15:8>(v11771)
  t1526 = (v11771 << 0x5)
  t1527 = extract<31:0>((v11729 + v11695))
  t1528 = (v11791 + v11783)
  t1529 = (v11523 * v11677)
  t1530 = extract<63:56>(v11806)
  t1531 = extract<55:48>(v11806)
  t1532 = extract<47:40>(v11806)
  t1533 = extract<39:32>(v11806)
  t1534 = extract<31:24>(v11805)
  t1535 = extract<23:16>(v11805)
  t1536 = extract<15:8>(v11805)
  t1537 = (v11805 << 0x5)
  t1538 = extract<63:56>(v11824)
  t1539 = extract<55:48>(v11824)
  t1540 = extract<47:40>(v11824)
  t1541 = extract<39:32>(v11824)
  t1542 = extract<31:24>(v11823)
  t1543 = extract<23:16>(v11823)
  t1544 = extract<15:8>(v11823)
  t1545 = (v11575 >> 0x5)
  t1546 = extract<63:56>(v11843)
  t1547 = extract<55:48>(v11843)
  t1548 = extract<47:40>(v11843)
  t1549 = extract<39:32>(v11843)
  t1550 = extract<31:24>(v11842)
  t1551 = extract<23:16>(v11842)
  t1552 = extract<15:8>(v11842)
  t1553 = (v11794 + v11823)
  t1554 = (v11861 + v11842)
  t1555 = (v11390 & 0x7ff)
  t1556 = (v11409 & 0x7ff)
  t1557 = (v11436 & 0x7ff)
  t1558 = (v11599 & 0x3ff)
  t1559 = (v11610 & 0x3ff)
  t1560 = (v11533 >> 0x5)
  t1561 = extract<31:24>(v11935)
  t1562 = extract<23:16>(v11935)
  t1563 = extract<15:8>(v11935)
  t1564 = extract<7:0>(v11935)
  t1565 = (v11870 + v11935)
  t1566 = (extract<15:0>(v11508) - extract<15:0>(v11917))
  t1567 = extract<31:0>(v11974)
  t1568 = (v11950 + extract<31:0>(v11974))
  t1569 = (extract<15:0>(v11917) - extract<15:0>(v11925))
  t1570 = extract<31:0>(v12009)
  t1571 = (v10951 >> 0xa)
  t1572 = extract<31:0>((v12024 + (v12031 * 0x2)))
  t1573 = (v11390 >> 0xa)
  t1574 = (v12038 & v12033)
  t1575 = extract<31:24>(v12046)
  t1576 = extract<23:16>(v12046)
  t1577 = extract<15:8>(v12046)
  t1578 = extract<7:0>(v12046)
  t1579 = (v11983 + v12011)
  t1580 = (v11905 >> 0xa)
  t1581 = (v11390 >> 0xb)
  t1582 = (v12082 & 0x7ff)
  t1583 = extract<31:24>(v12092)
  t1584 = extract<23:16>(v12092)
  t1585 = extract<15:8>(v12092)
  t1586 = (v12082 + v11038)
  t1587 = (extract<15:0>(v11885) - extract<15:0>(v11895))
  t1588 = (((~(v12125) & ~(v12129)) == 1) ? 0x1 : 0x0)
  t1589 = extract<31:0>(v12131)
  t1590 = (extract<15:0>(v11905) - extract<15:0>(v11895))
  t1591 = (((~(v12149) & ~(v12153)) == 1) ? 0x1 : 0x0)
  t1592 = extract<31:0>(v12155)
  t1593 = (v12107 + extract<31:0>(v12131))
  t1594 = (v12164 - v12046)
  t1595 = (v12175 - extract<31:0>(v12155))
  t1596 = extract<31:0>((v12073 + (v12185 * 0x2)))
  t1597 = extract<31:24>((v12073 + (v12185 * 0x2)))
  t1598 = extract<23:16>((v12073 + (v12185 * 0x2)))
  t1599 = extract<15:8>((v12073 + (v12185 * 0x2)))
  t1600 = (v12193 & 0x1f)
  t1601 = extract<31:24>(v12205)
  t1602 = extract<23:16>(v12205)
  t1603 = extract<15:8>(v12205)
  t1604 = (v12205 * v11479)
  t1605 = extract<31:24>(v12224)
  t1606 = extract<23:16>(v12224)
  t1607 = extract<15:8>(v12224)
  t1608 = (v12205 * v11565)
  t1609 = extract<63:56>(v12239)
  t1610 = extract<55:48>(v12239)
  t1611 = extract<47:40>(v12239)
  t1612 = extract<39:32>(v12239)
  t1613 = extract<31:24>(v12238)
  t1614 = extract<23:16>(v12238)
  t1615 = extract<15:8>(v12238)
  t1616 = (v12238 << 0x5)
  t1617 = (v12256 + v12224)
  t1618 = extract<63:56>(v12265)
  t1619 = extract<55:48>(v12265)
  t1620 = extract<47:40>(v12265)
  t1621 = extract<39:32>(v12265)
  t1622 = extract<31:24>(v12264)
  t1623 = extract<23:16>(v12264)
  t1624 = extract<15:8>(v12264)
  t1625 = (v12061 + v12264)
  t1626 = (v12184 >> 0x4)
  t1627 = (v12295 & 0x1f)
  t1628 = extract<31:24>(v12303)
  t1629 = extract<23:16>(v12303)
  t1630 = extract<15:8>(v12303)
  t1631 = extract<7:0>(v12303)
  t1632 = (v12303 * v11479)
  t1633 = (v12318 << 0x5)
  t1634 = extract<63:56>(v12328)
  t1635 = extract<55:48>(v12328)
  t1636 = extract<47:40>(v12328)
  t1637 = extract<39:32>(v12328)
  t1638 = extract<31:24>(v12327)
  t1639 = extract<23:16>(v12327)
  t1640 = extract<15:8>(v12327)
  t1641 = (v12284 + v12327)
  t1642 = (v12346 << 0xa)
  t1643 = (v12357 | v11925)
  t1644 = (v11640 + v12365)
  t1645 = extract<63:56>(v12376)
  t1646 = extract<55:48>(v12376)
  t1647 = extract<47:40>(v12376)
  t1648 = extract<39:32>(v12376)
  t1649 = extract<31:24>(v12375)
  t1650 = extract<23:16>(v12375)
  t1651 = extract<15:8>(v12375)
  t1652 = (v12365 + v11436)
  t1653 = (v12164 & 0x7ff)
  t1654 = extract<31:24>(v12406)
  t1655 = extract<23:16>(v12406)
  t1656 = extract<15:8>(v12406)
  t1657 = extract<7:0>(v12406)
  t1658 = (v12184 & 0x7ff)
  t1659 = extract<63:56>(v12424)
  t1660 = extract<55:48>(v12424)
  t1661 = extract<47:40>(v12424)
  t1662 = extract<39:32>(v12424)
  t1663 = extract<31:24>(v12423)
  t1664 = extract<23:16>(v12423)
  t1665 = extract<15:8>(v12423)
  t1666 = (v12346 & 0x3ff)
  t1667 = extract<31:24>(v12444)
  t1668 = extract<23:16>(v12444)
  t1669 = extract<15:8>(v12444)
  t1670 = extract<7:0>(v12444)
  t1671 = (v12375 & 0x7ff)
  t1672 = extract<63:56>(v12460)
  t1673 = extract<55:48>(v12460)
  t1674 = extract<47:40>(v12460)
  t1675 = extract<39:32>(v12460)
  t1676 = extract<31:24>(v12459)
  t1677 = extract<23:16>(v12459)
  t1678 = extract<15:8>(v12459)
  t1679 = extract<31:0>(v12478)
  t1680 = (v12395 & 0x7ff)
  t1681 = (extract<15:0>(v11905) - extract<15:0>(v12502))
  t1682 = extract<31:0>(v12525)
  t1683 = (v12184 + extract<31:0>(v12525))
  t1684 = extract<63:56>(v12535)
  t1685 = extract<55:48>(v12535)
  t1686 = extract<47:40>(v12535)
  t1687 = extract<39:32>(v12535)
  t1688 = extract<31:24>(v12534)
  t1689 = extract<23:16>(v12534)
  t1690 = extract<15:8>(v12534)
  t1691 = (extract<15:0>(v12459) - extract<15:0>(v12502))
  t1692 = (((~(v12563) & ~(v12567)) == 1) ? 0x1 : 0x0)
  t1693 = extract<31:0>(v12569)
  t1694 = (v11467 >> 0x14)
  t1695 = (v12582 & 0x1f)
  t1696 = (v11496 * v12590)
  t1697 = extract<63:56>(v12603)
  t1698 = extract<55:48>(v12603)
  t1699 = extract<47:40>(v12603)
  t1700 = extract<39:32>(v12603)
  t1701 = extract<31:24>(v12602)
  t1702 = extract<23:16>(v12602)
  t1703 = extract<15:8>(v12602)
  t1704 = extract<31:24>(v12590)
  t1705 = extract<23:16>(v12590)
  t1706 = extract<15:8>(v12590)
  t1707 = extract<7:0>(v12590)
  t1708 = (v11523 * v11754)
  t1709 = extract<63:56>(v12636)
  t1710 = extract<55:48>(v12636)
  t1711 = extract<47:40>(v12636)
  t1712 = extract<39:32>(v12636)
  t1713 = extract<31:24>(v12635)
  t1714 = extract<23:16>(v12635)
  t1715 = extract<15:8>(v12635)
  t1716 = (v11523 * v12590)
  t1717 = extract<31:24>(v12653)
  t1718 = extract<23:16>(v12653)
  t1719 = extract<15:8>(v12653)
  t1720 = extract<7:0>(v12653)
  t1721 = (v12653 << 0x5)
  t1722 = extract<31:24>(v12667)
  t1723 = extract<23:16>(v12667)
  t1724 = extract<15:8>(v12667)
  t1725 = extract<31:0>((v12636 + v12607))
  t1726 = (v12682 + v12667)
  t1727 = (v11467 >> 0x19)
  t1728 = (v12696 & 0x1f)
  t1729 = extract<31:24>(v12704)
  t1730 = extract<23:16>(v12704)
  t1731 = extract<15:8>(v12704)
  t1732 = extract<7:0>(v12704)
  t1733 = (v11496 * v12704)
  t1734 = extract<31:24>(v12721)
  t1735 = extract<23:16>(v12721)
  t1736 = extract<15:8>(v12721)
  t1737 = extract<7:0>(v12721)
  t1738 = (v12721 << 0x5)
  t1739 = extract<63:56>(v12734)
  t1740 = extract<55:48>(v12734)
  t1741 = extract<47:40>(v12734)
  t1742 = extract<39:32>(v12734)
  t1743 = extract<31:24>(v12733)
  t1744 = extract<23:16>(v12733)
  t1745 = extract<15:8>(v12733)
  t1746 = (v11805 >> 0x5)
  t1747 = extract<63:56>(v12755)
  t1748 = extract<55:48>(v12755)
  t1749 = extract<47:40>(v12755)
  t1750 = extract<39:32>(v12755)
  t1751 = extract<31:24>(v12754)
  t1752 = extract<23:16>(v12754)
  t1753 = extract<15:8>(v12754)
  t1754 = (v12754 + v12733)
  t1755 = (v12685 + v12773)
  t1756 = (v12444 >> 0x1)
  t1757 = extract<31:24>(v12791)
  t1758 = extract<23:16>(v12791)
  t1759 = extract<15:8>(v12791)
  t1760 = extract<7:0>(v12791)
  t1761 = (v11771 >> 0x5)
  t1762 = extract<31:24>(v12808)
  t1763 = extract<23:16>(v12808)
  t1764 = extract<15:8>(v12808)
  t1765 = (v12782 + v12808)
  t1766 = (v11783 + v11694)
  t1767 = (v12834 & 0x3ff)
  t1768 = (extract<15:0>(v11694) - extract<15:0>(v12847))
  t1769 = (((~(v12864) & ~(v12868)) == 1) ? 0x1 : 0x0)
  t1770 = extract<31:0>(v12870)
  t1771 = (v12834 + v11823)
  t1772 = (v12823 + extract<31:0>(v12870))
  t1773 = (v12879 & 0x3ff)
  t1774 = extract<31:24>(v12897)
  t1775 = extract<23:16>(v12897)
  t1776 = extract<15:8>(v12897)
  t1777 = extract<7:0>(v12897)
  t1778 = (v12205 * v11677)
  t1779 = extract<63:56>(v12919)
  t1780 = extract<55:48>(v12919)
  t1781 = extract<47:40>(v12919)
  t1782 = extract<39:32>(v12919)
  t1783 = extract<31:24>(v12918)
  t1784 = extract<23:16>(v12918)
  t1785 = extract<15:8>(v12918)
  t1786 = (extract<15:0>(v12847) - extract<15:0>(v12897))
  t1787 = extract<31:0>(v12949)
  t1788 = (v12303 * v11565)
  t1789 = extract<63:56>(v12963)
  t1790 = extract<55:48>(v12963)
  t1791 = extract<47:40>(v12963)
  t1792 = extract<39:32>(v12963)
  t1793 = extract<31:24>(v12962)
  t1794 = extract<23:16>(v12962)
  t1795 = extract<15:8>(v12962)
  t1796 = (v12303 * v11677)
  t1797 = extract<31:24>(v12978)
  t1798 = extract<23:16>(v12978)
  t1799 = extract<15:8>(v12978)
  t1800 = extract<7:0>(v12978)
  t1801 = (v12978 << 0x5)
  t1802 = (v12238 >> 0x5)
  t1803 = extract<63:56>(v13001)
  t1804 = extract<55:48>(v13001)
  t1805 = extract<47:40>(v13001)
  t1806 = extract<39:32>(v13001)
  t1807 = extract<31:24>(v13000)
  t1808 = extract<23:16>(v13000)
  t1809 = extract<15:8>(v13000)
  t1810 = (v12205 * v11754)
  t1811 = (v13019 << 0x5)
  t1812 = extract<63:56>(v13027)
  t1813 = extract<55:48>(v13027)
  t1814 = extract<47:40>(v13027)
  t1815 = extract<39:32>(v13027)
  t1816 = extract<31:24>(v13026)
  t1817 = extract<23:16>(v13026)
  t1818 = extract<15:8>(v13026)
  t1819 = (v12318 >> 0x5)
  t1820 = extract<63:56>(v13046)
  t1821 = extract<55:48>(v13046)
  t1822 = extract<47:40>(v13046)
  t1823 = extract<39:32>(v13046)
  t1824 = extract<31:24>(v13045)
  t1825 = extract<23:16>(v13045)
  t1826 = extract<15:8>(v13045)
  t1827 = (v12264 & 0x3ff)
  t1828 = (extract<15:0>(v12224) - extract<15:0>(v13070))
  t1829 = extract<31:0>(v13093)
  t1830 = extract<31:0>((v13102 + v13064))
  t1831 = (v13104 & 0x3ff)
  t1832 = (extract<15:0>(v13070) - extract<15:0>(v13107))
  t1833 = extract<31:0>(v13130)
  t1834 = (v11068 >> 0xa)
  t1835 = extract<31:0>((v13142 + (v13149 * 0x2)))
  t1836 = (v11390 >> 0x15)
  t1837 = (v13158 & v13151)
  t1838 = extract<63:56>(v13167)
  t1839 = extract<55:48>(v13167)
  t1840 = extract<47:40>(v13167)
  t1841 = extract<39:32>(v13167)
  t1842 = extract<31:24>(v13166)
  t1843 = extract<23:16>(v13166)
  t1844 = extract<15:8>(v13166)
  t1845 = (v12423 >> 0x9)
  t1846 = (v11390 >> 0x16)
  t1847 = (extract<15:0>(v12092) - extract<15:0>(v12406))
  t1848 = (v11038 + v13226)
  t1849 = (v13229 & 0x7ff)
  t1850 = (extract<31:0>(v13252) & v13226)
  t1851 = (v13254 | extract<31:0>(v13222))
  t1852 = (extract<15:0>(v12423) - extract<15:0>(v12406))
  t1853 = (v12046 + v13289)
  t1854 = -(v13292)
  t1855 = (v13301 & 0x7ff)
  t1856 = (extract<31:0>(v13326) & v13289)
  t1857 = (v13328 | extract<31:0>(v13285))
  t1858 = (v13336 + v13166)
  t1859 = (v13197 + v11340)
  t1860 = (v13353 + v13262)
  t1861 = (v13362 - v13344)
  t1862 = extract<63:56>(v13372)
  t1863 = extract<55:48>(v13372)
  t1864 = extract<47:40>(v13372)
  t1865 = extract<39:32>(v13372)
  t1866 = extract<31:24>(v13371)
  t1867 = extract<23:16>(v13371)
  t1868 = extract<15:8>(v13371)
  t1869 = (v11842 + v11728)
  t1870 = (v13393 + v11935)
  t1871 = (v13402 + extract<31:0>(v11974))
  t1872 = (v13411 + extract<31:0>(v12009))
  t1873 = (v13420 + v12264)
  t1874 = (v13429 + v12327)
  t1875 = extract<31:0>((v13190 + (v13372 * 0x4)))
  t1876 = (v13449 & 0x1f)
  t1877 = extract<31:24>(v13452)
  t1878 = extract<23:16>(v13452)
  t1879 = extract<15:8>(v13452)
  t1880 = (v13452 * v11479)
  t1881 = extract<63:56>(v13472)
  t1882 = extract<55:48>(v13472)
  t1883 = extract<47:40>(v13472)
  t1884 = extract<39:32>(v13472)
  t1885 = extract<31:24>(v13471)
  t1886 = extract<23:16>(v13471)
  t1887 = extract<15:8>(v13471)
  t1888 = (v13438 & 0x3ff)
  t1889 = (v13452 * v11565)
  t1890 = extract<31:24>(v13499)
  t1891 = extract<23:16>(v13499)
  t1892 = extract<15:8>(v13499)
  t1893 = (v13499 << 0x5)
  t1894 = extract<63:56>(v13512)
  t1895 = extract<55:48>(v13512)
  t1896 = extract<47:40>(v13512)
  t1897 = extract<39:32>(v13512)
  t1898 = extract<31:24>(v13511)
  t1899 = extract<23:16>(v13511)
  t1900 = extract<15:8>(v13511)
  t1901 = (extract<15:0>(v13107) - extract<15:0>(v13489))
  t1902 = extract<31:0>(v13547)
  t1903 = (((~(v13541) & ~(v13545)) == 1) ? 0x1 : 0x0)
  t1904 = (v13371 >> 0x3)
  t1905 = (v13561 & 0x1f)
  t1906 = extract<31:24>(v13569)
  t1907 = extract<23:16>(v13569)
  t1908 = extract<15:8>(v13569)
  t1909 = extract<7:0>(v13569)
  t1910 = (v13569 * v11479)
  t1911 = (v13584 << 0x5)
  t1912 = extract<63:56>(v13592)
  t1913 = extract<55:48>(v13592)
  t1914 = extract<47:40>(v13592)
  t1915 = extract<39:32>(v13592)
  t1916 = extract<31:24>(v13591)
  t1917 = extract<23:16>(v13591)
  t1918 = extract<15:8>(v13591)
  t1919 = (extract<15:0>(v12897) - extract<15:0>(v12444))
  t1920 = (v12888 + extract<31:0>(v12949))
  t1921 = extract<31:0>((v13655 + v13653))
  t1922 = (v13657 + v12990)
  t1923 = (v13660 + v13644)
  t1924 = (v13000 + v13026)
  t1925 = extract<63:56>(v13683)
  t1926 = extract<55:48>(v13683)
  t1927 = extract<47:40>(v13683)
  t1928 = extract<39:32>(v13683)
  t1929 = extract<31:24>(v13682)
  t1930 = extract<23:16>(v13682)
  t1931 = extract<15:8>(v13682)
  t1932 = (v13045 + v13682)
  t1933 = (v13669 + v13704)
  t1934 = (v13713 + extract<31:0>(v13093))
  t1935 = (v13722 + extract<31:0>(v13130))
  t1936 = (v13731 + v13549)
  t1937 = extract<31:0>((v13631 + v13472))
  t1938 = extract<31:24>((v13631 + v13472))
  t1939 = extract<23:16>((v13631 + v13472))
  t1940 = extract<15:8>((v13631 + v13472))
  t1941 = (v13740 + v13749)
  t1942 = extract<31:0>((v13599 + v13519))
  t1943 = extract<31:24>((v13599 + v13519))
  t1944 = extract<23:16>((v13599 + v13519))
  t1945 = extract<15:8>((v13599 + v13519))
  t1946 = extract<7:0>((v13599 + v13519))
  t1947 = (v13759 + v13768)
  t1948 = (v13778 << 0x9)
  t1949 = (v13789 + v12791)
  t1950 = (v13778 << 0xa)
  t1951 = (v13808 | v12444)
  t1952 = (v13816 & v12193)
  t1953 = (v13778 & 0x3ff)
  t1954 = extract<31:24>(v13834)
  t1955 = extract<23:16>(v13834)
  t1956 = extract<15:8>(v13834)
  t1957 = extract<7:0>(v13834)
  t1958 = (v13824 + v13849)
  t1959 = extract<31:0>((v13798 + v13861))
  t1960 = (v12534 - v13852)
  t1961 = (v13866 + v13797)
  t1962 = extract<63:56>(v13876)
  t1963 = extract<55:48>(v13876)
  t1964 = extract<47:40>(v13876)
  t1965 = extract<39:32>(v13876)
  t1966 = extract<31:24>(v13875)
  t1967 = extract<23:16>(v13875)
  t1968 = extract<15:8>(v13875)
  t1969 = (v13875 & 0x7ff)
  t1970 = extract<63:56>(v13900)
  t1971 = extract<55:48>(v13900)
  t1972 = extract<47:40>(v13900)
  t1973 = extract<39:32>(v13900)
  t1974 = extract<31:24>(v13899)
  t1975 = extract<23:16>(v13899)
  t1976 = extract<15:8>(v13899)
  t1977 = (v13875 << 0xb)
  t1978 = (v13920 + v12459)
  t1979 = (v13863 & 0x7ff)
  t1980 = (extract<15:0>(v12423) - extract<15:0>(v13937))
  t1981 = (v13797 + v13962)
  t1982 = (v13965 & 0x7ff)
  t1983 = (extract<31:0>(v13983) & v13962)
  t1984 = (v13985 | extract<31:0>(v13960))
  t1985 = extract<31:24>(v13993)
  t1986 = extract<23:16>(v13993)
  t1987 = extract<15:8>(v13993)
  t1988 = (extract<15:0>(v13899) - extract<15:0>(v13937))
  t1989 = (v13852 & 0x7ff)
  t1990 = (extract<31:0>(v14034) & v13849)
  t1991 = (v14036 | extract<31:0>(v14023))
  t1992 = extract<31:24>(v14044)
  t1993 = extract<23:16>(v14044)
  t1994 = extract<15:8>(v14044)
  t1995 = (v11467 >> 0x1e)
  t1996 = (v14061 * v11496)
  t1997 = (v12704 * v11523)
  t1998 = (v14076 + v14069)
  t1999 = (v12721 >> 0x5)
  t2000 = (v14092 + v14081)
  t2001 = (v12653 >> 0x5)
  t2002 = (v14113 + v14100)
  t2003 = (v13834 >> 0x2)
  t2004 = extract<63:56>(v14135)
  t2005 = extract<55:48>(v14135)
  t2006 = extract<47:40>(v14135)
  t2007 = extract<39:32>(v14135)
  t2008 = extract<31:24>(v14134)
  t2009 = extract<23:16>(v14134)
  t2010 = extract<15:8>(v14134)
  t2011 = (v12733 + v12602)
  t2012 = (v14157 & 0x3ff)
  t2013 = (extract<15:0>(v12602) - extract<15:0>(v14170))
  t2014 = (v14157 + v12667)
  t2015 = (v14195 & 0x3ff)
  t2016 = extract<63:56>(v14205)
  t2017 = extract<55:48>(v14205)
  t2018 = extract<47:40>(v14205)
  t2019 = extract<39:32>(v14205)
  t2020 = extract<31:24>(v14204)
  t2021 = extract<23:16>(v14204)
  t2022 = extract<15:8>(v14204)
  t2023 = (extract<15:0>(v14204) - extract<15:0>(v14170))
  t2024 = (v12590 * v12205)
  t2025 = (v12303 * v11754)
  t2026 = (v14250 + v14243)
  t2027 = (v13019 >> 0x5)
  t2028 = (v14264 + v14255)
  t2029 = (v14272 + extract<31:0>(v14233))
  t2030 = (v12978 >> 0x5)
  t2031 = (v14292 + v14281)
  t2032 = extract<31:0>((v14313 + v14311))
  t2033 = (v14315 & 0x3ff)
  t2034 = (extract<15:0>(v12918) - extract<15:0>(v14320))
  t2035 = (v14315 + v12990)
  t2036 = (v14345 & 0x3ff)
  t2037 = (extract<15:0>(v14354) - extract<15:0>(v14320))
  t2038 = (v13452 * v11677)
  t2039 = extract<31:24>(v14380)
  t2040 = extract<23:16>(v14380)
  t2041 = extract<15:8>(v14380)
  t2042 = (v13371 >> 0x8)
  t2043 = (v14396 & 0x3)
  t2044 = (v14404 * v11479)
  t2045 = (v13569 * v11565)
  t2046 = extract<31:24>(v14419)
  t2047 = extract<23:16>(v14419)
  t2048 = extract<15:8>(v14419)
  t2049 = extract<7:0>(v14419)
  t2050 = (v13584 >> 0x5)
  t2051 = extract<31:24>((v13499 >> 0x5))
  t2052 = extract<23:16>((v13499 >> 0x5))
  t2053 = extract<15:8>((v13499 >> 0x5))
  t2054 = (v13499 >> 0x5)
  t2055 = (v13511 + v13471)
  t2056 = extract<63:56>(v14454)
  t2057 = extract<55:48>(v14454)
  t2058 = extract<47:40>(v14454)
  t2059 = extract<39:32>(v14454)
  t2060 = extract<31:24>(v14453)
  t2061 = extract<23:16>(v14453)
  t2062 = extract<15:8>(v14453)
  t2063 = (v14453 & 0x3ff)
  t2064 = extract<31:0>((v14454 + v14485))
  t2065 = (v14487 & 0x3ff)
  t2066 = extract<31:24>(v14490)
  t2067 = extract<23:16>(v14490)
  t2068 = extract<15:8>(v14490)
  t2069 = (extract<15:0>(v14477) - extract<15:0>(v14490))
  t2070 = extract<31:0>(v14522)
  t2071 = (v12808 + v12635)
  t2072 = (v14533 + v12754)
  t2073 = (v14542 + extract<31:0>(v12870))
  t2074 = (v14551 + extract<31:0>(v12949))
  t2075 = (v14560 + v12918)
  t2076 = extract<31:24>(v14569)
  t2077 = extract<23:16>(v14569)
  t2078 = extract<15:8>(v14569)
  t2079 = (v13026 + v12990)
  t2080 = (v14585 + v14569)
  t2081 = (v14594 + concat(v13638, v13639, v13640, v13641))
  t2082 = (v14603 & 0x3ff)
  t2083 = (extract<15:0>(v14354) - extract<15:0>(v14612))
  t2084 = (v13000 + v12962)
  t2085 = (v14641 + v13045)
  t2086 = (v14652 + v14661)
  t2087 = (v14664 + v14673)
  t2088 = (v14676 + v14685)
  t2089 = (v14688 + v14453)
  t2090 = (v14697 + v13591)
  t2091 = (v12990 + v12962)
  t2092 = (v14715 + v13682)
  t2093 = (v14724 + v13045)
  t2094 = (v14733 + v14569)
  t2095 = (v14742 + v14661)
  t2096 = (v14751 + v14673)
  t2097 = (v14760 + v14685)
  t2098 = (v14769 + v13749)
  t2099 = (v14778 + v13768)
  t2100 = (v14706 & 0x3ff)
  t2101 = (v14787 & 0x3ff)
  t2102 = (extract<15:0>(v14612) - extract<15:0>(v14806))
  t2103 = (v14412 + v14380)
  t2104 = (v14831 + extract<31:0>(v14370))
  t2105 = (v14431 + v14419)
  t2106 = (v14849 + v14840)
  t2107 = (v14858 + (v13499 >> 0x5))
  t2108 = (extract<15:0>(v14477) - extract<15:0>(v13471))
  t2109 = (extract<15:0>(v14798) - extract<15:0>(v14490))
  t2110 = (extract<15:0>(v13834) - extract<15:0>(v14204))
  t2111 = (v13834 >> 0x1)
  t2112 = extract<31:0>(v14918)
  t2113 = (extract<31:0>(v14918) << 0x9)
  t2114 = (v14937 | v14926)
  t2115 = (v12423 >> 0xa)
  t2116 = extract<31:0>((v14956 + (v14963 * 0x2)))
  t2117 = (v14945 & v14965)
  t2118 = (v14968 + v14044)
  t2119 = (v14134 + v13371)
  t2120 = (v14987 + v13993)
  t2121 = (v14934 << 0x8)
  t2122 = (v14996 + v15005)
  t2123 = (v15013 - v14976)
  t2124 = (v15022 << 0x16)
  t2125 = (v13928 & 0x3fffff)
  t2126 = (v15043 | v15033)
  t2127 = (v15051 >> (zext<32>(((extract<7:0>(v12478) ^ 0x2c) + 0x50)) & 0x1f))
  t2128 = extract<31:0>((v15062 + v15069))
  t2129 = (v12375 & v15061)
  t2130 = (v15074 + v15074)
  t2131 = (v15071 - v15082)
  t2132 = (v12459 >> 0xa)
  t2133 = extract<31:0>((v15105 + (v15112 * 0x2)))
  t2134 = (v15061 >> 0xa)
  t2135 = (v15119 & v15114)
  t2136 = (v15061 & 0x7ff)
  t2137 = (v15071 & 0x7ff)
  t2138 = (v15093 & 0x7ff)
  t2139 = (v15061 >> 0xb)
  t2140 = (v15165 & 0x7ff)
  t2141 = (v15165 + v13875)
  t2142 = (extract<15:0>(v15139) - extract<15:0>(v15147))
  t2143 = (extract<15:0>(v15155) - extract<15:0>(v15147))
  t2144 = (v15183 + extract<31:0>(v15207))
  t2145 = (v15226 - v15127)
  t2146 = (v15237 - extract<31:0>(v15224))
  t2147 = (v15246 << 0xb)
  t2148 = (v15257 | v15155)
  t2149 = (v13899 >> 0xa)
  t2150 = extract<31:0>((v15276 + (v15023 * 0x2)))
  t2151 = (v15061 >> 0x15)
  t2152 = (v15288 & v15283)
  t2153 = (v15226 & 0x7ff)
  t2154 = (v15246 & 0x7ff)
  t2155 = (v15061 >> 0x16)
  t2156 = (extract<15:0>(v15175) - extract<15:0>(v15306))
  t2157 = (v13875 + extract<31:0>(v15207))
  t2158 = (v15347 & 0x7ff)
  t2159 = (extract<31:0>(v15370) & extract<31:0>(v15207))
  t2160 = (v15372 | extract<31:0>(v15345))
  t2161 = (extract<15:0>(v15314) - extract<15:0>(v15306))
  t2162 = (v15127 + extract<31:0>(v15224))
  t2163 = -(v15405)
  t2164 = (v15414 & 0x7ff)
  t2165 = (extract<31:0>(v15437) & extract<31:0>(v15224))
  t2166 = (v15439 | extract<31:0>(v15403))
  t2167 = (v15447 + v15296)
  t2168 = (v15322 + v15022)
  t2169 = (v15464 + v15380)
  t2170 = (v15473 - v15455)
  t2171 = (v15482 << 0x16)
  t2172 = (v15265 & 0x3fffff)
  t2173 = (v15501 | v15493)
  t2174 = (0x3fff8000 & v15509)
  t2175 = (v15509 & 0x7fff)
  t2176 = (v15529 * v10216)
  t2177 = extract<31:24>(v15541)
  t2178 = extract<23:16>(v15541)
  t2179 = extract<15:8>(v15541)
  t2180 = (v10196 >> 0xf)
  t2181 = extract<31:24>(v15555)
  t2182 = extract<23:16>(v15555)
  t2183 = extract<15:8>(v15555)
  t2184 = (v15529 * v15555)
  t2185 = (v15572 << 0xf)
  t2186 = (v15579 + v15541)
  t2187 = (v15519 >> 0xf)
  t2188 = extract<31:24>(v15596)
  t2189 = extract<23:16>(v15596)
  t2190 = extract<15:8>(v15596)
  t2191 = (v15596 * v10216)
  t2192 = (v15611 << 0xf)
  t2193 = (v15618 + v15587)
  t2194 = (v15587 & 0x3fffffff)
  t2195 = (v15626 & 0x3fffffff)
  t2196 = (v15626 & 0x7ff)
  t2197 = extract<31:0>((0xffffffffb57bcd9d + v15667))
  t2198 = (v10161 + v15626)
  t2199 = (v15672 + 0xb57bcd9d)
  t2200 = extract<31:24>(v15681)
  t2201 = extract<23:16>(v15681)
  t2202 = extract<15:8>(v15681)
  t2203 = (v15681 & 0x7ff)
  t2204 = (v15669 >> 0xb)
  t2205 = (v15626 >> 0xb)
  t2206 = (v15719 & 0x7ff)
  t2207 = (extract<15:0>(v15659) - extract<15:0>(v15699))
  t2208 = extract<63:56>(v15700)
  t2209 = extract<55:48>(v15700)
  t2210 = extract<47:40>(v15700)
  t2211 = extract<39:32>(v15700)
  t2212 = extract<31:24>(v15699)
  t2213 = extract<23:16>(v15699)
  t2214 = extract<15:8>(v15699)
  t2215 = (v15711 + extract<31:0>(v15763))
  t2216 = (v15719 + v15765)
  t2217 = extract<63:56>(v15775)
  t2218 = extract<55:48>(v15775)
  t2219 = extract<47:40>(v15775)
  t2220 = extract<39:32>(v15775)
  t2221 = extract<31:24>(v15774)
  t2222 = extract<23:16>(v15774)
  t2223 = extract<15:8>(v15774)
  t2224 = (v15774 & 0x7ff)
  t2225 = extract<63:56>(v15797)
  t2226 = extract<55:48>(v15797)
  t2227 = extract<47:40>(v15797)
  t2228 = extract<39:32>(v15797)
  t2229 = extract<31:24>(v15796)
  t2230 = extract<23:16>(v15796)
  t2231 = extract<15:8>(v15796)
  t2232 = (v15774 << 0xb)
  t2233 = (v15815 | v15699)
  t2234 = (v15669 >> 0x16)
  t2235 = (extract<15:0>(v15729) - extract<15:0>(v15796))
  t2236 = (v15765 & 0x7ff)
  t2237 = (extract<31:0>(v15870) & extract<31:0>(v15763))
  t2238 = (v15872 | extract<31:0>(v15854))
  t2239 = (v15596 * v15555)
  t2240 = (v15482 >> 0x8)
  t2241 = (v15895 & 0x3)
  t2242 = (v15903 * v10216)
  t2243 = (extract<31:0>(v15918) * v15529)
  t2244 = (v15925 + v15911)
  t2245 = (v15930 + v15890)
  t2246 = (v15572 >> 0xf)
  t2247 = (v15948 + v15939)
  t2248 = (v15611 >> 0xf)
  t2249 = (v15965 + v15956)
  t2250 = (v15647 >> 0x16)
  t2251 = (v15541 - v15637)
  t2252 = (extract<31:0>(v16007) + v15973)
  t2253 = (v15637 - v15647)
  t2254 = (extract<31:0>(v16033) + v16009)
  t2255 = (v15984 + v15831)
  t2256 = (v16035 << 0x8)
  t2257 = (v16044 + v16053)
  t2258 = (v16061 + v15880)
  t2259 = extract<63:56>(v16071)
  t2260 = extract<55:48>(v16071)
  t2261 = extract<47:40>(v16071)
  t2262 = extract<39:32>(v16071)
  t2263 = extract<31:24>(v16070)
  t2264 = extract<23:16>(v16070)
  t2265 = extract<15:8>(v16070)
  t2266 = (v16070 << 0x16)
  t2267 = (v15823 & 0x3fffff)
  t2268 = (v16102 | v16092)
  t2269 = extract<31:0>(v16118)
  t2270 = (v16110 >> (zext<32>(-(((((extract<7:0>(v10001) ^ 0x15) + 0x7) + 0x89) & 0x1f))) & 0x1f))
  t2271 = (0x1 << (zext<32>((((extract<7:0>(v10001) ^ 0x15) + 0x7) + 0x89)) & 0x1f))
  t2272 = (v16153 & 0x1f)
  t2273 = (v15681 & 0x1f)
  t2274 = (v16153 >> 0x5)
  t2275 = (v16189 & 0x1f)
  t2276 = (v16177 * v16197)
  t2277 = (v15681 >> 0x5)
  t2278 = (v16214 & 0x1f)
  t2279 = (v16222 * v16163)
  t2280 = extract<31:24>(v16222)
  t2281 = extract<23:16>(v16222)
  t2282 = extract<15:8>(v16222)
  t2283 = (v16222 * v16197)
  t2284 = extract<63:56>(v16249)
  t2285 = extract<55:48>(v16249)
  t2286 = extract<47:40>(v16249)
  t2287 = extract<39:32>(v16249)
  t2288 = extract<31:24>(v16248)
  t2289 = extract<23:16>(v16248)
  t2290 = extract<15:8>(v16248)
  t2291 = extract<31:24>(v16197)
  t2292 = extract<23:16>(v16197)
  t2293 = extract<15:8>(v16197)
  t2294 = extract<31:24>(v16153)
  t2295 = extract<23:16>(v16153)
  t2296 = extract<15:8>(v16153)
  t2297 = extract<7:0>(v16153)
  t2298 = (v16153 >> 0xa)
  t2299 = (v16282 & 0x1f)
  t2300 = (v16177 * v16290)
  t2301 = extract<63:56>(v16301)
  t2302 = extract<55:48>(v16301)
  t2303 = extract<47:40>(v16301)
  t2304 = extract<39:32>(v16301)
  t2305 = extract<31:24>(v16300)
  t2306 = extract<23:16>(v16300)
  t2307 = extract<15:8>(v16300)
  t2308 = extract<31:24>(v16290)
  t2309 = extract<23:16>(v16290)
  t2310 = extract<15:8>(v16290)
  t2311 = (v16232 >> 0x5)
  t2312 = extract<31:0>((v16301 + v16249))
  t2313 = (v16335 + v16327)
  t2314 = (v16222 * v16290)
  t2315 = extract<63:56>(v16350)
  t2316 = extract<55:48>(v16350)
  t2317 = extract<47:40>(v16350)
  t2318 = extract<39:32>(v16350)
  t2319 = extract<31:24>(v16349)
  t2320 = extract<23:16>(v16349)
  t2321 = extract<15:8>(v16349)
  t2322 = (v16349 << 0x5)
  t2323 = extract<63:56>(v16368)
  t2324 = extract<55:48>(v16368)
  t2325 = extract<47:40>(v16368)
  t2326 = extract<39:32>(v16368)
  t2327 = extract<31:24>(v16367)
  t2328 = extract<23:16>(v16367)
  t2329 = extract<15:8>(v16367)
  t2330 = (v16209 >> 0x5)
  t2331 = extract<63:56>(v16389)
  t2332 = extract<55:48>(v16389)
  t2333 = extract<47:40>(v16389)
  t2334 = extract<39:32>(v16389)
  t2335 = extract<31:24>(v16388)
  t2336 = extract<23:16>(v16388)
  t2337 = extract<15:8>(v16388)
  t2338 = (v16338 + v16367)
  t2339 = (v16407 + v16388)
  t2340 = (v16138 & 0x7ff)
  t2341 = extract<31:24>(v16429)
  t2342 = extract<23:16>(v16429)
  t2343 = extract<15:8>(v16429)
  t2344 = extract<31:24>(v16177)
  t2345 = extract<23:16>(v16177)
  t2346 = extract<15:8>(v16177)
  t2347 = extract<7:0>(v16177)
  t2348 = (v16177 * v16163)
  t2349 = (v16209 << 0x5)
  t2350 = (v16458 + v16453)
  t2351 = (v16232 << 0x5)
  t2352 = (v16475 + v16466)
  t2353 = (v16466 & 0x3ff)
  t2354 = (v16483 & 0x3ff)
  t2355 = (v16153 >> 0xf)
  t2356 = (v16512 & 0x1f)
  t2357 = extract<31:24>(v16520)
  t2358 = extract<23:16>(v16520)
  t2359 = extract<15:8>(v16520)
  t2360 = (v16177 * v16520)
  t2361 = (v16537 << 0x5)
  t2362 = extract<31:24>(v16544)
  t2363 = extract<23:16>(v16544)
  t2364 = extract<15:8>(v16544)
  t2365 = (v16416 + v16544)
  t2366 = (v15699 >> 0xa)
  t2367 = extract<31:0>((v16571 + (v16578 * 0x2)))
  t2368 = (v16580 & 0x1f)
  t2369 = extract<31:24>(v16163)
  t2370 = extract<23:16>(v16163)
  t2371 = extract<15:8>(v16163)
  t2372 = (v16583 * v16163)
  t2373 = extract<31:24>(v16602)
  t2374 = extract<23:16>(v16602)
  t2375 = extract<15:8>(v16602)
  t2376 = (extract<15:0>(v16453) - extract<15:0>(v16494))
  t2377 = extract<31:0>(v16629)
  t2378 = (((~(v16623) & ~(v16627)) == 1) ? 0x1 : 0x0)
  t2379 = (extract<15:0>(v16494) - extract<15:0>(v16502))
  t2380 = extract<31:0>(v16656)
  t2381 = (v15774 >> 0x4)
  t2382 = (v16668 & 0x1f)
  t2383 = extract<63:56>(v16677)
  t2384 = extract<55:48>(v16677)
  t2385 = extract<47:40>(v16677)
  t2386 = extract<39:32>(v16677)
  t2387 = extract<31:24>(v16676)
  t2388 = extract<23:16>(v16676)
  t2389 = extract<15:8>(v16676)
  t2390 = (v16676 * v16163)
  t2391 = (v16697 << 0x5)
  t2392 = extract<63:56>(v16705)
  t2393 = extract<55:48>(v16705)
  t2394 = extract<47:40>(v16705)
  t2395 = extract<39:32>(v16705)
  t2396 = extract<31:24>(v16704)
  t2397 = extract<23:16>(v16704)
  t2398 = extract<15:8>(v16704)
  t2399 = (v16583 * v16197)
  t2400 = extract<63:56>(v16728)
  t2401 = extract<55:48>(v16728)
  t2402 = extract<47:40>(v16728)
  t2403 = extract<39:32>(v16728)
  t2404 = extract<31:24>(v16727)
  t2405 = extract<23:16>(v16727)
  t2406 = extract<15:8>(v16727)
  t2407 = (v16727 << 0x5)
  t2408 = (v16559 + v16631)
  t2409 = (v16753 + v16602)
  t2410 = (v16762 + v16658)
  t2411 = (v16771 + v16704)
  t2412 = (v16780 + v16745)
  t2413 = (v16789 << 0xa)
  t2414 = (v16800 | v16502)
  t2415 = extract<31:0>((v16809 + v16146))
  t2416 = (v16808 & v16138)
  t2417 = extract<63:56>(v16146)
  t2418 = extract<55:48>(v16146)
  t2419 = extract<47:40>(v16146)
  t2420 = extract<39:32>(v16146)
  t2421 = extract<31:24>(v16138)
  t2422 = extract<23:16>(v16138)
  t2423 = extract<15:8>(v16138)
  t2424 = (v16816 - v16819)
  t2425 = (v16789 & 0x3ff)
  t2426 = extract<31:24>(v16851)
  t2427 = extract<23:16>(v16851)
  t2428 = extract<15:8>(v16851)
  t2429 = (v16816 & 0x7ff)
  t2430 = (v16840 & 0x7ff)
  t2431 = extract<31:24>(v16876)
  t2432 = extract<23:16>(v16876)
  t2433 = extract<15:8>(v16876)
  t2434 = (v16138 >> 0xb)
  t2435 = extract<63:56>(v16894)
  t2436 = extract<55:48>(v16894)
  t2437 = extract<47:40>(v16894)
  t2438 = extract<39:32>(v16894)
  t2439 = extract<31:24>(v16893)
  t2440 = extract<23:16>(v16893)
  t2441 = extract<15:8>(v16893)
  t2442 = (v16893 & 0x7ff)
  t2443 = extract<31:24>(v16914)
  t2444 = extract<23:16>(v16914)
  t2445 = extract<15:8>(v16914)
  t2446 = extract<7:0>(v16914)
  t2447 = (extract<15:0>(v16429) - extract<15:0>(v16868))
  t2448 = (extract<15:0>(v16876) - extract<15:0>(v16868))
  t2449 = (((~(v16966) & ~(v16970)) == 1) ? 0x1 : 0x0)
  t2450 = extract<31:0>(v16972)
  t2451 = (v16222 * v16520)
  t2452 = extract<63:56>(v16988)
  t2453 = extract<55:48>(v16988)
  t2454 = extract<47:40>(v16988)
  t2455 = extract<39:32>(v16988)
  t2456 = extract<31:24>(v16987)
  t2457 = extract<23:16>(v16987)
  t2458 = extract<15:8>(v16987)
  t2459 = (v16153 >> 0x14)
  t2460 = (v17009 & 0x1f)
  t2461 = extract<31:24>(v17017)
  t2462 = extract<23:16>(v17017)
  t2463 = extract<15:8>(v17017)
  t2464 = (v16177 * v17017)
  t2465 = extract<63:56>(v17037)
  t2466 = extract<55:48>(v17037)
  t2467 = extract<47:40>(v17037)
  t2468 = extract<39:32>(v17037)
  t2469 = extract<31:24>(v17036)
  t2470 = extract<23:16>(v17036)
  t2471 = extract<15:8>(v17036)
  t2472 = (v16222 * v17017)
  t2473 = extract<31:24>(v17054)
  t2474 = extract<23:16>(v17054)
  t2475 = extract<15:8>(v17054)
  t2476 = (v17054 << 0x5)
  t2477 = extract<31:24>(v17066)
  t2478 = extract<23:16>(v17066)
  t2479 = extract<15:8>(v17066)
  t2480 = extract<31:0>((v17037 + v16992))
  t2481 = (v17081 + v17066)
  t2482 = (v16537 >> 0x5)
  t2483 = (v16349 >> 0x5)
  t2484 = extract<63:56>(v17104)
  t2485 = extract<55:48>(v17104)
  t2486 = extract<47:40>(v17104)
  t2487 = extract<39:32>(v17104)
  t2488 = extract<31:24>(v17103)
  t2489 = extract<23:16>(v17103)
  t2490 = extract<15:8>(v17103)
  t2491 = (v17084 + v17093)
  t2492 = (v17122 + v17103)
  t2493 = (v16851 >> 0x1)
  t2494 = extract<31:24>(v17142)
  t2495 = extract<23:16>(v17142)
  t2496 = extract<15:8>(v17142)
  t2497 = extract<7:0>(v17142)
  t2498 = (v16153 >> 0x19)
  t2499 = (v17157 & 0x1f)
  t2500 = extract<31:24>(v17165)
  t2501 = extract<23:16>(v17165)
  t2502 = extract<15:8>(v17165)
  t2503 = extract<7:0>(v17165)
  t2504 = (v16177 * v17165)
  t2505 = extract<31:24>(v17182)
  t2506 = extract<23:16>(v17182)
  t2507 = extract<15:8>(v17182)
  t2508 = extract<7:0>(v17182)
  t2509 = (v17182 << 0x5)
  t2510 = extract<31:24>(v17196)
  t2511 = extract<23:16>(v17196)
  t2512 = extract<15:8>(v17196)
  t2513 = (v17131 + v17196)
  t2514 = (v16676 * v16197)
  t2515 = extract<31:24>(v17226)
  t2516 = extract<23:16>(v17226)
  t2517 = extract<15:8>(v17226)
  t2518 = extract<31:24>(v16583)
  t2519 = extract<23:16>(v16583)
  t2520 = extract<15:8>(v16583)
  t2521 = (v16583 * v16290)
  t2522 = extract<63:56>(v17252)
  t2523 = extract<55:48>(v17252)
  t2524 = extract<47:40>(v17252)
  t2525 = extract<39:32>(v17252)
  t2526 = extract<31:24>(v17251)
  t2527 = extract<23:16>(v17251)
  t2528 = extract<15:8>(v17251)
  t2529 = (v16544 + v16300)
  t2530 = (v17271 & 0x3ff)
  t2531 = (extract<15:0>(v16300) - extract<15:0>(v17286))
  t2532 = extract<31:0>(v17309)
  t2533 = (v17271 + v16367)
  t2534 = (v16676 * v16290)
  t2535 = extract<31:24>(v17329)
  t2536 = extract<23:16>(v17329)
  t2537 = extract<15:8>(v17329)
  t2538 = (v17329 << 0x5)
  t2539 = extract<63:56>(v17344)
  t2540 = extract<55:48>(v17344)
  t2541 = extract<47:40>(v17344)
  t2542 = extract<39:32>(v17344)
  t2543 = extract<31:24>(v17343)
  t2544 = extract<23:16>(v17343)
  t2545 = extract<15:8>(v17343)
  t2546 = (v16697 >> 0x5)
  t2547 = (v16583 * v16520)
  t2548 = extract<31:24>(v17370)
  t2549 = extract<23:16>(v17370)
  t2550 = extract<15:8>(v17370)
  t2551 = (v17370 << 0x5)
  t2552 = extract<63:56>(v17385)
  t2553 = extract<55:48>(v17385)
  t2554 = extract<47:40>(v17385)
  t2555 = extract<39:32>(v17385)
  t2556 = extract<31:24>(v17384)
  t2557 = extract<23:16>(v17384)
  t2558 = extract<15:8>(v17384)
  t2559 = (v16727 >> 0x5)
  t2560 = extract<63:56>(v17406)
  t2561 = extract<55:48>(v17406)
  t2562 = extract<47:40>(v17406)
  t2563 = extract<39:32>(v17406)
  t2564 = extract<31:24>(v17405)
  t2565 = extract<23:16>(v17405)
  t2566 = extract<15:8>(v17405)
  t2567 = (v17318 & 0x3ff)
  t2568 = (extract<15:0>(v17286) - extract<15:0>(v17426))
  t2569 = (v16745 + v16602)
  t2570 = (v17464 & 0x3ff)
  t2571 = (extract<15:0>(v16602) - extract<15:0>(v17475))
  t2572 = extract<31:0>(v17500)
  t2573 = extract<31:0>((v17465 + v17509))
  t2574 = (v17511 & 0x3ff)
  t2575 = (extract<15:0>(v17475) - extract<15:0>(v17514))
  t2576 = extract<31:0>(v17537)
  t2577 = (v16327 + v16248)
  t2578 = (v17546 + v16388)
  t2579 = (v17555 + extract<31:0>(v16629))
  t2580 = (v17564 + extract<31:0>(v16656))
  t2581 = (v17573 + v16704)
  t2582 = (v17582 + v17464)
  t2583 = (v15796 >> 0x9)
  t2584 = extract<31:0>((v17603 + (v17610 * 0x4)))
  t2585 = (v17612 & 0x1f)
  t2586 = (v17615 * v16163)
  t2587 = extract<31:24>(v17627)
  t2588 = extract<23:16>(v17627)
  t2589 = extract<15:8>(v17627)
  t2590 = extract<7:0>(v17627)
  t2591 = (v17615 * v16197)
  t2592 = extract<31:24>(v17641)
  t2593 = extract<23:16>(v17641)
  t2594 = extract<15:8>(v17641)
  t2595 = (v17641 << 0x5)
  t2596 = (v16070 >> 0x3)
  t2597 = (v17665 & 0x1f)
  t2598 = extract<31:24>(v17673)
  t2599 = extract<23:16>(v17673)
  t2600 = extract<15:8>(v17673)
  t2601 = (v17673 * v16163)
  t2602 = extract<31:24>(v17688)
  t2603 = extract<23:16>(v17688)
  t2604 = extract<15:8>(v17688)
  t2605 = (v17688 << 0x5)
  t2606 = (v17591 & 0x3ff)
  t2607 = (extract<15:0>(v17514) - extract<15:0>(v17710))
  t2608 = (extract<15:0>(v17426) - extract<15:0>(v16851))
  t2609 = (v17211 + extract<31:0>(v17309))
  t2610 = (v17765 + v17226)
  t2611 = (extract<31:0>(v17783) + v17251)
  t2612 = extract<31:24>(v17787)
  t2613 = extract<23:16>(v17787)
  t2614 = extract<15:8>(v17787)
  t2615 = extract<7:0>(v17787)
  t2616 = (v17774 + v17787)
  t2617 = (v17343 + v17362)
  t2618 = extract<31:24>(v17814)
  t2619 = extract<23:16>(v17814)
  t2620 = extract<15:8>(v17814)
  t2621 = (v17803 + v17814)
  t2622 = (v17384 + v17405)
  t2623 = extract<31:24>(v17841)
  t2624 = extract<23:16>(v17841)
  t2625 = extract<15:8>(v17841)
  t2626 = (v17830 + v17841)
  t2627 = (v17857 + extract<31:0>(v17500))
  t2628 = (v17866 + extract<31:0>(v17537))
  t2629 = (v17655 + v17627)
  t2630 = extract<31:24>(v17884)
  t2631 = extract<23:16>(v17884)
  t2632 = extract<15:8>(v17884)
  t2633 = extract<7:0>(v17884)
  t2634 = (v17875 + v17884)
  t2635 = (extract<31:0>(v17733) + v17700)
  t2636 = extract<63:56>(v17910)
  t2637 = extract<55:48>(v17910)
  t2638 = extract<47:40>(v17910)
  t2639 = extract<39:32>(v17910)
  t2640 = extract<31:24>(v17909)
  t2641 = extract<23:16>(v17909)
  t2642 = extract<15:8>(v17909)
  t2643 = extract<31:0>((v17910 + v17752))
  t2644 = extract<31:24>((v17910 + v17752))
  t2645 = extract<23:16>((v17910 + v17752))
  t2646 = extract<15:8>((v17910 + v17752))
  t2647 = (v17900 + v17929)
  t2648 = (v17939 << 0x9)
  t2649 = (v17950 + v17142)
  t2650 = extract<31:0>((v17969 + v17967))
  t2651 = (v16893 & v17958)
  t2652 = (v17974 + v17982)
  t2653 = extract<31:0>((v17959 + v17972))
  t2654 = (v17971 - v17985)
  t2655 = (v17997 + v17958)
  t2656 = (v18006 << 0xb)
  t2657 = (v18017 + v16876)
  t2658 = (v18006 & 0x7ff)
  t2659 = (v17994 & 0x7ff)
  t2660 = (v17939 & 0x3ff)
  t2661 = extract<31:24>(v18054)
  t2662 = extract<23:16>(v18054)
  t2663 = extract<15:8>(v18054)
  t2664 = (v16138 >> 0x16)
  t2665 = extract<63:56>(v18074)
  t2666 = extract<55:48>(v18074)
  t2667 = extract<47:40>(v18074)
  t2668 = extract<39:32>(v18074)
  t2669 = extract<31:24>(v18073)
  t2670 = extract<23:16>(v18073)
  t2671 = extract<15:8>(v18073)
  t2672 = (extract<15:0>(v16914) - extract<15:0>(v18044))
  t2673 = (v17958 + extract<31:0>(v17969))
  t2674 = (v18109 & 0x7ff)
  t2675 = (extract<31:0>(v18127) & extract<31:0>(v17969))
  t2676 = (v18129 | extract<31:0>(v18107))
  t2677 = extract<31:24>(v18137)
  t2678 = extract<23:16>(v18137)
  t2679 = extract<15:8>(v18137)
  t2680 = (extract<15:0>(v18036) - extract<15:0>(v18044))
  t2681 = (v17985 & 0x7ff)
  t2682 = (extract<31:0>(v18183) & v17982)
  t2683 = (v18185 | extract<31:0>(v18167))
  t2684 = extract<31:24>(v18193)
  t2685 = extract<23:16>(v18193)
  t2686 = extract<15:8>(v18193)
  t2687 = extract<7:0>(v18193)
  t2688 = (v16153 >> 0x1e)
  t2689 = (v18210 * v16177)
  t2690 = (v17165 * v16222)
  t2691 = (v18225 + v18218)
  t2692 = (v17182 >> 0x5)
  t2693 = (v18241 + v18230)
  t2694 = extract<31:24>(v18249)
  t2695 = extract<23:16>(v18249)
  t2696 = extract<15:8>(v18249)
  t2697 = extract<7:0>(v18249)
  t2698 = (v16676 * v16520)
  t2699 = extract<63:56>(v18268)
  t2700 = extract<55:48>(v18268)
  t2701 = extract<47:40>(v18268)
  t2702 = extract<39:32>(v18268)
  t2703 = extract<31:24>(v18267)
  t2704 = extract<23:16>(v18267)
  t2705 = extract<15:8>(v18267)
  t2706 = (v17017 * v16583)
  t2707 = extract<31:24>(v18285)
  t2708 = extract<23:16>(v18285)
  t2709 = extract<15:8>(v18285)
  t2710 = (v17196 + v17036)
  t2711 = (v18299 + v17066)
  t2712 = (v16070 >> 0x8)
  t2713 = (v18321 & 0x3)
  t2714 = (v18329 * v16163)
  t2715 = extract<63:56>(v18338)
  t2716 = extract<55:48>(v18338)
  t2717 = extract<47:40>(v18338)
  t2718 = extract<39:32>(v18338)
  t2719 = extract<31:24>(v18337)
  t2720 = extract<23:16>(v18337)
  t2721 = extract<15:8>(v18337)
  t2722 = (v17673 * v16197)
  t2723 = extract<31:24>(v18355)
  t2724 = extract<23:16>(v18355)
  t2725 = extract<15:8>(v18355)
  t2726 = (v17615 * v16290)
  t2727 = (v18054 >> 0x2)
  t2728 = extract<31:24>(v18374)
  t2729 = extract<23:16>(v18374)
  t2730 = extract<15:8>(v18374)
  t2731 = extract<31:24>((v17054 >> 0x5))
  t2732 = extract<23:16>((v17054 >> 0x5))
  t2733 = extract<15:8>((v17054 >> 0x5))
  t2734 = (v17054 >> 0x5)
  t2735 = (v18299 & 0x3ff)
  t2736 = extract<31:24>(v18403)
  t2737 = extract<23:16>(v18403)
  t2738 = extract<15:8>(v18403)
  t2739 = extract<7:0>(v18403)
  t2740 = (v18310 & 0x3ff)
  t2741 = extract<31:24>(v18418)
  t2742 = extract<23:16>(v18418)
  t2743 = extract<15:8>(v18418)
  t2744 = extract<31:24>((v17370 >> 0x5))
  t2745 = extract<23:16>((v17370 >> 0x5))
  t2746 = extract<15:8>((v17370 >> 0x5))
  t2747 = (v17370 >> 0x5)
  t2748 = extract<31:24>((v17329 >> 0x5))
  t2749 = extract<23:16>((v17329 >> 0x5))
  t2750 = extract<15:8>((v17329 >> 0x5))
  t2751 = (v17329 >> 0x5)
  t2752 = (v17384 + v17251)
  t2753 = (v18459 & 0x3ff)
  t2754 = extract<31:0>((v18460 + v18478))
  t2755 = (v18480 & 0x3ff)
  t2756 = extract<31:24>((v17641 >> 0x5))
  t2757 = extract<23:16>((v17641 >> 0x5))
  t2758 = extract<15:8>((v17641 >> 0x5))
  t2759 = (v17641 >> 0x5)
  t2760 = extract<31:24>((v17688 >> 0x5))
  t2761 = extract<23:16>((v17688 >> 0x5))
  t2762 = extract<15:8>((v17688 >> 0x5))
  t2763 = (v17688 >> 0x5)
  t2764 = (v17884 & 0x3ff)
  t2765 = (extract<15:0>(v17627) - extract<15:0>(v18521))
  t2766 = extract<31:0>(v18544)
  t2767 = (v17700 + v17884)
  t2768 = (v18553 & 0x3ff)
  t2769 = (extract<15:0>(v18521) - extract<15:0>(v18564))
  t2770 = extract<31:0>(v18587)
  t2771 = (v17093 + v16987)
  t2772 = (v18596 + v17103)
  t2773 = (v18605 + extract<31:0>(v17309))
  t2774 = (extract<31:0>(v18623) + v18614)
  t2775 = (v18625 + v17343)
  t2776 = (v18634 + v18459)
  t2777 = (v18643 + concat(v17759, v17760, v17761, v17762))
  t2778 = (v17362 + v17226)
  t2779 = (v18663 + v17405)
  t2780 = (v18672 + v18681)
  t2781 = (v18684 + v18693)
  t2782 = (v18696 + v17884)
  t2783 = (v18705 + v17909)
  t2784 = (v18652 & 0x3ff)
  t2785 = (v18714 & 0x3ff)
  t2786 = (extract<15:0>(v18564) - extract<15:0>(v18731))
  t2787 = (v18614 + v17226)
  t2788 = (v18756 + v17787)
  t2789 = (v18765 + v17814)
  t2790 = (v18774 + v17841)
  t2791 = (v18783 + v18681)
  t2792 = (v18792 + v18693)
  t2793 = (v18801 + v17884)
  t2794 = (v18810 + v17929)
  t2795 = (v18819 & 0x3ff)
  t2796 = (extract<15:0>(v18723) - extract<15:0>(v18828))
  t2797 = (extract<15:0>(v18418) - extract<15:0>(v18054))
  t2798 = (extract<15:0>(v18403) - extract<15:0>(v17036))
  t2799 = (extract<31:0>(v18885) + v18267)
  t2800 = (extract<15:0>(v18418) - extract<15:0>(v18403))
  t2801 = (extract<31:0>(v18910) + (v17370 >> 0x5))
  t2802 = (extract<15:0>(v18470) - extract<15:0>(v17251))
  t2803 = extract<31:0>(v18935)
  t2804 = ((((extract<7:0>(v6806) >> 0x5) - zext<?>(v6936)) << 0x5) | ((extract<7:0>(v6806) - extract<7:0>((v6850 + v6850))) & 0x1f))
  t2805 = (extract<15:0>(v18485) - extract<15:0>(v18470))
  t2806 = (v18367 + v18355)
  t2807 = (v18974 + (v17641 >> 0x5))
  t2808 = (v18983 + extract<31:0>(v18966))
  t2809 = (v18992 + (v17688 >> 0x5))
  t2810 = (extract<15:0>(v18723) - extract<15:0>(v18485))
  t2811 = extract<63:56>(v19020)
  t2812 = extract<55:48>(v19020)
  t2813 = extract<47:40>(v19020)
  t2814 = extract<39:32>(v19020)
  t2815 = extract<31:24>(v19020)
  t2816 = extract<23:16>(v19020)
  t2817 = extract<15:8>(v19020)
  t2818 = extract<63:56>(v19033)
  t2819 = extract<55:48>(v19033)
  t2820 = extract<47:40>(v19033)
  t2821 = extract<39:32>(v19033)
  t2822 = extract<31:24>(v19033)
  t2823 = extract<23:16>(v19033)
  t2824 = extract<15:8>(v19033)
  t2825 = extract<63:56>(v19046)
  t2826 = extract<55:48>(v19046)
  t2827 = extract<47:40>(v19046)
  t2828 = extract<39:32>(v19046)
  t2829 = extract<31:24>(v19046)
  t2830 = extract<23:16>(v19046)
  t2831 = extract<15:8>(v19046)
  t2832 = extract<63:56>(v19059)
  t2833 = extract<55:48>(v19059)
  t2834 = extract<47:40>(v19059)
  t2835 = extract<39:32>(v19059)
  t2836 = extract<31:24>(v19059)
  t2837 = extract<23:16>(v19059)
  t2838 = extract<15:8>(v19059)
  t2839 = extract<63:56>(v19072)
  t2840 = extract<55:48>(v19072)
  t2841 = extract<47:40>(v19072)
  t2842 = extract<39:32>(v19072)
  t2843 = extract<31:24>(v19072)
  t2844 = extract<23:16>(v19072)
  t2845 = extract<15:8>(v19072)
  t2846 = (extract<31:0>(v19085) + extract<31:0>(v18587))
  t2847 = (extract<31:0>(v18851) + extract<31:0>(v18754))
  t2848 = (v19102 + v19093)
  t2849 = (v19111 + extract<31:0>(v18870))
  t2850 = (v19120 << 0x8)
  t2851 = (v19129 + v18374)
  t2852 = (v19137 & v18073)
  t2853 = (v19150 + v18193)
  t2854 = (v19137 + v18073)
  t2855 = (v19167 + v18137)
  t2856 = (v19176 - v19158)
  t2857 = (v19185 << 0x16)
  t2858 = (0x3fffff & v18025)
  t2859 = (v19206 + v19196)
  t2860 = (v19224 & 0x3fffffff)
  t2861 = (v19185 >> 0x8)
  t2862 = (v19276 & 0x3)
  t2863 = (v19284 + zext<?>(v19294))
  t2864 = extract<63:56>(v19409)
  t2865 = extract<55:48>(v19409)
  t2866 = extract<47:40>(v19409)
  t2867 = extract<39:32>(v19409)
  t2868 = extract<31:24>(v19409)
  t2869 = extract<23:16>(v19409)
  t2870 = extract<15:8>(v19409)
  t2871 = extract<63:56>(v19440)
  t2872 = extract<55:48>(v19440)
  t2873 = extract<47:40>(v19440)
  t2874 = extract<39:32>(v19440)
  t2875 = extract<31:24>(v19440)
  t2876 = extract<23:16>(v19440)
  t2877 = extract<15:8>(v19440)
  t2878 = extract<63:56>(v19701)
  t2879 = extract<55:48>(v19701)
  t2880 = extract<47:40>(v19701)
  t2881 = extract<39:32>(v19701)
  t2882 = extract<31:24>(v19701)
  t2883 = extract<23:16>(v19701)
  t2884 = extract<15:8>(v19701)
  t2885 = extract<63:56>(v19880)
  t2886 = extract<55:48>(v19880)
  t2887 = extract<47:40>(v19880)
  t2888 = extract<39:32>(v19880)
  t2889 = extract<31:24>(v19880)
  t2890 = extract<23:16>(v19880)
  t2891 = extract<15:8>(v19880)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420b2817: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428f7d63: mov rbp, rsp
    rbp = v2770;

    // 0x1428f7d6d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1428f7d75: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1428f7d7d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1428f7d8c: mov r10, r15
    r10 = v2798;

    // 0x1428f7d8f: sub r10, r11
    r10 = t1;

    // 0x1428f7da5: mov rbx, rsi
    rbx = v2827;

    // 0x1428f7dd6: mov ecx, r11d
    rcx = t2;

    // 0x1428f7de0: shr ecx, 0x1f
    rcx = t3;

    // 0x1428f7dfe: imul rdi, rcx
    rdi = t4;

    // 0x1428f7e02: mov r13, rcx
    r13 = v2900;

    // 0x1428f7e20: mov rcx, r15
    rcx = v2798;

    // 0x1428f7e29: sub rsi, rdi
    rsi = t5;

    // 0x1428f7e2f: add rax, rdi
    rax = t6;

    // 0x1428f7e32: mov rdi, rbx
    rdi = v2829;

    // 0x1428f7e35: or rdi, r14
    rdi = v3007;

    // 0x1428f7e38: imul rsi, rdi
    rsi = v2983;

    // 0x1428f7e3c: add rax, rsi
    rax = t7;

    // 0x1428f7e60: imul rdx, r13
    rdx = t8;

    // 0x1428f7e67: sub rsi, rdx
    rsi = t9;

    // 0x1428f7e6a: imul rsi, rdi
    rsi = v3078;

    // 0x1428f7e71: add rax, rdx
    rax = t10;

    // 0x1428f7e74: add rax, rsi
    rax = t11;

    // 0x1428f7ea5: mov r15, qword ptr [rbp - 0x110]
    r15 = v2859;

    // 0x1428f7eb3: sub rcx, rsi
    rcx = v3167;

    // 0x1428f7ecd: add rdi, rsi
    rdi = v3193;

    // 0x1428f7ed4: add rdi, rdx
    rdi = v3212;

    // 0x1428f7ede: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1428f7ee9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1428f7ef5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1428f7f0a: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x1428f7f13: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1428f7f22: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428f7f31: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1428f7f40: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1428f7f4f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1428f7f5e: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1428f7f6d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1428f7f90: sub rcx, rax
    rcx = v3410;

    // 0x1428f7fa4: add rdx, rax
    rdx = v3399;

    // 0x1428f7fc8: mov r10, rcx
    r10 = v3470;

    // 0x1428f7fec: mov rdi, rcx
    rdi = v3502;

    // 0x1428f7fef: mov rax, r8
    rax = v2792;

    // 0x1428f8006: imul rcx, rsi
    rcx = t12;

    // 0x1428f800e: add rax, rcx
    rax = t13;

    // 0x1428f8034: add r10, rax
    r10 = t14;

    // 0x1428f8037: add rdi, rax
    rdi = t15;

    // 0x1428f8045: mov rbx, r8
    rbx = v3551;

    // 0x1428f8073: imul rsi, r13
    rsi = t16;

    // 0x1428f8089: and dil, sil
    rdi = t17;

    // 0x1428f80ad: mov r13, r8
    r13 = v3759;

    // 0x1428f80c8: mov r14, rbx
    r14 = v3627;

    // 0x1428f8321: mov r11, qword ptr [rbp - 0x50]
    r11 = v3020;

    // 0x1428f835c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3106;

    // 0x1428f8384: mov rax, qword ptr [rbp - 0xb0]
    rax = v4320;

    // 0x1428f83c1: mov rax, qword ptr [rbp - 0x10]
    rax = v4566;

    // 0x1428f83e1: mov rax, qword ptr [rbp - 0xc8]
    rax = v4443;

    // 0x1428f83e8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4486;

    // 0x1428f84dc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5069;

    // 0x1428f851b: mov rax, qword ptr [rbp - 0x10]
    rax = v4566;

    // 0x1428f851f: mov r8, qword ptr [rbp - 0x58]
    r8 = v5042;

    // 0x1428f852e: mov r10, qword ptr [rbp - 0x70]
    r10 = v5111;

    // 0x1428f856d: mov r8, rcx
    r8 = v5372;

    // 0x1428f857a: mov rcx, r10
    rcx = v5503;

    // 0x1428f8596: mov rax, r8
    rax = v5599;

    // 0x1428f85fd: mov rdi, rax
    rdi = v5840;

    // 0x1428f8843: mov cl, byte ptr [rbp - 0x170]
    rcx = t18;

    // 0x1428f8849: shr r10d, cl
    r10 = t19;

    // 0x1428f8856: mov rax, qword ptr [rbp - 0x190]
    rax = v3224;

    // 0x1428f885d: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3440;

    // 0x1428f886f: mov rax, qword ptr [rbp - 0x178]
    rax = v3650;

    // 0x1428f8881: mov ecx, r10d
    rcx = t19;

    // 0x1428f8884: and cl, al
    rcx = t20;

    // 0x1428f8886: lea edi, [r10 + rax]
    rdi = t19;

    // 0x1428f888a: mov ebx, edi
    rbx = t19;

    // 0x1428f888c: lea r8d, [rcx + rcx]
    r8 = t21;

    // 0x1428f8890: sub dil, r8b
    rdi = t22;

    // 0x1428f8893: mov r8d, r10d
    r8 = t19;

    // 0x1428f8896: and r8b, 0x1f
    r8 = t23;

    // 0x1428f889a: and bl, 0x1f
    rbx = t24;

    // 0x1428f88a4: shr r10b, 5
    r10 = t25;

    // 0x1428f88a8: shr cl, 4
    rcx = t20;

    // 0x1428f88ae: adc r10b, r9b
    r10 = t25;

    // 0x1428f88b1: and dil, 0x1f
    rdi = t26;

    // 0x1428f88b8: sbb r10b, cl
    r10 = t27;

    // 0x1428f88bb: shl r10b, 5
    r10 = t28;

    // 0x1428f88bf: or r10b, dil
    r10 = t29;

    // 0x1428f88d3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3295;

    // 0x1428f88d7: mov r9, rdx
    r9 = v6977;

    // 0x1428f88da: xor r9, r8
    r9 = t30;

    // 0x1428f88dd: imul r9, r8
    r9 = t31;

    // 0x1428f88e1: mov rcx, r9
    rcx = v6988;

    // 0x1428f88e4: shr rcx, 0x3c
    rcx = t32;

    // 0x1428f88e8: mov rdi, r9
    rdi = v6988;

    // 0x1428f88eb: shr rdi, 0x20
    rdi = t33;

    // 0x1428f88ef: shr rdi, cl
    rdi = t34;

    // 0x1428f88fc: mov r11, rdx
    r11 = v6977;

    // 0x1428f88ff: xor r11, r10
    r11 = t35;

    // 0x1428f8902: imul r11, r10
    r11 = t36;

    // 0x1428f8906: mov rcx, r11
    rcx = v7028;

    // 0x1428f8909: shr rcx, 0x3c
    rcx = t37;

    // 0x1428f890d: mov rbx, r11
    rbx = v7028;

    // 0x1428f8910: shr rbx, 0x20
    rbx = t38;

    // 0x1428f8914: shr rbx, cl
    rbx = t39;

    // 0x1428f8917: xor rdi, r9
    rdi = t40;

    // 0x1428f891a: imul rdi, r8
    rdi = t41;

    // 0x1428f891e: xor rbx, r11
    rbx = t42;

    // 0x1428f8921: imul rbx, r10
    rbx = t43;

    // 0x1428f892f: mov r10, rdx
    r10 = v6977;

    // 0x1428f8932: xor r10, r9
    r10 = t44;

    // 0x1428f8935: imul r10, r9
    r10 = t45;

    // 0x1428f8939: mov rcx, r10
    rcx = v7090;

    // 0x1428f893c: shr rcx, 0x3c
    rcx = t46;

    // 0x1428f8940: mov r8, r10
    r8 = v7090;

    // 0x1428f8943: shr r8, 0x20
    r8 = t47;

    // 0x1428f8947: shr r8, cl
    r8 = t48;

    // 0x1428f894a: xor r8, r10
    r8 = t49;

    // 0x1428f894d: imul r8, r9
    r8 = t50;

    // 0x1428f8951: xor r8, rdi
    r8 = t51;

    // 0x1428f895e: mov r10, rdx
    r10 = v6977;

    // 0x1428f8961: xor r10, r9
    r10 = t52;

    // 0x1428f8964: imul r10, r9
    r10 = t53;

    // 0x1428f8968: mov rcx, r10
    rcx = v7148;

    // 0x1428f896b: shr rcx, 0x3c
    rcx = t54;

    // 0x1428f896f: mov r11, r10
    r11 = v7148;

    // 0x1428f8972: shr r11, 0x20
    r11 = t55;

    // 0x1428f8976: shr r11, cl
    r11 = t56;

    // 0x1428f8983: xor rcx, r8
    rcx = t57;

    // 0x1428f8986: xor r11, r10
    r11 = t58;

    // 0x1428f8989: imul r11, r9
    r11 = t59;

    // 0x1428f898d: xor r11, rdi
    r11 = t60;

    // 0x1428f899a: xor r9, r11
    r9 = t61;

    // 0x1428f899d: xor rbx, rdi
    rbx = t62;

    // 0x1428f89b1: add r8, rbx
    r8 = t63;

    // 0x1428f89b6: or r9, rcx
    r9 = t64;

    // 0x1428f89b9: sete bl
    rbx = t65;

    // 0x1428f89c6: mov r10, rdx
    r10 = v6977;

    // 0x1428f89c9: xor r10, r9
    r10 = t66;

    // 0x1428f89cc: imul r10, r9
    r10 = t67;

    // 0x1428f89d0: mov rcx, r10
    rcx = v7268;

    // 0x1428f89d3: shr rcx, 0x3c
    rcx = t68;

    // 0x1428f89d7: mov r11, r10
    r11 = v7268;

    // 0x1428f89da: shr r11, 0x20
    r11 = t69;

    // 0x1428f89de: shr r11, cl
    r11 = t70;

    // 0x1428f89e1: xor r11, r10
    r11 = t71;

    // 0x1428f89e4: imul r11, r9
    r11 = t72;

    // 0x1428f89e8: xor r11, rdi
    r11 = t73;

    // 0x1428f89fd: sete cl
    rcx = t74;

    // 0x1428f8a00: and ecx, ebx
    rcx = t75;

    // 0x1428f8a02: mov rax, rcx
    rax = v7330;

    // 0x1428f8a16: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3282;

    // 0x1428f8a1d: mov r11, rdx
    r11 = v7352;

    // 0x1428f8a27: mov rcx, r11
    rcx = v7363;

    // 0x1428f8a2e: mov r10, r11
    r10 = v7363;

    // 0x1428f8a42: mov r14, rdx
    r14 = v7352;

    // 0x1428f8a4c: mov rcx, r14
    rcx = v7403;

    // 0x1428f8a53: mov r9, r14
    r9 = v7403;

    // 0x1428f8a85: mov r11, rdx
    r11 = v7352;

    // 0x1428f8a8f: mov rcx, r11
    rcx = v7481;

    // 0x1428f8a96: mov rbx, r11
    rbx = v7481;

    // 0x1428f8ac1: mov rbx, rdx
    rbx = v7352;

    // 0x1428f8acb: mov rcx, rbx
    rcx = v7548;

    // 0x1428f8ad2: mov r14, rbx
    r14 = v7548;

    // 0x1428f8af6: imul r8, rax
    r8 = t76;

    // 0x1428f8afa: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v2796;

    // 0x1428f8b04: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2859;

    // 0x1428f8b1e: mov r10, rdi
    r10 = v7639;

    // 0x1428f8b21: sub r10, r8
    r10 = t77;

    // 0x1428f8b41: mov rcx, rdx
    rcx = v7680;

    // 0x1428f8b48: mov r14, rdx
    r14 = v7680;

    // 0x1428f8b63: add r10, r8
    r10 = v7611;

    // 0x1428f8b66: mov rcx, r14
    rcx = v7720;

    // 0x1428f8b69: sub rcx, r10
    rcx = t78;

    // 0x1428f8b76: add r12, rcx
    r12 = t79;

    // 0x1428f8b79: mov rcx, rsi
    rcx = v7619;

    // 0x1428f8b8f: add r12, r10
    r12 = v7738;

    // 0x1428f8ba6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3526;

    // 0x1428f8baa: mov r10, rdx
    r10 = v7820;

    // 0x1428f8bad: xor r10, r8
    r10 = t80;

    // 0x1428f8bb0: imul r10, r8
    r10 = t81;

    // 0x1428f8bb4: mov rcx, r10
    rcx = v7831;

    // 0x1428f8bb7: shr rcx, 0x3c
    rcx = t82;

    // 0x1428f8bbb: mov r9, r10
    r9 = v7831;

    // 0x1428f8bbe: shr r9, 0x20
    r9 = t83;

    // 0x1428f8bc2: shr r9, cl
    r9 = t84;

    // 0x1428f8bc5: sub rdi, r12
    rdi = t85;

    // 0x1428f8bd6: sub rbx, r12
    rbx = t86;

    // 0x1428f8bd9: sub rbx, rdi
    rbx = v7874;

    // 0x1428f8bdc: xor r9, r10
    r9 = t87;

    // 0x1428f8bdf: imul r9, r8
    r9 = t88;

    // 0x1428f8bed: mov r11, rdx
    r11 = v7820;

    // 0x1428f8bf0: xor r11, r10
    r11 = t89;

    // 0x1428f8bf3: imul r11, r10
    r11 = t90;

    // 0x1428f8bf7: mov rcx, r11
    rcx = v7912;

    // 0x1428f8bfa: shr rcx, 0x3c
    rcx = t91;

    // 0x1428f8bfe: mov r8, r11
    r8 = v7912;

    // 0x1428f8c01: shr r8, 0x20
    r8 = t92;

    // 0x1428f8c05: shr r8, cl
    r8 = t93;

    // 0x1428f8c08: xor r8, r11
    r8 = t94;

    // 0x1428f8c0b: imul r8, r10
    r8 = t95;

    // 0x1428f8c0f: xor r9, r8
    r9 = t96;

    // 0x1428f8c1c: xor r10, r9
    r10 = t97;

    // 0x1428f8c29: mov r11, rdx
    r11 = v7820;

    // 0x1428f8c2c: xor r11, r9
    r11 = t98;

    // 0x1428f8c2f: imul r11, r9
    r11 = t99;

    // 0x1428f8c33: mov rcx, r11
    rcx = v7979;

    // 0x1428f8c36: shr rcx, 0x3c
    rcx = t100;

    // 0x1428f8c3a: mov r14, r11
    r14 = v7979;

    // 0x1428f8c3d: shr r14, 0x20
    r14 = t101;

    // 0x1428f8c41: shr r14, cl
    r14 = t102;

    // 0x1428f8c44: xor r14, r11
    r14 = t103;

    // 0x1428f8c47: imul r14, r9
    r14 = t104;

    // 0x1428f8c4b: xor r14, r8
    r14 = t105;

    // 0x1428f8c58: xor rcx, r14
    rcx = t106;

    // 0x1428f8c5e: mov rax, qword ptr [rbp - 0x198]
    rax = v2963;

    // 0x1428f8c77: or rcx, r10
    rcx = t107;

    // 0x1428f8c7a: sete r9b
    r9 = t108;

    // 0x1428f8c88: mov r11, rdx
    r11 = v7820;

    // 0x1428f8c8b: xor r11, r10
    r11 = t109;

    // 0x1428f8c8e: imul r11, r10
    r11 = t110;

    // 0x1428f8c92: mov rcx, r11
    rcx = v8083;

    // 0x1428f8c95: shr rcx, 0x3c
    rcx = t111;

    // 0x1428f8c99: mov r14, r11
    r14 = v8083;

    // 0x1428f8c9c: shr r14, 0x20
    r14 = t112;

    // 0x1428f8ca0: shr r14, cl
    r14 = t113;

    // 0x1428f8ca3: xor r14, r11
    r14 = t114;

    // 0x1428f8ca6: imul r14, r10
    r14 = t115;

    // 0x1428f8cad: xor r14, r8
    r14 = t116;

    // 0x1428f8cc0: sete r10b
    r10 = t117;

    // 0x1428f8cc4: mov r14, r10
    r14 = v8154;

    // 0x1428f8cd1: mov r11, rdx
    r11 = v7820;

    // 0x1428f8cd4: xor r11, r10
    r11 = t118;

    // 0x1428f8cd7: imul r11, r10
    r11 = t119;

    // 0x1428f8cdb: mov rcx, r11
    rcx = v8169;

    // 0x1428f8cde: shr rcx, 0x3c
    rcx = t120;

    // 0x1428f8ce2: mov r15, r11
    r15 = v8169;

    // 0x1428f8ce5: shr r15, 0x20
    r15 = t121;

    // 0x1428f8ce9: shr r15, cl
    r15 = t122;

    // 0x1428f8cf3: mov rdx, r14
    rdx = v8200;

    // 0x1428f8cfd: xor r15, r11
    r15 = t123;

    // 0x1428f8d00: imul r15, r10
    r15 = t124;

    // 0x1428f8d04: xor r15, r8
    r15 = t125;

    // 0x1428f8d0e: mov r9, r15
    r9 = v8231;

    // 0x1428f8d11: sub r9, r12
    r9 = t126;

    // 0x1428f8d14: sub r9, rdi
    r9 = v8251;

    // 0x1428f8d17: sub r9, rbx
    r9 = v8259;

    // 0x1428f8d24: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3308;

    // 0x1428f8d2b: mov r14, rsi
    r14 = v8277;

    // 0x1428f8d2e: xor r14, r11
    r14 = t127;

    // 0x1428f8d31: imul r14, r11
    r14 = t128;

    // 0x1428f8d35: mov rcx, r14
    rcx = v8288;

    // 0x1428f8d38: shr rcx, 0x3c
    rcx = t129;

    // 0x1428f8d3c: mov r10, r14
    r10 = v8288;

    // 0x1428f8d3f: shr r10, 0x20
    r10 = t130;

    // 0x1428f8d43: shr r10, cl
    r10 = t131;

    // 0x1428f8d50: add r8, r9
    r8 = t132;

    // 0x1428f8d53: xor r10, r14
    r10 = t133;

    // 0x1428f8d56: imul r10, r11
    r10 = t134;

    // 0x1428f8d64: mov r14, rsi
    r14 = v8277;

    // 0x1428f8d67: xor r14, r11
    r14 = t135;

    // 0x1428f8d6a: imul r14, r11
    r14 = t136;

    // 0x1428f8d6e: mov rcx, r14
    rcx = v8349;

    // 0x1428f8d71: shr rcx, 0x3c
    rcx = t137;

    // 0x1428f8d75: mov r9, r14
    r9 = v8349;

    // 0x1428f8d78: shr r9, 0x20
    r9 = t138;

    // 0x1428f8d7c: shr r9, cl
    r9 = t139;

    // 0x1428f8d7f: xor r9, r14
    r9 = t140;

    // 0x1428f8d82: imul r9, r11
    r9 = t141;

    // 0x1428f8d86: xor r10, r9
    r10 = t142;

    // 0x1428f8d93: mov r14, rsi
    r14 = v8277;

    // 0x1428f8d96: xor r14, r11
    r14 = t143;

    // 0x1428f8d99: imul r14, r11
    r14 = t144;

    // 0x1428f8d9d: mov rcx, r14
    rcx = v8407;

    // 0x1428f8da0: shr rcx, 0x3c
    rcx = t145;

    // 0x1428f8da4: mov r15, r14
    r15 = v8407;

    // 0x1428f8da7: shr r15, 0x20
    r15 = t146;

    // 0x1428f8dab: shr r15, cl
    r15 = t147;

    // 0x1428f8db8: xor rcx, r10
    rcx = t148;

    // 0x1428f8dbb: xor r15, r14
    r15 = t149;

    // 0x1428f8dbe: imul r15, r11
    r15 = t150;

    // 0x1428f8dc2: xor r15, r9
    r15 = t151;

    // 0x1428f8dcf: xor r10, r15
    r10 = t152;

    // 0x1428f8dd2: or r10, rcx
    r10 = t153;

    // 0x1428f8ddf: mov r14, rsi
    r14 = v8277;

    // 0x1428f8de2: xor r14, r11
    r14 = t154;

    // 0x1428f8de5: imul r14, r11
    r14 = t155;

    // 0x1428f8de9: mov rcx, r14
    rcx = v8490;

    // 0x1428f8dec: shr rcx, 0x3c
    rcx = t156;

    // 0x1428f8df0: mov r15, r14
    r15 = v8490;

    // 0x1428f8df3: shr r15, 0x20
    r15 = t157;

    // 0x1428f8df7: shr r15, cl
    r15 = t158;

    // 0x1428f8dfa: xor r15, r14
    r15 = t159;

    // 0x1428f8dfd: imul r15, r11
    r15 = t160;

    // 0x1428f8e01: xor r15, r9
    r15 = t161;

    // 0x1428f8e0e: xor rcx, r15
    rcx = t162;

    // 0x1428f8e17: or rcx, r10
    rcx = t163;

    // 0x1428f8e1a: sete dl
    rdx = t164;

    // 0x1428f8e27: mov r11, rsi
    r11 = v8277;

    // 0x1428f8e2a: xor r11, r10
    r11 = t165;

    // 0x1428f8e2d: imul r11, r10
    r11 = t166;

    // 0x1428f8e31: mov rcx, r11
    rcx = v8577;

    // 0x1428f8e34: shr rcx, 0x3c
    rcx = t167;

    // 0x1428f8e38: mov r14, r11
    r14 = v8577;

    // 0x1428f8e3b: shr r14, 0x20
    r14 = t168;

    // 0x1428f8e3f: shr r14, cl
    r14 = t169;

    // 0x1428f8e44: xor r14, r11
    r14 = t170;

    // 0x1428f8e47: imul r14, r10
    r14 = t171;

    // 0x1428f8e4b: xor r14, r9
    r14 = t172;

    // 0x1428f8e55: mov rcx, r14
    rcx = v8624;

    // 0x1428f8e58: sub rcx, r12
    rcx = t173;

    // 0x1428f8e5b: sub rcx, rdi
    rcx = v8644;

    // 0x1428f8e5e: sub rcx, rbx
    rcx = v8652;

    // 0x1428f8e61: sub rcx, r8
    rcx = v8660;

    // 0x1428f8e6e: add r9, rcx
    r9 = t174;

    // 0x1428f8e71: add r12, qword ptr [rbp - 0x208]
    r12 = t175;

    // 0x1428f8e78: add r12, rdi
    r12 = v8686;

    // 0x1428f8e7b: add r12, rbx
    r12 = v8694;

    // 0x1428f8e7e: add r12, r8
    r12 = v8702;

    // 0x1428f8e96: add r12, rcx
    r12 = t176;

    // 0x1428f8e99: add r12, r9
    r12 = v8735;

    // 0x1428f8eb0: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3256;

    // 0x1428f8eb7: sub r8, rdi
    r8 = t177;

    // 0x1428f8ec4: add rcx, r8
    rcx = t178;

    // 0x1428f8ec7: imul rcx, qword ptr [rbp - 0x140]
    rcx = t179;

    // 0x1428f8ed5: mov r12d, esi
    r12 = t180;

    // 0x1428f8ed8: and r12d, r9d
    r12 = t181;

    // 0x1428f8edb: mov r10d, esi
    r10 = t182;

    // 0x1428f8ede: and r10d, 0x1bd213e
    r10 = t183;

    // 0x1428f8ee5: add r10d, r10d
    r10 = t184;

    // 0x1428f8ee8: lea r13d, [rsi + 0x5bd213e]
    r13 = t185;

    // 0x1428f8eef: and r13d, r9d
    r13 = t186;

    // 0x1428f8ef2: neg r10d
    r10 = t187;

    // 0x1428f8ef5: add r10d, esi
    r10 = t188;

    // 0x1428f8ef8: add r10d, 0x5bd213e
    r10 = t189;

    // 0x1428f8eff: and r10d, r9d
    r10 = t190;

    // 0x1428f8f02: mov r11, rsi
    r11 = v8277;

    // 0x1428f8f05: shr r11, 0x1b
    r11 = t191;

    // 0x1428f8f09: mov ebx, r11d
    rbx = t192;

    // 0x1428f8f0c: and ebx, r9d
    rbx = t193;

    // 0x1428f8f0f: mov r14, rsi
    r14 = v8277;

    // 0x1428f8f12: shr r14, 0x1a
    r14 = t194;

    // 0x1428f8f16: and r14d, 0x101a7a3
    r14 = t195;

    // 0x1428f8f23: seta r15b
    r15 = t196;

    // 0x1428f8f2a: adc r11d, 0x80d3d1
    r11 = t197;

    // 0x1428f8f31: mov r12d, r11d
    r12 = t197;

    // 0x1428f8f34: sub r12d, r14d
    r12 = t198;

    // 0x1428f8f37: sub r12d, r15d
    r12 = t199;

    // 0x1428f8f3a: mov r13d, r12d
    r13 = t199;

    // 0x1428f8f3d: shl r12, 0x1b
    r12 = t200;

    // 0x1428f8f41: or r10, r12
    r10 = t201;

    // 0x1428f8f44: and r13d, r9d
    r13 = t202;

    // 0x1428f8f47: and r11d, r9d
    r11 = t203;

    // 0x1428f8f4a: mov r9, rsi
    r9 = v8277;

    // 0x1428f8f4d: shr r9, 0x36
    r9 = t204;

    // 0x1428f8f51: shr rsi, 0x35
    rsi = t205;

    // 0x1428f8f55: and esi, 0xee
    rsi = t206;

    // 0x1428f8f61: seta r12b
    r12 = t207;

    // 0x1428f8f68: add r14d, r15d
    r14 = t208;

    // 0x1428f8f6b: sete r13b
    r13 = t209;

    // 0x1428f8f6f: and r13d, r15d
    r13 = t210;

    // 0x1428f8f72: or r13d, r12d
    r13 = t211;

    // 0x1428f8f75: or r13d, esi
    r13 = t212;

    // 0x1428f8f7b: adc r9w, 0
    r9 = t213;

    // 0x1428f8f80: sub r9d, r13d
    r9 = t214;

    // 0x1428f8f8d: and r11, r10
    r11 = t215;

    // 0x1428f8f90: add r9d, 0x77
    r9 = t216;

    // 0x1428f8f94: shl r9, 0x36
    r9 = t217;

    // 0x1428f8f98: sub r11, rdi
    r11 = t218;

    // 0x1428f8f9b: sub r11, rcx
    r11 = t219;

    // 0x1428f8fa8: add r9, rax
    r9 = t220;

    // 0x1428f8fab: add r9, r11
    r9 = t221;

    // 0x1428f8fae: mov r10, r9
    r10 = v9156;

    // 0x1428f8fb1: mov r11, qword ptr [rbp - 0x190]
    r11 = v7621;

    // 0x1428f8fbc: sub r8, rcx
    r8 = t222;

    // 0x1428f8fbf: sub r8, r10
    r8 = v9172;

    // 0x1428f8fc2: add r8, rax
    r8 = t223;

    // 0x1428f8fc5: mov r12, r8
    r12 = v9188;

    // 0x1428f8fc8: add rcx, rdi
    rcx = t224;

    // 0x1428f8fcb: sub r9, r10
    r9 = v9156;

    // 0x1428f8fce: add rcx, r10
    rcx = v9198;

    // 0x1428f8fd1: mov rdi, r8
    rdi = v9188;

    // 0x1428f8fd4: mov rbx, qword ptr [rbp - 0x180]
    rbx = v7768;

    // 0x1428f8fdf: sub r9, rdi
    r9 = v9206;

    // 0x1428f8fe2: sub r12, rdi
    r12 = v9196;

    // 0x1428f8fe5: add rcx, rdi
    rcx = v9214;

    // 0x1428f8fe8: mov r10, qword ptr [rbp - 0x188]
    r10 = v7805;

    // 0x1428f8ff3: sub r12, r9
    r12 = v9238;

    // 0x1428f8ff6: add rcx, r9
    rcx = v9246;

    // 0x1428f9003: add r8, rcx
    r8 = t225;

    // 0x1428f9006: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v8200;

    // 0x1428f900d: or rdi, rdx
    rdi = v8606;

    // 0x1428f9010: mov rcx, rdi
    rcx = v9288;

    // 0x1428f9013: mov r15, rdi
    r15 = v9288;

    // 0x1428f901d: mov r14, qword ptr [rbp - 0x178]
    r14 = v8046;

    // 0x1428f9024: or rcx, r14
    rcx = v9310;

    // 0x1428f902b: add r8, r12
    r8 = v9278;

    // 0x1428f903f: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v2796;

    // 0x1428f9049: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3269;

    // 0x1428f904d: sub rdx, rdi
    rdx = t226;

    // 0x1428f905a: add r8, rdx
    r8 = t227;

    // 0x1428f905d: mov r9, qword ptr [rbp - 0x140]
    r9 = v7330;

    // 0x1428f9064: or r9, r10
    r9 = v9373;

    // 0x1428f9067: mov rdx, r10
    rdx = v9254;

    // 0x1428f906a: or r9, r11
    r9 = v9375;

    // 0x1428f906d: or r9, rbx
    r9 = v9384;

    // 0x1428f9070: or r9, rcx
    r9 = v9391;

    // 0x1428f9080: imul r8, r9
    r8 = t228;

    // 0x1428f9084: add rcx, r8
    rcx = t229;

    // 0x1428f9097: mov rax, qword ptr [rbp - 0xe0]
    rax = v3682;

    // 0x1428f909e: add ecx, eax
    rcx = t230;

    // 0x1428f90a0: add ecx, 0x99b423b1
    rcx = t231;

    // 0x1428f90b0: imul r10, rcx
    r10 = t232;

    // 0x1428f90b4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3295;

    // 0x1428f90b8: sub r10, rsi
    r10 = t233;

    // 0x1428f90c5: mov r13, qword ptr [rbp - 0x20]
    r13 = v3526;

    // 0x1428f90c9: mov r11, r13
    r11 = v9485;

    // 0x1428f90cc: xor r11, rdi
    r11 = t234;

    // 0x1428f90cf: imul r11, rdi
    r11 = t235;

    // 0x1428f90d3: mov rcx, r11
    rcx = v9496;

    // 0x1428f90d6: shr rcx, 0x3c
    rcx = t236;

    // 0x1428f90da: mov r8, r11
    r8 = v9496;

    // 0x1428f90dd: shr r8, 0x20
    r8 = t237;

    // 0x1428f90e1: shr r8, cl
    r8 = t238;

    // 0x1428f90e8: add r10, rsi
    r10 = v9473;

    // 0x1428f90eb: xor r8, r11
    r8 = t239;

    // 0x1428f90ee: imul r8, rdi
    r8 = t240;

    // 0x1428f90fc: mov r11, r13
    r11 = v9485;

    // 0x1428f90ff: xor r11, rdi
    r11 = t241;

    // 0x1428f9102: imul r11, rdi
    r11 = t242;

    // 0x1428f9106: mov rcx, r11
    rcx = v9559;

    // 0x1428f9109: mov r13, r11
    r13 = v9559;

    // 0x1428f910c: shr rcx, 0x3c
    rcx = t243;

    // 0x1428f9110: shr r11, 0x20
    r11 = t244;

    // 0x1428f9114: shr r11, cl
    r11 = t245;

    // 0x1428f9117: xor r11, r13
    r11 = t246;

    // 0x1428f911a: imul r11, rdi
    r11 = t247;

    // 0x1428f911e: mov esi, r11d
    rsi = t248;

    // 0x1428f9121: xor esi, r8d
    rsi = t249;

    // 0x1428f9124: mov ecx, esi
    rcx = t249;

    // 0x1428f9126: mov r13, rsi
    r13 = v9603;

    // 0x1428f9129: xor ecx, 0x643272b8
    rcx = t250;

    // 0x1428f912f: add ecx, eax
    rcx = t251;

    // 0x1428f9131: add ecx, 0x7e47fedf
    rcx = t252;

    // 0x1428f9141: imul rdi, rcx
    rdi = t253;

    // 0x1428f9145: sub rdi, r10
    rdi = t254;

    // 0x1428f914c: add rdi, r10
    rdi = v9529;

    // 0x1428f9160: mov r10, r12
    r10 = v9344;

    // 0x1428f9166: mov r15, qword ptr [rbp - 0x108]
    r15 = v3334;

    // 0x1428f916d: sub r15, rcx
    r15 = t255;

    // 0x1428f917a: add rdi, r15
    rdi = t256;

    // 0x1428f917d: imul rdi, r9
    rdi = t257;

    // 0x1428f918e: add r9, rdi
    r9 = v9708;

    // 0x1428f91a3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2827;

    // 0x1428f91a7: or rdi, rdx
    rdi = v9754;

    // 0x1428f91aa: or rdi, rcx
    rdi = v9756;

    // 0x1428f91ad: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3347;

    // 0x1428f91b4: mov rax, qword ptr [rbp - 0x78]
    rax = v4743;

    // 0x1428f91b8: sub rcx, rax
    rcx = v9770;

    // 0x1428f91bb: or rdi, rbx
    rdi = v9763;

    // 0x1428f91c2: add rdi, rax
    rdi = v9772;

    // 0x1428f91c5: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6835;

    // 0x1428f91cc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6784;

    // 0x1428f91da: mov rdx, rcx
    rdx = v9801;

    // 0x1428f91ec: mov rax, qword ptr [rbp - 0x10]
    rax = v6745;

    // 0x1428f9229: or rsi, rax
    rsi = v9950;

    // 0x1428f923a: sub rax, rdi
    rax = v9966;

    // 0x1428f9241: add rax, rdi
    rax = v9793;

    // 0x1428f924b: xor r11, r8
    r11 = t258;

    // 0x1428f9258: xor rax, r11
    rax = t259;

    // 0x1428f9265: add r14, rax
    r14 = t260;

    // 0x1428f9272: xor rax, r11
    rax = t261;

    // 0x1428f927f: add r8, rax
    r8 = t262;

    // 0x1428f9282: mov eax, r11d
    rax = t263;

    // 0x1428f9285: xor al, 0x34
    rax = t264;

    // 0x1428f9287: add al, 0x7a
    rax = t265;

    // 0x1428f9289: mov ecx, r11d
    rcx = t266;

    // 0x1428f9293: xor cl, 0xf6
    rcx = t267;

    // 0x1428f9296: add cl, 0x9c
    rcx = t268;

    // 0x1428f9299: mov r15, qword ptr [rbp - 0x88]
    r15 = v3557;

    // 0x1428f92a0: lea edi, [rcx + r15]
    rdi = t269;

    // 0x1428f92a4: mov esi, edi
    rsi = t269;

    // 0x1428f92a6: lea edx, [rdi + rax]
    rdx = t270;

    // 0x1428f92a9: or dil, al
    rdi = t271;

    // 0x1428f92ac: mov r9d, edx
    r9 = t270;

    // 0x1428f92af: sub dl, dil
    rdx = t272;

    // 0x1428f92b8: mov edi, r11d
    rdi = t273;

    // 0x1428f92bb: xor dil, 0x15
    rdi = t274;

    // 0x1428f92bf: add dil, bl
    rdi = t275;

    // 0x1428f92c2: add dil, 0x89
    rdi = t276;

    // 0x1428f92cd: mov edi, r13d
    rdi = t249;

    // 0x1428f92d0: xor edi, 0x269489b5
    rdi = t277;

    // 0x1428f92e4: mov ebx, r14d
    rbx = t278;

    // 0x1428f92ec: and ebx, edi
    rbx = t279;

    // 0x1428f92f1: mov r10d, r14d
    r10 = t280;

    // 0x1428f92f9: and r10d, ebx
    r10 = t281;

    // 0x1428f9303: xor r13d, 0x3547ff9d
    r13 = t282;

    // 0x1428f9312: mov r10d, r8d
    r10 = t283;

    // 0x1428f9315: and r10d, edi
    r10 = t284;

    // 0x1428f931c: mov r12d, r8d
    r12 = t285;

    // 0x1428f931f: and r12d, ebx
    r12 = t286;

    // 0x1428f9322: and sil, 0x1f
    rsi = t287;

    // 0x1428f9326: and r9b, 0x1f
    r9 = t288;

    // 0x1428f932a: shr al, 5
    rax = t289;

    // 0x1428f932d: shr cl, 5
    rcx = t290;

    // 0x1428f9333: adc cl, 0
    rcx = t291;

    // 0x1428f9336: mov ebx, ecx
    rbx = t292;

    // 0x1428f9338: or bl, al
    rbx = t293;

    // 0x1428f933d: adc cl, al
    rcx = t294;

    // 0x1428f933f: and dl, 0x1f
    rdx = t295;

    // 0x1428f9345: sbb cl, bl
    rcx = t296;

    // 0x1428f9347: shl cl, 5
    rcx = t297;

    // 0x1428f934a: or cl, dl
    rcx = t298;

    // 0x1428f934c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3808;

    // 0x1428f9356: mov rcx, rsi
    rcx = v10397;

    // 0x1428f9383: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3759;

    // 0x1428f945c: mov eax, dword ptr [rbp - 0x20]
    rax = t284;

    // 0x1428f945f: shr eax, 0xf
    rax = t299;

    // 0x1428f948e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10232;

    // 0x1428f9492: lea edx, [rcx - 0x13f13cef]
    rdx = t300;

    // 0x1428f9498: lea r11d, [rcx + rax]
    r11 = t282;

    // 0x1428f949c: add r11d, 0xec0ec311
    r11 = t301;

    // 0x1428f94a3: mov r8d, r11d
    r8 = t301;

    // 0x1428f94a6: and r8d, edi
    r8 = t302;

    // 0x1428f94af: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10001;

    // 0x1428f94b6: xor cl, 0x63
    rcx = t303;

    // 0x1428f94b9: add cl, 0x15
    rcx = t304;

    // 0x1428f94bf: mov r12d, edx
    r12 = t300;

    // 0x1428f94c2: mov edi, edx
    rdi = t300;

    // 0x1428f94c4: shr r12d, 0xb
    r12 = t305;

    // 0x1428f94da: seta cl
    rcx = t306;

    // 0x1428f94dd: add r12d, ecx
    r12 = t307;

    // 0x1428f94e0: add eax, r12d
    rax = t307;

    // 0x1428f94e7: mov esi, eax
    rsi = t307;

    // 0x1428f94e9: and esi, r9d
    rsi = t308;

    // 0x1428f94f0: mov r9d, eax
    r9 = t307;

    // 0x1428f94f3: shl r9d, 0xb
    r9 = t309;

    // 0x1428f94f7: or r9d, r8d
    r9 = t310;

    // 0x1428f94fa: shr edi, 0x16
    rdi = t311;

    // 0x1428f9508: seta al
    rax = t312;

    // 0x1428f9514: sete sil
    rsi = t313;

    // 0x1428f9518: and esi, ecx
    rsi = t314;

    // 0x1428f951a: or esi, eax
    rsi = t315;

    // 0x1428f951c: mov edi, dword ptr [rbp - 0x20]
    rdi = t299;

    // 0x1428f9523: mov rax, qword ptr [rbp - 0x30]
    rax = v10038;

    // 0x1428f9527: shr rax, 0x1e
    rax = t316;

    // 0x1428f952e: mov r8, rax
    r8 = v11184;

    // 0x1428f9575: add edx, dword ptr [rbp - 0xa0]
    rdx = t311;

    // 0x1428f957f: add edx, r10d
    rdx = t311;

    // 0x1428f9582: add edx, esi
    rdx = t317;

    // 0x1428f958b: mov eax, edx
    rax = t317;

    // 0x1428f958d: shl eax, 0x16
    rax = t318;

    // 0x1428f9595: and r9d, ecx
    r9 = t319;

    // 0x1428f9598: or r9d, eax
    r9 = t320;

    // 0x1428f959b: mov cl, byte ptr [rbp - 0x10]
    rcx = t321;

    // 0x1428f959e: shr r9d, cl
    r9 = t322;

    // 0x1428f95a5: lea r8d, [r9 + r11]
    r8 = t323;

    // 0x1428f95a9: and r11d, r9d
    r11 = t324;

    // 0x1428f95ac: add r11d, r11d
    r11 = t325;

    // 0x1428f95b3: sub r8d, r11d
    r8 = t326;

    // 0x1428f95b6: mov rax, qword ptr [rbp - 0x110]
    rax = v10001;

    // 0x1428f95bd: mov ecx, eax
    rcx = t327;

    // 0x1428f95bf: xor cl, 0xd9
    rcx = t328;

    // 0x1428f95c2: add cl, 0xc1
    rcx = t329;

    // 0x1428f95ca: shl edx, cl
    rdx = t330;

    // 0x1428f95cc: mov eax, edx
    rax = t330;

    // 0x1428f95ce: mov r11d, edx
    r11 = t330;

    // 0x1428f95d1: and eax, 0x1f
    rax = t331;

    // 0x1428f95da: mov ecx, r8d
    rcx = t326;

    // 0x1428f95dd: and ecx, 0x1f
    rcx = t332;

    // 0x1428f95e0: mov ebx, ecx
    rbx = t332;

    // 0x1428f95e2: mov r14d, ecx
    r14 = t332;

    // 0x1428f95e5: imul ebx, eax
    rbx = t333;

    // 0x1428f95e8: mov edi, r8d
    rdi = t326;

    // 0x1428f95eb: shr edi, 5
    rdi = t334;

    // 0x1428f95ee: and edi, 0x1f
    rdi = t335;

    // 0x1428f95f1: mov edx, edi
    rdx = t335;

    // 0x1428f95f3: imul edx, eax
    rdx = t336;

    // 0x1428f95f9: mov eax, edx
    rax = t336;

    // 0x1428f95fb: shl eax, 5
    rax = t337;

    // 0x1428f95fe: mov ecx, r11d
    rcx = t330;

    // 0x1428f9601: shr ecx, 5
    rcx = t338;

    // 0x1428f9604: and ecx, 0x1f
    rcx = t339;

    // 0x1428f9607: mov r9d, r14d
    r9 = t332;

    // 0x1428f960a: imul r9d, ecx
    r9 = t340;

    // 0x1428f9611: mov esi, r9d
    rsi = t340;

    // 0x1428f9614: mov r15, r9
    r15 = v11576;

    // 0x1428f9617: shl esi, 5
    rsi = t341;

    // 0x1428f961a: add esi, ebx
    rsi = t342;

    // 0x1428f961c: mov r10d, esi
    r10 = t342;

    // 0x1428f961f: add esi, eax
    rsi = t343;

    // 0x1428f9621: mov r13d, esi
    r13 = t343;

    // 0x1428f9624: and esi, r8d
    rsi = t344;

    // 0x1428f9627: add esi, esi
    rsi = t345;

    // 0x1428f9629: mov eax, r8d
    rax = t326;

    // 0x1428f962c: sub eax, esi
    rax = t346;

    // 0x1428f9639: mov eax, r11d
    rax = t330;

    // 0x1428f963c: shr eax, 0xa
    rax = t347;

    // 0x1428f963f: and eax, 0x1f
    rax = t348;

    // 0x1428f9646: mov edx, r14d
    rdx = t332;

    // 0x1428f9649: imul edx, eax
    rdx = t349;

    // 0x1428f9653: mov r12d, eax
    r12 = t348;

    // 0x1428f9662: mov eax, edi
    rax = t335;

    // 0x1428f9664: imul eax, ecx
    rax = t350;

    // 0x1428f966e: mov ecx, r11d
    rcx = t330;

    // 0x1428f9671: shr ecx, 0xf
    rcx = t351;

    // 0x1428f9674: and ecx, 0x1f
    rcx = t352;

    // 0x1428f967a: mov r11d, r14d
    r11 = t332;

    // 0x1428f967d: imul r11d, ecx
    r11 = t353;

    // 0x1428f9685: shl r11d, 5
    r11 = t354;

    // 0x1428f9689: lea r14d, [rax + rdx]
    r14 = t355;

    // 0x1428f968d: add r14d, r11d
    r14 = t356;

    // 0x1428f9690: mov eax, edi
    rax = t335;

    // 0x1428f9692: imul eax, r12d
    rax = t357;

    // 0x1428f969a: mov ecx, eax
    rcx = t357;

    // 0x1428f969c: shl ecx, 5
    rcx = t358;

    // 0x1428f96a6: shr r15d, 5
    r15 = t359;

    // 0x1428f96b1: add r14d, ecx
    r14 = t360;

    // 0x1428f96b4: add r14d, r15d
    r14 = t361;

    // 0x1428f96b7: mov r15, qword ptr [rbp - 0x10]
    r15 = v11391;

    // 0x1428f96bb: mov esi, r15d
    rsi = t322;

    // 0x1428f96c3: and esi, ecx
    rsi = t362;

    // 0x1428f96c5: mov eax, dword ptr [rbp - 0x30]
    rax = t323;

    // 0x1428f96c8: and eax, ecx
    rax = t363;

    // 0x1428f96ca: mov r9d, r8d
    r9 = t326;

    // 0x1428f96cd: and r9d, ecx
    r9 = t364;

    // 0x1428f96db: and r10d, ecx
    r10 = t365;

    // 0x1428f96de: and r13d, ecx
    r13 = t366;

    // 0x1428f96e1: mov edi, dword ptr [rbp - 4]
    rdi = t336;

    // 0x1428f96e4: shr edi, 5
    rdi = t367;

    // 0x1428f96ea: add r14d, edi
    r14 = t368;

    // 0x1428f96f3: seta cl
    rcx = t369;

    // 0x1428f96fc: add r14d, ecx
    r14 = t370;

    // 0x1428f9705: mov ebx, r13d
    rbx = t366;

    // 0x1428f9708: seta cl
    rcx = t371;

    // 0x1428f970b: mov r10d, ecx
    r10 = t372;

    // 0x1428f9714: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10952;

    // 0x1428f9718: shr edx, 0xa
    rdx = t373;

    // 0x1428f971b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11047;

    // 0x1428f971f: lea edx, [rdx + rcx*2]
    rdx = t374;

    // 0x1428f9722: mov r13d, r15d
    r13 = t322;

    // 0x1428f9725: shr r13d, 0xa
    r13 = t375;

    // 0x1428f9729: and r13d, edx
    r13 = t376;

    // 0x1428f9733: add r14d, r10d
    r14 = t377;

    // 0x1428f9736: mov edx, r9d
    rdx = t364;

    // 0x1428f9739: shr edx, 0xa
    rdx = t378;

    // 0x1428f973c: mov r10d, r15d
    r10 = t322;

    // 0x1428f973f: shr r10d, 0xb
    r10 = t379;

    // 0x1428f9743: mov edi, r10d
    rdi = t379;

    // 0x1428f9746: and edi, r12d
    rdi = t380;

    // 0x1428f974f: add r10d, ecx
    r10 = t381;

    // 0x1428f9757: seta dil
    rdi = t382;

    // 0x1428f9767: seta cl
    rcx = t383;

    // 0x1428f9770: add r10d, edi
    r10 = t384;

    // 0x1428f9773: mov eax, r10d
    rax = t384;

    // 0x1428f9776: sub r10d, r13d
    r10 = t385;

    // 0x1428f9779: sub r10d, ecx
    r10 = t386;

    // 0x1428f977c: lea ecx, [rdx + r10*2]
    rcx = t387;

    // 0x1428f9780: mov r13, r10
    r13 = v12185;

    // 0x1428f9789: and ecx, 0x1f
    rcx = t388;

    // 0x1428f9792: mov edx, ecx
    rdx = t388;

    // 0x1428f9794: mov edi, dword ptr [rbp - 0x98]
    rdi = t331;

    // 0x1428f979a: imul edx, edi
    rdx = t389;

    // 0x1428f97a0: mov esi, ecx
    rsi = t388;

    // 0x1428f97a2: imul esi, dword ptr [rbp - 0x38]
    rsi = t390;

    // 0x1428f97aa: mov ecx, esi
    rcx = t390;

    // 0x1428f97ac: shl ecx, 5
    rcx = t391;

    // 0x1428f97af: add ecx, edx
    rcx = t392;

    // 0x1428f97b8: add r14d, ecx
    r14 = t393;

    // 0x1428f97bb: mov ecx, r13d
    rcx = t386;

    // 0x1428f97be: shr ecx, 4
    rcx = t394;

    // 0x1428f97c1: and ecx, 0x1f
    rcx = t395;

    // 0x1428f97c7: imul ecx, edi
    rcx = t396;

    // 0x1428f97ca: mov edx, ecx
    rdx = t396;

    // 0x1428f97cc: mov r10, rcx
    r10 = v12319;

    // 0x1428f97cf: shl edx, 5
    rdx = t397;

    // 0x1428f97d9: add r14d, edx
    r14 = t398;

    // 0x1428f97dc: mov edx, r14d
    rdx = t398;

    // 0x1428f97df: shl r14d, 0xa
    r14 = t399;

    // 0x1428f97e3: or r14d, ebx
    r14 = t400;

    // 0x1428f97e6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11641;

    // 0x1428f97ea: add ecx, r14d
    rcx = t401;

    // 0x1428f97f1: add r14d, r8d
    r14 = t402;

    // 0x1428f97fa: and eax, r8d
    rax = t403;

    // 0x1428f9803: mov eax, r13d
    rax = t386;

    // 0x1428f9806: and eax, r8d
    rax = t404;

    // 0x1428f9815: and edx, eax
    rdx = t405;

    // 0x1428f981d: and ecx, r8d
    rcx = t406;

    // 0x1428f9827: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10001;

    // 0x1428f982e: mov ebx, esi
    rbx = t407;

    // 0x1428f9830: xor bl, 0x2c
    rbx = t408;

    // 0x1428f9833: add bl, 0x50
    rbx = t409;

    // 0x1428f983c: and r14d, r8d
    r14 = t410;

    // 0x1428f9845: seta sil
    rsi = t411;

    // 0x1428f984f: add r13d, esi
    r13 = t412;

    // 0x1428f985c: seta al
    rax = t413;

    // 0x1428f9865: mov ecx, dword ptr [rbp - 0xc8]
    rcx = t330;

    // 0x1428f986b: mov eax, ecx
    rax = t330;

    // 0x1428f986d: shr eax, 0x14
    rax = t414;

    // 0x1428f9870: and eax, 0x1f
    rax = t415;

    // 0x1428f9873: mov edi, dword ptr [rbp - 0x70]
    rdi = t332;

    // 0x1428f9876: mov esi, edi
    rsi = t332;

    // 0x1428f9878: imul esi, eax
    rsi = t416;

    // 0x1428f987b: mov r12, rsi
    r12 = v12603;

    // 0x1428f9885: mov r8d, eax
    r8 = t415;

    // 0x1428f988e: mov eax, dword ptr [rbp - 0xd0]
    rax = t335;

    // 0x1428f9894: mov esi, eax
    rsi = t335;

    // 0x1428f9896: mov ebx, dword ptr [rbp - 0x24]
    rbx = t352;

    // 0x1428f9899: imul esi, ebx
    rsi = t417;

    // 0x1428f98a3: mov r14d, eax
    r14 = t335;

    // 0x1428f98a6: imul r14d, r8d
    r14 = t418;

    // 0x1428f98b1: mov eax, r14d
    rax = t418;

    // 0x1428f98b4: shl eax, 5
    rax = t419;

    // 0x1428f98bd: lea r15d, [rsi + r12]
    r15 = t420;

    // 0x1428f98c1: add r15d, eax
    r15 = t421;

    // 0x1428f98c4: mov eax, ecx
    rax = t330;

    // 0x1428f98c6: shr eax, 0x19
    rax = t422;

    // 0x1428f98c9: and eax, 0x1f
    rax = t423;

    // 0x1428f98d2: mov ecx, edi
    rcx = t332;

    // 0x1428f98d4: imul ecx, eax
    rcx = t424;

    // 0x1428f98dd: shl ecx, 5
    rcx = t425;

    // 0x1428f98e7: mov rax, qword ptr [rbp - 0x68]
    rax = v11806;

    // 0x1428f98eb: shr eax, 5
    rax = t426;

    // 0x1428f98f2: add eax, ecx
    rax = t427;

    // 0x1428f98f4: add r15d, eax
    r15 = t428;

    // 0x1428f98f7: shr edx, 1
    rdx = t429;

    // 0x1428f98ff: mov eax, dword ptr [rbp - 0x20]
    rax = t353;

    // 0x1428f9902: shr eax, 5
    rax = t430;

    // 0x1428f9908: add r15d, eax
    r15 = t431;

    // 0x1428f990b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11695;

    // 0x1428f9912: add r11d, edx
    r11 = t432;

    // 0x1428f9915: mov eax, r11d
    rax = t432;

    // 0x1428f991d: and eax, esi
    rax = t433;

    // 0x1428f9924: seta cl
    rcx = t434;

    // 0x1428f992d: add r11d, dword ptr [rbp - 0x88]
    r11 = t435;

    // 0x1428f9934: add r15d, ecx
    r15 = t436;

    // 0x1428f9937: and r11d, esi
    r11 = t437;

    // 0x1428f9941: mov r12d, dword ptr [rbp - 0xc0]
    r12 = t388;

    // 0x1428f9948: mov edx, r12d
    rdx = t388;

    // 0x1428f994b: mov ecx, dword ptr [rbp - 0xd8]
    rcx = t348;

    // 0x1428f9951: imul edx, ecx
    rdx = t438;

    // 0x1428f9961: seta dil
    rdi = t439;

    // 0x1428f996b: mov r11d, dword ptr [rbp - 0x14]
    r11 = t395;

    // 0x1428f996f: mov edi, r11d
    rdi = t395;

    // 0x1428f9972: imul edi, dword ptr [rbp - 0x38]
    rdi = t440;

    // 0x1428f997d: imul r11d, ecx
    r11 = t441;

    // 0x1428f9988: shl r11d, 5
    r11 = t442;

    // 0x1428f998c: mov rax, qword ptr [rbp - 0x30]
    rax = v12239;

    // 0x1428f9990: shr eax, 5
    rax = t443;

    // 0x1428f9997: imul r12d, ebx
    r12 = t444;

    // 0x1428f999b: mov eax, r12d
    rax = t444;

    // 0x1428f999e: shl eax, 5
    rax = t445;

    // 0x1428f99a8: shr r10d, 5
    r10 = t446;

    // 0x1428f99b0: mov r13, qword ptr [rbp - 0x210]
    r13 = v12265;

    // 0x1428f99b7: mov eax, r13d
    rax = t392;

    // 0x1428f99bf: and eax, ecx
    rax = t447;

    // 0x1428f99c7: seta dl
    rdx = t448;

    // 0x1428f99d0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12328;

    // 0x1428f99d7: lea r14d, [rdx + r13]
    r14 = t449;

    // 0x1428f99db: and r14d, ecx
    r14 = t450;

    // 0x1428f99e4: seta cl
    rcx = t451;

    // 0x1428f99ea: mov rax, qword ptr [rbp - 0x58]
    rax = v11069;

    // 0x1428f99ee: shr eax, 0xa
    rax = t452;

    // 0x1428f99f1: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v11341;

    // 0x1428f99f8: lea eax, [rax + rbx*2]
    rax = t453;

    // 0x1428f99fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11391;

    // 0x1428f99ff: mov r8d, ecx
    r8 = t322;

    // 0x1428f9a02: shr ecx, 0x15
    rcx = t454;

    // 0x1428f9a05: and ecx, eax
    rcx = t455;

    // 0x1428f9a0b: mov r9, qword ptr [rbp - 0x100]
    r9 = v12424;

    // 0x1428f9a12: mov r10d, r9d
    r10 = t404;

    // 0x1428f9a15: shr r10d, 9
    r10 = t456;

    // 0x1428f9a19: shr r8d, 0x16
    r8 = t457;

    // 0x1428f9a1f: mov esi, dword ptr [rbp - 0x1f0]
    rsi = t403;

    // 0x1428f9a2c: seta al
    rax = t458;

    // 0x1428f9a2f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11047;

    // 0x1428f9a33: mov edi, dword ptr [rbp - 0x1f8]
    rdi = t459;

    // 0x1428f9a39: add edx, edi
    rdx = t460;

    // 0x1428f9a43: sete cl
    rcx = t461;

    // 0x1428f9a46: and ecx, edi
    rcx = t462;

    // 0x1428f9a48: or ecx, eax
    rcx = t463;

    // 0x1428f9a50: seta dl
    rdx = t464;

    // 0x1428f9a53: mov eax, dword ptr [rbp - 0x11c]
    rax = t376;

    // 0x1428f9a59: mov esi, dword ptr [rbp - 0x118]
    rsi = t465;

    // 0x1428f9a5f: add eax, esi
    rax = t466;

    // 0x1428f9a61: neg eax
    rax = t467;

    // 0x1428f9a63: mov edi, eax
    rdi = t467;

    // 0x1428f9a6d: sete al
    rax = t468;

    // 0x1428f9a70: and eax, esi
    rax = t469;

    // 0x1428f9a72: or eax, edx
    rax = t470;

    // 0x1428f9a74: add eax, dword ptr [rbp - 0x10]
    rax = t471;

    // 0x1428f9a77: add r8d, ebx
    r8 = t472;

    // 0x1428f9a7a: add r8d, ecx
    r8 = t473;

    // 0x1428f9a7d: sub r8d, eax
    r8 = t474;

    // 0x1428f9a84: mov rax, qword ptr [rbp - 0x1b0]
    rax = v11843;

    // 0x1428f9a8b: add eax, dword ptr [rbp - 0x138]
    rax = t475;

    // 0x1428f9a91: add eax, dword ptr [rbp - 4]
    rax = t476;

    // 0x1428f9a94: add eax, dword ptr [rbp - 0x150]
    rax = t477;

    // 0x1428f9a9a: add eax, dword ptr [rbp - 0x1b8]
    rax = t478;

    // 0x1428f9aa0: add eax, r13d
    rax = t479;

    // 0x1428f9aa3: add eax, dword ptr [rbp - 0x90]
    rax = t480;

    // 0x1428f9aa9: mov rdx, rax
    rdx = v13439;

    // 0x1428f9aac: lea ecx, [r10 + r8*4]
    rcx = t481;

    // 0x1428f9ab0: and ecx, 0x1f
    rcx = t482;

    // 0x1428f9ab6: mov edi, ecx
    rdi = t482;

    // 0x1428f9ab8: mov ebx, dword ptr [rbp - 0x98]
    rbx = t331;

    // 0x1428f9abe: imul edi, ebx
    rdi = t483;

    // 0x1428f9acd: and edx, eax
    rdx = t484;

    // 0x1428f9acf: mov eax, ecx
    rax = t482;

    // 0x1428f9ad1: imul eax, dword ptr [rbp - 0x38]
    rax = t485;

    // 0x1428f9ad8: shl eax, 5
    rax = t486;

    // 0x1428f9adb: mov r13, rax
    r13 = v13512;

    // 0x1428f9aeb: seta al
    rax = t487;

    // 0x1428f9aee: mov edx, eax
    rdx = t488;

    // 0x1428f9af6: mov ecx, r8d
    rcx = t474;

    // 0x1428f9af9: shr ecx, 3
    rcx = t489;

    // 0x1428f9afc: and ecx, 0x1f
    rcx = t490;

    // 0x1428f9b02: imul ecx, ebx
    rcx = t491;

    // 0x1428f9b05: mov eax, ecx
    rax = t491;

    // 0x1428f9b07: shl eax, 5
    rax = t492;

    // 0x1428f9b0a: mov r10, rax
    r10 = v13592;

    // 0x1428f9b16: mov esi, dword ptr [rbp - 0x1f4]
    rsi = t405;

    // 0x1428f9b23: seta al
    rax = t493;

    // 0x1428f9b26: mov r14, rax
    r14 = v13629;

    // 0x1428f9b30: add r15d, dword ptr [rbp - 0xe0]
    r15 = t494;

    // 0x1428f9b37: mov rax, qword ptr [rbp - 0x88]
    rax = v12963;

    // 0x1428f9b3e: mov r8, qword ptr [rbp - 0x168]
    r8 = v12919;

    // 0x1428f9b45: lea ebx, [r8 + rax]
    rbx = t495;

    // 0x1428f9b49: add ebx, r11d
    rbx = t496;

    // 0x1428f9b4c: add ebx, r15d
    rbx = t497;

    // 0x1428f9b4f: mov rax, qword ptr [rbp - 0xb0]
    rax = v13027;

    // 0x1428f9b56: mov r8, qword ptr [rbp - 0x30]
    r8 = v13001;

    // 0x1428f9b5a: add r8d, eax
    r8 = t498;

    // 0x1428f9b64: mov rax, qword ptr [rbp - 0x78]
    rax = v13046;

    // 0x1428f9b68: add eax, r8d
    rax = t499;

    // 0x1428f9b6b: add ebx, eax
    rbx = t500;

    // 0x1428f9b6d: add ebx, dword ptr [rbp - 0xe8]
    rbx = t501;

    // 0x1428f9b73: add ebx, dword ptr [rbp - 0x80]
    rbx = t502;

    // 0x1428f9b76: add ebx, edx
    rbx = t503;

    // 0x1428f9b78: lea eax, [r14 + rdi]
    rax = t504;

    // 0x1428f9b82: add ebx, eax
    rbx = t505;

    // 0x1428f9b84: lea eax, [r10 + r13]
    rax = t506;

    // 0x1428f9b8e: add ebx, eax
    rbx = t507;

    // 0x1428f9b90: mov eax, ebx
    rax = t507;

    // 0x1428f9b92: shl eax, 9
    rax = t508;

    // 0x1428f9b95: add eax, dword ptr [rbp - 0x114]
    rax = t509;

    // 0x1428f9b9b: mov r14d, ebx
    r14 = t507;

    // 0x1428f9b9e: shl ebx, 0xa
    rbx = t510;

    // 0x1428f9ba1: or ebx, esi
    rbx = t511;

    // 0x1428f9ba3: and ebx, dword ptr [rbp - 0xf8]
    rbx = t512;

    // 0x1428f9bae: and r14d, esi
    r14 = t513;

    // 0x1428f9bb8: mov edi, dword ptr [rbp - 0x1fc]
    rdi = t514;

    // 0x1428f9bbe: add ebx, edi
    rbx = t515;

    // 0x1428f9bc0: mov r10, qword ptr [rbp - 0x60]
    r10 = v12535;

    // 0x1428f9bc4: lea esi, [rax + r10]
    rsi = t516;

    // 0x1428f9bc8: sub r10d, ebx
    r10 = t517;

    // 0x1428f9bcb: add r10d, eax
    r10 = t518;

    // 0x1428f9bd2: mov edx, r10d
    rdx = t518;

    // 0x1428f9bdb: and edx, r13d
    rdx = t519;

    // 0x1428f9bde: mov r8, rdx
    r8 = v13900;

    // 0x1428f9be8: shl r10d, 0xb
    r10 = t520;

    // 0x1428f9bec: add r10d, dword ptr [rbp - 0xf0]
    r10 = t521;

    // 0x1428f9bf3: and esi, r13d
    rsi = t522;

    // 0x1428f9bfc: seta dl
    rdx = t523;

    // 0x1428f9bff: mov r9d, dword ptr [rbp - 0x148]
    r9 = t524;

    // 0x1428f9c06: add eax, r9d
    rax = t525;

    // 0x1428f9c13: sete al
    rax = t526;

    // 0x1428f9c16: and eax, r9d
    rax = t527;

    // 0x1428f9c19: or eax, edx
    rax = t528;

    // 0x1428f9c27: seta al
    rax = t529;

    // 0x1428f9c35: sete dl
    rdx = t530;

    // 0x1428f9c38: and edx, edi
    rdx = t531;

    // 0x1428f9c3a: or edx, eax
    rdx = t532;

    // 0x1428f9c42: mov eax, dword ptr [rbp - 0xc8]
    rax = t330;

    // 0x1428f9c48: shr eax, 0x1e
    rax = t533;

    // 0x1428f9c4b: imul eax, dword ptr [rbp - 0x70]
    rax = t534;

    // 0x1428f9c4f: mov edx, dword ptr [rbp - 0x120]
    rdx = t423;

    // 0x1428f9c55: imul edx, dword ptr [rbp - 0xd0]
    rdx = t535;

    // 0x1428f9c5c: add edx, eax
    rdx = t536;

    // 0x1428f9c5e: mov eax, dword ptr [rbp - 0x128]
    rax = t424;

    // 0x1428f9c64: shr eax, 5
    rax = t537;

    // 0x1428f9c67: add eax, edx
    rax = t538;

    // 0x1428f9c69: mov edx, eax
    rdx = t538;

    // 0x1428f9c6b: mov eax, dword ptr [rbp - 0x12c]
    rax = t418;

    // 0x1428f9c71: shr eax, 5
    rax = t539;

    // 0x1428f9c74: add eax, edx
    rax = t540;

    // 0x1428f9c76: mov r9d, eax
    r9 = t540;

    // 0x1428f9c79: mov eax, r14d
    rax = t513;

    // 0x1428f9c7c: shr eax, 2
    rax = t541;

    // 0x1428f9c86: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v12734;

    // 0x1428f9c8d: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v12603;

    // 0x1428f9c94: add edi, ebx
    rdi = t542;

    // 0x1428f9c96: mov eax, edi
    rax = t542;

    // 0x1428f9c9d: and eax, esi
    rax = t543;

    // 0x1428f9ca4: seta dl
    rdx = t544;

    // 0x1428f9ca7: add edi, dword ptr [rbp - 0x158]
    rdi = t545;

    // 0x1428f9cad: and edi, esi
    rdi = t546;

    // 0x1428f9cbe: adc dx, r9w
    rdx = t547;

    // 0x1428f9cc2: mov eax, dword ptr [rbp - 0xa4]
    rax = t415;

    // 0x1428f9cc8: imul eax, dword ptr [rbp - 0xc0]
    rax = t548;

    // 0x1428f9ccf: mov esi, dword ptr [rbp - 0x14]
    rsi = t395;

    // 0x1428f9cd2: imul esi, dword ptr [rbp - 0x24]
    rsi = t549;

    // 0x1428f9cd6: add esi, eax
    rsi = t550;

    // 0x1428f9cd8: shr r12d, 5
    r12 = t551;

    // 0x1428f9cdc: add r12d, esi
    r12 = t552;

    // 0x1428f9cdf: add r12d, edx
    r12 = t553;

    // 0x1428f9ce2: mov eax, dword ptr [rbp - 0x124]
    rax = t441;

    // 0x1428f9ce8: shr eax, 5
    rax = t554;

    // 0x1428f9ceb: add eax, r12d
    rax = t555;

    // 0x1428f9cee: mov r8d, eax
    r8 = t555;

    // 0x1428f9cf1: mov r15, qword ptr [rbp - 0x168]
    r15 = v12919;

    // 0x1428f9cf8: mov r12, qword ptr [rbp - 0xb0]
    r12 = v13027;

    // 0x1428f9cff: lea eax, [r12 + r15]
    rax = t556;

    // 0x1428f9d03: mov edx, eax
    rdx = t556;

    // 0x1428f9d05: and edx, ebx
    rdx = t557;

    // 0x1428f9d0e: seta r13b
    r13 = t558;

    // 0x1428f9d12: add eax, r11d
    rax = t559;

    // 0x1428f9d15: and eax, ebx
    rax = t560;

    // 0x1428f9d1a: adc r13w, r8w
    r13 = t561;

    // 0x1428f9d1e: mov edx, dword ptr [rbp - 0x10]
    rdx = t482;

    // 0x1428f9d21: imul edx, dword ptr [rbp - 0xd8]
    rdx = t562;

    // 0x1428f9d2b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13372;

    // 0x1428f9d2f: mov r9d, edx
    r9 = t474;

    // 0x1428f9d32: shr r9d, 8
    r9 = t563;

    // 0x1428f9d36: and r9d, 3
    r9 = t564;

    // 0x1428f9d3a: imul r9d, dword ptr [rbp - 0x98]
    r9 = t565;

    // 0x1428f9d42: mov edx, dword ptr [rbp - 4]
    rdx = t490;

    // 0x1428f9d45: imul edx, dword ptr [rbp - 0x38]
    rdx = t566;

    // 0x1428f9d4c: shr ecx, 5
    rcx = t567;

    // 0x1428f9d53: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13512;

    // 0x1428f9d5a: add edi, dword ptr [rbp - 0xb8]
    rdi = t568;

    // 0x1428f9d67: mov r14d, edi
    r14 = t568;

    // 0x1428f9d6f: and r14d, edx
    r14 = t569;

    // 0x1428f9d72: mov r8, qword ptr [rbp - 0x138]
    r8 = v13592;

    // 0x1428f9d79: lea ebx, [rdi + r8]
    rbx = t570;

    // 0x1428f9d7d: and ebx, edx
    rbx = t571;

    // 0x1428f9d90: seta dl
    rdx = t572;

    // 0x1428f9d96: mov ebx, dword ptr [rbp - 0x20]
    rbx = t430;

    // 0x1428f9d99: add ebx, dword ptr [rbp - 0x1c8]
    rbx = t573;

    // 0x1428f9d9f: add ebx, dword ptr [rbp - 0x68]
    rbx = t574;

    // 0x1428f9da2: add ebx, dword ptr [rbp - 0x130]
    rbx = t575;

    // 0x1428f9da8: add ebx, dword ptr [rbp - 0xe0]
    rbx = t576;

    // 0x1428f9dae: add ebx, r15d
    rbx = t577;

    // 0x1428f9db4: add r12d, r11d
    r12 = t578;

    // 0x1428f9db7: add r12d, ebx
    r12 = t579;

    // 0x1428f9dba: add r12d, dword ptr [rbp - 0x1a8]
    r12 = t580;

    // 0x1428f9dc1: and r12d, edi
    r12 = t581;

    // 0x1428f9dcb: seta r15b
    r15 = t582;

    // 0x1428f9dcf: mov rax, qword ptr [rbp - 0x88]
    rax = v12963;

    // 0x1428f9dd6: mov r8, qword ptr [rbp - 0x30]
    r8 = v13001;

    // 0x1428f9dda: add r8d, eax
    r8 = t583;

    // 0x1428f9ddd: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13046;

    // 0x1428f9de1: add r8d, edx
    r8 = t584;

    // 0x1428f9de4: mov esi, dword ptr [rbp - 0xe8]
    rsi = t585;

    // 0x1428f9dea: add r8d, esi
    r8 = t586;

    // 0x1428f9ded: mov edi, dword ptr [rbp - 0x80]
    rdi = t587;

    // 0x1428f9df0: add r8d, edi
    r8 = t588;

    // 0x1428f9df3: mov ebx, dword ptr [rbp - 0x118]
    rbx = t589;

    // 0x1428f9df9: add r8d, ebx
    r8 = t590;

    // 0x1428f9dfc: add r8d, dword ptr [rbp - 0x90]
    r8 = t591;

    // 0x1428f9e03: add r8d, dword ptr [rbp - 0x138]
    r8 = t592;

    // 0x1428f9e0a: add r11d, eax
    r11 = t593;

    // 0x1428f9e0d: add r11d, dword ptr [rbp - 0x1b8]
    r11 = t594;

    // 0x1428f9e14: add r11d, edx
    r11 = t595;

    // 0x1428f9e17: add r11d, dword ptr [rbp - 0x20]
    r11 = t596;

    // 0x1428f9e1b: add r11d, esi
    r11 = t597;

    // 0x1428f9e1e: add r11d, edi
    r11 = t598;

    // 0x1428f9e21: add r11d, ebx
    r11 = t599;

    // 0x1428f9e24: add r11d, dword ptr [rbp - 0x1b0]
    r11 = t600;

    // 0x1428f9e2b: add r11d, dword ptr [rbp - 0x11c]
    r11 = t601;

    // 0x1428f9e37: and r8d, eax
    r8 = t602;

    // 0x1428f9e3a: and r11d, eax
    r11 = t603;

    // 0x1428f9e43: seta al
    rax = t604;

    // 0x1428f9e46: add r9d, dword ptr [rbp - 0x10]
    r9 = t605;

    // 0x1428f9e4a: add r9d, r13d
    r9 = t606;

    // 0x1428f9e4d: add ecx, dword ptr [rbp - 4]
    rcx = t607;

    // 0x1428f9e50: add ecx, r9d
    rcx = t608;

    // 0x1428f9e53: add ecx, dword ptr [rbp - 0x48]
    rcx = t609;

    // 0x1428f9e5e: adc cx, r15w
    rcx = t610;

    // 0x1428f9e6a: adc cx, word ptr [rbp - 0x38]
    rcx = t611;

    // 0x1428f9e6e: mov edx, dword ptr [rbp - 0x114]
    rdx = t513;

    // 0x1428f9e7b: adc cx, ax
    rcx = t612;

    // 0x1428f9e7e: shr edx, 1
    rdx = t613;

    // 0x1428f9e80: mov eax, ecx
    rax = t614;

    // 0x1428f9e82: shl ecx, 9
    rcx = t615;

    // 0x1428f9e85: or ecx, edx
    rcx = t616;

    // 0x1428f9e87: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12424;

    // 0x1428f9e8e: shr edx, 0xa
    rdx = t617;

    // 0x1428f9e91: mov rsi, qword ptr [rbp - 0x58]
    rsi = v13372;

    // 0x1428f9e95: lea edx, [rdx + rsi*2]
    rdx = t618;

    // 0x1428f9e98: and ecx, edx
    rcx = t619;

    // 0x1428f9e9a: add ecx, dword ptr [rbp - 0x148]
    rcx = t620;

    // 0x1428f9ea0: mov r15, qword ptr [rbp - 0xd0]
    r15 = v14135;

    // 0x1428f9ea7: add r15d, esi
    r15 = t621;

    // 0x1428f9eaa: add r15d, dword ptr [rbp - 0x150]
    r15 = t622;

    // 0x1428f9eb1: shl eax, 8
    rax = t623;

    // 0x1428f9eb4: add r15d, eax
    r15 = t624;

    // 0x1428f9eb7: sub r15d, ecx
    r15 = t625;

    // 0x1428f9eba: mov eax, r15d
    rax = t625;

    // 0x1428f9ebd: shl eax, 0x16
    rax = t626;

    // 0x1428f9ec6: and r10d, r11d
    r10 = t627;

    // 0x1428f9ec9: or r10d, eax
    r10 = t628;

    // 0x1428f9ecc: mov cl, byte ptr [rbp - 0x1d0]
    rcx = t629;

    // 0x1428f9ed2: shr r10d, cl
    r10 = t630;

    // 0x1428f9ed5: mov rax, qword ptr [rbp - 0x40]
    rax = v12376;

    // 0x1428f9ed9: lea esi, [r10 + rax]
    rsi = t631;

    // 0x1428f9edd: and eax, r10d
    rax = t632;

    // 0x1428f9ee0: add eax, eax
    rax = t633;

    // 0x1428f9ee2: mov ebx, esi
    rbx = t631;

    // 0x1428f9ee4: sub esi, eax
    rsi = t634;

    // 0x1428f9ee6: mov rax, qword ptr [rbp - 0xf0]
    rax = v12460;

    // 0x1428f9eed: shr eax, 0xa
    rax = t635;

    // 0x1428f9ef0: mov r12, qword ptr [rbp - 0x60]
    r12 = v13876;

    // 0x1428f9ef4: lea ecx, [rax + r12*2]
    rcx = t636;

    // 0x1428f9ef8: mov eax, r10d
    rax = t630;

    // 0x1428f9efb: shr eax, 0xa
    rax = t637;

    // 0x1428f9efe: and eax, ecx
    rax = t638;

    // 0x1428f9f00: mov edx, r10d
    rdx = t630;

    // 0x1428f9f08: and edx, edi
    rdx = t639;

    // 0x1428f9f0a: and ebx, edi
    rbx = t640;

    // 0x1428f9f0c: and esi, edi
    rsi = t641;

    // 0x1428f9f0e: mov ecx, r10d
    rcx = t630;

    // 0x1428f9f11: shr ecx, 0xb
    rcx = t642;

    // 0x1428f9f14: mov r9d, ecx
    r9 = t642;

    // 0x1428f9f17: and r9d, edi
    r9 = t643;

    // 0x1428f9f1a: add ecx, r12d
    rcx = t644;

    // 0x1428f9f22: seta dil
    rdi = t645;

    // 0x1428f9f2b: seta dl
    rdx = t646;

    // 0x1428f9f2e: add ecx, edi
    rcx = t647;

    // 0x1428f9f30: mov ebx, ecx
    rbx = t647;

    // 0x1428f9f32: sub ecx, eax
    rcx = t648;

    // 0x1428f9f34: sub ecx, edx
    rcx = t649;

    // 0x1428f9f36: mov r14d, ecx
    r14 = t649;

    // 0x1428f9f39: shl ecx, 0xb
    rcx = t650;

    // 0x1428f9f3c: or ecx, esi
    rcx = t651;

    // 0x1428f9f3e: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v13900;

    // 0x1428f9f45: shr esi, 0xa
    rsi = t652;

    // 0x1428f9f48: lea r8d, [rsi + r15*2]
    r8 = t653;

    // 0x1428f9f4c: mov esi, r10d
    rsi = t630;

    // 0x1428f9f4f: shr r10d, 0x15
    r10 = t654;

    // 0x1428f9f53: and r10d, r8d
    r10 = t655;

    // 0x1428f9f5c: and ebx, r8d
    rbx = t656;

    // 0x1428f9f5f: and r14d, r8d
    r14 = t657;

    // 0x1428f9f62: shr esi, 0x16
    rsi = t658;

    // 0x1428f9f6c: seta r8b
    r8 = t659;

    // 0x1428f9f70: add r12d, edi
    r12 = t660;

    // 0x1428f9f7d: sete r9b
    r9 = t661;

    // 0x1428f9f81: and r9d, edi
    r9 = t662;

    // 0x1428f9f84: or r9d, r8d
    r9 = t663;

    // 0x1428f9f8d: seta dil
    rdi = t664;

    // 0x1428f9f91: add eax, edx
    rax = t665;

    // 0x1428f9f93: neg eax
    rax = t666;

    // 0x1428f9f9c: sete bl
    rbx = t667;

    // 0x1428f9f9f: and ebx, edx
    rbx = t668;

    // 0x1428f9fa1: or ebx, edi
    rbx = t669;

    // 0x1428f9fa3: add ebx, r10d
    rbx = t670;

    // 0x1428f9fa6: add esi, r15d
    rsi = t671;

    // 0x1428f9fa9: add esi, r9d
    rsi = t672;

    // 0x1428f9fac: sub esi, ebx
    rsi = t673;

    // 0x1428f9fae: mov eax, esi
    rax = t673;

    // 0x1428f9fb0: shl eax, 0x16
    rax = t674;

    // 0x1428f9fb3: and ecx, r11d
    rcx = t675;

    // 0x1428f9fb6: or ecx, eax
    rcx = t676;

    // 0x1428f9fbd: and ebx, ecx
    rbx = t677;

    // 0x1428f9fc4: and ecx, edx
    rcx = t678;

    // 0x1428f9fc6: mov edi, ecx
    rdi = t678;

    // 0x1428f9fc8: mov r8d, dword ptr [rbp - 0x108]
    r8 = t281;

    // 0x1428f9fcf: imul edi, r8d
    rdi = t679;

    // 0x1428f9fd6: mov edx, dword ptr [rbp - 0x50]
    rdx = t279;

    // 0x1428f9fd9: shr edx, 0xf
    rdx = t680;

    // 0x1428f9fdf: mov r10d, ecx
    r10 = t678;

    // 0x1428f9fe2: imul r10d, edx
    r10 = t681;

    // 0x1428f9fe6: mov r9d, r10d
    r9 = t681;

    // 0x1428f9fe9: shl r9d, 0xf
    r9 = t682;

    // 0x1428f9fed: add r9d, edi
    r9 = t683;

    // 0x1428f9ff0: shr ebx, 0xf
    rbx = t684;

    // 0x1428f9ff6: imul ebx, r8d
    rbx = t685;

    // 0x1428f9ffa: mov edx, ebx
    rdx = t685;

    // 0x1428f9ffc: shl edx, 0xf
    rdx = t686;

    // 0x1428f9fff: add edx, r9d
    rdx = t687;

    // 0x1428fa007: and r9d, eax
    r9 = t688;

    // 0x1428fa00a: mov r8d, edx
    r8 = t687;

    // 0x1428fa00d: and r8d, eax
    r8 = t689;

    // 0x1428fa010: mov r11d, edx
    r11 = t687;

    // 0x1428fa019: and r11d, r14d
    r11 = t690;

    // 0x1428fa01c: mov rax, qword ptr [rbp - 0x1d8]
    rax = v10162;

    // 0x1428fa023: lea r13d, [rax - 0x4a843263]
    r13 = t691;

    // 0x1428fa02a: add eax, edx
    rax = t692;

    // 0x1428fa02c: add eax, 0xb57bcd9d
    rax = t693;

    // 0x1428fa034: mov edi, eax
    rdi = t693;

    // 0x1428fa036: and edi, r14d
    rdi = t694;

    // 0x1428fa03e: mov r14d, r13d
    r14 = t691;

    // 0x1428fa041: shr r14d, 0xb
    r14 = t695;

    // 0x1428fa045: shr edx, 0xb
    rdx = t696;

    // 0x1428fa048: mov r12d, edx
    r12 = t696;

    // 0x1428fa04b: and r12d, eax
    r12 = t697;

    // 0x1428fa059: seta r15b
    r15 = t698;

    // 0x1428fa05d: add r14d, r15d
    r14 = t699;

    // 0x1428fa060: add edx, r14d
    rdx = t700;

    // 0x1428fa067: mov r11d, edx
    r11 = t700;

    // 0x1428fa06a: and r11d, eax
    r11 = t701;

    // 0x1428fa071: shl edx, 0xb
    rdx = t702;

    // 0x1428fa074: or edx, edi
    rdx = t703;

    // 0x1428fa076: shr r13d, 0x16
    r13 = t704;

    // 0x1428fa080: seta al
    rax = t705;

    // 0x1428fa08d: sete r11b
    r11 = t706;

    // 0x1428fa091: and r11d, r15d
    r11 = t707;

    // 0x1428fa094: or r11d, eax
    r11 = t708;

    // 0x1428fa097: mov edi, dword ptr [rbp - 0x40]
    rdi = t684;

    // 0x1428fa09a: imul edi, dword ptr [rbp - 0x50]
    rdi = t709;

    // 0x1428fa09e: shr esi, 8
    rsi = t710;

    // 0x1428fa0a1: and esi, 3
    rsi = t711;

    // 0x1428fa0a4: imul esi, dword ptr [rbp - 0x108]
    rsi = t712;

    // 0x1428fa0ab: mov rax, qword ptr [rbp - 0x160]
    rax = v10019;

    // 0x1428fa0b2: shr rax, 0x1e
    rax = t713;

    // 0x1428fa0b6: imul eax, ecx
    rax = t714;

    // 0x1428fa0b9: add eax, esi
    rax = t715;

    // 0x1428fa0bb: add eax, edi
    rax = t716;

    // 0x1428fa0bd: shr r10d, 0xf
    r10 = t717;

    // 0x1428fa0c1: add r10d, eax
    r10 = t718;

    // 0x1428fa0c4: shr ebx, 0xf
    rbx = t719;

    // 0x1428fa0c7: add ebx, r10d
    rbx = t720;

    // 0x1428fa0ca: mov esi, r8d
    rsi = t689;

    // 0x1428fa0cd: shr esi, 0x16
    rsi = t721;

    // 0x1428fa0d6: seta al
    rax = t722;

    // 0x1428fa0d9: add eax, ebx
    rax = t723;

    // 0x1428fa0e0: seta cl
    rcx = t724;

    // 0x1428fa0e3: add ecx, eax
    rcx = t725;

    // 0x1428fa0e5: add esi, r13d
    rsi = t726;

    // 0x1428fa0e8: shl ecx, 8
    rcx = t727;

    // 0x1428fa0eb: add esi, ecx
    rsi = t728;

    // 0x1428fa0ed: add esi, r11d
    rsi = t729;

    // 0x1428fa0f4: mov eax, esi
    rax = t729;

    // 0x1428fa0f6: shl eax, 0x16
    rax = t730;

    // 0x1428fa0fe: and edx, ecx
    rdx = t731;

    // 0x1428fa100: or edx, eax
    rdx = t732;

    // 0x1428fa102: mov al, byte ptr [rbp - 0xa8]
    rax = t733;

    // 0x1428fa108: mov ecx, eax
    rcx = t734;

    // 0x1428fa10a: and cl, 0x1f
    rcx = t735;

    // 0x1428fa10d: neg cl
    rcx = t736;

    // 0x1428fa10f: shr edx, cl
    rdx = t737;

    // 0x1428fa111: mov r13, rdx
    r13 = v16139;

    // 0x1428fa119: mov ecx, eax
    rcx = t738;

    // 0x1428fa11b: shl edx, cl
    rdx = t739;

    // 0x1428fa11d: mov eax, edx
    rax = t739;

    // 0x1428fa11f: and eax, 0x1f
    rax = t740;

    // 0x1428fa122: mov r14d, eax
    r14 = t740;

    // 0x1428fa125: mov eax, dword ptr [rbp - 0x30]
    rax = t693;

    // 0x1428fa128: mov esi, eax
    rsi = t693;

    // 0x1428fa12a: and esi, 0x1f
    rsi = t741;

    // 0x1428fa12d: mov ecx, edx
    rcx = t739;

    // 0x1428fa12f: mov ebx, edx
    rbx = t739;

    // 0x1428fa131: shr ecx, 5
    rcx = t742;

    // 0x1428fa134: and ecx, 0x1f
    rcx = t743;

    // 0x1428fa137: mov edi, esi
    rdi = t741;

    // 0x1428fa139: mov edx, esi
    rdx = t741;

    // 0x1428fa13b: imul edi, ecx
    rdi = t744;

    // 0x1428fa13e: shr eax, 5
    rax = t745;

    // 0x1428fa141: and eax, 0x1f
    rax = t746;

    // 0x1428fa144: mov r15d, eax
    r15 = t746;

    // 0x1428fa147: imul r15d, r14d
    r15 = t747;

    // 0x1428fa14b: mov esi, eax
    rsi = t746;

    // 0x1428fa14d: mov r10d, eax
    r10 = t746;

    // 0x1428fa153: imul esi, ecx
    rsi = t748;

    // 0x1428fa15d: mov r11d, ecx
    r11 = t743;

    // 0x1428fa166: mov eax, ebx
    rax = t739;

    // 0x1428fa16b: shr eax, 0xa
    rax = t749;

    // 0x1428fa16e: and eax, 0x1f
    rax = t750;

    // 0x1428fa171: mov r8d, edx
    r8 = t741;

    // 0x1428fa174: imul r8d, eax
    r8 = t751;

    // 0x1428fa17f: mov ecx, eax
    rcx = t750;

    // 0x1428fa184: mov r12d, r15d
    r12 = t747;

    // 0x1428fa187: shr r15d, 5
    r15 = t752;

    // 0x1428fa18b: lea r9d, [r8 + rsi]
    r9 = t753;

    // 0x1428fa18f: add r9d, r15d
    r9 = t754;

    // 0x1428fa192: mov eax, r10d
    rax = t746;

    // 0x1428fa195: imul eax, ecx
    rax = t755;

    // 0x1428fa19c: mov ecx, eax
    rcx = t755;

    // 0x1428fa19e: shl ecx, 5
    rcx = t756;

    // 0x1428fa1a8: mov r8d, edi
    r8 = t744;

    // 0x1428fa1ab: shr edi, 5
    rdi = t757;

    // 0x1428fa1b5: add r9d, ecx
    r9 = t758;

    // 0x1428fa1b8: add r9d, edi
    r9 = t759;

    // 0x1428fa1bb: mov ecx, r13d
    rcx = t737;

    // 0x1428fa1c3: and ecx, eax
    rcx = t760;

    // 0x1428fa1cb: mov edi, edx
    rdi = t741;

    // 0x1428fa1cd: imul edi, r14d
    rdi = t761;

    // 0x1428fa1d1: shl r8d, 5
    r8 = t762;

    // 0x1428fa1d5: add r8d, edi
    r8 = t763;

    // 0x1428fa1d8: shl r12d, 5
    r12 = t764;

    // 0x1428fa1dc: add r12d, r8d
    r12 = t765;

    // 0x1428fa1e4: and r8d, eax
    r8 = t766;

    // 0x1428fa1e7: and r12d, eax
    r12 = t767;

    // 0x1428fa1ea: mov eax, ebx
    rax = t739;

    // 0x1428fa1ec: shr eax, 0xf
    rax = t768;

    // 0x1428fa1ef: and eax, 0x1f
    rax = t769;

    // 0x1428fa1f8: mov r10d, edx
    r10 = t741;

    // 0x1428fa1fb: imul r10d, eax
    r10 = t770;

    // 0x1428fa1ff: mov eax, r10d
    rax = t770;

    // 0x1428fa202: shl eax, 5
    rax = t771;

    // 0x1428fa208: add r9d, eax
    r9 = t772;

    // 0x1428fa20b: mov rax, qword ptr [rbp - 0x10]
    rax = v15700;

    // 0x1428fa20f: shr eax, 0xa
    rax = t773;

    // 0x1428fa212: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15775;

    // 0x1428fa216: lea ebx, [rax + rsi*2]
    rbx = t774;

    // 0x1428fa219: and ebx, 0x1f
    rbx = t775;

    // 0x1428fa21c: mov ecx, ebx
    rcx = t775;

    // 0x1428fa21e: mov edx, r14d
    rdx = t740;

    // 0x1428fa228: imul ecx, r14d
    rcx = t776;

    // 0x1428fa235: seta al
    rax = t777;

    // 0x1428fa238: mov edi, eax
    rdi = t778;

    // 0x1428fa246: seta al
    rax = t779;

    // 0x1428fa249: mov r8d, eax
    r8 = t780;

    // 0x1428fa252: shr esi, 4
    rsi = t781;

    // 0x1428fa255: and esi, 0x1f
    rsi = t782;

    // 0x1428fa25c: mov r14d, esi
    r14 = t782;

    // 0x1428fa25f: imul r14d, edx
    r14 = t783;

    // 0x1428fa263: mov eax, r14d
    rax = t783;

    // 0x1428fa266: shl eax, 5
    rax = t784;

    // 0x1428fa269: mov rdx, rax
    rdx = v16705;

    // 0x1428fa273: mov eax, ebx
    rax = t775;

    // 0x1428fa275: imul eax, r11d
    rax = t785;

    // 0x1428fa280: mov r11d, eax
    r11 = t785;

    // 0x1428fa283: shl r11d, 5
    r11 = t786;

    // 0x1428fa287: add r9d, edi
    r9 = t787;

    // 0x1428fa28a: add r9d, ecx
    r9 = t788;

    // 0x1428fa28d: add r9d, r8d
    r9 = t789;

    // 0x1428fa290: add r9d, edx
    r9 = t790;

    // 0x1428fa293: add r9d, r11d
    r9 = t791;

    // 0x1428fa296: mov edx, r9d
    rdx = t791;

    // 0x1428fa299: shl r9d, 0xa
    r9 = t792;

    // 0x1428fa29d: or r9d, r12d
    r9 = t793;

    // 0x1428fa2a0: lea ecx, [r9 + r13]
    rcx = t794;

    // 0x1428fa2a4: and r9d, r13d
    r9 = t795;

    // 0x1428fa2ab: mov eax, ecx
    rax = t794;

    // 0x1428fa2ad: sub ecx, r9d
    rcx = t796;

    // 0x1428fa2b5: and edx, esi
    rdx = t797;

    // 0x1428fa2c2: and eax, edi
    rax = t798;

    // 0x1428fa2c4: and ecx, edi
    rcx = t799;

    // 0x1428fa2c6: mov edx, ecx
    rdx = t799;

    // 0x1428fa2ce: shr r13d, 0xb
    r13 = t800;

    // 0x1428fa2d9: mov ecx, r13d
    rcx = t800;

    // 0x1428fa2dc: and ecx, edi
    rcx = t801;

    // 0x1428fa2ea: seta cl
    rcx = t802;

    // 0x1428fa2f9: seta cl
    rcx = t803;

    // 0x1428fa302: mov ecx, dword ptr [rbp - 0x30]
    rcx = t746;

    // 0x1428fa305: mov eax, ecx
    rax = t746;

    // 0x1428fa307: mov r12d, dword ptr [rbp - 0xc0]
    r12 = t769;

    // 0x1428fa30e: imul eax, r12d
    rax = t804;

    // 0x1428fa312: mov rdx, rax
    rdx = v16988;

    // 0x1428fa31c: mov r9d, dword ptr [rbp - 0x14]
    r9 = t739;

    // 0x1428fa320: mov eax, r9d
    rax = t739;

    // 0x1428fa323: shr eax, 0x14
    rax = t805;

    // 0x1428fa326: and eax, 0x1f
    rax = t806;

    // 0x1428fa32c: mov esi, dword ptr [rbp - 0x24]
    rsi = t741;

    // 0x1428fa32f: mov edi, esi
    rdi = t741;

    // 0x1428fa331: imul edi, eax
    rdi = t807;

    // 0x1428fa33b: mov r8d, ecx
    r8 = t746;

    // 0x1428fa33e: imul r8d, eax
    r8 = t808;

    // 0x1428fa349: shl r8d, 5
    r8 = t809;

    // 0x1428fa354: lea eax, [rdi + rdx]
    rax = t810;

    // 0x1428fa357: add eax, r8d
    rax = t811;

    // 0x1428fa35a: shr r10d, 5
    r10 = t812;

    // 0x1428fa35e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16350;

    // 0x1428fa362: shr ecx, 5
    rcx = t813;

    // 0x1428fa369: add eax, r10d
    rax = t814;

    // 0x1428fa36c: add eax, ecx
    rax = t815;

    // 0x1428fa36e: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t797;

    // 0x1428fa374: shr ecx, 1
    rcx = t816;

    // 0x1428fa37c: shr r9d, 0x19
    r9 = t817;

    // 0x1428fa380: and r9d, 0x1f
    r9 = t818;

    // 0x1428fa38b: mov ecx, esi
    rcx = t741;

    // 0x1428fa38d: imul ecx, r9d
    rcx = t819;

    // 0x1428fa394: mov edx, ecx
    rdx = t819;

    // 0x1428fa396: shl edx, 5
    rdx = t820;

    // 0x1428fa39c: add eax, edx
    rax = t821;

    // 0x1428fa39e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16677;

    // 0x1428fa3a2: mov edx, ecx
    rdx = t782;

    // 0x1428fa3a4: mov r13d, dword ptr [rbp - 0x100]
    r13 = t743;

    // 0x1428fa3ab: imul edx, r13d
    rdx = t822;

    // 0x1428fa3b5: mov edx, ebx
    rdx = t775;

    // 0x1428fa3bd: mov esi, ebx
    rsi = t775;

    // 0x1428fa3bf: mov r9d, dword ptr [rbp - 0x70]
    r9 = t750;

    // 0x1428fa3c3: imul esi, r9d
    rsi = t823;

    // 0x1428fa3ce: mov r8, qword ptr [rbp - 0x88]
    r8 = v16301;

    // 0x1428fa3d5: mov esi, dword ptr [rbp - 0x80]
    rsi = t771;

    // 0x1428fa3d8: add esi, r8d
    rsi = t824;

    // 0x1428fa3db: mov edi, esi
    rdi = t824;

    // 0x1428fa3dd: mov ebx, esi
    rbx = t824;

    // 0x1428fa3e4: and edi, esi
    rdi = t825;

    // 0x1428fa3ec: seta sil
    rsi = t826;

    // 0x1428fa3f3: add ebx, dword ptr [rbp - 0xf0]
    rbx = t827;

    // 0x1428fa3f9: mov esi, ecx
    rsi = t782;

    // 0x1428fa3fb: imul esi, r9d
    rsi = t828;

    // 0x1428fa405: mov ecx, esi
    rcx = t828;

    // 0x1428fa407: shl ecx, 5
    rcx = t829;

    // 0x1428fa411: shr r14d, 5
    r14 = t830;

    // 0x1428fa415: imul edx, r12d
    rdx = t831;

    // 0x1428fa41f: mov ecx, edx
    rcx = t831;

    // 0x1428fa421: shl ecx, 5
    rcx = t832;

    // 0x1428fa428: mov r12, qword ptr [rbp - 0xa0]
    r12 = v16728;

    // 0x1428fa42f: shr r12d, 5
    r12 = t833;

    // 0x1428fa43f: and ebx, ecx
    rbx = t834;

    // 0x1428fa446: seta dl
    rdx = t835;

    // 0x1428fa450: mov edx, dword ptr [rbp - 0x78]
    rdx = t776;

    // 0x1428fa453: add r11d, edx
    r11 = t836;

    // 0x1428fa456: mov esi, r11d
    rsi = t836;

    // 0x1428fa459: and esi, ecx
    rsi = t837;

    // 0x1428fa466: seta cl
    rcx = t838;

    // 0x1428fa46c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v16705;

    // 0x1428fa473: lea edx, [r11 + rdi]
    rdx = t839;

    // 0x1428fa477: and edx, r8d
    rdx = t840;

    // 0x1428fa47f: seta cl
    rcx = t841;

    // 0x1428fa485: add r15d, dword ptr [rbp - 0xe0]
    r15 = t842;

    // 0x1428fa48c: add r15d, dword ptr [rbp - 0xd8]
    r15 = t843;

    // 0x1428fa493: add r15d, dword ptr [rbp - 0xa4]
    r15 = t844;

    // 0x1428fa49a: add r15d, dword ptr [rbp - 0xf8]
    r15 = t845;

    // 0x1428fa4a1: add r15d, edi
    r15 = t846;

    // 0x1428fa4a4: add r15d, r11d
    r15 = t847;

    // 0x1428fa4a7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v15797;

    // 0x1428fa4ab: shr ecx, 9
    rcx = t848;

    // 0x1428fa4ae: mov rdi, qword ptr [rbp - 0x38]
    rdi = v16071;

    // 0x1428fa4b2: lea r9d, [rcx + rdi*4]
    r9 = t849;

    // 0x1428fa4b6: and r9d, 0x1f
    r9 = t850;

    // 0x1428fa4ba: mov r8d, r9d
    r8 = t850;

    // 0x1428fa4bd: mov ecx, dword ptr [rbp - 0xb8]
    rcx = t740;

    // 0x1428fa4c3: imul r8d, ecx
    r8 = t851;

    // 0x1428fa4ce: mov r11d, r9d
    r11 = t850;

    // 0x1428fa4d1: imul r11d, r13d
    r11 = t852;

    // 0x1428fa4dc: mov r13d, r11d
    r13 = t852;

    // 0x1428fa4df: shl r13d, 5
    r13 = t853;

    // 0x1428fa4e3: mov r11d, edi
    r11 = t729;

    // 0x1428fa4e6: shr r11d, 3
    r11 = t854;

    // 0x1428fa4ea: and r11d, 0x1f
    r11 = t855;

    // 0x1428fa4f2: imul r11d, ecx
    r11 = t856;

    // 0x1428fa4fd: shl r11d, 5
    r11 = t857;

    // 0x1428fa506: and r15d, ecx
    r15 = t858;

    // 0x1428fa50f: seta sil
    rsi = t859;

    // 0x1428fa51c: seta cl
    rcx = t860;

    // 0x1428fa51f: mov rdx, rcx
    rdx = v17750;

    // 0x1428fa529: add eax, dword ptr [rbp - 0x80]
    rax = t861;

    // 0x1428fa52c: add eax, dword ptr [rbp - 0xe8]
    rax = t862;

    // 0x1428fa532: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v17449;

    // 0x1428fa539: mov rdi, qword ptr [rbp - 0x98]
    rdi = v17252;

    // 0x1428fa540: add ecx, edi
    rcx = t863;

    // 0x1428fa548: add eax, ecx
    rax = t864;

    // 0x1428fa54a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v17344;

    // 0x1428fa551: add ecx, r14d
    rcx = t865;

    // 0x1428fa55a: add eax, ecx
    rax = t866;

    // 0x1428fa55c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v17385;

    // 0x1428fa560: add ecx, r12d
    rcx = t867;

    // 0x1428fa569: add eax, ecx
    rax = t868;

    // 0x1428fa56b: add eax, dword ptr [rbp - 0x78]
    rax = t869;

    // 0x1428fa56e: add eax, dword ptr [rbp - 0x48]
    rax = t870;

    // 0x1428fa571: add r13d, r8d
    r13 = t871;

    // 0x1428fa57b: add eax, r13d
    rax = t872;

    // 0x1428fa57e: add esi, r11d
    rsi = t873;

    // 0x1428fa588: lea ecx, [rsi + rdx]
    rcx = t874;

    // 0x1428fa591: add eax, ecx
    rax = t875;

    // 0x1428fa593: mov r13d, eax
    r13 = t875;

    // 0x1428fa596: shl eax, 9
    rax = t876;

    // 0x1428fa599: add eax, dword ptr [rbp - 0x128]
    rax = t877;

    // 0x1428fa59f: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v16894;

    // 0x1428fa5a6: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v16944;

    // 0x1428fa5ad: lea r15d, [rsi + rcx]
    r15 = t878;

    // 0x1428fa5b1: and ecx, eax
    rcx = t879;

    // 0x1428fa5b3: mov edi, dword ptr [rbp - 0x130]
    rdi = t880;

    // 0x1428fa5b9: add ecx, edi
    rcx = t881;

    // 0x1428fa5bb: lea edx, [rax + r15]
    rdx = t882;

    // 0x1428fa5bf: sub r15d, ecx
    r15 = t883;

    // 0x1428fa5c2: add r15d, eax
    r15 = t884;

    // 0x1428fa5c5: mov ebx, r15d
    rbx = t884;

    // 0x1428fa5c8: shl r15d, 0xb
    r15 = t885;

    // 0x1428fa5cc: add r15d, dword ptr [rbp - 0x160]
    r15 = t886;

    // 0x1428fa5d9: and ebx, r12d
    rbx = t887;

    // 0x1428fa5dc: and edx, r12d
    rdx = t888;

    // 0x1428fa5e5: and r13d, r8d
    r13 = t889;

    // 0x1428fa5e8: mov r8d, r13d
    r8 = t889;

    // 0x1428fa5f2: mov r12, qword ptr [rbp - 0x50]
    r12 = v16146;

    // 0x1428fa5f6: shr r12d, 0x16
    r12 = t890;

    // 0x1428fa608: seta r13b
    r13 = t891;

    // 0x1428fa60c: add eax, esi
    rax = t892;

    // 0x1428fa618: sete al
    rax = t893;

    // 0x1428fa61b: and eax, esi
    rax = t894;

    // 0x1428fa61d: or eax, r13d
    rax = t895;

    // 0x1428fa62b: seta al
    rax = t896;

    // 0x1428fa636: sete dl
    rdx = t897;

    // 0x1428fa639: and edx, edi
    rdx = t898;

    // 0x1428fa63b: or edx, eax
    rdx = t899;

    // 0x1428fa643: mov eax, dword ptr [rbp - 0x14]
    rax = t739;

    // 0x1428fa646: shr eax, 0x1e
    rax = t900;

    // 0x1428fa649: imul eax, dword ptr [rbp - 0x24]
    rax = t901;

    // 0x1428fa64d: mov ecx, dword ptr [rbp - 0x12c]
    rcx = t818;

    // 0x1428fa653: imul ecx, dword ptr [rbp - 0x30]
    rcx = t902;

    // 0x1428fa657: add ecx, eax
    rcx = t903;

    // 0x1428fa659: mov eax, dword ptr [rbp - 4]
    rax = t819;

    // 0x1428fa65c: shr eax, 5
    rax = t904;

    // 0x1428fa65f: add eax, ecx
    rax = t905;

    // 0x1428fa664: mov rax, qword ptr [rbp - 0x20]
    rax = v16677;

    // 0x1428fa668: imul eax, dword ptr [rbp - 0xc0]
    rax = t906;

    // 0x1428fa673: mov eax, dword ptr [rbp - 0x10]
    rax = t806;

    // 0x1428fa676: imul eax, dword ptr [rbp - 0x1c8]
    rax = t907;

    // 0x1428fa680: mov r12d, dword ptr [rbp - 0x60]
    r12 = t820;

    // 0x1428fa684: add r12d, dword ptr [rbp - 0x108]
    r12 = t908;

    // 0x1428fa68b: mov ecx, r12d
    rcx = t908;

    // 0x1428fa68e: add r12d, dword ptr [rbp - 0x138]
    r12 = t909;

    // 0x1428fa695: mov rax, qword ptr [rbp - 0x38]
    rax = v16071;

    // 0x1428fa699: shr eax, 8
    rax = t910;

    // 0x1428fa69c: and eax, 3
    rax = t911;

    // 0x1428fa69f: imul eax, dword ptr [rbp - 0xb8]
    rax = t912;

    // 0x1428fa6aa: mov eax, dword ptr [rbp - 0x68]
    rax = t855;

    // 0x1428fa6ad: imul eax, dword ptr [rbp - 0x100]
    rax = t913;

    // 0x1428fa6b7: imul r9d, dword ptr [rbp - 0x70]
    r9 = t914;

    // 0x1428fa6bc: mov eax, r8d
    rax = t889;

    // 0x1428fa6bf: shr eax, 2
    rax = t915;

    // 0x1428fa6d2: and ecx, r8d
    rcx = t916;

    // 0x1428fa6d8: and r12d, r8d
    r12 = t917;

    // 0x1428fa6ed: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17385;

    // 0x1428fa6f1: add edx, dword ptr [rbp - 0x98]
    rdx = t918;

    // 0x1428fa6f7: mov r12d, edx
    r12 = t918;

    // 0x1428fa6fa: and r12d, r8d
    r12 = t919;

    // 0x1428fa6fd: mov rax, qword ptr [rbp - 0xc8]
    rax = v17344;

    // 0x1428fa704: lea r13d, [rdx + rax]
    r13 = t920;

    // 0x1428fa708: mov rcx, rdx
    rcx = v18460;

    // 0x1428fa70b: and r13d, r8d
    r13 = t921;

    // 0x1428fa71c: mov edx, dword ptr [rbp - 0x120]
    rdx = t871;

    // 0x1428fa722: mov ebx, edx
    rbx = t871;

    // 0x1428fa724: and ebx, r8d
    rbx = t922;

    // 0x1428fa730: seta sil
    rsi = t923;

    // 0x1428fa737: add r11d, edx
    r11 = t924;

    // 0x1428fa73a: mov edi, edx
    rdi = t871;

    // 0x1428fa73c: and r11d, r8d
    r11 = t925;

    // 0x1428fa745: seta dl
    rdx = t926;

    // 0x1428fa74b: add r10d, dword ptr [rbp - 0x168]
    r10 = t927;

    // 0x1428fa752: add r10d, dword ptr [rbp - 0x40]
    r10 = t928;

    // 0x1428fa756: add r10d, dword ptr [rbp - 0x80]
    r10 = t929;

    // 0x1428fa75a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v17449;

    // 0x1428fa761: add esi, r10d
    rsi = t930;

    // 0x1428fa764: add esi, eax
    rsi = t931;

    // 0x1428fa766: add esi, ecx
    rsi = t932;

    // 0x1428fa768: add esi, dword ptr [rbp - 0x148]
    rsi = t933;

    // 0x1428fa76e: mov ecx, dword ptr [rbp - 0xe8]
    rcx = t822;

    // 0x1428fa774: add r14d, ecx
    r14 = t934;

    // 0x1428fa777: add r14d, dword ptr [rbp - 0xa0]
    r14 = t935;

    // 0x1428fa77e: mov eax, dword ptr [rbp - 0x78]
    rax = t936;

    // 0x1428fa781: add r14d, eax
    r14 = t937;

    // 0x1428fa784: mov edx, dword ptr [rbp - 0x48]
    rdx = t938;

    // 0x1428fa787: add r14d, edx
    r14 = t939;

    // 0x1428fa78a: add r14d, edi
    r14 = t940;

    // 0x1428fa78d: add r14d, dword ptr [rbp - 0x150]
    r14 = t941;

    // 0x1428fa794: and esi, r8d
    rsi = t942;

    // 0x1428fa797: and r14d, r8d
    r14 = t943;

    // 0x1428fa7a0: seta bl
    rbx = t944;

    // 0x1428fa7a3: add r10d, ecx
    r10 = t945;

    // 0x1428fa7a6: add r10d, dword ptr [rbp - 0xa4]
    r10 = t946;

    // 0x1428fa7ad: add r10d, dword ptr [rbp - 0xf8]
    r10 = t947;

    // 0x1428fa7b4: add r10d, dword ptr [rbp - 0x158]
    r10 = t948;

    // 0x1428fa7bb: add r10d, eax
    r10 = t949;

    // 0x1428fa7be: add r10d, edx
    r10 = t950;

    // 0x1428fa7c1: add r10d, edi
    r10 = t951;

    // 0x1428fa7c4: add r10d, dword ptr [rbp - 0x1c0]
    r10 = t952;

    // 0x1428fa7cb: and r10d, r8d
    r10 = t953;

    // 0x1428fa7d5: seta r8b
    r8 = t954;

    // 0x1428fa7db: mov edx, dword ptr [rbp - 0x60]
    rdx = t917;

    // 0x1428fa7e5: seta cl
    rcx = t955;

    // 0x1428fa7e8: mov eax, dword ptr [rbp - 0x14]
    rax = t916;

    // 0x1428fa7f2: mov edi, dword ptr [rbp - 0x90]
    rdi = t956;

    // 0x1428fa7f8: adc di, word ptr [rbp - 4]
    rdi = t957;

    // 0x1428fa7fc: add edi, dword ptr [rbp - 0x20]
    rdi = t958;

    // 0x1428fa802: adc di, word ptr [rbp - 0x10]
    rdi = t959;

    // 0x1428fa806: add edi, dword ptr [rbp - 0x88]
    rdi = t960;

    // 0x1428fa814: adc di, word ptr [rbp - 0xf0]
    rdi = t961;

    // 0x1428fa81b: mov r14d, edi
    r14 = t962;

    // 0x1428fa825: mov r10, qword ptr [rbp - 0x288]
    r10 = v3665;

    // 0x1428fa82c: mov r11, qword ptr [rbp - 0x268]
    r11 = v6957;

    // 0x1428fa83b: mov rax, qword ptr [rbp - 0x38]
    rax = v18338;

    // 0x1428fa83f: adc ax, r14w
    rax = t963;

    // 0x1428fa843: add r9d, dword ptr [rbp - 0x68]
    r9 = t964;

    // 0x1428fa847: add r9d, dword ptr [rbp - 0xe0]
    r9 = t965;

    // 0x1428fa84e: add r9d, eax
    r9 = t966;

    // 0x1428fa851: add r9d, dword ptr [rbp - 0xd8]
    r9 = t967;

    // 0x1428fa85c: mov r12, qword ptr [rbp - 0x280]
    r12 = v2673;

    // 0x1428fa863: mov rax, qword ptr [rbp - 0x198]
    rax = v8743;

    // 0x1428fa86e: mov rax, qword ptr [rbp - 0x248]
    rax = v9323;

    // 0x1428fa87a: mov rax, qword ptr [rbp - 0x238]
    rax = v9419;

    // 0x1428fa886: mov rax, qword ptr [rbp - 0x230]
    rax = v9658;

    // 0x1428fa892: mov rax, qword ptr [rbp - 0x218]
    rax = v9722;

    // 0x1428fa8a1: adc r9w, word ptr [rbp - 0x58]
    r9 = t968;

    // 0x1428fa8a6: add r9d, dword ptr [rbp - 0x70]
    r9 = t969;

    // 0x1428fa8aa: add r8d, ebx
    r8 = t970;

    // 0x1428fa8ad: add r8d, r9d
    r8 = t971;

    // 0x1428fa8b0: add r8d, ecx
    r8 = t972;

    // 0x1428fa8b3: shl r8d, 8
    r8 = t973;

    // 0x1428fa8b7: add r8d, dword ptr [rbp - 0x30]
    r8 = t974;

    // 0x1428fa8bb: mov eax, r8d
    rax = t974;

    // 0x1428fa8be: mov rcx, qword ptr [rbp - 0x50]
    rcx = v18074;

    // 0x1428fa8c2: and eax, ecx
    rax = t975;

    // 0x1428fa8c4: add eax, dword ptr [rbp - 0xa8]
    rax = t976;

    // 0x1428fa8ca: add r8d, ecx
    r8 = t977;

    // 0x1428fa8cd: add r8d, dword ptr [rbp - 0xb0]
    r8 = t978;

    // 0x1428fa8d4: sub r8d, eax
    r8 = t979;

    // 0x1428fa8d7: mov eax, r8d
    rax = t979;

    // 0x1428fa8da: shl eax, 0x16
    rax = t980;

    // 0x1428fa8e2: and ecx, r15d
    rcx = t981;

    // 0x1428fa8e5: mov rdx, qword ptr [rbp - 0x170]
    rdx = v6835;

    // 0x1428fa8ec: add ecx, edx
    rcx = t981;

    // 0x1428fa8ee: add ecx, eax
    rcx = t982;

    // 0x1428fa8f6: mov eax, ecx
    rax = t982;

    // 0x1428fa8f8: sub ecx, r15d
    rcx = t982;

    // 0x1428fa900: and eax, esi
    rax = t983;

    // 0x1428fa902: and ecx, esi
    rcx = t984;

    // 0x1428fa904: shr r8d, 8
    r8 = t985;

    // 0x1428fa908: and r8d, 3
    r8 = t986;

    // 0x1428fa90e: adc r8d, 0
    r8 = t987;

    // 0x1428fa914: sbb r8d, 0
    r8 = t987;

    // 0x1428fa918: shl r8, 0x1e
    r8 = t988;

    // 0x1428fa91c: or rcx, r8
    rcx = t989;

    // 0x1428fa929: and rcx, rax
    rcx = t990;

    // 0x1428fa92c: add rcx, qword ptr [rbp - 0x228]
    rcx = v19341;

    // 0x1428fa93d: imul rax, rcx
    rax = t991;

    // 0x1428fa941: mov rcx, qword ptr [rbp - 0x220]
    rcx = v9982;

    // 0x1428fa948: sub rax, rcx
    rax = v19358;

    // 0x1428fa94b: mov r15, qword ptr [rbp - 0x240]
    r15 = v9288;

    // 0x1428fa956: add rax, rcx
    rax = v19362;

    // 0x1428fa96b: mov rcx, qword ptr [rbp - 0x298]
    rcx = v2794;

    // 0x1428fa972: imul rax, rcx
    rax = t992;

    // 0x1428fa97a: add rax, rcx
    rax = v19399;

    // 0x1428fa98f: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v3373;

    // 0x1428fa996: imul rax, rcx
    rax = t993;

    // 0x1428fa99e: add rax, rcx
    rax = v19430;

    // 0x1428fa9c7: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v3360;

    // 0x1428fa9ce: mov r8, qword ptr [rbp - 0x290]
    r8 = v3386;

    // 0x1428fa9d5: sub r8, r11
    r8 = t994;

    // 0x1428fa9e2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7330;

    // 0x1428fa9e9: imul rcx, rsi
    rcx = t995;

    // 0x1428fa9f7: imul rdx, rsi
    rdx = t996;

    // 0x1428fa9fb: imul rsi, r8
    rsi = t997;

    // 0x1428fa9ff: add r11, rsi
    r11 = t998;

    // 0x1428faa02: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v2792;

    // 0x1428faa09: sub rdi, r11
    rdi = t999;

    // 0x1428faa0c: add rax, rdi
    rax = t1000;

    // 0x1428faa0f: mov rdi, rax
    rdi = v19526;

    // 0x1428faa12: mov r14, qword ptr [rbp - 0x190]
    r14 = v7621;

    // 0x1428faa1d: add rsi, rdi
    rsi = v19504;

    // 0x1428faa20: sub r8, rsi
    r8 = t1001;

    // 0x1428faa23: add r11, rdi
    r11 = v19508;

    // 0x1428faa26: sub rax, rdi
    rax = v19526;

    // 0x1428faa29: mov rsi, r8
    rsi = v19550;

    // 0x1428faa2c: mov rbx, qword ptr [rbp - 0x180]
    rbx = v7768;

    // 0x1428faa37: sub rax, rsi
    rax = v19566;

    // 0x1428faa3a: mov r13, qword ptr [rbp - 0x188]
    r13 = v7805;

    // 0x1428faa49: sub r8, rdi
    r8 = v19550;

    // 0x1428faa4c: mov r9, r8
    r9 = v19598;

    // 0x1428faa59: add r8, r9
    r8 = t1002;

    // 0x1428faa66: xor r9, qword ptr [rbp - 0x110]
    r9 = t1003;

    // 0x1428faa77: imul r10, r9
    r10 = t1004;

    // 0x1428faa7b: add rdi, r11
    rdi = v19558;

    // 0x1428faa7e: add rsi, r11
    rsi = v19558;

    // 0x1428faa81: sub r10, rsi
    r10 = t1005;

    // 0x1428faa84: sub r10, rax
    r10 = v19649;

    // 0x1428faa87: mov r11, qword ptr [rbp - 0x178]
    r11 = v8046;

    // 0x1428faa92: add rdi, r8
    rdi = v19633;

    // 0x1428faa95: sub r10, r8
    r10 = v19657;

    // 0x1428faaa2: add rax, r10
    rax = t1006;

    // 0x1428faaa9: add rax, rdi
    rax = v19671;

    // 0x1428faab4: mov rsi, qword ptr [rbp - 0x278]
    rsi = v7213;

    // 0x1428faabb: mov rdi, qword ptr [rbp - 0x270]
    rdi = v7720;

    // 0x1428faac2: sub rdi, rsi
    rdi = t1007;

    // 0x1428faacf: add rax, rdi
    rax = t1008;

    // 0x1428faad6: add rax, rsi
    rax = v19720;

    // 0x1428faae3: sub rsi, rax
    rsi = t1009;

    // 0x1428faaea: mov r10, r11
    r10 = v19665;

    // 0x1428faaed: mov rdi, qword ptr [rbp - 0x260]
    rdi = v8231;

    // 0x1428faaf4: sub rdi, rax
    rdi = t1010;

    // 0x1428faaf7: sub rdi, rsi
    rdi = v19772;

    // 0x1428faafa: mov r8, rdi
    r8 = v19780;

    // 0x1428fab07: add rdi, r8
    rdi = t1011;

    // 0x1428fab12: mov r8, qword ptr [rbp - 0x258]
    r8 = v8624;

    // 0x1428fab19: sub r8, rax
    r8 = t1012;

    // 0x1428fab1c: sub r8, rsi
    r8 = v19806;

    // 0x1428fab1f: sub r8, rdi
    r8 = v19814;

    // 0x1428fab22: mov r11, r8
    r11 = v19822;

    // 0x1428fab2f: add r8, r11
    r8 = t1013;

    // 0x1428fab3a: add rax, qword ptr [rbp - 0x208]
    rax = t1014;

    // 0x1428fab41: add rax, rsi
    rax = v19846;

    // 0x1428fab44: add rax, rdi
    rax = v19854;

    // 0x1428fab51: add rsi, rax
    rsi = t1015;

    // 0x1428fab54: add rsi, r8
    rsi = v19872;

    // 0x1428fab69: lea rsi, [rdx + rax]
    rsi = t1016;

    // 0x1428fab71: sub rdx, rsi
    rdx = v19500;

    // 0x1428fab7e: add rdi, rdx
    rdi = t1017;

    // 0x1428fab85: sub rdx, rdi
    rdx = v19907;

    // 0x1428fab88: add rax, rdx
    rax = t1018;

    // 0x1428fab8f: sub rdx, rax
    rdx = v19929;

    // 0x1428fab9c: add r8, rdx
    r8 = t1019;

    // 0x1428fab9f: add r8, 0xc037c
    r8 = t1020;

    // 0x1428fabaa: sub rdx, r8
    rdx = v19949;

    // 0x1428fabb7: add r9, rdx
    r9 = t1021;

    // 0x1428fabbe: add rcx, qword ptr [rbp - 0x2b8]
    rcx = t1022;

    // 0x1428fabc5: add rcx, rsi
    rcx = v20001;

    // 0x1428fabc8: add rcx, rdi
    rcx = v20009;

    // 0x1428fabcb: add rcx, rax
    rcx = v20017;

    // 0x1428fabce: add rcx, r8
    rcx = v20025;

    // 0x1428fabd1: add rcx, r9
    rcx = v20033;

    // 0x1428fabde: add rax, rcx
    rax = t1023;

    // 0x1428fabe1: add rax, qword ptr [rbp - 0x198]
    rax = t1024;

    // 0x1428fabef: pop rbp
    rbp = v2057;

    // 0x1403cbcf7: mov rsp, r12
    rsp = v19018;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19033;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19046;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v19059;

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
    r9 = v19072;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19378;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19409;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v19440;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19701;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cbd07: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t1025;
    *(uint8_t*)0x7fff001fee4e = t1026;
    *(uint8_t*)0x7fff001fee4d = t1027;
    *(uint8_t*)0x7fff001fee4c = t1028;
    *(uint8_t*)0x7fff001fee4b = t1029;
    *(uint8_t*)0x7fff001fee4a = t1030;
    *(uint8_t*)0x7fff001fee49 = t1031;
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
    *(uint8_t*)0x7fff001fee77 = t1032;
    *(uint8_t*)0x7fff001fee76 = t1033;
    *(uint8_t*)0x7fff001fee75 = t1034;
    *(uint8_t*)0x7fff001fee74 = t1035;
    *(uint8_t*)0x7fff001fee73 = t1036;
    *(uint8_t*)0x7fff001fee72 = t1037;
    *(uint8_t*)0x7fff001fee71 = t1038;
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
    *(uint8_t*)0x7fff001fee97 = t1039;
    *(uint8_t*)0x7fff001fee96 = t1040;
    *(uint8_t*)0x7fff001fee95 = t1041;
    *(uint8_t*)0x7fff001fee94 = t1042;
    *(uint8_t*)0x7fff001fee93 = t1043;
    *(uint8_t*)0x7fff001fee92 = t1044;
    *(uint8_t*)0x7fff001fee91 = t1045;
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
    *(uint8_t*)0x7fff001feecf = t1046;
    *(uint8_t*)0x7fff001feece = t1047;
    *(uint8_t*)0x7fff001feecd = t1048;
    *(uint8_t*)0x7fff001feecc = t1049;
    *(uint8_t*)0x7fff001feecb = t1050;
    *(uint8_t*)0x7fff001feeca = t1051;
    *(uint8_t*)0x7fff001feec9 = t1052;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1053;
    *(uint8_t*)0x7fff001fee26 = t1054;
    *(uint8_t*)0x7fff001fee25 = t1055;
    *(uint8_t*)0x7fff001fee24 = t1056;
    *(uint8_t*)0x7fff001fee23 = t1057;
    *(uint8_t*)0x7fff001fee22 = t1058;
    *(uint8_t*)0x7fff001fee21 = t1059;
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
    *(uint8_t*)0x7fff001fef2f = t1060;
    *(uint8_t*)0x7fff001fef2e = t1061;
    *(uint8_t*)0x7fff001fef2d = t1062;
    *(uint8_t*)0x7fff001fef2c = t1063;
    *(uint8_t*)0x7fff001fef2b = t1064;
    *(uint8_t*)0x7fff001fef2a = t1065;
    *(uint8_t*)0x7fff001fef29 = t1066;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1067;
    *(uint8_t*)0x7fff001fef3e = t1068;
    *(uint8_t*)0x7fff001fef3d = t1069;
    *(uint8_t*)0x7fff001fef3c = t1070;
    *(uint8_t*)0x7fff001fef3b = t1071;
    *(uint8_t*)0x7fff001fef3a = t1072;
    *(uint8_t*)0x7fff001fef39 = t1073;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1074;
    *(uint8_t*)0x7fff001fef46 = t1075;
    *(uint8_t*)0x7fff001fef45 = t1076;
    *(uint8_t*)0x7fff001fef44 = t1077;
    *(uint8_t*)0x7fff001fef43 = t1078;
    *(uint8_t*)0x7fff001fef42 = t1079;
    *(uint8_t*)0x7fff001fef41 = t1080;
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
    *(uint8_t*)0x7fff001fef67 = t1081;
    *(uint8_t*)0x7fff001fef66 = t1082;
    *(uint8_t*)0x7fff001fef65 = t1083;
    *(uint8_t*)0x7fff001fef64 = t1084;
    *(uint8_t*)0x7fff001fef63 = t1085;
    *(uint8_t*)0x7fff001fef62 = t1086;
    *(uint8_t*)0x7fff001fef61 = t1087;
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
    *(uint8_t*)0x7fff001fef97 = t1088;
    *(uint8_t*)0x7fff001fef96 = t1089;
    *(uint8_t*)0x7fff001fef95 = t1090;
    *(uint8_t*)0x7fff001fef94 = t1091;
    *(uint8_t*)0x7fff001fef93 = t1092;
    *(uint8_t*)0x7fff001fef92 = t1093;
    *(uint8_t*)0x7fff001fef91 = t1094;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1095;
    *(uint8_t*)0x7fff001fef9e = t1096;
    *(uint8_t*)0x7fff001fef9d = t1097;
    *(uint8_t*)0x7fff001fef9c = t1098;
    *(uint8_t*)0x7fff001fef9b = t1099;
    *(uint8_t*)0x7fff001fef9a = t1100;
    *(uint8_t*)0x7fff001fef99 = t1101;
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
    *(uint8_t*)0x7fff001fefb7 = t1102;
    *(uint8_t*)0x7fff001fefb6 = t1103;
    *(uint8_t*)0x7fff001fefb5 = t1104;
    *(uint8_t*)0x7fff001fefb4 = t1105;
    *(uint8_t*)0x7fff001fefb3 = t1106;
    *(uint8_t*)0x7fff001fefb2 = t1107;
    *(uint8_t*)0x7fff001fefb1 = t1108;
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

    // 0x14048968e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420b2828: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420b2839: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428f7d62: push rbp
    *(uint8_t*)0x7fff001fee37 = t1081;
    *(uint8_t*)0x7fff001fee36 = t1082;
    *(uint8_t*)0x7fff001fee35 = t1083;
    *(uint8_t*)0x7fff001fee34 = t1084;
    *(uint8_t*)0x7fff001fee33 = t1085;
    *(uint8_t*)0x7fff001fee32 = t1086;
    *(uint8_t*)0x7fff001fee31 = t1087;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428f7d9e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd4f6068b857ec28f;

    // 0x1428f7da8: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2827;

    // 0x1428f7db8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd4f6068b857ec290;

    // 0x1428f7dbe: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2859;

    // 0x1428f7dd6: mov ecx, r11d
    *(bytes<0>*)<sym> = t1109;

    // 0x1428f7dd9: mov qword ptr [rbp - 0x298], r11
    *(uint8_t*)0x7fff001feb9f = t1110;
    *(uint8_t*)0x7fff001feb9e = t1111;
    *(uint8_t*)0x7fff001feb9d = t1112;
    *(uint8_t*)0x7fff001feb9c = t1113;
    *(uint8_t*)0x7fff001feb9b = t1114;
    *(uint8_t*)0x7fff001feb9a = t1115;
    *(uint8_t*)0x7fff001feb99 = t1116;
    *(uint64_t*)0x7fff001feb98 = v2794;

    // 0x1428f7de0: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t1117;

    // 0x1428f7e05: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t1118;
    *(uint8_t*)0x7fff001fec96 = t1119;
    *(uint8_t*)0x7fff001fec95 = t1120;
    *(uint8_t*)0x7fff001fec94 = t1121;
    *(uint8_t*)0x7fff001fec93 = t1122;
    *(uint8_t*)0x7fff001fec92 = t1123;
    *(uint8_t*)0x7fff001fec91 = t1124;
    *(uint64_t*)0x7fff001fec90 = v2900;

    // 0x1428f7e19: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x82f351231ecb3c0a;

    // 0x1428f7e3f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1125;
    *(uint8_t*)0x7fff001fede6 = t1126;
    *(uint8_t*)0x7fff001fede5 = t1127;
    *(uint8_t*)0x7fff001fede4 = t1128;
    *(uint8_t*)0x7fff001fede3 = t1129;
    *(uint8_t*)0x7fff001fede2 = t1130;
    *(uint8_t*)0x7fff001fede1 = t1131;
    *(uint64_t*)0x7fff001fede0 = v3020;

    // 0x1428f7e77: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1132;
    *(uint8_t*)0x7fff001fedee = t1133;
    *(uint8_t*)0x7fff001feded = t1134;
    *(uint8_t*)0x7fff001fedec = t1135;
    *(uint8_t*)0x7fff001fedeb = t1136;
    *(uint8_t*)0x7fff001fedea = t1137;
    *(uint8_t*)0x7fff001fede9 = t1138;
    *(uint64_t*)0x7fff001fede8 = v3106;

    // 0x1428f7ec6: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x7f;
    *(uint8_t*)0x7fff001feb84 = 0xff;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x1f;
    *(uint8_t*)0x7fff001feb81 = 0xf0;
    *(uint64_t*)0x7fff001feb80 = v2792;

    // 0x1428f7ed7: mov qword ptr [rbp - 0x190], rdi
    *(uint64_t*)0x7fff001feca0 = v3224;

    // 0x1428f7ee2: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0xb1;
    *(uint8_t*)0x7fff001fec2e = 0xbe;
    *(uint8_t*)0x7fff001fec2d = 0x32;
    *(uint8_t*)0x7fff001fec2c = 0x53;
    *(uint8_t*)0x7fff001fec2b = 0xe3;
    *(uint8_t*)0x7fff001fec2a = 0xd9;
    *(uint8_t*)0x7fff001fec29 = 0x64;
    *(uint64_t*)0x7fff001fec28 = v3243;

    // 0x1428f7eee: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1139;
    *(uint8_t*)0x7fff001fed5e = t1140;
    *(uint8_t*)0x7fff001fed5d = t1141;
    *(uint8_t*)0x7fff001fed5c = t1142;
    *(uint8_t*)0x7fff001fed5b = t1143;
    *(uint8_t*)0x7fff001fed5a = t1144;
    *(uint8_t*)0x7fff001fed59 = t1145;
    *(uint64_t*)0x7fff001fed58 = v3256;

    // 0x1428f7efa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1146;
    *(uint8_t*)0x7fff001fedb6 = t1147;
    *(uint8_t*)0x7fff001fedb5 = t1148;
    *(uint8_t*)0x7fff001fedb4 = t1149;
    *(uint8_t*)0x7fff001fedb3 = t1150;
    *(uint8_t*)0x7fff001fedb2 = t1151;
    *(uint8_t*)0x7fff001fedb1 = t1152;
    *(uint64_t*)0x7fff001fedb0 = v3269;

    // 0x1428f7f03: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3282;

    // 0x1428f7f0f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t1153;
    *(uint8_t*)0x7fff001fee06 = t1154;
    *(uint8_t*)0x7fff001fee05 = t1155;
    *(uint8_t*)0x7fff001fee04 = t1156;
    *(uint8_t*)0x7fff001fee03 = t1157;
    *(uint8_t*)0x7fff001fee02 = t1158;
    *(uint8_t*)0x7fff001fee01 = t1159;
    *(uint64_t*)0x7fff001fee00 = v3295;

    // 0x1428f7f1b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t1160;
    *(uint8_t*)0x7fff001fed66 = t1161;
    *(uint8_t*)0x7fff001fed65 = t1162;
    *(uint8_t*)0x7fff001fed64 = t1163;
    *(uint8_t*)0x7fff001fed63 = t1164;
    *(uint8_t*)0x7fff001fed62 = t1165;
    *(uint8_t*)0x7fff001fed61 = t1166;
    *(uint64_t*)0x7fff001fed60 = v3308;

    // 0x1428f7f2a: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint8_t*)0x7fff001feb7b = 0x40;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x3d;
    *(uint64_t*)0x7fff001feb78 = v3321;

    // 0x1428f7f39: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t1167;
    *(uint8_t*)0x7fff001fed2e = t1168;
    *(uint8_t*)0x7fff001fed2d = t1169;
    *(uint8_t*)0x7fff001fed2c = t1170;
    *(uint8_t*)0x7fff001fed2b = t1171;
    *(uint8_t*)0x7fff001fed2a = t1172;
    *(uint8_t*)0x7fff001fed29 = t1173;
    *(uint64_t*)0x7fff001fed28 = v3334;

    // 0x1428f7f48: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v3347;

    // 0x1428f7f57: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = t1174;
    *(uint8_t*)0x7fff001feb8e = t1175;
    *(uint8_t*)0x7fff001feb8d = t1176;
    *(uint8_t*)0x7fff001feb8c = t1177;
    *(uint8_t*)0x7fff001feb8b = t1178;
    *(uint8_t*)0x7fff001feb8a = t1179;
    *(uint8_t*)0x7fff001feb89 = t1180;
    *(uint64_t*)0x7fff001feb88 = v3360;

    // 0x1428f7f66: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = t1181;
    *(uint8_t*)0x7fff001feb96 = t1182;
    *(uint8_t*)0x7fff001feb95 = t1183;
    *(uint8_t*)0x7fff001feb94 = t1184;
    *(uint8_t*)0x7fff001feb93 = t1185;
    *(uint8_t*)0x7fff001feb92 = t1186;
    *(uint8_t*)0x7fff001feb91 = t1187;
    *(uint64_t*)0x7fff001feb90 = v3373;

    // 0x1428f7f75: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = t1188;
    *(uint8_t*)0x7fff001feba6 = t1189;
    *(uint8_t*)0x7fff001feba5 = t1190;
    *(uint8_t*)0x7fff001feba4 = t1191;
    *(uint8_t*)0x7fff001feba3 = t1192;
    *(uint8_t*)0x7fff001feba2 = t1193;
    *(uint8_t*)0x7fff001feba1 = t1194;
    *(uint64_t*)0x7fff001feba0 = v3386;

    // 0x1428f7fa7: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v3440;

    // 0x1428f7fd8: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = 0x43;
    *(uint8_t*)0x7fff001fec56 = 0x46;
    *(uint8_t*)0x7fff001fec55 = 0x39;
    *(uint8_t*)0x7fff001fec54 = 0xfd;
    *(uint8_t*)0x7fff001fec53 = 0x30;
    *(uint8_t*)0x7fff001fec52 = 0x12;
    *(uint8_t*)0x7fff001fec51 = 0x7e;
    *(uint64_t*)0x7fff001fec50 = v2796;

    // 0x1428f800a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1195;
    *(uint8_t*)0x7fff001fee16 = t1196;
    *(uint8_t*)0x7fff001fee15 = t1197;
    *(uint8_t*)0x7fff001fee14 = t1198;
    *(uint8_t*)0x7fff001fee13 = t1199;
    *(uint8_t*)0x7fff001fee12 = t1200;
    *(uint8_t*)0x7fff001fee11 = t1201;
    *(uint64_t*)0x7fff001fee10 = v3526;

    // 0x1428f8025: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3557;

    // 0x1428f804c: mov qword ptr [rbp - 0x198], r14
    *(uint64_t*)0x7fff001fec98 = v2963;

    // 0x1428f8057: mov qword ptr [rbp - 0x178], r10
    *(uint64_t*)0x7fff001fecb8 = v3650;

    // 0x1428f8062: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3665;

    // 0x1428f8077: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t1202;
    *(uint8_t*)0x7fff001fed56 = t1203;
    *(uint8_t*)0x7fff001fed55 = t1204;
    *(uint8_t*)0x7fff001fed54 = t1205;
    *(uint8_t*)0x7fff001fed53 = t1206;
    *(uint8_t*)0x7fff001fed52 = t1207;
    *(uint8_t*)0x7fff001fed51 = t1208;
    *(uint64_t*)0x7fff001fed50 = v3682;

    // 0x1428f80b0: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v3759;

    // 0x1428f80dd: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f80e7: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f810f: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3808;

    // 0x1428f813b: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f8149: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f815c: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f816b: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f81f9: mov qword ptr [rbp - 0x280], r12
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xee;
    *(uint64_t*)0x7fff001febb0 = v2673;

    // 0x1428f8220: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x71d;

    // 0x1428f8224: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4320;

    // 0x1428f8255: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4443;

    // 0x1428f827a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4486;

    // 0x1428f82ac: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4566;

    // 0x1428f82b8: cmp cx, r8w
    *(bytes<0>*)<sym> = 0xff62;

    // 0x1428f82c0: mov dword ptr [rbp - 0x140], esi
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1428f830b: cmp dword ptr [rbp - 0x70], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f8314: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f832a: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4743;

    // 0x1428f834a: cmp cx, word ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0x389;

    // 0x1428f8360: mov word ptr [rax + rsi], r9w
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint16_t*)0x7fff001fec48 = 0x0;

    // 0x1428f83b5: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0xffc8;

    // 0x1428f8404: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5042;

    // 0x1428f8419: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5069;

    // 0x1428f8429: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x200;

    // 0x1428f8430: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5111;

    // 0x1428f8449: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfc00;

    // 0x1428f8468: cmp r12w, r8w
    *(bytes<0>*)<sym> = 0x1c1;

    // 0x1428f84a7: cmp cx, r9w
    *(bytes<0>*)<sym> = 0xc9;

    // 0x1428f84ba: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x737;

    // 0x1428f84cc: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x602;

    // 0x1428f84e3: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x1fe;

    // 0x1428f8570: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x21f;

    // 0x1428f8580: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x5e1;

    // 0x1428f85a7: cmp r15w, bx
    *(bytes<0>*)<sym> = 0xbe;

    // 0x1428f85c3: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x6bf;

    // 0x1428f85d4: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xfebf;

    // 0x1428f8648: cmp r8w, ax
    *(bytes<0>*)<sym> = 0xfda9;

    // 0x1428f8653: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xfffa;

    // 0x1428f867b: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xff0a;

    // 0x1428f8696: cmp si, r11w
    *(bytes<0>*)<sym> = 0xff54;

    // 0x1428f873f: cmp dx, si
    *(bytes<0>*)<sym> = 0xffc1;

    // 0x1428f878e: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xfcaf0000;

    // 0x1428f879a: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0xdce0000;

    // 0x1428f87a9: cmp si, r14w
    *(bytes<0>*)<sym> = 0xfb59;

    // 0x1428f8805: cmp si, bx
    *(bytes<0>*)<sym> = 0xffe0;

    // 0x1428f8821: cmp di, r10w
    *(bytes<0>*)<sym> = 0x184;

    // 0x1428f8829: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6745;

    // 0x1428f8830: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6764;

    // 0x1428f883b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6784;

    // 0x1428f8849: shr r10d, cl
    *(bytes<0>*)<sym> = t1209;

    // 0x1428f8864: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6818;

    // 0x1428f887a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6835;

    // 0x1428f888c: lea r8d, [rcx + rcx]
    *(bytes<0>*)<sym> = t1210;

    // 0x1428f88ab: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f88b5: cmp bl, dil
    *(bytes<0>*)<sym> = t1211;

    // 0x1428f88c2: mov qword ptr [rbp - 0x268], r10
    *(uint8_t*)0x7fff001febcf = t1212;
    *(uint8_t*)0x7fff001febce = t1213;
    *(uint8_t*)0x7fff001febcd = t1214;
    *(uint8_t*)0x7fff001febcc = t1215;
    *(uint8_t*)0x7fff001febcb = t1216;
    *(uint8_t*)0x7fff001febca = t1217;
    *(uint8_t*)0x7fff001febc9 = t1218;
    *(uint64_t*)0x7fff001febc8 = v6957;

    // 0x1428f89a0: mov qword ptr [rbp - 0x278], rbx
    *(uint8_t*)0x7fff001febbf = t1219;
    *(uint8_t*)0x7fff001febbe = t1220;
    *(uint8_t*)0x7fff001febbd = t1221;
    *(uint8_t*)0x7fff001febbc = t1222;
    *(uint8_t*)0x7fff001febbb = t1223;
    *(uint8_t*)0x7fff001febba = t1224;
    *(uint8_t*)0x7fff001febb9 = t1225;
    *(uint64_t*)0x7fff001febb8 = v7213;

    // 0x1428f89f5: cmp r11, rcx
    *(bytes<0>*)<sym> = t1226;

    // 0x1428f8a00: and ecx, ebx
    *(bytes<0>*)<sym> = t1227;

    // 0x1428f8a05: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t1228;
    *(uint8_t*)0x7fff001fecf6 = t1229;
    *(uint8_t*)0x7fff001fecf5 = t1230;
    *(uint8_t*)0x7fff001fecf4 = t1231;
    *(uint8_t*)0x7fff001fecf3 = t1232;
    *(uint8_t*)0x7fff001fecf2 = t1233;
    *(uint8_t*)0x7fff001fecf1 = t1234;
    *(uint64_t*)0x7fff001fecf0 = v7330;

    // 0x1428f8b0d: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7621;

    // 0x1428f8b5c: mov qword ptr [rbp - 0x270], r14
    *(uint8_t*)0x7fff001febc7 = 0x37;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x3b;
    *(uint8_t*)0x7fff001febc4 = 0x95;
    *(uint8_t*)0x7fff001febc3 = 0x4;
    *(uint8_t*)0x7fff001febc2 = 0x55;
    *(uint8_t*)0x7fff001febc1 = 0x4c;
    *(uint64_t*)0x7fff001febc0 = v7720;

    // 0x1428f8b7e: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7768;

    // 0x1428f8b95: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7805;

    // 0x1428f8c6c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8046;

    // 0x1428f8cbd: cmp r14, rcx
    *(bytes<0>*)<sym> = t1235;

    // 0x1428f8cf6: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8200;

    // 0x1428f8d07: mov qword ptr [rbp - 0x260], r15
    *(uint8_t*)0x7fff001febd7 = t1236;
    *(uint8_t*)0x7fff001febd6 = t1237;
    *(uint8_t*)0x7fff001febd5 = t1238;
    *(uint8_t*)0x7fff001febd4 = t1239;
    *(uint8_t*)0x7fff001febd3 = t1240;
    *(uint8_t*)0x7fff001febd2 = t1241;
    *(uint8_t*)0x7fff001febd1 = t1242;
    *(uint64_t*)0x7fff001febd0 = v8231;

    // 0x1428f8e4e: mov qword ptr [rbp - 0x258], r14
    *(uint8_t*)0x7fff001febdf = t1243;
    *(uint8_t*)0x7fff001febde = t1244;
    *(uint8_t*)0x7fff001febdd = t1245;
    *(uint8_t*)0x7fff001febdc = t1246;
    *(uint8_t*)0x7fff001febdb = t1247;
    *(uint8_t*)0x7fff001febda = t1248;
    *(uint8_t*)0x7fff001febd9 = t1249;
    *(uint64_t*)0x7fff001febd8 = v8624;

    // 0x1428f8e85: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v8606;

    // 0x1428f8e9c: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = t1250;
    *(uint8_t*)0x7fff001fec9e = t1251;
    *(uint8_t*)0x7fff001fec9d = t1252;
    *(uint8_t*)0x7fff001fec9c = t1253;
    *(uint8_t*)0x7fff001fec9b = t1254;
    *(uint8_t*)0x7fff001fec9a = t1255;
    *(uint8_t*)0x7fff001fec99 = t1256;
    *(uint64_t*)0x7fff001fec98 = v8743;

    // 0x1428f8ed5: mov r12d, esi
    *(bytes<0>*)<sym> = t1257;

    // 0x1428f8ed8: and r12d, r9d
    *(bytes<0>*)<sym> = t1258;

    // 0x1428f8edb: mov r10d, esi
    *(bytes<0>*)<sym> = t1257;

    // 0x1428f8ede: and r10d, 0x1bd213e
    *(bytes<0>*)<sym> = t1259;

    // 0x1428f8ee5: add r10d, r10d
    *(bytes<0>*)<sym> = t1260;

    // 0x1428f8ee8: lea r13d, [rsi + 0x5bd213e]
    *(bytes<0>*)<sym> = t1261;

    // 0x1428f8eef: and r13d, r9d
    *(bytes<0>*)<sym> = t1262;

    // 0x1428f8ef2: neg r10d
    *(bytes<0>*)<sym> = t1263;

    // 0x1428f8ef5: add r10d, esi
    *(bytes<0>*)<sym> = t1264;

    // 0x1428f8ef8: add r10d, 0x5bd213e
    *(bytes<0>*)<sym> = t1265;

    // 0x1428f8eff: and r10d, r9d
    *(bytes<0>*)<sym> = t1266;

    // 0x1428f8f09: mov ebx, r11d
    *(bytes<0>*)<sym> = t1267;

    // 0x1428f8f0c: and ebx, r9d
    *(bytes<0>*)<sym> = t1268;

    // 0x1428f8f16: and r14d, 0x101a7a3
    *(bytes<0>*)<sym> = t1269;

    // 0x1428f8f20: cmp r10d, r13d
    *(bytes<0>*)<sym> = t1270;

    // 0x1428f8f27: cmp r13d, r12d
    *(bytes<0>*)<sym> = t1271;

    // 0x1428f8f2a: adc r11d, 0x80d3d1
    *(bytes<0>*)<sym> = t1272;

    // 0x1428f8f34: sub r12d, r14d
    *(bytes<0>*)<sym> = t1273;

    // 0x1428f8f37: sub r12d, r15d
    *(bytes<0>*)<sym> = t1274;

    // 0x1428f8f44: and r13d, r9d
    *(bytes<0>*)<sym> = t1275;

    // 0x1428f8f47: and r11d, r9d
    *(bytes<0>*)<sym> = t1276;

    // 0x1428f8f55: and esi, 0xee
    *(bytes<0>*)<sym> = t1277;

    // 0x1428f8f5e: cmp r13d, r11d
    *(bytes<0>*)<sym> = t1278;

    // 0x1428f8f68: add r14d, r15d
    *(bytes<0>*)<sym> = t1279;

    // 0x1428f8f6f: and r13d, r15d
    *(bytes<0>*)<sym> = t1280;

    // 0x1428f8f72: or r13d, r12d
    *(bytes<0>*)<sym> = t1281;

    // 0x1428f8f75: or r13d, esi
    *(bytes<0>*)<sym> = t1282;

    // 0x1428f8f78: cmp r11d, ebx
    *(bytes<0>*)<sym> = t1283;

    // 0x1428f8f80: sub r9d, r13d
    *(bytes<0>*)<sym> = t1284;

    // 0x1428f8f90: add r9d, 0x77
    *(bytes<0>*)<sym> = t1285;

    // 0x1428f9016: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v9288;

    // 0x1428f902e: mov qword ptr [rbp - 0x248], r8
    *(uint8_t*)0x7fff001febef = t1286;
    *(uint8_t*)0x7fff001febee = t1287;
    *(uint8_t*)0x7fff001febed = t1288;
    *(uint8_t*)0x7fff001febec = t1289;
    *(uint8_t*)0x7fff001febeb = t1290;
    *(uint8_t*)0x7fff001febea = t1291;
    *(uint8_t*)0x7fff001febe9 = t1292;
    *(uint64_t*)0x7fff001febe8 = v9323;

    // 0x1428f9087: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t1293;
    *(uint8_t*)0x7fff001febfe = t1294;
    *(uint8_t*)0x7fff001febfd = t1295;
    *(uint8_t*)0x7fff001febfc = t1296;
    *(uint8_t*)0x7fff001febfb = t1297;
    *(uint8_t*)0x7fff001febfa = t1298;
    *(uint8_t*)0x7fff001febf9 = t1299;
    *(uint64_t*)0x7fff001febf8 = v9419;

    // 0x1428f909e: add ecx, eax
    *(bytes<0>*)<sym> = t1300;

    // 0x1428f90a0: add ecx, 0x99b423b1
    *(bytes<0>*)<sym> = t1301;

    // 0x1428f911e: mov esi, r11d
    *(bytes<0>*)<sym> = t1302;

    // 0x1428f9121: xor esi, r8d
    *(bytes<0>*)<sym> = t1303;

    // 0x1428f9129: xor ecx, 0x643272b8
    *(bytes<0>*)<sym> = t1304;

    // 0x1428f912f: add ecx, eax
    *(bytes<0>*)<sym> = t1305;

    // 0x1428f9131: add ecx, 0x7e47fedf
    *(bytes<0>*)<sym> = t1306;

    // 0x1428f914f: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = t1307;
    *(uint8_t*)0x7fff001fec06 = t1308;
    *(uint8_t*)0x7fff001fec05 = t1309;
    *(uint8_t*)0x7fff001fec04 = t1310;
    *(uint8_t*)0x7fff001fec03 = t1311;
    *(uint8_t*)0x7fff001fec02 = t1312;
    *(uint8_t*)0x7fff001fec01 = t1313;
    *(uint64_t*)0x7fff001fec00 = v9658;

    // 0x1428f9191: mov qword ptr [rbp - 0x218], r9
    *(uint8_t*)0x7fff001fec1f = t1314;
    *(uint8_t*)0x7fff001fec1e = t1315;
    *(uint8_t*)0x7fff001fec1d = t1316;
    *(uint8_t*)0x7fff001fec1c = t1317;
    *(uint8_t*)0x7fff001fec1b = t1318;
    *(uint8_t*)0x7fff001fec1a = t1319;
    *(uint8_t*)0x7fff001fec19 = t1320;
    *(uint64_t*)0x7fff001fec18 = v9722;

    // 0x1428f91f6: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x25c2027;

    // 0x1428f91fb: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f9215: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v9930;

    // 0x1428f9244: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v9982;

    // 0x1428f9282: mov eax, r11d
    *(bytes<0>*)<sym> = t1321;

    // 0x1428f9289: mov ecx, r11d
    *(bytes<0>*)<sym> = t1321;

    // 0x1428f928c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t1322;
    *(uint8_t*)0x7fff001fed26 = t1323;
    *(uint8_t*)0x7fff001fed25 = t1324;
    *(uint8_t*)0x7fff001fed24 = t1325;
    *(uint8_t*)0x7fff001fed23 = t1326;
    *(uint8_t*)0x7fff001fed22 = t1327;
    *(uint8_t*)0x7fff001fed21 = t1328;
    *(uint64_t*)0x7fff001fed20 = v10001;

    // 0x1428f92a0: lea edi, [rcx + r15]
    *(bytes<0>*)<sym> = t1329;

    // 0x1428f92a6: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t1330;

    // 0x1428f92b8: mov edi, r11d
    *(bytes<0>*)<sym> = t1321;

    // 0x1428f92c6: mov byte ptr [rbp - 0xa8], dil
    *(uint8_t*)0x7fff001fed88 = t1331;
    *(uint8_t*)0x7fff001fed88 = t1331;

    // 0x1428f92d0: xor edi, 0x269489b5
    *(bytes<0>*)<sym> = t1332;

    // 0x1428f92d6: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = t1333;
    *(uint8_t*)0x7fff001fec5e = t1334;
    *(uint8_t*)0x7fff001fec5d = t1335;
    *(uint8_t*)0x7fff001fec5c = t1336;
    *(uint8_t*)0x7fff001fec5b = t1337;
    *(uint8_t*)0x7fff001fec5a = t1338;
    *(uint8_t*)0x7fff001fec59 = t1339;
    *(uint64_t*)0x7fff001fec58 = v10162;

    // 0x1428f92dd: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t1340;
    *(uint8_t*)0x7fff001fecd6 = t1341;
    *(uint8_t*)0x7fff001fecd5 = t1342;
    *(uint8_t*)0x7fff001fecd4 = t1343;
    *(uint8_t*)0x7fff001fecd3 = t1344;
    *(uint8_t*)0x7fff001fecd2 = t1345;
    *(uint8_t*)0x7fff001fecd1 = t1346;
    *(uint64_t*)0x7fff001fecd0 = v10019;

    // 0x1428f92e4: mov ebx, r14d
    *(bytes<0>*)<sym> = t1347;

    // 0x1428f92ec: and ebx, edi
    *(bytes<0>*)<sym> = t1348;

    // 0x1428f92ee: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = t1349;
    *(uint8_t*)0x7fff001fede2 = t1350;
    *(uint8_t*)0x7fff001fede1 = t1351;
    *(uint32_t*)0x7fff001fede0 = v10196;

    // 0x1428f92f1: mov r10d, r14d
    *(bytes<0>*)<sym> = t1347;

    // 0x1428f92f9: and r10d, ebx
    *(bytes<0>*)<sym> = t1352;

    // 0x1428f92fc: mov dword ptr [rbp - 0x108], r10d
    *(uint8_t*)0x7fff001fed2b = t1353;
    *(uint8_t*)0x7fff001fed2a = t1354;
    *(uint8_t*)0x7fff001fed29 = t1355;
    *(uint32_t*)0x7fff001fed28 = v10216;

    // 0x1428f9303: xor r13d, 0x3547ff9d
    *(bytes<0>*)<sym> = t1356;

    // 0x1428f930a: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t1357;
    *(uint8_t*)0x7fff001fee26 = t1358;
    *(uint8_t*)0x7fff001fee25 = t1359;
    *(uint8_t*)0x7fff001fee24 = t1360;
    *(uint8_t*)0x7fff001fee23 = t1361;
    *(uint8_t*)0x7fff001fee22 = t1362;
    *(uint8_t*)0x7fff001fee21 = t1363;
    *(uint64_t*)0x7fff001fee20 = v10232;

    // 0x1428f930e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t1364;
    *(uint8_t*)0x7fff001fee06 = t1365;
    *(uint8_t*)0x7fff001fee05 = t1366;
    *(uint8_t*)0x7fff001fee04 = t1367;
    *(uint8_t*)0x7fff001fee03 = t1368;
    *(uint8_t*)0x7fff001fee02 = t1369;
    *(uint8_t*)0x7fff001fee01 = t1370;
    *(uint64_t*)0x7fff001fee00 = v10038;

    // 0x1428f9312: mov r10d, r8d
    *(bytes<0>*)<sym> = t1371;

    // 0x1428f9315: and r10d, edi
    *(bytes<0>*)<sym> = t1372;

    // 0x1428f9318: mov dword ptr [rbp - 0x20], r10d
    *(uint8_t*)0x7fff001fee13 = t1373;
    *(uint8_t*)0x7fff001fee12 = t1374;
    *(uint8_t*)0x7fff001fee11 = t1375;
    *(uint32_t*)0x7fff001fee10 = v10264;

    // 0x1428f931c: mov r12d, r8d
    *(bytes<0>*)<sym> = t1371;

    // 0x1428f931f: and r12d, ebx
    *(bytes<0>*)<sym> = t1376;

    // 0x1428f9330: cmp sil, r15b
    *(bytes<0>*)<sym> = t1377;

    // 0x1428f9336: mov ebx, ecx
    *(bytes<0>*)<sym> = t1378;

    // 0x1428f933a: cmp r9b, sil
    *(bytes<0>*)<sym> = t1379;

    // 0x1428f9342: cmp r9b, dl
    *(bytes<0>*)<sym> = t1380;

    // 0x1428f938f: cmp word ptr [rbp - 0x68], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f9399: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f93cf: cmp word ptr [rbp - 4], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f93de: test r11d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f93f1: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f93ff: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f943e: mov dword ptr [rbp - 0x40], r12d
    *(uint8_t*)0x7fff001fedf3 = t1381;
    *(uint8_t*)0x7fff001fedf2 = t1382;
    *(uint8_t*)0x7fff001fedf1 = t1383;
    *(uint32_t*)0x7fff001fedf0 = v10282;

    // 0x1428f945f: shr eax, 0xf
    *(bytes<0>*)<sym> = t1384;

    // 0x1428f9462: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t1385;
    *(uint8_t*)0x7fff001fee12 = t1386;
    *(uint8_t*)0x7fff001fee11 = t1387;
    *(uint32_t*)0x7fff001fee10 = v10852;

    // 0x1428f9492: lea edx, [rcx - 0x13f13cef]
    *(bytes<0>*)<sym> = t1388;

    // 0x1428f949c: add r11d, 0xec0ec311
    *(bytes<0>*)<sym> = t1389;

    // 0x1428f94a6: and r8d, edi
    *(bytes<0>*)<sym> = t1390;

    // 0x1428f94c4: shr r12d, 0xb
    *(bytes<0>*)<sym> = t1391;

    // 0x1428f94d2: cmp si, r8w
    *(bytes<0>*)<sym> = t1392;

    // 0x1428f94d6: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t1393;
    *(uint8_t*)0x7fff001fedd6 = t1394;
    *(uint8_t*)0x7fff001fedd5 = t1395;
    *(uint8_t*)0x7fff001fedd4 = t1396;
    *(uint8_t*)0x7fff001fedd3 = t1397;
    *(uint8_t*)0x7fff001fedd2 = t1398;
    *(uint8_t*)0x7fff001fedd1 = t1399;
    *(uint64_t*)0x7fff001fedd0 = v10952;

    // 0x1428f94dd: add r12d, ecx
    *(bytes<0>*)<sym> = t1400;

    // 0x1428f94e3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1401;
    *(uint8_t*)0x7fff001fedee = t1402;
    *(uint8_t*)0x7fff001feded = t1403;
    *(uint8_t*)0x7fff001fedec = t1404;
    *(uint8_t*)0x7fff001fedeb = t1405;
    *(uint8_t*)0x7fff001fedea = t1406;
    *(uint8_t*)0x7fff001fede9 = t1407;
    *(uint64_t*)0x7fff001fede8 = v11047;

    // 0x1428f94e9: and esi, r9d
    *(bytes<0>*)<sym> = t1408;

    // 0x1428f94ec: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t1409;
    *(uint8_t*)0x7fff001fedde = t1410;
    *(uint8_t*)0x7fff001feddd = t1411;
    *(uint8_t*)0x7fff001feddc = t1412;
    *(uint8_t*)0x7fff001feddb = t1413;
    *(uint8_t*)0x7fff001fedda = t1414;
    *(uint8_t*)0x7fff001fedd9 = t1415;
    *(uint64_t*)0x7fff001fedd8 = v11069;

    // 0x1428f94f3: shl r9d, 0xb
    *(bytes<0>*)<sym> = t1416;

    // 0x1428f94f7: or r9d, r8d
    *(bytes<0>*)<sym> = t1417;

    // 0x1428f94fa: shr edi, 0x16
    *(bytes<0>*)<sym> = t1418;

    // 0x1428f94fd: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = t1419;
    *(uint8_t*)0x7fff001fed92 = t1420;
    *(uint8_t*)0x7fff001fed91 = t1421;
    *(uint32_t*)0x7fff001fed90 = v11105;

    // 0x1428f9505: cmp dx, si
    *(bytes<0>*)<sym> = t1422;

    // 0x1428f950d: test r12d, 0x7ff
    *(bytes<0>*)<sym> = t1408;

    // 0x1428f9518: and esi, ecx
    *(bytes<0>*)<sym> = t1423;

    // 0x1428f951a: or esi, eax
    *(bytes<0>*)<sym> = t1424;

    // 0x1428f9555: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f955d: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f9582: add edx, esi
    *(bytes<0>*)<sym> = t1425;

    // 0x1428f9584: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t1426;
    *(uint8_t*)0x7fff001fed7e = t1427;
    *(uint8_t*)0x7fff001fed7d = t1428;
    *(uint8_t*)0x7fff001fed7c = t1429;
    *(uint8_t*)0x7fff001fed7b = t1430;
    *(uint8_t*)0x7fff001fed7a = t1431;
    *(uint8_t*)0x7fff001fed79 = t1432;
    *(uint64_t*)0x7fff001fed78 = v11341;

    // 0x1428f958d: shl eax, 0x16
    *(bytes<0>*)<sym> = t1433;

    // 0x1428f9595: and r9d, ecx
    *(bytes<0>*)<sym> = t1434;

    // 0x1428f9598: or r9d, eax
    *(bytes<0>*)<sym> = t1435;

    // 0x1428f959e: shr r9d, cl
    *(bytes<0>*)<sym> = t1436;

    // 0x1428f95a1: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t1437;
    *(uint8_t*)0x7fff001fee26 = t1438;
    *(uint8_t*)0x7fff001fee25 = t1439;
    *(uint8_t*)0x7fff001fee24 = t1440;
    *(uint8_t*)0x7fff001fee23 = t1441;
    *(uint8_t*)0x7fff001fee22 = t1442;
    *(uint8_t*)0x7fff001fee21 = t1443;
    *(uint64_t*)0x7fff001fee20 = v11391;

    // 0x1428f95a5: lea r8d, [r9 + r11]
    *(bytes<0>*)<sym> = t1444;

    // 0x1428f95a9: and r11d, r9d
    *(bytes<0>*)<sym> = t1445;

    // 0x1428f95ac: add r11d, r11d
    *(bytes<0>*)<sym> = t1446;

    // 0x1428f95af: mov dword ptr [rbp - 0x30], r8d
    *(uint8_t*)0x7fff001fee03 = t1447;
    *(uint8_t*)0x7fff001fee02 = t1448;
    *(uint8_t*)0x7fff001fee01 = t1449;
    *(uint32_t*)0x7fff001fee00 = v11409;

    // 0x1428f95b3: sub r8d, r11d
    *(bytes<0>*)<sym> = t1450;

    // 0x1428f95bd: mov ecx, eax
    *(bytes<0>*)<sym> = t1451;

    // 0x1428f95ca: shl edx, cl
    *(bytes<0>*)<sym> = t1452;

    // 0x1428f95d1: and eax, 0x1f
    *(bytes<0>*)<sym> = t1453;

    // 0x1428f95d4: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t1454;
    *(uint8_t*)0x7fff001fed9a = t1455;
    *(uint8_t*)0x7fff001fed99 = t1456;
    *(uint32_t*)0x7fff001fed98 = v11479;

    // 0x1428f95dd: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1457;

    // 0x1428f95e5: imul ebx, eax
    *(bytes<0>*)<sym> = t1458;

    // 0x1428f95eb: shr edi, 5
    *(bytes<0>*)<sym> = t1459;

    // 0x1428f95ee: and edi, 0x1f
    *(bytes<0>*)<sym> = t1460;

    // 0x1428f95f3: imul edx, eax
    *(bytes<0>*)<sym> = t1461;

    // 0x1428f95f6: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = t1462;
    *(uint8_t*)0x7fff001fee2e = t1463;
    *(uint8_t*)0x7fff001fee2d = t1464;
    *(uint8_t*)0x7fff001fee2c = t1465;
    *(uint32_t*)0x7fff001fee2c = v11533;

    // 0x1428f95fb: shl eax, 5
    *(bytes<0>*)<sym> = t1466;

    // 0x1428f9601: shr ecx, 5
    *(bytes<0>*)<sym> = t1467;

    // 0x1428f9604: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1468;

    // 0x1428f960a: imul r9d, ecx
    *(bytes<0>*)<sym> = t1469;

    // 0x1428f960e: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t1470;
    *(uint8_t*)0x7fff001fedfa = t1471;
    *(uint8_t*)0x7fff001fedf9 = t1472;
    *(uint32_t*)0x7fff001fedf8 = v11565;

    // 0x1428f9617: shl esi, 5
    *(bytes<0>*)<sym> = t1473;

    // 0x1428f961a: add esi, ebx
    *(bytes<0>*)<sym> = t1474;

    // 0x1428f961f: add esi, eax
    *(bytes<0>*)<sym> = t1475;

    // 0x1428f9624: and esi, r8d
    *(bytes<0>*)<sym> = t1476;

    // 0x1428f9627: add esi, esi
    *(bytes<0>*)<sym> = t1477;

    // 0x1428f962c: sub eax, esi
    *(bytes<0>*)<sym> = t1478;

    // 0x1428f962e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1479;
    *(uint8_t*)0x7fff001fedf6 = t1480;
    *(uint8_t*)0x7fff001fedf5 = t1481;
    *(uint8_t*)0x7fff001fedf4 = t1482;
    *(uint8_t*)0x7fff001fedf3 = t1483;
    *(uint8_t*)0x7fff001fedf2 = t1484;
    *(uint8_t*)0x7fff001fedf1 = t1485;
    *(uint64_t*)0x7fff001fedf0 = v11641;

    // 0x1428f9632: mov dword ptr [rbp - 0xc8], r11d
    *(uint8_t*)0x7fff001fed6b = t1486;
    *(uint8_t*)0x7fff001fed6a = t1487;
    *(uint8_t*)0x7fff001fed69 = t1488;
    *(uint32_t*)0x7fff001fed68 = v11467;

    // 0x1428f963c: shr eax, 0xa
    *(bytes<0>*)<sym> = t1489;

    // 0x1428f963f: and eax, 0x1f
    *(bytes<0>*)<sym> = t1490;

    // 0x1428f9642: mov dword ptr [rbp - 0x70], r14d
    *(uint8_t*)0x7fff001fedc3 = t1491;
    *(uint8_t*)0x7fff001fedc2 = t1492;
    *(uint8_t*)0x7fff001fedc1 = t1493;
    *(uint32_t*)0x7fff001fedc0 = v11496;

    // 0x1428f9649: imul edx, eax
    *(bytes<0>*)<sym> = t1494;

    // 0x1428f964c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t1495;
    *(uint8_t*)0x7fff001fed4e = t1496;
    *(uint8_t*)0x7fff001fed4d = t1497;
    *(uint8_t*)0x7fff001fed4c = t1498;
    *(uint8_t*)0x7fff001fed4b = t1499;
    *(uint8_t*)0x7fff001fed4a = t1500;
    *(uint8_t*)0x7fff001fed49 = t1501;
    *(uint64_t*)0x7fff001fed48 = v11695;

    // 0x1428f9656: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = t1502;
    *(uint8_t*)0x7fff001fed5a = t1503;
    *(uint8_t*)0x7fff001fed59 = t1504;
    *(uint32_t*)0x7fff001fed58 = v11677;

    // 0x1428f965c: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = t1505;
    *(uint8_t*)0x7fff001fed62 = t1506;
    *(uint8_t*)0x7fff001fed61 = t1507;
    *(uint32_t*)0x7fff001fed60 = v11523;

    // 0x1428f9664: imul eax, ecx
    *(bytes<0>*)<sym> = t1508;

    // 0x1428f9667: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1509;
    *(uint8_t*)0x7fff001fecfe = t1510;
    *(uint8_t*)0x7fff001fecfd = t1511;
    *(uint8_t*)0x7fff001fecfc = t1512;
    *(uint8_t*)0x7fff001fecfb = t1513;
    *(uint8_t*)0x7fff001fecfa = t1514;
    *(uint8_t*)0x7fff001fecf9 = t1515;
    *(uint64_t*)0x7fff001fecf8 = v11729;

    // 0x1428f9671: shr ecx, 0xf
    *(bytes<0>*)<sym> = t1516;

    // 0x1428f9674: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1517;

    // 0x1428f9677: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = t1518;
    *(uint8_t*)0x7fff001fee0e = t1519;
    *(uint8_t*)0x7fff001fee0d = t1520;
    *(uint8_t*)0x7fff001fee0c = t1521;
    *(uint32_t*)0x7fff001fee0c = v11754;

    // 0x1428f967d: imul r11d, ecx
    *(bytes<0>*)<sym> = t1522;

    // 0x1428f9681: mov dword ptr [rbp - 0x20], r11d
    *(uint8_t*)0x7fff001fee13 = t1523;
    *(uint8_t*)0x7fff001fee12 = t1524;
    *(uint8_t*)0x7fff001fee11 = t1525;
    *(uint32_t*)0x7fff001fee10 = v11771;

    // 0x1428f9685: shl r11d, 5
    *(bytes<0>*)<sym> = t1526;

    // 0x1428f9689: lea r14d, [rax + rdx]
    *(bytes<0>*)<sym> = t1527;

    // 0x1428f968d: add r14d, r11d
    *(bytes<0>*)<sym> = t1528;

    // 0x1428f9692: imul eax, r12d
    *(bytes<0>*)<sym> = t1529;

    // 0x1428f9696: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1530;
    *(uint8_t*)0x7fff001fedce = t1531;
    *(uint8_t*)0x7fff001fedcd = t1532;
    *(uint8_t*)0x7fff001fedcc = t1533;
    *(uint8_t*)0x7fff001fedcb = t1534;
    *(uint8_t*)0x7fff001fedca = t1535;
    *(uint8_t*)0x7fff001fedc9 = t1536;
    *(uint64_t*)0x7fff001fedc8 = v11806;

    // 0x1428f969c: shl ecx, 5
    *(bytes<0>*)<sym> = t1537;

    // 0x1428f969f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t1538;
    *(uint8_t*)0x7fff001fedae = t1539;
    *(uint8_t*)0x7fff001fedad = t1540;
    *(uint8_t*)0x7fff001fedac = t1541;
    *(uint8_t*)0x7fff001fedab = t1542;
    *(uint8_t*)0x7fff001fedaa = t1543;
    *(uint8_t*)0x7fff001feda9 = t1544;
    *(uint64_t*)0x7fff001feda8 = v11824;

    // 0x1428f96a6: shr r15d, 5
    *(bytes<0>*)<sym> = t1545;

    // 0x1428f96aa: mov qword ptr [rbp - 0x1b0], r15
    *(uint8_t*)0x7fff001fec87 = t1546;
    *(uint8_t*)0x7fff001fec86 = t1547;
    *(uint8_t*)0x7fff001fec85 = t1548;
    *(uint8_t*)0x7fff001fec84 = t1549;
    *(uint8_t*)0x7fff001fec83 = t1550;
    *(uint8_t*)0x7fff001fec82 = t1551;
    *(uint8_t*)0x7fff001fec81 = t1552;
    *(uint64_t*)0x7fff001fec80 = v11843;

    // 0x1428f96b1: add r14d, ecx
    *(bytes<0>*)<sym> = t1553;

    // 0x1428f96b4: add r14d, r15d
    *(bytes<0>*)<sym> = t1554;

    // 0x1428f96c3: and esi, ecx
    *(bytes<0>*)<sym> = t1555;

    // 0x1428f96c8: and eax, ecx
    *(bytes<0>*)<sym> = t1556;

    // 0x1428f96cd: and r9d, ecx
    *(bytes<0>*)<sym> = t1557;

    // 0x1428f96db: and r10d, ecx
    *(bytes<0>*)<sym> = t1558;

    // 0x1428f96de: and r13d, ecx
    *(bytes<0>*)<sym> = t1559;

    // 0x1428f96e4: shr edi, 5
    *(bytes<0>*)<sym> = t1560;

    // 0x1428f96e7: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = t1561;
    *(uint8_t*)0x7fff001fee2e = t1562;
    *(uint8_t*)0x7fff001fee2d = t1563;
    *(uint8_t*)0x7fff001fee2c = t1564;
    *(uint32_t*)0x7fff001fee2c = v11935;

    // 0x1428f96ea: add r14d, edi
    *(bytes<0>*)<sym> = t1565;

    // 0x1428f96ef: cmp bx, r10w
    *(bytes<0>*)<sym> = t1566;

    // 0x1428f96f6: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = t1567;

    // 0x1428f96fc: add r14d, ecx
    *(bytes<0>*)<sym> = t1568;

    // 0x1428f9701: cmp r10w, r13w
    *(bytes<0>*)<sym> = t1569;

    // 0x1428f970b: mov r10d, ecx
    *(bytes<0>*)<sym> = t1570;

    // 0x1428f970e: mov dword ptr [rbp - 0x1b8], ecx
    *(uint32_t*)0x7fff001fec78 = t1570;

    // 0x1428f9718: shr edx, 0xa
    *(bytes<0>*)<sym> = t1571;

    // 0x1428f971f: lea edx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t1572;

    // 0x1428f9725: shr r13d, 0xa
    *(bytes<0>*)<sym> = t1573;

    // 0x1428f9729: and r13d, edx
    *(bytes<0>*)<sym> = t1574;

    // 0x1428f972c: mov dword ptr [rbp - 0x11c], r13d
    *(uint8_t*)0x7fff001fed17 = t1575;
    *(uint8_t*)0x7fff001fed16 = t1576;
    *(uint8_t*)0x7fff001fed15 = t1577;
    *(uint8_t*)0x7fff001fed14 = t1578;
    *(uint32_t*)0x7fff001fed14 = v12046;

    // 0x1428f9733: add r14d, r10d
    *(bytes<0>*)<sym> = t1579;

    // 0x1428f9739: shr edx, 0xa
    *(bytes<0>*)<sym> = t1580;

    // 0x1428f973f: shr r10d, 0xb
    *(bytes<0>*)<sym> = t1581;

    // 0x1428f9746: and edi, r12d
    *(bytes<0>*)<sym> = t1582;

    // 0x1428f9749: mov dword ptr [rbp - 0x1a8], edi
    *(uint8_t*)0x7fff001fec8b = t1583;
    *(uint8_t*)0x7fff001fec8a = t1584;
    *(uint8_t*)0x7fff001fec89 = t1585;
    *(uint32_t*)0x7fff001fec88 = v12092;

    // 0x1428f974f: add r10d, ecx
    *(bytes<0>*)<sym> = t1586;

    // 0x1428f9754: cmp si, ax
    *(bytes<0>*)<sym> = t1587;

    // 0x1428f975b: mov dword ptr [rbp - 0x1f8], edi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = t1588;
    *(uint32_t*)0x7fff001fec38 = t1589;

    // 0x1428f9763: cmp r9w, ax
    *(bytes<0>*)<sym> = t1590;

    // 0x1428f976a: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed18 = t1591;
    *(uint32_t*)0x7fff001fed18 = t1592;

    // 0x1428f9770: add r10d, edi
    *(bytes<0>*)<sym> = t1593;

    // 0x1428f9776: sub r10d, r13d
    *(bytes<0>*)<sym> = t1594;

    // 0x1428f9779: sub r10d, ecx
    *(bytes<0>*)<sym> = t1595;

    // 0x1428f977c: lea ecx, [rdx + r10*2]
    *(bytes<0>*)<sym> = t1596;

    // 0x1428f9783: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = t1597;
    *(uint8_t*)0x7fff001fed3a = t1598;
    *(uint8_t*)0x7fff001fed39 = t1599;
    *(uint32_t*)0x7fff001fed38 = v12193;

    // 0x1428f9789: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1600;

    // 0x1428f978c: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = t1601;
    *(uint8_t*)0x7fff001fed72 = t1602;
    *(uint8_t*)0x7fff001fed71 = t1603;
    *(uint32_t*)0x7fff001fed70 = v12205;

    // 0x1428f979a: imul edx, edi
    *(bytes<0>*)<sym> = t1604;

    // 0x1428f979d: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = t1605;
    *(uint8_t*)0x7fff001fedb2 = t1606;
    *(uint8_t*)0x7fff001fedb1 = t1607;
    *(uint32_t*)0x7fff001fedb0 = v12224;

    // 0x1428f97a2: imul esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1608;

    // 0x1428f97a6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t1609;
    *(uint8_t*)0x7fff001fee06 = t1610;
    *(uint8_t*)0x7fff001fee05 = t1611;
    *(uint8_t*)0x7fff001fee04 = t1612;
    *(uint8_t*)0x7fff001fee03 = t1613;
    *(uint8_t*)0x7fff001fee02 = t1614;
    *(uint8_t*)0x7fff001fee01 = t1615;
    *(uint64_t*)0x7fff001fee00 = v12239;

    // 0x1428f97ac: shl ecx, 5
    *(bytes<0>*)<sym> = t1616;

    // 0x1428f97af: add ecx, edx
    *(bytes<0>*)<sym> = t1617;

    // 0x1428f97b1: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t1618;
    *(uint8_t*)0x7fff001fec26 = t1619;
    *(uint8_t*)0x7fff001fec25 = t1620;
    *(uint8_t*)0x7fff001fec24 = t1621;
    *(uint8_t*)0x7fff001fec23 = t1622;
    *(uint8_t*)0x7fff001fec22 = t1623;
    *(uint8_t*)0x7fff001fec21 = t1624;
    *(uint64_t*)0x7fff001fec20 = v12265;

    // 0x1428f97b8: add r14d, ecx
    *(bytes<0>*)<sym> = t1625;

    // 0x1428f97be: shr ecx, 4
    *(bytes<0>*)<sym> = t1626;

    // 0x1428f97c1: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1627;

    // 0x1428f97c4: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = t1628;
    *(uint8_t*)0x7fff001fee1e = t1629;
    *(uint8_t*)0x7fff001fee1d = t1630;
    *(uint8_t*)0x7fff001fee1c = t1631;
    *(uint32_t*)0x7fff001fee1c = v12303;

    // 0x1428f97c7: imul ecx, edi
    *(bytes<0>*)<sym> = t1632;

    // 0x1428f97cf: shl edx, 5
    *(bytes<0>*)<sym> = t1633;

    // 0x1428f97d2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t1634;
    *(uint8_t*)0x7fff001feda6 = t1635;
    *(uint8_t*)0x7fff001feda5 = t1636;
    *(uint8_t*)0x7fff001feda4 = t1637;
    *(uint8_t*)0x7fff001feda3 = t1638;
    *(uint8_t*)0x7fff001feda2 = t1639;
    *(uint8_t*)0x7fff001feda1 = t1640;
    *(uint64_t*)0x7fff001feda0 = v12328;

    // 0x1428f97d9: add r14d, edx
    *(bytes<0>*)<sym> = t1641;

    // 0x1428f97df: shl r14d, 0xa
    *(bytes<0>*)<sym> = t1642;

    // 0x1428f97e3: or r14d, ebx
    *(bytes<0>*)<sym> = t1643;

    // 0x1428f97ea: add ecx, r14d
    *(bytes<0>*)<sym> = t1644;

    // 0x1428f97ed: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1645;
    *(uint8_t*)0x7fff001fedf6 = t1646;
    *(uint8_t*)0x7fff001fedf5 = t1647;
    *(uint8_t*)0x7fff001fedf4 = t1648;
    *(uint8_t*)0x7fff001fedf3 = t1649;
    *(uint8_t*)0x7fff001fedf2 = t1650;
    *(uint8_t*)0x7fff001fedf1 = t1651;
    *(uint64_t*)0x7fff001fedf0 = v12376;

    // 0x1428f97f1: add r14d, r8d
    *(bytes<0>*)<sym> = t1652;

    // 0x1428f97fa: and eax, r8d
    *(bytes<0>*)<sym> = t1653;

    // 0x1428f97fd: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = t1654;
    *(uint8_t*)0x7fff001fec42 = t1655;
    *(uint8_t*)0x7fff001fec41 = t1656;
    *(uint8_t*)0x7fff001fec40 = t1657;
    *(uint32_t*)0x7fff001fec40 = v12406;

    // 0x1428f9806: and eax, r8d
    *(bytes<0>*)<sym> = t1658;

    // 0x1428f9809: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1659;
    *(uint8_t*)0x7fff001fed36 = t1660;
    *(uint8_t*)0x7fff001fed35 = t1661;
    *(uint8_t*)0x7fff001fed34 = t1662;
    *(uint8_t*)0x7fff001fed33 = t1663;
    *(uint8_t*)0x7fff001fed32 = t1664;
    *(uint8_t*)0x7fff001fed31 = t1665;
    *(uint64_t*)0x7fff001fed30 = v12424;

    // 0x1428f9815: and edx, eax
    *(bytes<0>*)<sym> = t1666;

    // 0x1428f9817: mov dword ptr [rbp - 0x1f4], edx
    *(uint8_t*)0x7fff001fec3f = t1667;
    *(uint8_t*)0x7fff001fec3e = t1668;
    *(uint8_t*)0x7fff001fec3d = t1669;
    *(uint8_t*)0x7fff001fec3c = t1670;
    *(uint32_t*)0x7fff001fec3c = v12444;

    // 0x1428f981d: and ecx, r8d
    *(bytes<0>*)<sym> = t1671;

    // 0x1428f9820: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1672;
    *(uint8_t*)0x7fff001fed46 = t1673;
    *(uint8_t*)0x7fff001fed45 = t1674;
    *(uint8_t*)0x7fff001fed44 = t1675;
    *(uint8_t*)0x7fff001fed43 = t1676;
    *(uint8_t*)0x7fff001fed42 = t1677;
    *(uint8_t*)0x7fff001fed41 = t1678;
    *(uint64_t*)0x7fff001fed40 = v12460;

    // 0x1428f982e: mov ebx, esi
    *(bytes<0>*)<sym> = t1679;

    // 0x1428f983c: and r14d, r8d
    *(bytes<0>*)<sym> = t1680;

    // 0x1428f9841: cmp r9w, r14w
    *(bytes<0>*)<sym> = t1681;

    // 0x1428f9849: mov dword ptr [rbp - 0x148], esi
    *(uint32_t*)0x7fff001fece8 = t1682;

    // 0x1428f984f: add r13d, esi
    *(bytes<0>*)<sym> = t1683;

    // 0x1428f9852: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t1684;
    *(uint8_t*)0x7fff001fedd6 = t1685;
    *(uint8_t*)0x7fff001fedd5 = t1686;
    *(uint8_t*)0x7fff001fedd4 = t1687;
    *(uint8_t*)0x7fff001fedd3 = t1688;
    *(uint8_t*)0x7fff001fedd2 = t1689;
    *(uint8_t*)0x7fff001fedd1 = t1690;
    *(uint64_t*)0x7fff001fedd0 = v12535;

    // 0x1428f9858: cmp cx, r14w
    *(bytes<0>*)<sym> = t1691;

    // 0x1428f985f: mov dword ptr [rbp - 0x1fc], eax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = t1692;
    *(uint32_t*)0x7fff001fec34 = t1693;

    // 0x1428f986d: shr eax, 0x14
    *(bytes<0>*)<sym> = t1694;

    // 0x1428f9870: and eax, 0x1f
    *(bytes<0>*)<sym> = t1695;

    // 0x1428f9878: imul esi, eax
    *(bytes<0>*)<sym> = t1696;

    // 0x1428f987e: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t1697;
    *(uint8_t*)0x7fff001fec76 = t1698;
    *(uint8_t*)0x7fff001fec75 = t1699;
    *(uint8_t*)0x7fff001fec74 = t1700;
    *(uint8_t*)0x7fff001fec73 = t1701;
    *(uint8_t*)0x7fff001fec72 = t1702;
    *(uint8_t*)0x7fff001fec71 = t1703;
    *(uint64_t*)0x7fff001fec70 = v12603;

    // 0x1428f9888: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = t1704;
    *(uint8_t*)0x7fff001fed8e = t1705;
    *(uint8_t*)0x7fff001fed8d = t1706;
    *(uint8_t*)0x7fff001fed8c = t1707;
    *(uint32_t*)0x7fff001fed8c = v12590;

    // 0x1428f9899: imul esi, ebx
    *(bytes<0>*)<sym> = t1708;

    // 0x1428f989c: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t1709;
    *(uint8_t*)0x7fff001fec6e = t1710;
    *(uint8_t*)0x7fff001fec6d = t1711;
    *(uint8_t*)0x7fff001fec6c = t1712;
    *(uint8_t*)0x7fff001fec6b = t1713;
    *(uint8_t*)0x7fff001fec6a = t1714;
    *(uint8_t*)0x7fff001fec69 = t1715;
    *(uint64_t*)0x7fff001fec68 = v12636;

    // 0x1428f98a6: imul r14d, r8d
    *(bytes<0>*)<sym> = t1716;

    // 0x1428f98aa: mov dword ptr [rbp - 0x12c], r14d
    *(uint8_t*)0x7fff001fed07 = t1717;
    *(uint8_t*)0x7fff001fed06 = t1718;
    *(uint8_t*)0x7fff001fed05 = t1719;
    *(uint8_t*)0x7fff001fed04 = t1720;
    *(uint32_t*)0x7fff001fed04 = v12653;

    // 0x1428f98b4: shl eax, 5
    *(bytes<0>*)<sym> = t1721;

    // 0x1428f98b7: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = t1722;
    *(uint8_t*)0x7fff001fecda = t1723;
    *(uint8_t*)0x7fff001fecd9 = t1724;
    *(uint32_t*)0x7fff001fecd8 = v12667;

    // 0x1428f98bd: lea r15d, [rsi + r12]
    *(bytes<0>*)<sym> = t1725;

    // 0x1428f98c1: add r15d, eax
    *(bytes<0>*)<sym> = t1726;

    // 0x1428f98c6: shr eax, 0x19
    *(bytes<0>*)<sym> = t1727;

    // 0x1428f98c9: and eax, 0x1f
    *(bytes<0>*)<sym> = t1728;

    // 0x1428f98cc: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = t1729;
    *(uint8_t*)0x7fff001fed12 = t1730;
    *(uint8_t*)0x7fff001fed11 = t1731;
    *(uint8_t*)0x7fff001fed10 = t1732;
    *(uint32_t*)0x7fff001fed10 = v12704;

    // 0x1428f98d4: imul ecx, eax
    *(bytes<0>*)<sym> = t1733;

    // 0x1428f98d7: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = t1734;
    *(uint8_t*)0x7fff001fed0a = t1735;
    *(uint8_t*)0x7fff001fed09 = t1736;
    *(uint8_t*)0x7fff001fed08 = t1737;
    *(uint32_t*)0x7fff001fed08 = v12721;

    // 0x1428f98dd: shl ecx, 5
    *(bytes<0>*)<sym> = t1738;

    // 0x1428f98e0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t1739;
    *(uint8_t*)0x7fff001fed96 = t1740;
    *(uint8_t*)0x7fff001fed95 = t1741;
    *(uint8_t*)0x7fff001fed94 = t1742;
    *(uint8_t*)0x7fff001fed93 = t1743;
    *(uint8_t*)0x7fff001fed92 = t1744;
    *(uint8_t*)0x7fff001fed91 = t1745;
    *(uint64_t*)0x7fff001fed90 = v12734;

    // 0x1428f98eb: shr eax, 5
    *(bytes<0>*)<sym> = t1746;

    // 0x1428f98ee: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1747;
    *(uint8_t*)0x7fff001fedce = t1748;
    *(uint8_t*)0x7fff001fedcd = t1749;
    *(uint8_t*)0x7fff001fedcc = t1750;
    *(uint8_t*)0x7fff001fedcb = t1751;
    *(uint8_t*)0x7fff001fedca = t1752;
    *(uint8_t*)0x7fff001fedc9 = t1753;
    *(uint64_t*)0x7fff001fedc8 = v12755;

    // 0x1428f98f2: add eax, ecx
    *(bytes<0>*)<sym> = t1754;

    // 0x1428f98f4: add r15d, eax
    *(bytes<0>*)<sym> = t1755;

    // 0x1428f98f7: shr edx, 1
    *(bytes<0>*)<sym> = t1756;

    // 0x1428f98f9: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = t1757;
    *(uint8_t*)0x7fff001fed1e = t1758;
    *(uint8_t*)0x7fff001fed1d = t1759;
    *(uint8_t*)0x7fff001fed1c = t1760;
    *(uint32_t*)0x7fff001fed1c = v12791;

    // 0x1428f9902: shr eax, 5
    *(bytes<0>*)<sym> = t1761;

    // 0x1428f9905: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t1762;
    *(uint8_t*)0x7fff001fee12 = t1763;
    *(uint8_t*)0x7fff001fee11 = t1764;
    *(uint32_t*)0x7fff001fee10 = v12808;

    // 0x1428f9908: add r15d, eax
    *(bytes<0>*)<sym> = t1765;

    // 0x1428f9912: add r11d, edx
    *(bytes<0>*)<sym> = t1766;

    // 0x1428f991d: and eax, esi
    *(bytes<0>*)<sym> = t1767;

    // 0x1428f9921: cmp dx, ax
    *(bytes<0>*)<sym> = t1768;

    // 0x1428f9927: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed00 = t1769;
    *(uint32_t*)0x7fff001fed00 = t1770;

    // 0x1428f992d: add r11d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1771;

    // 0x1428f9934: add r15d, ecx
    *(bytes<0>*)<sym> = t1772;

    // 0x1428f9937: and r11d, esi
    *(bytes<0>*)<sym> = t1773;

    // 0x1428f993a: mov dword ptr [rbp - 0x1ec], r11d
    *(uint8_t*)0x7fff001fec47 = t1774;
    *(uint8_t*)0x7fff001fec46 = t1775;
    *(uint8_t*)0x7fff001fec45 = t1776;
    *(uint8_t*)0x7fff001fec44 = t1777;
    *(uint32_t*)0x7fff001fec44 = v12897;

    // 0x1428f9951: imul edx, ecx
    *(bytes<0>*)<sym> = t1778;

    // 0x1428f9954: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t1779;
    *(uint8_t*)0x7fff001fecce = t1780;
    *(uint8_t*)0x7fff001feccd = t1781;
    *(uint8_t*)0x7fff001feccc = t1782;
    *(uint8_t*)0x7fff001feccb = t1783;
    *(uint8_t*)0x7fff001fecca = t1784;
    *(uint8_t*)0x7fff001fecc9 = t1785;
    *(uint64_t*)0x7fff001fecc8 = v12919;

    // 0x1428f995d: cmp ax, r11w
    *(bytes<0>*)<sym> = t1786;

    // 0x1428f9965: mov dword ptr [rbp - 0xe0], edi
    *(uint32_t*)0x7fff001fed50 = t1787;

    // 0x1428f9972: imul edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1788;

    // 0x1428f9976: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t1789;
    *(uint8_t*)0x7fff001fedae = t1790;
    *(uint8_t*)0x7fff001fedad = t1791;
    *(uint8_t*)0x7fff001fedac = t1792;
    *(uint8_t*)0x7fff001fedab = t1793;
    *(uint8_t*)0x7fff001fedaa = t1794;
    *(uint8_t*)0x7fff001feda9 = t1795;
    *(uint64_t*)0x7fff001feda8 = v12963;

    // 0x1428f997d: imul r11d, ecx
    *(bytes<0>*)<sym> = t1796;

    // 0x1428f9981: mov dword ptr [rbp - 0x124], r11d
    *(uint8_t*)0x7fff001fed0f = t1797;
    *(uint8_t*)0x7fff001fed0e = t1798;
    *(uint8_t*)0x7fff001fed0d = t1799;
    *(uint8_t*)0x7fff001fed0c = t1800;
    *(uint32_t*)0x7fff001fed0c = v12978;

    // 0x1428f9988: shl r11d, 5
    *(bytes<0>*)<sym> = t1801;

    // 0x1428f9990: shr eax, 5
    *(bytes<0>*)<sym> = t1802;

    // 0x1428f9993: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1803;
    *(uint8_t*)0x7fff001fee06 = t1804;
    *(uint8_t*)0x7fff001fee05 = t1805;
    *(uint8_t*)0x7fff001fee04 = t1806;
    *(uint8_t*)0x7fff001fee03 = t1807;
    *(uint8_t*)0x7fff001fee02 = t1808;
    *(uint8_t*)0x7fff001fee01 = t1809;
    *(uint64_t*)0x7fff001fee00 = v13001;

    // 0x1428f9997: imul r12d, ebx
    *(bytes<0>*)<sym> = t1810;

    // 0x1428f999e: shl eax, 5
    *(bytes<0>*)<sym> = t1811;

    // 0x1428f99a1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1812;
    *(uint8_t*)0x7fff001fed86 = t1813;
    *(uint8_t*)0x7fff001fed85 = t1814;
    *(uint8_t*)0x7fff001fed84 = t1815;
    *(uint8_t*)0x7fff001fed83 = t1816;
    *(uint8_t*)0x7fff001fed82 = t1817;
    *(uint8_t*)0x7fff001fed81 = t1818;
    *(uint64_t*)0x7fff001fed80 = v13027;

    // 0x1428f99a8: shr r10d, 5
    *(bytes<0>*)<sym> = t1819;

    // 0x1428f99ac: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t1820;
    *(uint8_t*)0x7fff001fedbe = t1821;
    *(uint8_t*)0x7fff001fedbd = t1822;
    *(uint8_t*)0x7fff001fedbc = t1823;
    *(uint8_t*)0x7fff001fedbb = t1824;
    *(uint8_t*)0x7fff001fedba = t1825;
    *(uint8_t*)0x7fff001fedb9 = t1826;
    *(uint64_t*)0x7fff001fedb8 = v13046;

    // 0x1428f99bf: and eax, ecx
    *(bytes<0>*)<sym> = t1827;

    // 0x1428f99c3: cmp word ptr [rbp - 0x80], ax
    *(bytes<0>*)<sym> = t1828;

    // 0x1428f99ca: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = t1829;

    // 0x1428f99d7: lea r14d, [rdx + r13]
    *(bytes<0>*)<sym> = t1830;

    // 0x1428f99db: and r14d, ecx
    *(bytes<0>*)<sym> = t1831;

    // 0x1428f99e0: cmp ax, r14w
    *(bytes<0>*)<sym> = t1832;

    // 0x1428f99e7: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = t1833;

    // 0x1428f99ee: shr eax, 0xa
    *(bytes<0>*)<sym> = t1834;

    // 0x1428f99f8: lea eax, [rax + rbx*2]
    *(bytes<0>*)<sym> = t1835;

    // 0x1428f9a02: shr ecx, 0x15
    *(bytes<0>*)<sym> = t1836;

    // 0x1428f9a05: and ecx, eax
    *(bytes<0>*)<sym> = t1837;

    // 0x1428f9a07: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1838;
    *(uint8_t*)0x7fff001fee26 = t1839;
    *(uint8_t*)0x7fff001fee25 = t1840;
    *(uint8_t*)0x7fff001fee24 = t1841;
    *(uint8_t*)0x7fff001fee23 = t1842;
    *(uint8_t*)0x7fff001fee22 = t1843;
    *(uint8_t*)0x7fff001fee21 = t1844;
    *(uint64_t*)0x7fff001fee20 = v13167;

    // 0x1428f9a15: shr r10d, 9
    *(bytes<0>*)<sym> = t1845;

    // 0x1428f9a19: shr r8d, 0x16
    *(bytes<0>*)<sym> = t1846;

    // 0x1428f9a25: cmp word ptr [rbp - 0x1a8], si
    *(bytes<0>*)<sym> = t1847;

    // 0x1428f9a33: mov edi, dword ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = t1589;

    // 0x1428f9a39: add edx, edi
    *(bytes<0>*)<sym> = t1848;

    // 0x1428f9a3d: test edx, 0x7ff
    *(bytes<0>*)<sym> = t1849;

    // 0x1428f9a46: and ecx, edi
    *(bytes<0>*)<sym> = t1850;

    // 0x1428f9a48: or ecx, eax
    *(bytes<0>*)<sym> = t1851;

    // 0x1428f9a4c: cmp r9w, si
    *(bytes<0>*)<sym> = t1852;

    // 0x1428f9a59: mov esi, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t1592;

    // 0x1428f9a5f: add eax, esi
    *(bytes<0>*)<sym> = t1853;

    // 0x1428f9a61: neg eax
    *(bytes<0>*)<sym> = t1854;

    // 0x1428f9a67: test edi, 0x7ff
    *(bytes<0>*)<sym> = t1855;

    // 0x1428f9a70: and eax, esi
    *(bytes<0>*)<sym> = t1856;

    // 0x1428f9a72: or eax, edx
    *(bytes<0>*)<sym> = t1857;

    // 0x1428f9a74: add eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1858;

    // 0x1428f9a77: add r8d, ebx
    *(bytes<0>*)<sym> = t1859;

    // 0x1428f9a7a: add r8d, ecx
    *(bytes<0>*)<sym> = t1860;

    // 0x1428f9a7d: sub r8d, eax
    *(bytes<0>*)<sym> = t1861;

    // 0x1428f9a80: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t1862;
    *(uint8_t*)0x7fff001fedde = t1863;
    *(uint8_t*)0x7fff001feddd = t1864;
    *(uint8_t*)0x7fff001feddc = t1865;
    *(uint8_t*)0x7fff001feddb = t1866;
    *(uint8_t*)0x7fff001fedda = t1867;
    *(uint8_t*)0x7fff001fedd9 = t1868;
    *(uint64_t*)0x7fff001fedd8 = v13372;

    // 0x1428f9a8b: add eax, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t1869;

    // 0x1428f9a91: add eax, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t1870;

    // 0x1428f9a94: add eax, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t1871;

    // 0x1428f9a9a: add eax, dword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t1872;

    // 0x1428f9aa0: add eax, r13d
    *(bytes<0>*)<sym> = t1873;

    // 0x1428f9aa3: add eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t1874;

    // 0x1428f9aac: lea ecx, [r10 + r8*4]
    *(bytes<0>*)<sym> = t1875;

    // 0x1428f9ab0: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1876;

    // 0x1428f9ab3: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t1877;
    *(uint8_t*)0x7fff001fee22 = t1878;
    *(uint8_t*)0x7fff001fee21 = t1879;
    *(uint32_t*)0x7fff001fee20 = v13452;

    // 0x1428f9abe: imul edi, ebx
    *(bytes<0>*)<sym> = t1880;

    // 0x1428f9ac1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t1881;
    *(uint8_t*)0x7fff001fed7e = t1882;
    *(uint8_t*)0x7fff001fed7d = t1883;
    *(uint8_t*)0x7fff001fed7c = t1884;
    *(uint8_t*)0x7fff001fed7b = t1885;
    *(uint8_t*)0x7fff001fed7a = t1886;
    *(uint8_t*)0x7fff001fed79 = t1887;
    *(uint64_t*)0x7fff001fed78 = v13472;

    // 0x1428f9acd: and edx, eax
    *(bytes<0>*)<sym> = t1888;

    // 0x1428f9ad1: imul eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1889;

    // 0x1428f9ad5: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t1890;
    *(uint8_t*)0x7fff001fedea = t1891;
    *(uint8_t*)0x7fff001fede9 = t1892;
    *(uint32_t*)0x7fff001fede8 = v13499;

    // 0x1428f9ad8: shl eax, 5
    *(bytes<0>*)<sym> = t1893;

    // 0x1428f9ade: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1894;
    *(uint8_t*)0x7fff001feda6 = t1895;
    *(uint8_t*)0x7fff001feda5 = t1896;
    *(uint8_t*)0x7fff001feda4 = t1897;
    *(uint8_t*)0x7fff001feda3 = t1898;
    *(uint8_t*)0x7fff001feda2 = t1899;
    *(uint8_t*)0x7fff001feda1 = t1900;
    *(uint64_t*)0x7fff001feda0 = v13512;

    // 0x1428f9ae7: cmp r14w, dx
    *(bytes<0>*)<sym> = t1901;

    // 0x1428f9aee: mov edx, eax
    *(bytes<0>*)<sym> = t1902;

    // 0x1428f9af0: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = t1903;
    *(uint32_t*)0x7fff001fed18 = t1902;

    // 0x1428f9af9: shr ecx, 3
    *(bytes<0>*)<sym> = t1904;

    // 0x1428f9afc: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1905;

    // 0x1428f9aff: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = t1906;
    *(uint8_t*)0x7fff001fee2e = t1907;
    *(uint8_t*)0x7fff001fee2d = t1908;
    *(uint8_t*)0x7fff001fee2c = t1909;
    *(uint32_t*)0x7fff001fee2c = v13569;

    // 0x1428f9b02: imul ecx, ebx
    *(bytes<0>*)<sym> = t1910;

    // 0x1428f9b07: shl eax, 5
    *(bytes<0>*)<sym> = t1911;

    // 0x1428f9b0d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1912;
    *(uint8_t*)0x7fff001fecfe = t1913;
    *(uint8_t*)0x7fff001fecfd = t1914;
    *(uint8_t*)0x7fff001fecfc = t1915;
    *(uint8_t*)0x7fff001fecfb = t1916;
    *(uint8_t*)0x7fff001fecfa = t1917;
    *(uint8_t*)0x7fff001fecf9 = t1918;
    *(uint64_t*)0x7fff001fecf8 = v13592;

    // 0x1428f9b1c: cmp word ptr [rbp - 0x1ec], si
    *(bytes<0>*)<sym> = t1919;

    // 0x1428f9b29: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13629;

    // 0x1428f9b30: add r15d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t1920;

    // 0x1428f9b45: lea ebx, [r8 + rax]
    *(bytes<0>*)<sym> = t1921;

    // 0x1428f9b49: add ebx, r11d
    *(bytes<0>*)<sym> = t1922;

    // 0x1428f9b4c: add ebx, r15d
    *(bytes<0>*)<sym> = t1923;

    // 0x1428f9b5a: add r8d, eax
    *(bytes<0>*)<sym> = t1924;

    // 0x1428f9b5d: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t1925;
    *(uint8_t*)0x7fff001fec7e = t1926;
    *(uint8_t*)0x7fff001fec7d = t1927;
    *(uint8_t*)0x7fff001fec7c = t1928;
    *(uint8_t*)0x7fff001fec7b = t1929;
    *(uint8_t*)0x7fff001fec7a = t1930;
    *(uint8_t*)0x7fff001fec79 = t1931;
    *(uint64_t*)0x7fff001fec78 = v13683;

    // 0x1428f9b68: add eax, r8d
    *(bytes<0>*)<sym> = t1932;

    // 0x1428f9b6b: add ebx, eax
    *(bytes<0>*)<sym> = t1933;

    // 0x1428f9b6d: add ebx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t1934;

    // 0x1428f9b73: add ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1935;

    // 0x1428f9b76: add ebx, edx
    *(bytes<0>*)<sym> = t1936;

    // 0x1428f9b78: lea eax, [r14 + rdi]
    *(bytes<0>*)<sym> = t1937;

    // 0x1428f9b7c: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = t1938;
    *(uint8_t*)0x7fff001fec82 = t1939;
    *(uint8_t*)0x7fff001fec81 = t1940;
    *(uint32_t*)0x7fff001fec80 = v13749;

    // 0x1428f9b82: add ebx, eax
    *(bytes<0>*)<sym> = t1941;

    // 0x1428f9b84: lea eax, [r10 + r13]
    *(bytes<0>*)<sym> = t1942;

    // 0x1428f9b88: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = t1943;
    *(uint8_t*)0x7fff001fed16 = t1944;
    *(uint8_t*)0x7fff001fed15 = t1945;
    *(uint8_t*)0x7fff001fed14 = t1946;
    *(uint32_t*)0x7fff001fed14 = v13768;

    // 0x1428f9b8e: add ebx, eax
    *(bytes<0>*)<sym> = t1947;

    // 0x1428f9b92: shl eax, 9
    *(bytes<0>*)<sym> = t1948;

    // 0x1428f9b95: add eax, dword ptr [rbp - 0x114]
    *(bytes<0>*)<sym> = t1949;

    // 0x1428f9b9e: shl ebx, 0xa
    *(bytes<0>*)<sym> = t1950;

    // 0x1428f9ba1: or ebx, esi
    *(bytes<0>*)<sym> = t1951;

    // 0x1428f9ba3: and ebx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t1952;

    // 0x1428f9bae: and r14d, esi
    *(bytes<0>*)<sym> = t1953;

    // 0x1428f9bb1: mov dword ptr [rbp - 0x114], r14d
    *(uint8_t*)0x7fff001fed1f = t1954;
    *(uint8_t*)0x7fff001fed1e = t1955;
    *(uint8_t*)0x7fff001fed1d = t1956;
    *(uint8_t*)0x7fff001fed1c = t1957;
    *(uint32_t*)0x7fff001fed1c = v13834;

    // 0x1428f9bb8: mov edi, dword ptr [rbp - 0x1fc]
    *(bytes<0>*)<sym> = t1693;

    // 0x1428f9bbe: add ebx, edi
    *(bytes<0>*)<sym> = t1958;

    // 0x1428f9bc4: lea esi, [rax + r10]
    *(bytes<0>*)<sym> = t1959;

    // 0x1428f9bc8: sub r10d, ebx
    *(bytes<0>*)<sym> = t1960;

    // 0x1428f9bcb: add r10d, eax
    *(bytes<0>*)<sym> = t1961;

    // 0x1428f9bce: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t1962;
    *(uint8_t*)0x7fff001fedd6 = t1963;
    *(uint8_t*)0x7fff001fedd5 = t1964;
    *(uint8_t*)0x7fff001fedd4 = t1965;
    *(uint8_t*)0x7fff001fedd3 = t1966;
    *(uint8_t*)0x7fff001fedd2 = t1967;
    *(uint8_t*)0x7fff001fedd1 = t1968;
    *(uint64_t*)0x7fff001fedd0 = v13876;

    // 0x1428f9bdb: and edx, r13d
    *(bytes<0>*)<sym> = t1969;

    // 0x1428f9be1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t1970;
    *(uint8_t*)0x7fff001fed3e = t1971;
    *(uint8_t*)0x7fff001fed3d = t1972;
    *(uint8_t*)0x7fff001fed3c = t1973;
    *(uint8_t*)0x7fff001fed3b = t1974;
    *(uint8_t*)0x7fff001fed3a = t1975;
    *(uint8_t*)0x7fff001fed39 = t1976;
    *(uint64_t*)0x7fff001fed38 = v13900;

    // 0x1428f9be8: shl r10d, 0xb
    *(bytes<0>*)<sym> = t1977;

    // 0x1428f9bec: add r10d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t1978;

    // 0x1428f9bf3: and esi, r13d
    *(bytes<0>*)<sym> = t1979;

    // 0x1428f9bf8: cmp r9w, si
    *(bytes<0>*)<sym> = t1980;

    // 0x1428f9bff: mov r9d, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t1682;

    // 0x1428f9c06: add eax, r9d
    *(bytes<0>*)<sym> = t1981;

    // 0x1428f9c09: test eax, 0x7ff
    *(bytes<0>*)<sym> = t1982;

    // 0x1428f9c16: and eax, r9d
    *(bytes<0>*)<sym> = t1983;

    // 0x1428f9c19: or eax, edx
    *(bytes<0>*)<sym> = t1984;

    // 0x1428f9c1b: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = t1985;
    *(uint8_t*)0x7fff001fece2 = t1986;
    *(uint8_t*)0x7fff001fece1 = t1987;
    *(uint32_t*)0x7fff001fece0 = v13993;

    // 0x1428f9c23: cmp r8w, si
    *(bytes<0>*)<sym> = t1988;

    // 0x1428f9c2a: test ebx, 0x7ff
    *(bytes<0>*)<sym> = t1989;

    // 0x1428f9c38: and edx, edi
    *(bytes<0>*)<sym> = t1990;

    // 0x1428f9c3a: or edx, eax
    *(bytes<0>*)<sym> = t1991;

    // 0x1428f9c3c: mov dword ptr [rbp - 0x148], edx
    *(uint8_t*)0x7fff001feceb = t1992;
    *(uint8_t*)0x7fff001fecea = t1993;
    *(uint8_t*)0x7fff001fece9 = t1994;
    *(uint32_t*)0x7fff001fece8 = v14044;

    // 0x1428f9c48: shr eax, 0x1e
    *(bytes<0>*)<sym> = t1995;

    // 0x1428f9c4b: imul eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t1996;

    // 0x1428f9c55: imul edx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1997;

    // 0x1428f9c5c: add edx, eax
    *(bytes<0>*)<sym> = t1998;

    // 0x1428f9c64: shr eax, 5
    *(bytes<0>*)<sym> = t1999;

    // 0x1428f9c67: add eax, edx
    *(bytes<0>*)<sym> = t2000;

    // 0x1428f9c71: shr eax, 5
    *(bytes<0>*)<sym> = t2001;

    // 0x1428f9c74: add eax, edx
    *(bytes<0>*)<sym> = t2002;

    // 0x1428f9c7c: shr eax, 2
    *(bytes<0>*)<sym> = t2003;

    // 0x1428f9c7f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t2004;
    *(uint8_t*)0x7fff001fed66 = t2005;
    *(uint8_t*)0x7fff001fed65 = t2006;
    *(uint8_t*)0x7fff001fed64 = t2007;
    *(uint8_t*)0x7fff001fed63 = t2008;
    *(uint8_t*)0x7fff001fed62 = t2009;
    *(uint8_t*)0x7fff001fed61 = t2010;
    *(uint64_t*)0x7fff001fed60 = v14135;

    // 0x1428f9c94: add edi, ebx
    *(bytes<0>*)<sym> = t2011;

    // 0x1428f9c9d: and eax, esi
    *(bytes<0>*)<sym> = t2012;

    // 0x1428f9ca1: cmp bx, ax
    *(bytes<0>*)<sym> = t2013;

    // 0x1428f9ca7: add edi, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t2014;

    // 0x1428f9cad: and edi, esi
    *(bytes<0>*)<sym> = t2015;

    // 0x1428f9caf: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t2016;
    *(uint8_t*)0x7fff001fed96 = t2017;
    *(uint8_t*)0x7fff001fed95 = t2018;
    *(uint8_t*)0x7fff001fed94 = t2019;
    *(uint8_t*)0x7fff001fed93 = t2020;
    *(uint8_t*)0x7fff001fed92 = t2021;
    *(uint8_t*)0x7fff001fed91 = t2022;
    *(uint64_t*)0x7fff001fed90 = v14205;

    // 0x1428f9cbb: cmp di, ax
    *(bytes<0>*)<sym> = t2023;

    // 0x1428f9cc8: imul eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t2024;

    // 0x1428f9cd2: imul esi, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t2025;

    // 0x1428f9cd6: add esi, eax
    *(bytes<0>*)<sym> = t2026;

    // 0x1428f9cd8: shr r12d, 5
    *(bytes<0>*)<sym> = t2027;

    // 0x1428f9cdc: add r12d, esi
    *(bytes<0>*)<sym> = t2028;

    // 0x1428f9cdf: add r12d, edx
    *(bytes<0>*)<sym> = t2029;

    // 0x1428f9ce8: shr eax, 5
    *(bytes<0>*)<sym> = t2030;

    // 0x1428f9ceb: add eax, r12d
    *(bytes<0>*)<sym> = t2031;

    // 0x1428f9cff: lea eax, [r12 + r15]
    *(bytes<0>*)<sym> = t2032;

    // 0x1428f9d05: and edx, ebx
    *(bytes<0>*)<sym> = t2033;

    // 0x1428f9d0a: cmp r15w, dx
    *(bytes<0>*)<sym> = t2034;

    // 0x1428f9d12: add eax, r11d
    *(bytes<0>*)<sym> = t2035;

    // 0x1428f9d15: and eax, ebx
    *(bytes<0>*)<sym> = t2036;

    // 0x1428f9d17: cmp ax, dx
    *(bytes<0>*)<sym> = t2037;

    // 0x1428f9d21: imul edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t2038;

    // 0x1428f9d28: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t2039;
    *(uint8_t*)0x7fff001fee22 = t2040;
    *(uint8_t*)0x7fff001fee21 = t2041;
    *(uint32_t*)0x7fff001fee20 = v14380;

    // 0x1428f9d32: shr r9d, 8
    *(bytes<0>*)<sym> = t2042;

    // 0x1428f9d36: and r9d, 3
    *(bytes<0>*)<sym> = t2043;

    // 0x1428f9d3a: imul r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t2044;

    // 0x1428f9d45: imul edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t2045;

    // 0x1428f9d49: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = t2046;
    *(uint8_t*)0x7fff001fee2e = t2047;
    *(uint8_t*)0x7fff001fee2d = t2048;
    *(uint8_t*)0x7fff001fee2c = t2049;
    *(uint32_t*)0x7fff001fee2c = v14419;

    // 0x1428f9d4c: shr ecx, 5
    *(bytes<0>*)<sym> = t2050;

    // 0x1428f9d4f: shr dword ptr [rbp - 0x48], 5
    *(uint8_t*)0x7fff001fedeb = t2051;
    *(uint8_t*)0x7fff001fedea = t2052;
    *(uint8_t*)0x7fff001fede9 = t2053;
    *(uint32_t*)0x7fff001fede8 = t2054;

    // 0x1428f9d5a: add edi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t2055;

    // 0x1428f9d60: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t2056;
    *(uint8_t*)0x7fff001feda6 = t2057;
    *(uint8_t*)0x7fff001feda5 = t2058;
    *(uint8_t*)0x7fff001feda4 = t2059;
    *(uint8_t*)0x7fff001feda3 = t2060;
    *(uint8_t*)0x7fff001feda2 = t2061;
    *(uint8_t*)0x7fff001feda1 = t2062;
    *(uint64_t*)0x7fff001feda0 = v14454;

    // 0x1428f9d6f: and r14d, edx
    *(bytes<0>*)<sym> = t2063;

    // 0x1428f9d79: lea ebx, [rdi + r8]
    *(bytes<0>*)<sym> = t2064;

    // 0x1428f9d7d: and ebx, edx
    *(bytes<0>*)<sym> = t2065;

    // 0x1428f9d7f: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = t2066;
    *(uint8_t*)0x7fff001fed9a = t2067;
    *(uint8_t*)0x7fff001fed99 = t2068;
    *(uint32_t*)0x7fff001fed98 = v14490;

    // 0x1428f9d8c: cmp r14w, bx
    *(bytes<0>*)<sym> = t2069;

    // 0x1428f9d93: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = t2070;

    // 0x1428f9d99: add ebx, dword ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = t2071;

    // 0x1428f9d9f: add ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t2072;

    // 0x1428f9da2: add ebx, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t2073;

    // 0x1428f9da8: add ebx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t2074;

    // 0x1428f9dae: add ebx, r15d
    *(bytes<0>*)<sym> = t2075;

    // 0x1428f9db1: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = t2076;
    *(uint8_t*)0x7fff001fee12 = t2077;
    *(uint8_t*)0x7fff001fee11 = t2078;
    *(uint32_t*)0x7fff001fee10 = v14569;

    // 0x1428f9db4: add r12d, r11d
    *(bytes<0>*)<sym> = t2079;

    // 0x1428f9db7: add r12d, ebx
    *(bytes<0>*)<sym> = t2080;

    // 0x1428f9dba: add r12d, dword ptr [rbp - 0x1a8]
    *(bytes<0>*)<sym> = t2081;

    // 0x1428f9dc1: and r12d, edi
    *(bytes<0>*)<sym> = t2082;

    // 0x1428f9dc7: cmp ax, r12w
    *(bytes<0>*)<sym> = t2083;

    // 0x1428f9dda: add r8d, eax
    *(bytes<0>*)<sym> = t2084;

    // 0x1428f9de1: add r8d, edx
    *(bytes<0>*)<sym> = t2085;

    // 0x1428f9de4: mov esi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t1829;

    // 0x1428f9dea: add r8d, esi
    *(bytes<0>*)<sym> = t2086;

    // 0x1428f9ded: mov edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1833;

    // 0x1428f9df0: add r8d, edi
    *(bytes<0>*)<sym> = t2087;

    // 0x1428f9df3: mov ebx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t1902;

    // 0x1428f9df9: add r8d, ebx
    *(bytes<0>*)<sym> = t2088;

    // 0x1428f9dfc: add r8d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t2089;

    // 0x1428f9e03: add r8d, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t2090;

    // 0x1428f9e0a: add r11d, eax
    *(bytes<0>*)<sym> = t2091;

    // 0x1428f9e0d: add r11d, dword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t2092;

    // 0x1428f9e14: add r11d, edx
    *(bytes<0>*)<sym> = t2093;

    // 0x1428f9e17: add r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t2094;

    // 0x1428f9e1b: add r11d, esi
    *(bytes<0>*)<sym> = t2095;

    // 0x1428f9e1e: add r11d, edi
    *(bytes<0>*)<sym> = t2096;

    // 0x1428f9e21: add r11d, ebx
    *(bytes<0>*)<sym> = t2097;

    // 0x1428f9e24: add r11d, dword ptr [rbp - 0x1b0]
    *(bytes<0>*)<sym> = t2098;

    // 0x1428f9e2b: add r11d, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t2099;

    // 0x1428f9e37: and r8d, eax
    *(bytes<0>*)<sym> = t2100;

    // 0x1428f9e3a: and r11d, eax
    *(bytes<0>*)<sym> = t2101;

    // 0x1428f9e3f: cmp r12w, r11w
    *(bytes<0>*)<sym> = t2102;

    // 0x1428f9e46: add r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t2103;

    // 0x1428f9e4a: add r9d, r13d
    *(bytes<0>*)<sym> = t2104;

    // 0x1428f9e4d: add ecx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t2105;

    // 0x1428f9e50: add ecx, r9d
    *(bytes<0>*)<sym> = t2106;

    // 0x1428f9e53: add ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t2107;

    // 0x1428f9e56: cmp r14w, word ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t2108;

    // 0x1428f9e62: cmp r8w, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t2109;

    // 0x1428f9e74: cmp dx, word ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t2110;

    // 0x1428f9e7e: shr edx, 1
    *(bytes<0>*)<sym> = t2111;

    // 0x1428f9e80: mov eax, ecx
    *(bytes<0>*)<sym> = t2112;

    // 0x1428f9e82: shl ecx, 9
    *(bytes<0>*)<sym> = t2113;

    // 0x1428f9e85: or ecx, edx
    *(bytes<0>*)<sym> = t2114;

    // 0x1428f9e8e: shr edx, 0xa
    *(bytes<0>*)<sym> = t2115;

    // 0x1428f9e95: lea edx, [rdx + rsi*2]
    *(bytes<0>*)<sym> = t2116;

    // 0x1428f9e98: and ecx, edx
    *(bytes<0>*)<sym> = t2117;

    // 0x1428f9e9a: add ecx, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t2118;

    // 0x1428f9ea7: add r15d, esi
    *(bytes<0>*)<sym> = t2119;

    // 0x1428f9eaa: add r15d, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t2120;

    // 0x1428f9eb1: shl eax, 8
    *(bytes<0>*)<sym> = t2121;

    // 0x1428f9eb4: add r15d, eax
    *(bytes<0>*)<sym> = t2122;

    // 0x1428f9eb7: sub r15d, ecx
    *(bytes<0>*)<sym> = t2123;

    // 0x1428f9ebd: shl eax, 0x16
    *(bytes<0>*)<sym> = t2124;

    // 0x1428f9ec6: and r10d, r11d
    *(bytes<0>*)<sym> = t2125;

    // 0x1428f9ec9: or r10d, eax
    *(bytes<0>*)<sym> = t2126;

    // 0x1428f9ed2: shr r10d, cl
    *(bytes<0>*)<sym> = t2127;

    // 0x1428f9ed9: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t2128;

    // 0x1428f9edd: and eax, r10d
    *(bytes<0>*)<sym> = t2129;

    // 0x1428f9ee0: add eax, eax
    *(bytes<0>*)<sym> = t2130;

    // 0x1428f9ee4: sub esi, eax
    *(bytes<0>*)<sym> = t2131;

    // 0x1428f9eed: shr eax, 0xa
    *(bytes<0>*)<sym> = t2132;

    // 0x1428f9ef4: lea ecx, [rax + r12*2]
    *(bytes<0>*)<sym> = t2133;

    // 0x1428f9efb: shr eax, 0xa
    *(bytes<0>*)<sym> = t2134;

    // 0x1428f9efe: and eax, ecx
    *(bytes<0>*)<sym> = t2135;

    // 0x1428f9f08: and edx, edi
    *(bytes<0>*)<sym> = t2136;

    // 0x1428f9f0a: and ebx, edi
    *(bytes<0>*)<sym> = t2137;

    // 0x1428f9f0c: and esi, edi
    *(bytes<0>*)<sym> = t2138;

    // 0x1428f9f11: shr ecx, 0xb
    *(bytes<0>*)<sym> = t2139;

    // 0x1428f9f17: and r9d, edi
    *(bytes<0>*)<sym> = t2140;

    // 0x1428f9f1a: add ecx, r12d
    *(bytes<0>*)<sym> = t2141;

    // 0x1428f9f1f: cmp dx, bx
    *(bytes<0>*)<sym> = t2142;

    // 0x1428f9f28: cmp si, bx
    *(bytes<0>*)<sym> = t2143;

    // 0x1428f9f2e: add ecx, edi
    *(bytes<0>*)<sym> = t2144;

    // 0x1428f9f32: sub ecx, eax
    *(bytes<0>*)<sym> = t2145;

    // 0x1428f9f34: sub ecx, edx
    *(bytes<0>*)<sym> = t2146;

    // 0x1428f9f39: shl ecx, 0xb
    *(bytes<0>*)<sym> = t2147;

    // 0x1428f9f3c: or ecx, esi
    *(bytes<0>*)<sym> = t2148;

    // 0x1428f9f45: shr esi, 0xa
    *(bytes<0>*)<sym> = t2149;

    // 0x1428f9f48: lea r8d, [rsi + r15*2]
    *(bytes<0>*)<sym> = t2150;

    // 0x1428f9f4f: shr r10d, 0x15
    *(bytes<0>*)<sym> = t2151;

    // 0x1428f9f53: and r10d, r8d
    *(bytes<0>*)<sym> = t2152;

    // 0x1428f9f5c: and ebx, r8d
    *(bytes<0>*)<sym> = t2153;

    // 0x1428f9f5f: and r14d, r8d
    *(bytes<0>*)<sym> = t2154;

    // 0x1428f9f62: shr esi, 0x16
    *(bytes<0>*)<sym> = t2155;

    // 0x1428f9f68: cmp r9w, bx
    *(bytes<0>*)<sym> = t2156;

    // 0x1428f9f70: add r12d, edi
    *(bytes<0>*)<sym> = t2157;

    // 0x1428f9f76: test r12d, 0x7ff
    *(bytes<0>*)<sym> = t2158;

    // 0x1428f9f81: and r9d, edi
    *(bytes<0>*)<sym> = t2159;

    // 0x1428f9f84: or r9d, r8d
    *(bytes<0>*)<sym> = t2160;

    // 0x1428f9f89: cmp r14w, bx
    *(bytes<0>*)<sym> = t2161;

    // 0x1428f9f91: add eax, edx
    *(bytes<0>*)<sym> = t2162;

    // 0x1428f9f93: neg eax
    *(bytes<0>*)<sym> = t2163;

    // 0x1428f9f97: test eax, 0x7ff
    *(bytes<0>*)<sym> = t2164;

    // 0x1428f9f9f: and ebx, edx
    *(bytes<0>*)<sym> = t2165;

    // 0x1428f9fa1: or ebx, edi
    *(bytes<0>*)<sym> = t2166;

    // 0x1428f9fa3: add ebx, r10d
    *(bytes<0>*)<sym> = t2167;

    // 0x1428f9fa6: add esi, r15d
    *(bytes<0>*)<sym> = t2168;

    // 0x1428f9fa9: add esi, r9d
    *(bytes<0>*)<sym> = t2169;

    // 0x1428f9fac: sub esi, ebx
    *(bytes<0>*)<sym> = t2170;

    // 0x1428f9fb0: shl eax, 0x16
    *(bytes<0>*)<sym> = t2171;

    // 0x1428f9fb3: and ecx, r11d
    *(bytes<0>*)<sym> = t2172;

    // 0x1428f9fb6: or ecx, eax
    *(bytes<0>*)<sym> = t2173;

    // 0x1428f9fbd: and ebx, ecx
    *(bytes<0>*)<sym> = t2174;

    // 0x1428f9fc4: and ecx, edx
    *(bytes<0>*)<sym> = t2175;

    // 0x1428f9fcf: imul edi, r8d
    *(bytes<0>*)<sym> = t2176;

    // 0x1428f9fd3: mov dword ptr [rbp - 0x38], edi
    *(uint8_t*)0x7fff001fedfb = t2177;
    *(uint8_t*)0x7fff001fedfa = t2178;
    *(uint8_t*)0x7fff001fedf9 = t2179;
    *(uint32_t*)0x7fff001fedf8 = v15541;

    // 0x1428f9fd9: shr edx, 0xf
    *(bytes<0>*)<sym> = t2180;

    // 0x1428f9fdc: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t2181;
    *(uint8_t*)0x7fff001fede2 = t2182;
    *(uint8_t*)0x7fff001fede1 = t2183;
    *(uint32_t*)0x7fff001fede0 = v15555;

    // 0x1428f9fe2: imul r10d, edx
    *(bytes<0>*)<sym> = t2184;

    // 0x1428f9fe9: shl r9d, 0xf
    *(bytes<0>*)<sym> = t2185;

    // 0x1428f9fed: add r9d, edi
    *(bytes<0>*)<sym> = t2186;

    // 0x1428f9ff0: shr ebx, 0xf
    *(bytes<0>*)<sym> = t2187;

    // 0x1428f9ff3: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = t2188;
    *(uint8_t*)0x7fff001fedf2 = t2189;
    *(uint8_t*)0x7fff001fedf1 = t2190;
    *(uint32_t*)0x7fff001fedf0 = v15596;

    // 0x1428f9ff6: imul ebx, r8d
    *(bytes<0>*)<sym> = t2191;

    // 0x1428f9ffc: shl edx, 0xf
    *(bytes<0>*)<sym> = t2192;

    // 0x1428f9fff: add edx, r9d
    *(bytes<0>*)<sym> = t2193;

    // 0x1428fa007: and r9d, eax
    *(bytes<0>*)<sym> = t2194;

    // 0x1428fa00d: and r8d, eax
    *(bytes<0>*)<sym> = t2195;

    // 0x1428fa019: and r11d, r14d
    *(bytes<0>*)<sym> = t2196;

    // 0x1428fa023: lea r13d, [rax - 0x4a843263]
    *(bytes<0>*)<sym> = t2197;

    // 0x1428fa02a: add eax, edx
    *(bytes<0>*)<sym> = t2198;

    // 0x1428fa02c: add eax, 0xb57bcd9d
    *(bytes<0>*)<sym> = t2199;

    // 0x1428fa031: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t2200;
    *(uint8_t*)0x7fff001fee02 = t2201;
    *(uint8_t*)0x7fff001fee01 = t2202;
    *(uint32_t*)0x7fff001fee00 = v15681;

    // 0x1428fa036: and edi, r14d
    *(bytes<0>*)<sym> = t2203;

    // 0x1428fa041: shr r14d, 0xb
    *(bytes<0>*)<sym> = t2204;

    // 0x1428fa045: shr edx, 0xb
    *(bytes<0>*)<sym> = t2205;

    // 0x1428fa04b: and r12d, eax
    *(bytes<0>*)<sym> = t2206;

    // 0x1428fa051: cmp r11w, di
    *(bytes<0>*)<sym> = t2207;

    // 0x1428fa055: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t2208;
    *(uint8_t*)0x7fff001fee26 = t2209;
    *(uint8_t*)0x7fff001fee25 = t2210;
    *(uint8_t*)0x7fff001fee24 = t2211;
    *(uint8_t*)0x7fff001fee23 = t2212;
    *(uint8_t*)0x7fff001fee22 = t2213;
    *(uint8_t*)0x7fff001fee21 = t2214;
    *(uint64_t*)0x7fff001fee20 = v15700;

    // 0x1428fa05d: add r14d, r15d
    *(bytes<0>*)<sym> = t2215;

    // 0x1428fa060: add edx, r14d
    *(bytes<0>*)<sym> = t2216;

    // 0x1428fa063: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t2217;
    *(uint8_t*)0x7fff001fee16 = t2218;
    *(uint8_t*)0x7fff001fee15 = t2219;
    *(uint8_t*)0x7fff001fee14 = t2220;
    *(uint8_t*)0x7fff001fee13 = t2221;
    *(uint8_t*)0x7fff001fee12 = t2222;
    *(uint8_t*)0x7fff001fee11 = t2223;
    *(uint64_t*)0x7fff001fee10 = v15775;

    // 0x1428fa06a: and r11d, eax
    *(bytes<0>*)<sym> = t2224;

    // 0x1428fa06d: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t2225;
    *(uint8_t*)0x7fff001fedce = t2226;
    *(uint8_t*)0x7fff001fedcd = t2227;
    *(uint8_t*)0x7fff001fedcc = t2228;
    *(uint8_t*)0x7fff001fedcb = t2229;
    *(uint8_t*)0x7fff001fedca = t2230;
    *(uint8_t*)0x7fff001fedc9 = t2231;
    *(uint64_t*)0x7fff001fedc8 = v15797;

    // 0x1428fa071: shl edx, 0xb
    *(bytes<0>*)<sym> = t2232;

    // 0x1428fa074: or edx, edi
    *(bytes<0>*)<sym> = t2233;

    // 0x1428fa076: shr r13d, 0x16
    *(bytes<0>*)<sym> = t2234;

    // 0x1428fa07c: cmp r12w, r11w
    *(bytes<0>*)<sym> = t2235;

    // 0x1428fa086: test r14d, 0x7ff
    *(bytes<0>*)<sym> = t2236;

    // 0x1428fa091: and r11d, r15d
    *(bytes<0>*)<sym> = t2237;

    // 0x1428fa094: or r11d, eax
    *(bytes<0>*)<sym> = t2238;

    // 0x1428fa09a: imul edi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t2239;

    // 0x1428fa09e: shr esi, 8
    *(bytes<0>*)<sym> = t2240;

    // 0x1428fa0a1: and esi, 3
    *(bytes<0>*)<sym> = t2241;

    // 0x1428fa0a4: imul esi, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t2242;

    // 0x1428fa0b6: imul eax, ecx
    *(bytes<0>*)<sym> = t2243;

    // 0x1428fa0b9: add eax, esi
    *(bytes<0>*)<sym> = t2244;

    // 0x1428fa0bb: add eax, edi
    *(bytes<0>*)<sym> = t2245;

    // 0x1428fa0bd: shr r10d, 0xf
    *(bytes<0>*)<sym> = t2246;

    // 0x1428fa0c1: add r10d, eax
    *(bytes<0>*)<sym> = t2247;

    // 0x1428fa0c4: shr ebx, 0xf
    *(bytes<0>*)<sym> = t2248;

    // 0x1428fa0c7: add ebx, r10d
    *(bytes<0>*)<sym> = t2249;

    // 0x1428fa0cd: shr esi, 0x16
    *(bytes<0>*)<sym> = t2250;

    // 0x1428fa0d2: cmp dword ptr [rbp - 0x38], r9d
    *(bytes<0>*)<sym> = t2251;

    // 0x1428fa0d9: add eax, ebx
    *(bytes<0>*)<sym> = t2252;

    // 0x1428fa0dd: cmp r9d, r8d
    *(bytes<0>*)<sym> = t2253;

    // 0x1428fa0e3: add ecx, eax
    *(bytes<0>*)<sym> = t2254;

    // 0x1428fa0e5: add esi, r13d
    *(bytes<0>*)<sym> = t2255;

    // 0x1428fa0e8: shl ecx, 8
    *(bytes<0>*)<sym> = t2256;

    // 0x1428fa0eb: add esi, ecx
    *(bytes<0>*)<sym> = t2257;

    // 0x1428fa0ed: add esi, r11d
    *(bytes<0>*)<sym> = t2258;

    // 0x1428fa0f0: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t2259;
    *(uint8_t*)0x7fff001fedfe = t2260;
    *(uint8_t*)0x7fff001fedfd = t2261;
    *(uint8_t*)0x7fff001fedfc = t2262;
    *(uint8_t*)0x7fff001fedfb = t2263;
    *(uint8_t*)0x7fff001fedfa = t2264;
    *(uint8_t*)0x7fff001fedf9 = t2265;
    *(uint64_t*)0x7fff001fedf8 = v16071;

    // 0x1428fa0f6: shl eax, 0x16
    *(bytes<0>*)<sym> = t2266;

    // 0x1428fa0fe: and edx, ecx
    *(bytes<0>*)<sym> = t2267;

    // 0x1428fa100: or edx, eax
    *(bytes<0>*)<sym> = t2268;

    // 0x1428fa108: mov ecx, eax
    *(bytes<0>*)<sym> = t2269;

    // 0x1428fa10f: shr edx, cl
    *(bytes<0>*)<sym> = t2270;

    // 0x1428fa119: mov ecx, eax
    *(bytes<0>*)<sym> = t2269;

    // 0x1428fa11b: shl edx, cl
    *(bytes<0>*)<sym> = t2271;

    // 0x1428fa11f: and eax, 0x1f
    *(bytes<0>*)<sym> = t2272;

    // 0x1428fa12a: and esi, 0x1f
    *(bytes<0>*)<sym> = t2273;

    // 0x1428fa131: shr ecx, 5
    *(bytes<0>*)<sym> = t2274;

    // 0x1428fa134: and ecx, 0x1f
    *(bytes<0>*)<sym> = t2275;

    // 0x1428fa13b: imul edi, ecx
    *(bytes<0>*)<sym> = t2276;

    // 0x1428fa13e: shr eax, 5
    *(bytes<0>*)<sym> = t2277;

    // 0x1428fa141: and eax, 0x1f
    *(bytes<0>*)<sym> = t2278;

    // 0x1428fa147: imul r15d, r14d
    *(bytes<0>*)<sym> = t2279;

    // 0x1428fa150: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t2280;
    *(uint8_t*)0x7fff001fee02 = t2281;
    *(uint8_t*)0x7fff001fee01 = t2282;
    *(uint32_t*)0x7fff001fee00 = v16222;

    // 0x1428fa153: imul esi, ecx
    *(bytes<0>*)<sym> = t2283;

    // 0x1428fa156: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t2284;
    *(uint8_t*)0x7fff001fed56 = t2285;
    *(uint8_t*)0x7fff001fed55 = t2286;
    *(uint8_t*)0x7fff001fed54 = t2287;
    *(uint8_t*)0x7fff001fed53 = t2288;
    *(uint8_t*)0x7fff001fed52 = t2289;
    *(uint8_t*)0x7fff001fed51 = t2290;
    *(uint64_t*)0x7fff001fed50 = v16249;

    // 0x1428fa160: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = t2291;
    *(uint8_t*)0x7fff001fed32 = t2292;
    *(uint8_t*)0x7fff001fed31 = t2293;
    *(uint32_t*)0x7fff001fed30 = v16197;

    // 0x1428fa168: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = t2294;
    *(uint8_t*)0x7fff001fee1e = t2295;
    *(uint8_t*)0x7fff001fee1d = t2296;
    *(uint8_t*)0x7fff001fee1c = t2297;
    *(uint32_t*)0x7fff001fee1c = v16153;

    // 0x1428fa16b: shr eax, 0xa
    *(bytes<0>*)<sym> = t2298;

    // 0x1428fa16e: and eax, 0x1f
    *(bytes<0>*)<sym> = t2299;

    // 0x1428fa174: imul r8d, eax
    *(bytes<0>*)<sym> = t2300;

    // 0x1428fa178: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t2301;
    *(uint8_t*)0x7fff001fedae = t2302;
    *(uint8_t*)0x7fff001fedad = t2303;
    *(uint8_t*)0x7fff001fedac = t2304;
    *(uint8_t*)0x7fff001fedab = t2305;
    *(uint8_t*)0x7fff001fedaa = t2306;
    *(uint8_t*)0x7fff001feda9 = t2307;
    *(uint64_t*)0x7fff001feda8 = v16301;

    // 0x1428fa181: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t2308;
    *(uint8_t*)0x7fff001fedc2 = t2309;
    *(uint8_t*)0x7fff001fedc1 = t2310;
    *(uint32_t*)0x7fff001fedc0 = v16290;

    // 0x1428fa187: shr r15d, 5
    *(bytes<0>*)<sym> = t2311;

    // 0x1428fa18b: lea r9d, [r8 + rsi]
    *(bytes<0>*)<sym> = t2312;

    // 0x1428fa18f: add r9d, r15d
    *(bytes<0>*)<sym> = t2313;

    // 0x1428fa195: imul eax, ecx
    *(bytes<0>*)<sym> = t2314;

    // 0x1428fa198: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t2315;
    *(uint8_t*)0x7fff001fedf6 = t2316;
    *(uint8_t*)0x7fff001fedf5 = t2317;
    *(uint8_t*)0x7fff001fedf4 = t2318;
    *(uint8_t*)0x7fff001fedf3 = t2319;
    *(uint8_t*)0x7fff001fedf2 = t2320;
    *(uint8_t*)0x7fff001fedf1 = t2321;
    *(uint64_t*)0x7fff001fedf0 = v16350;

    // 0x1428fa19e: shl ecx, 5
    *(bytes<0>*)<sym> = t2322;

    // 0x1428fa1a1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t2323;
    *(uint8_t*)0x7fff001fed46 = t2324;
    *(uint8_t*)0x7fff001fed45 = t2325;
    *(uint8_t*)0x7fff001fed44 = t2326;
    *(uint8_t*)0x7fff001fed43 = t2327;
    *(uint8_t*)0x7fff001fed42 = t2328;
    *(uint8_t*)0x7fff001fed41 = t2329;
    *(uint64_t*)0x7fff001fed40 = v16368;

    // 0x1428fa1ab: shr edi, 5
    *(bytes<0>*)<sym> = t2330;

    // 0x1428fa1ae: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t2331;
    *(uint8_t*)0x7fff001fed5e = t2332;
    *(uint8_t*)0x7fff001fed5d = t2333;
    *(uint8_t*)0x7fff001fed5c = t2334;
    *(uint8_t*)0x7fff001fed5b = t2335;
    *(uint8_t*)0x7fff001fed5a = t2336;
    *(uint8_t*)0x7fff001fed59 = t2337;
    *(uint64_t*)0x7fff001fed58 = v16389;

    // 0x1428fa1b5: add r9d, ecx
    *(bytes<0>*)<sym> = t2338;

    // 0x1428fa1b8: add r9d, edi
    *(bytes<0>*)<sym> = t2339;

    // 0x1428fa1c3: and ecx, eax
    *(bytes<0>*)<sym> = t2340;

    // 0x1428fa1c5: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t2341;
    *(uint8_t*)0x7fff001fedd2 = t2342;
    *(uint8_t*)0x7fff001fedd1 = t2343;
    *(uint32_t*)0x7fff001fedd0 = v16429;

    // 0x1428fa1c8: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = t2344;
    *(uint8_t*)0x7fff001fee0e = t2345;
    *(uint8_t*)0x7fff001fee0d = t2346;
    *(uint8_t*)0x7fff001fee0c = t2347;
    *(uint32_t*)0x7fff001fee0c = v16177;

    // 0x1428fa1cd: imul edi, r14d
    *(bytes<0>*)<sym> = t2348;

    // 0x1428fa1d1: shl r8d, 5
    *(bytes<0>*)<sym> = t2349;

    // 0x1428fa1d5: add r8d, edi
    *(bytes<0>*)<sym> = t2350;

    // 0x1428fa1d8: shl r12d, 5
    *(bytes<0>*)<sym> = t2351;

    // 0x1428fa1dc: add r12d, r8d
    *(bytes<0>*)<sym> = t2352;

    // 0x1428fa1e4: and r8d, eax
    *(bytes<0>*)<sym> = t2353;

    // 0x1428fa1e7: and r12d, eax
    *(bytes<0>*)<sym> = t2354;

    // 0x1428fa1ec: shr eax, 0xf
    *(bytes<0>*)<sym> = t2355;

    // 0x1428fa1ef: and eax, 0x1f
    *(bytes<0>*)<sym> = t2356;

    // 0x1428fa1f2: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = t2357;
    *(uint8_t*)0x7fff001fed72 = t2358;
    *(uint8_t*)0x7fff001fed71 = t2359;
    *(uint32_t*)0x7fff001fed70 = v16520;

    // 0x1428fa1fb: imul r10d, eax
    *(bytes<0>*)<sym> = t2360;

    // 0x1428fa202: shl eax, 5
    *(bytes<0>*)<sym> = t2361;

    // 0x1428fa205: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t2362;
    *(uint8_t*)0x7fff001fedb2 = t2363;
    *(uint8_t*)0x7fff001fedb1 = t2364;
    *(uint32_t*)0x7fff001fedb0 = v16544;

    // 0x1428fa208: add r9d, eax
    *(bytes<0>*)<sym> = t2365;

    // 0x1428fa20f: shr eax, 0xa
    *(bytes<0>*)<sym> = t2366;

    // 0x1428fa216: lea ebx, [rax + rsi*2]
    *(bytes<0>*)<sym> = t2367;

    // 0x1428fa219: and ebx, 0x1f
    *(bytes<0>*)<sym> = t2368;

    // 0x1428fa221: mov dword ptr [rbp - 0xb8], r14d
    *(uint8_t*)0x7fff001fed7b = t2369;
    *(uint8_t*)0x7fff001fed7a = t2370;
    *(uint8_t*)0x7fff001fed79 = t2371;
    *(uint32_t*)0x7fff001fed78 = v16163;

    // 0x1428fa228: imul ecx, r14d
    *(bytes<0>*)<sym> = t2372;

    // 0x1428fa22c: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = t2373;
    *(uint8_t*)0x7fff001fedba = t2374;
    *(uint8_t*)0x7fff001fedb9 = t2375;
    *(uint32_t*)0x7fff001fedb8 = v16602;

    // 0x1428fa231: cmp di, r8w
    *(bytes<0>*)<sym> = t2376;

    // 0x1428fa238: mov edi, eax
    *(bytes<0>*)<sym> = t2377;

    // 0x1428fa23a: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8c = t2378;
    *(uint32_t*)0x7fff001fed8c = t2377;

    // 0x1428fa242: cmp r8w, r12w
    *(bytes<0>*)<sym> = t2379;

    // 0x1428fa249: mov r8d, eax
    *(bytes<0>*)<sym> = t2380;

    // 0x1428fa24c: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = t2380;

    // 0x1428fa252: shr esi, 4
    *(bytes<0>*)<sym> = t2381;

    // 0x1428fa255: and esi, 0x1f
    *(bytes<0>*)<sym> = t2382;

    // 0x1428fa258: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t2383;
    *(uint8_t*)0x7fff001fee16 = t2384;
    *(uint8_t*)0x7fff001fee15 = t2385;
    *(uint8_t*)0x7fff001fee14 = t2386;
    *(uint8_t*)0x7fff001fee13 = t2387;
    *(uint8_t*)0x7fff001fee12 = t2388;
    *(uint8_t*)0x7fff001fee11 = t2389;
    *(uint64_t*)0x7fff001fee10 = v16677;

    // 0x1428fa25f: imul r14d, edx
    *(bytes<0>*)<sym> = t2390;

    // 0x1428fa266: shl eax, 5
    *(bytes<0>*)<sym> = t2391;

    // 0x1428fa26c: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t2392;
    *(uint8_t*)0x7fff001fecde = t2393;
    *(uint8_t*)0x7fff001fecdd = t2394;
    *(uint8_t*)0x7fff001fecdc = t2395;
    *(uint8_t*)0x7fff001fecdb = t2396;
    *(uint8_t*)0x7fff001fecda = t2397;
    *(uint8_t*)0x7fff001fecd9 = t2398;
    *(uint64_t*)0x7fff001fecd8 = v16705;

    // 0x1428fa275: imul eax, r11d
    *(bytes<0>*)<sym> = t2399;

    // 0x1428fa279: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t2400;
    *(uint8_t*)0x7fff001fed96 = t2401;
    *(uint8_t*)0x7fff001fed95 = t2402;
    *(uint8_t*)0x7fff001fed94 = t2403;
    *(uint8_t*)0x7fff001fed93 = t2404;
    *(uint8_t*)0x7fff001fed92 = t2405;
    *(uint8_t*)0x7fff001fed91 = t2406;
    *(uint64_t*)0x7fff001fed90 = v16728;

    // 0x1428fa283: shl r11d, 5
    *(bytes<0>*)<sym> = t2407;

    // 0x1428fa287: add r9d, edi
    *(bytes<0>*)<sym> = t2408;

    // 0x1428fa28a: add r9d, ecx
    *(bytes<0>*)<sym> = t2409;

    // 0x1428fa28d: add r9d, r8d
    *(bytes<0>*)<sym> = t2410;

    // 0x1428fa290: add r9d, edx
    *(bytes<0>*)<sym> = t2411;

    // 0x1428fa293: add r9d, r11d
    *(bytes<0>*)<sym> = t2412;

    // 0x1428fa299: shl r9d, 0xa
    *(bytes<0>*)<sym> = t2413;

    // 0x1428fa29d: or r9d, r12d
    *(bytes<0>*)<sym> = t2414;

    // 0x1428fa2a0: lea ecx, [r9 + r13]
    *(bytes<0>*)<sym> = t2415;

    // 0x1428fa2a4: and r9d, r13d
    *(bytes<0>*)<sym> = t2416;

    // 0x1428fa2a7: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t2417;
    *(uint8_t*)0x7fff001fede6 = t2418;
    *(uint8_t*)0x7fff001fede5 = t2419;
    *(uint8_t*)0x7fff001fede4 = t2420;
    *(uint8_t*)0x7fff001fede3 = t2421;
    *(uint8_t*)0x7fff001fede2 = t2422;
    *(uint8_t*)0x7fff001fede1 = t2423;
    *(uint64_t*)0x7fff001fede0 = v16146;

    // 0x1428fa2ad: sub ecx, r9d
    *(bytes<0>*)<sym> = t2424;

    // 0x1428fa2b5: and edx, esi
    *(bytes<0>*)<sym> = t2425;

    // 0x1428fa2b7: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = t2426;
    *(uint8_t*)0x7fff001fed82 = t2427;
    *(uint8_t*)0x7fff001fed81 = t2428;
    *(uint32_t*)0x7fff001fed80 = v16851;

    // 0x1428fa2c2: and eax, edi
    *(bytes<0>*)<sym> = t2429;

    // 0x1428fa2c4: and ecx, edi
    *(bytes<0>*)<sym> = t2430;

    // 0x1428fa2c8: mov dword ptr [rbp - 0x160], ecx
    *(uint8_t*)0x7fff001fecd3 = t2431;
    *(uint8_t*)0x7fff001fecd2 = t2432;
    *(uint8_t*)0x7fff001fecd1 = t2433;
    *(uint32_t*)0x7fff001fecd0 = v16876;

    // 0x1428fa2ce: shr r13d, 0xb
    *(bytes<0>*)<sym> = t2434;

    // 0x1428fa2d2: mov qword ptr [rbp - 0x1d8], r13
    *(uint8_t*)0x7fff001fec5f = t2435;
    *(uint8_t*)0x7fff001fec5e = t2436;
    *(uint8_t*)0x7fff001fec5d = t2437;
    *(uint8_t*)0x7fff001fec5c = t2438;
    *(uint8_t*)0x7fff001fec5b = t2439;
    *(uint8_t*)0x7fff001fec5a = t2440;
    *(uint8_t*)0x7fff001fec59 = t2441;
    *(uint64_t*)0x7fff001fec58 = v16894;

    // 0x1428fa2dc: and ecx, edi
    *(bytes<0>*)<sym> = t2442;

    // 0x1428fa2de: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t2443;
    *(uint8_t*)0x7fff001fed8a = t2444;
    *(uint8_t*)0x7fff001fed89 = t2445;
    *(uint8_t*)0x7fff001fed88 = t2446;
    *(uint32_t*)0x7fff001fed88 = v16914;

    // 0x1428fa2e6: cmp word ptr [rbp - 0x60], ax
    *(bytes<0>*)<sym> = t2447;

    // 0x1428fa2ed: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16944;

    // 0x1428fa2f6: cmp dx, ax
    *(bytes<0>*)<sym> = t2448;

    // 0x1428fa2fc: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = t2449;
    *(uint32_t*)0x7fff001fed00 = t2450;

    // 0x1428fa30e: imul eax, r12d
    *(bytes<0>*)<sym> = t2451;

    // 0x1428fa315: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t2452;
    *(uint8_t*)0x7fff001fecce = t2453;
    *(uint8_t*)0x7fff001feccd = t2454;
    *(uint8_t*)0x7fff001feccc = t2455;
    *(uint8_t*)0x7fff001feccb = t2456;
    *(uint8_t*)0x7fff001fecca = t2457;
    *(uint8_t*)0x7fff001fecc9 = t2458;
    *(uint64_t*)0x7fff001fecc8 = v16988;

    // 0x1428fa323: shr eax, 0x14
    *(bytes<0>*)<sym> = t2459;

    // 0x1428fa326: and eax, 0x1f
    *(bytes<0>*)<sym> = t2460;

    // 0x1428fa329: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t2461;
    *(uint8_t*)0x7fff001fee22 = t2462;
    *(uint8_t*)0x7fff001fee21 = t2463;
    *(uint32_t*)0x7fff001fee20 = v17017;

    // 0x1428fa331: imul edi, eax
    *(bytes<0>*)<sym> = t2464;

    // 0x1428fa334: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t2465;
    *(uint8_t*)0x7fff001fed2e = t2466;
    *(uint8_t*)0x7fff001fed2d = t2467;
    *(uint8_t*)0x7fff001fed2c = t2468;
    *(uint8_t*)0x7fff001fed2b = t2469;
    *(uint8_t*)0x7fff001fed2a = t2470;
    *(uint8_t*)0x7fff001fed29 = t2471;
    *(uint64_t*)0x7fff001fed28 = v17037;

    // 0x1428fa33e: imul r8d, eax
    *(bytes<0>*)<sym> = t2472;

    // 0x1428fa342: mov dword ptr [rbp - 0x90], r8d
    *(uint8_t*)0x7fff001feda3 = t2473;
    *(uint8_t*)0x7fff001feda2 = t2474;
    *(uint8_t*)0x7fff001feda1 = t2475;
    *(uint32_t*)0x7fff001feda0 = v17054;

    // 0x1428fa349: shl r8d, 5
    *(bytes<0>*)<sym> = t2476;

    // 0x1428fa34d: mov dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = t2477;
    *(uint8_t*)0x7fff001fecfa = t2478;
    *(uint8_t*)0x7fff001fecf9 = t2479;
    *(uint32_t*)0x7fff001fecf8 = v17066;

    // 0x1428fa354: lea eax, [rdi + rdx]
    *(bytes<0>*)<sym> = t2480;

    // 0x1428fa357: add eax, r8d
    *(bytes<0>*)<sym> = t2481;

    // 0x1428fa35a: shr r10d, 5
    *(bytes<0>*)<sym> = t2482;

    // 0x1428fa362: shr ecx, 5
    *(bytes<0>*)<sym> = t2483;

    // 0x1428fa365: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t2484;
    *(uint8_t*)0x7fff001fedf6 = t2485;
    *(uint8_t*)0x7fff001fedf5 = t2486;
    *(uint8_t*)0x7fff001fedf4 = t2487;
    *(uint8_t*)0x7fff001fedf3 = t2488;
    *(uint8_t*)0x7fff001fedf2 = t2489;
    *(uint8_t*)0x7fff001fedf1 = t2490;
    *(uint64_t*)0x7fff001fedf0 = v17104;

    // 0x1428fa369: add eax, r10d
    *(bytes<0>*)<sym> = t2491;

    // 0x1428fa36c: add eax, ecx
    *(bytes<0>*)<sym> = t2492;

    // 0x1428fa374: shr ecx, 1
    *(bytes<0>*)<sym> = t2493;

    // 0x1428fa376: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = t2494;
    *(uint8_t*)0x7fff001fed0a = t2495;
    *(uint8_t*)0x7fff001fed09 = t2496;
    *(uint8_t*)0x7fff001fed08 = t2497;
    *(uint32_t*)0x7fff001fed08 = v17142;

    // 0x1428fa37c: shr r9d, 0x19
    *(bytes<0>*)<sym> = t2498;

    // 0x1428fa380: and r9d, 0x1f
    *(bytes<0>*)<sym> = t2499;

    // 0x1428fa384: mov dword ptr [rbp - 0x12c], r9d
    *(uint8_t*)0x7fff001fed07 = t2500;
    *(uint8_t*)0x7fff001fed06 = t2501;
    *(uint8_t*)0x7fff001fed05 = t2502;
    *(uint8_t*)0x7fff001fed04 = t2503;
    *(uint32_t*)0x7fff001fed04 = v17165;

    // 0x1428fa38d: imul ecx, r9d
    *(bytes<0>*)<sym> = t2504;

    // 0x1428fa391: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = t2505;
    *(uint8_t*)0x7fff001fee2e = t2506;
    *(uint8_t*)0x7fff001fee2d = t2507;
    *(uint8_t*)0x7fff001fee2c = t2508;
    *(uint32_t*)0x7fff001fee2c = v17182;

    // 0x1428fa396: shl edx, 5
    *(bytes<0>*)<sym> = t2509;

    // 0x1428fa399: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = t2510;
    *(uint8_t*)0x7fff001fedd2 = t2511;
    *(uint8_t*)0x7fff001fedd1 = t2512;
    *(uint32_t*)0x7fff001fedd0 = v17196;

    // 0x1428fa39c: add eax, edx
    *(bytes<0>*)<sym> = t2513;

    // 0x1428fa3ab: imul edx, r13d
    *(bytes<0>*)<sym> = t2514;

    // 0x1428fa3af: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = t2515;
    *(uint8_t*)0x7fff001fed4a = t2516;
    *(uint8_t*)0x7fff001fed49 = t2517;
    *(uint32_t*)0x7fff001fed48 = v17226;

    // 0x1428fa3b7: mov dword ptr [rbp - 0x1c8], ebx
    *(uint8_t*)0x7fff001fec6b = t2518;
    *(uint8_t*)0x7fff001fec6a = t2519;
    *(uint8_t*)0x7fff001fec69 = t2520;
    *(uint32_t*)0x7fff001fec68 = v16583;

    // 0x1428fa3c3: imul esi, r9d
    *(bytes<0>*)<sym> = t2521;

    // 0x1428fa3c7: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t2522;
    *(uint8_t*)0x7fff001fed9e = t2523;
    *(uint8_t*)0x7fff001fed9d = t2524;
    *(uint8_t*)0x7fff001fed9c = t2525;
    *(uint8_t*)0x7fff001fed9b = t2526;
    *(uint8_t*)0x7fff001fed9a = t2527;
    *(uint8_t*)0x7fff001fed99 = t2528;
    *(uint64_t*)0x7fff001fed98 = v17252;

    // 0x1428fa3d8: add esi, r8d
    *(bytes<0>*)<sym> = t2529;

    // 0x1428fa3e4: and edi, esi
    *(bytes<0>*)<sym> = t2530;

    // 0x1428fa3e8: cmp r8w, di
    *(bytes<0>*)<sym> = t2531;

    // 0x1428fa3f0: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t2532;

    // 0x1428fa3f3: add ebx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t2533;

    // 0x1428fa3fb: imul esi, r9d
    *(bytes<0>*)<sym> = t2534;

    // 0x1428fa3ff: mov dword ptr [rbp - 0xf0], esi
    *(uint8_t*)0x7fff001fed43 = t2535;
    *(uint8_t*)0x7fff001fed42 = t2536;
    *(uint8_t*)0x7fff001fed41 = t2537;
    *(uint32_t*)0x7fff001fed40 = v17329;

    // 0x1428fa407: shl ecx, 5
    *(bytes<0>*)<sym> = t2538;

    // 0x1428fa40a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t2539;
    *(uint8_t*)0x7fff001fed6e = t2540;
    *(uint8_t*)0x7fff001fed6d = t2541;
    *(uint8_t*)0x7fff001fed6c = t2542;
    *(uint8_t*)0x7fff001fed6b = t2543;
    *(uint8_t*)0x7fff001fed6a = t2544;
    *(uint8_t*)0x7fff001fed69 = t2545;
    *(uint64_t*)0x7fff001fed68 = v17344;

    // 0x1428fa411: shr r14d, 5
    *(bytes<0>*)<sym> = t2546;

    // 0x1428fa415: imul edx, r12d
    *(bytes<0>*)<sym> = t2547;

    // 0x1428fa419: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = t2548;
    *(uint8_t*)0x7fff001fedaa = t2549;
    *(uint8_t*)0x7fff001feda9 = t2550;
    *(uint32_t*)0x7fff001feda8 = v17370;

    // 0x1428fa421: shl ecx, 5
    *(bytes<0>*)<sym> = t2551;

    // 0x1428fa424: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t2552;
    *(uint8_t*)0x7fff001fedde = t2553;
    *(uint8_t*)0x7fff001feddd = t2554;
    *(uint8_t*)0x7fff001feddc = t2555;
    *(uint8_t*)0x7fff001feddb = t2556;
    *(uint8_t*)0x7fff001fedda = t2557;
    *(uint8_t*)0x7fff001fedd9 = t2558;
    *(uint64_t*)0x7fff001fedd8 = v17385;

    // 0x1428fa42f: shr r12d, 5
    *(bytes<0>*)<sym> = t2559;

    // 0x1428fa433: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t2560;
    *(uint8_t*)0x7fff001fed96 = t2561;
    *(uint8_t*)0x7fff001fed95 = t2562;
    *(uint8_t*)0x7fff001fed94 = t2563;
    *(uint8_t*)0x7fff001fed93 = t2564;
    *(uint8_t*)0x7fff001fed92 = t2565;
    *(uint8_t*)0x7fff001fed91 = t2566;
    *(uint64_t*)0x7fff001fed90 = v17406;

    // 0x1428fa43f: and ebx, ecx
    *(bytes<0>*)<sym> = t2567;

    // 0x1428fa443: cmp di, bx
    *(bytes<0>*)<sym> = t2568;

    // 0x1428fa449: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17449;

    // 0x1428fa453: add r11d, edx
    *(bytes<0>*)<sym> = t2569;

    // 0x1428fa459: and esi, ecx
    *(bytes<0>*)<sym> = t2570;

    // 0x1428fa463: cmp dx, si
    *(bytes<0>*)<sym> = t2571;

    // 0x1428fa469: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t2572;

    // 0x1428fa473: lea edx, [r11 + rdi]
    *(bytes<0>*)<sym> = t2573;

    // 0x1428fa477: and edx, r8d
    *(bytes<0>*)<sym> = t2574;

    // 0x1428fa47c: cmp si, dx
    *(bytes<0>*)<sym> = t2575;

    // 0x1428fa482: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t2576;

    // 0x1428fa485: add r15d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t2577;

    // 0x1428fa48c: add r15d, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t2578;

    // 0x1428fa493: add r15d, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t2579;

    // 0x1428fa49a: add r15d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t2580;

    // 0x1428fa4a1: add r15d, edi
    *(bytes<0>*)<sym> = t2581;

    // 0x1428fa4a4: add r15d, r11d
    *(bytes<0>*)<sym> = t2582;

    // 0x1428fa4ab: shr ecx, 9
    *(bytes<0>*)<sym> = t2583;

    // 0x1428fa4b2: lea r9d, [rcx + rdi*4]
    *(bytes<0>*)<sym> = t2584;

    // 0x1428fa4b6: and r9d, 0x1f
    *(bytes<0>*)<sym> = t2585;

    // 0x1428fa4c3: imul r8d, ecx
    *(bytes<0>*)<sym> = t2586;

    // 0x1428fa4c7: mov dword ptr [rbp - 0x124], r8d
    *(uint8_t*)0x7fff001fed0f = t2587;
    *(uint8_t*)0x7fff001fed0e = t2588;
    *(uint8_t*)0x7fff001fed0d = t2589;
    *(uint8_t*)0x7fff001fed0c = t2590;
    *(uint32_t*)0x7fff001fed0c = v17627;

    // 0x1428fa4d1: imul r11d, r13d
    *(bytes<0>*)<sym> = t2591;

    // 0x1428fa4d5: mov dword ptr [rbp - 0xe0], r11d
    *(uint8_t*)0x7fff001fed53 = t2592;
    *(uint8_t*)0x7fff001fed52 = t2593;
    *(uint8_t*)0x7fff001fed51 = t2594;
    *(uint32_t*)0x7fff001fed50 = v17641;

    // 0x1428fa4df: shl r13d, 5
    *(bytes<0>*)<sym> = t2595;

    // 0x1428fa4e6: shr r11d, 3
    *(bytes<0>*)<sym> = t2596;

    // 0x1428fa4ea: and r11d, 0x1f
    *(bytes<0>*)<sym> = t2597;

    // 0x1428fa4ee: mov dword ptr [rbp - 0x68], r11d
    *(uint8_t*)0x7fff001fedcb = t2598;
    *(uint8_t*)0x7fff001fedca = t2599;
    *(uint8_t*)0x7fff001fedc9 = t2600;
    *(uint32_t*)0x7fff001fedc8 = v17673;

    // 0x1428fa4f2: imul r11d, ecx
    *(bytes<0>*)<sym> = t2601;

    // 0x1428fa4f6: mov dword ptr [rbp - 0xd8], r11d
    *(uint8_t*)0x7fff001fed5b = t2602;
    *(uint8_t*)0x7fff001fed5a = t2603;
    *(uint8_t*)0x7fff001fed59 = t2604;
    *(uint32_t*)0x7fff001fed58 = v17688;

    // 0x1428fa4fd: shl r11d, 5
    *(bytes<0>*)<sym> = t2605;

    // 0x1428fa506: and r15d, ecx
    *(bytes<0>*)<sym> = t2606;

    // 0x1428fa50b: cmp dx, r15w
    *(bytes<0>*)<sym> = t2607;

    // 0x1428fa515: cmp bx, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t2608;

    // 0x1428fa522: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17750;

    // 0x1428fa529: add eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t2609;

    // 0x1428fa52c: add eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t2610;

    // 0x1428fa540: add ecx, edi
    *(bytes<0>*)<sym> = t2611;

    // 0x1428fa542: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = t2612;
    *(uint8_t*)0x7fff001fed8e = t2613;
    *(uint8_t*)0x7fff001fed8d = t2614;
    *(uint8_t*)0x7fff001fed8c = t2615;
    *(uint32_t*)0x7fff001fed8c = v17787;

    // 0x1428fa548: add eax, ecx
    *(bytes<0>*)<sym> = t2616;

    // 0x1428fa551: add ecx, r14d
    *(bytes<0>*)<sym> = t2617;

    // 0x1428fa554: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = t2618;
    *(uint8_t*)0x7fff001fed3a = t2619;
    *(uint8_t*)0x7fff001fed39 = t2620;
    *(uint32_t*)0x7fff001fed38 = v17814;

    // 0x1428fa55a: add eax, ecx
    *(bytes<0>*)<sym> = t2621;

    // 0x1428fa560: add ecx, r12d
    *(bytes<0>*)<sym> = t2622;

    // 0x1428fa563: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = t2623;
    *(uint8_t*)0x7fff001fecda = t2624;
    *(uint8_t*)0x7fff001fecd9 = t2625;
    *(uint32_t*)0x7fff001fecd8 = v17841;

    // 0x1428fa569: add eax, ecx
    *(bytes<0>*)<sym> = t2626;

    // 0x1428fa56b: add eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t2627;

    // 0x1428fa56e: add eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t2628;

    // 0x1428fa571: add r13d, r8d
    *(bytes<0>*)<sym> = t2629;

    // 0x1428fa574: mov dword ptr [rbp - 0x120], r13d
    *(uint8_t*)0x7fff001fed13 = t2630;
    *(uint8_t*)0x7fff001fed12 = t2631;
    *(uint8_t*)0x7fff001fed11 = t2632;
    *(uint8_t*)0x7fff001fed10 = t2633;
    *(uint32_t*)0x7fff001fed10 = v17884;

    // 0x1428fa57b: add eax, r13d
    *(bytes<0>*)<sym> = t2634;

    // 0x1428fa57e: add esi, r11d
    *(bytes<0>*)<sym> = t2635;

    // 0x1428fa581: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t2636;
    *(uint8_t*)0x7fff001fece6 = t2637;
    *(uint8_t*)0x7fff001fece5 = t2638;
    *(uint8_t*)0x7fff001fece4 = t2639;
    *(uint8_t*)0x7fff001fece3 = t2640;
    *(uint8_t*)0x7fff001fece2 = t2641;
    *(uint8_t*)0x7fff001fece1 = t2642;
    *(uint64_t*)0x7fff001fece0 = v17910;

    // 0x1428fa588: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t2643;

    // 0x1428fa58b: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = t2644;
    *(uint8_t*)0x7fff001fec72 = t2645;
    *(uint8_t*)0x7fff001fec71 = t2646;
    *(uint32_t*)0x7fff001fec70 = v17929;

    // 0x1428fa591: add eax, ecx
    *(bytes<0>*)<sym> = t2647;

    // 0x1428fa596: shl eax, 9
    *(bytes<0>*)<sym> = t2648;

    // 0x1428fa599: add eax, dword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = t2649;

    // 0x1428fa5ad: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t2650;

    // 0x1428fa5b1: and ecx, eax
    *(bytes<0>*)<sym> = t2651;

    // 0x1428fa5b3: mov edi, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t2450;

    // 0x1428fa5b9: add ecx, edi
    *(bytes<0>*)<sym> = t2652;

    // 0x1428fa5bb: lea edx, [rax + r15]
    *(bytes<0>*)<sym> = t2653;

    // 0x1428fa5bf: sub r15d, ecx
    *(bytes<0>*)<sym> = t2654;

    // 0x1428fa5c2: add r15d, eax
    *(bytes<0>*)<sym> = t2655;

    // 0x1428fa5c8: shl r15d, 0xb
    *(bytes<0>*)<sym> = t2656;

    // 0x1428fa5cc: add r15d, dword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = t2657;

    // 0x1428fa5d9: and ebx, r12d
    *(bytes<0>*)<sym> = t2658;

    // 0x1428fa5dc: and edx, r12d
    *(bytes<0>*)<sym> = t2659;

    // 0x1428fa5e5: and r13d, r8d
    *(bytes<0>*)<sym> = t2660;

    // 0x1428fa5eb: mov dword ptr [rbp - 0x160], r13d
    *(uint8_t*)0x7fff001fecd3 = t2661;
    *(uint8_t*)0x7fff001fecd2 = t2662;
    *(uint8_t*)0x7fff001fecd1 = t2663;
    *(uint32_t*)0x7fff001fecd0 = v18054;

    // 0x1428fa5f6: shr r12d, 0x16
    *(bytes<0>*)<sym> = t2664;

    // 0x1428fa5fa: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t2665;
    *(uint8_t*)0x7fff001fede6 = t2666;
    *(uint8_t*)0x7fff001fede5 = t2667;
    *(uint8_t*)0x7fff001fede4 = t2668;
    *(uint8_t*)0x7fff001fede3 = t2669;
    *(uint8_t*)0x7fff001fede2 = t2670;
    *(uint8_t*)0x7fff001fede1 = t2671;
    *(uint64_t*)0x7fff001fede0 = v18074;

    // 0x1428fa601: cmp word ptr [rbp - 0xa8], dx
    *(bytes<0>*)<sym> = t2672;

    // 0x1428fa60c: add eax, esi
    *(bytes<0>*)<sym> = t2673;

    // 0x1428fa60e: test eax, 0x7ff
    *(bytes<0>*)<sym> = t2674;

    // 0x1428fa61b: and eax, esi
    *(bytes<0>*)<sym> = t2675;

    // 0x1428fa61d: or eax, r13d
    *(bytes<0>*)<sym> = t2676;

    // 0x1428fa620: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = t2677;
    *(uint8_t*)0x7fff001fed82 = t2678;
    *(uint8_t*)0x7fff001fed81 = t2679;
    *(uint32_t*)0x7fff001fed80 = v18137;

    // 0x1428fa628: cmp bx, dx
    *(bytes<0>*)<sym> = t2680;

    // 0x1428fa630: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t2681;

    // 0x1428fa639: and edx, edi
    *(bytes<0>*)<sym> = t2682;

    // 0x1428fa63b: or edx, eax
    *(bytes<0>*)<sym> = t2683;

    // 0x1428fa63d: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = t2684;
    *(uint8_t*)0x7fff001fed8a = t2685;
    *(uint8_t*)0x7fff001fed89 = t2686;
    *(uint8_t*)0x7fff001fed88 = t2687;
    *(uint32_t*)0x7fff001fed88 = v18193;

    // 0x1428fa646: shr eax, 0x1e
    *(bytes<0>*)<sym> = t2688;

    // 0x1428fa649: imul eax, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t2689;

    // 0x1428fa653: imul ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t2690;

    // 0x1428fa657: add ecx, eax
    *(bytes<0>*)<sym> = t2691;

    // 0x1428fa65c: shr eax, 5
    *(bytes<0>*)<sym> = t2692;

    // 0x1428fa65f: add eax, ecx
    *(bytes<0>*)<sym> = t2693;

    // 0x1428fa661: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = t2694;
    *(uint8_t*)0x7fff001fee2e = t2695;
    *(uint8_t*)0x7fff001fee2d = t2696;
    *(uint8_t*)0x7fff001fee2c = t2697;
    *(uint32_t*)0x7fff001fee2c = v18249;

    // 0x1428fa668: imul eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t2698;

    // 0x1428fa66f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t2699;
    *(uint8_t*)0x7fff001fee16 = t2700;
    *(uint8_t*)0x7fff001fee15 = t2701;
    *(uint8_t*)0x7fff001fee14 = t2702;
    *(uint8_t*)0x7fff001fee13 = t2703;
    *(uint8_t*)0x7fff001fee12 = t2704;
    *(uint8_t*)0x7fff001fee11 = t2705;
    *(uint64_t*)0x7fff001fee10 = v18268;

    // 0x1428fa676: imul eax, dword ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = t2706;

    // 0x1428fa67d: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t2707;
    *(uint8_t*)0x7fff001fee22 = t2708;
    *(uint8_t*)0x7fff001fee21 = t2709;
    *(uint32_t*)0x7fff001fee20 = v18285;

    // 0x1428fa684: add r12d, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t2710;

    // 0x1428fa68e: add r12d, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t2711;

    // 0x1428fa699: shr eax, 8
    *(bytes<0>*)<sym> = t2712;

    // 0x1428fa69c: and eax, 3
    *(bytes<0>*)<sym> = t2713;

    // 0x1428fa69f: imul eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t2714;

    // 0x1428fa6a6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t2715;
    *(uint8_t*)0x7fff001fedfe = t2716;
    *(uint8_t*)0x7fff001fedfd = t2717;
    *(uint8_t*)0x7fff001fedfc = t2718;
    *(uint8_t*)0x7fff001fedfb = t2719;
    *(uint8_t*)0x7fff001fedfa = t2720;
    *(uint8_t*)0x7fff001fedf9 = t2721;
    *(uint64_t*)0x7fff001fedf8 = v18338;

    // 0x1428fa6ad: imul eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t2722;

    // 0x1428fa6b4: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t2723;
    *(uint8_t*)0x7fff001fedca = t2724;
    *(uint8_t*)0x7fff001fedc9 = t2725;
    *(uint32_t*)0x7fff001fedc8 = v18355;

    // 0x1428fa6b7: imul r9d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t2726;

    // 0x1428fa6bf: shr eax, 2
    *(bytes<0>*)<sym> = t2727;

    // 0x1428fa6c2: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t2728;
    *(uint8_t*)0x7fff001fee02 = t2729;
    *(uint8_t*)0x7fff001fee01 = t2730;
    *(uint32_t*)0x7fff001fee00 = v18374;

    // 0x1428fa6c5: shr dword ptr [rbp - 0x90], 5
    *(uint8_t*)0x7fff001feda3 = t2731;
    *(uint8_t*)0x7fff001feda2 = t2732;
    *(uint8_t*)0x7fff001feda1 = t2733;
    *(uint32_t*)0x7fff001feda0 = t2734;

    // 0x1428fa6d2: and ecx, r8d
    *(bytes<0>*)<sym> = t2735;

    // 0x1428fa6d5: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = t2736;
    *(uint8_t*)0x7fff001fee1e = t2737;
    *(uint8_t*)0x7fff001fee1d = t2738;
    *(uint8_t*)0x7fff001fee1c = t2739;
    *(uint32_t*)0x7fff001fee1c = v18403;

    // 0x1428fa6d8: and r12d, r8d
    *(bytes<0>*)<sym> = t2740;

    // 0x1428fa6db: mov dword ptr [rbp - 0x60], r12d
    *(uint8_t*)0x7fff001fedd3 = t2741;
    *(uint8_t*)0x7fff001fedd2 = t2742;
    *(uint8_t*)0x7fff001fedd1 = t2743;
    *(uint32_t*)0x7fff001fedd0 = v18418;

    // 0x1428fa6df: shr dword ptr [rbp - 0x88], 5
    *(uint8_t*)0x7fff001fedab = t2744;
    *(uint8_t*)0x7fff001fedaa = t2745;
    *(uint8_t*)0x7fff001feda9 = t2746;
    *(uint32_t*)0x7fff001feda8 = t2747;

    // 0x1428fa6e6: shr dword ptr [rbp - 0xf0], 5
    *(uint8_t*)0x7fff001fed43 = t2748;
    *(uint8_t*)0x7fff001fed42 = t2749;
    *(uint8_t*)0x7fff001fed41 = t2750;
    *(uint32_t*)0x7fff001fed40 = t2751;

    // 0x1428fa6f1: add edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t2752;

    // 0x1428fa6fa: and r12d, r8d
    *(bytes<0>*)<sym> = t2753;

    // 0x1428fa704: lea r13d, [rdx + rax]
    *(bytes<0>*)<sym> = t2754;

    // 0x1428fa70b: and r13d, r8d
    *(bytes<0>*)<sym> = t2755;

    // 0x1428fa70e: shr dword ptr [rbp - 0xe0], 5
    *(uint8_t*)0x7fff001fed53 = t2756;
    *(uint8_t*)0x7fff001fed52 = t2757;
    *(uint8_t*)0x7fff001fed51 = t2758;
    *(uint32_t*)0x7fff001fed50 = t2759;

    // 0x1428fa715: shr dword ptr [rbp - 0xd8], 5
    *(uint8_t*)0x7fff001fed5b = t2760;
    *(uint8_t*)0x7fff001fed5a = t2761;
    *(uint8_t*)0x7fff001fed59 = t2762;
    *(uint32_t*)0x7fff001fed58 = t2763;

    // 0x1428fa724: and ebx, r8d
    *(bytes<0>*)<sym> = t2764;

    // 0x1428fa729: cmp word ptr [rbp - 0x124], bx
    *(bytes<0>*)<sym> = t2765;

    // 0x1428fa734: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t2766;

    // 0x1428fa737: add r11d, edx
    *(bytes<0>*)<sym> = t2767;

    // 0x1428fa73c: and r11d, r8d
    *(bytes<0>*)<sym> = t2768;

    // 0x1428fa741: cmp bx, r11w
    *(bytes<0>*)<sym> = t2769;

    // 0x1428fa748: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = t2770;

    // 0x1428fa74b: add r10d, dword ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = t2771;

    // 0x1428fa752: add r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t2772;

    // 0x1428fa756: add r10d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t2773;

    // 0x1428fa761: add esi, r10d
    *(bytes<0>*)<sym> = t2774;

    // 0x1428fa764: add esi, eax
    *(bytes<0>*)<sym> = t2775;

    // 0x1428fa766: add esi, ecx
    *(bytes<0>*)<sym> = t2776;

    // 0x1428fa768: add esi, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t2777;

    // 0x1428fa774: add r14d, ecx
    *(bytes<0>*)<sym> = t2778;

    // 0x1428fa777: add r14d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t2779;

    // 0x1428fa77e: mov eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t2572;

    // 0x1428fa781: add r14d, eax
    *(bytes<0>*)<sym> = t2780;

    // 0x1428fa784: mov edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t2576;

    // 0x1428fa787: add r14d, edx
    *(bytes<0>*)<sym> = t2781;

    // 0x1428fa78a: add r14d, edi
    *(bytes<0>*)<sym> = t2782;

    // 0x1428fa78d: add r14d, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t2783;

    // 0x1428fa794: and esi, r8d
    *(bytes<0>*)<sym> = t2784;

    // 0x1428fa797: and r14d, r8d
    *(bytes<0>*)<sym> = t2785;

    // 0x1428fa79c: cmp r11w, r14w
    *(bytes<0>*)<sym> = t2786;

    // 0x1428fa7a3: add r10d, ecx
    *(bytes<0>*)<sym> = t2787;

    // 0x1428fa7a6: add r10d, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t2788;

    // 0x1428fa7ad: add r10d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t2789;

    // 0x1428fa7b4: add r10d, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t2790;

    // 0x1428fa7bb: add r10d, eax
    *(bytes<0>*)<sym> = t2791;

    // 0x1428fa7be: add r10d, edx
    *(bytes<0>*)<sym> = t2792;

    // 0x1428fa7c1: add r10d, edi
    *(bytes<0>*)<sym> = t2793;

    // 0x1428fa7c4: add r10d, dword ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = t2794;

    // 0x1428fa7cb: and r10d, r8d
    *(bytes<0>*)<sym> = t2795;

    // 0x1428fa7d1: cmp si, r10w
    *(bytes<0>*)<sym> = t2796;

    // 0x1428fa7de: cmp dx, word ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = t2797;

    // 0x1428fa7eb: cmp ax, word ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t2798;

    // 0x1428fa7f2: mov edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t2734;

    // 0x1428fa7fc: add edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t2799;

    // 0x1428fa7ff: cmp dx, ax
    *(bytes<0>*)<sym> = t2800;

    // 0x1428fa806: add edi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t2801;

    // 0x1428fa80c: cmp r12w, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t2802;

    // 0x1428fa81b: mov r14d, edi
    *(bytes<0>*)<sym> = t2803;

    // 0x1428fa833: mov byte ptr [r10 + rdi], r11b
    *(uint8_t*)0x7fff001fec48 = t2804;
    *(uint8_t*)0x7fff001fec48 = t2804;

    // 0x1428fa837: cmp r13w, r12w
    *(bytes<0>*)<sym> = t2805;

    // 0x1428fa843: add r9d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t2806;

    // 0x1428fa847: add r9d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t2807;

    // 0x1428fa84e: add r9d, eax
    *(bytes<0>*)<sym> = t2808;

    // 0x1428fa851: add r9d, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t2809;

    // 0x1428fa858: cmp si, r13w
    *(bytes<0>*)<sym> = t2810;

    // 0x1428fa86a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t2811;
    *(uint8_t*)0x7fff001fee46 = t2812;
    *(uint8_t*)0x7fff001fee45 = t2813;
    *(uint8_t*)0x7fff001fee44 = t2814;
    *(uint8_t*)0x7fff001fee43 = t2815;
    *(uint8_t*)0x7fff001fee42 = t2816;
    *(uint8_t*)0x7fff001fee41 = t2817;
    *(uint64_t*)0x7fff001fee40 = v19020;

    // 0x1428fa875: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t2818;
    *(uint8_t*)0x7fff001fee4e = t2819;
    *(uint8_t*)0x7fff001fee4d = t2820;
    *(uint8_t*)0x7fff001fee4c = t2821;
    *(uint8_t*)0x7fff001fee4b = t2822;
    *(uint8_t*)0x7fff001fee4a = t2823;
    *(uint8_t*)0x7fff001fee49 = t2824;
    *(uint64_t*)0x7fff001fee48 = v19033;

    // 0x1428fa881: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t2825;
    *(uint8_t*)0x7fff001fee76 = t2826;
    *(uint8_t*)0x7fff001fee75 = t2827;
    *(uint8_t*)0x7fff001fee74 = t2828;
    *(uint8_t*)0x7fff001fee73 = t2829;
    *(uint8_t*)0x7fff001fee72 = t2830;
    *(uint8_t*)0x7fff001fee71 = t2831;
    *(uint64_t*)0x7fff001fee70 = v19046;

    // 0x1428fa88d: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t2832;
    *(uint8_t*)0x7fff001fee96 = t2833;
    *(uint8_t*)0x7fff001fee95 = t2834;
    *(uint8_t*)0x7fff001fee94 = t2835;
    *(uint8_t*)0x7fff001fee93 = t2836;
    *(uint8_t*)0x7fff001fee92 = t2837;
    *(uint8_t*)0x7fff001fee91 = t2838;
    *(uint64_t*)0x7fff001fee90 = v19059;

    // 0x1428fa899: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t2839;
    *(uint8_t*)0x7fff001fef2e = t2840;
    *(uint8_t*)0x7fff001fef2d = t2841;
    *(uint8_t*)0x7fff001fef2c = t2842;
    *(uint8_t*)0x7fff001fef2b = t2843;
    *(uint8_t*)0x7fff001fef2a = t2844;
    *(uint8_t*)0x7fff001fef29 = t2845;
    *(uint64_t*)0x7fff001fef28 = v19072;

    // 0x1428fa8a6: add r9d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t2846;

    // 0x1428fa8aa: add r8d, ebx
    *(bytes<0>*)<sym> = t2847;

    // 0x1428fa8ad: add r8d, r9d
    *(bytes<0>*)<sym> = t2848;

    // 0x1428fa8b0: add r8d, ecx
    *(bytes<0>*)<sym> = t2849;

    // 0x1428fa8b3: shl r8d, 8
    *(bytes<0>*)<sym> = t2850;

    // 0x1428fa8b7: add r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t2851;

    // 0x1428fa8c2: and eax, ecx
    *(bytes<0>*)<sym> = t2852;

    // 0x1428fa8c4: add eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t2853;

    // 0x1428fa8ca: add r8d, ecx
    *(bytes<0>*)<sym> = t2854;

    // 0x1428fa8cd: add r8d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t2855;

    // 0x1428fa8d4: sub r8d, eax
    *(bytes<0>*)<sym> = t2856;

    // 0x1428fa8da: shl eax, 0x16
    *(bytes<0>*)<sym> = t2857;

    // 0x1428fa8e2: and ecx, r15d
    *(bytes<0>*)<sym> = t2858;

    // 0x1428fa8ee: add ecx, eax
    *(bytes<0>*)<sym> = t2859;

    // 0x1428fa900: and eax, esi
    *(bytes<0>*)<sym> = t2860;

    // 0x1428fa902: and ecx, esi
    *(bytes<0>*)<sym> = t2860;

    // 0x1428fa904: shr r8d, 8
    *(bytes<0>*)<sym> = t2861;

    // 0x1428fa908: and r8d, 3
    *(bytes<0>*)<sym> = t2862;

    // 0x1428fa90c: cmp eax, edx
    *(bytes<0>*)<sym> = v19260;

    // 0x1428fa90e: adc r8d, 0
    *(bytes<0>*)<sym> = t2863;

    // 0x1428fa912: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428fa959: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19378;

    // 0x1428fa97d: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t2864;
    *(uint8_t*)0x7fff001fef66 = t2865;
    *(uint8_t*)0x7fff001fef65 = t2866;
    *(uint8_t*)0x7fff001fef64 = t2867;
    *(uint8_t*)0x7fff001fef63 = t2868;
    *(uint8_t*)0x7fff001fef62 = t2869;
    *(uint8_t*)0x7fff001fef61 = t2870;
    *(uint64_t*)0x7fff001fef60 = v19409;

    // 0x1428fa9a1: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t2871;
    *(uint8_t*)0x7fff001fef96 = t2872;
    *(uint8_t*)0x7fff001fef95 = t2873;
    *(uint8_t*)0x7fff001fef94 = t2874;
    *(uint8_t*)0x7fff001fef93 = t2875;
    *(uint8_t*)0x7fff001fef92 = t2876;
    *(uint8_t*)0x7fff001fef91 = t2877;
    *(uint64_t*)0x7fff001fef90 = v19440;

    // 0x1428faaac: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t2878;
    *(uint8_t*)0x7fff001fefb6 = t2879;
    *(uint8_t*)0x7fff001fefb5 = t2880;
    *(uint8_t*)0x7fff001fefb4 = t2881;
    *(uint8_t*)0x7fff001fefb3 = t2882;
    *(uint8_t*)0x7fff001fefb2 = t2883;
    *(uint8_t*)0x7fff001fefb1 = t2884;
    *(uint64_t*)0x7fff001fefb0 = v19701;

    // 0x1428fab57: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t2885;
    *(uint8_t*)0x7fff001fefde = t2886;
    *(uint8_t*)0x7fff001fefdd = t2887;
    *(uint8_t*)0x7fff001fefdc = t2888;
    *(uint8_t*)0x7fff001fefdb = t2889;
    *(uint8_t*)0x7fff001fefda = t2890;
    *(uint8_t*)0x7fff001fefd9 = t2891;
    *(uint64_t*)0x7fff001fefd8 = v19880;

    // 0x1403cbcfa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x1403cbcff;

    // 0x1403cbd07: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x1403cbd0b;

    // 0x6d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
