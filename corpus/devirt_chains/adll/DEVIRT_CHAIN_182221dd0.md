# Devirtualized pseudocode — chain adll_182221dd0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182221dd0` |
| seed | `0xf7aae34464a9e4ed` |
| insns_emulated | `1514` |
| expected_insns | `1423` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1335 |
| raw mem_writes | 1680 |
| stmts after lifting | 3015 |
| constant-only writes before fold | 1800 |
| constant-only writes after fold  | 1800 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 942 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x1045b1f74f3d0ebf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2929 - v2805)
    t2 = (v2962 - v2805)
    t3 = (v3550 - v3552)
    t4 = (v3554 - v3541)
    t5 = (v3570 + v3562)
    t6 = (v3630 - v3632)
    t7 = (v3634 + v3623)
    t8 = (v3652 - v3632)
    t9 = (v3687 + v3668)
   t10 = (v3719 - v3712)
   t11 = (v3729 + v3721)
   t12 = (v4105 + v4045)
   t13 = (v5133 - v5149)
   t14 = (v5151 + v5142)
   t15 = (v5173 - v5149)
   t16 = (v5019 - v5149)
   t17 = (v5327 + v5320)
   t18 = (v5335 - v5345)
   t19 = (v5360 + v5352)
   t20 = (v5175 - v5345)
   t21 = (v5390 + v5382)
   t22 = (v5345 + v5149)
   t23 = (v6474 ^ v6470)
   t24 = (v6476 * v6470)
   t25 = (v6487 >> 0x3c)
   t26 = (v6496 >> 0x20)
   t27 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
   t28 = (v6514 ^ v6512)
   t29 = (v6518 * v6512)
   t30 = (v6529 >> 0x3c)
   t31 = (v6538 >> 0x20)
   t32 = (v6540 >> (zext<64>(extract<7:0>(v6531)) & 0x3f))
   t33 = (v6505 ^ v6483)
   t34 = (v6554 * v6470)
   t35 = (v6547 ^ v6525)
   t36 = (v6565 * v6512)
   t37 = (v6572 ^ v6561)
   t38 = (v6583 ^ v6576)
   t39 = (v6609 ^ v6605)
   t40 = (v6611 * v6605)
   t41 = (v6622 >> 0x3c)
   t42 = (v6631 >> 0x20)
   t43 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
   t44 = (v6640 ^ v6618)
   t45 = (v6647 * v6605)
   t46 = (v6654 ^ v6561)
   t47 = (v6665 ^ v6658)
   t48 = (v6689 ^ v6687)
   t49 = (v6691 * v6687)
   t50 = (v6702 >> 0x3c)
   t51 = (v6711 >> 0x20)
   t52 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
   t53 = (v6720 ^ v6698)
   t54 = (v6727 * v6687)
   t55 = (v6734 ^ v6561)
   t56 = (v6745 ^ v6738)
   t57 = (v6855 | v6592)
   t58 = (v6857 | v6754)
   t59 = concat(0x0, ((v6876 == 1) ? 0x1 : 0x0))
   t60 = (v6882 ^ v6880)
   t61 = (v6884 * v6880)
   t62 = (v6895 >> 0x3c)
   t63 = (v6904 >> 0x20)
   t64 = (v6906 >> (zext<64>(extract<7:0>(v6897)) & 0x3f))
   t65 = (v6913 ^ v6891)
   t66 = (v6920 * v6880)
   t67 = (v6927 ^ v6561)
   t68 = (v6975 + v6967)
   t69 = (v6989 ^ v6985)
   t70 = (v6991 * v6985)
   t71 = (v7002 >> 0x3c)
   t72 = (v7011 >> 0x20)
   t73 = (v7013 >> (zext<64>(extract<7:0>(v7004)) & 0x3f))
   t74 = (v7020 ^ v6998)
   t75 = (v7036 ^ v7034)
   t76 = (v7038 * v7034)
   t77 = (v7049 >> 0x3c)
   t78 = (v7058 >> 0x20)
   t79 = (v7060 >> (zext<64>(extract<7:0>(v7051)) & 0x3f))
   t80 = (v7027 * v6985)
   t81 = (v7067 ^ v7045)
   t82 = (v7078 * v7034)
   t83 = (v7074 ^ v7085)
   t84 = (v7098 ^ v7096)
   t85 = (v7100 * v7096)
   t86 = (v7111 >> 0x3c)
   t87 = (v7120 >> 0x20)
   t88 = (v7122 >> (zext<64>(extract<7:0>(v7113)) & 0x3f))
   t89 = (v7136 ^ v7089)
   t90 = (v7129 ^ v7107)
   t91 = (v7145 * v7096)
   t92 = (v7152 ^ v7085)
   t93 = (v7163 ^ v7156)
   t94 = (v7165 | v7138)
   t95 = concat(extract<63:8>(v7089), ((v7201 == 1) ? 0x1 : 0x0))
   t96 = (v7213 ^ v7211)
   t97 = (v7215 * v7211)
   t98 = (v7226 >> 0x3c)
   t99 = (v7235 >> 0x20)
  t100 = (v7237 >> (zext<64>(extract<7:0>(v7228)) & 0x3f))
  t101 = concat(extract<63:8>(v7089), 0x0)
  t102 = (v7244 ^ v7222)
  t103 = (v7273 * v7211)
  t104 = (v7280 ^ v7085)
  t105 = concat(0x0, ((v7306 == 1) ? 0x1 : 0x0))
  t106 = (v6987 ^ v7327)
  t107 = (v7329 * v7327)
  t108 = (v7340 >> 0x3c)
  t109 = (v7349 >> 0x20)
  t110 = (v7351 >> (zext<64>(extract<7:0>(v7342)) & 0x3f))
  t111 = (v7358 ^ v7336)
  t112 = (v7365 * v7327)
  t113 = (v7372 ^ v7085)
  t114 = (v7415 + v7407)
  t115 = concat(extract<63:8>(v7407), 0xf6)
  t116 = concat(extract<63:8>(v7407), 0xf7)
  t117 = (v7680 * v7682)
  t118 = (v7684 - v7645)
  t119 = (v7720 * v7682)
  t120 = (v7722 - v7645)
  t121 = (v8171 | v6667)
  t122 = (v8182 - v8184)
  t123 = (v8173 | v6585)
  t124 = concat(extract<63:8>(v8194), ((v8199 == 0) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v8194), (((v8199 == 0) ? 0x1 : 0x0) | 0x1))
  t126 = zext<?>(v8211)
  t127 = (v8266 - v8268)
  t128 = (v8303 ^ v8301)
  t129 = (v8305 * v8301)
  t130 = (v8316 >> 0x3c)
  t131 = (v8325 >> 0x20)
  t132 = (v8327 >> (zext<64>(extract<7:0>(v8318)) & 0x3f))
  t133 = (v8334 ^ v8312)
  t134 = (v7682 ^ v8348)
  t135 = (v8350 * v8348)
  t136 = (v8361 >> 0x3c)
  t137 = (v8370 >> 0x20)
  t138 = (v8372 >> (zext<64>(extract<7:0>(v8363)) & 0x3f))
  t139 = (v8341 * v8301)
  t140 = (v8379 ^ v8357)
  t141 = (v8390 * v8348)
  t142 = (v8397 ^ v8386)
  t143 = (v8408 ^ v8401)
  t144 = (v8417 + v8410)
  t145 = zext<?>(v8447)
  t146 = zext<?>(v8450)
  t147 = zext<?>(v8458)
  t148 = zext<?>(v8461)
  t149 = (v8507 >> 0x1e)
  t150 = zext<?>(v8516)
  t151 = zext<?>(v8519)
  t152 = concat(0x0, (((~(v8536) & ~(v8540)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v8544)
  t154 = zext<?>(v8547)
  t155 = (v8548 << 0x1e)
  t156 = (v8462 | v8558)
  t157 = zext<?>(v8572)
  t158 = (v8419 >> 0x3c)
  t159 = concat(extract<63:8>(v8520), (((~(v8617) & ~(v8621)) == 1) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v8545), ((v8630 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, ((((~(v8536) & ~(v8540)) == 1) ? 0x1 : 0x0) & ((v8630 == 1) ? 0x1 : 0x0)))
  t162 = concat(0x0, (((((~(v8536) & ~(v8540)) == 1) ? 0x1 : 0x0) & ((v8630 == 1) ? 0x1 : 0x0)) | (((~(v8617) & ~(v8621)) == 1) ? 0x1 : 0x0)))
  t163 = concat(0x0, ((((((~(v8536) & ~(v8540)) == 1) ? 0x1 : 0x0) & ((v8630 == 1) ? 0x1 : 0x0)) | (((~(v8617) & ~(v8621)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8607)))
  t164 = zext<?>(v8657)
  t165 = (v8658 << 0x3c)
  t166 = (v8565 & v8667)
  t167 = (v8669 | v8660)
  t168 = (v8683 * v8676)
  t169 = (v8689 * v8676)
  t170 = (v8691 + v8429)
  t171 = (v8702 * v8695)
  t172 = (v8710 + v8685)
  t173 = (v8759 + v8180)
  t174 = zext<?>(v8794)
  t175 = zext<?>(v8797)
  t176 = zext<?>(v8805)
  t177 = zext<?>(v8816)
  t178 = zext<?>(v8819)
  t179 = zext<?>(v8827)
  t180 = zext<?>(v8836)
  t181 = zext<?>(v8845)
  t182 = zext<?>(v8854)
  t183 = (v8862 >> 0x1e)
  t184 = (v8871 >> 0x1d)
  t185 = zext<?>(v8882)
  t186 = concat(0x0, ((v8899 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v8916) & ~(v8920)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v8924)
  t189 = zext<?>(v8935)
  t190 = zext<?>(v8940)
  t191 = zext<?>(v8949)
  t192 = (v8950 << 0x1e)
  t193 = (v8855 | v8960)
  t194 = zext<?>(v8974)
  t195 = zext<?>(v8982)
  t196 = (v8992 >> 0x3c)
  t197 = (v8990 >> 0x3b)
  t198 = concat(extract<63:8>(v9001), (extract<7:0>(v9001) & 0xd))
  t199 = concat(0x36aef4, ((v9019 == 1) ? 0x1 : 0x0))
  t200 = concat(extract<63:8>(v8925), ((v9032 == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, (((v8899 == 1) ? 0x1 : 0x0) & ((v9032 == 1) ? 0x1 : 0x0)))
  t202 = concat(0x0, ((((v8899 == 1) ? 0x1 : 0x0) & ((v9032 == 1) ? 0x1 : 0x0)) | ((v9019 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v8975), (((~(v9052) & ~(v9056)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v9060)
  t205 = zext<?>(v9069)
  t206 = concat(extract<63:8>(v9070), ((v9083 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, ((((~(v8916) & ~(v8920)) == 1) ? 0x1 : 0x0) & ((v9083 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v8916) & ~(v8920)) == 1) ? 0x1 : 0x0) & ((v9083 == 1) ? 0x1 : 0x0)) | (((~(v9052) & ~(v9056)) == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, ((((((~(v8916) & ~(v8920)) == 1) ? 0x1 : 0x0) & ((v9083 == 1) ? 0x1 : 0x0)) | (((~(v9052) & ~(v9056)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9001) & 0xd)))
  t210 = concat(0x0, (((((v8899 == 1) ? 0x1 : 0x0) & ((v9032 == 1) ? 0x1 : 0x0)) | ((v9019 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8994)))
  t211 = concat(0x0, ((((((v8899 == 1) ? 0x1 : 0x0) & ((v9032 == 1) ? 0x1 : 0x0)) | ((v9019 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8994)) - ((((((~(v8916) & ~(v8920)) == 1) ? 0x1 : 0x0) & ((v9083 == 1) ? 0x1 : 0x0)) | (((~(v9052) & ~(v9056)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9001) & 0xd))))
  t212 = (v8967 & v9125)
  t213 = (v9127 - v8775)
  t214 = concat(0x0, (((((((v8899 == 1) ? 0x1 : 0x0) & ((v9032 == 1) ? 0x1 : 0x0)) | ((v9019 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8994)) - ((((((~(v8916) & ~(v8920)) == 1) ? 0x1 : 0x0) & ((v9083 == 1) ? 0x1 : 0x0)) | (((~(v9052) & ~(v9056)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9001) & 0xd))) + 0x6))
  t215 = zext<?>(v9151)
  t216 = (v9152 << 0x3c)
  t217 = (v9134 + v9154)
  t218 = (v9169 + v9177)
  t219 = (v9187 * v3124)
  t220 = (v9189 + v4105)
  t221 = (v9299 - v9301)
  t222 = (v9422 ^ v8401)
  t223 = (v9431 + v9424)
  t224 = zext<?>(v9449)
  t225 = zext<?>(v9452)
  t226 = (v9460 >> 0x1e)
  t227 = concat(0x0, (((~(v9478) & ~(v9482)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v9486)
  t229 = zext<?>(v9497)
  t230 = zext<?>(v9506)
  t231 = (v9498 << 0x1e)
  t232 = (v9453 | v9514)
  t233 = (v9433 >> 0x3c)
  t234 = concat(0x2f8489cd8359ee, (((~(v9545) & ~(v9549)) == 1) ? 0x1 : 0x0))
  t235 = concat(extract<63:8>(v9487), ((v9699 == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, ((((~(v9478) & ~(v9482)) == 1) ? 0x1 : 0x0) & ((v9699 == 1) ? 0x1 : 0x0)))
  t237 = concat(0x0, (((((~(v9478) & ~(v9482)) == 1) ? 0x1 : 0x0) & ((v9699 == 1) ? 0x1 : 0x0)) | (((~(v9545) & ~(v9549)) == 1) ? 0x1 : 0x0)))
  t238 = concat(0x0, ((((((~(v9478) & ~(v9482)) == 1) ? 0x1 : 0x0) & ((v9699 == 1) ? 0x1 : 0x0)) | (((~(v9545) & ~(v9549)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9535)))
  t239 = (v9521 & v9725)
  t240 = zext<?>(v9735)
  t241 = (v9736 << 0x3c)
  t242 = (v9727 | v9738)
  t243 = (v9752 * v9745)
  t244 = (v9754 + v9374)
  t245 = (v9886 + v6931)
  t246 = (v9934 + v9926)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v2053)
  t269 = extract<55:48>(v2053)
  t270 = extract<47:40>(v2053)
  t271 = extract<39:32>(v2053)
  t272 = extract<31:24>(v2053)
  t273 = extract<23:16>(v2053)
  t274 = extract<15:8>(v2053)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2059)
  t290 = extract<55:48>(v2059)
  t291 = extract<47:40>(v2059)
  t292 = extract<39:32>(v2059)
  t293 = extract<31:24>(v2059)
  t294 = extract<23:16>(v2059)
  t295 = extract<15:8>(v2059)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2048)
  t311 = extract<55:48>(v2048)
  t312 = extract<47:40>(v2048)
  t313 = extract<39:32>(v2048)
  t314 = extract<31:24>(v2048)
  t315 = extract<23:16>(v2048)
  t316 = extract<15:8>(v2048)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2992)
  t325 = extract<55:48>(v2992)
  t326 = extract<47:40>(v2992)
  t327 = extract<39:32>(v2992)
  t328 = extract<31:24>(v2992)
  t329 = extract<23:16>(v2992)
  t330 = extract<15:8>(v2992)
  t331 = extract<63:56>(v3020)
  t332 = extract<55:48>(v3020)
  t333 = extract<47:40>(v3020)
  t334 = extract<39:32>(v3020)
  t335 = extract<31:24>(v3020)
  t336 = extract<23:16>(v3020)
  t337 = extract<15:8>(v3020)
  t338 = extract<63:56>(v3033)
  t339 = extract<55:48>(v3033)
  t340 = extract<47:40>(v3033)
  t341 = extract<39:32>(v3033)
  t342 = extract<31:24>(v3033)
  t343 = extract<23:16>(v3033)
  t344 = extract<15:8>(v3033)
  t345 = extract<63:56>(v3072)
  t346 = extract<55:48>(v3072)
  t347 = extract<47:40>(v3072)
  t348 = extract<39:32>(v3072)
  t349 = extract<31:24>(v3072)
  t350 = extract<23:16>(v3072)
  t351 = extract<15:8>(v3072)
  t352 = extract<63:56>(v3085)
  t353 = extract<55:48>(v3085)
  t354 = extract<47:40>(v3085)
  t355 = extract<39:32>(v3085)
  t356 = extract<31:24>(v3085)
  t357 = extract<23:16>(v3085)
  t358 = extract<15:8>(v3085)
  t359 = extract<63:56>(v3098)
  t360 = extract<55:48>(v3098)
  t361 = extract<47:40>(v3098)
  t362 = extract<39:32>(v3098)
  t363 = extract<31:24>(v3098)
  t364 = extract<23:16>(v3098)
  t365 = extract<15:8>(v3098)
  t366 = extract<63:56>(v3111)
  t367 = extract<55:48>(v3111)
  t368 = extract<47:40>(v3111)
  t369 = extract<39:32>(v3111)
  t370 = extract<31:24>(v3111)
  t371 = extract<23:16>(v3111)
  t372 = extract<15:8>(v3111)
  t373 = extract<63:56>(v3124)
  t374 = extract<55:48>(v3124)
  t375 = extract<47:40>(v3124)
  t376 = extract<39:32>(v3124)
  t377 = extract<31:24>(v3124)
  t378 = extract<23:16>(v3124)
  t379 = extract<15:8>(v3124)
  t380 = extract<63:56>(v3137)
  t381 = extract<55:48>(v3137)
  t382 = extract<47:40>(v3137)
  t383 = extract<39:32>(v3137)
  t384 = extract<31:24>(v3137)
  t385 = extract<23:16>(v3137)
  t386 = extract<15:8>(v3137)
  t387 = extract<63:56>(v3018)
  t388 = extract<55:48>(v3018)
  t389 = extract<47:40>(v3018)
  t390 = extract<39:32>(v3018)
  t391 = extract<31:24>(v3018)
  t392 = extract<23:16>(v3018)
  t393 = extract<15:8>(v3018)
  t394 = extract<63:56>(v2805)
  t395 = extract<55:48>(v2805)
  t396 = extract<47:40>(v2805)
  t397 = extract<39:32>(v2805)
  t398 = extract<31:24>(v2805)
  t399 = extract<23:16>(v2805)
  t400 = extract<15:8>(v2805)
  t401 = extract<63:56>(v3689)
  t402 = extract<55:48>(v3689)
  t403 = extract<47:40>(v3689)
  t404 = extract<39:32>(v3689)
  t405 = extract<31:24>(v3689)
  t406 = extract<23:16>(v3689)
  t407 = extract<15:8>(v3689)
  t408 = extract<63:56>(v5420)
  t409 = extract<55:48>(v5420)
  t410 = extract<47:40>(v5420)
  t411 = extract<39:32>(v5420)
  t412 = extract<31:24>(v5420)
  t413 = extract<23:16>(v5420)
  t414 = extract<15:8>(v5420)
  t415 = extract<63:56>(v6585)
  t416 = extract<55:48>(v6585)
  t417 = extract<47:40>(v6585)
  t418 = extract<39:32>(v6585)
  t419 = extract<31:24>(v6585)
  t420 = extract<23:16>(v6585)
  t421 = extract<15:8>(v6585)
  t422 = extract<63:56>(v6667)
  t423 = extract<55:48>(v6667)
  t424 = extract<47:40>(v6667)
  t425 = extract<39:32>(v6667)
  t426 = extract<31:24>(v6667)
  t427 = extract<23:16>(v6667)
  t428 = extract<15:8>(v6667)
  t429 = extract<63:56>(v6747)
  t430 = extract<55:48>(v6747)
  t431 = extract<47:40>(v6747)
  t432 = extract<39:32>(v6747)
  t433 = extract<31:24>(v6747)
  t434 = extract<23:16>(v6747)
  t435 = extract<15:8>(v6747)
  t436 = extract<63:56>(v6931)
  t437 = extract<55:48>(v6931)
  t438 = extract<47:40>(v6931)
  t439 = extract<39:32>(v6931)
  t440 = extract<31:24>(v6931)
  t441 = extract<23:16>(v6931)
  t442 = extract<15:8>(v6931)
  t443 = (v7284 - v7291)
  t444 = extract<63:56>(v7827)
  t445 = extract<55:48>(v7827)
  t446 = extract<47:40>(v7827)
  t447 = extract<39:32>(v7827)
  t448 = extract<31:24>(v7827)
  t449 = extract<23:16>(v7827)
  t450 = extract<15:8>(v7827)
  t451 = (((v8199 == 0) ? 0x1 : 0x0) | 0x1)
  t452 = zext<?>(v8210)
  t453 = extract<63:56>(v8247)
  t454 = extract<55:48>(v8247)
  t455 = extract<47:40>(v8247)
  t456 = extract<39:32>(v8247)
  t457 = extract<31:24>(v8247)
  t458 = extract<23:16>(v8247)
  t459 = extract<15:8>(v8247)
  t460 = extract<63:56>(v8282)
  t461 = extract<55:48>(v8282)
  t462 = extract<47:40>(v8282)
  t463 = extract<39:32>(v8282)
  t464 = extract<31:24>(v8282)
  t465 = extract<23:16>(v8282)
  t466 = extract<15:8>(v8282)
  t467 = extract<31:0>(v8419)
  t468 = (v8447 & 0x3fffffff)
  t469 = extract<31:0>((v8419 + v8429))
  t470 = (v8458 & 0x3fffffff)
  t471 = extract<31:0>(v8509)
  t472 = (v8516 & 0x3fffffff)
  t473 = (v8450 - v8461)
  t474 = extract<31:0>((v8542 + v8480))
  t475 = (extract<31:0>(v8509) + v8544)
  t476 = (v8547 & 0x3fffffff)
  t477 = (v8519 - v8572)
  t478 = (v8544 & 0x3fffffff)
  t479 = ((((((~(v8536) & ~(v8540)) == 1) ? 0x1 : 0x0) & ((v8630 == 1) ? 0x1 : 0x0)) | (((~(v8617) & ~(v8621)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8607))
  t480 = zext<?>(v8656)
  t481 = extract<63:56>(v8714)
  t482 = extract<55:48>(v8714)
  t483 = extract<47:40>(v8714)
  t484 = extract<39:32>(v8714)
  t485 = extract<31:24>(v8714)
  t486 = extract<23:16>(v8714)
  t487 = extract<15:8>(v8714)
  t488 = extract<31:0>(v8180)
  t489 = (v8794 & 0x1eb5f729)
  t490 = (v8797 + v8797)
  t491 = extract<31:0>((v8180 + v8814))
  t492 = (v8816 & 0x3fffffff)
  t493 = -(v8805)
  t494 = (v8827 + extract<31:0>(v8180))
  t495 = (v8836 + 0x3eb5f729)
  t496 = (v8845 & 0x3fffffff)
  t497 = (extract<31:0>(v8875) & 0x2d5de87b)
  t498 = (v8819 - 0x3eb5f729)
  t499 = (v8854 - v8819)
  t500 = (extract<31:0>(v8864) + extract<31:0>(v8905))
  t501 = extract<31:0>((v8925 + v8933))
  t502 = (v8935 - v8882)
  t503 = (v8940 - extract<31:0>(v8922))
  t504 = (v8935 & 0x3fffffff)
  t505 = (v8949 & 0x3fffffff)
  t506 = (v8974 - 0x36aef43d)
  t507 = (v8924 & 0x3fffffff)
  t508 = (v8982 - v8974)
  t509 = (v8882 + extract<31:0>(v8922))
  t510 = -(v9060)
  t511 = (v9069 & 0x3fffffff)
  t512 = (((((((v8899 == 1) ? 0x1 : 0x0) & ((v9032 == 1) ? 0x1 : 0x0)) | ((v9019 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8994)) - ((((((~(v8916) & ~(v8920)) == 1) ? 0x1 : 0x0) & ((v9083 == 1) ? 0x1 : 0x0)) | (((~(v9052) & ~(v9056)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9001) & 0xd))) + 0x6)
  t513 = zext<?>(v9150)
  t514 = extract<31:0>((v9433 + v9447))
  t515 = (v9449 & 0x3fffffff)
  t516 = (0x1ff000 - v9452)
  t517 = (extract<31:0>(v9462) + extract<31:0>(v9484))
  t518 = (0x1fffc + v9486)
  t519 = (0x3fffffff & v9497)
  t520 = (0x1fffc - v9506)
  t521 = extract<63:56>(v9566)
  t522 = extract<55:48>(v9566)
  t523 = extract<47:40>(v9566)
  t524 = extract<39:32>(v9566)
  t525 = extract<31:24>(v9566)
  t526 = extract<23:16>(v9566)
  t527 = extract<15:8>(v9566)
  t528 = extract<63:56>(v9631)
  t529 = extract<55:48>(v9631)
  t530 = extract<47:40>(v9631)
  t531 = extract<39:32>(v9631)
  t532 = extract<31:24>(v9631)
  t533 = extract<23:16>(v9631)
  t534 = extract<15:8>(v9631)
  t535 = extract<63:56>(v9644)
  t536 = extract<55:48>(v9644)
  t537 = extract<47:40>(v9644)
  t538 = extract<39:32>(v9644)
  t539 = extract<31:24>(v9644)
  t540 = extract<23:16>(v9644)
  t541 = extract<15:8>(v9644)
  t542 = extract<63:56>(v9657)
  t543 = extract<55:48>(v9657)
  t544 = extract<47:40>(v9657)
  t545 = extract<39:32>(v9657)
  t546 = extract<31:24>(v9657)
  t547 = extract<23:16>(v9657)
  t548 = extract<15:8>(v9657)
  t549 = (v9486 & 0x3fffffff)
  t550 = ((((((~(v9478) & ~(v9482)) == 1) ? 0x1 : 0x0) & ((v9699 == 1) ? 0x1 : 0x0)) | (((~(v9545) & ~(v9549)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9535))
  t551 = zext<?>(v9734)
  t552 = extract<63:56>(v10298)
  t553 = extract<55:48>(v10298)
  t554 = extract<47:40>(v10298)
  t555 = extract<39:32>(v10298)
  t556 = extract<31:24>(v10298)
  t557 = extract<23:16>(v10298)
  t558 = extract<15:8>(v10298)
  t559 = extract<63:56>(v10288)
  t560 = extract<55:48>(v10288)
  t561 = extract<47:40>(v10288)
  t562 = extract<39:32>(v10288)
  t563 = extract<31:24>(v10288)
  t564 = extract<23:16>(v10288)
  t565 = extract<15:8>(v10288)
  t566 = extract<63:56>(v10254)
  t567 = extract<55:48>(v10254)
  t568 = extract<47:40>(v10254)
  t569 = extract<39:32>(v10254)
  t570 = extract<31:24>(v10254)
  t571 = extract<23:16>(v10254)
  t572 = extract<15:8>(v10254)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18005b78f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18227600d: mov rbp, rsp
    rbp = v2770;

    // 0x182276017: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182276022: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x182276027: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x182276068: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x1822760af: sub rsi, r10
    rsi = t1;

    // 0x1822760bd: mov rdi, r15
    rdi = v2960;

    // 0x1822760c0: sub rdi, r10
    rdi = t2;

    // 0x1822760c3: sub rdi, rsi
    rdi = v2964;

    // 0x1822760c6: add rsi, r10
    rsi = v2805;

    // 0x1822760cd: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822760e2: mov rbx, qword ptr [r12 + 0x28]
    rbx = v2055;

    // 0x1822760e7: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822760f0: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x182276111: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x18227611d: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x18227612c: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x18227613b: mov r9, qword ptr [r12 + 0x130]
    r9 = v2057;

    // 0x182276147: mov r9, qword ptr [r12 + 0x160]
    r9 = v2048;

    // 0x182276156: mov r9, qword ptr [r12 + 0x168]
    r9 = v2051;

    // 0x182276165: mov r9, qword ptr [r12 + 0x188]
    r9 = v2598;

    // 0x182276174: mov r9, qword ptr [r12 + 0x190]
    r9 = v2652;

    // 0x182276187: mov rsi, rdx
    rsi = v2856;

    // 0x1822761bc: mov r9, r8
    r9 = v2807;

    // 0x1822761e7: mov r10, r9
    r10 = v3232;

    // 0x182276259: mov r9, r13
    r9 = v3176;

    // 0x18227625c: mov r8, r13
    r8 = v3176;

    // 0x182276273: or r9, rdi
    r9 = v3391;

    // 0x182276276: mov rax, r15
    rax = v2960;

    // 0x182276279: mov rcx, r15
    rcx = v2960;

    // 0x18227627f: mov r15, qword ptr [rbp - 0x50]
    r15 = v2875;

    // 0x182276298: mov r14, qword ptr [rbp - 0x28]
    r14 = v2856;

    // 0x1822762a2: sub rdx, rax
    rdx = v3502;

    // 0x1822762c3: mov rbx, r10
    rbx = v3283;

    // 0x1822762c6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3085;

    // 0x1822762cd: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3163;

    // 0x1822762d4: sub rsi, r10
    rsi = t3;

    // 0x1822762d7: sub rsi, rdx
    rsi = t4;

    // 0x1822762e4: add rdi, rsi
    rdi = t5;

    // 0x1822762fb: add rsi, rdi
    rsi = v3590;

    // 0x18227630f: mov rsi, r14
    rsi = v3492;

    // 0x182276312: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2992;

    // 0x182276316: sub rsi, rdi
    rsi = t6;

    // 0x182276319: add rsi, rdx
    rsi = t7;

    // 0x18227631c: mov rax, rcx
    rax = v3456;

    // 0x18227631f: mov r13, rcx
    r13 = v3456;

    // 0x182276322: sub r13, rdi
    r13 = t8;

    // 0x182276325: mov rdi, r15
    rdi = v3466;

    // 0x18227632c: sub rsi, r13
    rsi = v3642;

    // 0x182276340: add rcx, rsi
    rcx = t9;

    // 0x182276351: mov rcx, rbx
    rcx = v3548;

    // 0x182276357: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3111;

    // 0x18227635b: sub rbx, rdx
    rbx = t10;

    // 0x182276368: add rsi, rbx
    rsi = t11;

    // 0x18227637c: add rbx, rsi
    rbx = v3741;

    // 0x182276393: mov r15, rcx
    r15 = v3710;

    // 0x1822763bd: mov r12, rcx
    r12 = v3710;

    // 0x1822763cd: sub rax, rdx
    rax = v3851;

    // 0x1822763e0: add rbx, rdx
    rbx = v3877;

    // 0x1822763e7: add rbx, rsi
    rbx = v3885;

    // 0x182276402: mov rdx, r8
    rdx = v3404;

    // 0x182276409: xor r8, r10
    r8 = v3915;

    // 0x182276410: mov rcx, r8
    rcx = v3937;

    // 0x182276417: mov r15, r8
    r15 = v3937;

    // 0x18227642b: xor rdx, rdi
    rdx = v3966;

    // 0x182276432: mov rcx, rdx
    rcx = v3975;

    // 0x182276439: mov rax, rdx
    rax = v3975;

    // 0x18227644a: mov r8, r15
    r8 = v4011;

    // 0x182276454: mov rcx, qword ptr [rbp - 8]
    rcx = v3520;

    // 0x182276460: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2992;

    // 0x182276464: add r13, rdi
    r13 = v4045;

    // 0x182276467: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3689;

    // 0x18227649c: lea r12, [rcx + rdi]
    r12 = t12;

    // 0x1822764b8: add r12, rcx
    r12 = v4132;

    // 0x1822764ef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3404;

    // 0x1822764f3: mov rax, rdx
    rax = v4214;

    // 0x1822764f6: xor rax, rdi
    rax = v4212;

    // 0x1822764fd: mov rcx, rax
    rcx = v4225;

    // 0x182276504: mov r11, rax
    r11 = v4225;

    // 0x18227650e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3468;

    // 0x182276512: add rcx, r9
    rcx = v3447;

    // 0x182276551: mov rdi, rdx
    rdi = v4214;

    // 0x182276554: xor rdi, r9
    rdi = v4344;

    // 0x18227655b: mov rcx, rdi
    rcx = v4355;

    // 0x182276562: mov r11, rdi
    r11 = v4355;

    // 0x18227656c: mov rcx, qword ptr [rbp - 8]
    rcx = v4030;

    // 0x182276570: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3602;

    // 0x182276574: mov r15, qword ptr [rbp - 0x38]
    r15 = v4256;

    // 0x18227657c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4057;

    // 0x182276580: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3753;

    // 0x1822765c3: imul r9, rax
    r9 = v4481;

    // 0x1822765c7: mov r15, rax
    r15 = v4474;

    // 0x1822765e6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2854;

    // 0x1822765f4: imul rsi, rax
    rsi = v4518;

    // 0x182276602: mov r8, qword ptr [rbp - 0x90]
    r8 = v3781;

    // 0x182276660: mov rdx, r8
    rdx = v4564;

    // 0x182276683: mov r10, rdx
    r10 = v4671;

    // 0x182276699: imul r8, r15
    r8 = v4690;

    // 0x1822766a0: mov r13, qword ptr [rbp - 0x50]
    r13 = v2875;

    // 0x1822766b8: sub r14, rdx
    r14 = v4762;

    // 0x1822766c8: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3163;

    // 0x1822766d2: add rax, rdx
    rax = v4790;

    // 0x1822766d9: add rax, rsi
    rax = v4798;

    // 0x1822766e6: mov r14, r10
    r14 = v4707;

    // 0x182276700: mov r10, rsi
    r10 = v4822;

    // 0x18227671e: mov rdx, rsi
    rdx = v4872;

    // 0x182276735: sub rsi, rdx
    rsi = v4906;

    // 0x182276749: mov r12, rdi
    r12 = v4536;

    // 0x18227675d: add rdx, rsi
    rdx = v4940;

    // 0x182276760: add rdx, r8
    rdx = v4959;

    // 0x18227678e: imul rdx, qword ptr [rbp - 8]
    rdx = v5007;

    // 0x182276793: mov r9, qword ptr [rbp - 0x28]
    r9 = v2856;

    // 0x1822767b3: mov rsi, rcx
    rsi = v5039;

    // 0x1822767c4: mov rdi, rsi
    rdi = v5076;

    // 0x1822767f3: mov r10, qword ptr [rbp - 0x20]
    r10 = v3033;

    // 0x1822767f7: sub rcx, r10
    rcx = t13;

    // 0x1822767fa: add rcx, rax
    rcx = t14;

    // 0x182276808: mov rax, r8
    rax = v5171;

    // 0x18227680b: sub rax, r10
    rax = t15;

    // 0x18227680e: mov rdx, rax
    rdx = v5175;

    // 0x182276811: sub rdx, rcx
    rdx = v5183;

    // 0x182276814: add rcx, r10
    rcx = v5149;

    // 0x18227681b: mov rdi, qword ptr [rdx + rcx]
    rdi = v4403;

    // 0x182276832: mov rcx, rdi
    rcx = v5205;

    // 0x182276843: sub r15, rcx
    r15 = v5224;

    // 0x182276853: mov rbx, rcx
    rbx = v5267;

    // 0x182276856: mov rcx, r11
    rcx = v4755;

    // 0x182276863: mov r15, qword ptr [rbp - 0x68]
    r15 = v4831;

    // 0x182276884: sub r9, r10
    r9 = t16;

    // 0x182276887: add r9, rcx
    r9 = t17;

    // 0x182276897: sub r9, rsi
    r9 = t18;

    // 0x1822768a4: add rcx, r9
    rcx = t19;

    // 0x1822768ab: sub rax, rsi
    rax = t20;

    // 0x1822768ae: sub rax, rcx
    rax = v5374;

    // 0x1822768bb: add rdx, rax
    rdx = t21;

    // 0x1822768be: add rsi, r10
    rsi = t22;

    // 0x1822768c1: add rsi, rcx
    rsi = v5400;

    // 0x1822768c8: add rsi, rdx
    rsi = v5408;

    // 0x1822768dc: mov rdx, rdi
    rdx = v5205;

    // 0x1822768e6: mov rcx, rdx
    rcx = v5450;

    // 0x1822768ed: mov rsi, rdx
    rsi = v5450;

    // 0x182276904: mov r9, rdi
    r9 = v5205;

    // 0x18227690e: mov rcx, r9
    rcx = v5497;

    // 0x182276915: mov rdx, r9
    rdx = v5497;

    // 0x182276937: mov r9, rdi
    r9 = v5205;

    // 0x182276941: mov rcx, r9
    rcx = v5559;

    // 0x182276948: mov r10, r9
    r10 = v5559;

    // 0x182276980: mov r9, rdi
    r9 = v5205;

    // 0x182276991: mov rcx, r9
    rcx = v5647;

    // 0x182276998: mov r10, r9
    r10 = v5647;

    // 0x1822769dc: add r11, rsi
    r11 = v5724;

    // 0x1822769f8: mov r8, rdi
    r8 = v5205;

    // 0x182276a02: mov rcx, r8
    rcx = v5789;

    // 0x182276a09: mov r10, r8
    r10 = v5789;

    // 0x182276a3a: mov r8, qword ptr [rbp - 0x30]
    r8 = v3404;

    // 0x182276a3e: xor r8, rdx
    r8 = v5855;

    // 0x182276a45: mov rcx, r8
    rcx = v5866;

    // 0x182276a4c: mov rdi, r8
    rdi = v5866;

    // 0x182276a6a: mov rcx, rdi
    rcx = v5924;

    // 0x182276a78: mov rdi, r14
    rdi = v4820;

    // 0x182276a8e: sub r8, rax
    r8 = v5970;

    // 0x182276a95: add r8, rax
    r8 = v5944;

    // 0x182276a98: mov rax, rcx
    rax = v5931;

    // 0x182276a9b: sub rax, r8
    rax = v5992;

    // 0x182276ab5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3150;

    // 0x182276abc: mov rdx, rsi
    rdx = v6014;

    // 0x182276abf: xor rdx, rax
    rdx = v6012;

    // 0x182276ac6: mov rcx, rdx
    rcx = v6025;

    // 0x182276acd: mov r10, rdx
    r10 = v6025;

    // 0x182276ae4: mov r11, rsi
    r11 = v6014;

    // 0x182276ae7: xor r11, rdx
    r11 = v6061;

    // 0x182276aee: mov rcx, r11
    rcx = v6072;

    // 0x182276af5: mov rbx, r11
    rbx = v6072;

    // 0x182276b11: mov r12, qword ptr [rbp - 0x10]
    r12 = v4474;

    // 0x182276b41: mov rdx, rsi
    rdx = v6014;

    // 0x182276b44: mov r11, rsi
    r11 = v6014;

    // 0x182276b47: xor r11, rax
    r11 = v6179;

    // 0x182276b4e: mov rcx, r11
    rcx = v6192;

    // 0x182276b55: mov rbx, r11
    rbx = v6192;

    // 0x182276b8d: mov r11, rdx
    r11 = v6181;

    // 0x182276b90: xor r11, rax
    r11 = v6267;

    // 0x182276b97: mov rcx, r11
    rcx = v6278;

    // 0x182276b9e: mov rbx, r11
    rbx = v6278;

    // 0x182276be3: mov r11, rdx
    r11 = v6181;

    // 0x182276be6: xor r11, rax
    r11 = v6371;

    // 0x182276bed: mov rcx, r11
    rcx = v6382;

    // 0x182276bf4: mov rdx, r11
    rdx = v6382;

    // 0x182276c0f: mov rdi, r14
    rdi = v6149;

    // 0x182276c12: add rdi, r8
    rdi = v5984;

    // 0x182276c15: mov rax, rdx
    rax = v6422;

    // 0x182276c18: sub rax, rdi
    rax = v6450;

    // 0x182276c32: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3020;

    // 0x182276c36: mov r10, rsi
    r10 = v6472;

    // 0x182276c39: xor r10, r8
    r10 = t23;

    // 0x182276c3c: imul r10, r8
    r10 = t24;

    // 0x182276c40: mov rcx, r10
    rcx = v6483;

    // 0x182276c43: shr rcx, 0x3c
    rcx = t25;

    // 0x182276c47: mov rdx, r10
    rdx = v6483;

    // 0x182276c4a: shr rdx, 0x20
    rdx = t26;

    // 0x182276c4e: shr rdx, cl
    rdx = t27;

    // 0x182276c5b: mov rax, rsi
    rax = v6472;

    // 0x182276c5e: mov r11, rsi
    r11 = v6472;

    // 0x182276c61: xor rax, rbx
    rax = t28;

    // 0x182276c64: imul rax, rbx
    rax = t29;

    // 0x182276c68: mov rcx, rax
    rcx = v6525;

    // 0x182276c6b: shr rcx, 0x3c
    rcx = t30;

    // 0x182276c6f: mov r13, rax
    r13 = v6525;

    // 0x182276c72: shr r13, 0x20
    r13 = t31;

    // 0x182276c76: shr r13, cl
    r13 = t32;

    // 0x182276c79: xor rdx, r10
    rdx = t33;

    // 0x182276c7c: imul rdx, r8
    rdx = t34;

    // 0x182276c80: xor r13, rax
    r13 = t35;

    // 0x182276c83: imul r13, rbx
    r13 = t36;

    // 0x182276c87: xor r13, rdx
    r13 = t37;

    // 0x182276c94: xor rax, r13
    rax = t38;

    // 0x182276c97: mov rsi, rax
    rsi = v6585;

    // 0x182276cab: mov rbx, r11
    rbx = v6516;

    // 0x182276cae: mov r8, r11
    r8 = v6516;

    // 0x182276cb1: xor r8, rax
    r8 = t39;

    // 0x182276cb4: imul r8, rax
    r8 = t40;

    // 0x182276cb8: mov rcx, r8
    rcx = v6618;

    // 0x182276cbb: shr rcx, 0x3c
    rcx = t41;

    // 0x182276cbf: mov r10, r8
    r10 = v6618;

    // 0x182276cc2: shr r10, 0x20
    r10 = t42;

    // 0x182276cc6: shr r10, cl
    r10 = t43;

    // 0x182276cc9: xor r10, r8
    r10 = t44;

    // 0x182276ccc: imul r10, rax
    r10 = t45;

    // 0x182276cd0: xor r10, rdx
    r10 = t46;

    // 0x182276cdd: xor rax, r10
    rax = t47;

    // 0x182276ce0: mov r11, rax
    r11 = v6667;

    // 0x182276cf4: mov r8, rbx
    r8 = v6607;

    // 0x182276cf7: xor r8, rax
    r8 = t48;

    // 0x182276cfa: imul r8, rax
    r8 = t49;

    // 0x182276cfe: mov rcx, r8
    rcx = v6698;

    // 0x182276d01: shr rcx, 0x3c
    rcx = t50;

    // 0x182276d05: mov r10, r8
    r10 = v6698;

    // 0x182276d08: shr r10, 0x20
    r10 = t51;

    // 0x182276d0c: shr r10, cl
    r10 = t52;

    // 0x182276d0f: xor r10, r8
    r10 = t53;

    // 0x182276d12: imul r10, rax
    r10 = t54;

    // 0x182276d16: xor r10, rdx
    r10 = t55;

    // 0x182276d23: xor rax, r10
    rax = t56;

    // 0x182276d26: mov rcx, rax
    rcx = v6747;

    // 0x182276d3f: mov r8, qword ptr [rbp - 0x40]
    r8 = v2854;

    // 0x182276d57: mov r12, r14
    r12 = v6787;

    // 0x182276d6b: sub r14, r13
    r14 = v6828;

    // 0x182276d79: mov rax, r11
    rax = v6674;

    // 0x182276d7c: or rax, rsi
    rax = t57;

    // 0x182276d82: or rax, rcx
    rax = t58;

    // 0x182276d85: sete r9b
    r9 = t59;

    // 0x182276d93: mov r10, rbx
    r10 = v6607;

    // 0x182276d96: xor r10, rax
    r10 = t60;

    // 0x182276d99: imul r10, rax
    r10 = t61;

    // 0x182276d9d: mov rcx, r10
    rcx = v6891;

    // 0x182276da0: shr rcx, 0x3c
    rcx = t62;

    // 0x182276da4: mov rsi, r10
    rsi = v6891;

    // 0x182276da7: shr rsi, 0x20
    rsi = t63;

    // 0x182276dab: shr rsi, cl
    rsi = t64;

    // 0x182276dae: xor rsi, r10
    rsi = t65;

    // 0x182276db1: imul rsi, rax
    rsi = t66;

    // 0x182276db5: xor rsi, rdx
    rsi = t67;

    // 0x182276dbf: mov rax, rsi
    rax = v6931;

    // 0x182276dc2: sub rax, rdi
    rax = v6949;

    // 0x182276dc5: sub rax, r12
    rax = v6951;

    // 0x182276dc8: sub rax, r14
    rax = v6959;

    // 0x182276dd5: add r12, rax
    r12 = t68;

    // 0x182276de2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3124;

    // 0x182276de9: mov rdx, r11
    rdx = v6987;

    // 0x182276dec: xor rdx, rsi
    rdx = t69;

    // 0x182276def: imul rdx, rsi
    rdx = t70;

    // 0x182276df3: mov rcx, rdx
    rcx = v6998;

    // 0x182276df6: shr rcx, 0x3c
    rcx = t71;

    // 0x182276dfa: mov r10, rdx
    r10 = v6998;

    // 0x182276dfd: shr r10, 0x20
    r10 = t72;

    // 0x182276e01: shr r10, cl
    r10 = t73;

    // 0x182276e04: xor r10, rdx
    r10 = t74;

    // 0x182276e11: mov rbx, r11
    rbx = v6987;

    // 0x182276e14: xor rbx, rdx
    rbx = t75;

    // 0x182276e17: imul rbx, rdx
    rbx = t76;

    // 0x182276e1b: mov rcx, rbx
    rcx = v7045;

    // 0x182276e1e: shr rcx, 0x3c
    rcx = t77;

    // 0x182276e22: mov rdi, rbx
    rdi = v7045;

    // 0x182276e25: shr rdi, 0x20
    rdi = t78;

    // 0x182276e29: shr rdi, cl
    rdi = t79;

    // 0x182276e2c: imul r10, rsi
    r10 = t80;

    // 0x182276e30: xor rdi, rbx
    rdi = t81;

    // 0x182276e33: imul rdi, rdx
    rdi = t82;

    // 0x182276e37: xor r10, rdi
    r10 = t83;

    // 0x182276e44: mov rsi, r11
    rsi = v6987;

    // 0x182276e47: xor rsi, rdx
    rsi = t84;

    // 0x182276e4a: imul rsi, rdx
    rsi = t85;

    // 0x182276e4e: mov rcx, rsi
    rcx = v7107;

    // 0x182276e51: shr rcx, 0x3c
    rcx = t86;

    // 0x182276e55: mov rbx, rsi
    rbx = v7107;

    // 0x182276e58: shr rbx, 0x20
    rbx = t87;

    // 0x182276e5c: shr rbx, cl
    rbx = t88;

    // 0x182276e69: xor rcx, r10
    rcx = t89;

    // 0x182276e6c: xor rbx, rsi
    rbx = t90;

    // 0x182276e6f: imul rbx, rdx
    rbx = t91;

    // 0x182276e73: xor rbx, rdi
    rbx = t92;

    // 0x182276e80: xor rdx, rbx
    rdx = t93;

    // 0x182276e83: mov rsi, r8
    rsi = v6791;

    // 0x182276e91: or rdx, rcx
    rdx = t94;

    // 0x182276e9b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5242;

    // 0x182276ea2: lea rdx, [rcx + rax]
    rdx = v7203;

    // 0x182276ea6: sete r10b
    r10 = t95;

    // 0x182276eb4: mov rax, r11
    rax = v6987;

    // 0x182276eb7: xor rax, r8
    rax = t96;

    // 0x182276eba: imul rax, r8
    rax = t97;

    // 0x182276ebe: mov rcx, rax
    rcx = v7222;

    // 0x182276ec1: shr rcx, 0x3c
    rcx = t98;

    // 0x182276ec5: mov rbx, rax
    rbx = v7222;

    // 0x182276ec8: shr rbx, 0x20
    rbx = t99;

    // 0x182276ecc: shr rbx, cl
    rbx = t100;

    // 0x182276ecf: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5703;

    // 0x182276ed6: mov r9, qword ptr [rbp - 0x150]
    r9 = v5743;

    // 0x182276ee1: and r10b, sil
    r10 = t101;

    // 0x182276ee4: xor rbx, rax
    rbx = t102;

    // 0x182276ee7: imul rbx, r8
    rbx = t103;

    // 0x182276eeb: xor rbx, rdi
    rbx = t104;

    // 0x182276f07: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5420;

    // 0x182276f19: sete sil
    rsi = t105;

    // 0x182276f27: xor r11, rax
    r11 = t106;

    // 0x182276f2a: imul r11, rax
    r11 = t107;

    // 0x182276f2e: mov rcx, r11
    rcx = v7336;

    // 0x182276f31: shr rcx, 0x3c
    rcx = t108;

    // 0x182276f35: mov rbx, r11
    rbx = v7336;

    // 0x182276f38: shr rbx, 0x20
    rbx = t109;

    // 0x182276f3c: shr rbx, cl
    rbx = t110;

    // 0x182276f3f: xor rbx, r11
    rbx = t111;

    // 0x182276f42: imul rbx, rax
    rbx = t112;

    // 0x182276f46: xor rbx, rdi
    rbx = t113;

    // 0x182276f49: sub rbx, qword ptr [rbp - 0x130]
    rbx = v7376;

    // 0x182276f50: sub rbx, qword ptr [rbp - 0x128]
    rbx = v7383;

    // 0x182276f57: sub rbx, r14
    rbx = v7391;

    // 0x182276f5a: sub rbx, r12
    rbx = v7399;

    // 0x182276f67: add rax, rbx
    rax = t114;

    // 0x182276f70: add r13, qword ptr [rbp - 0x110]
    r13 = v2792;

    // 0x182276f77: add r13, r14
    r13 = v7434;

    // 0x182276f7a: add r13, r12
    r13 = v7442;

    // 0x182276f8e: mov r14, rsi
    r14 = v7427;

    // 0x182276f91: add rcx, rax
    rcx = v7460;

    // 0x182276f9b: mov rax, qword ptr [rbp - 0x178]
    rax = v4313;

    // 0x182276fa2: or rax, qword ptr [rbp - 0xa8]
    rax = v4185;

    // 0x182276fa9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2992;

    // 0x182276fad: sub rdx, r8
    rdx = v7502;

    // 0x182276fb0: or rax, qword ptr [rbp - 0x170]
    rax = v4443;

    // 0x182276fbf: mov bl, byte ptr [rbp - 0x20]
    rbx = t115;

    // 0x182276fc2: or bl, cl
    rbx = t116;

    // 0x182276fc9: mov r10, qword ptr [rbp - 0x30]
    r10 = v7174;

    // 0x182276fcd: mov rsi, r10
    rsi = v7550;

    // 0x182276fd0: mov r9, qword ptr [rbp - 0x18]
    r9 = v6838;

    // 0x182276fd4: or rsi, r9
    rsi = v7554;

    // 0x182276fde: mov rcx, r14
    rcx = v7472;

    // 0x182276fe1: mov r12, qword ptr [rbp - 0x48]
    r12 = v6769;

    // 0x182276fe5: or rcx, r12
    rcx = v7576;

    // 0x182276fe8: or rcx, rsi
    rcx = v7556;

    // 0x182276fee: or rcx, rax
    rcx = v7592;

    // 0x182276ff1: imul rcx, rdx
    rcx = v7504;

    // 0x182276ff5: mov rbx, rcx
    rbx = v7601;

    // 0x182276ff8: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3005;

    // 0x182276fff: mov r11, qword ptr [rbp - 0x160]
    r11 = v5724;

    // 0x182277009: mov rcx, qword ptr [rbp - 8]
    rcx = v5952;

    // 0x18227700d: or rcx, qword ptr [rbp - 0x10]
    rcx = v6131;

    // 0x182277015: mov r13, rcx
    r13 = v7621;

    // 0x18227701c: add r11, rax
    r11 = v7607;

    // 0x182277030: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2856;

    // 0x182277044: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3020;

    // 0x182277048: imul rax, rdi
    rax = t117;

    // 0x18227704c: sub rax, r11
    rax = t118;

    // 0x182277053: sub rdx, rax
    rdx = v7672;

    // 0x182277056: mov rsi, rax
    rsi = v7696;

    // 0x182277070: imul rax, rdi
    rax = t119;

    // 0x182277074: sub rax, r11
    rax = t120;

    // 0x182277077: sub rax, rsi
    rax = v7726;

    // 0x18227707a: add rsi, r11
    rsi = v7645;

    // 0x18227707d: mov rdx, rcx
    rdx = v7712;

    // 0x182277084: sub rax, rdx
    rax = v7734;

    // 0x182277087: sub rcx, rdx
    rcx = v7712;

    // 0x18227708a: add rsi, rdx
    rsi = v7742;

    // 0x18227708d: mov r11, r10
    r11 = v7550;

    // 0x182277094: sub rcx, rax
    rcx = v7764;

    // 0x182277097: add rsi, rax
    rsi = v7772;

    // 0x18227709e: add rsi, rcx
    rsi = v7794;

    // 0x1822770a5: mov r10, qword ptr [rbp - 0x98]
    r10 = v7312;

    // 0x1822770ac: add rbx, r10
    rbx = v7605;

    // 0x1822770b3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3059;

    // 0x1822770cb: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3046;

    // 0x1822770e5: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v4331;

    // 0x1822770f2: mov rax, qword ptr [rbp - 0x50]
    rax = v2875;

    // 0x182277112: mov rsi, r9
    rsi = v7554;

    // 0x18227711e: mov r9, r11
    r9 = v7780;

    // 0x182277121: or rax, r11
    rax = v7949;

    // 0x182277124: or r15, r14
    r15 = v7472;

    // 0x182277127: or r15, rax
    r15 = v7958;

    // 0x18227712a: or r15, rdx
    r15 = v7972;

    // 0x18227712d: imul r8, r15
    r8 = v7878;

    // 0x182277131: mov rax, r15
    rax = v7979;

    // 0x182277134: mul rcx
    rax = v7870;

    // 0x182277137: add rdx, r8
    rdx = v7986;

    // 0x182277150: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3072;

    // 0x182277157: sub rdx, r10
    rdx = v8043;

    // 0x18227715a: mov rax, r13
    rax = v7632;

    // 0x18227715d: mov r11, r12
    r11 = v7576;

    // 0x182277160: or rax, r12
    rax = v7576;

    // 0x182277167: mov r8, rdi
    r8 = v7682;

    // 0x18227716a: sub r8, r10
    r8 = v8068;

    // 0x182277171: sub r8, rax
    r8 = v8070;

    // 0x182277174: sub rdx, rax
    rdx = v8045;

    // 0x182277177: mov rax, r8
    rax = v8080;

    // 0x18227717e: add rcx, rax
    rcx = v8098;

    // 0x182277181: sub rdx, rax
    rdx = v8088;

    // 0x182277184: sub r8, rax
    r8 = v8080;

    // 0x18227718b: add rcx, rdx
    rcx = v8126;

    // 0x18227718e: sub r8, rdx
    r8 = v8118;

    // 0x182277191: mov r15, r14
    r15 = v7472;

    // 0x182277198: add r8, rcx
    r8 = v8130;

    // 0x18227719f: mov rax, qword ptr [rbp - 0x138]
    rax = v6747;

    // 0x1822771a6: or rax, qword ptr [rbp - 0x140]
    rax = t121;

    // 0x1822771ad: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3124;

    // 0x1822771b4: mov rdx, rbx
    rdx = v8180;

    // 0x1822771b7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3085;

    // 0x1822771be: sub rdx, rcx
    rdx = t122;

    // 0x1822771c1: or rax, qword ptr [rbp - 0x148]
    rax = t123;

    // 0x1822771c8: setne al
    rax = t124;

    // 0x1822771cb: or al, byte ptr [rbp - 0xd8]
    rax = t125;

    // 0x1822771d1: movzx r12d, al
    r12 = t126;

    // 0x1822771d5: mov eax, r12d
    rax = t126;

    // 0x1822771dd: mov r13, r14
    r13 = v7472;

    // 0x1822771e8: add rdx, rcx
    rdx = v8184;

    // 0x1822771f2: mov rdx, rdi
    rdx = v7682;

    // 0x1822771f5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3098;

    // 0x1822771fc: sub rdx, rcx
    rdx = t127;

    // 0x182277203: add rdx, rcx
    rdx = v8268;

    // 0x182277217: mov rsi, rdi
    rsi = v7682;

    // 0x18227721a: xor rsi, rax
    rsi = t128;

    // 0x18227721d: imul rsi, rax
    rsi = t129;

    // 0x182277221: mov rcx, rsi
    rcx = v8312;

    // 0x182277224: shr rcx, 0x3c
    rcx = t130;

    // 0x182277228: mov rdx, rsi
    rdx = v8312;

    // 0x18227722b: shr rdx, 0x20
    rdx = t131;

    // 0x18227722f: shr rdx, cl
    rdx = t132;

    // 0x182277232: xor rdx, rsi
    rdx = t133;

    // 0x18227723f: xor rdi, rsi
    rdi = t134;

    // 0x182277242: imul rdi, rsi
    rdi = t135;

    // 0x182277246: mov rcx, rdi
    rcx = v8357;

    // 0x182277249: shr rcx, 0x3c
    rcx = t136;

    // 0x18227724d: mov r15, rdi
    r15 = v8357;

    // 0x182277250: shr r15, 0x20
    r15 = t137;

    // 0x182277254: shr r15, cl
    r15 = t138;

    // 0x182277257: imul rdx, rax
    rdx = t139;

    // 0x18227725b: xor r15, rdi
    r15 = t140;

    // 0x18227725e: imul r15, rsi
    r15 = t141;

    // 0x182277262: xor r15, rdx
    r15 = t142;

    // 0x18227726f: xor rax, r15
    rax = t143;

    // 0x18227727c: add rcx, rax
    rcx = t144;

    // 0x182277285: mov r10, qword ptr [rbp - 0x28]
    r10 = v2856;

    // 0x182277295: mov edi, ecx
    rdi = t145;

    // 0x182277297: and edi, r14d
    rdi = t146;

    // 0x18227729a: lea eax, [rcx + r10]
    rax = t147;

    // 0x18227729e: and eax, r14d
    rax = t148;

    // 0x1822772a1: mov rsi, r10
    rsi = v8429;

    // 0x1822772aa: mov r9, rsi
    r9 = v8471;

    // 0x1822772ba: mov r8, rcx
    r8 = v8419;

    // 0x1822772bd: shr r8, 0x1e
    r8 = t149;

    // 0x1822772c1: mov esi, r8d
    rsi = t150;

    // 0x1822772c4: and esi, r14d
    rsi = t151;

    // 0x1822772cb: seta dl
    rdx = t152;

    // 0x1822772ce: lea edi, [rdx + r9]
    rdi = t153;

    // 0x1822772d2: add r8d, edi
    r8 = t154;

    // 0x1822772d5: mov r9d, r8d
    r9 = t154;

    // 0x1822772d8: shl r8, 0x1e
    r8 = t155;

    // 0x1822772dc: or rax, r8
    rax = t156;

    // 0x1822772df: and r9d, r14d
    r9 = t157;

    // 0x1822772e2: mov r8, r10
    r8 = v8429;

    // 0x1822772f0: shr rcx, 0x3c
    rcx = t158;

    // 0x1822772f4: add cl, r8b
    rcx = v8600;

    // 0x1822772fa: seta sil
    rsi = t159;

    // 0x182277304: sete dil
    rdi = t160;

    // 0x182277308: and dl, dil
    rdx = t161;

    // 0x18227730b: or dl, sil
    rdx = t162;

    // 0x18227730e: add dl, cl
    rdx = t163;

    // 0x182277310: movzx ecx, dl
    rcx = t164;

    // 0x182277313: shl rcx, 0x3c
    rcx = t165;

    // 0x182277321: and rax, rdx
    rax = t166;

    // 0x182277324: or rax, rcx
    rax = t167;

    // 0x182277331: imul rcx, rax
    rcx = t168;

    // 0x18227733f: imul rdx, rax
    rdx = t169;

    // 0x182277343: or r12, r13
    r12 = v8212;

    // 0x182277346: add rdx, r10
    rdx = t170;

    // 0x182277349: imul rdx, r12
    rdx = t171;

    // 0x18227734d: add rdx, rcx
    rdx = t172;

    // 0x182277357: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4085;

    // 0x18227735b: mov rax, qword ptr [rbp - 0x68]
    rax = v4831;

    // 0x182277374: mov rax, qword ptr [rbp - 0x108]
    rax = v4105;

    // 0x18227737b: lea r12, [rax + rbx]
    r12 = t173;

    // 0x18227737f: sub r12, r13
    r12 = v8761;

    // 0x182277386: add rcx, r13
    rcx = v8733;

    // 0x18227738d: mov eax, ebx
    rax = t174;

    // 0x18227738f: and eax, 0x1eb5f729
    rax = t175;

    // 0x182277394: add eax, eax
    rax = t176;

    // 0x18227739b: lea edi, [rbx + rcx]
    rdi = t177;

    // 0x18227739e: and edi, r14d
    rdi = t178;

    // 0x1822773a1: neg eax
    rax = t179;

    // 0x1822773a3: add eax, ebx
    rax = t180;

    // 0x1822773a5: add eax, 0x3eb5f729
    rax = t181;

    // 0x1822773aa: and eax, r14d
    rax = t182;

    // 0x1822773ad: mov r9, rbx
    r9 = v8180;

    // 0x1822773b0: shr r9, 0x1e
    r9 = t183;

    // 0x1822773b4: mov rsi, rbx
    rsi = v8180;

    // 0x1822773b7: mov r11, rbx
    r11 = v8180;

    // 0x1822773ba: shr rsi, 0x1d
    rsi = t184;

    // 0x1822773be: and esi, 0x2d5de87b
    rsi = t185;

    // 0x1822773c8: setb dl
    rdx = t186;

    // 0x1822773cf: seta cl
    rcx = t187;

    // 0x1822773d2: add r9d, edx
    r9 = t188;

    // 0x1822773da: lea r8d, [r9 + rdi]
    r8 = t189;

    // 0x1822773de: mov ebx, r8d
    rbx = t189;

    // 0x1822773e1: sub r8d, esi
    r8 = t190;

    // 0x1822773e4: sub r8d, ecx
    r8 = t191;

    // 0x1822773e7: mov r10d, r8d
    r10 = t191;

    // 0x1822773ea: shl r8, 0x1e
    r8 = t192;

    // 0x1822773ee: or rax, r8
    rax = t193;

    // 0x1822773f1: and ebx, r14d
    rbx = t194;

    // 0x1822773f4: and r10d, r14d
    r10 = t195;

    // 0x1822773f7: mov rdi, r11
    rdi = v8873;

    // 0x1822773fa: mov r8, r11
    r8 = v8873;

    // 0x1822773fd: shr r8, 0x3c
    r8 = t196;

    // 0x182277401: shr rdi, 0x3b
    rdi = t197;

    // 0x182277405: and dil, 0xd
    rdi = t198;

    // 0x182277412: setb r11b
    r11 = t199;

    // 0x18227741d: sete r9b
    r9 = t200;

    // 0x182277421: and dl, r9b
    rdx = t201;

    // 0x182277424: or dl, r11b
    rdx = t202;

    // 0x18227742a: seta bl
    rbx = t203;

    // 0x18227742d: add esi, ecx
    rsi = t204;

    // 0x18227742f: neg esi
    rsi = t205;

    // 0x182277437: sete sil
    rsi = t206;

    // 0x18227743b: and cl, sil
    rcx = t207;

    // 0x18227743e: or cl, bl
    rcx = t208;

    // 0x182277440: add cl, dil
    rcx = t209;

    // 0x182277443: add dl, r8b
    rdx = t210;

    // 0x182277446: sub dl, cl
    rdx = t211;

    // 0x182277452: and rax, rcx
    rax = t212;

    // 0x182277455: sub rax, qword ptr [rbp - 0x60]
    rax = t213;

    // 0x182277459: add dl, 6
    rdx = t214;

    // 0x18227745c: movzx ecx, dl
    rcx = t215;

    // 0x18227745f: shl rcx, 0x3c
    rcx = t216;

    // 0x182277463: add rax, rcx
    rax = t217;

    // 0x182277466: sub rax, r12
    rax = v9161;

    // 0x182277473: add rax, rcx
    rax = t218;

    // 0x182277480: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t219;

    // 0x182277488: add rcx, qword ptr [rbp - 0x108]
    rcx = t220;

    // 0x18227748f: sub rcx, r13
    rcx = v9193;

    // 0x182277492: add r13, qword ptr [rbp - 0x1d8]
    r13 = v4132;

    // 0x182277499: sub rcx, r12
    rcx = v9201;

    // 0x18227749c: add r13, r12
    r13 = v9209;

    // 0x18227749f: mov rdx, rax
    rdx = v9179;

    // 0x1822774a2: mov r12, qword ptr [rbp - 0x18]
    r12 = v6838;

    // 0x1822774aa: sub rcx, rdx
    rcx = v9217;

    // 0x1822774ad: sub rax, rdx
    rax = v9179;

    // 0x1822774b0: add r13, rdx
    r13 = v9225;

    // 0x1822774b8: sub rax, rcx
    rax = v9249;

    // 0x1822774bb: add r13, rcx
    r13 = v9257;

    // 0x1822774be: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7472;

    // 0x1822774c6: add r13, rax
    r13 = v9277;

    // 0x1822774c9: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3137;

    // 0x1822774d0: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5205;

    // 0x1822774d7: sub rax, rcx
    rax = t221;

    // 0x1822774da: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v7556;

    // 0x1822774e1: or rbx, rdx
    rbx = v9285;

    // 0x1822774e4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6769;

    // 0x1822774e8: or rbx, rdx
    rbx = v9320;

    // 0x1822774eb: mov rdi, qword ptr [rbp - 8]
    rdi = v7621;

    // 0x1822774ef: or rbx, rdi
    rbx = v9329;

    // 0x1822774f6: add rbx, rcx
    rbx = v9301;

    // 0x18227750b: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4872;

    // 0x182277516: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4822;

    // 0x18227751d: add rax, r11
    rax = v9362;

    // 0x18227752d: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v5279;

    // 0x182277537: add rsi, r9
    rsi = v9374;

    // 0x18227753e: sub rcx, rsi
    rcx = v9384;

    // 0x182277558: xor rax, r15
    rax = t222;

    // 0x182277565: add r8, rax
    r8 = t223;

    // 0x182277568: mov rdi, r10
    rdi = v9414;

    // 0x18227756f: mov rax, qword ptr [rbp - 0x28]
    rax = v2856;

    // 0x182277573: lea ecx, [r8 + rax]
    rcx = t224;

    // 0x182277577: and ecx, r14d
    rcx = t225;

    // 0x18227757a: mov rdx, r8
    rdx = v9433;

    // 0x18227757d: shr rdx, 0x1e
    rdx = t226;

    // 0x182277589: seta al
    rax = t227;

    // 0x18227758c: add edx, eax
    rdx = t228;

    // 0x18227758e: mov r15, qword ptr [rbp - 0xc8]
    r15 = v8471;

    // 0x182277595: add r15d, edx
    r15 = t229;

    // 0x182277598: and r14d, r15d
    r14 = t230;

    // 0x18227759b: shl r15, 0x1e
    r15 = t231;

    // 0x18227759f: or rcx, r15
    rcx = t232;

    // 0x1822775a2: shr r8, 0x3c
    r8 = t233;

    // 0x1822775a6: add r8b, byte ptr [rbp - 0xb8]
    r8 = v9528;

    // 0x1822775b1: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v2673;

    // 0x1822775b8: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7474;

    // 0x1822775c3: mov r15, qword ptr [rbp - 0x80]
    r15 = v7827;

    // 0x1822775cc: mov r15, qword ptr [rbp - 0x58]
    r15 = v7806;

    // 0x1822775d5: mov r15, qword ptr [rbp - 0x20]
    r15 = v8024;

    // 0x1822775de: mov r15, qword ptr [rbp - 0x50]
    r15 = v8005;

    // 0x1822775e7: mov r15, qword ptr [rbp - 0x78]
    r15 = v8152;

    // 0x1822775f0: mov r15, qword ptr [rbp - 0x88]
    r15 = v8247;

    // 0x1822775ff: mov r15, qword ptr [rbp - 0xd8]
    r15 = v8282;

    // 0x18227760e: mov r15, qword ptr [rbp - 0xb0]
    r15 = v8714;

    // 0x18227762d: seta bl
    rbx = t234;

    // 0x182277636: sete dl
    rdx = t235;

    // 0x182277639: and al, dl
    rax = t236;

    // 0x18227763b: or al, bl
    rax = t237;

    // 0x18227763d: add al, r8b
    rax = t238;

    // 0x18227764a: and rcx, rdx
    rcx = t239;

    // 0x18227764d: movzx eax, al
    rax = t240;

    // 0x182277650: shl rax, 0x3c
    rax = t241;

    // 0x182277654: or rcx, rax
    rcx = t242;

    // 0x182277661: imul rax, rcx
    rax = t243;

    // 0x182277665: add rax, r9
    rax = t244;

    // 0x182277668: mov rcx, r11
    rcx = v9358;

    // 0x18227766b: add rcx, qword ptr [rbp - 0x38]
    rcx = v4940;

    // 0x18227766f: sub rax, rsi
    rax = v9758;

    // 0x182277672: add rcx, rsi
    rcx = v9768;

    // 0x182277675: sub rax, rdi
    rax = v9776;

    // 0x182277678: sub r10, rdi
    r10 = v9414;

    // 0x18227767b: add rcx, rdi
    rcx = v9784;

    // 0x18227767e: mov r9, qword ptr [rbp - 0x30]
    r9 = v7174;

    // 0x182277686: sub r10, rax
    r10 = v9800;

    // 0x182277689: add rcx, rax
    rcx = v9808;

    // 0x18227768c: mov r11, qword ptr [rbp - 0x40]
    r11 = v7472;

    // 0x182277694: add rcx, r10
    rcx = v9830;

    // 0x1822776b0: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2792;

    // 0x1822776b7: mov rcx, rdi
    rcx = v9872;

    // 0x1822776ba: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3163;

    // 0x1822776db: add rcx, qword ptr [rbp - 0x168]
    rcx = t245;

    // 0x1822776e2: mov r8, qword ptr [rbp - 0x48]
    r8 = v6769;

    // 0x1822776ea: sub rcx, rdx
    rcx = v9912;

    // 0x1822776f7: add rsi, rcx
    rsi = t246;

    // 0x1822776fd: add rax, rdx
    rax = v9944;

    // 0x182277711: add rcx, rsi
    rcx = v9962;

    // 0x182277732: mov rdx, rdi
    rdx = v9872;

    // 0x182277745: add rcx, rax
    rcx = v10019;

    // 0x18227775a: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v5895;

    // 0x18227777d: add rcx, rdx
    rcx = v10060;

    // 0x182277785: sub rdx, rcx
    rdx = v10056;

    // 0x182277792: add rsi, rdx
    rsi = v10082;

    // 0x182277799: sub rdx, rsi
    rdx = v10074;

    // 0x1822777a6: add rdi, rdx
    rdi = v10104;

    // 0x1822777ae: sub rdx, rdi
    rdx = v10096;

    // 0x1822777bb: add r8, rdx
    r8 = v10126;

    // 0x1822777c2: sub rdx, r8
    rdx = v10118;

    // 0x1822777cf: add r9, rdx
    r9 = v10148;

    // 0x1822777d6: add rax, r10
    rax = v9876;

    // 0x1822777d9: add rax, rcx
    rax = v10162;

    // 0x1822777dc: add rax, rsi
    rax = v10170;

    // 0x1822777df: add rax, rdi
    rax = v10178;

    // 0x1822777e2: add rax, r8
    rax = v10186;

    // 0x1822777e5: add rax, r9
    rax = v10194;

    // 0x1822777ff: pop rbp
    rbp = v2057;

    // 0x18221f08e: mov rsp, r12
    rsp = v9551;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v9566;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v9579;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v9618;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v9631;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v9644;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v9291;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v9342;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v9844;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v10308;

    // 0x18005c632: mov rsi, rdx
    rsi = v10262;

    // 0x18005c639: mov rax, rsi
    rax = v10374;

    // 0x18005c640: mov rcx, rsi
    rcx = v10374;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v10429;

    // 0x18005c697: mov rax, r11
    rax = v10459;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x1045b1f74f3d0ebf;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t254;
    *(uint8_t*)0x7fff001fee6e = t255;
    *(uint8_t*)0x7fff001fee6d = t256;
    *(uint8_t*)0x7fff001fee6c = t257;
    *(uint8_t*)0x7fff001fee6b = t258;
    *(uint8_t*)0x7fff001fee6a = t259;
    *(uint8_t*)0x7fff001fee69 = t260;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t268;
    *(uint8_t*)0x7fff001fee7e = t269;
    *(uint8_t*)0x7fff001fee7d = t270;
    *(uint8_t*)0x7fff001fee7c = t271;
    *(uint8_t*)0x7fff001fee7b = t272;
    *(uint8_t*)0x7fff001fee7a = t273;
    *(uint8_t*)0x7fff001fee79 = t274;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t282;
    *(uint8_t*)0x7fff001feeae = t283;
    *(uint8_t*)0x7fff001feead = t284;
    *(uint8_t*)0x7fff001feeac = t285;
    *(uint8_t*)0x7fff001feeab = t286;
    *(uint8_t*)0x7fff001feeaa = t287;
    *(uint8_t*)0x7fff001feea9 = t288;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t289;
    *(uint8_t*)0x7fff001fef1e = t290;
    *(uint8_t*)0x7fff001fef1d = t291;
    *(uint8_t*)0x7fff001fef1c = t292;
    *(uint8_t*)0x7fff001fef1b = t293;
    *(uint8_t*)0x7fff001fef1a = t294;
    *(uint8_t*)0x7fff001fef19 = t295;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t296;
    *(uint8_t*)0x7fff001fef5e = t297;
    *(uint8_t*)0x7fff001fef5d = t298;
    *(uint8_t*)0x7fff001fef5c = t299;
    *(uint8_t*)0x7fff001fef5b = t300;
    *(uint8_t*)0x7fff001fef5a = t301;
    *(uint8_t*)0x7fff001fef59 = t302;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t303;
    *(uint8_t*)0x7fff001fef76 = t304;
    *(uint8_t*)0x7fff001fef75 = t305;
    *(uint8_t*)0x7fff001fef74 = t306;
    *(uint8_t*)0x7fff001fef73 = t307;
    *(uint8_t*)0x7fff001fef72 = t308;
    *(uint8_t*)0x7fff001fef71 = t309;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t310;
    *(uint8_t*)0x7fff001fefa6 = t311;
    *(uint8_t*)0x7fff001fefa5 = t312;
    *(uint8_t*)0x7fff001fefa4 = t313;
    *(uint8_t*)0x7fff001fefa3 = t314;
    *(uint8_t*)0x7fff001fefa2 = t315;
    *(uint8_t*)0x7fff001fefa1 = t316;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t317;
    *(uint8_t*)0x7fff001fefae = t318;
    *(uint8_t*)0x7fff001fefad = t319;
    *(uint8_t*)0x7fff001fefac = t320;
    *(uint8_t*)0x7fff001fefab = t321;
    *(uint8_t*)0x7fff001fefaa = t322;
    *(uint8_t*)0x7fff001fefa9 = t323;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182221de7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18005b7a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18005b7b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18227600c: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18227601b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xb5;
    *(uint8_t*)0x7fff001fed26 = 0x42;
    *(uint8_t*)0x7fff001fed25 = 0x53;
    *(uint8_t*)0x7fff001fed24 = 0x17;
    *(uint8_t*)0x7fff001fed23 = 0xa3;
    *(uint8_t*)0x7fff001fed22 = 0x87;
    *(uint8_t*)0x7fff001fed21 = 0x8b;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x182276039: cmp r8, rax
    *(bytes<0>*)<sym> = 0x852a1f43103fbecf;

    // 0x18227604d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd33dd1523d22396b;

    // 0x182276061: cmp r8, rax
    *(bytes<0>*)<sym> = 0x852a1f43103fbed0;

    // 0x18227607c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd33dd1523d22396c;

    // 0x182276082: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2875;

    // 0x182276093: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2890;

    // 0x1822760a4: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v2856;

    // 0x1822760ab: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2929;

    // 0x1822760d2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t324;
    *(uint8_t*)0x7fff001fedde = t325;
    *(uint8_t*)0x7fff001feddd = t326;
    *(uint8_t*)0x7fff001feddc = t327;
    *(uint8_t*)0x7fff001feddb = t328;
    *(uint8_t*)0x7fff001fedda = t329;
    *(uint8_t*)0x7fff001fedd9 = t330;
    *(uint64_t*)0x7fff001fedd8 = v2992;

    // 0x1822760db: mov qword ptr [rbp - 0x1c0], r14
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v3005;

    // 0x1822760ec: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t331;
    *(uint8_t*)0x7fff001fedc6 = t332;
    *(uint8_t*)0x7fff001fedc5 = t333;
    *(uint8_t*)0x7fff001fedc4 = t334;
    *(uint8_t*)0x7fff001fedc3 = t335;
    *(uint8_t*)0x7fff001fedc2 = t336;
    *(uint8_t*)0x7fff001fedc1 = t337;
    *(uint64_t*)0x7fff001fedc0 = v3020;

    // 0x1822760f5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t338;
    *(uint8_t*)0x7fff001fee16 = t339;
    *(uint8_t*)0x7fff001fee15 = t340;
    *(uint8_t*)0x7fff001fee14 = t341;
    *(uint8_t*)0x7fff001fee13 = t342;
    *(uint8_t*)0x7fff001fee12 = t343;
    *(uint8_t*)0x7fff001fee11 = t344;
    *(uint64_t*)0x7fff001fee10 = v3033;

    // 0x1822760fe: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3046;

    // 0x18227610a: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3059;

    // 0x182276116: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t345;
    *(uint8_t*)0x7fff001fed66 = t346;
    *(uint8_t*)0x7fff001fed65 = t347;
    *(uint8_t*)0x7fff001fed64 = t348;
    *(uint8_t*)0x7fff001fed63 = t349;
    *(uint8_t*)0x7fff001fed62 = t350;
    *(uint8_t*)0x7fff001fed61 = t351;
    *(uint64_t*)0x7fff001fed60 = v3072;

    // 0x182276125: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t352;
    *(uint8_t*)0x7fff001fedae = t353;
    *(uint8_t*)0x7fff001fedad = t354;
    *(uint8_t*)0x7fff001fedac = t355;
    *(uint8_t*)0x7fff001fedab = t356;
    *(uint8_t*)0x7fff001fedaa = t357;
    *(uint8_t*)0x7fff001feda9 = t358;
    *(uint64_t*)0x7fff001feda8 = v3085;

    // 0x182276134: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t359;
    *(uint8_t*)0x7fff001fed6e = t360;
    *(uint8_t*)0x7fff001fed6d = t361;
    *(uint8_t*)0x7fff001fed6c = t362;
    *(uint8_t*)0x7fff001fed6b = t363;
    *(uint8_t*)0x7fff001fed6a = t364;
    *(uint8_t*)0x7fff001fed69 = t365;
    *(uint64_t*)0x7fff001fed68 = v3098;

    // 0x182276143: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t366;
    *(uint8_t*)0x7fff001fee1e = t367;
    *(uint8_t*)0x7fff001fee1d = t368;
    *(uint8_t*)0x7fff001fee1c = t369;
    *(uint8_t*)0x7fff001fee1b = t370;
    *(uint8_t*)0x7fff001fee1a = t371;
    *(uint8_t*)0x7fff001fee19 = t372;
    *(uint64_t*)0x7fff001fee18 = v3111;

    // 0x18227614f: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t373;
    *(uint8_t*)0x7fff001fed56 = t374;
    *(uint8_t*)0x7fff001fed55 = t375;
    *(uint8_t*)0x7fff001fed54 = t376;
    *(uint8_t*)0x7fff001fed53 = t377;
    *(uint8_t*)0x7fff001fed52 = t378;
    *(uint8_t*)0x7fff001fed51 = t379;
    *(uint64_t*)0x7fff001fed50 = v3124;

    // 0x18227615e: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t380;
    *(uint8_t*)0x7fff001fec4e = t381;
    *(uint8_t*)0x7fff001fec4d = t382;
    *(uint8_t*)0x7fff001fec4c = t383;
    *(uint8_t*)0x7fff001fec4b = t384;
    *(uint8_t*)0x7fff001fec4a = t385;
    *(uint8_t*)0x7fff001fec49 = t386;
    *(uint64_t*)0x7fff001fec48 = v3137;

    // 0x18227616d: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3150;

    // 0x18227617c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xbd;
    *(uint64_t*)0x7fff001fed48 = v3163;

    // 0x1822761ae: mov qword ptr [r9 + r15], rbx
    *(uint8_t*)0x7fff001fed17 = t387;
    *(uint8_t*)0x7fff001fed16 = t388;
    *(uint8_t*)0x7fff001fed15 = t389;
    *(uint8_t*)0x7fff001fed14 = t390;
    *(uint8_t*)0x7fff001fed13 = t391;
    *(uint8_t*)0x7fff001fed12 = t392;
    *(uint8_t*)0x7fff001fed11 = t393;
    *(uint64_t*)0x7fff001fed10 = v3018;

    // 0x1822761d6: mov qword ptr [r8 + r15], r10
    *(uint8_t*)0x7fff001fed17 = t394;
    *(uint8_t*)0x7fff001fed16 = t395;
    *(uint8_t*)0x7fff001fed15 = t396;
    *(uint8_t*)0x7fff001fed14 = t397;
    *(uint8_t*)0x7fff001fed13 = t398;
    *(uint8_t*)0x7fff001fed12 = t399;
    *(uint8_t*)0x7fff001fed11 = t400;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x1822761fe: mov qword ptr [rdi + r15], rcx
    *(uint8_t*)0x7fff001fed17 = t338;
    *(uint8_t*)0x7fff001fed16 = t339;
    *(uint8_t*)0x7fff001fed15 = t340;
    *(uint8_t*)0x7fff001fed14 = t341;
    *(uint8_t*)0x7fff001fed13 = t342;
    *(uint8_t*)0x7fff001fed12 = t343;
    *(uint8_t*)0x7fff001fed11 = t344;
    *(uint64_t*)0x7fff001fed10 = v3033;

    // 0x182276223: mov qword ptr [rdi + r15], r14
    *(uint64_t*)0x7fff001fed10 = v3005;

    // 0x182276263: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18227626b: mov qword ptr [rsi + r15], rax
    *(uint8_t*)0x7fff001fed17 = t359;
    *(uint8_t*)0x7fff001fed16 = t360;
    *(uint8_t*)0x7fff001fed15 = t361;
    *(uint8_t*)0x7fff001fed14 = t362;
    *(uint8_t*)0x7fff001fed13 = t363;
    *(uint8_t*)0x7fff001fed12 = t364;
    *(uint8_t*)0x7fff001fed11 = t365;
    *(uint64_t*)0x7fff001fed10 = v3098;

    // 0x182276287: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3468;

    // 0x1822762b2: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3520;

    // 0x1822762fe: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3602;

    // 0x18227632f: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xee;
    *(uint64_t*)0x7fff001fec50 = v2673;

    // 0x182276343: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v3689;

    // 0x18227637f: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3753;

    // 0x1822763c0: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x46;
    *(uint8_t*)0x7fff001feda6 = 0xde;
    *(uint8_t*)0x7fff001feda5 = 0x9e;
    *(uint8_t*)0x7fff001feda4 = 0xc4;
    *(uint8_t*)0x7fff001feda3 = 0xea;
    *(uint8_t*)0x7fff001feda2 = 0x36;
    *(uint8_t*)0x7fff001feda1 = 0x8c;
    *(uint64_t*)0x7fff001feda0 = v3781;

    // 0x182276405: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3404;

    // 0x18227645c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4030;

    // 0x18227646f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4057;

    // 0x182276473: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2854;

    // 0x182276484: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4085;

    // 0x182276495: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x7a;
    *(uint8_t*)0x7fff001fed2a = 0x2c;
    *(uint8_t*)0x7fff001fed29 = 0xb0;
    *(uint64_t*)0x7fff001fed28 = v4105;

    // 0x1822764b1: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x85;
    *(uint8_t*)0x7fff001fec5a = 0xd3;
    *(uint8_t*)0x7fff001fec59 = 0x4f;
    *(uint64_t*)0x7fff001fec58 = v4132;

    // 0x1822764d8: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4185;

    // 0x1822764e2: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x182276515: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4256;

    // 0x182276523: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4011;

    // 0x182276536: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4313;

    // 0x182276540: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4331;

    // 0x182276578: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v4386;

    // 0x182276587: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7 = 0x2f;
    *(uint8_t*)0x6 = 0x84;
    *(uint8_t*)0x5 = 0x89;
    *(uint8_t*)0x4 = 0xcd;
    *(uint8_t*)0x3 = 0x83;
    *(uint8_t*)0x2 = 0x59;
    *(uint8_t*)0x1 = 0xee;
    *(uint64_t*)0x0 = v4403;

    // 0x1822765a5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4443;

    // 0x1822765b4: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x1822765ca: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4474;

    // 0x1822765f0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4545;

    // 0x18227660c: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xe8;
    *(uint8_t*)0x7fff001fecb6 = 0x1f;
    *(uint8_t*)0x7fff001fecb5 = 0x19;
    *(uint8_t*)0x7fff001fecb4 = 0x1e;
    *(uint8_t*)0x7fff001fecb3 = 0x89;
    *(uint8_t*)0x7fff001fecb2 = 0x5d;
    *(uint8_t*)0x7fff001fecb1 = 0xdf;
    *(uint64_t*)0x7fff001fecb0 = v4566;

    // 0x182276622: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xba;
    *(uint8_t*)0x7fff001feca6 = 0xb9;
    *(uint8_t*)0x7fff001feca5 = 0x16;
    *(uint8_t*)0x7fff001feca4 = 0xb1;
    *(uint8_t*)0x7fff001feca3 = 0x8e;
    *(uint8_t*)0x7fff001feca2 = 0xc6;
    *(uint8_t*)0x7fff001feca1 = 0xb2;
    *(uint64_t*)0x7fff001feca0 = v4593;

    // 0x18227662d: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4612;

    // 0x18227663e: mov qword ptr [rax + rbx], r12
    *(uint8_t*)0x1821d37a7 = 0x0;
    *(uint8_t*)0x1821d37a6 = 0x0;
    *(uint8_t*)0x1821d37a5 = 0x0;
    *(uint8_t*)0x1821d37a4 = 0x0;
    *(uint8_t*)0x1821d37a3 = 0x85;
    *(uint8_t*)0x1821d37a2 = 0xd3;
    *(uint8_t*)0x1821d37a1 = 0x4f;
    *(uint64_t*)0x1821d37a0 = v4151;

    // 0x182276650: movdqu xmmword ptr [rsi + r9], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0xbab916b18ec6b268;

    // 0x1822766f9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x36;
    *(uint8_t*)0x7fff001fedcd = 0xb3;
    *(uint8_t*)0x7fff001fedcc = 0x36;
    *(uint8_t*)0x7fff001fedcb = 0xed;
    *(uint8_t*)0x7fff001fedca = 0x6b;
    *(uint8_t*)0x7fff001fedc9 = 0xdd;
    *(uint64_t*)0x7fff001fedc8 = v4831;

    // 0x182276703: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0xa6;
    *(uint8_t*)0x7fff001fec66 = 0x39;
    *(uint8_t*)0x7fff001fec65 = 0x92;
    *(uint8_t*)0x7fff001fec64 = 0x14;
    *(uint8_t*)0x7fff001fec63 = 0x8e;
    *(uint8_t*)0x7fff001fec62 = 0x9b;
    *(uint8_t*)0x7fff001fec61 = 0xff;
    *(uint64_t*)0x7fff001fec60 = v4822;

    // 0x182276717: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x3a;
    *(uint8_t*)0x7fff001fed76 = 0xe7;
    *(uint8_t*)0x7fff001fed75 = 0xa;
    *(uint8_t*)0x7fff001fed74 = 0xf1;
    *(uint8_t*)0x7fff001fed73 = 0x83;
    *(uint8_t*)0x7fff001fed72 = 0x3b;
    *(uint8_t*)0x7fff001fed71 = 0xfa;
    *(uint64_t*)0x7fff001fed70 = v4872;

    // 0x182276759: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xcb;
    *(uint8_t*)0x7fff001fedfa = 0x8e;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v4940;

    // 0x18227676d: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x1821d37af = 0x0;
    *(uint8_t*)0x1821d37ae = 0x0;
    *(uint8_t*)0x1821d37ad = 0x0;
    *(uint8_t*)0x1821d37ac = 0x0;
    *(uint8_t*)0x1821d37ab = 0xcb;
    *(uint8_t*)0x1821d37aa = 0x8e;
    *(uint8_t*)0x1821d37a9 = 0xb3;
    *(uint64_t*)0x1821d37a8 = v4967;

    // 0x1822767bc: cmp eax, 8
    *(bytes<0>*)<sym> = 0xec6b268;

    // 0x1822767d2: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0xb916b18;

    // 0x18227683c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5242;

    // 0x18227685c: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x98;
    *(uint8_t*)0x7fff001fec6e = 0xe0;
    *(uint8_t*)0x7fff001fec6d = 0x21;
    *(uint8_t*)0x7fff001fec6c = 0xc6;
    *(uint8_t*)0x7fff001fec6b = 0xd7;
    *(uint8_t*)0x7fff001fec6a = 0x98;
    *(uint8_t*)0x7fff001fec69 = 0x3f;
    *(uint64_t*)0x7fff001fec68 = v5279;

    // 0x1822768cb: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t408;
    *(uint8_t*)0x7fff001fed9e = t409;
    *(uint8_t*)0x7fff001fed9d = t410;
    *(uint8_t*)0x7fff001fed9c = t411;
    *(uint8_t*)0x7fff001fed9b = t412;
    *(uint8_t*)0x7fff001fed9a = t413;
    *(uint8_t*)0x7fff001fed99 = t414;
    *(uint64_t*)0x7fff001fed98 = v5420;

    // 0x182276983: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x2f;
    *(uint8_t*)0x7fff001fec8e = 0x84;
    *(uint8_t*)0x7fff001fec8d = 0x89;
    *(uint8_t*)0x7fff001fec8c = 0xcd;
    *(uint8_t*)0x7fff001fec8b = 0x83;
    *(uint8_t*)0x7fff001fec8a = 0x59;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v5205;

    // 0x1822769bd: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5703;

    // 0x1822769d5: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x3a;
    *(uint8_t*)0x7fff001fecd6 = 0xe7;
    *(uint8_t*)0x7fff001fecd5 = 0xa;
    *(uint8_t*)0x7fff001fecd4 = 0xf2;
    *(uint8_t*)0x7fff001fecd3 = 0x4e;
    *(uint8_t*)0x7fff001fecd2 = 0xca;
    *(uint8_t*)0x7fff001fecd1 = 0xae;
    *(uint64_t*)0x7fff001fecd0 = v5724;

    // 0x1822769df: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x3a;
    *(uint8_t*)0x7fff001fece6 = 0xe7;
    *(uint8_t*)0x7fff001fece5 = 0xa;
    *(uint8_t*)0x7fff001fece4 = 0xf2;
    *(uint8_t*)0x7fff001fece3 = 0x4e;
    *(uint8_t*)0x7fff001fece2 = 0xca;
    *(uint8_t*)0x7fff001fece1 = 0xae;
    *(uint64_t*)0x7fff001fece0 = v5743;

    // 0x182276a29: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7b9a3bdde1fd02b7;

    // 0x182276a58: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5895;

    // 0x182276a6d: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x92;
    *(uint8_t*)0x7fff001fec86 = 0x96;
    *(uint8_t*)0x7fff001fec85 = 0xde;
    *(uint8_t*)0x7fff001fec84 = 0x10;
    *(uint8_t*)0x7fff001fec83 = 0xab;
    *(uint8_t*)0x7fff001fec82 = 0x7e;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v5924;

    // 0x182276a80: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5952;

    // 0x182276b18: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6131;

    // 0x182276b30: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x48906518e7ade956;

    // 0x182276b75: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xcbcdb2a7b4b08eee;

    // 0x182276b7d: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x182276bca: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x201d1497ac2c257;

    // 0x182276bd3: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x182276c08: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x55;
    *(uint8_t*)0x7fff001fecae = 0x26;
    *(uint8_t*)0x7fff001fecad = 0xc1;
    *(uint8_t*)0x7fff001fecac = 0x95;
    *(uint8_t*)0x7fff001fecab = 0x7e;
    *(uint8_t*)0x7fff001fecaa = 0xa8;
    *(uint8_t*)0x7fff001feca9 = 0x85;
    *(uint64_t*)0x7fff001feca8 = v6422;

    // 0x182276c9a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t415;
    *(uint8_t*)0x7fff001fecee = t416;
    *(uint8_t*)0x7fff001feced = t417;
    *(uint8_t*)0x7fff001fecec = t418;
    *(uint8_t*)0x7fff001feceb = t419;
    *(uint8_t*)0x7fff001fecea = t420;
    *(uint8_t*)0x7fff001fece9 = t421;
    *(uint64_t*)0x7fff001fece8 = v6585;

    // 0x182276ce3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t422;
    *(uint8_t*)0x7fff001fecf6 = t423;
    *(uint8_t*)0x7fff001fecf5 = t424;
    *(uint8_t*)0x7fff001fecf4 = t425;
    *(uint8_t*)0x7fff001fecf3 = t426;
    *(uint8_t*)0x7fff001fecf2 = t427;
    *(uint8_t*)0x7fff001fecf1 = t428;
    *(uint64_t*)0x7fff001fecf0 = v6667;

    // 0x182276d29: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t429;
    *(uint8_t*)0x7fff001fecfe = t430;
    *(uint8_t*)0x7fff001fecfd = t431;
    *(uint8_t*)0x7fff001fecfc = t432;
    *(uint8_t*)0x7fff001fecfb = t433;
    *(uint8_t*)0x7fff001fecfa = t434;
    *(uint8_t*)0x7fff001fecf9 = t435;
    *(uint64_t*)0x7fff001fecf8 = v6747;

    // 0x182276d37: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6769;

    // 0x182276d4c: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6442;

    // 0x182276d5a: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6787;

    // 0x182276d71: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6838;

    // 0x182276db8: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t436;
    *(uint8_t*)0x7fff001fecce = t437;
    *(uint8_t*)0x7fff001feccd = t438;
    *(uint8_t*)0x7fff001feccc = t439;
    *(uint8_t*)0x7fff001feccb = t440;
    *(uint8_t*)0x7fff001fecca = t441;
    *(uint8_t*)0x7fff001fecc9 = t442;
    *(uint64_t*)0x7fff001fecc8 = v6931;

    // 0x182276e89: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7174;

    // 0x182276edd: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001fed17 = 0x3a;
    *(uint8_t*)0x7fff001fed16 = 0xe7;
    *(uint8_t*)0x7fff001fed15 = 0xa;
    *(uint8_t*)0x7fff001fed14 = 0xf2;
    *(uint8_t*)0x7fff001fed13 = 0x4e;
    *(uint8_t*)0x7fff001fed12 = 0xca;
    *(uint8_t*)0x7fff001fed11 = 0xae;
    *(uint64_t*)0x7fff001fed10 = v7253;

    // 0x182276efa: cmp rbx, rax
    *(bytes<0>*)<sym> = t443;

    // 0x182276f12: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7312;

    // 0x182276f94: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x1c;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0xe8;
    *(uint8_t*)0x7fff001fed94 = 0xfe;
    *(uint8_t*)0x7fff001fed93 = 0x6;
    *(uint8_t*)0x7fff001fed92 = 0xe;
    *(uint8_t*)0x7fff001fed91 = 0x48;
    *(uint64_t*)0x7fff001fed90 = v7474;

    // 0x182276fd7: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7556;

    // 0x182277018: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7621;

    // 0x1822770a1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v7806;

    // 0x1822770af: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t444;
    *(uint8_t*)0x7fff001fedb6 = t445;
    *(uint8_t*)0x7fff001fedb5 = t446;
    *(uint8_t*)0x7fff001fedb4 = t447;
    *(uint8_t*)0x7fff001fedb3 = t448;
    *(uint8_t*)0x7fff001fedb2 = t449;
    *(uint8_t*)0x7fff001fedb1 = t450;
    *(uint64_t*)0x7fff001fedb0 = v7827;

    // 0x182277141: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8005;

    // 0x18227714c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8024;

    // 0x18227719b: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8152;

    // 0x1822771d1: movzx r12d, al
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x1822771e0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7472;

    // 0x1822771eb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t453;
    *(uint8_t*)0x7fff001fedae = t454;
    *(uint8_t*)0x7fff001fedad = t455;
    *(uint8_t*)0x7fff001fedac = t456;
    *(uint8_t*)0x7fff001fedab = t457;
    *(uint8_t*)0x7fff001fedaa = t458;
    *(uint8_t*)0x7fff001feda9 = t459;
    *(uint64_t*)0x7fff001feda8 = v8247;

    // 0x182277206: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t460;
    *(uint8_t*)0x7fff001fed5e = t461;
    *(uint8_t*)0x7fff001fed5d = t462;
    *(uint8_t*)0x7fff001fed5c = t463;
    *(uint8_t*)0x7fff001fed5b = t464;
    *(uint8_t*)0x7fff001fed5a = t465;
    *(uint8_t*)0x7fff001fed59 = t466;
    *(uint64_t*)0x7fff001fed58 = v8282;

    // 0x18227728f: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint32_t*)0x7fff001fed60 = 0x1ff000;

    // 0x182277295: mov edi, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x182277297: and edi, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x18227729a: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t469;

    // 0x18227729e: and eax, r14d
    *(bytes<0>*)<sym> = t470;

    // 0x1822772ad: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v8471;

    // 0x1822772b7: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint32_t*)0x7fff001fedc0 = 0x1fffc;

    // 0x1822772c1: mov esi, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x1822772c4: and esi, r14d
    *(bytes<0>*)<sym> = t472;

    // 0x1822772c9: cmp edi, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1822772ce: lea edi, [rdx + r9]
    *(bytes<0>*)<sym> = t474;

    // 0x1822772d2: add r8d, edi
    *(bytes<0>*)<sym> = t475;

    // 0x1822772df: and r9d, r14d
    *(bytes<0>*)<sym> = t476;

    // 0x1822772e9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8582;

    // 0x1822772f7: cmp esi, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x1822772fe: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t478;

    // 0x182277310: movzx ecx, dl
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x182277350: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t481;
    *(uint8_t*)0x7fff001fed86 = t482;
    *(uint8_t*)0x7fff001fed85 = t483;
    *(uint8_t*)0x7fff001fed84 = t484;
    *(uint8_t*)0x7fff001fed83 = t485;
    *(uint8_t*)0x7fff001fed82 = t486;
    *(uint8_t*)0x7fff001fed81 = t487;
    *(uint64_t*)0x7fff001fed80 = v8714;

    // 0x182277389: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xf5;
    *(uint8_t*)0x7fff001fedd6 = 0x2;
    *(uint8_t*)0x7fff001fedd5 = 0x3c;
    *(uint8_t*)0x7fff001fedd4 = 0xaf;
    *(uint8_t*)0x7fff001fedd3 = 0x6d;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0x80;
    *(uint64_t*)0x7fff001fedd0 = v8775;

    // 0x18227738d: mov eax, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x18227738f: and eax, 0x1eb5f729
    *(bytes<0>*)<sym> = t489;

    // 0x182277394: add eax, eax
    *(bytes<0>*)<sym> = t490;

    // 0x18227739b: lea edi, [rbx + rcx]
    *(bytes<0>*)<sym> = t491;

    // 0x18227739e: and edi, r14d
    *(bytes<0>*)<sym> = t492;

    // 0x1822773a1: neg eax
    *(bytes<0>*)<sym> = t493;

    // 0x1822773a3: add eax, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x1822773a5: add eax, 0x3eb5f729
    *(bytes<0>*)<sym> = t495;

    // 0x1822773aa: and eax, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x1822773be: and esi, 0x2d5de87b
    *(bytes<0>*)<sym> = t497;

    // 0x1822773c6: cmp edi, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1822773cd: cmp eax, edi
    *(bytes<0>*)<sym> = t499;

    // 0x1822773d2: add r9d, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1822773da: lea r8d, [r9 + rdi]
    *(bytes<0>*)<sym> = t501;

    // 0x1822773e1: sub r8d, esi
    *(bytes<0>*)<sym> = t502;

    // 0x1822773e4: sub r8d, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x1822773f1: and ebx, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x1822773f4: and r10d, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x18227740f: cmp ebx, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x182277416: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t507;

    // 0x182277427: cmp r10d, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x18227742d: add esi, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x18227742f: neg esi
    *(bytes<0>*)<sym> = t510;

    // 0x182277431: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t511;

    // 0x18227745c: movzx ecx, dl
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x182277573: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t514;

    // 0x182277577: and ecx, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x182277583: cmp dword ptr [rbp - 0xd0], ecx
    *(bytes<0>*)<sym> = t516;

    // 0x18227758c: add edx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x182277595: add r15d, edx
    *(bytes<0>*)<sym> = t518;

    // 0x182277598: and r14d, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x1822775ad: cmp dword ptr [rbp - 0x70], r14d
    *(bytes<0>*)<sym> = t520;

    // 0x1822775bf: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x1c;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xe8;
    *(uint8_t*)0x7fff001fee44 = 0xfe;
    *(uint8_t*)0x7fff001fee43 = 0x6;
    *(uint8_t*)0x7fff001fee42 = 0xe;
    *(uint8_t*)0x7fff001fee41 = 0x48;
    *(uint64_t*)0x7fff001fee40 = v9553;

    // 0x1822775c7: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v9566;

    // 0x1822775d0: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v9579;

    // 0x1822775d9: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v9592;

    // 0x1822775e2: mov qword ptr [r12 + 0x40], r15
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v9605;

    // 0x1822775eb: mov qword ptr [r12 + 0x68], r15
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9618;

    // 0x1822775f7: mov qword ptr [r12 + 0xd8], r15
    *(uint8_t*)0x7fff001fef1f = t528;
    *(uint8_t*)0x7fff001fef1e = t529;
    *(uint8_t*)0x7fff001fef1d = t530;
    *(uint8_t*)0x7fff001fef1c = t531;
    *(uint8_t*)0x7fff001fef1b = t532;
    *(uint8_t*)0x7fff001fef1a = t533;
    *(uint8_t*)0x7fff001fef19 = t534;
    *(uint64_t*)0x7fff001fef18 = v9631;

    // 0x182277606: mov qword ptr [r12 + 0x118], r15
    *(uint8_t*)0x7fff001fef5f = t535;
    *(uint8_t*)0x7fff001fef5e = t536;
    *(uint8_t*)0x7fff001fef5d = t537;
    *(uint8_t*)0x7fff001fef5c = t538;
    *(uint8_t*)0x7fff001fef5b = t539;
    *(uint8_t*)0x7fff001fef5a = t540;
    *(uint8_t*)0x7fff001fef59 = t541;
    *(uint64_t*)0x7fff001fef58 = v9644;

    // 0x182277615: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef8f = t542;
    *(uint8_t*)0x7fff001fef8e = t543;
    *(uint8_t*)0x7fff001fef8d = t544;
    *(uint8_t*)0x7fff001fef8c = t545;
    *(uint8_t*)0x7fff001fef8b = t546;
    *(uint8_t*)0x7fff001fef8a = t547;
    *(uint8_t*)0x7fff001fef89 = t548;
    *(uint64_t*)0x7fff001fef88 = v9657;

    // 0x18227761d: mov qword ptr [r12 + 0x160], r13
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x85;
    *(uint8_t*)0x7fff001fefa2 = 0xd3;
    *(uint8_t*)0x7fff001fefa1 = 0x4f;
    *(uint64_t*)0x7fff001fefa0 = v9291;

    // 0x182277625: mov qword ptr [r12 + 0x168], rbx
    *(uint8_t*)0x7fff001fefaf = 0x2f;
    *(uint8_t*)0x7fff001fefae = 0x84;
    *(uint8_t*)0x7fff001fefad = 0x89;
    *(uint8_t*)0x7fff001fefac = 0xcd;
    *(uint8_t*)0x7fff001fefab = 0x83;
    *(uint8_t*)0x7fff001fefaa = 0x59;
    *(uint8_t*)0x7fff001fefa9 = 0xee;
    *(uint64_t*)0x7fff001fefa8 = v9342;

    // 0x182277630: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t549;

    // 0x18227764d: movzx eax, al
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x182277697: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xcb;
    *(uint8_t*)0x7fff001fefca = 0x8e;
    *(uint8_t*)0x7fff001fefc9 = 0xb3;
    *(uint64_t*)0x7fff001fefc8 = v9844;

    // 0x182277714: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xba;
    *(uint8_t*)0x7fff001fefde = 0xc8;
    *(uint8_t*)0x7fff001fefdd = 0xe8;
    *(uint8_t*)0x7fff001fefdc = 0xb3;
    *(uint8_t*)0x7fff001fefdb = 0xaf;
    *(uint8_t*)0x7fff001fefda = 0xd3;
    *(uint8_t*)0x7fff001fefd9 = 0xd0;
    *(uint64_t*)0x7fff001fefd8 = v9974;

    // 0x182277748: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10027;

    // 0x18221f091: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x18221f096;

    // 0x18221f09e: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x18221f0a3;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t552;
    *(uint8_t*)0x7fff001feff6 = t553;
    *(uint8_t*)0x7fff001feff5 = t554;
    *(uint8_t*)0x7fff001feff4 = t555;
    *(uint8_t*)0x7fff001feff3 = t556;
    *(uint8_t*)0x7fff001feff2 = t557;
    *(uint8_t*)0x7fff001feff1 = t558;
    *(uint64_t*)0x7fff001feff0 = v10298;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t559;
    *(uint8_t*)0x7fff001fefee = t560;
    *(uint8_t*)0x7fff001fefed = t561;
    *(uint8_t*)0x7fff001fefec = t562;
    *(uint8_t*)0x7fff001fefeb = t563;
    *(uint8_t*)0x7fff001fefea = t564;
    *(uint8_t*)0x7fff001fefe9 = t565;
    *(uint64_t*)0x7fff001fefe8 = v10288;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t566;
    *(uint8_t*)0x7fff001fefe6 = t567;
    *(uint8_t*)0x7fff001fefe5 = t568;
    *(uint8_t*)0x7fff001fefe4 = t569;
    *(uint8_t*)0x7fff001fefe3 = t570;
    *(uint8_t*)0x7fff001fefe2 = t571;
    *(uint8_t*)0x7fff001fefe1 = t572;
    *(uint64_t*)0x7fff001fefe0 = v10254;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v10310;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0xb00800c81594624;
```
