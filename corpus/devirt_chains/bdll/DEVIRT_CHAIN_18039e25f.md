# Devirtualized pseudocode — chain bdll_18039e25f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039e25f` |
| seed | `0xc3a560683d599369` |
| insns_emulated | `3520` |
| expected_insns | `1043` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4976ce79217e4ba1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1020 |
| raw mem_writes | 6046 |
| stmts after lifting | 2460 |
| constant-only writes before fold | 1361 |
| constant-only writes after fold  | 1361 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 791 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xf783b493d074adda
   rdx = 0xc793c81e29d86140
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0x4976ce79217e4ba3
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2818)
    t2 = (v2845 - v2824)
    t3 = (v2855 + v2847)
    t4 = (v2824 + v2818)
    t5 = (v2975 - v2968)
    t6 = (v2985 + v2977)
    t7 = (v2968 + v2818)
    t8 = (v3037 - v3030)
    t9 = (v3047 + v3039)
   t10 = (v3030 + v3007)
   t11 = (v3086 - v3079)
   t12 = (v3096 + v3088)
   t13 = (v3079 + v3007)
   t14 = (v2837 - v3139)
   t15 = (v3165 + v3157)
   t16 = (v3139 + v3007)
   t17 = (v3215 - v2835)
   t18 = (v3208 + v3230)
   t19 = (v3246 + v3238)
   t20 = (v3265 - v3007)
   t21 = (v3267 - v3258)
   t22 = (v3336 + v3275)
   t23 = (v3228 + v3408)
   t24 = (v3258 + v3230)
   t25 = (v3660 - v3408)
   t26 = (v3676 + v3668)
   t27 = (v3714 ^ v3712)
   t28 = (v3718 * v3712)
   t29 = (v3729 >> 0x3c)
   t30 = (v3738 >> 0x20)
   t31 = (v3740 >> (zext<64>(extract<7:0>(v3731)) & 0x3f))
   t32 = (v3747 ^ v3725)
   t33 = (v3762 * v3712)
   t34 = (v3775 ^ v3773)
   t35 = (v3777 * v3773)
   t36 = (v3788 >> 0x3c)
   t37 = (v3797 >> 0x20)
   t38 = (v3799 >> (zext<64>(extract<7:0>(v3790)) & 0x3f))
   t39 = (v3806 ^ v3784)
   t40 = (v3822 ^ v3820)
   t41 = (v3824 * v3820)
   t42 = (v3835 >> 0x3c)
   t43 = (v3844 >> 0x20)
   t44 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
   t45 = (v3813 * v3773)
   t46 = (v3853 ^ v3831)
   t47 = (v3864 * v3820)
   t48 = (v3769 ^ v3860)
   t49 = (v3897 + v3879)
   t50 = (v3871 ^ v3860)
   t51 = concat(extract<63:8>(v3879), ((v3922 == 1) ? 0x1 : 0x0))
   t52 = (v3932 ^ v3930)
   t53 = (v3947 * v3930)
   t54 = (v3958 >> 0x3c)
   t55 = (v3967 >> 0x20)
   t56 = (v3969 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
   t57 = (v3976 ^ v3954)
   t58 = (v3983 * v3930)
   t59 = (v3990 ^ v3860)
   t60 = concat(0x0, ((v4016 == 1) ? 0x1 : 0x0))
   t61 = (v4141 ^ v4139)
   t62 = (v4143 * v4139)
   t63 = (v4154 >> 0x3c)
   t64 = (v4163 >> 0x20)
   t65 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t66 = (v4172 ^ v4150)
   t67 = (v4188 * v4139)
   t68 = (v4195 ^ v3860)
   t69 = zext<?>(v4206)
   t70 = concat(extract<63:8>(v4207), (((v4016 == 1) ? 0x1 : 0x0) & ((v3922 == 1) ? 0x1 : 0x0)))
   t71 = concat(0x0, ((v4231 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4235)
   t73 = zext<?>(v4352)
   t74 = zext<?>(v4362)
   t75 = (v3899 * v4363)
   t76 = (v4715 - v4381)
   t77 = (v4725 + v4717)
   t78 = (v4978 - v4801)
   t79 = (v5168 - v4801)
   t80 = (v5175 - v4992)
   t81 = (v5191 + v5183)
   t82 = (v5205 + v4801)
   t83 = (v5237 - v5229)
   t84 = (v5344 - v4801)
   t85 = (v5346 - v4992)
   t86 = (v5418 + v5370)
   t87 = (v5796 - v4801)
   t88 = (v5823 - v4992)
   t89 = (v5863 + v5855)
   t90 = (v4801 + v5805)
   t91 = (v5873 + v5205)
   t92 = (v5905 + v5897)
   t93 = (v5949 * v4363)
   t94 = (v5955 + v5951)
   t95 = (v5988 + v5980)
   t96 = (v5980 - v6000)
   t97 = (v6034 + v6015)
   t98 = -(v6072)
   t99 = (v6086 * v6072)
  t100 = (v6088 - v6082)
  t101 = (v6072 + v6106)
  t102 = -(v6106)
  t103 = (v6177 - v6179)
  t104 = (v6193 * v6179)
  t105 = (v6195 - v6189)
  t106 = (v6179 + v6211)
  t107 = -(v6211)
  t108 = -(v6258)
  t109 = (v6274 * v6258)
  t110 = (v6276 - v6270)
  t111 = (v6258 + v6292)
  t112 = -(v6292)
  t113 = (v6339 * v6341)
  t114 = (v6466 + v3007)
  t115 = (v6468 + v6480)
  t116 = concat(0x4ed671, (0xb9 - extract<7:0>(v6487)))
  t117 = zext<?>(v6518)
  t118 = concat(extract<63:8>(v6516), (v4351 & ((v4231 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x4ed6, (zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0)))))
  t120 = zext<?>(v6539)
  t121 = concat(extract<63:8>(v6540), (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v6487)))
  t122 = concat(0x0, (0xc2 - (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v6487))))
  t123 = concat(0x0, ((v3922 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((v3922 == 1) ? 0x1 : 0x0) & ((v4231 == 1) ? 0x1 : 0x0)))
  t125 = zext<?>(v6593)
  t126 = zext<?>(v6598)
  t127 = (v6487 >> 0x8)
  t128 = (v6626 - v6617)
  t129 = (v6633 * v6599)
  t130 = (v6641 + v6617)
  t131 = (v6677 - v6653)
  t132 = concat(0x0, (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v6487)))
  t133 = concat(0xf9d6051a5096f4, (0x9b - (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v6487))))
  t134 = concat(0x509600, (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v6487)))
  t135 = concat(0xf9d6051a509600, (0x76 - (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v6487))))
  t136 = zext<?>(v6928)
  t137 = concat(extract<63:16>(v6929), (zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))) * 0x9a))
  t138 = zext<?>(v6935)
  t139 = concat(extract<63:8>(v6936), (extract<7:0>((zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63))
  t140 = concat(extract<63:8>(v6540), 0x68)
  t141 = concat(extract<63:8>(v6540), (0x68 - (extract<7:0>((zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63)))
  t142 = concat(0x0, (extract<7:0>((zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63))
  t143 = concat(0x0, (0xa1 - (extract<7:0>((zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63)))
  t144 = concat(0x0, (0xaf - (extract<7:0>((zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63)))
  t145 = (v7076 + v3879)
  t146 = concat(0x0, (0x62 - extract<7:0>(v7084)))
  t147 = concat(0x0, extract<7:0>(v7084))
  t148 = concat(0x4d62fd, (0x5f - extract<7:0>(v7084)))
  t149 = (v7084 >> 0x8)
  t150 = (v7205 - v7198)
  t151 = (v7247 - v7235)
  t152 = (v7270 - v7235)
  t153 = -(v7306)
  t154 = (v7316 - v6691)
  t155 = (v7346 + v7338)
  t156 = concat(extract<63:8>(v7338), 0x0)
  t157 = concat(extract<63:8>(v7338), (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v6487)))
  t158 = (v7384 >> 0x30)
  t159 = (v7360 >> 0x20)
  t160 = (v7432 * v6599)
  t161 = (v7440 + v7416)
  t162 = (v7452 - v7444)
  t163 = -(v7476)
  t164 = (v7486 - v7468)
  t165 = (v7518 + v7510)
  t166 = concat(extract<63:8>(v7502), 0x0)
  t167 = concat(extract<63:8>(v7502), (extract<7:0>((zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63))
  t168 = (v7554 >> 0x30)
  t169 = (v7532 >> 0x20)
  t170 = concat(0x0, (0xa6 - extract<7:0>(v7084)))
  t171 = concat(0x500f4f, (0xad - extract<7:0>(v7084)))
  t172 = zext<?>(v7758)
  t173 = concat(extract<63:16>(v7759), 0x0)
  t174 = (v7801 >> 0x30)
  t175 = (v7793 >> 0x20)
  t176 = (v7833 * v4363)
  t177 = (v7851 + v7843)
  t178 = (v7875 + v7873)
  t179 = (v7835 + v4044)
  t180 = (v7897 + v6000)
  t181 = (v7937 + v7929)
  t182 = (v7939 + v5928)
  t183 = (v8167 * v8165)
  t184 = (v8173 >> 0x20)
  t185 = (v8182 >> 0x3c)
  t186 = (v8175 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t187 = (v8191 ^ v8169)
  t188 = (v8200 * v8165)
  t189 = (v8207 ^ v7987)
  t190 = (v8243 * v8211)
  t191 = (v8249 ^ v8245)
  t192 = extract<63:0>(bvsdiv(0x0, sext<?>(v8251)))
  t193 = extract<63:0>(bvsmod(0x0, sext<?>(v8251)))
  t194 = (v8275 * v8211)
  t195 = (v8281 ^ v8277)
  t196 = (v8290 >> (zext<64>(extract<7:0>(v8283)) & 0x3f))
  t197 = (v8272 + v8283)
  t198 = (v8301 * v8211)
  t199 = (v8307 ^ v8303)
  t200 = (v8316 - v8292)
  t201 = (v8292 + v8272)
  t202 = (((v8336 | v8340) == 1) ? v8299 : v8326)
  t203 = (((~(v8357) & ~(v8361)) == 1) ? v8309 : v8353)
  t204 = (v8365 * v8211)
  t205 = (v8371 ^ v7987)
  t206 = (v8384 ^ v8367)
  t207 = (v8398 * v8211)
  t208 = (v8404 - v8400)
  t209 = (v8251 * v8363)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2049)
  t239 = extract<55:48>(v2049)
  t240 = extract<47:40>(v2049)
  t241 = extract<39:32>(v2049)
  t242 = extract<31:24>(v2049)
  t243 = extract<23:16>(v2049)
  t244 = extract<15:8>(v2049)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2247)
  t267 = extract<55:48>(v2247)
  t268 = extract<47:40>(v2247)
  t269 = extract<39:32>(v2247)
  t270 = extract<31:24>(v2247)
  t271 = extract<23:16>(v2247)
  t272 = extract<15:8>(v2247)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v3009)
  t295 = extract<55:48>(v3009)
  t296 = extract<47:40>(v3009)
  t297 = extract<39:32>(v3009)
  t298 = extract<31:24>(v3009)
  t299 = extract<23:16>(v3009)
  t300 = extract<15:8>(v3009)
  t301 = extract<63:56>(v3118)
  t302 = extract<55:48>(v3118)
  t303 = extract<47:40>(v3118)
  t304 = extract<39:32>(v3118)
  t305 = extract<31:24>(v3118)
  t306 = extract<23:16>(v3118)
  t307 = extract<15:8>(v3118)
  t308 = extract<63:56>(v3187)
  t309 = extract<55:48>(v3187)
  t310 = extract<47:40>(v3187)
  t311 = extract<39:32>(v3187)
  t312 = extract<31:24>(v3187)
  t313 = extract<23:16>(v3187)
  t314 = extract<15:8>(v3187)
  t315 = extract<63:56>(v3007)
  t316 = extract<55:48>(v3007)
  t317 = extract<47:40>(v3007)
  t318 = extract<39:32>(v3007)
  t319 = extract<31:24>(v3007)
  t320 = extract<23:16>(v3007)
  t321 = extract<15:8>(v3007)
  t322 = extract<63:56>(v3412)
  t323 = extract<55:48>(v3412)
  t324 = extract<47:40>(v3412)
  t325 = extract<39:32>(v3412)
  t326 = extract<31:24>(v3412)
  t327 = extract<23:16>(v3412)
  t328 = extract<15:8>(v3412)
  t329 = extract<63:56>(v3879)
  t330 = extract<55:48>(v3879)
  t331 = extract<47:40>(v3879)
  t332 = extract<39:32>(v3879)
  t333 = extract<31:24>(v3879)
  t334 = extract<23:16>(v3879)
  t335 = extract<15:8>(v3879)
  t336 = (v3907 - v3914)
  t337 = ((v3922 == 1) ? 0x1 : 0x0)
  t338 = extract<63:56>(v3716)
  t339 = extract<55:48>(v3716)
  t340 = extract<47:40>(v3716)
  t341 = extract<39:32>(v3716)
  t342 = extract<31:24>(v3716)
  t343 = extract<23:16>(v3716)
  t344 = extract<15:8>(v3716)
  t345 = (v3994 - v4001)
  t346 = extract<63:56>(v4031)
  t347 = extract<55:48>(v4031)
  t348 = extract<47:40>(v4031)
  t349 = extract<39:32>(v4031)
  t350 = extract<31:24>(v4031)
  t351 = extract<23:16>(v4031)
  t352 = extract<15:8>(v4031)
  t353 = extract<63:56>(v4057)
  t354 = extract<55:48>(v4057)
  t355 = extract<47:40>(v4057)
  t356 = extract<39:32>(v4057)
  t357 = extract<31:24>(v4057)
  t358 = extract<23:16>(v4057)
  t359 = extract<15:8>(v4057)
  t360 = extract<63:56>(v4070)
  t361 = extract<55:48>(v4070)
  t362 = extract<47:40>(v4070)
  t363 = extract<39:32>(v4070)
  t364 = extract<31:24>(v4070)
  t365 = extract<23:16>(v4070)
  t366 = extract<15:8>(v4070)
  t367 = extract<63:56>(v4083)
  t368 = extract<55:48>(v4083)
  t369 = extract<47:40>(v4083)
  t370 = extract<39:32>(v4083)
  t371 = extract<31:24>(v4083)
  t372 = extract<23:16>(v4083)
  t373 = extract<15:8>(v4083)
  t374 = extract<31:0>(v4126)
  t375 = (v4199 - v4216)
  t376 = extract<31:0>(v4233)
  t377 = ((v4231 == 1) ? 0x1 : 0x0)
  t378 = (((v4016 == 1) ? 0x1 : 0x0) & ((v3922 == 1) ? 0x1 : 0x0))
  t379 = zext<?>(v4351)
  t380 = extract<31:24>(v4352)
  t381 = extract<23:16>(v4352)
  t382 = extract<15:8>(v4352)
  t383 = (v4352 & v4235)
  t384 = extract<63:56>(v4363)
  t385 = extract<55:48>(v4363)
  t386 = extract<47:40>(v4363)
  t387 = extract<39:32>(v4363)
  t388 = extract<31:24>(v4362)
  t389 = extract<23:16>(v4362)
  t390 = extract<15:8>(v4362)
  t391 = extract<63:56>(v5205)
  t392 = extract<55:48>(v5205)
  t393 = extract<47:40>(v5205)
  t394 = extract<39:32>(v5205)
  t395 = extract<31:24>(v5205)
  t396 = extract<23:16>(v5205)
  t397 = extract<15:8>(v5205)
  t398 = extract<63:56>(v4992)
  t399 = extract<55:48>(v4992)
  t400 = extract<47:40>(v4992)
  t401 = extract<39:32>(v4992)
  t402 = extract<31:24>(v4992)
  t403 = extract<23:16>(v4992)
  t404 = extract<15:8>(v4992)
  t405 = extract<63:56>(v5928)
  t406 = extract<55:48>(v5928)
  t407 = extract<47:40>(v5928)
  t408 = extract<39:32>(v5928)
  t409 = extract<31:24>(v5928)
  t410 = extract<23:16>(v5928)
  t411 = extract<15:8>(v5928)
  t412 = extract<63:56>(v6000)
  t413 = extract<55:48>(v6000)
  t414 = extract<47:40>(v6000)
  t415 = extract<39:32>(v6000)
  t416 = extract<31:24>(v6000)
  t417 = extract<23:16>(v6000)
  t418 = extract<15:8>(v6000)
  t419 = extract<63:56>(v6015)
  t420 = extract<55:48>(v6015)
  t421 = extract<47:40>(v6015)
  t422 = extract<39:32>(v6015)
  t423 = extract<31:24>(v6015)
  t424 = extract<23:16>(v6015)
  t425 = extract<15:8>(v6015)
  t426 = extract<63:56>(v5936)
  t427 = extract<55:48>(v5936)
  t428 = extract<47:40>(v5936)
  t429 = extract<39:32>(v5936)
  t430 = extract<31:24>(v5936)
  t431 = extract<23:16>(v5936)
  t432 = extract<15:8>(v5936)
  t433 = extract<63:56>(v6143)
  t434 = extract<55:48>(v6143)
  t435 = extract<47:40>(v6143)
  t436 = extract<39:32>(v6143)
  t437 = extract<31:24>(v6143)
  t438 = extract<23:16>(v6143)
  t439 = extract<15:8>(v6143)
  t440 = extract<63:56>(v6239)
  t441 = extract<55:48>(v6239)
  t442 = extract<47:40>(v6239)
  t443 = extract<39:32>(v6239)
  t444 = extract<31:24>(v6239)
  t445 = extract<23:16>(v6239)
  t446 = extract<15:8>(v6239)
  t447 = extract<63:56>(v6320)
  t448 = extract<55:48>(v6320)
  t449 = extract<47:40>(v6320)
  t450 = extract<39:32>(v6320)
  t451 = extract<31:24>(v6320)
  t452 = extract<23:16>(v6320)
  t453 = extract<15:8>(v6320)
  t454 = extract<63:56>(v6362)
  t455 = extract<55:48>(v6362)
  t456 = extract<47:40>(v6362)
  t457 = extract<39:32>(v6362)
  t458 = extract<31:24>(v6362)
  t459 = extract<23:16>(v6362)
  t460 = extract<15:8>(v6362)
  t461 = extract<31:0>(v6521)
  t462 = extract<31:0>(v6535)
  t463 = (((v3922 == 1) ? 0x1 : 0x0) & ((v4231 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v6592)
  t465 = (extract<31:0>(v6596) & v6593)
  t466 = extract<63:56>(v6599)
  t467 = extract<55:48>(v6599)
  t468 = extract<47:40>(v6599)
  t469 = extract<39:32>(v6599)
  t470 = extract<31:24>(v6598)
  t471 = extract<23:16>(v6598)
  t472 = extract<15:8>(v6598)
  t473 = (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v6487))) * zext<?>((v4351 & ((v4231 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v6487))
  t474 = extract<31:0>(v6931)
  t475 = extract<7:0>(v7386)
  t476 = extract<31:24>(v7360)
  t477 = extract<23:16>(v7360)
  t478 = extract<15:8>(v7360)
  t479 = extract<7:0>(v7360)
  t480 = extract<31:0>(v7360)
  t481 = extract<15:8>(v7404)
  t482 = extract<7:0>(v7404)
  t483 = extract<15:0>(v7404)
  t484 = extract<7:0>(v7556)
  t485 = extract<31:24>(v7532)
  t486 = extract<23:16>(v7532)
  t487 = extract<15:8>(v7532)
  t488 = extract<7:0>(v7532)
  t489 = extract<31:0>(v7532)
  t490 = extract<15:8>(v7574)
  t491 = extract<7:0>(v7574)
  t492 = extract<15:0>(v7574)
  t493 = extract<31:0>(v7750)
  t494 = extract<7:0>(v7803)
  t495 = extract<31:24>(v7793)
  t496 = extract<23:16>(v7793)
  t497 = extract<15:8>(v7793)
  t498 = extract<7:0>(v7793)
  t499 = extract<31:0>(v7793)
  t500 = extract<15:8>(v7821)
  t501 = extract<7:0>(v7821)
  t502 = extract<15:0>(v7821)
  t503 = extract<63:56>(v8003)
  t504 = extract<55:48>(v8003)
  t505 = extract<47:40>(v8003)
  t506 = extract<39:32>(v8003)
  t507 = extract<31:24>(v8003)
  t508 = extract<23:16>(v8003)
  t509 = extract<15:8>(v8003)
  t510 = extract<63:56>(v8007)
  t511 = extract<55:48>(v8007)
  t512 = extract<47:40>(v8007)
  t513 = extract<39:32>(v8007)
  t514 = extract<31:24>(v8007)
  t515 = extract<23:16>(v8007)
  t516 = extract<15:8>(v8007)
  t517 = extract<63:56>(v8027)
  t518 = extract<55:48>(v8027)
  t519 = extract<47:40>(v8027)
  t520 = extract<39:32>(v8027)
  t521 = extract<31:24>(v8027)
  t522 = extract<23:16>(v8027)
  t523 = extract<15:8>(v8027)
  t524 = extract<63:56>(v8023)
  t525 = extract<55:48>(v8023)
  t526 = extract<47:40>(v8023)
  t527 = extract<39:32>(v8023)
  t528 = extract<31:24>(v8023)
  t529 = extract<23:16>(v8023)
  t530 = extract<15:8>(v8023)
  t531 = extract<63:56>(v7981)
  t532 = extract<55:48>(v7981)
  t533 = extract<47:40>(v7981)
  t534 = extract<39:32>(v7981)
  t535 = extract<31:24>(v7981)
  t536 = extract<23:16>(v7981)
  t537 = extract<15:8>(v7981)
  t538 = extract<63:56>(v8037)
  t539 = extract<55:48>(v8037)
  t540 = extract<47:40>(v8037)
  t541 = extract<39:32>(v8037)
  t542 = extract<31:24>(v8037)
  t543 = extract<23:16>(v8037)
  t544 = extract<15:8>(v8037)
  t545 = extract<63:56>(v8015)
  t546 = extract<55:48>(v8015)
  t547 = extract<47:40>(v8015)
  t548 = extract<39:32>(v8015)
  t549 = extract<31:24>(v8015)
  t550 = extract<23:16>(v8015)
  t551 = extract<15:8>(v8015)
  t552 = (v8326 - v8299)
  t553 = extract<63:56>(v8299)
  t554 = extract<55:48>(v8299)
  t555 = extract<47:40>(v8299)
  t556 = extract<39:32>(v8299)
  t557 = extract<31:24>(v8299)
  t558 = extract<23:16>(v8299)
  t559 = extract<15:8>(v8299)
  t560 = (v8272 - v8318)
  t561 = extract<63:56>(v7987)
  t562 = extract<55:48>(v7987)
  t563 = extract<47:40>(v7987)
  t564 = extract<39:32>(v7987)
  t565 = extract<31:24>(v7987)
  t566 = extract<23:16>(v7987)
  t567 = extract<15:8>(v7987)
  t568 = extract<63:56>(v8363)
  t569 = extract<55:48>(v8363)
  t570 = extract<47:40>(v8363)
  t571 = extract<39:32>(v8363)
  t572 = extract<31:24>(v8363)
  t573 = extract<23:16>(v8363)
  t574 = extract<15:8>(v8363)
  t575 = extract<7:0>(v8400)
  t576 = (0x2 * extract<7:0>(v8400))
  t577 = (0x3 * extract<7:0>(v8400))
  t578 = (0x4 * extract<7:0>(v8400))
  t579 = (0x5 * extract<7:0>(v8400))
  t580 = (0x6 * extract<7:0>(v8400))
  t581 = (0x7 * extract<7:0>(v8400))
  t582 = (0x8 * extract<7:0>(v8400))
  t583 = (0x9 * extract<7:0>(v8400))
  t584 = (0xa * extract<7:0>(v8400))
  t585 = (0xb * extract<7:0>(v8400))
  t586 = (0xc * extract<7:0>(v8400))
  t587 = (0xd * extract<7:0>(v8400))
  t588 = (0xe * extract<7:0>(v8400))
  t589 = (0xf * extract<7:0>(v8400))
  t590 = (0x10 * extract<7:0>(v8400))
  t591 = (0x11 * extract<7:0>(v8400))
  t592 = (0x12 * extract<7:0>(v8400))
  t593 = (0x13 * extract<7:0>(v8400))
  t594 = (0x14 * extract<7:0>(v8400))
  t595 = (0x15 * extract<7:0>(v8400))
  t596 = (0x16 * extract<7:0>(v8400))
  t597 = (0x17 * extract<7:0>(v8400))
  t598 = (0x18 * extract<7:0>(v8400))
  t599 = (0x19 * extract<7:0>(v8400))
  t600 = (0x1a * extract<7:0>(v8400))
  t601 = (0x1b * extract<7:0>(v8400))
  t602 = (0x1c * extract<7:0>(v8400))
  t603 = (0x1d * extract<7:0>(v8400))
  t604 = (0x1e * extract<7:0>(v8400))
  t605 = (0x1f * extract<7:0>(v8400))
  t606 = (0x20 * extract<7:0>(v8400))
  t607 = (0x21 * extract<7:0>(v8400))
  t608 = (0x22 * extract<7:0>(v8400))
  t609 = (0x23 * extract<7:0>(v8400))
  t610 = (0x24 * extract<7:0>(v8400))
  t611 = (0x25 * extract<7:0>(v8400))
  t612 = (0x26 * extract<7:0>(v8400))
  t613 = (0x27 * extract<7:0>(v8400))
  t614 = (0x28 * extract<7:0>(v8400))
  t615 = (0x29 * extract<7:0>(v8400))
  t616 = (0x2a * extract<7:0>(v8400))
  t617 = (0x2b * extract<7:0>(v8400))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812fcc12: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18083dfea: mov rbp, rsp
    rbp = v2796;

    // 0x18083dff4: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x18083dffc: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2757;

    // 0x18083e018: mov rcx, rdx
    rcx = v2831;

    // 0x18083e01b: mov r14, rdx
    r14 = v2831;

    // 0x18083e01e: sub rcx, r8
    rcx = t1;

    // 0x18083e021: mov rdx, rcx
    rdx = v2837;

    // 0x18083e024: sub rdx, r9
    rdx = t2;

    // 0x18083e031: add rsi, rdx
    rsi = t3;

    // 0x18083e07e: add r9, r8
    r9 = t4;

    // 0x18083e081: add r9, rsi
    r9 = v2950;

    // 0x18083e091: mov rdx, rcx
    rdx = v2837;

    // 0x18083e094: sub rdx, r11
    rdx = t5;

    // 0x18083e0a1: add rsi, rdx
    rsi = t6;

    // 0x18083e0a8: add r11, r8
    r11 = t7;

    // 0x18083e0ab: mov rdi, r8
    rdi = v2818;

    // 0x18083e0ae: add r11, rsi
    r11 = v2999;

    // 0x18083e0c2: mov rdx, rcx
    rdx = v2837;

    // 0x18083e0c5: sub rdx, r8
    rdx = t8;

    // 0x18083e0d2: add rsi, rdx
    rsi = t9;

    // 0x18083e0d9: add r8, rdi
    r8 = t10;

    // 0x18083e0dc: add r8, rsi
    r8 = v3061;

    // 0x18083e0ec: mov rdx, rcx
    rdx = v2837;

    // 0x18083e0ef: sub rdx, rsi
    rdx = t11;

    // 0x18083e0fc: add r11, rdx
    r11 = t12;

    // 0x18083e103: add rsi, rdi
    rsi = t13;

    // 0x18083e106: add rsi, r11
    rsi = v3110;

    // 0x18083e11e: sub rcx, rdx
    rcx = t14;

    // 0x18083e12b: add r11, rcx
    r11 = t15;

    // 0x18083e132: add rdx, rdi
    rdx = t16;

    // 0x18083e135: add rdx, r11
    rdx = v3179;

    // 0x18083e149: mov r11, rdi
    r11 = v3007;

    // 0x18083e150: mov rdx, r14
    rdx = v2835;

    // 0x18083e153: sub r11, r14
    r11 = t17;

    // 0x18083e156: add rcx, r11
    rcx = t18;

    // 0x18083e163: add r14, rcx
    r14 = t19;

    // 0x18083e17a: sub r13, rdi
    r13 = t20;

    // 0x18083e17d: sub r13, r15
    r13 = t21;

    // 0x18083e180: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x18083e192: mov r10, rsi
    r10 = v3283;

    // 0x18083e19c: mov rcx, r10
    rcx = v3296;

    // 0x18083e1a3: mov rdi, r10
    rdi = v3296;

    // 0x18083e1be: add r12, r13
    r12 = t22;

    // 0x18083e1d2: mov r10, rsi
    r10 = v3283;

    // 0x18083e1dc: mov rcx, r10
    rcx = v3368;

    // 0x18083e1e3: mov r13, r10
    r13 = v3368;

    // 0x18083e1ea: shr r13, cl
    r13 = v3383;

    // 0x18083e1f4: imul r14, qword ptr [rbp - 0x20]
    r14 = v3248;

    // 0x18083e1f9: add rdx, r14
    rdx = t23;

    // 0x18083e200: mov rdx, rdi
    rdx = v3353;

    // 0x18083e225: mov r10, rsi
    r10 = v3283;

    // 0x18083e236: mov rcx, r10
    rcx = v3488;

    // 0x18083e23d: mov r13, r10
    r13 = v3488;

    // 0x18083e279: mov rcx, rsi
    rcx = v3572;

    // 0x18083e280: mov r13, rsi
    r13 = v3572;

    // 0x18083e298: mov rdi, rdx
    rdi = v3431;

    // 0x18083e2b4: add r15, r11
    r15 = t24;

    // 0x18083e2b7: sub r15, r14
    r15 = t25;

    // 0x18083e2c4: add r14, r15
    r14 = t26;

    // 0x18083e2d1: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x18083e2d8: mov rcx, qword ptr [rbx + 8]
    rcx = v2059;

    // 0x18083e2e6: mov r10, rcx
    r10 = v3710;

    // 0x18083e2e9: mov rsi, rcx
    rsi = v3710;

    // 0x18083e2ec: xor r10, rax
    r10 = t27;

    // 0x18083e2ef: imul r10, rax
    r10 = t28;

    // 0x18083e2f3: mov rcx, r10
    rcx = v3725;

    // 0x18083e2f6: shr rcx, 0x3c
    rcx = t29;

    // 0x18083e2fa: mov rdx, r10
    rdx = v3725;

    // 0x18083e2fd: shr rdx, 0x20
    rdx = t30;

    // 0x18083e301: shr rdx, cl
    rdx = t31;

    // 0x18083e304: add r14, r12
    r14 = v3678;

    // 0x18083e307: xor rdx, r10
    rdx = t32;

    // 0x18083e30a: imul rdx, rax
    rdx = t33;

    // 0x18083e318: mov rax, rsi
    rax = v3716;

    // 0x18083e31b: xor rax, r15
    rax = t34;

    // 0x18083e31e: imul rax, r15
    rax = t35;

    // 0x18083e322: mov rcx, rax
    rcx = v3784;

    // 0x18083e325: shr rcx, 0x3c
    rcx = t36;

    // 0x18083e329: mov r11, rax
    r11 = v3784;

    // 0x18083e32c: shr r11, 0x20
    r11 = t37;

    // 0x18083e330: shr r11, cl
    r11 = t38;

    // 0x18083e333: xor r11, rax
    r11 = t39;

    // 0x18083e340: mov r10, rsi
    r10 = v3716;

    // 0x18083e343: xor r10, rax
    r10 = t40;

    // 0x18083e346: imul r10, rax
    r10 = t41;

    // 0x18083e34a: mov rcx, r10
    rcx = v3831;

    // 0x18083e34d: shr rcx, 0x3c
    rcx = t42;

    // 0x18083e351: mov r12, r10
    r12 = v3831;

    // 0x18083e354: shr r12, 0x20
    r12 = t43;

    // 0x18083e358: shr r12, cl
    r12 = t44;

    // 0x18083e35b: imul r11, r15
    r11 = t45;

    // 0x18083e35f: xor r12, r10
    r12 = t46;

    // 0x18083e362: imul r12, rax
    r12 = t47;

    // 0x18083e36b: xor rdx, r11
    rdx = t48;

    // 0x18083e37f: add r15, rdx
    r15 = t49;

    // 0x18083e382: xor r12, r11
    r12 = t50;

    // 0x18083e392: sete dl
    rdx = t51;

    // 0x18083e3a2: mov r10, rsi
    r10 = v3716;

    // 0x18083e3a5: mov r13, rsi
    r13 = v3716;

    // 0x18083e3af: xor r10, rax
    r10 = t52;

    // 0x18083e3b2: imul r10, rax
    r10 = t53;

    // 0x18083e3b6: mov rcx, r10
    rcx = v3954;

    // 0x18083e3b9: shr rcx, 0x3c
    rcx = t54;

    // 0x18083e3bd: mov r12, r10
    r12 = v3954;

    // 0x18083e3c0: shr r12, 0x20
    r12 = t55;

    // 0x18083e3c4: shr r12, cl
    r12 = t56;

    // 0x18083e3c7: xor r12, r10
    r12 = t57;

    // 0x18083e3ca: imul r12, rax
    r12 = t58;

    // 0x18083e3ce: xor r12, r11
    r12 = t59;

    // 0x18083e3e0: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x18083e3e7: mov rcx, qword ptr [rbx + 0x38]
    rcx = v2050;

    // 0x18083e3f2: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2234;

    // 0x18083e3fd: mov rcx, qword ptr [rbx + 0x78]
    rcx = v2048;

    // 0x18083e408: mov rcx, qword ptr [rbx + 0x80]
    rcx = v2049;

    // 0x18083e416: mov rcx, qword ptr [rbx + 0xf0]
    rcx = v2247;

    // 0x18083e424: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2411;

    // 0x18083e42f: mov rcx, qword ptr [rbx + 0x198]
    rcx = v2729;

    // 0x18083e449: sete sil
    rsi = t60;

    // 0x18083e45e: mov r10, r13
    r10 = v3934;

    // 0x18083e461: xor r10, r9
    r10 = t61;

    // 0x18083e464: imul r10, r9
    r10 = t62;

    // 0x18083e468: mov rcx, r10
    rcx = v4150;

    // 0x18083e46b: shr rcx, 0x3c
    rcx = t63;

    // 0x18083e46f: mov r12, r10
    r12 = v4150;

    // 0x18083e472: shr r12, 0x20
    r12 = t64;

    // 0x18083e476: shr r12, cl
    r12 = t65;

    // 0x18083e483: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3009;

    // 0x18083e48b: xor r12, r10
    r12 = t66;

    // 0x18083e48e: imul r12, r9
    r12 = t67;

    // 0x18083e492: xor r12, r11
    r12 = t68;

    // 0x18083e495: mov ebx, esi
    rbx = t69;

    // 0x18083e497: and bl, dl
    rbx = t70;

    // 0x18083e4a8: sete cl
    rcx = t71;

    // 0x18083e4ab: mov esi, ecx
    rsi = t72;

    // 0x18083e4bd: mov r9, qword ptr [rbp - 0x88]
    r9 = v3283;

    // 0x18083e4c4: mov rax, r9
    rax = v4247;

    // 0x18083e4ce: mov rcx, rax
    rcx = v4258;

    // 0x18083e4d5: mov r11, rax
    r11 = v4258;

    // 0x18083e4ec: mov r10, r9
    r10 = v4247;

    // 0x18083e4ef: mov rdx, r9
    rdx = v4247;

    // 0x18083e4f9: mov rcx, r10
    rcx = v4307;

    // 0x18083e500: mov r9, r10
    r9 = v4307;

    // 0x18083e515: movzx eax, bl
    rax = t73;

    // 0x18083e51b: and eax, esi
    rax = t74;

    // 0x18083e524: imul r15, rax
    r15 = t75;

    // 0x18083e53d: mov rsi, rcx
    rsi = v4409;

    // 0x18083e551: mov r12, rdx
    r12 = v4298;

    // 0x18083e554: mov r10, rdx
    r10 = v4298;

    // 0x18083e55e: mov rcx, r10
    rcx = v4437;

    // 0x18083e565: mov r11, r10
    r11 = v4437;

    // 0x18083e5ad: mov r8, rdx
    r8 = v4298;

    // 0x18083e5b7: mov rcx, r8
    rcx = v4526;

    // 0x18083e5be: mov r10, r8
    r10 = v4526;

    // 0x18083e5d2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3118;

    // 0x18083e60f: mov rsi, r12
    rsi = v4426;

    // 0x18083e619: mov rcx, rsi
    rcx = v4636;

    // 0x18083e620: mov rdx, rsi
    rdx = v4636;

    // 0x18083e634: mov r10, qword ptr [rbp - 0x38]
    r10 = v3187;

    // 0x18083e643: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3412;

    // 0x18083e659: mov rax, rdx
    rax = v4697;

    // 0x18083e65c: sub rax, r15
    rax = t76;

    // 0x18083e669: add r13, rax
    r13 = t77;

    // 0x18083e684: mov rdx, rcx
    rdx = v4684;

    // 0x18083e687: mov r8, rcx
    r8 = v4684;

    // 0x18083e68a: xor r8, rax
    r8 = v4759;

    // 0x18083e691: mov rcx, r8
    rcx = v4772;

    // 0x18083e698: mov rsi, r8
    rsi = v4772;

    // 0x18083e6a2: add r13, r15
    r13 = v4381;

    // 0x18083e6b6: mov r9, rdx
    r9 = v4761;

    // 0x18083e6b9: xor r9, r8
    r9 = v4820;

    // 0x18083e6c0: mov rcx, r9
    rcx = v4831;

    // 0x18083e6c7: mov rax, r9
    rax = v4831;

    // 0x18083e6f2: mov r8, rdx
    r8 = v4761;

    // 0x18083e6f5: xor r8, rsi
    r8 = v4887;

    // 0x18083e6fc: mov rcx, r8
    rcx = v4898;

    // 0x18083e703: mov r10, r8
    r10 = v4898;

    // 0x18083e724: mov r10, qword ptr [rbp - 0x58]
    r10 = v2820;

    // 0x18083e72b: mov r11, qword ptr [rbp - 0x20]
    r11 = v2912;

    // 0x18083e743: sub r8, r13
    r8 = t78;

    // 0x18083e746: imul r8, rsi
    r8 = v4980;

    // 0x18083e74a: mov r14, r8
    r14 = v4988;

    // 0x18083e75d: mov r8, rdx
    r8 = v4761;

    // 0x18083e767: xor r8, rsi
    r8 = v5003;

    // 0x18083e76e: mov rcx, r8
    rcx = v5025;

    // 0x18083e775: mov r9, r8
    r9 = v5025;

    // 0x18083e786: mov r8, r11
    r8 = v4958;

    // 0x18083e7ab: mov r11, rsi
    r11 = v5097;

    // 0x18083e7bf: mov r8, rdx
    r8 = v4761;

    // 0x18083e7c2: xor r8, rsi
    r8 = v5117;

    // 0x18083e7c9: mov rcx, r8
    rcx = v5128;

    // 0x18083e7d0: mov r9, r8
    r9 = v5128;

    // 0x18083e7e4: sub r9, r13
    r9 = t79;

    // 0x18083e7e7: sub r9, r14
    r9 = t80;

    // 0x18083e7f4: add rbx, r9
    rbx = t81;

    // 0x18083e7fb: lea rax, [r14 + rbx]
    rax = v4992;

    // 0x18083e807: add rax, r13
    rax = t82;

    // 0x18083e814: sub r8, rax
    r8 = t83;

    // 0x18083e821: mov r9, r12
    r9 = v4426;

    // 0x18083e82b: mov rcx, r9
    rcx = v5258;

    // 0x18083e832: mov rdx, r9
    rdx = v5258;

    // 0x18083e850: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2882;

    // 0x18083e862: mov rdi, rdx
    rdi = v5298;

    // 0x18083e865: sub rdi, r13
    rdi = t84;

    // 0x18083e868: sub rdi, r14
    rdi = t85;

    // 0x18083e86b: sub rdi, rbx
    rdi = v5354;

    // 0x18083e86e: sub rdi, r8
    rdi = v5362;

    // 0x18083e87b: mov r14, r12
    r14 = v4426;

    // 0x18083e885: mov rcx, r14
    rcx = v5389;

    // 0x18083e88c: mov rax, r14
    rax = v5389;

    // 0x18083e8a0: add r9, rdi
    r9 = t86;

    // 0x18083e8b4: mov r14, r12
    r14 = v4426;

    // 0x18083e8be: mov rcx, r14
    rcx = v5450;

    // 0x18083e8c5: mov r10, r14
    r10 = v5450;

    // 0x18083e8d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3686;

    // 0x18083e90d: mov rdi, r12
    rdi = v4426;

    // 0x18083e917: mov rcx, rdi
    rcx = v5560;

    // 0x18083e91e: mov r14, rdi
    r14 = v5560;

    // 0x18083e944: mov rax, rcx
    rax = v5624;

    // 0x18083e955: mov rdi, r12
    rdi = v4426;

    // 0x18083e95f: mov rcx, rdi
    rcx = v5650;

    // 0x18083e966: mov r14, rdi
    r14 = v5650;

    // 0x18083e9b2: mov rcx, r12
    rcx = v5756;

    // 0x18083e9b9: mov rax, r12
    rax = v5756;

    // 0x18083e9d7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4018;

    // 0x18083e9e1: sub rax, r13
    rax = t87;

    // 0x18083e9e4: sub rax, qword ptr [rbp - 0x60]
    rax = t88;

    // 0x18083e9e8: sub rax, rbx
    rax = v5831;

    // 0x18083e9eb: sub rax, r8
    rax = v5839;

    // 0x18083e9ee: sub rax, r9
    rax = v5847;

    // 0x18083e9fb: add rcx, rax
    rcx = t89;

    // 0x18083e9fe: add r13, rdi
    r13 = t90;

    // 0x18083ea01: add r13, qword ptr [rbp - 0x68]
    r13 = t91;

    // 0x18083ea05: add r13, r8
    r13 = v5881;

    // 0x18083ea08: add r13, r9
    r13 = v5889;

    // 0x18083ea15: add rdi, r13
    rdi = t92;

    // 0x18083ea22: add rdi, rcx
    rdi = v5907;

    // 0x18083ea25: mov r9, rdi
    r9 = v5928;

    // 0x18083ea36: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t93;

    // 0x18083ea48: add rcx, rsi
    rcx = t94;

    // 0x18083ea54: sub rsi, rcx
    rsi = v5951;

    // 0x18083ea61: add rdx, rsi
    rdx = t95;

    // 0x18083ea64: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4960;

    // 0x18083ea6b: imul rdx, rcx
    rdx = v5990;

    // 0x18083ea73: sub rsi, rdx
    rsi = t96;

    // 0x18083ea87: add rdx, rsi
    rdx = t97;

    // 0x18083ea8a: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5097;

    // 0x18083ea9c: or rbx, rcx
    rbx = v5998;

    // 0x18083ea9f: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4761;

    // 0x18083eaa6: mov rcx, rdi
    rcx = v6068;

    // 0x18083eaa9: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4031;

    // 0x18083eab0: sub rcx, rsi
    rcx = t98;

    // 0x18083eab3: imul rcx, rbx
    rcx = v6074;

    // 0x18083eac1: imul rdx, rsi
    rdx = t99;

    // 0x18083eac5: sub rdx, rcx
    rdx = t100;

    // 0x18083eac8: mov r15, qword ptr [rbp - 0x48]
    r15 = v5327;

    // 0x18083ead0: add rdx, rcx
    rdx = v6082;

    // 0x18083ead3: mov r12, qword ptr [rbp - 0x40]
    r12 = v5492;

    // 0x18083ead7: or r12, rax
    r12 = v5917;

    // 0x18083eada: add rsi, rdx
    rsi = t101;

    // 0x18083eadd: neg rdx
    rdx = t102;

    // 0x18083eae4: add rdx, rsi
    rdx = v6123;

    // 0x18083eae7: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x18083eaf5: mov r9, rax
    r9 = v6151;

    // 0x18083eaf8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3716;

    // 0x18083eaff: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4057;

    // 0x18083eb06: sub rcx, rdx
    rcx = t103;

    // 0x18083eb09: imul rcx, rbx
    rcx = v6181;

    // 0x18083eb17: imul rax, rdx
    rax = t104;

    // 0x18083eb1b: sub rax, rcx
    rax = t105;

    // 0x18083eb22: add rax, rcx
    rax = v6189;

    // 0x18083eb25: add rdx, rax
    rdx = t106;

    // 0x18083eb28: neg rax
    rax = t107;

    // 0x18083eb2f: add rax, rdx
    rax = v6219;

    // 0x18083eb36: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4070;

    // 0x18083eb3d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4669;

    // 0x18083eb44: sub rdx, rcx
    rdx = t108;

    // 0x18083eb47: imul rdx, rbx
    rdx = v6262;

    // 0x18083eb55: imul rax, rcx
    rax = t109;

    // 0x18083eb59: sub rax, rdx
    rax = t110;

    // 0x18083eb60: add rax, rdx
    rax = v6270;

    // 0x18083eb63: add rcx, rax
    rcx = t111;

    // 0x18083eb66: neg rax
    rax = t112;

    // 0x18083eb6d: add rax, rcx
    rax = v6300;

    // 0x18083eb81: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4083;

    // 0x18083eb88: imul rax, rcx
    rax = t113;

    // 0x18083eb94: add rax, rcx
    rax = v6341;

    // 0x18083eb9e: mov rax, qword ptr [rbp - 0x70]
    rax = v4096;

    // 0x18083eba2: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4496;

    // 0x18083eba9: sub rcx, rax
    rcx = v6383;

    // 0x18083ebb0: mov rdx, rdi
    rdx = v6068;

    // 0x18083ebb3: sub rdx, rax
    rdx = v6397;

    // 0x18083ebb6: sub rdx, rcx
    rdx = v6399;

    // 0x18083ebbd: add rdx, rcx
    rdx = v6393;

    // 0x18083ebc0: add rax, rdx
    rax = v6419;

    // 0x18083ebca: add rdx, rax
    rdx = v6427;

    // 0x18083ebde: add rcx, qword ptr [rbp - 0x80]
    rcx = t114;

    // 0x18083ebec: mov r11, qword ptr [rbp - 0x58]
    r11 = v2820;

    // 0x18083ebf3: add rcx, rax
    rcx = t115;

    // 0x18083ebff: mov r8, qword ptr [rbp - 0x78]
    r8 = v4109;

    // 0x18083ec06: sub al, cl
    rax = t116;

    // 0x18083ec08: mov edi, dword ptr [rbp - 0x10]
    rdi = t73;

    // 0x18083ec0b: mov r9d, dword ptr [rbp - 0xb8]
    r9 = t117;

    // 0x18083ec12: and dil, r9b
    rdi = t118;

    // 0x18083ec18: mul dil
    rax = t119;

    // 0x18083ec1b: mov ebx, eax
    rbx = t120;

    // 0x18083ec1d: add bl, cl
    rbx = t121;

    // 0x18083ec24: mov r10, qword ptr [rbp - 0x90]
    r10 = v4409;

    // 0x18083ec30: sub dl, bl
    rdx = t122;

    // 0x18083ec3d: mov al, byte ptr [rbp - 1]
    rax = t123;

    // 0x18083ec40: and al, r9b
    rax = t124;

    // 0x18083ec43: movzx eax, al
    rax = t125;

    // 0x18083ec46: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4126;

    // 0x18083ec4d: and edx, eax
    rdx = t126;

    // 0x18083ec56: shr rcx, 8
    rcx = t127;

    // 0x18083ec5a: mov rax, r8
    rax = v6504;

    // 0x18083ec61: sub rax, rcx
    rax = t128;

    // 0x18083ec64: imul rax, rdx
    rax = t129;

    // 0x18083ec68: add rax, rcx
    rax = t130;

    // 0x18083ec6b: mov rdx, rax
    rdx = v6645;

    // 0x18083ec72: mov rcx, r10
    rcx = v6554;

    // 0x18083ec88: sub r9, rdx
    r9 = t131;

    // 0x18083ec8f: add r9, rdx
    r9 = v6653;

    // 0x18083ec92: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3647;

    // 0x18083eca9: mov rax, qword ptr [rbp - 0x30]
    rax = v2882;

    // 0x18083ecba: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5624;

    // 0x18083ecdf: mov rax, qword ptr [rbp - 0xc8]
    rax = v4044;

    // 0x18083ece6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4018;

    // 0x18083ecfa: add dil, bl
    rdi = t132;

    // 0x18083ecff: sub al, dil
    rax = t133;

    // 0x18083ed07: add dl, dil
    rdx = t134;

    // 0x18083ed22: sub al, dl
    rax = t135;

    // 0x18083ed29: mov rax, qword ptr [rbp - 0x88]
    rax = v3283;

    // 0x18083ed35: mov eax, dword ptr [rbp - 0x10]
    rax = t136;

    // 0x18083ed38: mul dl
    rax = t137;

    // 0x18083ed3a: mov edx, eax
    rdx = t138;

    // 0x18083ed3c: add dl, r10b
    rdx = t139;

    // 0x18083ed3f: mov bl, 0x68
    rbx = t140;

    // 0x18083ed41: sub bl, dl
    rbx = t141;

    // 0x18083ed4b: add r8b, dl
    r8 = t142;

    // 0x18083ed50: sub al, r8b
    rax = t143;

    // 0x18083ed59: add r13b, r8b
    r13 = t142;

    // 0x18083ed5e: sub al, r13b
    rax = t144;

    // 0x18083ed70: mov rdi, r12
    rdi = v6573;

    // 0x18083ed99: add r12, qword ptr [rbp - 0x138]
    r12 = t145;

    // 0x18083eda0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4697;

    // 0x18083edbc: sub al, r12b
    rax = t146;

    // 0x18083edd1: add bl, r12b
    rbx = t147;

    // 0x18083edd6: sub dl, bl
    rdx = t148;

    // 0x18083edf3: shr r12, 8
    r12 = t149;

    // 0x18083edfb: sub rcx, r12
    rcx = t150;

    // 0x18083ee06: add rcx, r12
    rcx = v7198;

    // 0x18083ee10: sub rdx, rcx
    rdx = t151;

    // 0x18083ee13: mov rax, qword ptr [rbp - 0xa8]
    rax = v6732;

    // 0x18083ee25: sub r14, rcx
    r14 = t152;

    // 0x18083ee28: sub r14, rdx
    r14 = v7277;

    // 0x18083ee2b: mov r8, qword ptr [rbp - 0x20]
    r8 = v6791;

    // 0x18083ee33: or r8, rax
    r8 = v7262;

    // 0x18083ee36: mov rsi, r9
    rsi = v6691;

    // 0x18083ee39: neg rsi
    rsi = t153;

    // 0x18083ee46: sub rax, r9
    rax = t154;

    // 0x18083ee4d: add r9, rax
    r9 = v6691;

    // 0x18083ee50: sub rsi, rax
    rsi = v7308;

    // 0x18083ee5d: add rax, rsi
    rax = t155;

    // 0x18083ee64: add rax, r9
    rax = v7330;

    // 0x18083ee67: mov sil, byte ptr [rbp - 0x78]
    rsi = t156;

    // 0x18083ee6b: add sil, byte ptr [rbp - 0x18]
    rsi = t157;

    // 0x18083ee6f: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x18083ee7e: mov rsi, rax
    rsi = v7360;

    // 0x18083ee81: shr rsi, 0x30
    rsi = t158;

    // 0x18083ee95: shr rax, 0x20
    rax = t159;

    // 0x18083eea6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3283;

    // 0x18083eeb4: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t160;

    // 0x18083eebc: add rsi, r10
    rsi = t161;

    // 0x18083eec9: sub rax, rsi
    rax = t162;

    // 0x18083eecc: mov r11, qword ptr [rbp - 0x90]
    r11 = v6659;

    // 0x18083eed7: add rax, rsi
    rax = v7444;

    // 0x18083eeda: mov rsi, rax
    rsi = v7468;

    // 0x18083eedd: neg rsi
    rsi = t163;

    // 0x18083eeea: sub r9, rax
    r9 = t164;

    // 0x18083eeed: mov r10, qword ptr [rbp - 0x58]
    r10 = v6775;

    // 0x18083eef5: add rax, r9
    rax = v7468;

    // 0x18083eef8: sub rsi, r9
    rsi = v7478;

    // 0x18083ef05: add r9, rsi
    r9 = t165;

    // 0x18083ef0c: add r9, rax
    r9 = v7502;

    // 0x18083ef0f: mov al, byte ptr [rbp - 0x10]
    rax = t166;

    // 0x18083ef12: add al, r13b
    rax = t167;

    // 0x18083ef1d: mov rax, r9
    rax = v7532;

    // 0x18083ef20: shr rax, 0x30
    rax = t168;

    // 0x18083ef34: shr r9, 0x20
    r9 = t169;

    // 0x18083ef71: sub rsi, rax
    rsi = v7632;

    // 0x18083ef78: add rsi, rax
    rsi = v7628;

    // 0x18083ef85: sub rax, rsi
    rax = v7654;

    // 0x18083ef96: add r8, rsi
    r8 = v7668;

    // 0x18083ef99: add r8, rax
    r8 = v7670;

    // 0x18083ef9c: mov rax, r8
    rax = v7678;

    // 0x18083efc0: add dil, bl
    rdi = t147;

    // 0x18083efc6: sub al, dil
    rax = t170;

    // 0x18083efce: sub r15b, dil
    r15 = t171;

    // 0x18083efd1: sub r15b, al
    r15 = t171;

    // 0x18083efd4: mov eax, r15d
    rax = t172;

    // 0x18083efd7: mul byte ptr [rbp - 0x30]
    rax = t173;

    // 0x18083efda: add rcx, rdx
    rcx = v7235;

    // 0x18083efdd: add dil, bl
    rdi = t147;

    // 0x18083efe0: add dil, al
    rdi = t147;

    // 0x18083efeb: add r14, rcx
    r14 = v7765;

    // 0x18083efee: mov rax, r14
    rax = v7793;

    // 0x18083eff1: shr rax, 0x30
    rax = t174;

    // 0x18083f005: shr r14, 0x20
    r14 = t175;

    // 0x18083f01c: imul rax, qword ptr [rbp - 0xc0]
    rax = t176;

    // 0x18083f024: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6046;

    // 0x18083f02b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6015;

    // 0x18083f032: sub rdx, rsi
    rdx = v7841;

    // 0x18083f03f: add rcx, rdx
    rcx = t177;

    // 0x18083f047: sub rdx, rcx
    rdx = v7843;

    // 0x18083f04a: mov rdi, rdx
    rdi = v7865;

    // 0x18083f057: add rdx, rdi
    rdx = t178;

    // 0x18083f05f: add rax, qword ptr [rbp - 0xc8]
    rax = t179;

    // 0x18083f066: add rax, qword ptr [rbp - 0x28]
    rax = v7889;

    // 0x18083f06a: add rax, qword ptr [rbp - 0x68]
    rax = t180;

    // 0x18083f06e: add rax, rsi
    rax = v7905;

    // 0x18083f071: add rax, rcx
    rax = v7913;

    // 0x18083f074: add rax, rdx
    rax = v7921;

    // 0x18083f081: add rcx, rax
    rcx = t181;

    // 0x18083f084: add rcx, qword ptr [rbp - 0x60]
    rcx = t182;

    // 0x18083f08f: pop rbp
    rbp = v2057;

    // 0x1803b2003: mov rsp, r12
    rsp = v7378;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6143;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6239;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6320;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6362;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6447;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1802068a0: mov r13, rcx
    r13 = v7995;

    // 0x1802068ad: mov r9, r8
    r9 = v7987;

    // 0x1802068b0: imul r9, rax
    r9 = t183;

    // 0x1802068b4: mov r12, r9
    r12 = v8169;

    // 0x1802068b7: shr r12, 0x20
    r12 = t184;

    // 0x1802068bb: mov rcx, r9
    rcx = v8169;

    // 0x1802068be: shr rcx, 0x3c
    rcx = t185;

    // 0x1802068c2: shr r12, cl
    r12 = t186;

    // 0x1802068c5: mov rsi, rdx
    rsi = v7997;

    // 0x1802068c8: xor r12, r9
    r12 = t187;

    // 0x1802068cb: imul r12, rax
    r12 = t188;

    // 0x1802068cf: xor r12, r8
    r12 = t189;

    // 0x1802068d2: mov r14, qword ptr [rdx + 8]
    r14 = 0x0;

    // 0x18020697a: movabs rbx, 0xb67de9f5a4944513
    rbx = 0xb67de9f5a4944513;

    // 0x180206984: movabs r15, 0x9eec8d480e448849
    r15 = 0x9eec8d480e448849;

    // 0x18020698e: mov rax, r14
    rax = v8218;

    // 0x180206991: sub rax, qword ptr [rsi]
    rax = v8233;

    // 0x18020699e: imul rcx, r12
    rcx = t190;

    // 0x1802069ac: xor r10, rcx
    r10 = t191;

    // 0x1802069b6: idiv r10
    rax = t192;
    rdx = t193;

    // 0x1802069c3: imul rdx, r12
    rdx = t194;

    // 0x1802069d1: xor rcx, rdx
    rcx = t195;

    // 0x1802069d4: mov r11, rax
    r11 = v8272;

    // 0x1802069d7: shr r11, cl
    r11 = t196;

    // 0x1802069da: lea rdi, [rax + rcx]
    rdi = t197;

    // 0x1802069e8: imul rcx, r12
    rcx = t198;

    // 0x1802069f6: xor rdx, rcx
    rdx = t199;

    // 0x1802069f9: mov rcx, rdx
    rcx = v8309;

    // 0x1802069fc: sub rcx, r11
    rcx = t200;

    // 0x1802069ff: add r11, rax
    r11 = t201;

    // 0x180206a0a: cmovbe r11, rdi
    r11 = t202;

    // 0x180206a11: cmova r11, rdx
    r11 = t203;

    // 0x180206a1f: imul rax, r12
    rax = t204;

    // 0x180206a32: xor rcx, r8
    rcx = t205;

    // 0x180206a35: xor rcx, rax
    rcx = t206;

    // 0x180206a42: imul rax, r12
    rax = t207;

    // 0x180206a4d: sub r9, rax
    r9 = t208;

    // 0x180206a50: movabs rdi, 0x1580532eeed0d0e3
    rdi = 0x1580532eeed0d0e3;

    // 0x180206a5f: imul r10, r11
    r10 = t209;

    // 0x180206a63: mov rdx, r10
    rdx = v8427;

    // 0x180206a66: call r9
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee7f = t217;
    *(uint8_t*)0x7fff001fee7e = t218;
    *(uint8_t*)0x7fff001fee7d = t219;
    *(uint8_t*)0x7fff001fee7c = t220;
    *(uint8_t*)0x7fff001fee7b = t221;
    *(uint8_t*)0x7fff001fee7a = t222;
    *(uint8_t*)0x7fff001fee79 = t223;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001feebf = t231;
    *(uint8_t*)0x7fff001feebe = t232;
    *(uint8_t*)0x7fff001feebd = t233;
    *(uint8_t*)0x7fff001feebc = t234;
    *(uint8_t*)0x7fff001feebb = t235;
    *(uint8_t*)0x7fff001feeba = t236;
    *(uint8_t*)0x7fff001feeb9 = t237;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t238;
    *(uint8_t*)0x7fff001feec6 = t239;
    *(uint8_t*)0x7fff001feec5 = t240;
    *(uint8_t*)0x7fff001feec4 = t241;
    *(uint8_t*)0x7fff001feec3 = t242;
    *(uint8_t*)0x7fff001feec2 = t243;
    *(uint8_t*)0x7fff001feec1 = t244;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t245;
    *(uint8_t*)0x7fff001feee6 = t246;
    *(uint8_t*)0x7fff001feee5 = t247;
    *(uint8_t*)0x7fff001feee4 = t248;
    *(uint8_t*)0x7fff001feee3 = t249;
    *(uint8_t*)0x7fff001feee2 = t250;
    *(uint8_t*)0x7fff001feee1 = t251;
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
    *(uint8_t*)0x7fff001feeff = t252;
    *(uint8_t*)0x7fff001feefe = t253;
    *(uint8_t*)0x7fff001feefd = t254;
    *(uint8_t*)0x7fff001feefc = t255;
    *(uint8_t*)0x7fff001feefb = t256;
    *(uint8_t*)0x7fff001feefa = t257;
    *(uint8_t*)0x7fff001feef9 = t258;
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
    *(uint8_t*)0x7fff001fef0f = t259;
    *(uint8_t*)0x7fff001fef0e = t260;
    *(uint8_t*)0x7fff001fef0d = t261;
    *(uint8_t*)0x7fff001fef0c = t262;
    *(uint8_t*)0x7fff001fef0b = t263;
    *(uint8_t*)0x7fff001fef0a = t264;
    *(uint8_t*)0x7fff001fef09 = t265;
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
    *(uint8_t*)0x7fff001fef37 = t266;
    *(uint8_t*)0x7fff001fef36 = t267;
    *(uint8_t*)0x7fff001fef35 = t268;
    *(uint8_t*)0x7fff001fef34 = t269;
    *(uint8_t*)0x7fff001fef33 = t270;
    *(uint8_t*)0x7fff001fef32 = t271;
    *(uint8_t*)0x7fff001fef31 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t280;
    *(uint8_t*)0x7fff001fef7e = t281;
    *(uint8_t*)0x7fff001fef7d = t282;
    *(uint8_t*)0x7fff001fef7c = t283;
    *(uint8_t*)0x7fff001fef7b = t284;
    *(uint8_t*)0x7fff001fef7a = t285;
    *(uint8_t*)0x7fff001fef79 = t286;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t287;
    *(uint8_t*)0x7fff001fefbe = t288;
    *(uint8_t*)0x7fff001fefbd = t289;
    *(uint8_t*)0x7fff001fefbc = t290;
    *(uint8_t*)0x7fff001fefbb = t291;
    *(uint8_t*)0x7fff001fefba = t292;
    *(uint8_t*)0x7fff001fefb9 = t293;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039e276: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812fcc23: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812fcc31: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1812fcc43: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1812fcc58: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x18083dfe9: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18083e040: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xe0c29d3dfe055056;

    // 0x18083e047: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2882;

    // 0x18083e058: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x27ec243cd6d4dc82;

    // 0x18083e05f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2912;

    // 0x18083e06d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x27ec243cd6d4dc81;

    // 0x18083e0b1: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
    *(uint64_t*)0x7fff001fee20 = v3009;

    // 0x18083e109: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t301;
    *(uint8_t*)0x7fff001fedee = t302;
    *(uint8_t*)0x7fff001feded = t303;
    *(uint8_t*)0x7fff001fedec = t304;
    *(uint8_t*)0x7fff001fedeb = t305;
    *(uint8_t*)0x7fff001fedea = t306;
    *(uint8_t*)0x7fff001fede9 = t307;
    *(uint64_t*)0x7fff001fede8 = v3118;

    // 0x18083e11a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x18083e138: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t308;
    *(uint8_t*)0x7fff001fedfe = t309;
    *(uint8_t*)0x7fff001fedfd = t310;
    *(uint8_t*)0x7fff001fedfc = t311;
    *(uint8_t*)0x7fff001fedfb = t312;
    *(uint8_t*)0x7fff001fedfa = t313;
    *(uint8_t*)0x7fff001fedf9 = t314;
    *(uint64_t*)0x7fff001fedf8 = v3187;

    // 0x18083e14c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t315;
    *(uint8_t*)0x7fff001fedb6 = t316;
    *(uint8_t*)0x7fff001fedb5 = t317;
    *(uint8_t*)0x7fff001fedb4 = t318;
    *(uint8_t*)0x7fff001fedb3 = t319;
    *(uint8_t*)0x7fff001fedb2 = t320;
    *(uint8_t*)0x7fff001fedb1 = t321;
    *(uint64_t*)0x7fff001fedb0 = v3007;

    // 0x18083e1ad: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x18083e1fc: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t322;
    *(uint8_t*)0x7fff001fee0e = t323;
    *(uint8_t*)0x7fff001fee0d = t324;
    *(uint8_t*)0x7fff001fee0c = t325;
    *(uint8_t*)0x7fff001fee0b = t326;
    *(uint8_t*)0x7fff001fee0a = t327;
    *(uint8_t*)0x7fff001fee09 = t328;
    *(uint64_t*)0x7fff001fee08 = v3412;

    // 0x18083e212: cmp r13, rax
    *(bytes<0>*)<sym> = 0x96dd06545ce18457;

    // 0x18083e218: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x18083e228: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd2;
    *(uint8_t*)0x7fff001fedae = 0x71;
    *(uint8_t*)0x7fff001fedad = 0x25;
    *(uint8_t*)0x7fff001fedac = 0x8;
    *(uint8_t*)0x7fff001fedab = 0x9f;
    *(uint8_t*)0x7fff001fedaa = 0xf6;
    *(uint8_t*)0x7fff001feda9 = 0x3e;
    *(uint64_t*)0x7fff001feda8 = v3283;

    // 0x18083e25d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x156d4f6f412be069;

    // 0x18083e265: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18083e2a7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfd800f2405298abd;

    // 0x18083e2ad: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3647;

    // 0x18083e2c9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3686;

    // 0x18083e36e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t329;
    *(uint8_t*)0x7fff001fecfe = t330;
    *(uint8_t*)0x7fff001fecfd = t331;
    *(uint8_t*)0x7fff001fecfc = t332;
    *(uint8_t*)0x7fff001fecfb = t333;
    *(uint8_t*)0x7fff001fecfa = t334;
    *(uint8_t*)0x7fff001fecf9 = t335;
    *(uint64_t*)0x7fff001fecf8 = v3879;

    // 0x18083e38f: cmp r12, rax
    *(bytes<0>*)<sym> = t336;

    // 0x18083e395: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t337;
    *(uint8_t*)0x7fff001fee2f = t337;

    // 0x18083e3a8: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t338;
    *(uint8_t*)0x7fff001fed1e = t339;
    *(uint8_t*)0x7fff001fed1d = t340;
    *(uint8_t*)0x7fff001fed1c = t341;
    *(uint8_t*)0x7fff001fed1b = t342;
    *(uint8_t*)0x7fff001fed1a = t343;
    *(uint8_t*)0x7fff001fed19 = t344;
    *(uint64_t*)0x7fff001fed18 = v3716;

    // 0x18083e3dd: cmp r12, rax
    *(bytes<0>*)<sym> = t345;

    // 0x18083e3e3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xf9;
    *(uint8_t*)0x7fff001fede6 = 0xd6;
    *(uint8_t*)0x7fff001fede5 = 0x5;
    *(uint8_t*)0x7fff001fede4 = 0x18;
    *(uint8_t*)0x7fff001fede3 = 0xd0;
    *(uint8_t*)0x7fff001fede2 = 0x97;
    *(uint8_t*)0x7fff001fede1 = 0x3e;
    *(uint64_t*)0x7fff001fede0 = v4018;

    // 0x18083e3eb: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t346;
    *(uint8_t*)0x7fff001fed26 = t347;
    *(uint8_t*)0x7fff001fed25 = t348;
    *(uint8_t*)0x7fff001fed24 = t349;
    *(uint8_t*)0x7fff001fed23 = t350;
    *(uint8_t*)0x7fff001fed22 = t351;
    *(uint8_t*)0x7fff001fed21 = t352;
    *(uint64_t*)0x7fff001fed20 = v4031;

    // 0x18083e3f6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v4044;

    // 0x18083e401: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t353;
    *(uint8_t*)0x7fff001fed16 = t354;
    *(uint8_t*)0x7fff001fed15 = t355;
    *(uint8_t*)0x7fff001fed14 = t356;
    *(uint8_t*)0x7fff001fed13 = t357;
    *(uint8_t*)0x7fff001fed12 = t358;
    *(uint8_t*)0x7fff001fed11 = t359;
    *(uint64_t*)0x7fff001fed10 = v4057;

    // 0x18083e40f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t360;
    *(uint8_t*)0x7fff001fed0e = t361;
    *(uint8_t*)0x7fff001fed0d = t362;
    *(uint8_t*)0x7fff001fed0c = t363;
    *(uint8_t*)0x7fff001fed0b = t364;
    *(uint8_t*)0x7fff001fed0a = t365;
    *(uint8_t*)0x7fff001fed09 = t366;
    *(uint64_t*)0x7fff001fed08 = v4070;

    // 0x18083e41d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t367;
    *(uint8_t*)0x7fff001fed06 = t368;
    *(uint8_t*)0x7fff001fed05 = t369;
    *(uint8_t*)0x7fff001fed04 = t370;
    *(uint8_t*)0x7fff001fed03 = t371;
    *(uint8_t*)0x7fff001fed02 = t372;
    *(uint8_t*)0x7fff001fed01 = t373;
    *(uint64_t*)0x7fff001fed00 = v4083;

    // 0x18083e42b: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4096;

    // 0x18083e436: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x9d;
    *(uint8_t*)0x7fff001fedbe = 0x36;
    *(uint8_t*)0x7fff001fedbd = 0xdc;
    *(uint8_t*)0x7fff001fedbc = 0xc;
    *(uint8_t*)0x7fff001fedbb = 0x4e;
    *(uint8_t*)0x7fff001fedba = 0xd6;
    *(uint8_t*)0x7fff001fedb9 = 0x71;
    *(uint64_t*)0x7fff001fedb8 = v4109;

    // 0x18083e44d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4126;

    // 0x18083e487: mov word ptr [rcx + rbx], ax
    *(uint8_t*)0x241 = 0x0;
    *(uint8_t*)0x240 = 0x0;
    *(uint16_t*)0x240 = 0x0;

    // 0x18083e495: mov ebx, esi
    *(bytes<0>*)<sym> = t374;

    // 0x18083e4a5: cmp r12, rax
    *(bytes<0>*)<sym> = t375;

    // 0x18083e4ab: mov esi, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x18083e4ad: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t377;
    *(uint32_t*)0x7fff001fed78 = t376;

    // 0x18083e515: movzx eax, bl
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x18083e518: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint32_t*)0x7fff001fee20 = v4352;

    // 0x18083e51b: and eax, esi
    *(bytes<0>*)<sym> = t383;

    // 0x18083e51d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t384;
    *(uint8_t*)0x7fff001fed76 = t385;
    *(uint8_t*)0x7fff001fed75 = t386;
    *(uint8_t*)0x7fff001fed74 = t387;
    *(uint8_t*)0x7fff001fed73 = t388;
    *(uint8_t*)0x7fff001fed72 = t389;
    *(uint8_t*)0x7fff001fed71 = t390;
    *(uint64_t*)0x7fff001fed70 = v4363;

    // 0x18083e537: cmp r11, rax
    *(bytes<0>*)<sym> = 0x16a2521b9ae1d03b;

    // 0x18083e540: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4409;

    // 0x18083e583: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8cdffdbd5faf1f10;

    // 0x18083e594: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4496;

    // 0x18083e59f: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18083e5d6: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x24f = 0x0;
    *(uint8_t*)0x24e = 0x0;
    *(uint8_t*)0x24d = 0x0;
    *(uint8_t*)0x24c = 0x0;
    *(uint8_t*)0x24b = 0x0;
    *(uint8_t*)0x24a = 0x0;
    *(uint8_t*)0x249 = 0x0;
    *(uint64_t*)0x248 = v4496;

    // 0x18083e5f6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x626cba1a9162942d;

    // 0x18083e5ff: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x18083e63c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4669;

    // 0x18083e655: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4697;

    // 0x18083e672: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4737;

    // 0x18083e732: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4960;

    // 0x18083e760: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4761;

    // 0x18083e799: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc57b52804cebd954;

    // 0x18083e7ae: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5097;

    // 0x18083e7ff: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t391;
    *(uint8_t*)0x7fff001fedce = t392;
    *(uint8_t*)0x7fff001fedcd = t393;
    *(uint8_t*)0x7fff001fedcc = t394;
    *(uint8_t*)0x7fff001fedcb = t395;
    *(uint8_t*)0x7fff001fedca = t396;
    *(uint8_t*)0x7fff001fedc9 = t397;
    *(uint64_t*)0x7fff001fedc8 = v5205;

    // 0x18083e803: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t398;
    *(uint8_t*)0x7fff001fedd6 = t399;
    *(uint8_t*)0x7fff001fedd5 = t400;
    *(uint8_t*)0x7fff001fedd4 = t401;
    *(uint8_t*)0x7fff001fedd3 = t402;
    *(uint8_t*)0x7fff001fedd2 = t403;
    *(uint8_t*)0x7fff001fedd1 = t404;
    *(uint64_t*)0x7fff001fedd0 = v4992;

    // 0x18083e846: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x13;
    *(uint8_t*)0x7fff001fed5e = 0xe4;
    *(uint8_t*)0x7fff001fed5d = 0x8a;
    *(uint8_t*)0x7fff001fed5c = 0x84;
    *(uint8_t*)0x7fff001fed5b = 0x4f;
    *(uint8_t*)0x7fff001fed5a = 0x33;
    *(uint8_t*)0x7fff001fed59 = 0xa8;
    *(uint64_t*)0x7fff001fed58 = v5298;

    // 0x18083e85a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5327;

    // 0x18083e8dc: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5492;

    // 0x18083e8f3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaca979843c46f3dd;

    // 0x18083e8fd: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18083e93e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3a422284f04dcf36;

    // 0x18083e947: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5624;

    // 0x18083e97c: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18083e993: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe314232388dacb91;

    // 0x18083e99b: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18083ea28: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t405;
    *(uint8_t*)0x7fff001fedd6 = t406;
    *(uint8_t*)0x7fff001fedd5 = t407;
    *(uint8_t*)0x7fff001fedd4 = t408;
    *(uint8_t*)0x7fff001fedd3 = t409;
    *(uint8_t*)0x7fff001fedd2 = t410;
    *(uint8_t*)0x7fff001fedd1 = t411;
    *(uint64_t*)0x7fff001fedd0 = v5928;

    // 0x18083ea50: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5965;

    // 0x18083ea6f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t412;
    *(uint8_t*)0x7fff001fedce = t413;
    *(uint8_t*)0x7fff001fedcd = t414;
    *(uint8_t*)0x7fff001fedcc = t415;
    *(uint8_t*)0x7fff001fedcb = t416;
    *(uint8_t*)0x7fff001fedca = t417;
    *(uint8_t*)0x7fff001fedc9 = t418;
    *(uint64_t*)0x7fff001fedc8 = v6000;

    // 0x18083ea76: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t419;
    *(uint8_t*)0x7fff001fed66 = t420;
    *(uint8_t*)0x7fff001fed65 = t421;
    *(uint8_t*)0x7fff001fed64 = t422;
    *(uint8_t*)0x7fff001fed63 = t423;
    *(uint8_t*)0x7fff001fed62 = t424;
    *(uint8_t*)0x7fff001fed61 = t425;
    *(uint64_t*)0x7fff001fed60 = v6015;

    // 0x18083ea95: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6046;

    // 0x18083eaee: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t426;
    *(uint8_t*)0x7fff001fee46 = t427;
    *(uint8_t*)0x7fff001fee45 = t428;
    *(uint8_t*)0x7fff001fee44 = t429;
    *(uint8_t*)0x7fff001fee43 = t430;
    *(uint8_t*)0x7fff001fee42 = t431;
    *(uint8_t*)0x7fff001fee41 = t432;
    *(uint64_t*)0x7fff001fee40 = v5936;

    // 0x18083eaf1: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t433;
    *(uint8_t*)0x7fff001fee7e = t434;
    *(uint8_t*)0x7fff001fee7d = t435;
    *(uint8_t*)0x7fff001fee7c = t436;
    *(uint8_t*)0x7fff001fee7b = t437;
    *(uint8_t*)0x7fff001fee7a = t438;
    *(uint8_t*)0x7fff001fee79 = t439;
    *(uint64_t*)0x7fff001fee78 = v6143;

    // 0x18083eb32: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t440;
    *(uint8_t*)0x7fff001feebe = t441;
    *(uint8_t*)0x7fff001feebd = t442;
    *(uint8_t*)0x7fff001feebc = t443;
    *(uint8_t*)0x7fff001feebb = t444;
    *(uint8_t*)0x7fff001feeba = t445;
    *(uint8_t*)0x7fff001feeb9 = t446;
    *(uint64_t*)0x7fff001feeb8 = v6239;

    // 0x18083eb70: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t447;
    *(uint8_t*)0x7fff001feec6 = t448;
    *(uint8_t*)0x7fff001feec5 = t449;
    *(uint8_t*)0x7fff001feec4 = t450;
    *(uint8_t*)0x7fff001feec3 = t451;
    *(uint8_t*)0x7fff001feec2 = t452;
    *(uint8_t*)0x7fff001feec1 = t453;
    *(uint64_t*)0x7fff001feec0 = v6320;

    // 0x18083eb90: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6116;

    // 0x18083eb97: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t454;
    *(uint8_t*)0x7fff001fef36 = t455;
    *(uint8_t*)0x7fff001fef35 = t456;
    *(uint8_t*)0x7fff001fef34 = t457;
    *(uint8_t*)0x7fff001fef33 = t458;
    *(uint8_t*)0x7fff001fef32 = t459;
    *(uint8_t*)0x7fff001fef31 = t460;
    *(uint64_t*)0x7fff001fef30 = v6362;

    // 0x18083ebcd: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6447;

    // 0x18083ec0b: mov r9d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t376;

    // 0x18083ec15: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint32_t*)0x7fff001fee20 = t461;

    // 0x18083ec1b: mov ebx, eax
    *(bytes<0>*)<sym> = t462;

    // 0x18083ec43: movzx eax, al
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x18083ec4d: and edx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x18083ec4f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t466;
    *(uint8_t*)0x7fff001fed96 = t467;
    *(uint8_t*)0x7fff001fed95 = t468;
    *(uint8_t*)0x7fff001fed94 = t469;
    *(uint8_t*)0x7fff001fed93 = t470;
    *(uint8_t*)0x7fff001fed92 = t471;
    *(uint8_t*)0x7fff001fed91 = t472;
    *(uint64_t*)0x7fff001fed90 = v6599;

    // 0x18083ec77: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6659;

    // 0x18083ecb3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6732;

    // 0x18083ecdb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6791;

    // 0x18083ed0a: mov byte ptr [rbp - 0x18], dl
    *(uint8_t*)0x7fff001fee18 = t473;
    *(uint8_t*)0x7fff001fee18 = t473;

    // 0x18083ed35: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t461;

    // 0x18083ed3a: mov edx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x18083ed73: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6573;

    // 0x18083ed7d: mov byte ptr [rbp - 0x14], al
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x18083ed89: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18083eda7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x61;
    *(uint8_t*)0x7fff001fedfe = 0x2c;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xf5;
    *(uint8_t*)0x7fff001fedfb = 0x84;
    *(uint8_t*)0x7fff001fedfa = 0x16;
    *(uint8_t*)0x7fff001fedf9 = 0x99;
    *(uint64_t*)0x7fff001fedf8 = v7094;

    // 0x18083edfe: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6775;

    // 0x18083ee85: mov byte ptr [r12 + 0x19f], sil
    *(uint8_t*)0x7fff001fefdf = t475;
    *(uint8_t*)0x7fff001fefdf = t475;

    // 0x18083ee8d: mov dword ptr [r12 + 0x199], eax
    *(uint8_t*)0x7fff001fefdc = t476;
    *(uint8_t*)0x7fff001fefdb = t477;
    *(uint8_t*)0x7fff001fefda = t478;
    *(uint8_t*)0x7fff001fefd9 = t479;
    *(uint32_t*)0x7fff001fefd9 = t480;

    // 0x18083ee99: mov word ptr [r12 + 0x19d], ax
    *(uint8_t*)0x7fff001fefde = t481;
    *(uint8_t*)0x7fff001fefdd = t482;
    *(uint16_t*)0x7fff001fefdd = t483;

    // 0x18083ef24: mov byte ptr [r12 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = t484;
    *(uint8_t*)0x7fff001fefe7 = t484;

    // 0x18083ef2c: mov dword ptr [r12 + 0x1a1], r9d
    *(uint8_t*)0x7fff001fefe4 = t485;
    *(uint8_t*)0x7fff001fefe3 = t486;
    *(uint8_t*)0x7fff001fefe2 = t487;
    *(uint8_t*)0x7fff001fefe1 = t488;
    *(uint32_t*)0x7fff001fefe1 = t489;

    // 0x18083ef38: mov word ptr [r12 + 0x1a5], r9w
    *(uint8_t*)0x7fff001fefe6 = t490;
    *(uint8_t*)0x7fff001fefe5 = t491;
    *(uint16_t*)0x7fff001fefe5 = t492;

    // 0x18083efab: mov dword ptr [r12 + 0x1a9], r8d
    *(uint32_t*)0x7fff001fefe9 = 0x80fda6b;

    // 0x18083efb7: mov word ptr [r12 + 0x1ad], r8w
    *(uint16_t*)0x7fff001fefed = 0x6d5a;

    // 0x18083efd4: mov eax, r15d
    *(bytes<0>*)<sym> = t493;

    // 0x18083eff5: mov byte ptr [r12 + 0x1b7], al
    *(uint8_t*)0x7fff001feff7 = t494;
    *(uint8_t*)0x7fff001feff7 = t494;

    // 0x18083effd: mov dword ptr [r12 + 0x1b1], r14d
    *(uint8_t*)0x7fff001feff4 = t495;
    *(uint8_t*)0x7fff001feff3 = t496;
    *(uint8_t*)0x7fff001feff2 = t497;
    *(uint8_t*)0x7fff001feff1 = t498;
    *(uint32_t*)0x7fff001feff1 = t499;

    // 0x18083f009: mov word ptr [r12 + 0x1b5], r14w
    *(uint8_t*)0x7fff001feff6 = t500;
    *(uint8_t*)0x7fff001feff5 = t501;
    *(uint16_t*)0x7fff001feff5 = t502;

    // 0x1803b2006: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1803b200b;

    // 0x1803b2013: call 0x180206890
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2018;

    // 0x180206890: push r15
    *(uint8_t*)0x7fff001feff7 = t503;
    *(uint8_t*)0x7fff001feff6 = t504;
    *(uint8_t*)0x7fff001feff5 = t505;
    *(uint8_t*)0x7fff001feff4 = t506;
    *(uint8_t*)0x7fff001feff3 = t507;
    *(uint8_t*)0x7fff001feff2 = t508;
    *(uint8_t*)0x7fff001feff1 = t509;
    *(uint64_t*)0x7fff001feff0 = v8003;

    // 0x180206892: push r14
    *(uint8_t*)0x7fff001fefef = t510;
    *(uint8_t*)0x7fff001fefee = t511;
    *(uint8_t*)0x7fff001fefed = t512;
    *(uint8_t*)0x7fff001fefec = t513;
    *(uint8_t*)0x7fff001fefeb = t514;
    *(uint8_t*)0x7fff001fefea = t515;
    *(uint8_t*)0x7fff001fefe9 = t516;
    *(uint64_t*)0x7fff001fefe8 = v8007;

    // 0x180206894: push r13
    *(uint8_t*)0x7fff001fefe7 = t517;
    *(uint8_t*)0x7fff001fefe6 = t518;
    *(uint8_t*)0x7fff001fefe5 = t519;
    *(uint8_t*)0x7fff001fefe4 = t520;
    *(uint8_t*)0x7fff001fefe3 = t521;
    *(uint8_t*)0x7fff001fefe2 = t522;
    *(uint8_t*)0x7fff001fefe1 = t523;
    *(uint64_t*)0x7fff001fefe0 = v8027;

    // 0x180206896: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8017;

    // 0x180206898: push rsi
    *(uint8_t*)0x7fff001fefd7 = t524;
    *(uint8_t*)0x7fff001fefd6 = t525;
    *(uint8_t*)0x7fff001fefd5 = t526;
    *(uint8_t*)0x7fff001fefd4 = t527;
    *(uint8_t*)0x7fff001fefd3 = t528;
    *(uint8_t*)0x7fff001fefd2 = t529;
    *(uint8_t*)0x7fff001fefd1 = t530;
    *(uint64_t*)0x7fff001fefd0 = v8023;

    // 0x180206899: push rdi
    *(uint8_t*)0x7fff001fefcf = t531;
    *(uint8_t*)0x7fff001fefce = t532;
    *(uint8_t*)0x7fff001fefcd = t533;
    *(uint8_t*)0x7fff001fefcc = t534;
    *(uint8_t*)0x7fff001fefcb = t535;
    *(uint8_t*)0x7fff001fefca = t536;
    *(uint8_t*)0x7fff001fefc9 = t537;
    *(uint64_t*)0x7fff001fefc8 = v7981;

    // 0x18020689a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t538;
    *(uint8_t*)0x7fff001fefc6 = t539;
    *(uint8_t*)0x7fff001fefc5 = t540;
    *(uint8_t*)0x7fff001fefc4 = t541;
    *(uint8_t*)0x7fff001fefc3 = t542;
    *(uint8_t*)0x7fff001fefc2 = t543;
    *(uint8_t*)0x7fff001fefc1 = t544;
    *(uint64_t*)0x7fff001fefc0 = v8037;

    // 0x18020689b: push rbx
    *(uint8_t*)0x7fff001fefbf = t545;
    *(uint8_t*)0x7fff001fefbe = t546;
    *(uint8_t*)0x7fff001fefbd = t547;
    *(uint8_t*)0x7fff001fefbc = t548;
    *(uint8_t*)0x7fff001fefbb = t549;
    *(uint8_t*)0x7fff001fefba = t550;
    *(uint8_t*)0x7fff001fefb9 = t551;
    *(uint64_t*)0x7fff001fefb8 = v8015;

    // 0x1802068d6: cmp r14, qword ptr [rdx + 0x10]
    *(bytes<0>*)<sym> = v8218;

    // 0x1802069af: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8235;

    // 0x1802069b4: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x180206a02: cmp r11, rdi
    *(bytes<0>*)<sym> = t552;

    // 0x180206a05: mov qword ptr [rsp + 0x48], rdi
    *(uint8_t*)0x7fff001fef9f = t553;
    *(uint8_t*)0x7fff001fef9e = t554;
    *(uint8_t*)0x7fff001fef9d = t555;
    *(uint8_t*)0x7fff001fef9c = t556;
    *(uint8_t*)0x7fff001fef9b = t557;
    *(uint8_t*)0x7fff001fef9a = t558;
    *(uint8_t*)0x7fff001fef99 = t559;
    *(uint64_t*)0x7fff001fef98 = v8299;

    // 0x180206a0e: cmp rax, rcx
    *(bytes<0>*)<sym> = t560;

    // 0x180206a2d: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t561;
    *(uint8_t*)0x7fff001fefae = t562;
    *(uint8_t*)0x7fff001fefad = t563;
    *(uint8_t*)0x7fff001fefac = t564;
    *(uint8_t*)0x7fff001fefab = t565;
    *(uint8_t*)0x7fff001fefaa = t566;
    *(uint8_t*)0x7fff001fefa9 = t567;
    *(uint64_t*)0x7fff001fefa8 = v7987;

    // 0x180206a5a: mov qword ptr [rsp + 0x50], r11
    *(uint8_t*)0x7fff001fefa7 = t568;
    *(uint8_t*)0x7fff001fefa6 = t569;
    *(uint8_t*)0x7fff001fefa5 = t570;
    *(uint8_t*)0x7fff001fefa4 = t571;
    *(uint8_t*)0x7fff001fefa3 = t572;
    *(uint8_t*)0x7fff001fefa2 = t573;
    *(uint8_t*)0x7fff001fefa1 = t574;
    *(uint64_t*)0x7fff001fefa0 = v8363;

    // 0x180206a66: call r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x20;
    *(uint8_t*)0x7fff001fef49 = 0x6a;
    *(uint64_t*)0x7fff001fef48 = 0x180206a69;

    // 0x4976ce79217e394f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x4976ce79217e3951: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x4976ce79217e3953: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x4976ce79217e3955: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x4976ce79217e3957: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x4976ce79217e3959: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x4976ce79217e395b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x4976ce79217e395d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x4976ce79217e395f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x4976ce79217e3961: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x4976ce79217e3963: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x4976ce79217e3965: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x4976ce79217e3967: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x4976ce79217e3969: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x4976ce79217e396b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x4976ce79217e396d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x4976ce79217e396f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x4976ce79217e3971: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x4976ce79217e3973: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x4976ce79217e3975: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x4976ce79217e3977: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x4976ce79217e3979: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x4976ce79217e397b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x4976ce79217e397d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x4976ce79217e397f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x4976ce79217e3981: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x4976ce79217e3983: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x4976ce79217e3985: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x4976ce79217e3987: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x4976ce79217e3989: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x4976ce79217e398b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x4976ce79217e398d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x4976ce79217e398f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x4976ce79217e3991: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x4976ce79217e3993: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x4976ce79217e3995: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x4976ce79217e3997: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x4976ce79217e3999: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x4976ce79217e399b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x4976ce79217e399d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x4976ce79217e399f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x4976ce79217e39a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x4976ce79217e39a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;
```
