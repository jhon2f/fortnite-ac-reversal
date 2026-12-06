# Devirtualized pseudocode — chain driver_1403d5c4c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d5c4c` |
| seed | `0x2f073c1ed18fdc0c` |
| insns_emulated | `4000` |
| expected_insns | `720` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1924` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 693 |
| raw mem_writes | 7390 |
| stmts after lifting | 8083 |
| constant-only writes before fold | 7308 |
| constant-only writes after fold  | 7308 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 6798 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1926
```

## CSE common sub-expressions

```
    t1 = (v2807 ^ v2980)
    t2 = (v2984 * v2980)
    t3 = (v2995 >> 0x3c)
    t4 = (v3004 >> 0x20)
    t5 = (v3006 >> (zext<64>(extract<7:0>(v2997)) & 0x3f))
    t6 = (v3013 ^ v2991)
    t7 = (v3031 ^ v3029)
    t8 = (v3033 * v3029)
    t9 = (v3044 >> 0x3c)
   t10 = (v3053 >> 0x20)
   t11 = (v3055 >> (zext<64>(extract<7:0>(v3046)) & 0x3f))
   t12 = (v3027 * v2980)
   t13 = (v3062 ^ v3040)
   t14 = (v3073 * v3029)
   t15 = (v3080 ^ v3069)
   t16 = (v3093 ^ v3091)
   t17 = (v3106 * v3091)
   t18 = (v3117 >> 0x3c)
   t19 = (v3126 >> 0x20)
   t20 = (v3128 >> (zext<64>(extract<7:0>(v3119)) & 0x3f))
   t21 = (v3142 ^ v3084)
   t22 = (v3135 ^ v3113)
   t23 = (v3151 * v3091)
   t24 = (v3158 ^ v3069)
   t25 = (v3182 ^ v3175)
   t26 = (v3184 | v3144)
   t27 = concat(extract<63:8>(v3069), ((v3235 == 1) ? 0x1 : 0x0))
   t28 = (v2982 ^ v3239)
   t29 = (v3241 * v3239)
   t30 = (v3252 >> 0x3c)
   t31 = (v3261 >> 0x20)
   t32 = (v3263 >> (zext<64>(extract<7:0>(v3254)) & 0x3f))
   t33 = (v3270 ^ v3248)
   t34 = (v3277 * v3239)
   t35 = concat(extract<63:8>(v3069), 0x0)
   t36 = (v3284 ^ v3162)
   t37 = concat(0x0, ((v3310 == 1) ? 0x1 : 0x0))
   t38 = (v3359 ^ v3357)
   t39 = (v3361 * v3357)
   t40 = (v3372 >> 0x3c)
   t41 = (v3381 >> 0x20)
   t42 = (v3383 >> (zext<64>(extract<7:0>(v3374)) & 0x3f))
   t43 = (v3399 ^ v3397)
   t44 = (v3401 * v3397)
   t45 = (v3412 >> 0x3c)
   t46 = (v3421 >> 0x20)
   t47 = (v3423 >> (zext<64>(extract<7:0>(v3414)) & 0x3f))
   t48 = (v3390 ^ v3368)
   t49 = (v3437 * v3357)
   t50 = (v3430 ^ v3408)
   t51 = (v3448 * v3397)
   t52 = (v3455 ^ v3444)
   t53 = (v3466 ^ v3459)
   t54 = (v3488 ^ v3475)
   t55 = (v3490 * v3475)
   t56 = (v3501 >> 0x3c)
   t57 = (v3510 >> 0x20)
   t58 = (v3512 >> (zext<64>(extract<7:0>(v3503)) & 0x3f))
   t59 = (v3519 ^ v3497)
   t60 = (v3526 * v3475)
   t61 = (v3533 ^ v3444)
   t62 = (v3555 ^ v3537)
   t63 = (v3355 ^ v3564)
   t64 = (v3566 * v3564)
   t65 = (v3577 >> 0x3c)
   t66 = (v3586 >> 0x20)
   t67 = (v3588 >> (zext<64>(extract<7:0>(v3579)) & 0x3f))
   t68 = (v3557 | v3468)
   t69 = (v3595 ^ v3573)
   t70 = (v3609 * v3564)
   t71 = (v3616 ^ v3444)
   t72 = (v3627 ^ v3620)
   t73 = (v3629 | v3602)
   t74 = concat(0x0, ((v3657 == 1) ? 0x1 : 0x0))
   t75 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t76 = (v4049 - v3930)
   t77 = (v4065 + v4057)
   t78 = (v4089 ^ v4087)
   t79 = (v4091 * v4087)
   t80 = (v4102 >> 0x3c)
   t81 = (v4111 >> 0x20)
   t82 = (v4113 >> (zext<64>(extract<7:0>(v4104)) & 0x3f))
   t83 = (v4120 ^ v4098)
   t84 = (v4140 * v4087)
   t85 = (v4153 ^ v4151)
   t86 = (v4155 * v4151)
   t87 = (v4166 >> 0x3c)
   t88 = (v4175 >> 0x20)
   t89 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t90 = (v4193 ^ v4191)
   t91 = (v4195 * v4191)
   t92 = (v4206 >> 0x3c)
   t93 = (v4215 >> 0x20)
   t94 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t95 = (v4184 ^ v4162)
   t96 = (v4231 * v4151)
   t97 = (v4224 ^ v4202)
   t98 = (v4244 * v4191)
   t99 = (v4251 ^ v4147)
  t100 = (v4262 ^ v4255)
  t101 = (v4273 ^ v4271)
  t102 = (v4275 * v4271)
  t103 = (v4286 >> 0x3c)
  t104 = (v4295 >> 0x20)
  t105 = (v4297 >> (zext<64>(extract<7:0>(v4288)) & 0x3f))
  t106 = (v4304 ^ v4282)
  t107 = (v4311 * v4271)
  t108 = (v4318 ^ v4147)
  t109 = (v4329 ^ v4322)
  t110 = (v3928 + v4360)
  t111 = (v4242 ^ v4147)
  t112 = (v4416 + v4398)
  t113 = (v4331 | v4264)
  t114 = concat(0x0, ((v4438 == 1) ? 0x1 : 0x0))
  t115 = (v4444 ^ v4442)
  t116 = (v4446 * v4442)
  t117 = (v4457 >> 0x3c)
  t118 = (v4466 >> 0x20)
  t119 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
  t120 = (v4475 ^ v4453)
  t121 = (v4482 * v4442)
  t122 = (v4489 ^ v4147)
  t123 = concat(0x0, ((v4508 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v4514)
  t125 = (v4418 * v4522)
  t126 = (v4741 - v4713)
  t127 = (v4936 - v4928)
  t128 = (v4946 + v4938)
  t129 = (v4979 ^ v4977)
  t130 = (v4981 * v4977)
  t131 = (v4992 >> 0x3c)
  t132 = (v5001 >> 0x20)
  t133 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
  t134 = (v5010 ^ v4988)
  t135 = (v5017 * v4977)
  t136 = (v5024 ^ v3069)
  t137 = (v5037 - v4969)
  t138 = (v5053 - v4969)
  t139 = (v5071 + v5063)
  t140 = (v5085 ^ v5081)
  t141 = (v5087 * v5081)
  t142 = (v5098 >> 0x3c)
  t143 = (v5107 >> 0x20)
  t144 = (v5109 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
  t145 = (v5116 ^ v5094)
  t146 = (v5123 * v5081)
  t147 = (v5130 ^ v3444)
  t148 = (v5134 - v4969)
  t149 = (v5179 - v5147)
  t150 = (v5201 + v5193)
  t151 = (v5147 + v3813)
  t152 = (v5227 + v5219)
  t153 = (v5262 * v5264)
  t154 = (v5264 - v5083)
  t155 = (v5282 * v5272)
  t156 = (v5270 + v5284)
  t157 = (v3930 - v5288)
  t158 = (v5272 - v5310)
  t159 = (v5266 - v5288)
  t160 = (v5487 - v5485)
  t161 = (v5476 * v5489)
  t162 = (v5497 + v5485)
  t163 = (v5618 * v5620)
  t164 = (v5639 * v5633)
  t165 = (v5641 + v5622)
  t166 = (v5633 * v5616)
  t167 = (v5637 * v5620)
  t168 = (v5653 + v5657)
  t169 = zext<?>(v5669)
  t170 = (v5672 * v5670)
  t171 = (v5674 + v5661)
  t172 = (v5661 + v5670)
  t173 = (v5768 * v5770)
  t174 = (v5776 + v5770)
  t175 = (v5772 + v5776)
  t176 = (v5788 * v5483)
  t177 = (v5796 * v5483)
  t178 = (v5790 * v5778)
  t179 = (v5806 - v5802)
  t180 = (v5780 - v5802)
  t181 = (v5778 - v5830)
  t182 = (v5892 + v5830)
  t183 = (v5918 + v5910)
  t184 = (v5949 - v5947)
  t185 = (v5959 + v5951)
  t186 = (v5981 - v5973)
  t187 = (v5028 - v5995)
  t188 = (v6011 + v6003)
  t189 = (v6033 - v6025)
  t190 = (v6025 + v3813)
  t191 = (v6051 + v6043)
  t192 = (v6086 + v5798)
  t193 = (v6108 + v6100)
  t194 = (v6130 + v6122)
  t195 = (v6152 + v6144)
  t196 = (v6174 + v6166)
  t197 = (v6196 + v6188)
  t198 = (v5792 + v3852)
  t199 = (v6266 + v6258)
  t200 = (v6268 + v5243)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2982)
  t286 = extract<55:48>(v2982)
  t287 = extract<47:40>(v2982)
  t288 = extract<39:32>(v2982)
  t289 = extract<31:24>(v2982)
  t290 = extract<23:16>(v2982)
  t291 = extract<15:8>(v2982)
  t292 = extract<63:56>(v3069)
  t293 = extract<55:48>(v3069)
  t294 = extract<47:40>(v3069)
  t295 = extract<39:32>(v3069)
  t296 = extract<31:24>(v3069)
  t297 = extract<23:16>(v3069)
  t298 = extract<15:8>(v3069)
  t299 = (v3295 - v3302)
  t300 = extract<63:56>(v3355)
  t301 = extract<55:48>(v3355)
  t302 = extract<47:40>(v3355)
  t303 = extract<39:32>(v3355)
  t304 = extract<31:24>(v3355)
  t305 = extract<23:16>(v3355)
  t306 = extract<15:8>(v3355)
  t307 = extract<63:56>(v3444)
  t308 = extract<55:48>(v3444)
  t309 = extract<47:40>(v3444)
  t310 = extract<39:32>(v3444)
  t311 = extract<31:24>(v3444)
  t312 = extract<23:16>(v3444)
  t313 = extract<15:8>(v3444)
  t314 = extract<63:56>(v3786)
  t315 = extract<55:48>(v3786)
  t316 = extract<47:40>(v3786)
  t317 = extract<39:32>(v3786)
  t318 = extract<31:24>(v3786)
  t319 = extract<23:16>(v3786)
  t320 = extract<15:8>(v3786)
  t321 = extract<63:56>(v3826)
  t322 = extract<55:48>(v3826)
  t323 = extract<47:40>(v3826)
  t324 = extract<39:32>(v3826)
  t325 = extract<31:24>(v3826)
  t326 = extract<23:16>(v3826)
  t327 = extract<15:8>(v3826)
  t328 = extract<63:56>(v3839)
  t329 = extract<55:48>(v3839)
  t330 = extract<47:40>(v3839)
  t331 = extract<39:32>(v3839)
  t332 = extract<31:24>(v3839)
  t333 = extract<23:16>(v3839)
  t334 = extract<15:8>(v3839)
  t335 = extract<63:56>(v3878)
  t336 = extract<55:48>(v3878)
  t337 = extract<47:40>(v3878)
  t338 = extract<39:32>(v3878)
  t339 = extract<31:24>(v3878)
  t340 = extract<23:16>(v3878)
  t341 = extract<15:8>(v3878)
  t342 = extract<63:56>(v3891)
  t343 = extract<55:48>(v3891)
  t344 = extract<47:40>(v3891)
  t345 = extract<39:32>(v3891)
  t346 = extract<31:24>(v3891)
  t347 = extract<23:16>(v3891)
  t348 = extract<15:8>(v3891)
  t349 = extract<63:56>(v3904)
  t350 = extract<55:48>(v3904)
  t351 = extract<47:40>(v3904)
  t352 = extract<39:32>(v3904)
  t353 = extract<31:24>(v3904)
  t354 = extract<23:16>(v3904)
  t355 = extract<15:8>(v3904)
  t356 = extract<63:56>(v4379)
  t357 = extract<55:48>(v4379)
  t358 = extract<47:40>(v4379)
  t359 = extract<39:32>(v4379)
  t360 = extract<31:24>(v4379)
  t361 = extract<23:16>(v4379)
  t362 = extract<15:8>(v4379)
  t363 = extract<63:56>(v4398)
  t364 = extract<55:48>(v4398)
  t365 = extract<47:40>(v4398)
  t366 = extract<39:32>(v4398)
  t367 = extract<31:24>(v4398)
  t368 = extract<23:16>(v4398)
  t369 = extract<15:8>(v4398)
  t370 = (v4493 - v4500)
  t371 = (extract<31:0>(v4512) & extract<31:0>(v4440))
  t372 = extract<63:56>(v5243)
  t373 = extract<55:48>(v5243)
  t374 = extract<47:40>(v5243)
  t375 = extract<39:32>(v5243)
  t376 = extract<31:24>(v5243)
  t377 = extract<23:16>(v5243)
  t378 = extract<15:8>(v5243)
  t379 = extract<63:56>(v5408)
  t380 = extract<55:48>(v5408)
  t381 = extract<47:40>(v5408)
  t382 = extract<39:32>(v5408)
  t383 = extract<31:24>(v5408)
  t384 = extract<23:16>(v5408)
  t385 = extract<15:8>(v5408)
  t386 = extract<63:56>(v5501)
  t387 = extract<55:48>(v5501)
  t388 = extract<47:40>(v5501)
  t389 = extract<39:32>(v5501)
  t390 = extract<31:24>(v5501)
  t391 = extract<23:16>(v5501)
  t392 = extract<15:8>(v5501)
  t393 = extract<63:56>(v5603)
  t394 = extract<55:48>(v5603)
  t395 = extract<47:40>(v5603)
  t396 = extract<39:32>(v5603)
  t397 = extract<31:24>(v5603)
  t398 = extract<23:16>(v5603)
  t399 = extract<15:8>(v5603)
  t400 = extract<31:0>(v5620)
  t401 = extract<63:56>(v5718)
  t402 = extract<55:48>(v5718)
  t403 = extract<47:40>(v5718)
  t404 = extract<39:32>(v5718)
  t405 = extract<31:24>(v5718)
  t406 = extract<23:16>(v5718)
  t407 = extract<15:8>(v5718)
  t408 = extract<63:56>(v5753)
  t409 = extract<55:48>(v5753)
  t410 = extract<47:40>(v5753)
  t411 = extract<39:32>(v5753)
  t412 = extract<31:24>(v5753)
  t413 = extract<23:16>(v5753)
  t414 = extract<15:8>(v5753)
  t415 = extract<63:56>(v5928)
  t416 = extract<55:48>(v5928)
  t417 = extract<47:40>(v5928)
  t418 = extract<39:32>(v5928)
  t419 = extract<31:24>(v5928)
  t420 = extract<23:16>(v5928)
  t421 = extract<15:8>(v5928)
  t422 = extract<63:56>(v6067)
  t423 = extract<55:48>(v6067)
  t424 = extract<47:40>(v6067)
  t425 = extract<39:32>(v6067)
  t426 = extract<31:24>(v6067)
  t427 = extract<23:16>(v6067)
  t428 = extract<15:8>(v6067)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14221eca0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14118b1f3: mov rbp, rsp
    rbp = v2770;

    // 0x14118b202: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14118b20e: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14118b216: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14118b249: mov r10, rcx
    r10 = v2858;

    // 0x14118b25d: mov rcx, rdi
    rcx = v2794;

    // 0x14118b2b0: mov rdi, rsi
    rdi = v2807;

    // 0x14118b2b3: xor rsi, rdx
    rsi = t1;

    // 0x14118b2b6: imul rsi, rdx
    rsi = t2;

    // 0x14118b2ba: mov rcx, rsi
    rcx = v2991;

    // 0x14118b2bd: shr rcx, 0x3c
    rcx = t3;

    // 0x14118b2c1: mov r10, rsi
    r10 = v2991;

    // 0x14118b2c4: shr r10, 0x20
    r10 = t4;

    // 0x14118b2c8: shr r10, cl
    r10 = t5;

    // 0x14118b2cb: xor r10, rsi
    r10 = t6;

    // 0x14118b2ce: mov rbx, r10
    rbx = v3020;

    // 0x14118b2db: mov r11, rdi
    r11 = v2982;

    // 0x14118b2de: xor r11, r10
    r11 = t7;

    // 0x14118b2e1: imul r11, r10
    r11 = t8;

    // 0x14118b2e5: mov rcx, r11
    rcx = v3040;

    // 0x14118b2e8: shr rcx, 0x3c
    rcx = t9;

    // 0x14118b2ec: mov rsi, r11
    rsi = v3040;

    // 0x14118b2ef: shr rsi, 0x20
    rsi = t10;

    // 0x14118b2f3: shr rsi, cl
    rsi = t11;

    // 0x14118b2f6: imul rbx, rdx
    rbx = t12;

    // 0x14118b2fa: xor rsi, r11
    rsi = t13;

    // 0x14118b2fd: imul rsi, r10
    rsi = t14;

    // 0x14118b301: xor rsi, rbx
    rsi = t15;

    // 0x14118b30e: mov r10, rdi
    r10 = v2982;

    // 0x14118b318: xor r10, rdx
    r10 = t16;

    // 0x14118b31b: imul r10, rdx
    r10 = t17;

    // 0x14118b31f: mov rcx, r10
    rcx = v3113;

    // 0x14118b322: shr rcx, 0x3c
    rcx = t18;

    // 0x14118b326: mov r11, r10
    r11 = v3113;

    // 0x14118b329: shr r11, 0x20
    r11 = t19;

    // 0x14118b32d: shr r11, cl
    r11 = t20;

    // 0x14118b33a: xor rcx, rsi
    rcx = t21;

    // 0x14118b33d: xor r11, r10
    r11 = t22;

    // 0x14118b340: imul r11, rdx
    r11 = t23;

    // 0x14118b344: mov rdx, rbx
    rdx = v3069;

    // 0x14118b34e: xor r11, rbx
    r11 = t24;

    // 0x14118b35b: xor rsi, r11
    rsi = t25;

    // 0x14118b365: mov r15, r14
    r15 = v3191;

    // 0x14118b36b: sub r15, r9
    r15 = v3195;

    // 0x14118b36e: mov r13, qword ptr [rbp - 0x10]
    r13 = v2967;

    // 0x14118b37e: or rsi, rcx
    rsi = t26;

    // 0x14118b381: sete bl
    rbx = t27;

    // 0x14118b38e: xor rdi, rsi
    rdi = t28;

    // 0x14118b391: imul rdi, rsi
    rdi = t29;

    // 0x14118b395: mov rcx, rdi
    rcx = v3248;

    // 0x14118b398: shr rcx, 0x3c
    rcx = t30;

    // 0x14118b39c: mov r11, rdi
    r11 = v3248;

    // 0x14118b39f: shr r11, 0x20
    r11 = t31;

    // 0x14118b3a3: shr r11, cl
    r11 = t32;

    // 0x14118b3a6: xor r11, rdi
    r11 = t33;

    // 0x14118b3a9: imul r11, rsi
    r11 = t34;

    // 0x14118b3ad: and bl, r13b
    rbx = t35;

    // 0x14118b3b0: xor r11, rdx
    r11 = t36;

    // 0x14118b3c5: sete dil
    rdi = t37;

    // 0x14118b3e6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14118b3f5: mov r10, rdx
    r10 = v3355;

    // 0x14118b3f8: xor r10, rsi
    r10 = t38;

    // 0x14118b3fb: imul r10, rsi
    r10 = t39;

    // 0x14118b3ff: mov rcx, r10
    rcx = v3368;

    // 0x14118b402: shr rcx, 0x3c
    rcx = t40;

    // 0x14118b406: mov r9, r10
    r9 = v3368;

    // 0x14118b409: shr r9, 0x20
    r9 = t41;

    // 0x14118b40d: shr r9, cl
    r9 = t42;

    // 0x14118b41a: mov rax, rdx
    rax = v3355;

    // 0x14118b41d: xor rax, rbx
    rax = t43;

    // 0x14118b420: imul rax, rbx
    rax = t44;

    // 0x14118b424: mov rcx, rax
    rcx = v3408;

    // 0x14118b427: shr rcx, 0x3c
    rcx = t45;

    // 0x14118b42b: mov r13, rax
    r13 = v3408;

    // 0x14118b42e: shr r13, 0x20
    r13 = t46;

    // 0x14118b432: shr r13, cl
    r13 = t47;

    // 0x14118b435: xor r9, r10
    r9 = t48;

    // 0x14118b438: imul r9, rsi
    r9 = t49;

    // 0x14118b43c: xor r13, rax
    r13 = t50;

    // 0x14118b43f: imul r13, rbx
    r13 = t51;

    // 0x14118b443: xor r13, r9
    r13 = t52;

    // 0x14118b450: xor rsi, r13
    rsi = t53;

    // 0x14118b461: mov r10, rdx
    r10 = v3355;

    // 0x14118b464: xor r10, rax
    r10 = t54;

    // 0x14118b467: imul r10, rax
    r10 = t55;

    // 0x14118b46b: mov rcx, r10
    rcx = v3497;

    // 0x14118b46e: shr rcx, 0x3c
    rcx = t56;

    // 0x14118b472: mov rbx, r10
    rbx = v3497;

    // 0x14118b475: shr rbx, 0x20
    rbx = t57;

    // 0x14118b479: shr rbx, cl
    rbx = t58;

    // 0x14118b47c: xor rbx, r10
    rbx = t59;

    // 0x14118b47f: imul rbx, rax
    rbx = t60;

    // 0x14118b483: xor rbx, r9
    rbx = t61;

    // 0x14118b494: xor r10, rbx
    r10 = t62;

    // 0x14118b4a1: xor rdx, rax
    rdx = t63;

    // 0x14118b4a4: imul rdx, rax
    rdx = t64;

    // 0x14118b4a8: mov rcx, rdx
    rcx = v3573;

    // 0x14118b4ab: shr rcx, 0x3c
    rcx = t65;

    // 0x14118b4af: mov r13, rdx
    r13 = v3573;

    // 0x14118b4b2: shr r13, 0x20
    r13 = t66;

    // 0x14118b4b6: shr r13, cl
    r13 = t67;

    // 0x14118b4b9: or r10, rsi
    r10 = t68;

    // 0x14118b4bc: xor r13, rdx
    r13 = t69;

    // 0x14118b4bf: imul r13, rax
    r13 = t70;

    // 0x14118b4c3: xor r13, r9
    r13 = t71;

    // 0x14118b4d0: xor rax, r13
    rax = t72;

    // 0x14118b4db: or rax, r10
    rax = t73;

    // 0x14118b4de: sete sil
    rsi = t74;

    // 0x14118b4f0: mov rcx, r11
    rcx = v3661;

    // 0x14118b4f3: or rcx, rax
    rcx = v3679;

    // 0x14118b4fd: mov rax, rcx
    rax = v3694;

    // 0x14118b500: or rax, rdi
    rax = v3318;

    // 0x14118b515: mov rcx, rax
    rcx = v3714;

    // 0x14118b518: or rcx, r11
    rcx = v3743;

    // 0x14118b52c: imul rax, rcx
    rax = v3770;

    // 0x14118b53d: imul rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14118b54d: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x14118b551: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2921;

    // 0x14118b555: add rax, rcx
    rax = v3801;

    // 0x14118b558: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14118b560: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14118b569: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14118b575: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14118b584: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14118b590: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14118b59f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14118b5ae: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14118b5c1: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14118b5c9: mov r9, qword ptr [r15 + rax]
    r9 = t75;

    // 0x14118b5d7: mov r12, r8
    r12 = v2809;

    // 0x14118b5fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v2858;

    // 0x14118b605: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x14118b609: sub r14, rcx
    r14 = v3976;

    // 0x14118b61f: add rdi, rcx
    rdi = v4012;

    // 0x14118b627: add rdi, rax
    rdi = v4020;

    // 0x14118b63a: sub rax, r9
    rax = t76;

    // 0x14118b647: add rdx, rax
    rdx = t77;

    // 0x14118b64e: add rdx, r9
    rdx = v3930;

    // 0x14118b65b: mov rbx, r9
    rbx = v3930;

    // 0x14118b65e: xor rbx, r8
    rbx = t78;

    // 0x14118b661: imul rbx, r8
    rbx = t79;

    // 0x14118b665: mov rcx, rbx
    rcx = v4098;

    // 0x14118b668: shr rcx, 0x3c
    rcx = t80;

    // 0x14118b66c: mov rax, rbx
    rax = v4098;

    // 0x14118b66f: shr rax, 0x20
    rax = t81;

    // 0x14118b673: shr rax, cl
    rax = t82;

    // 0x14118b684: xor rax, rbx
    rax = t83;

    // 0x14118b687: imul rax, r8
    rax = t84;

    // 0x14118b695: mov rdi, r9
    rdi = v3930;

    // 0x14118b698: xor rdi, rdx
    rdi = t85;

    // 0x14118b69b: imul rdi, rdx
    rdi = t86;

    // 0x14118b69f: mov rcx, rdi
    rcx = v4162;

    // 0x14118b6a2: shr rcx, 0x3c
    rcx = t87;

    // 0x14118b6a6: mov rsi, rdi
    rsi = v4162;

    // 0x14118b6a9: shr rsi, 0x20
    rsi = t88;

    // 0x14118b6ad: shr rsi, cl
    rsi = t89;

    // 0x14118b6ba: mov rbx, r9
    rbx = v3930;

    // 0x14118b6bd: xor rbx, r8
    rbx = t90;

    // 0x14118b6c0: imul rbx, r8
    rbx = t91;

    // 0x14118b6c4: mov rcx, rbx
    rcx = v4202;

    // 0x14118b6c7: shr rcx, 0x3c
    rcx = t92;

    // 0x14118b6cb: mov r15, rbx
    r15 = v4202;

    // 0x14118b6ce: shr r15, 0x20
    r15 = t93;

    // 0x14118b6d2: shr r15, cl
    r15 = t94;

    // 0x14118b6d5: xor rsi, rdi
    rsi = t95;

    // 0x14118b6d8: imul rsi, rdx
    rsi = t96;

    // 0x14118b6dc: mov r13, rsi
    r13 = v4238;

    // 0x14118b6df: xor r15, rbx
    r15 = t97;

    // 0x14118b6e2: imul r15, r8
    r15 = t98;

    // 0x14118b6e6: xor r15, rax
    r15 = t99;

    // 0x14118b6f3: xor rdx, r15
    rdx = t100;

    // 0x14118b700: mov r8, r9
    r8 = v3930;

    // 0x14118b703: xor r8, rdi
    r8 = t101;

    // 0x14118b706: imul r8, rdi
    r8 = t102;

    // 0x14118b70a: mov rcx, r8
    rcx = v4282;

    // 0x14118b70d: shr rcx, 0x3c
    rcx = t103;

    // 0x14118b711: mov rbx, r8
    rbx = v4282;

    // 0x14118b714: shr rbx, 0x20
    rbx = t104;

    // 0x14118b718: shr rbx, cl
    rbx = t105;

    // 0x14118b71b: xor rbx, r8
    rbx = t106;

    // 0x14118b71e: imul rbx, rdi
    rbx = t107;

    // 0x14118b722: xor rbx, rax
    rbx = t108;

    // 0x14118b72f: xor rcx, rbx
    rcx = t109;

    // 0x14118b757: add r10, rdi
    r10 = t110;

    // 0x14118b761: xor r13, rax
    r13 = t111;

    // 0x14118b775: add r10, r13
    r10 = t112;

    // 0x14118b77a: or rcx, rdx
    rcx = t113;

    // 0x14118b77d: sete bl
    rbx = t114;

    // 0x14118b78a: mov r15, r9
    r15 = v3930;

    // 0x14118b78d: xor r15, rdx
    r15 = t115;

    // 0x14118b790: imul r15, rdx
    r15 = t116;

    // 0x14118b794: mov rcx, r15
    rcx = v4453;

    // 0x14118b797: shr rcx, 0x3c
    rcx = t117;

    // 0x14118b79b: mov r8, r15
    r8 = v4453;

    // 0x14118b79e: shr r8, 0x20
    r8 = t118;

    // 0x14118b7a2: shr r8, cl
    r8 = t119;

    // 0x14118b7a5: xor r8, r15
    r8 = t120;

    // 0x14118b7a8: imul r8, rdx
    r8 = t121;

    // 0x14118b7ac: xor r8, rax
    r8 = t122;

    // 0x14118b7c1: sete al
    rax = t123;

    // 0x14118b7c4: and eax, ebx
    rax = t124;

    // 0x14118b7c6: mov r14, rax
    r14 = v4515;

    // 0x14118b7d3: mov rax, qword ptr [rbp - 0x20]
    rax = v3865;

    // 0x14118b7d7: mov r8, rax
    r8 = v4526;

    // 0x14118b7da: xor r8, rdi
    r8 = v4524;

    // 0x14118b7e1: mov rcx, r8
    rcx = v4537;

    // 0x14118b7e8: mov rsi, r8
    rsi = v4537;

    // 0x14118b7f5: mov rbx, rax
    rbx = v4526;

    // 0x14118b802: xor rbx, rdx
    rbx = v4575;

    // 0x14118b809: mov rcx, rbx
    rcx = v4584;

    // 0x14118b810: mov r8, rbx
    r8 = v4584;

    // 0x14118b828: mov rdx, rax
    rdx = v4526;

    // 0x14118b82b: mov r15, rax
    r15 = v4526;

    // 0x14118b838: xor rdx, rdi
    rdx = v4639;

    // 0x14118b83f: mov rcx, rdx
    rcx = v4648;

    // 0x14118b846: mov rbx, rdx
    rbx = v4648;

    // 0x14118b874: imul r10, r14
    r10 = t125;

    // 0x14118b878: mov r13, r14
    r13 = v4522;

    // 0x14118b87e: mov r14, qword ptr [rbp - 0x28]
    r14 = v2858;

    // 0x14118b893: sub rdx, r10
    rdx = t126;

    // 0x14118b8a0: mov rax, r15
    rax = v4637;

    // 0x14118b8ad: xor rax, r8
    rax = v4766;

    // 0x14118b8b4: mov rcx, rax
    rcx = v4775;

    // 0x14118b8bb: mov rdi, rax
    rdi = v4775;

    // 0x14118b8cc: mov rcx, r14
    rcx = v4721;

    // 0x14118b8eb: mov rdi, r15
    rdi = v4637;

    // 0x14118b8f8: xor rdi, rax
    rdi = v4854;

    // 0x14118b8ff: mov rcx, rdi
    rcx = v4863;

    // 0x14118b906: mov r14, rdi
    r14 = v4863;

    // 0x14118b921: add rdx, r10
    rdx = v4713;

    // 0x14118b924: mov rax, r14
    rax = v4910;

    // 0x14118b927: sub rax, rdx
    rax = t127;

    // 0x14118b934: add rdi, rax
    rdi = t128;

    // 0x14118b937: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2967;

    // 0x14118b942: add rdi, rdx
    rdi = v4928;

    // 0x14118b94f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2982;

    // 0x14118b956: xor rdx, rax
    rdx = t129;

    // 0x14118b959: imul rdx, rax
    rdx = t130;

    // 0x14118b95d: mov rcx, rdx
    rcx = v4988;

    // 0x14118b960: shr rcx, 0x3c
    rcx = t131;

    // 0x14118b964: mov r14, rdx
    r14 = v4988;

    // 0x14118b967: shr r14, 0x20
    r14 = t132;

    // 0x14118b96b: shr r14, cl
    r14 = t133;

    // 0x14118b96e: xor r14, rdx
    r14 = t134;

    // 0x14118b971: imul r14, rax
    r14 = t135;

    // 0x14118b975: xor r14, qword ptr [rbp - 0x98]
    r14 = t136;

    // 0x14118b98a: sub rdx, rdi
    rdx = t137;

    // 0x14118b991: mov r12, rax
    r12 = v5035;

    // 0x14118b994: mov rcx, r14
    rcx = v5028;

    // 0x14118b997: sub rcx, rdi
    rcx = t138;

    // 0x14118b99a: sub rcx, rdx
    rcx = v5055;

    // 0x14118b9a7: add rsi, rcx
    rsi = t139;

    // 0x14118b9b4: mov r15, qword ptr [rbp - 0x60]
    r15 = v3355;

    // 0x14118b9b8: mov rax, r15
    rax = v5083;

    // 0x14118b9bb: xor rax, r10
    rax = t140;

    // 0x14118b9be: imul rax, r10
    rax = t141;

    // 0x14118b9c2: mov rcx, rax
    rcx = v5094;

    // 0x14118b9c5: shr rcx, 0x3c
    rcx = t142;

    // 0x14118b9c9: mov rbx, rax
    rbx = v5094;

    // 0x14118b9cc: shr rbx, 0x20
    rbx = t143;

    // 0x14118b9d0: shr rbx, cl
    rbx = t144;

    // 0x14118b9d3: xor rbx, rax
    rbx = t145;

    // 0x14118b9d6: imul rbx, r10
    rbx = t146;

    // 0x14118b9da: xor rbx, qword ptr [rbp - 0x58]
    rbx = t147;

    // 0x14118b9e7: add rax, rdi
    rax = v4969;

    // 0x14118b9ea: sub rbx, rdi
    rbx = t148;

    // 0x14118b9ed: sub rbx, rdx
    rbx = v5155;

    // 0x14118b9f0: sub rbx, rsi
    rbx = v5163;

    // 0x14118b9fd: sub rcx, rax
    rcx = t149;

    // 0x14118ba05: sub rbx, rcx
    rbx = v5171;

    // 0x14118ba12: add rdx, rbx
    rdx = t150;

    // 0x14118ba15: add rax, qword ptr [rbp - 0x30]
    rax = t151;

    // 0x14118ba19: add rax, rcx
    rax = v5211;

    // 0x14118ba26: add r10, rax
    r10 = t152;

    // 0x14118ba29: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3661;

    // 0x14118ba31: add r10, rdx
    r10 = v5229;

    // 0x14118ba42: mov rax, qword ptr [rbp - 0x68]
    rax = v3826;

    // 0x14118ba46: imul rdx, rax
    rdx = t153;

    // 0x14118ba4a: mov rdi, r15
    rdi = v5083;

    // 0x14118ba4d: sub rax, r15
    rax = t154;

    // 0x14118ba50: mov r15, r13
    r15 = v4717;

    // 0x14118ba53: mov rsi, r13
    rsi = v4717;

    // 0x14118ba56: imul rsi, rax
    rsi = t155;

    // 0x14118ba5a: add rdi, rsi
    rdi = t156;

    // 0x14118ba5d: sub r9, rdi
    r9 = t157;

    // 0x14118ba60: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4723;

    // 0x14118ba68: add rsi, r9
    rsi = v5284;

    // 0x14118ba6b: sub rax, rsi
    rax = t158;

    // 0x14118ba6e: sub rdx, rdi
    rdx = t159;

    // 0x14118ba71: sub rdx, r9
    rdx = v5326;

    // 0x14118ba74: add r9, rdi
    r9 = v5288;

    // 0x14118ba77: mov rsi, rax
    rsi = v5318;

    // 0x14118ba7a: mov r13, r8
    r13 = v4892;

    // 0x14118ba81: sub rdx, rsi
    rdx = v5334;

    // 0x14118ba84: sub rax, rsi
    rax = v5318;

    // 0x14118ba87: add r9, rsi
    r9 = v5342;

    // 0x14118ba8a: mov rsi, r12
    rsi = v5051;

    // 0x14118ba91: sub rax, rdx
    rax = v5366;

    // 0x14118ba94: add r9, rdx
    r9 = v5374;

    // 0x14118ba9c: add r9, rax
    r9 = v5396;

    // 0x14118ba9f: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14118baac: mov rax, rcx
    rax = v5304;

    // 0x14118baaf: or rax, rsi
    rax = v5382;

    // 0x14118bab2: mov rdi, rsi
    rdi = v5382;

    // 0x14118bab5: or rax, r8
    rax = v4892;

    // 0x14118bab8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3694;

    // 0x14118babf: or rax, rcx
    rax = v5458;

    // 0x14118bac2: mov r9, qword ptr [rbp - 0x40]
    r9 = v3318;

    // 0x14118bac6: or rax, r9
    rax = v5467;

    // 0x14118bac9: or rax, r15
    rax = v5280;

    // 0x14118bacc: mov r8, r15
    r8 = v5280;

    // 0x14118bacf: mov r10, qword ptr [rbp - 0x88]
    r10 = v3891;

    // 0x14118bad6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3839;

    // 0x14118badd: sub rsi, r10
    rsi = t160;

    // 0x14118bae0: imul rax, rsi
    rax = t161;

    // 0x14118bae4: add rax, r10
    rax = t162;

    // 0x14118baf3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2828;

    // 0x14118bafa: or rsi, rax
    rsi = v5529;

    // 0x14118bafd: or rsi, rdi
    rsi = v5531;

    // 0x14118bb00: mov r15, rdi
    r15 = v5449;

    // 0x14118bb03: or rsi, r13
    rsi = v5538;

    // 0x14118bb06: or rsi, rcx
    rsi = v5547;

    // 0x14118bb0c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x14118bb10: sub rdx, rax
    rdx = v5563;

    // 0x14118bb13: or rsi, r9
    rsi = v5554;

    // 0x14118bb16: imul rsi, rdx
    rsi = v5565;

    // 0x14118bb1a: add rsi, rax
    rsi = v5580;

    // 0x14118bb22: mov rax, qword ptr [rbp - 0xc8]
    rax = v3786;

    // 0x14118bb3f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3878;

    // 0x14118bb46: imul rsi, rcx
    rsi = t163;

    // 0x14118bb4a: or r11, r9
    r11 = v3743;

    // 0x14118bb4d: imul r11, rcx
    r11 = v5620;

    // 0x14118bb5f: imul rax, r11
    rax = t164;

    // 0x14118bb63: add rax, rsi
    rax = t165;

    // 0x14118bb66: imul r11, rdx
    r11 = t166;

    // 0x14118bb6a: imul rdi, rcx
    rdi = t167;

    // 0x14118bb6e: add r11, rdi
    r11 = t168;

    // 0x14118bb71: mov edx, ecx
    rdx = t169;

    // 0x14118bb7d: imul rsi, rdx
    rsi = t170;

    // 0x14118bb81: add rsi, r11
    rsi = t171;

    // 0x14118bb84: add r11, rdx
    r11 = t172;

    // 0x14118bb8c: sub r11, rsi
    r11 = v5686;

    // 0x14118bb8f: add rsi, rax
    rsi = v5645;

    // 0x14118bb96: add rsi, r11
    rsi = v5706;

    // 0x14118bbab: imul rax, qword ptr [rbp - 0xd8]
    rax = v5737;

    // 0x14118bbc0: imul rdx, r10
    rdx = v5485;

    // 0x14118bbd6: mov rax, qword ptr [rbp - 0xe0]
    rax = v3904;

    // 0x14118bbdd: imul rdi, rax
    rdi = t173;

    // 0x14118bbe1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4360;

    // 0x14118bbe5: lea r10, [rcx + rax]
    r10 = t174;

    // 0x14118bbe9: add rdi, rcx
    rdi = t175;

    // 0x14118bbf6: mov rax, r8
    rax = v5483;

    // 0x14118bbf9: imul rdx, r8
    rdx = t176;

    // 0x14118bc07: imul r11, r8
    r11 = t177;

    // 0x14118bc0b: imul rax, r10
    rax = t178;

    // 0x14118bc0f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4379;

    // 0x14118bc16: sub rsi, rax
    rsi = t179;

    // 0x14118bc19: mov r8, qword ptr [rbp - 0x18]
    r8 = v4723;

    // 0x14118bc21: sub rdi, rax
    rdi = t180;

    // 0x14118bc24: add rax, rsi
    rax = v5802;

    // 0x14118bc27: sub rdi, rsi
    rdi = v5822;

    // 0x14118bc2a: sub r10, rax
    r10 = t181;

    // 0x14118bc2d: mov rsi, r10
    rsi = v5846;

    // 0x14118bc34: sub rdi, rsi
    rdi = v5838;

    // 0x14118bc3b: sub r10, rsi
    r10 = v5846;

    // 0x14118bc3e: sub r10, rdi
    r10 = v5872;

    // 0x14118bc46: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4340;

    // 0x14118bc4d: add rcx, rax
    rcx = t182;

    // 0x14118bc50: add rcx, rsi
    rcx = v5894;

    // 0x14118bc53: add rcx, rdi
    rcx = v5902;

    // 0x14118bc60: add rax, rcx
    rax = t183;

    // 0x14118bc63: add rax, r10
    rax = v5920;

    // 0x14118bc6e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4398;

    // 0x14118bc75: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4910;

    // 0x14118bc79: sub rsi, rcx
    rsi = t184;

    // 0x14118bc86: add rax, rsi
    rax = t185;

    // 0x14118bc8d: add rax, rcx
    rax = v5947;

    // 0x14118bc9a: sub rsi, rax
    rsi = t186;

    // 0x14118bca1: add rsi, rax
    rsi = v5973;

    // 0x14118bca4: sub r14, rsi
    r14 = t187;

    // 0x14118bcb1: add rax, r14
    rax = t188;

    // 0x14118bcb8: add rax, rsi
    rax = v5995;

    // 0x14118bcc5: sub rsi, rax
    rsi = t189;

    // 0x14118bcc8: add rax, qword ptr [rbp - 0x30]
    rax = t190;

    // 0x14118bcd6: add rdi, rax
    rdi = t191;

    // 0x14118bcd9: mov r10, qword ptr [rbp - 0x38]
    r10 = v3679;

    // 0x14118bce1: add rdi, rsi
    rdi = v6053;

    // 0x14118bcf6: add rsi, r11
    rsi = t192;

    // 0x14118bcfd: sub r11, rsi
    r11 = v5798;

    // 0x14118bd0a: add rax, r11
    rax = t193;

    // 0x14118bd11: sub r11, rax
    r11 = v6100;

    // 0x14118bd1e: add rdi, r11
    rdi = t194;

    // 0x14118bd25: sub r11, rdi
    r11 = v6122;

    // 0x14118bd32: add r8, r11
    r8 = t195;

    // 0x14118bd39: sub r11, r8
    r11 = v6144;

    // 0x14118bd46: add r9, r11
    r9 = t196;

    // 0x14118bd4d: sub r11, r9
    r11 = v6166;

    // 0x14118bd5a: add r10, r11
    r10 = t197;

    // 0x14118bd61: add rdx, qword ptr [rbp - 0xe8]
    rdx = t198;

    // 0x14118bd68: add rdx, rsi
    rdx = v6210;

    // 0x14118bd6b: add rdx, rax
    rdx = v6218;

    // 0x14118bd6e: add rdx, rdi
    rdx = v6226;

    // 0x14118bd71: add rdx, r8
    rdx = v6234;

    // 0x14118bd74: add rdx, r9
    rdx = v6242;

    // 0x14118bd77: add rdx, r10
    rdx = v6250;

    // 0x14118bd84: add rax, rdx
    rax = t199;

    // 0x14118bd87: add rax, qword ptr [rbp - 0x10]
    rax = t200;

    // 0x14118bd92: pop rbp
    rbp = v2057;

    // 0x14046e28e: mov rsp, r12
    rsp = v5416;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5408;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5501;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5584;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5603;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5718;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5753;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5928;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046e29e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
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
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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

    // 0x1403d5c63: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14221ecb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14221ecc2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14118b1f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14118b20a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x14118b22a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd7f3566e07be858b;

    // 0x14118b230: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2828;

    // 0x14118b243: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd7f3566e07be858c;

    // 0x14118b24c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2858;

    // 0x14118b263: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14118b27b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2921;

    // 0x14118b289: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x88f832ce1ebc9ab5;

    // 0x14118b29c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x88f832ce1ebc9ab6;

    // 0x14118b2a2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x14118b311: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t285;
    *(uint8_t*)0x7fff001fed96 = t286;
    *(uint8_t*)0x7fff001fed95 = t287;
    *(uint8_t*)0x7fff001fed94 = t288;
    *(uint8_t*)0x7fff001fed93 = t289;
    *(uint8_t*)0x7fff001fed92 = t290;
    *(uint8_t*)0x7fff001fed91 = t291;
    *(uint64_t*)0x7fff001fed90 = v2982;

    // 0x14118b347: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t292;
    *(uint8_t*)0x7fff001fed9e = t293;
    *(uint8_t*)0x7fff001fed9d = t294;
    *(uint8_t*)0x7fff001fed9c = t295;
    *(uint8_t*)0x7fff001fed9b = t296;
    *(uint8_t*)0x7fff001fed9a = t297;
    *(uint8_t*)0x7fff001fed99 = t298;
    *(uint64_t*)0x7fff001fed98 = v3069;

    // 0x14118b37b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xbe;

    // 0x14118b3bd: cmp r11, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x14118b3ce: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3318;

    // 0x14118b3df: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4b995fc5444948b4;

    // 0x14118b45d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t300;
    *(uint8_t*)0x7fff001fedd6 = t301;
    *(uint8_t*)0x7fff001fedd5 = t302;
    *(uint8_t*)0x7fff001fedd4 = t303;
    *(uint8_t*)0x7fff001fedd3 = t304;
    *(uint8_t*)0x7fff001fedd2 = t305;
    *(uint8_t*)0x7fff001fedd1 = t306;
    *(uint64_t*)0x7fff001fedd0 = v3355;

    // 0x14118b486: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t307;
    *(uint8_t*)0x7fff001fedde = t308;
    *(uint8_t*)0x7fff001feddd = t309;
    *(uint8_t*)0x7fff001feddc = t310;
    *(uint8_t*)0x7fff001feddb = t311;
    *(uint8_t*)0x7fff001fedda = t312;
    *(uint8_t*)0x7fff001fedd9 = t313;
    *(uint64_t*)0x7fff001fedd8 = v3444;

    // 0x14118b4e5: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3661;

    // 0x14118b4ec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3679;

    // 0x14118b4f6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3694;

    // 0x14118b503: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3714;

    // 0x14118b51b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3752;

    // 0x14118b546: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t314;
    *(uint8_t*)0x7fff001fed6e = t315;
    *(uint8_t*)0x7fff001fed6d = t316;
    *(uint8_t*)0x7fff001fed6c = t317;
    *(uint8_t*)0x7fff001fed6b = t318;
    *(uint8_t*)0x7fff001fed6a = t319;
    *(uint8_t*)0x7fff001fed69 = t320;
    *(uint64_t*)0x7fff001fed68 = v3786;

    // 0x14118b55c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x61;
    *(uint8_t*)0x7fff001fee06 = 0xa;
    *(uint8_t*)0x7fff001fee05 = 0xa9;
    *(uint8_t*)0x7fff001fee04 = 0x33;
    *(uint8_t*)0x7fff001fee03 = 0x50;
    *(uint8_t*)0x7fff001fee02 = 0x3c;
    *(uint8_t*)0x7fff001fee01 = 0x1a;
    *(uint64_t*)0x7fff001fee00 = v3813;

    // 0x14118b565: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v3826;

    // 0x14118b56e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t328;
    *(uint8_t*)0x7fff001feda6 = t329;
    *(uint8_t*)0x7fff001feda5 = t330;
    *(uint8_t*)0x7fff001feda4 = t331;
    *(uint8_t*)0x7fff001feda3 = t332;
    *(uint8_t*)0x7fff001feda2 = t333;
    *(uint8_t*)0x7fff001feda1 = t334;
    *(uint64_t*)0x7fff001feda0 = v3839;

    // 0x14118b57d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3852;

    // 0x14118b58c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3865;

    // 0x14118b598: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t335;
    *(uint8_t*)0x7fff001fed76 = t336;
    *(uint8_t*)0x7fff001fed75 = t337;
    *(uint8_t*)0x7fff001fed74 = t338;
    *(uint8_t*)0x7fff001fed73 = t339;
    *(uint8_t*)0x7fff001fed72 = t340;
    *(uint8_t*)0x7fff001fed71 = t341;
    *(uint64_t*)0x7fff001fed70 = v3878;

    // 0x14118b5a7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t342;
    *(uint8_t*)0x7fff001fedae = t343;
    *(uint8_t*)0x7fff001fedad = t344;
    *(uint8_t*)0x7fff001fedac = t345;
    *(uint8_t*)0x7fff001fedab = t346;
    *(uint8_t*)0x7fff001fedaa = t347;
    *(uint8_t*)0x7fff001feda9 = t348;
    *(uint64_t*)0x7fff001feda8 = v3891;

    // 0x14118b5b6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t349;
    *(uint8_t*)0x7fff001fed56 = t350;
    *(uint8_t*)0x7fff001fed55 = t351;
    *(uint8_t*)0x7fff001fed54 = t352;
    *(uint8_t*)0x7fff001fed53 = t353;
    *(uint8_t*)0x7fff001fed52 = t354;
    *(uint8_t*)0x7fff001fed51 = t355;
    *(uint64_t*)0x7fff001fed50 = v3904;

    // 0x14118b5bd: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14118b680: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v4079;

    // 0x14118b73f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x25;
    *(uint8_t*)0x7fff001fed66 = 0x85;
    *(uint8_t*)0x7fff001fed65 = 0x1a;
    *(uint8_t*)0x7fff001fed64 = 0x43;
    *(uint8_t*)0x7fff001fed63 = 0x42;
    *(uint8_t*)0x7fff001fed62 = 0xb4;
    *(uint8_t*)0x7fff001fed61 = 0xac;
    *(uint64_t*)0x7fff001fed60 = v4340;

    // 0x14118b753: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v4360;

    // 0x14118b75a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t356;
    *(uint8_t*)0x7fff001fed7e = t357;
    *(uint8_t*)0x7fff001fed7d = t358;
    *(uint8_t*)0x7fff001fed7c = t359;
    *(uint8_t*)0x7fff001fed7b = t360;
    *(uint8_t*)0x7fff001fed7a = t361;
    *(uint8_t*)0x7fff001fed79 = t362;
    *(uint64_t*)0x7fff001fed78 = v4379;

    // 0x14118b764: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t363;
    *(uint8_t*)0x7fff001fed8e = t364;
    *(uint8_t*)0x7fff001fed8d = t365;
    *(uint8_t*)0x7fff001fed8c = t366;
    *(uint8_t*)0x7fff001fed8b = t367;
    *(uint8_t*)0x7fff001fed8a = t368;
    *(uint8_t*)0x7fff001fed89 = t369;
    *(uint64_t*)0x7fff001fed88 = v4398;

    // 0x14118b7b9: cmp r8, rax
    *(bytes<0>*)<sym> = t370;

    // 0x14118b7c4: and eax, ebx
    *(bytes<0>*)<sym> = t371;

    // 0x14118b885: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4723;

    // 0x14118b8e1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4b0b5df74355108d;

    // 0x14118b91d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0xa6;
    *(uint8_t*)0x7fff001fee0e = 0x6b;
    *(uint8_t*)0x7fff001fee0d = 0xd7;
    *(uint8_t*)0x7fff001fee0c = 0xe5;
    *(uint8_t*)0x7fff001fee0b = 0x7b;
    *(uint8_t*)0x7fff001fee0a = 0xa5;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint64_t*)0x7fff001fee08 = v4910;

    // 0x14118ba34: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
    *(uint64_t*)0x7fff001fee20 = v5243;

    // 0x14118baa3: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t372;
    *(uint8_t*)0x7fff001fee46 = t373;
    *(uint8_t*)0x7fff001fee45 = t374;
    *(uint8_t*)0x7fff001fee44 = t375;
    *(uint8_t*)0x7fff001fee43 = t376;
    *(uint8_t*)0x7fff001fee42 = t377;
    *(uint8_t*)0x7fff001fee41 = t378;
    *(uint64_t*)0x7fff001fee40 = v5243;

    // 0x14118baa7: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
    *(uint64_t*)0x7fff001fee48 = v5408;

    // 0x14118bae7: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t386;
    *(uint8_t*)0x7fff001fee76 = t387;
    *(uint8_t*)0x7fff001fee75 = t388;
    *(uint8_t*)0x7fff001fee74 = t389;
    *(uint8_t*)0x7fff001fee73 = t390;
    *(uint8_t*)0x7fff001fee72 = t391;
    *(uint8_t*)0x7fff001fee71 = t392;
    *(uint64_t*)0x7fff001fee70 = v5501;

    // 0x14118bb1d: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5584;

    // 0x14118bb29: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t393;
    *(uint8_t*)0x7fff001feece = t394;
    *(uint8_t*)0x7fff001feecd = t395;
    *(uint8_t*)0x7fff001feecc = t396;
    *(uint8_t*)0x7fff001feecb = t397;
    *(uint8_t*)0x7fff001feeca = t398;
    *(uint8_t*)0x7fff001feec9 = t399;
    *(uint64_t*)0x7fff001feec8 = v5603;

    // 0x14118bb71: mov edx, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x14118bb99: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v5718;

    // 0x14118bbc4: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
    *(uint64_t*)0x7fff001fef98 = v5753;

    // 0x14118bc66: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
    *(uint64_t*)0x7fff001fefb0 = v5928;

    // 0x14118bce4: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t422;
    *(uint8_t*)0x7fff001fefde = t423;
    *(uint8_t*)0x7fff001fefdd = t424;
    *(uint8_t*)0x7fff001fefdc = t425;
    *(uint8_t*)0x7fff001fefdb = t426;
    *(uint8_t*)0x7fff001fefda = t427;
    *(uint8_t*)0x7fff001fefd9 = t428;
    *(uint64_t*)0x7fff001fefd8 = v6067;

    // 0x14046e291: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x14046e296;

    // 0x14046e29e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14046e2a2;

    // 0x1924: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
