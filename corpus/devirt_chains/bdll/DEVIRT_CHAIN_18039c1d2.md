# Devirtualized pseudocode — chain bdll_18039c1d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039c1d2` |
| seed | `0x6a2bc99cc9c9e646` |
| insns_emulated | `3723` |
| expected_insns | `1697` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed39483f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1625 |
| raw mem_writes | 5534 |
| stmts after lifting | 3441 |
| constant-only writes before fold | 1920 |
| constant-only writes after fold  | 1920 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1210 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x8a4e753cbffe7114
   r13 = 0x90ee114c7adda13d
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed39483f6
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2814)
    t3 = (v2822 >> 0x1f)
    t4 = concat(0x0, ((v2853 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2861)
    t6 = (v2870 << 0x1f)
    t7 = (v2815 | v2872)
    t8 = (v2886 >> 0x3e)
    t9 = concat(extract<63:8>(v2862), ((v2900 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2853 == 1) ? 0x1 : 0x0) & ((v2900 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2853 == 1) ? 0x1 : 0x0) & ((v2900 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2888)))
   t12 = zext<?>(v2920)
   t13 = (v2921 << 0x3e)
   t14 = (v2879 & v2930)
   t15 = (v2932 | v2923)
   t16 = (v3055 ^ v3053)
   t17 = (v3057 * v3053)
   t18 = (v3068 >> 0x4)
   t19 = (v3079 >> 0x20)
   t20 = zext<?>(v3088)
   t21 = (v3081 >> (zext<64>(extract<7:0>(v3072)) & 0x3f))
   t22 = (v3102 ^ v3100)
   t23 = (v3104 * v3100)
   t24 = (v3115 >> 0x4)
   t25 = (v3098 ^ v3064)
   t26 = (v3133 >> 0x20)
   t27 = zext<?>(v3142)
   t28 = (v3135 >> (zext<64>(extract<7:0>(v3119)) & 0x3f))
   t29 = (v3126 * v3053)
   t30 = (v3145 ^ v3111)
   t31 = (v3158 * v3100)
   t32 = (v3171 ^ v3169)
   t33 = (v3186 * v3169)
   t34 = (v3197 >> 0x4)
   t35 = (v3165 ^ v3156)
   t36 = (v3219 >> 0x20)
   t37 = zext<?>(v3228)
   t38 = (v3221 >> (zext<64>(extract<7:0>(v3205)) & 0x3f))
   t39 = (v3238 ^ v3212)
   t40 = (v3231 ^ v3193)
   t41 = (v3247 * v3169)
   t42 = (v3254 ^ v3156)
   t43 = (v3276 ^ v3258)
   t44 = (v3296 - v2939)
   t45 = (v3285 | v3240)
   t46 = concat(0x0, ((v3373 == 1) ? 0x1 : 0x0))
   t47 = (v3390 ^ v3388)
   t48 = (v3392 * v3388)
   t49 = (v3403 >> 0x4)
   t50 = (v3414 >> 0x20)
   t51 = zext<?>(v3423)
   t52 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t53 = (v3426 ^ v3399)
   t54 = (v3433 * v3388)
   t55 = (v3440 ^ v3156)
   t56 = (v3451 ^ v3444)
   t57 = concat(0x0, ((v3458 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3475)
   t59 = (v3500 + v2058)
   t60 = (v3527 * v3476)
   t61 = (v3529 + v2234)
   t62 = (v6116 ^ v6114)
   t63 = (v6118 * v6114)
   t64 = (v6129 >> 0x4)
   t65 = (v6154 >> 0x20)
   t66 = zext<?>(v6163)
   t67 = (v6156 >> (zext<64>(extract<7:0>(v6135)) & 0x3f))
   t68 = (v6166 ^ v6125)
   t69 = (v6192 * v6114)
   t70 = (v6203 ^ v3156)
   t71 = (v6296 + v6231)
   t72 = (v6298 * v3476)
   t73 = (v6310 - v6306)
   t74 = (v6348 + v6312)
   t75 = (v6655 - v6380)
   t76 = (v6842 - v6380)
   t77 = (v6849 - v6733)
   t78 = (v6876 + v6857)
   t79 = (v6937 + v6380)
   t80 = (v6958 - v6950)
   t81 = (v7339 - v6380)
   t82 = (v7346 - v6733)
   t83 = (v7362 - v7163)
   t84 = (v7378 + v7370)
   t85 = (v6380 + v3552)
   t86 = (v7388 + v6937)
   t87 = (v7396 + v7163)
   t88 = (v7412 + v7404)
   t89 = -(v7449)
   t90 = (v7554 + v7477)
   t91 = (v7467 + v7673)
   t92 = (v7477 + v7879)
   t93 = (v7886 - v7673)
   t94 = -(v7673)
   t95 = (v7950 + v7914)
   t96 = (v7973 * v7975)
   t97 = (v7981 * v7977)
   t98 = (v7987 * v7977)
   t99 = (v7983 + v7975)
  t100 = (v8001 * v7975)
  t101 = (v8007 - v7975)
  t102 = (v8003 + v7989)
  t103 = (v8223 + v8230)
  t104 = (v7993 + v8258)
  t105 = (v8486 + v8230)
  t106 = (v8494 - v8254)
  t107 = (v7989 - v8258)
  t108 = (v8266 + v8518)
  t109 = (v8510 - v8518)
  t110 = (v8558 + v8522)
  t111 = (v8581 * v8583)
  t112 = (v8583 - v7828)
  t113 = (v8600 * v3476)
  t114 = (v8608 + v7828)
  t115 = (v8585 - v8612)
  t116 = zext<?>(v8642)
  t117 = zext<?>(v8645)
  t118 = zext<?>(v8680)
  t119 = zext<?>(v8685)
  t120 = zext<?>(v8690)
  t121 = zext<?>(v8698)
  t122 = zext<?>(v8707)
  t123 = zext<?>(v8710)
  t124 = zext<?>(v8719)
  t125 = (v8727 >> 0x1f)
  t126 = (v8749 >> 0x1e)
  t127 = zext<?>(v8771)
  t128 = zext<?>(v8774)
  t129 = concat(0x0, ((v8791 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v8816)
  t132 = zext<?>(v8821)
  t133 = zext<?>(v8826)
  t134 = zext<?>(v8835)
  t135 = (v8836 << 0x1f)
  t136 = (v8720 | v8846)
  t137 = zext<?>(v8862)
  t138 = zext<?>(v8870)
  t139 = (v8880 >> 0x3e)
  t140 = (v8900 >> 0x3d)
  t141 = concat(0x49927e, ((v8922 == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v8817), ((v8935 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((v8791 == 1) ? 0x1 : 0x0) & ((v8935 == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, ((((v8791 == 1) ? 0x1 : 0x0) & ((v8935 == 1) ? 0x1 : 0x0)) | ((v8922 == 1) ? 0x1 : 0x0)))
  t145 = zext<?>(v8953)
  t146 = concat(extract<63:8>(v8817), ((v8960 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0) & ((v8960 == 1) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v8871), (((~(v8973) & ~(v8977)) == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v8871), ((((~(v8973) & ~(v8977)) == 1) ? 0x1 : 0x0) | ((((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0) & ((v8960 == 1) ? 0x1 : 0x0))))
  t150 = concat(extract<63:8>(v8871), (((((~(v8973) & ~(v8977)) == 1) ? 0x1 : 0x0) | ((((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0) & ((v8960 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8902)))
  t151 = concat(0x0, (((((v8791 == 1) ? 0x1 : 0x0) & ((v8935 == 1) ? 0x1 : 0x0)) | ((v8922 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8882)))
  t152 = concat(0x0, ((((((v8791 == 1) ? 0x1 : 0x0) & ((v8935 == 1) ? 0x1 : 0x0)) | ((v8922 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8882)) - (((((~(v8973) & ~(v8977)) == 1) ? 0x1 : 0x0) | ((((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0) & ((v8960 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8902))))
  t153 = concat(0x0, (((((((v8791 == 1) ? 0x1 : 0x0) & ((v8935 == 1) ? 0x1 : 0x0)) | ((v8922 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8882)) - (((((~(v8973) & ~(v8977)) == 1) ? 0x1 : 0x0) | ((((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0) & ((v8960 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8902))) + 0x1))
  t154 = zext<?>(v9020)
  t155 = (v9021 << 0x3e)
  t156 = (v8853 & v9030)
  t157 = (v9032 - v8632)
  t158 = (v9039 + v9023)
  t159 = (v7879 - v8632)
  t160 = (v9067 - v8632)
  t161 = (v8632 + v9055)
  t162 = (v9059 - v9055)
  t163 = (v9069 - v9055)
  t164 = (v9121 + v9105)
  t165 = (v9144 * v9146)
  t166 = (v9152 * v9148)
  t167 = (v9158 * v9148)
  t168 = (v9154 + v9146)
  t169 = (v9172 * v9146)
  t170 = (v9174 + v9160)
  t171 = (v9160 - v9146)
  t172 = (v9293 + v9276)
  t173 = zext<?>(v9391)
  t174 = zext<?>(v9401)
  t175 = zext<?>(v9404)
  t176 = zext<?>(v9409)
  t177 = zext<?>(v9427)
  t178 = (v9190 + v9445)
  t179 = (v9468 - v9445)
  t180 = (v9460 + v9484)
  t181 = zext<?>(v9516)
  t182 = zext<?>(v9524)
  t183 = zext<?>(v9552)
  t184 = concat(0x0, (((~(v9570) & ~(v9574)) == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((~(v9587) & ~(v9591)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v9595)
  t187 = zext<?>(v9606)
  t188 = zext<?>(v9614)
  t189 = zext<?>(v9623)
  t190 = zext<?>(v9632)
  t191 = (v9624 << 0x1f)
  t192 = (v9525 | v9640)
  t193 = zext<?>(v9665)
  t194 = concat(0x716d03, (((~(v9682) & ~(v9686)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v9690)
  t196 = concat(0x0, ((v9704 == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, ((((~(v9570) & ~(v9574)) == 1) ? 0x1 : 0x0) & ((v9704 == 1) ? 0x1 : 0x0)))
  t198 = concat(0x0, (((((~(v9570) & ~(v9574)) == 1) ? 0x1 : 0x0) & ((v9704 == 1) ? 0x1 : 0x0)) | (((~(v9682) & ~(v9686)) == 1) ? 0x1 : 0x0)))
  t199 = concat(0x716d03, (((~(v9724) & ~(v9728)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v9732)
  t201 = zext<?>(v9741)
  t202 = concat(0x0, ((v9755 == 1) ? 0x1 : 0x0))
  t203 = concat(0x0, ((((~(v9587) & ~(v9591)) == 1) ? 0x1 : 0x0) & ((v9755 == 1) ? 0x1 : 0x0)))
  t204 = concat(0x0, (((((~(v9587) & ~(v9591)) == 1) ? 0x1 : 0x0) & ((v9755 == 1) ? 0x1 : 0x0)) | (((~(v9724) & ~(v9728)) == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, ((((((~(v9587) & ~(v9591)) == 1) ? 0x1 : 0x0) & ((v9755 == 1) ? 0x1 : 0x0)) | (((~(v9724) & ~(v9728)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9665)))
  t206 = concat(0x0, (0x3 + v8897))
  t207 = concat(0x0, ((0x3 + v8897) + (((((~(v9570) & ~(v9574)) == 1) ? 0x1 : 0x0) & ((v9704 == 1) ? 0x1 : 0x0)) | (((~(v9682) & ~(v9686)) == 1) ? 0x1 : 0x0))))
  t208 = concat(0x0, (((0x3 + v8897) + (((((~(v9570) & ~(v9574)) == 1) ? 0x1 : 0x0) & ((v9704 == 1) ? 0x1 : 0x0)) | (((~(v9682) & ~(v9686)) == 1) ? 0x1 : 0x0))) - ((((((~(v9587) & ~(v9591)) == 1) ? 0x1 : 0x0) & ((v9755 == 1) ? 0x1 : 0x0)) | (((~(v9724) & ~(v9728)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9665))))
  t209 = (v9647 & v9805)
  t210 = zext<?>(v9815)
  t211 = (v9816 << 0x3e)
  t212 = (v9807 + v9818)
  t213 = (v9833 - v9445)
  t214 = (v9825 + v9841)
  t215 = (v9849 - v9857)
  t216 = (v9841 + v3643)
  t217 = (v9867 - v9857)
  t218 = (v9905 + v9889)
  t219 = (v10046 - v10048)
  t220 = (v10058 | v3368)
  t221 = concat(extract<63:8>(v10060), ((v10065 == 0) ? 0x1 : 0x0))
  t222 = concat(0x0, (0x1 & ((v10065 == 0) ? 0x1 : 0x0)))
  t223 = zext<?>(v10109)
  t224 = (v10110 | v10025)
  t225 = (v10112 * v10050)
  t226 = (v10123 + v10048)
  t227 = (v9917 * v10196)
  t228 = (v10202 * v10198)
  t229 = (v10208 * v10198)
  t230 = (v10204 + v10196)
  t231 = (v10222 * v10196)
  t232 = (v10224 + v10210)
  t233 = (v10291 - v10196)
  t234 = (v10324 - v10309)
  t235 = (v10293 + v10313)
  t236 = (v10240 + v10309)
  t237 = (v10344 - v10309)
  t238 = (v10248 - v10309)
  t239 = (v10352 + v10340)
  t240 = (v10360 - v10340)
  t241 = (v10368 - v10340)
  t242 = (v10424 + v10406)
  t243 = (v10260 - v10436)
  t244 = (v10446 + v10438)
  t245 = (v10458 - v10436)
  t246 = (v10469 - v10465)
  t247 = (v10487 + v10479)
  t248 = (v10477 + v10501)
  t249 = -(v10501)
  t250 = (v10525 + v10509)
  t251 = (v10584 + v3722)
  t252 = (v10746 * v3476)
  t253 = (v10764 - v10760)
  t254 = (v10780 + v10772)
  t255 = -(v10794)
  t256 = (v10818 + v10802)
  t257 = (v10839 - v10841)
  t258 = (v11061 + v10841)
  t259 = (v11084 * v11086)
  t260 = (v11179 - v11177)
  t261 = (v11189 + v11181)
  t262 = (v11177 + v3552)
  t263 = (v11209 + v11207)
  t264 = (v11242 + v11088)
  t265 = (v11264 + v11256)
  t266 = (v11256 - v11274)
  t267 = (v11286 + v11278)
  t268 = (v11308 + v11300)
  t269 = (v11300 - v11318)
  t270 = (v11330 + v11322)
  t271 = (v11344 + v11274)
  t272 = (v11360 + v11318)
  t273 = (v11384 + v11376)
  t274 = (v11386 + v7426)
  t275 = (v11628 * v11626)
  t276 = (v11634 >> 0x20)
  t277 = (v11643 >> 0x3c)
  t278 = (v11636 >> (zext<64>(extract<7:0>(v11645)) & 0x3f))
  t279 = (v11652 ^ v11630)
  t280 = (v11663 * v11626)
  t281 = (v11672 ^ v11610)
  t282 = (v11702 * v11624)
  t283 = -(v11704)
  t284 = (v11731 * v11676)
  t285 = -(v11733)
  t286 = (v11749 * v11676)
  t287 = -(v11751)
  t288 = (v11778 * v11622)
  t289 = -(v11780)
  t290 = (v11670 * v11676)
  t291 = (v11661 ^ v11610)
  t292 = (v11800 ^ v11796)
  t293 = (v11814 * v11620)
  t294 = (v11820 - v11816)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2056)
  t310 = extract<55:48>(v2056)
  t311 = extract<47:40>(v2056)
  t312 = extract<39:32>(v2056)
  t313 = extract<31:24>(v2056)
  t314 = extract<23:16>(v2056)
  t315 = extract<15:8>(v2056)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v2055)
  t331 = extract<55:48>(v2055)
  t332 = extract<47:40>(v2055)
  t333 = extract<39:32>(v2055)
  t334 = extract<31:24>(v2055)
  t335 = extract<23:16>(v2055)
  t336 = extract<15:8>(v2055)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2247)
  t352 = extract<55:48>(v2247)
  t353 = extract<47:40>(v2247)
  t354 = extract<39:32>(v2247)
  t355 = extract<31:24>(v2247)
  t356 = extract<23:16>(v2247)
  t357 = extract<15:8>(v2247)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<31:0>((0x41 + v2794))
  t380 = (v2809 & 0x7fffffff)
  t381 = extract<63:56>(v2794)
  t382 = extract<55:48>(v2794)
  t383 = extract<47:40>(v2794)
  t384 = extract<39:32>(v2794)
  t385 = extract<31:24>(v2794)
  t386 = extract<23:16>(v2794)
  t387 = extract<15:8>(v2794)
  t388 = (v2814 - 0x41)
  t389 = (extract<31:0>(v2837) + extract<31:0>(v2859))
  t390 = (v2861 & 0x7fffffff)
  t391 = ((((v2853 == 1) ? 0x1 : 0x0) & ((v2900 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2888))
  t392 = zext<?>(v2919)
  t393 = extract<31:0>(v3072)
  t394 = extract<31:0>(v3119)
  t395 = extract<63:56>(v2792)
  t396 = extract<55:48>(v2792)
  t397 = extract<47:40>(v2792)
  t398 = extract<39:32>(v2792)
  t399 = extract<31:24>(v2792)
  t400 = extract<23:16>(v2792)
  t401 = extract<15:8>(v2792)
  t402 = extract<31:0>(v3205)
  t403 = extract<63:56>(v3156)
  t404 = extract<55:48>(v3156)
  t405 = extract<47:40>(v3156)
  t406 = extract<39:32>(v3156)
  t407 = extract<31:24>(v3156)
  t408 = extract<23:16>(v3156)
  t409 = extract<15:8>(v3156)
  t410 = extract<63:56>(v3368)
  t411 = extract<55:48>(v3368)
  t412 = extract<47:40>(v3368)
  t413 = extract<39:32>(v3368)
  t414 = extract<31:24>(v3368)
  t415 = extract<23:16>(v3368)
  t416 = extract<15:8>(v3368)
  t417 = extract<31:0>(v3407)
  t418 = extract<63:56>(v3453)
  t419 = extract<55:48>(v3453)
  t420 = extract<47:40>(v3453)
  t421 = extract<39:32>(v3453)
  t422 = extract<31:24>(v3453)
  t423 = extract<23:16>(v3453)
  t424 = extract<15:8>(v3453)
  t425 = (extract<31:0>(v3473) & extract<31:0>(v3386))
  t426 = extract<63:56>(v3476)
  t427 = extract<55:48>(v3476)
  t428 = extract<47:40>(v3476)
  t429 = extract<39:32>(v3476)
  t430 = extract<31:24>(v3475)
  t431 = extract<23:16>(v3475)
  t432 = extract<15:8>(v3475)
  t433 = extract<63:56>(v3508)
  t434 = extract<55:48>(v3508)
  t435 = extract<47:40>(v3508)
  t436 = extract<39:32>(v3508)
  t437 = extract<31:24>(v3508)
  t438 = extract<23:16>(v3508)
  t439 = extract<15:8>(v3508)
  t440 = extract<63:56>(v3533)
  t441 = extract<55:48>(v3533)
  t442 = extract<47:40>(v3533)
  t443 = extract<39:32>(v3533)
  t444 = extract<31:24>(v3533)
  t445 = extract<23:16>(v3533)
  t446 = extract<15:8>(v3533)
  t447 = extract<63:56>(v3565)
  t448 = extract<55:48>(v3565)
  t449 = extract<47:40>(v3565)
  t450 = extract<39:32>(v3565)
  t451 = extract<31:24>(v3565)
  t452 = extract<23:16>(v3565)
  t453 = extract<15:8>(v3565)
  t454 = extract<63:56>(v3578)
  t455 = extract<55:48>(v3578)
  t456 = extract<47:40>(v3578)
  t457 = extract<39:32>(v3578)
  t458 = extract<31:24>(v3578)
  t459 = extract<23:16>(v3578)
  t460 = extract<15:8>(v3578)
  t461 = extract<63:56>(v3591)
  t462 = extract<55:48>(v3591)
  t463 = extract<47:40>(v3591)
  t464 = extract<39:32>(v3591)
  t465 = extract<31:24>(v3591)
  t466 = extract<23:16>(v3591)
  t467 = extract<15:8>(v3591)
  t468 = extract<63:56>(v3617)
  t469 = extract<55:48>(v3617)
  t470 = extract<47:40>(v3617)
  t471 = extract<39:32>(v3617)
  t472 = extract<31:24>(v3617)
  t473 = extract<23:16>(v3617)
  t474 = extract<15:8>(v3617)
  t475 = extract<63:56>(v3630)
  t476 = extract<55:48>(v3630)
  t477 = extract<47:40>(v3630)
  t478 = extract<39:32>(v3630)
  t479 = extract<31:24>(v3630)
  t480 = extract<23:16>(v3630)
  t481 = extract<15:8>(v3630)
  t482 = extract<63:56>(v3643)
  t483 = extract<55:48>(v3643)
  t484 = extract<47:40>(v3643)
  t485 = extract<39:32>(v3643)
  t486 = extract<31:24>(v3643)
  t487 = extract<23:16>(v3643)
  t488 = extract<15:8>(v3643)
  t489 = extract<63:56>(v3682)
  t490 = extract<55:48>(v3682)
  t491 = extract<47:40>(v3682)
  t492 = extract<39:32>(v3682)
  t493 = extract<31:24>(v3682)
  t494 = extract<23:16>(v3682)
  t495 = extract<15:8>(v3682)
  t496 = extract<31:0>(v6135)
  t497 = extract<63:56>(v6231)
  t498 = extract<55:48>(v6231)
  t499 = extract<47:40>(v6231)
  t500 = extract<39:32>(v6231)
  t501 = extract<31:24>(v6231)
  t502 = extract<23:16>(v6231)
  t503 = extract<15:8>(v6231)
  t504 = extract<63:56>(v6733)
  t505 = extract<55:48>(v6733)
  t506 = extract<47:40>(v6733)
  t507 = extract<39:32>(v6733)
  t508 = extract<31:24>(v6733)
  t509 = extract<23:16>(v6733)
  t510 = extract<15:8>(v6733)
  t511 = extract<63:56>(v6937)
  t512 = extract<55:48>(v6937)
  t513 = extract<47:40>(v6937)
  t514 = extract<39:32>(v6937)
  t515 = extract<31:24>(v6937)
  t516 = extract<23:16>(v6937)
  t517 = extract<15:8>(v6937)
  t518 = extract<63:56>(v7426)
  t519 = extract<55:48>(v7426)
  t520 = extract<47:40>(v7426)
  t521 = extract<39:32>(v7426)
  t522 = extract<31:24>(v7426)
  t523 = extract<23:16>(v7426)
  t524 = extract<15:8>(v7426)
  t525 = extract<63:56>(v7954)
  t526 = extract<55:48>(v7954)
  t527 = extract<47:40>(v7954)
  t528 = extract<39:32>(v7954)
  t529 = extract<31:24>(v7954)
  t530 = extract<23:16>(v7954)
  t531 = extract<15:8>(v7954)
  t532 = extract<63:56>(v8562)
  t533 = extract<55:48>(v8562)
  t534 = extract<47:40>(v8562)
  t535 = extract<39:32>(v8562)
  t536 = extract<31:24>(v8562)
  t537 = extract<23:16>(v8562)
  t538 = extract<15:8>(v8562)
  t539 = extract<31:0>(v8640)
  t540 = (v8642 & 0x168a89ac)
  t541 = extract<31:0>((v8646 * 0x2))
  t542 = extract<31:0>((v8640 + v8683))
  t543 = (v8685 & 0x7fffffff)
  t544 = -(v8680)
  t545 = extract<31:0>((v8640 + v8699))
  t546 = (v8707 + 0x568a89ac)
  t547 = (v8710 & 0x7fffffff)
  t548 = extract<63:56>(v8729)
  t549 = extract<55:48>(v8729)
  t550 = extract<47:40>(v8729)
  t551 = extract<39:32>(v8729)
  t552 = extract<31:24>(v8729)
  t553 = extract<23:16>(v8729)
  t554 = extract<15:8>(v8729)
  t555 = extract<63:56>(v8753)
  t556 = extract<55:48>(v8753)
  t557 = extract<47:40>(v8753)
  t558 = extract<39:32>(v8753)
  t559 = extract<31:24>(v8753)
  t560 = extract<23:16>(v8753)
  t561 = extract<15:8>(v8753)
  t562 = extract<31:0>(v8753)
  t563 = (v8771 & 0x1324fc53)
  t564 = (v8690 - 0x568a89ac)
  t565 = (v8719 - v8690)
  t566 = extract<31:0>((v8797 + v8736))
  t567 = extract<31:0>((v8817 + v8819))
  t568 = (v8821 - v8774)
  t569 = (v8826 - extract<31:0>(v8814))
  t570 = (v8821 & 0x7fffffff)
  t571 = (v8835 & 0x7fffffff)
  t572 = extract<63:56>(v8882)
  t573 = extract<55:48>(v8882)
  t574 = extract<47:40>(v8882)
  t575 = extract<39:32>(v8882)
  t576 = extract<31:24>(v8882)
  t577 = extract<23:16>(v8882)
  t578 = extract<15:8>(v8882)
  t579 = extract<63:56>(v8902)
  t580 = extract<55:48>(v8902)
  t581 = extract<47:40>(v8902)
  t582 = extract<39:32>(v8902)
  t583 = extract<31:24>(v8902)
  t584 = extract<23:16>(v8902)
  t585 = extract<15:8>(v8902)
  t586 = (v8862 - 0x49927e29)
  t587 = (v8816 & 0x7fffffff)
  t588 = (v8774 + extract<31:0>(v8814))
  t589 = (v8870 - v8862)
  t590 = (((((((v8791 == 1) ? 0x1 : 0x0) & ((v8935 == 1) ? 0x1 : 0x0)) | ((v8922 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8882)) - (((((~(v8973) & ~(v8977)) == 1) ? 0x1 : 0x0) | ((((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0) & ((v8960 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8902))) + 0x1)
  t591 = zext<?>(v9019)
  t592 = extract<63:56>(v9125)
  t593 = extract<55:48>(v9125)
  t594 = extract<47:40>(v9125)
  t595 = extract<39:32>(v9125)
  t596 = extract<31:24>(v9125)
  t597 = extract<23:16>(v9125)
  t598 = extract<15:8>(v9125)
  t599 = (0x9a0c9834 & extract<31:0>(v9389))
  t600 = extract<31:0>((v9392 * 0x2))
  t601 = extract<31:0>((v9379 + v9389))
  t602 = (v9404 - v9401)
  t603 = (0xe2da07b6 & extract<31:0>(v8753))
  t604 = extract<63:56>(v9445)
  t605 = extract<55:48>(v9445)
  t606 = extract<47:40>(v9445)
  t607 = extract<39:32>(v9445)
  t608 = extract<31:24>(v9445)
  t609 = extract<23:16>(v9445)
  t610 = extract<15:8>(v9445)
  t611 = extract<63:56>(v9484)
  t612 = extract<55:48>(v9484)
  t613 = extract<47:40>(v9484)
  t614 = extract<39:32>(v9484)
  t615 = extract<31:24>(v9484)
  t616 = extract<23:16>(v9484)
  t617 = extract<15:8>(v9484)
  t618 = (v9404 & 0x7fffffff)
  t619 = (v9409 & 0x7fffffff)
  t620 = (0xf16d03db + extract<31:0>(v9550))
  t621 = (0x1a0c9834 - v9516)
  t622 = (v9524 - v9516)
  t623 = (v9552 + extract<31:0>(v9576))
  t624 = (v9595 & 0x7fffffff)
  t625 = (v9595 - v9427)
  t626 = (v9614 - extract<31:0>(v9593))
  t627 = (0x7fffffff & v9623)
  t628 = (extract<31:0>(v9663) & 0x7)
  t629 = (0x716d03db - v9606)
  t630 = (extract<31:0>(v9550) + extract<31:0>(v9576))
  t631 = (v9690 & 0x7fffffff)
  t632 = (v9632 - v9606)
  t633 = (v9427 + extract<31:0>(v9593))
  t634 = -(v9732)
  t635 = (v9741 & 0x7fffffff)
  t636 = (((0x3 + v8897) + (((((~(v9570) & ~(v9574)) == 1) ? 0x1 : 0x0) & ((v9704 == 1) ? 0x1 : 0x0)) | (((~(v9682) & ~(v9686)) == 1) ? 0x1 : 0x0))) - ((((((~(v9587) & ~(v9591)) == 1) ? 0x1 : 0x0) & ((v9755 == 1) ? 0x1 : 0x0)) | (((~(v9724) & ~(v9728)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9665)))
  t637 = zext<?>(v9814)
  t638 = (0x1 & ((v10065 == 0) ? 0x1 : 0x0))
  t639 = zext<?>(v10108)
  t640 = extract<63:56>(v10162)
  t641 = extract<55:48>(v10162)
  t642 = extract<47:40>(v10162)
  t643 = extract<39:32>(v10162)
  t644 = extract<31:24>(v10162)
  t645 = extract<23:16>(v10162)
  t646 = extract<15:8>(v10162)
  t647 = extract<63:56>(v10181)
  t648 = extract<55:48>(v10181)
  t649 = extract<47:40>(v10181)
  t650 = extract<39:32>(v10181)
  t651 = extract<31:24>(v10181)
  t652 = extract<23:16>(v10181)
  t653 = extract<15:8>(v10181)
  t654 = extract<63:56>(v10885)
  t655 = extract<55:48>(v10885)
  t656 = extract<47:40>(v10885)
  t657 = extract<39:32>(v10885)
  t658 = extract<31:24>(v10885)
  t659 = extract<23:16>(v10885)
  t660 = extract<15:8>(v10885)
  t661 = extract<63:56>(v10898)
  t662 = extract<55:48>(v10898)
  t663 = extract<47:40>(v10898)
  t664 = extract<39:32>(v10898)
  t665 = extract<31:24>(v10898)
  t666 = extract<23:16>(v10898)
  t667 = extract<15:8>(v10898)
  t668 = extract<63:56>(v10911)
  t669 = extract<55:48>(v10911)
  t670 = extract<47:40>(v10911)
  t671 = extract<39:32>(v10911)
  t672 = extract<31:24>(v10911)
  t673 = extract<23:16>(v10911)
  t674 = extract<15:8>(v10911)
  t675 = extract<63:56>(v10924)
  t676 = extract<55:48>(v10924)
  t677 = extract<47:40>(v10924)
  t678 = extract<39:32>(v10924)
  t679 = extract<31:24>(v10924)
  t680 = extract<23:16>(v10924)
  t681 = extract<15:8>(v10924)
  t682 = extract<63:56>(v9909)
  t683 = extract<55:48>(v9909)
  t684 = extract<47:40>(v9909)
  t685 = extract<39:32>(v9909)
  t686 = extract<31:24>(v9909)
  t687 = extract<23:16>(v9909)
  t688 = extract<15:8>(v9909)
  t689 = extract<63:56>(v10959)
  t690 = extract<55:48>(v10959)
  t691 = extract<47:40>(v10959)
  t692 = extract<39:32>(v10959)
  t693 = extract<31:24>(v10959)
  t694 = extract<23:16>(v10959)
  t695 = extract<15:8>(v10959)
  t696 = extract<63:56>(v10972)
  t697 = extract<55:48>(v10972)
  t698 = extract<47:40>(v10972)
  t699 = extract<39:32>(v10972)
  t700 = extract<31:24>(v10972)
  t701 = extract<23:16>(v10972)
  t702 = extract<15:8>(v10972)
  t703 = extract<63:56>(v10428)
  t704 = extract<55:48>(v10428)
  t705 = extract<47:40>(v10428)
  t706 = extract<39:32>(v10428)
  t707 = extract<31:24>(v10428)
  t708 = extract<23:16>(v10428)
  t709 = extract<15:8>(v10428)
  t710 = extract<63:56>(v10529)
  t711 = extract<55:48>(v10529)
  t712 = extract<47:40>(v10529)
  t713 = extract<39:32>(v10529)
  t714 = extract<31:24>(v10529)
  t715 = extract<23:16>(v10529)
  t716 = extract<15:8>(v10529)
  t717 = extract<63:56>(v10618)
  t718 = extract<55:48>(v10618)
  t719 = extract<47:40>(v10618)
  t720 = extract<39:32>(v10618)
  t721 = extract<31:24>(v10618)
  t722 = extract<23:16>(v10618)
  t723 = extract<15:8>(v10618)
  t724 = extract<63:56>(v10822)
  t725 = extract<55:48>(v10822)
  t726 = extract<47:40>(v10822)
  t727 = extract<39:32>(v10822)
  t728 = extract<31:24>(v10822)
  t729 = extract<23:16>(v10822)
  t730 = extract<15:8>(v10822)
  t731 = extract<63:56>(v11065)
  t732 = extract<55:48>(v11065)
  t733 = extract<47:40>(v11065)
  t734 = extract<39:32>(v11065)
  t735 = extract<31:24>(v11065)
  t736 = extract<23:16>(v11065)
  t737 = extract<15:8>(v11065)
  t738 = extract<63:56>(v11223)
  t739 = extract<55:48>(v11223)
  t740 = extract<47:40>(v11223)
  t741 = extract<39:32>(v11223)
  t742 = extract<31:24>(v11223)
  t743 = extract<23:16>(v11223)
  t744 = extract<15:8>(v11223)
  t745 = extract<63:56>(v11450)
  t746 = extract<55:48>(v11450)
  t747 = extract<47:40>(v11450)
  t748 = extract<39:32>(v11450)
  t749 = extract<31:24>(v11450)
  t750 = extract<23:16>(v11450)
  t751 = extract<15:8>(v11450)
  t752 = extract<63:56>(v11454)
  t753 = extract<55:48>(v11454)
  t754 = extract<47:40>(v11454)
  t755 = extract<39:32>(v11454)
  t756 = extract<31:24>(v11454)
  t757 = extract<23:16>(v11454)
  t758 = extract<15:8>(v11454)
  t759 = extract<63:56>(v11474)
  t760 = extract<55:48>(v11474)
  t761 = extract<47:40>(v11474)
  t762 = extract<39:32>(v11474)
  t763 = extract<31:24>(v11474)
  t764 = extract<23:16>(v11474)
  t765 = extract<15:8>(v11474)
  t766 = extract<63:56>(v11470)
  t767 = extract<55:48>(v11470)
  t768 = extract<47:40>(v11470)
  t769 = extract<39:32>(v11470)
  t770 = extract<31:24>(v11470)
  t771 = extract<23:16>(v11470)
  t772 = extract<15:8>(v11470)
  t773 = extract<63:56>(v11428)
  t774 = extract<55:48>(v11428)
  t775 = extract<47:40>(v11428)
  t776 = extract<39:32>(v11428)
  t777 = extract<31:24>(v11428)
  t778 = extract<23:16>(v11428)
  t779 = extract<15:8>(v11428)
  t780 = extract<63:56>(v11484)
  t781 = extract<55:48>(v11484)
  t782 = extract<47:40>(v11484)
  t783 = extract<39:32>(v11484)
  t784 = extract<31:24>(v11484)
  t785 = extract<23:16>(v11484)
  t786 = extract<15:8>(v11484)
  t787 = extract<63:56>(v11462)
  t788 = extract<55:48>(v11462)
  t789 = extract<47:40>(v11462)
  t790 = extract<39:32>(v11462)
  t791 = extract<31:24>(v11462)
  t792 = extract<23:16>(v11462)
  t793 = extract<15:8>(v11462)
  t794 = extract<63:56>(v11612)
  t795 = extract<55:48>(v11612)
  t796 = extract<47:40>(v11612)
  t797 = extract<39:32>(v11612)
  t798 = extract<31:24>(v11612)
  t799 = extract<23:16>(v11612)
  t800 = extract<15:8>(v11612)
  t801 = extract<7:0>(v11816)
  t802 = (0x2 * extract<7:0>(v11816))
  t803 = (0x3 * extract<7:0>(v11816))
  t804 = (0x4 * extract<7:0>(v11816))
  t805 = (0x5 * extract<7:0>(v11816))
  t806 = (0x6 * extract<7:0>(v11816))
  t807 = (0x7 * extract<7:0>(v11816))
  t808 = (0x8 * extract<7:0>(v11816))
  t809 = (0x9 * extract<7:0>(v11816))
  t810 = (0xa * extract<7:0>(v11816))
  t811 = (0xb * extract<7:0>(v11816))
  t812 = (0xc * extract<7:0>(v11816))
  t813 = (0xd * extract<7:0>(v11816))
  t814 = (0xe * extract<7:0>(v11816))
  t815 = (0xf * extract<7:0>(v11816))
  t816 = (0x10 * extract<7:0>(v11816))
  t817 = (0x11 * extract<7:0>(v11816))
  t818 = (0x12 * extract<7:0>(v11816))
  t819 = (0x13 * extract<7:0>(v11816))
  t820 = (0x14 * extract<7:0>(v11816))
  t821 = (0x15 * extract<7:0>(v11816))
  t822 = (0x16 * extract<7:0>(v11816))
  t823 = (0x17 * extract<7:0>(v11816))
  t824 = (0x18 * extract<7:0>(v11816))
  t825 = (0x19 * extract<7:0>(v11816))
  t826 = (0x1a * extract<7:0>(v11816))
  t827 = (0x1b * extract<7:0>(v11816))
  t828 = (0x1c * extract<7:0>(v11816))
  t829 = (0x1d * extract<7:0>(v11816))
  t830 = (0x1e * extract<7:0>(v11816))
  t831 = (0x1f * extract<7:0>(v11816))
  t832 = (0x20 * extract<7:0>(v11816))
  t833 = (0x21 * extract<7:0>(v11816))
  t834 = (0x22 * extract<7:0>(v11816))
  t835 = (0x23 * extract<7:0>(v11816))
  t836 = (0x24 * extract<7:0>(v11816))
  t837 = (0x25 * extract<7:0>(v11816))
  t838 = (0x26 * extract<7:0>(v11816))
  t839 = (0x27 * extract<7:0>(v11816))
  t840 = (0x28 * extract<7:0>(v11816))
  t841 = (0x29 * extract<7:0>(v11816))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ecb118: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181697258: mov rbp, rsp
    rbp = v2770;

    // 0x181697262: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x181697267: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181697276: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18169727e: lea esi, [rcx + 0x41]
    rsi = t1;

    // 0x181697286: and esi, eax
    rsi = t2;

    // 0x181697288: mov rax, rcx
    rax = v2794;

    // 0x18169728b: mov rdi, rcx
    rdi = v2794;

    // 0x181697295: shr rax, 0x1f
    rax = t3;

    // 0x18169729e: setb cl
    rcx = t4;

    // 0x1816972a1: add eax, ecx
    rax = t5;

    // 0x1816972a3: mov rdx, rax
    rdx = v2862;

    // 0x1816972a6: shl rdx, 0x1f
    rdx = t6;

    // 0x1816972aa: or rsi, rdx
    rsi = t7;

    // 0x1816972ad: mov rdx, rdi
    rdx = v2824;

    // 0x1816972b0: shr rdx, 0x3e
    rdx = t8;

    // 0x1816972b9: sete al
    rax = t9;

    // 0x1816972bc: and cl, al
    rcx = t10;

    // 0x1816972be: add cl, dl
    rcx = t11;

    // 0x1816972c0: movzx eax, cl
    rax = t12;

    // 0x1816972c3: shl rax, 0x3e
    rax = t13;

    // 0x1816972d1: and rsi, rcx
    rsi = t14;

    // 0x1816972d4: or rsi, rax
    rsi = t15;

    // 0x181697333: mov rdi, rbx
    rdi = v2792;

    // 0x181697336: xor rdi, r10
    rdi = t16;

    // 0x181697339: imul rdi, r10
    rdi = t17;

    // 0x18169733d: mov rdx, rdi
    rdx = v3064;

    // 0x181697343: shr rdx, cl
    rdx = t18;

    // 0x181697346: mov r8, rdi
    r8 = v3064;

    // 0x181697349: shr r8, 0x20
    r8 = t19;

    // 0x18169734d: mov ecx, edx
    rcx = t20;

    // 0x18169734f: shr r8, cl
    r8 = t21;

    // 0x181697352: mov r15, r8
    r15 = v3091;

    // 0x18169735f: mov r9, rbx
    r9 = v2792;

    // 0x181697362: xor r9, r8
    r9 = t22;

    // 0x181697365: imul r9, r8
    r9 = t23;

    // 0x181697369: mov rdx, r9
    rdx = v3111;

    // 0x18169736f: shr rdx, cl
    rdx = t24;

    // 0x181697372: xor r15, rdi
    r15 = t25;

    // 0x181697375: mov rdi, r9
    rdi = v3111;

    // 0x181697378: shr rdi, 0x20
    rdi = t26;

    // 0x18169737c: mov ecx, edx
    rcx = t27;

    // 0x18169737e: shr rdi, cl
    rdi = t28;

    // 0x181697381: imul r15, r10
    r15 = t29;

    // 0x181697385: mov r13, r15
    r13 = v3152;

    // 0x181697388: xor rdi, r9
    rdi = t30;

    // 0x18169738b: imul rdi, r8
    rdi = t31;

    // 0x181697399: mov r8, rbx
    r8 = v2792;

    // 0x18169739c: mov r15, rbx
    r15 = v2792;

    // 0x1816973a3: xor r8, r10
    r8 = t32;

    // 0x1816973a6: imul r8, r10
    r8 = t33;

    // 0x1816973aa: mov rdx, r8
    rdx = v3193;

    // 0x1816973b4: shr rdx, cl
    rdx = t34;

    // 0x1816973b7: xor rdi, r13
    rdi = t35;

    // 0x1816973ba: mov r9, r8
    r9 = v3193;

    // 0x1816973bd: shr r9, 0x20
    r9 = t36;

    // 0x1816973c1: mov ecx, edx
    rcx = t37;

    // 0x1816973c3: shr r9, cl
    r9 = t38;

    // 0x1816973d0: xor rcx, rdi
    rcx = t39;

    // 0x1816973d3: xor r9, r8
    r9 = t40;

    // 0x1816973d6: imul r9, r10
    r9 = t41;

    // 0x1816973da: xor r9, r13
    r9 = t42;

    // 0x1816973eb: xor rax, r9
    rax = t43;

    // 0x1816973ee: mov rdx, rax
    rdx = v3278;

    // 0x1816973fe: sub r9, rsi
    r9 = t44;

    // 0x181697408: imul r9, rax
    r9 = v3298;

    // 0x18169740c: mov rax, r11
    rax = v2807;

    // 0x181697434: or rdx, rcx
    rdx = t45;

    // 0x18169743e: sete r10b
    r10 = t46;

    // 0x18169744c: mov r14, r15
    r14 = v3173;

    // 0x18169744f: xor r14, r11
    r14 = t47;

    // 0x181697452: imul r14, r11
    r14 = t48;

    // 0x181697456: mov rdx, r14
    rdx = v3399;

    // 0x18169745c: shr rdx, cl
    rdx = t49;

    // 0x18169745f: mov r15, r14
    r15 = v3399;

    // 0x181697462: shr r15, 0x20
    r15 = t50;

    // 0x181697466: mov ecx, edx
    rcx = t51;

    // 0x181697468: shr r15, cl
    r15 = t52;

    // 0x18169746b: xor r15, r14
    r15 = t53;

    // 0x18169746e: imul r15, r11
    r15 = t54;

    // 0x181697472: xor r15, r13
    r15 = t55;

    // 0x18169747f: xor rcx, r15
    rcx = t56;

    // 0x18169748e: sete dl
    rdx = t57;

    // 0x181697491: and edx, r10d
    rdx = t58;

    // 0x181697498: mov r11, qword ptr [rbp - 0x118]
    r11 = v2673;

    // 0x18169749f: mov r12, qword ptr [r11 + 0xc0]
    r12 = v2398;

    // 0x1816974a6: mov rcx, rdi
    rcx = v3353;

    // 0x1816974ac: add rcx, qword ptr [r11 + 0x120]
    rcx = t59;

    // 0x1816974c4: imul rcx, rdx
    rcx = t60;

    // 0x1816974c8: add rcx, qword ptr [r11 + 0x50]
    rcx = t61;

    // 0x1816974d3: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1816974dd: mov rcx, qword ptr [r11 + 0x38]
    rcx = v2050;

    // 0x1816974e8: mov rcx, qword ptr [r11 + 0x78]
    rcx = v2048;

    // 0x1816974f3: mov rcx, qword ptr [r11 + 0x80]
    rcx = v2049;

    // 0x18169750f: mov rcx, qword ptr [r11 + 0xb8]
    rcx = v2054;

    // 0x18169751d: mov rcx, qword ptr [r11 + 0xc8]
    rcx = v2051;

    // 0x18169752b: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v2247;

    // 0x181697547: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2411;

    // 0x181697555: mov rcx, qword ptr [r11 + 0x178]
    rcx = v2057;

    // 0x18169759d: mov r15, qword ptr [rbp - 0x10]
    r15 = v3306;

    // 0x1816975a1: imul rdi, r15
    rdi = v3762;

    // 0x1816975b3: mov rbx, rax
    rbx = v3323;

    // 0x1816975c6: mov r8, r14
    r8 = v3776;

    // 0x1816975df: mov rsi, r8
    rsi = v3808;

    // 0x1816975f5: imul r9, r15
    r9 = v3853;

    // 0x1816975f9: mov rax, r8
    rax = v3808;

    // 0x18169760b: xor rax, r8
    rax = v3808;

    // 0x181697618: mov r15, r14
    r15 = v3776;

    // 0x18169761b: mov r8, r14
    r8 = v3776;

    // 0x181697625: mov rsi, r8
    rsi = v3919;

    // 0x181697632: mov rdi, r8
    rdi = v3919;

    // 0x181697652: mov r8, r14
    r8 = v3776;

    // 0x181697660: mov rsi, r8
    rsi = v3996;

    // 0x18169767d: mov rdi, r8
    rdi = v3996;

    // 0x181697693: mov r13, rax
    r13 = v3934;

    // 0x1816976bf: mov rbx, r12
    rbx = v3496;

    // 0x1816976cc: mov r12, rcx
    r12 = v4119;

    // 0x1816976fd: mov rsi, r15
    rsi = v4175;

    // 0x18169771b: mov r11, r15
    r11 = v4175;

    // 0x18169775f: sub rdx, rcx
    rdx = v4289;

    // 0x181697762: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4297;

    // 0x18169776a: add r10, rcx
    r10 = v4309;

    // 0x18169777d: mov r8, rax
    r8 = v4325;

    // 0x181697780: mov r9, rax
    r9 = v4325;

    // 0x181697783: xor r8, rdi
    r8 = v4327;

    // 0x18169778a: mov rsi, r8
    rsi = v4340;

    // 0x18169779a: mov rax, r8
    rax = v4340;

    // 0x1816977b0: mov r11, r9
    r11 = v4331;

    // 0x1816977b3: xor r11, rdx
    r11 = v4383;

    // 0x1816977ba: mov rsi, r11
    rsi = v4394;

    // 0x1816977c3: xor rax, r8
    rax = v4340;

    // 0x1816977ca: mov rdi, r11
    rdi = v4394;

    // 0x1816977e0: mov rbx, rdi
    rbx = v4445;

    // 0x1816977ed: mov r8, r9
    r8 = v4331;

    // 0x1816977f7: mov rdi, r9
    rdi = v4331;

    // 0x1816977fa: xor rdi, rdx
    rdi = v4458;

    // 0x181697801: mov rsi, rdi
    rsi = v4482;

    // 0x181697817: mov r11, rcx
    r11 = v4499;

    // 0x181697821: mov rax, rdi
    rax = v4482;

    // 0x18169788d: xor r8, rdx
    r8 = v4651;

    // 0x181697894: mov rsi, r8
    rsi = v4660;

    // 0x1816978ab: mov r10, r8
    r10 = v4660;

    // 0x1816978ee: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3776;

    // 0x181697910: mov rax, rbx
    rax = v4772;

    // 0x181697913: mov r8, rbx
    r8 = v4772;

    // 0x18169791c: mov rdx, rax
    rdx = v4809;

    // 0x18169793b: mov rsi, rdx
    rsi = v4859;

    // 0x181697945: mov r11, r8
    r11 = v4807;

    // 0x181697948: mov rsi, r8
    rsi = v4807;

    // 0x181697980: or r10, rax
    r10 = v4948;

    // 0x181697987: mov rcx, rdi
    rcx = v4677;

    // 0x18169798a: mov rax, rdi
    rax = v4677;

    // 0x181697998: mov rax, rdi
    rax = v4677;

    // 0x1816979a1: mov rdi, rax
    rdi = v5003;

    // 0x1816979c5: mov r14, rcx
    r14 = v4979;

    // 0x1816979f9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4809;

    // 0x181697a3a: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4983;

    // 0x181697a6c: mov r15, rbx
    r15 = v5293;

    // 0x181697a7c: mov r13, qword ptr [rbp - 0x60]
    r13 = v3776;

    // 0x181697ab1: mov rax, qword ptr [rbp - 0x30]
    rax = v4979;

    // 0x181697ad4: mov rax, qword ptr [rbp - 0x88]
    rax = v5003;

    // 0x181697b1b: or r14, rdi
    r14 = v5564;

    // 0x181697b32: or r14, rdx
    r14 = v5580;

    // 0x181697b5e: mov r11, r14
    r11 = v5596;

    // 0x181697b61: xor r11, r8
    r11 = v5655;

    // 0x181697b68: mov rsi, r11
    rsi = v5666;

    // 0x181697b7a: mov rax, r11
    rax = v5666;

    // 0x181697b90: mov r15, r14
    r15 = v5596;

    // 0x181697b93: xor r15, rdi
    r15 = v5710;

    // 0x181697b9a: mov rsi, r15
    rsi = v5721;

    // 0x181697ba9: mov r11, r15
    r11 = v5721;

    // 0x181697bb9: xor r11, r15
    r11 = v5721;

    // 0x181697bca: mov r15, r14
    r15 = v5596;

    // 0x181697bcd: xor r15, rdi
    r15 = v5783;

    // 0x181697bd4: mov rsi, r15
    rsi = v5794;

    // 0x181697be0: mov r12, r15
    r12 = v5794;

    // 0x181697bf9: xor r12, r15
    r12 = v5794;

    // 0x181697c0d: xor r14, rdi
    r14 = v5861;

    // 0x181697c14: mov rsi, r14
    rsi = v5870;

    // 0x181697c2a: mov r15, r14
    r15 = v5870;

    // 0x181697c39: xor r15, r14
    r15 = v5870;

    // 0x181697c5a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3323;

    // 0x181697c74: mov rcx, r12
    rcx = v5998;

    // 0x181697c7e: or rcx, qword ptr [rbp - 0x50]
    rcx = v6000;

    // 0x181697c87: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4608;

    // 0x181697c8e: mov rax, r9
    rax = v6024;

    // 0x181697c91: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3496;

    // 0x181697c9e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4757;

    // 0x181697ca5: sub rax, rsi
    rax = v6038;

    // 0x181697caf: sub r9, rsi
    r9 = v6064;

    // 0x181697cb2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4588;

    // 0x181697cb9: add rcx, rsi
    rcx = v6082;

    // 0x181697cbc: mov r8, rcx
    r8 = v6090;

    // 0x181697cbf: mov r15, qword ptr [rbp - 0x78]
    r15 = v2993;

    // 0x181697cc3: imul rax, r15
    rax = v6056;

    // 0x181697cd4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x181697cd8: xor rdi, rdx
    rdi = t62;

    // 0x181697cdb: imul rdi, rdx
    rdi = t63;

    // 0x181697cdf: mov rsi, rdi
    rsi = v6125;

    // 0x181697ce7: shr rsi, cl
    rsi = t64;

    // 0x181697ced: imul r9, qword ptr [rbp - 0x28]
    r9 = v6106;

    // 0x181697cf2: mov rax, rdi
    rax = v6125;

    // 0x181697cf5: shr rax, 0x20
    rax = t65;

    // 0x181697cf9: mov ecx, esi
    rcx = t66;

    // 0x181697cfb: shr rax, cl
    rax = t67;

    // 0x181697d05: xor rax, rdi
    rax = t68;

    // 0x181697d08: imul rax, rdx
    rax = t69;

    // 0x181697d0c: mov rdi, rax
    rdi = v6199;

    // 0x181697d19: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4331;

    // 0x181697d20: xor rdx, rax
    rdx = v6205;

    // 0x181697d27: mov rsi, rdx
    rsi = v6216;

    // 0x181697d2f: xor rdi, qword ptr [rbp - 0x58]
    rdi = t70;

    // 0x181697d3a: mov r8, rdx
    r8 = v6216;

    // 0x181697d46: xor r8, rdx
    r8 = v6216;

    // 0x181697d62: add rdx, rdi
    rdx = t71;

    // 0x181697d65: imul rdx, qword ptr [rbp - 0x40]
    rdx = t72;

    // 0x181697d6a: mov rdi, r8
    rdi = v6278;

    // 0x181697d6d: sub rdi, rdx
    rdi = t73;

    // 0x181697d7a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3776;

    // 0x181697d7e: mov r9, rbx
    r9 = v6322;

    // 0x181697d88: mov rsi, r9
    rsi = v6333;

    // 0x181697d9b: add rax, rdi
    rax = t74;

    // 0x181697d9e: mov rdi, r9
    rdi = v6333;

    // 0x181697daf: add rax, rdx
    rax = v6306;

    // 0x181697db2: xor rdi, r9
    rdi = v6333;

    // 0x181697dbf: mov r10, rbx
    r10 = v6322;

    // 0x181697dc9: mov rsi, r10
    rsi = v6406;

    // 0x181697dd6: mov rdx, r10
    rdx = v6406;

    // 0x181697de2: xor rdx, r10
    rdx = v6406;

    // 0x181697df6: mov r9, rbx
    r9 = v6322;

    // 0x181697df9: mov r14, rbx
    r14 = v6322;

    // 0x181697e03: mov rsi, r9
    rsi = v6474;

    // 0x181697e23: mov rdi, r9
    rdi = v6474;

    // 0x181697e43: mov r9, r14
    r9 = v6465;

    // 0x181697e46: mov r13, r14
    r13 = v6465;

    // 0x181697e50: mov rsi, r9
    rsi = v6560;

    // 0x181697e65: mov r14, rcx
    r14 = v6577;

    // 0x181697e6f: mov rdi, r9
    rdi = v6560;

    // 0x181697e7b: xor rdi, r9
    rdi = v6560;

    // 0x181697e92: mov rsi, rcx
    rsi = v6635;

    // 0x181697ea6: sub r8, rax
    r8 = t75;

    // 0x181697ea9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3323;

    // 0x181697eb3: mov rdi, r15
    rdi = v6100;

    // 0x181697ec9: or rcx, rdx
    rcx = v6698;

    // 0x181697ed0: imul r8, rcx
    r8 = v6657;

    // 0x181697ed4: mov r15, r8
    r15 = v6729;

    // 0x181697ed7: mov rcx, r14
    rcx = v6584;

    // 0x181697ee5: mov r11, rdx
    r11 = v6758;

    // 0x181697ef2: mov r8, r13
    r8 = v6551;

    // 0x181697efc: mov rsi, r8
    rsi = v6773;

    // 0x181697f08: mov r9, r8
    r9 = v6773;

    // 0x181697f1b: xor r9, r8
    r9 = v6773;

    // 0x181697f26: sub r9, rax
    r9 = t76;

    // 0x181697f29: sub r9, r15
    r9 = t77;

    // 0x181697f3d: add r8, r9
    r8 = t78;

    // 0x181697f4a: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3669;

    // 0x181697f51: mov r14, rdi
    r14 = v6888;

    // 0x181697f54: xor r14, rdx
    r14 = v6886;

    // 0x181697f5e: mov r9, r10
    r9 = v6665;

    // 0x181697f67: mov rsi, r14
    rsi = v6899;

    // 0x181697f73: lea rcx, [r15 + r8]
    rcx = v6733;

    // 0x181697f7b: add rcx, rax
    rcx = t79;

    // 0x181697f88: sub r10, rcx
    r10 = t80;

    // 0x181697f8b: mov r11, r14
    r11 = v6899;

    // 0x181697fa1: mov r12, rdi
    r12 = v6888;

    // 0x181697fa4: xor r12, r15
    r12 = v6986;

    // 0x181697fab: mov rsi, r12
    rsi = v6997;

    // 0x181697fba: mov rdx, r12
    rdx = v6997;

    // 0x181697fda: mov r15, rdi
    r15 = v6888;

    // 0x181697fdd: xor r15, r14
    r15 = v7059;

    // 0x181697fe4: mov rsi, r15
    rsi = v7070;

    // 0x181697ff9: mov r11, r15
    r11 = v7070;

    // 0x18169801c: mov r13, qword ptr [rbp - 0x28]
    r13 = v2963;

    // 0x18169802e: imul r10, rsi
    r10 = v6960;

    // 0x181698043: mov r15, rdi
    r15 = v6888;

    // 0x181698046: xor r15, r14
    r15 = v7176;

    // 0x18169804d: mov rsi, r15
    rsi = v7187;

    // 0x181698058: mov r12, r15
    r12 = v7187;

    // 0x181698081: mov r12, rsi
    r12 = v7262;

    // 0x18169808e: xor rdi, r14
    rdi = v7266;

    // 0x181698095: mov rsi, rdi
    rsi = v7275;

    // 0x18169809d: mov rbx, rdi
    rbx = v7275;

    // 0x1816980be: sub rbx, rax
    rbx = t81;

    // 0x1816980c1: sub rbx, qword ptr [rbp - 0xb0]
    rbx = t82;

    // 0x1816980c8: sub rbx, r8
    rbx = v7354;

    // 0x1816980cb: sub rbx, r10
    rbx = t83;

    // 0x1816980d8: add rcx, rbx
    rcx = t84;

    // 0x1816980db: add rax, qword ptr [rbp - 0x138]
    rax = t85;

    // 0x1816980e2: add rax, qword ptr [rbp - 0x48]
    rax = t86;

    // 0x1816980e6: add rax, r10
    rax = t87;

    // 0x1816980f3: add rdx, rax
    rdx = t88;

    // 0x1816980fa: add rdx, rcx
    rdx = v7414;

    // 0x181698101: mov r14, qword ptr [rbp - 0x10]
    r14 = v4739;

    // 0x181698105: mov rax, r14
    rax = v7445;

    // 0x181698108: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2792;

    // 0x18169812c: add rdi, rcx
    rdi = v7449;

    // 0x18169812f: mov r8, r12
    r8 = v7463;

    // 0x181698132: sub r8, rcx
    r8 = t89;

    // 0x18169813f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3776;

    // 0x181698143: mov r10, rbx
    r10 = v7487;

    // 0x18169814d: mov rsi, r10
    rsi = v7498;

    // 0x181698167: mov r15, qword ptr [rbp - 0x98]
    r15 = v3496;

    // 0x181698171: mov r9, r10
    r9 = v7498;

    // 0x181698197: mov r11, rbx
    r11 = v7487;

    // 0x1816981a1: mov rsi, r11
    rsi = v7580;

    // 0x1816981ae: mov rbx, r11
    rbx = v7580;

    // 0x1816981ba: xor rbx, r11
    rbx = v7580;

    // 0x1816981e2: add rdx, r8
    rdx = t90;

    // 0x1816981e5: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7665;

    // 0x1816981ea: add rdi, rdx
    rdi = t91;

    // 0x1816981ed: mov r9, r15
    r9 = v7524;

    // 0x181698201: mov r11, r15
    r11 = v7524;

    // 0x181698213: mov r9, rcx
    r9 = v7657;

    // 0x181698251: mov r11, qword ptr [rbp - 0x70]
    r11 = v6173;

    // 0x181698285: add r8, rax
    r8 = t92;

    // 0x181698288: sub r8, rdx
    r8 = t93;

    // 0x18169828b: sub r12, rdx
    r12 = t94;

    // 0x181698293: add rdi, r8
    rdi = v7677;

    // 0x181698296: sub r12, r8
    r12 = v7902;

    // 0x181698299: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7310;

    // 0x18169829d: or rcx, qword ptr [rbp - 0x50]
    rcx = v7150;

    // 0x1816982a5: imul r12, rcx
    r12 = v7922;

    // 0x1816982a9: add r12, rdi
    r12 = t95;

    // 0x1816982b0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3476;

    // 0x1816982b4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3565;

    // 0x1816982bb: imul rdx, rdi
    rdx = t96;

    // 0x1816982c9: imul rcx, rdx
    rcx = t97;

    // 0x1816982d7: imul r12, rdx
    r12 = t98;

    // 0x1816982db: add rcx, rdi
    rcx = t99;

    // 0x1816982e8: imul rdx, rdi
    rdx = t100;

    // 0x1816982ec: mov rsi, r12
    rsi = v7989;

    // 0x1816982ef: sub rsi, rdi
    rsi = t101;

    // 0x1816982f2: add rdx, r12
    rdx = t102;

    // 0x181698338: mov r11, r10
    r11 = v8118;

    // 0x18169833f: or rdi, r11
    rdi = v8075;

    // 0x181698382: sub rsi, rdx
    rsi = v8009;

    // 0x181698385: add rdi, rsi
    rdi = t103;

    // 0x181698388: add rdi, r9
    rdi = v8238;

    // 0x18169838b: imul rdi, qword ptr [rbp - 0x58]
    rdi = v8246;

    // 0x181698390: add rdx, rdi
    rdx = v8254;

    // 0x181698393: add rcx, rdx
    rcx = t104;

    // 0x181698396: mov r10, qword ptr [rbp - 0x60]
    r10 = v3776;

    // 0x1816983d8: mov r11, r8
    r11 = v8369;

    // 0x1816983df: or r9, r11
    r9 = v8326;

    // 0x1816983e2: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4809;

    // 0x18169841a: add r9, r8
    r9 = v8479;

    // 0x18169841d: add r9, rsi
    r9 = t105;

    // 0x181698420: sub r9, rdi
    r9 = t106;

    // 0x181698423: sub r12, rdx
    r12 = t107;

    // 0x181698426: imul r9, qword ptr [rbp - 0x80]
    r9 = v8502;

    // 0x18169842b: add rcx, r9
    rcx = t108;

    // 0x18169842e: sub r12, r9
    r12 = t109;

    // 0x181698431: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6813;

    // 0x181698435: or rdx, qword ptr [rbp - 0x28]
    rdx = v7932;

    // 0x181698440: imul r12, rdx
    r12 = v8530;

    // 0x181698444: add r12, rcx
    r12 = t110;

    // 0x181698458: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3578;

    // 0x18169845f: imul rcx, rdx
    rcx = t111;

    // 0x18169846a: sub rdx, r13
    rdx = t112;

    // 0x18169846d: imul rdx, qword ptr [rbp - 0x40]
    rdx = t113;

    // 0x181698472: add rdx, r13
    rdx = t114;

    // 0x181698475: sub rcx, rdx
    rcx = t115;

    // 0x18169847d: add rcx, rdx
    rcx = v8612;

    // 0x181698480: mov r8, qword ptr [rbp - 0x110]
    r8 = v3617;

    // 0x181698487: mov edx, r8d
    rdx = t116;

    // 0x18169848a: and edx, 0x168a89ac
    rdx = t117;

    // 0x1816984a4: lea edx, [rsi + rdx*2]
    rdx = t118;

    // 0x1816984ac: lea ebx, [r8 + rdi]
    rbx = t119;

    // 0x1816984b6: and ebx, r9d
    rbx = t120;

    // 0x1816984b9: neg edx
    rdx = t121;

    // 0x1816984bb: lea esi, [r8 + rdx]
    rsi = t122;

    // 0x1816984bf: add esi, 0x568a89ac
    rsi = t123;

    // 0x1816984c5: and esi, r9d
    rsi = t124;

    // 0x1816984c8: mov rdx, r8
    rdx = v8640;

    // 0x1816984cb: shr rdx, 0x1f
    rdx = t125;

    // 0x1816984cf: mov r10, rdx
    r10 = v8729;

    // 0x1816984d9: mov rdx, r8
    rdx = v8640;

    // 0x1816984dc: mov r9, r8
    r9 = v8640;

    // 0x1816984df: shr rdx, 0x1e
    rdx = t126;

    // 0x1816984ea: mov r15d, edx
    r15 = t127;

    // 0x1816984ed: and r15d, 0x1324fc53
    r15 = t128;

    // 0x1816984f8: setb dl
    rdx = t129;

    // 0x1816984ff: seta dil
    rdi = t130;

    // 0x181698503: lea r11d, [rdx + r10]
    r11 = t131;

    // 0x18169850d: lea r13d, [r11 + r14]
    r13 = t132;

    // 0x181698511: mov r8d, r13d
    r8 = t132;

    // 0x181698514: sub r13d, r15d
    r13 = t133;

    // 0x181698517: sub r13d, edi
    r13 = t134;

    // 0x18169851a: mov ebx, r13d
    rbx = t134;

    // 0x18169851d: shl r13, 0x1f
    r13 = t135;

    // 0x181698521: or rsi, r13
    rsi = t136;

    // 0x18169852a: and r8d, r12d
    r8 = t137;

    // 0x18169852d: and ebx, r12d
    rbx = t138;

    // 0x181698536: mov r13, r9
    r13 = v8751;

    // 0x181698539: shr r13, 0x3e
    r13 = t139;

    // 0x181698544: mov r10, r9
    r10 = v8751;

    // 0x181698547: shr r10, 0x3d
    r10 = t140;

    // 0x181698555: setb r14b
    r14 = t141;

    // 0x181698560: sete r11b
    r11 = t142;

    // 0x181698564: and dl, r11b
    rdx = t143;

    // 0x181698567: or dl, r14b
    rdx = t144;

    // 0x18169856a: add r15d, edi
    r15 = t145;

    // 0x18169856d: sete r11b
    r11 = t146;

    // 0x181698571: and dil, r11b
    rdi = t147;

    // 0x181698577: seta bl
    rbx = t148;

    // 0x18169857a: or bl, dil
    rbx = t149;

    // 0x18169857d: add bl, r10b
    rbx = t150;

    // 0x181698580: add dl, r13b
    rdx = t151;

    // 0x181698583: sub dl, bl
    rdx = t152;

    // 0x181698585: inc dl
    rdx = t153;

    // 0x181698587: movzx edx, dl
    rdx = t154;

    // 0x18169858a: shl rdx, 0x3e
    rdx = t155;

    // 0x181698598: and rsi, r10
    rsi = t156;

    // 0x18169859b: sub rsi, rcx
    rsi = t157;

    // 0x18169859e: add rsi, rdx
    rsi = t158;

    // 0x1816985a1: imul rsi, qword ptr [rbp - 0x38]
    rsi = v9047;

    // 0x1816985a6: sub rax, rcx
    rax = t159;

    // 0x1816985a9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3656;

    // 0x1816985b0: sub rdx, rcx
    rdx = t160;

    // 0x1816985b3: add rcx, rsi
    rcx = t161;

    // 0x1816985b6: sub rax, rsi
    rax = t162;

    // 0x1816985b9: sub rdx, rsi
    rdx = t163;

    // 0x1816985c1: add rcx, rax
    rcx = v9077;

    // 0x1816985c4: sub rdx, rax
    rdx = v9093;

    // 0x1816985c7: imul rdx, qword ptr [rbp - 0x28]
    rdx = v9113;

    // 0x1816985cc: add rdx, rcx
    rdx = t164;

    // 0x1816985d6: mov rax, qword ptr [rbp - 0x40]
    rax = v3476;

    // 0x1816985da: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3591;

    // 0x1816985e1: imul rax, rcx
    rax = t165;

    // 0x1816985ef: imul r8, rax
    r8 = t166;

    // 0x1816985fd: imul r13, rax
    r13 = t167;

    // 0x181698601: add r8, rcx
    r8 = t168;

    // 0x18169860e: imul r11, rcx
    r11 = t169;

    // 0x181698612: add r11, r13
    r11 = t170;

    // 0x18169861a: add r8, r11
    r8 = v9164;

    // 0x18169861d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5418;

    // 0x181698627: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5439;

    // 0x181698630: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5476;

    // 0x181698643: or rdi, rdx
    rdi = v9208;

    // 0x18169864f: mov rax, qword ptr [rbp - 0x150]
    rax = v5612;

    // 0x18169865c: sub r13, rcx
    r13 = t171;

    // 0x181698669: add rdi, r13
    rdi = t172;

    // 0x18169866c: add rdi, rax
    rdi = v9300;

    // 0x18169866f: mov rax, qword ptr [rbp - 0x158]
    rax = v5495;

    // 0x18169867a: mov rdx, rsi
    rdx = v9215;

    // 0x18169867d: or rdx, rax
    rdx = v9318;

    // 0x18169868e: add rdx, r13
    rdx = v9276;

    // 0x181698691: add rdx, rax
    rdx = v9350;

    // 0x181698694: mov rcx, rdx
    rcx = v9358;

    // 0x1816986b4: mov rsi, r9
    rsi = v8751;

    // 0x1816986b7: and eax, esi
    rax = t173;

    // 0x1816986b9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8662;

    // 0x1816986c0: lea eax, [r9 + rax*2]
    rax = t174;

    // 0x1816986c4: lea r9d, [rdx + rsi]
    r9 = t175;

    // 0x1816986c8: mov r15d, r9d
    r15 = t175;

    // 0x1816986cb: sub r9d, eax
    r9 = t176;

    // 0x1816986ce: mov rsi, rdx
    rsi = v9379;

    // 0x1816986d5: and esi, dword ptr [rbp - 0xb8]
    rsi = t177;

    // 0x1816986db: mov rax, rdi
    rax = v9308;

    // 0x1816986de: sub rax, r11
    rax = v9435;

    // 0x1816986e1: imul rax, qword ptr [rbp - 0x58]
    rax = v9437;

    // 0x1816986ea: add r8, rax
    r8 = t178;

    // 0x1816986ed: sub rcx, r11
    rcx = v9366;

    // 0x1816986f0: sub rcx, rax
    rcx = t179;

    // 0x1816986f3: imul rcx, qword ptr [rbp - 0x80]
    rcx = v9476;

    // 0x1816986ff: add r8, rcx
    r8 = t180;

    // 0x181698707: and r15d, r12d
    r15 = t181;

    // 0x18169870a: and r9d, r12d
    r9 = t182;

    // 0x18169870d: mov rcx, rdx
    rcx = v9379;

    // 0x181698719: mov r14, qword ptr [rbp - 0xc0]
    r14 = v8729;

    // 0x181698720: add ecx, r14d
    rcx = t183;

    // 0x181698729: seta r10b
    r10 = t184;

    // 0x181698732: seta al
    rax = t185;

    // 0x181698735: add ecx, r10d
    rcx = t186;

    // 0x181698738: mov edi, ecx
    rdi = t186;

    // 0x18169873a: and edi, r12d
    rdi = t187;

    // 0x18169873d: sub ecx, esi
    rcx = t188;

    // 0x18169873f: sub ecx, eax
    rcx = t189;

    // 0x181698741: and r12d, ecx
    r12 = t190;

    // 0x181698744: shl rcx, 0x1f
    rcx = t191;

    // 0x181698748: or r9, rcx
    r9 = t192;

    // 0x18169874b: mov r15, rdx
    r15 = v9379;

    // 0x181698752: mov rcx, qword ptr [rbp - 0x140]
    rcx = v8902;

    // 0x181698759: and ecx, edx
    rcx = t193;

    // 0x181698761: seta bl
    rbx = t194;

    // 0x181698764: add r14d, r10d
    r14 = t195;

    // 0x18169876e: sete dl
    rdx = t196;

    // 0x181698771: and r10b, dl
    r10 = t197;

    // 0x181698774: or r10b, bl
    r10 = t198;

    // 0x18169877a: seta bl
    rbx = t199;

    // 0x18169877d: add esi, eax
    rsi = t200;

    // 0x18169877f: neg esi
    rsi = t201;

    // 0x181698787: sete dl
    rdx = t202;

    // 0x18169878a: and al, dl
    rax = t203;

    // 0x18169878c: or al, bl
    rax = t204;

    // 0x18169878e: add al, cl
    rax = t205;

    // 0x181698790: add r15b, byte ptr [rbp - 0xd8]
    r15 = t206;

    // 0x181698797: add r15b, r10b
    r15 = t207;

    // 0x18169879a: sub r15b, al
    r15 = t208;

    // 0x1816987a7: and r9, rax
    r9 = t209;

    // 0x1816987aa: movzx eax, r15b
    rax = t210;

    // 0x1816987ae: shl rax, 0x3e
    rax = t211;

    // 0x1816987b2: add r9, rax
    r9 = t212;

    // 0x1816987b5: sub r13, r11
    r13 = v9276;

    // 0x1816987b8: sub r13, qword ptr [rbp - 0x30]
    r13 = t213;

    // 0x1816987bc: add r9, r13
    r9 = t214;

    // 0x1816987bf: mov rax, qword ptr [rbp - 0x90]
    rax = v9484;

    // 0x1816987c6: sub r9, rax
    r9 = t215;

    // 0x1816987c9: add r13, qword ptr [rbp - 0x128]
    r13 = t216;

    // 0x1816987d0: sub r13, rax
    r13 = t217;

    // 0x1816987d3: mov r10, qword ptr [rbp - 0x18]
    r10 = v6813;

    // 0x1816987db: add r8, r9
    r8 = v9499;

    // 0x1816987de: sub r13, r9
    r13 = v9875;

    // 0x1816987e1: imul r13, qword ptr [rbp - 0x28]
    r13 = v9897;

    // 0x1816987e6: add r13, r8
    r13 = t218;

    // 0x1816987e9: mov r11, qword ptr [rbp - 0x40]
    r11 = v3476;

    // 0x1816987ed: mov rax, r11
    rax = v9917;

    // 0x1816987f0: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3604;

    // 0x181698809: add rcx, rsi
    rcx = v9921;

    // 0x181698828: add rdx, r15
    rdx = v9949;

    // 0x18169882b: mov r14, qword ptr [rbp - 0x10]
    r14 = v4739;

    // 0x181698833: add rcx, rdx
    rcx = v9963;

    // 0x181698836: sub r15, rdx
    r15 = v9949;

    // 0x181698839: mov rax, qword ptr [rbp - 0x58]
    rax = v6671;

    // 0x181698841: mov r9, qword ptr [rbp - 0x78]
    r9 = v7310;

    // 0x181698845: mov rdx, r9
    rdx = v9992;

    // 0x181698848: or rdx, rax
    rdx = v9985;

    // 0x18169884b: or rdx, r10
    rdx = v9996;

    // 0x18169884e: mov r8, r10
    r8 = v9883;

    // 0x181698851: mov r12, qword ptr [rbp - 0x80]
    r12 = v6698;

    // 0x18169885c: mov rbx, rdx
    rbx = v10014;

    // 0x181698863: add r15, rcx
    r15 = v9967;

    // 0x181698866: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v2794;

    // 0x18169886d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3617;

    // 0x181698874: sub rsi, rdi
    rsi = t219;

    // 0x181698877: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3453;

    // 0x18169887e: or rcx, qword ptr [rbp - 0x1b0]
    rcx = t220;

    // 0x181698885: setne cl
    rcx = t221;

    // 0x181698888: mov r10, qword ptr [rbp - 0x178]
    r10 = v4717;

    // 0x1816988a2: or rax, rdx
    rax = v9985;

    // 0x1816988a5: and dl, cl
    rdx = t222;

    // 0x1816988a7: movzx ecx, dl
    rcx = t223;

    // 0x1816988aa: or rcx, rbx
    rcx = t224;

    // 0x1816988ad: imul rcx, rsi
    rcx = t225;

    // 0x1816988b1: mov rdx, rcx
    rdx = v10119;

    // 0x1816988b4: or rax, r9
    rax = v10094;

    // 0x1816988b7: or rax, r8
    rax = v10125;

    // 0x1816988c7: imul rcx, rax
    rcx = v10146;

    // 0x1816988d8: add rdx, rdi
    rdx = t226;

    // 0x1816988e2: imul rax, rdi
    rax = v10048;

    // 0x1816988ed: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3630;

    // 0x1816988f4: imul r11, r10
    r11 = t227;

    // 0x181698902: imul rdx, r11
    rdx = t228;

    // 0x181698910: imul rax, r11
    rax = t229;

    // 0x181698914: add rdx, r10
    rdx = t230;

    // 0x181698921: imul rcx, r10
    rcx = t231;

    // 0x181698925: add rcx, rax
    rcx = t232;

    // 0x18169892c: add rdx, rcx
    rdx = v10214;

    // 0x18169892f: sub rax, rcx
    rax = v10210;

    // 0x18169893c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3323;

    // 0x18169894c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7828;

    // 0x181698956: mov r8, rax
    r8 = v10248;

    // 0x181698959: sub r8, r10
    r8 = t233;

    // 0x18169895c: add rbx, r8
    rbx = v10293;

    // 0x18169895f: imul rbx, qword ptr [rbp - 0x58]
    rbx = v10301;

    // 0x181698964: mov r9, qword ptr [rbp - 0x60]
    r9 = v3776;

    // 0x181698968: mov r10, r9
    r10 = v10313;

    // 0x18169896e: add r10, r8
    r10 = v10293;

    // 0x181698971: sub r10, rbx
    r10 = t234;

    // 0x181698974: imul r10, r12
    r10 = v10332;

    // 0x181698978: add r8, r9
    r8 = t235;

    // 0x18169897b: add rdx, rbx
    rdx = t236;

    // 0x18169897e: sub r8, rbx
    r8 = t237;

    // 0x181698981: sub rax, rbx
    rax = t238;

    // 0x181698984: add rdx, r10
    rdx = t239;

    // 0x181698987: sub r8, r10
    r8 = t240;

    // 0x18169898a: sub rax, r10
    rax = t241;

    // 0x18169898d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6813;

    // 0x181698995: add rdx, r8
    rdx = v10376;

    // 0x181698998: sub rax, r8
    rax = v10392;

    // 0x18169899b: mov r14, qword ptr [rbp - 0x28]
    r14 = v7932;

    // 0x18169899f: imul rax, r14
    rax = v10414;

    // 0x1816989a3: add rax, rdx
    rax = t242;

    // 0x1816989a6: mov r8, qword ptr [rbp - 0x128]
    r8 = v3643;

    // 0x1816989ad: sub rdi, r8
    rdi = t243;

    // 0x1816989ba: add rcx, rdi
    rcx = t244;

    // 0x1816989cb: imul rcx, qword ptr [rbp - 0x38]
    rcx = v10448;

    // 0x1816989d0: sub rdx, r8
    rdx = t245;

    // 0x1816989d3: mov rdi, r8
    rdi = v10436;

    // 0x1816989d6: sub rdx, rcx
    rdx = t246;

    // 0x1816989e3: add r8, rdx
    r8 = t247;

    // 0x1816989ea: add r8, rcx
    r8 = v10465;

    // 0x1816989ed: add rdi, r8
    rdi = t248;

    // 0x1816989f0: neg r8
    r8 = t249;

    // 0x1816989f3: imul r8, r14
    r8 = v10517;

    // 0x1816989f7: add r8, rdi
    r8 = t250;

    // 0x1816989fa: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3023;

    // 0x181698a07: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5998;

    // 0x181698a1d: mov r9, qword ptr [rbp - 0x98]
    r9 = v8540;

    // 0x181698a24: or r9, r10
    r9 = v10575;

    // 0x181698a27: imul r9, qword ptr [rbp - 0x1e0]
    r9 = v3508;

    // 0x181698a39: mov r12, qword ptr [rbp - 0x120]
    r12 = v4331;

    // 0x181698a40: mov rbx, r12
    rbx = v10590;

    // 0x181698a43: xor rbx, r11
    rbx = v10588;

    // 0x181698a4a: mov rdx, rbx
    rdx = v10601;

    // 0x181698a56: add r9, qword ptr [rbp - 0x1d0]
    r9 = t251;

    // 0x181698a5d: mov rdi, rbx
    rdi = v10601;

    // 0x181698a69: xor rdi, rbx
    rdi = v10601;

    // 0x181698a76: mov rcx, r12
    rcx = v10590;

    // 0x181698a79: xor rcx, rbx
    rcx = v10651;

    // 0x181698a80: mov rdx, rcx
    rdx = v10662;

    // 0x181698a83: mov r12, rcx
    r12 = v10662;

    // 0x181698a8f: mov r11, r12
    r11 = v10668;

    // 0x181698ac0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3669;

    // 0x181698ac7: sub rdx, r11
    rdx = v10730;

    // 0x181698ae5: imul rdi, qword ptr [rbp - 0x40]
    rdi = t252;

    // 0x181698aea: sub rdx, r11
    rdx = v10756;

    // 0x181698aed: sub rdx, rdi
    rdx = t253;

    // 0x181698afa: add rcx, rdx
    rcx = t254;

    // 0x181698b02: add rcx, rdi
    rcx = v10760;

    // 0x181698b05: add r11, rcx
    r11 = v10794;

    // 0x181698b08: neg rcx
    rcx = t255;

    // 0x181698b0b: imul rcx, qword ptr [rbp - 0x30]
    rcx = v10810;

    // 0x181698b10: add rcx, r11
    rcx = t256;

    // 0x181698b13: mov rsi, qword ptr [rbp - 0x168]
    rsi = v6635;

    // 0x181698b21: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v3682;

    // 0x181698b28: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v4192;

    // 0x181698b2f: sub r11, rbx
    r11 = t257;

    // 0x181698b40: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v4243;

    // 0x181698b4e: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x181698b55: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7426;

    // 0x181698b5d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7954;

    // 0x181698b66: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8562;

    // 0x181698b72: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9125;

    // 0x181698b8e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10162;

    // 0x181698b9d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10181;

    // 0x181698bd2: mov rax, qword ptr [rbp - 0x130]
    rax = v3023;

    // 0x181698bde: or rax, r14
    rax = v10422;

    // 0x181698be1: imul rax, r11
    rax = v10843;

    // 0x181698be5: add rax, rbx
    rax = t258;

    // 0x181698bfa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3476;

    // 0x181698bfe: imul rax, rcx
    rax = t259;

    // 0x181698c02: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v3695;

    // 0x181698c1b: add rdx, rdi
    rdx = v11092;

    // 0x181698c3a: add rsi, rdi
    rsi = v11120;

    // 0x181698c3d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4739;

    // 0x181698c45: add rdx, rsi
    rdx = v11134;

    // 0x181698c48: sub rdi, rsi
    rdi = v11120;

    // 0x181698c50: add rdi, rdx
    rdi = v11138;

    // 0x181698c5b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6231;

    // 0x181698c62: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6278;

    // 0x181698c69: sub rsi, rdx
    rsi = t260;

    // 0x181698c76: add rcx, rsi
    rcx = t261;

    // 0x181698c79: add rdx, qword ptr [rbp - 0x138]
    rdx = t262;

    // 0x181698c80: mov rsi, rdx
    rsi = v11199;

    // 0x181698c8d: add rdx, rsi
    rdx = t263;

    // 0x181698c94: add rdx, rcx
    rdx = v11211;

    // 0x181698ca9: add rcx, rax
    rcx = t264;

    // 0x181698cb0: sub rax, rcx
    rax = v11088;

    // 0x181698cbd: add rdx, rax
    rdx = t265;

    // 0x181698cc0: imul rdx, qword ptr [rbp - 0x38]
    rdx = v11266;

    // 0x181698cc5: sub rax, rdx
    rax = t266;

    // 0x181698cd2: add rsi, rax
    rsi = t267;

    // 0x181698cda: sub rax, rsi
    rax = v11278;

    // 0x181698ce7: add rdi, rax
    rdi = t268;

    // 0x181698cea: imul rdi, qword ptr [rbp - 0x50]
    rdi = v11310;

    // 0x181698cef: sub rax, rdi
    rax = t269;

    // 0x181698cfc: add r8, rax
    r8 = t270;

    // 0x181698d04: add rcx, qword ptr [rbp - 0x1f8]
    rcx = v3533;

    // 0x181698d0b: add rcx, rdx
    rcx = t271;

    // 0x181698d0e: add rcx, rsi
    rcx = v11352;

    // 0x181698d11: add rcx, rdi
    rcx = t272;

    // 0x181698d14: add rcx, r8
    rcx = v11368;

    // 0x181698d21: add rax, rcx
    rax = t273;

    // 0x181698d24: add rax, qword ptr [rbp - 0x48]
    rax = t274;

    // 0x181698d2f: pop rbp
    rbp = v2057;

    // 0x1803e7c3a: mov rsp, r12
    rsp = v10883;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10898;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10911;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10924;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9909;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10038;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10959;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10972;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10428;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10529;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10618;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10822;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11065;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11158;

    // 0x180185c29: mov r15, rdx
    r15 = v11444;

    // 0x180185c2c: mov r8, rcx
    r8 = v11442;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c39: movabs rdi, 0xda8aa3bc54ba75a2
    rdi = 0xda8aa3bc54ba75a2;

    // 0x180185c43: movabs rbx, 0xb38b666b71c4bab4
    rbx = 0xb38b666b71c4bab4;

    // 0x180185c57: movabs r13, 0x90ee114c7adda13d
    r13 = 0x90ee114c7adda13d;

    // 0x180185c61: movabs r12, 0x8a4e753cbffe7114
    r12 = 0x8a4e753cbffe7114;

    // 0x180185c75: mov rax, r15
    rax = v11610;

    // 0x180185c78: imul rax, rdx
    rax = t275;

    // 0x180185c7c: mov rbp, rax
    rbp = v11630;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t276;

    // 0x180185c83: mov rcx, rax
    rcx = v11630;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t277;

    // 0x180185c8a: shr rbp, cl
    rbp = t278;

    // 0x180185c8d: movabs rsi, 0x8a11b9ae6918ccfd
    rsi = 0x8a11b9ae6918ccfd;

    // 0x180185ca1: xor rbp, rax
    rbp = t279;

    // 0x180185cae: imul rbp, rdx
    rbp = t280;

    // 0x180185cb2: xor rbp, r15
    rbp = t281;

    // 0x180185cc3: mov rcx, rbp
    rcx = v11676;

    // 0x180185cc6: imul rcx, r12
    rcx = t282;

    // 0x180185cd1: neg rcx
    rcx = t283;

    // 0x180185ce7: imul rcx, rbp
    rcx = t284;

    // 0x180185cf2: neg rcx
    rcx = t285;

    // 0x180185cf5: mov rcx, qword ptr [rdx + rcx]
    rcx = 0x0;

    // 0x180185d03: imul rdx, rbp
    rdx = t286;

    // 0x180185d0e: neg rdx
    rdx = t287;

    // 0x180185d1a: mov rdx, rbp
    rdx = v11676;

    // 0x180185d1d: imul rdx, r13
    rdx = t288;

    // 0x180185d28: neg rdx
    rdx = t289;

    // 0x180185d2b: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x180185d2f: imul rax, rbp
    rax = t290;

    // 0x180185d33: xor r14, r15
    r14 = t291;

    // 0x180185d36: xor r14, rax
    r14 = t292;

    // 0x180185d39: mov rax, rbp
    rax = v11676;

    // 0x180185d3c: imul rax, r9
    rax = t293;

    // 0x180185d47: sub r9, rax
    r9 = t294;

    // 0x180185d4a: mov r8, r14
    r8 = v11807;

    // 0x180185d4d: call r9
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t302;
    *(uint8_t*)0x7fff001fee7e = t303;
    *(uint8_t*)0x7fff001fee7d = t304;
    *(uint8_t*)0x7fff001fee7c = t305;
    *(uint8_t*)0x7fff001fee7b = t306;
    *(uint8_t*)0x7fff001fee7a = t307;
    *(uint8_t*)0x7fff001fee79 = t308;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t316;
    *(uint8_t*)0x7fff001feebe = t317;
    *(uint8_t*)0x7fff001feebd = t318;
    *(uint8_t*)0x7fff001feebc = t319;
    *(uint8_t*)0x7fff001feebb = t320;
    *(uint8_t*)0x7fff001feeba = t321;
    *(uint8_t*)0x7fff001feeb9 = t322;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t323;
    *(uint8_t*)0x7fff001feec6 = t324;
    *(uint8_t*)0x7fff001feec5 = t325;
    *(uint8_t*)0x7fff001feec4 = t326;
    *(uint8_t*)0x7fff001feec3 = t327;
    *(uint8_t*)0x7fff001feec2 = t328;
    *(uint8_t*)0x7fff001feec1 = t329;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t330;
    *(uint8_t*)0x7fff001feee6 = t331;
    *(uint8_t*)0x7fff001feee5 = t332;
    *(uint8_t*)0x7fff001feee4 = t333;
    *(uint8_t*)0x7fff001feee3 = t334;
    *(uint8_t*)0x7fff001feee2 = t335;
    *(uint8_t*)0x7fff001feee1 = t336;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t337;
    *(uint8_t*)0x7fff001feefe = t338;
    *(uint8_t*)0x7fff001feefd = t339;
    *(uint8_t*)0x7fff001feefc = t340;
    *(uint8_t*)0x7fff001feefb = t341;
    *(uint8_t*)0x7fff001feefa = t342;
    *(uint8_t*)0x7fff001feef9 = t343;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t344;
    *(uint8_t*)0x7fff001fef0e = t345;
    *(uint8_t*)0x7fff001fef0d = t346;
    *(uint8_t*)0x7fff001fef0c = t347;
    *(uint8_t*)0x7fff001fef0b = t348;
    *(uint8_t*)0x7fff001fef0a = t349;
    *(uint8_t*)0x7fff001fef09 = t350;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t351;
    *(uint8_t*)0x7fff001fef36 = t352;
    *(uint8_t*)0x7fff001fef35 = t353;
    *(uint8_t*)0x7fff001fef34 = t354;
    *(uint8_t*)0x7fff001fef33 = t355;
    *(uint8_t*)0x7fff001fef32 = t356;
    *(uint8_t*)0x7fff001fef31 = t357;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t365;
    *(uint8_t*)0x7fff001fef7e = t366;
    *(uint8_t*)0x7fff001fef7d = t367;
    *(uint8_t*)0x7fff001fef7c = t368;
    *(uint8_t*)0x7fff001fef7b = t369;
    *(uint8_t*)0x7fff001fef7a = t370;
    *(uint8_t*)0x7fff001fef79 = t371;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t372;
    *(uint8_t*)0x7fff001fefbe = t373;
    *(uint8_t*)0x7fff001fefbd = t374;
    *(uint8_t*)0x7fff001fefbc = t375;
    *(uint8_t*)0x7fff001fefbb = t376;
    *(uint8_t*)0x7fff001fefba = t377;
    *(uint8_t*)0x7fff001fefb9 = t378;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039c1e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ecb129: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ecb13a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181697257: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18169726f: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x18169727e: lea esi, [rcx + 0x41]
    *(bytes<0>*)<sym> = t379;

    // 0x181697286: and esi, eax
    *(bytes<0>*)<sym> = t380;

    // 0x18169728e: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t381;
    *(uint8_t*)0x7fff001fec5e = t382;
    *(uint8_t*)0x7fff001fec5d = t383;
    *(uint8_t*)0x7fff001fec5c = t384;
    *(uint8_t*)0x7fff001fec5b = t385;
    *(uint8_t*)0x7fff001fec5a = t386;
    *(uint8_t*)0x7fff001fec59 = t387;
    *(uint64_t*)0x7fff001fec58 = v2794;

    // 0x18169729b: cmp esi, 0x41
    *(bytes<0>*)<sym> = t388;

    // 0x1816972a1: add eax, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1816972b4: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t390;

    // 0x1816972c0: movzx eax, cl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x1816972e3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x352dc763c422b63c;

    // 0x1816972e9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2963;

    // 0x1816972f9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5e8c7df3ec116344;

    // 0x1816972ff: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2993;

    // 0x181697310: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5e8c7df3ec116343;

    // 0x181697317: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3023;

    // 0x18169734d: mov ecx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x18169737c: mov ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x18169739f: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t395;
    *(uint8_t*)0x7fff001fedce = t396;
    *(uint8_t*)0x7fff001fedcd = t397;
    *(uint8_t*)0x7fff001fedcc = t398;
    *(uint8_t*)0x7fff001fedcb = t399;
    *(uint8_t*)0x7fff001fedca = t400;
    *(uint8_t*)0x7fff001fedc9 = t401;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1816973b0: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0xc4;

    // 0x1816973c1: mov ecx, edx
    *(bytes<0>*)<sym> = t402;

    // 0x1816973dd: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t403;
    *(uint8_t*)0x7fff001fedde = t404;
    *(uint8_t*)0x7fff001feddd = t405;
    *(uint8_t*)0x7fff001feddc = t406;
    *(uint8_t*)0x7fff001feddb = t407;
    *(uint8_t*)0x7fff001fedda = t408;
    *(uint8_t*)0x7fff001fedd9 = t409;
    *(uint64_t*)0x7fff001fedd8 = v3156;

    // 0x181697404: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3306;

    // 0x181697437: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t410;
    *(uint8_t*)0x7fff001fec86 = t411;
    *(uint8_t*)0x7fff001fec85 = t412;
    *(uint8_t*)0x7fff001fec84 = t413;
    *(uint8_t*)0x7fff001fec83 = t414;
    *(uint8_t*)0x7fff001fec82 = t415;
    *(uint8_t*)0x7fff001fec81 = t416;
    *(uint64_t*)0x7fff001fec80 = v3368;

    // 0x181697466: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x181697482: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t418;
    *(uint8_t*)0x7fff001fec96 = t419;
    *(uint8_t*)0x7fff001fec95 = t420;
    *(uint8_t*)0x7fff001fec94 = t421;
    *(uint8_t*)0x7fff001fec93 = t422;
    *(uint8_t*)0x7fff001fec92 = t423;
    *(uint8_t*)0x7fff001fec91 = t424;
    *(uint64_t*)0x7fff001fec90 = v3453;

    // 0x181697491: and edx, r10d
    *(bytes<0>*)<sym> = t425;

    // 0x181697494: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t426;
    *(uint8_t*)0x7fff001fedf6 = t427;
    *(uint8_t*)0x7fff001fedf5 = t428;
    *(uint8_t*)0x7fff001fedf4 = t429;
    *(uint8_t*)0x7fff001fedf3 = t430;
    *(uint8_t*)0x7fff001fedf2 = t431;
    *(uint8_t*)0x7fff001fedf1 = t432;
    *(uint64_t*)0x7fff001fedf0 = v3476;

    // 0x1816974b3: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t433;
    *(uint8_t*)0x7fff001fec56 = t434;
    *(uint8_t*)0x7fff001fec55 = t435;
    *(uint8_t*)0x7fff001fec54 = t436;
    *(uint8_t*)0x7fff001fec53 = t437;
    *(uint8_t*)0x7fff001fec52 = t438;
    *(uint8_t*)0x7fff001fec51 = t439;
    *(uint64_t*)0x7fff001fec50 = v3508;

    // 0x1816974cc: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t440;
    *(uint8_t*)0x7fff001fec3e = t441;
    *(uint8_t*)0x7fff001fec3d = t442;
    *(uint8_t*)0x7fff001fec3c = t443;
    *(uint8_t*)0x7fff001fec3b = t444;
    *(uint8_t*)0x7fff001fec3a = t445;
    *(uint8_t*)0x7fff001fec39 = t446;
    *(uint64_t*)0x7fff001fec38 = v3533;

    // 0x1816974d6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x46;
    *(uint8_t*)0x7fff001fecfe = 0x41;
    *(uint8_t*)0x7fff001fecfd = 0xc0;
    *(uint8_t*)0x7fff001fecfc = 0x9e;
    *(uint8_t*)0x7fff001fecfb = 0x5d;
    *(uint8_t*)0x7fff001fecfa = 0x79;
    *(uint8_t*)0x7fff001fecf9 = 0xe;
    *(uint64_t*)0x7fff001fecf8 = v3552;

    // 0x1816974e1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t447;
    *(uint8_t*)0x7fff001fed66 = t448;
    *(uint8_t*)0x7fff001fed65 = t449;
    *(uint8_t*)0x7fff001fed64 = t450;
    *(uint8_t*)0x7fff001fed63 = t451;
    *(uint8_t*)0x7fff001fed62 = t452;
    *(uint8_t*)0x7fff001fed61 = t453;
    *(uint64_t*)0x7fff001fed60 = v3565;

    // 0x1816974ec: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t454;
    *(uint8_t*)0x7fff001fed5e = t455;
    *(uint8_t*)0x7fff001fed5d = t456;
    *(uint8_t*)0x7fff001fed5c = t457;
    *(uint8_t*)0x7fff001fed5b = t458;
    *(uint8_t*)0x7fff001fed5a = t459;
    *(uint8_t*)0x7fff001fed59 = t460;
    *(uint64_t*)0x7fff001fed58 = v3578;

    // 0x1816974fa: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t461;
    *(uint8_t*)0x7fff001feca6 = t462;
    *(uint8_t*)0x7fff001feca5 = t463;
    *(uint8_t*)0x7fff001feca4 = t464;
    *(uint8_t*)0x7fff001feca3 = t465;
    *(uint8_t*)0x7fff001feca2 = t466;
    *(uint8_t*)0x7fff001feca1 = t467;
    *(uint64_t*)0x7fff001feca0 = v3591;

    // 0x181697508: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3604;

    // 0x181697516: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t468;
    *(uint8_t*)0x7fff001fed26 = t469;
    *(uint8_t*)0x7fff001fed25 = t470;
    *(uint8_t*)0x7fff001fed24 = t471;
    *(uint8_t*)0x7fff001fed23 = t472;
    *(uint8_t*)0x7fff001fed22 = t473;
    *(uint8_t*)0x7fff001fed21 = t474;
    *(uint64_t*)0x7fff001fed20 = v3617;

    // 0x181697524: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t475;
    *(uint8_t*)0x7fff001fec8e = t476;
    *(uint8_t*)0x7fff001fec8d = t477;
    *(uint8_t*)0x7fff001fec8c = t478;
    *(uint8_t*)0x7fff001fec8b = t479;
    *(uint8_t*)0x7fff001fec8a = t480;
    *(uint8_t*)0x7fff001fec89 = t481;
    *(uint64_t*)0x7fff001fec88 = v3630;

    // 0x181697532: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t482;
    *(uint8_t*)0x7fff001fed0e = t483;
    *(uint8_t*)0x7fff001fed0d = t484;
    *(uint8_t*)0x7fff001fed0c = t485;
    *(uint8_t*)0x7fff001fed0b = t486;
    *(uint8_t*)0x7fff001fed0a = t487;
    *(uint8_t*)0x7fff001fed09 = t488;
    *(uint64_t*)0x7fff001fed08 = v3643;

    // 0x181697540: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3656;

    // 0x18169754e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3669;

    // 0x18169755c: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t489;
    *(uint8_t*)0x7fff001fec4e = t490;
    *(uint8_t*)0x7fff001fec4d = t491;
    *(uint8_t*)0x7fff001fec4c = t492;
    *(uint8_t*)0x7fff001fec4b = t493;
    *(uint8_t*)0x7fff001fec4a = t494;
    *(uint8_t*)0x7fff001fec49 = t495;
    *(uint64_t*)0x7fff001fec48 = v3682;

    // 0x18169756a: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3695;

    // 0x181697571: mov byte ptr [r9 + rsi], bl
    *(uint8_t*)0x7fff001fec30 = 0x4f;

    // 0x181697585: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x39;
    *(uint8_t*)0x7fff001fec66 = 0x44;
    *(uint8_t*)0x7fff001fec65 = 0x44;
    *(uint8_t*)0x7fff001fec64 = 0xdb;
    *(uint8_t*)0x7fff001fec63 = 0x93;
    *(uint8_t*)0x7fff001fec62 = 0x7d;
    *(uint8_t*)0x7fff001fec61 = 0x7d;
    *(uint64_t*)0x7fff001fec60 = v3722;

    // 0x181697596: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3743;

    // 0x1816975d2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xf7;
    *(uint8_t*)0x7fff001fed8e = 0x6;
    *(uint8_t*)0x7fff001fed8d = 0xc9;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0x8f;
    *(uint8_t*)0x7fff001fed8a = 0x3c;
    *(uint8_t*)0x7fff001fed89 = 0xb5;
    *(uint64_t*)0x7fff001fed88 = v3323;

    // 0x181697655: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3776;

    // 0x181697696: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3934;

    // 0x1816976bb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4093;

    // 0x1816976c2: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v3496;

    // 0x1816976e1: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xfb;
    *(uint8_t*)0x7fff001fec6e = 0x27;
    *(uint8_t*)0x7fff001fec6d = 0xcf;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xf4;
    *(uint8_t*)0x7fff001fec6a = 0xd6;
    *(uint8_t*)0x7fff001fec69 = 0x7f;
    *(uint64_t*)0x7fff001fec68 = v4146;

    // 0x181697714: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4192;

    // 0x18169773e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x65;
    *(uint8_t*)0x7fff001fec7e = 0x3d;
    *(uint8_t*)0x7fff001fec7d = 0xdb;
    *(uint8_t*)0x7fff001fec7c = 0x3c;
    *(uint8_t*)0x7fff001fec7b = 0x87;
    *(uint8_t*)0x7fff001fec7a = 0xe9;
    *(uint8_t*)0x7fff001fec79 = 0x9d;
    *(uint64_t*)0x7fff001fec78 = v4243;

    // 0x18169774f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4265;

    // 0x1816977f0: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4331;

    // 0x18169781a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xca;
    *(uint8_t*)0x7fff001fecb6 = 0x2e;
    *(uint8_t*)0x7fff001fecb5 = 0x80;
    *(uint8_t*)0x7fff001fecb4 = 0x83;
    *(uint8_t*)0x7fff001fecb3 = 0x2b;
    *(uint8_t*)0x7fff001fecb2 = 0x94;
    *(uint8_t*)0x7fff001fecb1 = 0x5a;
    *(uint64_t*)0x7fff001fecb0 = v4499;

    // 0x181697837: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4456;

    // 0x181697848: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xd3;
    *(uint8_t*)0x7fff001fecae = 0x31;
    *(uint8_t*)0x7fff001fecad = 0x6e;
    *(uint8_t*)0x7fff001fecac = 0xb;
    *(uint8_t*)0x7fff001fecab = 0x6b;
    *(uint8_t*)0x7fff001fecaa = 0xb5;
    *(uint8_t*)0x7fff001feca9 = 0xb5;
    *(uint64_t*)0x7fff001feca8 = v4568;

    // 0x181697860: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4588;

    // 0x181697871: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4608;

    // 0x1816978ce: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x79;
    *(uint8_t*)0x7fff001fecbe = 0x9a;
    *(uint8_t*)0x7fff001fecbd = 0x43;
    *(uint8_t*)0x7fff001fecbc = 0x45;
    *(uint8_t*)0x7fff001fecbb = 0xf0;
    *(uint8_t*)0x7fff001fecba = 0xce;
    *(uint8_t*)0x7fff001fecb9 = 0x33;
    *(uint64_t*)0x7fff001fecb8 = v4717;

    // 0x1816978df: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4739;

    // 0x1816978e7: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v4757;

    // 0x1816978fe: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x4f;

    // 0x18169791f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4809;

    // 0x18169792f: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x8000004f;

    // 0x18169794f: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18169795c: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x181697991: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4983;

    // 0x1816979a4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5003;

    // 0x1816979b2: mov dword ptr [rbp - 0xe0], edx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1816979c8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4979;

    // 0x1816979d1: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffb1;

    // 0x1816979e7: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x4f;

    // 0x181697a15: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181697a1b: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181697a27: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x181697a57: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181697a61: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181697a87: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffb1;

    // 0x181697a96: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x181697aaa: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5397;

    // 0x181697ab8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5418;

    // 0x181697ac3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5439;

    // 0x181697acd: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x4f;

    // 0x181697add: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5476;

    // 0x181697ae8: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5495;

    // 0x181697af3: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x181697af9: cmp dword ptr [rbp - 0xe0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181697b05: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5472;

    // 0x181697b0e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181697b3c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5612;

    // 0x181697b47: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x1;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x100;

    // 0x181697c77: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5998;

    // 0x181697cf9: mov ecx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x181697d01: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v6173;

    // 0x181697d33: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t497;
    *(uint8_t*)0x7fff001fed4e = t498;
    *(uint8_t*)0x7fff001fed4d = t499;
    *(uint8_t*)0x7fff001fed4c = t500;
    *(uint8_t*)0x7fff001fed4b = t501;
    *(uint8_t*)0x7fff001fed4a = t502;
    *(uint8_t*)0x7fff001fed49 = t503;
    *(uint64_t*)0x7fff001fed48 = v6231;

    // 0x181697d51: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0x67;
    *(uint8_t*)0x7fff001fed55 = 0x98;
    *(uint8_t*)0x7fff001fed54 = 0x18;
    *(uint8_t*)0x7fff001fed53 = 0x9a;
    *(uint8_t*)0x7fff001fed52 = 0x62;
    *(uint8_t*)0x7fff001fed51 = 0xd0;
    *(uint64_t*)0x7fff001fed50 = v6278;

    // 0x181697e1c: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0xfb;
    *(uint8_t*)0x7fff001fecc6 = 0xc5;
    *(uint8_t*)0x7fff001fecc5 = 0x94;
    *(uint8_t*)0x7fff001fecc4 = 0x69;
    *(uint8_t*)0x7fff001fecc3 = 0xa9;
    *(uint8_t*)0x7fff001fecc2 = 0x85;
    *(uint8_t*)0x7fff001fecc1 = 0x7c;
    *(uint64_t*)0x7fff001fecc0 = v6493;

    // 0x181697e68: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xca;
    *(uint8_t*)0x7fff001fed6e = 0xb2;
    *(uint8_t*)0x7fff001fed6d = 0xc0;
    *(uint8_t*)0x7fff001fed6c = 0x61;
    *(uint8_t*)0x7fff001fed6b = 0x6a;
    *(uint8_t*)0x7fff001fed6a = 0xd3;
    *(uint8_t*)0x7fff001fed69 = 0x88;
    *(uint64_t*)0x7fff001fed68 = v6577;

    // 0x181697e95: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xd7;
    *(uint8_t*)0x7fff001fecce = 0xa8;
    *(uint8_t*)0x7fff001feccd = 0xb0;
    *(uint8_t*)0x7fff001feccc = 0x90;
    *(uint8_t*)0x7fff001feccb = 0xe8;
    *(uint8_t*)0x7fff001fecca = 0xf3;
    *(uint8_t*)0x7fff001fecc9 = 0x7e;
    *(uint64_t*)0x7fff001fecc8 = v6635;

    // 0x181697eb8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6671;

    // 0x181697ec5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6698;

    // 0x181697ecc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6711;

    // 0x181697f17: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6813;

    // 0x181697f2c: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t504;
    *(uint8_t*)0x7fff001fed86 = t505;
    *(uint8_t*)0x7fff001fed85 = t506;
    *(uint8_t*)0x7fff001fed84 = t507;
    *(uint8_t*)0x7fff001fed83 = t508;
    *(uint8_t*)0x7fff001fed82 = t509;
    *(uint8_t*)0x7fff001fed81 = t510;
    *(uint64_t*)0x7fff001fed80 = v6733;

    // 0x181697f77: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t511;
    *(uint8_t*)0x7fff001fedee = t512;
    *(uint8_t*)0x7fff001feded = t513;
    *(uint8_t*)0x7fff001fedec = t514;
    *(uint8_t*)0x7fff001fedeb = t515;
    *(uint8_t*)0x7fff001fedea = t516;
    *(uint8_t*)0x7fff001fede9 = t517;
    *(uint64_t*)0x7fff001fede8 = v6937;

    // 0x18169802a: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7150;

    // 0x18169807a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf87cec9780ca64eb;

    // 0x1816980b0: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7310;

    // 0x1816980fd: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t518;
    *(uint8_t*)0x7fff001fedee = t519;
    *(uint8_t*)0x7fff001feded = t520;
    *(uint8_t*)0x7fff001fedec = t521;
    *(uint8_t*)0x7fff001fedeb = t522;
    *(uint8_t*)0x7fff001fedea = t523;
    *(uint8_t*)0x7fff001fede9 = t524;
    *(uint64_t*)0x7fff001fede8 = v7426;

    // 0x1816981c4: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x5f;
    *(uint8_t*)0x7fff001fedce = 0xd6;
    *(uint8_t*)0x7fff001fedcd = 0xf;
    *(uint8_t*)0x7fff001fedcc = 0xef;
    *(uint8_t*)0x7fff001fedcb = 0xce;
    *(uint8_t*)0x7fff001fedca = 0xb8;
    *(uint8_t*)0x7fff001fedc9 = 0x5a;
    *(uint64_t*)0x7fff001fedc8 = v7628;

    // 0x18169821c: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xadf954d6;

    // 0x181698241: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xb0f26cbc;

    // 0x181698259: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x4f0d9344;

    // 0x1816982a1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7932;

    // 0x1816982ac: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t529;
    *(uint8_t*)0x7fff001fedc2 = t530;
    *(uint8_t*)0x7fff001fedc1 = t531;
    *(uint64_t*)0x7fff001fedc0 = v7954;

    // 0x181698322: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x4f;

    // 0x18169832b: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181698356: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816983bf: cmp dword ptr [rbp - 0xc0], r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1816983cc: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1816983f0: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181698407: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181698439: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8540;

    // 0x181698447: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t532;
    *(uint8_t*)0x7fff001fed96 = t533;
    *(uint8_t*)0x7fff001fed95 = t534;
    *(uint8_t*)0x7fff001fed94 = t535;
    *(uint8_t*)0x7fff001fed93 = t536;
    *(uint8_t*)0x7fff001fed92 = t537;
    *(uint8_t*)0x7fff001fed91 = t538;
    *(uint64_t*)0x7fff001fed90 = v8562;

    // 0x181698463: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7828;

    // 0x181698487: mov edx, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x18169848a: and edx, 0x168a89ac
    *(bytes<0>*)<sym> = t540;

    // 0x181698497: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x3c;
    *(uint32_t*)0x7fff001fee14 = 0x3c;

    // 0x18169849d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8662;

    // 0x1816984a4: lea edx, [rsi + rdx*2]
    *(bytes<0>*)<sym> = t541;

    // 0x1816984ac: lea ebx, [r8 + rdi]
    *(bytes<0>*)<sym> = t542;

    // 0x1816984b6: and ebx, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x1816984b9: neg edx
    *(bytes<0>*)<sym> = t544;

    // 0x1816984bb: lea esi, [r8 + rdx]
    *(bytes<0>*)<sym> = t545;

    // 0x1816984bf: add esi, 0x568a89ac
    *(bytes<0>*)<sym> = t546;

    // 0x1816984c5: and esi, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x1816984d2: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t548;
    *(uint8_t*)0x7fff001fed76 = t549;
    *(uint8_t*)0x7fff001fed75 = t550;
    *(uint8_t*)0x7fff001fed74 = t551;
    *(uint8_t*)0x7fff001fed73 = t552;
    *(uint8_t*)0x7fff001fed72 = t553;
    *(uint8_t*)0x7fff001fed71 = t554;
    *(uint64_t*)0x7fff001fed70 = v8729;

    // 0x1816984e3: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t555;
    *(uint8_t*)0x7fff001fed7e = t556;
    *(uint8_t*)0x7fff001fed7d = t557;
    *(uint8_t*)0x7fff001fed7c = t558;
    *(uint8_t*)0x7fff001fed7b = t559;
    *(uint8_t*)0x7fff001fed7a = t560;
    *(uint8_t*)0x7fff001fed79 = t561;
    *(uint64_t*)0x7fff001fed78 = v8753;

    // 0x1816984ea: mov r15d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1816984ed: and r15d, 0x1324fc53
    *(bytes<0>*)<sym> = t563;

    // 0x1816984f6: cmp ebx, edi
    *(bytes<0>*)<sym> = t564;

    // 0x1816984fd: cmp esi, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x181698503: lea r11d, [rdx + r10]
    *(bytes<0>*)<sym> = t566;

    // 0x18169850d: lea r13d, [r11 + r14]
    *(bytes<0>*)<sym> = t567;

    // 0x181698514: sub r13d, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x181698517: sub r13d, edi
    *(bytes<0>*)<sym> = t569;

    // 0x18169852a: and r8d, r12d
    *(bytes<0>*)<sym> = t570;

    // 0x18169852d: and ebx, r12d
    *(bytes<0>*)<sym> = t571;

    // 0x18169853d: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t572;
    *(uint8_t*)0x7fff001fed5e = t573;
    *(uint8_t*)0x7fff001fed5d = t574;
    *(uint8_t*)0x7fff001fed5c = t575;
    *(uint8_t*)0x7fff001fed5b = t576;
    *(uint8_t*)0x7fff001fed5a = t577;
    *(uint8_t*)0x7fff001fed59 = t578;
    *(uint64_t*)0x7fff001fed58 = v8882;

    // 0x18169854b: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t579;
    *(uint8_t*)0x7fff001fecf6 = t580;
    *(uint8_t*)0x7fff001fecf5 = t581;
    *(uint8_t*)0x7fff001fecf4 = t582;
    *(uint8_t*)0x7fff001fecf3 = t583;
    *(uint8_t*)0x7fff001fecf2 = t584;
    *(uint8_t*)0x7fff001fecf1 = t585;
    *(uint64_t*)0x7fff001fecf0 = v8902;

    // 0x181698552: cmp r8d, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x181698559: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t587;

    // 0x18169856a: add r15d, edi
    *(bytes<0>*)<sym> = t588;

    // 0x181698574: cmp ebx, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x181698587: movzx edx, dl
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x1816985cf: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t592;
    *(uint8_t*)0x7fff001fed36 = t593;
    *(uint8_t*)0x7fff001fed35 = t594;
    *(uint8_t*)0x7fff001fed34 = t595;
    *(uint8_t*)0x7fff001fed33 = t596;
    *(uint8_t*)0x7fff001fed32 = t597;
    *(uint8_t*)0x7fff001fed31 = t598;
    *(uint64_t*)0x7fff001fed30 = v9125;

    // 0x18169862e: cmp edi, esi
    *(bytes<0>*)<sym> = 0x27;

    // 0x181698649: cmp eax, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816986b7: and eax, esi
    *(bytes<0>*)<sym> = t599;

    // 0x1816986c0: lea eax, [r9 + rax*2]
    *(bytes<0>*)<sym> = t600;

    // 0x1816986c4: lea r9d, [rdx + rsi]
    *(bytes<0>*)<sym> = t601;

    // 0x1816986cb: sub r9d, eax
    *(bytes<0>*)<sym> = t602;

    // 0x1816986d5: and esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t603;

    // 0x1816986e6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t604;
    *(uint8_t*)0x7fff001fee06 = t605;
    *(uint8_t*)0x7fff001fee05 = t606;
    *(uint8_t*)0x7fff001fee04 = t607;
    *(uint8_t*)0x7fff001fee03 = t608;
    *(uint8_t*)0x7fff001fee02 = t609;
    *(uint8_t*)0x7fff001fee01 = t610;
    *(uint64_t*)0x7fff001fee00 = v9445;

    // 0x1816986f8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t611;
    *(uint8_t*)0x7fff001feda6 = t612;
    *(uint8_t*)0x7fff001feda5 = t613;
    *(uint8_t*)0x7fff001feda4 = t614;
    *(uint8_t*)0x7fff001feda3 = t615;
    *(uint8_t*)0x7fff001feda2 = t616;
    *(uint8_t*)0x7fff001feda1 = t617;
    *(uint64_t*)0x7fff001feda0 = v9484;

    // 0x181698707: and r15d, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x18169870a: and r9d, r12d
    *(bytes<0>*)<sym> = t619;

    // 0x181698720: add ecx, r14d
    *(bytes<0>*)<sym> = t620;

    // 0x181698726: cmp eax, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x18169872f: cmp r9d, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x181698735: add ecx, r10d
    *(bytes<0>*)<sym> = t623;

    // 0x18169873a: and edi, r12d
    *(bytes<0>*)<sym> = t624;

    // 0x18169873d: sub ecx, esi
    *(bytes<0>*)<sym> = t625;

    // 0x18169873f: sub ecx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x181698741: and r12d, ecx
    *(bytes<0>*)<sym> = t627;

    // 0x181698759: and ecx, edx
    *(bytes<0>*)<sym> = t628;

    // 0x18169875f: cmp ebx, edi
    *(bytes<0>*)<sym> = t629;

    // 0x181698764: add r14d, r10d
    *(bytes<0>*)<sym> = t630;

    // 0x181698767: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t631;

    // 0x181698777: cmp r12d, edi
    *(bytes<0>*)<sym> = t632;

    // 0x18169877d: add esi, eax
    *(bytes<0>*)<sym> = t633;

    // 0x18169877f: neg esi
    *(bytes<0>*)<sym> = t634;

    // 0x181698781: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t635;

    // 0x1816987aa: movzx eax, r15b
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x18169885f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10014;

    // 0x1816988a7: movzx ecx, dl
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x1816988db: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t640;
    *(uint8_t*)0x7fff001fedae = t641;
    *(uint8_t*)0x7fff001fedad = t642;
    *(uint8_t*)0x7fff001fedac = t643;
    *(uint8_t*)0x7fff001fedab = t644;
    *(uint8_t*)0x7fff001fedaa = t645;
    *(uint8_t*)0x7fff001feda9 = t646;
    *(uint64_t*)0x7fff001feda8 = v10162;

    // 0x1816988e6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t647;
    *(uint8_t*)0x7fff001feda6 = t648;
    *(uint8_t*)0x7fff001feda5 = t649;
    *(uint8_t*)0x7fff001feda4 = t650;
    *(uint8_t*)0x7fff001feda3 = t651;
    *(uint8_t*)0x7fff001feda2 = t652;
    *(uint8_t*)0x7fff001feda1 = t653;
    *(uint64_t*)0x7fff001feda0 = v10181;

    // 0x181698b59: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t654;
    *(uint8_t*)0x7fff001fee46 = t655;
    *(uint8_t*)0x7fff001fee45 = t656;
    *(uint8_t*)0x7fff001fee44 = t657;
    *(uint8_t*)0x7fff001fee43 = t658;
    *(uint8_t*)0x7fff001fee42 = t659;
    *(uint8_t*)0x7fff001fee41 = t660;
    *(uint64_t*)0x7fff001fee40 = v10885;

    // 0x181698b61: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v10898;

    // 0x181698b6d: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t668;
    *(uint8_t*)0x7fff001fee7e = t669;
    *(uint8_t*)0x7fff001fee7d = t670;
    *(uint8_t*)0x7fff001fee7c = t671;
    *(uint8_t*)0x7fff001fee7b = t672;
    *(uint8_t*)0x7fff001fee7a = t673;
    *(uint8_t*)0x7fff001fee79 = t674;
    *(uint64_t*)0x7fff001fee78 = v10911;

    // 0x181698b79: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t675;
    *(uint8_t*)0x7fff001feebe = t676;
    *(uint8_t*)0x7fff001feebd = t677;
    *(uint8_t*)0x7fff001feebc = t678;
    *(uint8_t*)0x7fff001feebb = t679;
    *(uint8_t*)0x7fff001feeba = t680;
    *(uint8_t*)0x7fff001feeb9 = t681;
    *(uint64_t*)0x7fff001feeb8 = v10924;

    // 0x181698b7e: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t682;
    *(uint8_t*)0x7fff001feec6 = t683;
    *(uint8_t*)0x7fff001feec5 = t684;
    *(uint8_t*)0x7fff001feec4 = t685;
    *(uint8_t*)0x7fff001feec3 = t686;
    *(uint8_t*)0x7fff001feec2 = t687;
    *(uint8_t*)0x7fff001feec1 = t688;
    *(uint64_t*)0x7fff001feec0 = v9909;

    // 0x181698b86: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10038;

    // 0x181698b95: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t689;
    *(uint8_t*)0x7fff001feee6 = t690;
    *(uint8_t*)0x7fff001feee5 = t691;
    *(uint8_t*)0x7fff001feee4 = t692;
    *(uint8_t*)0x7fff001feee3 = t693;
    *(uint8_t*)0x7fff001feee2 = t694;
    *(uint8_t*)0x7fff001feee1 = t695;
    *(uint64_t*)0x7fff001feee0 = v10959;

    // 0x181698ba4: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t696;
    *(uint8_t*)0x7fff001feefe = t697;
    *(uint8_t*)0x7fff001feefd = t698;
    *(uint8_t*)0x7fff001feefc = t699;
    *(uint8_t*)0x7fff001feefb = t700;
    *(uint8_t*)0x7fff001feefa = t701;
    *(uint8_t*)0x7fff001feef9 = t702;
    *(uint64_t*)0x7fff001feef8 = v10972;

    // 0x181698bac: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t703;
    *(uint8_t*)0x7fff001fef0e = t704;
    *(uint8_t*)0x7fff001fef0d = t705;
    *(uint8_t*)0x7fff001fef0c = t706;
    *(uint8_t*)0x7fff001fef0b = t707;
    *(uint8_t*)0x7fff001fef0a = t708;
    *(uint8_t*)0x7fff001fef09 = t709;
    *(uint64_t*)0x7fff001fef08 = v10428;

    // 0x181698bb4: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t710;
    *(uint8_t*)0x7fff001fef36 = t711;
    *(uint8_t*)0x7fff001fef35 = t712;
    *(uint8_t*)0x7fff001fef34 = t713;
    *(uint8_t*)0x7fff001fef33 = t714;
    *(uint8_t*)0x7fff001fef32 = t715;
    *(uint8_t*)0x7fff001fef31 = t716;
    *(uint64_t*)0x7fff001fef30 = v10529;

    // 0x181698bbc: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t717;
    *(uint8_t*)0x7fff001fef66 = t718;
    *(uint8_t*)0x7fff001fef65 = t719;
    *(uint8_t*)0x7fff001fef64 = t720;
    *(uint8_t*)0x7fff001fef63 = t721;
    *(uint8_t*)0x7fff001fef62 = t722;
    *(uint8_t*)0x7fff001fef61 = t723;
    *(uint64_t*)0x7fff001fef60 = v10618;

    // 0x181698bc4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t724;
    *(uint8_t*)0x7fff001fefb6 = t725;
    *(uint8_t*)0x7fff001fefb5 = t726;
    *(uint8_t*)0x7fff001fefb4 = t727;
    *(uint8_t*)0x7fff001fefb3 = t728;
    *(uint8_t*)0x7fff001fefb2 = t729;
    *(uint8_t*)0x7fff001fefb1 = t730;
    *(uint64_t*)0x7fff001fefb0 = v10822;

    // 0x181698be8: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t731;
    *(uint8_t*)0x7fff001fefbe = t732;
    *(uint8_t*)0x7fff001fefbd = t733;
    *(uint8_t*)0x7fff001fefbc = t734;
    *(uint8_t*)0x7fff001fefbb = t735;
    *(uint8_t*)0x7fff001fefba = t736;
    *(uint8_t*)0x7fff001fefb9 = t737;
    *(uint64_t*)0x7fff001fefb8 = v11065;

    // 0x181698c53: mov qword ptr [r12 + 0x190], rdi
    *(uint64_t*)0x7fff001fefd0 = v11158;

    // 0x181698c97: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v11223;

    // 0x1803e7c3d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7c42;

    // 0x1803e7c4a: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7c4f;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t745;
    *(uint8_t*)0x7fff001feff6 = t746;
    *(uint8_t*)0x7fff001feff5 = t747;
    *(uint8_t*)0x7fff001feff4 = t748;
    *(uint8_t*)0x7fff001feff3 = t749;
    *(uint8_t*)0x7fff001feff2 = t750;
    *(uint8_t*)0x7fff001feff1 = t751;
    *(uint64_t*)0x7fff001feff0 = v11450;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t752;
    *(uint8_t*)0x7fff001fefee = t753;
    *(uint8_t*)0x7fff001fefed = t754;
    *(uint8_t*)0x7fff001fefec = t755;
    *(uint8_t*)0x7fff001fefeb = t756;
    *(uint8_t*)0x7fff001fefea = t757;
    *(uint8_t*)0x7fff001fefe9 = t758;
    *(uint64_t*)0x7fff001fefe8 = v11454;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t759;
    *(uint8_t*)0x7fff001fefe6 = t760;
    *(uint8_t*)0x7fff001fefe5 = t761;
    *(uint8_t*)0x7fff001fefe4 = t762;
    *(uint8_t*)0x7fff001fefe3 = t763;
    *(uint8_t*)0x7fff001fefe2 = t764;
    *(uint8_t*)0x7fff001fefe1 = t765;
    *(uint64_t*)0x7fff001fefe0 = v11474;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11464;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t766;
    *(uint8_t*)0x7fff001fefd6 = t767;
    *(uint8_t*)0x7fff001fefd5 = t768;
    *(uint8_t*)0x7fff001fefd4 = t769;
    *(uint8_t*)0x7fff001fefd3 = t770;
    *(uint8_t*)0x7fff001fefd2 = t771;
    *(uint8_t*)0x7fff001fefd1 = t772;
    *(uint64_t*)0x7fff001fefd0 = v11470;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t773;
    *(uint8_t*)0x7fff001fefce = t774;
    *(uint8_t*)0x7fff001fefcd = t775;
    *(uint8_t*)0x7fff001fefcc = t776;
    *(uint8_t*)0x7fff001fefcb = t777;
    *(uint8_t*)0x7fff001fefca = t778;
    *(uint8_t*)0x7fff001fefc9 = t779;
    *(uint64_t*)0x7fff001fefc8 = v11428;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t780;
    *(uint8_t*)0x7fff001fefc6 = t781;
    *(uint8_t*)0x7fff001fefc5 = t782;
    *(uint8_t*)0x7fff001fefc4 = t783;
    *(uint8_t*)0x7fff001fefc3 = t784;
    *(uint8_t*)0x7fff001fefc2 = t785;
    *(uint8_t*)0x7fff001fefc1 = t786;
    *(uint64_t*)0x7fff001fefc0 = v11484;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t787;
    *(uint8_t*)0x7fff001fefbe = t788;
    *(uint8_t*)0x7fff001fefbd = t789;
    *(uint8_t*)0x7fff001fefbc = t790;
    *(uint8_t*)0x7fff001fefbb = t791;
    *(uint8_t*)0x7fff001fefba = t792;
    *(uint8_t*)0x7fff001fefb9 = t793;
    *(uint64_t*)0x7fff001fefb8 = v11462;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v11612;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t794;
    *(uint8_t*)0x7fff001fef9e = t795;
    *(uint8_t*)0x7fff001fef9d = t796;
    *(uint8_t*)0x7fff001fef9c = t797;
    *(uint8_t*)0x7fff001fef9b = t798;
    *(uint8_t*)0x7fff001fef9a = t799;
    *(uint8_t*)0x7fff001fef99 = t800;
    *(uint64_t*)0x7fff001fef98 = v11612;

    // 0x180185cd8: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11718;

    // 0x180185d15: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v11765;

    // 0x180185d4d: call r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5d;
    *(uint64_t*)0x7fff001fef68 = 0x180185d50;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;
```
