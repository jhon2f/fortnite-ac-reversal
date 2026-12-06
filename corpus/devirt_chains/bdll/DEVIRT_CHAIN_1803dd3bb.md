# Devirtualized pseudocode — chain bdll_1803dd3bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dd3bb` |
| seed | `0x963d71222a971250` |
| insns_emulated | `3694` |
| expected_insns | `975` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b0f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 986 |
| raw mem_writes | 6369 |
| stmts after lifting | 2267 |
| constant-only writes before fold | 1107 |
| constant-only writes after fold  | 1107 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b11
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x40 + v2792)
    t3 = (v2807 & v2796)
    t4 = (v2816 >> 0x29)
    t5 = zext<?>(v2833)
    t6 = (v2834 << 0x29)
    t7 = (v2842 | v2809)
    t8 = (v2902 - v2849)
    t9 = (v2849 + v2914)
   t10 = zext<?>(v2970)
   t11 = zext<?>(v2975)
   t12 = (v2983 >> 0x15)
   t13 = concat(0x0, ((v3001 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3009)
   t15 = (v3018 << 0x15)
   t16 = (v2976 | v3020)
   t17 = (v3034 >> 0x2a)
   t18 = concat(0x0, ((v3057 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3061)
   t20 = zext<?>(v3069)
   t21 = zext<?>(v3078)
   t22 = (v3070 << 0x2a)
   t23 = (v3027 & v3093)
   t24 = (v3095 | v3086)
   t25 = (v3109 >> 0x3f)
   t26 = concat(extract<63:8>(v3079), ((v3123 == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, (((v3001 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)))
   t28 = concat(0x0, ((((v3001 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3111)))
   t29 = zext<?>(v3142)
   t30 = (v3143 << 0x3f)
   t31 = ((extract<0:0>((v3102 >> 0x3f)) == 0) ? v3102 : (v3102 & (v3102 - 0x8000000000000000)))
   t32 = (v3153 - v2918)
   t33 = (v3155 + v3145)
   t34 = (v2904 - v2914)
   t35 = (v3245 ^ v3243)
   t36 = (v3247 * v3243)
   t37 = (v3258 >> 0x3c)
   t38 = (v3267 >> 0x20)
   t39 = (v3269 >> (zext<64>(extract<7:0>(v3260)) & 0x3f))
   t40 = (v3285 ^ v3283)
   t41 = (v3287 * v3283)
   t42 = (v3298 >> 0x3c)
   t43 = (v3307 >> 0x20)
   t44 = (v3309 >> (zext<64>(extract<7:0>(v3300)) & 0x3f))
   t45 = (v3276 ^ v3254)
   t46 = (v3323 * v3243)
   t47 = (v3316 ^ v3294)
   t48 = (v3334 * v3283)
   t49 = (v3341 ^ v3330)
   t50 = (v3352 ^ v3345)
   t51 = (v3363 ^ v3361)
   t52 = (v3365 * v3361)
   t53 = (v3376 >> 0x3c)
   t54 = (v3385 >> 0x20)
   t55 = (v3387 >> (zext<64>(extract<7:0>(v3378)) & 0x3f))
   t56 = (v3394 ^ v3372)
   t57 = (v3401 * v3361)
   t58 = (v3408 ^ v3330)
   t59 = (v3419 ^ v3412)
   t60 = (v3421 | v3354)
   t61 = concat(0x0, ((v3455 == 1) ? 0x1 : 0x0))
   t62 = (v3461 ^ v3459)
   t63 = (v3463 * v3459)
   t64 = (v3474 >> 0x3c)
   t65 = (v3483 >> 0x20)
   t66 = (v3485 >> (zext<64>(extract<7:0>(v3476)) & 0x3f))
   t67 = (v3492 ^ v3470)
   t68 = (v3499 * v3459)
   t69 = (v3506 ^ v3330)
   t70 = concat(0x0, ((v3525 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v3531)
   t72 = (v3550 * v3532)
   t73 = (v3552 + v2234)
   t74 = zext<?>(v3880)
   t75 = zext<?>(v3883)
   t76 = (v3891 >> 0x18)
   t77 = concat(0x0, ((v3920 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v3928)
   t79 = (v3937 << 0x18)
   t80 = (v3884 | v3939)
   t81 = (v2792 >> 0x30)
   t82 = concat(0x0, ((v3972 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v3976)
   t84 = zext<?>(v3984)
   t85 = (v3993 & v3946)
   t86 = (v3985 << 0x30)
   t87 = (v3995 | v4002)
   t88 = concat(extract<63:8>(v3946), 0x0)
   t89 = (v2900 - v4009)
   t90 = (0x8 + v4189)
   t91 = (v4191 & v4193)
   t92 = (v4202 >> 0x29)
   t93 = zext<?>(v4219)
   t94 = (v4220 << 0x29)
   t95 = (v4228 | v4195)
   t96 = (v4189 + v4244)
   t97 = (v4251 - v4235)
   t98 = (v4261 + v4253)
   t99 = (v4273 + v4235)
  t100 = zext<?>(v4285)
  t101 = zext<?>(v4288)
  t102 = zext<?>(v4296)
  t103 = zext<?>(v4299)
  t104 = (v4307 >> 0x15)
  t105 = zext<?>(v4316)
  t106 = zext<?>(v4319)
  t107 = zext<?>(v4335)
  t108 = (v4336 << 0x15)
  t109 = (v4300 | v4346)
  t110 = zext<?>(v4360)
  t111 = (v4368 >> 0x2a)
  t112 = zext<?>(v4377)
  t113 = zext<?>(v4380)
  t114 = zext<?>(v4396)
  t115 = (v4353 & v4405)
  t116 = zext<?>(v4414)
  t117 = (v4397 << 0x2a)
  t118 = (v4407 | v4422)
  t119 = (v4436 >> 0x3f)
  t120 = concat(extract<63:8>(v4415), (((~(v4447) & ~(v4451)) == 1) ? 0x1 : 0x0))
  t121 = concat(extract<63:8>(v4415), ((((~(v4447) & ~(v4451)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4438)))
  t122 = zext<?>(v4463)
  t123 = (v4464 << 0x3f)
  t124 = ((extract<0:0>((v4429 >> 0x3f)) == 0) ? v4429 : (v4429 & (v4429 - 0x8000000000000000)))
  t125 = (v4474 - v4277)
  t126 = (v4476 + v4466)
  t127 = (v3651 - v4277)
  t128 = (v4584 + v4544)
  t129 = (v4633 + v4625)
  t130 = (v4812 ^ v4808)
  t131 = (v4814 * v4808)
  t132 = (v4825 >> 0x3c)
  t133 = (v4834 >> 0x20)
  t134 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
  t135 = (v4843 ^ v4821)
  t136 = (v4850 * v4808)
  t137 = (v4857 ^ v3330)
  t138 = (v4868 + v4861)
  t139 = (v4880 ^ v4878)
  t140 = (v4882 * v4878)
  t141 = (v4893 >> 0x3c)
  t142 = (v4902 >> 0x20)
  t143 = (v4904 >> (zext<64>(extract<7:0>(v4895)) & 0x3f))
  t144 = (v4920 ^ v4918)
  t145 = (v4922 * v4918)
  t146 = (v4933 >> 0x3c)
  t147 = (v4942 >> 0x20)
  t148 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
  t149 = (v4911 ^ v4889)
  t150 = (v4958 * v4878)
  t151 = (v4951 ^ v4929)
  t152 = (v4969 * v4918)
  t153 = (v4976 ^ v4965)
  t154 = (v4987 ^ v4980)
  t155 = (v4998 ^ v4996)
  t156 = (v5000 * v4996)
  t157 = (v5011 >> 0x3c)
  t158 = (v5020 >> 0x20)
  t159 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
  t160 = (v5029 ^ v5007)
  t161 = (v5036 * v4996)
  t162 = (v5043 ^ v4965)
  t163 = (v5054 ^ v5047)
  t164 = (v4870 * v3532)
  t165 = (v5119 - v5078)
  t166 = (v5056 | v4989)
  t167 = concat(extract<63:8>(v5133), ((v5138 == 1) ? 0x1 : 0x0))
  t168 = (v5144 ^ v5142)
  t169 = (v5146 * v5142)
  t170 = (v5157 >> 0x3c)
  t171 = (v5166 >> 0x20)
  t172 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
  t173 = (v5175 ^ v5153)
  t174 = (v5182 * v5142)
  t175 = concat(0x0, (0x1 & ((v5138 == 1) ? 0x1 : 0x0)))
  t176 = (v5189 ^ v4965)
  t177 = concat(0x0, ((v5222 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5229)
  t179 = (v5234 ^ v5232)
  t180 = (v5236 * v5232)
  t181 = (v5247 >> 0x3c)
  t182 = (v5256 >> 0x20)
  t183 = (v5258 >> (zext<64>(extract<7:0>(v5249)) & 0x3f))
  t184 = zext<?>(v5272)
  t185 = (v5265 ^ v5243)
  t186 = (v5291 * v5232)
  t187 = (v5298 ^ v4965)
  t188 = (v5129 + v5078)
  t189 = (v5302 - v5309)
  t190 = (v5325 + v5317)
  t191 = (v5327 * v5273)
  t192 = (v5377 + v5309)
  t193 = -(v5547)
  t194 = (v5557 - v5381)
  t195 = (v5793 + v5785)
  t196 = (v5795 + v5752)
  t197 = (v5846 ^ v5842)
  t198 = (v5848 * v5842)
  t199 = (v5859 >> 0x3c)
  t200 = (v5868 >> 0x20)
  t201 = (v5870 >> (zext<64>(extract<7:0>(v5861)) & 0x3f))
  t202 = (v5884 + v5834)
  t203 = (v5877 ^ v5855)
  t204 = (v5894 * v5842)
  t205 = (v5907 ^ v5905)
  t206 = (v5909 * v5905)
  t207 = (v5920 >> 0x3c)
  t208 = (v5929 >> 0x20)
  t209 = (v5931 >> (zext<64>(extract<7:0>(v5922)) & 0x3f))
  t210 = (v5938 ^ v5916)
  t211 = (v5945 * v5905)
  t212 = (v5901 ^ v5952)
  t213 = (v5963 ^ v5956)
  t214 = (v5974 ^ v5972)
  t215 = (v5976 * v5972)
  t216 = (v5987 >> 0x3c)
  t217 = (v5996 >> 0x20)
  t218 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
  t219 = (v6005 ^ v5983)
  t220 = (v6012 * v5972)
  t221 = (v6019 ^ v5952)
  t222 = (v6030 ^ v6023)
  t223 = (v5844 ^ v6039)
  t224 = (v6041 * v6039)
  t225 = (v6052 >> 0x3c)
  t226 = (v6061 >> 0x20)
  t227 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
  t228 = (v6032 | v5965)
  t229 = (v6070 ^ v6048)
  t230 = (v6084 * v6039)
  t231 = (v6091 ^ v5952)
  t232 = (v6102 ^ v6095)
  t233 = (v6104 | v6077)
  t234 = concat(extract<63:8>(v6048), ((v6133 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (0x1 | ((v6133 == 1) ? 0x1 : 0x0)))
  t236 = zext<?>(v6606)
  t237 = (v6665 + v6655)
  t238 = (v5381 + v3586)
  t239 = (v6705 + v6697)
  t240 = concat(extract<63:8>(v6732), 0x1)
  t241 = concat(extract<63:8>(v6732), 0x35)
  t242 = zext<?>(v6775)
  t243 = zext<?>(v6785)
  t244 = zext<?>(v6795)
  t245 = (v6803 - v6805)
  t246 = (v6815 * v6773)
  t247 = (v6823 + v6819)
  t248 = (v6819 - v6835)
  t249 = (v6847 + v6839)
  t250 = (v6849 * v6783)
  t251 = (v6839 - v6857)
  t252 = (v6880 + v6872)
  t253 = (v6915 + v6907)
  t254 = (v6807 * v6956)
  t255 = (v6965 + v6805)
  t256 = (v7005 * v6956)
  t257 = (v7036 * v7038)
  t258 = (v7038 - v7044)
  t259 = (v7054 * v7046)
  t260 = (v7062 - v7056)
  t261 = (v7078 + v7056)
  t262 = (v7046 - v7082)
  t263 = (v7098 * v6783)
  t264 = (v7082 + v7100)
  t265 = -(v7104)
  t266 = (v7082 + v7044)
  t267 = (v7120 + v7128)
  t268 = (v7090 - v7128)
  t269 = (v7040 - v7106)
  t270 = (v7146 - v7044)
  t271 = (v7154 - v7100)
  t272 = concat(extract<63:8>(v7182), 0x34)
  t273 = concat(extract<63:8>(v7182), 0x35)
  t274 = (v7287 - v7285)
  t275 = (v7289 * v6963)
  t276 = (v7297 + v7285)
  t277 = (v7592 + v7584)
  t278 = (v7606 + v7614)
  t279 = (v6835 + v3567)
  t280 = (v7628 + v6857)
  t281 = (v7676 + v7668)
  t282 = (v7678 + v6732)
  t283 = (v7912 * v7910)
  t284 = (v7918 >> 0x20)
  t285 = (v7927 >> 0x3c)
  t286 = (v7920 >> (zext<64>(extract<7:0>(v7929)) & 0x3f))
  t287 = (v7914 ^ v7936)
  t288 = (v7974 * v7910)
  t289 = (v7981 ^ v7748)
  t290 = (v8036 * v7985)
  t291 = (v8042 ^ v8038)
  t292 = zext<?>(v8064)
  t293 = (v8074 * v7985)
  t294 = (v8080 ^ v8076)
  t295 = (((~(v8129) & ~(v8133)) == 1) ? v8082 : v8125)
  t296 = (v8137 * v7985)
  t297 = (v8143 ^ v7748)
  t298 = (v8156 ^ v8139)
  t299 = (v8170 * v7985)
  t300 = (v8176 - v8172)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2247)
  t358 = extract<55:48>(v2247)
  t359 = extract<47:40>(v2247)
  t360 = extract<39:32>(v2247)
  t361 = extract<31:24>(v2247)
  t362 = extract<23:16>(v2247)
  t363 = extract<15:8>(v2247)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = (v2809 - v2800)
  t386 = (extract<31:0>(v2818) + zext<?>(v2827))
  t387 = extract<31:0>((0x40 + v2792))
  t388 = (v2970 & 0x1fffff)
  t389 = (v2975 - 0x40)
  t390 = (extract<31:0>(v2985) + extract<31:0>(v3007))
  t391 = (v3009 & 0x1fffff)
  t392 = (extract<31:0>(v3059) & extract<31:0>(v3007))
  t393 = (v3061 + extract<31:0>(v3036))
  t394 = (v3009 | v3069)
  t395 = (v3078 & 0x1fffff)
  t396 = ((((v3001 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3111))
  t397 = zext<?>(v3141)
  t398 = (v3510 - v3517)
  t399 = (extract<31:0>(v3529) & extract<31:0>(v3457))
  t400 = extract<63:56>(v3532)
  t401 = extract<55:48>(v3532)
  t402 = extract<47:40>(v3532)
  t403 = extract<39:32>(v3532)
  t404 = extract<31:24>(v3531)
  t405 = extract<23:16>(v3531)
  t406 = extract<15:8>(v3531)
  t407 = extract<63:56>(v3567)
  t408 = extract<55:48>(v3567)
  t409 = extract<47:40>(v3567)
  t410 = extract<39:32>(v3567)
  t411 = extract<31:24>(v3567)
  t412 = extract<23:16>(v3567)
  t413 = extract<15:8>(v3567)
  t414 = extract<63:56>(v3599)
  t415 = extract<55:48>(v3599)
  t416 = extract<47:40>(v3599)
  t417 = extract<39:32>(v3599)
  t418 = extract<31:24>(v3599)
  t419 = extract<23:16>(v3599)
  t420 = extract<15:8>(v3599)
  t421 = extract<63:56>(v3612)
  t422 = extract<55:48>(v3612)
  t423 = extract<47:40>(v3612)
  t424 = extract<39:32>(v3612)
  t425 = extract<31:24>(v3612)
  t426 = extract<23:16>(v3612)
  t427 = extract<15:8>(v3612)
  t428 = extract<63:56>(v3625)
  t429 = extract<55:48>(v3625)
  t430 = extract<47:40>(v3625)
  t431 = extract<39:32>(v3625)
  t432 = extract<31:24>(v3625)
  t433 = extract<23:16>(v3625)
  t434 = extract<15:8>(v3625)
  t435 = extract<63:56>(v3638)
  t436 = extract<55:48>(v3638)
  t437 = extract<47:40>(v3638)
  t438 = extract<39:32>(v3638)
  t439 = extract<31:24>(v3638)
  t440 = extract<23:16>(v3638)
  t441 = extract<15:8>(v3638)
  t442 = extract<63:56>(v3653)
  t443 = extract<55:48>(v3653)
  t444 = extract<47:40>(v3653)
  t445 = extract<39:32>(v3653)
  t446 = extract<31:24>(v3653)
  t447 = extract<23:16>(v3653)
  t448 = extract<15:8>(v3653)
  t449 = extract<63:56>(v3679)
  t450 = extract<55:48>(v3679)
  t451 = extract<47:40>(v3679)
  t452 = extract<39:32>(v3679)
  t453 = extract<31:24>(v3679)
  t454 = extract<23:16>(v3679)
  t455 = extract<15:8>(v3679)
  t456 = extract<63:56>(v3705)
  t457 = extract<55:48>(v3705)
  t458 = extract<47:40>(v3705)
  t459 = extract<39:32>(v3705)
  t460 = extract<31:24>(v3705)
  t461 = extract<23:16>(v3705)
  t462 = extract<15:8>(v3705)
  t463 = extract<31:0>((0x48 + v2792))
  t464 = (v3880 & 0xffffff)
  t465 = extract<63:56>(v2792)
  t466 = extract<55:48>(v2792)
  t467 = extract<47:40>(v2792)
  t468 = extract<39:32>(v2792)
  t469 = extract<31:24>(v2792)
  t470 = extract<23:16>(v2792)
  t471 = extract<15:8>(v2792)
  t472 = (v3883 - 0x48)
  t473 = (extract<31:0>(v3904) + extract<31:0>(v3926))
  t474 = (v3928 & 0xffffff)
  t475 = (extract<31:0>(v3974) & extract<31:0>(v3926))
  t476 = (v3976 + extract<31:0>(v3953))
  t477 = (v4195 - 0x8)
  t478 = (extract<31:0>(v4204) + zext<?>(v4213))
  t479 = extract<31:0>(v4189)
  t480 = (v4285 & 0x1fffff)
  t481 = extract<31:0>((0x8 + v4189))
  t482 = (v4296 & 0x1fffff)
  t483 = extract<31:0>(v4309)
  t484 = (v4316 & 0x1fffff)
  t485 = (v4299 - v4288)
  t486 = (extract<31:0>(v4309) + zext<?>(v4329))
  t487 = (v4335 & 0x1fffff)
  t488 = extract<31:0>(v4370)
  t489 = (v4377 & 0x1fffff)
  t490 = (v4360 - v4319)
  t491 = (extract<31:0>(v4370) + zext<?>(v4390))
  t492 = (0x1fffff & v4396)
  t493 = (v4380 - v4414)
  t494 = ((((~(v4447) & ~(v4451)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4438))
  t495 = zext<?>(v4462)
  t496 = extract<63:56>(v4606)
  t497 = extract<55:48>(v4606)
  t498 = extract<47:40>(v4606)
  t499 = extract<39:32>(v4606)
  t500 = extract<31:24>(v4606)
  t501 = extract<23:16>(v4606)
  t502 = extract<15:8>(v4606)
  t503 = (v5200 - v5207)
  t504 = (0x1 & ((v5138 == 1) ? 0x1 : 0x0))
  t505 = zext<?>(v5228)
  t506 = (extract<31:0>(v5226) & v5229)
  t507 = extract<63:56>(v5273)
  t508 = extract<55:48>(v5273)
  t509 = extract<47:40>(v5273)
  t510 = extract<39:32>(v5273)
  t511 = extract<31:24>(v5272)
  t512 = extract<23:16>(v5272)
  t513 = extract<15:8>(v5272)
  t514 = (0x1 | ((v6133 == 1) ? 0x1 : 0x0))
  t515 = zext<?>(v6605)
  t516 = extract<63:56>(v6732)
  t517 = extract<55:48>(v6732)
  t518 = extract<47:40>(v6732)
  t519 = extract<39:32>(v6732)
  t520 = extract<31:24>(v6732)
  t521 = extract<23:16>(v6732)
  t522 = extract<15:8>(v6732)
  t523 = (0x34 & v3531)
  t524 = (v6775 | v5272)
  t525 = (0x35 & v6785)
  t526 = extract<63:56>(v6857)
  t527 = extract<55:48>(v6857)
  t528 = extract<47:40>(v6857)
  t529 = extract<39:32>(v6857)
  t530 = extract<31:24>(v6857)
  t531 = extract<23:16>(v6857)
  t532 = extract<15:8>(v6857)
  t533 = extract<63:56>(v6979)
  t534 = extract<55:48>(v6979)
  t535 = extract<47:40>(v6979)
  t536 = extract<39:32>(v6979)
  t537 = extract<31:24>(v6979)
  t538 = extract<23:16>(v6979)
  t539 = extract<15:8>(v6979)
  t540 = extract<63:56>(v6969)
  t541 = extract<55:48>(v6969)
  t542 = extract<47:40>(v6969)
  t543 = extract<39:32>(v6969)
  t544 = extract<31:24>(v6969)
  t545 = extract<23:16>(v6969)
  t546 = extract<15:8>(v6969)
  t547 = extract<63:56>(v7017)
  t548 = extract<55:48>(v7017)
  t549 = extract<47:40>(v7017)
  t550 = extract<39:32>(v7017)
  t551 = extract<31:24>(v7017)
  t552 = extract<23:16>(v7017)
  t553 = extract<15:8>(v7017)
  t554 = extract<63:56>(v7204)
  t555 = extract<55:48>(v7204)
  t556 = extract<47:40>(v7204)
  t557 = extract<39:32>(v7204)
  t558 = extract<31:24>(v7204)
  t559 = extract<23:16>(v7204)
  t560 = extract<15:8>(v7204)
  t561 = extract<63:56>(v7266)
  t562 = extract<55:48>(v7266)
  t563 = extract<47:40>(v7266)
  t564 = extract<39:32>(v7266)
  t565 = extract<31:24>(v7266)
  t566 = extract<23:16>(v7266)
  t567 = extract<15:8>(v7266)
  t568 = extract<63:56>(v7301)
  t569 = extract<55:48>(v7301)
  t570 = extract<47:40>(v7301)
  t571 = extract<39:32>(v7301)
  t572 = extract<31:24>(v7301)
  t573 = extract<23:16>(v7301)
  t574 = extract<15:8>(v7301)
  t575 = extract<63:56>(v7742)
  t576 = extract<55:48>(v7742)
  t577 = extract<47:40>(v7742)
  t578 = extract<39:32>(v7742)
  t579 = extract<31:24>(v7742)
  t580 = extract<23:16>(v7742)
  t581 = extract<15:8>(v7742)
  t582 = extract<63:56>(v7746)
  t583 = extract<55:48>(v7746)
  t584 = extract<47:40>(v7746)
  t585 = extract<39:32>(v7746)
  t586 = extract<31:24>(v7746)
  t587 = extract<23:16>(v7746)
  t588 = extract<15:8>(v7746)
  t589 = extract<63:56>(v7766)
  t590 = extract<55:48>(v7766)
  t591 = extract<47:40>(v7766)
  t592 = extract<39:32>(v7766)
  t593 = extract<31:24>(v7766)
  t594 = extract<23:16>(v7766)
  t595 = extract<15:8>(v7766)
  t596 = extract<63:56>(v7762)
  t597 = extract<55:48>(v7762)
  t598 = extract<47:40>(v7762)
  t599 = extract<39:32>(v7762)
  t600 = extract<31:24>(v7762)
  t601 = extract<23:16>(v7762)
  t602 = extract<15:8>(v7762)
  t603 = extract<63:56>(v7720)
  t604 = extract<55:48>(v7720)
  t605 = extract<47:40>(v7720)
  t606 = extract<39:32>(v7720)
  t607 = extract<31:24>(v7720)
  t608 = extract<23:16>(v7720)
  t609 = extract<15:8>(v7720)
  t610 = extract<63:56>(v7776)
  t611 = extract<55:48>(v7776)
  t612 = extract<47:40>(v7776)
  t613 = extract<39:32>(v7776)
  t614 = extract<31:24>(v7776)
  t615 = extract<23:16>(v7776)
  t616 = extract<15:8>(v7776)
  t617 = extract<63:56>(v7754)
  t618 = extract<55:48>(v7754)
  t619 = extract<47:40>(v7754)
  t620 = extract<39:32>(v7754)
  t621 = extract<31:24>(v7754)
  t622 = extract<23:16>(v7754)
  t623 = extract<15:8>(v7754)
  t624 = extract<63:56>(v7902)
  t625 = extract<55:48>(v7902)
  t626 = extract<47:40>(v7902)
  t627 = extract<39:32>(v7902)
  t628 = extract<31:24>(v7902)
  t629 = extract<23:16>(v7902)
  t630 = extract<15:8>(v7902)
  t631 = extract<63:56>(v7904)
  t632 = extract<55:48>(v7904)
  t633 = extract<47:40>(v7904)
  t634 = extract<39:32>(v7904)
  t635 = extract<31:24>(v7904)
  t636 = extract<23:16>(v7904)
  t637 = extract<15:8>(v7904)
  t638 = extract<31:0>(v8044)
  t639 = -(v8091)
  t640 = extract<63:56>(v7748)
  t641 = extract<55:48>(v7748)
  t642 = extract<47:40>(v7748)
  t643 = extract<39:32>(v7748)
  t644 = extract<31:24>(v7748)
  t645 = extract<23:16>(v7748)
  t646 = extract<15:8>(v7748)
  t647 = extract<7:0>(v8172)
  t648 = (0x2 * extract<7:0>(v8172))
  t649 = (0x3 * extract<7:0>(v8172))
  t650 = (0x4 * extract<7:0>(v8172))
  t651 = (0x5 * extract<7:0>(v8172))
  t652 = (0x6 * extract<7:0>(v8172))
  t653 = (0x7 * extract<7:0>(v8172))
  t654 = (0x8 * extract<7:0>(v8172))
  t655 = (0x9 * extract<7:0>(v8172))
  t656 = (0xa * extract<7:0>(v8172))
  t657 = (0xb * extract<7:0>(v8172))
  t658 = (0xc * extract<7:0>(v8172))
  t659 = (0xd * extract<7:0>(v8172))
  t660 = (0xe * extract<7:0>(v8172))
  t661 = (0xf * extract<7:0>(v8172))
  t662 = (0x10 * extract<7:0>(v8172))
  t663 = (0x11 * extract<7:0>(v8172))
  t664 = (0x12 * extract<7:0>(v8172))
  t665 = (0x13 * extract<7:0>(v8172))
  t666 = (0x14 * extract<7:0>(v8172))
  t667 = (0x15 * extract<7:0>(v8172))
  t668 = (0x16 * extract<7:0>(v8172))
  t669 = (0x17 * extract<7:0>(v8172))
  t670 = (0x18 * extract<7:0>(v8172))
  t671 = (0x19 * extract<7:0>(v8172))
  t672 = (0x1a * extract<7:0>(v8172))
  t673 = (0x1b * extract<7:0>(v8172))
  t674 = (0x1c * extract<7:0>(v8172))
  t675 = (0x1d * extract<7:0>(v8172))
  t676 = (0x1e * extract<7:0>(v8172))
  t677 = (0x1f * extract<7:0>(v8172))
  t678 = (0x20 * extract<7:0>(v8172))
  t679 = (0x21 * extract<7:0>(v8172))
  t680 = (0x22 * extract<7:0>(v8172))
  t681 = (0x23 * extract<7:0>(v8172))
  t682 = (0x24 * extract<7:0>(v8172))
  t683 = (0x25 * extract<7:0>(v8172))
  t684 = (0x26 * extract<7:0>(v8172))
  t685 = (0x27 * extract<7:0>(v8172))
  t686 = (0x28 * extract<7:0>(v8172))
  t687 = (0x29 * extract<7:0>(v8172))
  t688 = (0x2a * extract<7:0>(v8172))
  t689 = (0x2b * extract<7:0>(v8172))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180076c7a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18125b9fd: mov rbp, rsp
    rbp = v2770;

    // 0x18125ba07: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18125ba0f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18125ba21: mov rax, rdx
    rax = v2792;

    // 0x18125ba24: and rax, rsi
    rax = t1;

    // 0x18125ba27: lea rcx, [rdx + 0x40]
    rcx = t2;

    // 0x18125ba2b: and rcx, rsi
    rcx = t3;

    // 0x18125ba2e: mov r11, rdx
    r11 = v2792;

    // 0x18125ba31: shr r11, 0x29
    r11 = t4;

    // 0x18125ba38: adc r11d, 0
    r11 = t5;

    // 0x18125ba3c: shl r11, 0x29
    r11 = t6;

    // 0x18125ba40: or r11, rcx
    r11 = t7;

    // 0x18125ba72: mov r14, r8
    r14 = v2900;

    // 0x18125ba75: sub r14, r11
    r14 = t8;

    // 0x18125ba78: mov rcx, r14
    rcx = v2904;

    // 0x18125ba7b: imul rcx, rsi
    rcx = v2912;

    // 0x18125ba7f: add r11, rcx
    r11 = t9;

    // 0x18125baaa: lea r10d, [rdx + 0x40]
    r10 = t10;

    // 0x18125bab3: and r10d, edi
    r10 = t11;

    // 0x18125bab6: mov r15, rdx
    r15 = v2792;

    // 0x18125bab9: shr r15, 0x15
    r15 = t12;

    // 0x18125bac3: setb bl
    rbx = t13;

    // 0x18125bac6: add r15d, ebx
    r15 = t14;

    // 0x18125bac9: mov rax, r15
    rax = v3010;

    // 0x18125bacc: shl rax, 0x15
    rax = t15;

    // 0x18125bad0: or r10, rax
    r10 = t16;

    // 0x18125bad3: mov rax, rdx
    rax = v2792;

    // 0x18125bad6: shr rax, 0x2a
    rax = t17;

    // 0x18125bada: mov r9, r12
    r9 = v2673;

    // 0x18125bae7: sete r12b
    r12 = t18;

    // 0x18125baeb: and r12d, ebx
    r12 = t19;

    // 0x18125baee: add r12d, eax
    r12 = t20;

    // 0x18125baf1: or r15d, r12d
    r15 = t21;

    // 0x18125baf4: shl r12, 0x2a
    r12 = t22;

    // 0x18125bb02: and r10, rax
    r10 = t23;

    // 0x18125bb05: or r10, r12
    r10 = t24;

    // 0x18125bb08: mov r12, rdx
    r12 = v2792;

    // 0x18125bb0b: shr r12, 0x3f
    r12 = t25;

    // 0x18125bb16: sete r15b
    r15 = t26;

    // 0x18125bb1a: and bl, r15b
    rbx = t27;

    // 0x18125bb1d: xor bl, r12b
    rbx = t28;

    // 0x18125bb20: movzx ebx, bl
    rbx = t29;

    // 0x18125bb23: shl rbx, 0x3f
    rbx = t30;

    // 0x18125bb27: btr r10, 0x3f
    r10 = t31;

    // 0x18125bb2c: sub r10, r11
    r10 = t32;

    // 0x18125bb2f: add r10, rbx
    r10 = t33;

    // 0x18125bb36: add r11, r10
    r11 = v2918;

    // 0x18125bb61: sub r14, rcx
    r14 = t34;

    // 0x18125bb64: sub r14, r10
    r14 = v3227;

    // 0x18125bb71: mov r15, rdx
    r15 = v2792;

    // 0x18125bb74: xor r15, r10
    r15 = t35;

    // 0x18125bb77: imul r15, r10
    r15 = t36;

    // 0x18125bb7b: mov rcx, r15
    rcx = v3254;

    // 0x18125bb7e: shr rcx, 0x3c
    rcx = t37;

    // 0x18125bb82: mov rbx, r15
    rbx = v3254;

    // 0x18125bb85: shr rbx, 0x20
    rbx = t38;

    // 0x18125bb89: shr rbx, cl
    rbx = t39;

    // 0x18125bb96: mov rax, rdx
    rax = v2792;

    // 0x18125bb99: xor rax, r12
    rax = t40;

    // 0x18125bb9c: imul rax, r12
    rax = t41;

    // 0x18125bba0: mov rcx, rax
    rcx = v3294;

    // 0x18125bba3: shr rcx, 0x3c
    rcx = t42;

    // 0x18125bba7: mov r13, rax
    r13 = v3294;

    // 0x18125bbaa: shr r13, 0x20
    r13 = t43;

    // 0x18125bbae: shr r13, cl
    r13 = t44;

    // 0x18125bbb1: xor rbx, r15
    rbx = t45;

    // 0x18125bbb4: imul rbx, r10
    rbx = t46;

    // 0x18125bbb8: xor r13, rax
    r13 = t47;

    // 0x18125bbbb: imul r13, r12
    r13 = t48;

    // 0x18125bbbf: xor r13, rbx
    r13 = t49;

    // 0x18125bbcc: xor rax, r13
    rax = t50;

    // 0x18125bbd9: mov r15, rdx
    r15 = v2792;

    // 0x18125bbdc: xor r15, r10
    r15 = t51;

    // 0x18125bbdf: imul r15, r10
    r15 = t52;

    // 0x18125bbe3: mov rcx, r15
    rcx = v3372;

    // 0x18125bbe6: shr rcx, 0x3c
    rcx = t53;

    // 0x18125bbea: mov r12, r15
    r12 = v3372;

    // 0x18125bbed: shr r12, 0x20
    r12 = t54;

    // 0x18125bbf1: shr r12, cl
    r12 = t55;

    // 0x18125bbf4: xor r12, r15
    r12 = t56;

    // 0x18125bbf7: imul r12, r10
    r12 = t57;

    // 0x18125bbfb: xor r12, rbx
    r12 = t58;

    // 0x18125bc08: xor rcx, r12
    rcx = t59;

    // 0x18125bc16: or rcx, rax
    rcx = t60;

    // 0x18125bc19: sete r10b
    r10 = t61;

    // 0x18125bc27: mov r15, rdx
    r15 = v2792;

    // 0x18125bc2a: xor r15, rax
    r15 = t62;

    // 0x18125bc2d: imul r15, rax
    r15 = t63;

    // 0x18125bc31: mov rcx, r15
    rcx = v3470;

    // 0x18125bc34: shr rcx, 0x3c
    rcx = t64;

    // 0x18125bc38: mov r12, r15
    r12 = v3470;

    // 0x18125bc3b: shr r12, 0x20
    r12 = t65;

    // 0x18125bc3f: shr r12, cl
    r12 = t66;

    // 0x18125bc42: xor r12, r15
    r12 = t67;

    // 0x18125bc45: imul r12, rax
    r12 = t68;

    // 0x18125bc49: xor r12, rbx
    r12 = t69;

    // 0x18125bc5e: sete cl
    rcx = t70;

    // 0x18125bc61: and ecx, r10d
    rcx = t71;

    // 0x18125bc72: imul rax, rcx
    rax = t72;

    // 0x18125bc7d: add rax, qword ptr [r9 + 0x50]
    rax = t73;

    // 0x18125bc88: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x18125bc92: mov rax, qword ptr [r9 + 8]
    rax = v2059;

    // 0x18125bc9d: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x18125bca5: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x18125bcb0: mov rax, qword ptr [r9 + 0x80]
    rax = v2049;

    // 0x18125bcbe: mov r13, qword ptr [r9 + 0xc0]
    r13 = v2398;

    // 0x18125bcc5: mov rax, qword ptr [r9 + 0xc8]
    rax = v2051;

    // 0x18125bce1: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x18125bcec: mov rax, qword ptr [r9 + 0x170]
    rax = v2411;

    // 0x18125bcf7: mov rax, qword ptr [r9 + 0x178]
    rax = v2057;

    // 0x18125bd14: mov r15, qword ptr [rbp - 0x10]
    r15 = v2794;

    // 0x18125bd1b: mov rcx, r8
    rcx = v2900;

    // 0x18125bd21: mov rax, rcx
    rax = v3744;

    // 0x18125bd34: mov rax, r11
    rax = v3764;

    // 0x18125bd37: imul rax, qword ptr [rbp - 0x20]
    rax = v3772;

    // 0x18125bd65: mov r12, qword ptr [rbp - 0x28]
    r12 = v2957;

    // 0x18125bd6d: sub r11, r15
    r11 = v3813;

    // 0x18125bd70: add r10, r15
    r10 = v3829;

    // 0x18125bd77: add r10, r11
    r10 = v3851;

    // 0x18125bd88: lea r10d, [rdx + 0x48]
    r10 = t74;

    // 0x18125bd8c: and r10d, 0xffffff
    r10 = t75;

    // 0x18125bd93: mov rax, rdx
    rax = v2792;

    // 0x18125bd9a: shr rax, 0x18
    rax = t76;

    // 0x18125bda5: setb r11b
    r11 = t77;

    // 0x18125bda9: add eax, r11d
    rax = t78;

    // 0x18125bdac: mov r14, rax
    r14 = v3929;

    // 0x18125bdaf: shl r14, 0x18
    r14 = t79;

    // 0x18125bdb3: or r10, r14
    r10 = t80;

    // 0x18125bdb6: shr rdx, 0x30
    rdx = t81;

    // 0x18125bdc2: sete r15b
    r15 = t82;

    // 0x18125bdc6: and r15d, r11d
    r15 = t83;

    // 0x18125bdc9: add r15d, edx
    r15 = t84;

    // 0x18125bdd6: and rax, r10
    rax = t85;

    // 0x18125bdd9: shl r15, 0x30
    r15 = t86;

    // 0x18125bddd: or rax, r15
    rax = t87;

    // 0x18125bde0: mov r10b, byte ptr [rbp - 0x30]
    r10 = t88;

    // 0x18125bde4: or r10b, r12b
    r10 = t88;

    // 0x18125bde7: sub r8, rax
    r8 = t89;

    // 0x18125be07: mov r9, qword ptr [rbp - 0x10]
    r9 = v2794;

    // 0x18125be0e: mov r8, rcx
    r8 = v3744;

    // 0x18125be28: add rax, r11
    rax = v4087;

    // 0x18125be46: mov r8, rcx
    r8 = v3744;

    // 0x18125be78: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3679;

    // 0x18125be7c: lea rax, [rdx + 8]
    rax = t90;

    // 0x18125be8a: and rax, rsi
    rax = t91;

    // 0x18125be8d: mov r10, rdx
    r10 = v4189;

    // 0x18125be90: shr r10, 0x29
    r10 = t92;

    // 0x18125be98: adc r10d, 0
    r10 = t93;

    // 0x18125be9c: shl r10, 0x29
    r10 = t94;

    // 0x18125bea0: or r10, rax
    r10 = t95;

    // 0x18125beb0: lea rax, [rdx + rsi]
    rax = t96;

    // 0x18125beb4: sub rax, r10
    rax = t97;

    // 0x18125bec1: add r9, rax
    r9 = t98;

    // 0x18125bec4: mov r12, qword ptr [rbp - 0x20]
    r12 = v2887;

    // 0x18125bec8: imul r9, r12
    r9 = v4263;

    // 0x18125becc: add r9, r10
    r9 = t99;

    // 0x18125becf: mov eax, edx
    rax = t100;

    // 0x18125bed1: and eax, edi
    rax = t101;

    // 0x18125bed3: lea r10d, [rdx + 8]
    r10 = t102;

    // 0x18125bed7: and r10d, edi
    r10 = t103;

    // 0x18125beda: mov r11, rdx
    r11 = v4189;

    // 0x18125bedd: shr r11, 0x15
    r11 = t104;

    // 0x18125bee1: mov r14d, r11d
    r14 = t105;

    // 0x18125bee4: and r14d, edi
    r14 = t106;

    // 0x18125beea: adc r11d, 0
    r11 = t107;

    // 0x18125beee: mov eax, r11d
    rax = t107;

    // 0x18125bef1: shl r11, 0x15
    r11 = t108;

    // 0x18125bef5: or r10, r11
    r10 = t109;

    // 0x18125bef8: and eax, edi
    rax = t110;

    // 0x18125befa: mov r11, rdx
    r11 = v4189;

    // 0x18125befd: shr r11, 0x2a
    r11 = t111;

    // 0x18125bf01: mov r15d, r11d
    r15 = t112;

    // 0x18125bf04: and r15d, edi
    r15 = t113;

    // 0x18125bf0a: adc r11d, 0
    r11 = t114;

    // 0x18125bf18: and r10, rax
    r10 = t115;

    // 0x18125bf1b: and edi, r11d
    rdi = t116;

    // 0x18125bf1e: shl r11, 0x2a
    r11 = t117;

    // 0x18125bf22: or r10, r11
    r10 = t118;

    // 0x18125bf25: mov rax, rdx
    rax = v4189;

    // 0x18125bf28: shr rax, 0x3f
    rax = t119;

    // 0x18125bf2f: seta dil
    rdi = t120;

    // 0x18125bf33: xor dil, al
    rdi = t121;

    // 0x18125bf36: movzx eax, dil
    rax = t122;

    // 0x18125bf3a: shl rax, 0x3f
    rax = t123;

    // 0x18125bf3e: btr r10, 0x3f
    r10 = t124;

    // 0x18125bf43: sub r10, r9
    r10 = t125;

    // 0x18125bf46: add r10, rax
    r10 = t126;

    // 0x18125bf53: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x18125bf77: imul r14, r12
    r14 = v4522;

    // 0x18125bfa1: sub r13, r9
    r13 = t127;

    // 0x18125bfa4: add r13, rdi
    r13 = t128;

    // 0x18125bfa7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2957;

    // 0x18125bfaf: add r9, r10
    r9 = v4277;

    // 0x18125bfb9: sub r13, r10
    r13 = v4592;

    // 0x18125bfc6: add rdi, r13
    rdi = t129;

    // 0x18125bfc9: mov r13, rdi
    r13 = v4635;

    // 0x18125bfdd: mov r9, rdx
    r9 = v4600;

    // 0x18125bfe0: sub rcx, rdi
    rcx = v4568;

    // 0x18125bff0: add r14, rdi
    r14 = v4576;

    // 0x18125bff3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3225;

    // 0x18125bffb: add r14, rax
    r14 = v4679;

    // 0x18125c01b: imul rcx, r12
    rcx = v4720;

    // 0x18125c053: add rax, rdi
    rax = v4777;

    // 0x18125c067: mov r9, qword ptr [rbp - 0x70]
    r9 = v2792;

    // 0x18125c06b: mov rsi, r9
    rsi = v4810;

    // 0x18125c06e: xor rsi, rax
    rsi = t130;

    // 0x18125c071: imul rsi, rax
    rsi = t131;

    // 0x18125c075: mov rcx, rsi
    rcx = v4821;

    // 0x18125c078: shr rcx, 0x3c
    rcx = t132;

    // 0x18125c07c: mov rdi, rsi
    rdi = v4821;

    // 0x18125c07f: shr rdi, 0x20
    rdi = t133;

    // 0x18125c083: shr rdi, cl
    rdi = t134;

    // 0x18125c086: xor rdi, rsi
    rdi = t135;

    // 0x18125c089: imul rdi, rax
    rdi = t136;

    // 0x18125c08d: xor rdi, rbx
    rdi = t137;

    // 0x18125c09a: add rsi, rdi
    rsi = t138;

    // 0x18125c0a7: mov r10, r9
    r10 = v4810;

    // 0x18125c0aa: xor r10, rax
    r10 = t139;

    // 0x18125c0ad: imul r10, rax
    r10 = t140;

    // 0x18125c0b1: mov rcx, r10
    rcx = v4889;

    // 0x18125c0b4: shr rcx, 0x3c
    rcx = t141;

    // 0x18125c0b8: mov rdi, r10
    rdi = v4889;

    // 0x18125c0bb: shr rdi, 0x20
    rdi = t142;

    // 0x18125c0bf: shr rdi, cl
    rdi = t143;

    // 0x18125c0cc: mov rbx, r9
    rbx = v4810;

    // 0x18125c0cf: xor rbx, r11
    rbx = t144;

    // 0x18125c0d2: imul rbx, r11
    rbx = t145;

    // 0x18125c0d6: mov rcx, rbx
    rcx = v4929;

    // 0x18125c0d9: shr rcx, 0x3c
    rcx = t146;

    // 0x18125c0dd: mov r15, rbx
    r15 = v4929;

    // 0x18125c0e0: shr r15, 0x20
    r15 = t147;

    // 0x18125c0e4: shr r15, cl
    r15 = t148;

    // 0x18125c0e7: xor rdi, r10
    rdi = t149;

    // 0x18125c0ea: imul rdi, rax
    rdi = t150;

    // 0x18125c0ee: xor r15, rbx
    r15 = t151;

    // 0x18125c0f1: imul r15, r11
    r15 = t152;

    // 0x18125c0f5: xor r15, rdi
    r15 = t153;

    // 0x18125c102: xor r11, r15
    r11 = t154;

    // 0x18125c10f: mov r10, r9
    r10 = v4810;

    // 0x18125c112: xor r10, rax
    r10 = t155;

    // 0x18125c115: imul r10, rax
    r10 = t156;

    // 0x18125c119: mov rcx, r10
    rcx = v5007;

    // 0x18125c11c: shr rcx, 0x3c
    rcx = t157;

    // 0x18125c120: mov rbx, r10
    rbx = v5007;

    // 0x18125c123: shr rbx, 0x20
    rbx = t158;

    // 0x18125c127: shr rbx, cl
    rbx = t159;

    // 0x18125c12a: xor rbx, r10
    rbx = t160;

    // 0x18125c12d: imul rbx, rax
    rbx = t161;

    // 0x18125c131: xor rbx, rdi
    rbx = t162;

    // 0x18125c13e: xor rax, rbx
    rax = t163;

    // 0x18125c14c: imul rsi, qword ptr [rbp - 0x58]
    rsi = t164;

    // 0x18125c151: mov rcx, r8
    rcx = v4494;

    // 0x18125c15e: mov r13, r8
    r13 = v4494;

    // 0x18125c172: sub r10, rsi
    r10 = t165;

    // 0x18125c175: imul r10, rdx
    r10 = v5121;

    // 0x18125c179: or rax, r11
    rax = t166;

    // 0x18125c17c: sete al
    rax = t167;

    // 0x18125c189: mov rbx, r9
    rbx = v4810;

    // 0x18125c18c: xor rbx, r11
    rbx = t168;

    // 0x18125c18f: imul rbx, r11
    rbx = t169;

    // 0x18125c193: mov rcx, rbx
    rcx = v5153;

    // 0x18125c196: shr rcx, 0x3c
    rcx = t170;

    // 0x18125c19a: mov r15, rbx
    r15 = v5153;

    // 0x18125c19d: shr r15, 0x20
    r15 = t171;

    // 0x18125c1a1: shr r15, cl
    r15 = t172;

    // 0x18125c1a4: xor r15, rbx
    r15 = t173;

    // 0x18125c1a7: imul r15, r11
    r15 = t174;

    // 0x18125c1ab: and r12b, al
    r12 = t175;

    // 0x18125c1ae: xor r15, rdi
    r15 = t176;

    // 0x18125c1c0: sete cl
    rcx = t177;

    // 0x18125c1c3: mov r8, rcx
    r8 = v5224;

    // 0x18125c1c6: movzx eax, r12b
    rax = t178;

    // 0x18125c1d4: mov r11, r9
    r11 = v4810;

    // 0x18125c1d7: xor r11, rdx
    r11 = t179;

    // 0x18125c1da: imul r11, rdx
    r11 = t180;

    // 0x18125c1de: mov rcx, r11
    rcx = v5243;

    // 0x18125c1e1: shr rcx, 0x3c
    rcx = t181;

    // 0x18125c1e5: mov rbx, r11
    rbx = v5243;

    // 0x18125c1e8: shr rbx, 0x20
    rbx = t182;

    // 0x18125c1ec: shr rbx, cl
    rbx = t183;

    // 0x18125c1ef: and r8d, eax
    r8 = t184;

    // 0x18125c1f6: xor rbx, r11
    rbx = t185;

    // 0x18125c1f9: imul rbx, rdx
    rbx = t186;

    // 0x18125c1fd: xor rbx, rdi
    rbx = t187;

    // 0x18125c200: add r10, rsi
    r10 = t188;

    // 0x18125c203: sub rbx, r10
    rbx = t189;

    // 0x18125c210: add r12, rbx
    r12 = t190;

    // 0x18125c21d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3718;

    // 0x18125c221: mov rdx, rdi
    rdx = v5337;

    // 0x18125c224: xor rdx, rax
    rdx = v5335;

    // 0x18125c22b: mov rcx, rdx
    rcx = v5348;

    // 0x18125c232: mov rsi, rdx
    rsi = v5348;

    // 0x18125c23c: imul r12, r8
    r12 = t191;

    // 0x18125c240: add r12, r10
    r12 = t192;

    // 0x18125c254: mov r10, rdi
    r10 = v5337;

    // 0x18125c257: mov r8, rdi
    r8 = v5337;

    // 0x18125c25a: xor r10, rdx
    r10 = v5400;

    // 0x18125c261: mov rcx, r10
    rcx = v5413;

    // 0x18125c268: mov rax, r10
    rax = v5413;

    // 0x18125c286: mov r10, rdi
    r10 = v5337;

    // 0x18125c289: xor r10, rdx
    r10 = v5460;

    // 0x18125c290: mov rcx, r10
    rcx = v5471;

    // 0x18125c297: mov r11, r10
    r11 = v5471;

    // 0x18125c2c8: mov r13, qword ptr [rbp - 0x28]
    r13 = v2957;

    // 0x18125c2cf: mov rdi, r12
    rdi = v5381;

    // 0x18125c2d2: neg rdi
    rdi = t193;

    // 0x18125c2df: sub r9, r12
    r9 = t194;

    // 0x18125c2f0: mov r10, r9
    r10 = v5580;

    // 0x18125c303: mov r11, r8
    r11 = v5404;

    // 0x18125c306: xor r11, rax
    r11 = v5595;

    // 0x18125c30d: mov rcx, r11
    rcx = v5606;

    // 0x18125c314: mov r15, r11
    r15 = v5606;

    // 0x18125c33d: mov r9, rcx
    r9 = v5677;

    // 0x18125c34a: mov r11, r8
    r11 = v5404;

    // 0x18125c34d: xor r11, rax
    r11 = v5681;

    // 0x18125c354: mov rcx, r11
    rcx = v5692;

    // 0x18125c35b: mov rdx, r11
    rdx = v5692;

    // 0x18125c380: mov rax, qword ptr [rbp - 0x18]
    rax = v3225;

    // 0x18125c38b: mov r11, rdi
    r11 = v5549;

    // 0x18125c38e: mov rax, r10
    rax = v5584;

    // 0x18125c391: sub r11, r10
    r11 = v5781;

    // 0x18125c39e: add r10, r11
    r10 = t195;

    // 0x18125c3a1: add r10, rdx
    r10 = t196;

    // 0x18125c3a8: add rax, r10
    rax = v5811;

    // 0x18125c3b2: sub rdi, rax
    rdi = v5549;

    // 0x18125c3bf: mov r9, qword ptr [rbp - 0x40]
    r9 = v3705;

    // 0x18125c3c3: mov rdx, r9
    rdx = v5844;

    // 0x18125c3c6: xor rdx, rbx
    rdx = t197;

    // 0x18125c3c9: imul rdx, rbx
    rdx = t198;

    // 0x18125c3cd: mov rcx, rdx
    rcx = v5855;

    // 0x18125c3d0: shr rcx, 0x3c
    rcx = t199;

    // 0x18125c3d4: mov rax, rdx
    rax = v5855;

    // 0x18125c3d7: shr rax, 0x20
    rax = t200;

    // 0x18125c3db: shr rax, cl
    rax = t201;

    // 0x18125c3e8: add r15, rdi
    r15 = t202;

    // 0x18125c3eb: xor rax, rdx
    rax = t203;

    // 0x18125c3ee: imul rax, rbx
    rax = t204;

    // 0x18125c3fc: mov rbx, r9
    rbx = v5844;

    // 0x18125c3ff: xor rbx, rdi
    rbx = t205;

    // 0x18125c402: imul rbx, rdi
    rbx = t206;

    // 0x18125c406: mov rcx, rbx
    rcx = v5916;

    // 0x18125c409: shr rcx, 0x3c
    rcx = t207;

    // 0x18125c40d: mov rdx, rbx
    rdx = v5916;

    // 0x18125c410: shr rdx, 0x20
    rdx = t208;

    // 0x18125c414: shr rdx, cl
    rdx = t209;

    // 0x18125c417: xor rdx, rbx
    rdx = t210;

    // 0x18125c41a: imul rdx, rdi
    rdx = t211;

    // 0x18125c41e: xor rax, rdx
    rax = t212;

    // 0x18125c42b: xor rbx, rax
    rbx = t213;

    // 0x18125c438: mov rax, r9
    rax = v5844;

    // 0x18125c43b: xor rax, rsi
    rax = t214;

    // 0x18125c43e: imul rax, rsi
    rax = t215;

    // 0x18125c442: mov rcx, rax
    rcx = v5983;

    // 0x18125c445: shr rcx, 0x3c
    rcx = t216;

    // 0x18125c449: mov rdi, rax
    rdi = v5983;

    // 0x18125c44c: shr rdi, 0x20
    rdi = t217;

    // 0x18125c450: shr rdi, cl
    rdi = t218;

    // 0x18125c453: xor rdi, rax
    rdi = t219;

    // 0x18125c456: imul rdi, rsi
    rdi = t220;

    // 0x18125c45a: xor rdi, rdx
    rdi = t221;

    // 0x18125c467: xor rax, rdi
    rax = t222;

    // 0x18125c474: xor r9, r8
    r9 = t223;

    // 0x18125c477: imul r9, r8
    r9 = t224;

    // 0x18125c47b: mov rcx, r9
    rcx = v6048;

    // 0x18125c47e: shr rcx, 0x3c
    rcx = t225;

    // 0x18125c482: mov rdi, r9
    rdi = v6048;

    // 0x18125c485: shr rdi, 0x20
    rdi = t226;

    // 0x18125c489: shr rdi, cl
    rdi = t227;

    // 0x18125c48c: or rax, rbx
    rax = t228;

    // 0x18125c48f: xor rdi, r9
    rdi = t229;

    // 0x18125c492: imul rdi, r8
    rdi = t230;

    // 0x18125c496: xor rdi, rdx
    rdi = t231;

    // 0x18125c4a3: xor rcx, rdi
    rcx = t232;

    // 0x18125c4b2: or rcx, rax
    rcx = t233;

    // 0x18125c4b5: mov rax, qword ptr [rbp - 0x90]
    rax = v4039;

    // 0x18125c4bc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4170;

    // 0x18125c4c3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4145;

    // 0x18125c4cb: mov rax, qword ptr [rbp - 0xc0]
    rax = v4606;

    // 0x18125c4d2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5063;

    // 0x18125c4dd: sete r9b
    r9 = t234;

    // 0x18125c4eb: mov r8, qword ptr [rbp - 0x80]
    r8 = v3692;

    // 0x18125c4ef: mov rcx, r8
    rcx = v6162;

    // 0x18125c4f5: mov rdx, r13
    rdx = v6156;

    // 0x18125c4fe: mov rsi, r8
    rsi = v6162;

    // 0x18125c501: sub rsi, r13
    rsi = v6190;

    // 0x18125c50b: mov rax, r13
    rax = v6156;

    // 0x18125c52b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4789;

    // 0x18125c53d: or r8, rsi
    r8 = v6200;

    // 0x18125c54a: mov rax, r8
    rax = v6285;

    // 0x18125c54d: xor rax, rbx
    rax = v6292;

    // 0x18125c554: mov rcx, rax
    rcx = v6303;

    // 0x18125c55b: mov r14, rax
    r14 = v6303;

    // 0x18125c56f: mov rdi, r8
    rdi = v6285;

    // 0x18125c572: xor rdi, rsi
    rdi = v6332;

    // 0x18125c579: mov rcx, rdi
    rcx = v6343;

    // 0x18125c580: mov rdx, rdi
    rdx = v6343;

    // 0x18125c5b2: mov rsi, r8
    rsi = v6285;

    // 0x18125c5b5: xor rsi, rax
    rsi = v6410;

    // 0x18125c5bc: mov rcx, rsi
    rcx = v6421;

    // 0x18125c5c3: mov rdi, rsi
    rdi = v6421;

    // 0x18125c5ca: shr rdi, cl
    rdi = v6436;

    // 0x18125c5ee: mov rdi, r8
    rdi = v6285;

    // 0x18125c5f1: xor rdi, rsi
    rdi = v6477;

    // 0x18125c5f8: mov rcx, rdi
    rcx = v6488;

    // 0x18125c5ff: mov r14, rdi
    r14 = v6488;

    // 0x18125c609: or rax, rbx
    rax = v6403;

    // 0x18125c623: or rcx, rax
    rcx = v6517;

    // 0x18125c629: or al, r9b
    rax = t235;

    // 0x18125c636: xor r8, rsi
    r8 = v6567;

    // 0x18125c63d: mov rcx, r8
    rcx = v6576;

    // 0x18125c644: mov rdi, r8
    rdi = v6576;

    // 0x18125c64e: movzx eax, al
    rax = t236;

    // 0x18125c654: mov r9, rax
    r9 = v6609;

    // 0x18125c665: sub r11, r10
    r11 = v5785;

    // 0x18125c668: sub r11, r15
    r11 = v6647;

    // 0x18125c678: add rax, r11
    rax = t237;

    // 0x18125c67b: add r12, qword ptr [rbp - 0xa0]
    r12 = t238;

    // 0x18125c682: add r12, qword ptr [rbp - 0xa8]
    r12 = v6681;

    // 0x18125c689: add r12, r15
    r12 = v6689;

    // 0x18125c696: add rcx, r12
    rcx = t239;

    // 0x18125c69d: mov r14, r9
    r14 = v6616;

    // 0x18125c6a4: add rcx, rax
    rcx = v6707;

    // 0x18125c6ab: mov cl, byte ptr [rbp - 0x50]
    rcx = t240;

    // 0x18125c6b1: or cl, dl
    rcx = t241;

    // 0x18125c6bb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3532;

    // 0x18125c6bf: and eax, edx
    rax = t242;

    // 0x18125c6c1: mov r8, qword ptr [rbp - 0x20]
    r8 = v5273;

    // 0x18125c6c5: or eax, r8d
    rax = t243;

    // 0x18125c6cc: and r12d, eax
    r12 = t244;

    // 0x18125c6cf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3612;

    // 0x18125c6d3: mov r9, qword ptr [rbp - 0x78]
    r9 = v3679;

    // 0x18125c6d7: sub rcx, r9
    rcx = t245;

    // 0x18125c6e4: mov rax, rdx
    rax = v6773;

    // 0x18125c6e7: imul rdi, rdx
    rdi = t246;

    // 0x18125c6f5: add rsi, rdi
    rsi = t247;

    // 0x18125c6f8: mov r11, qword ptr [rbp - 0x68]
    r11 = v5101;

    // 0x18125c6fc: imul rsi, r11
    rsi = v6825;

    // 0x18125c700: sub rdi, rsi
    rdi = t248;

    // 0x18125c70d: add rdx, rdi
    rdx = t249;

    // 0x18125c710: imul rdx, r8
    rdx = t250;

    // 0x18125c718: sub rdi, rdx
    rdi = t251;

    // 0x18125c725: add rdx, rdi
    rdx = t252;

    // 0x18125c728: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5567;

    // 0x18125c737: sub rdi, rdx
    rdi = v6872;

    // 0x18125c744: add rdx, rdi
    rdx = t253;

    // 0x18125c747: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5723;

    // 0x18125c756: or rbx, qword ptr [rbp - 0x10]
    rbx = v6111;

    // 0x18125c75a: or r12, rbx
    r12 = v6796;

    // 0x18125c75d: or r12, r14
    r12 = v6949;

    // 0x18125c760: mov r14, r12
    r14 = v6956;

    // 0x18125c763: imul rcx, r12
    rcx = t254;

    // 0x18125c767: add rcx, r9
    rcx = t255;

    // 0x18125c76a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3043;

    // 0x18125c771: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6732;

    // 0x18125c77c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3625;

    // 0x18125c783: sub rcx, r13
    rcx = v7003;

    // 0x18125c786: imul rcx, r12
    rcx = t256;

    // 0x18125c78a: add rcx, r13
    rcx = v7013;

    // 0x18125c79b: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3638;

    // 0x18125c7a2: imul rdx, r15
    rdx = t257;

    // 0x18125c7a6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3666;

    // 0x18125c7ad: sub r15, r9
    r15 = t258;

    // 0x18125c7b0: mov r12, rax
    r12 = v6817;

    // 0x18125c7b3: imul r12, r15
    r12 = t259;

    // 0x18125c7b7: mov rax, qword ptr [rbp - 0x88]
    rax = v4170;

    // 0x18125c7c1: sub rax, r12
    rax = t260;

    // 0x18125c7c4: imul rax, r11
    rax = v7070;

    // 0x18125c7c8: add rax, r12
    rax = t261;

    // 0x18125c7cb: sub r15, rax
    r15 = t262;

    // 0x18125c7ce: mov r12, r15
    r12 = v7090;

    // 0x18125c7d1: imul r12, r8
    r12 = t263;

    // 0x18125c7d5: lea r13, [rax + r12]
    r13 = t264;

    // 0x18125c7d9: mov r8, rax
    r8 = v7082;

    // 0x18125c7dc: neg r13
    r13 = t265;

    // 0x18125c7e3: add rax, r9
    rax = t266;

    // 0x18125c7e6: lea rcx, [r12 + r13]
    rcx = v7100;

    // 0x18125c7ea: add rax, rcx
    rax = t267;

    // 0x18125c7ed: sub r15, rcx
    r15 = t268;

    // 0x18125c7f0: sub rdx, r8
    rdx = t269;

    // 0x18125c7f3: sub rdx, r9
    rdx = t270;

    // 0x18125c7f6: sub rdx, r12
    rdx = t271;

    // 0x18125c7f9: sub rdx, r13
    rdx = v7162;

    // 0x18125c800: add rax, r15
    rax = v7130;

    // 0x18125c803: sub rdx, r15
    rdx = v7170;

    // 0x18125c806: mov r9, qword ptr [rbp - 0x38]
    r9 = v6616;

    // 0x18125c80e: add rdx, rax
    rdx = v7182;

    // 0x18125c811: mov r12, qword ptr [rbp - 0x98]
    r12 = v3043;

    // 0x18125c820: mov al, byte ptr [rbp - 1]
    rax = t272;

    // 0x18125c823: or al, byte ptr [rbp - 2]
    rax = t273;

    // 0x18125c826: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3692;

    // 0x18125c82a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2792;

    // 0x18125c82e: sub rcx, rdx
    rcx = v7236;

    // 0x18125c837: or rax, r9
    rax = v7248;

    // 0x18125c83a: imul rax, rcx
    rax = v7238;

    // 0x18125c83e: add rax, rdx
    rax = v7262;

    // 0x18125c849: mov rax, qword ptr [rbp - 0xf8]
    rax = v3599;

    // 0x18125c850: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3653;

    // 0x18125c857: sub rcx, rax
    rcx = t274;

    // 0x18125c85a: imul rcx, r14
    rcx = t275;

    // 0x18125c85e: add rcx, rax
    rcx = t276;

    // 0x18125c869: mov rax, qword ptr [rbp - 0x58]
    rax = v3532;

    // 0x18125c87b: mov r13, qword ptr [rbp - 0x60]
    r13 = v3718;

    // 0x18125c87f: sub rdx, r13
    rdx = v7234;

    // 0x18125c88a: mov r8, qword ptr [rbp - 0x90]
    r8 = v4039;

    // 0x18125c891: sub r8, r11
    r8 = v7344;

    // 0x18125c899: add r11, r8
    r11 = v7354;

    // 0x18125c89c: add r8, rax
    r8 = v7338;

    // 0x18125c89f: sub rdx, r8
    rdx = v7330;

    // 0x18125c8a2: mov rax, rdx
    rax = v7374;

    // 0x18125c8b9: add r11, r10
    r11 = v7402;

    // 0x18125c8bc: sub rdx, r10
    rdx = v7374;

    // 0x18125c8c3: sub rcx, r8
    rcx = v7324;

    // 0x18125c8c6: sub rcx, r13
    rcx = v7424;

    // 0x18125c8c9: sub rcx, rax
    rcx = v7432;

    // 0x18125c8cc: sub rcx, r15
    rcx = v7440;

    // 0x18125c8cf: add r11, rdx
    r11 = v7420;

    // 0x18125c8d2: sub rcx, rdx
    rcx = v7448;

    // 0x18125c8d9: add rcx, r11
    rcx = v7456;

    // 0x18125c8ee: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5752;

    // 0x18125c8f5: mov r8, qword ptr [rbp - 0x10]
    r8 = v6111;

    // 0x18125c8fd: add rax, rcx
    rax = v7497;

    // 0x18125c900: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6629;

    // 0x18125c92c: add rdx, rcx
    rdx = v7551;

    // 0x18125c937: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6927;

    // 0x18125c93b: sub rdi, rcx
    rdi = v6907;

    // 0x18125c948: add rax, rdi
    rax = t277;

    // 0x18125c94f: sub rdi, rax
    rdi = v7584;

    // 0x18125c95c: add rdi, rdx
    rdi = t278;

    // 0x18125c963: add rsi, qword ptr [rbp - 0x100]
    rsi = t279;

    // 0x18125c96a: add rsi, qword ptr [rbp - 0x30]
    rsi = t280;

    // 0x18125c96e: add rsi, qword ptr [rbp - 0x50]
    rsi = v7636;

    // 0x18125c972: add rsi, rcx
    rsi = v7644;

    // 0x18125c975: add rsi, rax
    rsi = v7652;

    // 0x18125c978: add rsi, rdi
    rsi = v7660;

    // 0x18125c985: add rax, rsi
    rax = t281;

    // 0x18125c988: add rax, qword ptr [rbp - 0x18]
    rax = t282;

    // 0x18125c993: pop rbp
    rbp = v2057;

    // 0x1803c0769: mov rsp, r12
    rsp = v7212;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6969;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7017;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7204;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7266;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7301;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7476;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7726;

    // 0x180019c53: mov rbp, rdx
    rbp = v7736;

    // 0x180019c56: mov rsi, rcx
    rsi = v7734;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6257;

    // 0x180019c6b: mov rdi, r9
    rdi = v7748;

    // 0x180019c6e: imul rdi, rdx
    rdi = t283;

    // 0x180019c72: mov r8, rdi
    r8 = v7914;

    // 0x180019c75: shr r8, 0x20
    r8 = t284;

    // 0x180019c79: mov rcx, rdi
    rcx = v7914;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t285;

    // 0x180019c80: shr r8, cl
    r8 = t286;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7953;

    // 0x180019c97: sub rcx, r12
    rcx = v7955;

    // 0x180019ca3: xor rdi, r8
    rdi = t287;

    // 0x180019ca6: imul rdi, rdx
    rdi = t288;

    // 0x180019caa: xor rdi, r9
    rdi = t289;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7951;

    // 0x180019cb8: sub rcx, r13
    rcx = v8005;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7908;

    // 0x180019cc4: sub rax, r13
    rax = v7953;

    // 0x180019cd1: imul rcx, rdi
    rcx = t290;

    // 0x180019cdf: xor r15, rcx
    r15 = t291;

    // 0x180019ce7: mov rbp, rax
    rbp = v8028;

    // 0x180019cea: mov ecx, r15d
    rcx = t292;

    // 0x180019cfa: imul rcx, rdi
    rcx = t293;

    // 0x180019d08: xor rdx, rcx
    rdx = t294;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8082;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8089;

    // 0x180019d11: add rbp, rax
    rbp = v8028;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8026;

    // 0x180019d23: cmova rbp, rdx
    rbp = t295;

    // 0x180019d31: imul rax, rdi
    rax = t296;

    // 0x180019d44: xor rcx, r9
    rcx = t297;

    // 0x180019d47: xor rcx, rax
    rcx = t298;

    // 0x180019d54: imul rax, rdi
    rax = t299;

    // 0x180019d5f: sub r8, rax
    r8 = t300;

    // 0x180019d62: mov rdx, rbp
    rdx = v8135;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee7f = t308;
    *(uint8_t*)0x7fff001fee7e = t309;
    *(uint8_t*)0x7fff001fee7d = t310;
    *(uint8_t*)0x7fff001fee7c = t311;
    *(uint8_t*)0x7fff001fee7b = t312;
    *(uint8_t*)0x7fff001fee7a = t313;
    *(uint8_t*)0x7fff001fee79 = t314;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001feebf = t322;
    *(uint8_t*)0x7fff001feebe = t323;
    *(uint8_t*)0x7fff001feebd = t324;
    *(uint8_t*)0x7fff001feebc = t325;
    *(uint8_t*)0x7fff001feebb = t326;
    *(uint8_t*)0x7fff001feeba = t327;
    *(uint8_t*)0x7fff001feeb9 = t328;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t329;
    *(uint8_t*)0x7fff001feec6 = t330;
    *(uint8_t*)0x7fff001feec5 = t331;
    *(uint8_t*)0x7fff001feec4 = t332;
    *(uint8_t*)0x7fff001feec3 = t333;
    *(uint8_t*)0x7fff001feec2 = t334;
    *(uint8_t*)0x7fff001feec1 = t335;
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
    *(uint8_t*)0x7fff001feee7 = t336;
    *(uint8_t*)0x7fff001feee6 = t337;
    *(uint8_t*)0x7fff001feee5 = t338;
    *(uint8_t*)0x7fff001feee4 = t339;
    *(uint8_t*)0x7fff001feee3 = t340;
    *(uint8_t*)0x7fff001feee2 = t341;
    *(uint8_t*)0x7fff001feee1 = t342;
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
    *(uint8_t*)0x7fff001feeff = t343;
    *(uint8_t*)0x7fff001feefe = t344;
    *(uint8_t*)0x7fff001feefd = t345;
    *(uint8_t*)0x7fff001feefc = t346;
    *(uint8_t*)0x7fff001feefb = t347;
    *(uint8_t*)0x7fff001feefa = t348;
    *(uint8_t*)0x7fff001feef9 = t349;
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
    *(uint8_t*)0x7fff001fef0f = t350;
    *(uint8_t*)0x7fff001fef0e = t351;
    *(uint8_t*)0x7fff001fef0d = t352;
    *(uint8_t*)0x7fff001fef0c = t353;
    *(uint8_t*)0x7fff001fef0b = t354;
    *(uint8_t*)0x7fff001fef0a = t355;
    *(uint8_t*)0x7fff001fef09 = t356;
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
    *(uint8_t*)0x7fff001fef37 = t357;
    *(uint8_t*)0x7fff001fef36 = t358;
    *(uint8_t*)0x7fff001fef35 = t359;
    *(uint8_t*)0x7fff001fef34 = t360;
    *(uint8_t*)0x7fff001fef33 = t361;
    *(uint8_t*)0x7fff001fef32 = t362;
    *(uint8_t*)0x7fff001fef31 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef7f = t371;
    *(uint8_t*)0x7fff001fef7e = t372;
    *(uint8_t*)0x7fff001fef7d = t373;
    *(uint8_t*)0x7fff001fef7c = t374;
    *(uint8_t*)0x7fff001fef7b = t375;
    *(uint8_t*)0x7fff001fef7a = t376;
    *(uint8_t*)0x7fff001fef79 = t377;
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
    *(uint8_t*)0x7fff001fefbf = t378;
    *(uint8_t*)0x7fff001fefbe = t379;
    *(uint8_t*)0x7fff001fefbd = t380;
    *(uint8_t*)0x7fff001fefbc = t381;
    *(uint8_t*)0x7fff001fefbb = t382;
    *(uint8_t*)0x7fff001fefba = t383;
    *(uint8_t*)0x7fff001fefb9 = t384;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dd3d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180076c8b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180076c9c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18125b9fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18125ba35: cmp rcx, rax
    *(bytes<0>*)<sym> = t385;

    // 0x18125ba38: adc r11d, 0
    *(bytes<0>*)<sym> = t386;

    // 0x18125ba4d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1d9a89459a758997;

    // 0x18125ba60: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1d9a89459a758998;

    // 0x18125ba67: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2887;

    // 0x18125ba8c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf02af7836cb59839;

    // 0x18125ba9f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf02af7836cb5983a;

    // 0x18125baa6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2957;

    // 0x18125baaa: lea r10d, [rdx + 0x40]
    *(bytes<0>*)<sym> = t387;

    // 0x18125bab3: and r10d, edi
    *(bytes<0>*)<sym> = t388;

    // 0x18125babf: cmp r10d, 0x40
    *(bytes<0>*)<sym> = t389;

    // 0x18125bac6: add r15d, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x18125bae0: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t391;

    // 0x18125baeb: and r12d, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x18125baee: add r12d, eax
    *(bytes<0>*)<sym> = t393;

    // 0x18125baf1: or r15d, r12d
    *(bytes<0>*)<sym> = t394;

    // 0x18125bb0f: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t395;

    // 0x18125bb20: movzx ebx, bl
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x18125bb43: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x18125bb47: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xc06aba91629f79e9;

    // 0x18125bb4a: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18125bb5a: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xc06aba91629f79ea;

    // 0x18125bc0f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3225;

    // 0x18125bc56: cmp r12, rax
    *(bytes<0>*)<sym> = t398;

    // 0x18125bc61: and ecx, r10d
    *(bytes<0>*)<sym> = t399;

    // 0x18125bc64: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v3532;

    // 0x18125bc76: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3043;

    // 0x18125bc81: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t407;
    *(uint8_t*)0x7fff001fed36 = t408;
    *(uint8_t*)0x7fff001fed35 = t409;
    *(uint8_t*)0x7fff001fed34 = t410;
    *(uint8_t*)0x7fff001fed33 = t411;
    *(uint8_t*)0x7fff001fed32 = t412;
    *(uint8_t*)0x7fff001fed31 = t413;
    *(uint64_t*)0x7fff001fed30 = v3567;

    // 0x18125bc8b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xe1;
    *(uint8_t*)0x7fff001fed96 = 0x91;
    *(uint8_t*)0x7fff001fed95 = 0xf8;
    *(uint8_t*)0x7fff001fed94 = 0x1f;
    *(uint8_t*)0x7fff001fed93 = 0x22;
    *(uint8_t*)0x7fff001fed92 = 0x4b;
    *(uint8_t*)0x7fff001fed91 = 0xce;
    *(uint64_t*)0x7fff001fed90 = v3586;

    // 0x18125bc96: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t414;
    *(uint8_t*)0x7fff001fed3e = t415;
    *(uint8_t*)0x7fff001fed3d = t416;
    *(uint8_t*)0x7fff001fed3c = t417;
    *(uint8_t*)0x7fff001fed3b = t418;
    *(uint8_t*)0x7fff001fed3a = t419;
    *(uint8_t*)0x7fff001fed39 = t420;
    *(uint64_t*)0x7fff001fed38 = v3599;

    // 0x18125bca1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t421;
    *(uint8_t*)0x7fff001fedee = t422;
    *(uint8_t*)0x7fff001feded = t423;
    *(uint8_t*)0x7fff001fedec = t424;
    *(uint8_t*)0x7fff001fedeb = t425;
    *(uint8_t*)0x7fff001fedea = t426;
    *(uint8_t*)0x7fff001fede9 = t427;
    *(uint64_t*)0x7fff001fede8 = v3612;

    // 0x18125bca9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t428;
    *(uint8_t*)0x7fff001fed5e = t429;
    *(uint8_t*)0x7fff001fed5d = t430;
    *(uint8_t*)0x7fff001fed5c = t431;
    *(uint8_t*)0x7fff001fed5b = t432;
    *(uint8_t*)0x7fff001fed5a = t433;
    *(uint8_t*)0x7fff001fed59 = t434;
    *(uint64_t*)0x7fff001fed58 = v3625;

    // 0x18125bcb7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t435;
    *(uint8_t*)0x7fff001fed4e = t436;
    *(uint8_t*)0x7fff001fed4d = t437;
    *(uint8_t*)0x7fff001fed4c = t438;
    *(uint8_t*)0x7fff001fed4b = t439;
    *(uint8_t*)0x7fff001fed4a = t440;
    *(uint8_t*)0x7fff001fed49 = t441;
    *(uint64_t*)0x7fff001fed48 = v3638;

    // 0x18125bccc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t442;
    *(uint8_t*)0x7fff001fed46 = t443;
    *(uint8_t*)0x7fff001fed45 = t444;
    *(uint8_t*)0x7fff001fed44 = t445;
    *(uint8_t*)0x7fff001fed43 = t446;
    *(uint8_t*)0x7fff001fed42 = t447;
    *(uint8_t*)0x7fff001fed41 = t448;
    *(uint64_t*)0x7fff001fed40 = v3653;

    // 0x18125bcda: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3666;

    // 0x18125bce8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t449;
    *(uint8_t*)0x7fff001fedbe = t450;
    *(uint8_t*)0x7fff001fedbd = t451;
    *(uint8_t*)0x7fff001fedbc = t452;
    *(uint8_t*)0x7fff001fedbb = t453;
    *(uint8_t*)0x7fff001fedba = t454;
    *(uint8_t*)0x7fff001fedb9 = t455;
    *(uint64_t*)0x7fff001fedb8 = v3679;

    // 0x18125bcf3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3692;

    // 0x18125bcfe: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t456;
    *(uint8_t*)0x7fff001fedf6 = t457;
    *(uint8_t*)0x7fff001fedf5 = t458;
    *(uint8_t*)0x7fff001fedf4 = t459;
    *(uint8_t*)0x7fff001fedf3 = t460;
    *(uint8_t*)0x7fff001fedf2 = t461;
    *(uint8_t*)0x7fff001fedf1 = t462;
    *(uint64_t*)0x7fff001fedf0 = v3705;

    // 0x18125bd06: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3718;

    // 0x18125bd84: mov dword ptr [rax + r10], r9d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18125bd88: lea r10d, [rdx + 0x48]
    *(bytes<0>*)<sym> = t463;

    // 0x18125bd8c: and r10d, 0xffffff
    *(bytes<0>*)<sym> = t464;

    // 0x18125bd96: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t465;
    *(uint8_t*)0x7fff001fedc6 = t466;
    *(uint8_t*)0x7fff001fedc5 = t467;
    *(uint8_t*)0x7fff001fedc4 = t468;
    *(uint8_t*)0x7fff001fedc3 = t469;
    *(uint8_t*)0x7fff001fedc2 = t470;
    *(uint8_t*)0x7fff001fedc1 = t471;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18125bda1: cmp r10d, 0x48
    *(bytes<0>*)<sym> = t472;

    // 0x18125bda9: add eax, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x18125bdbd: test eax, 0xffffff
    *(bytes<0>*)<sym> = t474;

    // 0x18125bdc6: and r15d, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x18125bdc9: add r15d, edx
    *(bytes<0>*)<sym> = t476;

    // 0x18125bdf6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4039;

    // 0x18125be35: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v4039;

    // 0x18125be5d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4145;

    // 0x18125be71: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v4170;

    // 0x18125be94: cmp rax, 8
    *(bytes<0>*)<sym> = t477;

    // 0x18125be98: adc r10d, 0
    *(bytes<0>*)<sym> = t478;

    // 0x18125becf: mov eax, edx
    *(bytes<0>*)<sym> = t479;

    // 0x18125bed1: and eax, edi
    *(bytes<0>*)<sym> = t480;

    // 0x18125bed3: lea r10d, [rdx + 8]
    *(bytes<0>*)<sym> = t481;

    // 0x18125bed7: and r10d, edi
    *(bytes<0>*)<sym> = t482;

    // 0x18125bee1: mov r14d, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x18125bee4: and r14d, edi
    *(bytes<0>*)<sym> = t484;

    // 0x18125bee7: cmp r10d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x18125beea: adc r11d, 0
    *(bytes<0>*)<sym> = t486;

    // 0x18125bef8: and eax, edi
    *(bytes<0>*)<sym> = t487;

    // 0x18125bf01: mov r15d, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x18125bf04: and r15d, edi
    *(bytes<0>*)<sym> = t489;

    // 0x18125bf07: cmp eax, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x18125bf0a: adc r11d, 0
    *(bytes<0>*)<sym> = t491;

    // 0x18125bf1b: and edi, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x18125bf2c: cmp r15d, edi
    *(bytes<0>*)<sym> = t493;

    // 0x18125bf36: movzx eax, dil
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x18125bfb2: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t496;
    *(uint8_t*)0x7fff001fed76 = t497;
    *(uint8_t*)0x7fff001fed75 = t498;
    *(uint8_t*)0x7fff001fed74 = t499;
    *(uint8_t*)0x7fff001fed73 = t500;
    *(uint8_t*)0x7fff001fed72 = t501;
    *(uint8_t*)0x7fff001fed71 = t502;
    *(uint64_t*)0x7fff001fed70 = v4606;

    // 0x18125c056: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4789;

    // 0x18125c145: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5063;

    // 0x18125c159: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x34;

    // 0x18125c164: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5101;

    // 0x18125c1bd: cmp r15, rax
    *(bytes<0>*)<sym> = t503;

    // 0x18125c1c6: movzx eax, r12b
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x18125c1ef: and r8d, eax
    *(bytes<0>*)<sym> = t506;

    // 0x18125c1f2: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t507;
    *(uint8_t*)0x7fff001fee16 = t508;
    *(uint8_t*)0x7fff001fee15 = t509;
    *(uint8_t*)0x7fff001fee14 = t510;
    *(uint8_t*)0x7fff001fee13 = t511;
    *(uint8_t*)0x7fff001fee12 = t512;
    *(uint8_t*)0x7fff001fee11 = t513;
    *(uint64_t*)0x7fff001fee10 = v5273;

    // 0x18125c2e5: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5567;

    // 0x18125c337: cmp r15, rax
    *(bytes<0>*)<sym> = 0x336b4166a9a3a00e;

    // 0x18125c36b: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5723;

    // 0x18125c37c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x71;
    *(uint8_t*)0x7fff001fee0e = 0x5c;
    *(uint8_t*)0x7fff001fee0d = 0x3d;
    *(uint8_t*)0x7fff001fee0c = 0xcd;
    *(uint8_t*)0x7fff001fee0b = 0x70;
    *(uint8_t*)0x7fff001fee0a = 0x2b;
    *(uint8_t*)0x7fff001fee09 = 0xe6;
    *(uint64_t*)0x7fff001fee08 = v5752;

    // 0x18125c3ab: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5815;

    // 0x18125c4aa: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6111;

    // 0x18125c4c7: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v6135;

    // 0x18125c512: cmp rsi, rcx
    *(bytes<0>*)<sym> = v6200;

    // 0x18125c519: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18125c532: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6257;

    // 0x18125c64e: movzx eax, al
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x18125c661: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x5d;
    *(uint8_t*)0x7fff001fedf6 = 0xfd;
    *(uint8_t*)0x7fff001fedf5 = 0x9e;
    *(uint8_t*)0x7fff001fedf4 = 0x30;
    *(uint8_t*)0x7fff001fedf3 = 0x22;
    *(uint8_t*)0x7fff001fedf2 = 0xb3;
    *(uint8_t*)0x7fff001fedf1 = 0xd1;
    *(uint64_t*)0x7fff001fedf0 = v6629;

    // 0x18125c6a0: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6616;

    // 0x18125c6a7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t516;
    *(uint8_t*)0x7fff001fee1e = t517;
    *(uint8_t*)0x7fff001fee1d = t518;
    *(uint8_t*)0x7fff001fee1c = t519;
    *(uint8_t*)0x7fff001fee1b = t520;
    *(uint8_t*)0x7fff001fee1a = t521;
    *(uint8_t*)0x7fff001fee19 = t522;
    *(uint64_t*)0x7fff001fee18 = v6732;

    // 0x18125c6bf: and eax, edx
    *(bytes<0>*)<sym> = t523;

    // 0x18125c6c5: or eax, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x18125c6cc: and r12d, eax
    *(bytes<0>*)<sym> = t525;

    // 0x18125c714: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t526;
    *(uint8_t*)0x7fff001fee06 = t527;
    *(uint8_t*)0x7fff001fee05 = t528;
    *(uint8_t*)0x7fff001fee04 = t529;
    *(uint8_t*)0x7fff001fee03 = t530;
    *(uint8_t*)0x7fff001fee02 = t531;
    *(uint8_t*)0x7fff001fee01 = t532;
    *(uint64_t*)0x7fff001fee00 = v6857;

    // 0x18125c733: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6892;

    // 0x18125c752: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6927;

    // 0x18125c775: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t533;
    *(uint8_t*)0x7fff001fee46 = t534;
    *(uint8_t*)0x7fff001fee45 = t535;
    *(uint8_t*)0x7fff001fee44 = t536;
    *(uint8_t*)0x7fff001fee43 = t537;
    *(uint8_t*)0x7fff001fee42 = t538;
    *(uint8_t*)0x7fff001fee41 = t539;
    *(uint64_t*)0x7fff001fee40 = v6979;

    // 0x18125c778: mov qword ptr [r9 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t540;
    *(uint8_t*)0x7fff001fee7e = t541;
    *(uint8_t*)0x7fff001fee7d = t542;
    *(uint8_t*)0x7fff001fee7c = t543;
    *(uint8_t*)0x7fff001fee7b = t544;
    *(uint8_t*)0x7fff001fee7a = t545;
    *(uint8_t*)0x7fff001fee79 = t546;
    *(uint64_t*)0x7fff001fee78 = v6969;

    // 0x18125c78d: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t547;
    *(uint8_t*)0x7fff001feebe = t548;
    *(uint8_t*)0x7fff001feebd = t549;
    *(uint8_t*)0x7fff001feebc = t550;
    *(uint8_t*)0x7fff001feebb = t551;
    *(uint8_t*)0x7fff001feeba = t552;
    *(uint8_t*)0x7fff001feeb9 = t553;
    *(uint64_t*)0x7fff001feeb8 = v7017;

    // 0x18125c818: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t554;
    *(uint8_t*)0x7fff001feec6 = t555;
    *(uint8_t*)0x7fff001feec5 = t556;
    *(uint8_t*)0x7fff001feec4 = t557;
    *(uint8_t*)0x7fff001feec3 = t558;
    *(uint8_t*)0x7fff001feec2 = t559;
    *(uint8_t*)0x7fff001feec1 = t560;
    *(uint64_t*)0x7fff001feec0 = v7204;

    // 0x18125c841: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t561;
    *(uint8_t*)0x7fff001feefe = t562;
    *(uint8_t*)0x7fff001feefd = t563;
    *(uint8_t*)0x7fff001feefc = t564;
    *(uint8_t*)0x7fff001feefb = t565;
    *(uint8_t*)0x7fff001feefa = t566;
    *(uint8_t*)0x7fff001feef9 = t567;
    *(uint64_t*)0x7fff001feef8 = v7266;

    // 0x18125c861: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t568;
    *(uint8_t*)0x7fff001fef0e = t569;
    *(uint8_t*)0x7fff001fef0d = t570;
    *(uint8_t*)0x7fff001fef0c = t571;
    *(uint8_t*)0x7fff001fef0b = t572;
    *(uint8_t*)0x7fff001fef0a = t573;
    *(uint8_t*)0x7fff001fef09 = t574;
    *(uint64_t*)0x7fff001fef08 = v7301;

    // 0x18125c8dc: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7476;

    // 0x18125c92f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7563;

    // 0x1803c076c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1803c0771;

    // 0x1803c0779: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1803c077e;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v7742;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v7746;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t589;
    *(uint8_t*)0x7fff001fefe6 = t590;
    *(uint8_t*)0x7fff001fefe5 = t591;
    *(uint8_t*)0x7fff001fefe4 = t592;
    *(uint8_t*)0x7fff001fefe3 = t593;
    *(uint8_t*)0x7fff001fefe2 = t594;
    *(uint8_t*)0x7fff001fefe1 = t595;
    *(uint64_t*)0x7fff001fefe0 = v7766;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7756;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t596;
    *(uint8_t*)0x7fff001fefd6 = t597;
    *(uint8_t*)0x7fff001fefd5 = t598;
    *(uint8_t*)0x7fff001fefd4 = t599;
    *(uint8_t*)0x7fff001fefd3 = t600;
    *(uint8_t*)0x7fff001fefd2 = t601;
    *(uint8_t*)0x7fff001fefd1 = t602;
    *(uint64_t*)0x7fff001fefd0 = v7762;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t603;
    *(uint8_t*)0x7fff001fefce = t604;
    *(uint8_t*)0x7fff001fefcd = t605;
    *(uint8_t*)0x7fff001fefcc = t606;
    *(uint8_t*)0x7fff001fefcb = t607;
    *(uint8_t*)0x7fff001fefca = t608;
    *(uint8_t*)0x7fff001fefc9 = t609;
    *(uint64_t*)0x7fff001fefc8 = v7720;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t610;
    *(uint8_t*)0x7fff001fefc6 = t611;
    *(uint8_t*)0x7fff001fefc5 = t612;
    *(uint8_t*)0x7fff001fefc4 = t613;
    *(uint8_t*)0x7fff001fefc3 = t614;
    *(uint8_t*)0x7fff001fefc2 = t615;
    *(uint8_t*)0x7fff001fefc1 = t616;
    *(uint64_t*)0x7fff001fefc0 = v7776;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t617;
    *(uint8_t*)0x7fff001fefbe = t618;
    *(uint8_t*)0x7fff001fefbd = t619;
    *(uint8_t*)0x7fff001fefbc = t620;
    *(uint8_t*)0x7fff001fefbb = t621;
    *(uint8_t*)0x7fff001fefba = t622;
    *(uint8_t*)0x7fff001fefb9 = t623;
    *(uint64_t*)0x7fff001fefb8 = v7754;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7908;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7908;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t624;
    *(uint8_t*)0x7fff001fefb6 = t625;
    *(uint8_t*)0x7fff001fefb5 = t626;
    *(uint8_t*)0x7fff001fefb4 = t627;
    *(uint8_t*)0x7fff001fefb3 = t628;
    *(uint8_t*)0x7fff001fefb2 = t629;
    *(uint8_t*)0x7fff001fefb1 = t630;
    *(uint64_t*)0x7fff001fefb0 = v7902;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8007;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t631;
    *(uint8_t*)0x7fff001fef86 = t632;
    *(uint8_t*)0x7fff001fef85 = t633;
    *(uint8_t*)0x7fff001fef84 = t634;
    *(uint8_t*)0x7fff001fef83 = t635;
    *(uint8_t*)0x7fff001fef82 = t636;
    *(uint8_t*)0x7fff001fef81 = t637;
    *(uint64_t*)0x7fff001fef80 = v7904;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t638;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8026;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t640;
    *(uint8_t*)0x7fff001fefa6 = t641;
    *(uint8_t*)0x7fff001fefa5 = t642;
    *(uint8_t*)0x7fff001fefa4 = t643;
    *(uint8_t*)0x7fff001fefa3 = t644;
    *(uint8_t*)0x7fff001fefa2 = t645;
    *(uint8_t*)0x7fff001fefa1 = t646;
    *(uint64_t*)0x7fff001fefa0 = v7748;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;
```
