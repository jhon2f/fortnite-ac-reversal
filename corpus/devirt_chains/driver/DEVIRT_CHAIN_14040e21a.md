# Devirtualized pseudocode — chain driver_14040e21a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e21a` |
| seed | `0x6161b168b1f0f04e` |
| insns_emulated | `1204` |
| expected_insns | `1073` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1081 |
| raw mem_writes | 1238 |
| stmts after lifting | 2319 |
| constant-only writes before fold | 1419 |
| constant-only writes after fold  | 1419 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 773 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2835 & v2833)
    t2 = (0xd4 + v2805)
    t3 = (v2844 & v2833)
    t4 = (v2853 >> 0x22)
    t5 = zext<?>(v2870)
    t6 = (v2871 << 0x22)
    t7 = (v2879 | v2846)
    t8 = (v2904 - v2886)
    t9 = (v3013 - v2886)
   t10 = (v3206 - v3130)
   t11 = (v3208 + v2902)
   t12 = (v3227 - v3199)
   t13 = (v3208 + v3015)
   t14 = (v3241 - v3199)
   t15 = (v3199 + v3130)
   t16 = (v3408 - v3015)
   t17 = (v3501 - v3534)
   t18 = (v3526 + v3538)
   t19 = (v3556 + v3534)
   t20 = (v3560 + v2795)
   t21 = (v3568 + 0xfffffffffffffee0)
   t22 = -(v3560)
   t23 = (v3925 ^ v3921)
   t24 = (v3927 * v3921)
   t25 = (v3938 >> 0x3c)
   t26 = (v3947 >> 0x20)
   t27 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t28 = (v3956 ^ v3934)
   t29 = (v3970 ^ v3974)
   t30 = (v3976 * v3974)
   t31 = (v3987 >> 0x3c)
   t32 = (v3996 >> 0x20)
   t33 = (v3998 >> (zext<64>(extract<7:0>(v3989)) & 0x3f))
   t34 = (v3963 * v3921)
   t35 = (v4005 ^ v3983)
   t36 = (v4016 * v3974)
   t37 = (v4023 ^ v4012)
   t38 = (v4034 ^ v4036)
   t39 = (v4038 * v4036)
   t40 = (v4049 >> 0x3c)
   t41 = (v4058 >> 0x20)
   t42 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t43 = (v4074 + v4027)
   t44 = (v4067 ^ v4045)
   t45 = (v4084 * v4036)
   t46 = (v4091 ^ v4012)
   t47 = (v4102 ^ v4095)
   t48 = (v4111 ^ v4113)
   t49 = (v4115 * v4113)
   t50 = (v4126 >> 0x3c)
   t51 = (v4135 >> 0x20)
   t52 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t53 = (v4144 ^ v4122)
   t54 = (v4151 * v4113)
   t55 = (v4158 ^ v4012)
   t56 = (v4169 ^ v4162)
   t57 = (v4171 | v4104)
   t58 = concat(0x0, ((v4207 == 1) ? 0x1 : 0x0))
   t59 = (v4211 ^ v4213)
   t60 = (v4215 * v4213)
   t61 = (v4226 >> 0x3c)
   t62 = (v4235 >> 0x20)
   t63 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t64 = (v4244 ^ v4222)
   t65 = (v4251 * v4213)
   t66 = (v4258 ^ v4012)
   t67 = concat(0x0, ((v4284 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4288)
   t69 = (v4289 * v4076)
   t70 = (v4531 - v4338)
   t71 = (v4541 + v4338)
   t72 = (v4748 - v4740)
   t73 = (v4800 + v4750)
   t74 = (v5138 - v5103)
   t75 = (v5103 + v5148)
   t76 = (v5167 - v5165)
   t77 = (v5189 - v5181)
   t78 = (v5203 ^ v5199)
   t79 = (v5205 * v5199)
   t80 = (v5216 >> 0x3c)
   t81 = (v5225 >> 0x20)
   t82 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t83 = (v5243 ^ v5241)
   t84 = (v5245 * v5241)
   t85 = (v5256 >> 0x3c)
   t86 = (v5265 >> 0x20)
   t87 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
   t88 = (v5234 ^ v5212)
   t89 = (v5281 * v5199)
   t90 = (v5274 ^ v5252)
   t91 = (v5292 * v5241)
   t92 = (v5288 ^ v5299)
   t93 = (v5310 ^ v5303)
   t94 = (v5321 ^ v5319)
   t95 = (v5323 * v5319)
   t96 = (v5334 >> 0x3c)
   t97 = (v5343 >> 0x20)
   t98 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t99 = (v5352 ^ v5330)
  t100 = (v5359 * v5319)
  t101 = (v5366 ^ v5299)
  t102 = (v5377 ^ v5370)
  t103 = (v5388 ^ v5386)
  t104 = (v5390 * v5386)
  t105 = (v5401 >> 0x3c)
  t106 = (v5410 >> 0x20)
  t107 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t108 = (v5379 | v5312)
  t109 = (v5419 ^ v5397)
  t110 = (v5433 * v5386)
  t111 = (v5440 ^ v5299)
  t112 = (v5451 ^ v5444)
  t113 = (v5453 | v5426)
  t114 = concat(0x0, ((v5502 == 1) ? 0x1 : 0x0))
  t115 = (v5510 ^ v5508)
  t116 = (v5512 * v5508)
  t117 = (v5523 >> 0x3c)
  t118 = (v5532 >> 0x20)
  t119 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
  t120 = (v5541 ^ v5519)
  t121 = (v5555 * v5508)
  t122 = (v5562 ^ v5299)
  t123 = (v5566 - v5103)
  t124 = (v5573 - v5148)
  t125 = (v5605 + v5597)
  t126 = (v5103 + v3048)
  t127 = (v5615 + v5148)
  t128 = (v5647 + v5639)
  t129 = (v5693 - v5691)
  t130 = -(v5773)
  t131 = (v5695 - v5787)
  t132 = (v5813 - v5773)
  t133 = (v5828 - v5783)
  t134 = (v5844 + v5836)
  t135 = (v5783 + v5773)
  t136 = (v5943 - v5925)
  t137 = (v5945 + v5953)
  t138 = (v6847 & v6849)
  t139 = (v6837 & v6849)
  t140 = (v6826 >> 0x22)
  t141 = zext<?>(v6881)
  t142 = zext<?>(v6897)
  t143 = zext<?>(v6921)
  t144 = (v6922 << 0x22)
  t145 = (v6944 - v6937)
  t146 = (v7108 - v7106)
  t147 = (v7110 - v7099)
  t148 = (v7128 + v7126)
  t149 = concat(extract<63:8>(v7126), 0x8a)
  t150 = concat(extract<63:8>(v7126), 0x8b)
  t151 = (v7167 + v7106)
  t152 = (v7169 + v7099)
  t153 = (v7177 - v7210)
  t154 = (v7227 + v7210)
  t155 = (v7163 + v7179)
  t156 = concat(extract<63:8>(v7745), 0x1)
  t157 = (v7840 - v7830)
  t158 = zext<?>(v7873)
  t159 = (v7876 - v7874)
  t160 = -(v7892)
  t161 = (v7910 - v7906)
  t162 = (v7179 - v7874)
  t163 = (v7950 - v7906)
  t164 = (v7906 + v7892)
  t165 = (v8252 + v7693)
  t166 = (v8268 + v8260)
  t167 = (v8440 << 0x30)
  t168 = (v8495 | v8334)
  t169 = extract<127:64>(zext<?>(v8615))
  t170 = extract<63:0>(bvudiv(concat(v8728, v8727), 0x0))
  t171 = extract<63:0>(bvurem(concat(v8728, v8727), 0x0))
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2050)
  t180 = extract<55:48>(v2050)
  t181 = extract<47:40>(v2050)
  t182 = extract<39:32>(v2050)
  t183 = extract<31:24>(v2050)
  t184 = extract<23:16>(v2050)
  t185 = extract<15:8>(v2050)
  t186 = extract<63:56>(v2054)
  t187 = extract<55:48>(v2054)
  t188 = extract<47:40>(v2054)
  t189 = extract<39:32>(v2054)
  t190 = extract<31:24>(v2054)
  t191 = extract<23:16>(v2054)
  t192 = extract<15:8>(v2054)
  t193 = extract<63:56>(v2058)
  t194 = extract<55:48>(v2058)
  t195 = extract<47:40>(v2058)
  t196 = extract<39:32>(v2058)
  t197 = extract<31:24>(v2058)
  t198 = extract<23:16>(v2058)
  t199 = extract<15:8>(v2058)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2051)
  t208 = extract<55:48>(v2051)
  t209 = extract<47:40>(v2051)
  t210 = extract<39:32>(v2051)
  t211 = extract<31:24>(v2051)
  t212 = extract<23:16>(v2051)
  t213 = extract<15:8>(v2051)
  t214 = extract<63:56>(v2053)
  t215 = extract<55:48>(v2053)
  t216 = extract<47:40>(v2053)
  t217 = extract<39:32>(v2053)
  t218 = extract<31:24>(v2053)
  t219 = extract<23:16>(v2053)
  t220 = extract<15:8>(v2053)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2403)
  t236 = extract<55:48>(v2403)
  t237 = extract<47:40>(v2403)
  t238 = extract<39:32>(v2403)
  t239 = extract<31:24>(v2403)
  t240 = extract<23:16>(v2403)
  t241 = extract<15:8>(v2403)
  t242 = extract<63:56>(v2059)
  t243 = extract<55:48>(v2059)
  t244 = extract<47:40>(v2059)
  t245 = extract<39:32>(v2059)
  t246 = extract<31:24>(v2059)
  t247 = extract<23:16>(v2059)
  t248 = extract<15:8>(v2059)
  t249 = extract<63:56>(v2049)
  t250 = extract<55:48>(v2049)
  t251 = extract<47:40>(v2049)
  t252 = extract<39:32>(v2049)
  t253 = extract<31:24>(v2049)
  t254 = extract<23:16>(v2049)
  t255 = extract<15:8>(v2049)
  t256 = extract<63:56>(v2805)
  t257 = extract<55:48>(v2805)
  t258 = extract<47:40>(v2805)
  t259 = extract<39:32>(v2805)
  t260 = extract<31:24>(v2805)
  t261 = extract<23:16>(v2805)
  t262 = extract<15:8>(v2805)
  t263 = (v2846 - v2837)
  t264 = (extract<31:0>(v2855) + zext<?>(v2864))
  t265 = extract<63:56>(v3061)
  t266 = extract<55:48>(v3061)
  t267 = extract<47:40>(v3061)
  t268 = extract<39:32>(v3061)
  t269 = extract<31:24>(v3061)
  t270 = extract<23:16>(v3061)
  t271 = extract<15:8>(v3061)
  t272 = extract<63:56>(v3074)
  t273 = extract<55:48>(v3074)
  t274 = extract<47:40>(v3074)
  t275 = extract<39:32>(v3074)
  t276 = extract<31:24>(v3074)
  t277 = extract<23:16>(v3074)
  t278 = extract<15:8>(v3074)
  t279 = extract<63:56>(v3087)
  t280 = extract<55:48>(v3087)
  t281 = extract<47:40>(v3087)
  t282 = extract<39:32>(v3087)
  t283 = extract<31:24>(v3087)
  t284 = extract<23:16>(v3087)
  t285 = extract<15:8>(v3087)
  t286 = extract<63:56>(v3104)
  t287 = extract<55:48>(v3104)
  t288 = extract<47:40>(v3104)
  t289 = extract<39:32>(v3104)
  t290 = extract<31:24>(v3104)
  t291 = extract<23:16>(v3104)
  t292 = extract<15:8>(v3104)
  t293 = extract<63:56>(v3117)
  t294 = extract<55:48>(v3117)
  t295 = extract<47:40>(v3117)
  t296 = extract<39:32>(v3117)
  t297 = extract<31:24>(v3117)
  t298 = extract<23:16>(v3117)
  t299 = extract<15:8>(v3117)
  t300 = extract<63:56>(v3132)
  t301 = extract<55:48>(v3132)
  t302 = extract<47:40>(v3132)
  t303 = extract<39:32>(v3132)
  t304 = extract<31:24>(v3132)
  t305 = extract<23:16>(v3132)
  t306 = extract<15:8>(v3132)
  t307 = extract<63:56>(v3145)
  t308 = extract<55:48>(v3145)
  t309 = extract<47:40>(v3145)
  t310 = extract<39:32>(v3145)
  t311 = extract<31:24>(v3145)
  t312 = extract<23:16>(v3145)
  t313 = extract<15:8>(v3145)
  t314 = extract<63:56>(v3158)
  t315 = extract<55:48>(v3158)
  t316 = extract<47:40>(v3158)
  t317 = extract<39:32>(v3158)
  t318 = extract<31:24>(v3158)
  t319 = extract<23:16>(v3158)
  t320 = extract<15:8>(v3158)
  t321 = extract<63:56>(v3130)
  t322 = extract<55:48>(v3130)
  t323 = extract<47:40>(v3130)
  t324 = extract<39:32>(v3130)
  t325 = extract<31:24>(v3130)
  t326 = extract<23:16>(v3130)
  t327 = extract<15:8>(v3130)
  t328 = (v4262 - v4269)
  t329 = (extract<31:0>(v4286) & extract<31:0>(v4209))
  t330 = extract<63:56>(v5672)
  t331 = extract<55:48>(v5672)
  t332 = extract<47:40>(v5672)
  t333 = extract<39:32>(v5672)
  t334 = extract<31:24>(v5672)
  t335 = extract<23:16>(v5672)
  t336 = extract<15:8>(v5672)
  t337 = extract<63:56>(v5904)
  t338 = extract<55:48>(v5904)
  t339 = extract<47:40>(v5904)
  t340 = extract<39:32>(v5904)
  t341 = extract<31:24>(v5904)
  t342 = extract<23:16>(v5904)
  t343 = extract<15:8>(v5904)
  t344 = extract<63:56>(v5955)
  t345 = extract<55:48>(v5955)
  t346 = extract<47:40>(v5955)
  t347 = extract<39:32>(v5955)
  t348 = extract<31:24>(v5955)
  t349 = extract<23:16>(v5955)
  t350 = extract<15:8>(v5955)
  t351 = extract<31:0>(v6872)
  t352 = (v6858 - v6851)
  t353 = (extract<31:0>(v6872) + zext<?>(v6891))
  t354 = (v6897 - (v6881 + zext<?>(v6915)))
  t355 = extract<63:56>(v6958)
  t356 = extract<55:48>(v6958)
  t357 = extract<47:40>(v6958)
  t358 = extract<39:32>(v6958)
  t359 = extract<31:24>(v6958)
  t360 = extract<23:16>(v6958)
  t361 = extract<15:8>(v6958)
  t362 = extract<63:56>(v7693)
  t363 = extract<55:48>(v7693)
  t364 = extract<47:40>(v7693)
  t365 = extract<39:32>(v7693)
  t366 = extract<31:24>(v7693)
  t367 = extract<23:16>(v7693)
  t368 = extract<15:8>(v7693)
  t369 = extract<63:56>(v7706)
  t370 = extract<55:48>(v7706)
  t371 = extract<47:40>(v7706)
  t372 = extract<39:32>(v7706)
  t373 = extract<31:24>(v7706)
  t374 = extract<23:16>(v7706)
  t375 = extract<15:8>(v7706)
  t376 = extract<63:56>(v7745)
  t377 = extract<55:48>(v7745)
  t378 = extract<47:40>(v7745)
  t379 = extract<39:32>(v7745)
  t380 = extract<31:24>(v7745)
  t381 = extract<23:16>(v7745)
  t382 = extract<15:8>(v7745)
  t383 = extract<63:56>(v7277)
  t384 = extract<55:48>(v7277)
  t385 = extract<47:40>(v7277)
  t386 = extract<39:32>(v7277)
  t387 = extract<31:24>(v7277)
  t388 = extract<23:16>(v7277)
  t389 = extract<15:8>(v7277)
  t390 = extract<63:56>(v7231)
  t391 = extract<55:48>(v7231)
  t392 = extract<47:40>(v7231)
  t393 = extract<39:32>(v7231)
  t394 = extract<31:24>(v7231)
  t395 = extract<23:16>(v7231)
  t396 = extract<15:8>(v7231)
  t397 = extract<31:0>(v7838)
  t398 = extract<63:56>(v8018)
  t399 = extract<55:48>(v8018)
  t400 = extract<47:40>(v8018)
  t401 = extract<39:32>(v8018)
  t402 = extract<31:24>(v8018)
  t403 = extract<23:16>(v8018)
  t404 = extract<15:8>(v8018)
  t405 = extract<63:56>(v8324)
  t406 = extract<55:48>(v8324)
  t407 = extract<47:40>(v8324)
  t408 = extract<39:32>(v8324)
  t409 = extract<31:24>(v8324)
  t410 = extract<23:16>(v8324)
  t411 = extract<15:8>(v8324)
  t412 = extract<63:56>(v8356)
  t413 = extract<55:48>(v8356)
  t414 = extract<47:40>(v8356)
  t415 = extract<39:32>(v8356)
  t416 = extract<31:24>(v8356)
  t417 = extract<23:16>(v8356)
  t418 = extract<15:8>(v8356)
  t419 = extract<63:56>(v8475)
  t420 = extract<55:48>(v8475)
  t421 = extract<47:40>(v8475)
  t422 = extract<39:32>(v8475)
  t423 = extract<31:24>(v8475)
  t424 = extract<23:16>(v8475)
  t425 = extract<15:8>(v8475)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ef9303: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412eb9ef: mov rbp, rsp
    rbp = v2783;

    // 0x1412eb9f9: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1412eba05: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1412eba11: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1412eba23: mov rcx, rsi
    rcx = v2805;

    // 0x1412eba26: and rcx, rax
    rcx = t1;

    // 0x1412eba29: lea rdx, [rsi + 0xd4]
    rdx = t2;

    // 0x1412eba30: and rdx, rax
    rdx = t3;

    // 0x1412eba33: mov rax, rsi
    rax = v2805;

    // 0x1412eba36: shr rax, 0x22
    rax = t4;

    // 0x1412eba3d: adc eax, 0
    rax = t5;

    // 0x1412eba40: shl rax, 0x22
    rax = t6;

    // 0x1412eba44: or rax, rdx
    rax = t7;

    // 0x1412eba55: mov rdx, rcx
    rdx = v2902;

    // 0x1412eba58: sub rdx, rax
    rdx = t8;

    // 0x1412ebab9: mov rdi, r8
    rdi = v3011;

    // 0x1412ebabc: mov r13, r8
    r13 = v3011;

    // 0x1412ebabf: sub rdi, rax
    rdi = t9;

    // 0x1412ebac2: lea r8, [rdx + rax]
    r8 = v2886;

    // 0x1412ebac6: sub rdi, rdx
    rdi = v3017;

    // 0x1412ebac9: mov rdx, rsi
    rdx = v2998;

    // 0x1412ebacc: or rdx, r14
    rdx = v2949;

    // 0x1412ebad3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412ebade: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412ebae7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412ebaf0: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1412ebaf9: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1412ebb01: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1412ebb09: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1412ebb18: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x1412ebb27: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1412ebb2f: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1412ebb3e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1412ebb4d: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1412ebb5c: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x1412ebb8d: sub r8, rax
    r8 = t10;

    // 0x1412ebb97: lea r10, [r8 + rcx]
    r10 = t11;

    // 0x1412ebb9b: sub r10, rdi
    r10 = t12;

    // 0x1412ebba2: add r8, r13
    r8 = t13;

    // 0x1412ebba5: sub r8, rdi
    r8 = t14;

    // 0x1412ebba8: sub r8, r10
    r8 = v3249;

    // 0x1412ebbab: add rdi, rax
    rdi = t15;

    // 0x1412ebbae: add rdi, r10
    rdi = v3265;

    // 0x1412ebbb5: add rdi, r8
    rdi = v3273;

    // 0x1412ebbf8: sub r8, r10
    r8 = v3349;

    // 0x1412ebc02: add rdi, r10
    rdi = v3369;

    // 0x1412ebc05: add rdi, r8
    rdi = v3377;

    // 0x1412ebc1d: mov rdx, r15
    rdx = v3117;

    // 0x1412ebc20: mov rax, r13
    rax = v3015;

    // 0x1412ebc23: sub rdx, r13
    rdx = t16;

    // 0x1412ebc68: mov rcx, rbx
    rcx = v3102;

    // 0x1412ebc8a: add rdi, r10
    rdi = v3524;

    // 0x1412ebc8d: imul rdx, r13
    rdx = v3412;

    // 0x1412ebc91: sub rcx, rdx
    rcx = t17;

    // 0x1412ebc94: add rdi, rcx
    rdi = t18;

    // 0x1412ebc97: mov r8, qword ptr [rbp - 0x18]
    r8 = v2968;

    // 0x1412ebc9b: imul rdi, r8
    rdi = v3546;

    // 0x1412ebc9f: add rdi, rdx
    rdi = t19;

    // 0x1412ebca2: lea rcx, [rdi + rbp]
    rcx = t20;

    // 0x1412ebca6: add rcx, -0x120
    rcx = t21;

    // 0x1412ebcad: neg rdi
    rdi = t22;

    // 0x1412ebcb8: mov rcx, rsi
    rcx = v3100;

    // 0x1412ebd05: imul rdi, r13
    rdi = v3621;

    // 0x1412ebd0c: mov rsi, rax
    rsi = v3684;

    // 0x1412ebd20: add rax, r10
    rax = v3706;

    // 0x1412ebd39: imul rax, r8
    rax = v3724;

    // 0x1412ebd72: mov rax, rbx
    rax = v3102;

    // 0x1412ebd7c: sub rax, r15
    rax = v3820;

    // 0x1412ebd92: imul rcx, r8
    rcx = v3841;

    // 0x1412ebda6: add rcx, r15
    rcx = v3866;

    // 0x1412ebdad: mov rdx, r14
    rdx = v2949;

    // 0x1412ebdb4: add r11, rcx
    r11 = v3888;

    // 0x1412ebdc1: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3132;

    // 0x1412ebdc8: mov r10, r14
    r10 = v3923;

    // 0x1412ebdcb: xor r10, rdi
    r10 = t23;

    // 0x1412ebdce: imul r10, rdi
    r10 = t24;

    // 0x1412ebdd2: mov rcx, r10
    rcx = v3934;

    // 0x1412ebdd5: shr rcx, 0x3c
    rcx = t25;

    // 0x1412ebdd9: mov rax, r10
    rax = v3934;

    // 0x1412ebddc: shr rax, 0x20
    rax = t26;

    // 0x1412ebde0: shr rax, cl
    rax = t27;

    // 0x1412ebde3: xor rax, r10
    rax = t28;

    // 0x1412ebde6: mov rbx, r14
    rbx = v3923;

    // 0x1412ebde9: mov rsi, r14
    rsi = v3923;

    // 0x1412ebdf6: xor rbx, r14
    rbx = t29;

    // 0x1412ebdf9: imul rbx, r14
    rbx = t30;

    // 0x1412ebdfd: mov rcx, rbx
    rcx = v3983;

    // 0x1412ebe00: shr rcx, 0x3c
    rcx = t31;

    // 0x1412ebe04: mov r10, rbx
    r10 = v3983;

    // 0x1412ebe07: shr r10, 0x20
    r10 = t32;

    // 0x1412ebe0b: shr r10, cl
    r10 = t33;

    // 0x1412ebe0e: imul rax, rdi
    rax = t34;

    // 0x1412ebe12: xor r10, rbx
    r10 = t35;

    // 0x1412ebe15: imul r10, r14
    r10 = t36;

    // 0x1412ebe19: xor r10, rax
    r10 = t37;

    // 0x1412ebe1c: mov rbx, rsi
    rbx = v3972;

    // 0x1412ebe29: xor rbx, r14
    rbx = t38;

    // 0x1412ebe2c: imul rbx, r14
    rbx = t39;

    // 0x1412ebe30: mov rcx, rbx
    rcx = v4045;

    // 0x1412ebe33: shr rcx, 0x3c
    rcx = t40;

    // 0x1412ebe37: mov r15, rbx
    r15 = v4045;

    // 0x1412ebe3a: shr r15, 0x20
    r15 = t41;

    // 0x1412ebe3e: shr r15, cl
    r15 = t42;

    // 0x1412ebe4b: add rdi, r10
    rdi = t43;

    // 0x1412ebe4e: xor r15, rbx
    r15 = t44;

    // 0x1412ebe51: imul r15, r14
    r15 = t45;

    // 0x1412ebe55: xor r15, rax
    r15 = t46;

    // 0x1412ebe62: xor r10, r15
    r10 = t47;

    // 0x1412ebe65: mov rbx, rsi
    rbx = v3972;

    // 0x1412ebe72: xor rbx, r14
    rbx = t48;

    // 0x1412ebe75: imul rbx, r14
    rbx = t49;

    // 0x1412ebe79: mov rcx, rbx
    rcx = v4122;

    // 0x1412ebe7c: shr rcx, 0x3c
    rcx = t50;

    // 0x1412ebe80: mov r15, rbx
    r15 = v4122;

    // 0x1412ebe83: shr r15, 0x20
    r15 = t51;

    // 0x1412ebe87: shr r15, cl
    r15 = t52;

    // 0x1412ebe8a: xor r15, rbx
    r15 = t53;

    // 0x1412ebe8d: imul r15, r14
    r15 = t54;

    // 0x1412ebe91: xor r15, rax
    r15 = t55;

    // 0x1412ebe9e: xor rcx, r15
    rcx = t56;

    // 0x1412ebea1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3782;

    // 0x1412ebeaf: or rcx, r10
    rcx = t57;

    // 0x1412ebeb2: sete bl
    rbx = t58;

    // 0x1412ebeb5: mov r10, rsi
    r10 = v3972;

    // 0x1412ebec2: xor r10, r14
    r10 = t59;

    // 0x1412ebec5: imul r10, r14
    r10 = t60;

    // 0x1412ebec9: mov rcx, r10
    rcx = v4222;

    // 0x1412ebecc: shr rcx, 0x3c
    rcx = t61;

    // 0x1412ebed0: mov r15, r10
    r15 = v4222;

    // 0x1412ebed3: shr r15, 0x20
    r15 = t62;

    // 0x1412ebed7: shr r15, cl
    r15 = t63;

    // 0x1412ebeda: xor r15, r10
    r15 = t64;

    // 0x1412ebedd: imul r15, r14
    r15 = t65;

    // 0x1412ebee1: xor r15, rax
    r15 = t66;

    // 0x1412ebef3: sete al
    rax = t67;

    // 0x1412ebef6: and eax, ebx
    rax = t68;

    // 0x1412ebf02: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2818;

    // 0x1412ebf06: mov rbx, rsi
    rbx = v4298;

    // 0x1412ebf09: xor rbx, r10
    rbx = v4296;

    // 0x1412ebf10: mov rcx, rbx
    rcx = v4309;

    // 0x1412ebf17: mov r14, rbx
    r14 = v4309;

    // 0x1412ebf21: imul rax, rdi
    rax = t69;

    // 0x1412ebf36: mov rbx, rsi
    rbx = v4298;

    // 0x1412ebf39: mov rdx, rsi
    rdx = v4298;

    // 0x1412ebf3c: xor rbx, rdi
    rbx = v4353;

    // 0x1412ebf43: mov rcx, rbx
    rcx = v4366;

    // 0x1412ebf4a: mov r10, rbx
    r10 = v4366;

    // 0x1412ebf75: mov r14, rsi
    r14 = v4298;

    // 0x1412ebf78: xor r14, rdi
    r14 = v4422;

    // 0x1412ebf7f: mov rcx, r14
    rcx = v4433;

    // 0x1412ebf86: mov r15, r14
    r15 = v4433;

    // 0x1412ebfca: sub rdi, rax
    rdi = t70;

    // 0x1412ebfcd: imul rdi, r9
    rdi = v4533;

    // 0x1412ebfe1: mov r15, rsi
    r15 = v4298;

    // 0x1412ebfe4: xor r15, r14
    r15 = v4554;

    // 0x1412ebfeb: mov rcx, r15
    rcx = v4565;

    // 0x1412ebff9: mov r12, r15
    r12 = v4565;

    // 0x1412ec031: mov r14, rdx
    r14 = v4357;

    // 0x1412ec034: xor r14, r8
    r14 = v4651;

    // 0x1412ec03b: mov rcx, r14
    rcx = v4662;

    // 0x1412ec042: mov r9, r14
    r9 = v4662;

    // 0x1412ec04e: mov r15, rsi
    r15 = v4691;

    // 0x1412ec069: add rdi, rax
    rdi = t71;

    // 0x1412ec06c: mov rax, r9
    rax = v4722;

    // 0x1412ec06f: sub rax, rdi
    rax = t72;

    // 0x1412ec07c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3590;

    // 0x1412ec083: mov r14, rsi
    r14 = v4760;

    // 0x1412ec086: xor r14, rbx
    r14 = v4758;

    // 0x1412ec08d: mov rcx, r14
    rcx = v4771;

    // 0x1412ec094: mov r10, r14
    r10 = v4771;

    // 0x1412ec0a8: add r8, rax
    r8 = t73;

    // 0x1412ec0bc: mov r14, rsi
    r14 = v4760;

    // 0x1412ec0bf: xor r14, rbx
    r14 = v4821;

    // 0x1412ec0c6: mov rcx, r14
    rcx = v4832;

    // 0x1412ec0cd: mov rax, r14
    rax = v4832;

    // 0x1412ec0d4: shr rax, cl
    rax = v4847;

    // 0x1412ec0ee: mov rdx, rcx
    rdx = v4881;

    // 0x1412ec0ff: mov rbx, rsi
    rbx = v4760;

    // 0x1412ec102: xor rbx, r10
    rbx = v4901;

    // 0x1412ec109: mov rcx, rbx
    rcx = v4912;

    // 0x1412ec110: mov r14, rbx
    r14 = v4912;

    // 0x1412ec148: mov r14, rsi
    r14 = v4760;

    // 0x1412ec14b: xor r14, rbx
    r14 = v4992;

    // 0x1412ec152: mov rcx, r14
    rcx = v5003;

    // 0x1412ec159: mov r15, r14
    r15 = v5003;

    // 0x1412ec163: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4180;

    // 0x1412ec167: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3753;

    // 0x1412ec198: add r8, rdi
    r8 = v4740;

    // 0x1412ec19b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2968;

    // 0x1412ec1b2: sub rdi, r8
    rdi = t74;

    // 0x1412ec1b5: imul rdi, rcx
    rdi = v5140;

    // 0x1412ec1c0: lea rcx, [r8 + rdi]
    rcx = t75;

    // 0x1412ec1ce: sub r11, rcx
    r11 = t76;

    // 0x1412ec1d5: add rcx, r11
    rcx = v5165;

    // 0x1412ec1e2: sub rdx, rcx
    rdx = t77;

    // 0x1412ec1ef: mov r9, qword ptr [rbp - 0x40]
    r9 = v2805;

    // 0x1412ec1f3: mov r15, r9
    r15 = v5201;

    // 0x1412ec1f6: xor r15, rbx
    r15 = t78;

    // 0x1412ec1f9: imul r15, rbx
    r15 = t79;

    // 0x1412ec1fd: mov rcx, r15
    rcx = v5212;

    // 0x1412ec200: shr rcx, 0x3c
    rcx = t80;

    // 0x1412ec204: mov r14, r15
    r14 = v5212;

    // 0x1412ec207: shr r14, 0x20
    r14 = t81;

    // 0x1412ec20b: shr r14, cl
    r14 = t82;

    // 0x1412ec218: mov r13, r9
    r13 = v5201;

    // 0x1412ec21b: xor r13, r12
    r13 = t83;

    // 0x1412ec21e: imul r13, r12
    r13 = t84;

    // 0x1412ec222: mov rcx, r13
    rcx = v5252;

    // 0x1412ec225: shr rcx, 0x3c
    rcx = t85;

    // 0x1412ec229: mov r10, r13
    r10 = v5252;

    // 0x1412ec22c: shr r10, 0x20
    r10 = t86;

    // 0x1412ec230: shr r10, cl
    r10 = t87;

    // 0x1412ec233: xor r14, r15
    r14 = t88;

    // 0x1412ec236: imul r14, rbx
    r14 = t89;

    // 0x1412ec23a: xor r10, r13
    r10 = t90;

    // 0x1412ec23d: imul r10, r12
    r10 = t91;

    // 0x1412ec241: xor r14, r10
    r14 = t92;

    // 0x1412ec24e: xor rbx, r14
    rbx = t93;

    // 0x1412ec25b: mov r15, r9
    r15 = v5201;

    // 0x1412ec25e: xor r15, r14
    r15 = t94;

    // 0x1412ec261: imul r15, r14
    r15 = t95;

    // 0x1412ec265: mov rcx, r15
    rcx = v5330;

    // 0x1412ec268: shr rcx, 0x3c
    rcx = t96;

    // 0x1412ec26c: mov r12, r15
    r12 = v5330;

    // 0x1412ec26f: shr r12, 0x20
    r12 = t97;

    // 0x1412ec273: shr r12, cl
    r12 = t98;

    // 0x1412ec276: xor r12, r15
    r12 = t99;

    // 0x1412ec279: imul r12, r14
    r12 = t100;

    // 0x1412ec27d: xor r12, r10
    r12 = t101;

    // 0x1412ec28a: xor r14, r12
    r14 = t102;

    // 0x1412ec297: mov r12, r9
    r12 = v5201;

    // 0x1412ec29a: xor r12, r15
    r12 = t103;

    // 0x1412ec29d: imul r12, r15
    r12 = t104;

    // 0x1412ec2a1: mov rcx, r12
    rcx = v5397;

    // 0x1412ec2a4: shr rcx, 0x3c
    rcx = t105;

    // 0x1412ec2a8: mov r13, r12
    r13 = v5397;

    // 0x1412ec2ab: shr r13, 0x20
    r13 = t106;

    // 0x1412ec2af: shr r13, cl
    r13 = t107;

    // 0x1412ec2b2: or r14, rbx
    r14 = t108;

    // 0x1412ec2b5: xor r13, r12
    r13 = t109;

    // 0x1412ec2b8: imul r13, r15
    r13 = t110;

    // 0x1412ec2bc: xor r13, r10
    r13 = t111;

    // 0x1412ec2c9: xor rcx, r13
    rcx = t112;

    // 0x1412ec2cc: mov r15, qword ptr [rbp - 0x68]
    r15 = v2949;

    // 0x1412ec2d3: mov r12, qword ptr [rbp - 0x50]
    r12 = v2831;

    // 0x1412ec2e7: or rcx, r14
    rcx = t113;

    // 0x1412ec2ea: sete sil
    rsi = t114;

    // 0x1412ec2ee: mov r13, rsi
    r13 = v5504;

    // 0x1412ec2fb: mov rsi, r9
    rsi = v5201;

    // 0x1412ec2fe: xor rsi, rbx
    rsi = t115;

    // 0x1412ec301: imul rsi, rbx
    rsi = t116;

    // 0x1412ec305: mov rcx, rsi
    rcx = v5519;

    // 0x1412ec308: shr rcx, 0x3c
    rcx = t117;

    // 0x1412ec30c: mov r14, rsi
    r14 = v5519;

    // 0x1412ec30f: shr r14, 0x20
    r14 = t118;

    // 0x1412ec313: shr r14, cl
    r14 = t119;

    // 0x1412ec319: xor r14, rsi
    r14 = t120;

    // 0x1412ec31c: imul r14, rbx
    r14 = t121;

    // 0x1412ec320: xor r14, r10
    r14 = t122;

    // 0x1412ec323: sub r14, r8
    r14 = t123;

    // 0x1412ec326: sub r14, rdi
    r14 = t124;

    // 0x1412ec329: sub r14, r11
    r14 = v5581;

    // 0x1412ec32c: sub r14, rdx
    r14 = v5589;

    // 0x1412ec339: add rcx, r14
    rcx = t125;

    // 0x1412ec33c: add r8, qword ptr [rbp - 0xb8]
    r8 = t126;

    // 0x1412ec343: add r8, rdi
    r8 = t127;

    // 0x1412ec346: add r8, r11
    r8 = v5623;

    // 0x1412ec349: add r8, rdx
    r8 = v5631;

    // 0x1412ec356: add rdx, r8
    rdx = t128;

    // 0x1412ec361: add rdx, rcx
    rdx = v5649;

    // 0x1412ec368: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3087;

    // 0x1412ec36c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3061;

    // 0x1412ec370: sub r8, rsi
    r8 = t129;

    // 0x1412ec37f: or rcx, qword ptr [rbp - 0x88]
    rcx = v4691;

    // 0x1412ec386: mov rdx, rcx
    rdx = v5721;

    // 0x1412ec38d: mov rdi, r12
    rdi = v5464;

    // 0x1412ec398: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3395;

    // 0x1412ec3a6: lea rcx, [rdx + rsi]
    rcx = v5691;

    // 0x1412ec3aa: sub r9, rcx
    r9 = t130;

    // 0x1412ec3ad: imul r9, qword ptr [rbp - 0x10]
    r9 = v5775;

    // 0x1412ec3b2: add rdx, r9
    rdx = v5783;

    // 0x1412ec3b5: sub r8, rdx
    r8 = t131;

    // 0x1412ec3b8: mov rdx, r8
    rdx = v5795;

    // 0x1412ec3bb: mov r10, qword ptr [rbp - 0x18]
    r10 = v5152;

    // 0x1412ec3d0: sub rsi, rcx
    rsi = t132;

    // 0x1412ec3d3: sub rsi, rdx
    rsi = v5820;

    // 0x1412ec3d6: sub rsi, r9
    rsi = t133;

    // 0x1412ec3e3: add rdi, rsi
    rdi = t134;

    // 0x1412ec3e6: add r9, rcx
    r9 = t135;

    // 0x1412ec3e9: mov rcx, r8
    rcx = v5795;

    // 0x1412ec3ec: sub rcx, rdx
    rcx = v5862;

    // 0x1412ec3ef: add r9, rdx
    r9 = v5854;

    // 0x1412ec3f6: sub rcx, rdi
    rcx = v5864;

    // 0x1412ec3f9: add r9, rdi
    r9 = v5872;

    // 0x1412ec400: add r9, rcx
    r9 = v5892;

    // 0x1412ec41b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3074;

    // 0x1412ec41f: sub rcx, rax
    rcx = t136;

    // 0x1412ec42c: add rcx, rax
    rcx = t137;

    // 0x1412ec42f: mov r11, rcx
    r11 = v5955;

    // 0x1412ec436: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2998;

    // 0x1412ec43a: or rsi, r10
    rsi = v5805;

    // 0x1412ec443: mov rax, qword ptr [rbp - 0x28]
    rax = v5067;

    // 0x1412ec44e: mov r9, qword ptr [rbp - 0x80]
    r9 = v4979;

    // 0x1412ec45e: mov r8, qword ptr [rbp - 0x20]
    r8 = v2818;

    // 0x1412ec462: mov rcx, r8
    rcx = v6036;

    // 0x1412ec481: mov rax, r12
    rax = v6076;

    // 0x1412ec48f: mov rdi, r10
    rdi = v6089;

    // 0x1412ec496: add rdi, rdx
    rdi = v6061;

    // 0x1412ec499: mov r13, rdi
    r13 = v6102;

    // 0x1412ec49c: add rdi, rax
    rdi = v6082;

    // 0x1412ec49f: or r9, rsi
    r9 = v5978;

    // 0x1412ec4e6: mov rcx, rdi
    rcx = v6112;

    // 0x1412ec53f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2818;

    // 0x1412ec55a: mov rax, rdx
    rax = v6375;

    // 0x1412ec573: mov rax, rsi
    rax = v6151;

    // 0x1412ec5e6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5925;

    // 0x1412ec5ed: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6127;

    // 0x1412ec5f1: add rdx, rdi
    rdx = v6650;

    // 0x1412ec5f7: mov rsi, rdx
    rsi = v6654;

    // 0x1412ec5fd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5955;

    // 0x1412ec601: sub rcx, rdi
    rcx = v6680;

    // 0x1412ec604: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5473;

    // 0x1412ec60c: sub rcx, rax
    rcx = v6682;

    // 0x1412ec60f: add rax, rsi
    rax = v6670;

    // 0x1412ec61f: mov rax, qword ptr [rbp - 0x40]
    rax = v5548;

    // 0x1412ec627: add rsi, rcx
    rsi = v6714;

    // 0x1412ec62e: mov rcx, rax
    rcx = v6722;

    // 0x1412ec631: mov r12, rax
    r12 = v6722;

    // 0x1412ec634: or rcx, rdx
    rcx = v6690;

    // 0x1412ec637: mov rax, qword ptr [rbp - 0x38]
    rax = v5978;

    // 0x1412ec63b: or rax, rcx
    rax = v6751;

    // 0x1412ec63e: or rax, qword ptr [rbp - 0x80]
    rax = v6016;

    // 0x1412ec642: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3087;

    // 0x1412ec646: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3295;

    // 0x1412ec64d: sub rdx, rsi
    rdx = v6774;

    // 0x1412ec654: mov r10, rax
    r10 = v6767;

    // 0x1412ec65b: add rdx, rsi
    rdx = v6776;

    // 0x1412ec662: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3395;

    // 0x1412ec669: mov rax, r9
    rax = v6822;

    // 0x1412ec66c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3145;

    // 0x1412ec673: or rax, r8
    rax = v6826;

    // 0x1412ec676: lea rsi, [r9 + r8]
    rsi = v6826;

    // 0x1412ec67a: mov rdi, rsi
    rdi = v6835;

    // 0x1412ec680: mov rax, r8
    rax = v6826;

    // 0x1412ec68d: and rax, rdx
    rax = t138;

    // 0x1412ec690: and rdi, rdx
    rdi = t139;

    // 0x1412ec697: shr r8, 0x22
    r8 = t140;

    // 0x1412ec69e: or ebx, r8d
    rbx = t141;

    // 0x1412ec6a4: adc r9d, r8d
    r9 = t142;

    // 0x1412ec6ad: sbb r9d, ebx
    r9 = t143;

    // 0x1412ec6b0: shl r9, 0x22
    r9 = t144;

    // 0x1412ec6b4: or r9, rsi
    r9 = v6930;

    // 0x1412ec6b7: mov rax, qword ptr [rbp - 0x90]
    rax = v3104;

    // 0x1412ec6be: sub rax, r9
    rax = t145;

    // 0x1412ec6c5: add rax, r9
    rax = v6937;

    // 0x1412ec6cf: mov r10, qword ptr [rbp - 0x88]
    r10 = v4691;

    // 0x1412ec6d6: mov rsi, r10
    rsi = v6977;

    // 0x1412ec6d9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2818;

    // 0x1412ec6fd: add rsi, rdx
    rsi = v6981;

    // 0x1412ec700: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3184;

    // 0x1412ec707: mov r9, r8
    r9 = v7007;

    // 0x1412ec70a: sub r9, rdx
    r9 = v7009;

    // 0x1412ec711: add r9, rax
    r9 = v6989;

    // 0x1412ec714: mov r11, qword ptr [rbp - 0x10]
    r11 = v5113;

    // 0x1412ec71c: sub rax, r9
    rax = v6989;

    // 0x1412ec71f: add r9, rsi
    r9 = v6999;

    // 0x1412ec722: add rdx, rax
    rdx = v7037;

    // 0x1412ec725: mov r14, qword ptr [rbp - 0x18]
    r14 = v5152;

    // 0x1412ec72d: sub rax, rdx
    rax = v7037;

    // 0x1412ec730: add r9, rdx
    r9 = v7063;

    // 0x1412ec737: add r9, rax
    r9 = v7083;

    // 0x1412ec744: mov r15, qword ptr [rbp - 0x50]
    r15 = v2831;

    // 0x1412ec74b: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3130;

    // 0x1412ec752: mov rax, qword ptr [rbp - 0xe8]
    rax = v3117;

    // 0x1412ec759: sub rax, rdi
    rax = t146;

    // 0x1412ec75c: sub rax, rsi
    rax = t147;

    // 0x1412ec75f: mov rdx, rax
    rdx = v7118;

    // 0x1412ec76c: add rax, rdx
    rax = t148;

    // 0x1412ec76f: mov dl, byte ptr [rbp - 1]
    rdx = t149;

    // 0x1412ec772: or dl, byte ptr [rbp - 2]
    rdx = t150;

    // 0x1412ec77b: or rbx, r12
    rbx = v7149;

    // 0x1412ec77e: imul rbx, rax
    rbx = v7130;

    // 0x1412ec78c: add rdx, rdi
    rdx = t151;

    // 0x1412ec78f: mov rax, rdi
    rax = v7106;

    // 0x1412ec792: add rdx, rsi
    rdx = t152;

    // 0x1412ec795: mov rdi, r14
    rdi = v7061;

    // 0x1412ec798: or rdi, qword ptr [rbp - 0xa8]
    rdi = v4513;

    // 0x1412ec79f: or rdi, r10
    rdi = v7189;

    // 0x1412ec7a2: or rdi, rcx
    rdi = v7196;

    // 0x1412ec7a5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3171;

    // 0x1412ec7ac: sub rax, rcx
    rax = t153;

    // 0x1412ec7b2: imul rdi, rax
    rdi = v7212;

    // 0x1412ec7b6: add rdi, rcx
    rdi = t154;

    // 0x1412ec7b9: mov rax, r8
    rax = v7007;

    // 0x1412ec7d3: add rbx, rdx
    rbx = t155;

    // 0x1412ec7d6: mov rsi, r15
    rsi = v7097;

    // 0x1412ec7f7: mov rsi, rax
    rsi = v7239;

    // 0x1412ec82a: mov r12, rax
    r12 = v7239;

    // 0x1412ec82d: xor r12, r15
    r12 = v7404;

    // 0x1412ec834: mov rcx, r12
    rcx = v7415;

    // 0x1412ec83b: mov r14, r12
    r14 = v7415;

    // 0x1412ec85f: mov r12, rax
    r12 = v7239;

    // 0x1412ec862: xor r12, r15
    r12 = v7471;

    // 0x1412ec869: mov rcx, r12
    rcx = v7482;

    // 0x1412ec870: mov r11, r12
    r11 = v7482;

    // 0x1412ec88e: mov r13, rax
    r13 = v7239;

    // 0x1412ec891: xor r13, r12
    r13 = v7529;

    // 0x1412ec898: mov rcx, r13
    rcx = v7540;

    // 0x1412ec89f: mov r15, r13
    r15 = v7540;

    // 0x1412ec8ca: xor rsi, r14
    rsi = v7596;

    // 0x1412ec8d1: mov rcx, rsi
    rcx = v7605;

    // 0x1412ec8d8: mov r12, rsi
    r12 = v7605;

    // 0x1412ec910: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1412ec917: mov r11, qword ptr [rbp - 0x68]
    r11 = v5672;

    // 0x1412ec91f: mov rax, qword ptr [rbp - 0x70]
    rax = v5904;

    // 0x1412ec928: mov rax, qword ptr [rbp - 0x30]
    rax = v6728;

    // 0x1412ec931: mov rax, qword ptr [rbp - 0x58]
    rax = v6803;

    // 0x1412ec93a: mov rax, qword ptr [rbp - 0x90]
    rax = v6958;

    // 0x1412ec961: setne al
    rax = t156;

    // 0x1412ec964: and al, r10b
    rax = t156;

    // 0x1412ec975: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7287;

    // 0x1412ec980: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3132;

    // 0x1412ec987: mov rcx, rsi
    rcx = v7838;

    // 0x1412ec98a: sub rcx, rax
    rcx = t157;

    // 0x1412ec992: add rcx, rax
    rcx = v7830;

    // 0x1412ec99d: mov eax, esi
    rax = t158;

    // 0x1412ec99f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3158;

    // 0x1412ec9a6: sub rdi, rax
    rdi = t159;

    // 0x1412ec9a9: mov r9, qword ptr [rbp - 0x78]
    r9 = v5721;

    // 0x1412ec9b1: lea rcx, [r9 + rax]
    rcx = v7874;

    // 0x1412ec9b5: mov r8, qword ptr [rbp - 0x98]
    r8 = v3590;

    // 0x1412ec9bc: sub r8, rcx
    r8 = t160;

    // 0x1412ec9bf: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5113;

    // 0x1412ec9c3: imul r8, rbx
    r8 = v7896;

    // 0x1412ec9c7: sub rdi, r9
    rdi = v7878;

    // 0x1412ec9ca: sub rdi, r8
    rdi = t161;

    // 0x1412ec9cd: sub rdx, rax
    rdx = t162;

    // 0x1412ec9d0: sub rdx, r9
    rdx = v7926;

    // 0x1412ec9d3: mov rax, rdi
    rax = v7918;

    // 0x1412ec9d6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5152;

    // 0x1412ec9de: sub rdx, rax
    rdx = v7934;

    // 0x1412ec9e1: sub rdx, r8
    rdx = t163;

    // 0x1412ec9e4: add r8, rcx
    r8 = t164;

    // 0x1412ec9e7: sub rdi, rax
    rdi = v7918;

    // 0x1412ec9ea: add r8, rax
    r8 = v7966;

    // 0x1412ec9ed: mov r9, qword ptr [rbp - 0x48]
    r9 = v5473;

    // 0x1412ec9f5: sub rdi, rdx
    rdi = v7974;

    // 0x1412ec9f8: add r8, rdx
    r8 = v7982;

    // 0x1412ec9fb: mov r10, qword ptr [rbp - 0x40]
    r10 = v5548;

    // 0x1412eca03: add r8, rdi
    r8 = v8004;

    // 0x1412eca18: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4722;

    // 0x1412eca29: mov rdx, rcx
    rdx = v8049;

    // 0x1412eca3d: mov rdi, rsi
    rdi = v7944;

    // 0x1412eca40: add rcx, rax
    rcx = v8061;

    // 0x1412eca55: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4513;

    // 0x1412eca5c: imul rax, rcx
    rax = v8094;

    // 0x1412eca71: imul r8, rcx
    r8 = v8104;

    // 0x1412eca8b: sub r8, rdx
    r8 = v8112;

    // 0x1412eca9b: imul rsi, rbx
    rsi = v8134;

    // 0x1412ecaa9: sub r8, rcx
    r8 = v8146;

    // 0x1412ecabd: sub r8, rdi
    r8 = v8166;

    // 0x1412ecac0: mov r9, r8
    r9 = v8188;

    // 0x1412ecadb: add rax, rdx
    rax = v8212;

    // 0x1412ecae1: add rax, rcx
    rax = v8228;

    // 0x1412ecae4: add rax, rdi
    rax = v8236;

    // 0x1412ecae7: add rax, r8
    rax = v8244;

    // 0x1412ecaea: add rax, r11
    rax = t165;

    // 0x1412ecaf7: add rcx, rax
    rcx = t166;

    // 0x1412ecb01: pop rbp
    rbp = v2057;

    // 0x140427913: mov rsp, r12
    rsp = v7691;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7706;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7719;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7732;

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
    r9 = v7745;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7087;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7277;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7231;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7854;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8018;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8310;

    // 0x14014ff7b: mov rax, rcx
    rax = v8304;

    // 0x14014ff88: mov r10, rsi
    r10 = v8438;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8446;

    // 0x14014ff96: mov rcx, r10
    rcx = v8446;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8360;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffad: shl rax, 0x30
    rax = t167;

    // 0x14014ffb1: or rax, r9
    rax = t168;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8502;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v8565;

    // 0x140097d94: mov rax, rcx
    rax = v8542;

    // 0x140097da1: mov r10, rcx
    r10 = v8542;

    // 0x140097da8: mov rsi, r10
    rsi = v8623;

    // 0x140097daf: mov rcx, r10
    rcx = v8623;

    // 0x140097db6: shr rsi, cl
    rsi = v8629;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v8678;

    // 0x140097e1c: mov rax, r10
    rax = v8715;

    // 0x140097e1f: mul r9
    rax = v8615;
    rdx = t169;

    // 0x140097e22: div r8
    rax = t170;
    rdx = t171;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t172;
    *(uint8_t*)0x7fff001fee4e = t173;
    *(uint8_t*)0x7fff001fee4d = t174;
    *(uint8_t*)0x7fff001fee4c = t175;
    *(uint8_t*)0x7fff001fee4b = t176;
    *(uint8_t*)0x7fff001fee4a = t177;
    *(uint8_t*)0x7fff001fee49 = t178;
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
    *(uint8_t*)0x7fff001fee77 = t179;
    *(uint8_t*)0x7fff001fee76 = t180;
    *(uint8_t*)0x7fff001fee75 = t181;
    *(uint8_t*)0x7fff001fee74 = t182;
    *(uint8_t*)0x7fff001fee73 = t183;
    *(uint8_t*)0x7fff001fee72 = t184;
    *(uint8_t*)0x7fff001fee71 = t185;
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
    *(uint8_t*)0x7fff001fee97 = t186;
    *(uint8_t*)0x7fff001fee96 = t187;
    *(uint8_t*)0x7fff001fee95 = t188;
    *(uint8_t*)0x7fff001fee94 = t189;
    *(uint8_t*)0x7fff001fee93 = t190;
    *(uint8_t*)0x7fff001fee92 = t191;
    *(uint8_t*)0x7fff001fee91 = t192;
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
    *(uint8_t*)0x7fff001feecf = t193;
    *(uint8_t*)0x7fff001feece = t194;
    *(uint8_t*)0x7fff001feecd = t195;
    *(uint8_t*)0x7fff001feecc = t196;
    *(uint8_t*)0x7fff001feecb = t197;
    *(uint8_t*)0x7fff001feeca = t198;
    *(uint8_t*)0x7fff001feec9 = t199;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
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
    *(uint8_t*)0x7fff001fef2f = t207;
    *(uint8_t*)0x7fff001fef2e = t208;
    *(uint8_t*)0x7fff001fef2d = t209;
    *(uint8_t*)0x7fff001fef2c = t210;
    *(uint8_t*)0x7fff001fef2b = t211;
    *(uint8_t*)0x7fff001fef2a = t212;
    *(uint8_t*)0x7fff001fef29 = t213;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t214;
    *(uint8_t*)0x7fff001fef3e = t215;
    *(uint8_t*)0x7fff001fef3d = t216;
    *(uint8_t*)0x7fff001fef3c = t217;
    *(uint8_t*)0x7fff001fef3b = t218;
    *(uint8_t*)0x7fff001fef3a = t219;
    *(uint8_t*)0x7fff001fef39 = t220;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t221;
    *(uint8_t*)0x7fff001fef46 = t222;
    *(uint8_t*)0x7fff001fef45 = t223;
    *(uint8_t*)0x7fff001fef44 = t224;
    *(uint8_t*)0x7fff001fef43 = t225;
    *(uint8_t*)0x7fff001fef42 = t226;
    *(uint8_t*)0x7fff001fef41 = t227;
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
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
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
    *(uint8_t*)0x7fff001fef97 = t235;
    *(uint8_t*)0x7fff001fef96 = t236;
    *(uint8_t*)0x7fff001fef95 = t237;
    *(uint8_t*)0x7fff001fef94 = t238;
    *(uint8_t*)0x7fff001fef93 = t239;
    *(uint8_t*)0x7fff001fef92 = t240;
    *(uint8_t*)0x7fff001fef91 = t241;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t242;
    *(uint8_t*)0x7fff001fef9e = t243;
    *(uint8_t*)0x7fff001fef9d = t244;
    *(uint8_t*)0x7fff001fef9c = t245;
    *(uint8_t*)0x7fff001fef9b = t246;
    *(uint8_t*)0x7fff001fef9a = t247;
    *(uint8_t*)0x7fff001fef99 = t248;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t249;
    *(uint8_t*)0x7fff001fefb6 = t250;
    *(uint8_t*)0x7fff001fefb5 = t251;
    *(uint8_t*)0x7fff001fefb4 = t252;
    *(uint8_t*)0x7fff001fefb3 = t253;
    *(uint8_t*)0x7fff001fefb2 = t254;
    *(uint8_t*)0x7fff001fefb1 = t255;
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

    // 0x14040e231: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ef9314: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ef9322: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140ef9337: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1412eb9ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412eba01: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t256;
    *(uint8_t*)0x7fff001fedf6 = t257;
    *(uint8_t*)0x7fff001fedf5 = t258;
    *(uint8_t*)0x7fff001fedf4 = t259;
    *(uint8_t*)0x7fff001fedf3 = t260;
    *(uint8_t*)0x7fff001fedf2 = t261;
    *(uint8_t*)0x7fff001fedf1 = t262;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1412eba0d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1412eba3a: cmp rdx, rcx
    *(bytes<0>*)<sym> = t263;

    // 0x1412eba3d: adc eax, 0
    *(bytes<0>*)<sym> = t264;

    // 0x1412eba69: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xb8a9774ae49f66e3;

    // 0x1412eba6c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1412eba7d: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xb8a9774ae49f66e4;

    // 0x1412eba90: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x7fe892e1675bcee;

    // 0x1412eba97: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x1412ebaa7: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x7fe892e1675bced;

    // 0x1412ebaae: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2998;

    // 0x1412ebad7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x5b;
    *(uint8_t*)0x7fff001fed7e = 0x30;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0xc0;
    *(uint8_t*)0x7fff001fed7b = 0xc1;
    *(uint8_t*)0x7fff001fed7a = 0xa2;
    *(uint8_t*)0x7fff001fed79 = 0x8a;
    *(uint64_t*)0x7fff001fed78 = v3048;

    // 0x1412ebae3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t265;
    *(uint8_t*)0x7fff001fedbe = t266;
    *(uint8_t*)0x7fff001fedbd = t267;
    *(uint8_t*)0x7fff001fedbc = t268;
    *(uint8_t*)0x7fff001fedbb = t269;
    *(uint8_t*)0x7fff001fedba = t270;
    *(uint8_t*)0x7fff001fedb9 = t271;
    *(uint64_t*)0x7fff001fedb8 = v3061;

    // 0x1412ebaec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t272;
    *(uint8_t*)0x7fff001fee06 = t273;
    *(uint8_t*)0x7fff001fee05 = t274;
    *(uint8_t*)0x7fff001fee04 = t275;
    *(uint8_t*)0x7fff001fee03 = t276;
    *(uint8_t*)0x7fff001fee02 = t277;
    *(uint8_t*)0x7fff001fee01 = t278;
    *(uint64_t*)0x7fff001fee00 = v3074;

    // 0x1412ebaf5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t279;
    *(uint8_t*)0x7fff001fedde = t280;
    *(uint8_t*)0x7fff001feddd = t281;
    *(uint8_t*)0x7fff001feddc = t282;
    *(uint8_t*)0x7fff001feddb = t283;
    *(uint8_t*)0x7fff001fedda = t284;
    *(uint8_t*)0x7fff001fedd9 = t285;
    *(uint64_t*)0x7fff001fedd8 = v3087;

    // 0x1412ebb11: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t286;
    *(uint8_t*)0x7fff001feda6 = t287;
    *(uint8_t*)0x7fff001feda5 = t288;
    *(uint8_t*)0x7fff001feda4 = t289;
    *(uint8_t*)0x7fff001feda3 = t290;
    *(uint8_t*)0x7fff001feda2 = t291;
    *(uint8_t*)0x7fff001feda1 = t292;
    *(uint64_t*)0x7fff001feda0 = v3104;

    // 0x1412ebb20: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t293;
    *(uint8_t*)0x7fff001fed4e = t294;
    *(uint8_t*)0x7fff001fed4d = t295;
    *(uint8_t*)0x7fff001fed4c = t296;
    *(uint8_t*)0x7fff001fed4b = t297;
    *(uint8_t*)0x7fff001fed4a = t298;
    *(uint8_t*)0x7fff001fed49 = t299;
    *(uint64_t*)0x7fff001fed48 = v3117;

    // 0x1412ebb37: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t300;
    *(uint8_t*)0x7fff001fed86 = t301;
    *(uint8_t*)0x7fff001fed85 = t302;
    *(uint8_t*)0x7fff001fed84 = t303;
    *(uint8_t*)0x7fff001fed83 = t304;
    *(uint8_t*)0x7fff001fed82 = t305;
    *(uint8_t*)0x7fff001fed81 = t306;
    *(uint64_t*)0x7fff001fed80 = v3132;

    // 0x1412ebb46: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t307;
    *(uint8_t*)0x7fff001fed56 = t308;
    *(uint8_t*)0x7fff001fed55 = t309;
    *(uint8_t*)0x7fff001fed54 = t310;
    *(uint8_t*)0x7fff001fed53 = t311;
    *(uint8_t*)0x7fff001fed52 = t312;
    *(uint8_t*)0x7fff001fed51 = t313;
    *(uint64_t*)0x7fff001fed50 = v3145;

    // 0x1412ebb55: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t314;
    *(uint8_t*)0x7fff001fed26 = t315;
    *(uint8_t*)0x7fff001fed25 = t316;
    *(uint8_t*)0x7fff001fed24 = t317;
    *(uint8_t*)0x7fff001fed23 = t318;
    *(uint8_t*)0x7fff001fed22 = t319;
    *(uint8_t*)0x7fff001fed21 = t320;
    *(uint64_t*)0x7fff001fed20 = v3158;

    // 0x1412ebb64: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xe8;
    *(uint8_t*)0x7fff001fed36 = 0xe4;
    *(uint8_t*)0x7fff001fed35 = 0x24;
    *(uint8_t*)0x7fff001fed34 = 0x97;
    *(uint8_t*)0x7fff001fed33 = 0xc;
    *(uint8_t*)0x7fff001fed32 = 0x87;
    *(uint8_t*)0x7fff001fed31 = 0xd2;
    *(uint64_t*)0x7fff001fed30 = v3171;

    // 0x1412ebb6f: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3184;

    // 0x1412ebb90: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t321;
    *(uint8_t*)0x7fff001fed3e = t322;
    *(uint8_t*)0x7fff001fed3d = t323;
    *(uint8_t*)0x7fff001fed3c = t324;
    *(uint8_t*)0x7fff001fed3b = t325;
    *(uint8_t*)0x7fff001fed3a = t326;
    *(uint8_t*)0x7fff001fed39 = t327;
    *(uint64_t*)0x7fff001fed38 = v3130;

    // 0x1412ebbc6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3295;

    // 0x1412ebc16: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3395;

    // 0x1412ebc30: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x43959bf54184427f;

    // 0x1412ebc44: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x43959bf541844280;

    // 0x1412ebc6b: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3102;

    // 0x1412ebc7c: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2895;

    // 0x1412ebd40: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3753;

    // 0x1412ebd54: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3782;

    // 0x1412ebd75: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3590;

    // 0x1412ebdb0: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2949;

    // 0x1412ebea9: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4180;

    // 0x1412ebef0: cmp r15, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x1412ebef6: and eax, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x1412ebfa7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x1412ebfb2: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x8a;

    // 0x1412ebfb9: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4513;

    // 0x1412ebff2: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1412ec01c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x88fccaab76cbb54c;

    // 0x1412ec051: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4691;

    // 0x1412ec062: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xb2;
    *(uint8_t*)0x7fff001fed66 = 0xbf;
    *(uint8_t*)0x7fff001fed65 = 0x4e;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x8b;
    *(uint8_t*)0x7fff001fed62 = 0xf4;
    *(uint8_t*)0x7fff001fed61 = 0x36;
    *(uint64_t*)0x7fff001fed60 = v4722;

    // 0x1412ec0f1: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4881;

    // 0x1412ec13a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4979;

    // 0x1412ec16b: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3913;

    // 0x1412ec186: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5067;

    // 0x1412ec1a1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5113;

    // 0x1412ec1bc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5152;

    // 0x1412ec2e1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5473;

    // 0x1412ec35d: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5548;

    // 0x1412ec364: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t330;
    *(uint8_t*)0x7fff001fedce = t331;
    *(uint8_t*)0x7fff001fedcd = t332;
    *(uint8_t*)0x7fff001fedcc = t333;
    *(uint8_t*)0x7fff001fedcb = t334;
    *(uint8_t*)0x7fff001fedca = t335;
    *(uint8_t*)0x7fff001fedc9 = t336;
    *(uint64_t*)0x7fff001fedc8 = v5672;

    // 0x1412ec389: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5721;

    // 0x1412ec403: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t337;
    *(uint8_t*)0x7fff001fedc6 = t338;
    *(uint8_t*)0x7fff001fedc5 = t339;
    *(uint8_t*)0x7fff001fedc4 = t340;
    *(uint8_t*)0x7fff001fedc3 = t341;
    *(uint8_t*)0x7fff001fedc2 = t342;
    *(uint8_t*)0x7fff001fedc1 = t343;
    *(uint64_t*)0x7fff001fedc0 = v5904;

    // 0x1412ec414: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xfc;
    *(uint8_t*)0x7fff001fed76 = 0x5;
    *(uint8_t*)0x7fff001fed75 = 0xd0;
    *(uint8_t*)0x7fff001fed74 = 0xa2;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0x69;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v5925;

    // 0x1412ec432: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t344;
    *(uint8_t*)0x7fff001fee06 = t345;
    *(uint8_t*)0x7fff001fee05 = t346;
    *(uint8_t*)0x7fff001fee04 = t347;
    *(uint8_t*)0x7fff001fee03 = t348;
    *(uint8_t*)0x7fff001fee02 = t349;
    *(uint8_t*)0x7fff001fee01 = t350;
    *(uint64_t*)0x7fff001fee00 = v5955;

    // 0x1412ec43d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5978;

    // 0x1412ec455: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6016;

    // 0x1412ec476: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6061;

    // 0x1412ec4a6: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6127;

    // 0x1412ec4f9: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec502: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec52a: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec532: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec57c: cmp qword ptr [rbp - 0x28], r13
    *(bytes<0>*)<sym> = v6061;

    // 0x1412ec583: cmp rsi, r13
    *(bytes<0>*)<sym> = v6151;

    // 0x1412ec5a4: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec5b2: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec62a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x6e;
    *(uint8_t*)0x7fff001fee06 = 0xe;
    *(uint8_t*)0x7fff001fee05 = 0xf6;
    *(uint8_t*)0x7fff001fee04 = 0x51;
    *(uint8_t*)0x7fff001fee03 = 0x5c;
    *(uint8_t*)0x7fff001fee02 = 0x70;
    *(uint8_t*)0x7fff001fee01 = 0x10;
    *(uint64_t*)0x7fff001fee00 = v6728;

    // 0x1412ec657: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6767;

    // 0x1412ec65e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6803;

    // 0x1412ec69e: or ebx, r8d
    *(bytes<0>*)<sym> = t351;

    // 0x1412ec6a1: cmp rdi, rax
    *(bytes<0>*)<sym> = t352;

    // 0x1412ec6a4: adc r9d, r8d
    *(bytes<0>*)<sym> = t353;

    // 0x1412ec6aa: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6858;

    // 0x1412ec6ad: sbb r9d, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x1412ec6c8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t355;
    *(uint8_t*)0x7fff001feda6 = t356;
    *(uint8_t*)0x7fff001feda5 = t357;
    *(uint8_t*)0x7fff001feda4 = t358;
    *(uint8_t*)0x7fff001feda3 = t359;
    *(uint8_t*)0x7fff001feda2 = t360;
    *(uint8_t*)0x7fff001feda1 = t361;
    *(uint64_t*)0x7fff001feda0 = v6958;

    // 0x1412ec7df: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x6f;
    *(uint8_t*)0x7fff001fede2 = 0xec;
    *(uint8_t*)0x7fff001fede1 = 0xaf;
    *(uint64_t*)0x7fff001fede0 = v7287;

    // 0x1412ec7f0: mov dword ptr [rbp - 0x20], r10d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1412ec7fe: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1412ec806: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x4000;

    // 0x1412ec91b: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t362;
    *(uint8_t*)0x7fff001fee46 = t363;
    *(uint8_t*)0x7fff001fee45 = t364;
    *(uint8_t*)0x7fff001fee44 = t365;
    *(uint8_t*)0x7fff001fee43 = t366;
    *(uint8_t*)0x7fff001fee42 = t367;
    *(uint8_t*)0x7fff001fee41 = t368;
    *(uint64_t*)0x7fff001fee40 = v7693;

    // 0x1412ec923: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v7706;

    // 0x1412ec92c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x6e;
    *(uint8_t*)0x7fff001fee76 = 0xe;
    *(uint8_t*)0x7fff001fee75 = 0xf6;
    *(uint8_t*)0x7fff001fee74 = 0x51;
    *(uint8_t*)0x7fff001fee73 = 0x5c;
    *(uint8_t*)0x7fff001fee72 = 0x70;
    *(uint8_t*)0x7fff001fee71 = 0x10;
    *(uint64_t*)0x7fff001fee70 = v7719;

    // 0x1412ec935: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7732;

    // 0x1412ec941: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v7745;

    // 0x1412ec949: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7087;

    // 0x1412ec951: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
    *(uint64_t*)0x7fff001fef40 = v7277;

    // 0x1412ec959: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
    *(uint64_t*)0x7fff001fef60 = v7231;

    // 0x1412ec995: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v7854;

    // 0x1412ec99d: mov eax, esi
    *(bytes<0>*)<sym> = t397;

    // 0x1412eca06: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t398;
    *(uint8_t*)0x7fff001fefb6 = t399;
    *(uint8_t*)0x7fff001fefb5 = t400;
    *(uint8_t*)0x7fff001fefb4 = t401;
    *(uint8_t*)0x7fff001fefb3 = t402;
    *(uint8_t*)0x7fff001fefb2 = t403;
    *(uint8_t*)0x7fff001fefb1 = t404;
    *(uint64_t*)0x7fff001fefb0 = v8018;

    // 0x1412eca43: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8075;

    // 0x140427916: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x14042791b;

    // 0x140427923: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x140427927;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8316;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t405;
    *(uint8_t*)0x7fff001fefee = t406;
    *(uint8_t*)0x7fff001fefed = t407;
    *(uint8_t*)0x7fff001fefec = t408;
    *(uint8_t*)0x7fff001fefeb = t409;
    *(uint8_t*)0x7fff001fefea = t410;
    *(uint8_t*)0x7fff001fefe9 = t411;
    *(uint64_t*)0x7fff001fefe8 = v8324;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t412;
    *(uint8_t*)0x7fff001fefe6 = t413;
    *(uint8_t*)0x7fff001fefe5 = t414;
    *(uint8_t*)0x7fff001fefe4 = t415;
    *(uint8_t*)0x7fff001fefe3 = t416;
    *(uint8_t*)0x7fff001fefe2 = t417;
    *(uint8_t*)0x7fff001fefe1 = t418;
    *(uint64_t*)0x7fff001fefe0 = v8356;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0xee;
    *(uint8_t*)0x7fff001fefda = 0xac;
    *(uint8_t*)0x7fff001fefd9 = 0x10;
    *(uint64_t*)0x7fff001fefd8 = v8354;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0xe;
    *(uint8_t*)0x7fff001fefa5 = 0xf6;
    *(uint8_t*)0x7fff001fefa4 = 0x51;
    *(uint8_t*)0x7fff001fefa3 = 0x5c;
    *(uint8_t*)0x7fff001fefa2 = 0x70;
    *(uint8_t*)0x7fff001fefa1 = 0x10;
    *(uint64_t*)0x7fff001fefa0 = v8438;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t419;
    *(uint8_t*)0x7fff001fef9e = t420;
    *(uint8_t*)0x7fff001fef9d = t421;
    *(uint8_t*)0x7fff001fef9c = t422;
    *(uint8_t*)0x7fff001fef9b = t423;
    *(uint8_t*)0x7fff001fef9a = t424;
    *(uint8_t*)0x7fff001fef99 = t425;
    *(uint64_t*)0x7fff001fef98 = v8475;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x16;
    *(uint8_t*)0x7fff001fef96 = 0xe1;
    *(uint8_t*)0x7fff001fef95 = 0x72;
    *(uint8_t*)0x7fff001fef94 = 0x3a;
    *(uint8_t*)0x7fff001fef93 = 0xc;
    *(uint8_t*)0x7fff001fef92 = 0x47;
    *(uint8_t*)0x7fff001fef91 = 0x6b;
    *(uint64_t*)0x7fff001fef90 = v8488;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
