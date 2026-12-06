# Devirtualized pseudocode — chain driver_1403d329f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d329f` |
| seed | `0x3831bdb0e12d74ea` |
| insns_emulated | `4000` |
| expected_insns | `1034` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b39787bd3cf119e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1002 |
| raw mem_writes | 6993 |
| stmts after lifting | 7995 |
| constant-only writes before fold | 7097 |
| constant-only writes after fold  | 7097 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 6447 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x8b39787bd3cefb2c
   rcx = 0xdc60dcaa1866e480
   rdx = 0xbd5851841b075b4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8b39787bd3cf11a0
```

## CSE common sub-expressions

```
    t1 = (v2855 - v2820)
    t2 = (v2857 + v2878)
    t3 = (v2990 - v2820)
    t4 = (v2878 + v3003)
    t5 = (v2826 + v2820)
    t6 = zext<?>(v3092)
    t7 = (v3097 ^ v3095)
    t8 = (v3101 * v3095)
    t9 = (v3112 >> 0x3c)
   t10 = (v3121 >> 0x20)
   t11 = (v3123 >> (zext<64>(extract<7:0>(v3114)) & 0x3f))
   t12 = (v3046 + v3074)
   t13 = (v3130 ^ v3108)
   t14 = (v3145 * v3095)
   t15 = (v3158 ^ v3156)
   t16 = (v3162 * v3156)
   t17 = (v3173 >> 0x3c)
   t18 = (v3182 >> 0x20)
   t19 = (v3184 >> (zext<64>(extract<7:0>(v3175)) & 0x3f))
   t20 = (v3191 ^ v3169)
   t21 = (v3198 * v3156)
   t22 = (v3205 ^ v3152)
   t23 = (v3216 ^ v3209)
   t24 = (v3099 ^ v3225)
   t25 = (v3238 * v3225)
   t26 = (v3249 >> 0x3c)
   t27 = (v3258 >> 0x20)
   t28 = (v3260 >> (zext<64>(extract<7:0>(v3251)) & 0x3f))
   t29 = (v3267 ^ v3245)
   t30 = (v3274 * v3225)
   t31 = (v3281 ^ v3152)
   t32 = (v3160 ^ v3303)
   t33 = (v3305 * v3303)
   t34 = (v3316 >> 0x3c)
   t35 = (v3325 >> 0x20)
   t36 = (v3327 >> (zext<64>(extract<7:0>(v3318)) & 0x3f))
   t37 = (v3341 ^ v3285)
   t38 = (v3343 | v3218)
   t39 = (v3334 ^ v3312)
   t40 = (v3368 * v3303)
   t41 = (v3375 ^ v3152)
   t42 = (v3687 ^ v3649)
   t43 = concat(0x0, ((v3701 == 1) ? 0x1 : 0x0))
   t44 = (v3696 | v4493)
   t45 = concat(0x0, ((v4500 == 0) ? 0x1 : 0x0))
   t46 = concat(0x0, (((v4500 == 0) ? 0x1 : 0x0) & 0x1))
   t47 = concat(0x0, ((((v4500 == 0) ? 0x1 : 0x0) & 0x1) | 0x1))
   t48 = zext<?>(v4519)
   t49 = zext<?>(v4524)
   t50 = (v4539 * v4532)
   t51 = (v4545 + v4541)
   t52 = (v4547 * 0x600000000400)
   t53 = (v4736 + v4728)
   t54 = concat(0x0, ((v4758 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4762)
   t56 = zext<?>(v4765)
   t57 = (v4738 * v4782)
   t58 = (v4719 + v4789)
   t59 = (v4801 - v4710)
   t60 = (v4813 + v4805)
   t61 = (v4728 + v4829)
   t62 = (v4829 - v4710)
   t63 = (v4857 + v4855)
   t64 = (v4710 + v4867)
   t65 = (v4831 - v4789)
   t66 = (v4803 + v4867)
   t67 = (v4915 + v4911)
   t68 = (v5107 * v4782)
   t69 = (v5138 + v5115)
   t70 = (v5675 ^ v5673)
   t71 = (v5677 * v5673)
   t72 = (v5688 >> 0x3c)
   t73 = (v5697 >> 0x20)
   t74 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
   t75 = (v5706 ^ v5684)
   t76 = (v5713 * v5673)
   t77 = (v5720 ^ v3152)
   t78 = (v5800 + v5792)
   t79 = (v6193 + v2820)
   t80 = (v6216 + v6208)
   t81 = (v6739 + v6741)
   t82 = (v6751 - v6741)
   t83 = (v6743 + v6763)
   t84 = (v6753 - v6763)
   t85 = (v6786 + v6778)
   t86 = (v6824 + v6770)
   t87 = (v6770 - v6710)
   t88 = (v6850 - v6710)
   t89 = (v6905 ^ v6901)
   t90 = (v6907 * v6901)
   t91 = (v6918 >> 0x3c)
   t92 = (v6927 >> 0x20)
   t93 = (v6929 >> (zext<64>(extract<7:0>(v6920)) & 0x3f))
   t94 = (v6903 ^ v6956)
   t95 = (v6958 * v6956)
   t96 = (v6969 >> 0x3c)
   t97 = (v6978 >> 0x20)
   t98 = (v6980 >> (zext<64>(extract<7:0>(v6971)) & 0x3f))
   t99 = zext<?>(v6994)
  t100 = zext<?>(v7002)
  t101 = zext<?>(v7007)
  t102 = zext<?>(v7015)
  t103 = zext<?>(v7020)
  t104 = concat(extract<63:8>(v7021), (extract<7:0>(v7020) ^ 0x9d))
  t105 = concat(extract<63:8>(v7021), ((extract<7:0>(v7020) ^ 0x9d) + 0x75))
  t106 = (v7045 & 0xffffffffffffff00)
  t107 = zext<?>(v7055)
  t108 = (v7056 | v7047)
  t109 = (v7065 * v7058)
  t110 = (v7067 - v7043)
  t111 = (v7087 - v7043)
  t112 = (v7110 + v7102)
  t113 = (v7184 - v7177)
  t114 = (v7194 + v7186)
  t115 = (v7210 + v7204)
  t116 = -(v7306)
  t117 = -(v7328)
  t118 = (v7322 - v7342)
  t119 = (v7428 - v7306)
  t120 = (v7442 - v7306)
  t121 = (v7495 + v5724)
  t122 = zext<?>(v7595)
  t123 = zext<?>(v7629)
  t124 = zext<?>(v7646)
  t125 = zext<?>(v7661)
  t126 = (v7503 >> 0x20)
  t127 = zext<?>(v7721)
  t128 = zext<?>(v7734)
  t129 = zext<?>(v7750)
  t130 = zext<?>(v7759)
  t131 = zext<?>(v7779)
  t132 = extract<63:56>(v2048)
  t133 = extract<55:48>(v2048)
  t134 = extract<47:40>(v2048)
  t135 = extract<39:32>(v2048)
  t136 = extract<31:24>(v2048)
  t137 = extract<23:16>(v2048)
  t138 = extract<15:8>(v2048)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2054)
  t147 = extract<55:48>(v2054)
  t148 = extract<47:40>(v2054)
  t149 = extract<39:32>(v2054)
  t150 = extract<31:24>(v2054)
  t151 = extract<23:16>(v2054)
  t152 = extract<15:8>(v2054)
  t153 = extract<63:56>(v2058)
  t154 = extract<55:48>(v2058)
  t155 = extract<47:40>(v2058)
  t156 = extract<39:32>(v2058)
  t157 = extract<31:24>(v2058)
  t158 = extract<23:16>(v2058)
  t159 = extract<15:8>(v2058)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2051)
  t168 = extract<55:48>(v2051)
  t169 = extract<47:40>(v2051)
  t170 = extract<39:32>(v2051)
  t171 = extract<31:24>(v2051)
  t172 = extract<23:16>(v2051)
  t173 = extract<15:8>(v2051)
  t174 = extract<63:56>(v2053)
  t175 = extract<55:48>(v2053)
  t176 = extract<47:40>(v2053)
  t177 = extract<39:32>(v2053)
  t178 = extract<31:24>(v2053)
  t179 = extract<23:16>(v2053)
  t180 = extract<15:8>(v2053)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2057)
  t189 = extract<55:48>(v2057)
  t190 = extract<47:40>(v2057)
  t191 = extract<39:32>(v2057)
  t192 = extract<31:24>(v2057)
  t193 = extract<23:16>(v2057)
  t194 = extract<15:8>(v2057)
  t195 = extract<63:56>(v2403)
  t196 = extract<55:48>(v2403)
  t197 = extract<47:40>(v2403)
  t198 = extract<39:32>(v2403)
  t199 = extract<31:24>(v2403)
  t200 = extract<23:16>(v2403)
  t201 = extract<15:8>(v2403)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2049)
  t210 = extract<55:48>(v2049)
  t211 = extract<47:40>(v2049)
  t212 = extract<39:32>(v2049)
  t213 = extract<31:24>(v2049)
  t214 = extract<23:16>(v2049)
  t215 = extract<15:8>(v2049)
  t216 = extract<63:56>(v2857)
  t217 = extract<55:48>(v2857)
  t218 = extract<47:40>(v2857)
  t219 = extract<39:32>(v2857)
  t220 = extract<31:24>(v2857)
  t221 = extract<23:16>(v2857)
  t222 = extract<15:8>(v2857)
  t223 = extract<63:56>(v2820)
  t224 = extract<55:48>(v2820)
  t225 = extract<47:40>(v2820)
  t226 = extract<39:32>(v2820)
  t227 = extract<31:24>(v2820)
  t228 = extract<23:16>(v2820)
  t229 = extract<15:8>(v2820)
  t230 = extract<63:56>(v3003)
  t231 = extract<55:48>(v3003)
  t232 = extract<47:40>(v3003)
  t233 = extract<39:32>(v3003)
  t234 = extract<31:24>(v3003)
  t235 = extract<23:16>(v3003)
  t236 = extract<15:8>(v3003)
  t237 = extract<63:56>(v3078)
  t238 = extract<55:48>(v3078)
  t239 = extract<47:40>(v3078)
  t240 = extract<39:32>(v3078)
  t241 = extract<31:24>(v3078)
  t242 = extract<23:16>(v3078)
  t243 = extract<15:8>(v3078)
  t244 = extract<7:0>(v3078)
  t245 = zext<?>(v3091)
  t246 = extract<63:56>(v3099)
  t247 = extract<55:48>(v3099)
  t248 = extract<47:40>(v3099)
  t249 = extract<39:32>(v3099)
  t250 = extract<31:24>(v3092)
  t251 = extract<23:16>(v3092)
  t252 = extract<15:8>(v3092)
  t253 = extract<63:56>(v3152)
  t254 = extract<55:48>(v3152)
  t255 = extract<47:40>(v3152)
  t256 = extract<39:32>(v3152)
  t257 = extract<31:24>(v3152)
  t258 = extract<23:16>(v3152)
  t259 = extract<15:8>(v3152)
  t260 = extract<63:56>(v3350)
  t261 = extract<55:48>(v3350)
  t262 = extract<47:40>(v3350)
  t263 = extract<39:32>(v3350)
  t264 = extract<31:24>(v3350)
  t265 = extract<23:16>(v3350)
  t266 = extract<15:8>(v3350)
  t267 = extract<31:0>(v3703)
  t268 = ((((v4500 == 0) ? 0x1 : 0x0) & 0x1) | 0x1)
  t269 = zext<?>(v4518)
  t270 = (0x1 & v4519)
  t271 = extract<63:56>(v4557)
  t272 = extract<55:48>(v4557)
  t273 = extract<47:40>(v4557)
  t274 = extract<39:32>(v4557)
  t275 = extract<31:24>(v4557)
  t276 = extract<23:16>(v4557)
  t277 = extract<15:8>(v4557)
  t278 = extract<63:56>(v4585)
  t279 = extract<55:48>(v4585)
  t280 = extract<47:40>(v4585)
  t281 = extract<39:32>(v4585)
  t282 = extract<31:24>(v4585)
  t283 = extract<23:16>(v4585)
  t284 = extract<15:8>(v4585)
  t285 = extract<63:56>(v4598)
  t286 = extract<55:48>(v4598)
  t287 = extract<47:40>(v4598)
  t288 = extract<39:32>(v4598)
  t289 = extract<31:24>(v4598)
  t290 = extract<23:16>(v4598)
  t291 = extract<15:8>(v4598)
  t292 = extract<63:56>(v4611)
  t293 = extract<55:48>(v4611)
  t294 = extract<47:40>(v4611)
  t295 = extract<39:32>(v4611)
  t296 = extract<31:24>(v4611)
  t297 = extract<23:16>(v4611)
  t298 = extract<15:8>(v4611)
  t299 = extract<63:56>(v4639)
  t300 = extract<55:48>(v4639)
  t301 = extract<47:40>(v4639)
  t302 = extract<39:32>(v4639)
  t303 = extract<31:24>(v4639)
  t304 = extract<23:16>(v4639)
  t305 = extract<15:8>(v4639)
  t306 = extract<63:56>(v4652)
  t307 = extract<55:48>(v4652)
  t308 = extract<47:40>(v4652)
  t309 = extract<39:32>(v4652)
  t310 = extract<31:24>(v4652)
  t311 = extract<23:16>(v4652)
  t312 = extract<15:8>(v4652)
  t313 = extract<63:56>(v4665)
  t314 = extract<55:48>(v4665)
  t315 = extract<47:40>(v4665)
  t316 = extract<39:32>(v4665)
  t317 = extract<31:24>(v4665)
  t318 = extract<23:16>(v4665)
  t319 = extract<15:8>(v4665)
  t320 = extract<63:56>(v4678)
  t321 = extract<55:48>(v4678)
  t322 = extract<47:40>(v4678)
  t323 = extract<39:32>(v4678)
  t324 = extract<31:24>(v4678)
  t325 = extract<23:16>(v4678)
  t326 = extract<15:8>(v4678)
  t327 = (v4762 & extract<31:0>(v4760))
  t328 = extract<31:24>(v4765)
  t329 = extract<23:16>(v4765)
  t330 = extract<15:8>(v4765)
  t331 = extract<63:56>(v4923)
  t332 = extract<55:48>(v4923)
  t333 = extract<47:40>(v4923)
  t334 = extract<39:32>(v4923)
  t335 = extract<31:24>(v4923)
  t336 = extract<23:16>(v4923)
  t337 = extract<15:8>(v4923)
  t338 = extract<63:56>(v5724)
  t339 = extract<55:48>(v5724)
  t340 = extract<47:40>(v5724)
  t341 = extract<39:32>(v5724)
  t342 = extract<31:24>(v5724)
  t343 = extract<23:16>(v5724)
  t344 = extract<15:8>(v5724)
  t345 = extract<63:56>(v6943)
  t346 = extract<55:48>(v6943)
  t347 = extract<47:40>(v6943)
  t348 = extract<39:32>(v6943)
  t349 = extract<31:24>(v6943)
  t350 = extract<23:16>(v6943)
  t351 = extract<15:8>(v6943)
  t352 = (extract<31:0>(v6914) ^ extract<31:0>(v6936))
  t353 = (0xdc5ddcd1 * v6994)
  t354 = (extract<31:0>(v6965) ^ extract<31:0>(v6987))
  t355 = (0x3a46d8b9 * v7007)
  t356 = (v7015 ^ v7002)
  t357 = ((extract<7:0>(v7020) ^ 0x9d) + 0x75)
  t358 = zext<?>(v7054)
  t359 = extract<63:56>(v7156)
  t360 = extract<55:48>(v7156)
  t361 = extract<47:40>(v7156)
  t362 = extract<39:32>(v7156)
  t363 = extract<31:24>(v7156)
  t364 = extract<23:16>(v7156)
  t365 = extract<15:8>(v7156)
  t366 = extract<63:56>(v7218)
  t367 = extract<55:48>(v7218)
  t368 = extract<47:40>(v7218)
  t369 = extract<39:32>(v7218)
  t370 = extract<31:24>(v7218)
  t371 = extract<23:16>(v7218)
  t372 = extract<15:8>(v7218)
  t373 = extract<63:56>(v7398)
  t374 = extract<55:48>(v7398)
  t375 = extract<47:40>(v7398)
  t376 = extract<39:32>(v7398)
  t377 = extract<31:24>(v7398)
  t378 = extract<23:16>(v7398)
  t379 = extract<15:8>(v7398)
  t380 = extract<63:56>(v6828)
  t381 = extract<55:48>(v6828)
  t382 = extract<47:40>(v6828)
  t383 = extract<39:32>(v6828)
  t384 = extract<31:24>(v6828)
  t385 = extract<23:16>(v6828)
  t386 = extract<15:8>(v6828)
  t387 = extract<63:56>(v7472)
  t388 = extract<55:48>(v7472)
  t389 = extract<47:40>(v7472)
  t390 = extract<39:32>(v7472)
  t391 = extract<31:24>(v7472)
  t392 = extract<23:16>(v7472)
  t393 = extract<15:8>(v7472)
  t394 = (0xe14c43c9 - extract<31:0>(v7503))
  t395 = (0x1e899276 - extract<31:0>(v7503))
  t396 = extract<31:0>(v7503)
  t397 = (0x58ad6c48 - v7646)
  t398 = extract<31:24>(v7503)
  t399 = extract<23:16>(v7503)
  t400 = extract<15:8>(v7503)
  t401 = (0xad65a1b8 - extract<31:0>(v7707))
  t402 = extract<31:0>(v7707)
  t403 = (0xa61f8258 - v7734)
  t404 = (v7750 + 0x785ee7b3)
  t405 = (0x29304f20 - v7734)
  t406 = extract<31:24>(v7707)
  t407 = extract<23:16>(v7707)
  t408 = extract<15:8>(v7707)
  t409 = extract<7:0>(v7707)
  t410 = extract<63:56>(v8109)
  t411 = extract<55:48>(v8109)
  t412 = extract<47:40>(v8109)
  t413 = extract<39:32>(v8109)
  t414 = extract<31:24>(v8109)
  t415 = extract<23:16>(v8109)
  t416 = extract<15:8>(v8109)
  t417 = extract<63:56>(v8117)
  t418 = extract<55:48>(v8117)
  t419 = extract<47:40>(v8117)
  t420 = extract<39:32>(v8117)
  t421 = extract<31:24>(v8117)
  t422 = extract<23:16>(v8117)
  t423 = extract<15:8>(v8117)
  t424 = extract<63:56>(v8149)
  t425 = extract<55:48>(v8149)
  t426 = extract<47:40>(v8149)
  t427 = extract<31:24>(v8149)
  t428 = extract<23:16>(v8149)
  t429 = extract<15:8>(v8149)
  t430 = extract<63:56>(v8147)
  t431 = extract<55:48>(v8147)
  t432 = extract<47:40>(v8147)
  t433 = extract<39:32>(v8147)
  t434 = extract<31:24>(v8147)
  t435 = extract<23:16>(v8147)
  t436 = extract<15:8>(v8147)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141854929: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408d7823: mov rbp, rsp
    rbp = v2796;

    // 0x1408d782d: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1408d7835: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1408d783d: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2757;

    // 0x1408d7858: mov rdx, rax
    rdx = v2835;

    // 0x1408d7866: sub rcx, r8
    rcx = t1;

    // 0x1408d787a: add rcx, rax
    rcx = t2;

    // 0x1408d7894: mov r13, rdi
    r13 = v2915;

    // 0x1408d78d8: sub r15, r8
    r15 = t3;

    // 0x1408d78df: add rax, r15
    rax = t4;

    // 0x1408d78e2: sub rax, rcx
    rax = v3022;

    // 0x1408d78e5: add r14, r8
    r14 = t5;

    // 0x1408d78e8: add r14, rcx
    r14 = v3038;

    // 0x1408d78eb: mov rcx, rdx
    rcx = v2977;

    // 0x1408d78ee: or rcx, rdi
    rcx = v3054;

    // 0x1408d78f5: imul rax, rcx
    rax = v3030;

    // 0x1408d78f9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1408d7905: movzx ecx, cl
    rcx = t6;

    // 0x1408d7912: mov rdi, rcx
    rdi = v3093;

    // 0x1408d7915: mov r8, rcx
    r8 = v3093;

    // 0x1408d7918: xor rdi, rsi
    rdi = t7;

    // 0x1408d791b: imul rdi, rsi
    rdi = t8;

    // 0x1408d791f: mov rcx, rdi
    rcx = v3108;

    // 0x1408d7922: shr rcx, 0x3c
    rcx = t9;

    // 0x1408d7926: mov r11, rdi
    r11 = v3108;

    // 0x1408d7929: shr r11, 0x20
    r11 = t10;

    // 0x1408d792d: shr r11, cl
    r11 = t11;

    // 0x1408d7930: add r14, rax
    r14 = t12;

    // 0x1408d7933: xor r11, rdi
    r11 = t13;

    // 0x1408d7936: imul r11, rsi
    r11 = t14;

    // 0x1408d7944: mov rsi, r8
    rsi = v3099;

    // 0x1408d7947: mov r9, r8
    r9 = v3099;

    // 0x1408d794a: xor rsi, rax
    rsi = t15;

    // 0x1408d794d: imul rsi, rax
    rsi = t16;

    // 0x1408d7951: mov rcx, rsi
    rcx = v3169;

    // 0x1408d7954: shr rcx, 0x3c
    rcx = t17;

    // 0x1408d7958: mov rdi, rsi
    rdi = v3169;

    // 0x1408d795b: shr rdi, 0x20
    rdi = t18;

    // 0x1408d795f: shr rdi, cl
    rdi = t19;

    // 0x1408d7962: xor rdi, rsi
    rdi = t20;

    // 0x1408d7965: imul rdi, rax
    rdi = t21;

    // 0x1408d7969: xor rdi, r11
    rdi = t22;

    // 0x1408d7976: xor rsi, rdi
    rsi = t23;

    // 0x1408d798a: xor r8, rax
    r8 = t24;

    // 0x1408d798d: imul r8, rax
    r8 = t25;

    // 0x1408d7991: mov rcx, r8
    rcx = v3245;

    // 0x1408d7994: shr rcx, 0x3c
    rcx = t26;

    // 0x1408d7998: mov rdi, r8
    rdi = v3245;

    // 0x1408d799b: shr rdi, 0x20
    rdi = t27;

    // 0x1408d799f: shr rdi, cl
    rdi = t28;

    // 0x1408d79a2: xor rdi, r8
    rdi = t29;

    // 0x1408d79a5: imul rdi, rax
    rdi = t30;

    // 0x1408d79a9: xor rdi, r11
    rdi = t31;

    // 0x1408d79ba: xor r9, r8
    r9 = t32;

    // 0x1408d79bd: imul r9, r8
    r9 = t33;

    // 0x1408d79c1: mov rcx, r9
    rcx = v3312;

    // 0x1408d79c4: shr rcx, 0x3c
    rcx = t34;

    // 0x1408d79c8: mov rax, r9
    rax = v3312;

    // 0x1408d79cb: shr rax, 0x20
    rax = t35;

    // 0x1408d79cf: shr rax, cl
    rax = t36;

    // 0x1408d79dc: xor rcx, rdi
    rcx = t37;

    // 0x1408d79df: or rcx, rsi
    rcx = t38;

    // 0x1408d79e6: xor rax, r9
    rax = t39;

    // 0x1408d79e9: imul rax, r8
    rax = t40;

    // 0x1408d79f7: mov rdx, r10
    rdx = v2818;

    // 0x1408d79fa: mov r9, r10
    r9 = v2818;

    // 0x1408d79fd: xor r9, rdi
    r9 = v3379;

    // 0x1408d7a04: mov rcx, r9
    rcx = v3392;

    // 0x1408d7a0b: mov r8, r9
    r8 = v3392;

    // 0x1408d7a1f: mov rbx, rdx
    rbx = v3381;

    // 0x1408d7a22: xor rbx, r10
    rbx = v3421;

    // 0x1408d7a29: mov rcx, rbx
    rcx = v3432;

    // 0x1408d7a30: mov rsi, rbx
    rsi = v3432;

    // 0x1408d7a69: mov r9, rdx
    r9 = v3381;

    // 0x1408d7a6c: xor r9, r8
    r9 = v3499;

    // 0x1408d7a73: mov rcx, r9
    rcx = v3521;

    // 0x1408d7a7a: mov r10, r9
    r10 = v3521;

    // 0x1408d7aa5: xor rdx, r9
    rdx = v3577;

    // 0x1408d7aac: mov rcx, rdx
    rcx = v3586;

    // 0x1408d7ab3: mov rbx, rdx
    rbx = v3586;

    // 0x1408d7ad7: xor rax, r11
    rax = t41;

    // 0x1408d7af6: xor r15, rax
    r15 = t42;

    // 0x1408d7af9: sete cl
    rcx = t43;

    // 0x1408d7aff: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1408d7b11: mov rsi, rcx
    rsi = v3712;

    // 0x1408d7b14: mov r10, rcx
    r10 = v3712;

    // 0x1408d7b1e: mov rcx, rsi
    rcx = v3727;

    // 0x1408d7b25: mov rdx, rsi
    rdx = v3727;

    // 0x1408d7b39: mov rbx, r10
    rbx = v3718;

    // 0x1408d7b43: mov rcx, rbx
    rcx = v3767;

    // 0x1408d7b4a: mov rdi, r12
    rdi = v2673;

    // 0x1408d7b54: mov r12, rbx
    r12 = v3767;

    // 0x1408d7b6c: mov rax, r13
    rax = v2917;

    // 0x1408d7ba3: mov r9, r10
    r9 = v3718;

    // 0x1408d7bad: mov rcx, r9
    rcx = v3899;

    // 0x1408d7bb4: mov rbx, r9
    rbx = v3899;

    // 0x1408d7bfd: mov rbx, r10
    rbx = v3718;

    // 0x1408d7c07: mov rcx, rbx
    rcx = v4014;

    // 0x1408d7c0e: mov r12, rbx
    r12 = v4014;

    // 0x1408d7c44: mov r10, rcx
    r10 = v4091;

    // 0x1408d7c4b: mov r8, qword ptr [rdi + 0x1a0]
    r8 = v2742;

    // 0x1408d7c5c: mov r12, r8
    r12 = v4111;

    // 0x1408d7c66: mov rcx, r12
    rcx = v4124;

    // 0x1408d7c6d: mov rsi, r12
    rsi = v4124;

    // 0x1408d7c84: mov rbx, r8
    rbx = v4111;

    // 0x1408d7c8e: mov rcx, rbx
    rcx = v4171;

    // 0x1408d7c95: mov r13, rbx
    r13 = v4171;

    // 0x1408d7ccb: mov r12, r8
    r12 = v4111;

    // 0x1408d7cdc: mov rcx, r12
    rcx = v4263;

    // 0x1408d7ce3: mov r13, r12
    r13 = v4263;

    // 0x1408d7d1f: mov rcx, r8
    rcx = v4345;

    // 0x1408d7d26: mov r13, r8
    r13 = v4345;

    // 0x1408d7d64: mov r8, r10
    r8 = v4098;

    // 0x1408d7d67: or r8, rax
    r8 = v4431;

    // 0x1408d7d6a: or r8, rcx
    r8 = v4413;

    // 0x1408d7d6d: mov r10, r8
    r10 = v4453;

    // 0x1408d7d77: mov r8, qword ptr [rbp - 0x78]
    r8 = v2835;

    // 0x1408d7d80: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2977;

    // 0x1408d7d89: mov r12, qword ptr [rbp - 0x50]
    r12 = v3350;

    // 0x1408d7d8d: or r15, r12
    r15 = t44;

    // 0x1408d7d90: setne cl
    rcx = t45;

    // 0x1408d7d93: and cl, byte ptr [rbp - 0x28]
    rcx = t46;

    // 0x1408d7d96: or cl, dl
    rcx = t47;

    // 0x1408d7d98: movzx ecx, cl
    rcx = t48;

    // 0x1408d7d9e: and eax, ecx
    rax = t49;

    // 0x1408d7da0: or rax, r10
    rax = v4525;

    // 0x1408d7dad: imul rcx, rax
    rcx = t50;

    // 0x1408d7dbb: add rdi, rcx
    rdi = t51;

    // 0x1408d7dbe: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1408d7dc5: imul rdi, qword ptr [rax + 0x48]
    rdi = t52;

    // 0x1408d7dd1: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1408d7ddb: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1408d7de3: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1408d7dee: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1408d7dfc: mov r10, qword ptr [rax + 0xa8]
    r10 = v2315;

    // 0x1408d7e03: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2390;

    // 0x1408d7e0e: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1408d7e1c: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1408d7e2a: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1408d7e38: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1408d7e66: mov r13, qword ptr [rbp - 0x58]
    r13 = v2822;

    // 0x1408d7e87: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2857;

    // 0x1408d7e8b: add rbx, rdx
    rbx = t53;

    // 0x1408d7e93: sete al
    rax = t54;

    // 0x1408d7e96: mov r11d, dword ptr [rbp - 8]
    r11 = t55;

    // 0x1408d7e9a: and r11d, eax
    r11 = t56;

    // 0x1408d7ea1: mov eax, r11d
    rax = t56;

    // 0x1408d7ea4: or eax, r8d
    rax = t56;

    // 0x1408d7ea7: imul rbx, rax
    rbx = t57;

    // 0x1408d7eab: add r9, rbx
    r9 = t58;

    // 0x1408d7eae: mov r8, r9
    r8 = v4793;

    // 0x1408d7eb1: mov r12, r9
    r12 = v4793;

    // 0x1408d7eb4: sub r8, rdi
    r8 = t59;

    // 0x1408d7ec1: add r9, r8
    r9 = t60;

    // 0x1408d7ec4: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2947;

    // 0x1408d7ecf: mov r8, qword ptr [rbp - 0x40]
    r8 = v3003;

    // 0x1408d7ed3: add rdx, r8
    rdx = t61;

    // 0x1408d7ed6: sub r8, rdi
    r8 = t62;

    // 0x1408d7ed9: sub r8, r9
    r8 = v4839;

    // 0x1408d7edc: mov r11, r8
    r11 = v4847;

    // 0x1408d7ee9: add r8, r11
    r8 = t63;

    // 0x1408d7eec: mov r11, qword ptr [rbp - 0x60]
    r11 = v2820;

    // 0x1408d7ef0: add rdi, r11
    rdi = t64;

    // 0x1408d7ef3: add rdi, r9
    rdi = v4869;

    // 0x1408d7ef6: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2917;

    // 0x1408d7f01: add rdi, r8
    rdi = v4877;

    // 0x1408d7f12: sub rdx, rbx
    rdx = t65;

    // 0x1408d7f15: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4903;

    // 0x1408d7f1a: add r12, r11
    r12 = t66;

    // 0x1408d7f1d: add r12, rdx
    r12 = t67;

    // 0x1408d7f93: mov r8, rdi
    r8 = v5095;

    // 0x1408d7fa3: imul rdi, rax
    rdi = t68;

    // 0x1408d7fc4: add rax, rdi
    rax = t69;

    // 0x1408d7fd8: sub rdx, rax
    rdx = v5168;

    // 0x1408d7fdb: mov r8, rdx
    r8 = v5176;

    // 0x1408d7fee: add r12, rax
    r12 = v5196;

    // 0x1408d7ff5: add r12, rdx
    r12 = v5204;

    // 0x1408d8037: mov r10, r14
    r10 = v4823;

    // 0x1408d803a: add rcx, rdx
    rcx = v5270;

    // 0x1408d804e: mov rax, r15
    rax = v4901;

    // 0x1408d8051: xor rax, rdi
    rax = v5303;

    // 0x1408d8058: mov rcx, rax
    rcx = v5314;

    // 0x1408d805f: mov rdx, rax
    rdx = v5314;

    // 0x1408d8076: mov r9, r15
    r9 = v4901;

    // 0x1408d8079: xor r9, r8
    r9 = v5350;

    // 0x1408d8080: mov rcx, r9
    rcx = v5361;

    // 0x1408d8087: mov rax, r9
    rax = v5361;

    // 0x1408d80a9: mov r8, r15
    r8 = v4901;

    // 0x1408d80ac: xor r8, rdi
    r8 = v5412;

    // 0x1408d80b3: mov rcx, r8
    rcx = v5423;

    // 0x1408d80ba: mov r9, r8
    r9 = v5423;

    // 0x1408d80f2: mov r8, r15
    r8 = v4901;

    // 0x1408d80f5: xor r8, rdx
    r8 = v5489;

    // 0x1408d80fc: mov rcx, r8
    rcx = v5500;

    // 0x1408d8103: mov r9, r8
    r9 = v5500;

    // 0x1408d8136: mov r8, r15
    r8 = v4901;

    // 0x1408d8139: xor r8, rdi
    r8 = v5572;

    // 0x1408d8140: mov rcx, r8
    rcx = v5583;

    // 0x1408d8147: mov r9, r8
    r9 = v5583;

    // 0x1408d8172: mov r8, rax
    r8 = v5644;

    // 0x1408d8179: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3670;

    // 0x1408d817d: or edi, dword ptr [rbp - 8]
    rdi = t56;

    // 0x1408d818a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3099;

    // 0x1408d8191: xor rdx, rax
    rdx = t70;

    // 0x1408d8194: imul rdx, rax
    rdx = t71;

    // 0x1408d8198: mov rcx, rdx
    rcx = v5684;

    // 0x1408d819b: shr rcx, 0x3c
    rcx = t72;

    // 0x1408d819f: mov r9, rdx
    r9 = v5684;

    // 0x1408d81a2: shr r9, 0x20
    r9 = t73;

    // 0x1408d81a6: shr r9, cl
    r9 = t74;

    // 0x1408d81a9: xor r9, rdx
    r9 = t75;

    // 0x1408d81ac: imul r9, rax
    r9 = t76;

    // 0x1408d81b0: xor r9, qword ptr [rbp - 0x20]
    r9 = t77;

    // 0x1408d81b4: mov rdx, r9
    rdx = v5724;

    // 0x1408d81c2: mov r8, r10
    r8 = v5282;

    // 0x1408d81d6: sub rcx, r14
    rcx = v5770;

    // 0x1408d81dd: add rcx, r14
    rcx = v5744;

    // 0x1408d81e0: sub rdx, rcx
    rdx = v5731;

    // 0x1408d81ed: add rax, rdx
    rax = t78;

    // 0x1408d81f0: mov rdx, r10
    rdx = v5282;

    // 0x1408d81f9: mov r14, rdi
    r14 = v5812;

    // 0x1408d8200: add rax, rcx
    rax = v5784;

    // 0x1408d8212: sub rdx, rax
    rdx = v5853;

    // 0x1408d821f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3718;

    // 0x1408d822a: mov rcx, rdi
    rcx = v5874;

    // 0x1408d8231: mov r9, rdi
    r9 = v5874;

    // 0x1408d8234: mov r10, rdi
    r10 = v5874;

    // 0x1408d8257: sub rdi, rax
    rdi = v5922;

    // 0x1408d825a: sub rdi, rdx
    rdi = v5924;

    // 0x1408d8274: mov r8, r9
    r8 = v5951;

    // 0x1408d8277: sub r8, rax
    r8 = v5973;

    // 0x1408d827a: sub r8, rdx
    r8 = v5975;

    // 0x1408d827d: sub r8, rdi
    r8 = v5983;

    // 0x1408d828a: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4111;

    // 0x1408d8298: mov rcx, r10
    rcx = v6010;

    // 0x1408d829f: mov rbx, r10
    rbx = v6010;

    // 0x1408d82c9: mov rsi, rbx
    rsi = v6060;

    // 0x1408d82cc: sub rsi, rax
    rsi = v6082;

    // 0x1408d82cf: sub rsi, rdx
    rsi = v6084;

    // 0x1408d82d2: sub rsi, rdi
    rsi = v6092;

    // 0x1408d82d5: sub rsi, rcx
    rsi = v6100;

    // 0x1408d82e5: add rax, qword ptr [rbp - 0xd0]
    rax = v4572;

    // 0x1408d82ec: add rax, rdx
    rax = v6126;

    // 0x1408d82ef: add rax, rdi
    rax = v6134;

    // 0x1408d82f2: add rax, rcx
    rax = v6142;

    // 0x1408d8307: add rcx, r8
    rcx = v6160;

    // 0x1408d831b: add rax, qword ptr [rbp - 0x60]
    rax = t79;

    // 0x1408d831f: sub rax, r15
    rax = v6200;

    // 0x1408d832c: add rcx, rax
    rcx = t80;

    // 0x1408d8334: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4585;

    // 0x1408d8338: sub rdx, r15
    rdx = v6230;

    // 0x1408d833f: sub rdx, rcx
    rdx = v6232;

    // 0x1408d8342: mov rcx, r14
    rcx = v5823;

    // 0x1408d8345: or rcx, r11
    rcx = v5905;

    // 0x1408d834c: or rcx, qword ptr [rbp - 0xc8]
    rcx = v4453;

    // 0x1408d835b: add rdx, rax
    rdx = v6240;

    // 0x1408d835e: mov r15, rdx
    r15 = v6292;

    // 0x1408d8366: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3381;

    // 0x1408d836d: mov rcx, r14
    rcx = v6304;

    // 0x1408d8373: mov rdx, r14
    rdx = v6304;

    // 0x1408d838b: mov rsi, rbx
    rsi = v6335;

    // 0x1408d8392: add rsi, r11
    rsi = v6331;

    // 0x1408d839c: mov r9, rdi
    r9 = v6356;

    // 0x1408d83a3: add r9, rsi
    r9 = v6348;

    // 0x1408d83c0: mov rcx, r9
    rcx = v6369;

    // 0x1408d83c6: mov r10, r9
    r10 = v6369;

    // 0x1408d83c9: add r9, r8
    r9 = v6393;

    // 0x1408d83cc: add rcx, rcx
    rcx = v6397;

    // 0x1408d83cf: mov r8, r9
    r8 = v6406;

    // 0x1408d83d2: sub r9, rcx
    r9 = v6406;

    // 0x1408d8408: mov rdi, rax
    rdi = v6386;

    // 0x1408d8421: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4923;

    // 0x1408d8428: mov r13, qword ptr [rbp - 0x10]
    r13 = v5058;

    // 0x1408d8450: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5284;

    // 0x1408d846e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x1408d8475: mov rdx, qword ptr [rbp - 8]
    rdx = v6172;

    // 0x1408d8492: mov r15, qword ptr [rbp - 0x58]
    r15 = v2822;

    // 0x1408d84a1: or rdx, qword ptr [rbp - 0xb0]
    rdx = v2977;

    // 0x1408d84b2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2820;

    // 0x1408d84b6: add rax, rcx
    rax = t81;

    // 0x1408d84b9: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4665;

    // 0x1408d84c0: sub rsi, rcx
    rsi = t82;

    // 0x1408d84d0: add rax, rcx
    rax = t83;

    // 0x1408d84d3: sub rsi, rcx
    rsi = t84;

    // 0x1408d84e0: add r11, rsi
    r11 = t85;

    // 0x1408d84e3: or rdx, qword ptr [rbp - 0x88]
    rdx = v6732;

    // 0x1408d84ea: or rdx, qword ptr [rbp - 0x70]
    rdx = v6796;

    // 0x1408d84ee: or rdx, qword ptr [rbp - 0x80]
    rdx = v6803;

    // 0x1408d84f2: or rdx, qword ptr [rbp - 0x20]
    rdx = v6810;

    // 0x1408d84f6: imul r11, rdx
    r11 = v6788;

    // 0x1408d84fa: add r11, rax
    r11 = t86;

    // 0x1408d84fd: sub rax, rdi
    rax = t87;

    // 0x1408d8500: mov r14, qword ptr [rbp - 0x18]
    r14 = v5752;

    // 0x1408d8508: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4598;

    // 0x1408d850f: sub rcx, rdi
    rcx = t88;

    // 0x1408d8512: sub rcx, rax
    rcx = v6852;

    // 0x1408d8515: add rax, rdi
    rax = v6710;

    // 0x1408d8518: mov r12, qword ptr [rbp - 0x30]
    r12 = v6270;

    // 0x1408d8520: add rcx, rax
    rcx = v6868;

    // 0x1408d8531: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3099;

    // 0x1408d8538: mov rsi, rbx
    rsi = v6903;

    // 0x1408d853b: xor rsi, rax
    rsi = t89;

    // 0x1408d853e: imul rsi, rax
    rsi = t90;

    // 0x1408d8542: mov rcx, rsi
    rcx = v6914;

    // 0x1408d8545: shr rcx, 0x3c
    rcx = t91;

    // 0x1408d8549: mov r8, rsi
    r8 = v6914;

    // 0x1408d854c: shr r8, 0x20
    r8 = t92;

    // 0x1408d8550: shr r8, cl
    r8 = t93;

    // 0x1408d8553: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4557;

    // 0x1408d8568: xor rbx, r9
    rbx = t94;

    // 0x1408d856b: imul rbx, r9
    rbx = t95;

    // 0x1408d856f: mov rcx, rbx
    rcx = v6965;

    // 0x1408d8572: shr rcx, 0x3c
    rcx = t96;

    // 0x1408d8576: mov r10, rbx
    r10 = v6965;

    // 0x1408d8579: shr r10, 0x20
    r10 = t97;

    // 0x1408d857d: shr r10, cl
    r10 = t98;

    // 0x1408d8580: xor esi, r8d
    rsi = t99;

    // 0x1408d8583: imul eax, esi
    rax = t100;

    // 0x1408d8586: xor ebx, r10d
    rbx = t101;

    // 0x1408d8589: imul r9d, ebx
    r9 = t102;

    // 0x1408d858d: xor r9d, eax
    r9 = t103;

    // 0x1408d8590: xor r9b, 0x9d
    r9 = t104;

    // 0x1408d8594: add r9b, 0x75
    r9 = t105;

    // 0x1408d8598: mov r8, qword ptr [rbp - 0x140]
    r8 = v3078;

    // 0x1408d859f: mov rax, r8
    rax = v7043;

    // 0x1408d85a2: and rax, 0xffffffffffffff00
    rax = t106;

    // 0x1408d85a8: movzx ecx, r9b
    rcx = t107;

    // 0x1408d85ac: or rcx, rax
    rcx = t108;

    // 0x1408d85b9: imul rax, rcx
    rax = t109;

    // 0x1408d85bd: sub rax, r8
    rax = t110;

    // 0x1408d85c0: mov r10, qword ptr [rbp - 0x68]
    r10 = v5812;

    // 0x1408d85d5: sub rcx, r8
    rcx = t111;

    // 0x1408d85d8: sub rcx, rax
    rcx = v7094;

    // 0x1408d85e5: add rsi, rcx
    rsi = t112;

    // 0x1408d85e8: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5905;

    // 0x1408d85f3: add rsi, rax
    rsi = v7081;

    // 0x1408d85f6: add r8, rsi
    r8 = v7043;

    // 0x1408d85fc: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4453;

    // 0x1408d8607: add rsi, r8
    rsi = v7134;

    // 0x1408d861b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4639;

    // 0x1408d8622: sub rsi, rax
    rsi = t113;

    // 0x1408d862f: add rcx, rsi
    rcx = t114;

    // 0x1408d8632: imul rcx, rdx
    rcx = v7196;

    // 0x1408d8643: add rdx, rcx
    rdx = t115;

    // 0x1408d864d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5058;

    // 0x1408d8658: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3381;

    // 0x1408d8662: sub rcx, rsi
    rcx = v7253;

    // 0x1408d8665: mov r8, r12
    r8 = v6876;

    // 0x1408d866c: add rcx, rsi
    rcx = v7247;

    // 0x1408d866f: add rcx, rdi
    rcx = v6710;

    // 0x1408d8679: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4693;

    // 0x1408d8680: mov rax, rdi
    rax = v7302;

    // 0x1408d8683: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4652;

    // 0x1408d868a: sub rax, rsi
    rax = t116;

    // 0x1408d8691: mov r12, r14
    r12 = v6844;

    // 0x1408d86a2: lea rdx, [rax + rsi]
    rdx = v7306;

    // 0x1408d86a6: sub rdi, rdx
    rdi = t117;

    // 0x1408d86ad: add rdx, rdi
    rdx = v7328;

    // 0x1408d86b0: sub rcx, rdx
    rcx = t118;

    // 0x1408d86b7: add rdi, rax
    rdi = v7316;

    // 0x1408d86ba: add rdx, rcx
    rdx = v7342;

    // 0x1408d86bd: add rdi, rcx
    rdi = v7358;

    // 0x1408d86c7: add rdi, rdx
    rdi = v7370;

    // 0x1408d86d8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4611;

    // 0x1408d86df: sub rcx, rsi
    rcx = t119;

    // 0x1408d86e6: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4678;

    // 0x1408d86ed: sub rdx, rsi
    rdx = t120;

    // 0x1408d86f0: sub rdx, rcx
    rdx = v7444;

    // 0x1408d86f7: add rdx, rcx
    rdx = v7438;

    // 0x1408d86fa: add rdx, rsi
    rdx = v7306;

    // 0x1408d870e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4572;

    // 0x1408d8718: add rax, qword ptr [rbp - 0x40]
    rax = t121;

    // 0x1408d871c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2835;

    // 0x1408d8729: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2917;

    // 0x1408d876c: mov r14, r8
    r14 = v7493;

    // 0x1408d8771: sub edi, eax
    rdi = t122;

    // 0x1408d8776: mov r9, rsi
    r9 = v7513;

    // 0x1408d878a: sub ebx, eax
    rbx = t123;

    // 0x1408d878c: sub ebx, edi
    rbx = t123;

    // 0x1408d878e: add edi, eax
    rdi = t124;

    // 0x1408d8797: sub r8d, edi
    r8 = t125;

    // 0x1408d879a: add edi, ebx
    rdi = t124;

    // 0x1408d879c: sub r8d, ebx
    r8 = t125;

    // 0x1408d879f: mov r11, qword ptr [rbp - 0x80]
    r11 = v4413;

    // 0x1408d87a7: add r8d, edi
    r8 = t124;

    // 0x1408d87b1: shr rax, 0x20
    rax = t126;

    // 0x1408d87b9: sub edx, eax
    rdx = t127;

    // 0x1408d87bf: add edx, eax
    rdx = t128;

    // 0x1408d87c8: sub r15d, edx
    r15 = t129;

    // 0x1408d87cb: add r15d, 0x785ee7b3
    r15 = t130;

    // 0x1408d87da: sub ecx, edx
    rcx = t131;

    // 0x1408d87dc: add edx, r15d
    rdx = t128;

    // 0x1408d87df: sub ecx, r15d
    rcx = t131;

    // 0x1408d87e6: mov r10, r11
    r10 = v7686;

    // 0x1408d87e9: add ecx, edx
    rcx = t128;

    // 0x1408d8807: mov r11, qword ptr [rbp - 0x28]
    r11 = v4626;

    // 0x1408d881b: mov r9, qword ptr [rbp - 0x70]
    r9 = v4091;

    // 0x1408d8823: add rcx, rax
    rcx = v7854;

    // 0x1408d8837: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5644;

    // 0x1408d8857: add rcx, rdx
    rcx = v7901;

    // 0x1408d885e: sub rdx, rcx
    rdx = v7897;

    // 0x1408d886b: add rsi, rdx
    rsi = v7923;

    // 0x1408d8873: sub rdx, rsi
    rdx = v7915;

    // 0x1408d8880: add rdi, rdx
    rdi = v7945;

    // 0x1408d888b: sub rdx, rdi
    rdx = v7937;

    // 0x1408d8898: add r8, rdx
    r8 = v7967;

    // 0x1408d889f: sub rdx, r8
    rdx = v7959;

    // 0x1408d88ac: add r9, rdx
    r9 = v7989;

    // 0x1408d88b3: add rax, r11
    rax = v7842;

    // 0x1408d88b6: add rax, rcx
    rax = v8003;

    // 0x1408d88b9: add rax, rsi
    rax = v8011;

    // 0x1408d88bc: add rax, rdi
    rax = v8019;

    // 0x1408d88bf: add rax, r8
    rax = v8027;

    // 0x1408d88c2: add rax, r9
    rax = v8035;

    // 0x1408d88d6: mov r12, r13
    r12 = v6653;

    // 0x1408d88e0: pop rbp
    rbp = v2057;

    // 0x14044c0fa: mov rsp, r12
    rsp = v8069;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6300;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6882;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6943;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7156;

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
    r9 = v7218;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7283;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7398;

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
    rbx = v6828;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7472;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ffa7f: mov rsi, rdx
    rsi = v8153;

    // 0x1400ffa82: mov rax, rcx
    rax = v8097;

    // 0x1400ffa85: movabs rdx, 0xbd5851841b075b4
    rdx = 0xbd5851841b075b4;

    // 0x1400ffa8f: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1400ffa99: mov r10, rcx
    r10 = v8097;

    // 0x1400ffa9c: imul r10, r9
    r10 = 0x0;

    // 0x1400ffaa0: mov rbx, r10
    rbx = v8241;

    // 0x1400ffaa7: mov rcx, r10
    rcx = v8241;

    // 0x1400ffab1: xor rbx, r10
    rbx = v8263;

    // 0x1400ffab8: xor rbx, rax
    rbx = v8277;

    // 0x1400ffabe: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400ffadf: xor rdi, rax
    rdi = v8307;

    // 0x1400ffae2: xor rdi, rcx
    rdi = v8309;

    // 0x1400ffae5: imul rbx, rdx
    rbx = 0x0;

    // 0x1400ffaf0: sub rax, rbx
    rax = v8327;

    // 0x1400ffaf3: mov rcx, rdi
    rcx = v8316;

    // 0x1400ffaf6: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee77 = t139;
    *(uint8_t*)0x7fff001fee76 = t140;
    *(uint8_t*)0x7fff001fee75 = t141;
    *(uint8_t*)0x7fff001fee74 = t142;
    *(uint8_t*)0x7fff001fee73 = t143;
    *(uint8_t*)0x7fff001fee72 = t144;
    *(uint8_t*)0x7fff001fee71 = t145;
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
    *(uint8_t*)0x7fff001fee97 = t146;
    *(uint8_t*)0x7fff001fee96 = t147;
    *(uint8_t*)0x7fff001fee95 = t148;
    *(uint8_t*)0x7fff001fee94 = t149;
    *(uint8_t*)0x7fff001fee93 = t150;
    *(uint8_t*)0x7fff001fee92 = t151;
    *(uint8_t*)0x7fff001fee91 = t152;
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
    *(uint8_t*)0x7fff001feecf = t153;
    *(uint8_t*)0x7fff001feece = t154;
    *(uint8_t*)0x7fff001feecd = t155;
    *(uint8_t*)0x7fff001feecc = t156;
    *(uint8_t*)0x7fff001feecb = t157;
    *(uint8_t*)0x7fff001feeca = t158;
    *(uint8_t*)0x7fff001feec9 = t159;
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
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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
    *(uint8_t*)0x7fff001fef2f = t167;
    *(uint8_t*)0x7fff001fef2e = t168;
    *(uint8_t*)0x7fff001fef2d = t169;
    *(uint8_t*)0x7fff001fef2c = t170;
    *(uint8_t*)0x7fff001fef2b = t171;
    *(uint8_t*)0x7fff001fef2a = t172;
    *(uint8_t*)0x7fff001fef29 = t173;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t174;
    *(uint8_t*)0x7fff001fef3e = t175;
    *(uint8_t*)0x7fff001fef3d = t176;
    *(uint8_t*)0x7fff001fef3c = t177;
    *(uint8_t*)0x7fff001fef3b = t178;
    *(uint8_t*)0x7fff001fef3a = t179;
    *(uint8_t*)0x7fff001fef39 = t180;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t181;
    *(uint8_t*)0x7fff001fef46 = t182;
    *(uint8_t*)0x7fff001fef45 = t183;
    *(uint8_t*)0x7fff001fef44 = t184;
    *(uint8_t*)0x7fff001fef43 = t185;
    *(uint8_t*)0x7fff001fef42 = t186;
    *(uint8_t*)0x7fff001fef41 = t187;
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
    *(uint8_t*)0x7fff001fef67 = t188;
    *(uint8_t*)0x7fff001fef66 = t189;
    *(uint8_t*)0x7fff001fef65 = t190;
    *(uint8_t*)0x7fff001fef64 = t191;
    *(uint8_t*)0x7fff001fef63 = t192;
    *(uint8_t*)0x7fff001fef62 = t193;
    *(uint8_t*)0x7fff001fef61 = t194;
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
    *(uint8_t*)0x7fff001fef97 = t195;
    *(uint8_t*)0x7fff001fef96 = t196;
    *(uint8_t*)0x7fff001fef95 = t197;
    *(uint8_t*)0x7fff001fef94 = t198;
    *(uint8_t*)0x7fff001fef93 = t199;
    *(uint8_t*)0x7fff001fef92 = t200;
    *(uint8_t*)0x7fff001fef91 = t201;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t202;
    *(uint8_t*)0x7fff001fef9e = t203;
    *(uint8_t*)0x7fff001fef9d = t204;
    *(uint8_t*)0x7fff001fef9c = t205;
    *(uint8_t*)0x7fff001fef9b = t206;
    *(uint8_t*)0x7fff001fef9a = t207;
    *(uint8_t*)0x7fff001fef99 = t208;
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
    *(uint8_t*)0x7fff001fefb7 = t209;
    *(uint8_t*)0x7fff001fefb6 = t210;
    *(uint8_t*)0x7fff001fefb5 = t211;
    *(uint8_t*)0x7fff001fefb4 = t212;
    *(uint8_t*)0x7fff001fefb3 = t213;
    *(uint8_t*)0x7fff001fefb2 = t214;
    *(uint8_t*)0x7fff001fefb1 = t215;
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

    // 0x1403d32b6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14185493a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141854948: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14185495a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14185496f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1408d7822: push rbp
    *(uint8_t*)0x7fff001fee37 = t188;
    *(uint8_t*)0x7fff001fee36 = t189;
    *(uint8_t*)0x7fff001fee35 = t190;
    *(uint8_t*)0x7fff001fee34 = t191;
    *(uint8_t*)0x7fff001fee33 = t192;
    *(uint8_t*)0x7fff001fee32 = t193;
    *(uint8_t*)0x7fff001fee31 = t194;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408d785b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x1408d7869: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x1408d788d: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x8963555a56b5c96e;

    // 0x1408d78a3: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x6b;
    *(uint8_t*)0x7fff001fedde = 0x78;
    *(uint8_t*)0x7fff001feddd = 0xb6;
    *(uint8_t*)0x7fff001feddc = 0x7c;
    *(uint8_t*)0x7fff001feddb = 0x20;
    *(uint8_t*)0x7fff001fedda = 0xf9;
    *(uint8_t*)0x7fff001fedd9 = 0x64;
    *(uint64_t*)0x7fff001fedd8 = v2822;

    // 0x1408d78a7: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x9b5fed2faf1af340;

    // 0x1408d78ad: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2947;

    // 0x1408d78c0: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x9b5fed2faf1af33f;

    // 0x1408d78c6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2977;

    // 0x1408d78d4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t223;
    *(uint8_t*)0x7fff001fedd6 = t224;
    *(uint8_t*)0x7fff001fedd5 = t225;
    *(uint8_t*)0x7fff001fedd4 = t226;
    *(uint8_t*)0x7fff001fedd3 = t227;
    *(uint8_t*)0x7fff001fedd2 = t228;
    *(uint8_t*)0x7fff001fedd1 = t229;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x1408d78db: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t230;
    *(uint8_t*)0x7fff001fedf6 = t231;
    *(uint8_t*)0x7fff001fedf5 = t232;
    *(uint8_t*)0x7fff001fedf4 = t233;
    *(uint8_t*)0x7fff001fedf3 = t234;
    *(uint8_t*)0x7fff001fedf2 = t235;
    *(uint8_t*)0x7fff001fedf1 = t236;
    *(uint64_t*)0x7fff001fedf0 = v3003;

    // 0x1408d78f1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3056;

    // 0x1408d78fe: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t237;
    *(uint8_t*)0x7fff001fecf6 = t238;
    *(uint8_t*)0x7fff001fecf5 = t239;
    *(uint8_t*)0x7fff001fecf4 = t240;
    *(uint8_t*)0x7fff001fecf3 = t241;
    *(uint8_t*)0x7fff001fecf2 = t242;
    *(uint8_t*)0x7fff001fecf1 = t243;
    *(uint64_t*)0x7fff001fecf0 = v3078;

    // 0x1408d7905: movzx ecx, cl
    *(bytes<0>*)<sym> = t244;
    *(bytes<0>*)<sym> = t245;

    // 0x1408d7983: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t246;
    *(uint8_t*)0x7fff001fed5e = t247;
    *(uint8_t*)0x7fff001fed5d = t248;
    *(uint8_t*)0x7fff001fed5c = t249;
    *(uint8_t*)0x7fff001fed5b = t250;
    *(uint8_t*)0x7fff001fed5a = t251;
    *(uint8_t*)0x7fff001fed59 = t252;
    *(uint64_t*)0x7fff001fed58 = v3099;

    // 0x1408d79ac: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t253;
    *(uint8_t*)0x7fff001fee16 = t254;
    *(uint8_t*)0x7fff001fee15 = t255;
    *(uint8_t*)0x7fff001fee14 = t256;
    *(uint8_t*)0x7fff001fee13 = t257;
    *(uint8_t*)0x7fff001fee12 = t258;
    *(uint8_t*)0x7fff001fee11 = t259;
    *(uint64_t*)0x7fff001fee10 = v3152;

    // 0x1408d79e2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t260;
    *(uint8_t*)0x7fff001fede6 = t261;
    *(uint8_t*)0x7fff001fede5 = t262;
    *(uint8_t*)0x7fff001fede4 = t263;
    *(uint8_t*)0x7fff001fede3 = t264;
    *(uint8_t*)0x7fff001fede2 = t265;
    *(uint8_t*)0x7fff001fede1 = t266;
    *(uint64_t*)0x7fff001fede0 = v3350;

    // 0x1408d7a62: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3381;

    // 0x1408d7ae2: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3670;

    // 0x1408d7afc: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = t267;

    // 0x1408d7b4d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1408d7b85: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x669eb507865b441a;

    // 0x1408d7b8f: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1408d7b9f: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3718;

    // 0x1408d7bca: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2917;

    // 0x1408d7bd1: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3816;

    // 0x1408d7be5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x948fee57f4718bed;

    // 0x1408d7bec: mov dword ptr [rbp - 0x90], r8d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1408d7c2c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1a10160a051ee922;

    // 0x1408d7c37: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1408d7c47: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4091;

    // 0x1408d7cba: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa4829c1149d168e0;

    // 0x1408d7cce: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x9e;
    *(uint8_t*)0x7fff001fed46 = 0xe4;
    *(uint8_t*)0x7fff001fed45 = 0xba;
    *(uint8_t*)0x7fff001fed44 = 0xda;
    *(uint8_t*)0x7fff001fed43 = 0xa1;
    *(uint8_t*)0x7fff001fed42 = 0x12;
    *(uint8_t*)0x7fff001fed41 = 0xe6;
    *(uint64_t*)0x7fff001fed40 = v4111;

    // 0x1408d7d07: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3fa867844b4dd243;

    // 0x1408d7d44: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x70119f67a2007c62;

    // 0x1408d7d55: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4413;

    // 0x1408d7d5d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4431;

    // 0x1408d7d70: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4453;

    // 0x1408d7d98: movzx ecx, cl
    *(bytes<0>*)<sym> = t268;
    *(bytes<0>*)<sym> = t269;

    // 0x1408d7d9e: and eax, ecx
    *(bytes<0>*)<sym> = t270;

    // 0x1408d7dca: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t271;
    *(uint8_t*)0x7fff001fed26 = t272;
    *(uint8_t*)0x7fff001fed25 = t273;
    *(uint8_t*)0x7fff001fed24 = t274;
    *(uint8_t*)0x7fff001fed23 = t275;
    *(uint8_t*)0x7fff001fed22 = t276;
    *(uint8_t*)0x7fff001fed21 = t277;
    *(uint64_t*)0x7fff001fed20 = v4557;

    // 0x1408d7dd4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x48;
    *(uint8_t*)0x7fff001fed66 = 0x3b;
    *(uint8_t*)0x7fff001fed65 = 0xd1;
    *(uint8_t*)0x7fff001fed64 = 0x38;
    *(uint8_t*)0x7fff001fed63 = 0x3f;
    *(uint8_t*)0x7fff001fed62 = 0x38;
    *(uint8_t*)0x7fff001fed61 = 0xc6;
    *(uint64_t*)0x7fff001fed60 = v4572;

    // 0x1408d7ddf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t278;
    *(uint8_t*)0x7fff001fee06 = t279;
    *(uint8_t*)0x7fff001fee05 = t280;
    *(uint8_t*)0x7fff001fee04 = t281;
    *(uint8_t*)0x7fff001fee03 = t282;
    *(uint8_t*)0x7fff001fee02 = t283;
    *(uint8_t*)0x7fff001fee01 = t284;
    *(uint64_t*)0x7fff001fee00 = v4585;

    // 0x1408d7de7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t285;
    *(uint8_t*)0x7fff001fed2e = t286;
    *(uint8_t*)0x7fff001fed2d = t287;
    *(uint8_t*)0x7fff001fed2c = t288;
    *(uint8_t*)0x7fff001fed2b = t289;
    *(uint8_t*)0x7fff001fed2a = t290;
    *(uint8_t*)0x7fff001fed29 = t291;
    *(uint64_t*)0x7fff001fed28 = v4598;

    // 0x1408d7df5: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t292;
    *(uint8_t*)0x7fff001fecfe = t293;
    *(uint8_t*)0x7fff001fecfd = t294;
    *(uint8_t*)0x7fff001fecfc = t295;
    *(uint8_t*)0x7fff001fecfb = t296;
    *(uint8_t*)0x7fff001fecfa = t297;
    *(uint8_t*)0x7fff001fecf9 = t298;
    *(uint64_t*)0x7fff001fecf8 = v4611;

    // 0x1408d7e0a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v4626;

    // 0x1408d7e15: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t299;
    *(uint8_t*)0x7fff001fed1e = t300;
    *(uint8_t*)0x7fff001fed1d = t301;
    *(uint8_t*)0x7fff001fed1c = t302;
    *(uint8_t*)0x7fff001fed1b = t303;
    *(uint8_t*)0x7fff001fed1a = t304;
    *(uint8_t*)0x7fff001fed19 = t305;
    *(uint64_t*)0x7fff001fed18 = v4639;

    // 0x1408d7e23: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t306;
    *(uint8_t*)0x7fff001fed0e = t307;
    *(uint8_t*)0x7fff001fed0d = t308;
    *(uint8_t*)0x7fff001fed0c = t309;
    *(uint8_t*)0x7fff001fed0b = t310;
    *(uint8_t*)0x7fff001fed0a = t311;
    *(uint8_t*)0x7fff001fed09 = t312;
    *(uint64_t*)0x7fff001fed08 = v4652;

    // 0x1408d7e31: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t313;
    *(uint8_t*)0x7fff001fed36 = t314;
    *(uint8_t*)0x7fff001fed35 = t315;
    *(uint8_t*)0x7fff001fed34 = t316;
    *(uint8_t*)0x7fff001fed33 = t317;
    *(uint8_t*)0x7fff001fed32 = t318;
    *(uint8_t*)0x7fff001fed31 = t319;
    *(uint64_t*)0x7fff001fed30 = v4665;

    // 0x1408d7e3f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t320;
    *(uint8_t*)0x7fff001fed06 = t321;
    *(uint8_t*)0x7fff001fed05 = t322;
    *(uint8_t*)0x7fff001fed04 = t323;
    *(uint8_t*)0x7fff001fed03 = t324;
    *(uint8_t*)0x7fff001fed02 = t325;
    *(uint8_t*)0x7fff001fed01 = t326;
    *(uint64_t*)0x7fff001fed00 = v4678;

    // 0x1408d7e55: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4693;

    // 0x1408d7e90: test r12, r12
    *(bytes<0>*)<sym> = v4493;

    // 0x1408d7e96: mov r11d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t267;

    // 0x1408d7e9a: and r11d, eax
    *(bytes<0>*)<sym> = t327;

    // 0x1408d7e9d: mov dword ptr [rbp - 8], r11d
    *(uint8_t*)0x7fff001fee2b = t328;
    *(uint8_t*)0x7fff001fee2a = t329;
    *(uint8_t*)0x7fff001fee29 = t330;
    *(uint32_t*)0x7fff001fee28 = v4765;

    // 0x1408d7f20: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t331;
    *(uint8_t*)0x7fff001fed3e = t332;
    *(uint8_t*)0x7fff001fed3d = t333;
    *(uint8_t*)0x7fff001fed3c = t334;
    *(uint8_t*)0x7fff001fed3b = t335;
    *(uint8_t*)0x7fff001fed3a = t336;
    *(uint8_t*)0x7fff001fed39 = t337;
    *(uint64_t*)0x7fff001fed38 = v4923;

    // 0x1408d7f44: cmp bx, di
    *(bytes<0>*)<sym> = 0x1;

    // 0x1408d7f5c: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408d7f75: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5058;

    // 0x1408d803d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0xf;
    *(uint8_t*)0x7fff001fed49 = 0xfa;
    *(uint64_t*)0x7fff001fed48 = v5284;

    // 0x1408d8165: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6e081cb963208233;

    // 0x1408d8175: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5644;

    // 0x1408d81b7: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t338;
    *(uint8_t*)0x7fff001fedf6 = t339;
    *(uint8_t*)0x7fff001fedf5 = t340;
    *(uint8_t*)0x7fff001fedf4 = t341;
    *(uint8_t*)0x7fff001fedf3 = t342;
    *(uint8_t*)0x7fff001fedf2 = t343;
    *(uint8_t*)0x7fff001fedf1 = t344;
    *(uint64_t*)0x7fff001fedf0 = v5724;

    // 0x1408d81c8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5752;

    // 0x1408d81fc: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5812;

    // 0x1408d8246: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5905;

    // 0x1408d8268: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x78;
    *(uint8_t*)0x7fff001fedee = 0x9f;
    *(uint8_t*)0x7fff001feded = 0xb9;
    *(uint8_t*)0x7fff001fedec = 0xe1;
    *(uint8_t*)0x7fff001fedeb = 0x81;
    *(uint8_t*)0x7fff001fedea = 0xb7;
    *(uint8_t*)0x7fff001fede9 = 0x4e;
    *(uint64_t*)0x7fff001fede8 = v5951;

    // 0x1408d82c0: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x4b;
    *(uint8_t*)0x7fff001fedfe = 0xd0;
    *(uint8_t*)0x7fff001fedfd = 0x95;
    *(uint8_t*)0x7fff001fedfc = 0x37;
    *(uint8_t*)0x7fff001fedfb = 0xd7;
    *(uint8_t*)0x7fff001fedfa = 0x74;
    *(uint8_t*)0x7fff001fedf9 = 0x34;
    *(uint64_t*)0x7fff001fedf8 = v6060;

    // 0x1408d830a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0xdd;
    *(uint8_t*)0x7fff001fee2e = 0xd4;
    *(uint8_t*)0x7fff001fee2d = 0xf1;
    *(uint8_t*)0x7fff001fee2c = 0x59;
    *(uint8_t*)0x7fff001fee2b = 0x9c;
    *(uint8_t*)0x7fff001fee2a = 0xbd;
    *(uint8_t*)0x7fff001fee29 = 0xb8;
    *(uint64_t*)0x7fff001fee28 = v6172;

    // 0x1408d8348: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6252;

    // 0x1408d8353: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6270;

    // 0x1408d8411: cmp r11, rsi
    *(bytes<0>*)<sym> = v6331;

    // 0x1408d842c: mov qword ptr [r11 + r14], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6533;

    // 0x1408d8430: cmp rax, rsi
    *(bytes<0>*)<sym> = v6386;

    // 0x1408d843f: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408d8457: mov qword ptr [r11 + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v6597;

    // 0x1408d846b: cmp r8, r10
    *(bytes<0>*)<sym> = v6496;

    // 0x1408d8479: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = 0xdd;
    *(uint8_t*)0x7fff001fee46 = 0xd4;
    *(uint8_t*)0x7fff001fee45 = 0xf1;
    *(uint8_t*)0x7fff001fee44 = 0x59;
    *(uint8_t*)0x7fff001fee43 = 0x9c;
    *(uint8_t*)0x7fff001fee42 = 0xbd;
    *(uint8_t*)0x7fff001fee41 = 0xb8;
    *(uint64_t*)0x7fff001fee40 = v6655;

    // 0x1408d847d: mov qword ptr [r13 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6300;

    // 0x1408d8523: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x55;
    *(uint8_t*)0x7fff001fee76 = 0x5a;
    *(uint8_t*)0x7fff001fee75 = 0x61;
    *(uint8_t*)0x7fff001fee74 = 0x9e;
    *(uint8_t*)0x7fff001fee73 = 0xc4;
    *(uint8_t*)0x7fff001fee72 = 0x63;
    *(uint8_t*)0x7fff001fee71 = 0x14;
    *(uint64_t*)0x7fff001fee70 = v6882;

    // 0x1408d855a: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t345;
    *(uint8_t*)0x7fff001fee8e = t346;
    *(uint8_t*)0x7fff001fee8d = t347;
    *(uint8_t*)0x7fff001fee8c = t348;
    *(uint8_t*)0x7fff001fee8b = t349;
    *(uint8_t*)0x7fff001fee8a = t350;
    *(uint8_t*)0x7fff001fee89 = t351;
    *(uint64_t*)0x7fff001fee88 = v6943;

    // 0x1408d8580: xor esi, r8d
    *(bytes<0>*)<sym> = t352;

    // 0x1408d8583: imul eax, esi
    *(bytes<0>*)<sym> = t353;

    // 0x1408d8586: xor ebx, r10d
    *(bytes<0>*)<sym> = t354;

    // 0x1408d8589: imul r9d, ebx
    *(bytes<0>*)<sym> = t355;

    // 0x1408d858d: xor r9d, eax
    *(bytes<0>*)<sym> = t356;

    // 0x1408d85a8: movzx ecx, r9b
    *(bytes<0>*)<sym> = t357;
    *(bytes<0>*)<sym> = t358;

    // 0x1408d860a: mov qword ptr [r13 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
    *(uint64_t*)0x7fff001fee90 = v7156;

    // 0x1408d8646: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t366;
    *(uint8_t*)0x7fff001fef2e = t367;
    *(uint8_t*)0x7fff001fef2d = t368;
    *(uint8_t*)0x7fff001fef2c = t369;
    *(uint8_t*)0x7fff001fef2b = t370;
    *(uint8_t*)0x7fff001fef2a = t371;
    *(uint8_t*)0x7fff001fef29 = t372;
    *(uint64_t*)0x7fff001fef28 = v7218;

    // 0x1408d8672: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x55;
    *(uint8_t*)0x7fff001fef36 = 0x5a;
    *(uint8_t*)0x7fff001fef35 = 0x61;
    *(uint8_t*)0x7fff001fef34 = 0x9e;
    *(uint8_t*)0x7fff001fef33 = 0xc4;
    *(uint8_t*)0x7fff001fef32 = 0x63;
    *(uint8_t*)0x7fff001fef31 = 0x14;
    *(uint64_t*)0x7fff001fef30 = v7283;

    // 0x1408d86ca: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t373;
    *(uint8_t*)0x7fff001fef3e = t374;
    *(uint8_t*)0x7fff001fef3d = t375;
    *(uint8_t*)0x7fff001fef3c = t376;
    *(uint8_t*)0x7fff001fef3b = t377;
    *(uint8_t*)0x7fff001fef3a = t378;
    *(uint8_t*)0x7fff001fef39 = t379;
    *(uint64_t*)0x7fff001fef38 = v7398;

    // 0x1408d86d1: mov qword ptr [r13 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t380;
    *(uint8_t*)0x7fff001fef96 = t381;
    *(uint8_t*)0x7fff001fef95 = t382;
    *(uint8_t*)0x7fff001fef94 = t383;
    *(uint8_t*)0x7fff001fef93 = t384;
    *(uint8_t*)0x7fff001fef92 = t385;
    *(uint8_t*)0x7fff001fef91 = t386;
    *(uint64_t*)0x7fff001fef90 = v6828;

    // 0x1408d86fd: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
    *(uint64_t*)0x7fff001fefb0 = v7472;

    // 0x1408d8771: sub edi, eax
    *(bytes<0>*)<sym> = t394;

    // 0x1408d878a: sub ebx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1408d878e: add edi, eax
    *(bytes<0>*)<sym> = t396;

    // 0x1408d8797: sub r8d, edi
    *(bytes<0>*)<sym> = t397;

    // 0x1408d87aa: mov dword ptr [r13 + 0x198], r8d
    *(uint8_t*)0x7fff001fefdb = t398;
    *(uint8_t*)0x7fff001fefda = t399;
    *(uint8_t*)0x7fff001fefd9 = t400;
    *(uint32_t*)0x7fff001fefd8 = v7646;

    // 0x1408d87b9: sub edx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x1408d87bf: add edx, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1408d87c8: sub r15d, edx
    *(bytes<0>*)<sym> = t403;

    // 0x1408d87cb: add r15d, 0x785ee7b3
    *(bytes<0>*)<sym> = t404;

    // 0x1408d87da: sub ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x1408d87eb: mov dword ptr [r13 + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = t406;
    *(uint8_t*)0x7fff001fefde = t407;
    *(uint8_t*)0x7fff001fefdd = t408;
    *(uint8_t*)0x7fff001fefdc = t409;
    *(uint32_t*)0x7fff001fefdc = v7734;

    // 0x1408d87f2: mov dword ptr [r13 + 0x1a0], esi
    *(uint32_t*)0x7fff001fefe0 = 0x1e899276;

    // 0x1408d8826: mov qword ptr [r13 + 0x1a4], rcx
    *(uint64_t*)0x7fff001fefe4 = v7868;

    // 0x14044c0fd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x14044c102;

    // 0x14044c10a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc1;
    *(uint64_t*)0x7fff001feff8 = 0x14044c10e;

    // 0x1400ffa76: push r14
    *(uint8_t*)0x7fff001feff7 = t410;
    *(uint8_t*)0x7fff001feff6 = t411;
    *(uint8_t*)0x7fff001feff5 = t412;
    *(uint8_t*)0x7fff001feff4 = t413;
    *(uint8_t*)0x7fff001feff3 = t414;
    *(uint8_t*)0x7fff001feff2 = t415;
    *(uint8_t*)0x7fff001feff1 = t416;
    *(uint64_t*)0x7fff001feff0 = v8109;

    // 0x1400ffa78: push rsi
    *(uint8_t*)0x7fff001fefef = t417;
    *(uint8_t*)0x7fff001fefee = t418;
    *(uint8_t*)0x7fff001fefed = t419;
    *(uint8_t*)0x7fff001fefec = t420;
    *(uint8_t*)0x7fff001fefeb = t421;
    *(uint8_t*)0x7fff001fefea = t422;
    *(uint8_t*)0x7fff001fefe9 = t423;
    *(uint64_t*)0x7fff001fefe8 = v8117;

    // 0x1400ffa79: push rdi
    *(uint8_t*)0x7fff001fefe7 = t424;
    *(uint8_t*)0x7fff001fefe6 = t425;
    *(uint8_t*)0x7fff001fefe5 = t426;
    *(uint8_t*)0x7fff001fefe3 = t427;
    *(uint8_t*)0x7fff001fefe2 = t428;
    *(uint8_t*)0x7fff001fefe1 = t429;
    *(uint64_t*)0x7fff001fefe0 = v8149;

    // 0x1400ffa7a: push rbx
    *(uint8_t*)0x7fff001fefdf = t430;
    *(uint8_t*)0x7fff001fefde = t431;
    *(uint8_t*)0x7fff001fefdd = t432;
    *(uint8_t*)0x7fff001fefdc = t433;
    *(uint8_t*)0x7fff001fefdb = t434;
    *(uint8_t*)0x7fff001fefda = t435;
    *(uint8_t*)0x7fff001fefd9 = t436;
    *(uint64_t*)0x7fff001fefd8 = v8147;

    // 0x1400ffabb: mov qword ptr [rsi], r8
    *(uint8_t*)0x7 = 0x55;
    *(uint8_t*)0x6 = 0x5a;
    *(uint8_t*)0x5 = 0x61;
    *(uint8_t*)0x4 = 0x9e;
    *(uint8_t*)0x3 = 0xc4;
    *(uint8_t*)0x2 = 0x63;
    *(uint8_t*)0x1 = 0x14;
    *(uint64_t*)0x0 = v8103;

    // 0x1400ffaf6: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0xf;
    *(uint8_t*)0x7fff001fefa9 = 0xfa;
    *(uint64_t*)0x7fff001fefa8 = 0x1400ffaf8;

    // 0x8b39787bd3cf119e: add byte ptr [rax], al
    *(uint8_t*)0x8b39787bd3cefb2c = 0xf8;
```
