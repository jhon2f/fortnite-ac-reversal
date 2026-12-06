# Devirtualized pseudocode — chain driver_1403c5e6e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c5e6e` |
| seed | `0x66f3b4ba6432e595` |
| insns_emulated | `4000` |
| expected_insns | `1259` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b85a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1168 |
| raw mem_writes | 6679 |
| stmts after lifting | 7846 |
| constant-only writes before fold | 6756 |
| constant-only writes after fold  | 6756 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6056 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b85c
```

## CSE common sub-expressions

```
    t1 = (v2902 - v2900)
    t2 = -(v3123)
    t3 = (v3125 & v3020)
    t4 = -(v2898)
    t5 = (v3148 >> 0x23)
    t6 = zext<?>(v3167)
    t7 = zext<?>(v3178)
    t8 = (v3140 & v3020)
    t9 = zext<?>(v3202)
   t10 = (v3203 << 0x23)
   t11 = (v3211 | v3187)
   t12 = (v3227 ^ v3225)
   t13 = (v3229 * v3225)
   t14 = (v3240 >> 0x3c)
   t15 = (v3249 >> 0x20)
   t16 = (v3251 >> (zext<64>(extract<7:0>(v3242)) & 0x3f))
   t17 = (v3258 ^ v3236)
   t18 = (v3265 * v3225)
   t19 = (v3278 ^ v3276)
   t20 = (v3282 * v3276)
   t21 = (v3293 >> 0x3c)
   t22 = (v3302 >> 0x20)
   t23 = (v3304 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t24 = (v3311 ^ v3289)
   t25 = (v3318 * v3276)
   t26 = (v3272 ^ v3325)
   t27 = (v3338 ^ v3329)
   t28 = (v3349 ^ v3347)
   t29 = (v3362 * v3347)
   t30 = (v3373 >> 0x3c)
   t31 = (v3382 >> 0x20)
   t32 = (v3384 >> (zext<64>(extract<7:0>(v3375)) & 0x3f))
   t33 = (v3391 ^ v3369)
   t34 = (v3398 * v3347)
   t35 = (v3405 ^ v3336)
   t36 = (v3427 ^ v3420)
   t37 = (v3429 | v3340)
   t38 = concat(0x0, ((v3448 == 1) ? 0x1 : 0x0))
   t39 = (v3454 ^ v3452)
   t40 = (v3456 * v3452)
   t41 = (v3467 >> 0x3c)
   t42 = (v3476 >> 0x20)
   t43 = (v3478 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t44 = (v3485 ^ v3463)
   t45 = (v3492 * v3452)
   t46 = (v3499 ^ v3336)
   t47 = concat(0x0, ((v3518 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3524)
   t49 = (v3107 * v3525)
   t50 = (v3532 + v3115)
   t51 = zext<?>(v3576)
   t52 = -(v3150)
   t53 = (v3625 & v3616)
   t54 = zext<?>(v3659)
   t55 = (v3660 << 0x23)
   t56 = (v3668 | v3644)
   t57 = (v3684 ^ v3682)
   t58 = (v3686 * v3682)
   t59 = (v3697 >> 0x3c)
   t60 = (v3706 >> 0x20)
   t61 = (v3708 >> (zext<64>(extract<7:0>(v3699)) & 0x3f))
   t62 = (v3715 ^ v3693)
   t63 = (v3731 ^ v3729)
   t64 = (v3733 * v3729)
   t65 = (v3744 >> 0x3c)
   t66 = (v3753 >> 0x20)
   t67 = (v3755 >> (zext<64>(extract<7:0>(v3746)) & 0x3f))
   t68 = (v3722 * v3682)
   t69 = (v3762 ^ v3740)
   t70 = (v3773 * v3729)
   t71 = (v3769 ^ v3780)
   t72 = (v3793 ^ v3784)
   t73 = concat(0x0, ((v3807 == 1) ? 0x1 : 0x0))
   t74 = (v3833 ^ v3818)
   t75 = (v3835 * v3818)
   t76 = (v3846 >> 0x3c)
   t77 = (v3855 >> 0x20)
   t78 = (v3857 >> (zext<64>(extract<7:0>(v3848)) & 0x3f))
   t79 = (v3864 ^ v3842)
   t80 = (v3871 * v3818)
   t81 = (v3878 ^ v3791)
   t82 = (v3900 ^ v3882)
   t83 = concat(0x0, ((v3914 == 1) ? 0x1 : 0x0))
   t84 = (v3909 | v3802)
   t85 = concat(extract<63:8>(v3675), ((v3930 == 0) ? 0x1 : 0x0))
   t86 = (v3940 ^ v3938)
   t87 = (v3942 * v3938)
   t88 = (v3953 >> 0x3c)
   t89 = (v3962 >> 0x20)
   t90 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t91 = (v3971 ^ v3949)
   t92 = (v3978 * v3938)
   t93 = (v3985 ^ v3791)
   t94 = concat(0x0, ((v4011 == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, ((v4011 == 0) ? 0x1 : 0x0))
   t96 = concat(0x0, (((v4011 == 0) ? 0x1 : 0x0) | ((v3930 == 0) ? 0x1 : 0x0)))
   t97 = zext<?>(v4049)
   t98 = (v4050 | v3536)
   t99 = (v3608 * v4052)
  t100 = (v4059 + v3598)
  t101 = (v4160 * v4144)
  t102 = (v4162 + v4152)
  t103 = (v4140 - v3150)
  t104 = (v4180 * v4674)
  t105 = (v4681 + v2904)
  t106 = (v4144 * v4674)
  t107 = (v4712 + v4152)
  t108 = (v4777 * v4674)
  t109 = (v4793 + v4785)
  t110 = (v4865 ^ v4863)
  t111 = (v4869 * v4863)
  t112 = (v4880 >> 0x3c)
  t113 = (v4889 >> 0x20)
  t114 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
  t115 = (v4907 ^ v4905)
  t116 = (v4911 * v4905)
  t117 = (v4922 >> 0x3c)
  t118 = (v4931 >> 0x20)
  t119 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
  t120 = (v4898 ^ v4876)
  t121 = (v4947 * v4863)
  t122 = (v4940 ^ v4918)
  t123 = (v4958 * v4905)
  t124 = (v4954 ^ v4965)
  t125 = (v4994 ^ v4987)
  t126 = concat(0x0, ((v5008 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v5012)
  t128 = (v5024 ^ v5022)
  t129 = (v5039 * v5022)
  t130 = (v5050 >> 0x3c)
  t131 = (v5059 >> 0x20)
  t132 = (v5061 >> (zext<64>(extract<7:0>(v5052)) & 0x3f))
  t133 = (v5068 ^ v5046)
  t134 = (v5075 * v5022)
  t135 = (v5082 ^ v4965)
  t136 = (v5106 ^ v5099)
  t137 = concat(0x0, ((v5120 == 1) ? 0x1 : 0x0))
  t138 = (v5133 ^ v5131)
  t139 = (v5135 * v5131)
  t140 = (v5146 >> 0x3c)
  t141 = (v5155 >> 0x20)
  t142 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
  t143 = (v5164 ^ v5142)
  t144 = (v5171 * v5131)
  t145 = zext<?>(v5182)
  t146 = concat(extract<63:8>(v5183), (((v5120 == 1) ? 0x1 : 0x0) & ((v5008 == 1) ? 0x1 : 0x0)))
  t147 = (v5178 ^ v5086)
  t148 = (v5199 ^ v5192)
  t149 = concat(0x0, ((v5206 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5220)
  t151 = zext<?>(v5230)
  t152 = (v5231 | v4674)
  t153 = (v5238 * v4971)
  t154 = (v5245 + v4979)
  t155 = (v5201 | v5003)
  t156 = (v5302 | v5115)
  t157 = concat(0x0, ((v5347 == 0) ? 0x1 : 0x0))
  t158 = zext<?>(v5351)
  t159 = zext<?>(v5354)
  t160 = zext<?>(v5369)
  t161 = zext<?>(v5377)
  t162 = zext<?>(v5385)
  t163 = zext<?>(v5393)
  t164 = zext<?>(v5401)
  t165 = zext<?>(v5409)
  t166 = (v5410 * v5294)
  t167 = (v5441 + v5417)
  t168 = (v5911 - v5919)
  t169 = (v5969 + v5921)
  t170 = (v5971 * v6177)
  t171 = (v6183 - v5893)
  t172 = (v6179 + v6196)
  t173 = (v6358 ^ v6356)
  t174 = (v6360 * v6356)
  t175 = (v6371 >> 0x3c)
  t176 = (v6380 >> 0x20)
  t177 = (v6382 >> (zext<64>(extract<7:0>(v6373)) & 0x3f))
  t178 = (v6389 ^ v6367)
  t179 = (v6414 * v6356)
  t180 = (v6421 ^ v3791)
  t181 = (v6520 + v6512)
  t182 = (v6731 + v6681)
  t183 = (v6733 + v6668)
  t184 = zext<?>(v7082)
  t185 = zext<?>(v7087)
  t186 = zext<?>(v7104)
  t187 = zext<?>(v7107)
  t188 = zext<?>(v7115)
  t189 = zext<?>(v7123)
  t190 = zext<?>(v7340)
  t191 = (v7458 ^ v7456)
  t192 = (v7460 * v7456)
  t193 = (v7471 >> 0x3c)
  t194 = (v7480 >> 0x20)
  t195 = (v7482 >> (zext<64>(extract<7:0>(v7473)) & 0x3f))
  t196 = (v7489 ^ v7467)
  t197 = (v7506 * v7456)
  t198 = (v7517 + v6425)
  t199 = (v7513 ^ v4965)
  t200 = (v7568 + v7529)
  t201 = (v7600 + v7592)
  t202 = (v7612 ^ v7610)
  t203 = (v7614 * v7610)
  t204 = (v7625 >> 0x3c)
  t205 = (v7634 >> 0x20)
  t206 = zext<?>(v7643)
  t207 = (v7636 >> (zext<64>(extract<7:0>(v7627)) & 0x3f))
  t208 = (v7646 ^ v7621)
  t209 = (v7653 * v7610)
  t210 = (v7660 ^ v3336)
  t211 = (v7709 + v7701)
  t212 = (v7796 - v7798)
  t213 = (v7826 - v7816)
  t214 = (v7841 + v7833)
  t215 = (v7913 - v7816)
  t216 = (v7955 - v7816)
  t217 = (v8094 * v8096)
  t218 = (v8335 * v8337)
  t219 = concat(extract<63:8>(v8337), 0x1)
  t220 = concat(extract<63:8>(v8337), (0x1 | ((v3930 == 0) ? 0x1 : 0x0)))
  t221 = zext<?>(v8385)
  t222 = (v8377 | v8386)
  t223 = (v8416 - v8418)
  t224 = (v8409 * v8420)
  t225 = (v8432 - v8418)
  t226 = (v8418 + v8428)
  t227 = (v8434 - v8428)
  t228 = (v8499 + v6425)
  t229 = concat(0x4042a9, ((v3914 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v8546)
  t231 = concat(extract<63:8>(v8547), (((v4011 == 1) ? 0x1 : 0x0) & v3815))
  t232 = zext<?>(v8567)
  t233 = concat(extract<63:8>(v8568), 0x0)
  t234 = zext<?>(v8631)
  t235 = concat(extract<63:8>(v8634), 0x0)
  t236 = concat(extract<63:8>(v8643), 0x0)
  t237 = concat(extract<63:8>(v8547), ((((v4011 == 1) ? 0x1 : 0x0) & v3815) & 0x1))
  t238 = concat(extract<63:8>(v8547), 0x0)
  t239 = (v8668 + v8481)
  t240 = (v8678 + v8670)
  t241 = (v8680 + v7544)
  t242 = zext<?>(v8703)
  t243 = concat(extract<63:8>(v8704), extract<7:0>((v8688 + v8525)))
  t244 = concat(extract<63:16>(v8704), 0x0)
  t245 = zext<?>(v8776)
  t246 = (v8507 >> 0x8)
  t247 = (v8792 - v8784)
  t248 = zext<?>(v8851)
  t249 = zext<?>(v8866)
  t250 = zext<?>(v8874)
  t251 = zext<?>(v8882)
  t252 = (v8688 >> 0x8)
  t253 = (v8899 - v8784)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<63:56>(v2805)
  t339 = extract<55:48>(v2805)
  t340 = extract<47:40>(v2805)
  t341 = extract<39:32>(v2805)
  t342 = extract<31:24>(v2805)
  t343 = extract<23:16>(v2805)
  t344 = extract<15:8>(v2805)
  t345 = extract<63:56>(v2831)
  t346 = extract<55:48>(v2831)
  t347 = extract<47:40>(v2831)
  t348 = extract<39:32>(v2831)
  t349 = extract<31:24>(v2831)
  t350 = extract<23:16>(v2831)
  t351 = extract<15:8>(v2831)
  t352 = extract<63:56>(v2844)
  t353 = extract<55:48>(v2844)
  t354 = extract<47:40>(v2844)
  t355 = extract<39:32>(v2844)
  t356 = extract<31:24>(v2844)
  t357 = extract<23:16>(v2844)
  t358 = extract<15:8>(v2844)
  t359 = extract<63:56>(v2904)
  t360 = extract<55:48>(v2904)
  t361 = extract<47:40>(v2904)
  t362 = extract<39:32>(v2904)
  t363 = extract<31:24>(v2904)
  t364 = extract<23:16>(v2904)
  t365 = extract<15:8>(v2904)
  t366 = extract<63:56>(v2979)
  t367 = extract<55:48>(v2979)
  t368 = extract<47:40>(v2979)
  t369 = extract<39:32>(v2979)
  t370 = extract<31:24>(v2979)
  t371 = extract<23:16>(v2979)
  t372 = extract<15:8>(v2979)
  t373 = extract<63:56>(v2992)
  t374 = extract<55:48>(v2992)
  t375 = extract<47:40>(v2992)
  t376 = extract<39:32>(v2992)
  t377 = extract<31:24>(v2992)
  t378 = extract<23:16>(v2992)
  t379 = extract<15:8>(v2992)
  t380 = extract<63:56>(v3005)
  t381 = extract<55:48>(v3005)
  t382 = extract<47:40>(v3005)
  t383 = extract<39:32>(v3005)
  t384 = extract<31:24>(v3005)
  t385 = extract<23:16>(v3005)
  t386 = extract<15:8>(v3005)
  t387 = (v3133 - 0x1)
  t388 = (extract<31:0>(v3152) - (0xffffffff + zext<?>(v3161)))
  t389 = -(v3167)
  t390 = (v3187 - v3133)
  t391 = (v3178 + zext<?>(v3196))
  t392 = extract<63:56>(v3280)
  t393 = extract<55:48>(v3280)
  t394 = extract<47:40>(v3280)
  t395 = extract<39:32>(v3280)
  t396 = extract<31:24>(v3280)
  t397 = extract<23:16>(v3280)
  t398 = extract<15:8>(v3280)
  t399 = extract<63:56>(v3336)
  t400 = extract<55:48>(v3336)
  t401 = extract<47:40>(v3336)
  t402 = extract<39:32>(v3336)
  t403 = extract<31:24>(v3336)
  t404 = extract<23:16>(v3336)
  t405 = extract<15:8>(v3336)
  t406 = (v3503 - v3510)
  t407 = (extract<31:0>(v3522) & extract<31:0>(v3450))
  t408 = extract<63:56>(v3525)
  t409 = extract<55:48>(v3525)
  t410 = extract<47:40>(v3525)
  t411 = extract<39:32>(v3525)
  t412 = extract<31:24>(v3524)
  t413 = extract<23:16>(v3524)
  t414 = extract<15:8>(v3524)
  t415 = extract<63:56>(v3150)
  t416 = extract<55:48>(v3150)
  t417 = extract<47:40>(v3150)
  t418 = extract<39:32>(v3150)
  t419 = extract<31:24>(v3150)
  t420 = extract<23:16>(v3150)
  t421 = extract<15:8>(v3150)
  t422 = (v3576 + zext<?>(v3653))
  t423 = ((v3807 == 1) ? 0x1 : 0x0)
  t424 = extract<31:0>(v3809)
  t425 = extract<63:56>(v3675)
  t426 = extract<55:48>(v3675)
  t427 = extract<47:40>(v3675)
  t428 = extract<39:32>(v3675)
  t429 = extract<31:24>(v3675)
  t430 = extract<23:16>(v3675)
  t431 = extract<15:8>(v3675)
  t432 = extract<63:56>(v3791)
  t433 = extract<55:48>(v3791)
  t434 = extract<47:40>(v3791)
  t435 = extract<39:32>(v3791)
  t436 = extract<31:24>(v3791)
  t437 = extract<23:16>(v3791)
  t438 = extract<15:8>(v3791)
  t439 = ((v3914 == 1) ? 0x1 : 0x0)
  t440 = extract<31:0>(v3916)
  t441 = ((v3930 == 0) ? 0x1 : 0x0)
  t442 = (v3989 - v3996)
  t443 = (((v4011 == 0) ? 0x1 : 0x0) | ((v3930 == 0) ? 0x1 : 0x0))
  t444 = zext<?>(v4048)
  t445 = extract<63:56>(v4834)
  t446 = extract<55:48>(v4834)
  t447 = extract<47:40>(v4834)
  t448 = extract<39:32>(v4834)
  t449 = extract<31:24>(v4834)
  t450 = extract<23:16>(v4834)
  t451 = extract<15:8>(v4834)
  t452 = extract<31:0>(v5010)
  t453 = extract<63:56>(v4909)
  t454 = extract<55:48>(v4909)
  t455 = extract<47:40>(v4909)
  t456 = extract<39:32>(v4909)
  t457 = extract<31:24>(v4909)
  t458 = extract<23:16>(v4909)
  t459 = extract<15:8>(v4909)
  t460 = extract<63:56>(v4965)
  t461 = extract<55:48>(v4965)
  t462 = extract<47:40>(v4965)
  t463 = extract<39:32>(v4965)
  t464 = extract<31:24>(v4965)
  t465 = extract<23:16>(v4965)
  t466 = extract<15:8>(v4965)
  t467 = ((v5120 == 1) ? 0x1 : 0x0)
  t468 = extract<31:0>(v5122)
  t469 = extract<31:0>(v5210)
  t470 = (((v5120 == 1) ? 0x1 : 0x0) & ((v5008 == 1) ? 0x1 : 0x0))
  t471 = zext<?>(v5219)
  t472 = extract<31:24>(v5220)
  t473 = extract<23:16>(v5220)
  t474 = extract<15:8>(v5220)
  t475 = (v5220 & extract<31:0>(v5210))
  t476 = (v5351 & extract<31:0>(v3916))
  t477 = extract<31:24>(v5354)
  t478 = extract<23:16>(v5354)
  t479 = extract<15:8>(v5354)
  t480 = extract<7:0>(v5354)
  t481 = (v5354 & concat(v4020, v4021, v4022, v4023))
  t482 = (v5369 & 0x1)
  t483 = (v5377 & 0x1)
  t484 = (v5385 & 0x1)
  t485 = (v5393 & extract<31:0>(v5349))
  t486 = (v5401 | v3524)
  t487 = extract<63:56>(v6196)
  t488 = extract<55:48>(v6196)
  t489 = extract<47:40>(v6196)
  t490 = extract<39:32>(v6196)
  t491 = extract<31:24>(v6196)
  t492 = extract<23:16>(v6196)
  t493 = extract<15:8>(v6196)
  t494 = extract<63:56>(v6425)
  t495 = extract<55:48>(v6425)
  t496 = extract<47:40>(v6425)
  t497 = extract<39:32>(v6425)
  t498 = extract<31:24>(v6425)
  t499 = extract<23:16>(v6425)
  t500 = extract<15:8>(v6425)
  t501 = extract<63:56>(v6893)
  t502 = extract<55:48>(v6893)
  t503 = extract<47:40>(v6893)
  t504 = extract<39:32>(v6893)
  t505 = extract<31:24>(v6893)
  t506 = extract<23:16>(v6893)
  t507 = extract<15:8>(v6893)
  t508 = (v7082 & extract<31:0>(v5210))
  t509 = extract<31:0>(v7102)
  t510 = (v7104 & 0x1)
  t511 = (v7107 & 0x1)
  t512 = (v7115 & 0x1)
  t513 = extract<63:56>(v7529)
  t514 = extract<55:48>(v7529)
  t515 = extract<47:40>(v7529)
  t516 = extract<39:32>(v7529)
  t517 = extract<31:24>(v7529)
  t518 = extract<23:16>(v7529)
  t519 = extract<15:8>(v7529)
  t520 = extract<63:56>(v7544)
  t521 = extract<55:48>(v7544)
  t522 = extract<47:40>(v7544)
  t523 = extract<39:32>(v7544)
  t524 = extract<31:24>(v7544)
  t525 = extract<23:16>(v7544)
  t526 = extract<15:8>(v7544)
  t527 = extract<31:0>(v7627)
  t528 = extract<63:56>(v8047)
  t529 = extract<55:48>(v8047)
  t530 = extract<47:40>(v8047)
  t531 = extract<39:32>(v8047)
  t532 = extract<31:24>(v8047)
  t533 = extract<23:16>(v8047)
  t534 = extract<15:8>(v8047)
  t535 = extract<63:56>(v8106)
  t536 = extract<55:48>(v8106)
  t537 = extract<47:40>(v8106)
  t538 = extract<39:32>(v8106)
  t539 = extract<31:24>(v8106)
  t540 = extract<23:16>(v8106)
  t541 = extract<15:8>(v8106)
  t542 = extract<63:56>(v8347)
  t543 = extract<55:48>(v8347)
  t544 = extract<47:40>(v8347)
  t545 = extract<39:32>(v8347)
  t546 = extract<31:24>(v8347)
  t547 = extract<23:16>(v8347)
  t548 = extract<15:8>(v8347)
  t549 = (0x1 | ((v3930 == 0) ? 0x1 : 0x0))
  t550 = zext<?>(v8384)
  t551 = extract<63:56>(v8462)
  t552 = extract<55:48>(v8462)
  t553 = extract<47:40>(v8462)
  t554 = extract<39:32>(v8462)
  t555 = extract<31:24>(v8462)
  t556 = extract<23:16>(v8462)
  t557 = extract<15:8>(v8462)
  t558 = extract<31:0>(v8544)
  t559 = extract<31:0>((v8525 + v8507))
  t560 = extract<31:0>((v8688 + v8525))
  t561 = (extract<31:0>(v8774) & extract<31:0>(v3809))
  t562 = (v8631 & extract<31:0>(v5010))
  t563 = (v8776 & 0x1)
  t564 = (v8866 & 0x1)
  t565 = (v8874 & 0x1)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140232d1a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140620d72: mov rbp, rsp
    rbp = v2770;

    // 0x140620d7c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140620d87: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140620d9c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140620da8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140620db7: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140620dee: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140620dfd: mov rdx, rsi
    rdx = v2898;

    // 0x140620e00: sub rdx, rdi
    rdx = t1;

    // 0x140620e0a: mov rax, r10
    rax = v2896;

    // 0x140620e15: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140620e24: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140620e33: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140620e42: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140620e51: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140620e60: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140620e7d: mov rax, rcx
    rax = v3018;

    // 0x140620e91: mov r12, rcx
    r12 = v3018;

    // 0x140620e9c: mov r11, rcx
    r11 = v3018;

    // 0x140620eb0: or rdx, rax
    rdx = v3066;

    // 0x140620ec0: mov rax, rsi
    rax = v2898;

    // 0x140620ec3: neg rax
    rax = t2;

    // 0x140620ec6: and rax, rbx
    rax = t3;

    // 0x140620ec9: sub rcx, rsi
    rcx = t4;

    // 0x140620ecc: mov rdi, rsi
    rdi = v2898;

    // 0x140620ecf: mov r8, rsi
    r8 = v2898;

    // 0x140620ed2: shr rdi, 0x23
    rdi = t5;

    // 0x140620eda: sbb edi, -1
    rdi = t6;

    // 0x140620ee0: sub r14d, edi
    r14 = t7;

    // 0x140620ee3: and rcx, rbx
    rcx = t8;

    // 0x140620ee9: adc r14d, 0
    r14 = t9;

    // 0x140620eed: shl r14, 0x23
    r14 = t10;

    // 0x140620ef1: or r14, rcx
    r14 = t11;

    // 0x140620efe: mov rbx, r14
    rbx = v3218;

    // 0x140620f01: xor rbx, rsi
    rbx = t12;

    // 0x140620f04: imul rbx, rsi
    rbx = t13;

    // 0x140620f08: mov rcx, rbx
    rcx = v3236;

    // 0x140620f0b: shr rcx, 0x3c
    rcx = t14;

    // 0x140620f0f: mov rax, rbx
    rax = v3236;

    // 0x140620f12: shr rax, 0x20
    rax = t15;

    // 0x140620f16: shr rax, cl
    rax = t16;

    // 0x140620f19: xor rax, rbx
    rax = t17;

    // 0x140620f1c: imul rax, rsi
    rax = t18;

    // 0x140620f2a: mov rbx, r14
    rbx = v3218;

    // 0x140620f2d: mov r15, r14
    r15 = v3218;

    // 0x140620f30: xor rbx, rsi
    rbx = t19;

    // 0x140620f33: imul rbx, rsi
    rbx = t20;

    // 0x140620f37: mov rcx, rbx
    rcx = v3289;

    // 0x140620f3a: shr rcx, 0x3c
    rcx = t21;

    // 0x140620f3e: mov r14, rbx
    r14 = v3289;

    // 0x140620f41: shr r14, 0x20
    r14 = t22;

    // 0x140620f45: shr r14, cl
    r14 = t23;

    // 0x140620f48: xor r14, rbx
    r14 = t24;

    // 0x140620f4b: imul r14, rsi
    r14 = t25;

    // 0x140620f4f: xor rax, r14
    rax = t26;

    // 0x140620f52: mov r13, r14
    r13 = v3325;

    // 0x140620f5f: xor rsi, rax
    rsi = t27;

    // 0x140620f6c: mov rbx, r15
    rbx = v3280;

    // 0x140620f76: xor rbx, rax
    rbx = t28;

    // 0x140620f79: imul rbx, rax
    rbx = t29;

    // 0x140620f7d: mov rcx, rbx
    rcx = v3369;

    // 0x140620f80: shr rcx, 0x3c
    rcx = t30;

    // 0x140620f84: mov r14, rbx
    r14 = v3369;

    // 0x140620f87: shr r14, 0x20
    r14 = t31;

    // 0x140620f8b: shr r14, cl
    r14 = t32;

    // 0x140620f8e: xor r14, rbx
    r14 = t33;

    // 0x140620f91: imul r14, rax
    r14 = t34;

    // 0x140620f9c: xor r14, r13
    r14 = t35;

    // 0x140620fa9: xor rcx, r14
    rcx = t36;

    // 0x140620fae: or rcx, rsi
    rcx = t37;

    // 0x140620fb1: sete al
    rax = t38;

    // 0x140620fbe: mov rbx, r15
    rbx = v3280;

    // 0x140620fc1: xor rbx, rsi
    rbx = t39;

    // 0x140620fc4: imul rbx, rsi
    rbx = t40;

    // 0x140620fc8: mov rcx, rbx
    rcx = v3463;

    // 0x140620fcb: shr rcx, 0x3c
    rcx = t41;

    // 0x140620fcf: mov r14, rbx
    r14 = v3463;

    // 0x140620fd2: shr r14, 0x20
    r14 = t42;

    // 0x140620fd6: shr r14, cl
    r14 = t43;

    // 0x140620fd9: xor r14, rbx
    r14 = t44;

    // 0x140620fdc: imul r14, rsi
    r14 = t45;

    // 0x140620fe0: xor r14, r13
    r14 = t46;

    // 0x140620ff5: sete cl
    rcx = t47;

    // 0x140620ff8: and ecx, eax
    rcx = t48;

    // 0x140620ffa: imul r9, rcx
    r9 = t49;

    // 0x140620ffe: mov r15, rcx
    r15 = v3525;

    // 0x140621005: add r9, rdx
    r9 = t50;

    // 0x140621017: mov rax, rbx
    rax = v3563;

    // 0x14062101a: mov rcx, rbx
    rcx = v3563;

    // 0x140621021: sub ebx, edi
    rbx = t51;

    // 0x140621027: mov rdi, r11
    rdi = v3064;

    // 0x140621034: sub rdx, r11
    rdx = v3606;

    // 0x140621044: sub rcx, r8
    rcx = t52;

    // 0x14062104e: and rcx, r10
    rcx = t53;

    // 0x140621054: adc ebx, 0
    rbx = t54;

    // 0x140621057: shl rbx, 0x23
    rbx = t55;

    // 0x14062105b: or rbx, rcx
    rbx = t56;

    // 0x140621068: mov r9, rbx
    r9 = v3675;

    // 0x14062106b: xor r9, rsi
    r9 = t57;

    // 0x14062106e: imul r9, rsi
    r9 = t58;

    // 0x140621072: mov rcx, r9
    rcx = v3693;

    // 0x140621075: shr rcx, 0x3c
    rcx = t59;

    // 0x140621079: mov rax, r9
    rax = v3693;

    // 0x14062107c: shr rax, 0x20
    rax = t60;

    // 0x140621080: shr rax, cl
    rax = t61;

    // 0x140621083: xor rax, r9
    rax = t62;

    // 0x140621090: mov r14, rbx
    r14 = v3675;

    // 0x140621093: xor r14, r9
    r14 = t63;

    // 0x140621096: imul r14, r9
    r14 = t64;

    // 0x14062109a: mov rcx, r14
    rcx = v3740;

    // 0x14062109d: shr rcx, 0x3c
    rcx = t65;

    // 0x1406210a1: mov r11, r14
    r11 = v3740;

    // 0x1406210a4: shr r11, 0x20
    r11 = t66;

    // 0x1406210a8: shr r11, cl
    r11 = t67;

    // 0x1406210ab: imul rax, rsi
    rax = t68;

    // 0x1406210af: xor r11, r14
    r11 = t69;

    // 0x1406210b2: imul r11, r9
    r11 = t70;

    // 0x1406210b6: xor rax, r11
    rax = t71;

    // 0x1406210b9: mov r13, r11
    r13 = v3780;

    // 0x1406210c8: xor rsi, rax
    rsi = t72;

    // 0x1406210cb: sete cl
    rcx = t73;

    // 0x1406210db: mov r11, rbx
    r11 = v3675;

    // 0x1406210e2: mov r9, rbx
    r9 = v3675;

    // 0x1406210e5: xor r9, rax
    r9 = t74;

    // 0x1406210e8: imul r9, rax
    r9 = t75;

    // 0x1406210ec: mov rcx, r9
    rcx = v3842;

    // 0x1406210ef: shr rcx, 0x3c
    rcx = t76;

    // 0x1406210f3: mov r14, r9
    r14 = v3842;

    // 0x1406210f6: shr r14, 0x20
    r14 = t77;

    // 0x1406210fa: shr r14, cl
    r14 = t78;

    // 0x1406210fd: xor r14, r9
    r14 = t79;

    // 0x140621100: imul r14, rax
    r14 = t80;

    // 0x140621104: xor r14, r13
    r14 = t81;

    // 0x140621117: xor rax, r14
    rax = t82;

    // 0x14062111a: sete cl
    rcx = t83;

    // 0x140621120: or rax, rsi
    rax = t84;

    // 0x140621123: setne bl
    rbx = t85;

    // 0x140621133: mov rsi, r11
    rsi = v3820;

    // 0x140621136: xor rsi, rax
    rsi = t86;

    // 0x140621139: imul rsi, rax
    rsi = t87;

    // 0x14062113d: mov rcx, rsi
    rcx = v3949;

    // 0x140621140: shr rcx, 0x3c
    rcx = t88;

    // 0x140621144: mov r9, rsi
    r9 = v3949;

    // 0x140621147: shr r9, 0x20
    r9 = t89;

    // 0x14062114b: shr r9, cl
    r9 = t90;

    // 0x14062114e: xor r9, rsi
    r9 = t91;

    // 0x140621151: imul r9, rax
    r9 = t92;

    // 0x140621155: xor r9, r13
    r9 = t93;

    // 0x140621167: sete cl
    rcx = t94;

    // 0x140621173: setne al
    rax = t95;

    // 0x14062117d: or al, bl
    rax = t96;

    // 0x14062117f: movzx r14d, al
    r14 = t97;

    // 0x140621183: or r14, r15
    r14 = t98;

    // 0x140621186: imul rdx, r14
    rdx = t99;

    // 0x14062118a: add rdx, rdi
    rdx = t100;

    // 0x14062118d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2896;

    // 0x1406211a0: mov r13, r11
    r13 = v4079;

    // 0x1406211c1: or r13, rax
    r13 = v4103;

    // 0x1406211cb: mov r15, rdx
    r15 = v4140;

    // 0x1406211d4: mov rax, r14
    rax = v4052;

    // 0x1406211d7: imul rax, r15
    rax = t101;

    // 0x1406211db: add rax, r13
    rax = t102;

    // 0x1406211e6: sub rdx, r8
    rdx = t103;

    // 0x1406211e9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3064;

    // 0x1406211ed: mov rax, rsi
    rax = v4188;

    // 0x1406211f6: mov rcx, rdi
    rcx = v4178;

    // 0x1406211f9: sub rcx, rsi
    rcx = v4207;

    // 0x1406211fc: mov r8, rdi
    r8 = v4178;

    // 0x14062121c: or r8, rcx
    r8 = v4250;

    // 0x140621229: mov rdi, r8
    rdi = v4280;

    // 0x14062122c: xor rdi, r10
    rdi = v4287;

    // 0x140621233: mov rcx, rdi
    rcx = v4298;

    // 0x14062123a: mov rax, rdi
    rax = v4298;

    // 0x14062124e: mov rbx, r8
    rbx = v4280;

    // 0x140621251: xor rbx, rsi
    rbx = v4327;

    // 0x140621258: mov rcx, rbx
    rcx = v4338;

    // 0x14062125f: mov r9, rbx
    r9 = v4338;

    // 0x14062127a: mov r10, r9
    r10 = v4385;

    // 0x140621299: mov r9, rdi
    r9 = v4431;

    // 0x1406212b1: mov rsi, r8
    rsi = v4280;

    // 0x1406212b4: xor rsi, rax
    rsi = v4446;

    // 0x1406212bb: mov rcx, rsi
    rcx = v4468;

    // 0x1406212c2: mov rdi, rsi
    rdi = v4468;

    // 0x1406212ff: mov rdi, r8
    rdi = v4280;

    // 0x140621302: xor rdi, rsi
    rdi = v4561;

    // 0x140621309: mov rcx, rdi
    rcx = v4572;

    // 0x140621310: mov r8, rdi
    r8 = v4572;

    // 0x140621341: or rcx, rax
    rcx = v4559;

    // 0x14062134b: or r14, r9
    r14 = v4052;

    // 0x14062134e: or r14, rcx
    r14 = v4667;

    // 0x140621351: imul rdx, r14
    rdx = t104;

    // 0x140621355: add rdx, qword ptr [rbp - 0x90]
    rdx = t105;

    // 0x14062135c: mov r10, qword ptr [rbp - 0x20]
    r10 = v2896;

    // 0x14062136f: imul r15, r14
    r15 = t106;

    // 0x140621373: add r15, r13
    r15 = t107;

    // 0x14062137a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3064;

    // 0x1406213a0: or rcx, rax
    rcx = v4734;

    // 0x1406213aa: mov rax, r13
    rax = v4773;

    // 0x1406213b3: imul rax, r14
    rax = t108;

    // 0x1406213b7: add rax, rcx
    rax = t109;

    // 0x1406213cd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3150;

    // 0x1406213dc: or r12, rcx
    r12 = v4807;

    // 0x1406213df: mov rcx, qword ptr [rax + r9]
    rcx = v4834;

    // 0x1406213ed: mov rdx, rcx
    rdx = v4861;

    // 0x1406213f0: mov r10, rcx
    r10 = v4861;

    // 0x1406213f3: xor rdx, rax
    rdx = t110;

    // 0x1406213f6: imul rdx, rax
    rdx = t111;

    // 0x1406213fa: mov rcx, rdx
    rcx = v4876;

    // 0x1406213fd: shr rcx, 0x3c
    rcx = t112;

    // 0x140621401: mov r8, rdx
    r8 = v4876;

    // 0x140621404: shr r8, 0x20
    r8 = t113;

    // 0x140621408: shr r8, cl
    r8 = t114;

    // 0x140621415: mov rdi, r10
    rdi = v4867;

    // 0x140621418: mov r15, r10
    r15 = v4867;

    // 0x14062141b: xor rdi, rsi
    rdi = t115;

    // 0x14062141e: imul rdi, rsi
    rdi = t116;

    // 0x140621422: mov rcx, rdi
    rcx = v4918;

    // 0x140621425: shr rcx, 0x3c
    rcx = t117;

    // 0x140621429: mov r11, rdi
    r11 = v4918;

    // 0x14062142c: shr r11, 0x20
    r11 = t118;

    // 0x140621430: shr r11, cl
    r11 = t119;

    // 0x140621433: xor r8, rdx
    r8 = t120;

    // 0x140621436: imul r8, rax
    r8 = t121;

    // 0x14062143a: xor r11, rdi
    r11 = t122;

    // 0x14062143d: imul r11, rsi
    r11 = t123;

    // 0x140621441: mov r10, r13
    r10 = v4773;

    // 0x14062144a: xor r8, r11
    r8 = t124;

    // 0x140621459: xor r9, r8
    r9 = t125;

    // 0x14062145c: sete al
    rax = t126;

    // 0x14062145f: mov r8d, eax
    r8 = t127;

    // 0x140621472: mov rsi, r15
    rsi = v4909;

    // 0x140621475: mov r13, r15
    r13 = v4909;

    // 0x14062147c: xor rsi, rax
    rsi = t128;

    // 0x14062147f: imul rsi, rax
    rsi = t129;

    // 0x140621483: mov rcx, rsi
    rcx = v5046;

    // 0x140621486: shr rcx, 0x3c
    rcx = t130;

    // 0x14062148a: mov rdi, rsi
    rdi = v5046;

    // 0x14062148d: shr rdi, 0x20
    rdi = t131;

    // 0x140621491: shr rdi, cl
    rdi = t132;

    // 0x140621494: xor rdi, rsi
    rdi = t133;

    // 0x140621497: imul rdi, rax
    rdi = t134;

    // 0x14062149b: mov r15, r11
    r15 = v4965;

    // 0x1406214a5: xor rdi, r11
    rdi = t135;

    // 0x1406214b4: xor r11, rdi
    r11 = t136;

    // 0x1406214b7: sete dl
    rdx = t137;

    // 0x1406214ca: mov rsi, r13
    rsi = v5026;

    // 0x1406214cd: xor rsi, rax
    rsi = t138;

    // 0x1406214d0: imul rsi, rax
    rsi = t139;

    // 0x1406214d4: mov rcx, rsi
    rcx = v5142;

    // 0x1406214d7: shr rcx, 0x3c
    rcx = t140;

    // 0x1406214db: mov rdi, rsi
    rdi = v5142;

    // 0x1406214de: shr rdi, 0x20
    rdi = t141;

    // 0x1406214e2: shr rdi, cl
    rdi = t142;

    // 0x1406214e5: xor rdi, rsi
    rdi = t143;

    // 0x1406214e8: imul rdi, rax
    rdi = t144;

    // 0x1406214ec: mov eax, edx
    rax = t145;

    // 0x1406214ee: and al, r8b
    rax = t146;

    // 0x1406214f1: xor rdi, r15
    rdi = t147;

    // 0x1406214fe: xor r15, rdi
    r15 = t148;

    // 0x140621506: sete cl
    rcx = t149;

    // 0x14062150f: movzx eax, al
    rax = t150;

    // 0x140621518: and eax, ecx
    rax = t151;

    // 0x14062151a: or rax, r14
    rax = t152;

    // 0x14062151d: imul rax, r10
    rax = t153;

    // 0x140621521: add rax, r12
    rax = t154;

    // 0x140621524: mov rdx, rax
    rdx = v5249;

    // 0x140621531: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2857;

    // 0x14062153b: mov r8, qword ptr [rbp - 0x88]
    r8 = v2940;

    // 0x140621542: mov rcx, r8
    rcx = v5270;

    // 0x14062155f: or r15, r9
    r15 = t155;

    // 0x140621562: mov r9, qword ptr [rbp - 0x20]
    r9 = v2896;

    // 0x14062157d: or r15, r11
    r15 = t156;

    // 0x140621580: setne al
    rax = t157;

    // 0x140621583: mov edx, dword ptr [rbp - 0x38]
    rdx = t158;

    // 0x140621586: and edx, dword ptr [rbp - 0xc]
    rdx = t159;

    // 0x14062158c: and edx, dword ptr [rbp - 0x60]
    rdx = t160;

    // 0x14062158f: and edx, ebx
    rdx = t161;

    // 0x140621591: and edx, dword ptr [rbp - 0x34]
    rdx = t162;

    // 0x140621594: and edx, dword ptr [rbp - 0x30]
    rdx = t163;

    // 0x140621597: and edx, eax
    rdx = t164;

    // 0x140621599: or edx, dword ptr [rbp - 0x28]
    rdx = t165;

    // 0x14062159c: imul rdx, rsi
    rdx = t166;

    // 0x1406215a3: mov rsi, r10
    rsi = v5274;

    // 0x1406215b6: add rax, rdx
    rax = t167;

    // 0x1406215bd: add rax, rcx
    rax = v5421;

    // 0x1406215c7: mov r13, qword ptr [rbp - 0x100]
    r13 = v2966;

    // 0x1406215ce: mov rcx, r13
    rcx = v5480;

    // 0x1406215df: mov rax, rcx
    rax = v5484;

    // 0x1406215e5: mov rsi, rax
    rsi = v5495;

    // 0x14062160e: add rax, rsi
    rax = v5500;

    // 0x140621639: mov r15, rax
    r15 = v5538;

    // 0x140621640: mov r11, rax
    r11 = v5538;

    // 0x140621684: mov rdi, rax
    rdi = v5538;

    // 0x1406216f8: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2857;

    // 0x140621709: mov r11, qword ptr [rbp - 0x40]
    r11 = v4909;

    // 0x14062170d: sub rdx, r11
    rdx = t168;

    // 0x14062171a: mov rdi, r13
    rdi = v5480;

    // 0x14062171d: xor rdi, rsi
    rdi = v5929;

    // 0x140621724: mov rcx, rdi
    rcx = v5940;

    // 0x14062172b: mov r8, rdi
    r8 = v5940;

    // 0x14062173f: add rbx, rdx
    rbx = t169;

    // 0x140621749: mov r14, r8
    r14 = v5986;

    // 0x140621756: mov r10, r13
    r10 = v5480;

    // 0x140621759: xor r10, rsi
    r10 = v5992;

    // 0x140621760: mov rcx, r10
    rcx = v6003;

    // 0x140621767: mov rdx, r10
    rdx = v6003;

    // 0x14062177b: mov r8, r13
    r8 = v5480;

    // 0x14062177e: xor r8, rdi
    r8 = v6032;

    // 0x140621785: mov rcx, r8
    rcx = v6043;

    // 0x14062178c: mov r9, r8
    r9 = v6043;

    // 0x1406217be: mov rdi, r13
    rdi = v5480;

    // 0x1406217c1: xor rdi, rsi
    rdi = v6110;

    // 0x1406217c8: mov rcx, rdi
    rcx = v6121;

    // 0x1406217cf: mov r8, rdi
    r8 = v6121;

    // 0x1406217f0: mov rax, qword ptr [rbp - 0x28]
    rax = v3525;

    // 0x1406217f4: imul rbx, rax
    rbx = t170;

    // 0x1406217f8: mov rsi, r11
    rsi = v5919;

    // 0x140621802: sub rsi, r15
    rsi = t171;

    // 0x14062180c: add rbx, rsi
    rbx = t172;

    // 0x14062180f: mov rax, qword ptr [rbp - 0x20]
    rax = v2896;

    // 0x140621817: add rbx, r15
    rbx = v5893;

    // 0x140621844: xor r13, rdi
    r13 = v6281;

    // 0x14062184b: mov rcx, r13
    rcx = v6290;

    // 0x140621852: mov r9, r13
    r9 = v6290;

    // 0x140621884: mov r8, qword ptr [rbp - 0x50]
    r8 = v3675;

    // 0x140621888: xor r8, rdx
    r8 = t173;

    // 0x14062188b: imul r8, rdx
    r8 = t174;

    // 0x14062188f: mov rcx, r8
    rcx = v6367;

    // 0x140621892: shr rcx, 0x3c
    rcx = t175;

    // 0x140621896: mov rdi, r8
    rdi = v6367;

    // 0x140621899: shr rdi, 0x20
    rdi = t176;

    // 0x14062189d: shr rdi, cl
    rdi = t177;

    // 0x1406218aa: xor rdi, r8
    rdi = t178;

    // 0x1406218ad: imul rdi, rdx
    rdi = t179;

    // 0x1406218b1: xor rdi, qword ptr [rbp - 0x58]
    rdi = t180;

    // 0x1406218b5: mov rdx, rdi
    rdx = v6425;

    // 0x1406218bf: mov rdi, r11
    rdi = v6257;

    // 0x1406218cd: mov r11, r12
    r11 = v5902;

    // 0x1406218d3: mov r8, rax
    r8 = v6223;

    // 0x1406218e3: sub rsi, rdi
    rsi = v6475;

    // 0x1406218f4: sub rdx, rdi
    rdx = v6432;

    // 0x1406218f7: mov rcx, rdx
    rcx = v6502;

    // 0x1406218fa: sub rcx, rsi
    rcx = v6510;

    // 0x140621907: add r14, rcx
    r14 = t181;

    // 0x140621914: mov r10, qword ptr [rbp - 0x48]
    r10 = v4280;

    // 0x140621918: xor r10, rdi
    r10 = v6530;

    // 0x14062191f: mov rcx, r10
    rcx = v6541;

    // 0x140621926: mov r9, r10
    r9 = v6541;

    // 0x14062193b: mov r12d, dword ptr [rbp - 0x2c]
    r12 = t159;

    // 0x140621951: add r14, rsi
    r14 = v6498;

    // 0x140621970: mov rsi, r9
    rsi = v6664;

    // 0x140621977: sub rdx, r14
    rdx = v6502;

    // 0x140621984: mov r14, qword ptr [rbp - 0x78]
    r14 = v2818;

    // 0x140621988: mov r9, r14
    r9 = v6691;

    // 0x140621992: mov rcx, r9
    rcx = v6702;

    // 0x140621999: mov rdi, r9
    rdi = v6702;

    // 0x1406219ad: add rax, rdx
    rax = t182;

    // 0x1406219c1: mov r8, r14
    r8 = v6691;

    // 0x1406219cb: mov rcx, r8
    rcx = v6763;

    // 0x1406219d2: mov r13, r8
    r13 = v6763;

    // 0x140621a05: add rax, rsi
    rax = t183;

    // 0x140621a2a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5311;

    // 0x140621a2e: mov rcx, qword ptr [rcx + rax]
    rcx = v4834;

    // 0x140621a4b: mov rdi, r14
    rdi = v6691;

    // 0x140621a55: mov rcx, rdi
    rcx = v6923;

    // 0x140621a5c: mov r8, rdi
    r8 = v6923;

    // 0x140621a70: mov rax, qword ptr [rbp - 0xb8]
    rax = v5461;

    // 0x140621aa7: mov rdx, r14
    rdx = v6691;

    // 0x140621ab1: mov rcx, rdx
    rcx = v7012;

    // 0x140621ab8: mov rdi, rdx
    rdi = v7012;

    // 0x140621abf: shr rdi, cl
    rdi = v7027;

    // 0x140621ae6: mov edi, dword ptr [rbp - 0xe8]
    rdi = t184;

    // 0x140621aec: mov eax, edi
    rax = t184;

    // 0x140621aee: and eax, dword ptr [rbp - 0x98]
    rax = t185;

    // 0x140621af7: mov r12, qword ptr [rbp - 0x60]
    r12 = v4013;

    // 0x140621afb: mov ebx, r12d
    rbx = t186;

    // 0x140621afe: and ebx, r11d
    rbx = t187;

    // 0x140621b01: and ebx, r15d
    rbx = t188;

    // 0x140621b04: and ebx, r9d
    rbx = t189;

    // 0x140621b14: mov r9, qword ptr [rbp - 0x20]
    r9 = v2896;

    // 0x140621b1b: mov r10, rax
    r10 = v7158;

    // 0x140621b1e: mov r8, qword ptr [rbp - 0x18]
    r8 = v3064;

    // 0x140621b2f: mov rdx, r14
    rdx = v6691;

    // 0x140621b32: mov rsi, r14
    rsi = v6691;

    // 0x140621b3c: mov rcx, rdx
    rcx = v7190;

    // 0x140621b43: mov rax, rdx
    rax = v7190;

    // 0x140621b4d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3525;

    // 0x140621b58: mov r11, r9
    r11 = v7156;

    // 0x140621b5b: mov r9, rbx
    r9 = v7131;

    // 0x140621b5e: or r9, r10
    r9 = v7165;

    // 0x140621b68: mov r14, r10
    r14 = v7165;

    // 0x140621b6f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6485;

    // 0x140621b76: or r10, rcx
    r10 = v7221;

    // 0x140621b79: or r10, qword ptr [rbp - 0x50]
    r10 = v6599;

    // 0x140621b7d: or r10, qword ptr [rbp - 0x58]
    r10 = v6831;

    // 0x140621b81: or r10, r9
    r10 = v7243;

    // 0x140621b88: mov rcx, r8
    rcx = v7169;

    // 0x140621b8f: add rcx, rsi
    rcx = v7181;

    // 0x140621b96: mov ecx, dword ptr [rbp - 0xc]
    rcx = t190;

    // 0x140621bc1: mov r11, qword ptr [rbp - 0x108]
    r11 = v2792;

    // 0x140621bd2: mov r9, rax
    r9 = v7392;

    // 0x140621bd5: mov r8, qword ptr [rbp - 0x130]
    r8 = v6621;

    // 0x140621bdc: mov r15, qword ptr [rbp - 0x118]
    r15 = v6447;

    // 0x140621be7: sub r9, rdi
    r9 = v7430;

    // 0x140621bea: mov r12, qword ptr [rbp - 0x120]
    r12 = v6857;

    // 0x140621bf1: sub r9, r12
    r9 = v7438;

    // 0x140621bfe: mov rax, qword ptr [rbp - 0x40]
    rax = v4909;

    // 0x140621c02: xor rax, r10
    rax = t191;

    // 0x140621c05: imul rax, r10
    rax = t192;

    // 0x140621c09: mov rcx, rax
    rcx = v7467;

    // 0x140621c0c: shr rcx, 0x3c
    rcx = t193;

    // 0x140621c10: mov rsi, rax
    rsi = v7467;

    // 0x140621c13: shr rsi, 0x20
    rsi = t194;

    // 0x140621c17: shr rsi, cl
    rsi = t195;

    // 0x140621c27: xor rsi, rax
    rsi = t196;

    // 0x140621c2a: imul rsi, r10
    rsi = t197;

    // 0x140621c2e: mov rax, qword ptr [rbp - 0x48]
    rax = v6664;

    // 0x140621c32: add rax, qword ptr [rbp - 0x88]
    rax = t198;

    // 0x140621c46: xor rsi, qword ptr [rbp - 0xc0]
    rsi = t199;

    // 0x140621c58: mov rcx, rsi
    rcx = v7544;

    // 0x140621c5b: sub rcx, rdi
    rcx = v7566;

    // 0x140621c5e: add rcx, rax
    rcx = t200;

    // 0x140621c61: sub rcx, r12
    rcx = v7576;

    // 0x140621c64: sub rcx, rdx
    rcx = v7584;

    // 0x140621c71: add r9, rcx
    r9 = t201;

    // 0x140621c7e: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3280;

    // 0x140621c85: xor rsi, r10
    rsi = t202;

    // 0x140621c88: imul rsi, r10
    rsi = t203;

    // 0x140621c8c: mov rax, rsi
    rax = v7621;

    // 0x140621c8f: shr rax, 0x3c
    rax = t204;

    // 0x140621c93: mov r14, rsi
    r14 = v7621;

    // 0x140621c96: shr r14, 0x20
    r14 = t205;

    // 0x140621c9a: mov ecx, eax
    rcx = t206;

    // 0x140621c9c: shr r14, cl
    r14 = t207;

    // 0x140621c9f: xor r14, rsi
    r14 = t208;

    // 0x140621ca2: imul r14, r10
    r14 = t209;

    // 0x140621ca6: xor r14, qword ptr [rbp - 0x178]
    r14 = t210;

    // 0x140621cad: sub r14, rdi
    r14 = v7664;

    // 0x140621cb4: mov r10, rbx
    r10 = v7131;

    // 0x140621cb7: sub r14, r12
    r14 = v7671;

    // 0x140621cba: sub r14, rdx
    r14 = v7685;

    // 0x140621cbd: sub r14, r9
    r14 = v7693;

    // 0x140621cca: add rax, r14
    rax = t211;

    // 0x140621ccd: mov rsi, r15
    rsi = v7434;

    // 0x140621cd0: add rsi, r11
    rsi = v7401;

    // 0x140621cd3: add rsi, r8
    rsi = v7721;

    // 0x140621cd6: add rsi, r12
    rsi = v7729;

    // 0x140621cd9: add rsi, rdx
    rsi = v7737;

    // 0x140621cdc: add rsi, r9
    rsi = v7745;

    // 0x140621cec: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7221;

    // 0x140621cf4: add rcx, rax
    rcx = v7763;

    // 0x140621cfb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2805;

    // 0x140621d02: mov r15, qword ptr [rbp - 0x190]
    r15 = v2831;

    // 0x140621d09: sub r9, r15
    r9 = t212;

    // 0x140621d0c: mov rbx, qword ptr [rbp - 0x138]
    rbx = v6396;

    // 0x140621d13: mov rcx, rbx
    rcx = v7808;

    // 0x140621d1a: add r15, rcx
    r15 = v7798;

    // 0x140621d2e: sub rdx, r15
    rdx = t213;

    // 0x140621d3b: add rax, rdx
    rax = t214;

    // 0x140621d3e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6599;

    // 0x140621d42: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6485;

    // 0x140621d49: or rdx, r12
    rdx = v7853;

    // 0x140621d64: add rsi, r11
    rsi = v7868;

    // 0x140621d76: add rcx, rdx
    rcx = v7893;

    // 0x140621d79: sub r9, rcx
    r9 = v7800;

    // 0x140621d7c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3150;

    // 0x140621d83: sub rcx, r15
    rcx = t215;

    // 0x140621d86: sub rcx, rdx
    rcx = v7915;

    // 0x140621d89: mov r8, qword ptr [rbp - 0x58]
    r8 = v6831;

    // 0x140621d95: sub rax, rsi
    rax = v7843;

    // 0x140621d98: add rsi, r15
    rsi = v7816;

    // 0x140621d9b: mov r13, qword ptr [rbp - 0x198]
    r13 = v2992;

    // 0x140621da2: sub r13, r15
    r13 = t216;

    // 0x140621da5: sub r13, rdx
    r13 = v7957;

    // 0x140621da8: mov rdx, r9
    rdx = v7905;

    // 0x140621dab: sub rdx, rcx
    rdx = v7973;

    // 0x140621dae: sub r13, rcx
    r13 = v7965;

    // 0x140621db1: mov r9, qword ptr [rbp - 0x70]
    r9 = v7165;

    // 0x140621db9: add rsi, rax
    rsi = v7947;

    // 0x140621dbc: sub rdx, rax
    rdx = v7975;

    // 0x140621dbf: sub r13, rax
    r13 = v7983;

    // 0x140621dc2: mov r14, r10
    r14 = v7683;

    // 0x140621dc9: add rsi, rdx
    rsi = v7997;

    // 0x140621dcc: sub r13, rdx
    r13 = v8013;

    // 0x140621dd3: add r13, rsi
    r13 = v8027;

    // 0x140621dd6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x140621ddd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7777;

    // 0x140621de8: mov rax, qword ptr [rbp - 0x18]
    rax = v7321;

    // 0x140621dfa: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v2844;

    // 0x140621e01: imul rax, rcx
    rax = t217;

    // 0x140621e0a: add rax, rcx
    rax = v8096;

    // 0x140621e22: mov r13, rbx
    r13 = v7808;

    // 0x140621e25: mov rax, r12
    rax = v7853;

    // 0x140621e28: or r13, r12
    r13 = v7853;

    // 0x140621e2b: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2966;

    // 0x140621e32: mov r15, qword ptr [rbp - 0x148]
    r15 = v5893;

    // 0x140621e40: add r15, r13
    r15 = v8144;

    // 0x140621e43: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4079;

    // 0x140621e4d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6599;

    // 0x140621e55: mov r12, qword ptr [rbp - 0x150]
    r12 = v6196;

    // 0x140621e5c: sub r12, r13
    r12 = v8182;

    // 0x140621e5f: sub r12, rbx
    r12 = v8184;

    // 0x140621e62: mov rcx, r12
    rcx = v8192;

    // 0x140621e69: sub rdi, rbx
    rdi = v8168;

    // 0x140621e6c: sub rdi, rcx
    rdi = v8206;

    // 0x140621e6f: add r15, rbx
    r15 = v8158;

    // 0x140621e72: mov r8, r9
    r8 = v7991;

    // 0x140621e7d: add r15, rdx
    r15 = v8222;

    // 0x140621e80: sub r12, rdx
    r12 = v8192;

    // 0x140621e83: add rbx, r13
    rbx = v8154;

    // 0x140621e86: mov rdx, rsi
    rdx = v8146;

    // 0x140621e89: sub rdx, rbx
    rdx = v8262;

    // 0x140621e8c: sub rdx, rcx
    rdx = v8264;

    // 0x140621e8f: sub rdx, rdi
    rdx = v8272;

    // 0x140621e96: add r15, r12
    r15 = v8238;

    // 0x140621e99: sub rdx, r12
    rdx = v8280;

    // 0x140621e9c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7221;

    // 0x140621ea4: add rdx, r15
    rdx = v8292;

    // 0x140621ea7: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2673;

    // 0x140621ebf: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v2979;

    // 0x140621ec6: imul rdx, rcx
    rdx = t218;

    // 0x140621ecf: add rdx, rcx
    rdx = v8337;

    // 0x140621ed9: mov cl, byte ptr [rbp - 5]
    rcx = t219;

    // 0x140621edc: or cl, byte ptr [rbp - 4]
    rcx = t220;

    // 0x140621edf: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4028;

    // 0x140621ee6: or rdx, r8
    rdx = v8375;

    // 0x140621ee9: movzx ecx, cl
    rcx = t221;

    // 0x140621eec: or rdx, rcx
    rdx = t222;

    // 0x140621eef: or rdx, qword ptr [rbp - 0x170]
    rdx = v8388;

    // 0x140621ef6: or rdx, qword ptr [rbp - 0x168]
    rdx = v8395;

    // 0x140621efd: or rdx, r14
    rdx = v8402;

    // 0x140621f00: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3005;

    // 0x140621f07: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6893;

    // 0x140621f0e: sub rcx, rsi
    rcx = t223;

    // 0x140621f11: imul rdx, rcx
    rdx = t224;

    // 0x140621f15: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3150;

    // 0x140621f1c: sub rcx, rsi
    rcx = t225;

    // 0x140621f1f: add rsi, rdx
    rsi = t226;

    // 0x140621f22: sub rcx, rdx
    rcx = t227;

    // 0x140621f29: add rcx, rsi
    rcx = v8442;

    // 0x140621f33: mov r9, qword ptr [rbp - 0x108]
    r9 = v2792;

    // 0x140621f3a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2953;

    // 0x140621f5f: add rsi, qword ptr [rbp - 0x88]
    rsi = t228;

    // 0x140621f74: mov r8, qword ptr [rbp - 0x20]
    r8 = v2896;

    // 0x140621f78: mov cl, byte ptr [rbp - 1]
    rcx = t229;

    // 0x140621f7e: mov rax, qword ptr [rbp - 0x60]
    rax = v4013;

    // 0x140621f82: mov edx, eax
    rdx = t230;

    // 0x140621f84: and dl, byte ptr [rbp - 0x38]
    rdx = t231;

    // 0x140621f8e: lea ecx, [rdi + rsi]
    rcx = t232;

    // 0x140621f96: mov cl, byte ptr [rbp - 2]
    rcx = t233;

    // 0x140621f99: and cl, byte ptr [rbp - 0xb8]
    rcx = t233;

    // 0x140621fa9: mov rax, qword ptr [rbp - 0x78]
    rax = v7411;

    // 0x140621fbb: mov r13d, dword ptr [rbp - 0x98]
    r13 = t234;

    // 0x140621fc2: mov eax, r13d
    rax = t234;

    // 0x140621fc5: and al, r12b
    rax = t235;

    // 0x140621fc8: mov ecx, dword ptr [rbp - 0xec]
    rcx = t150;

    // 0x140621fce: and cl, al
    rcx = t236;

    // 0x140621fd4: and dl, r12b
    rdx = t237;

    // 0x140621fd7: and dl, cl
    rdx = t238;

    // 0x140621fd9: mov rax, qword ptr [rbp - 0x48]
    rax = v7529;

    // 0x140621fdd: add rax, r9
    rax = t239;

    // 0x140621fea: add rcx, rax
    rcx = t240;

    // 0x140621fed: add rcx, qword ptr [rbp - 0xc0]
    rcx = t241;

    // 0x140621ff4: and dl, byte ptr [rbp - 0x2c]
    rdx = t238;

    // 0x140621ff7: lea eax, [rcx + rdi]
    rax = t242;

    // 0x140621ffa: sub al, r14b
    rax = t243;

    // 0x140621ffd: sub al, r8b
    rax = t243;

    // 0x140622003: mul dl
    rax = t244;

    // 0x140622019: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2857;

    // 0x14062202e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4013;

    // 0x140622032: and edx, dword ptr [rbp - 0x38]
    rdx = t245;

    // 0x140622035: add r15, r8
    r15 = v8738;

    // 0x140622038: shr rsi, 8
    rsi = t246;

    // 0x14062203c: sub rsi, r15
    rsi = t247;

    // 0x14062203f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v7354;

    // 0x14062204c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7411;

    // 0x140622057: sub rsi, rdi
    rsi = v8829;

    // 0x14062205f: mov r9, rsi
    r9 = v8845;

    // 0x140622062: and r13d, dword ptr [rbp - 0x90]
    r13 = t248;

    // 0x14062206d: and edx, r12d
    rdx = t249;

    // 0x140622070: and edx, dword ptr [rbp - 0x64]
    rdx = t250;

    // 0x140622073: and edx, dword ptr [rbp - 0x34]
    rdx = t251;

    // 0x140622079: mov rsi, rdx
    rsi = v8890;

    // 0x14062207c: shr rcx, 8
    rcx = t252;

    // 0x140622080: sub rcx, r15
    rcx = t253;

    // 0x140622083: lea rdx, [r15 + rdi]
    rdx = v8784;

    // 0x140622087: sub rcx, rdi
    rcx = v8906;

    // 0x14062208a: add rdx, r9
    rdx = v8914;

    // 0x14062208d: sub rcx, r9
    rcx = v8916;

    // 0x14062209f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1406220ae: add rcx, rdx
    rcx = v8924;

    // 0x1406220b1: mov rax, rcx
    rax = v8982;

    // 0x1406220e1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7878;

    // 0x1406220e8: sub r11, rsi
    r11 = v7864;

    // 0x1406220f5: add rax, r11
    rax = v9043;

    // 0x1406220fd: sub r11, rax
    r11 = v9035;

    // 0x14062210a: add rcx, r11
    rcx = v9065;

    // 0x140622115: sub r11, rcx
    r11 = v9057;

    // 0x140622122: add rdx, r11
    rdx = v9087;

    // 0x14062212a: add r10, qword ptr [rbp - 0xd0]
    r10 = v2953;

    // 0x140622131: add r10, rsi
    r10 = v9101;

    // 0x140622134: add r10, rax
    r10 = v9109;

    // 0x140622137: add r10, rcx
    r10 = v9117;

    // 0x140622148: add rax, rdx
    rax = v9141;

    // 0x140622155: pop rbp
    rbp = v2057;

    // 0x14047b67c: mov rsp, r12
    rsp = v8976;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8047;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8081;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8106;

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
    rax = v8314;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8347;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8462;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047b68c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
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
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x1403c5e85: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140232d2b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140232d3c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140620d71: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140620d80: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x7d;
    *(uint8_t*)0x7fff001fed2e = 0x80;
    *(uint8_t*)0x7fff001fed2d = 0x12;
    *(uint8_t*)0x7fff001fed2c = 0x2a;
    *(uint8_t*)0x7fff001fed2b = 0xa1;
    *(uint8_t*)0x7fff001fed2a = 0x7a;
    *(uint8_t*)0x7fff001fed29 = 0x7f;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x140620d8c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t338;
    *(uint8_t*)0x7fff001fed6e = t339;
    *(uint8_t*)0x7fff001fed6d = t340;
    *(uint8_t*)0x7fff001fed6c = t341;
    *(uint8_t*)0x7fff001fed6b = t342;
    *(uint8_t*)0x7fff001fed6a = t343;
    *(uint8_t*)0x7fff001fed69 = t344;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x140620d98: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x140620da1: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t345;
    *(uint8_t*)0x7fff001feca6 = t346;
    *(uint8_t*)0x7fff001feca5 = t347;
    *(uint8_t*)0x7fff001feca4 = t348;
    *(uint8_t*)0x7fff001feca3 = t349;
    *(uint8_t*)0x7fff001feca2 = t350;
    *(uint8_t*)0x7fff001feca1 = t351;
    *(uint64_t*)0x7fff001feca0 = v2831;

    // 0x140620db0: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t352;
    *(uint8_t*)0x7fff001fec96 = t353;
    *(uint8_t*)0x7fff001fec95 = t354;
    *(uint8_t*)0x7fff001fec94 = t355;
    *(uint8_t*)0x7fff001fec93 = t356;
    *(uint8_t*)0x7fff001fec92 = t357;
    *(uint8_t*)0x7fff001fec91 = t358;
    *(uint64_t*)0x7fff001fec90 = v2844;

    // 0x140620dbf: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xcd;
    *(uint8_t*)0x7fff001fed96 = 0x39;
    *(uint8_t*)0x7fff001fed95 = 0x5;
    *(uint8_t*)0x7fff001fed94 = 0x59;
    *(uint8_t*)0x7fff001fed93 = 0xcc;
    *(uint8_t*)0x7fff001fed92 = 0x24;
    *(uint8_t*)0x7fff001fed91 = 0x66;
    *(uint64_t*)0x7fff001fed90 = v2857;

    // 0x140620dd0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc60087da2774415;

    // 0x140620dd3: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140620de1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc60087da2774416;

    // 0x140620e03: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t359;
    *(uint8_t*)0x7fff001feda6 = t360;
    *(uint8_t*)0x7fff001feda5 = t361;
    *(uint8_t*)0x7fff001feda4 = t362;
    *(uint8_t*)0x7fff001feda3 = t363;
    *(uint8_t*)0x7fff001feda2 = t364;
    *(uint8_t*)0x7fff001feda1 = t365;
    *(uint64_t*)0x7fff001feda0 = v2904;

    // 0x140620e0d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2896;

    // 0x140620e1d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2940;

    // 0x140620e2c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2953;

    // 0x140620e3b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2966;

    // 0x140620e4a: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t366;
    *(uint8_t*)0x7fff001fec8e = t367;
    *(uint8_t*)0x7fff001fec8d = t368;
    *(uint8_t*)0x7fff001fec8c = t369;
    *(uint8_t*)0x7fff001fec8b = t370;
    *(uint8_t*)0x7fff001fec8a = t371;
    *(uint8_t*)0x7fff001fec89 = t372;
    *(uint64_t*)0x7fff001fec88 = v2979;

    // 0x140620e59: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t373;
    *(uint8_t*)0x7fff001fec9e = t374;
    *(uint8_t*)0x7fff001fec9d = t375;
    *(uint8_t*)0x7fff001fec9c = t376;
    *(uint8_t*)0x7fff001fec9b = t377;
    *(uint8_t*)0x7fff001fec9a = t378;
    *(uint8_t*)0x7fff001fec99 = t379;
    *(uint64_t*)0x7fff001fec98 = v2992;

    // 0x140620e68: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t380;
    *(uint8_t*)0x7fff001fec86 = t381;
    *(uint8_t*)0x7fff001fec85 = t382;
    *(uint8_t*)0x7fff001fec84 = t383;
    *(uint8_t*)0x7fff001fec83 = t384;
    *(uint8_t*)0x7fff001fec82 = t385;
    *(uint8_t*)0x7fff001fec81 = t386;
    *(uint64_t*)0x7fff001fec80 = v3005;

    // 0x140620e83: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3024;

    // 0x140620e8a: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140620ea2: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140620ed6: cmp rax, 1
    *(bytes<0>*)<sym> = t387;

    // 0x140620eda: sbb edi, -1
    *(bytes<0>*)<sym> = t388;

    // 0x140620ee0: sub r14d, edi
    *(bytes<0>*)<sym> = t389;

    // 0x140620ee6: cmp rcx, rax
    *(bytes<0>*)<sym> = t390;

    // 0x140620ee9: adc r14d, 0
    *(bytes<0>*)<sym> = t391;

    // 0x140620f6f: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = t392;
    *(uint8_t*)0x7fff001fecae = t393;
    *(uint8_t*)0x7fff001fecad = t394;
    *(uint8_t*)0x7fff001fecac = t395;
    *(uint8_t*)0x7fff001fecab = t396;
    *(uint8_t*)0x7fff001fecaa = t397;
    *(uint8_t*)0x7fff001feca9 = t398;
    *(uint64_t*)0x7fff001feca8 = v3280;

    // 0x140620f95: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t399;
    *(uint8_t*)0x7fff001fecbe = t400;
    *(uint8_t*)0x7fff001fecbd = t401;
    *(uint8_t*)0x7fff001fecbc = t402;
    *(uint8_t*)0x7fff001fecbb = t403;
    *(uint8_t*)0x7fff001fecba = t404;
    *(uint8_t*)0x7fff001fecb9 = t405;
    *(uint64_t*)0x7fff001fecb8 = v3336;

    // 0x140620fed: cmp r14, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x140620ff8: and ecx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x140621001: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t408;
    *(uint8_t*)0x7fff001fee0e = t409;
    *(uint8_t*)0x7fff001fee0d = t410;
    *(uint8_t*)0x7fff001fee0c = t411;
    *(uint8_t*)0x7fff001fee0b = t412;
    *(uint8_t*)0x7fff001fee0a = t413;
    *(uint8_t*)0x7fff001fee09 = t414;
    *(uint64_t*)0x7fff001fee08 = v3525;

    // 0x140621021: sub ebx, edi
    *(bytes<0>*)<sym> = t389;

    // 0x140621023: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3064;

    // 0x140621047: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t419;
    *(uint8_t*)0x7fff001fed5a = t420;
    *(uint8_t*)0x7fff001fed59 = t421;
    *(uint64_t*)0x7fff001fed58 = v3150;

    // 0x140621051: cmp rcx, rax
    *(bytes<0>*)<sym> = v3644;

    // 0x140621054: adc ebx, 0
    *(bytes<0>*)<sym> = t422;

    // 0x1406210ce: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = t423;
    *(uint32_t*)0x7fff001fedf8 = t424;

    // 0x1406210de: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t425;
    *(uint8_t*)0x7fff001fede6 = t426;
    *(uint8_t*)0x7fff001fede5 = t427;
    *(uint8_t*)0x7fff001fede4 = t428;
    *(uint8_t*)0x7fff001fede3 = t429;
    *(uint8_t*)0x7fff001fede2 = t430;
    *(uint8_t*)0x7fff001fede1 = t431;
    *(uint64_t*)0x7fff001fede0 = v3675;

    // 0x140621107: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v3791;

    // 0x14062111d: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint32_t*)0x7fff001fee24 = t440;

    // 0x140621126: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t441;
    *(uint8_t*)0x7fff001fee2c = t441;

    // 0x140621164: cmp r9, rax
    *(bytes<0>*)<sym> = t442;

    // 0x14062116a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4013;

    // 0x140621176: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4028;

    // 0x14062117f: movzx r14d, al
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x1406211ab: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4079;

    // 0x1406211b5: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140621203: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140621211: cmp rcx, rax
    *(bytes<0>*)<sym> = v4250;

    // 0x14062128b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140621292: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x14062129c: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4431;

    // 0x1406212ad: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4280;

    // 0x1406212d6: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4396;

    // 0x1406212e8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406212ef: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x1;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x140621330: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140621336: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x140621344: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4649;

    // 0x14062136b: mov qword ptr [rdx + r9], r11
    *(uint64_t*)0x7fff001fed80 = v4079;

    // 0x14062138f: cmp rax, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = v4734;

    // 0x1406213c5: cmp rcx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406213d4: mov qword ptr [r15 + r9], rdx
    *(uint8_t*)0x7fff001fed87 = t445;
    *(uint8_t*)0x7fff001fed86 = t446;
    *(uint8_t*)0x7fff001fed85 = t447;
    *(uint8_t*)0x7fff001fed84 = t448;
    *(uint8_t*)0x7fff001fed83 = t449;
    *(uint8_t*)0x7fff001fed82 = t450;
    *(uint8_t*)0x7fff001fed81 = t451;
    *(uint64_t*)0x7fff001fed80 = v4834;

    // 0x14062145f: mov r8d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x140621462: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = t452;

    // 0x140621478: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t453;
    *(uint8_t*)0x7fff001fedf6 = t454;
    *(uint8_t*)0x7fff001fedf5 = t455;
    *(uint8_t*)0x7fff001fedf4 = t456;
    *(uint8_t*)0x7fff001fedf3 = t457;
    *(uint8_t*)0x7fff001fedf2 = t458;
    *(uint8_t*)0x7fff001fedf1 = t459;
    *(uint64_t*)0x7fff001fedf0 = v4909;

    // 0x14062149e: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t460;
    *(uint8_t*)0x7fff001fed76 = t461;
    *(uint8_t*)0x7fff001fed75 = t462;
    *(uint8_t*)0x7fff001fed74 = t463;
    *(uint8_t*)0x7fff001fed73 = t464;
    *(uint8_t*)0x7fff001fed72 = t465;
    *(uint8_t*)0x7fff001fed71 = t466;
    *(uint64_t*)0x7fff001fed70 = v4965;

    // 0x1406214ba: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t467;
    *(uint32_t*)0x7fff001fed48 = t468;

    // 0x1406214ec: mov eax, edx
    *(bytes<0>*)<sym> = t468;

    // 0x140621509: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = t469;

    // 0x14062150f: movzx eax, al
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x140621512: mov dword ptr [rbp - 0xec], eax
    *(uint8_t*)0x7fff001fed47 = t472;
    *(uint8_t*)0x7fff001fed46 = t473;
    *(uint8_t*)0x7fff001fed45 = t474;
    *(uint8_t*)0x7fff001fed44 = v5219;
    *(uint32_t*)0x7fff001fed44 = v5220;

    // 0x140621518: and eax, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x14062156a: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5311;

    // 0x140621583: mov edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t424;

    // 0x140621586: and edx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t476;

    // 0x140621589: mov dword ptr [rbp - 0x2c], edx
    *(uint8_t*)0x7fff001fee07 = t477;
    *(uint8_t*)0x7fff001fee06 = t478;
    *(uint8_t*)0x7fff001fee05 = t479;
    *(uint8_t*)0x7fff001fee04 = t480;
    *(uint32_t*)0x7fff001fee04 = v5354;

    // 0x14062158c: and edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t481;

    // 0x14062158f: and edx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140621591: and edx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t483;

    // 0x140621594: and edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t484;

    // 0x140621597: and edx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x140621599: or edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t486;

    // 0x1406215c0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x53;
    *(uint8_t*)0x7fff001fed7e = 0xd5;
    *(uint8_t*)0x7fff001fed7d = 0xeb;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0xae;
    *(uint8_t*)0x7fff001fed7a = 0xac;
    *(uint8_t*)0x7fff001fed79 = 0xc9;
    *(uint64_t*)0x7fff001fed78 = v5461;

    // 0x140621651: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14062165b: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140621691: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14062169f: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406216a9: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406216b9: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406217fb: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x51;
    *(uint8_t*)0x7fff001fecee = 0x5a;
    *(uint8_t*)0x7fff001feced = 0x8;
    *(uint8_t*)0x7fff001fecec = 0xd0;
    *(uint8_t*)0x7fff001feceb = 0x96;
    *(uint8_t*)0x7fff001fecea = 0x27;
    *(uint8_t*)0x7fff001fece9 = 0xa3;
    *(uint64_t*)0x7fff001fece8 = v5893;

    // 0x140621805: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t487;
    *(uint8_t*)0x7fff001fece6 = t488;
    *(uint8_t*)0x7fff001fece5 = t489;
    *(uint8_t*)0x7fff001fece4 = t490;
    *(uint8_t*)0x7fff001fece3 = t491;
    *(uint8_t*)0x7fff001fece2 = t492;
    *(uint8_t*)0x7fff001fece1 = t493;
    *(uint64_t*)0x7fff001fece0 = v6196;

    // 0x14062181d: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x3c;
    *(uint8_t*)0x7fff001fecde = 0x76;
    *(uint8_t*)0x7fff001fecdd = 0xa8;
    *(uint8_t*)0x7fff001fecdc = 0x5f;
    *(uint8_t*)0x7fff001fecdb = 0x5d;
    *(uint8_t*)0x7fff001fecda = 0x1a;
    *(uint8_t*)0x7fff001fecd9 = 0x8e;
    *(uint64_t*)0x7fff001fecd8 = v6237;

    // 0x140621873: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4b64a0f385c4af93;

    // 0x1406218a3: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6396;

    // 0x1406218b8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t494;
    *(uint8_t*)0x7fff001fedae = t495;
    *(uint8_t*)0x7fff001fedad = t496;
    *(uint8_t*)0x7fff001fedac = t497;
    *(uint8_t*)0x7fff001fedab = t498;
    *(uint8_t*)0x7fff001fedaa = t499;
    *(uint8_t*)0x7fff001feda9 = t500;
    *(uint64_t*)0x7fff001feda8 = v6425;

    // 0x1406218c6: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6447;

    // 0x1406218e9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6485;

    // 0x14062194d: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6599;

    // 0x140621954: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6621;

    // 0x140621967: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x56;
    *(uint8_t*)0x7fff001fed4e = 0xde;
    *(uint8_t*)0x7fff001fed4d = 0x39;
    *(uint8_t*)0x7fff001fed4c = 0x2d;
    *(uint32_t*)0x7fff001fed4c = 0x56de392d;

    // 0x140621973: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6664;

    // 0x1406219f1: mov byte ptr [rbp - 0x2c], cl
    *(uint8_t*)0x7fff001fee04 = 0x1;

    // 0x140621a01: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6831;

    // 0x140621a0c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6857;

    // 0x140621a20: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa1e08d63be205801;

    // 0x140621a32: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t501;
    *(uint8_t*)0x7fff001fecf6 = t502;
    *(uint8_t*)0x7fff001fecf5 = t503;
    *(uint8_t*)0x7fff001fecf4 = t504;
    *(uint8_t*)0x7fff001fecf3 = t505;
    *(uint8_t*)0x7fff001fecf2 = t506;
    *(uint8_t*)0x7fff001fecf1 = t507;
    *(uint64_t*)0x7fff001fecf0 = v6893;

    // 0x140621a3d: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140621a77: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v6229;

    // 0x140621a8f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfd9447d5340899a8;

    // 0x140621ad6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1ed27e3b8d39fa76;

    // 0x140621adc: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140621ae6: mov edi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t468;

    // 0x140621aee: and eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t508;

    // 0x140621afb: mov ebx, r12d
    *(bytes<0>*)<sym> = t509;

    // 0x140621afe: and ebx, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x140621b01: and ebx, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x140621b04: and ebx, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x140621b54: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7221;

    // 0x140621b61: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7243;

    // 0x140621b6b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7165;

    // 0x140621b84: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7297;

    // 0x140621b92: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4;
    *(uint64_t*)0x7fff001fee18 = v7321;

    // 0x140621b96: mov ecx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t440;

    // 0x140621b99: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t439;
    *(uint8_t*)0x7fff001fee2f = t439;

    // 0x140621ba1: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7354;

    // 0x140621baa: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140621bce: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xa6;
    *(uint8_t*)0x7fff001fedbe = 0xb1;
    *(uint8_t*)0x7fff001fedbd = 0xa;
    *(uint8_t*)0x7fff001fedbc = 0xe7;
    *(uint8_t*)0x7fff001fedbb = 0xf9;
    *(uint8_t*)0x7fff001fedba = 0xd0;
    *(uint8_t*)0x7fff001fedb9 = 0x33;
    *(uint64_t*)0x7fff001fedb8 = v7411;

    // 0x140621c42: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t513;
    *(uint8_t*)0x7fff001fedee = t514;
    *(uint8_t*)0x7fff001feded = t515;
    *(uint8_t*)0x7fff001fedec = t516;
    *(uint8_t*)0x7fff001fedeb = t517;
    *(uint8_t*)0x7fff001fedea = t518;
    *(uint8_t*)0x7fff001fede9 = t519;
    *(uint64_t*)0x7fff001fede8 = v7529;

    // 0x140621c4d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t520;
    *(uint8_t*)0x7fff001fed76 = t521;
    *(uint8_t*)0x7fff001fed75 = t522;
    *(uint8_t*)0x7fff001fed74 = t523;
    *(uint8_t*)0x7fff001fed73 = t524;
    *(uint8_t*)0x7fff001fed72 = t525;
    *(uint8_t*)0x7fff001fed71 = t526;
    *(uint64_t*)0x7fff001fed70 = v7544;

    // 0x140621c9a: mov ecx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140621cf7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x17;
    *(uint8_t*)0x7fff001fedf6 = 0xaa;
    *(uint8_t*)0x7fff001fedf5 = 0x59;
    *(uint8_t*)0x7fff001fedf4 = 0xe9;
    *(uint8_t*)0x7fff001fedf3 = 0xa4;
    *(uint8_t*)0x7fff001fedf2 = 0xdf;
    *(uint8_t*)0x7fff001fedf1 = 0xf1;
    *(uint64_t*)0x7fff001fedf0 = v7777;

    // 0x140621d6b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7878;

    // 0x140621de1: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x17;
    *(uint8_t*)0x7fff001fee46 = 0xaa;
    *(uint8_t*)0x7fff001fee45 = 0x59;
    *(uint8_t*)0x7fff001fee44 = 0xe9;
    *(uint8_t*)0x7fff001fee43 = 0xa4;
    *(uint8_t*)0x7fff001fee42 = 0xdf;
    *(uint8_t*)0x7fff001fee41 = 0xf1;
    *(uint64_t*)0x7fff001fee40 = v8057;

    // 0x140621de4: mov qword ptr [rdx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v8047;

    // 0x140621dec: mov qword ptr [rdx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8081;

    // 0x140621e0d: mov qword ptr [rdx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t535;
    *(uint8_t*)0x7fff001feece = t536;
    *(uint8_t*)0x7fff001feecd = t537;
    *(uint8_t*)0x7fff001feecc = t538;
    *(uint8_t*)0x7fff001feecb = t539;
    *(uint8_t*)0x7fff001feeca = t540;
    *(uint8_t*)0x7fff001feec9 = t541;
    *(uint64_t*)0x7fff001feec8 = v8106;

    // 0x140621eae: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x51;
    *(uint8_t*)0x7fff001fef36 = 0x5a;
    *(uint8_t*)0x7fff001fef35 = 0x8;
    *(uint8_t*)0x7fff001fef34 = 0xd0;
    *(uint8_t*)0x7fff001fef33 = 0x96;
    *(uint8_t*)0x7fff001fef32 = 0x27;
    *(uint8_t*)0x7fff001fef31 = 0xa3;
    *(uint64_t*)0x7fff001fef30 = v8314;

    // 0x140621ed2: mov qword ptr [r9 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t542;
    *(uint8_t*)0x7fff001fef3e = t543;
    *(uint8_t*)0x7fff001fef3d = t544;
    *(uint8_t*)0x7fff001fef3c = t545;
    *(uint8_t*)0x7fff001fef3b = t546;
    *(uint8_t*)0x7fff001fef3a = t547;
    *(uint8_t*)0x7fff001fef39 = t548;
    *(uint64_t*)0x7fff001fef38 = v8347;

    // 0x140621ee9: movzx ecx, cl
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x140621f2c: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t551;
    *(uint8_t*)0x7fff001fefb6 = t552;
    *(uint8_t*)0x7fff001fefb5 = t553;
    *(uint8_t*)0x7fff001fefb4 = t554;
    *(uint8_t*)0x7fff001fefb3 = t555;
    *(uint8_t*)0x7fff001fefb2 = t556;
    *(uint8_t*)0x7fff001fefb1 = t557;
    *(uint64_t*)0x7fff001fefb0 = v8462;

    // 0x140621f82: mov edx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x140621f8e: lea ecx, [rdi + rsi]
    *(bytes<0>*)<sym> = t559;

    // 0x140621fbb: mov r13d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t469;

    // 0x140621ff7: lea eax, [rcx + rdi]
    *(bytes<0>*)<sym> = t560;

    // 0x140622032: and edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t561;

    // 0x140622062: and r13d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t562;

    // 0x14062206d: and edx, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x140622070: and edx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t564;

    // 0x140622073: and edx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t565;

    // 0x1406220b8: mov byte ptr [r12 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = 0x7a;

    // 0x1406220c0: mov dword ptr [r12 + 0x199], ecx
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0xdc;
    *(uint8_t*)0x7fff001fefda = 0xf6;
    *(uint8_t*)0x7fff001fefd9 = 0x1c;
    *(uint32_t*)0x7fff001fefd9 = 0xe3dcf61c;

    // 0x1406220cc: mov word ptr [r12 + 0x19d], cx
    *(uint8_t*)0x7fff001fefde = 0xc6;
    *(uint8_t*)0x7fff001fefdd = 0x92;
    *(uint16_t*)0x7fff001fefdd = 0xc692;

    // 0x1406220d9: mov byte ptr [r12 + 0x1a0], r8b
    *(uint8_t*)0x7fff001fefe0 = 0x7e;

    // 0x14047b67f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x14047b684;

    // 0x14047b68c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x14047b690;

    // 0x515a08d09627b85a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = 0xa0;
```
