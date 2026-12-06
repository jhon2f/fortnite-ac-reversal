# Devirtualized pseudocode — chain driver_140411b58

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140411b58` |
| seed | `0x8953d259df081854` |
| insns_emulated | `4000` |
| expected_insns | `970` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf9cd9a34dcb2e83c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 887 |
| raw mem_writes | 7153 |
| stmts after lifting | 8040 |
| constant-only writes before fold | 7236 |
| constant-only writes after fold  | 7236 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6521 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xf9cd9a34dcb2d10c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf9cd9a34dcb2e83e
```

## CSE common sub-expressions

```
    t1 = (v2811 + v2794)
    t2 = (v2875 - v2867)
    t3 = (v2885 + v2877)
    t4 = (v2933 ^ v2931)
    t5 = (v2935 * v2931)
    t6 = (v2946 >> 0x3c)
    t7 = (v2955 >> 0x20)
    t8 = (v2957 >> (zext<64>(extract<7:0>(v2948)) & 0x3f))
    t9 = (v2964 ^ v2942)
   t10 = (v2980 ^ v2978)
   t11 = (v2982 * v2978)
   t12 = (v2993 >> 0x3c)
   t13 = (v3002 >> 0x20)
   t14 = (v3004 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
   t15 = (v2971 * v2931)
   t16 = (v3011 ^ v2989)
   t17 = (v3022 * v2978)
   t18 = (v3035 ^ v3033)
   t19 = (v3037 * v3033)
   t20 = (v3048 >> 0x3c)
   t21 = (v3057 >> 0x20)
   t22 = (v3059 >> (zext<64>(extract<7:0>(v3050)) & 0x3f))
   t23 = (v3066 ^ v3044)
   t24 = (v3082 ^ v3080)
   t25 = (v3084 * v3080)
   t26 = (v3095 >> 0x3c)
   t27 = (v3104 >> 0x20)
   t28 = (v3106 >> (zext<64>(extract<7:0>(v3097)) & 0x3f))
   t29 = (v3073 * v3033)
   t30 = (v3113 ^ v3091)
   t31 = (v3029 ^ v3018)
   t32 = (v3120 ^ v3018)
   t33 = (v3124 * v3080)
   t34 = (v3156 ^ v3018)
   t35 = concat(0x0, ((v3189 == 0) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v3189 == 1) ? 0x1 : 0x0))
   t37 = (v3213 ^ v3149)
   t38 = concat(0x0, ((v3227 == 0) ? 0x1 : 0x0))
   t39 = (v3242 ^ v3142)
   t40 = concat(0x0, ((v3256 == 0) ? 0x1 : 0x0))
   t41 = (v3251 | v3222)
   t42 = concat(extract<63:8>(v3018), ((v3276 == 1) ? 0x1 : 0x0))
   t43 = concat(extract<63:8>(v3018), 0x0)
   t44 = (v3310 ^ v3308)
   t45 = (v3312 * v3308)
   t46 = (v3323 >> 0x3c)
   t47 = (v3332 >> 0x20)
   t48 = (v3334 >> (zext<64>(extract<7:0>(v3325)) & 0x3f))
   t49 = (v3341 ^ v3319)
   t50 = (v3348 * v3308)
   t51 = (v3361 ^ v3359)
   t52 = (v3363 * v3359)
   t53 = (v3374 >> 0x3c)
   t54 = (v3383 >> 0x20)
   t55 = (v3385 >> (zext<64>(extract<7:0>(v3376)) & 0x3f))
   t56 = (v3392 ^ v3370)
   t57 = (v3399 * v3359)
   t58 = (v3355 ^ v3406)
   t59 = concat(0x0, ((v3450 == 1) ? 0x1 : 0x0))
   t60 = (v3469 ^ v3467)
   t61 = (v3471 * v3467)
   t62 = (v3482 >> 0x3c)
   t63 = (v3491 >> 0x20)
   t64 = (v3493 >> (zext<64>(extract<7:0>(v3484)) & 0x3f))
   t65 = (v3500 ^ v3478)
   t66 = (v3507 * v3467)
   t67 = (v3514 ^ v3406)
   t68 = concat(extract<63:8>(v3406), ((v3546 == 1) ? 0x1 : 0x0))
   t69 = (v3556 ^ v3554)
   t70 = (v3558 * v3554)
   t71 = (v3569 >> 0x3c)
   t72 = (v3578 >> 0x20)
   t73 = (v3580 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
   t74 = (v3587 ^ v3565)
   t75 = (v3594 * v3554)
   t76 = zext<?>(v3605)
   t77 = concat(extract<63:8>(v3606), (((v3450 == 1) ? 0x1 : 0x0) & ((v3546 == 1) ? 0x1 : 0x0)))
   t78 = concat(extract<63:8>(v3606), 0x0)
   t79 = (v3601 ^ v3525)
   t80 = concat(0x0, ((v3637 == 1) ? 0x1 : 0x0))
   t81 = (v3702 ^ v3700)
   t82 = (v3704 * v3700)
   t83 = (v3715 >> 0x3c)
   t84 = (v3724 >> 0x20)
   t85 = (v3726 >> (zext<64>(extract<7:0>(v3717)) & 0x3f))
   t86 = (v3733 ^ v3711)
   t87 = (v3749 ^ v3747)
   t88 = (v3751 * v3747)
   t89 = (v3762 >> 0x3c)
   t90 = (v3771 >> 0x20)
   t91 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t92 = (v3740 * v3700)
   t93 = (v3780 ^ v3758)
   t94 = (v3791 * v3747)
   t95 = (v3787 ^ v3798)
   t96 = concat(0x0, ((v3824 == 1) ? 0x1 : 0x0))
   t97 = (v3843 ^ v3841)
   t98 = (v3856 * v3841)
   t99 = (v3867 >> 0x3c)
  t100 = (v3876 >> 0x20)
  t101 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
  t102 = (v3885 ^ v3863)
  t103 = (v3892 * v3841)
  t104 = (v3899 ^ v3798)
  t105 = concat(0x346eab9dcdaea6, ((v3929 == 1) ? 0x1 : 0x0))
  t106 = (v3939 ^ v3937)
  t107 = (v3941 * v3937)
  t108 = (v3952 >> 0x3c)
  t109 = (v3961 >> 0x20)
  t110 = (v3963 >> (zext<64>(extract<7:0>(v3954)) & 0x3f))
  t111 = (v3970 ^ v3948)
  t112 = (v3977 * v3937)
  t113 = zext<?>(v3988)
  t114 = concat(extract<63:8>(v3989), 0x0)
  t115 = (v3984 ^ v3798)
  t116 = concat(0x0, ((v4031 == 1) ? 0x1 : 0x0))
  t117 = (v5197 ^ v5195)
  t118 = (v5199 * v5195)
  t119 = (v5210 >> 0x3c)
  t120 = (v5219 >> 0x20)
  t121 = (v5221 >> (zext<64>(extract<7:0>(v5212)) & 0x3f))
  t122 = (v5228 ^ v5206)
  t123 = (v5235 * v5195)
  t124 = (v5242 ^ v3018)
  t125 = zext<?>(v5253)
  t126 = concat(extract<63:8>(v5254), 0x0)
  t127 = (v5375 + v5246)
  t128 = zext<?>(v5404)
  t129 = concat(extract<63:16>(v5405), 0x0)
  t130 = zext<?>(v5417)
  t131 = (v5472 + v2794)
  t132 = (v5474 + v5318)
  t133 = zext<?>(v5503)
  t134 = concat(extract<63:8>(v5504), (((v4031 == 1) ? 0x1 : 0x0) & ((v3929 == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v5482), 0x0)
  t136 = zext<?>(v5592)
  t137 = concat(extract<63:8>(v5593), 0x0)
  t138 = zext<?>(v5602)
  t139 = concat(extract<63:8>(v5603), extract<7:0>(v5602))
  t140 = zext<?>(v5645)
  t141 = concat(extract<63:16>(v5646), 0x0)
  t142 = (v5710 + v5702)
  t143 = (v5728 ^ v5724)
  t144 = (v5730 * v5724)
  t145 = (v5741 >> 0x3c)
  t146 = (v5750 >> 0x20)
  t147 = (v5752 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
  t148 = (v5759 ^ v5737)
  t149 = (v5774 * v5724)
  t150 = (v5781 ^ v3406)
  t151 = (v5810 + v5785)
  t152 = (v5853 + v5845)
  t153 = (v5865 ^ v5863)
  t154 = (v5867 * v5863)
  t155 = (v5878 >> 0x3c)
  t156 = (v5887 >> 0x20)
  t157 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
  t158 = (v5896 ^ v5874)
  t159 = (v5903 * v5863)
  t160 = (v5910 ^ v3798)
  t161 = (v5958 + v5914)
  t162 = (v6022 + v6014)
  t163 = (v6081 - v5278)
  t164 = (v6091 + v6083)
  t165 = (v6101 - v5298)
  t166 = (v6111 + v6103)
  t167 = (v6321 | v3229)
  t168 = (v6330 | v6323)
  t169 = (v6339 | v4143)
  t170 = (v6360 * v6353)
  t171 = (v6366 + v6362)
  t172 = (v6368 * v4265)
  t173 = (v6629 >> 0x8)
  t174 = (v6631 + v6640)
  t175 = zext<?>(v6698)
  t176 = concat(extract<63:8>(v6699), (((v3637 == 1) ? 0x1 : 0x0) & ((v3546 == 1) ? 0x1 : 0x0)))
  t177 = zext<?>(v6752)
  t178 = concat(extract<63:8>(v6753), 0x0)
  t179 = (v6773 >> 0x8)
  t180 = (v6775 + v6640)
  t181 = zext<?>(v6860)
  t182 = (v5966 >> 0x8)
  t183 = (v6884 + v6829)
  t184 = concat(extract<63:8>(v6861), extract<7:0>(v6860))
  t185 = zext<?>(v7117)
  t186 = concat(extract<63:16>(v7118), 0x0)
  t187 = (v7310 - v7284)
  t188 = (v7423 >> 0x38)
  t189 = concat(extract<63:8>(v7425), (extract<7:0>(v7425) - 0xd9))
  t190 = zext<?>(v7456)
  t191 = concat(extract<63:16>(v7457), 0x0)
  t192 = concat(extract<63:8>(v7459), 0xd9)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2794)
  t278 = extract<55:48>(v2794)
  t279 = extract<47:40>(v2794)
  t280 = extract<39:32>(v2794)
  t281 = extract<31:24>(v2794)
  t282 = extract<23:16>(v2794)
  t283 = extract<15:8>(v2794)
  t284 = extract<63:56>(v2912)
  t285 = extract<55:48>(v2912)
  t286 = extract<47:40>(v2912)
  t287 = extract<39:32>(v2912)
  t288 = extract<31:24>(v2912)
  t289 = extract<23:16>(v2912)
  t290 = extract<15:8>(v2912)
  t291 = extract<63:56>(v3018)
  t292 = extract<55:48>(v3018)
  t293 = extract<47:40>(v3018)
  t294 = extract<39:32>(v3018)
  t295 = extract<31:24>(v3018)
  t296 = extract<23:16>(v3018)
  t297 = extract<15:8>(v3018)
  t298 = (v3160 - v3167)
  t299 = extract<31:0>(v3204)
  t300 = (v3428 - v3435)
  t301 = extract<63:56>(v3406)
  t302 = extract<55:48>(v3406)
  t303 = extract<47:40>(v3406)
  t304 = extract<39:32>(v3406)
  t305 = extract<31:24>(v3406)
  t306 = extract<23:16>(v3406)
  t307 = extract<15:8>(v3406)
  t308 = (v3518 - v3538)
  t309 = ((v3546 == 1) ? 0x1 : 0x0)
  t310 = extract<31:0>(v3454)
  t311 = (v3622 - v3629)
  t312 = ((v3637 == 1) ? 0x1 : 0x0)
  t313 = extract<31:0>(v3641)
  t314 = (v3802 - v3809)
  t315 = extract<63:56>(v2792)
  t316 = extract<55:48>(v2792)
  t317 = extract<47:40>(v2792)
  t318 = extract<39:32>(v2792)
  t319 = extract<31:24>(v2792)
  t320 = extract<23:16>(v2792)
  t321 = extract<15:8>(v2792)
  t322 = extract<63:56>(v3798)
  t323 = extract<55:48>(v3798)
  t324 = extract<47:40>(v3798)
  t325 = extract<39:32>(v3798)
  t326 = extract<31:24>(v3798)
  t327 = extract<23:16>(v3798)
  t328 = extract<15:8>(v3798)
  t329 = (v3903 - v3921)
  t330 = ((v3929 == 1) ? 0x1 : 0x0)
  t331 = extract<31:0>(v3828)
  t332 = (v4016 - v4023)
  t333 = ((v4031 == 1) ? 0x1 : 0x0)
  t334 = extract<31:0>(v4039)
  t335 = extract<63:56>(v4497)
  t336 = extract<55:48>(v4497)
  t337 = extract<47:40>(v4497)
  t338 = extract<39:32>(v4497)
  t339 = extract<31:24>(v4497)
  t340 = extract<23:16>(v4497)
  t341 = extract<15:8>(v4497)
  t342 = extract<63:56>(v4711)
  t343 = extract<55:48>(v4711)
  t344 = extract<47:40>(v4711)
  t345 = extract<39:32>(v4711)
  t346 = extract<31:24>(v4711)
  t347 = extract<23:16>(v4711)
  t348 = extract<15:8>(v4711)
  t349 = extract<63:56>(v4737)
  t350 = extract<55:48>(v4737)
  t351 = extract<47:40>(v4737)
  t352 = extract<39:32>(v4737)
  t353 = extract<31:24>(v4737)
  t354 = extract<23:16>(v4737)
  t355 = extract<15:8>(v4737)
  t356 = extract<63:56>(v5383)
  t357 = extract<55:48>(v5383)
  t358 = extract<47:40>(v5383)
  t359 = extract<39:32>(v5383)
  t360 = extract<31:24>(v5383)
  t361 = extract<23:16>(v5383)
  t362 = extract<15:8>(v5383)
  t363 = (extract<31:0>(v5383) + 0xffffff85)
  t364 = extract<31:0>(v5413)
  t365 = extract<63:56>(v5482)
  t366 = extract<55:48>(v5482)
  t367 = extract<47:40>(v5482)
  t368 = extract<39:32>(v5482)
  t369 = extract<31:24>(v5482)
  t370 = extract<23:16>(v5482)
  t371 = extract<15:8>(v5482)
  t372 = (((v4031 == 1) ? 0x1 : 0x0) & ((v3929 == 1) ? 0x1 : 0x0))
  t373 = extract<31:0>(v5506)
  t374 = extract<31:0>(v5581)
  t375 = (0xffffff85 + extract<31:0>(v5490))
  t376 = extract<31:0>(v5637)
  t377 = extract<63:56>(v5818)
  t378 = extract<55:48>(v5818)
  t379 = extract<47:40>(v5818)
  t380 = extract<39:32>(v5818)
  t381 = extract<31:24>(v5818)
  t382 = extract<23:16>(v5818)
  t383 = extract<15:8>(v5818)
  t384 = extract<63:56>(v6376)
  t385 = extract<55:48>(v6376)
  t386 = extract<47:40>(v6376)
  t387 = extract<39:32>(v6376)
  t388 = extract<31:24>(v6376)
  t389 = extract<23:16>(v6376)
  t390 = extract<15:8>(v6376)
  t391 = extract<63:56>(v6538)
  t392 = extract<55:48>(v6538)
  t393 = extract<47:40>(v6538)
  t394 = extract<39:32>(v6538)
  t395 = extract<31:24>(v6538)
  t396 = extract<23:16>(v6538)
  t397 = extract<15:8>(v6538)
  t398 = extract<63:56>(v6782)
  t399 = extract<55:48>(v6782)
  t400 = extract<47:40>(v6782)
  t401 = extract<39:32>(v6782)
  t402 = extract<31:24>(v6782)
  t403 = extract<23:16>(v6782)
  t404 = extract<15:8>(v6782)
  t405 = (0x36 + extract<31:0>(v5966))
  t406 = extract<31:0>(v7109)
  t407 = extract<31:0>(v7448)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14202cb34: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14133da6d: mov rbp, rsp
    rbp = v2770;

    // 0x14133da77: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14133da7f: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14133da8b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14133dac8: add rax, rsi
    rax = t1;

    // 0x14133dad2: sub rcx, rax
    rcx = t2;

    // 0x14133dadf: add rsi, rcx
    rsi = t3;

    // 0x14133dae6: mov r9, rdx
    r9 = v2865;

    // 0x14133daed: add rsi, rax
    rsi = v2867;

    // 0x14133dafe: mov rax, r15
    rax = v2792;

    // 0x14133db01: xor rax, rdx
    rax = t4;

    // 0x14133db04: imul rax, rdx
    rax = t5;

    // 0x14133db08: mov rcx, rax
    rcx = v2942;

    // 0x14133db0b: shr rcx, 0x3c
    rcx = t6;

    // 0x14133db0f: mov rsi, rax
    rsi = v2942;

    // 0x14133db12: shr rsi, 0x20
    rsi = t7;

    // 0x14133db16: shr rsi, cl
    rsi = t8;

    // 0x14133db19: xor rsi, rax
    rsi = t9;

    // 0x14133db26: mov r8, r15
    r8 = v2792;

    // 0x14133db29: xor r8, rdi
    r8 = t10;

    // 0x14133db2c: imul r8, rdi
    r8 = t11;

    // 0x14133db30: mov rcx, r8
    rcx = v2989;

    // 0x14133db33: shr rcx, 0x3c
    rcx = t12;

    // 0x14133db37: mov rax, r8
    rax = v2989;

    // 0x14133db3a: shr rax, 0x20
    rax = t13;

    // 0x14133db3e: shr rax, cl
    rax = t14;

    // 0x14133db41: imul rsi, rdx
    rsi = t15;

    // 0x14133db45: xor rax, r8
    rax = t16;

    // 0x14133db48: imul rax, rdi
    rax = t17;

    // 0x14133db56: mov r8, r15
    r8 = v2792;

    // 0x14133db59: xor r8, rdi
    r8 = t18;

    // 0x14133db5c: imul r8, rdi
    r8 = t19;

    // 0x14133db60: mov rcx, r8
    rcx = v3044;

    // 0x14133db63: shr rcx, 0x3c
    rcx = t20;

    // 0x14133db67: mov rdx, r8
    rdx = v3044;

    // 0x14133db6a: shr rdx, 0x20
    rdx = t21;

    // 0x14133db6e: shr rdx, cl
    rdx = t22;

    // 0x14133db71: xor rdx, r8
    rdx = t23;

    // 0x14133db7e: mov r10, r15
    r10 = v2792;

    // 0x14133db81: xor r10, r8
    r10 = t24;

    // 0x14133db84: imul r10, r8
    r10 = t25;

    // 0x14133db88: mov rcx, r10
    rcx = v3091;

    // 0x14133db8b: shr rcx, 0x3c
    rcx = t26;

    // 0x14133db8f: mov r11, r10
    r11 = v3091;

    // 0x14133db92: shr r11, 0x20
    r11 = t27;

    // 0x14133db96: shr r11, cl
    r11 = t28;

    // 0x14133db99: imul rdx, rdi
    rdx = t29;

    // 0x14133db9d: xor r11, r10
    r11 = t30;

    // 0x14133dba4: xor rax, rsi
    rax = t31;

    // 0x14133dba7: xor rdx, rsi
    rdx = t32;

    // 0x14133dbaa: imul r11, r8
    r11 = t33;

    // 0x14133dbae: xor r11, rsi
    r11 = t34;

    // 0x14133dbc2: setne dil
    rdi = t35;

    // 0x14133dbcd: sete bl
    rbx = t36;

    // 0x14133dbdf: xor rcx, rdx
    rcx = t37;

    // 0x14133dbe2: setne dil
    rdi = t38;

    // 0x14133dbf9: xor rdx, rax
    rdx = t39;

    // 0x14133dbfc: setne dil
    rdi = t40;

    // 0x14133dc07: or rdx, rcx
    rdx = t41;

    // 0x14133dc0a: sete sil
    rsi = t42;

    // 0x14133dc0e: and sil, r9b
    rsi = t43;

    // 0x14133dc30: mov rdi, r15
    rdi = v2792;

    // 0x14133dc33: xor rdi, rax
    rdi = t44;

    // 0x14133dc36: imul rdi, rax
    rdi = t45;

    // 0x14133dc3a: mov rcx, rdi
    rcx = v3319;

    // 0x14133dc3d: shr rcx, 0x3c
    rcx = t46;

    // 0x14133dc41: mov rdx, rdi
    rdx = v3319;

    // 0x14133dc44: shr rdx, 0x20
    rdx = t47;

    // 0x14133dc48: shr rdx, cl
    rdx = t48;

    // 0x14133dc4b: xor rdx, rdi
    rdx = t49;

    // 0x14133dc4e: imul rdx, rax
    rdx = t50;

    // 0x14133dc5c: mov rdi, r15
    rdi = v2792;

    // 0x14133dc5f: xor rdi, rax
    rdi = t51;

    // 0x14133dc62: imul rdi, rax
    rdi = t52;

    // 0x14133dc66: mov rcx, rdi
    rcx = v3370;

    // 0x14133dc69: shr rcx, 0x3c
    rcx = t53;

    // 0x14133dc6d: mov r9, rdi
    r9 = v3370;

    // 0x14133dc70: shr r9, 0x20
    r9 = t54;

    // 0x14133dc74: shr r9, cl
    r9 = t55;

    // 0x14133dc77: xor r9, rdi
    r9 = t56;

    // 0x14133dc7a: imul r9, rax
    r9 = t57;

    // 0x14133dc8b: xor rdx, r9
    rdx = t58;

    // 0x14133dc9d: sete dil
    rdi = t59;

    // 0x14133dca1: mov r10, rdi
    r10 = v3452;

    // 0x14133dcb5: mov rdi, r15
    rdi = v2792;

    // 0x14133dcb8: xor rdi, rdx
    rdi = t60;

    // 0x14133dcbb: imul rdi, rdx
    rdi = t61;

    // 0x14133dcbf: mov rcx, rdi
    rcx = v3478;

    // 0x14133dcc2: shr rcx, 0x3c
    rcx = t62;

    // 0x14133dcc6: mov r8, rdi
    r8 = v3478;

    // 0x14133dcc9: shr r8, 0x20
    r8 = t63;

    // 0x14133dccd: shr r8, cl
    r8 = t64;

    // 0x14133dcd0: xor r8, rdi
    r8 = t65;

    // 0x14133dcd3: imul r8, rdx
    r8 = t66;

    // 0x14133dcd7: xor r8, r9
    r8 = t67;

    // 0x14133dcda: mov r13, r9
    r13 = v3406;

    // 0x14133dcf1: sete r9b
    r9 = t68;

    // 0x14133dd03: mov rdi, r15
    rdi = v2792;

    // 0x14133dd06: xor rdi, rdx
    rdi = t69;

    // 0x14133dd09: imul rdi, rdx
    rdi = t70;

    // 0x14133dd0d: mov rcx, rdi
    rcx = v3565;

    // 0x14133dd10: shr rcx, 0x3c
    rcx = t71;

    // 0x14133dd14: mov r8, rdi
    r8 = v3565;

    // 0x14133dd17: shr r8, 0x20
    r8 = t72;

    // 0x14133dd1b: shr r8, cl
    r8 = t73;

    // 0x14133dd1e: xor r8, rdi
    r8 = t74;

    // 0x14133dd21: imul r8, rdx
    r8 = t75;

    // 0x14133dd25: mov ecx, r10d
    rcx = t76;

    // 0x14133dd28: and cl, r9b
    rcx = t77;

    // 0x14133dd2b: and cl, r11b
    rcx = t78;

    // 0x14133dd2e: xor r8, r13
    r8 = t79;

    // 0x14133dd43: sete dil
    rdi = t80;

    // 0x14133dd52: mov r11, rcx
    r11 = v3659;

    // 0x14133dd7b: mov r8, r15
    r8 = v2792;

    // 0x14133dd7e: xor r8, rdi
    r8 = t81;

    // 0x14133dd81: imul r8, rdi
    r8 = t82;

    // 0x14133dd85: mov rcx, r8
    rcx = v3711;

    // 0x14133dd88: shr rcx, 0x3c
    rcx = t83;

    // 0x14133dd8c: mov rdx, r8
    rdx = v3711;

    // 0x14133dd8f: shr rdx, 0x20
    rdx = t84;

    // 0x14133dd93: shr rdx, cl
    rdx = t85;

    // 0x14133dd96: xor rdx, r8
    rdx = t86;

    // 0x14133dda3: mov r10, r15
    r10 = v2792;

    // 0x14133dda6: xor r10, r8
    r10 = t87;

    // 0x14133dda9: imul r10, r8
    r10 = t88;

    // 0x14133ddad: mov rcx, r10
    rcx = v3758;

    // 0x14133ddb0: shr rcx, 0x3c
    rcx = t89;

    // 0x14133ddb4: mov r13, r10
    r13 = v3758;

    // 0x14133ddb7: shr r13, 0x20
    r13 = t90;

    // 0x14133ddbb: shr r13, cl
    r13 = t91;

    // 0x14133ddbe: imul rdx, rdi
    rdx = t92;

    // 0x14133ddc2: xor r13, r10
    r13 = t93;

    // 0x14133ddc5: imul r13, r8
    r13 = t94;

    // 0x14133ddc9: xor rdx, r13
    rdx = t95;

    // 0x14133dddb: sete dil
    rdi = t96;

    // 0x14133dddf: mov r10, rdi
    r10 = v3826;

    // 0x14133ddf3: mov rdi, r15
    rdi = v2792;

    // 0x14133ddfa: xor rdi, rdx
    rdi = t97;

    // 0x14133ddfd: imul rdi, rdx
    rdi = t98;

    // 0x14133de01: mov rcx, rdi
    rcx = v3863;

    // 0x14133de04: shr rcx, 0x3c
    rcx = t99;

    // 0x14133de08: mov r8, rdi
    r8 = v3863;

    // 0x14133de0b: shr r8, 0x20
    r8 = t100;

    // 0x14133de0f: shr r8, cl
    r8 = t101;

    // 0x14133de12: xor r8, rdi
    r8 = t102;

    // 0x14133de15: imul r8, rdx
    r8 = t103;

    // 0x14133de19: xor r8, r13
    r8 = t104;

    // 0x14133de2d: sete al
    rax = t105;

    // 0x14133de3d: mov rdi, r15
    rdi = v2792;

    // 0x14133de40: xor rdi, rdx
    rdi = t106;

    // 0x14133de43: imul rdi, rdx
    rdi = t107;

    // 0x14133de47: mov rcx, rdi
    rcx = v3948;

    // 0x14133de4a: shr rcx, 0x3c
    rcx = t108;

    // 0x14133de4e: mov r8, rdi
    r8 = v3948;

    // 0x14133de51: shr r8, 0x20
    r8 = t109;

    // 0x14133de55: shr r8, cl
    r8 = t110;

    // 0x14133de58: xor r8, rdi
    r8 = t111;

    // 0x14133de5b: imul r8, rdx
    r8 = t112;

    // 0x14133de5f: mov ecx, r10d
    rcx = t113;

    // 0x14133de66: and cl, r9b
    rcx = t114;

    // 0x14133de6c: and cl, al
    rcx = t114;

    // 0x14133de6e: xor r8, r13
    r8 = t115;

    // 0x14133de88: sete al
    rax = t116;

    // 0x14133de9a: or rcx, r11
    rcx = v3666;

    // 0x14133de9d: mov r8, rcx
    r8 = v4068;

    // 0x14133deaa: mov r10, r14
    r10 = v2807;

    // 0x14133dec7: mov r14, qword ptr [rbp - 0x20]
    r14 = v2835;

    // 0x14133decb: or r14, rcx
    r14 = v4141;

    // 0x14133dee2: or rcx, rax
    rcx = v4170;

    // 0x14133dee5: or rcx, r14
    rcx = v4143;

    // 0x14133def9: or rcx, rax
    rcx = v4190;

    // 0x14133defc: or rcx, r8
    rcx = v4224;

    // 0x14133df09: imul rax, rcx
    rax = v4238;

    // 0x14133df1a: mov r13, rcx
    r13 = v4246;

    // 0x14133df2a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14133df58: add rdi, rax
    rdi = v4278;

    // 0x14133df5b: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14133df68: mov rax, r14
    rax = v4318;

    // 0x14133df6e: mov rcx, r14
    rcx = v4318;

    // 0x14133df86: mov rdx, r10
    rdx = v4358;

    // 0x14133df8d: mov r8, r12
    r8 = v2673;

    // 0x14133df97: mov rsi, r12
    rsi = v4373;

    // 0x14133dfa9: add rsi, r9
    rsi = v4386;

    // 0x14133dfac: mov r15, rsi
    r15 = v4401;

    // 0x14133dfaf: add rsi, rdx
    rsi = v4364;

    // 0x14133dfcc: mov rbx, rsi
    rbx = v4411;

    // 0x14133dfd2: mov r9, rsi
    r9 = v4411;

    // 0x14133dfd5: add rsi, rdx
    rsi = v4435;

    // 0x14133dfd8: add rbx, rbx
    rbx = v4439;

    // 0x14133dfdb: mov rdx, rsi
    rdx = v4448;

    // 0x14133dfde: sub rsi, rbx
    rsi = v4448;

    // 0x14133dff4: imul r13, qword ptr [r8 + 0x158]
    r13 = v2059;

    // 0x14133e03b: mov r12, r11
    r12 = v4428;

    // 0x14133e06a: mov rdx, r8
    rdx = v4371;

    // 0x14133e074: mov r11, qword ptr [r8]
    r11 = v2710;

    // 0x14133e077: mov r8, qword ptr [r8 + 8]
    r8 = v2048;

    // 0x14133e082: mov r8, qword ptr [rdx + 0xc0]
    r8 = v2390;

    // 0x14133e08d: mov rdx, qword ptr [rdx + 0x150]
    rdx = v2403;

    // 0x14133e0a5: mov r8, qword ptr [rbp - 0x78]
    r8 = v2912;

    // 0x14133e0dd: mov rsi, rdx
    rsi = v4754;

    // 0x14133e0e0: xor rdx, rax
    rdx = v4818;

    // 0x14133e0e7: mov rcx, rdx
    rcx = v4829;

    // 0x14133e0ee: mov r9, rdx
    r9 = v4829;

    // 0x14133e102: mov r8, rsi
    r8 = v4820;

    // 0x14133e105: mov rbx, rsi
    rbx = v4820;

    // 0x14133e108: xor r8, rdi
    r8 = v4858;

    // 0x14133e10f: mov rcx, r8
    rcx = v4871;

    // 0x14133e116: mov rsi, r8
    rsi = v4871;

    // 0x14133e138: mov rdx, rbx
    rdx = v4862;

    // 0x14133e13b: xor rdx, rax
    rdx = v4922;

    // 0x14133e142: mov rcx, rdx
    rcx = v4933;

    // 0x14133e149: mov rdi, rdx
    rdi = v4933;

    // 0x14133e167: mov rdx, rbx
    rdx = v4862;

    // 0x14133e171: xor rdx, rax
    rdx = v4980;

    // 0x14133e178: mov rcx, rdx
    rcx = v5002;

    // 0x14133e17f: mov r8, rdx
    r8 = v5002;

    // 0x14133e1d9: mov rdi, rbx
    rdi = v4862;

    // 0x14133e1dc: xor rdi, rax
    rdi = v5118;

    // 0x14133e1e3: mov rcx, rdi
    rcx = v5129;

    // 0x14133e1ea: mov r8, rdi
    r8 = v5129;

    // 0x14133e21c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x14133e220: xor rdi, rax
    rdi = t117;

    // 0x14133e223: imul rdi, rax
    rdi = t118;

    // 0x14133e227: mov rcx, rdi
    rcx = v5206;

    // 0x14133e22a: shr rcx, 0x3c
    rcx = t119;

    // 0x14133e22e: mov r10, rdi
    r10 = v5206;

    // 0x14133e231: shr r10, 0x20
    r10 = t120;

    // 0x14133e235: shr r10, cl
    r10 = t121;

    // 0x14133e238: xor r10, rdi
    r10 = t122;

    // 0x14133e23b: imul r10, rax
    r10 = t123;

    // 0x14133e23f: xor r10, qword ptr [rbp - 0x68]
    r10 = t124;

    // 0x14133e243: mov ebx, dword ptr [rbp - 0x18]
    rbx = t125;

    // 0x14133e246: and bl, byte ptr [rbp - 0x60]
    rbx = t126;

    // 0x14133e249: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2865;

    // 0x14133e250: mov rax, qword ptr [rbp - 0x58]
    rax = v2807;

    // 0x14133e2b6: add rax, r10
    rax = t127;

    // 0x14133e2c4: add eax, r8d
    rax = t128;

    // 0x14133e2c7: mul bl
    rax = t129;

    // 0x14133e2c9: mov esi, eax
    rsi = t130;

    // 0x14133e2f9: add rax, qword ptr [rbp - 0x48]
    rax = t131;

    // 0x14133e2fd: add rax, r9
    rax = t132;

    // 0x14133e300: mov r11, rax
    r11 = v5482;

    // 0x14133e307: mov ecx, dword ptr [rbp - 0xc]
    rcx = t133;

    // 0x14133e30a: and cl, byte ptr [rbp - 1]
    rcx = t134;

    // 0x14133e332: mov al, byte ptr [rbp - 2]
    rax = t135;

    // 0x14133e335: and al, cl
    rax = t135;

    // 0x14133e33a: mov r9d, eax
    r9 = t136;

    // 0x14133e33d: or r9b, r12b
    r9 = t137;

    // 0x14133e340: add r8d, r11d
    r8 = t138;

    // 0x14133e343: sub r8b, sil
    r8 = t139;

    // 0x14133e346: sub r8b, dil
    r8 = t139;

    // 0x14133e350: sub r8b, al
    r8 = t139;

    // 0x14133e353: mov eax, r8d
    rax = t140;

    // 0x14133e356: mul r9b
    rax = t141;

    // 0x14133e372: sub rax, r13
    rax = v5678;

    // 0x14133e37d: add rax, r13
    rax = v5674;

    // 0x14133e380: sub r10, rax
    r10 = v5246;

    // 0x14133e38d: add rsi, r10
    rsi = t142;

    // 0x14133e3a2: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x14133e3a6: mov r8, r11
    r8 = v5726;

    // 0x14133e3a9: xor r8, rdi
    r8 = t143;

    // 0x14133e3ac: imul r8, rdi
    r8 = t144;

    // 0x14133e3b0: mov rcx, r8
    rcx = v5737;

    // 0x14133e3b3: shr rcx, 0x3c
    rcx = t145;

    // 0x14133e3b7: mov rdx, r8
    rdx = v5737;

    // 0x14133e3ba: shr rdx, 0x20
    rdx = t146;

    // 0x14133e3be: shr rdx, cl
    rdx = t147;

    // 0x14133e3c1: add rsi, rax
    rsi = v5694;

    // 0x14133e3c4: xor rdx, r8
    rdx = t148;

    // 0x14133e3c7: imul rdx, rdi
    rdx = t149;

    // 0x14133e3cb: xor rdx, qword ptr [rbp - 0x88]
    rdx = t150;

    // 0x14133e3dc: sub rax, rsi
    rax = v5792;

    // 0x14133e3f1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4709;

    // 0x14133e3fb: add rcx, rdx
    rcx = t151;

    // 0x14133e405: sub rdx, rsi
    rdx = v5785;

    // 0x14133e408: sub rdx, rax
    rdx = v5837;

    // 0x14133e415: add r8, rdx
    r8 = t152;

    // 0x14133e422: mov rdi, r11
    rdi = v5726;

    // 0x14133e425: xor rdi, rdx
    rdi = t153;

    // 0x14133e428: imul rdi, rdx
    rdi = t154;

    // 0x14133e42c: mov rcx, rdi
    rcx = v5874;

    // 0x14133e42f: shr rcx, 0x3c
    rcx = t155;

    // 0x14133e433: mov r9, rdi
    r9 = v5874;

    // 0x14133e436: shr r9, 0x20
    r9 = t156;

    // 0x14133e43a: shr r9, cl
    r9 = t157;

    // 0x14133e43d: xor r9, rdi
    r9 = t158;

    // 0x14133e440: imul r9, rdx
    r9 = t159;

    // 0x14133e444: xor r9, qword ptr [rbp - 0x40]
    r9 = t160;

    // 0x14133e454: add rcx, rsi
    rcx = v5766;

    // 0x14133e457: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4724;

    // 0x14133e46f: add r14, r9
    r14 = t161;

    // 0x14133e472: sub r9, rsi
    r9 = v5914;

    // 0x14133e475: sub r9, rax
    r9 = v5974;

    // 0x14133e478: sub r9, r8
    r9 = v5982;

    // 0x14133e485: sub rax, rcx
    rax = v5998;

    // 0x14133e488: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4123;

    // 0x14133e493: sub r9, rax
    r9 = v5990;

    // 0x14133e4a0: add rdx, r9
    rdx = t162;

    // 0x14133e4a3: add rcx, r15
    rcx = v5808;

    // 0x14133e4a6: add rcx, rax
    rcx = v6032;

    // 0x14133e4be: add rax, rdx
    rax = v6050;

    // 0x14133e4c5: mov rax, r11
    rax = v5726;

    // 0x14133e4c8: sub rax, qword ptr [rbp - 0x68]
    rax = t163;

    // 0x14133e4d6: add rsi, rax
    rsi = t164;

    // 0x14133e4d9: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4737;

    // 0x14133e4e0: sub r15, qword ptr [rbp - 0x60]
    r15 = t165;

    // 0x14133e4ee: add r13, r15
    r13 = t166;

    // 0x14133e4f1: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4711;

    // 0x14133e4f8: sub r9, qword ptr [rbp - 0xc0]
    r9 = v6121;

    // 0x14133e509: mov r10, qword ptr [rbp - 0x90]
    r10 = v4318;

    // 0x14133e526: mov rax, r10
    rax = v6145;

    // 0x14133e53e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5656;

    // 0x14133e550: add rax, r15
    rax = v6178;

    // 0x14133e55b: mov rax, rbx
    rax = v5688;

    // 0x14133e55e: or rax, r12
    rax = v6008;

    // 0x14133e561: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4170;

    // 0x14133e568: or rax, rdi
    rax = v6212;

    // 0x14133e56b: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4206;

    // 0x14133e572: or rax, r11
    rax = v6221;

    // 0x14133e575: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4068;

    // 0x14133e57c: or rax, rbx
    rax = v6230;

    // 0x14133e587: or rax, rcx
    rax = v6172;

    // 0x14133e58e: add rax, qword ptr [rbp - 0xc0]
    rax = v4862;

    // 0x14133e595: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4371;

    // 0x14133e59c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6062;

    // 0x14133e5b5: add rax, rsi
    rax = v6294;

    // 0x14133e5bf: mov rax, qword ptr [rbp - 0x140]
    rax = v3191;

    // 0x14133e5c6: or rax, qword ptr [rbp - 0x138]
    rax = t167;

    // 0x14133e5cd: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3258;

    // 0x14133e5d4: or rsi, rax
    rsi = t168;

    // 0x14133e5d7: or rsi, rdi
    rsi = v6332;

    // 0x14133e5da: or rsi, qword ptr [rbp - 0x20]
    rsi = t169;

    // 0x14133e5de: or rsi, rbx
    rsi = v6346;

    // 0x14133e5eb: imul rax, rsi
    rax = t170;

    // 0x14133e5f9: add rsi, rax
    rsi = t171;

    // 0x14133e5fc: imul rsi, qword ptr [rbp - 0x118]
    rsi = t172;

    // 0x14133e60b: mov rax, qword ptr [rbp - 0x78]
    rax = v4787;

    // 0x14133e60f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6155;

    // 0x14133e616: add rax, rsi
    rax = v6391;

    // 0x14133e623: add rax, rdx
    rax = v6395;

    // 0x14133e626: sub r8, rdx
    r8 = v6415;

    // 0x14133e629: add rdx, rsi
    rdx = v6393;

    // 0x14133e62c: sub r10, rdx
    r10 = v6145;

    // 0x14133e633: add rax, r8
    rax = v6423;

    // 0x14133e636: mov rcx, rax
    rcx = v6459;

    // 0x14133e639: sub r10, r8
    r10 = v6447;

    // 0x14133e63c: mov rax, rbx
    rax = v6230;

    // 0x14133e63f: or rax, r12
    rax = v6008;

    // 0x14133e646: add r10, rcx
    r10 = v6467;

    // 0x14133e65e: add rax, r13
    rax = v6511;

    // 0x14133e668: mov rax, qword ptr [rbp - 0x108]
    rax = v4497;

    // 0x14133e676: mov r13, qword ptr [rbp - 0x58]
    r13 = v5345;

    // 0x14133e693: mov r10, qword ptr [rbp - 0x28]
    r10 = v2865;

    // 0x14133e697: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4103;

    // 0x14133e6b3: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5383;

    // 0x14133e6ba: shr r12, 8
    r12 = t173;

    // 0x14133e6c8: add rdx, rcx
    rdx = v6638;

    // 0x14133e6cb: add r12, rdx
    r12 = t174;

    // 0x14133e6d7: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5431;

    // 0x14133e6e5: sub rbx, r12
    rbx = v6678;

    // 0x14133e6ec: mov esi, dword ptr [rbp - 0x30]
    rsi = t175;

    // 0x14133e6ef: and sil, byte ptr [rbp - 7]
    rsi = t176;

    // 0x14133e6f9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3452;

    // 0x14133e703: sub rcx, r12
    rcx = v6614;

    // 0x14133e706: sub rcx, rbx
    rcx = v6726;

    // 0x14133e713: add rsi, rcx
    rsi = v6742;

    // 0x14133e716: mov eax, dword ptr [rbp - 0xc]
    rax = t177;

    // 0x14133e719: and al, byte ptr [rbp - 0x2c]
    rax = t178;

    // 0x14133e71f: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3826;

    // 0x14133e728: mov rax, qword ptr [rbp - 0x18]
    rax = v5482;

    // 0x14133e72c: shr rax, 8
    rax = t179;

    // 0x14133e730: add rax, rdx
    rax = t180;

    // 0x14133e75d: add r9, rcx
    r9 = v6817;

    // 0x14133e76a: add r11, rcx
    r11 = v6827;

    // 0x14133e77e: add ecx, r14d
    rcx = t181;

    // 0x14133e788: shr r14, 8
    r14 = t182;

    // 0x14133e78c: add r14, r11
    r14 = t183;

    // 0x14133e79e: sub rdx, r9
    rdx = v6876;

    // 0x14133e7a1: mov rax, qword ptr [rbp - 0xa0]
    rax = v4123;

    // 0x14133e7ac: sub r14, r9
    r14 = v6891;

    // 0x14133e7af: sub r14, rdx
    r14 = v6932;

    // 0x14133e7b6: or rdi, rax
    rdi = v6926;

    // 0x14133e7b9: mov rax, qword ptr [rbp - 0x18]
    rax = v6782;

    // 0x14133e7bd: sub rax, r12
    rax = v6959;

    // 0x14133e7c0: sub rax, rbx
    rax = v6961;

    // 0x14133e7c3: sub rax, rsi
    rax = v6969;

    // 0x14133e7ca: mov rdi, rax
    rdi = v6985;

    // 0x14133e7d7: mov r13, qword ptr [rbp - 0x28]
    r13 = v6605;

    // 0x14133e7df: add r12, r11
    r12 = v6995;

    // 0x14133e7e2: add r12, rbx
    r12 = v6694;

    // 0x14133e7e5: add r12, rsi
    r12 = v6910;

    // 0x14133e7f2: add rax, r12
    rax = v7023;

    // 0x14133e7f5: add rax, rdi
    rax = v7025;

    // 0x14133e7f8: mov r11, rax
    r11 = v7033;

    // 0x14133e7ff: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4371;

    // 0x14133e83a: sub cl, bl
    rcx = t184;

    // 0x14133e83c: sub cl, al
    rcx = t184;

    // 0x14133e83e: mov eax, ecx
    rax = t185;

    // 0x14133e840: mul byte ptr [rbp - 2]
    rax = t186;

    // 0x14133e843: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5345;

    // 0x14133e86a: add r9, rax
    r9 = v7168;

    // 0x14133e86d: add r9, rdx
    r9 = v6928;

    // 0x14133e87a: add rax, r9
    rax = v7188;

    // 0x14133e87d: add rax, r14
    rax = v7190;

    // 0x14133e880: mov rcx, rax
    rcx = v7198;

    // 0x14133e8a4: mov rdx, rdi
    rdx = v7124;

    // 0x14133e8b7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5067;

    // 0x14133e8be: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4709;

    // 0x14133e8d5: mov rsi, rdx
    rsi = v7274;

    // 0x14133e8e9: mov r9, qword ptr [rbp - 0x88]
    r9 = v5818;

    // 0x14133e8f0: mov rsi, r9
    rsi = v7308;

    // 0x14133e8f3: sub rsi, rcx
    rsi = t187;

    // 0x14133e8f6: sub rsi, rdx
    rsi = v7312;

    // 0x14133e901: add rdx, rcx
    rdx = v7284;

    // 0x14133e904: add rsi, rdx
    rsi = v7332;

    // 0x14133e911: mov rax, rsi
    rax = v7340;

    // 0x14133e94d: mov rsi, r9
    rsi = v7308;

    // 0x14133e950: shr rsi, 0x38
    rsi = t188;

    // 0x14133e954: sub sil, cl
    rsi = t189;

    // 0x14133e959: sub sil, al
    rsi = t189;

    // 0x14133e95c: mov eax, esi
    rax = t190;

    // 0x14133e95e: mul r8b
    rax = t191;

    // 0x14133e961: add al, cl
    rax = t192;

    // 0x14133e96b: mov rax, rdx
    rax = v7394;

    // 0x14133e97a: mov rax, rdx
    rax = v7394;

    // 0x14133e9a5: mov r8, qword ptr [rbp - 0x50]
    r8 = v6188;

    // 0x14133e9a9: sub r15, r8
    r15 = v6174;

    // 0x14133e9b6: add rcx, r15
    rcx = v7532;

    // 0x14133e9c1: sub r15, rcx
    r15 = v7524;

    // 0x14133e9ce: add rdx, r15
    rdx = v7554;

    // 0x14133e9d9: sub r15, rdx
    r15 = v7546;

    // 0x14133e9e6: add rsi, r15
    rsi = v7576;

    // 0x14133e9f1: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4050;

    // 0x14133e9f8: or r9, qword ptr [rbp - 0xa0]
    r9 = v4123;

    // 0x14133e9ff: sub r15, rsi
    r15 = v7568;

    // 0x14133ea0c: add rdi, r15
    rdi = v7607;

    // 0x14133ea13: add rax, qword ptr [rbp - 0x70]
    rax = v4724;

    // 0x14133ea17: add rax, r8
    rax = v7621;

    // 0x14133ea1a: add rax, rcx
    rax = v7629;

    // 0x14133ea1d: add rax, rdx
    rax = v7637;

    // 0x14133ea20: add rax, rsi
    rax = v7645;

    // 0x14133ea23: add rax, rdi
    rax = v7653;

    // 0x14133ea3e: pop rbp
    rbp = v2057;

    // 0x1403b3f36: mov rsp, r12
    rsp = v7050;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6258;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6302;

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
    rax = v6490;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v6519;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6538;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b3f46: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x140411b6f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14202cb45: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14202cb56: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14133da6c: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14133da87: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t277;
    *(uint8_t*)0x7fff001fedee = t278;
    *(uint8_t*)0x7fff001feded = t279;
    *(uint8_t*)0x7fff001fedec = t280;
    *(uint8_t*)0x7fff001fedeb = t281;
    *(uint8_t*)0x7fff001fedea = t282;
    *(uint8_t*)0x7fff001fede9 = t283;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x14133daac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdd04d11b9f8fa099;

    // 0x14133dab2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2835;

    // 0x14133dac2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdd04d11b9f8fa09a;

    // 0x14133dae9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2865;

    // 0x14133daf0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t284;
    *(uint8_t*)0x7fff001fedbe = t285;
    *(uint8_t*)0x7fff001fedbd = t286;
    *(uint8_t*)0x7fff001fedbc = t287;
    *(uint8_t*)0x7fff001fedbb = t288;
    *(uint8_t*)0x7fff001fedba = t289;
    *(uint8_t*)0x7fff001fedb9 = t290;
    *(uint64_t*)0x7fff001fedb8 = v2912;

    // 0x14133dba0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t291;
    *(uint8_t*)0x7fff001fedce = t292;
    *(uint8_t*)0x7fff001fedcd = t293;
    *(uint8_t*)0x7fff001fedcc = t294;
    *(uint8_t*)0x7fff001fedcb = t295;
    *(uint8_t*)0x7fff001fedca = t296;
    *(uint8_t*)0x7fff001fedc9 = t297;
    *(uint64_t*)0x7fff001fedc8 = v3018;

    // 0x14133dbbf: cmp r11, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x14133dbc6: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3191;

    // 0x14133dbd0: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = t299;

    // 0x14133dbe6: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3229;

    // 0x14133dc00: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3258;

    // 0x14133dc1d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa1d6a589c65da128;

    // 0x14133dc87: mov dword ptr [rbp - 0x34], r8d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x14133dc9a: cmp rdx, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x14133dca4: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3452;

    // 0x14133dcdd: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t301;
    *(uint8_t*)0x7fff001fedae = t302;
    *(uint8_t*)0x7fff001fedad = t303;
    *(uint8_t*)0x7fff001fedac = t304;
    *(uint8_t*)0x7fff001fedab = t305;
    *(uint8_t*)0x7fff001fedaa = t306;
    *(uint8_t*)0x7fff001feda9 = t307;
    *(uint64_t*)0x7fff001feda8 = v3406;

    // 0x14133dcee: cmp r8, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x14133dcf5: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = t309;
    *(uint8_t*)0x7fff001fee29 = t309;

    // 0x14133dd25: mov ecx, r10d
    *(bytes<0>*)<sym> = t310;

    // 0x14133dd3b: cmp r8, rdx
    *(bytes<0>*)<sym> = t311;

    // 0x14133dd47: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = t312;
    *(uint32_t*)0x7fff001fee00 = t313;

    // 0x14133dd55: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3659;

    // 0x14133dd68: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6502e786908f1812;

    // 0x14133ddd8: cmp rdx, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x14133dde2: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3826;

    // 0x14133ddf6: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t315;
    *(uint8_t*)0x7fff001fede6 = t316;
    *(uint8_t*)0x7fff001fede5 = t317;
    *(uint8_t*)0x7fff001fede4 = t318;
    *(uint8_t*)0x7fff001fede3 = t319;
    *(uint8_t*)0x7fff001fede2 = t320;
    *(uint8_t*)0x7fff001fede1 = t321;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14133de1c: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t322;
    *(uint8_t*)0x7fff001fedf6 = t323;
    *(uint8_t*)0x7fff001fedf5 = t324;
    *(uint8_t*)0x7fff001fedf4 = t325;
    *(uint8_t*)0x7fff001fedf3 = t326;
    *(uint8_t*)0x7fff001fedf2 = t327;
    *(uint8_t*)0x7fff001fedf1 = t328;
    *(uint64_t*)0x7fff001fedf0 = v3798;

    // 0x14133de2a: cmp r8, rcx
    *(bytes<0>*)<sym> = t329;

    // 0x14133de30: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t330;
    *(uint8_t*)0x7fff001fee2f = t330;

    // 0x14133de5f: mov ecx, r10d
    *(bytes<0>*)<sym> = t331;

    // 0x14133de62: mov dword ptr [rbp - 0x2c], r9d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x14133de7b: cmp r8, rdx
    *(bytes<0>*)<sym> = t332;

    // 0x14133de8b: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint32_t*)0x7fff001fee24 = t334;

    // 0x14133de93: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4050;

    // 0x14133dea0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4068;

    // 0x14133dead: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x14133deb4: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4103;

    // 0x14133dec0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4123;

    // 0x14133dece: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4143;

    // 0x14133dedb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4170;

    // 0x14133deec: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14133def2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4206;

    // 0x14133df32: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v4265;

    // 0x14133df71: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4318;

    // 0x14133dfa5: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4386;

    // 0x14133dffc: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t335;
    *(uint8_t*)0x7fff001fed2e = t336;
    *(uint8_t*)0x7fff001fed2d = t337;
    *(uint8_t*)0x7fff001fed2c = t338;
    *(uint8_t*)0x7fff001fed2b = t339;
    *(uint8_t*)0x7fff001fed2a = t340;
    *(uint8_t*)0x7fff001fed29 = t341;
    *(uint64_t*)0x7fff001fed28 = v4497;

    // 0x14133e005: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133e044: cmp qword ptr [rbp - 0x70], r15
    *(bytes<0>*)<sym> = v4386;

    // 0x14133e04b: cmp r11, r15
    *(bytes<0>*)<sym> = v4428;

    // 0x14133e067: cmp rdx, r9
    *(bytes<0>*)<sym> = v4483;

    // 0x14133e06d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v4371;

    // 0x14133e07b: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t342;
    *(uint8_t*)0x7fff001fed3e = t343;
    *(uint8_t*)0x7fff001fed3d = t344;
    *(uint8_t*)0x7fff001fed3c = t345;
    *(uint8_t*)0x7fff001fed3b = t346;
    *(uint8_t*)0x7fff001fed3a = t347;
    *(uint8_t*)0x7fff001fed39 = t348;
    *(uint64_t*)0x7fff001fed38 = v4711;

    // 0x14133e089: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v4724;

    // 0x14133e094: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t349;
    *(uint8_t*)0x7fff001fed46 = t350;
    *(uint8_t*)0x7fff001fed45 = t351;
    *(uint8_t*)0x7fff001fed44 = t352;
    *(uint8_t*)0x7fff001fed43 = t353;
    *(uint8_t*)0x7fff001fed42 = t354;
    *(uint8_t*)0x7fff001fed41 = t355;
    *(uint64_t*)0x7fff001fed40 = v4737;

    // 0x14133e0c1: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xf9;
    *(uint8_t*)0x7fff001fedbe = 0xcd;
    *(uint8_t*)0x7fff001fedbd = 0x9a;
    *(uint8_t*)0x7fff001fedbc = 0x34;
    *(uint8_t*)0x7fff001fedbb = 0xdc;
    *(uint8_t*)0x7fff001fedba = 0xb2;
    *(uint8_t*)0x7fff001fedb9 = 0xd1;
    *(uint64_t*)0x7fff001fedb8 = v4787;

    // 0x14133e0cf: mov qword ptr [rax + rdi], r12
    *(uint8_t*)0x7fff001ff00f = 0xf9;
    *(uint8_t*)0x7fff001ff00e = 0xcd;
    *(uint8_t*)0x7fff001ff00d = 0x9a;
    *(uint8_t*)0x7fff001ff00c = 0x34;
    *(uint8_t*)0x7fff001ff00b = 0xdc;
    *(uint8_t*)0x7fff001ff00a = 0xb2;
    *(uint8_t*)0x7fff001ff009 = 0xd1;
    *(uint64_t*)0x7fff001ff008 = v4787;

    // 0x14133e16a: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4862;

    // 0x14133e1b0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x72;
    *(uint8_t*)0x7fff001fed36 = 0xd3;
    *(uint8_t*)0x7fff001fed35 = 0x95;
    *(uint8_t*)0x7fff001fed34 = 0xb7;
    *(uint8_t*)0x7fff001fed33 = 0x1e;
    *(uint8_t*)0x7fff001fed32 = 0x50;
    *(uint8_t*)0x7fff001fed31 = 0xd5;
    *(uint64_t*)0x7fff001fed30 = v5067;

    // 0x14133e1cc: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14133e20b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x737276a1d6e90e2f;

    // 0x14133e243: mov ebx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t299;

    // 0x14133e264: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x29;
    *(uint8_t*)0x7fff001fedce = 0x43;
    *(uint8_t*)0x7fff001fedcd = 0x8;
    *(uint8_t*)0x7fff001fedcc = 0xf2;
    *(uint8_t*)0x7fff001fedcb = 0x5f;
    *(uint8_t*)0x7fff001fedca = 0x88;
    *(uint8_t*)0x7fff001fedc9 = 0xd9;
    *(uint64_t*)0x7fff001fedc8 = v5278;

    // 0x14133e275: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xd;
    *(uint8_t*)0x7fff001fedd6 = 0xca;
    *(uint8_t*)0x7fff001fedd5 = 0x4;
    *(uint8_t*)0x7fff001fedd4 = 0x1b;
    *(uint8_t*)0x7fff001fedd3 = 0xaa;
    *(uint8_t*)0x7fff001fedd2 = 0xd6;
    *(uint8_t*)0x7fff001fedd1 = 0x59;
    *(uint64_t*)0x7fff001fedd0 = v5298;

    // 0x14133e298: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5345;

    // 0x14133e2ac: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xa9;
    *(uint8_t*)0x7fff001fed7e = 0x75;
    *(uint8_t*)0x7fff001fed7d = 0x66;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0xf0;
    *(uint8_t*)0x7fff001fed7a = 0x58;
    *(uint8_t*)0x7fff001fed79 = 0xb1;
    *(uint64_t*)0x7fff001fed78 = v4709;

    // 0x14133e2b9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v5383;

    // 0x14133e2c4: add eax, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x14133e2c9: mov esi, eax
    *(bytes<0>*)<sym> = t364;

    // 0x14133e2de: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x9b;
    *(uint8_t*)0x7fff001fed56 = 0xf7;
    *(uint8_t*)0x7fff001fed55 = 0x1c;
    *(uint8_t*)0x7fff001fed54 = 0x36;
    *(uint8_t*)0x7fff001fed53 = 0x41;
    *(uint8_t*)0x7fff001fed52 = 0x4;
    *(uint8_t*)0x7fff001fed51 = 0x7e;
    *(uint64_t*)0x7fff001fed50 = v5431;

    // 0x14133e303: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t365;
    *(uint8_t*)0x7fff001fee1e = t366;
    *(uint8_t*)0x7fff001fee1d = t367;
    *(uint8_t*)0x7fff001fee1c = t368;
    *(uint8_t*)0x7fff001fee1b = t369;
    *(uint8_t*)0x7fff001fee1a = t370;
    *(uint8_t*)0x7fff001fee19 = t371;
    *(uint64_t*)0x7fff001fee18 = v5482;

    // 0x14133e307: mov ecx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t334;

    // 0x14133e30d: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint32_t*)0x7fff001fee24 = t373;

    // 0x14133e316: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14133e31c: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14133e320: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14133e32e: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14133e337: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14133e33a: mov r9d, eax
    *(bytes<0>*)<sym> = t374;

    // 0x14133e340: add r8d, r11d
    *(bytes<0>*)<sym> = t375;

    // 0x14133e34d: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14133e353: mov eax, r8d
    *(bytes<0>*)<sym> = t376;

    // 0x14133e359: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14133e360: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5656;

    // 0x14133e3fe: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t377;
    *(uint8_t*)0x7fff001fedae = t378;
    *(uint8_t*)0x7fff001fedad = t379;
    *(uint8_t*)0x7fff001fedac = t380;
    *(uint8_t*)0x7fff001fedab = t381;
    *(uint8_t*)0x7fff001fedaa = t382;
    *(uint8_t*)0x7fff001feda9 = t383;
    *(uint64_t*)0x7fff001feda8 = v5818;

    // 0x14133e45e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xa9;
    *(uint8_t*)0x7fff001fedb6 = 0x75;
    *(uint8_t*)0x7fff001fedb5 = 0x66;
    *(uint8_t*)0x7fff001fedb4 = 0x65;
    *(uint8_t*)0x7fff001fedb3 = 0x30;
    *(uint8_t*)0x7fff001fedb2 = 0x58;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v5937;

    // 0x14133e4c1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x58;
    *(uint8_t*)0x7fff001fedf6 = 0x4e;
    *(uint8_t*)0x7fff001fedf5 = 0xb9;
    *(uint8_t*)0x7fff001fedf4 = 0x8f;
    *(uint8_t*)0x7fff001fedf3 = 0x1d;
    *(uint8_t*)0x7fff001fedf2 = 0x66;
    *(uint8_t*)0x7fff001fedf1 = 0xc7;
    *(uint64_t*)0x7fff001fedf0 = v6062;

    // 0x14133e52d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6155;

    // 0x14133e557: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6188;

    // 0x14133e5a0: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = 0x58;
    *(uint8_t*)0x7fff001fee46 = 0x4e;
    *(uint8_t*)0x7fff001fee45 = 0xb9;
    *(uint8_t*)0x7fff001fee44 = 0x8f;
    *(uint8_t*)0x7fff001fee43 = 0x1d;
    *(uint8_t*)0x7fff001fee42 = 0x66;
    *(uint8_t*)0x7fff001fee41 = 0xc7;
    *(uint64_t*)0x7fff001fee40 = v6268;

    // 0x14133e5a3: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6258;

    // 0x14133e5b8: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0xf9;
    *(uint8_t*)0x7fff001feece = 0xcd;
    *(uint8_t*)0x7fff001feecd = 0x9a;
    *(uint8_t*)0x7fff001feecc = 0x34;
    *(uint8_t*)0x7fff001feecb = 0xdc;
    *(uint8_t*)0x7fff001feeca = 0xb2;
    *(uint8_t*)0x7fff001feec9 = 0xd1;
    *(uint64_t*)0x7fff001feec8 = v6302;

    // 0x14133e604: mov qword ptr [r9 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t384;
    *(uint8_t*)0x7fff001feeee = t385;
    *(uint8_t*)0x7fff001feeed = t386;
    *(uint8_t*)0x7fff001feeec = t387;
    *(uint8_t*)0x7fff001feeeb = t388;
    *(uint8_t*)0x7fff001feeea = t389;
    *(uint8_t*)0x7fff001feee9 = t390;
    *(uint64_t*)0x7fff001feee8 = v6376;

    // 0x14133e649: mov qword ptr [r9 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0xf9;
    *(uint8_t*)0x7fff001fef36 = 0xcd;
    *(uint8_t*)0x7fff001fef35 = 0x9a;
    *(uint8_t*)0x7fff001fef34 = 0x34;
    *(uint8_t*)0x7fff001fef33 = 0xdc;
    *(uint8_t*)0x7fff001fef32 = 0xb2;
    *(uint8_t*)0x7fff001fef31 = 0xd1;
    *(uint64_t*)0x7fff001fef30 = v6490;

    // 0x14133e661: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x72;
    *(uint8_t*)0x7fff001fef96 = 0x1d;
    *(uint8_t*)0x7fff001fef95 = 0xaf;
    *(uint8_t*)0x7fff001fef94 = 0x9d;
    *(uint8_t*)0x7fff001fef93 = 0x88;
    *(uint8_t*)0x7fff001fef92 = 0xcc;
    *(uint8_t*)0x7fff001fef91 = 0xd7;
    *(uint64_t*)0x7fff001fef90 = v6519;

    // 0x14133e66f: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t391;
    *(uint8_t*)0x7fff001fef9e = t392;
    *(uint8_t*)0x7fff001fef9d = t393;
    *(uint8_t*)0x7fff001fef9c = t394;
    *(uint8_t*)0x7fff001fef9b = t395;
    *(uint8_t*)0x7fff001fef9a = t396;
    *(uint8_t*)0x7fff001fef99 = t397;
    *(uint64_t*)0x7fff001fef98 = v6538;

    // 0x14133e6af: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6605;

    // 0x14133e6ec: mov esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t313;

    // 0x14133e716: mov eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t373;

    // 0x14133e733: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v6782;

    // 0x14133e774: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0xc;

    // 0x14133e77e: add ecx, r14d
    *(bytes<0>*)<sym> = t405;

    // 0x14133e78f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6719;

    // 0x14133e806: mov byte ptr [r12 + 0x19f], r11b
    *(uint8_t*)0x7fff001fefdf = 0xf7;

    // 0x14133e80e: mov dword ptr [r12 + 0x199], eax
    *(uint8_t*)0x7fff001fefdc = 0x44;
    *(uint8_t*)0x7fff001fefdb = 0xd5;
    *(uint8_t*)0x7fff001fefda = 0xa3;
    *(uint8_t*)0x7fff001fefd9 = 0x53;
    *(uint32_t*)0x7fff001fefd9 = 0x44d5a353;

    // 0x14133e81a: mov word ptr [r12 + 0x19d], ax
    *(uint8_t*)0x7fff001fefde = 0x8a;
    *(uint8_t*)0x7fff001fefdd = 0xf;
    *(uint16_t*)0x7fff001fefdd = 0x8a0f;

    // 0x14133e83e: mov eax, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x14133e854: mov byte ptr [r12 + 0x1a0], cl
    *(uint8_t*)0x7fff001fefe0 = 0xca;

    // 0x14133e887: mov byte ptr [r12 + 0x1a7], cl
    *(uint8_t*)0x7fff001fefe7 = 0x59;

    // 0x14133e88f: mov dword ptr [r12 + 0x1a1], eax
    *(uint8_t*)0x7fff001fefe4 = 0x5b;
    *(uint8_t*)0x7fff001fefe3 = 0x39;
    *(uint8_t*)0x7fff001fefe2 = 0x33;
    *(uint8_t*)0x7fff001fefe1 = 0x85;
    *(uint32_t*)0x7fff001fefe1 = 0x5b393385;

    // 0x14133e89b: mov word ptr [r12 + 0x1a5], ax
    *(uint8_t*)0x7fff001fefe6 = 0x2e;
    *(uint8_t*)0x7fff001fefe5 = 0x58;
    *(uint16_t*)0x7fff001fefe5 = 0x2e58;

    // 0x14133e909: mov byte ptr [r12 + 0x1a8], al
    *(uint8_t*)0x7fff001fefe8 = 0x1b;

    // 0x14133e918: mov byte ptr [r12 + 0x1af], al
    *(uint8_t*)0x7fff001fefef = 0x74;

    // 0x14133e920: mov dword ptr [r12 + 0x1a9], esi
    *(uint8_t*)0x7fff001fefec = 0xdc;
    *(uint8_t*)0x7fff001fefeb = 0xc2;
    *(uint8_t*)0x7fff001fefea = 0x96;
    *(uint8_t*)0x7fff001fefe9 = 0xfb;
    *(uint32_t*)0x7fff001fefe9 = 0xdcc296fb;

    // 0x14133e92c: mov word ptr [r12 + 0x1ad], si
    *(uint8_t*)0x7fff001fefee = 0x3f;
    *(uint8_t*)0x7fff001fefed = 0xd3;
    *(uint16_t*)0x7fff001fefed = 0x3fd3;

    // 0x14133e95c: mov eax, esi
    *(bytes<0>*)<sym> = t407;

    // 0x14133e963: mov byte ptr [r12 + 0x1b0], al
    *(uint8_t*)0x7fff001feff0 = 0xd9;

    // 0x14133e972: mov byte ptr [r12 + 0x1b7], al
    *(uint8_t*)0x7fff001feff7 = 0xec;

    // 0x14133e981: mov word ptr [r12 + 0x1b5], dx
    *(uint8_t*)0x7fff001feff6 = 0x1b;
    *(uint8_t*)0x7fff001feff5 = 0x74;
    *(uint16_t*)0x7fff001feff5 = 0x1b74;

    // 0x14133e98e: mov dword ptr [r12 + 0x1b1], eax
    *(uint8_t*)0x7fff001feff4 = 0x39;
    *(uint8_t*)0x7fff001feff3 = 0xea;
    *(uint8_t*)0x7fff001feff2 = 0xd4;
    *(uint8_t*)0x7fff001feff1 = 0x4b;
    *(uint32_t*)0x7fff001feff1 = 0x39ead44b;

    // 0x1403b3f39: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x1403b3f3e;

    // 0x1403b3f46: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3f4a;

    // 0xf9cd9a34dcb2e83c: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = 0x2c;
```
