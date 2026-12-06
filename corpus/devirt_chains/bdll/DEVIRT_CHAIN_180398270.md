# Devirtualized pseudocode — chain bdll_180398270

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180398270` |
| seed | `0x79b8e05f3cf23dcf` |
| insns_emulated | `10000` |
| expected_insns | `836` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x471c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 794 |
| raw mem_writes | 19303 |
| stmts after lifting | 20097 |
| constant-only writes before fold | 19273 |
| constant-only writes after fold  | 19273 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 18677 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x471e
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2870)
    t2 = (v2863 + v2872)
    t3 = (v2888 + v2880)
    t4 = (v2909 * v2846)
    t5 = (v2917 + v2833)
    t6 = (v2931 ^ v2929)
    t7 = (v2933 * v2929)
    t8 = (v2944 >> 0x3c)
    t9 = (v2953 >> 0x20)
   t10 = (v2955 >> (zext<64>(extract<7:0>(v2946)) & 0x3f))
   t11 = (v2962 ^ v2940)
   t12 = (v2978 ^ v2976)
   t13 = (v2980 * v2976)
   t14 = (v2991 >> 0x3c)
   t15 = (v3000 >> 0x20)
   t16 = (v3002 >> (zext<64>(extract<7:0>(v2993)) & 0x3f))
   t17 = (v2969 * v2929)
   t18 = (v3009 ^ v2987)
   t19 = (v3020 * v2976)
   t20 = (v3027 ^ v3016)
   t21 = (v3038 ^ v3031)
   t22 = concat(0x0, ((v3052 == 0) ? 0x1 : 0x0))
   t23 = (v3069 ^ v3067)
   t24 = (v3071 * v3067)
   t25 = (v3082 >> 0x3c)
   t26 = (v3091 >> 0x20)
   t27 = (v3093 >> (zext<64>(extract<7:0>(v3084)) & 0x3f))
   t28 = (v3100 ^ v3078)
   t29 = (v3107 * v3067)
   t30 = (v3114 ^ v3016)
   t31 = (v3125 ^ v3118)
   t32 = concat(0x0, ((v3139 == 0) ? 0x1 : 0x0))
   t33 = (v3134 | v3047)
   t34 = concat(0x0, ((v3166 == 1) ? 0x1 : 0x0))
   t35 = (v3172 ^ v3170)
   t36 = (v3174 * v3170)
   t37 = (v3185 >> 0x3c)
   t38 = (v3194 >> 0x20)
   t39 = (v3196 >> (zext<64>(extract<7:0>(v3187)) & 0x3f))
   t40 = (v3203 ^ v3181)
   t41 = (v3210 * v3170)
   t42 = (v3217 ^ v3016)
   t43 = concat(0x0, ((v3243 == 0) ? 0x1 : 0x0))
   t44 = concat(0x0, ((v3243 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3262)
   t46 = (v2890 * v3263)
   t47 = (v3335 - v3270)
   t48 = (v3270 + v2870)
   t49 = (v3546 + v2872)
   t50 = (v3561 + v3553)
   t51 = (v3563 * v3274)
   t52 = (v3327 - v3571)
   t53 = (v3571 + v2870)
   t54 = (v3600 + v3596)
   t55 = (v3681 - v3571)
   t56 = (v3689 - v3596)
   t57 = (v2921 ^ v3705)
   t58 = (v3707 * v3705)
   t59 = (v3718 >> 0x3c)
   t60 = (v3727 >> 0x20)
   t61 = (v3729 >> (zext<64>(extract<7:0>(v3720)) & 0x3f))
   t62 = (v3743 + v3697)
   t63 = (v3736 ^ v3714)
   t64 = (v3753 * v3705)
   t65 = (v3760 ^ v3016)
   t66 = (v3973 + v3771)
   t67 = (v3975 * v3575)
   t68 = (v4196 - v3983)
   t69 = (v4206 + v4198)
   t70 = (v4439 - v4220)
   t71 = (v4638 - v4220)
   t72 = (v4640 - v4449)
   t73 = (v4656 + v4648)
   t74 = (v4699 + v4220)
   t75 = (v4437 - v4712)
   t76 = (v4712 + v4728)
   t77 = (v4740 - v4732)
   t78 = (v5147 - v4220)
   t79 = (v5154 - v4449)
   t80 = (v5170 - v4728)
   t81 = (v5178 - v4981)
   t82 = (v5194 + v5186)
   t83 = (v4220 + v3351)
   t84 = (v5204 + v4699)
   t85 = (v5212 + v4728)
   t86 = (v5220 + v4981)
   t87 = (v5236 + v5228)
   t88 = (v5441 + v5449)
   t89 = (v5453 * v5451)
   t90 = (v5459 - v5455)
   t91 = (v5421 + v5461)
   t92 = (v5429 + v5455)
   t93 = (v5491 - v5483)
   t94 = (v5515 - v5455)
   t95 = (v5523 - v5503)
   t96 = (v5539 + v5531)
   t97 = (v5549 * v5449)
   t98 = (v5451 - v5455)
   t99 = (v5556 + v5441)
  t100 = (v5605 - v5455)
  t101 = (v5455 + v5578)
  t102 = (v5613 - v5503)
  t103 = (v5568 - v5503)
  t104 = (v5629 + v5503)
  t105 = (v5675 - v5691)
  t106 = (v5683 + v5691)
  t107 = (v5703 + v5733)
  t108 = (v5747 - v5745)
  t109 = zext<?>(v5823)
  t110 = (v5824 | v5838)
  t111 = (v5852 * v5845)
  t112 = (v5854 + v5745)
  t113 = (v5893 - v5899)
  t114 = (v5909 | v3245)
  t115 = (v5911 | v3054)
  t116 = (v5927 * v5901)
  t117 = (v5938 - v5940)
  t118 = (v5950 + v5940)
  t119 = (v5956 * v5954)
  t120 = (v5899 + v5934)
  t121 = (v5940 - v5962)
  t122 = (v5970 + v5950)
  t123 = (v5958 - v5962)
  t124 = (v5978 - v6003)
  t125 = (v5934 + v6003)
  t126 = -(v6029)
  t127 = (v6003 + v5962)
  t128 = (v6057 + v6045)
  t129 = (v6086 - v6088)
  t130 = (v6090 * v5845)
  t131 = (v6098 + v6088)
  t132 = (v6123 * v3274)
  t133 = (v5431 - v6137)
  t134 = (v6133 + v6141)
  t135 = (v6157 + v6149)
  t136 = (v6182 + v6190)
  t137 = (v6149 - v6200)
  t138 = (v6212 + v6190)
  t139 = (v6137 + v5578)
  t140 = (v6192 - v6246)
  t141 = (v6250 - v6200)
  t142 = (v6236 + v6200)
  t143 = (v6266 + v6246)
  t144 = (v6274 + v6282)
  t145 = (v6320 | v3245)
  t146 = (v6329 | v3054)
  t147 = (v6336 | v5838)
  t148 = (v6343 * v6354)
  t149 = (v6709 - v6707)
  t150 = (v6719 + v6711)
  t151 = (v6741 - v6733)
  t152 = (v6753 + v6733)
  t153 = (v6765 - v6757)
  t154 = (v6775 + v6767)
  t155 = (v6797 - v6789)
  t156 = (v6789 + v3351)
  t157 = (v6815 + v6807)
  t158 = (v6817 + v6825)
  t159 = (v6848 * v6850)
  t160 = (v6852 + v3390)
  t161 = (v6871 * v6850)
  t162 = (v6873 + v6877)
  t163 = (v6873 - v6881)
  t164 = (v6893 + v6885)
  t165 = (v6877 + v6907)
  t166 = (v6907 - v6923)
  t167 = (v6935 + v6927)
  t168 = (v6881 + v6856)
  t169 = (v6957 + v6923)
  t170 = (v6965 + v6945)
  t171 = (v6981 + v6973)
  t172 = (v6983 + v5263)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2048)
  t195 = extract<55:48>(v2048)
  t196 = extract<47:40>(v2048)
  t197 = extract<39:32>(v2048)
  t198 = extract<31:24>(v2048)
  t199 = extract<23:16>(v2048)
  t200 = extract<15:8>(v2048)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2247)
  t230 = extract<55:48>(v2247)
  t231 = extract<47:40>(v2247)
  t232 = extract<39:32>(v2247)
  t233 = extract<31:24>(v2247)
  t234 = extract<23:16>(v2247)
  t235 = extract<15:8>(v2247)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2057)
  t251 = extract<55:48>(v2057)
  t252 = extract<47:40>(v2057)
  t253 = extract<39:32>(v2057)
  t254 = extract<31:24>(v2057)
  t255 = extract<23:16>(v2057)
  t256 = extract<15:8>(v2057)
  t257 = extract<63:56>(v2846)
  t258 = extract<55:48>(v2846)
  t259 = extract<47:40>(v2846)
  t260 = extract<39:32>(v2846)
  t261 = extract<31:24>(v2846)
  t262 = extract<23:16>(v2846)
  t263 = extract<15:8>(v2846)
  t264 = (v3221 - v3228)
  t265 = (extract<31:0>(v3260) & extract<31:0>(v3168))
  t266 = extract<63:56>(v3364)
  t267 = extract<55:48>(v3364)
  t268 = extract<47:40>(v3364)
  t269 = extract<39:32>(v3364)
  t270 = extract<31:24>(v3364)
  t271 = extract<23:16>(v3364)
  t272 = extract<15:8>(v3364)
  t273 = extract<63:56>(v3377)
  t274 = extract<55:48>(v3377)
  t275 = extract<47:40>(v3377)
  t276 = extract<39:32>(v3377)
  t277 = extract<31:24>(v3377)
  t278 = extract<23:16>(v3377)
  t279 = extract<15:8>(v3377)
  t280 = extract<63:56>(v3403)
  t281 = extract<55:48>(v3403)
  t282 = extract<47:40>(v3403)
  t283 = extract<39:32>(v3403)
  t284 = extract<31:24>(v3403)
  t285 = extract<23:16>(v3403)
  t286 = extract<15:8>(v3403)
  t287 = extract<63:56>(v3416)
  t288 = extract<55:48>(v3416)
  t289 = extract<47:40>(v3416)
  t290 = extract<39:32>(v3416)
  t291 = extract<31:24>(v3416)
  t292 = extract<23:16>(v3416)
  t293 = extract<15:8>(v3416)
  t294 = extract<63:56>(v3429)
  t295 = extract<55:48>(v3429)
  t296 = extract<47:40>(v3429)
  t297 = extract<39:32>(v3429)
  t298 = extract<31:24>(v3429)
  t299 = extract<23:16>(v3429)
  t300 = extract<15:8>(v3429)
  t301 = extract<63:56>(v3444)
  t302 = extract<55:48>(v3444)
  t303 = extract<47:40>(v3444)
  t304 = extract<39:32>(v3444)
  t305 = extract<31:24>(v3444)
  t306 = extract<23:16>(v3444)
  t307 = extract<15:8>(v3444)
  t308 = extract<63:56>(v3457)
  t309 = extract<55:48>(v3457)
  t310 = extract<47:40>(v3457)
  t311 = extract<39:32>(v3457)
  t312 = extract<31:24>(v3457)
  t313 = extract<23:16>(v3457)
  t314 = extract<15:8>(v3457)
  t315 = extract<63:56>(v3483)
  t316 = extract<55:48>(v3483)
  t317 = extract<47:40>(v3483)
  t318 = extract<39:32>(v3483)
  t319 = extract<31:24>(v3483)
  t320 = extract<23:16>(v3483)
  t321 = extract<15:8>(v3483)
  t322 = extract<63:56>(v3274)
  t323 = extract<55:48>(v3274)
  t324 = extract<47:40>(v3274)
  t325 = extract<39:32>(v3274)
  t326 = extract<31:24>(v3262)
  t327 = extract<23:16>(v3262)
  t328 = extract<15:8>(v3262)
  t329 = extract<63:56>(v3602)
  t330 = extract<55:48>(v3602)
  t331 = extract<47:40>(v3602)
  t332 = extract<39:32>(v3602)
  t333 = extract<31:24>(v3602)
  t334 = extract<23:16>(v3602)
  t335 = extract<15:8>(v3602)
  t336 = extract<63:56>(v3764)
  t337 = extract<55:48>(v3764)
  t338 = extract<47:40>(v3764)
  t339 = extract<39:32>(v3764)
  t340 = extract<31:24>(v3764)
  t341 = extract<23:16>(v3764)
  t342 = extract<15:8>(v3764)
  t343 = extract<63:56>(v4699)
  t344 = extract<55:48>(v4699)
  t345 = extract<47:40>(v4699)
  t346 = extract<39:32>(v4699)
  t347 = extract<31:24>(v4699)
  t348 = extract<23:16>(v4699)
  t349 = extract<15:8>(v4699)
  t350 = extract<63:56>(v5263)
  t351 = extract<55:48>(v5263)
  t352 = extract<47:40>(v5263)
  t353 = extract<39:32>(v5263)
  t354 = extract<31:24>(v5263)
  t355 = extract<23:16>(v5263)
  t356 = extract<15:8>(v5263)
  t357 = extract<63:56>(v5394)
  t358 = extract<55:48>(v5394)
  t359 = extract<47:40>(v5394)
  t360 = extract<39:32>(v5394)
  t361 = extract<31:24>(v5394)
  t362 = extract<23:16>(v5394)
  t363 = extract<15:8>(v5394)
  t364 = extract<63:56>(v5782)
  t365 = extract<55:48>(v5782)
  t366 = extract<47:40>(v5782)
  t367 = extract<39:32>(v5782)
  t368 = extract<31:24>(v5782)
  t369 = extract<23:16>(v5782)
  t370 = extract<15:8>(v5782)
  t371 = extract<63:56>(v5797)
  t372 = extract<55:48>(v5797)
  t373 = extract<47:40>(v5797)
  t374 = extract<39:32>(v5797)
  t375 = extract<31:24>(v5797)
  t376 = extract<23:16>(v5797)
  t377 = extract<15:8>(v5797)
  t378 = extract<63:56>(v5737)
  t379 = extract<55:48>(v5737)
  t380 = extract<47:40>(v5737)
  t381 = extract<39:32>(v5737)
  t382 = extract<31:24>(v5737)
  t383 = extract<23:16>(v5737)
  t384 = extract<15:8>(v5737)
  t385 = (0x1 & v3262)
  t386 = extract<63:56>(v5858)
  t387 = extract<55:48>(v5858)
  t388 = extract<47:40>(v5858)
  t389 = extract<39:32>(v5858)
  t390 = extract<31:24>(v5858)
  t391 = extract<23:16>(v5858)
  t392 = extract<15:8>(v5858)
  t393 = extract<63:56>(v6065)
  t394 = extract<55:48>(v6065)
  t395 = extract<47:40>(v6065)
  t396 = extract<39:32>(v6065)
  t397 = extract<31:24>(v6065)
  t398 = extract<23:16>(v6065)
  t399 = extract<15:8>(v6065)
  t400 = extract<63:56>(v6102)
  t401 = extract<55:48>(v6102)
  t402 = extract<47:40>(v6102)
  t403 = extract<39:32>(v6102)
  t404 = extract<31:24>(v6102)
  t405 = extract<23:16>(v6102)
  t406 = extract<15:8>(v6102)
  t407 = extract<63:56>(v6286)
  t408 = extract<55:48>(v6286)
  t409 = extract<47:40>(v6286)
  t410 = extract<39:32>(v6286)
  t411 = extract<31:24>(v6286)
  t412 = extract<23:16>(v6286)
  t413 = extract<15:8>(v6286)
  t414 = extract<63:56>(v5895)
  t415 = extract<55:48>(v5895)
  t416 = extract<47:40>(v5895)
  t417 = extract<39:32>(v5895)
  t418 = extract<31:24>(v5895)
  t419 = extract<23:16>(v5895)
  t420 = extract<15:8>(v5895)
  t421 = extract<63:56>(v6366)
  t422 = extract<55:48>(v6366)
  t423 = extract<47:40>(v6366)
  t424 = extract<39:32>(v6366)
  t425 = extract<31:24>(v6366)
  t426 = extract<23:16>(v6366)
  t427 = extract<15:8>(v6366)
  t428 = extract<63:56>(v6829)
  t429 = extract<55:48>(v6829)
  t430 = extract<47:40>(v6829)
  t431 = extract<39:32>(v6829)
  t432 = extract<31:24>(v6829)
  t433 = extract<23:16>(v6829)
  t434 = extract<15:8>(v6829)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a3e3fe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181308cbb: mov rbp, rsp
    rbp = v2809;

    // 0x181308cc5: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x181308cd9: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181308ce8: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x181308d04: sub r8, r15
    r8 = t1;

    // 0x181308d07: add rax, r8
    rax = t2;

    // 0x181308d14: add rdi, rax
    rdi = t3;

    // 0x181308d31: imul rax, rdx
    rax = t4;

    // 0x181308d35: add rax, r9
    rax = t5;

    // 0x181308d42: mov r10, rax
    r10 = v2921;

    // 0x181308d45: xor r10, r9
    r10 = t6;

    // 0x181308d48: imul r10, r9
    r10 = t7;

    // 0x181308d4c: mov rcx, r10
    rcx = v2940;

    // 0x181308d4f: shr rcx, 0x3c
    rcx = t8;

    // 0x181308d53: mov rdx, r10
    rdx = v2940;

    // 0x181308d56: shr rdx, 0x20
    rdx = t9;

    // 0x181308d5a: shr rdx, cl
    rdx = t10;

    // 0x181308d5d: xor rdx, r10
    rdx = t11;

    // 0x181308d6a: mov r11, rax
    r11 = v2921;

    // 0x181308d6d: xor r11, r10
    r11 = t12;

    // 0x181308d70: imul r11, r10
    r11 = t13;

    // 0x181308d74: mov rcx, r11
    rcx = v2987;

    // 0x181308d77: shr rcx, 0x3c
    rcx = t14;

    // 0x181308d7b: mov rbx, r11
    rbx = v2987;

    // 0x181308d7e: shr rbx, 0x20
    rbx = t15;

    // 0x181308d82: shr rbx, cl
    rbx = t16;

    // 0x181308d85: imul rdx, r9
    rdx = t17;

    // 0x181308d89: xor rbx, r11
    rbx = t18;

    // 0x181308d8c: imul rbx, r10
    rbx = t19;

    // 0x181308d90: xor rbx, rdx
    rbx = t20;

    // 0x181308d9f: xor r9, rbx
    r9 = t21;

    // 0x181308da2: setne cl
    rcx = t22;

    // 0x181308db6: mov r11, rax
    r11 = v2921;

    // 0x181308db9: xor r11, r10
    r11 = t23;

    // 0x181308dbc: imul r11, r10
    r11 = t24;

    // 0x181308dc0: mov rcx, r11
    rcx = v3078;

    // 0x181308dc3: shr rcx, 0x3c
    rcx = t25;

    // 0x181308dc7: mov rbx, r11
    rbx = v3078;

    // 0x181308dca: shr rbx, 0x20
    rbx = t26;

    // 0x181308dce: shr rbx, cl
    rbx = t27;

    // 0x181308dd1: xor rbx, r11
    rbx = t28;

    // 0x181308dd4: imul rbx, r10
    rbx = t29;

    // 0x181308dd8: xor rbx, rdx
    rbx = t30;

    // 0x181308de8: xor rcx, rbx
    rcx = t31;

    // 0x181308deb: setne r10b
    r10 = t32;

    // 0x181308df8: or rcx, r9
    rcx = t33;

    // 0x181308dfb: sete bl
    rbx = t34;

    // 0x181308e08: mov r10, rax
    r10 = v2921;

    // 0x181308e0b: xor r10, r9
    r10 = t35;

    // 0x181308e0e: imul r10, r9
    r10 = t36;

    // 0x181308e12: mov rcx, r10
    rcx = v3181;

    // 0x181308e15: shr rcx, 0x3c
    rcx = t37;

    // 0x181308e19: mov r11, r10
    r11 = v3181;

    // 0x181308e1c: shr r11, 0x20
    r11 = t38;

    // 0x181308e20: shr r11, cl
    r11 = t39;

    // 0x181308e23: xor r11, r10
    r11 = t40;

    // 0x181308e26: imul r11, r9
    r11 = t41;

    // 0x181308e2a: xor r11, rdx
    r11 = t42;

    // 0x181308e3d: setne r9b
    r9 = t43;

    // 0x181308e4d: sete cl
    rcx = t44;

    // 0x181308e50: and ecx, ebx
    rcx = t45;

    // 0x181308e52: imul rdi, rcx
    rdi = t46;

    // 0x181308e56: mov rbx, rcx
    rbx = v3263;

    // 0x181308e8f: mov r9, rcx
    r9 = v3327;

    // 0x181308e92: sub r9, rdi
    r9 = t47;

    // 0x181308e95: lea r10, [rdi + r15]
    r10 = t48;

    // 0x181308e99: imul r9, r13
    r9 = v3337;

    // 0x181308e9d: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x181308ea8: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x181308eb1: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x181308eba: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181308ec6: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x181308ed2: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x181308ee1: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x181308ef0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x181308ef8: mov r14, qword ptr [r12 + 0xc8]
    r14 = v2051;

    // 0x181308f07: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x181308f16: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x181308f25: mov r14, qword ptr [r12 + 0x178]
    r14 = v2057;

    // 0x181308f34: mov r14, qword ptr [r12 + 0x198]
    r14 = v2729;

    // 0x181308f43: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2742;

    // 0x181308f70: add r9, r8
    r9 = t49;

    // 0x181308f7d: add r8, r9
    r8 = t50;

    // 0x181308f80: imul r8, rbx
    r8 = t51;

    // 0x181308f84: mov r12, rbx
    r12 = v3274;

    // 0x181308f8b: sub rcx, r8
    rcx = t52;

    // 0x181308f8e: imul rcx, r13
    rcx = v3588;

    // 0x181308f92: lea r9, [r8 + r15]
    r9 = t53;

    // 0x181308f96: add r9, rcx
    r9 = t54;

    // 0x181308faa: mov r10, rsi
    r10 = v2859;

    // 0x181308fcf: sub rdi, r8
    rdi = t55;

    // 0x181308fd2: sub rdi, rcx
    rdi = t56;

    // 0x181308fdf: xor rax, rsi
    rax = t57;

    // 0x181308fe2: imul rax, rsi
    rax = t58;

    // 0x181308fe6: mov rcx, rax
    rcx = v3714;

    // 0x181308fe9: shr rcx, 0x3c
    rcx = t59;

    // 0x181308fed: mov r8, rax
    r8 = v3714;

    // 0x181308ff0: shr r8, 0x20
    r8 = t60;

    // 0x181308ff4: shr r8, cl
    r8 = t61;

    // 0x181309001: add r10, rdi
    r10 = t62;

    // 0x181309004: xor r8, rax
    r8 = t63;

    // 0x181309007: imul r8, rsi
    r8 = t64;

    // 0x18130900b: xor r8, rdx
    r8 = t65;

    // 0x18130900e: mov rbx, r8
    rbx = v3764;

    // 0x181309022: mov rsi, r14
    rsi = v3542;

    // 0x181309025: xor rsi, rdx
    rsi = v3784;

    // 0x18130902c: mov rcx, rsi
    rcx = v3795;

    // 0x181309033: mov rax, rsi
    rax = v3795;

    // 0x181309047: mov r8, r14
    r8 = v3542;

    // 0x18130904a: xor r8, rdi
    r8 = v3824;

    // 0x181309051: mov rcx, r8
    rcx = v3835;

    // 0x181309058: mov r9, r8
    r9 = v3835;

    // 0x18130908a: mov rsi, r14
    rsi = v3542;

    // 0x18130908d: xor rsi, rdx
    rsi = v3902;

    // 0x181309094: mov rcx, rsi
    rcx = v3913;

    // 0x18130909b: mov r8, rsi
    r8 = v3913;

    // 0x1813090bc: imul r10, r11
    r10 = v3745;

    // 0x1813090ca: add rdx, rbx
    rdx = t66;

    // 0x1813090cd: imul rdx, r12
    rdx = t67;

    // 0x1813090eb: mov r8, r14
    r8 = v3542;

    // 0x1813090f5: xor r8, rdi
    r8 = v4014;

    // 0x1813090fc: mov rcx, r8
    rcx = v4036;

    // 0x181309103: mov r9, r8
    r9 = v4036;

    // 0x181309135: mov r9, rcx
    r9 = v4107;

    // 0x181309146: mov rdi, r14
    rdi = v3542;

    // 0x181309149: xor rdi, rsi
    rdi = v4127;

    // 0x181309150: mov rcx, rdi
    rcx = v4138;

    // 0x181309157: mov r8, rdi
    r8 = v4138;

    // 0x181309172: mov rax, r8
    rax = v4178;

    // 0x181309175: sub rax, rdx
    rax = t68;

    // 0x181309182: add rsi, rax
    rsi = t69;

    // 0x181309189: add rsi, rdx
    rsi = v3983;

    // 0x181309196: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3509;

    // 0x18130919a: mov rdi, rbx
    rdi = v4230;

    // 0x1813091a4: mov rcx, rdi
    rcx = v4241;

    // 0x1813091ab: mov rdx, rdi
    rdx = v4241;

    // 0x1813091bf: mov r9, rbx
    r9 = v4230;

    // 0x1813091c2: mov r14, rbx
    r14 = v4230;

    // 0x1813091cc: mov rcx, r9
    rcx = v4283;

    // 0x1813091d3: mov rbx, r9
    rbx = v4283;

    // 0x181309205: mov r8, r14
    r8 = v4274;

    // 0x18130920f: mov rcx, r8
    rcx = v4361;

    // 0x181309216: mov r9, r8
    r9 = v4361;

    // 0x181309237: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2859;

    // 0x18130924c: mov r12, r9
    r12 = v4437;

    // 0x18130924f: sub r12, rsi
    r12 = t70;

    // 0x181309252: imul r12, rdi
    r12 = v4441;

    // 0x181309266: mov rbx, r14
    rbx = v4274;

    // 0x181309269: mov r15, r14
    r15 = v4274;

    // 0x181309273: mov rcx, rbx
    rcx = v4475;

    // 0x18130927a: mov r14, rbx
    r14 = v4475;

    // 0x18130929e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3602;

    // 0x1813092b3: mov rbx, rcx
    rbx = v4549;

    // 0x1813092c4: mov rdi, r15
    rdi = v4466;

    // 0x1813092ce: mov rcx, rdi
    rcx = v4580;

    // 0x1813092d5: mov r10, rdi
    r10 = v4580;

    // 0x1813092f0: mov rax, r10
    rax = v4620;

    // 0x1813092f3: sub rax, rsi
    rax = t71;

    // 0x1813092f6: sub rax, r12
    rax = t72;

    // 0x181309303: add r8, rax
    r8 = t73;

    // 0x18130931d: lea rax, [r12 + r8]
    rax = v4449;

    // 0x181309328: add rax, rsi
    rax = t74;

    // 0x18130932b: sub r9, rax
    r9 = t75;

    // 0x18130932e: imul r9, rcx
    r9 = v4720;

    // 0x181309332: add rax, r9
    rax = t76;

    // 0x18130933f: sub rdi, rax
    rdi = t77;

    // 0x18130934c: mov rbx, r11
    rbx = v4541;

    // 0x18130934f: xor rbx, r10
    rbx = v4750;

    // 0x181309356: mov rcx, rbx
    rcx = v4761;

    // 0x18130935d: mov rax, rbx
    rax = v4761;

    // 0x181309374: mov r13, r11
    r13 = v4541;

    // 0x181309377: xor r13, r14
    r13 = v4797;

    // 0x18130937e: mov rcx, r13
    rcx = v4808;

    // 0x181309385: mov rbx, r13
    rbx = v4808;

    // 0x1813093a7: mov r14, r11
    r14 = v4541;

    // 0x1813093aa: xor r14, r10
    r14 = v4859;

    // 0x1813093b1: mov rcx, r14
    rcx = v4870;

    // 0x1813093b8: mov r13, r14
    r13 = v4870;

    // 0x1813093f0: mov r13, qword ptr [rbp - 0x10]
    r13 = v2859;

    // 0x1813093f7: mov r14, qword ptr [rbp - 0x20]
    r14 = v3651;

    // 0x181309405: imul rdi, rbx
    rdi = v4742;

    // 0x181309423: mov r14, r11
    r14 = v4541;

    // 0x181309426: xor r14, r10
    r14 = v5001;

    // 0x18130942d: mov rcx, r14
    rcx = v5023;

    // 0x181309434: mov r15, r14
    r15 = v5023;

    // 0x181309464: xor r11, r10
    r11 = v5089;

    // 0x18130946b: mov rcx, r11
    rcx = v5098;

    // 0x181309472: mov r15, r11
    r15 = v5098;

    // 0x18130948b: sub r15, rsi
    r15 = t78;

    // 0x18130948e: sub r15, r12
    r15 = t79;

    // 0x181309491: sub r15, r8
    r15 = v5162;

    // 0x181309494: sub r15, r9
    r15 = t80;

    // 0x181309497: sub r15, rdi
    r15 = t81;

    // 0x1813094a4: add rax, r15
    rax = t82;

    // 0x1813094a7: add rsi, qword ptr [rbp - 0xa0]
    rsi = t83;

    // 0x1813094ae: add rsi, qword ptr [rbp - 0xa8]
    rsi = t84;

    // 0x1813094b5: add rsi, r9
    rsi = t85;

    // 0x1813094b8: add rsi, rdi
    rsi = t86;

    // 0x1813094c5: add rcx, rsi
    rcx = t87;

    // 0x1813094cc: mov rsi, rdx
    rsi = v5129;

    // 0x1813094d3: add rcx, rax
    rcx = v5238;

    // 0x1813094e4: mov rcx, r13
    rcx = v4955;

    // 0x1813094ff: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3293;

    // 0x181309503: or rdx, rcx
    rdx = v5306;

    // 0x181309506: mov rcx, qword ptr [rbp - 8]
    rcx = v4968;

    // 0x18130950a: mov r12, qword ptr [rbp - 0x58]
    r12 = v4686;

    // 0x18130950e: or rcx, r12
    rcx = v5322;

    // 0x181309515: or rdx, rcx
    rdx = v5326;

    // 0x181309518: mov r13, qword ptr [rbp - 0x18]
    r13 = v4549;

    // 0x18130951c: or rdx, r13
    rdx = v5344;

    // 0x18130951f: or rdx, rsi
    rdx = v5353;

    // 0x181309530: imul rcx, rdx
    rcx = v5378;

    // 0x181309541: imul rdx, qword ptr [rbp - 0x30]
    rdx = v3364;

    // 0x181309554: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2833;

    // 0x181309558: mov rsi, rdi
    rsi = v5411;

    // 0x181309580: mov r15, qword ptr [rbp - 0x38]
    r15 = v3377;

    // 0x181309584: lea rdi, [r9 + r15]
    rdi = t88;

    // 0x181309588: mov r11, qword ptr [rbp - 0x28]
    r11 = v3274;

    // 0x18130958c: imul r11, rdi
    r11 = t89;

    // 0x181309590: mov rsi, r14
    rsi = v5431;

    // 0x181309593: sub rsi, r11
    rsi = t90;

    // 0x181309596: add rdx, rsi
    rdx = t91;

    // 0x18130959e: lea r8, [r10 + r11]
    r8 = t92;

    // 0x1813095a2: add r8, rdx
    r8 = v5481;

    // 0x1813095af: sub rsi, r8
    rsi = t93;

    // 0x1813095b2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4419;

    // 0x1813095b6: imul rsi, rbx
    rsi = v5493;

    // 0x1813095bd: sub rax, rdx
    rax = v5507;

    // 0x1813095c0: sub rax, r11
    rax = t94;

    // 0x1813095c3: sub rax, rsi
    rax = t95;

    // 0x1813095d0: add r8, rax
    r8 = t96;

    // 0x1813095d6: imul rcx, r15
    rcx = t97;

    // 0x1813095da: sub rdi, r11
    rdi = t98;

    // 0x1813095dd: sub rdi, rdx
    rdi = v5560;

    // 0x1813095f1: add rcx, r9
    rcx = t99;

    // 0x1813095f4: sub rcx, rdx
    rcx = v5597;

    // 0x1813095f7: sub rcx, r11
    rcx = t100;

    // 0x1813095fa: add r11, rax
    r11 = t101;

    // 0x1813095fd: add r11, rdx
    r11 = v5621;

    // 0x181309600: sub rcx, rsi
    rcx = t102;

    // 0x181309603: sub rdi, rsi
    rdi = t103;

    // 0x181309606: add r11, rsi
    r11 = t104;

    // 0x181309609: mov rax, r13
    rax = v5351;

    // 0x181309610: sub rcx, r8
    rcx = v5637;

    // 0x181309613: sub rdi, r8
    rdi = v5645;

    // 0x181309616: add r11, r8
    r11 = v5653;

    // 0x181309619: imul rcx, r12
    rcx = v5667;

    // 0x18130961d: sub rdi, rcx
    rdi = t105;

    // 0x181309620: add r11, rcx
    r11 = t106;

    // 0x181309623: mov rcx, qword ptr [rbp - 8]
    rcx = v4968;

    // 0x181309627: mov r8, qword ptr [rbp - 0x48]
    r8 = v5129;

    // 0x18130962b: or rcx, r8
    rcx = v5711;

    // 0x181309632: imul rdi, rcx
    rdi = v5695;

    // 0x181309636: add r11, rdi
    r11 = t107;

    // 0x181309639: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3429;

    // 0x181309640: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3403;

    // 0x181309647: sub rdx, rcx
    rdx = t108;

    // 0x18130964a: mov r13, qword ptr [rbp - 0x10]
    r13 = v5326;

    // 0x181309654: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4085;

    // 0x181309662: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5263;

    // 0x181309666: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x18130966d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5394;

    // 0x18130967d: and r12d, dword ptr [rbp - 0x28]
    r12 = t109;

    // 0x181309681: or r13, rax
    r13 = v5759;

    // 0x181309684: or r13, r8
    r13 = v5831;

    // 0x181309687: or r12, r13
    r12 = t110;

    // 0x18130968a: mov rax, rdx
    rax = v5749;

    // 0x18130968d: imul rax, r12
    rax = t111;

    // 0x181309691: add rax, rcx
    rax = t112;

    // 0x1813096a2: imul rdx, qword ptr [rbp - 0x40]
    rdx = v5877;

    // 0x1813096b4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3457;

    // 0x1813096bb: imul r10, rdx
    r10 = v5893;

    // 0x1813096bf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3416;

    // 0x1813096c6: sub rdx, rcx
    rdx = t113;

    // 0x1813096c9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3141;

    // 0x1813096d0: or rsi, qword ptr [rbp - 0x88]
    rsi = t114;

    // 0x1813096d7: or rsi, qword ptr [rbp - 0x98]
    rsi = t115;

    // 0x1813096de: mov r15, qword ptr [rbp - 0x78]
    r15 = v4107;

    // 0x1813096e2: or rsi, r15
    rsi = v5918;

    // 0x1813096e5: imul rsi, rdx
    rsi = t116;

    // 0x1813096e9: mov rdx, rcx
    rdx = v5899;

    // 0x1813096ec: mov rax, qword ptr [rbp - 0x70]
    rax = v3509;

    // 0x1813096f0: sub rdx, rax
    rdx = t117;

    // 0x1813096f3: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5942;

    // 0x1813096f8: lea r8, [rdx + rax]
    r8 = t118;

    // 0x181309706: imul r11, r8
    r11 = t119;

    // 0x18130970a: add rcx, rsi
    rcx = t120;

    // 0x18130970d: sub rax, rcx
    rax = t121;

    // 0x181309710: add rax, rdx
    rax = t122;

    // 0x181309713: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5326;

    // 0x181309717: or rdx, qword ptr [rbp - 0x48]
    rdx = v5986;

    // 0x18130971b: sub r11, rcx
    r11 = t123;

    // 0x18130971e: imul r11, rbx
    r11 = v5995;

    // 0x181309722: sub rax, r11
    rax = t124;

    // 0x181309725: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4549;

    // 0x18130972d: add rsi, r11
    rsi = t125;

    // 0x181309730: add rsi, rax
    rsi = v6021;

    // 0x181309733: neg rsi
    rsi = t126;

    // 0x181309736: imul rsi, rdx
    rsi = v6037;

    // 0x18130973a: add r11, rcx
    r11 = t127;

    // 0x18130973d: add r11, rax
    r11 = v6049;

    // 0x181309740: add r11, rsi
    r11 = t128;

    // 0x181309743: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x18130974e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3444;

    // 0x181309755: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3483;

    // 0x18130975c: sub rdx, rsi
    rdx = t129;

    // 0x18130975f: imul rdx, r12
    rdx = t130;

    // 0x181309763: add rdx, rsi
    rdx = t131;

    // 0x18130976d: mov r12, rax
    r12 = v6073;

    // 0x181309770: add r9, qword ptr [rbp - 0xc8]
    r9 = v5441;

    // 0x181309786: imul r9, qword ptr [rbp - 0x28]
    r9 = t132;

    // 0x18130978b: sub r14, r9
    r14 = t133;

    // 0x18130978e: add rcx, r14
    rcx = t134;

    // 0x18130979b: add rdx, rcx
    rdx = t135;

    // 0x18130979e: mov r8, r15
    r8 = v5925;

    // 0x1813097a5: mov r11, rbx
    r11 = v5501;

    // 0x1813097a8: or rdi, rbx
    rdi = v5501;

    // 0x1813097ab: sub r14, rdx
    r14 = v6141;

    // 0x1813097b8: add r14, rax
    r14 = t136;

    // 0x1813097bb: imul rdi, r14
    rdi = v6192;

    // 0x1813097bf: sub rcx, rdi
    rcx = t137;

    // 0x1813097c2: sub rcx, rdx
    rcx = v6204;

    // 0x1813097c5: add rcx, rax
    rcx = t138;

    // 0x1813097c8: add r9, qword ptr [rbp - 0x38]
    r9 = t139;

    // 0x1813097cc: add r9, rdx
    r9 = v6228;

    // 0x1813097cf: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4686;

    // 0x1813097d3: imul rcx, rbx
    rcx = v6220;

    // 0x1813097d7: sub r14, rcx
    r14 = t140;

    // 0x1813097da: sub r14, rdi
    r14 = t141;

    // 0x1813097dd: add r9, rdi
    r9 = t142;

    // 0x1813097e0: add r9, rcx
    r9 = t143;

    // 0x1813097e3: imul r14, qword ptr [rbp - 8]
    r14 = v6258;

    // 0x1813097e8: add r9, r14
    r9 = t144;

    // 0x1813097fb: mov r15, r12
    r15 = v6121;

    // 0x1813097fe: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3141;

    // 0x181309805: or rcx, r8
    rcx = v6318;

    // 0x181309808: mov r14, r8
    r14 = v6167;

    // 0x18130980b: or rcx, qword ptr [rbp - 0x88]
    rcx = t145;

    // 0x181309812: or rcx, qword ptr [rbp - 0x98]
    rcx = t146;

    // 0x181309819: or rcx, r13
    rcx = t147;

    // 0x18130981c: mov rax, qword ptr [rbp - 0x128]
    rax = v2846;

    // 0x181309823: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4541;

    // 0x18130982a: sub rax, r9
    rax = v6350;

    // 0x18130982d: imul rcx, rax
    rcx = t148;

    // 0x181309831: add rcx, r9
    rcx = v6362;

    // 0x18130983c: mov r13, qword ptr [rbp - 0x120]
    r13 = v3470;

    // 0x181309843: mov rdi, r13
    rdi = v6385;

    // 0x181309846: mov rax, qword ptr [rbp - 0x118]
    rax = v3496;

    // 0x181309850: imul rdi, qword ptr [rbp - 0x68]
    rdi = v6391;

    // 0x181309858: mov rax, r8
    rax = v6167;

    // 0x181309889: sub rsi, r13
    rsi = v6419;

    // 0x18130988c: add rdx, rsi
    rdx = v6435;

    // 0x18130989a: add rdi, rsi
    rdi = v6435;

    // 0x18130989d: sub rdi, rdx
    rdi = v6466;

    // 0x1813098a0: mov r12, qword ptr [rbp - 0x18]
    r12 = v4549;

    // 0x1813098a8: add rcx, rsi
    rcx = v6435;

    // 0x1813098ab: sub rcx, rdx
    rcx = v6488;

    // 0x1813098ae: sub rcx, rdi
    rcx = v6496;

    // 0x1813098be: mov r10, r8
    r10 = v6516;

    // 0x1813098c1: or r10, r9
    r10 = v6518;

    // 0x1813098c4: add r9, r8
    r9 = v6518;

    // 0x1813098ca: add r10, r8
    r10 = v6537;

    // 0x1813098f2: add r8, rsi
    r8 = v6435;

    // 0x1813098f9: sub r8, rdx
    r8 = v6603;

    // 0x1813098fc: add r8, r11
    r8 = v6611;

    // 0x1813098ff: add rax, r13
    rax = v6385;

    // 0x181309902: add rax, rdx
    rax = v6451;

    // 0x181309905: sub r8, rdi
    r8 = v6626;

    // 0x181309908: add rax, rdi
    rax = v6484;

    // 0x18130990b: sub r8, rcx
    r8 = v6650;

    // 0x18130990e: add rax, rcx
    rax = v6512;

    // 0x181309911: mov r9, qword ptr [rbp - 8]
    r9 = v5715;

    // 0x181309919: add rax, r8
    rax = v6684;

    // 0x181309923: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3764;

    // 0x18130992a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4178;

    // 0x181309931: sub rdx, rcx
    rdx = t149;

    // 0x18130993e: add rax, rdx
    rax = t150;

    // 0x181309945: add rax, rcx
    rax = v6707;

    // 0x181309952: sub rcx, rax
    rcx = t151;

    // 0x181309955: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4419;

    // 0x181309959: imul rcx, rsi
    rcx = v6743;

    // 0x18130995d: add rcx, rax
    rcx = t152;

    // 0x181309960: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4620;

    // 0x181309967: sub rdx, rcx
    rdx = t153;

    // 0x181309974: add rax, rdx
    rax = t154;

    // 0x18130997b: add rax, rcx
    rax = v6757;

    // 0x181309988: sub rcx, rax
    rcx = t155;

    // 0x18130998b: add rax, qword ptr [rbp - 0xa0]
    rax = t156;

    // 0x18130999c: add rdx, rax
    rdx = t157;

    // 0x18130999f: imul rcx, rbx
    rcx = v6799;

    // 0x1813099a3: add rdx, rcx
    rdx = t158;

    // 0x1813099b7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3274;

    // 0x1813099bb: imul rax, rcx
    rax = t159;

    // 0x1813099bf: add rax, qword ptr [rbp - 0x130]
    rax = t160;

    // 0x1813099c6: or r14, rsi
    r14 = v6751;

    // 0x1813099d3: imul rsi, rcx
    rsi = t161;

    // 0x1813099e1: lea rcx, [rsi + rdx]
    rcx = t162;

    // 0x1813099e5: imul rcx, r14
    rcx = v6879;

    // 0x1813099e9: sub rsi, rcx
    rsi = t163;

    // 0x1813099f6: add rdi, rsi
    rdi = t164;

    // 0x1813099fd: sub rsi, rdi
    rsi = v6885;

    // 0x181309a00: add rdx, rsi
    rdx = t165;

    // 0x181309a03: imul rdx, rbx
    rdx = v6915;

    // 0x181309a07: sub rsi, rdx
    rsi = t166;

    // 0x181309a14: add r8, rsi
    r8 = t167;

    // 0x181309a17: imul r8, r9
    r8 = v6937;

    // 0x181309a1b: add rcx, rax
    rcx = t168;

    // 0x181309a1e: add rcx, rdi
    rcx = v6949;

    // 0x181309a21: add rcx, rdx
    rcx = t169;

    // 0x181309a24: add rcx, r8
    rcx = t170;

    // 0x181309a31: add rax, rcx
    rax = t171;

    // 0x181309a34: add rax, qword ptr [rbp - 0x20]
    rax = t172;

    // 0x181309a38: mov r12, r15
    r12 = v6316;

    // 0x181309a42: pop rbp
    rbp = v2057;

    // 0x1803c015e: mov rsp, r12
    rsp = v6999;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5797;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5737;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5858;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6065;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6102;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6286;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5895;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6366;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6688;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c016e: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee7f = t180;
    *(uint8_t*)0x7fff001fee7e = t181;
    *(uint8_t*)0x7fff001fee7d = t182;
    *(uint8_t*)0x7fff001fee7c = t183;
    *(uint8_t*)0x7fff001fee7b = t184;
    *(uint8_t*)0x7fff001fee7a = t185;
    *(uint8_t*)0x7fff001fee79 = t186;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001feebf = t194;
    *(uint8_t*)0x7fff001feebe = t195;
    *(uint8_t*)0x7fff001feebd = t196;
    *(uint8_t*)0x7fff001feebc = t197;
    *(uint8_t*)0x7fff001feebb = t198;
    *(uint8_t*)0x7fff001feeba = t199;
    *(uint8_t*)0x7fff001feeb9 = t200;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t201;
    *(uint8_t*)0x7fff001feec6 = t202;
    *(uint8_t*)0x7fff001feec5 = t203;
    *(uint8_t*)0x7fff001feec4 = t204;
    *(uint8_t*)0x7fff001feec3 = t205;
    *(uint8_t*)0x7fff001feec2 = t206;
    *(uint8_t*)0x7fff001feec1 = t207;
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
    *(uint8_t*)0x7fff001feee7 = t208;
    *(uint8_t*)0x7fff001feee6 = t209;
    *(uint8_t*)0x7fff001feee5 = t210;
    *(uint8_t*)0x7fff001feee4 = t211;
    *(uint8_t*)0x7fff001feee3 = t212;
    *(uint8_t*)0x7fff001feee2 = t213;
    *(uint8_t*)0x7fff001feee1 = t214;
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
    *(uint8_t*)0x7fff001feeff = t215;
    *(uint8_t*)0x7fff001feefe = t216;
    *(uint8_t*)0x7fff001feefd = t217;
    *(uint8_t*)0x7fff001feefc = t218;
    *(uint8_t*)0x7fff001feefb = t219;
    *(uint8_t*)0x7fff001feefa = t220;
    *(uint8_t*)0x7fff001feef9 = t221;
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
    *(uint8_t*)0x7fff001fef0f = t222;
    *(uint8_t*)0x7fff001fef0e = t223;
    *(uint8_t*)0x7fff001fef0d = t224;
    *(uint8_t*)0x7fff001fef0c = t225;
    *(uint8_t*)0x7fff001fef0b = t226;
    *(uint8_t*)0x7fff001fef0a = t227;
    *(uint8_t*)0x7fff001fef09 = t228;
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
    *(uint8_t*)0x7fff001fef37 = t229;
    *(uint8_t*)0x7fff001fef36 = t230;
    *(uint8_t*)0x7fff001fef35 = t231;
    *(uint8_t*)0x7fff001fef34 = t232;
    *(uint8_t*)0x7fff001fef33 = t233;
    *(uint8_t*)0x7fff001fef32 = t234;
    *(uint8_t*)0x7fff001fef31 = t235;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef7f = t243;
    *(uint8_t*)0x7fff001fef7e = t244;
    *(uint8_t*)0x7fff001fef7d = t245;
    *(uint8_t*)0x7fff001fef7c = t246;
    *(uint8_t*)0x7fff001fef7b = t247;
    *(uint8_t*)0x7fff001fef7a = t248;
    *(uint8_t*)0x7fff001fef79 = t249;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t250;
    *(uint8_t*)0x7fff001fefbe = t251;
    *(uint8_t*)0x7fff001fefbd = t252;
    *(uint8_t*)0x7fff001fefbc = t253;
    *(uint8_t*)0x7fff001fefbb = t254;
    *(uint8_t*)0x7fff001fefba = t255;
    *(uint8_t*)0x7fff001fefb9 = t256;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180398287: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a3e40f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a3e41d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180a3e42f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9e;
    *(uint8_t*)0x7fff001fefe6 = 0xde;
    *(uint8_t*)0x7fff001fefe5 = 0xf3;
    *(uint8_t*)0x7fff001fefe4 = 0xbc;
    *(uint8_t*)0x7fff001fefe3 = 0xa7;
    *(uint8_t*)0x7fff001fefe2 = 0x5c;
    *(uint8_t*)0x7fff001fefe1 = 0x56;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180a3e441: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xa7;
    *(uint8_t*)0x7fff001fefee = 0xbb;
    *(uint8_t*)0x7fff001fefed = 0x77;
    *(uint8_t*)0x7fff001fefec = 0x3;
    *(uint8_t*)0x7fff001fefeb = 0x78;
    *(uint8_t*)0x7fff001fefea = 0x49;
    *(uint8_t*)0x7fff001fefe9 = 0x6a;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180a3e456: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xe4;
    *(uint8_t*)0x7fff001feff6 = 0x5f;
    *(uint8_t*)0x7fff001feff5 = 0xb0;
    *(uint8_t*)0x7fff001feff4 = 0x2e;
    *(uint8_t*)0x7fff001feff3 = 0xa1;
    *(uint8_t*)0x7fff001feff2 = 0xc3;
    *(uint8_t*)0x7fff001feff1 = 0x7a;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x181308cba: push rbp
    *(uint8_t*)0x7fff001fee37 = t250;
    *(uint8_t*)0x7fff001fee36 = t251;
    *(uint8_t*)0x7fff001fee35 = t252;
    *(uint8_t*)0x7fff001fee34 = t253;
    *(uint8_t*)0x7fff001fee33 = t254;
    *(uint8_t*)0x7fff001fee32 = t255;
    *(uint8_t*)0x7fff001fee31 = t256;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181308cd5: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v2833;

    // 0x181308ce1: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t257;
    *(uint8_t*)0x7fff001fed0e = t258;
    *(uint8_t*)0x7fff001fed0d = t259;
    *(uint8_t*)0x7fff001fed0c = t260;
    *(uint8_t*)0x7fff001fed0b = t261;
    *(uint8_t*)0x7fff001fed0a = t262;
    *(uint8_t*)0x7fff001fed09 = t263;
    *(uint64_t*)0x7fff001fed08 = v2846;

    // 0x181308da5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3054;

    // 0x181308def: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3141;

    // 0x181308e3a: cmp r11, rcx
    *(bytes<0>*)<sym> = t264;

    // 0x181308e41: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3245;

    // 0x181308e50: and ecx, ebx
    *(bytes<0>*)<sym> = t265;

    // 0x181308e66: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x84474e84beea4b39;

    // 0x181308e6d: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3293;

    // 0x181308e7e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x84474e84beea4b3a;

    // 0x181308ea1: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x59;
    *(uint8_t*)0x7fff001fed96 = 0x96;
    *(uint8_t*)0x7fff001fed95 = 0x43;
    *(uint8_t*)0x7fff001fed94 = 0x35;
    *(uint8_t*)0x7fff001fed93 = 0xea;
    *(uint8_t*)0x7fff001fed92 = 0x10;
    *(uint8_t*)0x7fff001fed91 = 0xe3;
    *(uint64_t*)0x7fff001fed90 = v3351;

    // 0x181308ead: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t266;
    *(uint8_t*)0x7fff001fee06 = t267;
    *(uint8_t*)0x7fff001fee05 = t268;
    *(uint8_t*)0x7fff001fee04 = t269;
    *(uint8_t*)0x7fff001fee03 = t270;
    *(uint8_t*)0x7fff001fee02 = t271;
    *(uint8_t*)0x7fff001fee01 = t272;
    *(uint64_t*)0x7fff001fee00 = v3364;

    // 0x181308eb6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t273;
    *(uint8_t*)0x7fff001fedfe = t274;
    *(uint8_t*)0x7fff001fedfd = t275;
    *(uint8_t*)0x7fff001fedfc = t276;
    *(uint8_t*)0x7fff001fedfb = t277;
    *(uint8_t*)0x7fff001fedfa = t278;
    *(uint8_t*)0x7fff001fedf9 = t279;
    *(uint64_t*)0x7fff001fedf8 = v3377;

    // 0x181308ebf: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3390;

    // 0x181308ecb: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t280;
    *(uint8_t*)0x7fff001fed56 = t281;
    *(uint8_t*)0x7fff001fed55 = t282;
    *(uint8_t*)0x7fff001fed54 = t283;
    *(uint8_t*)0x7fff001fed53 = t284;
    *(uint8_t*)0x7fff001fed52 = t285;
    *(uint8_t*)0x7fff001fed51 = t286;
    *(uint64_t*)0x7fff001fed50 = v3403;

    // 0x181308eda: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t287;
    *(uint8_t*)0x7fff001fed3e = t288;
    *(uint8_t*)0x7fff001fed3d = t289;
    *(uint8_t*)0x7fff001fed3c = t290;
    *(uint8_t*)0x7fff001fed3b = t291;
    *(uint8_t*)0x7fff001fed3a = t292;
    *(uint8_t*)0x7fff001fed39 = t293;
    *(uint64_t*)0x7fff001fed38 = v3416;

    // 0x181308ee9: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t294;
    *(uint8_t*)0x7fff001fed5e = t295;
    *(uint8_t*)0x7fff001fed5d = t296;
    *(uint8_t*)0x7fff001fed5c = t297;
    *(uint8_t*)0x7fff001fed5b = t298;
    *(uint8_t*)0x7fff001fed5a = t299;
    *(uint8_t*)0x7fff001fed59 = t300;
    *(uint64_t*)0x7fff001fed58 = v3429;

    // 0x181308f00: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t301;
    *(uint8_t*)0x7fff001fed2e = t302;
    *(uint8_t*)0x7fff001fed2d = t303;
    *(uint8_t*)0x7fff001fed2c = t304;
    *(uint8_t*)0x7fff001fed2b = t305;
    *(uint8_t*)0x7fff001fed2a = t306;
    *(uint8_t*)0x7fff001fed29 = t307;
    *(uint64_t*)0x7fff001fed28 = v3444;

    // 0x181308f0f: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t308;
    *(uint8_t*)0x7fff001fed46 = t309;
    *(uint8_t*)0x7fff001fed45 = t310;
    *(uint8_t*)0x7fff001fed44 = t311;
    *(uint8_t*)0x7fff001fed43 = t312;
    *(uint8_t*)0x7fff001fed42 = t313;
    *(uint8_t*)0x7fff001fed41 = t314;
    *(uint64_t*)0x7fff001fed40 = v3457;

    // 0x181308f1e: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3470;

    // 0x181308f2d: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t315;
    *(uint8_t*)0x7fff001fed36 = t316;
    *(uint8_t*)0x7fff001fed35 = t317;
    *(uint8_t*)0x7fff001fed34 = t318;
    *(uint8_t*)0x7fff001fed33 = t319;
    *(uint8_t*)0x7fff001fed32 = t320;
    *(uint8_t*)0x7fff001fed31 = t321;
    *(uint64_t*)0x7fff001fed30 = v3483;

    // 0x181308f3c: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x12;
    *(uint8_t*)0x7fff001fed1e = 0xce;
    *(uint8_t*)0x7fff001fed1d = 0x5c;
    *(uint8_t*)0x7fff001fed1c = 0xd4;
    *(uint8_t*)0x7fff001fed1b = 0x5c;
    *(uint8_t*)0x7fff001fed1a = 0x8;
    *(uint8_t*)0x7fff001fed19 = 0xac;
    *(uint64_t*)0x7fff001fed18 = v3496;

    // 0x181308f4b: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x9e;
    *(uint8_t*)0x7fff001fedc6 = 0xde;
    *(uint8_t*)0x7fff001fedc5 = 0xf3;
    *(uint8_t*)0x7fff001fedc4 = 0xbc;
    *(uint8_t*)0x7fff001fedc3 = 0xa7;
    *(uint8_t*)0x7fff001fedc2 = 0x5c;
    *(uint8_t*)0x7fff001fedc1 = 0x56;
    *(uint64_t*)0x7fff001fedc0 = v3509;

    // 0x181308f4f: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x181308f5b: mov dword ptr [rbp - 8], r11d
    *(uint32_t*)0x7fff001fee28 = 0x78496a5a;

    // 0x181308f87: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t322;
    *(uint8_t*)0x7fff001fee0e = t323;
    *(uint8_t*)0x7fff001fee0d = t324;
    *(uint8_t*)0x7fff001fee0c = t325;
    *(uint8_t*)0x7fff001fee0b = t326;
    *(uint8_t*)0x7fff001fee0a = t327;
    *(uint8_t*)0x7fff001fee09 = t328;
    *(uint64_t*)0x7fff001fee08 = v3274;

    // 0x181308f99: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t329;
    *(uint8_t*)0x7fff001fee1e = t330;
    *(uint8_t*)0x7fff001fee1d = t331;
    *(uint8_t*)0x7fff001fee1c = t332;
    *(uint8_t*)0x7fff001fee1b = t333;
    *(uint8_t*)0x7fff001fee1a = t334;
    *(uint8_t*)0x7fff001fee19 = t335;
    *(uint64_t*)0x7fff001fee18 = v3602;

    // 0x181308fad: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2859;

    // 0x181308fb1: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x3714ee98e1080c56;

    // 0x181308fb8: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3651;

    // 0x181309011: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t336;
    *(uint8_t*)0x7fff001fed26 = t337;
    *(uint8_t*)0x7fff001fed25 = t338;
    *(uint8_t*)0x7fff001fed24 = t339;
    *(uint8_t*)0x7fff001fed23 = t340;
    *(uint8_t*)0x7fff001fed22 = t341;
    *(uint8_t*)0x7fff001fed21 = t342;
    *(uint64_t*)0x7fff001fed20 = v3764;

    // 0x1813090d6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xdf;
    *(uint8_t*)0x7fff001fed76 = 0x31;
    *(uint8_t*)0x7fff001fed75 = 0xf0;
    *(uint8_t*)0x7fff001fed74 = 0xbb;
    *(uint8_t*)0x7fff001fed73 = 0x32;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0x9b;
    *(uint64_t*)0x7fff001fed70 = v3994;

    // 0x1813090ee: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3542;

    // 0x181309124: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xc0;
    *(uint8_t*)0x7fff001fed7e = 0x83;
    *(uint8_t*)0x7fff001fed7d = 0xf8;
    *(uint8_t*)0x7fff001fed7c = 0xe3;
    *(uint8_t*)0x7fff001fed7b = 0xa7;
    *(uint8_t*)0x7fff001fed7a = 0x71;
    *(uint8_t*)0x7fff001fed79 = 0x6a;
    *(uint64_t*)0x7fff001fed78 = v4085;

    // 0x181309138: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4107;

    // 0x18130916b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xa0;
    *(uint8_t*)0x7fff001fed4e = 0xf8;
    *(uint8_t*)0x7fff001fed4d = 0x7d;
    *(uint8_t*)0x7fff001fed4c = 0x2f;
    *(uint8_t*)0x7fff001fed4b = 0x69;
    *(uint8_t*)0x7fff001fed4a = 0xdc;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v4178;

    // 0x18130923e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4419;

    // 0x18130929b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x49c4320d821cce71;

    // 0x1813092b6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4549;

    // 0x1813092e9: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x8d;
    *(uint8_t*)0x7fff001fed66 = 0xa7;
    *(uint8_t*)0x7fff001fed65 = 0xb9;
    *(uint8_t*)0x7fff001fed64 = 0x47;
    *(uint8_t*)0x7fff001fed63 = 0x57;
    *(uint8_t*)0x7fff001fed62 = 0xaf;
    *(uint8_t*)0x7fff001fed61 = 0x98;
    *(uint64_t*)0x7fff001fed60 = v4620;

    // 0x181309319: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4686;

    // 0x181309321: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t343;
    *(uint8_t*)0x7fff001fed8e = t344;
    *(uint8_t*)0x7fff001fed8d = t345;
    *(uint8_t*)0x7fff001fed8c = t346;
    *(uint8_t*)0x7fff001fed8b = t347;
    *(uint8_t*)0x7fff001fed8a = t348;
    *(uint8_t*)0x7fff001fed89 = t349;
    *(uint64_t*)0x7fff001fed88 = v4699;

    // 0x1813093ec: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4937;

    // 0x181309401: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v4968;

    // 0x18130941c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4541;

    // 0x181309454: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8e0a5ff5d72dc317;

    // 0x1813094cf: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5129;

    // 0x1813094d6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t350;
    *(uint8_t*)0x7fff001fee16 = t351;
    *(uint8_t*)0x7fff001fee15 = t352;
    *(uint8_t*)0x7fff001fee14 = t353;
    *(uint8_t*)0x7fff001fee13 = t354;
    *(uint8_t*)0x7fff001fee12 = t355;
    *(uint8_t*)0x7fff001fee11 = t356;
    *(uint64_t*)0x7fff001fee10 = v5263;

    // 0x181309511: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5326;

    // 0x181309522: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5360;

    // 0x181309546: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t357;
    *(uint8_t*)0x7fff001fee06 = t358;
    *(uint8_t*)0x7fff001fee05 = t359;
    *(uint8_t*)0x7fff001fee04 = t360;
    *(uint8_t*)0x7fff001fee03 = t361;
    *(uint8_t*)0x7fff001fee02 = t362;
    *(uint8_t*)0x7fff001fee01 = t363;
    *(uint64_t*)0x7fff001fee00 = v5394;

    // 0x1813095ed: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xa3;
    *(uint8_t*)0x7fff001fedfe = 0xbd;
    *(uint8_t*)0x7fff001fedfd = 0x4;
    *(uint8_t*)0x7fff001fedfc = 0xe9;
    *(uint8_t*)0x7fff001fedfb = 0x49;
    *(uint8_t*)0x7fff001fedfa = 0x1c;
    *(uint8_t*)0x7fff001fedf9 = 0xf1;
    *(uint64_t*)0x7fff001fedf8 = v5578;

    // 0x18130962e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5715;

    // 0x18130966a: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t364;
    *(uint8_t*)0x7fff001fee46 = t365;
    *(uint8_t*)0x7fff001fee45 = t366;
    *(uint8_t*)0x7fff001fee44 = t367;
    *(uint8_t*)0x7fff001fee43 = t368;
    *(uint8_t*)0x7fff001fee42 = t369;
    *(uint8_t*)0x7fff001fee41 = t370;
    *(uint64_t*)0x7fff001fee40 = v5782;

    // 0x181309671: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
    *(uint64_t*)0x7fff001fee48 = v5797;

    // 0x181309675: mov qword ptr [rdi + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t378;
    *(uint8_t*)0x7fff001fee7e = t379;
    *(uint8_t*)0x7fff001fee7d = t380;
    *(uint8_t*)0x7fff001fee7c = t381;
    *(uint8_t*)0x7fff001fee7b = t382;
    *(uint8_t*)0x7fff001fee7a = t383;
    *(uint8_t*)0x7fff001fee79 = t384;
    *(uint64_t*)0x7fff001fee78 = v5737;

    // 0x18130967d: and r12d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t385;

    // 0x181309694: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t386;
    *(uint8_t*)0x7fff001feebe = t387;
    *(uint8_t*)0x7fff001feebd = t388;
    *(uint8_t*)0x7fff001feebc = t389;
    *(uint8_t*)0x7fff001feebb = t390;
    *(uint8_t*)0x7fff001feeba = t391;
    *(uint8_t*)0x7fff001feeb9 = t392;
    *(uint64_t*)0x7fff001feeb8 = v5858;

    // 0x181309747: mov qword ptr [rax + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t393;
    *(uint8_t*)0x7fff001feec6 = t394;
    *(uint8_t*)0x7fff001feec5 = t395;
    *(uint8_t*)0x7fff001feec4 = t396;
    *(uint8_t*)0x7fff001feec3 = t397;
    *(uint8_t*)0x7fff001feec2 = t398;
    *(uint8_t*)0x7fff001feec1 = t399;
    *(uint64_t*)0x7fff001feec0 = v6065;

    // 0x181309766: mov qword ptr [rax + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t400;
    *(uint8_t*)0x7fff001fef0e = t401;
    *(uint8_t*)0x7fff001fef0d = t402;
    *(uint8_t*)0x7fff001fef0c = t403;
    *(uint8_t*)0x7fff001fef0b = t404;
    *(uint8_t*)0x7fff001fef0a = t405;
    *(uint8_t*)0x7fff001fef09 = t406;
    *(uint64_t*)0x7fff001fef08 = v6102;

    // 0x1813097eb: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v6286;

    // 0x1813097f3: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t414;
    *(uint8_t*)0x7fff001fef66 = t415;
    *(uint8_t*)0x7fff001fef65 = t416;
    *(uint8_t*)0x7fff001fef64 = t417;
    *(uint8_t*)0x7fff001fef63 = t418;
    *(uint8_t*)0x7fff001fef62 = t419;
    *(uint8_t*)0x7fff001fef61 = t420;
    *(uint64_t*)0x7fff001fef60 = v5895;

    // 0x181309834: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t421;
    *(uint8_t*)0x7fff001fef7e = t422;
    *(uint8_t*)0x7fff001fef7d = t423;
    *(uint8_t*)0x7fff001fef7c = t424;
    *(uint8_t*)0x7fff001fef7b = t425;
    *(uint8_t*)0x7fff001fef7a = t426;
    *(uint8_t*)0x7fff001fef79 = t427;
    *(uint64_t*)0x7fff001fef78 = v6366;

    // 0x1813098d7: cmp r8, r9
    *(bytes<0>*)<sym> = 0xfffffffffffff001;

    // 0x1813098de: cmp r9, r10
    *(bytes<0>*)<sym> = v6529;

    // 0x18130991c: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6688;

    // 0x1813099a6: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t428;
    *(uint8_t*)0x7fff001fefde = t429;
    *(uint8_t*)0x7fff001fefdd = t430;
    *(uint8_t*)0x7fff001fefdc = t431;
    *(uint8_t*)0x7fff001fefdb = t432;
    *(uint8_t*)0x7fff001fefda = t433;
    *(uint8_t*)0x7fff001fefd9 = t434;
    *(uint64_t*)0x7fff001fefd8 = v6829;

    // 0x1803c0161: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1803c0166;

    // 0x1803c016e: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1803c0170;

    // 0x471c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
