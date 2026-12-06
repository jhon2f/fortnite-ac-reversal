# Devirtualized pseudocode — chain driver_1403f9f6c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f9f6c` |
| seed | `0xc1160683777a3edf` |
| insns_emulated | `3903` |
| expected_insns | `1288` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6e98fdcd0f898ca4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1213 |
| raw mem_writes | 6443 |
| stmts after lifting | 2688 |
| constant-only writes before fold | 1658 |
| constant-only writes after fold  | 1658 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 874 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x53bcd29649c07d80
   rcx = 0x18867e4eb36487bf
   rdx = 0x6e98fdcd0f8978e8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x6e98fdcd0f898ca6
```

## CSE common sub-expressions

```
    t1 = (v2925 & v2912)
    t2 = (v2927 + v2927)
    t3 = (v2792 + v2912)
    t4 = (v2942 - v2934)
    t5 = (v2944 & v2954)
    t6 = (v2963 >> 0x2a)
    t7 = (v2972 >> 0x29)
    t8 = zext<?>(v2981)
    t9 = (v2946 & v2954)
   t10 = concat(0x0, (((~(v3005) & ~(v3009)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3013)
   t12 = zext<?>(v3029)
   t13 = zext<?>(v3038)
   t14 = zext<?>(v3047)
   t15 = (v3048 << 0x2a)
   t16 = (v3056 | v2989)
   t17 = (v4832 >> 0x28)
   t18 = (v4830 + v4841)
   t19 = (v4843 & v4851)
   t20 = zext<?>(v4868)
   t21 = (v4869 << 0x28)
   t22 = (v4853 - v4428)
   t23 = (v4884 + v4877)
   t24 = (v6548 ^ v6544)
   t25 = (v6550 * v6544)
   t26 = (v6561 >> 0x3c)
   t27 = (v6570 >> 0x20)
   t28 = (v6572 >> (zext<64>(extract<7:0>(v6563)) & 0x3f))
   t29 = (v6579 ^ v6557)
   t30 = (v6596 * v6544)
   t31 = (v6609 ^ v6607)
   t32 = (v6611 * v6607)
   t33 = (v6622 >> 0x3c)
   t34 = (v6631 >> 0x20)
   t35 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
   t36 = (v6640 ^ v6618)
   t37 = (v6647 * v6607)
   t38 = (v6603 ^ v6654)
   t39 = (v6753 ^ v6751)
   t40 = (v6755 * v6751)
   t41 = (v6766 >> 0x3c)
   t42 = (v6775 >> 0x20)
   t43 = (v6777 >> (zext<64>(extract<7:0>(v6768)) & 0x3f))
   t44 = (v6784 ^ v6762)
   t45 = (v6791 * v6751)
   t46 = (v6798 ^ v6654)
   t47 = concat(0x0, ((v6817 == 1) ? 0x1 : 0x0))
   t48 = (v6827 ^ v6825)
   t49 = (v6829 * v6825)
   t50 = (v6840 >> 0x3c)
   t51 = (v6849 >> 0x20)
   t52 = (v6851 >> (zext<64>(extract<7:0>(v6842)) & 0x3f))
   t53 = (v6858 ^ v6836)
   t54 = (v6865 * v6825)
   t55 = (v6872 ^ v6654)
   t56 = concat(0x0, ((v6891 == 1) ? 0x1 : 0x0))
   t57 = (v6901 ^ v6899)
   t58 = (v6903 * v6899)
   t59 = (v6914 >> 0x3c)
   t60 = (v6923 >> 0x20)
   t61 = (v6925 >> (zext<64>(extract<7:0>(v6916)) & 0x3f))
   t62 = (v6932 ^ v6910)
   t63 = (v6939 * v6899)
   t64 = (v6946 ^ v6654)
   t65 = (v7002 + v6994)
   t66 = concat(0x0, (((v6817 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)))
   t67 = concat(0x0, ((((v6817 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) & ((v6891 == 1) ? 0x1 : 0x0)))
   t68 = zext<?>(v7053)
   t69 = (v7097 & v7099)
   t70 = (v7101 + v7101)
   t71 = (v7116 + v7099)
   t72 = (v7118 - v7108)
   t73 = (v7136 * v7138)
   t74 = (v7140 - v7144)
   t75 = (v7178 & v7180)
   t76 = (v7126 & v7180)
   t77 = (v7196 >> 0x28)
   t78 = (v7099 >> 0x27)
   t79 = zext<?>(v7212)
   t80 = zext<?>(v7228)
   t81 = (v7128 & v7180)
   t82 = zext<?>(v7252)
   t83 = zext<?>(v7261)
   t84 = (v7262 << 0x28)
   t85 = (v7237 - v7277)
   t86 = (v7285 + v7270)
   t87 = (v7430 - v7305)
   t88 = (v7731 - v7305)
   t89 = (v7837 - v7839)
   t90 = concat(extract<63:8>(v7793), 0x1)
   t91 = concat(0x7fff001ff0, ((v6891 == 1) ? 0x1 : 0x0))
   t92 = concat(0x7fff001ff0, (((v6891 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)))
   t93 = concat(0x7fff001ff0, ((((v6891 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) & ((v6817 == 1) ? 0x1 : 0x0)))
   t94 = zext<?>(v8153)
   t95 = (v8370 - v8400)
   t96 = (v8443 * v3226)
   t97 = (v8694 * v3369)
   t98 = (v8696 - v8700)
   t99 = -(v8912)
  t100 = (v8934 - v8912)
  t101 = (v9043 - v9031)
  t102 = (v9067 + v9059)
  t103 = (v9515 * v9513)
  t104 = (v9521 >> 0x20)
  t105 = (v9530 >> 0x3c)
  t106 = (v9523 >> (zext<64>(extract<7:0>(v9532)) & 0x3f))
  t107 = (v9539 ^ v9517)
  t108 = (v9546 * v9513)
  t109 = (v9553 ^ v9457)
  t110 = concat(extract<63:8>(v9451), 0x0)
  t111 = (v9568 * v9557)
  t112 = (v9574 ^ v9457)
  t113 = (v9576 ^ v9570)
  t114 = (v9590 * v9557)
  t115 = (v9596 - v9592)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2050)
  t124 = extract<55:48>(v2050)
  t125 = extract<47:40>(v2050)
  t126 = extract<39:32>(v2050)
  t127 = extract<31:24>(v2050)
  t128 = extract<23:16>(v2050)
  t129 = extract<15:8>(v2050)
  t130 = extract<63:56>(v2054)
  t131 = extract<55:48>(v2054)
  t132 = extract<47:40>(v2054)
  t133 = extract<39:32>(v2054)
  t134 = extract<31:24>(v2054)
  t135 = extract<23:16>(v2054)
  t136 = extract<15:8>(v2054)
  t137 = extract<63:56>(v2058)
  t138 = extract<55:48>(v2058)
  t139 = extract<47:40>(v2058)
  t140 = extract<39:32>(v2058)
  t141 = extract<31:24>(v2058)
  t142 = extract<23:16>(v2058)
  t143 = extract<15:8>(v2058)
  t144 = extract<63:56>(v2056)
  t145 = extract<55:48>(v2056)
  t146 = extract<47:40>(v2056)
  t147 = extract<39:32>(v2056)
  t148 = extract<31:24>(v2056)
  t149 = extract<23:16>(v2056)
  t150 = extract<15:8>(v2056)
  t151 = extract<63:56>(v2051)
  t152 = extract<55:48>(v2051)
  t153 = extract<47:40>(v2051)
  t154 = extract<39:32>(v2051)
  t155 = extract<31:24>(v2051)
  t156 = extract<23:16>(v2051)
  t157 = extract<15:8>(v2051)
  t158 = extract<63:56>(v2053)
  t159 = extract<55:48>(v2053)
  t160 = extract<47:40>(v2053)
  t161 = extract<39:32>(v2053)
  t162 = extract<31:24>(v2053)
  t163 = extract<23:16>(v2053)
  t164 = extract<15:8>(v2053)
  t165 = extract<63:56>(v2055)
  t166 = extract<55:48>(v2055)
  t167 = extract<47:40>(v2055)
  t168 = extract<39:32>(v2055)
  t169 = extract<31:24>(v2055)
  t170 = extract<23:16>(v2055)
  t171 = extract<15:8>(v2055)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v2403)
  t180 = extract<55:48>(v2403)
  t181 = extract<47:40>(v2403)
  t182 = extract<39:32>(v2403)
  t183 = extract<31:24>(v2403)
  t184 = extract<23:16>(v2403)
  t185 = extract<15:8>(v2403)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2049)
  t194 = extract<55:48>(v2049)
  t195 = extract<47:40>(v2049)
  t196 = extract<39:32>(v2049)
  t197 = extract<31:24>(v2049)
  t198 = extract<23:16>(v2049)
  t199 = extract<15:8>(v2049)
  t200 = extract<63:56>(v2792)
  t201 = extract<55:48>(v2792)
  t202 = extract<47:40>(v2792)
  t203 = extract<39:32>(v2792)
  t204 = extract<31:24>(v2792)
  t205 = extract<23:16>(v2792)
  t206 = extract<15:8>(v2792)
  t207 = (extract<31:0>(v2974) & 0x261f5e)
  t208 = (v2989 - v2956)
  t209 = (extract<31:0>(v3011) | v2981)
  t210 = (v2956 - v2912)
  t211 = (extract<31:0>(v2965) + zext<?>(v3023))
  t212 = (v3029 - v3013)
  t213 = (v3038 + 0x330faf)
  t214 = extract<63:56>(v3063)
  t215 = extract<55:48>(v3063)
  t216 = extract<47:40>(v3063)
  t217 = extract<39:32>(v3063)
  t218 = extract<31:24>(v3063)
  t219 = extract<23:16>(v3063)
  t220 = extract<15:8>(v3063)
  t221 = extract<63:56>(v3187)
  t222 = extract<55:48>(v3187)
  t223 = extract<47:40>(v3187)
  t224 = extract<39:32>(v3187)
  t225 = extract<31:24>(v3187)
  t226 = extract<23:16>(v3187)
  t227 = extract<15:8>(v3187)
  t228 = extract<63:56>(v3200)
  t229 = extract<55:48>(v3200)
  t230 = extract<47:40>(v3200)
  t231 = extract<39:32>(v3200)
  t232 = extract<31:24>(v3200)
  t233 = extract<23:16>(v3200)
  t234 = extract<15:8>(v3200)
  t235 = extract<63:56>(v3226)
  t236 = extract<55:48>(v3226)
  t237 = extract<47:40>(v3226)
  t238 = extract<39:32>(v3226)
  t239 = extract<31:24>(v3226)
  t240 = extract<23:16>(v3226)
  t241 = extract<15:8>(v3226)
  t242 = extract<63:56>(v3278)
  t243 = extract<55:48>(v3278)
  t244 = extract<47:40>(v3278)
  t245 = extract<39:32>(v3278)
  t246 = extract<31:24>(v3278)
  t247 = extract<23:16>(v3278)
  t248 = extract<15:8>(v3278)
  t249 = extract<63:56>(v3304)
  t250 = extract<55:48>(v3304)
  t251 = extract<47:40>(v3304)
  t252 = extract<39:32>(v3304)
  t253 = extract<31:24>(v3304)
  t254 = extract<23:16>(v3304)
  t255 = extract<15:8>(v3304)
  t256 = extract<63:56>(v3317)
  t257 = extract<55:48>(v3317)
  t258 = extract<47:40>(v3317)
  t259 = extract<39:32>(v3317)
  t260 = extract<31:24>(v3317)
  t261 = extract<23:16>(v3317)
  t262 = extract<15:8>(v3317)
  t263 = extract<63:56>(v3330)
  t264 = extract<55:48>(v3330)
  t265 = extract<47:40>(v3330)
  t266 = extract<39:32>(v3330)
  t267 = extract<31:24>(v3330)
  t268 = extract<23:16>(v3330)
  t269 = extract<15:8>(v3330)
  t270 = extract<63:56>(v3343)
  t271 = extract<55:48>(v3343)
  t272 = extract<47:40>(v3343)
  t273 = extract<39:32>(v3343)
  t274 = extract<31:24>(v3343)
  t275 = extract<23:16>(v3343)
  t276 = extract<15:8>(v3343)
  t277 = extract<63:56>(v3356)
  t278 = extract<55:48>(v3356)
  t279 = extract<47:40>(v3356)
  t280 = extract<39:32>(v3356)
  t281 = extract<31:24>(v3356)
  t282 = extract<23:16>(v3356)
  t283 = extract<15:8>(v3356)
  t284 = extract<63:56>(v3369)
  t285 = extract<55:48>(v3369)
  t286 = extract<47:40>(v3369)
  t287 = extract<39:32>(v3369)
  t288 = extract<31:24>(v3369)
  t289 = extract<23:16>(v3369)
  t290 = extract<15:8>(v3369)
  t291 = extract<63:56>(v3070)
  t292 = extract<55:48>(v3070)
  t293 = extract<47:40>(v3070)
  t294 = extract<39:32>(v3070)
  t295 = extract<31:24>(v3070)
  t296 = extract<23:16>(v3070)
  t297 = extract<15:8>(v3070)
  t298 = (v4853 - v4841)
  t299 = (extract<31:0>(v4834) + zext<?>(v4862))
  t300 = (v6730 - v6737)
  t301 = ((v6745 == 1) ? 0x1 : 0x0)
  t302 = (v6802 - v6809)
  t303 = ((v6817 == 1) ? 0x1 : 0x0)
  t304 = (v6876 - v6883)
  t305 = ((v6891 == 1) ? 0x1 : 0x0)
  t306 = extract<63:56>(v6950)
  t307 = extract<55:48>(v6950)
  t308 = extract<47:40>(v6950)
  t309 = extract<39:32>(v6950)
  t310 = extract<31:24>(v6950)
  t311 = extract<23:16>(v6950)
  t312 = extract<15:8>(v6950)
  t313 = ((((v6817 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) & ((v6891 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v7052)
  t315 = (extract<31:0>(v7205) & 0x3d763d)
  t316 = (v7189 - v7182)
  t317 = (extract<31:0>(v7198) + zext<?>(v7222))
  t318 = (v7189 - v7237)
  t319 = (v7228 - (v7212 + zext<?>(v7246)))
  t320 = (v7252 + 0xff9ebb1e)
  t321 = extract<63:56>(v7793)
  t322 = extract<55:48>(v7793)
  t323 = extract<47:40>(v7793)
  t324 = extract<39:32>(v7793)
  t325 = extract<31:24>(v7793)
  t326 = extract<23:16>(v7793)
  t327 = extract<15:8>(v7793)
  t328 = extract<63:56>(v7864)
  t329 = extract<55:48>(v7864)
  t330 = extract<47:40>(v7864)
  t331 = extract<39:32>(v7864)
  t332 = extract<31:24>(v7864)
  t333 = extract<23:16>(v7864)
  t334 = extract<15:8>(v7864)
  t335 = extract<63:56>(v8027)
  t336 = extract<55:48>(v8027)
  t337 = extract<47:40>(v8027)
  t338 = extract<39:32>(v8027)
  t339 = extract<31:24>(v8027)
  t340 = extract<23:16>(v8027)
  t341 = extract<15:8>(v8027)
  t342 = extract<63:56>(v8062)
  t343 = extract<55:48>(v8062)
  t344 = extract<47:40>(v8062)
  t345 = extract<39:32>(v8062)
  t346 = extract<31:24>(v8062)
  t347 = extract<23:16>(v8062)
  t348 = extract<15:8>(v8062)
  t349 = ((((v6891 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) & ((v6817 == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v8152)
  t351 = extract<63:56>(v8424)
  t352 = extract<55:48>(v8424)
  t353 = extract<47:40>(v8424)
  t354 = extract<39:32>(v8424)
  t355 = extract<31:24>(v8424)
  t356 = extract<23:16>(v8424)
  t357 = extract<15:8>(v8424)
  t358 = extract<63:56>(v8618)
  t359 = extract<55:48>(v8618)
  t360 = extract<47:40>(v8618)
  t361 = extract<39:32>(v8618)
  t362 = extract<31:24>(v8618)
  t363 = extract<23:16>(v8618)
  t364 = extract<15:8>(v8618)
  t365 = extract<63:56>(v8823)
  t366 = extract<55:48>(v8823)
  t367 = extract<47:40>(v8823)
  t368 = extract<39:32>(v8823)
  t369 = extract<31:24>(v8823)
  t370 = extract<23:16>(v8823)
  t371 = extract<15:8>(v8823)
  t372 = extract<63:56>(v8858)
  t373 = extract<55:48>(v8858)
  t374 = extract<47:40>(v8858)
  t375 = extract<39:32>(v8858)
  t376 = extract<31:24>(v8858)
  t377 = extract<23:16>(v8858)
  t378 = extract<15:8>(v8858)
  t379 = extract<63:56>(v8893)
  t380 = extract<55:48>(v8893)
  t381 = extract<47:40>(v8893)
  t382 = extract<39:32>(v8893)
  t383 = extract<31:24>(v8893)
  t384 = extract<23:16>(v8893)
  t385 = extract<15:8>(v8893)
  t386 = extract<63:56>(v8992)
  t387 = extract<55:48>(v8992)
  t388 = extract<47:40>(v8992)
  t389 = extract<39:32>(v8992)
  t390 = extract<31:24>(v8992)
  t391 = extract<23:16>(v8992)
  t392 = extract<15:8>(v8992)
  t393 = extract<63:56>(v9421)
  t394 = extract<55:48>(v9421)
  t395 = extract<47:40>(v9421)
  t396 = extract<39:32>(v9421)
  t397 = extract<31:24>(v9421)
  t398 = extract<23:16>(v9421)
  t399 = extract<15:8>(v9421)
  t400 = extract<63:56>(v9451)
  t401 = extract<55:48>(v9451)
  t402 = extract<47:40>(v9451)
  t403 = extract<39:32>(v9451)
  t404 = extract<31:24>(v9451)
  t405 = extract<23:16>(v9451)
  t406 = extract<15:8>(v9451)
  t407 = extract<7:0>(v9592)
  t408 = (0x2 * extract<7:0>(v9592))
  t409 = (0x3 * extract<7:0>(v9592))
  t410 = (0x4 * extract<7:0>(v9592))
  t411 = (0x5 * extract<7:0>(v9592))
  t412 = (0x6 * extract<7:0>(v9592))
  t413 = (0x7 * extract<7:0>(v9592))
  t414 = (0x8 * extract<7:0>(v9592))
  t415 = (0x9 * extract<7:0>(v9592))
  t416 = (0xa * extract<7:0>(v9592))
  t417 = (0xb * extract<7:0>(v9592))
  t418 = (0xc * extract<7:0>(v9592))
  t419 = (0xd * extract<7:0>(v9592))
  t420 = (0xe * extract<7:0>(v9592))
  t421 = (0xf * extract<7:0>(v9592))
  t422 = (0x10 * extract<7:0>(v9592))
  t423 = (0x11 * extract<7:0>(v9592))
  t424 = (0x12 * extract<7:0>(v9592))
  t425 = (0x13 * extract<7:0>(v9592))
  t426 = (0x14 * extract<7:0>(v9592))
  t427 = (0x15 * extract<7:0>(v9592))
  t428 = (0x16 * extract<7:0>(v9592))
  t429 = (0x17 * extract<7:0>(v9592))
  t430 = (0x18 * extract<7:0>(v9592))
  t431 = (0x19 * extract<7:0>(v9592))
  t432 = (0x1a * extract<7:0>(v9592))
  t433 = (0x1b * extract<7:0>(v9592))
  t434 = (0x1c * extract<7:0>(v9592))
  t435 = (0x1d * extract<7:0>(v9592))
  t436 = (0x1e * extract<7:0>(v9592))
  t437 = (0x1f * extract<7:0>(v9592))
  t438 = (0x20 * extract<7:0>(v9592))
  t439 = (0x21 * extract<7:0>(v9592))
  t440 = (0x22 * extract<7:0>(v9592))
  t441 = (0x23 * extract<7:0>(v9592))
  t442 = (0x24 * extract<7:0>(v9592))
  t443 = (0x25 * extract<7:0>(v9592))
  t444 = (0x26 * extract<7:0>(v9592))
  t445 = (0x27 * extract<7:0>(v9592))
  t446 = (0x28 * extract<7:0>(v9592))
  t447 = (0x29 * extract<7:0>(v9592))
  t448 = (0x2a * extract<7:0>(v9592))
  t449 = (0x2b * extract<7:0>(v9592))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019553e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14229ceed: mov rbp, rsp
    rbp = v2770;

    // 0x14229cef7: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14229ceff: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14229cf3f: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14229cf4e: mov rax, r13
    rax = v2864;

    // 0x14229cf68: add r8, rcx
    r8 = v2896;

    // 0x14229cf7c: mov rsi, r11
    rsi = v2792;

    // 0x14229cf7f: and rsi, rcx
    rsi = t1;

    // 0x14229cf82: add rsi, rsi
    rsi = t2;

    // 0x14229cf85: lea rax, [r11 + rcx]
    rax = t3;

    // 0x14229cf89: mov rdi, rax
    rdi = v2942;

    // 0x14229cf8c: sub rax, rsi
    rax = t4;

    // 0x14229cf99: and rdi, r10
    rdi = t5;

    // 0x14229cf9c: mov r9, r11
    r9 = v2792;

    // 0x14229cf9f: shr r9, 0x2a
    r9 = t6;

    // 0x14229cfa3: mov rsi, r11
    rsi = v2792;

    // 0x14229cfa6: shr rsi, 0x29
    rsi = t7;

    // 0x14229cfaa: and esi, 0x261f5e
    rsi = t8;

    // 0x14229cfb0: and rax, r10
    rax = t9;

    // 0x14229cfb8: seta bl
    rbx = t10;

    // 0x14229cfbb: or ebx, esi
    rbx = t11;

    // 0x14229cfc0: adc r9d, 0
    r9 = t12;

    // 0x14229cfc4: sub r9d, ebx
    r9 = t13;

    // 0x14229cfc7: add r9d, 0x330faf
    r9 = t14;

    // 0x14229cfce: shl r9, 0x2a
    r9 = t15;

    // 0x14229cfd2: or r9, rax
    r9 = t16;

    // 0x14229cfd5: mov rdi, r9
    rdi = v3063;

    // 0x14229d012: mov r9, r10
    r9 = v3094;

    // 0x14229d031: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14229d039: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14229d042: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14229d05a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14229d063: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14229d090: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v2051;

    // 0x14229d09f: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14229d0ab: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x14229d0ba: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x14229d0c9: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x14229d0d8: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x14229d0e7: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14229d0f6: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x14229d11f: mov rcx, r10
    rcx = v3094;

    // 0x14229d12a: mov r8, rcx
    r8 = v3420;

    // 0x14229d14a: mov r14, rcx
    r14 = v3458;

    // 0x14229d164: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2847;

    // 0x14229d178: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x14229d186: sub rcx, r14
    rcx = v3539;

    // 0x14229d18c: add r11, r14
    r11 = v3555;

    // 0x14229d19a: add r11, rcx
    r11 = v3563;

    // 0x14229d1db: add rcx, rdx
    rcx = v3640;

    // 0x14229d1de: mov r15, r10
    r15 = v3094;

    // 0x14229d243: mov rdx, rsi
    rdx = v3783;

    // 0x14229d24d: imul rdx, r14
    rdx = v3787;

    // 0x14229d256: mov rdx, r15
    rdx = v3660;

    // 0x14229d290: mov r15, r11
    r15 = v3758;

    // 0x14229d296: mov r11, rsi
    r11 = v3783;

    // 0x14229d29c: imul r11, r14
    r11 = v3904;

    // 0x14229d2a7: mov rsi, rdx
    rsi = v3803;

    // 0x14229d2e7: imul r15, r14
    r15 = v4015;

    // 0x14229d2f3: mov rdx, rsi
    rdx = v3918;

    // 0x14229d304: mov r10, r9
    r10 = v3129;

    // 0x14229d30e: mov r12, rax
    r12 = v4057;

    // 0x14229d325: mov r9, r8
    r9 = v3437;

    // 0x14229d346: imul rsi, r14
    rsi = v4141;

    // 0x14229d354: mov r8, rdx
    r8 = v4031;

    // 0x14229d36e: mov r12, rdx
    r12 = v4196;

    // 0x14229d3a4: imul rax, r14
    rax = v4265;

    // 0x14229d403: mov r15, r9
    r15 = v4112;

    // 0x14229d426: mov rax, r11
    rax = v4428;

    // 0x14229d42c: imul rax, r14
    rax = v4432;

    // 0x14229d440: mov rdi, r8
    rdi = v4157;

    // 0x14229d455: mov r9, qword ptr [rbp - 0x40]
    r9 = v4059;

    // 0x14229d45d: mov rsi, rcx
    rsi = v4491;

    // 0x14229d475: mov r8, r15
    r8 = v4391;

    // 0x14229d485: mov rcx, r11
    rcx = v4428;

    // 0x14229d48b: imul rcx, r14
    rcx = v4560;

    // 0x14229d4b6: mov rsi, rcx
    rsi = v4624;

    // 0x14229d4db: mov rcx, r11
    rcx = v4428;

    // 0x14229d4e1: imul rcx, r14
    rcx = v4691;

    // 0x14229d501: mov rsi, r9
    rsi = v4489;

    // 0x14229d506: mov rax, rsi
    rax = v4746;

    // 0x14229d533: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3226;

    // 0x14229d537: mov rax, rcx
    rax = v4830;

    // 0x14229d53a: shr rax, 0x28
    rax = t17;

    // 0x14229d543: add rcx, rsi
    rcx = t18;

    // 0x14229d550: and rcx, rdi
    rcx = t19;

    // 0x14229d556: adc eax, 0
    rax = t20;

    // 0x14229d559: shl rax, 0x28
    rax = t21;

    // 0x14229d55d: sub rcx, r11
    rcx = t22;

    // 0x14229d560: add rcx, rax
    rcx = t23;

    // 0x14229d563: sub rcx, rdx
    rcx = v4892;

    // 0x14229d566: mov r13, qword ptr [rbp - 0x88]
    r13 = v3537;

    // 0x14229d571: lea rsi, [rdx + r11]
    rsi = v4428;

    // 0x14229d575: add rsi, rcx
    rsi = v4914;

    // 0x14229d585: mov r12, qword ptr [rbp - 0x38]
    r12 = v2794;

    // 0x14229d590: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2860;

    // 0x14229d597: mov rax, r8
    rax = v4945;

    // 0x14229d59d: mov r14, r11
    r14 = v4428;

    // 0x14229d5b0: sub rdi, rdx
    rdi = v4968;

    // 0x14229d5b3: sub rdi, rcx
    rdi = v4976;

    // 0x14229d5ef: mov r10, rcx
    r10 = v5006;

    // 0x14229d5f2: mov r11, rcx
    r11 = v5006;

    // 0x14229d5f5: xor r10, r9
    r10 = v5035;

    // 0x14229d5fc: mov rcx, r10
    rcx = v5048;

    // 0x14229d603: mov rdi, r10
    rdi = v5048;

    // 0x14229d62b: mov r9, r11
    r9 = v5039;

    // 0x14229d62e: xor r9, rsi
    r9 = v5098;

    // 0x14229d635: mov rcx, r9
    rcx = v5109;

    // 0x14229d63c: mov r10, r9
    r10 = v5109;

    // 0x14229d667: mov r10, r11
    r10 = v5039;

    // 0x14229d66a: mov rbx, r11
    rbx = v5039;

    // 0x14229d674: xor r10, r9
    r10 = v5165;

    // 0x14229d67b: mov rcx, r10
    rcx = v5189;

    // 0x14229d682: mov r11, r10
    r11 = v5189;

    // 0x14229d6a6: or rcx, rsi
    rcx = v5158;

    // 0x14229d6be: mov r9, rbx
    r9 = v5169;

    // 0x14229d6c1: xor r9, rsi
    r9 = v5270;

    // 0x14229d6c8: mov rcx, r9
    rcx = v5281;

    // 0x14229d6cf: mov r10, r9
    r10 = v5281;

    // 0x14229d712: imul r8, rdx
    r8 = v5079;

    // 0x14229d72d: add r14, rcx
    r14 = v4957;

    // 0x14229d737: sub rdx, rcx
    rdx = v5413;

    // 0x14229d747: mov rbx, rax
    rbx = v5454;

    // 0x14229d788: mov r9, rcx
    r9 = v5510;

    // 0x14229d795: mov r14, qword ptr [rbp - 0x48]
    r14 = v3291;

    // 0x14229d799: mov rsi, r14
    rsi = v5522;

    // 0x14229d79c: xor rsi, rax
    rsi = v5520;

    // 0x14229d7a3: mov rcx, rsi
    rcx = v5533;

    // 0x14229d7aa: mov r8, rsi
    r8 = v5533;

    // 0x14229d7bc: add r9, rdx
    r9 = v5518;

    // 0x14229d7cd: mov r11, r8
    r11 = v5603;

    // 0x14229d7da: mov rsi, r14
    rsi = v5522;

    // 0x14229d7dd: xor rsi, rax
    rsi = v5609;

    // 0x14229d7e4: mov rcx, rsi
    rcx = v5620;

    // 0x14229d7eb: mov rdx, rsi
    rdx = v5620;

    // 0x14229d7ff: mov r9, r14
    r9 = v5522;

    // 0x14229d802: xor r9, r8
    r9 = v5649;

    // 0x14229d809: mov rcx, r9
    rcx = v5660;

    // 0x14229d810: mov r10, r9
    r10 = v5660;

    // 0x14229d842: mov rsi, r14
    rsi = v5522;

    // 0x14229d845: xor rsi, rax
    rsi = v5727;

    // 0x14229d84c: mov rcx, rsi
    rcx = v5738;

    // 0x14229d853: mov r9, rsi
    r9 = v5738;

    // 0x14229d8a6: mov r9, r14
    r9 = v5522;

    // 0x14229d8a9: xor r9, r8
    r9 = v5853;

    // 0x14229d8b0: mov rcx, r9
    rcx = v5864;

    // 0x14229d8b7: mov r10, r9
    r10 = v5864;

    // 0x14229d8e2: mov rbx, rcx
    rbx = v5925;

    // 0x14229d8f6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4352;

    // 0x14229d8fd: mov r8, r11
    r8 = v5947;

    // 0x14229d900: xor r8, rsi
    r8 = v5945;

    // 0x14229d907: mov rcx, r8
    rcx = v5958;

    // 0x14229d90e: mov rdx, r8
    rdx = v5958;

    // 0x14229d925: mov r10, r11
    r10 = v5947;

    // 0x14229d928: xor r10, r9
    r10 = v5994;

    // 0x14229d92f: mov rcx, r10
    rcx = v6005;

    // 0x14229d936: mov r8, r10
    r8 = v6005;

    // 0x14229d958: mov r9, r11
    r9 = v5947;

    // 0x14229d95b: xor r9, rsi
    r9 = v6056;

    // 0x14229d962: mov rcx, r9
    rcx = v6067;

    // 0x14229d969: mov r10, r9
    r10 = v6067;

    // 0x14229d99b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2847;

    // 0x14229d9af: sub r8, rax
    r8 = v6147;

    // 0x14229d9d5: mov r9, r11
    r9 = v5947;

    // 0x14229d9d8: xor r9, rsi
    r9 = v6194;

    // 0x14229d9df: mov rcx, r9
    rcx = v6205;

    // 0x14229d9e6: mov r10, r9
    r10 = v6205;

    // 0x14229da16: mov r10, rcx
    r10 = v6286;

    // 0x14229da23: mov r9, r11
    r9 = v5947;

    // 0x14229da26: xor r9, rsi
    r9 = v6290;

    // 0x14229da2d: mov rcx, r9
    rcx = v6301;

    // 0x14229da34: mov r11, r9
    r11 = v6301;

    // 0x14229da59: add r8, rax
    r8 = v6132;

    // 0x14229da5c: mov rax, r11
    rax = v6361;

    // 0x14229da5f: sub rax, r8
    rax = v6387;

    // 0x14229da73: add rsi, r8
    rsi = v6379;

    // 0x14229da80: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5039;

    // 0x14229da87: xor rdx, rax
    rdx = v6419;

    // 0x14229da8e: mov rcx, rdx
    rcx = v6430;

    // 0x14229da95: mov r8, rdx
    r8 = v6430;

    // 0x14229daa9: mov rdi, r8
    rdi = v6470;

    // 0x14229dab3: mov r11, r13
    r11 = v4908;

    // 0x14229dac6: sub rax, rsi
    rax = v6501;

    // 0x14229dad7: sub rdi, rsi
    rdi = v6477;

    // 0x14229dada: sub rdi, rax
    rdi = v6528;

    // 0x14229dae7: mov r13, qword ptr [rbp - 0x28]
    r13 = v3226;

    // 0x14229daeb: mov r10, r13
    r10 = v6546;

    // 0x14229daee: xor r10, r9
    r10 = t24;

    // 0x14229daf1: imul r10, r9
    r10 = t25;

    // 0x14229daf5: mov rcx, r10
    rcx = v6557;

    // 0x14229daf8: shr rcx, 0x3c
    rcx = t26;

    // 0x14229dafc: mov rdx, r10
    rdx = v6557;

    // 0x14229daff: shr rdx, 0x20
    rdx = t27;

    // 0x14229db03: shr rdx, cl
    rdx = t28;

    // 0x14229db13: xor rdx, r10
    rdx = t29;

    // 0x14229db16: imul rdx, r9
    rdx = t30;

    // 0x14229db24: mov r9, r13
    r9 = v6546;

    // 0x14229db27: xor r9, rdi
    r9 = t31;

    // 0x14229db2a: imul r9, rdi
    r9 = t32;

    // 0x14229db2e: mov rcx, r9
    rcx = v6618;

    // 0x14229db31: shr rcx, 0x3c
    rcx = t33;

    // 0x14229db35: mov r15, r9
    r15 = v6618;

    // 0x14229db38: shr r15, 0x20
    r15 = t34;

    // 0x14229db3c: shr r15, cl
    r15 = t35;

    // 0x14229db3f: xor r15, r9
    r15 = t36;

    // 0x14229db42: imul r15, rdi
    r15 = t37;

    // 0x14229db46: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5374;

    // 0x14229db58: mov r12, qword ptr [rbp - 0x80]
    r12 = v4943;

    // 0x14229db63: add rdi, rsi
    rdi = v6411;

    // 0x14229db70: sub r10, rdi
    r10 = v6703;

    // 0x14229db81: xor rdx, r15
    rdx = t38;

    // 0x14229db9f: mov r9, r13
    r9 = v6546;

    // 0x14229dba2: xor r9, rdx
    r9 = t39;

    // 0x14229dba5: imul r9, rdx
    r9 = t40;

    // 0x14229dba9: mov rcx, r9
    rcx = v6762;

    // 0x14229dbac: shr rcx, 0x3c
    rcx = t41;

    // 0x14229dbb0: mov r11, r9
    r11 = v6762;

    // 0x14229dbb3: shr r11, 0x20
    r11 = t42;

    // 0x14229dbb7: shr r11, cl
    r11 = t43;

    // 0x14229dbba: xor r11, r9
    r11 = t44;

    // 0x14229dbbd: imul r11, rdx
    r11 = t45;

    // 0x14229dbc1: xor r11, r15
    r11 = t46;

    // 0x14229dbd1: sete r14b
    r14 = t47;

    // 0x14229dbe3: mov r9, r13
    r9 = v6546;

    // 0x14229dbe6: xor r9, rdx
    r9 = t48;

    // 0x14229dbe9: imul r9, rdx
    r9 = t49;

    // 0x14229dbed: mov rcx, r9
    rcx = v6836;

    // 0x14229dbf0: shr rcx, 0x3c
    rcx = t50;

    // 0x14229dbf4: mov r11, r9
    r11 = v6836;

    // 0x14229dbf7: shr r11, 0x20
    r11 = t51;

    // 0x14229dbfb: shr r11, cl
    r11 = t52;

    // 0x14229dbfe: xor r11, r9
    r11 = t53;

    // 0x14229dc01: imul r11, rdx
    r11 = t54;

    // 0x14229dc05: xor r11, r15
    r11 = t55;

    // 0x14229dc15: sete bl
    rbx = t56;

    // 0x14229dc25: mov r9, r13
    r9 = v6546;

    // 0x14229dc28: xor r9, rdx
    r9 = t57;

    // 0x14229dc2b: imul r9, rdx
    r9 = t58;

    // 0x14229dc2f: mov rcx, r9
    rcx = v6910;

    // 0x14229dc32: shr rcx, 0x3c
    rcx = t59;

    // 0x14229dc36: mov r11, r9
    r11 = v6910;

    // 0x14229dc39: shr r11, 0x20
    r11 = t60;

    // 0x14229dc3d: shr r11, cl
    r11 = t61;

    // 0x14229dc40: xor r11, r9
    r11 = t62;

    // 0x14229dc43: imul r11, rdx
    r11 = t63;

    // 0x14229dc47: xor r11, r15
    r11 = t64;

    // 0x14229dc51: mov rcx, r11
    rcx = v6950;

    // 0x14229dc54: sub rcx, rsi
    rcx = v6968;

    // 0x14229dc57: sub rcx, rax
    rcx = v6970;

    // 0x14229dc5a: sub rcx, r8
    rcx = v6978;

    // 0x14229dc5d: sub rcx, r10
    rcx = v6986;

    // 0x14229dc6a: add rax, rcx
    rax = t65;

    // 0x14229dc6d: add rdi, qword ptr [rbp - 0x50]
    rdi = v3174;

    // 0x14229dc71: add rdi, r10
    rdi = v7012;

    // 0x14229dc81: and r14b, byte ptr [rbp - 1]
    r14 = t66;

    // 0x14229dc85: and r14b, bl
    r14 = t67;

    // 0x14229dc88: movzx r13d, r14b
    r13 = t68;

    // 0x14229dc9a: add rdx, rax
    rdx = v7030;

    // 0x14229dcae: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2792;

    // 0x14229dcb5: and rax, r8
    rax = t69;

    // 0x14229dcb8: add rax, rax
    rax = t70;

    // 0x14229dcc5: add rdx, r8
    rdx = t71;

    // 0x14229dcc8: mov rcx, rdx
    rcx = v7118;

    // 0x14229dccb: sub rdx, rax
    rdx = t72;

    // 0x14229dcd8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3187;

    // 0x14229dcdc: imul rax, rbx
    rax = t73;

    // 0x14229dce0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3330;

    // 0x14229dce7: sub rax, r9
    rax = t74;

    // 0x14229dcea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6157;

    // 0x14229dcee: or rsi, qword ptr [rbp - 0x20]
    rsi = v6332;

    // 0x14229dcfa: mov rsi, r8
    rsi = v7099;

    // 0x14229dd07: and rsi, r11
    rsi = t75;

    // 0x14229dd0a: and rcx, r11
    rcx = t76;

    // 0x14229dd0d: mov rdi, r8
    rdi = v7099;

    // 0x14229dd10: shr rdi, 0x28
    rdi = t77;

    // 0x14229dd14: shr r8, 0x27
    r8 = t78;

    // 0x14229dd18: and r8d, 0x3d763d
    r8 = t79;

    // 0x14229dd22: adc edi, 0
    rdi = t80;

    // 0x14229dd25: and rdx, r11
    rdx = t81;

    // 0x14229dd2b: sbb edi, r8d
    rdi = t82;

    // 0x14229dd2e: add edi, 0xff9ebb1e
    rdi = t83;

    // 0x14229dd34: shl rdi, 0x28
    rdi = t84;

    // 0x14229dd38: add rax, r9
    rax = v7144;

    // 0x14229dd3b: sub rdx, rax
    rdx = t85;

    // 0x14229dd3e: add rdx, rdi
    rdx = t86;

    // 0x14229dd49: add rdx, rax
    rdx = v7277;

    // 0x14229dd51: mov r12, qword ptr [rbp - 0x48]
    r12 = v3291;

    // 0x14229dd55: mov rdi, r12
    rdi = v7315;

    // 0x14229dd5b: mov rcx, r12
    rcx = v7315;

    // 0x14229dd6c: mov r8, rsi
    r8 = v7342;

    // 0x14229dd81: add r8, rax
    r8 = v7355;

    // 0x14229dd8b: mov r10, r9
    r10 = v7378;

    // 0x14229dd92: add r10, r8
    r10 = v7370;

    // 0x14229dd9f: mov rax, r10
    rax = v7391;

    // 0x14229dda5: add rax, rax
    rax = v7403;

    // 0x14229dda8: lea r15, [r10 + r11]
    r15 = v7399;

    // 0x14229ddac: mov r11, r15
    r11 = v7418;

    // 0x14229ddaf: sub r15, rax
    r15 = v7418;

    // 0x14229ddb2: mov rax, rbx
    rax = v7138;

    // 0x14229ddb5: sub rax, rdx
    rax = t87;

    // 0x14229ddc1: or r13, qword ptr [rbp - 0xa8]
    r13 = v6713;

    // 0x14229ddc8: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x14229de26: mov rsi, rax
    rsi = v7490;

    // 0x14229de78: mov rax, qword ptr [rbp - 0x120]
    rax = v5425;

    // 0x14229de7f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5577;

    // 0x14229de86: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5794;

    // 0x14229de91: sub rsi, rdx
    rsi = t88;

    // 0x14229de94: mov rax, qword ptr [rbp - 0x30]
    rax = v7440;

    // 0x14229de98: sub rsi, rax
    rsi = v7755;

    // 0x14229de9b: add rax, rdx
    rax = v7305;

    // 0x14229dea2: add rax, rsi
    rax = v7773;

    // 0x14229dea5: mov rcx, rax
    rcx = v7785;

    // 0x14229deb2: mov r15, qword ptr [rbp - 0x38]
    r15 = v2794;

    // 0x14229dec3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2860;

    // 0x14229ded4: mov rax, rdx
    rax = v7818;

    // 0x14229ded7: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3200;

    // 0x14229dede: sub rax, rdx
    rax = t89;

    // 0x14229dee9: add rax, rdx
    rax = v7839;

    // 0x14229deec: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3213;

    // 0x14229def3: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4444;

    // 0x14229defa: sub rsi, rdi
    rsi = v7872;

    // 0x14229defd: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6268;

    // 0x14229df0b: mov r11, qword ptr [rbp - 0x158]
    r11 = v2673;

    // 0x14229df12: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7078;

    // 0x14229df29: setne cl
    rcx = t90;

    // 0x14229df2f: or cl, dl
    rcx = t90;

    // 0x14229df35: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6511;

    // 0x14229df3c: or r13, rbx
    r13 = v7959;

    // 0x14229df42: or r13, rcx
    r13 = v7968;

    // 0x14229df45: mov r12, qword ptr [rbp - 0x10]
    r12 = v6660;

    // 0x14229df49: or r13, r12
    r13 = v7970;

    // 0x14229df4c: mov rax, rsi
    rax = v7876;

    // 0x14229df4f: imul rax, r13
    rax = v7986;

    // 0x14229df53: add rax, rdi
    rax = v7988;

    // 0x14229df5a: mov rax, qword ptr [rbp - 0x28]
    rax = v3226;

    // 0x14229df5e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4703;

    // 0x14229df65: sub rax, rdx
    rax = v8011;

    // 0x14229df68: imul rax, r13
    rax = v8015;

    // 0x14229df6c: add rax, rdx
    rax = v8023;

    // 0x14229df73: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x14229df7a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4378;

    // 0x14229df81: sub rax, rdx
    rax = v8046;

    // 0x14229df84: imul rax, r13
    rax = v8050;

    // 0x14229df88: add rax, rdx
    rax = v8058;

    // 0x14229dfa0: imul rax, r13
    rax = v8083;

    // 0x14229dfbc: mov r9, qword ptr [rbp - 0x178]
    r9 = v3265;

    // 0x14229dfc3: sub r9, rsi
    r9 = v8114;

    // 0x14229dfcb: mov r8, qword ptr [rbp - 0x180]
    r8 = v3252;

    // 0x14229dfd2: sbb r8, rdi
    r8 = v8126;

    // 0x14229dfd5: mov al, byte ptr [rbp - 3]
    rax = t91;

    // 0x14229dfd8: and al, byte ptr [rbp - 1]
    rax = t92;

    // 0x14229dfdb: and al, byte ptr [rbp - 4]
    rax = t93;

    // 0x14229dfde: movzx eax, al
    rax = t94;

    // 0x14229dfe1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4943;

    // 0x14229dfe7: mov r14, qword ptr [rbp - 0x88]
    r14 = v3537;

    // 0x14229e00d: add rdx, r8
    rdx = v8218;

    // 0x14229e010: add rax, rsi
    rax = v8112;

    // 0x14229e02e: add r10, r10
    r10 = v8275;

    // 0x14229e031: sub rcx, r10
    rcx = v8273;

    // 0x14229e039: add rax, rcx
    rax = v8298;

    // 0x14229e049: mov rdx, rcx
    rdx = v8310;

    // 0x14229e053: mov rsi, rax
    rsi = v8300;

    // 0x14229e07e: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3278;

    // 0x14229e085: sub rax, rdx
    rax = t95;

    // 0x14229e088: add rax, rcx
    rax = v8402;

    // 0x14229e08b: mov r14, qword ptr [rbp - 0x78]
    r14 = v7455;

    // 0x14229e093: add rax, rdx
    rax = v8400;

    // 0x14229e0a7: imul rax, qword ptr [rbp - 0x28]
    rax = t96;

    // 0x14229e0ac: mov r10, qword ptr [rbp - 0x48]
    r10 = v3291;

    // 0x14229e0b0: sub rax, r10
    rax = v8445;

    // 0x14229e0b3: mov r8, qword ptr [rbp - 0x18]
    r8 = v7156;

    // 0x14229e0cc: sub rsi, rdx
    rsi = v8467;

    // 0x14229e0e0: add rax, rcx
    rax = v8494;

    // 0x14229e0ea: mov r9, r12
    r9 = v7977;

    // 0x14229e0fa: sub rsi, rdx
    rsi = v8522;

    // 0x14229e0fd: sub rsi, rcx
    rsi = v8529;

    // 0x14229e100: sub rsi, rax
    rsi = v8537;

    // 0x14229e110: add rcx, rdx
    rcx = v8474;

    // 0x14229e113: add rcx, rax
    rcx = v8514;

    // 0x14229e11a: add rcx, rdi
    rcx = v8579;

    // 0x14229e124: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3304;

    // 0x14229e12b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4572;

    // 0x14229e132: sub rax, rcx
    rax = v8602;

    // 0x14229e135: imul rax, r13
    rax = v8606;

    // 0x14229e139: add rax, rcx
    rax = v8614;

    // 0x14229e143: mov rax, qword ptr [rbp - 0xa0]
    rax = v5039;

    // 0x14229e14a: mov rcx, rax
    rcx = v8637;

    // 0x14229e14d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5809;

    // 0x14229e151: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3174;

    // 0x14229e16f: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3317;

    // 0x14229e176: sub r12, rdi
    r12 = v8684;

    // 0x14229e183: imul rax, qword ptr [rbp - 0xd8]
    rax = t97;

    // 0x14229e18b: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3063;

    // 0x14229e192: sub rax, r14
    rax = t98;

    // 0x14229e1b9: add r10, r15
    r10 = v8724;

    // 0x14229e1c0: or r8, rbx
    r8 = v7959;

    // 0x14229e1c3: or r8, r9
    r8 = v8518;

    // 0x14229e1ca: mov r12, qword ptr [rbp - 0x30]
    r12 = v7818;

    // 0x14229e1ce: sub r12, rdi
    r12 = v8756;

    // 0x14229e1d1: add rdi, r8
    rdi = v8752;

    // 0x14229e1d4: sub r12, r8
    r12 = v8758;

    // 0x14229e1d7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7455;

    // 0x14229e1df: add r12, rdi
    r12 = v8766;

    // 0x14229e1e9: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3330;

    // 0x14229e1f0: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4352;

    // 0x14229e1f7: sub rdi, r8
    rdi = v8807;

    // 0x14229e1fa: imul rdi, r13
    rdi = v8811;

    // 0x14229e1fe: add rdi, r8
    rdi = v8819;

    // 0x14229e208: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3343;

    // 0x14229e20f: mov r8, qword ptr [rbp - 0x188]
    r8 = v4339;

    // 0x14229e216: sub rdi, r8
    rdi = v8842;

    // 0x14229e219: imul rdi, r13
    rdi = v8846;

    // 0x14229e21d: add rdi, r8
    rdi = v8854;

    // 0x14229e227: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3356;

    // 0x14229e22e: mov r8, qword ptr [rbp - 0x190]
    r8 = v4365;

    // 0x14229e235: sub rdi, r8
    rdi = v8877;

    // 0x14229e238: imul rdi, r13
    rdi = v8881;

    // 0x14229e23c: add rdi, r8
    rdi = v8889;

    // 0x14229e246: add rax, r14
    rax = v8700;

    // 0x14229e249: sub rcx, rax
    rcx = t99;

    // 0x14229e24c: mov rdi, rcx
    rdi = v8920;

    // 0x14229e253: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3369;

    // 0x14229e25a: sub r8, rax
    r8 = t100;

    // 0x14229e25d: sub r8, rdi
    r8 = v8936;

    // 0x14229e264: sub rcx, rdi
    rcx = v8920;

    // 0x14229e267: sub rcx, r8
    rcx = v8956;

    // 0x14229e26e: add rdi, rax
    rdi = v8912;

    // 0x14229e271: add rdi, r8
    rdi = v8976;

    // 0x14229e274: add rdi, rcx
    rdi = v8984;

    // 0x14229e27e: mov rax, qword ptr [rbp - 0x40]
    rax = v5809;

    // 0x14229e282: add rax, rsi
    rax = v9011;

    // 0x14229e285: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6470;

    // 0x14229e28f: mov rcx, rax
    rcx = v9013;

    // 0x14229e29f: mov r8, qword ptr [rbp - 0x110]
    r8 = v6950;

    // 0x14229e2a6: sub r8, rcx
    r8 = t101;

    // 0x14229e2ad: mov rdi, r9
    rdi = v8518;

    // 0x14229e2b0: sub r8, rax
    r8 = v9045;

    // 0x14229e2bd: add rcx, r8
    rcx = t102;

    // 0x14229e2c0: add rsi, qword ptr [rbp - 0x28]
    rsi = v8645;

    // 0x14229e2c4: add rsi, rax
    rsi = v9077;

    // 0x14229e2d4: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7056;

    // 0x14229e2df: add rax, rcx
    rax = v9095;

    // 0x14229e321: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3239;

    // 0x14229e328: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3174;

    // 0x14229e33c: add rcx, rax
    rcx = v9186;

    // 0x14229e346: sub r15, r10
    r15 = v8720;

    // 0x14229e353: add rax, r15
    rax = v9221;

    // 0x14229e35a: sub r15, rax
    r15 = v9213;

    // 0x14229e367: add rcx, r15
    rcx = v9243;

    // 0x14229e36e: sub r15, rcx
    r15 = v9235;

    // 0x14229e37b: add rsi, r15
    rsi = v9265;

    // 0x14229e390: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5925;

    // 0x14229e39b: sub r15, rsi
    r15 = v9257;

    // 0x14229e39e: add r15, rdi
    r15 = v9279;

    // 0x14229e3a5: add r8, r9
    r8 = v9172;

    // 0x14229e3a8: add r8, r10
    r8 = v9307;

    // 0x14229e3ab: add r8, rax
    r8 = v9315;

    // 0x14229e3ae: add r8, rcx
    r8 = v9323;

    // 0x14229e3b1: add r8, rsi
    r8 = v9331;

    // 0x14229e3b4: add r8, r15
    r8 = v9339;

    // 0x14229e3cb: mov r12, r11
    r12 = v7893;

    // 0x14229e3d5: pop rbp
    rbp = v2057;

    // 0x14044433b: mov rsp, r12
    rsp = v9373;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7793;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7864;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7992;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8027;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8062;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8424;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8583;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8618;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8788;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8823;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8858;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8893;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8992;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v9401;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v9457;

    // 0x14000b692: imul r9, r8
    r9 = t103;

    // 0x14000b696: mov r10, r9
    r10 = v9517;

    // 0x14000b699: shr r10, 0x20
    r10 = t104;

    // 0x14000b69d: mov rcx, r9
    rcx = v9517;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t105;

    // 0x14000b6a4: shr r10, cl
    r10 = t106;

    // 0x14000b6a7: xor r10, r9
    r10 = t107;

    // 0x14000b6aa: imul r10, r8
    r10 = t108;

    // 0x14000b6ae: xor r10, rdx
    r10 = t109;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t110;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t111;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t112;

    // 0x14000b6d8: xor rcx, rax
    rcx = t113;

    // 0x14000b6e5: imul rax, r10
    rax = t114;

    // 0x14000b6f0: sub rdx, rax
    rdx = t115;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t116;
    *(uint8_t*)0x7fff001fee4e = t117;
    *(uint8_t*)0x7fff001fee4d = t118;
    *(uint8_t*)0x7fff001fee4c = t119;
    *(uint8_t*)0x7fff001fee4b = t120;
    *(uint8_t*)0x7fff001fee4a = t121;
    *(uint8_t*)0x7fff001fee49 = t122;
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
    *(uint8_t*)0x7fff001fee77 = t123;
    *(uint8_t*)0x7fff001fee76 = t124;
    *(uint8_t*)0x7fff001fee75 = t125;
    *(uint8_t*)0x7fff001fee74 = t126;
    *(uint8_t*)0x7fff001fee73 = t127;
    *(uint8_t*)0x7fff001fee72 = t128;
    *(uint8_t*)0x7fff001fee71 = t129;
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
    *(uint8_t*)0x7fff001fee97 = t130;
    *(uint8_t*)0x7fff001fee96 = t131;
    *(uint8_t*)0x7fff001fee95 = t132;
    *(uint8_t*)0x7fff001fee94 = t133;
    *(uint8_t*)0x7fff001fee93 = t134;
    *(uint8_t*)0x7fff001fee92 = t135;
    *(uint8_t*)0x7fff001fee91 = t136;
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
    *(uint8_t*)0x7fff001feecf = t137;
    *(uint8_t*)0x7fff001feece = t138;
    *(uint8_t*)0x7fff001feecd = t139;
    *(uint8_t*)0x7fff001feecc = t140;
    *(uint8_t*)0x7fff001feecb = t141;
    *(uint8_t*)0x7fff001feeca = t142;
    *(uint8_t*)0x7fff001feec9 = t143;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t144;
    *(uint8_t*)0x7fff001fee26 = t145;
    *(uint8_t*)0x7fff001fee25 = t146;
    *(uint8_t*)0x7fff001fee24 = t147;
    *(uint8_t*)0x7fff001fee23 = t148;
    *(uint8_t*)0x7fff001fee22 = t149;
    *(uint8_t*)0x7fff001fee21 = t150;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t151;
    *(uint8_t*)0x7fff001fef2e = t152;
    *(uint8_t*)0x7fff001fef2d = t153;
    *(uint8_t*)0x7fff001fef2c = t154;
    *(uint8_t*)0x7fff001fef2b = t155;
    *(uint8_t*)0x7fff001fef2a = t156;
    *(uint8_t*)0x7fff001fef29 = t157;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t158;
    *(uint8_t*)0x7fff001fef3e = t159;
    *(uint8_t*)0x7fff001fef3d = t160;
    *(uint8_t*)0x7fff001fef3c = t161;
    *(uint8_t*)0x7fff001fef3b = t162;
    *(uint8_t*)0x7fff001fef3a = t163;
    *(uint8_t*)0x7fff001fef39 = t164;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t165;
    *(uint8_t*)0x7fff001fef46 = t166;
    *(uint8_t*)0x7fff001fef45 = t167;
    *(uint8_t*)0x7fff001fef44 = t168;
    *(uint8_t*)0x7fff001fef43 = t169;
    *(uint8_t*)0x7fff001fef42 = t170;
    *(uint8_t*)0x7fff001fef41 = t171;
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
    *(uint8_t*)0x7fff001fef67 = t172;
    *(uint8_t*)0x7fff001fef66 = t173;
    *(uint8_t*)0x7fff001fef65 = t174;
    *(uint8_t*)0x7fff001fef64 = t175;
    *(uint8_t*)0x7fff001fef63 = t176;
    *(uint8_t*)0x7fff001fef62 = t177;
    *(uint8_t*)0x7fff001fef61 = t178;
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
    *(uint8_t*)0x7fff001fef97 = t179;
    *(uint8_t*)0x7fff001fef96 = t180;
    *(uint8_t*)0x7fff001fef95 = t181;
    *(uint8_t*)0x7fff001fef94 = t182;
    *(uint8_t*)0x7fff001fef93 = t183;
    *(uint8_t*)0x7fff001fef92 = t184;
    *(uint8_t*)0x7fff001fef91 = t185;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t186;
    *(uint8_t*)0x7fff001fef9e = t187;
    *(uint8_t*)0x7fff001fef9d = t188;
    *(uint8_t*)0x7fff001fef9c = t189;
    *(uint8_t*)0x7fff001fef9b = t190;
    *(uint8_t*)0x7fff001fef9a = t191;
    *(uint8_t*)0x7fff001fef99 = t192;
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
    *(uint8_t*)0x7fff001fefb7 = t193;
    *(uint8_t*)0x7fff001fefb6 = t194;
    *(uint8_t*)0x7fff001fefb5 = t195;
    *(uint8_t*)0x7fff001fefb4 = t196;
    *(uint8_t*)0x7fff001fefb3 = t197;
    *(uint8_t*)0x7fff001fefb2 = t198;
    *(uint8_t*)0x7fff001fefb1 = t199;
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

    // 0x1403f9f83: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019554f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140195560: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14229ceec: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14229cf1e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd72657cbf03cc0e7;

    // 0x14229cf21: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14229cf31: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd72657cbf03cc0e8;

    // 0x14229cf34: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x54;
    *(uint8_t*)0x7fff001fedfe = 0x1c;
    *(uint8_t*)0x7fff001fedfd = 0xc8;
    *(uint8_t*)0x7fff001fedfc = 0x81;
    *(uint8_t*)0x7fff001fedfb = 0x95;
    *(uint8_t*)0x7fff001fedfa = 0x15;
    *(uint8_t*)0x7fff001fedf9 = 0xac;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x14229cf3b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2847;

    // 0x14229cf75: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t200;
    *(uint8_t*)0x7fff001fed66 = t201;
    *(uint8_t*)0x7fff001fed65 = t202;
    *(uint8_t*)0x7fff001fed64 = t203;
    *(uint8_t*)0x7fff001fed63 = t204;
    *(uint8_t*)0x7fff001fed62 = t205;
    *(uint8_t*)0x7fff001fed61 = t206;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x14229cfaa: and esi, 0x261f5e
    *(bytes<0>*)<sym> = t207;

    // 0x14229cfb5: cmp rax, rdi
    *(bytes<0>*)<sym> = t208;

    // 0x14229cfbb: or ebx, esi
    *(bytes<0>*)<sym> = t209;

    // 0x14229cfbd: cmp rdi, rcx
    *(bytes<0>*)<sym> = t210;

    // 0x14229cfc0: adc r9d, 0
    *(bytes<0>*)<sym> = t211;

    // 0x14229cfc4: sub r9d, ebx
    *(bytes<0>*)<sym> = t212;

    // 0x14229cfc7: add r9d, 0x330faf
    *(bytes<0>*)<sym> = t213;

    // 0x14229cfd8: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t214;
    *(uint8_t*)0x7fff001fec8e = t215;
    *(uint8_t*)0x7fff001fec8d = t216;
    *(uint8_t*)0x7fff001fec8c = t217;
    *(uint8_t*)0x7fff001fec8b = t218;
    *(uint8_t*)0x7fff001fec8a = t219;
    *(uint8_t*)0x7fff001fec89 = t220;
    *(uint64_t*)0x7fff001fec88 = v3063;

    // 0x14229d006: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0xdaa5000;

    // 0x14229d020: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x1489cb4d;

    // 0x14229d029: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x118;

    // 0x14229d035: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x31;
    *(uint8_t*)0x7fff001fede6 = 0x62;
    *(uint8_t*)0x7fff001fede5 = 0xae;
    *(uint8_t*)0x7fff001fede4 = 0xef;
    *(uint8_t*)0x7fff001fede3 = 0x1b;
    *(uint8_t*)0x7fff001fede2 = 0xed;
    *(uint8_t*)0x7fff001fede1 = 0x61;
    *(uint64_t*)0x7fff001fede0 = v3174;

    // 0x14229d03e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t221;
    *(uint8_t*)0x7fff001fee06 = t222;
    *(uint8_t*)0x7fff001fee05 = t223;
    *(uint8_t*)0x7fff001fee04 = t224;
    *(uint8_t*)0x7fff001fee03 = t225;
    *(uint8_t*)0x7fff001fee02 = t226;
    *(uint8_t*)0x7fff001fee01 = t227;
    *(uint64_t*)0x7fff001fee00 = v3187;

    // 0x14229d047: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t228;
    *(uint8_t*)0x7fff001fecce = t229;
    *(uint8_t*)0x7fff001feccd = t230;
    *(uint8_t*)0x7fff001feccc = t231;
    *(uint8_t*)0x7fff001feccb = t232;
    *(uint8_t*)0x7fff001fecca = t233;
    *(uint8_t*)0x7fff001fecc9 = t234;
    *(uint64_t*)0x7fff001fecc8 = v3200;

    // 0x14229d053: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3213;

    // 0x14229d05f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t235;
    *(uint8_t*)0x7fff001fee0e = t236;
    *(uint8_t*)0x7fff001fee0d = t237;
    *(uint8_t*)0x7fff001fee0c = t238;
    *(uint8_t*)0x7fff001fee0b = t239;
    *(uint8_t*)0x7fff001fee0a = t240;
    *(uint8_t*)0x7fff001fee09 = t241;
    *(uint64_t*)0x7fff001fee08 = v3226;

    // 0x14229d06b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3239;

    // 0x14229d07a: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3252;

    // 0x14229d089: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3265;

    // 0x14229d098: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t242;
    *(uint8_t*)0x7fff001fec9e = t243;
    *(uint8_t*)0x7fff001fec9d = t244;
    *(uint8_t*)0x7fff001fec9c = t245;
    *(uint8_t*)0x7fff001fec9b = t246;
    *(uint8_t*)0x7fff001fec9a = t247;
    *(uint8_t*)0x7fff001fec99 = t248;
    *(uint64_t*)0x7fff001fec98 = v3278;

    // 0x14229d0a7: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3291;

    // 0x14229d0b3: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = t249;
    *(uint8_t*)0x7fff001fec96 = t250;
    *(uint8_t*)0x7fff001fec95 = t251;
    *(uint8_t*)0x7fff001fec94 = t252;
    *(uint8_t*)0x7fff001fec93 = t253;
    *(uint8_t*)0x7fff001fec92 = t254;
    *(uint8_t*)0x7fff001fec91 = t255;
    *(uint64_t*)0x7fff001fec90 = v3304;

    // 0x14229d0c2: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = t256;
    *(uint8_t*)0x7fff001fec86 = t257;
    *(uint8_t*)0x7fff001fec85 = t258;
    *(uint8_t*)0x7fff001fec84 = t259;
    *(uint8_t*)0x7fff001fec83 = t260;
    *(uint8_t*)0x7fff001fec82 = t261;
    *(uint8_t*)0x7fff001fec81 = t262;
    *(uint64_t*)0x7fff001fec80 = v3317;

    // 0x14229d0d1: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t263;
    *(uint8_t*)0x7fff001fed6e = t264;
    *(uint8_t*)0x7fff001fed6d = t265;
    *(uint8_t*)0x7fff001fed6c = t266;
    *(uint8_t*)0x7fff001fed6b = t267;
    *(uint8_t*)0x7fff001fed6a = t268;
    *(uint8_t*)0x7fff001fed69 = t269;
    *(uint64_t*)0x7fff001fed68 = v3330;

    // 0x14229d0e0: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = t270;
    *(uint8_t*)0x7fff001fec7e = t271;
    *(uint8_t*)0x7fff001fec7d = t272;
    *(uint8_t*)0x7fff001fec7c = t273;
    *(uint8_t*)0x7fff001fec7b = t274;
    *(uint8_t*)0x7fff001fec7a = t275;
    *(uint8_t*)0x7fff001fec79 = t276;
    *(uint64_t*)0x7fff001fec78 = v3343;

    // 0x14229d0ef: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = t277;
    *(uint8_t*)0x7fff001fec76 = t278;
    *(uint8_t*)0x7fff001fec75 = t279;
    *(uint8_t*)0x7fff001fec74 = t280;
    *(uint8_t*)0x7fff001fec73 = t281;
    *(uint8_t*)0x7fff001fec72 = t282;
    *(uint8_t*)0x7fff001fec71 = t283;
    *(uint64_t*)0x7fff001fec70 = v3356;

    // 0x14229d0fe: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t284;
    *(uint8_t*)0x7fff001fed5e = t285;
    *(uint8_t*)0x7fff001fed5d = t286;
    *(uint8_t*)0x7fff001fed5c = t287;
    *(uint8_t*)0x7fff001fed5b = t288;
    *(uint8_t*)0x7fff001fed5a = t289;
    *(uint8_t*)0x7fff001fed59 = t290;
    *(uint64_t*)0x7fff001fed58 = v3369;

    // 0x14229d10f: mov qword ptr [rbx + r8], rdi
    *(uint8_t*)0x7fff001ff047 = t291;
    *(uint8_t*)0x7fff001ff046 = t292;
    *(uint8_t*)0x7fff001ff045 = t293;
    *(uint8_t*)0x7fff001ff044 = t294;
    *(uint8_t*)0x7fff001ff043 = t295;
    *(uint8_t*)0x7fff001ff042 = t296;
    *(uint8_t*)0x7fff001ff041 = t297;
    *(uint64_t*)0x7fff001ff040 = v3070;

    // 0x14229d126: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d14d: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2860;

    // 0x14229d17c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbb5b8402e20454d4;

    // 0x14229d193: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3537;

    // 0x14229d1f3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x120;

    // 0x14229d20b: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d21e: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v3652;

    // 0x14229d267: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x138;

    // 0x14229d27e: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d2b2: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x140;

    // 0x14229d2cc: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d2fb: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d307: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x14229d318: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d360: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d366: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4059;

    // 0x14229d378: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d3b7: cmp r12d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x158;

    // 0x14229d3d3: cmp r10d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d3db: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4339;

    // 0x14229d3e6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4352;

    // 0x14229d3f1: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4365;

    // 0x14229d3fc: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4378;

    // 0x14229d434: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4444;

    // 0x14229d450: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d467: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d493: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4572;

    // 0x14229d4a2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x1a;
    *(uint8_t*)0x7fff001fecf6 = 0x91;
    *(uint8_t*)0x7fff001fecf5 = 0x39;
    *(uint8_t*)0x7fff001fecf4 = 0x69;
    *(uint8_t*)0x7fff001fecf3 = 0xad;
    *(uint8_t*)0x7fff001fecf2 = 0xaa;
    *(uint8_t*)0x7fff001fecf1 = 0x50;
    *(uint64_t*)0x7fff001fecf0 = v4459;

    // 0x14229d4ad: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d4c0: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d4e9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4703;

    // 0x14229d4fc: cmp edx, eax
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d510: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d553: cmp rcx, rsi
    *(bytes<0>*)<sym> = t298;

    // 0x14229d556: adc eax, 0
    *(bytes<0>*)<sym> = t299;

    // 0x14229d589: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9d46ea56b98543d2;

    // 0x14229d66d: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5039;

    // 0x14229d6b0: mov dword ptr [rbp - 0x58], r9d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x14229d6ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d6f6: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x14229d70e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5374;

    // 0x14229d730: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xed;
    *(uint64_t*)0x7fff001fed10 = v5425;

    // 0x14229d7b4: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4943;

    // 0x14229d7bf: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x17;
    *(uint8_t*)0x7fff001fed1e = 0xb4;
    *(uint8_t*)0x7fff001fed1d = 0x31;
    *(uint8_t*)0x7fff001fed1c = 0x6e;
    *(uint8_t*)0x7fff001fed1b = 0xc9;
    *(uint8_t*)0x7fff001fed1a = 0x6b;
    *(uint8_t*)0x7fff001fed19 = 0x2a;
    *(uint64_t*)0x7fff001fed18 = v5577;

    // 0x14229d878: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5794;

    // 0x14229d882: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x2d;
    *(uint8_t*)0x7fff001fedf6 = 0x27;
    *(uint8_t*)0x7fff001fedf5 = 0x9d;
    *(uint8_t*)0x7fff001fedf4 = 0x38;
    *(uint8_t*)0x7fff001fedf3 = 0x90;
    *(uint8_t*)0x7fff001fedf2 = 0x2e;
    *(uint8_t*)0x7fff001fedf1 = 0x4e;
    *(uint64_t*)0x7fff001fedf0 = v5809;

    // 0x14229d8d5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xad7fb050cf9e9bb8;

    // 0x14229d8e5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5925;

    // 0x14229d9b6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6157;

    // 0x14229d9c1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xdf;
    *(uint8_t*)0x7fff001fed3e = 0x9a;
    *(uint8_t*)0x7fff001fed3d = 0xbf;
    *(uint8_t*)0x7fff001fed3c = 0x7d;
    *(uint8_t*)0x7fff001fed3b = 0xfa;
    *(uint8_t*)0x7fff001fed3a = 0x93;
    *(uint8_t*)0x7fff001fed39 = 0xf5;
    *(uint64_t*)0x7fff001fed38 = v6174;

    // 0x14229da0c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x4f;
    *(uint8_t*)0x7fff001fed46 = 0x14;
    *(uint8_t*)0x7fff001fed45 = 0xb3;
    *(uint8_t*)0x7fff001fed44 = 0xa9;
    *(uint8_t*)0x7fff001fed43 = 0x45;
    *(uint8_t*)0x7fff001fed42 = 0xb5;
    *(uint8_t*)0x7fff001fed41 = 0x5c;
    *(uint64_t*)0x7fff001fed40 = v6268;

    // 0x14229da44: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6332;

    // 0x14229da52: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x5a;
    *(uint8_t*)0x7fff001fed06 = 0x5b;
    *(uint8_t*)0x7fff001fed05 = 0x26;
    *(uint8_t*)0x7fff001fed04 = 0x18;
    *(uint8_t*)0x7fff001fed03 = 0x41;
    *(uint8_t*)0x7fff001fed02 = 0xd0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v6361;

    // 0x14229daac: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x54;
    *(uint8_t*)0x7fff001fed0e = 0xdc;
    *(uint8_t*)0x7fff001fed0d = 0xe9;
    *(uint8_t*)0x7fff001fed0c = 0xee;
    *(uint8_t*)0x7fff001fed0b = 0xe3;
    *(uint8_t*)0x7fff001fed0a = 0x16;
    *(uint8_t*)0x7fff001fed09 = 0xfd;
    *(uint64_t*)0x7fff001fed08 = v6470;

    // 0x14229dacc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6511;

    // 0x14229db4d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6660;

    // 0x14229db76: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6713;

    // 0x14229db8e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x14229db91: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t301;
    *(uint8_t*)0x7fff001fee2f = t301;

    // 0x14229dbce: cmp r11, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x14229dbd5: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t303;
    *(uint8_t*)0x7fff001fee2c = t303;

    // 0x14229dc12: cmp r11, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x14229dc18: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t305;
    *(uint8_t*)0x7fff001fee2d = t305;

    // 0x14229dc4a: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t306;
    *(uint8_t*)0x7fff001fed26 = t307;
    *(uint8_t*)0x7fff001fed25 = t308;
    *(uint8_t*)0x7fff001fed24 = t309;
    *(uint8_t*)0x7fff001fed23 = t310;
    *(uint8_t*)0x7fff001fed22 = t311;
    *(uint8_t*)0x7fff001fed21 = t312;
    *(uint64_t*)0x7fff001fed20 = v6950;

    // 0x14229dc88: movzx r13d, r14b
    *(bytes<0>*)<sym> = t313;
    *(bytes<0>*)<sym> = t314;

    // 0x14229dc93: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7056;

    // 0x14229dc9d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xf;
    *(uint8_t*)0x7fff001fed9e = 0x81;
    *(uint8_t*)0x7fff001fed9d = 0xf6;
    *(uint8_t*)0x7fff001fed9c = 0x36;
    *(uint8_t*)0x7fff001fed9b = 0xac;
    *(uint8_t*)0x7fff001fed9a = 0x4b;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v7078;

    // 0x14229dcf2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7156;

    // 0x14229dd18: and r8d, 0x3d763d
    *(bytes<0>*)<sym> = t315;

    // 0x14229dd1f: cmp rcx, rsi
    *(bytes<0>*)<sym> = t316;

    // 0x14229dd22: adc edi, 0
    *(bytes<0>*)<sym> = t317;

    // 0x14229dd28: cmp rcx, rdx
    *(bytes<0>*)<sym> = t318;

    // 0x14229dd2b: sbb edi, r8d
    *(bytes<0>*)<sym> = t319;

    // 0x14229dd2e: add edi, 0xff9ebb1e
    *(bytes<0>*)<sym> = t320;

    // 0x14229dd7a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7355;

    // 0x14229ddbd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7440;

    // 0x14229ddf7: cmp r15, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229de2f: cmp qword ptr [rbp - 0xe8], r8
    *(bytes<0>*)<sym> = v7355;

    // 0x14229de3a: cmp rax, r8
    *(bytes<0>*)<sym> = v7490;

    // 0x14229de5f: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229de8d: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x17;
    *(uint8_t*)0x7fff001fedc6 = 0xb4;
    *(uint8_t*)0x7fff001fedc5 = 0x31;
    *(uint8_t*)0x7fff001fedc4 = 0x6e;
    *(uint8_t*)0x7fff001fedc3 = 0xc9;
    *(uint8_t*)0x7fff001fedc2 = 0x6b;
    *(uint8_t*)0x7fff001fedc1 = 0x2a;
    *(uint64_t*)0x7fff001fedc0 = v7740;

    // 0x14229ded0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x5d;
    *(uint8_t*)0x7fff001fee06 = 0x5c;
    *(uint8_t*)0x7fff001fee05 = 0x16;
    *(uint8_t*)0x7fff001fee04 = 0xfa;
    *(uint8_t*)0x7fff001fee03 = 0x98;
    *(uint8_t*)0x7fff001fee02 = 0x54;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v7818;

    // 0x14229dee5: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7455;

    // 0x14229df19: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = 0xf;
    *(uint8_t*)0x7fff001fee46 = 0x81;
    *(uint8_t*)0x7fff001fee45 = 0xf6;
    *(uint8_t*)0x7fff001fee44 = 0x36;
    *(uint8_t*)0x7fff001fee43 = 0xac;
    *(uint8_t*)0x7fff001fee42 = 0x4b;
    *(uint8_t*)0x7fff001fee41 = 0xff;
    *(uint64_t*)0x7fff001fee40 = v7895;

    // 0x14229df1c: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
    *(uint64_t*)0x7fff001fee48 = v7793;

    // 0x14229df20: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
    *(uint64_t*)0x7fff001fee70 = v7864;

    // 0x14229df56: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7992;

    // 0x14229df6f: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t335;
    *(uint8_t*)0x7fff001fee96 = t336;
    *(uint8_t*)0x7fff001fee95 = t337;
    *(uint8_t*)0x7fff001fee94 = t338;
    *(uint8_t*)0x7fff001fee93 = t339;
    *(uint8_t*)0x7fff001fee92 = t340;
    *(uint8_t*)0x7fff001fee91 = t341;
    *(uint64_t*)0x7fff001fee90 = v8027;

    // 0x14229df8b: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t342;
    *(uint8_t*)0x7fff001feece = t343;
    *(uint8_t*)0x7fff001feecd = t344;
    *(uint8_t*)0x7fff001feecc = t345;
    *(uint8_t*)0x7fff001feecb = t346;
    *(uint8_t*)0x7fff001feeca = t347;
    *(uint8_t*)0x7fff001feec9 = t348;
    *(uint64_t*)0x7fff001feec8 = v8062;

    // 0x14229dfab: mov qword ptr [r11 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8091;

    // 0x14229dfde: movzx eax, al
    *(bytes<0>*)<sym> = t349;
    *(bytes<0>*)<sym> = t350;

    // 0x14229e016: mov qword ptr [r11 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8243;

    // 0x14229e01d: mov qword ptr [r11 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8235;

    // 0x14229e06b: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffc000001;

    // 0x14229e074: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x97ffffff;

    // 0x14229e096: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v8424;

    // 0x14229e11d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8583;

    // 0x14229e13c: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v8618;

    // 0x14229e158: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x5e;
    *(uint8_t*)0x7fff001fee0e = 0x8a;
    *(uint8_t*)0x7fff001fee0d = 0x4c;
    *(uint8_t*)0x7fff001fee0c = 0x27;
    *(uint8_t*)0x7fff001fee0b = 0xac;
    *(uint8_t*)0x7fff001fee0a = 0x1b;
    *(uint8_t*)0x7fff001fee09 = 0xaf;
    *(uint64_t*)0x7fff001fee08 = v8645;

    // 0x14229e1e2: mov qword ptr [r11 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v8788;

    // 0x14229e201: mov qword ptr [r11 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
    *(uint64_t*)0x7fff001fef60 = v8823;

    // 0x14229e220: mov qword ptr [r11 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t372;
    *(uint8_t*)0x7fff001fef96 = t373;
    *(uint8_t*)0x7fff001fef95 = t374;
    *(uint8_t*)0x7fff001fef94 = t375;
    *(uint8_t*)0x7fff001fef93 = t376;
    *(uint8_t*)0x7fff001fef92 = t377;
    *(uint8_t*)0x7fff001fef91 = t378;
    *(uint64_t*)0x7fff001fef90 = v8858;

    // 0x14229e23f: mov qword ptr [r11 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t379;
    *(uint8_t*)0x7fff001fef9e = t380;
    *(uint8_t*)0x7fff001fef9d = t381;
    *(uint8_t*)0x7fff001fef9c = t382;
    *(uint8_t*)0x7fff001fef9b = t383;
    *(uint8_t*)0x7fff001fef9a = t384;
    *(uint8_t*)0x7fff001fef99 = t385;
    *(uint64_t*)0x7fff001fef98 = v8893;

    // 0x14229e277: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
    *(uint64_t*)0x7fff001fefb0 = v8992;

    // 0x14229e2e2: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x92;
    *(uint8_t*)0x7fff001fefde = 0x34;
    *(uint8_t*)0x7fff001fefdd = 0xbd;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint8_t*)0x7fff001fefdb = 0x81;
    *(uint8_t*)0x7fff001fefda = 0x1e;
    *(uint8_t*)0x7fff001fefd9 = 0xa9;
    *(uint64_t*)0x7fff001fefd8 = v9109;

    // 0x14229e304: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x18;
    *(uint8_t*)0x7fff001fefe6 = 0xf8;
    *(uint8_t*)0x7fff001fefe5 = 0xc2;
    *(uint8_t*)0x7fff001fefe4 = 0x5d;
    *(uint8_t*)0x7fff001fefe3 = 0xe5;
    *(uint8_t*)0x7fff001fefe2 = 0xaa;
    *(uint8_t*)0x7fff001fefe1 = 0xe;
    *(uint64_t*)0x7fff001fefe0 = v9139;

    // 0x14229e33f: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9194;

    // 0x14044433e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x140444343;

    // 0x14044434b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x14044434f;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t393;
    *(uint8_t*)0x7fff001feff6 = t394;
    *(uint8_t*)0x7fff001feff5 = t395;
    *(uint8_t*)0x7fff001feff4 = t396;
    *(uint8_t*)0x7fff001feff3 = t397;
    *(uint8_t*)0x7fff001feff2 = t398;
    *(uint8_t*)0x7fff001feff1 = t399;
    *(uint64_t*)0x7fff001feff0 = v9421;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t400;
    *(uint8_t*)0x7fff001fefee = t401;
    *(uint8_t*)0x7fff001fefed = t402;
    *(uint8_t*)0x7fff001fefec = t403;
    *(uint8_t*)0x7fff001fefeb = t404;
    *(uint8_t*)0x7fff001fefea = t405;
    *(uint8_t*)0x7fff001fefe9 = t406;
    *(uint64_t*)0x7fff001fefe8 = v9451;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0x6e98fdcd0f8978e8: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t407;
    *(uint8_t*)0x53bcd29649c07d80 = t407;

    // 0x6e98fdcd0f8978ea: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t408;
    *(uint8_t*)0x53bcd29649c07d80 = t408;

    // 0x6e98fdcd0f8978ec: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t409;
    *(uint8_t*)0x53bcd29649c07d80 = t409;

    // 0x6e98fdcd0f8978ee: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t410;
    *(uint8_t*)0x53bcd29649c07d80 = t410;

    // 0x6e98fdcd0f8978f0: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t411;
    *(uint8_t*)0x53bcd29649c07d80 = t411;

    // 0x6e98fdcd0f8978f2: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t412;
    *(uint8_t*)0x53bcd29649c07d80 = t412;

    // 0x6e98fdcd0f8978f4: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t413;
    *(uint8_t*)0x53bcd29649c07d80 = t413;

    // 0x6e98fdcd0f8978f6: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t414;
    *(uint8_t*)0x53bcd29649c07d80 = t414;

    // 0x6e98fdcd0f8978f8: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t415;
    *(uint8_t*)0x53bcd29649c07d80 = t415;

    // 0x6e98fdcd0f8978fa: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t416;
    *(uint8_t*)0x53bcd29649c07d80 = t416;

    // 0x6e98fdcd0f8978fc: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t417;
    *(uint8_t*)0x53bcd29649c07d80 = t417;

    // 0x6e98fdcd0f8978fe: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t418;
    *(uint8_t*)0x53bcd29649c07d80 = t418;

    // 0x6e98fdcd0f897900: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t419;
    *(uint8_t*)0x53bcd29649c07d80 = t419;

    // 0x6e98fdcd0f897902: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t420;
    *(uint8_t*)0x53bcd29649c07d80 = t420;

    // 0x6e98fdcd0f897904: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t421;
    *(uint8_t*)0x53bcd29649c07d80 = t421;

    // 0x6e98fdcd0f897906: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t422;
    *(uint8_t*)0x53bcd29649c07d80 = t422;

    // 0x6e98fdcd0f897908: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t423;
    *(uint8_t*)0x53bcd29649c07d80 = t423;

    // 0x6e98fdcd0f89790a: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t424;
    *(uint8_t*)0x53bcd29649c07d80 = t424;

    // 0x6e98fdcd0f89790c: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t425;
    *(uint8_t*)0x53bcd29649c07d80 = t425;

    // 0x6e98fdcd0f89790e: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t426;
    *(uint8_t*)0x53bcd29649c07d80 = t426;

    // 0x6e98fdcd0f897910: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t427;
    *(uint8_t*)0x53bcd29649c07d80 = t427;

    // 0x6e98fdcd0f897912: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t428;
    *(uint8_t*)0x53bcd29649c07d80 = t428;

    // 0x6e98fdcd0f897914: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t429;
    *(uint8_t*)0x53bcd29649c07d80 = t429;

    // 0x6e98fdcd0f897916: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t430;
    *(uint8_t*)0x53bcd29649c07d80 = t430;

    // 0x6e98fdcd0f897918: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t431;
    *(uint8_t*)0x53bcd29649c07d80 = t431;

    // 0x6e98fdcd0f89791a: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t432;
    *(uint8_t*)0x53bcd29649c07d80 = t432;

    // 0x6e98fdcd0f89791c: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t433;
    *(uint8_t*)0x53bcd29649c07d80 = t433;

    // 0x6e98fdcd0f89791e: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t434;
    *(uint8_t*)0x53bcd29649c07d80 = t434;

    // 0x6e98fdcd0f897920: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t435;
    *(uint8_t*)0x53bcd29649c07d80 = t435;

    // 0x6e98fdcd0f897922: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t436;
    *(uint8_t*)0x53bcd29649c07d80 = t436;

    // 0x6e98fdcd0f897924: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t437;
    *(uint8_t*)0x53bcd29649c07d80 = t437;

    // 0x6e98fdcd0f897926: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t438;
    *(uint8_t*)0x53bcd29649c07d80 = t438;

    // 0x6e98fdcd0f897928: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t439;
    *(uint8_t*)0x53bcd29649c07d80 = t439;

    // 0x6e98fdcd0f89792a: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t440;
    *(uint8_t*)0x53bcd29649c07d80 = t440;

    // 0x6e98fdcd0f89792c: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t441;
    *(uint8_t*)0x53bcd29649c07d80 = t441;

    // 0x6e98fdcd0f89792e: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t442;
    *(uint8_t*)0x53bcd29649c07d80 = t442;

    // 0x6e98fdcd0f897930: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t443;
    *(uint8_t*)0x53bcd29649c07d80 = t443;

    // 0x6e98fdcd0f897932: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t444;
    *(uint8_t*)0x53bcd29649c07d80 = t444;

    // 0x6e98fdcd0f897934: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t445;
    *(uint8_t*)0x53bcd29649c07d80 = t445;

    // 0x6e98fdcd0f897936: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t446;
    *(uint8_t*)0x53bcd29649c07d80 = t446;

    // 0x6e98fdcd0f897938: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t447;
    *(uint8_t*)0x53bcd29649c07d80 = t447;

    // 0x6e98fdcd0f89793a: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t448;
    *(uint8_t*)0x53bcd29649c07d80 = t448;

    // 0x6e98fdcd0f89793c: add byte ptr [rax], al
    *(uint8_t*)0x53bcd29649c07d80 = t449;
    *(uint8_t*)0x53bcd29649c07d80 = t449;
```
