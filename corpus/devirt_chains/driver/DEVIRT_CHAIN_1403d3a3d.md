# Devirtualized pseudocode — chain driver_1403d3a3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3a3d` |
| seed | `0xd9d99efc4f330af5` |
| insns_emulated | `4000` |
| expected_insns | `1271` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1221 |
| raw mem_writes | 6597 |
| stmts after lifting | 7818 |
| constant-only writes before fold | 6804 |
| constant-only writes after fold  | 6804 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6080 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x58
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25aa0
```

## CSE common sub-expressions

```
    t1 = (v3238 + v2999)
    t2 = (v3253 - v3245)
    t3 = (v3064 + v3255)
    t4 = (v3255 + v3325)
    t5 = (v3581 - v2982)
    t6 = (v3583 - v3297)
    t7 = (v3599 + v3591)
    t8 = (v3601 + v3618)
    t9 = (v5937 ^ v5933)
   t10 = (v5939 * v5933)
   t11 = (v5950 >> 0x3c)
   t12 = (v5959 >> 0x20)
   t13 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t14 = (v5968 ^ v5946)
   t15 = (v5985 * v5933)
   t16 = (v5998 ^ v5996)
   t17 = (v6000 * v5996)
   t18 = (v6011 >> 0x3c)
   t19 = (v6020 >> 0x20)
   t20 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
   t21 = (v6029 ^ v6007)
   t22 = (v6036 * v5996)
   t23 = (v6043 ^ v5992)
   t24 = (v6054 ^ v6047)
   t25 = (v6065 ^ v6063)
   t26 = (v6069 * v6063)
   t27 = (v6080 >> 0x3c)
   t28 = (v6089 >> 0x20)
   t29 = (v6091 >> (zext<64>(extract<7:0>(v6082)) & 0x3f))
   t30 = (v6098 ^ v6076)
   t31 = (v6105 * v6063)
   t32 = (v6112 ^ v5992)
   t33 = (v6123 ^ v6116)
   t34 = (v6125 | v6056)
   t35 = concat(0x5cf4c0, ((v6200 == 1) ? 0x1 : 0x0))
   t36 = (v6206 ^ v6204)
   t37 = (v6210 * v6204)
   t38 = (v6221 >> 0x3c)
   t39 = (v6230 >> 0x20)
   t40 = (v6232 >> (zext<64>(extract<7:0>(v6223)) & 0x3f))
   t41 = (v6239 ^ v6217)
   t42 = (v6253 * v6204)
   t43 = (v6260 ^ v5992)
   t44 = concat(0x0, ((v6286 == 1) ? 0x1 : 0x0))
   t45 = (v6208 ^ v6292)
   t46 = (v6294 * v6292)
   t47 = (v6305 >> 0x3c)
   t48 = (v6314 >> 0x20)
   t49 = (v6316 >> (zext<64>(extract<7:0>(v6307)) & 0x3f))
   t50 = (v6323 ^ v6301)
   t51 = (v6339 * v6292)
   t52 = (v6346 ^ v5992)
   t53 = (v6402 + v6394)
   t54 = (v6707 >> 0x14)
   t55 = (v6723 - v6725)
   t56 = zext<?>(v6791)
   t57 = zext<?>(v6798)
   t58 = zext<?>(v6806)
   t59 = zext<?>(v6817)
   t60 = (v6825 >> 0x15)
   t61 = zext<?>(v6859)
   t62 = (v6725 >> 0x15)
   t63 = concat(0x0, (((~(v6884) & ~(v6888)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v6900)
   t65 = concat(0x0, (((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v6949)
   t67 = zext<?>(v6968)
   t68 = zext<?>(v6971)
   t69 = (v6980 << 0x15)
   t70 = (v6818 | v6990)
   t71 = (v7015 >> 0x29)
   t72 = zext<?>(v7053)
   t73 = zext<?>(v7061)
   t74 = (v7096 >> 0x2a)
   t75 = zext<?>(v7118)
   t76 = (v7127 >> 0x2a)
   t77 = concat(0x0, (((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v7178)
   t79 = concat(0x0, ((v7199 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v7203)
   t81 = zext<?>(v7206)
   t82 = zext<?>(v7214)
   t83 = zext<?>(v7232)
   t84 = concat(0x0, (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v7271)
   t86 = concat(0x0, ((v7292 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v7303)
   t88 = zext<?>(v7306)
   t89 = zext<?>(v7314)
   t90 = (v7378 & v6997)
   t91 = zext<?>(v7403)
   t92 = zext<?>(v7424)
   t93 = zext<?>(v7433)
   t94 = (v7442 << 0x2a)
   t95 = (v7380 | v7452)
   t96 = (v7466 >> 0x3f)
   t97 = (v7475 >> 0x3f)
   t98 = zext<?>(v7499)
   t99 = concat(0x0, extract<7:0>(v7499))
  t100 = (v7098 >> 0x3e)
  t101 = zext<?>(v7559)
  t102 = zext<?>(v7567)
  t103 = concat(0x0, (((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((v7199 == 1) ? 0x1 : 0x0) & v7175))
  t105 = zext<?>(v7594)
  t106 = concat(extract<63:8>(v7595), ((((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v7175)))
  t107 = zext<?>(v7604)
  t108 = concat(0x0, ((v7618 == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, (((v7618 == 1) ? 0x1 : 0x0) & ((((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v7175))))
  t110 = concat(0x0, ((((v7618 == 1) ? 0x1 : 0x0) & ((((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v7175))) | (((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, (((((v7618 == 1) ? 0x1 : 0x0) & ((((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v7175))) | (((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7499)))
  t112 = zext<?>(v7651)
  t113 = concat(extract<63:8>(v7595), (((~(v7661) & ~(v7665)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v7669)
  t115 = concat(extract<63:8>(v7670), (((v7292 == 1) ? 0x1 : 0x0) & v7268))
  t116 = zext<?>(v7679)
  t117 = concat(extract<63:8>(v7680), ((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) | (((v7292 == 1) ? 0x1 : 0x0) & v7268)))
  t118 = zext<?>(v7689)
  t119 = concat(extract<63:8>(v7670), ((v7703 == 1) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v7670), (((v7703 == 1) ? 0x1 : 0x0) & ((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) | (((v7292 == 1) ? 0x1 : 0x0) & v7268))))
  t121 = concat(extract<63:8>(v7670), ((((v7703 == 1) ? 0x1 : 0x0) & ((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) | (((v7292 == 1) ? 0x1 : 0x0) & v7268))) | (((~(v7661) & ~(v7665)) == 1) ? 0x1 : 0x0)))
  t122 = concat(extract<63:8>(v7595), 0x0)
  t123 = concat(extract<63:8>(v7690), 0x1)
  t124 = concat(extract<63:8>(v7690), 0x0)
  t125 = concat(extract<63:8>(v7690), (((((v7618 == 1) ? 0x1 : 0x0) & ((((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v7175))) | (((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7499)))
  t126 = concat(extract<63:8>(v7690), ((((((v7618 == 1) ? 0x1 : 0x0) & ((((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v7175))) | (((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7499)) ^ ((((v7703 == 1) ? 0x1 : 0x0) & ((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) | (((v7292 == 1) ? 0x1 : 0x0) & v7268))) | (((~(v7661) & ~(v7665)) == 1) ? 0x1 : 0x0))))
  t127 = zext<?>(v7801)
  t128 = (v7802 << 0x3f)
  t129 = ((extract<0:0>((v7459 >> 0x3f)) == 0) ? v7459 : (v7459 & (v7459 - 0x8000000000000000)))
  t130 = (v7812 - v7814)
  t131 = (v7816 + v7804)
  t132 = (v7974 - v7981)
  t133 = (v7983 - v7968)
  t134 = (v7999 + v7991)
  t135 = (v7968 + v7981)
  t136 = (v8017 + v8009)
  t137 = (v8788 - v8781)
  t138 = (v8825 - v8832)
  t139 = (v8842 + v8834)
  t140 = (v8962 & 0xffffffffffffff00)
  t141 = (v9094 + v6350)
  t142 = (v9134 + v9132)
  t143 = (v9539 * v9537)
  t144 = (v9545 >> 0x20)
  t145 = (v9554 >> 0x3c)
  t146 = (v9547 >> (zext<64>(extract<7:0>(v9556)) & 0x3f))
  t147 = (v9563 ^ v9541)
  t148 = (v9572 * v9537)
  t149 = (v9579 ^ v9533)
  t150 = (v9604 * v9583)
  t151 = -(v9606)
  t152 = (v9622 * v9583)
  t153 = (v9628 ^ v9533)
  t154 = (v9630 ^ v9624)
  t155 = (v9644 * v9583)
  t156 = (v9650 - v9646)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v2805)
  t242 = extract<55:48>(v2805)
  t243 = extract<47:40>(v2805)
  t244 = extract<39:32>(v2805)
  t245 = extract<31:24>(v2805)
  t246 = extract<23:16>(v2805)
  t247 = extract<15:8>(v2805)
  t248 = extract<63:56>(v2818)
  t249 = extract<55:48>(v2818)
  t250 = extract<47:40>(v2818)
  t251 = extract<39:32>(v2818)
  t252 = extract<31:24>(v2818)
  t253 = extract<23:16>(v2818)
  t254 = extract<15:8>(v2818)
  t255 = extract<63:56>(v2984)
  t256 = extract<55:48>(v2984)
  t257 = extract<47:40>(v2984)
  t258 = extract<39:32>(v2984)
  t259 = extract<31:24>(v2984)
  t260 = extract<23:16>(v2984)
  t261 = extract<15:8>(v2984)
  t262 = extract<63:56>(v2999)
  t263 = extract<55:48>(v2999)
  t264 = extract<47:40>(v2999)
  t265 = extract<39:32>(v2999)
  t266 = extract<31:24>(v2999)
  t267 = extract<23:16>(v2999)
  t268 = extract<15:8>(v2999)
  t269 = extract<63:56>(v3012)
  t270 = extract<55:48>(v3012)
  t271 = extract<47:40>(v3012)
  t272 = extract<39:32>(v3012)
  t273 = extract<31:24>(v3012)
  t274 = extract<23:16>(v3012)
  t275 = extract<15:8>(v3012)
  t276 = extract<63:56>(v3025)
  t277 = extract<55:48>(v3025)
  t278 = extract<47:40>(v3025)
  t279 = extract<39:32>(v3025)
  t280 = extract<31:24>(v3025)
  t281 = extract<23:16>(v3025)
  t282 = extract<15:8>(v3025)
  t283 = extract<63:56>(v3038)
  t284 = extract<55:48>(v3038)
  t285 = extract<47:40>(v3038)
  t286 = extract<39:32>(v3038)
  t287 = extract<31:24>(v3038)
  t288 = extract<23:16>(v3038)
  t289 = extract<15:8>(v3038)
  t290 = extract<63:56>(v3051)
  t291 = extract<55:48>(v3051)
  t292 = extract<47:40>(v3051)
  t293 = extract<39:32>(v3051)
  t294 = extract<31:24>(v3051)
  t295 = extract<23:16>(v3051)
  t296 = extract<15:8>(v3051)
  t297 = extract<63:56>(v3245)
  t298 = extract<55:48>(v3245)
  t299 = extract<47:40>(v3245)
  t300 = extract<39:32>(v3245)
  t301 = extract<31:24>(v3245)
  t302 = extract<23:16>(v3245)
  t303 = extract<15:8>(v3245)
  t304 = extract<63:56>(v3276)
  t305 = extract<55:48>(v3276)
  t306 = extract<47:40>(v3276)
  t307 = extract<39:32>(v3276)
  t308 = extract<31:24>(v3276)
  t309 = extract<23:16>(v3276)
  t310 = extract<15:8>(v3276)
  t311 = (v6264 - v6271)
  t312 = extract<63:56>(v6350)
  t313 = extract<55:48>(v6350)
  t314 = extract<47:40>(v6350)
  t315 = extract<39:32>(v6350)
  t316 = extract<31:24>(v6350)
  t317 = extract<23:16>(v6350)
  t318 = extract<15:8>(v6350)
  t319 = extract<63:56>(v6727)
  t320 = extract<55:48>(v6727)
  t321 = extract<47:40>(v6727)
  t322 = extract<39:32>(v6727)
  t323 = extract<31:24>(v6727)
  t324 = extract<23:16>(v6727)
  t325 = extract<15:8>(v6727)
  t326 = extract<31:0>(v6705)
  t327 = (v6791 & 0x1fffff)
  t328 = extract<31:0>((v6725 + v6792))
  t329 = (v6806 & 0x1fffff)
  t330 = extract<31:0>(v6827)
  t331 = -(v6798)
  t332 = (v6900 - v6817)
  t333 = (v6859 + extract<31:0>(v6890))
  t334 = extract<31:0>((v6960 + v6868))
  t335 = (v6968 + extract<31:0>(v6923))
  t336 = extract<63:56>(v6997)
  t337 = extract<55:48>(v6997)
  t338 = extract<47:40>(v6997)
  t339 = extract<39:32>(v6997)
  t340 = extract<31:24>(v6997)
  t341 = extract<23:16>(v6997)
  t342 = extract<15:8>(v6997)
  t343 = (v6949 & 0x1fffff)
  t344 = (v6971 & 0x1fffff)
  t345 = extract<63:56>(v7100)
  t346 = extract<55:48>(v7100)
  t347 = extract<47:40>(v7100)
  t348 = extract<39:32>(v7100)
  t349 = extract<31:24>(v7100)
  t350 = extract<23:16>(v7100)
  t351 = extract<15:8>(v7100)
  t352 = extract<31:0>(v7100)
  t353 = extract<63:56>(v7129)
  t354 = extract<55:48>(v7129)
  t355 = extract<47:40>(v7129)
  t356 = extract<39:32>(v7129)
  t357 = extract<31:24>(v7129)
  t358 = extract<23:16>(v7129)
  t359 = extract<15:8>(v7129)
  t360 = -(v7053)
  t361 = (((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0)
  t362 = extract<31:0>(v7162)
  t363 = (((~(v6884) & ~(v6888)) == 1) ? 0x1 : 0x0)
  t364 = extract<31:0>(v6890)
  t365 = (extract<31:0>(v6827) + extract<31:0>(v6890))
  t366 = (v7178 & 0x1fffff)
  t367 = extract<31:0>(v7201)
  t368 = (v7203 & extract<31:0>(v6890))
  t369 = (v7206 | extract<31:0>(v7162))
  t370 = (v7232 - v7061)
  t371 = (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0)
  t372 = extract<31:0>(v7255)
  t373 = (((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0)
  t374 = extract<31:0>(v6923)
  t375 = (extract<31:0>(v6868) + extract<31:0>(v6923))
  t376 = (v7271 & 0x1fffff)
  t377 = ((v7292 == 1) ? 0x1 : 0x0)
  t378 = extract<31:0>(v7294)
  t379 = (v7303 & extract<31:0>(v6923))
  t380 = (v7306 | extract<31:0>(v7255))
  t381 = (v7118 + v7214)
  t382 = (extract<31:0>(v7422) + v7403)
  t383 = (v7424 + v7314)
  t384 = extract<63:56>(v7479)
  t385 = extract<55:48>(v7479)
  t386 = extract<47:40>(v7479)
  t387 = extract<39:32>(v7479)
  t388 = extract<31:24>(v7479)
  t389 = extract<23:16>(v7479)
  t390 = extract<15:8>(v7479)
  t391 = (extract<31:0>(v7468) ^ extract<31:0>(v7492))
  t392 = (v7403 & 0x1fffff)
  t393 = (v7433 & 0x1fffff)
  t394 = -(v7559)
  t395 = (v7214 + extract<31:0>(v7100))
  t396 = (v7604 & 0x1fffff)
  t397 = (v7651 - v7567)
  t398 = (v7314 + extract<31:0>(v7129))
  t399 = (v7689 & 0x1fffff)
  t400 = ((((((v7618 == 1) ? 0x1 : 0x0) & ((((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v7175))) | (((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7499)) ^ ((((v7703 == 1) ? 0x1 : 0x0) & ((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) | (((v7292 == 1) ? 0x1 : 0x0) & v7268))) | (((~(v7661) & ~(v7665)) == 1) ? 0x1 : 0x0)))
  t401 = zext<?>(v7800)
  t402 = extract<63:56>(v7919)
  t403 = extract<55:48>(v7919)
  t404 = extract<47:40>(v7919)
  t405 = extract<39:32>(v7919)
  t406 = extract<31:24>(v7919)
  t407 = extract<23:16>(v7919)
  t408 = extract<15:8>(v7919)
  t409 = extract<63:56>(v8049)
  t410 = extract<55:48>(v8049)
  t411 = extract<47:40>(v8049)
  t412 = extract<39:32>(v8049)
  t413 = extract<31:24>(v8049)
  t414 = extract<23:16>(v8049)
  t415 = extract<15:8>(v8049)
  t416 = extract<63:56>(v8709)
  t417 = extract<55:48>(v8709)
  t418 = extract<47:40>(v8709)
  t419 = extract<39:32>(v8709)
  t420 = extract<31:24>(v8709)
  t421 = extract<23:16>(v8709)
  t422 = extract<15:8>(v8709)
  t423 = extract<63:56>(v8722)
  t424 = extract<55:48>(v8722)
  t425 = extract<47:40>(v8722)
  t426 = extract<39:32>(v8722)
  t427 = extract<31:24>(v8722)
  t428 = extract<23:16>(v8722)
  t429 = extract<15:8>(v8722)
  t430 = extract<63:56>(v8856)
  t431 = extract<55:48>(v8856)
  t432 = extract<47:40>(v8856)
  t433 = extract<39:32>(v8856)
  t434 = extract<31:24>(v8856)
  t435 = extract<23:16>(v8856)
  t436 = extract<15:8>(v8856)
  t437 = extract<63:56>(v9411)
  t438 = extract<55:48>(v9411)
  t439 = extract<47:40>(v9411)
  t440 = extract<39:32>(v9411)
  t441 = extract<31:24>(v9411)
  t442 = extract<23:16>(v9411)
  t443 = extract<15:8>(v9411)
  t444 = extract<63:56>(v9419)
  t445 = extract<55:48>(v9419)
  t446 = extract<47:40>(v9419)
  t447 = extract<39:32>(v9419)
  t448 = extract<31:24>(v9419)
  t449 = extract<23:16>(v9419)
  t450 = extract<15:8>(v9419)
  t451 = extract<63:56>(v9451)
  t452 = extract<55:48>(v9451)
  t453 = extract<47:40>(v9451)
  t454 = extract<39:32>(v9451)
  t455 = extract<31:24>(v9451)
  t456 = extract<23:16>(v9451)
  t457 = extract<15:8>(v9451)
  t458 = extract<63:56>(v9449)
  t459 = extract<55:48>(v9449)
  t460 = extract<47:40>(v9449)
  t461 = extract<39:32>(v9449)
  t462 = extract<31:24>(v9449)
  t463 = extract<23:16>(v9449)
  t464 = extract<15:8>(v9449)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141abc18b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141171743: mov rbp, rsp
    rbp = v2770;

    // 0x14117174d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141171758: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141171764: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14117176d: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141171775: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1411717b7: mov rdi, rsi
    rdi = v2891;

    // 0x1411717c4: mov rax, rdx
    rax = v2897;

    // 0x1411717e7: mov r11, rdi
    r11 = v2893;

    // 0x1411717f5: add rcx, rsi
    rcx = v2955;

    // 0x1411717f8: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x141171800: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14117180f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141171817: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141171826: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141171835: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141171844: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141171850: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14117185f: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14117189d: add rdi, rax
    rdi = v3114;

    // 0x1411718ae: mov rdx, r10
    rdx = v3130;

    // 0x1411718b1: xor rdx, rax
    rdx = v3132;

    // 0x1411718b8: mov rcx, rdx
    rcx = v3143;

    // 0x1411718bf: mov rsi, rdx
    rsi = v3143;

    // 0x1411718cc: mov r11, rsi
    r11 = v3172;

    // 0x1411718d9: mov rsi, r10
    rsi = v3130;

    // 0x1411718dc: xor rsi, rdx
    rsi = v3181;

    // 0x1411718e3: mov rcx, rsi
    rcx = v3192;

    // 0x1411718ea: mov r14, rsi
    r14 = v3192;

    // 0x1411718f1: shr r14, cl
    r14 = v3207;

    // 0x14117190c: add rax, r8
    rax = t1;

    // 0x141171919: sub rbx, rax
    rbx = t2;

    // 0x14117191c: mov rdx, rax
    rdx = v3245;

    // 0x141171926: add r15, rbx
    r15 = t3;

    // 0x14117193d: mov rax, r13
    rax = v2982;

    // 0x141171951: add rbx, rax
    rbx = t4;

    // 0x141171977: mov r15, r10
    r15 = v3130;

    // 0x14117197a: xor r15, r14
    r15 = v3361;

    // 0x141171981: mov rcx, r15
    rcx = v3383;

    // 0x14117198f: mov r12, r15
    r12 = v3383;

    // 0x1411719ce: xor r10, rax
    r10 = v3482;

    // 0x1411719d5: mov rcx, r10
    rcx = v3491;

    // 0x1411719dc: mov r15, r10
    r15 = v3491;

    // 0x141171a1c: mov rcx, rdx
    rcx = v3263;

    // 0x141171a1f: sub rcx, r13
    rcx = t5;

    // 0x141171a22: sub rcx, rsi
    rcx = t6;

    // 0x141171a2f: add rax, rcx
    rax = t7;

    // 0x141171a38: imul rbx, r8
    rbx = v3327;

    // 0x141171a3c: add rax, rbx
    rax = t8;

    // 0x141171a3f: mov rdx, qword ptr [rbp - 8]
    rdx = v2893;

    // 0x141171a59: mov r10, rcx
    r10 = v3653;

    // 0x141171a6a: mov rdi, rbx
    rdi = v3670;

    // 0x141171a70: sub rdi, rax
    rdi = v3680;

    // 0x141171a83: mov rcx, r13
    rcx = v2982;

    // 0x141171a86: add rsi, rax
    rsi = v3706;

    // 0x141171a8d: add rsi, r15
    rsi = v3716;

    // 0x141171a9d: mov r12, qword ptr [rbp - 0x10]
    r12 = v2831;

    // 0x141171aab: mov rdi, r11
    rdi = v3749;

    // 0x141171ace: mov rdi, rcx
    rdi = v3714;

    // 0x141171ae4: imul r13, r8
    r13 = v3769;

    // 0x141171aef: mov r10, rdx
    r10 = v3630;

    // 0x141171af5: sub rbx, r15
    rbx = v3840;

    // 0x141171b05: mov r13, qword ptr [rbp - 0x20]
    r13 = v3653;

    // 0x141171b44: sub rsi, rax
    rsi = v3923;

    // 0x141171b47: sub rsi, r15
    rsi = v3931;

    // 0x141171b5a: mov r12, rdi
    r12 = v3794;

    // 0x141171b64: add r14, r15
    r14 = v3957;

    // 0x141171b67: add r14, rax
    r14 = v3978;

    // 0x141171b6e: mov r15, rcx
    r15 = v3889;

    // 0x141171b71: add r14, rbx
    r14 = v3986;

    // 0x141171b91: imul rsi, r8
    rsi = v4027;

    // 0x141171bc2: mov rdi, r10
    rdi = v3838;

    // 0x141171bc9: lea rax, [rbx + rcx]
    rax = v4041;

    // 0x141171bcd: mov r8, qword ptr [rbp - 0x10]
    r8 = v2831;

    // 0x141171bee: mov r10, rdx
    r10 = v4121;

    // 0x141171c1e: mov r11, r13
    r11 = v3866;

    // 0x141171c25: sub rdx, rsi
    rdx = v4167;

    // 0x141171c35: add rbx, rcx
    rbx = v4093;

    // 0x141171c38: add rbx, rsi
    rbx = v4199;

    // 0x141171c3b: mov r13, r15
    r13 = v3998;

    // 0x141171c42: add rbx, rax
    rbx = v4207;

    // 0x141171c7a: add rbx, rax
    rbx = v4242;

    // 0x141171c9a: mov r8, qword ptr [rbp - 0x80]
    r8 = v2997;

    // 0x141171c9e: mov rax, r8
    rax = v4315;

    // 0x141171cb9: mov rdi, rax
    rdi = v4332;

    // 0x141171cbc: mov rsi, rdx
    rsi = v4333;

    // 0x141171cea: add rax, rdi
    rax = v4337;

    // 0x141171cf9: lea rcx, [rax + rsi]
    rcx = v4400;

    // 0x141171d00: add rsi, rsi
    rsi = v4404;

    // 0x141171d03: mov r8, rcx
    r8 = v4402;

    // 0x141171d06: sub rcx, rsi
    rcx = v4402;

    // 0x141171d0c: mov r10, rax
    r10 = v4384;

    // 0x141171d2f: mov rdx, r8
    rdx = v4454;

    // 0x141171d63: mov rax, qword ptr [rbp - 0xd0]
    rax = v3306;

    // 0x141171d6d: sub rax, r15
    rax = v4574;

    // 0x141171d80: add rbx, r15
    rbx = v4600;

    // 0x141171d97: add rax, rcx
    rax = v4618;

    // 0x141171dab: mov r12, qword ptr [rbp - 0x70]
    r12 = v3893;

    // 0x141171daf: mov rsi, r12
    rsi = v4659;

    // 0x141171db2: xor rsi, rax
    rsi = v4657;

    // 0x141171db9: mov rcx, rsi
    rcx = v4670;

    // 0x141171dc0: mov rdx, rsi
    rdx = v4670;

    // 0x141171dd7: mov r8, r12
    r8 = v4659;

    // 0x141171dda: xor r8, rsi
    r8 = v4706;

    // 0x141171de1: mov rcx, r8
    rcx = v4717;

    // 0x141171de8: mov r10, r8
    r10 = v4717;

    // 0x141171e07: mov rsi, r12
    rsi = v4659;

    // 0x141171e0a: xor rsi, rax
    rsi = v4761;

    // 0x141171e11: mov rcx, rsi
    rcx = v4772;

    // 0x141171e18: mov rbx, rsi
    rbx = v4772;

    // 0x141171e43: mov rsi, r12
    rsi = v4659;

    // 0x141171e46: xor rsi, rax
    rsi = v4828;

    // 0x141171e4d: mov rcx, rsi
    rcx = v4839;

    // 0x141171e54: mov rbx, rsi
    rbx = v4839;

    // 0x141171e9f: mov rbx, r12
    rbx = v4659;

    // 0x141171ea2: xor rbx, r8
    rbx = v4939;

    // 0x141171ea9: mov rcx, rbx
    rcx = v4950;

    // 0x141171eb0: mov r15, rbx
    r15 = v4950;

    // 0x141171ee4: mov rbx, rdx
    rbx = v5018;

    // 0x141171ef1: mov r8, rcx
    r8 = v5016;

    // 0x141171ef4: mov r10, rcx
    r10 = v5016;

    // 0x141171ef7: xor r8, rdi
    r8 = v5022;

    // 0x141171efe: mov rcx, r8
    rcx = v5035;

    // 0x141171f05: mov rdx, r8
    rdx = v5035;

    // 0x141171f11: mov r11, rbx
    r11 = v5064;

    // 0x141171f2c: mov rdi, r10
    rdi = v5026;

    // 0x141171f2f: xor rdi, rsi
    rdi = v5095;

    // 0x141171f36: mov rcx, rdi
    rcx = v5106;

    // 0x141171f3d: mov r8, rdi
    r8 = v5106;

    // 0x141171f68: mov rbx, r10
    rbx = v5026;

    // 0x141171f72: xor rbx, r8
    rbx = v5162;

    // 0x141171f79: mov rcx, rbx
    rcx = v5184;

    // 0x141171f80: mov rdi, rbx
    rdi = v5184;

    // 0x141171f9e: mov rbx, r10
    rbx = v5026;

    // 0x141171fa1: xor rbx, r8
    rbx = v5231;

    // 0x141171fa8: mov rcx, rbx
    rcx = v5242;

    // 0x141171faf: mov r15, rbx
    r15 = v5242;

    // 0x141171fe4: mov r12, r9
    r12 = v2833;

    // 0x141171fea: mov r8, qword ptr [rbp - 8]
    r8 = v2893;

    // 0x141171fff: sub rdx, rax
    rdx = v5342;

    // 0x141172013: mov r9, r8
    r9 = v5372;

    // 0x141172020: mov r10, qword ptr [rbp - 0x38]
    r10 = v3130;

    // 0x141172024: xor r10, rsi
    r10 = v5381;

    // 0x14117202b: mov rcx, r10
    rcx = v5392;

    // 0x141172032: mov r8, r10
    r8 = v5392;

    // 0x141172059: add rdx, rax
    rdx = v5314;

    // 0x14117205c: mov rax, r8
    rax = v5457;

    // 0x14117205f: sub rax, rdx
    rax = v5483;

    // 0x141172073: add r11, rdx
    r11 = v5475;

    // 0x141172080: mov r15, qword ptr [rbp - 0x80]
    r15 = v2997;

    // 0x141172084: mov rsi, r15
    rsi = v5517;

    // 0x141172087: xor rsi, rdx
    rsi = v5515;

    // 0x14117208e: mov rcx, rsi
    rcx = v5528;

    // 0x141172095: mov rax, rsi
    rax = v5528;

    // 0x1411720a9: mov r8, r15
    r8 = v5517;

    // 0x1411720ac: xor r8, rdi
    r8 = v5557;

    // 0x1411720b3: mov rcx, r8
    rcx = v5568;

    // 0x1411720ba: mov r9, r8
    r9 = v5568;

    // 0x1411720ec: mov rdi, r15
    rdi = v5517;

    // 0x1411720ef: xor rdi, rsi
    rdi = v5635;

    // 0x1411720f6: mov rcx, rdi
    rcx = v5646;

    // 0x1411720fd: mov r8, rdi
    r8 = v5646;

    // 0x141172104: shr r8, cl
    r8 = v5661;

    // 0x14117211e: mov r9, qword ptr [rbp - 0x20]
    r9 = v3653;

    // 0x141172132: sub rdi, r11
    rdi = v5713;

    // 0x141172140: mov r10, rdi
    r10 = v5736;

    // 0x141172153: mov rdi, r15
    rdi = v5517;

    // 0x141172156: xor rdi, rsi
    rdi = v5751;

    // 0x14117215d: mov rcx, rdi
    rcx = v5762;

    // 0x141172164: mov r8, rdi
    r8 = v5762;

    // 0x14117218e: mov r9, rsi
    r9 = v5833;

    // 0x14117219b: xor r15, rdi
    r15 = v5837;

    // 0x1411721a2: mov rcx, r15
    rcx = v5846;

    // 0x1411721a9: mov rsi, r15
    rsi = v5846;

    // 0x1411721b9: mov rbx, r9
    rbx = v5877;

    // 0x1411721ca: sub rsi, r11
    rsi = v5908;

    // 0x1411721cd: mov rax, r10
    rax = v5740;

    // 0x1411721d0: sub rsi, r10
    rsi = v5915;

    // 0x1411721dd: mov r15, qword ptr [rbp - 0x28]
    r15 = v3038;

    // 0x1411721e1: mov r8, r15
    r8 = v5935;

    // 0x1411721e4: xor r8, rdi
    r8 = t9;

    // 0x1411721e7: imul r8, rdi
    r8 = t10;

    // 0x1411721eb: mov rcx, r8
    rcx = v5946;

    // 0x1411721ee: shr rcx, 0x3c
    rcx = t11;

    // 0x1411721f2: mov rdx, r8
    rdx = v5946;

    // 0x1411721f5: shr rdx, 0x20
    rdx = t12;

    // 0x1411721f9: shr rdx, cl
    rdx = t13;

    // 0x141172209: xor rdx, r8
    rdx = t14;

    // 0x14117220c: imul rdx, rdi
    rdx = t15;

    // 0x14117221a: mov rdi, r15
    rdi = v5935;

    // 0x14117221d: xor rdi, rsi
    rdi = t16;

    // 0x141172220: imul rdi, rsi
    rdi = t17;

    // 0x141172224: mov rcx, rdi
    rcx = v6007;

    // 0x141172227: shr rcx, 0x3c
    rcx = t18;

    // 0x14117222b: mov r9, rdi
    r9 = v6007;

    // 0x14117222e: shr r9, 0x20
    r9 = t19;

    // 0x141172232: shr r9, cl
    r9 = t20;

    // 0x141172235: xor r9, rdi
    r9 = t21;

    // 0x141172238: imul r9, rsi
    r9 = t22;

    // 0x14117223c: xor r9, rdx
    r9 = t23;

    // 0x141172249: xor r8, r9
    r8 = t24;

    // 0x141172256: mov rdi, r15
    rdi = v5935;

    // 0x141172259: mov r14, r15
    r14 = v5935;

    // 0x14117225c: xor rdi, rsi
    rdi = t25;

    // 0x14117225f: imul rdi, rsi
    rdi = t26;

    // 0x141172263: mov rcx, rdi
    rcx = v6076;

    // 0x141172266: shr rcx, 0x3c
    rcx = t27;

    // 0x14117226a: mov r9, rdi
    r9 = v6076;

    // 0x14117226d: shr r9, 0x20
    r9 = t28;

    // 0x141172271: shr r9, cl
    r9 = t29;

    // 0x141172274: xor r9, rdi
    r9 = t30;

    // 0x141172277: imul r9, rsi
    r9 = t31;

    // 0x14117227b: xor r9, rdx
    r9 = t32;

    // 0x141172288: xor rcx, r9
    rcx = t33;

    // 0x1411722a0: mov r15, rax
    r15 = v5923;

    // 0x1411722a3: add rsi, r11
    rsi = v5507;

    // 0x1411722b0: sub rdi, rsi
    rdi = v6168;

    // 0x1411722bf: or rcx, r8
    rcx = t34;

    // 0x1411722c2: sete bl
    rbx = t35;

    // 0x1411722cf: mov r9, r14
    r9 = v6067;

    // 0x1411722d2: mov rax, r14
    rax = v6067;

    // 0x1411722d5: xor r9, r8
    r9 = t36;

    // 0x1411722d8: imul r9, r8
    r9 = t37;

    // 0x1411722dc: mov rcx, r9
    rcx = v6217;

    // 0x1411722df: shr rcx, 0x3c
    rcx = t38;

    // 0x1411722e3: mov r14, r9
    r14 = v6217;

    // 0x1411722e6: shr r14, 0x20
    r14 = t39;

    // 0x1411722ea: shr r14, cl
    r14 = t40;

    // 0x1411722f0: xor r14, r9
    r14 = t41;

    // 0x1411722f3: imul r14, r8
    r14 = t42;

    // 0x1411722f7: xor r14, rdx
    r14 = t43;

    // 0x14117230a: sete r8b
    r8 = t44;

    // 0x14117230e: mov r14, r8
    r14 = v6288;

    // 0x14117231b: xor rax, r8
    rax = t45;

    // 0x14117231e: imul rax, r8
    rax = t46;

    // 0x141172322: mov rcx, rax
    rcx = v6301;

    // 0x141172325: shr rcx, 0x3c
    rcx = t47;

    // 0x141172329: mov r13, rax
    r13 = v6301;

    // 0x14117232c: shr r13, 0x20
    r13 = t48;

    // 0x141172330: shr r13, cl
    r13 = t49;

    // 0x141172339: xor r13, rax
    r13 = t50;

    // 0x14117233c: imul r13, r8
    r13 = t51;

    // 0x141172340: xor r13, rdx
    r13 = t52;

    // 0x14117234a: mov rcx, r13
    rcx = v6350;

    // 0x14117234d: sub rcx, r11
    rcx = v6368;

    // 0x141172350: sub rcx, r15
    rcx = v6370;

    // 0x141172353: sub rcx, r10
    rcx = v6378;

    // 0x141172356: sub rcx, rdi
    rcx = v6386;

    // 0x141172363: add rax, rcx
    rax = t53;

    // 0x141172366: add rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x14117236d: add rsi, rdi
    rsi = v6412;

    // 0x14117237d: mov rsi, rcx
    rsi = v6430;

    // 0x141172390: mov r9, qword ptr [rbp - 0x70]
    r9 = v3893;

    // 0x141172394: mov rdx, r9
    rdx = v6460;

    // 0x1411723a2: add rsi, rax
    rsi = v6438;

    // 0x1411723a9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x1411723b0: sub rdi, rdx
    rdi = v6505;

    // 0x1411723b3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5064;

    // 0x1411723ba: mov rsi, r8
    rsi = v6515;

    // 0x1411723c1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5026;

    // 0x1411723c8: sub rcx, rdx
    rcx = v6523;

    // 0x1411723cf: sub rcx, rsi
    rcx = v6525;

    // 0x1411723d2: sub rdi, rsi
    rdi = v6507;

    // 0x1411723d5: mov rdx, rcx
    rdx = v6535;

    // 0x1411723dd: add rax, rdx
    rax = v6553;

    // 0x1411723e0: sub rdi, rdx
    rdi = v6543;

    // 0x1411723e3: sub rcx, rdx
    rcx = v6535;

    // 0x1411723e6: mov rdx, qword ptr [rbp - 8]
    rdx = v5877;

    // 0x1411723ea: or rdx, qword ptr [rbp - 0x30]
    rdx = v5723;

    // 0x1411723f5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5428;

    // 0x1411723f9: or rsi, rdx
    rsi = v6583;

    // 0x141172403: mov rdx, rdi
    rdx = v6565;

    // 0x14117240a: add rax, rdx
    rax = v6623;

    // 0x14117240d: sub rcx, rdx
    rcx = v6573;

    // 0x141172410: sub rdi, rdx
    rdi = v6565;

    // 0x141172418: add rax, rcx
    rax = v6651;

    // 0x14117241b: mov rdx, rdi
    rdx = v6643;

    // 0x14117241e: sub rdx, rcx
    rdx = v6663;

    // 0x141172425: add rdx, rax
    rdx = v6655;

    // 0x14117242f: mov rcx, r9
    rcx = v6460;

    // 0x141172436: mov r14, qword ptr [rbp - 0x110]
    r14 = v3012;

    // 0x14117243d: mov rax, r14
    rax = v6705;

    // 0x141172440: shr rax, 0x14
    rax = t54;

    // 0x141172446: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2818;

    // 0x14117244a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3038;

    // 0x14117244e: sub rcx, rsi
    rcx = t55;

    // 0x141172463: mov rcx, r9
    rcx = v6460;

    // 0x141172475: lea edx, [r9 + r14]
    rdx = t56;

    // 0x141172479: mov r15, r9
    r15 = v6460;

    // 0x14117247c: mov r8d, edx
    r8 = t56;

    // 0x14117247f: and r8d, r12d
    r8 = t57;

    // 0x141172482: lea r9d, [rsi + rdx]
    r9 = t58;

    // 0x141172486: sub r9d, r11d
    r9 = t58;

    // 0x141172489: and r9d, r12d
    r9 = t59;

    // 0x14117248c: mov rcx, r14
    rcx = v6705;

    // 0x14117248f: shr rcx, 0x15
    rcx = t60;

    // 0x141172493: mov rdi, r15
    rdi = v6794;

    // 0x1411724a2: add edi, ecx
    rdi = t61;

    // 0x1411724a4: shr rsi, 0x15
    rsi = t62;

    // 0x1411724ad: seta bl
    rbx = t63;

    // 0x1411724b0: sub edx, r11d
    rdx = t56;

    // 0x1411724b3: and edx, r12d
    rdx = t64;

    // 0x1411724bc: seta r13b
    r13 = t65;

    // 0x1411724ce: add edi, ebx
    rdi = t66;

    // 0x1411724d0: mov r12d, edi
    r12 = t66;

    // 0x1411724d3: sub edi, eax
    rdi = t66;

    // 0x1411724d5: lea r8d, [rdi + rsi]
    r8 = t67;

    // 0x1411724d9: add r8d, r13d
    r8 = t68;

    // 0x1411724dc: sub r8d, r10d
    r8 = t68;

    // 0x1411724df: mov edx, r8d
    rdx = t68;

    // 0x1411724e2: shl r8, 0x15
    r8 = t69;

    // 0x1411724e6: or r9, r8
    r9 = t70;

    // 0x1411724ed: mov r10, r14
    r10 = v6705;

    // 0x1411724f0: shr r10, 0x29
    r10 = t71;

    // 0x1411724f4: mov r8, r15
    r8 = v6794;

    // 0x141172508: and r12d, r10d
    r12 = t72;

    // 0x14117250b: and edx, r10d
    rdx = t73;

    // 0x14117250e: mov r8, r15
    r8 = v6794;

    // 0x141172528: mov r9, r14
    r9 = v6705;

    // 0x14117252b: mov r10, r14
    r10 = v6705;

    // 0x14117252e: shr r9, 0x2a
    r9 = t74;

    // 0x141172539: add r8d, r9d
    r8 = t75;

    // 0x14117253c: mov r9, qword ptr [rbp - 0x28]
    r9 = v3038;

    // 0x141172540: shr r9, 0x2a
    r9 = t76;

    // 0x141172552: seta r9b
    r9 = t77;

    // 0x141172563: add ecx, ebx
    rcx = t78;

    // 0x14117256e: sete r14b
    r14 = t79;

    // 0x141172572: mov r11d, r14d
    r11 = t80;

    // 0x141172575: and r11d, ebx
    r11 = t81;

    // 0x141172578: or r11d, r9d
    r11 = t82;

    // 0x14117257e: sub edi, ecx
    rdi = t66;

    // 0x141172580: and edi, r15d
    rdi = t83;

    // 0x141172587: seta bl
    rbx = t84;

    // 0x141172594: add esi, r13d
    rsi = t85;

    // 0x14117259f: sete dl
    rdx = t86;

    // 0x1411725a8: mov esi, edx
    rsi = t87;

    // 0x1411725aa: and esi, r13d
    rsi = t88;

    // 0x1411725ad: or esi, ebx
    rsi = t89;

    // 0x1411725d7: and rdx, qword ptr [rbp - 0x78]
    rdx = t90;

    // 0x1411725e2: add r8d, r11d
    r8 = t91;

    // 0x1411725e5: mov r12d, r8d
    r12 = t91;

    // 0x1411725e8: sub r8d, dword ptr [rbp - 0x50]
    r8 = t91;

    // 0x1411725ec: mov rax, qword ptr [rbp - 0xb0]
    rax = v7129;

    // 0x1411725f3: add eax, r8d
    rax = t92;

    // 0x1411725f6: add eax, esi
    rax = t93;

    // 0x1411725f8: sub eax, edi
    rax = t93;

    // 0x1411725fa: mov ebx, eax
    rbx = t93;

    // 0x1411725fc: shl rax, 0x2a
    rax = t94;

    // 0x141172600: or rdx, rax
    rdx = t95;

    // 0x141172603: mov rax, r10
    rax = v7098;

    // 0x141172606: shr rax, 0x3f
    rax = t96;

    // 0x14117260a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3038;

    // 0x14117260e: mov r13, qword ptr [rbp - 0x58]
    r13 = v6746;

    // 0x141172612: lea r9, [rcx + r13]
    r9 = v7475;

    // 0x14117261a: shr rcx, 0x3f
    rcx = t97;

    // 0x14117261e: xor eax, ecx
    rax = t98;

    // 0x141172620: mov r13, qword ptr [rbp - 0x70]
    r13 = v3893;

    // 0x141172624: mov rcx, r13
    rcx = v7507;

    // 0x14117262b: xor cl, al
    rcx = t99;

    // 0x14117262d: mov rax, r13
    rax = v7507;

    // 0x141172634: shr r10, 0x3e
    r10 = t100;

    // 0x14117263b: xor r10b, cl
    r10 = t99;

    // 0x14117263e: mov r9, r10
    r9 = v7548;

    // 0x141172646: and r12d, eax
    r12 = t101;

    // 0x141172649: and ebx, eax
    rbx = t102;

    // 0x141172658: seta r10b
    r10 = t103;

    // 0x14117265c: and r14b, byte ptr [rbp - 0x98]
    r14 = t104;

    // 0x141172663: mov eax, dword ptr [rbp - 0x9c]
    rax = t105;

    // 0x141172669: or al, r14b
    rax = t106;

    // 0x14117266c: add r11d, dword ptr [rbp - 0xe0]
    r11 = t107;

    // 0x14117267a: sete cl
    rcx = t108;

    // 0x14117267d: and cl, al
    rcx = t109;

    // 0x14117267f: or cl, r10b
    rcx = t110;

    // 0x141172682: xor cl, r9b
    rcx = t111;

    // 0x141172685: sub r8d, edi
    r8 = t91;

    // 0x141172688: and r8d, r13d
    r8 = t112;

    // 0x14117268e: seta al
    rax = t113;

    // 0x141172691: mov ebx, dword ptr [rbp - 0xa4]
    rbx = t114;

    // 0x141172697: and bl, byte ptr [rbp - 0xa0]
    rbx = t115;

    // 0x14117269d: mov r9d, dword ptr [rbp - 0x14]
    r9 = t116;

    // 0x1411726a1: or r9b, bl
    r9 = t117;

    // 0x1411726a4: add esi, dword ptr [rbp - 0xb0]
    rsi = t118;

    // 0x1411726b0: sete bl
    rbx = t119;

    // 0x1411726b3: and bl, r9b
    rbx = t120;

    // 0x1411726b6: or bl, al
    rbx = t121;

    // 0x1411726bb: seta al
    rax = t122;

    // 0x1411726d7: sete sil
    rsi = t123;

    // 0x1411726db: and sil, r8b
    rsi = t124;

    // 0x1411726de: or sil, al
    rsi = t124;

    // 0x1411726e1: xor sil, cl
    rsi = t125;

    // 0x1411726e4: xor sil, bl
    rsi = t126;

    // 0x1411726e7: movzx eax, sil
    rax = t127;

    // 0x1411726eb: shl rax, 0x3f
    rax = t128;

    // 0x1411726ef: btr rdx, 0x3f
    rdx = t129;

    // 0x1411726f4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7479;

    // 0x1411726f8: sub rdx, rsi
    rdx = t130;

    // 0x1411726fb: add rdx, rax
    rdx = t131;

    // 0x1411726fe: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6727;

    // 0x141172702: sub rcx, qword ptr [rbp - 0x58]
    rcx = v7832;

    // 0x14117270b: add rsi, rdx
    rsi = v7814;

    // 0x14117270e: mov r9, rsi
    r9 = v7846;

    // 0x141172711: sub rcx, rdx
    rcx = v7834;

    // 0x141172714: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5723;

    // 0x141172718: mov r14, rdx
    r14 = v7864;

    // 0x14117271b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6178;

    // 0x14117271f: or r14, rdi
    r14 = v7868;

    // 0x141172722: mov rsi, qword ptr [rbp - 8]
    rsi = v5877;

    // 0x141172726: or rsi, qword ptr [rbp - 0x38]
    rsi = v5428;

    // 0x14117272a: mov r8, qword ptr [rbp - 0x60]
    r8 = v6332;

    // 0x14117272e: or r14, r8
    r14 = v7886;

    // 0x141172731: mov rax, rsi
    rax = v7879;

    // 0x141172738: or rax, r14
    rax = v7888;

    // 0x14117273f: add rcx, r9
    rcx = v7854;

    // 0x141172750: or rcx, qword ptr [rbp - 0x160]
    rcx = v2861;

    // 0x141172757: or rcx, rdx
    rcx = v7947;

    // 0x14117275a: or rcx, rsi
    rcx = v7954;

    // 0x14117275d: imul rcx, qword ptr [rbp - 0x150]
    rcx = v3276;

    // 0x141172776: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3245;

    // 0x14117277d: sub rax, rsi
    rax = t132;

    // 0x141172780: sub rax, rcx
    rax = t133;

    // 0x14117278d: add rdx, rax
    rdx = t134;

    // 0x141172790: add rcx, rsi
    rcx = t135;

    // 0x14117279d: add rax, rcx
    rax = t136;

    // 0x1411727a0: or r8, rdi
    r8 = v7868;

    // 0x1411727ab: add rax, rdx
    rax = v8019;

    // 0x1411727b2: mov r10, qword ptr [rbp - 0x70]
    r10 = v3893;

    // 0x1411727b9: mov rax, qword ptr [rbp - 0x168]
    rax = v2925;

    // 0x1411727d9: mov rcx, r10
    rcx = v8068;

    // 0x1411727e0: mov rdi, rax
    rdi = v8072;

    // 0x141172818: or rsi, r15
    rsi = v8216;

    // 0x14117285c: mov r11, qword ptr [rbp - 0x128]
    r11 = v4349;

    // 0x1411728a4: or rsi, r10
    rsi = v8434;

    // 0x1411728a7: mov rax, qword ptr [rbp - 8]
    rax = v7879;

    // 0x1411728ab: or rax, qword ptr [rbp - 0x10]
    rax = v5324;

    // 0x1411728af: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5064;

    // 0x1411728b6: or r14, rcx
    r14 = v8466;

    // 0x1411728b9: or r14, rax
    r14 = v8459;

    // 0x1411728bc: mov r15, qword ptr [rbp - 0x180]
    r15 = v2984;

    // 0x1411728c3: sub r15, rsi
    r15 = v8482;

    // 0x1411728ca: add r15, rsi
    r15 = v8450;

    // 0x1411728cd: mov r8, qword ptr [rbp - 0x30]
    r8 = v5723;

    // 0x1411728d1: or r8, rcx
    r8 = v8466;

    // 0x1411728d4: or r8, rax
    r8 = v8459;

    // 0x1411728d7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2997;

    // 0x1411728db: mov rax, qword ptr [rbp - 0x158]
    rax = v3557;

    // 0x1411728e2: sub rsi, rax
    rsi = v8520;

    // 0x1411728e9: mov r13, qword ptr [rbp - 0x118]
    r13 = v4554;

    // 0x1411728f0: sub r13, rax
    r13 = v8536;

    // 0x1411728f3: sub r13, r8
    r13 = v8538;

    // 0x1411728f6: add r8, rax
    r8 = v8522;

    // 0x1411728f9: mov r10, qword ptr [rbp - 0x50]
    r10 = v8027;

    // 0x141172901: add r13, r8
    r13 = v8554;

    // 0x14117290d: mov r8, rax
    r8 = v8522;

    // 0x14117292a: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4221;

    // 0x141172931: mov r12, qword ptr [rbp - 0x120]
    r12 = v4638;

    // 0x141172943: or rsi, r8
    rsi = v8587;

    // 0x14117294d: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x141172954: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6486;

    // 0x14117295c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6677;

    // 0x141172968: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7919;

    // 0x141172971: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8049;

    // 0x14117299b: or rsi, rax
    rsi = v8765;

    // 0x14117299e: mov rax, qword ptr [rbp - 0x178]
    rax = v2999;

    // 0x1411729a5: sub rax, rsi
    rax = t137;

    // 0x1411729ac: add rax, rsi
    rax = v8781;

    // 0x1411729c1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5318;

    // 0x1411729cb: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3025;

    // 0x1411729d2: sub rax, rsi
    rax = t138;

    // 0x1411729df: add rdx, rax
    rdx = t139;

    // 0x1411729e6: add rdx, rsi
    rdx = v8832;

    // 0x1411729fe: mov r10, qword ptr [rbp - 0x190]
    r10 = v3051;

    // 0x141172a05: mov rax, r10
    rax = v8884;

    // 0x141172a08: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5026;

    // 0x141172a0f: sub rax, r11
    rax = v8886;

    // 0x141172a32: add r11, rcx
    r11 = v8910;

    // 0x141172a35: sub rsi, r11
    rsi = v8877;

    // 0x141172a45: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5324;

    // 0x141172a4d: add rcx, r9
    rcx = v8942;

    // 0x141172a50: sub rax, rcx
    rax = v8890;

    // 0x141172a53: mov rsi, r10
    rsi = v8884;

    // 0x141172a56: and rsi, 0xffffffffffffff00
    rsi = t140;

    // 0x141172a5d: sub rsi, r11
    rsi = v8964;

    // 0x141172a60: add rsi, qword ptr [rbp - 0x28]
    rsi = v8971;

    // 0x141172a64: sub rsi, r9
    rsi = v8979;

    // 0x141172a67: add r9, r11
    r9 = v8914;

    // 0x141172a6a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6603;

    // 0x141172a75: sub rsi, rcx
    rsi = v8987;

    // 0x141172a78: sub rax, rcx
    rax = v8954;

    // 0x141172a7b: add r9, rcx
    r9 = v9005;

    // 0x141172a7e: mov r14, qword ptr [rbp - 0x20]
    r14 = v6178;

    // 0x141172a86: sub rax, rsi
    rax = v9017;

    // 0x141172a89: add r9, rsi
    r9 = v9035;

    // 0x141172a8c: mov r11, qword ptr [rbp - 0x60]
    r11 = v6332;

    // 0x141172a94: add r9, rax
    r9 = v9057;

    // 0x141172ab0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3306;

    // 0x141172ab7: mov r8, qword ptr [rbp - 0x130]
    r8 = v4895;

    // 0x141172ac4: add rcx, qword ptr [rbp - 0x100]
    rcx = t141;

    // 0x141172acb: mov r9, qword ptr [rbp - 0x38]
    r9 = v5428;

    // 0x141172ad3: sub rcx, rax
    rcx = v9110;

    // 0x141172ad6: mov rsi, rcx
    rsi = v9124;

    // 0x141172ae3: add rcx, rsi
    rcx = t142;

    // 0x141172ae6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x141172aed: mov r10, qword ptr [rbp - 0x148]
    r10 = v3794;

    // 0x141172afa: add rsi, rax
    rsi = v9156;

    // 0x141172b0e: add rax, rcx
    rax = v9174;

    // 0x141172b23: add rax, rdi
    rax = v9205;

    // 0x141172b2a: sub rdi, rax
    rdi = v8906;

    // 0x141172b37: add rcx, rdi
    rcx = v9227;

    // 0x141172b3e: sub rdi, rcx
    rdi = v9219;

    // 0x141172b4b: add rsi, rdi
    rsi = v9249;

    // 0x141172b56: sub rdi, rsi
    rdi = v9241;

    // 0x141172b63: add r8, rdi
    r8 = v9271;

    // 0x141172b6a: sub rdi, r8
    rdi = v9263;

    // 0x141172b77: add r9, rdi
    r9 = v9293;

    // 0x141172b7e: add rdx, r10
    rdx = v9146;

    // 0x141172b81: add rdx, rax
    rdx = v9307;

    // 0x141172b84: add rdx, rcx
    rdx = v9315;

    // 0x141172b87: add rdx, rsi
    rdx = v9323;

    // 0x141172b8a: add rdx, r8
    rdx = v9331;

    // 0x141172b8d: add rdx, r9
    rdx = v9339;

    // 0x141172ba8: pop rbp
    rbp = v2057;

    // 0x1404188df: mov rsp, r12
    rsp = v8681;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8696;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8709;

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
    rsi = v8722;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8496;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8568;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8802;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8856;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9061;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9405;

    // 0x14014ff7b: mov rax, rcx
    rax = v9399;

    // 0x14014ff88: mov r10, rsi
    r10 = v9533;

    // 0x14014ff8b: imul r10, r8
    r10 = t143;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9541;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t144;

    // 0x14014ff96: mov rcx, r10
    rcx = v9541;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t145;

    // 0x14014ff9d: shr rbx, cl
    rbx = t146;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9455;

    // 0x14014ffa3: xor rbx, r10
    rbx = t147;

    // 0x14014ffa6: imul rbx, r8
    rbx = t148;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t149;

    // 0x14014ffb1: or rax, r9
    rax = v9429;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t150;

    // 0x14014ffc9: neg rcx
    rcx = t151;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t152;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t153;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t154;

    // 0x14014fff8: imul rdx, rbx
    rdx = t155;

    // 0x140150003: sub r9, rdx
    r9 = t156;

    // 0x140150006: mov rdx, rax
    rdx = v9597;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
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

    // 0x1403d3a54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141abc19c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141abc1ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141171742: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141171751: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x52;
    *(uint8_t*)0x7fff001fed5e = 0x25;
    *(uint8_t*)0x7fff001fed5d = 0x2c;
    *(uint8_t*)0x7fff001fed5c = 0x23;
    *(uint8_t*)0x7fff001fed5b = 0xe8;
    *(uint8_t*)0x7fff001fed5a = 0x1c;
    *(uint8_t*)0x7fff001fed59 = 0x9b;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x14117175d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t241;
    *(uint8_t*)0x7fff001fedae = t242;
    *(uint8_t*)0x7fff001fedad = t243;
    *(uint8_t*)0x7fff001fedac = t244;
    *(uint8_t*)0x7fff001fedab = t245;
    *(uint8_t*)0x7fff001fedaa = t246;
    *(uint8_t*)0x7fff001feda9 = t247;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141171769: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t248;
    *(uint8_t*)0x7fff001fedf6 = t249;
    *(uint8_t*)0x7fff001fedf5 = t250;
    *(uint8_t*)0x7fff001fedf4 = t251;
    *(uint8_t*)0x7fff001fedf3 = t252;
    *(uint8_t*)0x7fff001fedf2 = t253;
    *(uint8_t*)0x7fff001fedf1 = t254;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x141171796: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf1511c511f948383;

    // 0x14117179d: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2861;

    // 0x1411717b0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf1511c511f948384;

    // 0x1411717dc: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v2925;

    // 0x1411717ea: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2893;

    // 0x1411717f1: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x141171808: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t255;
    *(uint8_t*)0x7fff001fecb6 = t256;
    *(uint8_t*)0x7fff001fecb5 = t257;
    *(uint8_t*)0x7fff001fecb4 = t258;
    *(uint8_t*)0x7fff001fecb3 = t259;
    *(uint8_t*)0x7fff001fecb2 = t260;
    *(uint8_t*)0x7fff001fecb1 = t261;
    *(uint64_t*)0x7fff001fecb0 = v2984;

    // 0x14117181f: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t262;
    *(uint8_t*)0x7fff001fecbe = t263;
    *(uint8_t*)0x7fff001fecbd = t264;
    *(uint8_t*)0x7fff001fecbc = t265;
    *(uint8_t*)0x7fff001fecbb = t266;
    *(uint8_t*)0x7fff001fecba = t267;
    *(uint8_t*)0x7fff001fecb9 = t268;
    *(uint64_t*)0x7fff001fecb8 = v2999;

    // 0x14117182e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t269;
    *(uint8_t*)0x7fff001fed26 = t270;
    *(uint8_t*)0x7fff001fed25 = t271;
    *(uint8_t*)0x7fff001fed24 = t272;
    *(uint8_t*)0x7fff001fed23 = t273;
    *(uint8_t*)0x7fff001fed22 = t274;
    *(uint8_t*)0x7fff001fed21 = t275;
    *(uint64_t*)0x7fff001fed20 = v3012;

    // 0x14117183d: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t276;
    *(uint8_t*)0x7fff001fecae = t277;
    *(uint8_t*)0x7fff001fecad = t278;
    *(uint8_t*)0x7fff001fecac = t279;
    *(uint8_t*)0x7fff001fecab = t280;
    *(uint8_t*)0x7fff001fecaa = t281;
    *(uint8_t*)0x7fff001feca9 = t282;
    *(uint64_t*)0x7fff001feca8 = v3025;

    // 0x14117184c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t283;
    *(uint8_t*)0x7fff001fee0e = t284;
    *(uint8_t*)0x7fff001fee0d = t285;
    *(uint8_t*)0x7fff001fee0c = t286;
    *(uint8_t*)0x7fff001fee0b = t287;
    *(uint8_t*)0x7fff001fee0a = t288;
    *(uint8_t*)0x7fff001fee09 = t289;
    *(uint64_t*)0x7fff001fee08 = v3038;

    // 0x141171858: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t290;
    *(uint8_t*)0x7fff001feca6 = t291;
    *(uint8_t*)0x7fff001feca5 = t292;
    *(uint8_t*)0x7fff001feca4 = t293;
    *(uint8_t*)0x7fff001feca3 = t294;
    *(uint8_t*)0x7fff001feca2 = t295;
    *(uint8_t*)0x7fff001feca1 = t296;
    *(uint64_t*)0x7fff001feca0 = v3051;

    // 0x141171871: mov byte ptr [rax + rcx], sil
    *(uint8_t*)0x7fff001ff027 = 0x0;

    // 0x141171875: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2997;

    // 0x14117191f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t297;
    *(uint8_t*)0x7fff001fecf6 = t298;
    *(uint8_t*)0x7fff001fecf5 = t299;
    *(uint8_t*)0x7fff001fecf4 = t300;
    *(uint8_t*)0x7fff001fecf3 = t301;
    *(uint8_t*)0x7fff001fecf2 = t302;
    *(uint8_t*)0x7fff001fecf1 = t303;
    *(uint64_t*)0x7fff001fecf0 = v3245;

    // 0x141171929: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t304;
    *(uint8_t*)0x7fff001fece6 = t305;
    *(uint8_t*)0x7fff001fece5 = t306;
    *(uint8_t*)0x7fff001fece4 = t307;
    *(uint8_t*)0x7fff001fece3 = t308;
    *(uint8_t*)0x7fff001fece2 = t309;
    *(uint8_t*)0x7fff001fece1 = t310;
    *(uint64_t*)0x7fff001fece0 = v3276;

    // 0x141171943: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xfe;
    *(uint8_t*)0x7fff001fed63 = 0xbf;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xc2;
    *(uint64_t*)0x7fff001fed60 = v3306;

    // 0x141171963: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141171973: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3130;

    // 0x141171988: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1411719a3: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3221;

    // 0x1411719b1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411719c1: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1411719fc: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141171a0d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3557;

    // 0x141171a19: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x141171a53: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xc85324aeda7763be;

    // 0x141171a5c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3653;

    // 0x141171b19: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x8bb9acb4d0da7e54;

    // 0x141171b2d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3893;

    // 0x141171b5d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3794;

    // 0x141171c45: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x8f;
    *(uint8_t*)0x7fff001fecfe = 0xc6;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0x9a;
    *(uint8_t*)0x7fff001fecfb = 0x7e;
    *(uint8_t*)0x7fff001fecfa = 0x7f;
    *(uint8_t*)0x7fff001fecf9 = 0xc5;
    *(uint64_t*)0x7fff001fecf8 = v4221;

    // 0x141171cc5: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4349;

    // 0x141171d38: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141171d41: cmp edx, 0xd3b06cf
    *(bytes<0>*)<sym> = 0x0;

    // 0x141171d5c: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x95;
    *(uint8_t*)0x7fff001fed1e = 0x37;
    *(uint8_t*)0x7fff001fed1d = 0x66;
    *(uint8_t*)0x7fff001fed1c = 0x91;
    *(uint8_t*)0x7fff001fed1b = 0xa7;
    *(uint8_t*)0x7fff001fed1a = 0x60;
    *(uint8_t*)0x7fff001fed19 = 0xd9;
    *(uint64_t*)0x7fff001fed18 = v4554;

    // 0x141171d9a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v4638;

    // 0x141171e78: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x8a;
    *(uint8_t*)0x7fff001fed06 = 0x73;
    *(uint8_t*)0x7fff001fed05 = 0x59;
    *(uint8_t*)0x7fff001fed04 = 0x7e;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x3f;
    *(uint8_t*)0x7fff001fed01 = 0x67;
    *(uint64_t*)0x7fff001fed00 = v4895;

    // 0x141171ed0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc1bd4a38771a4866;

    // 0x141171f14: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5064;

    // 0x141171f6b: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5026;

    // 0x141171ff1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5324;

    // 0x141172043: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5428;

    // 0x141172052: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0xae;
    *(uint8_t*)0x7fff001fed2e = 0x60;
    *(uint8_t*)0x7fff001fed2d = 0x11;
    *(uint8_t*)0x7fff001fed2c = 0xec;
    *(uint8_t*)0x7fff001fed2b = 0x6d;
    *(uint8_t*)0x7fff001fed2a = 0x35;
    *(uint8_t*)0x7fff001fed29 = 0x65;
    *(uint64_t*)0x7fff001fed28 = v5457;

    // 0x141172138: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5723;

    // 0x141172187: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5eade3cd8072cd86;

    // 0x1411721bc: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v5877;

    // 0x14117228f: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x24;
    *(uint8_t*)0x7fff001fed76 = 0x98;
    *(uint8_t*)0x7fff001fed75 = 0x4b;
    *(uint8_t*)0x7fff001fed74 = 0xb7;
    *(uint8_t*)0x7fff001fed73 = 0x5c;
    *(uint8_t*)0x7fff001fed72 = 0xf4;
    *(uint8_t*)0x7fff001fed71 = 0xc0;
    *(uint64_t*)0x7fff001fed70 = v5318;

    // 0x1411722b7: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6178;

    // 0x141172307: cmp r14, rcx
    *(bytes<0>*)<sym> = t311;

    // 0x141172343: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t312;
    *(uint8_t*)0x7fff001fed36 = t313;
    *(uint8_t*)0x7fff001fed35 = t314;
    *(uint8_t*)0x7fff001fed34 = t315;
    *(uint8_t*)0x7fff001fed33 = t316;
    *(uint8_t*)0x7fff001fed32 = t317;
    *(uint8_t*)0x7fff001fed31 = t318;
    *(uint64_t*)0x7fff001fed30 = v6350;

    // 0x141172384: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x24;
    *(uint8_t*)0x7fff001fed4e = 0x98;
    *(uint8_t*)0x7fff001fed4d = 0x4b;
    *(uint8_t*)0x7fff001fed4c = 0xb7;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0xf4;
    *(uint8_t*)0x7fff001fed49 = 0xc0;
    *(uint64_t*)0x7fff001fed48 = v6440;

    // 0x14117239a: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6332;

    // 0x1411723a5: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x7;
    *(uint8_t*)0x7fff001fedce = 0x67;
    *(uint8_t*)0x7fff001fedcd = 0xbc;
    *(uint8_t*)0x7fff001fedcc = 0xb4;
    *(uint8_t*)0x7fff001fedcb = 0x65;
    *(uint8_t*)0x7fff001fedca = 0x6e;
    *(uint8_t*)0x7fff001fedc9 = 0x11;
    *(uint64_t*)0x7fff001fedc8 = v6486;

    // 0x1411723ee: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6583;

    // 0x1411723fc: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6603;

    // 0x141172428: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6677;

    // 0x141172451: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t319;
    *(uint8_t*)0x7fff001fedf6 = t320;
    *(uint8_t*)0x7fff001fedf5 = t321;
    *(uint8_t*)0x7fff001fedf4 = t322;
    *(uint8_t*)0x7fff001fedf3 = t323;
    *(uint8_t*)0x7fff001fedf2 = t324;
    *(uint8_t*)0x7fff001fedf1 = t325;
    *(uint64_t*)0x7fff001fedf0 = v6727;

    // 0x141172459: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v6746;

    // 0x141172475: lea edx, [r9 + r14]
    *(bytes<0>*)<sym> = t326;

    // 0x14117247f: and r8d, r12d
    *(bytes<0>*)<sym> = t327;

    // 0x141172482: lea r9d, [rsi + rdx]
    *(bytes<0>*)<sym> = t328;

    // 0x141172489: and r9d, r12d
    *(bytes<0>*)<sym> = t329;

    // 0x1411724a2: add edi, ecx
    *(bytes<0>*)<sym> = t330;

    // 0x1411724aa: cmp r10d, r8d
    *(bytes<0>*)<sym> = t331;

    // 0x1411724b3: and edx, r12d
    *(bytes<0>*)<sym> = t327;

    // 0x1411724b9: cmp edx, r9d
    *(bytes<0>*)<sym> = t332;

    // 0x1411724c3: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411724ca: mov dword ptr [rbp - 0x44], r10d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1411724ce: add edi, ebx
    *(bytes<0>*)<sym> = t333;

    // 0x1411724d5: lea r8d, [rdi + rsi]
    *(bytes<0>*)<sym> = t334;

    // 0x1411724d9: add r8d, r13d
    *(bytes<0>*)<sym> = t335;

    // 0x1411724e9: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t336;
    *(uint8_t*)0x7fff001fedbe = t337;
    *(uint8_t*)0x7fff001fedbd = t338;
    *(uint8_t*)0x7fff001fedbc = t339;
    *(uint8_t*)0x7fff001fedbb = t340;
    *(uint8_t*)0x7fff001fedba = t341;
    *(uint8_t*)0x7fff001fedb9 = t342;
    *(uint64_t*)0x7fff001fedb8 = v6997;

    // 0x1411724fe: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v7033;

    // 0x141172508: and r12d, r10d
    *(bytes<0>*)<sym> = t343;

    // 0x14117250b: and edx, r10d
    *(bytes<0>*)<sym> = t344;

    // 0x14117251b: mov dword ptr [rbp - 0xa8], r9d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141172532: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t345;
    *(uint8_t*)0x7fff001fed56 = t346;
    *(uint8_t*)0x7fff001fed55 = t347;
    *(uint8_t*)0x7fff001fed54 = t348;
    *(uint8_t*)0x7fff001fed53 = t349;
    *(uint8_t*)0x7fff001fed52 = t350;
    *(uint8_t*)0x7fff001fed51 = t351;
    *(uint64_t*)0x7fff001fed50 = v7100;

    // 0x141172539: add r8d, r9d
    *(bytes<0>*)<sym> = t352;

    // 0x141172544: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t353;
    *(uint8_t*)0x7fff001fed86 = t354;
    *(uint8_t*)0x7fff001fed85 = t355;
    *(uint8_t*)0x7fff001fed84 = t356;
    *(uint8_t*)0x7fff001fed83 = t357;
    *(uint8_t*)0x7fff001fed82 = t358;
    *(uint8_t*)0x7fff001fed81 = t359;
    *(uint64_t*)0x7fff001fed80 = v7129;

    // 0x14117254e: cmp dword ptr [rbp - 0x14], r12d
    *(bytes<0>*)<sym> = t360;

    // 0x141172556: mov dword ptr [rbp - 0x9c], r9d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t361;
    *(uint32_t*)0x7fff001fed94 = t362;

    // 0x14117255d: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t363;
    *(uint32_t*)0x7fff001fed98 = t364;

    // 0x141172563: add ecx, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x141172568: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t366;

    // 0x141172572: mov r11d, r14d
    *(bytes<0>*)<sym> = t367;

    // 0x141172575: and r11d, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x141172578: or r11d, r9d
    *(bytes<0>*)<sym> = t369;

    // 0x141172580: and edi, r15d
    *(bytes<0>*)<sym> = t343;

    // 0x141172585: cmp edi, edx
    *(bytes<0>*)<sym> = t370;

    // 0x14117258a: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = t371;
    *(uint32_t*)0x7fff001fee1c = t372;

    // 0x14117258d: mov dword ptr [rbp - 0xa0], r13d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t373;
    *(uint32_t*)0x7fff001fed90 = t374;

    // 0x141172594: add esi, r13d
    *(bytes<0>*)<sym> = t375;

    // 0x141172599: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t376;

    // 0x1411725a2: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t377;
    *(uint32_t*)0x7fff001fed8c = t378;

    // 0x1411725a8: mov esi, edx
    *(bytes<0>*)<sym> = t378;

    // 0x1411725aa: and esi, r13d
    *(bytes<0>*)<sym> = t379;

    // 0x1411725ad: or esi, ebx
    *(bytes<0>*)<sym> = t380;

    // 0x1411725b1: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411725b7: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1411725c4: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411725e2: add r8d, r11d
    *(bytes<0>*)<sym> = t381;

    // 0x1411725f3: add eax, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x1411725f6: add eax, esi
    *(bytes<0>*)<sym> = t383;

    // 0x141172616: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t384;
    *(uint8_t*)0x7fff001fedbe = t385;
    *(uint8_t*)0x7fff001fedbd = t386;
    *(uint8_t*)0x7fff001fedbc = t387;
    *(uint8_t*)0x7fff001fedbb = t388;
    *(uint8_t*)0x7fff001fedba = t389;
    *(uint8_t*)0x7fff001fedb9 = t390;
    *(uint64_t*)0x7fff001fedb8 = v7479;

    // 0x14117261e: xor eax, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x141172646: and r12d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x141172649: and ebx, eax
    *(bytes<0>*)<sym> = t393;

    // 0x141172651: cmp dword ptr [rbp - 0xa8], r12d
    *(bytes<0>*)<sym> = t394;

    // 0x141172663: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t362;

    // 0x14117266c: add r11d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t395;

    // 0x141172673: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t396;

    // 0x141172688: and r8d, r13d
    *(bytes<0>*)<sym> = t392;

    // 0x14117268b: cmp r8d, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x141172691: mov ebx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t378;

    // 0x14117269d: mov r9d, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t372;

    // 0x1411726a4: add esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t398;

    // 0x1411726aa: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t399;

    // 0x1411726b8: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411726d1: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411726e7: movzx eax, sil
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x141172734: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7879;

    // 0x141172742: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t402;
    *(uint8_t*)0x7fff001fedf6 = t403;
    *(uint8_t*)0x7fff001fedf5 = t404;
    *(uint8_t*)0x7fff001fedf4 = t405;
    *(uint8_t*)0x7fff001fedf3 = t406;
    *(uint8_t*)0x7fff001fedf2 = t407;
    *(uint8_t*)0x7fff001fedf1 = t408;
    *(uint64_t*)0x7fff001fedf0 = v7919;

    // 0x1411727a3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8027;

    // 0x1411727ae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t409;
    *(uint8_t*)0x7fff001fedde = t410;
    *(uint8_t*)0x7fff001feddd = t411;
    *(uint8_t*)0x7fff001feddc = t412;
    *(uint8_t*)0x7fff001feddb = t413;
    *(uint8_t*)0x7fff001fedda = t414;
    *(uint8_t*)0x7fff001fedd9 = t415;
    *(uint64_t*)0x7fff001fedd8 = v8049;

    // 0x1411727f6: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411727ff: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141172832: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14117283f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141172852: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x141172868: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8341;

    // 0x141172877: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3e80000;

    // 0x14117291a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x58;

    // 0x141172938: mov qword ptr [r11 + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8632;

    // 0x14117294a: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141172958: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x7;
    *(uint8_t*)0x7fff001fee46 = 0x67;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0xb4;
    *(uint8_t*)0x7fff001fee43 = 0x65;
    *(uint8_t*)0x7fff001fee42 = 0x6e;
    *(uint8_t*)0x7fff001fee41 = 0x11;
    *(uint64_t*)0x7fff001fee40 = v8683;

    // 0x141172963: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8696;

    // 0x14117296c: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
    *(uint64_t*)0x7fff001fee70 = v8709;

    // 0x141172975: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t423;
    *(uint8_t*)0x7fff001feece = t424;
    *(uint8_t*)0x7fff001feecd = t425;
    *(uint8_t*)0x7fff001feecc = t426;
    *(uint8_t*)0x7fff001feecb = t427;
    *(uint8_t*)0x7fff001feeca = t428;
    *(uint8_t*)0x7fff001feec9 = t429;
    *(uint64_t*)0x7fff001feec8 = v8722;

    // 0x14117297d: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8496;

    // 0x141172985: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8568;

    // 0x1411729af: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8802;

    // 0x1411729e9: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t430;
    *(uint8_t*)0x7fff001fef96 = t431;
    *(uint8_t*)0x7fff001fef95 = t432;
    *(uint8_t*)0x7fff001fef94 = t433;
    *(uint8_t*)0x7fff001fef93 = t434;
    *(uint8_t*)0x7fff001fef92 = t435;
    *(uint8_t*)0x7fff001fef91 = t436;
    *(uint64_t*)0x7fff001fef90 = v8856;

    // 0x141172a97: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9061;

    // 0x141172b11: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9186;

    // 0x1404188e2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x1404188e7;

    // 0x1404188ef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x1404188f3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t437;
    *(uint8_t*)0x7fff001feff6 = t438;
    *(uint8_t*)0x7fff001feff5 = t439;
    *(uint8_t*)0x7fff001feff4 = t440;
    *(uint8_t*)0x7fff001feff3 = t441;
    *(uint8_t*)0x7fff001feff2 = t442;
    *(uint8_t*)0x7fff001feff1 = t443;
    *(uint64_t*)0x7fff001feff0 = v9411;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t444;
    *(uint8_t*)0x7fff001fefee = t445;
    *(uint8_t*)0x7fff001fefed = t446;
    *(uint8_t*)0x7fff001fefec = t447;
    *(uint8_t*)0x7fff001fefeb = t448;
    *(uint8_t*)0x7fff001fefea = t449;
    *(uint8_t*)0x7fff001fefe9 = t450;
    *(uint64_t*)0x7fff001fefe8 = v9419;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t451;
    *(uint8_t*)0x7fff001fefe6 = t452;
    *(uint8_t*)0x7fff001fefe5 = t453;
    *(uint8_t*)0x7fff001fefe4 = t454;
    *(uint8_t*)0x7fff001fefe3 = t455;
    *(uint8_t*)0x7fff001fefe2 = t456;
    *(uint8_t*)0x7fff001fefe1 = t457;
    *(uint64_t*)0x7fff001fefe0 = v9451;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t458;
    *(uint8_t*)0x7fff001fefde = t459;
    *(uint8_t*)0x7fff001fefdd = t460;
    *(uint8_t*)0x7fff001fefdc = t461;
    *(uint8_t*)0x7fff001fefdb = t462;
    *(uint8_t*)0x7fff001fefda = t463;
    *(uint8_t*)0x7fff001fefd9 = t464;
    *(uint64_t*)0x7fff001fefd8 = v9449;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25a9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
