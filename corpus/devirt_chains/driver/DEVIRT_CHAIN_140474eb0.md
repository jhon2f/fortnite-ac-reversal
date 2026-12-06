# Devirtualized pseudocode — chain driver_140474eb0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140474eb0` |
| seed | `0x97c133f3e51db0c1` |
| insns_emulated | `3580` |
| expected_insns | `870` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x69b39e1055017b50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 860 |
| raw mem_writes | 6295 |
| stmts after lifting | 2005 |
| constant-only writes before fold | 1014 |
| constant-only writes after fold  | 1014 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 472 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x69b39e10550166de
   rcx = 0xc199adf3225ff908
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x69b39e1055017b52
```

## CSE common sub-expressions

```
    t1 = (v2800 & v2798)
    t2 = (0x10 + v2792)
    t3 = (v2809 & v2798)
    t4 = (v2792 >> 0x26)
    t5 = zext<?>(v2833)
    t6 = (v2834 << 0x26)
    t7 = (v2842 | v2811)
    t8 = (v2893 ^ v2891)
    t9 = (v2895 * v2891)
   t10 = (v2906 >> 0x3c)
   t11 = (v2915 >> 0x20)
   t12 = (v2917 >> (zext<64>(extract<7:0>(v2908)) & 0x3f))
   t13 = (v2933 ^ v2931)
   t14 = (v2935 * v2931)
   t15 = (v2946 >> 0x3c)
   t16 = (v2955 >> 0x20)
   t17 = (v2957 >> (zext<64>(extract<7:0>(v2948)) & 0x3f))
   t18 = (v2924 ^ v2902)
   t19 = (v2971 * v2891)
   t20 = (v2964 ^ v2942)
   t21 = (v2982 * v2931)
   t22 = (v2989 ^ v2978)
   t23 = (v3000 + v2993)
   t24 = (v3012 ^ v3010)
   t25 = (v3014 * v3010)
   t26 = (v3025 >> 0x3c)
   t27 = (v3034 >> 0x20)
   t28 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
   t29 = (v3043 ^ v3021)
   t30 = (v3050 * v3010)
   t31 = (v3057 ^ v2978)
   t32 = (v3068 ^ v3061)
   t33 = (v3079 ^ v3077)
   t34 = (v3094 * v3077)
   t35 = (v3105 >> 0x3c)
   t36 = (v3114 >> 0x20)
   t37 = (v3116 >> (zext<64>(extract<7:0>(v3107)) & 0x3f))
   t38 = (v3123 ^ v3101)
   t39 = (v3139 - v2856)
   t40 = (v3132 * v3077)
   t41 = (v3179 ^ v2978)
   t42 = (v3190 ^ v3183)
   t43 = (v3192 | v3070)
   t44 = concat(0x0, ((v3211 == 1) ? 0x1 : 0x0))
   t45 = (v3217 ^ v3215)
   t46 = (v3219 * v3215)
   t47 = (v3230 >> 0x3c)
   t48 = (v3239 >> 0x20)
   t49 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t50 = (v3248 ^ v3226)
   t51 = (v3255 * v3215)
   t52 = (v3262 ^ v2978)
   t53 = concat(0x0, ((v3288 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3305)
   t55 = (v3306 * v3002)
   t56 = (v3352 + v3313)
   t57 = (v3373 * v3151)
   t58 = (v3375 + v2057)
   t59 = (v3714 ^ v3712)
   t60 = (v3716 * v3712)
   t61 = (v3727 >> 0x3c)
   t62 = (v3736 >> 0x20)
   t63 = (v3738 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t64 = (v3745 ^ v3723)
   t65 = (v3771 * v3712)
   t66 = (v3784 ^ v3782)
   t67 = (v3786 * v3782)
   t68 = (v3797 >> 0x3c)
   t69 = (v3806 >> 0x20)
   t70 = (v3808 >> (zext<64>(extract<7:0>(v3799)) & 0x3f))
   t71 = (v3815 ^ v3793)
   t72 = (v3822 * v3782)
   t73 = (v3778 ^ v3829)
   t74 = (v3840 ^ v3833)
   t75 = (v3851 ^ v3849)
   t76 = (v3853 * v3849)
   t77 = (v3864 >> 0x3c)
   t78 = (v3873 >> 0x20)
   t79 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
   t80 = (v3882 ^ v3860)
   t81 = (v3889 * v3849)
   t82 = (v3896 ^ v3829)
   t83 = (v3907 ^ v3900)
   t84 = (v3953 - v3313)
   t85 = (v3955 + 0x66292)
   t86 = (v3909 | v3842)
   t87 = concat(0x0, ((v3993 == 1) ? 0x1 : 0x0))
   t88 = (v3999 ^ v3997)
   t89 = (v4001 * v3997)
   t90 = (v4012 >> 0x3c)
   t91 = (v4021 >> 0x20)
   t92 = (v4023 >> (zext<64>(extract<7:0>(v4014)) & 0x3f))
   t93 = concat(0x0, (((v3993 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v4030 ^ v4008)
   t95 = (v4044 * v3997)
   t96 = (v4051 ^ v3829)
   t97 = concat(0x0, ((v4077 == 1) ? 0x1 : 0x0))
   t98 = (v3710 ^ v4083)
   t99 = (v4085 * v4083)
  t100 = (v4096 >> 0x3c)
  t101 = (v4105 >> 0x20)
  t102 = (v4107 >> (zext<64>(extract<7:0>(v4098)) & 0x3f))
  t103 = zext<?>(v4122)
  t104 = zext<?>(v4125)
  t105 = (v4114 ^ v4092)
  t106 = (v4144 * v4083)
  t107 = (v4151 ^ v3829)
  t108 = (v4155 - v3313)
  t109 = (v4181 - v3984)
  t110 = (v4191 + v4183)
  t111 = (v4193 * v4126)
  t112 = (v4201 + v3984)
  t113 = (v3313 + v4205)
  t114 = (v4339 - v4326)
  t115 = (v4679 - v3313)
  t116 = (v4705 - v4205)
  t117 = (v4723 + v4715)
  t118 = (v4741 - v4739)
  t119 = (v5133 - v4739)
  t120 = (v5172 + v5164)
  t121 = (v4205 + v3354)
  t122 = (v5206 + v5198)
  t123 = zext<?>(v5243)
  t124 = zext<?>(v5246)
  t125 = zext<?>(v5254)
  t126 = zext<?>(v5263)
  t127 = zext<?>(v5268)
  t128 = zext<?>(v5276)
  t129 = zext<?>(v5285)
  t130 = zext<?>(v5288)
  t131 = zext<?>(v5297)
  t132 = (v5305 >> 0x1c)
  t133 = (v5314 >> 0x1b)
  t134 = zext<?>(v5323)
  t135 = concat(0x0, ((v5340 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((~(v5357) & ~(v5361)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v5365)
  t138 = zext<?>(v5376)
  t139 = zext<?>(v5381)
  t140 = zext<?>(v5390)
  t141 = (v5391 << 0x1c)
  t142 = (v5298 | v5401)
  t143 = zext<?>(v5417)
  t144 = zext<?>(v5425)
  t145 = (v5433 >> 0x38)
  t146 = (v5442 >> 0x37)
  t147 = concat(extract<63:8>(v5444), (extract<7:0>(v5444) & 0xb3))
  t148 = concat(0xfffff, ((v5463 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v5340 == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((v5476 == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, (((v5476 == 1) ? 0x1 : 0x0) | (((v5340 == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))))
  t152 = concat(0x0, (((~(v5493) & ~(v5497)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v5591)
  t154 = zext<?>(v5599)
  t155 = concat(0x7fff001ff0, ((v5613 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, ((((~(v5357) & ~(v5361)) == 1) ? 0x1 : 0x0) & ((v5613 == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, (((((~(v5357) & ~(v5361)) == 1) ? 0x1 : 0x0) & ((v5613 == 1) ? 0x1 : 0x0)) | (((~(v5493) & ~(v5497)) == 1) ? 0x1 : 0x0)))
  t158 = concat(0x0, ((((((~(v5357) & ~(v5361)) == 1) ? 0x1 : 0x0) & ((v5613 == 1) ? 0x1 : 0x0)) | (((~(v5493) & ~(v5497)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5444) & 0xb3)))
  t159 = concat(0x0, ((((v5476 == 1) ? 0x1 : 0x0) | (((v5340 == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5435)))
  t160 = concat(0x0, (((((v5476 == 1) ? 0x1 : 0x0) | (((v5340 == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5435)) - ((((((~(v5357) & ~(v5361)) == 1) ? 0x1 : 0x0) & ((v5613 == 1) ? 0x1 : 0x0)) | (((~(v5493) & ~(v5497)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5444) & 0xb3))))
  t161 = concat(0x0, ((((((v5476 == 1) ? 0x1 : 0x0) | (((v5340 == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5435)) - ((((((~(v5357) & ~(v5361)) == 1) ? 0x1 : 0x0) & ((v5613 == 1) ? 0x1 : 0x0)) | (((~(v5493) & ~(v5497)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5444) & 0xb3))) + 0xd9))
  t162 = zext<?>(v5664)
  t163 = (v5665 << 0x38)
  t164 = (v5408 & v5674)
  t165 = (v5676 | v5667)
  t166 = (v5501 - v5683)
  t167 = (v5712 * v5719)
  t168 = zext<?>(v5733)
  t169 = zext<?>(v5736)
  t170 = zext<?>(v5744)
  t171 = zext<?>(v5747)
  t172 = zext<?>(v5755)
  t173 = zext<?>(v5764)
  t174 = zext<?>(v5767)
  t175 = zext<?>(v5775)
  t176 = zext<?>(v5784)
  t177 = zext<?>(v5787)
  t178 = zext<?>(v5796)
  t179 = (v5804 >> 0x19)
  t180 = zext<?>(v5813)
  t181 = zext<?>(v5816)
  t182 = (v5824 >> 0x18)
  t183 = zext<?>(v5833)
  t184 = concat(0x0, (((~(v5850) & ~(v5854)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v5866)
  t186 = zext<?>(v5877)
  t187 = zext<?>(v5886)
  t188 = (v5887 << 0x19)
  t189 = (v5797 | v5897)
  t190 = zext<?>(v5911)
  t191 = zext<?>(v5919)
  t192 = (v5927 >> 0x32)
  t193 = (v5241 >> 0x31)
  t194 = zext<?>(v5943)
  t195 = concat(0x0, (((~(v5960) & ~(v5964)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v5975)
  t197 = concat(0x0, ((v5982 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v5986)
  t199 = zext<?>(v5994)
  t200 = zext<?>(v6002)
  t201 = concat(extract<63:16>(v5929), (extract<15:0>(v5929) + zext<?>(v6012)))
  t202 = zext<?>(v6026)
  t203 = (v6035 & v5904)
  t204 = zext<?>(v6044)
  t205 = (v6045 << 0x32)
  t206 = (v6037 | v6053)
  t207 = (v6060 - v5683)
  t208 = (v5727 + v5683)
  t209 = (v6076 - v5727)
  t210 = (v5719 - v5727)
  t211 = (v6571 - v6528)
  t212 = (v6573 * v6564)
  t213 = (v6581 + v6528)
  t214 = (v6702 * v2856)
  t215 = (v6712 | v6555)
  t216 = (v6726 * v3379)
  t217 = (v6733 + v6704)
  t218 = (v6775 - v6765)
  t219 = (v6785 + v6777)
  t220 = (v6787 * v6564)
  t221 = (v6795 + v6801)
  t222 = (v6850 + v4162)
  t223 = (v6872 * v6874)
  t224 = (v6874 - v6842)
  t225 = (v6852 * v6555)
  t226 = (v6894 * v6555)
  t227 = (v6555 * v6880)
  t228 = (v6773 - v6842)
  t229 = (v6904 - v6900)
  t230 = (v6876 - v6842)
  t231 = (v6924 - v6900)
  t232 = (v6842 + v6940)
  t233 = (v6880 - v6940)
  t234 = (v7015 - v6888)
  t235 = (v7025 + v7017)
  t236 = (v6888 + v3354)
  t237 = (v7043 + v7035)
  t238 = (v7076 - v6896)
  t239 = (v7086 + v7078)
  t240 = (v6892 + v7100)
  t241 = (v7130 + v7128)
  t242 = (v7144 + v6896)
  t243 = (v7184 + v7176)
  t244 = (v7186 + v5220)
  t245 = (v7370 * v7368)
  t246 = (v7376 >> 0x20)
  t247 = (v7385 >> 0x3c)
  t248 = (v7378 >> (zext<64>(extract<7:0>(v7387)) & 0x3f))
  t249 = (v7394 ^ v7372)
  t250 = (v7401 * v7368)
  t251 = (v7408 ^ v7364)
  t252 = (v7432 * v7412)
  t253 = (v7438 ^ v7364)
  t254 = (v7440 ^ v7434)
  t255 = (v7412 * v7366)
  t256 = (v7458 - v7454)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2403)
  t321 = extract<55:48>(v2403)
  t322 = extract<47:40>(v2403)
  t323 = extract<39:32>(v2403)
  t324 = extract<31:24>(v2403)
  t325 = extract<23:16>(v2403)
  t326 = extract<15:8>(v2403)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = (v2811 - v2802)
  t342 = (extract<31:0>(v2818) + zext<?>(v2827))
  t343 = extract<63:56>(v2794)
  t344 = extract<55:48>(v2794)
  t345 = extract<47:40>(v2794)
  t346 = extract<39:32>(v2794)
  t347 = extract<31:24>(v2794)
  t348 = extract<23:16>(v2794)
  t349 = extract<15:8>(v2794)
  t350 = extract<63:56>(v2856)
  t351 = extract<55:48>(v2856)
  t352 = extract<47:40>(v2856)
  t353 = extract<39:32>(v2856)
  t354 = extract<31:24>(v2856)
  t355 = extract<23:16>(v2856)
  t356 = extract<15:8>(v2856)
  t357 = extract<63:56>(v3164)
  t358 = extract<55:48>(v3164)
  t359 = extract<47:40>(v3164)
  t360 = extract<39:32>(v3164)
  t361 = extract<31:24>(v3164)
  t362 = extract<23:16>(v3164)
  t363 = extract<15:8>(v3164)
  t364 = (v3266 - v3273)
  t365 = (extract<31:0>(v3303) & extract<31:0>(v3213))
  t366 = extract<63:56>(v3354)
  t367 = extract<55:48>(v3354)
  t368 = extract<47:40>(v3354)
  t369 = extract<39:32>(v3354)
  t370 = extract<31:24>(v3354)
  t371 = extract<23:16>(v3354)
  t372 = extract<15:8>(v3354)
  t373 = extract<63:56>(v3379)
  t374 = extract<55:48>(v3379)
  t375 = extract<47:40>(v3379)
  t376 = extract<39:32>(v3379)
  t377 = extract<31:24>(v3379)
  t378 = extract<23:16>(v3379)
  t379 = extract<15:8>(v3379)
  t380 = (v4055 - v4062)
  t381 = (((v3993 == 1) ? 0x1 : 0x0) & 0x1)
  t382 = zext<?>(v4121)
  t383 = (extract<31:0>(v4081) & v4122)
  t384 = extract<63:56>(v4126)
  t385 = extract<55:48>(v4126)
  t386 = extract<47:40>(v4126)
  t387 = extract<39:32>(v4126)
  t388 = extract<31:24>(v4125)
  t389 = extract<23:16>(v4125)
  t390 = extract<15:8>(v4125)
  t391 = extract<63:56>(v4162)
  t392 = extract<55:48>(v4162)
  t393 = extract<47:40>(v4162)
  t394 = extract<39:32>(v4162)
  t395 = extract<31:24>(v4162)
  t396 = extract<23:16>(v4162)
  t397 = extract<15:8>(v4162)
  t398 = extract<63:56>(v4326)
  t399 = extract<55:48>(v4326)
  t400 = extract<47:40>(v4326)
  t401 = extract<39:32>(v4326)
  t402 = extract<31:24>(v4326)
  t403 = extract<23:16>(v4326)
  t404 = extract<15:8>(v4326)
  t405 = extract<63:56>(v4686)
  t406 = extract<55:48>(v4686)
  t407 = extract<47:40>(v4686)
  t408 = extract<39:32>(v4686)
  t409 = extract<31:24>(v4686)
  t410 = extract<23:16>(v4686)
  t411 = extract<15:8>(v4686)
  t412 = extract<63:56>(v5220)
  t413 = extract<55:48>(v5220)
  t414 = extract<47:40>(v5220)
  t415 = extract<39:32>(v5220)
  t416 = extract<31:24>(v5220)
  t417 = extract<23:16>(v5220)
  t418 = extract<15:8>(v5220)
  t419 = extract<31:0>(v5241)
  t420 = (v5243 & 0x35535c8)
  t421 = (v5246 + v5246)
  t422 = extract<31:0>((v5241 + v5239))
  t423 = (v5263 & 0xfffffff)
  t424 = -(v5254)
  t425 = extract<31:0>((v5241 + v5277))
  t426 = (v5285 + 0x35535c8)
  t427 = (v5288 & 0xfffffff)
  t428 = (extract<31:0>(v5316) & 0xb0d9e36)
  t429 = (v5268 - 0x35535c8)
  t430 = (v5297 - v5268)
  t431 = (extract<31:0>(v5307) + extract<31:0>(v5346))
  t432 = extract<31:0>((v5366 + v5374))
  t433 = (v5376 - v5323)
  t434 = (v5381 - extract<31:0>(v5363))
  t435 = (v5376 & 0xfffffff)
  t436 = (v5390 & 0xfffffff)
  t437 = (v5365 & 0xfffffff)
  t438 = (v5417 - 0xd86cf1b)
  t439 = (v5425 - v5417)
  t440 = extract<63:56>(v5503)
  t441 = extract<55:48>(v5503)
  t442 = extract<47:40>(v5503)
  t443 = extract<39:32>(v5503)
  t444 = extract<31:24>(v5503)
  t445 = extract<23:16>(v5503)
  t446 = extract<15:8>(v5503)
  t447 = extract<63:56>(v5529)
  t448 = extract<55:48>(v5529)
  t449 = extract<47:40>(v5529)
  t450 = extract<39:32>(v5529)
  t451 = extract<31:24>(v5529)
  t452 = extract<23:16>(v5529)
  t453 = extract<15:8>(v5529)
  t454 = extract<63:56>(v5542)
  t455 = extract<55:48>(v5542)
  t456 = extract<47:40>(v5542)
  t457 = extract<39:32>(v5542)
  t458 = extract<31:24>(v5542)
  t459 = extract<23:16>(v5542)
  t460 = extract<15:8>(v5542)
  t461 = (v5323 | extract<31:0>(v5363))
  t462 = -(v5591)
  t463 = (v5599 & 0xfffffff)
  t464 = ((((((v5476 == 1) ? 0x1 : 0x0) | (((v5340 == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5435)) - ((((((~(v5357) & ~(v5361)) == 1) ? 0x1 : 0x0) & ((v5613 == 1) ? 0x1 : 0x0)) | (((~(v5493) & ~(v5497)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5444) & 0xb3))) + 0xd9)
  t465 = zext<?>(v5663)
  t466 = (v5733 & 0x1ffffff)
  t467 = (v5744 & 0x2f0b6d)
  t468 = (v5747 + v5747)
  t469 = extract<31:0>((0x12f0b6d + v5241))
  t470 = (v5764 & 0x1ffffff)
  t471 = -(v5755)
  t472 = extract<31:0>((v5241 + v5776))
  t473 = (v5784 + 0x12f0b6d)
  t474 = (v5787 & 0x1ffffff)
  t475 = extract<31:0>(v5806)
  t476 = (v5813 & 0x1ffffff)
  t477 = (extract<31:0>(v5826) & 0x676de5)
  t478 = (v5796 - v5767)
  t479 = (v5767 - v5736)
  t480 = ((extract<31:0>(v5806) + 0x33b6f2) + zext<?>(v5860))
  t481 = (v5866 - v5833)
  t482 = (v5877 - extract<31:0>(v5856))
  t483 = (v5886 & 0x1ffffff)
  t484 = (v5866 & 0x1ffffff)
  t485 = (extract<31:0>(v5936) & 0x34ee)
  t486 = (v5911 - v5919)
  t487 = (v5833 + extract<31:0>(v5856))
  t488 = (extract<31:0>(v5984) & extract<31:0>(v5856))
  t489 = (v5986 | extract<31:0>(v5966))
  t490 = (v5994 | v5943)
  t491 = (v5919 - v5816)
  t492 = (extract<31:0>(v6018) - v6002)
  t493 = (v6026 + 0x1a77)
  t494 = extract<63:56>(v6462)
  t495 = extract<55:48>(v6462)
  t496 = extract<47:40>(v6462)
  t497 = extract<39:32>(v6462)
  t498 = extract<31:24>(v6462)
  t499 = extract<23:16>(v6462)
  t500 = extract<15:8>(v6462)
  t501 = extract<63:56>(v6139)
  t502 = extract<55:48>(v6139)
  t503 = extract<47:40>(v6139)
  t504 = extract<39:32>(v6139)
  t505 = extract<31:24>(v6139)
  t506 = extract<23:16>(v6139)
  t507 = extract<15:8>(v6139)
  t508 = extract<63:56>(v6585)
  t509 = extract<55:48>(v6585)
  t510 = extract<47:40>(v6585)
  t511 = extract<39:32>(v6585)
  t512 = extract<31:24>(v6585)
  t513 = extract<23:16>(v6585)
  t514 = extract<15:8>(v6585)
  t515 = extract<63:56>(v6737)
  t516 = extract<55:48>(v6737)
  t517 = extract<47:40>(v6737)
  t518 = extract<39:32>(v6737)
  t519 = extract<31:24>(v6737)
  t520 = extract<23:16>(v6737)
  t521 = extract<15:8>(v6737)
  t522 = extract<63:56>(v6809)
  t523 = extract<55:48>(v6809)
  t524 = extract<47:40>(v6809)
  t525 = extract<39:32>(v6809)
  t526 = extract<31:24>(v6809)
  t527 = extract<23:16>(v6809)
  t528 = extract<15:8>(v6809)
  t529 = extract<63:56>(v6996)
  t530 = extract<55:48>(v6996)
  t531 = extract<47:40>(v6996)
  t532 = extract<39:32>(v6996)
  t533 = extract<31:24>(v6996)
  t534 = extract<23:16>(v6996)
  t535 = extract<15:8>(v6996)
  t536 = extract<63:56>(v7057)
  t537 = extract<55:48>(v7057)
  t538 = extract<47:40>(v7057)
  t539 = extract<39:32>(v7057)
  t540 = extract<31:24>(v7057)
  t541 = extract<23:16>(v7057)
  t542 = extract<15:8>(v7057)
  t543 = extract<63:56>(v7240)
  t544 = extract<55:48>(v7240)
  t545 = extract<47:40>(v7240)
  t546 = extract<39:32>(v7240)
  t547 = extract<31:24>(v7240)
  t548 = extract<23:16>(v7240)
  t549 = extract<15:8>(v7240)
  t550 = extract<63:56>(v7248)
  t551 = extract<55:48>(v7248)
  t552 = extract<47:40>(v7248)
  t553 = extract<39:32>(v7248)
  t554 = extract<31:24>(v7248)
  t555 = extract<23:16>(v7248)
  t556 = extract<15:8>(v7248)
  t557 = extract<63:56>(v7280)
  t558 = extract<55:48>(v7280)
  t559 = extract<47:40>(v7280)
  t560 = extract<39:32>(v7280)
  t561 = extract<31:24>(v7280)
  t562 = extract<23:16>(v7280)
  t563 = extract<15:8>(v7280)
  t564 = extract<63:56>(v7278)
  t565 = extract<55:48>(v7278)
  t566 = extract<47:40>(v7278)
  t567 = extract<39:32>(v7278)
  t568 = extract<31:24>(v7278)
  t569 = extract<23:16>(v7278)
  t570 = extract<15:8>(v7278)
  t571 = extract<63:56>(v7234)
  t572 = extract<55:48>(v7234)
  t573 = extract<47:40>(v7234)
  t574 = extract<39:32>(v7234)
  t575 = extract<31:24>(v7234)
  t576 = extract<23:16>(v7234)
  t577 = extract<15:8>(v7234)
  t578 = extract<7:0>(v7460)
  t579 = (0x2 * extract<7:0>(v7460))
  t580 = (0x3 * extract<7:0>(v7460))
  t581 = (0x4 * extract<7:0>(v7460))
  t582 = (0x5 * extract<7:0>(v7460))
  t583 = (0x6 * extract<7:0>(v7460))
  t584 = (0x7 * extract<7:0>(v7460))
  t585 = (0x8 * extract<7:0>(v7460))
  t586 = (0x9 * extract<7:0>(v7460))
  t587 = (0xa * extract<7:0>(v7460))
  t588 = (0xb * extract<7:0>(v7460))
  t589 = (0xc * extract<7:0>(v7460))
  t590 = (0xd * extract<7:0>(v7460))
  t591 = (0xe * extract<7:0>(v7460))
  t592 = (0xf * extract<7:0>(v7460))
  t593 = (0x10 * extract<7:0>(v7460))
  t594 = (0x11 * extract<7:0>(v7460))
  t595 = (0x12 * extract<7:0>(v7460))
  t596 = (0x13 * extract<7:0>(v7460))
  t597 = (0x14 * extract<7:0>(v7460))
  t598 = (0x15 * extract<7:0>(v7460))
  t599 = (0x16 * extract<7:0>(v7460))
  t600 = (0x17 * extract<7:0>(v7460))
  t601 = (0x18 * extract<7:0>(v7460))
  t602 = (0x19 * extract<7:0>(v7460))
  t603 = (0x1a * extract<7:0>(v7460))
  t604 = (0x1b * extract<7:0>(v7460))
  t605 = (0x1c * extract<7:0>(v7460))
  t606 = (0x1d * extract<7:0>(v7460))
  t607 = (0x1e * extract<7:0>(v7460))
  t608 = (0x1f * extract<7:0>(v7460))
  t609 = (0x20 * extract<7:0>(v7460))
  t610 = (0x21 * extract<7:0>(v7460))
  t611 = (0x22 * extract<7:0>(v7460))
  t612 = (0x23 * extract<7:0>(v7460))
  t613 = (0x24 * extract<7:0>(v7460))
  t614 = (0x25 * extract<7:0>(v7460))
  t615 = (0x26 * extract<7:0>(v7460))
  t616 = (0x27 * extract<7:0>(v7460))
  t617 = (0x28 * extract<7:0>(v7460))
  t618 = (0x29 * extract<7:0>(v7460))
  t619 = (0x2a * extract<7:0>(v7460))
  t620 = (0x2b * extract<7:0>(v7460))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14257f1fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d1e31a: mov rbp, rsp
    rbp = v2770;

    // 0x141d1e324: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141d1e329: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x141d1e331: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141d1e343: mov rcx, rsi
    rcx = v2792;

    // 0x141d1e346: and rcx, rax
    rcx = t1;

    // 0x141d1e349: lea rdx, [rsi + 0x10]
    rdx = t2;

    // 0x141d1e34d: and rdx, rax
    rdx = t3;

    // 0x141d1e350: shr rsi, 0x26
    rsi = t4;

    // 0x141d1e357: adc esi, 0
    rsi = t5;

    // 0x141d1e35a: shl rsi, 0x26
    rsi = t6;

    // 0x141d1e35e: or rsi, rdx
    rsi = t7;

    // 0x141d1e361: mov r11, rsi
    r11 = v2849;

    // 0x141d1e391: mov rdi, r14
    rdi = v2794;

    // 0x141d1e394: xor rdi, rsi
    rdi = t8;

    // 0x141d1e397: imul rdi, rsi
    rdi = t9;

    // 0x141d1e39b: mov rcx, rdi
    rcx = v2902;

    // 0x141d1e39e: shr rcx, 0x3c
    rcx = t10;

    // 0x141d1e3a2: mov rdx, rdi
    rdx = v2902;

    // 0x141d1e3a5: shr rdx, 0x20
    rdx = t11;

    // 0x141d1e3a9: shr rdx, cl
    rdx = t12;

    // 0x141d1e3b6: mov r9, r14
    r9 = v2794;

    // 0x141d1e3b9: xor r9, r8
    r9 = t13;

    // 0x141d1e3bc: imul r9, r8
    r9 = t14;

    // 0x141d1e3c0: mov rcx, r9
    rcx = v2942;

    // 0x141d1e3c3: shr rcx, 0x3c
    rcx = t15;

    // 0x141d1e3c7: mov r10, r9
    r10 = v2942;

    // 0x141d1e3ca: shr r10, 0x20
    r10 = t16;

    // 0x141d1e3ce: shr r10, cl
    r10 = t17;

    // 0x141d1e3d1: xor rdx, rdi
    rdx = t18;

    // 0x141d1e3d4: imul rdx, rsi
    rdx = t19;

    // 0x141d1e3d8: xor r10, r9
    r10 = t20;

    // 0x141d1e3db: imul r10, r8
    r10 = t21;

    // 0x141d1e3df: xor r10, rdx
    r10 = t22;

    // 0x141d1e3ec: add rsi, r10
    rsi = t23;

    // 0x141d1e3f9: mov r8, r14
    r8 = v2794;

    // 0x141d1e3fc: xor r8, rdi
    r8 = t24;

    // 0x141d1e3ff: imul r8, rdi
    r8 = t25;

    // 0x141d1e403: mov rcx, r8
    rcx = v3021;

    // 0x141d1e406: shr rcx, 0x3c
    rcx = t26;

    // 0x141d1e40a: mov r9, r8
    r9 = v3021;

    // 0x141d1e40d: shr r9, 0x20
    r9 = t27;

    // 0x141d1e411: shr r9, cl
    r9 = t28;

    // 0x141d1e414: xor r9, r8
    r9 = t29;

    // 0x141d1e417: imul r9, rdi
    r9 = t30;

    // 0x141d1e41b: xor r9, rdx
    r9 = t31;

    // 0x141d1e428: xor r8, r9
    r8 = t32;

    // 0x141d1e435: mov r9, r14
    r9 = v2794;

    // 0x141d1e438: mov r13, r14
    r13 = v2794;

    // 0x141d1e442: xor r9, rdi
    r9 = t33;

    // 0x141d1e445: imul r9, rdi
    r9 = t34;

    // 0x141d1e449: mov rcx, r9
    rcx = v3101;

    // 0x141d1e44c: shr rcx, 0x3c
    rcx = t35;

    // 0x141d1e450: mov r10, r9
    r10 = v3101;

    // 0x141d1e453: shr r10, 0x20
    r10 = t36;

    // 0x141d1e457: shr r10, cl
    r10 = t37;

    // 0x141d1e461: xor r10, r9
    r10 = t38;

    // 0x141d1e464: mov r9, rcx
    r9 = v3130;

    // 0x141d1e467: mov r15, rcx
    r15 = v3130;

    // 0x141d1e46a: sub r9, r11
    r9 = t39;

    // 0x141d1e46d: mov r14, r11
    r14 = v2856;

    // 0x141d1e474: imul r9, rax
    r9 = v3143;

    // 0x141d1e47c: imul r10, rdi
    r10 = t40;

    // 0x141d1e480: xor r10, rdx
    r10 = t41;

    // 0x141d1e48d: xor rcx, r10
    rcx = t42;

    // 0x141d1e492: or rcx, r8
    rcx = t43;

    // 0x141d1e495: sete dil
    rdi = t44;

    // 0x141d1e4a3: mov r9, r13
    r9 = v3081;

    // 0x141d1e4a6: xor r9, r8
    r9 = t45;

    // 0x141d1e4a9: imul r9, r8
    r9 = t46;

    // 0x141d1e4ad: mov rcx, r9
    rcx = v3226;

    // 0x141d1e4b0: shr rcx, 0x3c
    rcx = t47;

    // 0x141d1e4b4: mov r11, r9
    r11 = v3226;

    // 0x141d1e4b7: shr r11, 0x20
    r11 = t48;

    // 0x141d1e4bb: shr r11, cl
    r11 = t49;

    // 0x141d1e4be: xor r11, r9
    r11 = t50;

    // 0x141d1e4c1: imul r11, r8
    r11 = t51;

    // 0x141d1e4c5: xor r11, rdx
    r11 = t52;

    // 0x141d1e4d8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141d1e4e7: sete r10b
    r10 = t53;

    // 0x141d1e4eb: and r10d, edi
    r10 = t54;

    // 0x141d1e4ee: imul r10, rsi
    r10 = t55;

    // 0x141d1e512: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141d1e516: add rdx, r10
    rdx = t56;

    // 0x141d1e527: imul rdx, r14
    rdx = t57;

    // 0x141d1e52b: add rdx, qword ptr [r12 + 0x120]
    rdx = t58;

    // 0x141d1e53a: imul rsi, rax
    rsi = v3344;

    // 0x141d1e593: add r15, rsi
    r15 = v3402;

    // 0x141d1e5b0: mov r8, rdi
    r8 = v3534;

    // 0x141d1e5c3: sub rdx, rsi
    rdx = v3547;

    // 0x141d1e5d3: mov r14, rcx
    r14 = v3565;

    // 0x141d1e611: mov r9, rbx
    r9 = v2796;

    // 0x141d1e617: sub rdx, rdi
    rdx = v3626;

    // 0x141d1e627: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141d1e639: add rcx, rdi
    rcx = v3665;

    // 0x141d1e649: mov rbx, rdx
    rbx = v3683;

    // 0x141d1e650: mov r15, r8
    r15 = v3536;

    // 0x141d1e657: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141d1e669: mov r11, rdx
    r11 = v3710;

    // 0x141d1e66c: xor r11, r8
    r11 = t59;

    // 0x141d1e66f: imul r11, r8
    r11 = t60;

    // 0x141d1e673: mov rcx, r11
    rcx = v3723;

    // 0x141d1e676: shr rcx, 0x3c
    rcx = t61;

    // 0x141d1e67a: mov rdi, r11
    rdi = v3723;

    // 0x141d1e67d: shr rdi, 0x20
    rdi = t62;

    // 0x141d1e681: shr rdi, cl
    rdi = t63;

    // 0x141d1e684: add rbx, rsi
    rbx = v3691;

    // 0x141d1e68e: xor rdi, r11
    rdi = t64;

    // 0x141d1e691: imul rdi, r8
    rdi = t65;

    // 0x141d1e69f: mov r11, rdx
    r11 = v3710;

    // 0x141d1e6a2: xor r11, r8
    r11 = t66;

    // 0x141d1e6a5: imul r11, r8
    r11 = t67;

    // 0x141d1e6a9: mov rcx, r11
    rcx = v3793;

    // 0x141d1e6ac: shr rcx, 0x3c
    rcx = t68;

    // 0x141d1e6b0: mov rsi, r11
    rsi = v3793;

    // 0x141d1e6b3: shr rsi, 0x20
    rsi = t69;

    // 0x141d1e6b7: shr rsi, cl
    rsi = t70;

    // 0x141d1e6ba: xor rsi, r11
    rsi = t71;

    // 0x141d1e6bd: imul rsi, r8
    rsi = t72;

    // 0x141d1e6c1: xor rdi, rsi
    rdi = t73;

    // 0x141d1e6ce: xor r8, rdi
    r8 = t74;

    // 0x141d1e6db: mov r11, rdx
    r11 = v3710;

    // 0x141d1e6de: xor r11, rdi
    r11 = t75;

    // 0x141d1e6e1: imul r11, rdi
    r11 = t76;

    // 0x141d1e6e5: mov rcx, r11
    rcx = v3860;

    // 0x141d1e6e8: shr rcx, 0x3c
    rcx = t77;

    // 0x141d1e6ec: mov rbx, r11
    rbx = v3860;

    // 0x141d1e6ef: shr rbx, 0x20
    rbx = t78;

    // 0x141d1e6f3: shr rbx, cl
    rbx = t79;

    // 0x141d1e6f6: xor rbx, r11
    rbx = t80;

    // 0x141d1e6f9: imul rbx, rdi
    rbx = t81;

    // 0x141d1e6fd: xor rbx, rsi
    rbx = t82;

    // 0x141d1e70a: xor rcx, rbx
    rcx = t83;

    // 0x141d1e71a: mov r15, r9
    r15 = v3624;

    // 0x141d1e72b: sub rdi, r10
    rdi = t84;

    // 0x141d1e72e: add rdi, 0x66292
    rdi = t85;

    // 0x141d1e740: imul rdi, r9
    rdi = v3963;

    // 0x141d1e744: or rcx, r8
    rcx = t86;

    // 0x141d1e747: sete bl
    rbx = t87;

    // 0x141d1e754: mov r11, rdx
    r11 = v3710;

    // 0x141d1e757: xor r11, r8
    r11 = t88;

    // 0x141d1e75a: imul r11, r8
    r11 = t89;

    // 0x141d1e75e: mov rcx, r11
    rcx = v4008;

    // 0x141d1e761: shr rcx, 0x3c
    rcx = t90;

    // 0x141d1e765: mov r14, r11
    r14 = v4008;

    // 0x141d1e768: shr r14, 0x20
    r14 = t91;

    // 0x141d1e76c: shr r14, cl
    r14 = t92;

    // 0x141d1e76f: and bl, al
    rbx = t93;

    // 0x141d1e771: xor r14, r11
    r14 = t94;

    // 0x141d1e774: imul r14, r8
    r14 = t95;

    // 0x141d1e778: xor r14, rsi
    r14 = t96;

    // 0x141d1e78a: sete cl
    rcx = t97;

    // 0x141d1e78d: mov r8, rcx
    r8 = v4079;

    // 0x141d1e79a: xor rdx, rax
    rdx = t98;

    // 0x141d1e79d: imul rdx, rax
    rdx = t99;

    // 0x141d1e7a1: mov rcx, rdx
    rcx = v4092;

    // 0x141d1e7a4: shr rcx, 0x3c
    rcx = t100;

    // 0x141d1e7a8: mov r9, rdx
    r9 = v4092;

    // 0x141d1e7ab: shr r9, 0x20
    r9 = t101;

    // 0x141d1e7af: shr r9, cl
    r9 = t102;

    // 0x141d1e7b2: movzx ecx, bl
    rcx = t103;

    // 0x141d1e7b5: and r8d, ecx
    r8 = t104;

    // 0x141d1e7bc: xor r9, rdx
    r9 = t105;

    // 0x141d1e7bf: imul r9, rax
    r9 = t106;

    // 0x141d1e7c3: xor r9, rsi
    r9 = t107;

    // 0x141d1e7c6: sub r9, r10
    r9 = t108;

    // 0x141d1e7d0: mov rax, r9
    rax = v4162;

    // 0x141d1e7d3: sub rax, rdi
    rax = t109;

    // 0x141d1e7e0: add r9, rax
    r9 = t110;

    // 0x141d1e7e3: imul r9, r8
    r9 = t111;

    // 0x141d1e7e7: add r9, rdi
    r9 = t112;

    // 0x141d1e7f9: mov r8, rsi
    r8 = v4213;

    // 0x141d1e803: mov rcx, r8
    rcx = v4226;

    // 0x141d1e80a: mov r11, r8
    r11 = v4226;

    // 0x141d1e81e: mov r14, rsi
    r14 = v4213;

    // 0x141d1e828: mov rcx, r14
    rcx = v4266;

    // 0x141d1e82f: mov rax, r14
    rax = v4266;

    // 0x141d1e84d: lea rdx, [r10 + r9]
    rdx = t113;

    // 0x141d1e85f: sub r15, rdx
    r15 = t114;

    // 0x141d1e896: mov rbx, rsi
    rbx = v4213;

    // 0x141d1e8a0: mov rcx, rbx
    rcx = v4413;

    // 0x141d1e8a7: mov r14, rbx
    r14 = v4413;

    // 0x141d1e8de: mov r14, rsi
    r14 = v4213;

    // 0x141d1e8e8: mov rcx, r14
    rcx = v4500;

    // 0x141d1e8f3: mov r12, r14
    r12 = v4500;

    // 0x141d1e935: mov r11, rsi
    r11 = v4213;

    // 0x141d1e93f: mov rcx, r11
    rcx = v4621;

    // 0x141d1e946: mov r8, r11
    r8 = v4621;

    // 0x141d1e961: sub r8, r10
    r8 = t115;

    // 0x141d1e96b: mov rax, r8
    rax = v4686;

    // 0x141d1e96e: sub rax, r9
    rax = t116;

    // 0x141d1e971: sub rax, r15
    rax = v4707;

    // 0x141d1e97e: add r8, rax
    r8 = t117;

    // 0x141d1e989: mov r12, qword ptr [rbp - 0x10]
    r12 = v4326;

    // 0x141d1e997: sub rdi, r12
    rdi = t118;

    // 0x141d1e99a: sub rdi, r14
    rdi = v4743;

    // 0x141d1e9a7: mov r11, rsi
    r11 = v4213;

    // 0x141d1e9b1: mov rcx, r11
    rcx = v4770;

    // 0x141d1e9b8: mov rax, r11
    rax = v4770;

    // 0x141d1e9cc: mov rdx, rsi
    rdx = v4213;

    // 0x141d1e9d6: mov rcx, rdx
    rcx = v4810;

    // 0x141d1e9dd: mov r13, rdx
    r13 = v4810;

    // 0x141d1ea0f: mov r11, rsi
    r11 = v4213;

    // 0x141d1ea19: mov rcx, r11
    rcx = v4888;

    // 0x141d1ea20: mov rbx, r11
    rbx = v4888;

    // 0x141d1ea4b: mov rbx, rsi
    rbx = v4213;

    // 0x141d1ea55: mov rcx, rbx
    rcx = v4955;

    // 0x141d1ea5c: mov r13, rbx
    r13 = v4955;

    // 0x141d1ea80: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3536;

    // 0x141d1ea86: mov r13, qword ptr [rbp - 0x30]
    r13 = v3624;

    // 0x141d1eaa0: mov r11, rdx
    r11 = v5062;

    // 0x141d1eab4: mov rcx, rsi
    rcx = v5075;

    // 0x141d1eabb: mov r10, rsi
    r10 = v5075;

    // 0x141d1ead6: sub r10, r12
    r10 = t119;

    // 0x141d1ead9: sub r10, r15
    r10 = v5140;

    // 0x141d1eadc: sub r10, r8
    r10 = v5148;

    // 0x141d1eadf: sub r10, rdi
    r10 = v5156;

    // 0x141d1eaec: add rax, r10
    rax = t120;

    // 0x141d1eaef: add r9, qword ptr [rbp - 0x48]
    r9 = t121;

    // 0x141d1eaf3: add r9, r14
    r9 = v5182;

    // 0x141d1eaf6: add r9, rdi
    r9 = v5190;

    // 0x141d1eb03: add rcx, r9
    rcx = t122;

    // 0x141d1eb0a: add rcx, rax
    rcx = v5208;

    // 0x141d1eb16: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2794;

    // 0x141d1eb1d: mov ecx, r12d
    rcx = t123;

    // 0x141d1eb20: and ecx, eax
    rcx = t124;

    // 0x141d1eb22: add ecx, ecx
    rcx = t125;

    // 0x141d1eb24: lea edx, [r12 + rax]
    rdx = t126;

    // 0x141d1eb2d: and edx, esi
    rdx = t127;

    // 0x141d1eb2f: neg ecx
    rcx = t128;

    // 0x141d1eb31: lea r14d, [r12 + rcx]
    r14 = t129;

    // 0x141d1eb35: add r14d, 0x35535c8
    r14 = t130;

    // 0x141d1eb3c: and r14d, esi
    r14 = t131;

    // 0x141d1eb3f: mov rsi, r12
    rsi = v5241;

    // 0x141d1eb42: shr rsi, 0x1c
    rsi = t132;

    // 0x141d1eb46: mov rdi, r12
    rdi = v5241;

    // 0x141d1eb49: shr rdi, 0x1b
    rdi = t133;

    // 0x141d1eb4d: and edi, 0xb0d9e36
    rdi = t134;

    // 0x141d1eb57: setb cl
    rcx = t135;

    // 0x141d1eb5f: seta al
    rax = t136;

    // 0x141d1eb62: add esi, ecx
    rsi = t137;

    // 0x141d1eb6a: lea edx, [rsi + r10]
    rdx = t138;

    // 0x141d1eb6e: mov ebx, edx
    rbx = t138;

    // 0x141d1eb70: sub edx, edi
    rdx = t139;

    // 0x141d1eb72: sub edx, eax
    rdx = t140;

    // 0x141d1eb74: mov r15d, edx
    r15 = t140;

    // 0x141d1eb77: shl rdx, 0x1c
    rdx = t141;

    // 0x141d1eb7b: or r14, rdx
    r14 = t142;

    // 0x141d1eb83: and ebx, edx
    rbx = t143;

    // 0x141d1eb85: and r15d, edx
    r15 = t144;

    // 0x141d1eb88: mov r8, r12
    r8 = v5241;

    // 0x141d1eb8b: shr r8, 0x38
    r8 = t145;

    // 0x141d1eb8f: mov r9, r12
    r9 = v5241;

    // 0x141d1eb92: shr r9, 0x37
    r9 = t146;

    // 0x141d1eb96: and r9b, 0xb3
    r9 = t147;

    // 0x141d1eba0: sete dl
    rdx = t148;

    // 0x141d1eba3: and cl, dl
    rcx = t149;

    // 0x141d1eba8: setb r11b
    r11 = t150;

    // 0x141d1ebac: or r11b, cl
    r11 = t151;

    // 0x141d1ebb2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x141d1ebb6: mov r10, qword ptr [rcx + 8]
    r10 = v2048;

    // 0x141d1ebba: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x141d1ebc2: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2406;

    // 0x141d1ebcd: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x141d1ebd8: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x141d1ebe3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2856;

    // 0x141d1ebe7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3164;

    // 0x141d1ebf3: seta cl
    rcx = t152;

    // 0x141d1ebf6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3498;

    // 0x141d1ebfd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3752;

    // 0x141d1ec04: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3916;

    // 0x141d1ec0c: or edi, eax
    rdi = t153;

    // 0x141d1ec0e: neg edi
    rdi = t154;

    // 0x141d1ec16: sete dl
    rdx = t155;

    // 0x141d1ec19: and al, dl
    rax = t156;

    // 0x141d1ec1b: or al, cl
    rax = t157;

    // 0x141d1ec1d: add al, r9b
    rax = t158;

    // 0x141d1ec20: add r11b, r8b
    r11 = t159;

    // 0x141d1ec23: sub r11b, al
    r11 = t160;

    // 0x141d1ec26: add r11b, 0xd9
    r11 = t161;

    // 0x141d1ec2a: movzx eax, r11b
    rax = t162;

    // 0x141d1ec2e: shl rax, 0x38
    rax = t163;

    // 0x141d1ec3c: and r14, rcx
    r14 = t164;

    // 0x141d1ec3f: or r14, rax
    r14 = t165;

    // 0x141d1ec52: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4126;

    // 0x141d1ec56: or rdi, r9
    rdi = v5710;

    // 0x141d1ec59: sub r10, r14
    r10 = t166;

    // 0x141d1ec5c: imul rdi, r10
    rdi = t167;

    // 0x141d1ec66: mov ecx, r12d
    rcx = t168;

    // 0x141d1ec69: and ecx, r13d
    rcx = t169;

    // 0x141d1ec6c: mov eax, r12d
    rax = t170;

    // 0x141d1ec6f: and eax, 0x2f0b6d
    rax = t171;

    // 0x141d1ec74: add eax, eax
    rax = t172;

    // 0x141d1ec76: lea r15d, [r12 + 0x12f0b6d]
    r15 = t173;

    // 0x141d1ec7e: and r15d, r13d
    r15 = t174;

    // 0x141d1ec81: neg eax
    rax = t175;

    // 0x141d1ec83: lea r8d, [r12 + rax]
    r8 = t176;

    // 0x141d1ec87: add r8d, 0x12f0b6d
    r8 = t177;

    // 0x141d1ec8e: and r8d, r13d
    r8 = t178;

    // 0x141d1ec91: mov r11, r12
    r11 = v5241;

    // 0x141d1ec94: shr r11, 0x19
    r11 = t179;

    // 0x141d1ec98: mov esi, r11d
    rsi = t180;

    // 0x141d1ec9b: and esi, r13d
    rsi = t181;

    // 0x141d1ec9e: mov rbx, r12
    rbx = v5241;

    // 0x141d1eca1: shr rbx, 0x18
    rbx = t182;

    // 0x141d1eca5: and ebx, 0x676de5
    rbx = t183;

    // 0x141d1ecb0: seta al
    rax = t184;

    // 0x141d1ecb6: adc r11d, 0x33b6f2
    r11 = t185;

    // 0x141d1ecbd: mov ecx, r11d
    rcx = t185;

    // 0x141d1ecc0: sub ecx, ebx
    rcx = t186;

    // 0x141d1ecc2: sub ecx, eax
    rcx = t187;

    // 0x141d1ecc4: mov r15d, ecx
    r15 = t187;

    // 0x141d1ecc7: shl rcx, 0x19
    rcx = t188;

    // 0x141d1eccb: or r8, rcx
    r8 = t189;

    // 0x141d1ecce: and r15d, r13d
    r15 = t190;

    // 0x141d1ecd1: and r11d, r13d
    r11 = t191;

    // 0x141d1ecd4: mov r13, r12
    r13 = v5241;

    // 0x141d1ecd7: shr r13, 0x32
    r13 = t192;

    // 0x141d1ecdb: shr r12, 0x31
    r12 = t193;

    // 0x141d1ecdf: and r12d, 0x34ee
    r12 = t194;

    // 0x141d1eceb: seta cl
    rcx = t195;

    // 0x141d1ecf1: add ebx, eax
    rbx = t196;

    // 0x141d1ecf3: sete r15b
    r15 = t197;

    // 0x141d1ecf7: and r15d, eax
    r15 = t198;

    // 0x141d1ecfa: or r15d, ecx
    r15 = t199;

    // 0x141d1ecfd: or r15d, r12d
    r15 = t200;

    // 0x141d1ed03: adc r13w, 0
    r13 = t201;

    // 0x141d1ed08: sub r13d, r15d
    r13 = t202;

    // 0x141d1ed15: and rax, r8
    rax = t203;

    // 0x141d1ed18: add r13d, 0x1a77
    r13 = t204;

    // 0x141d1ed1f: shl r13, 0x32
    r13 = t205;

    // 0x141d1ed23: or rax, r13
    rax = t206;

    // 0x141d1ed26: mov r15, qword ptr [rbp - 0x50]
    r15 = v5104;

    // 0x141d1ed2a: or r15, qword ptr [rbp - 0x58]
    r15 = v5031;

    // 0x141d1ed2e: sub rax, r14
    rax = t207;

    // 0x141d1ed31: lea rcx, [rdi + r14]
    rcx = t208;

    // 0x141d1ed35: sub rax, rdi
    rax = t209;

    // 0x141d1ed38: sub r10, rdi
    r10 = t210;

    // 0x141d1ed3b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4349;

    // 0x141d1ed46: add rcx, rax
    rcx = v6084;

    // 0x141d1ed49: sub r10, rax
    r10 = v6094;

    // 0x141d1ed4c: mov rax, r15
    rax = v6069;

    // 0x141d1ed4f: mov r13, qword ptr [rbp - 0x70]
    r13 = v4650;

    // 0x141d1ed53: or rax, r13
    rax = v6126;

    // 0x141d1ed5a: add r10, rcx
    r10 = v6108;

    // 0x141d1ed5d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5516;

    // 0x141d1ed61: mov rax, rdx
    rax = v6147;

    // 0x141d1ed91: add r8, rcx
    r8 = v6160;

    // 0x141d1edbe: mov r11, r8
    r11 = v6179;

    // 0x141d1edd0: mov rbx, r8
    rbx = v6179;

    // 0x141d1ee05: mov rdx, r8
    rdx = v6179;

    // 0x141d1ee31: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x141d1ee35: mov rax, qword ptr [rbp - 0x18]
    rax = v5220;

    // 0x141d1ee61: mov rdx, r15
    rdx = v6069;

    // 0x141d1ee64: or rdx, rsi
    rdx = v6102;

    // 0x141d1ee67: mov rbx, rsi
    rbx = v6102;

    // 0x141d1ee6a: mov r14, r13
    r14 = v6126;

    // 0x141d1ee6d: or r9, r13
    r9 = v6126;

    // 0x141d1ee70: mov r10, qword ptr [rbp - 0x38]
    r10 = v4126;

    // 0x141d1ee74: or r9, r10
    r9 = v6555;

    // 0x141d1ee77: or r9, rdx
    r9 = v6557;

    // 0x141d1ee7a: mov rax, qword ptr [rbp - 0x60]
    rax = v5503;

    // 0x141d1ee7e: sub rax, rdi
    rax = t211;

    // 0x141d1ee81: imul rax, r9
    rax = t212;

    // 0x141d1ee85: add rax, rdi
    rax = t213;

    // 0x141d1ee8d: mov rax, qword ptr [rbp - 0xb8]
    rax = v4389;

    // 0x141d1ee9b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4574;

    // 0x141d1eea5: or rcx, qword ptr [rbp - 0xd8]
    rcx = v6615;

    // 0x141d1eeac: or rcx, r15
    rcx = v6622;

    // 0x141d1eeb9: imul rax, rcx
    rax = v6636;

    // 0x141d1eebd: mov rdi, rcx
    rdi = v6629;

    // 0x141d1eecd: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3290;

    // 0x141d1eed4: imul rcx, rsi
    rcx = v6654;

    // 0x141d1eeea: imul rax, rdi
    rax = v6671;

    // 0x141d1ef12: imul rax, qword ptr [rbp - 0x40]
    rax = t214;

    // 0x141d1ef17: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3971;

    // 0x141d1ef1e: mov rcx, r11
    rcx = v6708;

    // 0x141d1ef21: or rcx, r13
    rcx = v6710;

    // 0x141d1ef24: or rcx, r10
    rcx = t215;

    // 0x141d1ef27: or rcx, rdx
    rcx = v6719;

    // 0x141d1ef2a: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t216;

    // 0x141d1ef32: add rcx, rax
    rcx = t217;

    // 0x141d1ef4e: mov r13, qword ptr [rbp - 0x68]
    r13 = v5529;

    // 0x141d1ef52: mov rax, r13
    rax = v6773;

    // 0x141d1ef55: sub rax, rcx
    rax = t218;

    // 0x141d1ef62: add rdx, rax
    rdx = t219;

    // 0x141d1ef65: imul rdx, r9
    rdx = t220;

    // 0x141d1ef76: add rdx, rax
    rdx = t221;

    // 0x141d1ef81: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5559;

    // 0x141d1ef85: sub rax, rcx
    rax = v6801;

    // 0x141d1ef88: imul rax, r11
    rax = v6830;

    // 0x141d1ef8c: add rax, rcx
    rax = v6838;

    // 0x141d1ef99: add rsi, qword ptr [rbp - 0xd0]
    rsi = t222;

    // 0x141d1efaa: imul rcx, r11
    rcx = v6860;

    // 0x141d1efb8: imul r11, rdx
    r11 = v6866;

    // 0x141d1efc6: mov r9, qword ptr [rbp - 0x78]
    r9 = v5542;

    // 0x141d1efca: imul r8, r9
    r8 = t223;

    // 0x141d1efce: sub r9, rax
    r9 = t224;

    // 0x141d1efd1: imul rsi, r10
    rsi = t225;

    // 0x141d1efe3: imul rdi, r10
    rdi = t226;

    // 0x141d1efe7: imul r10, r9
    r10 = t227;

    // 0x141d1efeb: sub r13, rax
    r13 = t228;

    // 0x141d1efee: sub r13, r10
    r13 = t229;

    // 0x141d1eff5: sub r8, rax
    r8 = t230;

    // 0x141d1eff8: sub r8, r10
    r8 = t231;

    // 0x141d1effb: add r10, r13
    r10 = v6900;

    // 0x141d1effe: sub r8, r13
    r8 = v6932;

    // 0x141d1f001: add rax, r10
    rax = t232;

    // 0x141d1f004: sub r9, r10
    r9 = t233;

    // 0x141d1f00b: add rax, r8
    rax = v6956;

    // 0x141d1f00e: sub r9, r8
    r9 = v6964;

    // 0x141d1f015: add r9, rax
    r9 = v6976;

    // 0x141d1f020: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4686;

    // 0x141d1f027: sub r8, rsi
    r8 = t234;

    // 0x141d1f034: add rax, r8
    rax = t235;

    // 0x141d1f037: add rsi, qword ptr [rbp - 0x48]
    rsi = t236;

    // 0x141d1f045: add r8, rsi
    r8 = t237;

    // 0x141d1f04c: add r8, rax
    r8 = v7045;

    // 0x141d1f057: mov rsi, r11
    rsi = v6868;

    // 0x141d1f05a: sub rsi, rdi
    rsi = t238;

    // 0x141d1f067: add rax, rsi
    rax = t239;

    // 0x141d1f06e: sub rsi, rax
    rsi = v7078;

    // 0x141d1f071: add rdx, rsi
    rdx = t240;

    // 0x141d1f078: sub rsi, rdx
    rsi = v7100;

    // 0x141d1f07b: mov r8, rsi
    r8 = v7120;

    // 0x141d1f088: add rsi, r8
    rsi = t241;

    // 0x141d1f096: add rcx, rdi
    rcx = t242;

    // 0x141d1f099: add rcx, rax
    rcx = v7152;

    // 0x141d1f09c: add rcx, rdx
    rcx = v7160;

    // 0x141d1f09f: add rcx, rsi
    rcx = v7168;

    // 0x141d1f0ac: add rax, rcx
    rax = t243;

    // 0x141d1f0af: add rax, qword ptr [rbp - 0x18]
    rax = t244;

    // 0x141d1f0ba: pop rbp
    rbp = v2057;

    // 0x14041bf84: mov rsp, r12
    rsp = v6460;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6139;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6585;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6687;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6737;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6809;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6996;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7284;

    // 0x14001603c: mov rax, rcx
    rax = v7228;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7228;

    // 0x140016056: imul r10, r9
    r10 = t245;

    // 0x14001605a: mov rbx, r10
    rbx = v7372;

    // 0x14001605d: shr rbx, 0x20
    rbx = t246;

    // 0x140016061: mov rcx, r10
    rcx = v7372;

    // 0x140016064: shr rcx, 0x3c
    rcx = t247;

    // 0x140016068: shr rbx, cl
    rbx = t248;

    // 0x14001606b: xor rbx, r10
    rbx = t249;

    // 0x14001606e: imul rbx, r9
    rbx = t250;

    // 0x140016072: xor rbx, rax
    rbx = t251;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t252;

    // 0x140016099: xor rdi, rax
    rdi = t253;

    // 0x14001609c: xor rdi, rcx
    rdi = t254;

    // 0x14001609f: imul rbx, rdx
    rbx = t255;

    // 0x1400160aa: sub rax, rbx
    rax = t256;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7447;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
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
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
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
    *(uint8_t*)0x7fff001fee97 = t271;
    *(uint8_t*)0x7fff001fee96 = t272;
    *(uint8_t*)0x7fff001fee95 = t273;
    *(uint8_t*)0x7fff001fee94 = t274;
    *(uint8_t*)0x7fff001fee93 = t275;
    *(uint8_t*)0x7fff001fee92 = t276;
    *(uint8_t*)0x7fff001fee91 = t277;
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
    *(uint8_t*)0x7fff001feecf = t278;
    *(uint8_t*)0x7fff001feece = t279;
    *(uint8_t*)0x7fff001feecd = t280;
    *(uint8_t*)0x7fff001feecc = t281;
    *(uint8_t*)0x7fff001feecb = t282;
    *(uint8_t*)0x7fff001feeca = t283;
    *(uint8_t*)0x7fff001feec9 = t284;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001fef2f = t292;
    *(uint8_t*)0x7fff001fef2e = t293;
    *(uint8_t*)0x7fff001fef2d = t294;
    *(uint8_t*)0x7fff001fef2c = t295;
    *(uint8_t*)0x7fff001fef2b = t296;
    *(uint8_t*)0x7fff001fef2a = t297;
    *(uint8_t*)0x7fff001fef29 = t298;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t299;
    *(uint8_t*)0x7fff001fef3e = t300;
    *(uint8_t*)0x7fff001fef3d = t301;
    *(uint8_t*)0x7fff001fef3c = t302;
    *(uint8_t*)0x7fff001fef3b = t303;
    *(uint8_t*)0x7fff001fef3a = t304;
    *(uint8_t*)0x7fff001fef39 = t305;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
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
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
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

    // 0x140474ec7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14257f20e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14257f21f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d1e319: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d1e354: cmp rdx, rcx
    *(bytes<0>*)<sym> = t341;

    // 0x141d1e357: adc esi, 0
    *(bytes<0>*)<sym> = t342;

    // 0x141d1e36e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5cef55f347c721f;

    // 0x141d1e371: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d1e381: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5cef55f347c7220;

    // 0x141d1e43b: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t343;
    *(uint8_t*)0x7fff001fed8e = t344;
    *(uint8_t*)0x7fff001fed8d = t345;
    *(uint8_t*)0x7fff001fed8c = t346;
    *(uint8_t*)0x7fff001fed8b = t347;
    *(uint8_t*)0x7fff001fed8a = t348;
    *(uint8_t*)0x7fff001fed89 = t349;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x141d1e470: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t350;
    *(uint8_t*)0x7fff001fedf6 = t351;
    *(uint8_t*)0x7fff001fedf5 = t352;
    *(uint8_t*)0x7fff001fedf4 = t353;
    *(uint8_t*)0x7fff001fedf3 = t354;
    *(uint8_t*)0x7fff001fedf2 = t355;
    *(uint8_t*)0x7fff001fedf1 = t356;
    *(uint64_t*)0x7fff001fedf0 = v2856;

    // 0x141d1e478: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t357;
    *(uint8_t*)0x7fff001fee16 = t358;
    *(uint8_t*)0x7fff001fee15 = t359;
    *(uint8_t*)0x7fff001fee14 = t360;
    *(uint8_t*)0x7fff001fee13 = t361;
    *(uint8_t*)0x7fff001fee12 = t362;
    *(uint8_t*)0x7fff001fee11 = t363;
    *(uint64_t*)0x7fff001fee10 = v3164;

    // 0x141d1e4d5: cmp r11, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x141d1e4e0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3290;

    // 0x141d1e4eb: and r10d, edi
    *(bytes<0>*)<sym> = t365;

    // 0x141d1e519: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t366;
    *(uint8_t*)0x7fff001fedee = t367;
    *(uint8_t*)0x7fff001feded = t368;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint8_t*)0x7fff001fedeb = t370;
    *(uint8_t*)0x7fff001fedea = t371;
    *(uint8_t*)0x7fff001fede9 = t372;
    *(uint64_t*)0x7fff001fede8 = v3354;

    // 0x141d1e533: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t373;
    *(uint8_t*)0x7fff001fed4e = t374;
    *(uint8_t*)0x7fff001fed4d = t375;
    *(uint8_t*)0x7fff001fed4c = t376;
    *(uint8_t*)0x7fff001fed4b = t377;
    *(uint8_t*)0x7fff001fed4a = t378;
    *(uint8_t*)0x7fff001fed49 = t379;
    *(uint64_t*)0x7fff001fed48 = v3379;

    // 0x141d1e54d: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xad9423c9ca8cecdb;

    // 0x141d1e554: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3427;

    // 0x141d1e568: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xad9423c9ca8cecdc;

    // 0x141d1e596: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3498;

    // 0x141d1e5a9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x826647e9f240e954;

    // 0x141d1e62f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3652;

    // 0x141d1e653: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3536;

    // 0x141d1e687: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x1;
    *(uint8_t*)0x7fff001feda1 = 0x60;
    *(uint64_t*)0x7fff001feda0 = v3752;

    // 0x141d1e711: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3916;

    // 0x141d1e71d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x4c;
    *(uint8_t*)0x7fff001fee06 = 0xc4;
    *(uint8_t*)0x7fff001fee05 = 0xb;
    *(uint8_t*)0x7fff001fee04 = 0x6b;
    *(uint8_t*)0x7fff001fee03 = 0x8a;
    *(uint8_t*)0x7fff001fee02 = 0x7f;
    *(uint8_t*)0x7fff001fee01 = 0x63;
    *(uint64_t*)0x7fff001fee00 = v3624;

    // 0x141d1e739: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3971;

    // 0x141d1e787: cmp r14, rax
    *(bytes<0>*)<sym> = t380;

    // 0x141d1e7b2: movzx ecx, bl
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x141d1e7b5: and r8d, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x141d1e7b8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t384;
    *(uint8_t*)0x7fff001fedfe = t385;
    *(uint8_t*)0x7fff001fedfd = t386;
    *(uint8_t*)0x7fff001fedfc = t387;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v4126;

    // 0x141d1e7c9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t391;
    *(uint8_t*)0x7fff001fed66 = t392;
    *(uint8_t*)0x7fff001fed65 = t393;
    *(uint8_t*)0x7fff001fed64 = t394;
    *(uint8_t*)0x7fff001fed63 = t395;
    *(uint8_t*)0x7fff001fed62 = t396;
    *(uint8_t*)0x7fff001fed61 = t397;
    *(uint64_t*)0x7fff001fed60 = v4162;

    // 0x141d1e851: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v4326;

    // 0x141d1e865: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4349;

    // 0x141d1e885: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4389;

    // 0x141d1e8cd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4476;

    // 0x141d1e8ef: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x141d1e919: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4574;

    // 0x141d1e953: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4650;

    // 0x141d1e964: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t405;
    *(uint8_t*)0x7fff001fed76 = t406;
    *(uint8_t*)0x7fff001fed75 = t407;
    *(uint8_t*)0x7fff001fed74 = t408;
    *(uint8_t*)0x7fff001fed73 = t409;
    *(uint8_t*)0x7fff001fed72 = t410;
    *(uint8_t*)0x7fff001fed71 = t411;
    *(uint64_t*)0x7fff001fed70 = v4686;

    // 0x141d1ea90: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5031;

    // 0x141d1eac8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5104;

    // 0x141d1eb0d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t412;
    *(uint8_t*)0x7fff001fee1e = t413;
    *(uint8_t*)0x7fff001fee1d = t414;
    *(uint8_t*)0x7fff001fee1c = t415;
    *(uint8_t*)0x7fff001fee1b = t416;
    *(uint8_t*)0x7fff001fee1a = t417;
    *(uint8_t*)0x7fff001fee19 = t418;
    *(uint64_t*)0x7fff001fee18 = v5220;

    // 0x141d1eb1d: mov ecx, r12d
    *(bytes<0>*)<sym> = t419;

    // 0x141d1eb20: and ecx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x141d1eb22: add ecx, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x141d1eb24: lea edx, [r12 + rax]
    *(bytes<0>*)<sym> = t422;

    // 0x141d1eb2d: and edx, esi
    *(bytes<0>*)<sym> = t423;

    // 0x141d1eb2f: neg ecx
    *(bytes<0>*)<sym> = t424;

    // 0x141d1eb31: lea r14d, [r12 + rcx]
    *(bytes<0>*)<sym> = t425;

    // 0x141d1eb35: add r14d, 0x35535c8
    *(bytes<0>*)<sym> = t426;

    // 0x141d1eb3c: and r14d, esi
    *(bytes<0>*)<sym> = t427;

    // 0x141d1eb4d: and edi, 0xb0d9e36
    *(bytes<0>*)<sym> = t428;

    // 0x141d1eb55: cmp edx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x141d1eb5c: cmp r14d, edx
    *(bytes<0>*)<sym> = t430;

    // 0x141d1eb62: add esi, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x141d1eb6a: lea edx, [rsi + r10]
    *(bytes<0>*)<sym> = t432;

    // 0x141d1eb70: sub edx, edi
    *(bytes<0>*)<sym> = t433;

    // 0x141d1eb72: sub edx, eax
    *(bytes<0>*)<sym> = t434;

    // 0x141d1eb83: and ebx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x141d1eb85: and r15d, edx
    *(bytes<0>*)<sym> = t436;

    // 0x141d1eb9a: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t437;

    // 0x141d1eba5: cmp ebx, r10d
    *(bytes<0>*)<sym> = t438;

    // 0x141d1ebaf: cmp r15d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x141d1ebbe: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t440;
    *(uint8_t*)0x7fff001fedd6 = t441;
    *(uint8_t*)0x7fff001fedd5 = t442;
    *(uint8_t*)0x7fff001fedd4 = t443;
    *(uint8_t*)0x7fff001fedd3 = t444;
    *(uint8_t*)0x7fff001fedd2 = t445;
    *(uint8_t*)0x7fff001fedd1 = t446;
    *(uint64_t*)0x7fff001fedd0 = v5503;

    // 0x141d1ebc9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5516;

    // 0x141d1ebd4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t447;
    *(uint8_t*)0x7fff001fedce = t448;
    *(uint8_t*)0x7fff001fedcd = t449;
    *(uint8_t*)0x7fff001fedcc = t450;
    *(uint8_t*)0x7fff001fedcb = t451;
    *(uint8_t*)0x7fff001fedca = t452;
    *(uint8_t*)0x7fff001fedc9 = t453;
    *(uint64_t*)0x7fff001fedc8 = v5529;

    // 0x141d1ebdf: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t454;
    *(uint8_t*)0x7fff001fedbe = t455;
    *(uint8_t*)0x7fff001fedbd = t456;
    *(uint8_t*)0x7fff001fedbc = t457;
    *(uint8_t*)0x7fff001fedbb = t458;
    *(uint8_t*)0x7fff001fedba = t459;
    *(uint8_t*)0x7fff001fedb9 = t460;
    *(uint64_t*)0x7fff001fedb8 = v5542;

    // 0x141d1ebef: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5559;

    // 0x141d1ec08: mov qword ptr [rbx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5576;

    // 0x141d1ec0c: or edi, eax
    *(bytes<0>*)<sym> = t461;

    // 0x141d1ec0e: neg edi
    *(bytes<0>*)<sym> = t462;

    // 0x141d1ec10: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t463;

    // 0x141d1ec2a: movzx eax, r11b
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x141d1ec66: mov ecx, r12d
    *(bytes<0>*)<sym> = t419;

    // 0x141d1ec69: and ecx, r13d
    *(bytes<0>*)<sym> = t466;

    // 0x141d1ec6c: mov eax, r12d
    *(bytes<0>*)<sym> = t419;

    // 0x141d1ec6f: and eax, 0x2f0b6d
    *(bytes<0>*)<sym> = t467;

    // 0x141d1ec74: add eax, eax
    *(bytes<0>*)<sym> = t468;

    // 0x141d1ec76: lea r15d, [r12 + 0x12f0b6d]
    *(bytes<0>*)<sym> = t469;

    // 0x141d1ec7e: and r15d, r13d
    *(bytes<0>*)<sym> = t470;

    // 0x141d1ec81: neg eax
    *(bytes<0>*)<sym> = t471;

    // 0x141d1ec83: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t472;

    // 0x141d1ec87: add r8d, 0x12f0b6d
    *(bytes<0>*)<sym> = t473;

    // 0x141d1ec8e: and r8d, r13d
    *(bytes<0>*)<sym> = t474;

    // 0x141d1ec98: mov esi, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x141d1ec9b: and esi, r13d
    *(bytes<0>*)<sym> = t476;

    // 0x141d1eca5: and ebx, 0x676de5
    *(bytes<0>*)<sym> = t477;

    // 0x141d1ecad: cmp r8d, r15d
    *(bytes<0>*)<sym> = t478;

    // 0x141d1ecb3: cmp r15d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x141d1ecb6: adc r11d, 0x33b6f2
    *(bytes<0>*)<sym> = t480;

    // 0x141d1ecc0: sub ecx, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x141d1ecc2: sub ecx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x141d1ecce: and r15d, r13d
    *(bytes<0>*)<sym> = t483;

    // 0x141d1ecd1: and r11d, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x141d1ecdf: and r12d, 0x34ee
    *(bytes<0>*)<sym> = t485;

    // 0x141d1ece8: cmp r15d, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x141d1ecf1: add ebx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x141d1ecf7: and r15d, eax
    *(bytes<0>*)<sym> = t488;

    // 0x141d1ecfa: or r15d, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x141d1ecfd: or r15d, r12d
    *(bytes<0>*)<sym> = t490;

    // 0x141d1ed00: cmp r11d, esi
    *(bytes<0>*)<sym> = t491;

    // 0x141d1ed08: sub r13d, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x141d1ed18: add r13d, 0x1a77
    *(bytes<0>*)<sym> = t493;

    // 0x141d1eddf: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1ede4: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x2efe44c;

    // 0x141d1ee18: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1ee23: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1ee2e: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x6144b5f;

    // 0x141d1ee39: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t494;
    *(uint8_t*)0x7fff001fee46 = t495;
    *(uint8_t*)0x7fff001fee45 = t496;
    *(uint8_t*)0x7fff001fee44 = t497;
    *(uint8_t*)0x7fff001fee43 = t498;
    *(uint8_t*)0x7fff001fee42 = t499;
    *(uint8_t*)0x7fff001fee41 = t500;
    *(uint64_t*)0x7fff001fee40 = v6462;

    // 0x141d1ee3d: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v6139;

    // 0x141d1ee88: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
    *(uint64_t*)0x7fff001fee70 = v6585;

    // 0x141d1eed8: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6656;

    // 0x141d1ef00: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6687;

    // 0x141d1ef35: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
    *(uint64_t*)0x7fff001fef60 = v6737;

    // 0x141d1ef79: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t522;
    *(uint8_t*)0x7fff001fef96 = t523;
    *(uint8_t*)0x7fff001fef95 = t524;
    *(uint8_t*)0x7fff001fef94 = t525;
    *(uint8_t*)0x7fff001fef93 = t526;
    *(uint8_t*)0x7fff001fef92 = t527;
    *(uint8_t*)0x7fff001fef91 = t528;
    *(uint64_t*)0x7fff001fef90 = v6809;

    // 0x141d1f018: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
    *(uint64_t*)0x7fff001fefb0 = v6996;

    // 0x141d1f04f: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t536;
    *(uint8_t*)0x7fff001fefde = t537;
    *(uint8_t*)0x7fff001fefdd = t538;
    *(uint8_t*)0x7fff001fefdc = t539;
    *(uint8_t*)0x7fff001fefdb = t540;
    *(uint8_t*)0x7fff001fefda = t541;
    *(uint8_t*)0x7fff001fefd9 = t542;
    *(uint64_t*)0x7fff001fefd8 = v7057;

    // 0x14041bf87: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x14041bf8c;

    // 0x14041bf94: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x14041bf98;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t543;
    *(uint8_t*)0x7fff001feff6 = t544;
    *(uint8_t*)0x7fff001feff5 = t545;
    *(uint8_t*)0x7fff001feff4 = t546;
    *(uint8_t*)0x7fff001feff3 = t547;
    *(uint8_t*)0x7fff001feff2 = t548;
    *(uint8_t*)0x7fff001feff1 = t549;
    *(uint64_t*)0x7fff001feff0 = v7240;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t550;
    *(uint8_t*)0x7fff001fefee = t551;
    *(uint8_t*)0x7fff001fefed = t552;
    *(uint8_t*)0x7fff001fefec = t553;
    *(uint8_t*)0x7fff001fefeb = t554;
    *(uint8_t*)0x7fff001fefea = t555;
    *(uint8_t*)0x7fff001fefe9 = t556;
    *(uint64_t*)0x7fff001fefe8 = v7248;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v7280;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v7278;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff047 = t571;
    *(uint8_t*)0x7fff001ff046 = t572;
    *(uint8_t*)0x7fff001ff045 = t573;
    *(uint8_t*)0x7fff001ff044 = t574;
    *(uint8_t*)0x7fff001ff043 = t575;
    *(uint8_t*)0x7fff001ff042 = t576;
    *(uint8_t*)0x7fff001ff041 = t577;
    *(uint64_t*)0x7fff001ff040 = v7234;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x69b39e10550166de: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t578;
    *(uint8_t*)0x69b39e10550166de = t578;

    // 0x69b39e10550166e0: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t579;
    *(uint8_t*)0x69b39e10550166de = t579;

    // 0x69b39e10550166e2: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t580;
    *(uint8_t*)0x69b39e10550166de = t580;

    // 0x69b39e10550166e4: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t581;
    *(uint8_t*)0x69b39e10550166de = t581;

    // 0x69b39e10550166e6: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t582;
    *(uint8_t*)0x69b39e10550166de = t582;

    // 0x69b39e10550166e8: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t583;
    *(uint8_t*)0x69b39e10550166de = t583;

    // 0x69b39e10550166ea: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t584;
    *(uint8_t*)0x69b39e10550166de = t584;

    // 0x69b39e10550166ec: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t585;
    *(uint8_t*)0x69b39e10550166de = t585;

    // 0x69b39e10550166ee: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t586;
    *(uint8_t*)0x69b39e10550166de = t586;

    // 0x69b39e10550166f0: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t587;
    *(uint8_t*)0x69b39e10550166de = t587;

    // 0x69b39e10550166f2: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t588;
    *(uint8_t*)0x69b39e10550166de = t588;

    // 0x69b39e10550166f4: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t589;
    *(uint8_t*)0x69b39e10550166de = t589;

    // 0x69b39e10550166f6: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t590;
    *(uint8_t*)0x69b39e10550166de = t590;

    // 0x69b39e10550166f8: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t591;
    *(uint8_t*)0x69b39e10550166de = t591;

    // 0x69b39e10550166fa: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t592;
    *(uint8_t*)0x69b39e10550166de = t592;

    // 0x69b39e10550166fc: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t593;
    *(uint8_t*)0x69b39e10550166de = t593;

    // 0x69b39e10550166fe: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t594;
    *(uint8_t*)0x69b39e10550166de = t594;

    // 0x69b39e1055016700: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t595;
    *(uint8_t*)0x69b39e10550166de = t595;

    // 0x69b39e1055016702: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t596;
    *(uint8_t*)0x69b39e10550166de = t596;

    // 0x69b39e1055016704: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t597;
    *(uint8_t*)0x69b39e10550166de = t597;

    // 0x69b39e1055016706: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t598;
    *(uint8_t*)0x69b39e10550166de = t598;

    // 0x69b39e1055016708: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t599;
    *(uint8_t*)0x69b39e10550166de = t599;

    // 0x69b39e105501670a: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t600;
    *(uint8_t*)0x69b39e10550166de = t600;

    // 0x69b39e105501670c: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t601;
    *(uint8_t*)0x69b39e10550166de = t601;

    // 0x69b39e105501670e: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t602;
    *(uint8_t*)0x69b39e10550166de = t602;

    // 0x69b39e1055016710: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t603;
    *(uint8_t*)0x69b39e10550166de = t603;

    // 0x69b39e1055016712: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t604;
    *(uint8_t*)0x69b39e10550166de = t604;

    // 0x69b39e1055016714: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t605;
    *(uint8_t*)0x69b39e10550166de = t605;

    // 0x69b39e1055016716: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t606;
    *(uint8_t*)0x69b39e10550166de = t606;

    // 0x69b39e1055016718: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t607;
    *(uint8_t*)0x69b39e10550166de = t607;

    // 0x69b39e105501671a: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t608;
    *(uint8_t*)0x69b39e10550166de = t608;

    // 0x69b39e105501671c: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t609;
    *(uint8_t*)0x69b39e10550166de = t609;

    // 0x69b39e105501671e: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t610;
    *(uint8_t*)0x69b39e10550166de = t610;

    // 0x69b39e1055016720: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t611;
    *(uint8_t*)0x69b39e10550166de = t611;

    // 0x69b39e1055016722: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t612;
    *(uint8_t*)0x69b39e10550166de = t612;

    // 0x69b39e1055016724: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t613;
    *(uint8_t*)0x69b39e10550166de = t613;

    // 0x69b39e1055016726: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t614;
    *(uint8_t*)0x69b39e10550166de = t614;

    // 0x69b39e1055016728: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t615;
    *(uint8_t*)0x69b39e10550166de = t615;

    // 0x69b39e105501672a: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t616;
    *(uint8_t*)0x69b39e10550166de = t616;

    // 0x69b39e105501672c: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t617;
    *(uint8_t*)0x69b39e10550166de = t617;

    // 0x69b39e105501672e: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t618;
    *(uint8_t*)0x69b39e10550166de = t618;

    // 0x69b39e1055016730: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t619;
    *(uint8_t*)0x69b39e10550166de = t619;

    // 0x69b39e1055016732: add byte ptr [rax], al
    *(uint8_t*)0x69b39e10550166de = t620;
    *(uint8_t*)0x69b39e10550166de = t620;
```
