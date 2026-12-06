# Devirtualized pseudocode — chain bdll_1803fb563

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fb563` |
| seed | `0x8066e61609b36842` |
| insns_emulated | `925` |
| expected_insns | `7120` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803bdcf8)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803bdcf8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 810 |
| raw mem_writes | 1142 |
| stmts after lifting | 1952 |
| constant-only writes before fold | 1125 |
| constant-only writes after fold  | 1125 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 490 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1803bdce8
   rdx = 0xfda27b02ecf62b01
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803bdcf8
```

## CSE common sub-expressions

```
    t1 = (v2840 * v2053)
    t2 = (v2862 & v2860)
    t3 = (v2871 & v2860)
    t4 = (v2848 >> 0x23)
    t5 = zext<?>(v2904)
    t6 = (v2905 << 0x23)
    t7 = (v2913 | v2873)
    t8 = (v2929 ^ v2927)
    t9 = (v2931 * v2927)
   t10 = (v2942 >> 0x3c)
   t11 = (v2951 >> 0x20)
   t12 = (v2953 >> (zext<64>(extract<7:0>(v2944)) & 0x3f))
   t13 = (v2960 ^ v2938)
   t14 = (v2976 ^ v2974)
   t15 = (v2978 * v2974)
   t16 = (v2989 >> 0x3c)
   t17 = (v2998 >> 0x20)
   t18 = (v3000 >> (zext<64>(extract<7:0>(v2991)) & 0x3f))
   t19 = (v2967 * v2927)
   t20 = (v3007 ^ v2985)
   t21 = (v3018 * v2974)
   t22 = (v3025 ^ v3014)
   t23 = (v3036 ^ v3029)
   t24 = concat(0x0, ((v3050 == 0) ? 0x1 : 0x0))
   t25 = (v3067 ^ v3065)
   t26 = (v3069 * v3065)
   t27 = (v3080 >> 0x3c)
   t28 = (v3089 >> 0x20)
   t29 = (v3091 >> (zext<64>(extract<7:0>(v3082)) & 0x3f))
   t30 = (v3098 ^ v3076)
   t31 = (v3105 * v3065)
   t32 = (v3112 ^ v3014)
   t33 = (v3123 ^ v3116)
   t34 = concat(0x0, ((v3137 == 0) ? 0x1 : 0x0))
   t35 = (v3132 | v3045)
   t36 = concat(0x0, ((v3164 == 1) ? 0x1 : 0x0))
   t37 = (v3170 ^ v3168)
   t38 = (v3172 * v3168)
   t39 = (v3183 >> 0x3c)
   t40 = (v3192 >> 0x20)
   t41 = (v3194 >> (zext<64>(extract<7:0>(v3185)) & 0x3f))
   t42 = (v3201 ^ v3179)
   t43 = (v3208 * v3168)
   t44 = (v3215 ^ v3014)
   t45 = concat(0x0, ((v3241 == 0) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v3241 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3260)
   t48 = (v2852 * v3261)
   t49 = (v3309 - v3268)
   t50 = (v3268 + v2809)
   t51 = (v3528 - v3305)
   t52 = (v3671 * v3261)
   t53 = (v3714 - v3690)
   t54 = (v3730 + v3722)
   t55 = (v3757 + v3690)
   t56 = (v3749 - v3690)
   t57 = (v3759 + v3775)
   t58 = (v3767 - v3775)
   t59 = (v2920 ^ v3806)
   t60 = (v3808 * v3806)
   t61 = (v3819 >> 0x3c)
   t62 = (v3828 >> 0x20)
   t63 = (v3830 >> (zext<64>(extract<7:0>(v3821)) & 0x3f))
   t64 = (v3844 + v3798)
   t65 = (v3837 ^ v3815)
   t66 = (v3856 * v3806)
   t67 = (v3863 ^ v3014)
   t68 = (v4087 + v3874)
   t69 = (v4089 * v3261)
   t70 = (v4271 - v4097)
   t71 = (v4286 + v4278)
   t72 = (v4528 - v4300)
   t73 = (v4763 - v4300)
   t74 = (v4765 - v4551)
   t75 = (v4781 + v4773)
   t76 = (v5019 + v4300)
   t77 = (v5034 - v5032)
   t78 = (v5246 - v4300)
   t79 = (v5248 - v4551)
   t80 = (v5264 - v5057)
   t81 = (v5280 + v5272)
   t82 = (v5032 + v5057)
   t83 = (v5370 - v5362)
   t84 = (v4300 + v3337)
   t85 = (v5380 + v5019)
   t86 = (v5388 + v5057)
   t87 = (v5412 + v5404)
   t88 = (v5510 * v5512)
   t89 = concat(extract<63:8>(v5362), 0x0)
   t90 = (v5589 * v5512)
   t91 = (v5633 - v5635)
   t92 = (v5668 + v5635)
   t93 = (v5728 | v5742)
   t94 = (v5742 | v3052)
   t95 = (v5751 | v3139)
   t96 = (v5767 * v5699)
   t97 = (v5716 - v5776)
   t98 = (v5788 + v5780)
   t99 = (v5774 - v5776)
  t100 = (v5806 + v5824)
  t101 = (v5814 - v5824)
  t102 = (v5514 - v5863)
  t103 = (v5877 * v5863)
  t104 = (v5879 - v5873)
  t105 = (v5863 + v5897)
  t106 = -(v5897)
  t107 = (v5945 + v5828)
  t108 = (v5970 * v5972)
  t109 = (v5982 * v5972)
  t110 = (v5995 * v5993)
  t111 = (v5997 + v5974)
  t112 = (v6009 * v5972)
  t113 = (v5989 * v5968)
  t114 = (v5972 * v5993)
  t115 = (v6015 + v6023)
  t116 = (v6027 + v6023)
  t117 = (v6001 + v6047)
  t118 = (v6039 - v6047)
  t119 = (v6067 + v6051)
  t120 = (v6090 | v5978)
  t121 = (v6113 * v6106)
  t122 = (v6119 + v6115)
  t123 = (v5932 + v5905)
  t124 = (v5744 | v3052)
  t125 = (v6141 | v3139)
  t126 = (v6167 * v6159)
  t127 = -(v6174)
  t128 = (v6159 - v6174)
  t129 = (v6190 + v6216)
  t130 = (v6206 - v6216)
  t131 = (v6198 - v6216)
  t132 = (v5618 + v5514)
  t133 = (v6829 + v3867)
  t134 = (v6837 * v6855)
  t135 = (v6827 - v6857)
  t136 = (v6847 + v6871)
  t137 = (v6871 + v6893)
  t138 = (v6903 + v6919)
  t139 = (v6921 + 0x3ddb2)
  t140 = (v6911 + v6933)
  t141 = (v6903 - v6933)
  t142 = (v6953 - v6937)
  t143 = (v6969 + v6919)
  t144 = (v6993 + v6985)
  t145 = (v7086 * v6855)
  t146 = (v7092 * v6855)
  t147 = (v7098 + v7094)
  t148 = (v7120 + v7112)
  t149 = (v7112 - v7130)
  t150 = (v7142 + v7134)
  t151 = (v7164 + v7156)
  t152 = (v7156 - v7174)
  t153 = (v7186 + v7178)
  t154 = (v7208 + v7200)
  t155 = (v7088 + v6893)
  t156 = (v7230 + v7130)
  t157 = (v7246 + v7174)
  t158 = (v7278 + v7270)
  t159 = (v7280 + v6645)
  t160 = extract<63:56>(v2059)
  t161 = extract<55:48>(v2059)
  t162 = extract<47:40>(v2059)
  t163 = extract<39:32>(v2059)
  t164 = extract<31:24>(v2059)
  t165 = extract<23:16>(v2059)
  t166 = extract<15:8>(v2059)
  t167 = extract<63:56>(v2050)
  t168 = extract<55:48>(v2050)
  t169 = extract<47:40>(v2050)
  t170 = extract<39:32>(v2050)
  t171 = extract<31:24>(v2050)
  t172 = extract<23:16>(v2050)
  t173 = extract<15:8>(v2050)
  t174 = extract<63:56>(v2056)
  t175 = extract<55:48>(v2056)
  t176 = extract<47:40>(v2056)
  t177 = extract<39:32>(v2056)
  t178 = extract<31:24>(v2056)
  t179 = extract<23:16>(v2056)
  t180 = extract<15:8>(v2056)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<63:56>(v2055)
  t196 = extract<55:48>(v2055)
  t197 = extract<47:40>(v2055)
  t198 = extract<39:32>(v2055)
  t199 = extract<31:24>(v2055)
  t200 = extract<23:16>(v2055)
  t201 = extract<15:8>(v2055)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2051)
  t210 = extract<55:48>(v2051)
  t211 = extract<47:40>(v2051)
  t212 = extract<39:32>(v2051)
  t213 = extract<31:24>(v2051)
  t214 = extract<23:16>(v2051)
  t215 = extract<15:8>(v2051)
  t216 = extract<63:56>(v2247)
  t217 = extract<55:48>(v2247)
  t218 = extract<47:40>(v2247)
  t219 = extract<39:32>(v2247)
  t220 = extract<31:24>(v2247)
  t221 = extract<23:16>(v2247)
  t222 = extract<15:8>(v2247)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<31:0>(v2889)
  t245 = (v3219 - v3226)
  t246 = (extract<31:0>(v3258) & extract<31:0>(v3166))
  t247 = extract<63:56>(v3350)
  t248 = extract<55:48>(v3350)
  t249 = extract<47:40>(v3350)
  t250 = extract<39:32>(v3350)
  t251 = extract<31:24>(v3350)
  t252 = extract<23:16>(v3350)
  t253 = extract<15:8>(v3350)
  t254 = extract<63:56>(v3363)
  t255 = extract<55:48>(v3363)
  t256 = extract<47:40>(v3363)
  t257 = extract<39:32>(v3363)
  t258 = extract<31:24>(v3363)
  t259 = extract<23:16>(v3363)
  t260 = extract<15:8>(v3363)
  t261 = extract<63:56>(v3389)
  t262 = extract<55:48>(v3389)
  t263 = extract<47:40>(v3389)
  t264 = extract<39:32>(v3389)
  t265 = extract<31:24>(v3389)
  t266 = extract<23:16>(v3389)
  t267 = extract<15:8>(v3389)
  t268 = extract<63:56>(v3402)
  t269 = extract<55:48>(v3402)
  t270 = extract<47:40>(v3402)
  t271 = extract<39:32>(v3402)
  t272 = extract<31:24>(v3402)
  t273 = extract<23:16>(v3402)
  t274 = extract<15:8>(v3402)
  t275 = extract<63:56>(v3428)
  t276 = extract<55:48>(v3428)
  t277 = extract<47:40>(v3428)
  t278 = extract<39:32>(v3428)
  t279 = extract<31:24>(v3428)
  t280 = extract<23:16>(v3428)
  t281 = extract<15:8>(v3428)
  t282 = extract<63:56>(v3441)
  t283 = extract<55:48>(v3441)
  t284 = extract<47:40>(v3441)
  t285 = extract<39:32>(v3441)
  t286 = extract<31:24>(v3441)
  t287 = extract<23:16>(v3441)
  t288 = extract<15:8>(v3441)
  t289 = extract<63:56>(v3454)
  t290 = extract<55:48>(v3454)
  t291 = extract<47:40>(v3454)
  t292 = extract<39:32>(v3454)
  t293 = extract<31:24>(v3454)
  t294 = extract<23:16>(v3454)
  t295 = extract<15:8>(v3454)
  t296 = extract<63:56>(v3261)
  t297 = extract<55:48>(v3261)
  t298 = extract<47:40>(v3261)
  t299 = extract<39:32>(v3261)
  t300 = extract<31:24>(v3260)
  t301 = extract<23:16>(v3260)
  t302 = extract<15:8>(v3260)
  t303 = extract<63:56>(v3779)
  t304 = extract<55:48>(v3779)
  t305 = extract<47:40>(v3779)
  t306 = extract<39:32>(v3779)
  t307 = extract<31:24>(v3779)
  t308 = extract<23:16>(v3779)
  t309 = extract<15:8>(v3779)
  t310 = extract<63:56>(v3867)
  t311 = extract<55:48>(v3867)
  t312 = extract<47:40>(v3867)
  t313 = extract<39:32>(v3867)
  t314 = extract<31:24>(v3867)
  t315 = extract<23:16>(v3867)
  t316 = extract<15:8>(v3867)
  t317 = extract<63:56>(v4072)
  t318 = extract<55:48>(v4072)
  t319 = extract<47:40>(v4072)
  t320 = extract<39:32>(v4072)
  t321 = extract<31:24>(v4072)
  t322 = extract<23:16>(v4072)
  t323 = extract<15:8>(v4072)
  t324 = extract<63:56>(v5019)
  t325 = extract<55:48>(v5019)
  t326 = extract<47:40>(v5019)
  t327 = extract<39:32>(v5019)
  t328 = extract<31:24>(v5019)
  t329 = extract<23:16>(v5019)
  t330 = extract<15:8>(v5019)
  t331 = extract<63:56>(v5466)
  t332 = extract<55:48>(v5466)
  t333 = extract<47:40>(v5466)
  t334 = extract<39:32>(v5466)
  t335 = extract<31:24>(v5466)
  t336 = extract<23:16>(v5466)
  t337 = extract<15:8>(v5466)
  t338 = extract<63:56>(v5618)
  t339 = extract<55:48>(v5618)
  t340 = extract<47:40>(v5618)
  t341 = extract<39:32>(v5618)
  t342 = extract<31:24>(v5618)
  t343 = extract<23:16>(v5618)
  t344 = extract<15:8>(v5618)
  t345 = extract<63:56>(v5672)
  t346 = extract<55:48>(v5672)
  t347 = extract<47:40>(v5672)
  t348 = extract<39:32>(v5672)
  t349 = extract<31:24>(v5672)
  t350 = extract<23:16>(v5672)
  t351 = extract<15:8>(v5672)
  t352 = extract<63:56>((v5618 + v5514))
  t353 = extract<55:48>((v5618 + v5514))
  t354 = extract<47:40>((v5618 + v5514))
  t355 = extract<39:32>((v5618 + v5514))
  t356 = extract<31:24>((v5618 + v5514))
  t357 = extract<23:16>((v5618 + v5514))
  t358 = extract<15:8>((v5618 + v5514))
  t359 = extract<63:56>(v5905)
  t360 = extract<55:48>(v5905)
  t361 = extract<47:40>(v5905)
  t362 = extract<39:32>(v5905)
  t363 = extract<31:24>(v5905)
  t364 = extract<23:16>(v5905)
  t365 = extract<15:8>(v5905)
  t366 = extract<63:56>(v5949)
  t367 = extract<55:48>(v5949)
  t368 = extract<47:40>(v5949)
  t369 = extract<39:32>(v5949)
  t370 = extract<31:24>(v5949)
  t371 = extract<23:16>(v5949)
  t372 = extract<15:8>(v5949)
  t373 = extract<63:56>(v6071)
  t374 = extract<55:48>(v6071)
  t375 = extract<47:40>(v6071)
  t376 = extract<39:32>(v6071)
  t377 = extract<31:24>(v6071)
  t378 = extract<23:16>(v6071)
  t379 = extract<15:8>(v6071)
  t380 = extract<63:56>(v6645)
  t381 = extract<55:48>(v6645)
  t382 = extract<47:40>(v6645)
  t383 = extract<39:32>(v6645)
  t384 = extract<31:24>(v6645)
  t385 = extract<23:16>(v6645)
  t386 = extract<15:8>(v6645)
  t387 = extract<63:56>(v6658)
  t388 = extract<55:48>(v6658)
  t389 = extract<47:40>(v6658)
  t390 = extract<39:32>(v6658)
  t391 = extract<31:24>(v6658)
  t392 = extract<23:16>(v6658)
  t393 = extract<15:8>(v6658)
  t394 = extract<63:56>(v6671)
  t395 = extract<55:48>(v6671)
  t396 = extract<47:40>(v6671)
  t397 = extract<39:32>(v6671)
  t398 = extract<31:24>(v6671)
  t399 = extract<23:16>(v6671)
  t400 = extract<15:8>(v6671)
  t401 = extract<63:56>(v6684)
  t402 = extract<55:48>(v6684)
  t403 = extract<47:40>(v6684)
  t404 = extract<39:32>(v6684)
  t405 = extract<31:24>(v6684)
  t406 = extract<23:16>(v6684)
  t407 = extract<15:8>(v6684)
  t408 = extract<63:56>(v6697)
  t409 = extract<55:48>(v6697)
  t410 = extract<47:40>(v6697)
  t411 = extract<39:32>(v6697)
  t412 = extract<31:24>(v6697)
  t413 = extract<23:16>(v6697)
  t414 = extract<15:8>(v6697)
  t415 = extract<63:56>(v6133)
  t416 = extract<55:48>(v6133)
  t417 = extract<47:40>(v6133)
  t418 = extract<39:32>(v6133)
  t419 = extract<31:24>(v6133)
  t420 = extract<23:16>(v6133)
  t421 = extract<15:8>(v6133)
  t422 = extract<63:56>(v6272)
  t423 = extract<55:48>(v6272)
  t424 = extract<47:40>(v6272)
  t425 = extract<39:32>(v6272)
  t426 = extract<31:24>(v6272)
  t427 = extract<23:16>(v6272)
  t428 = extract<15:8>(v6272)
  t429 = extract<63:56>(v7007)
  t430 = extract<55:48>(v7007)
  t431 = extract<47:40>(v7007)
  t432 = extract<39:32>(v7007)
  t433 = extract<31:24>(v7007)
  t434 = extract<23:16>(v7007)
  t435 = extract<15:8>(v7007)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180977572: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18145b99c: mov rbp, rsp
    rbp = v2770;

    // 0x18145b9a6: mov rdi, r12
    rdi = v2673;

    // 0x18145b9a9: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2398;

    // 0x18145b9b1: mov r15, qword ptr [rdi + 0x170]
    r15 = v2411;

    // 0x18145b9b8: mov r14, qword ptr [rdi + 0x198]
    r14 = v2731;

    // 0x18145b9fd: imul rsi, qword ptr [rdi + 0x138]
    rsi = t1;

    // 0x18145ba12: mov rdx, rsi
    rdx = v2848;

    // 0x18145ba15: and rdx, rcx
    rdx = t2;

    // 0x18145ba18: lea r8, [rsi + r15]
    r8 = v2848;

    // 0x18145ba1c: and r8, rcx
    r8 = t3;

    // 0x18145ba1f: mov rcx, r15
    rcx = v2796;

    // 0x18145ba26: shr rsi, 0x23
    rsi = t4;

    // 0x18145ba2d: adc esi, ecx
    rsi = t5;

    // 0x18145ba2f: shl rsi, 0x23
    rsi = t6;

    // 0x18145ba33: or rsi, r8
    rsi = t7;

    // 0x18145ba40: mov r10, rsi
    r10 = v2920;

    // 0x18145ba43: xor r10, rdx
    r10 = t8;

    // 0x18145ba46: imul r10, rdx
    r10 = t9;

    // 0x18145ba4a: mov rcx, r10
    rcx = v2938;

    // 0x18145ba4d: shr rcx, 0x3c
    rcx = t10;

    // 0x18145ba51: mov r8, r10
    r8 = v2938;

    // 0x18145ba54: shr r8, 0x20
    r8 = t11;

    // 0x18145ba58: shr r8, cl
    r8 = t12;

    // 0x18145ba5b: xor r8, r10
    r8 = t13;

    // 0x18145ba68: mov r11, rsi
    r11 = v2920;

    // 0x18145ba6b: xor r11, r10
    r11 = t14;

    // 0x18145ba6e: imul r11, r10
    r11 = t15;

    // 0x18145ba72: mov rcx, r11
    rcx = v2985;

    // 0x18145ba75: shr rcx, 0x3c
    rcx = t16;

    // 0x18145ba79: mov rbx, r11
    rbx = v2985;

    // 0x18145ba7c: shr rbx, 0x20
    rbx = t17;

    // 0x18145ba80: shr rbx, cl
    rbx = t18;

    // 0x18145ba83: imul r8, rdx
    r8 = t19;

    // 0x18145ba87: xor rbx, r11
    rbx = t20;

    // 0x18145ba8a: imul rbx, r10
    rbx = t21;

    // 0x18145ba8e: xor rbx, r8
    rbx = t22;

    // 0x18145ba9d: xor r10, rbx
    r10 = t23;

    // 0x18145baa0: setne cl
    rcx = t24;

    // 0x18145bab4: mov r11, rsi
    r11 = v2920;

    // 0x18145bab7: xor r11, rdx
    r11 = t25;

    // 0x18145baba: imul r11, rdx
    r11 = t26;

    // 0x18145babe: mov rcx, r11
    rcx = v3076;

    // 0x18145bac1: shr rcx, 0x3c
    rcx = t27;

    // 0x18145bac5: mov rbx, r11
    rbx = v3076;

    // 0x18145bac8: shr rbx, 0x20
    rbx = t28;

    // 0x18145bacc: shr rbx, cl
    rbx = t29;

    // 0x18145bacf: xor rbx, r11
    rbx = t30;

    // 0x18145bad2: imul rbx, rdx
    rbx = t31;

    // 0x18145bad6: xor rbx, r8
    rbx = t32;

    // 0x18145bae5: xor rcx, rbx
    rcx = t33;

    // 0x18145bae8: setne dl
    rdx = t34;

    // 0x18145baf4: or rcx, r10
    rcx = t35;

    // 0x18145baf7: sete dl
    rdx = t36;

    // 0x18145bb04: mov r11, rsi
    r11 = v2920;

    // 0x18145bb07: xor r11, r10
    r11 = t37;

    // 0x18145bb0a: imul r11, r10
    r11 = t38;

    // 0x18145bb0e: mov rcx, r11
    rcx = v3179;

    // 0x18145bb11: shr rcx, 0x3c
    rcx = t39;

    // 0x18145bb15: mov rbx, r11
    rbx = v3179;

    // 0x18145bb18: shr rbx, 0x20
    rbx = t40;

    // 0x18145bb1c: shr rbx, cl
    rbx = t41;

    // 0x18145bb1f: xor rbx, r11
    rbx = t42;

    // 0x18145bb22: imul rbx, r10
    rbx = t43;

    // 0x18145bb26: xor rbx, r8
    rbx = t44;

    // 0x18145bb38: setne al
    rax = t45;

    // 0x18145bb47: sete al
    rax = t46;

    // 0x18145bb4a: and eax, edx
    rax = t47;

    // 0x18145bb4c: imul r9, rax
    r9 = t48;

    // 0x18145bb7a: mov r10, rcx
    r10 = v3305;

    // 0x18145bb80: sub r10, r9
    r10 = t49;

    // 0x18145bb83: add r9, r13
    r9 = t50;

    // 0x18145bb86: imul r10, rdx
    r10 = v3317;

    // 0x18145bb8a: mov r11, qword ptr [rdi]
    r11 = v2710;

    // 0x18145bb94: mov rbx, qword ptr [rdi + 8]
    rbx = v2059;

    // 0x18145bb9f: mov r11, qword ptr [rdi + 0x38]
    r11 = v2050;

    // 0x18145bba7: mov r11, qword ptr [rdi + 0x50]
    r11 = v2234;

    // 0x18145bbb2: mov r11, qword ptr [rdi + 0x78]
    r11 = v2048;

    // 0x18145bbba: mov r11, qword ptr [rdi + 0x80]
    r11 = v2049;

    // 0x18145bbd3: mov r11, qword ptr [rdi + 0xa0]
    r11 = v2055;

    // 0x18145bbe1: mov r11, qword ptr [rdi + 0xc8]
    r11 = v2051;

    // 0x18145bbec: mov r11, qword ptr [rdi + 0x120]
    r11 = v2058;

    // 0x18145bc3f: mov r9, rbx
    r9 = v3350;

    // 0x18145bc42: sub r9, rcx
    r9 = t51;

    // 0x18145bc45: imul r9, r10
    r9 = v3530;

    // 0x18145bc49: mov r11, r10
    r11 = v3526;

    // 0x18145bc4c: movups xmm0, xmmword ptr [r9 + rcx]
    zmm0 = 0x0;

    // 0x18145bc55: mov r9, r15
    r9 = v2796;

    // 0x18145bc7c: add r10, r9
    r10 = v3600;

    // 0x18145bc7f: imul r10, r11
    r10 = v3608;

    // 0x18145bc83: mov r15, r11
    r15 = v3542;

    // 0x18145bcb3: imul r10, rax
    r10 = t52;

    // 0x18145bccb: sub rcx, r10
    rcx = t53;

    // 0x18145bcd8: add r11, rcx
    r11 = t54;

    // 0x18145bcf2: add rcx, r10
    rcx = t55;

    // 0x18145bcf5: sub r9, r10
    r9 = t56;

    // 0x18145bcf8: imul r11, rdx
    r11 = v3732;

    // 0x18145bcfc: add rcx, r11
    rcx = t57;

    // 0x18145bd03: sub r9, r11
    r9 = t58;

    // 0x18145bd10: xor rsi, r10
    rsi = t59;

    // 0x18145bd13: imul rsi, r10
    rsi = t60;

    // 0x18145bd17: mov rcx, rsi
    rcx = v3815;

    // 0x18145bd1a: shr rcx, 0x3c
    rcx = t61;

    // 0x18145bd1e: mov r11, rsi
    r11 = v3815;

    // 0x18145bd21: shr r11, 0x20
    r11 = t62;

    // 0x18145bd25: shr r11, cl
    r11 = t63;

    // 0x18145bd32: add rcx, r9
    rcx = t64;

    // 0x18145bd35: mov r12, rcx
    r12 = v3846;

    // 0x18145bd38: xor r11, rsi
    r11 = t65;

    // 0x18145bd3b: imul r11, r10
    r11 = t66;

    // 0x18145bd3f: xor r11, r8
    r11 = t67;

    // 0x18145bd42: mov r14, r11
    r14 = v3867;

    // 0x18145bd56: mov r9, r13
    r9 = v3493;

    // 0x18145bd59: xor r9, r8
    r9 = v3887;

    // 0x18145bd60: mov rcx, r9
    rcx = v3898;

    // 0x18145bd67: mov rsi, r9
    rsi = v3898;

    // 0x18145bd7b: mov r11, r13
    r11 = v3493;

    // 0x18145bd7e: xor r11, r10
    r11 = v3927;

    // 0x18145bd85: mov rcx, r11
    rcx = v3938;

    // 0x18145bd8c: mov rbx, r11
    rbx = v3938;

    // 0x18145bdbe: mov r10, r13
    r10 = v3493;

    // 0x18145bdc1: xor r10, r8
    r10 = v4005;

    // 0x18145bdc8: mov rcx, r10
    rcx = v4016;

    // 0x18145bdcf: mov r11, r10
    r11 = v4016;

    // 0x18145bdf0: imul r12, r15
    r12 = v3854;

    // 0x18145be02: add r8, r14
    r8 = t68;

    // 0x18145be05: imul r8, rax
    r8 = t69;

    // 0x18145be1b: mov r10, r13
    r10 = v3493;

    // 0x18145be25: xor r10, r9
    r10 = v4117;

    // 0x18145be2c: mov rcx, r10
    rcx = v4139;

    // 0x18145be33: mov r11, r10
    r11 = v4139;

    // 0x18145be5e: mov rax, rcx
    rax = v4200;

    // 0x18145be72: mov r10, r13
    r10 = v3493;

    // 0x18145be75: xor r10, r9
    r10 = v4220;

    // 0x18145be7c: mov rcx, r10
    rcx = v4231;

    // 0x18145be83: mov r11, r10
    r11 = v4231;

    // 0x18145be97: sub r11, r8
    r11 = t70;

    // 0x18145bea4: add r10, r11
    r10 = t71;

    // 0x18145beab: add r10, r8
    r10 = v4097;

    // 0x18145beb8: mov r15, qword ptr [rbp - 0x80]
    r15 = v2796;

    // 0x18145bebc: mov rsi, r15
    rsi = v4310;

    // 0x18145bebf: xor rsi, r9
    rsi = v4308;

    // 0x18145bec6: mov rcx, rsi
    rcx = v4321;

    // 0x18145becd: mov r8, rsi
    r8 = v4321;

    // 0x18145bed4: shr r8, cl
    r8 = v4336;

    // 0x18145bee4: mov rbx, r15
    rbx = v4310;

    // 0x18145bee7: xor rbx, r11
    rbx = v4357;

    // 0x18145beee: mov rcx, rbx
    rcx = v4368;

    // 0x18145bef5: mov rsi, rbx
    rsi = v4368;

    // 0x18145bf17: mov r11, r15
    r11 = v4310;

    // 0x18145bf1a: xor r11, r9
    r11 = v4419;

    // 0x18145bf21: mov rcx, r11
    rcx = v4430;

    // 0x18145bf28: mov rbx, r11
    rbx = v4430;

    // 0x18145bf2f: shr rbx, cl
    rbx = v4445;

    // 0x18145bf3f: mov r13, rax
    r13 = v4461;

    // 0x18145bf73: sub r12, r10
    r12 = t72;

    // 0x18145bf7d: imul r12, rax
    r12 = v4530;

    // 0x18145bf81: mov rcx, r13
    rcx = v4468;

    // 0x18145bf94: mov r9, r15
    r9 = v4310;

    // 0x18145bf97: xor r15, r8
    r15 = v4566;

    // 0x18145bf9e: mov rcx, r15
    rcx = v4577;

    // 0x18145bfa5: mov r13, r15
    r13 = v4577;

    // 0x18145bfaf: mov rax, qword ptr [rbp - 0x18]
    rax = v3779;

    // 0x18145bfb3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4072;

    // 0x18145bfec: mov r11, rcx
    r11 = v4674;

    // 0x18145bffd: mov rdx, r9
    rdx = v4568;

    // 0x18145c000: xor rdx, rax
    rdx = v4694;

    // 0x18145c007: mov rcx, rdx
    rcx = v4705;

    // 0x18145c00e: mov rdi, rdx
    rdi = v4705;

    // 0x18145c029: mov rcx, rdi
    rcx = v4745;

    // 0x18145c02c: sub rcx, r10
    rcx = t73;

    // 0x18145c02f: sub rcx, r12
    rcx = t74;

    // 0x18145c03c: add r8, rcx
    r8 = t75;

    // 0x18145c049: mov rdx, r14
    rdx = v4610;

    // 0x18145c04c: xor rdx, rdi
    rdx = v4791;

    // 0x18145c053: mov rcx, rdx
    rcx = v4802;

    // 0x18145c05a: mov rsi, rdx
    rsi = v4802;

    // 0x18145c071: mov r15, r14
    r15 = v4610;

    // 0x18145c074: xor r15, rbx
    r15 = v4838;

    // 0x18145c07b: mov rcx, r15
    rcx = v4849;

    // 0x18145c082: mov rdx, r15
    rdx = v4849;

    // 0x18145c0a4: mov rbx, r14
    rbx = v4610;

    // 0x18145c0a7: xor rbx, rdi
    rbx = v4900;

    // 0x18145c0ae: mov rcx, rbx
    rcx = v4911;

    // 0x18145c0b5: mov r15, rbx
    r15 = v4911;

    // 0x18145c0cc: mov r9, rax
    r9 = v4942;

    // 0x18145c0ed: mov r15, rax
    r15 = v4982;

    // 0x18145c0fb: mov rax, qword ptr [rbp - 0x28]
    rax = v2798;

    // 0x18145c101: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3542;

    // 0x18145c108: lea rax, [r12 + r8]
    rax = v4551;

    // 0x18145c110: lea rbx, [rax + r10]
    rbx = t76;

    // 0x18145c11e: sub rdi, rbx
    rdi = t77;

    // 0x18145c128: imul rdi, rax
    rdi = v5036;

    // 0x18145c12c: mov rcx, r9
    rcx = v4949;

    // 0x18145c140: mov rax, r14
    rax = v4610;

    // 0x18145c143: xor rax, r15
    rax = v5072;

    // 0x18145c14a: mov rcx, rax
    rcx = v5083;

    // 0x18145c151: mov r9, rax
    r9 = v5083;

    // 0x18145c165: mov r15, rsi
    r15 = v5010;

    // 0x18145c190: mov r9, r14
    r9 = v4610;

    // 0x18145c193: xor r9, rax
    r9 = v5168;

    // 0x18145c19a: mov rcx, r9
    rcx = v5179;

    // 0x18145c1a1: mov rsi, r9
    rsi = v5179;

    // 0x18145c1c3: mov rcx, rsi
    rcx = v5228;

    // 0x18145c1c6: sub rcx, r10
    rcx = t78;

    // 0x18145c1c9: sub rcx, r12
    rcx = t79;

    // 0x18145c1cc: sub rcx, r8
    rcx = v5256;

    // 0x18145c1cf: sub rcx, rdi
    rcx = t80;

    // 0x18145c1dc: add rax, rcx
    rax = t81;

    // 0x18145c1e3: mov rsi, r14
    rsi = v4610;

    // 0x18145c1f5: mov r13, r14
    r13 = v4610;

    // 0x18145c213: add rbx, rdi
    rbx = t82;

    // 0x18145c216: add rbx, rax
    rbx = v5354;

    // 0x18145c223: sub rcx, rbx
    rcx = t83;

    // 0x18145c226: add r10, qword ptr [rbp - 0xa8]
    r10 = t84;

    // 0x18145c22d: add r10, qword ptr [rbp - 0x40]
    r10 = t85;

    // 0x18145c231: add r10, rdi
    r10 = t86;

    // 0x18145c234: add r10, rax
    r10 = v5396;

    // 0x18145c241: add rax, r10
    rax = t87;

    // 0x18145c257: mov r15, rdx
    r15 = v5442;

    // 0x18145c261: add rax, rcx
    rax = v5414;

    // 0x18145c268: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4650;

    // 0x18145c284: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3350;

    // 0x18145c28b: imul r14, rsi
    r14 = t88;

    // 0x18145c28f: or r15, qword ptr [rbp - 0x18]
    r15 = v5044;

    // 0x18145c297: mov rdi, r11
    rdi = v5210;

    // 0x18145c29a: or rdi, r15
    rdi = v5518;

    // 0x18145c29d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2798;

    // 0x18145c2a8: mov bl, byte ptr [rbp - 0x20]
    rbx = t89;

    // 0x18145c2cb: imul r9, rsi
    r9 = t90;

    // 0x18145c2d6: or rax, rdi
    rax = v5538;

    // 0x18145c2d9: imul r9, rax
    r9 = v5591;

    // 0x18145c2e1: mov rax, qword ptr [rbp - 0x48]
    rax = v3363;

    // 0x18145c2e5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3428;

    // 0x18145c2ec: sub rax, rcx
    rax = t91;

    // 0x18145c2ef: mov r9, qword ptr [rbp - 0x10]
    r9 = v4674;

    // 0x18145c2f3: or r8, r9
    r8 = v5645;

    // 0x18145c2f6: or r8, r15
    r8 = v5518;

    // 0x18145c2f9: or r8, r11
    r8 = v5654;

    // 0x18145c2fc: imul r8, rax
    r8 = v5637;

    // 0x18145c300: add r8, rcx
    r8 = t92;

    // 0x18145c315: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3389;

    // 0x18145c319: add rcx, rax
    rcx = v5697;

    // 0x18145c329: add rsi, rax
    rsi = v5709;

    // 0x18145c32c: mov r11, qword ptr [rbp - 0x78]
    r11 = v4538;

    // 0x18145c330: mov rdx, r11
    rdx = v5724;

    // 0x18145c333: or rdx, r9
    rdx = v5726;

    // 0x18145c339: mov r8, qword ptr [rbp - 0x120]
    r8 = v3243;

    // 0x18145c340: or rdx, r8
    rdx = t93;

    // 0x18145c343: or r8, qword ptr [rbp - 0x98]
    r8 = t94;

    // 0x18145c34a: or r8, qword ptr [rbp - 0xa0]
    r8 = t95;

    // 0x18145c351: mov r10, qword ptr [rbp - 0x88]
    r10 = v4200;

    // 0x18145c358: or r8, r10
    r8 = v5758;

    // 0x18145c35b: mov rax, rcx
    rax = v5699;

    // 0x18145c35e: imul r8, rcx
    r8 = t96;

    // 0x18145c362: sub rsi, r8
    rsi = t97;

    // 0x18145c36f: add r9, rsi
    r9 = t98;

    // 0x18145c37c: mov rbx, r13
    rbx = v5316;

    // 0x18145c383: add r12, r8
    r12 = v5776;

    // 0x18145c386: sub rax, r8
    rax = t99;

    // 0x18145c389: mov r8, r11
    r8 = v5724;

    // 0x18145c38c: imul r9, r11
    r9 = v5790;

    // 0x18145c390: add r12, r9
    r12 = t100;

    // 0x18145c393: sub rax, r9
    rax = t101;

    // 0x18145c396: mov rsi, rax
    rsi = v5836;

    // 0x18145c39d: mov rax, qword ptr [rbp - 0x58]
    rax = v3441;

    // 0x18145c3a1: sub r14, rax
    r14 = t102;

    // 0x18145c3a4: imul r14, r11
    r14 = v5865;

    // 0x18145c3b2: imul r11, rax
    r11 = t103;

    // 0x18145c3b6: sub r11, r14
    r11 = t104;

    // 0x18145c3b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4674;

    // 0x18145c3c1: add r11, r14
    r11 = v5873;

    // 0x18145c3c4: add rax, r11
    rax = t105;

    // 0x18145c3cb: neg r11
    r11 = t106;

    // 0x18145c3ce: imul r11, rdi
    r11 = v5924;

    // 0x18145c3d2: or rdi, rcx
    rdi = v5538;

    // 0x18145c3d5: mov rax, rsi
    rax = v5844;

    // 0x18145c3d8: imul rax, rdi
    rax = v5943;

    // 0x18145c3dc: add rax, r12
    rax = t107;

    // 0x18145c3f1: mov rax, qword ptr [rbp - 0x60]
    rax = v3402;

    // 0x18145c3f5: imul r9, rax
    r9 = t108;

    // 0x18145c3f9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3261;

    // 0x18145c400: mov r14, rsi
    r14 = v5978;

    // 0x18145c403: or r14, r10
    r14 = v5980;

    // 0x18145c406: imul r14, rax
    r14 = t109;

    // 0x18145c414: mov rcx, r14
    rcx = v5989;

    // 0x18145c417: imul rcx, r12
    rcx = t110;

    // 0x18145c41b: add rcx, r9
    rcx = t111;

    // 0x18145c423: imul r9, rax
    r9 = t112;

    // 0x18145c427: add r9, rbx
    r9 = v6011;

    // 0x18145c42a: imul r14, r13
    r14 = t113;

    // 0x18145c42e: imul rax, r12
    rax = t114;

    // 0x18145c432: add r9, r14
    r9 = t115;

    // 0x18145c435: add rax, r14
    rax = t116;

    // 0x18145c438: imul r9, r8
    r9 = v6031;

    // 0x18145c43c: add rcx, r9
    rcx = t117;

    // 0x18145c43f: sub rax, r9
    rax = t118;

    // 0x18145c442: imul rax, rdi
    rax = v6059;

    // 0x18145c446: add rax, rcx
    rax = t119;

    // 0x18145c44d: or r15, r10
    r15 = v5735;

    // 0x18145c450: or r15, rsi
    r15 = t120;

    // 0x18145c453: mov r8, qword ptr [rbp - 0x68]
    r8 = v5210;

    // 0x18145c457: or r15, r8
    r15 = v6097;

    // 0x18145c464: imul rax, r15
    rax = t121;

    // 0x18145c472: add rdi, rax
    rdi = t122;

    // 0x18145c47d: add r11, qword ptr [rbp - 0x58]
    r11 = t123;

    // 0x18145c481: or rdx, qword ptr [rbp - 0x98]
    rdx = t124;

    // 0x18145c488: or rdx, qword ptr [rbp - 0xa0]
    rdx = t125;

    // 0x18145c48f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3454;

    // 0x18145c496: mov rax, qword ptr [rbp - 0x100]
    rax = v3493;

    // 0x18145c49d: sub rsi, rax
    rsi = v6155;

    // 0x18145c4a0: or rdx, r10
    rdx = v6148;

    // 0x18145c4a3: imul rdx, rsi
    rdx = t126;

    // 0x18145c4a7: mov r10, qword ptr [rbp - 0x80]
    r10 = v2796;

    // 0x18145c4ab: mov r9, r10
    r9 = v6178;

    // 0x18145c4ae: sub r9, rax
    r9 = v6180;

    // 0x18145c4b1: add rax, rdx
    rax = v6174;

    // 0x18145c4b4: sub r9, rdx
    r9 = t127;

    // 0x18145c4b7: sub rsi, rdx
    rsi = t128;

    // 0x18145c4ba: mov rcx, r9
    rcx = v6198;

    // 0x18145c4bd: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6214;

    // 0x18145c4c2: add rax, rcx
    rax = t129;

    // 0x18145c4c5: sub rsi, rcx
    rsi = t130;

    // 0x18145c4c8: sub r9, rcx
    r9 = t131;

    // 0x18145c4cb: mov rcx, r8
    rcx = v6104;

    // 0x18145c4d2: add rax, rsi
    rax = v6220;

    // 0x18145c4d5: sub r9, rsi
    r9 = v6236;

    // 0x18145c4d8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5442;

    // 0x18145c4e3: add r9, rax
    r9 = v6250;

    // 0x18145c4e6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5346;

    // 0x18145c4ed: mov r8, rsi
    r8 = v6280;

    // 0x18145c4f4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5320;

    // 0x18145c4fb: or r8, rdx
    r8 = v6291;

    // 0x18145c4fe: mov rax, r10
    rax = v6178;

    // 0x18145c512: or r10, rcx
    r10 = v6244;

    // 0x18145c519: mov rax, rdx
    rax = v6291;

    // 0x18145c51f: mov rcx, rsi
    rcx = v6280;

    // 0x18145c526: or rcx, rax
    rcx = v6341;

    // 0x18145c529: mov rdx, rcx
    rdx = v6357;

    // 0x18145c532: mov rax, rcx
    rax = v6366;

    // 0x18145c543: lea rax, [rbx + rdx]
    rax = v6387;

    // 0x18145c54a: mov r14, rax
    r14 = v6394;

    // 0x18145c54d: sub rax, rdx
    rax = v6394;

    // 0x18145c550: mov r12, rbx
    r12 = v6387;

    // 0x18145c592: sub rax, r10
    rax = v6520;

    // 0x18145c599: add rax, rdx
    rax = v6538;

    // 0x18145c59c: mov r13, r15
    r13 = v6266;

    // 0x18145c5a3: add rax, rcx
    rax = v6528;

    // 0x18145c5b0: mov r14, qword ptr [rbp - 0x28]
    r14 = v2798;

    // 0x18145c5b7: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3480;

    // 0x18145c5be: sub rcx, rbx
    rcx = v6571;

    // 0x18145c5cb: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3467;

    // 0x18145c5d2: sbb r10, rsi
    r10 = v6588;

    // 0x18145c5ef: and r14d, dword ptr [rbp - 0x70]
    r14 = 0x1;

    // 0x18145c5f3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5148;

    // 0x18145c608: mov r12, qword ptr [rbp - 0x110]
    r12 = v2792;

    // 0x18145c60f: mov r15, qword ptr [rbp - 0x40]
    r15 = v5466;

    // 0x18145c617: mov rcx, qword ptr [rbp - 0x20]
    rcx = t132;

    // 0x18145c620: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5672;

    // 0x18145c629: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5949;

    // 0x18145c632: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6071;

    // 0x18145c675: add rdx, rbx
    rdx = v6578;

    // 0x18145c695: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3337;

    // 0x18145c69f: add rcx, qword ptr [rbp - 0x138]
    rcx = t133;

    // 0x18145c6b7: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3261;

    // 0x18145c6be: imul rcx, rbx
    rcx = t134;

    // 0x18145c6cf: sub rsi, rcx
    rsi = t135;

    // 0x18145c6d2: add rax, rsi
    rax = t136;

    // 0x18145c6d5: mov r8, qword ptr [rbp - 0x10]
    r8 = v4674;

    // 0x18145c6dd: mov r11, qword ptr [rbp - 0x150]
    r11 = v3376;

    // 0x18145c6e4: add rsi, r11
    rsi = t137;

    // 0x18145c6e7: sub rsi, rax
    rsi = v6895;

    // 0x18145c6ea: add rax, rcx
    rax = v6857;

    // 0x18145c6f7: lea rdi, [rsi + rcx]
    rdi = t138;

    // 0x18145c6fb: add rdi, 0x3ddb2
    rdi = t139;

    // 0x18145c702: mov r9, qword ptr [rbp - 0x18]
    r9 = v5044;

    // 0x18145c706: imul rdi, r9
    rdi = v6923;

    // 0x18145c70a: add rax, rdi
    rax = t140;

    // 0x18145c70d: sub rsi, rdi
    rsi = t141;

    // 0x18145c71a: sub rdi, rax
    rdi = t142;

    // 0x18145c71d: mov r10, qword ptr [rbp - 0x68]
    r10 = v5210;

    // 0x18145c725: sub rsi, rdi
    rsi = v6945;

    // 0x18145c728: add rsi, rcx
    rsi = t143;

    // 0x18145c72b: add rdi, rax
    rdi = v6937;

    // 0x18145c738: add rax, rdi
    rax = t144;

    // 0x18145c73f: add rax, rsi
    rax = v6995;

    // 0x18145c762: add rcx, rax
    rcx = v7032;

    // 0x18145c782: add rdx, rax
    rdx = v6863;

    // 0x18145c797: imul rax, rbx
    rax = t145;

    // 0x18145c7a5: imul rdx, rbx
    rdx = t146;

    // 0x18145c7b3: add rcx, rdx
    rcx = t147;

    // 0x18145c7be: sub rdx, rcx
    rdx = v7094;

    // 0x18145c7cb: add rsi, rdx
    rsi = t148;

    // 0x18145c7ce: imul rsi, qword ptr [rbp - 0x78]
    rsi = v7122;

    // 0x18145c7d3: sub rdx, rsi
    rdx = t149;

    // 0x18145c7e0: add rdi, rdx
    rdi = t150;

    // 0x18145c7e3: imul rdi, r8
    rdi = 0x0;

    // 0x18145c7e7: sub rdx, rdi
    rdx = v7134;

    // 0x18145c7f4: add r8, rdx
    r8 = t151;

    // 0x18145c7f7: imul r8, r9
    r8 = v7166;

    // 0x18145c7fb: sub rdx, r8
    rdx = t152;

    // 0x18145c808: add r9, rdx
    r9 = t153;

    // 0x18145c80b: imul r9, r10
    r9 = 0x0;

    // 0x18145c80f: sub rdx, r9
    rdx = v7178;

    // 0x18145c81c: add r10, rdx
    r10 = t154;

    // 0x18145c81f: imul r10, r13
    r10 = 0x0;

    // 0x18145c823: add rax, r11
    rax = t155;

    // 0x18145c826: add rax, rcx
    rax = v7222;

    // 0x18145c829: add rax, rsi
    rax = t156;

    // 0x18145c82c: add rax, rdi
    rax = v7238;

    // 0x18145c82f: add rax, r8
    rax = t157;

    // 0x18145c832: add rax, r9
    rax = v7254;

    // 0x18145c835: add rax, r10
    rax = v7262;

    // 0x18145c842: add rcx, rax
    rcx = t158;

    // 0x18145c845: add rcx, r15
    rcx = t159;

    // 0x18145c84f: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803bdce8: mov rbp, qword ptr [r12 + 0x198]
    rbp = v7007;

    // 0x1803bdcf0: mov rax, qword ptr [r12 + 0x170]
    rax = v6559;

    // 0x1803fb56b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x1803fb570;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee7f = t167;
    *(uint8_t*)0x7fff001fee7e = t168;
    *(uint8_t*)0x7fff001fee7d = t169;
    *(uint8_t*)0x7fff001fee7c = t170;
    *(uint8_t*)0x7fff001fee7b = t171;
    *(uint8_t*)0x7fff001fee7a = t172;
    *(uint8_t*)0x7fff001fee79 = t173;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t174;
    *(uint8_t*)0x7fff001fee26 = t175;
    *(uint8_t*)0x7fff001fee25 = t176;
    *(uint8_t*)0x7fff001fee24 = t177;
    *(uint8_t*)0x7fff001fee23 = t178;
    *(uint8_t*)0x7fff001fee22 = t179;
    *(uint8_t*)0x7fff001fee21 = t180;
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
    *(uint8_t*)0x7fff001feebf = t181;
    *(uint8_t*)0x7fff001feebe = t182;
    *(uint8_t*)0x7fff001feebd = t183;
    *(uint8_t*)0x7fff001feebc = t184;
    *(uint8_t*)0x7fff001feebb = t185;
    *(uint8_t*)0x7fff001feeba = t186;
    *(uint8_t*)0x7fff001feeb9 = t187;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t188;
    *(uint8_t*)0x7fff001feec6 = t189;
    *(uint8_t*)0x7fff001feec5 = t190;
    *(uint8_t*)0x7fff001feec4 = t191;
    *(uint8_t*)0x7fff001feec3 = t192;
    *(uint8_t*)0x7fff001feec2 = t193;
    *(uint8_t*)0x7fff001feec1 = t194;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t195;
    *(uint8_t*)0x7fff001feee6 = t196;
    *(uint8_t*)0x7fff001feee5 = t197;
    *(uint8_t*)0x7fff001feee4 = t198;
    *(uint8_t*)0x7fff001feee3 = t199;
    *(uint8_t*)0x7fff001feee2 = t200;
    *(uint8_t*)0x7fff001feee1 = t201;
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
    *(uint8_t*)0x7fff001feeff = t202;
    *(uint8_t*)0x7fff001feefe = t203;
    *(uint8_t*)0x7fff001feefd = t204;
    *(uint8_t*)0x7fff001feefc = t205;
    *(uint8_t*)0x7fff001feefb = t206;
    *(uint8_t*)0x7fff001feefa = t207;
    *(uint8_t*)0x7fff001feef9 = t208;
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
    *(uint8_t*)0x7fff001fef0f = t209;
    *(uint8_t*)0x7fff001fef0e = t210;
    *(uint8_t*)0x7fff001fef0d = t211;
    *(uint8_t*)0x7fff001fef0c = t212;
    *(uint8_t*)0x7fff001fef0b = t213;
    *(uint8_t*)0x7fff001fef0a = t214;
    *(uint8_t*)0x7fff001fef09 = t215;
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
    *(uint8_t*)0x7fff001fef37 = t216;
    *(uint8_t*)0x7fff001fef36 = t217;
    *(uint8_t*)0x7fff001fef35 = t218;
    *(uint8_t*)0x7fff001fef34 = t219;
    *(uint8_t*)0x7fff001fef33 = t220;
    *(uint8_t*)0x7fff001fef32 = t221;
    *(uint8_t*)0x7fff001fef31 = t222;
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
    *(uint8_t*)0x7fff001fef67 = t223;
    *(uint8_t*)0x7fff001fef66 = t224;
    *(uint8_t*)0x7fff001fef65 = t225;
    *(uint8_t*)0x7fff001fef64 = t226;
    *(uint8_t*)0x7fff001fef63 = t227;
    *(uint8_t*)0x7fff001fef62 = t228;
    *(uint8_t*)0x7fff001fef61 = t229;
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
    *(uint8_t*)0x7fff001fef7f = t230;
    *(uint8_t*)0x7fff001fef7e = t231;
    *(uint8_t*)0x7fff001fef7d = t232;
    *(uint8_t*)0x7fff001fef7c = t233;
    *(uint8_t*)0x7fff001fef7b = t234;
    *(uint8_t*)0x7fff001fef7a = t235;
    *(uint8_t*)0x7fff001fef79 = t236;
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
    *(uint8_t*)0x7fff001fefbf = t237;
    *(uint8_t*)0x7fff001fefbe = t238;
    *(uint8_t*)0x7fff001fefbd = t239;
    *(uint8_t*)0x7fff001fefbc = t240;
    *(uint8_t*)0x7fff001fefbb = t241;
    *(uint8_t*)0x7fff001fefba = t242;
    *(uint8_t*)0x7fff001fefb9 = t243;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803fb57a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180977583: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180977594: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18145b99b: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18145ba2a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145ba2d: adc esi, ecx
    *(bytes<0>*)<sym> = t244;

    // 0x18145baa3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3052;

    // 0x18145baeb: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3139;

    // 0x18145bb35: cmp rbx, rcx
    *(bytes<0>*)<sym> = t245;

    // 0x18145bb3b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3243;

    // 0x18145bb4a: and eax, edx
    *(bytes<0>*)<sym> = t246;

    // 0x18145bb5a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x93a46922399193e3;

    // 0x18145bb6d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x93a46922399193e4;

    // 0x18145bb8d: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xe;
    *(uint8_t*)0x7fff001fed8e = 0xb6;
    *(uint8_t*)0x7fff001fed8d = 0xe5;
    *(uint8_t*)0x7fff001fed8c = 0xb3;
    *(uint8_t*)0x7fff001fed8b = 0x6b;
    *(uint8_t*)0x7fff001fed8a = 0x26;
    *(uint8_t*)0x7fff001fed89 = 0x9c;
    *(uint64_t*)0x7fff001fed88 = v3337;

    // 0x18145bb98: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t247;
    *(uint8_t*)0x7fff001fed46 = t248;
    *(uint8_t*)0x7fff001fed45 = t249;
    *(uint8_t*)0x7fff001fed44 = t250;
    *(uint8_t*)0x7fff001fed43 = t251;
    *(uint8_t*)0x7fff001fed42 = t252;
    *(uint8_t*)0x7fff001fed41 = t253;
    *(uint64_t*)0x7fff001fed40 = v3350;

    // 0x18145bba3: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t254;
    *(uint8_t*)0x7fff001fedee = t255;
    *(uint8_t*)0x7fff001feded = t256;
    *(uint8_t*)0x7fff001fedec = t257;
    *(uint8_t*)0x7fff001fedeb = t258;
    *(uint8_t*)0x7fff001fedea = t259;
    *(uint8_t*)0x7fff001fede9 = t260;
    *(uint64_t*)0x7fff001fede8 = v3363;

    // 0x18145bbab: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3376;

    // 0x18145bbb6: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t261;
    *(uint8_t*)0x7fff001fede6 = t262;
    *(uint8_t*)0x7fff001fede5 = t263;
    *(uint8_t*)0x7fff001fede4 = t264;
    *(uint8_t*)0x7fff001fede3 = t265;
    *(uint8_t*)0x7fff001fede2 = t266;
    *(uint8_t*)0x7fff001fede1 = t267;
    *(uint64_t*)0x7fff001fede0 = v3389;

    // 0x18145bbc1: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t268;
    *(uint8_t*)0x7fff001fedd6 = t269;
    *(uint8_t*)0x7fff001fedd5 = t270;
    *(uint8_t*)0x7fff001fedd4 = t271;
    *(uint8_t*)0x7fff001fedd3 = t272;
    *(uint8_t*)0x7fff001fedd2 = t273;
    *(uint8_t*)0x7fff001fedd1 = t274;
    *(uint64_t*)0x7fff001fedd0 = v3402;

    // 0x18145bbcc: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3415;

    // 0x18145bbda: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t275;
    *(uint8_t*)0x7fff001fed2e = t276;
    *(uint8_t*)0x7fff001fed2d = t277;
    *(uint8_t*)0x7fff001fed2c = t278;
    *(uint8_t*)0x7fff001fed2b = t279;
    *(uint8_t*)0x7fff001fed2a = t280;
    *(uint8_t*)0x7fff001fed29 = t281;
    *(uint64_t*)0x7fff001fed28 = v3428;

    // 0x18145bbe8: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t282;
    *(uint8_t*)0x7fff001fedde = t283;
    *(uint8_t*)0x7fff001feddd = t284;
    *(uint8_t*)0x7fff001feddc = t285;
    *(uint8_t*)0x7fff001feddb = t286;
    *(uint8_t*)0x7fff001fedda = t287;
    *(uint8_t*)0x7fff001fedd9 = t288;
    *(uint64_t*)0x7fff001fedd8 = v3441;

    // 0x18145bbf3: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t289;
    *(uint8_t*)0x7fff001fed06 = t290;
    *(uint8_t*)0x7fff001fed05 = t291;
    *(uint8_t*)0x7fff001fed04 = t292;
    *(uint8_t*)0x7fff001fed03 = t293;
    *(uint8_t*)0x7fff001fed02 = t294;
    *(uint8_t*)0x7fff001fed01 = t295;
    *(uint64_t*)0x7fff001fed00 = v3454;

    // 0x18145bc01: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3467;

    // 0x18145bc0f: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3480;

    // 0x18145bc24: cmp r14, r9
    *(bytes<0>*)<sym> = 0x1858890d5074e8a3;

    // 0x18145bc27: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18145bc38: cmp r14, r9
    *(bytes<0>*)<sym> = 0x1858890d5074e8a4;

    // 0x18145bc51: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x18145bc6d: cmp r10, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145bc86: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3542;

    // 0x18145bc8a: movups xmmword ptr [r10 + rcx], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x18145bcac: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t296;
    *(uint8_t*)0x7fff001feda6 = t297;
    *(uint8_t*)0x7fff001feda5 = t298;
    *(uint8_t*)0x7fff001feda4 = t299;
    *(uint8_t*)0x7fff001feda3 = t300;
    *(uint8_t*)0x7fff001feda2 = t301;
    *(uint8_t*)0x7fff001feda1 = t302;
    *(uint64_t*)0x7fff001feda0 = v3261;

    // 0x18145bcc4: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0xe4;
    *(uint8_t*)0x7fff001fee0e = 0xc9;
    *(uint8_t*)0x7fff001fee0d = 0xb0;
    *(uint8_t*)0x7fff001fee0c = 0xd;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0xdf;
    *(uint8_t*)0x7fff001fee09 = 0xe0;
    *(uint64_t*)0x7fff001fee08 = v2798;

    // 0x18145bcff: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t303;
    *(uint8_t*)0x7fff001fee1e = t304;
    *(uint8_t*)0x7fff001fee1d = t305;
    *(uint8_t*)0x7fff001fee1c = t306;
    *(uint8_t*)0x7fff001fee1b = t307;
    *(uint8_t*)0x7fff001fee1a = t308;
    *(uint8_t*)0x7fff001fee19 = t309;
    *(uint64_t*)0x7fff001fee18 = v3779;

    // 0x18145bd45: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t310;
    *(uint8_t*)0x7fff001fecfe = t311;
    *(uint8_t*)0x7fff001fecfd = t312;
    *(uint8_t*)0x7fff001fecfc = t313;
    *(uint8_t*)0x7fff001fecfb = t314;
    *(uint8_t*)0x7fff001fecfa = t315;
    *(uint8_t*)0x7fff001fecf9 = t316;
    *(uint64_t*)0x7fff001fecf8 = v3867;

    // 0x18145bdf4: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
    *(uint64_t*)0x7fff001fee20 = v4072;

    // 0x18145be1e: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3493;

    // 0x18145be51: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7279806e99d635e4;

    // 0x18145be61: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4200;

    // 0x18145bf42: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x1e;
    *(uint8_t*)0x7fff001fedfe = 0xc0;
    *(uint8_t*)0x7fff001fedfd = 0xfb;
    *(uint8_t*)0x7fff001fedfc = 0x7e;
    *(uint64_t*)0x7fff001fedf8 = v4461;

    // 0x18145bf5d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xa1;
    *(uint8_t*)0x7fff001fed76 = 0x88;
    *(uint8_t*)0x7fff001fed75 = 0xe3;
    *(uint8_t*)0x7fff001fed74 = 0xe8;
    *(uint8_t*)0x7fff001fed73 = 0xe;
    *(uint8_t*)0x7fff001fed72 = 0xbf;
    *(uint8_t*)0x7fff001fed71 = 0x16;
    *(uint64_t*)0x7fff001fed70 = v4501;

    // 0x18145bf79: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4538;

    // 0x18145bfc7: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x18145bfdb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xc8;
    *(uint8_t*)0x7fff001fee06 = 0xa9;
    *(uint8_t*)0x7fff001fee05 = 0xd2;
    *(uint8_t*)0x7fff001fee04 = 0x54;
    *(uint8_t*)0x7fff001fee03 = 0x34;
    *(uint8_t*)0x7fff001fee02 = 0x4e;
    *(uint8_t*)0x7fff001fee01 = 0x29;
    *(uint64_t*)0x7fff001fee00 = v4650;

    // 0x18145bfef: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4674;

    // 0x18145c022: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x65;
    *(uint8_t*)0x7fff001fed1e = 0xb0;
    *(uint8_t*)0x7fff001fed1d = 0x8f;
    *(uint8_t*)0x7fff001fed1c = 0x70;
    *(uint8_t*)0x7fff001fed1b = 0x7b;
    *(uint8_t*)0x7fff001fed1a = 0xe6;
    *(uint8_t*)0x7fff001fed19 = 0x17;
    *(uint64_t*)0x7fff001fed18 = v4745;

    // 0x18145c0cf: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x3a;
    *(uint8_t*)0x7fff001fed4e = 0x13;
    *(uint8_t*)0x7fff001fed4d = 0x34;
    *(uint8_t*)0x7fff001fed4c = 0xeb;
    *(uint8_t*)0x7fff001fed4b = 0x1f;
    *(uint8_t*)0x7fff001fed4a = 0xaf;
    *(uint8_t*)0x7fff001fed49 = 0xe1;
    *(uint64_t*)0x7fff001fed48 = v4942;

    // 0x18145c0f0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xee;
    *(uint8_t*)0x7fff001fed56 = 0xe6;
    *(uint8_t*)0x7fff001fed55 = 0xb7;
    *(uint8_t*)0x7fff001fed54 = 0x98;
    *(uint8_t*)0x7fff001fed53 = 0x56;
    *(uint8_t*)0x7fff001fed52 = 0xbb;
    *(uint8_t*)0x7fff001fed51 = 0xb2;
    *(uint64_t*)0x7fff001fed50 = v4982;

    // 0x18145c10c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t324;
    *(uint8_t*)0x7fff001fedf6 = t325;
    *(uint8_t*)0x7fff001fedf5 = t326;
    *(uint8_t*)0x7fff001fedf4 = t327;
    *(uint8_t*)0x7fff001fedf3 = t328;
    *(uint8_t*)0x7fff001fedf2 = t329;
    *(uint8_t*)0x7fff001fedf1 = t330;
    *(uint64_t*)0x7fff001fedf0 = v5019;

    // 0x18145c124: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5044;

    // 0x18145c17b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xae;
    *(uint8_t*)0x7fff001fed5e = 0xe;
    *(uint8_t*)0x7fff001fed5d = 0x78;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0x3f;
    *(uint8_t*)0x7fff001fed5a = 0xaf;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v5148;

    // 0x18145c1bc: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xd1;
    *(uint8_t*)0x7fff001fed3e = 0x1;
    *(uint8_t*)0x7fff001fed3d = 0xe3;
    *(uint8_t*)0x7fff001fed3c = 0x2;
    *(uint8_t*)0x7fff001fed3b = 0xd8;
    *(uint8_t*)0x7fff001fed3a = 0x33;
    *(uint8_t*)0x7fff001fed39 = 0x4a;
    *(uint64_t*)0x7fff001fed38 = v5228;

    // 0x18145c1ee: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5303;

    // 0x18145c205: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5320;

    // 0x18145c20c: cmp rdx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145c244: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5346;

    // 0x18145c25a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5442;

    // 0x18145c264: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t331;
    *(uint8_t*)0x7fff001fedf6 = t332;
    *(uint8_t*)0x7fff001fedf5 = t333;
    *(uint8_t*)0x7fff001fedf4 = t334;
    *(uint8_t*)0x7fff001fedf3 = t335;
    *(uint8_t*)0x7fff001fedf2 = t336;
    *(uint8_t*)0x7fff001fedf1 = t337;
    *(uint64_t*)0x7fff001fedf0 = v5466;

    // 0x18145c277: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18145c293: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5210;

    // 0x18145c2dd: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t338;
    *(uint8_t*)0x7fff001fee16 = t339;
    *(uint8_t*)0x7fff001fee15 = t340;
    *(uint8_t*)0x7fff001fee14 = t341;
    *(uint8_t*)0x7fff001fee13 = t342;
    *(uint8_t*)0x7fff001fee12 = t343;
    *(uint8_t*)0x7fff001fee11 = t344;
    *(uint64_t*)0x7fff001fee10 = v5618;

    // 0x18145c303: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t345;
    *(uint8_t*)0x7fff001fedee = t346;
    *(uint8_t*)0x7fff001feded = t347;
    *(uint8_t*)0x7fff001fedec = t348;
    *(uint8_t*)0x7fff001fedeb = t349;
    *(uint8_t*)0x7fff001fedea = t350;
    *(uint8_t*)0x7fff001fede9 = t351;
    *(uint64_t*)0x7fff001fede8 = v5672;

    // 0x18145c399: add qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t352;
    *(uint8_t*)0x7fff001fee16 = t353;
    *(uint8_t*)0x7fff001fee15 = t354;
    *(uint8_t*)0x7fff001fee14 = t355;
    *(uint8_t*)0x7fff001fee13 = t356;
    *(uint8_t*)0x7fff001fee12 = t357;
    *(uint8_t*)0x7fff001fee11 = t358;
    *(uint64_t*)0x7fff001fee10 = t132;

    // 0x18145c3c7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t359;
    *(uint8_t*)0x7fff001fedde = t360;
    *(uint8_t*)0x7fff001feddd = t361;
    *(uint8_t*)0x7fff001feddc = t362;
    *(uint8_t*)0x7fff001feddb = t363;
    *(uint8_t*)0x7fff001fedda = t364;
    *(uint8_t*)0x7fff001fedd9 = t365;
    *(uint64_t*)0x7fff001fedd8 = v5905;

    // 0x18145c3df: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t366;
    *(uint8_t*)0x7fff001fede6 = t367;
    *(uint8_t*)0x7fff001fede5 = t368;
    *(uint8_t*)0x7fff001fede4 = t369;
    *(uint8_t*)0x7fff001fede3 = t370;
    *(uint8_t*)0x7fff001fede2 = t371;
    *(uint8_t*)0x7fff001fede1 = t372;
    *(uint64_t*)0x7fff001fede0 = v5949;

    // 0x18145c449: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t373;
    *(uint8_t*)0x7fff001fedd6 = t374;
    *(uint8_t*)0x7fff001fedd5 = t375;
    *(uint8_t*)0x7fff001fedd4 = t376;
    *(uint8_t*)0x7fff001fedd3 = t377;
    *(uint8_t*)0x7fff001fedd2 = t378;
    *(uint8_t*)0x7fff001fedd1 = t379;
    *(uint64_t*)0x7fff001fedd0 = v6071;

    // 0x18145c572: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x1;

    // 0x18145c57d: cmp r14, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145c586: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145c613: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t380;
    *(uint8_t*)0x7fff001fee46 = t381;
    *(uint8_t*)0x7fff001fee45 = t382;
    *(uint8_t*)0x7fff001fee44 = t383;
    *(uint8_t*)0x7fff001fee43 = t384;
    *(uint8_t*)0x7fff001fee42 = t385;
    *(uint8_t*)0x7fff001fee41 = t386;
    *(uint64_t*)0x7fff001fee40 = v6645;

    // 0x18145c61b: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v6658;

    // 0x18145c624: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t394;
    *(uint8_t*)0x7fff001fee7e = t395;
    *(uint8_t*)0x7fff001fee7d = t396;
    *(uint8_t*)0x7fff001fee7c = t397;
    *(uint8_t*)0x7fff001fee7b = t398;
    *(uint8_t*)0x7fff001fee7a = t399;
    *(uint8_t*)0x7fff001fee79 = t400;
    *(uint64_t*)0x7fff001fee78 = v6671;

    // 0x18145c62d: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t401;
    *(uint8_t*)0x7fff001feebe = t402;
    *(uint8_t*)0x7fff001feebd = t403;
    *(uint8_t*)0x7fff001feebc = t404;
    *(uint8_t*)0x7fff001feebb = t405;
    *(uint8_t*)0x7fff001feeba = t406;
    *(uint8_t*)0x7fff001feeb9 = t407;
    *(uint64_t*)0x7fff001feeb8 = v6684;

    // 0x18145c636: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t408;
    *(uint8_t*)0x7fff001feec6 = t409;
    *(uint8_t*)0x7fff001feec5 = t410;
    *(uint8_t*)0x7fff001feec4 = t411;
    *(uint8_t*)0x7fff001feec3 = t412;
    *(uint8_t*)0x7fff001feec2 = t413;
    *(uint8_t*)0x7fff001feec1 = t414;
    *(uint64_t*)0x7fff001feec0 = v6697;

    // 0x18145c63e: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6129;

    // 0x18145c646: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t415;
    *(uint8_t*)0x7fff001fef0e = t416;
    *(uint8_t*)0x7fff001fef0d = t417;
    *(uint8_t*)0x7fff001fef0c = t418;
    *(uint8_t*)0x7fff001fef0b = t419;
    *(uint8_t*)0x7fff001fef0a = t420;
    *(uint8_t*)0x7fff001fef09 = t421;
    *(uint64_t*)0x7fff001fef08 = v6133;

    // 0x18145c64e: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
    *(uint64_t*)0x7fff001fef60 = v6272;

    // 0x18145c656: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6559;

    // 0x18145c67b: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6787;

    // 0x18145c683: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6795;

    // 0x18145c742: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t429;
    *(uint8_t*)0x7fff001fefde = t430;
    *(uint8_t*)0x7fff001fefdd = t431;
    *(uint8_t*)0x7fff001fefdc = t432;
    *(uint8_t*)0x7fff001fefdb = t433;
    *(uint8_t*)0x7fff001fefda = t434;
    *(uint8_t*)0x7fff001fefd9 = t435;
    *(uint64_t*)0x7fff001fefd8 = v7007;

    // 0x18145c765: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x5d;
    *(uint8_t*)0x7fff001fefe6 = 0xef;
    *(uint8_t*)0x7fff001fefe5 = 0x8c;
    *(uint8_t*)0x7fff001fefe4 = 0x97;
    *(uint8_t*)0x7fff001fefe3 = 0x29;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0xb3;
    *(uint64_t*)0x7fff001fefe0 = v7034;

    // 0x18145c785: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xeb;
    *(uint8_t*)0x7fff001fefee = 0x3c;
    *(uint8_t*)0x7fff001fefed = 0xc3;
    *(uint8_t*)0x7fff001fefec = 0x5a;
    *(uint8_t*)0x7fff001fefeb = 0xf3;
    *(uint8_t*)0x7fff001fefea = 0xa4;
    *(uint8_t*)0x7fff001fefe9 = 0xee;
    *(uint64_t*)0x7fff001fefe8 = v7067;
```
