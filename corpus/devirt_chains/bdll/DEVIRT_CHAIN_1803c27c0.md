# Devirtualized pseudocode — chain bdll_1803c27c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c27c0` |
| seed | `0x481e71fe33df7c55` |
| insns_emulated | `685` |
| expected_insns | `547` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 603 |
| raw mem_writes | 1014 |
| stmts after lifting | 1617 |
| constant-only writes before fold | 948 |
| constant-only writes after fold  | 948 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 458 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3042 + v2933)
    t2 = (v3171 ^ v3169)
    t3 = (v3173 * v3169)
    t4 = (v3184 >> 0x3c)
    t5 = (v3193 >> 0x20)
    t6 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
    t7 = (v3202 ^ v3180)
    t8 = (v3219 * v3169)
    t9 = (v3243 ^ v3241)
   t10 = (v3245 * v3241)
   t11 = (v3256 >> 0x3c)
   t12 = (v3265 >> 0x20)
   t13 = (v3267 >> (zext<64>(extract<7:0>(v3258)) & 0x3f))
   t14 = (v3274 ^ v3252)
   t15 = (v3290 ^ v3288)
   t16 = (v3292 * v3288)
   t17 = (v3303 >> 0x3c)
   t18 = (v3312 >> 0x20)
   t19 = (v3314 >> (zext<64>(extract<7:0>(v3305)) & 0x3f))
   t20 = (v3281 * v3241)
   t21 = (v3321 ^ v3299)
   t22 = (v3332 * v3288)
   t23 = (v3339 ^ v3328)
   t24 = (v3352 ^ v3350)
   t25 = (v3354 * v3350)
   t26 = (v3365 >> 0x3c)
   t27 = (v3374 >> 0x20)
   t28 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t29 = (v3390 ^ v3343)
   t30 = (v3383 ^ v3361)
   t31 = (v3399 * v3350)
   t32 = (v3406 ^ v3328)
   t33 = (v3417 ^ v3410)
   t34 = (v3085 + v3467)
   t35 = (v3524 ^ v3328)
   t36 = (v3544 + v3526)
   t37 = (v3419 | v3392)
   t38 = concat(0x0, ((v3566 == 1) ? 0x1 : 0x0))
   t39 = (v3055 ^ v3570)
   t40 = (v3572 * v3570)
   t41 = (v3583 >> 0x3c)
   t42 = (v3592 >> 0x20)
   t43 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t44 = (v3601 ^ v3579)
   t45 = (v3608 * v3570)
   t46 = (v3615 ^ v3328)
   t47 = concat(0x0, ((v3634 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3640)
   t49 = (v3546 * v3641)
   t50 = (v3876 - v3850)
   t51 = (v4096 - v4088)
   t52 = (v4106 + v4098)
   t53 = (v4120 - v4088)
   t54 = (v4140 ^ v4138)
   t55 = (v4142 * v4138)
   t56 = (v4153 >> 0x3c)
   t57 = (v4162 >> 0x20)
   t58 = (v4164 >> (zext<64>(extract<7:0>(v4155)) & 0x3f))
   t59 = (v4180 ^ v4178)
   t60 = (v4182 * v4178)
   t61 = (v4193 >> 0x3c)
   t62 = (v4202 >> 0x20)
   t63 = (v4204 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
   t64 = (v4171 ^ v4149)
   t65 = (v4218 * v4138)
   t66 = (v4211 ^ v4189)
   t67 = (v4229 * v4178)
   t68 = (v4225 ^ v4236)
   t69 = (v4247 ^ v4240)
   t70 = (v4258 ^ v4256)
   t71 = (v4260 * v4256)
   t72 = (v4271 >> 0x3c)
   t73 = (v4280 >> 0x20)
   t74 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t75 = (v4289 ^ v4267)
   t76 = (v4296 * v4256)
   t77 = (v4303 ^ v4236)
   t78 = (v4314 ^ v4307)
   t79 = (v4316 | v4249)
   t80 = concat(0x42e2c5, ((v4347 == 1) ? 0x1 : 0x0))
   t81 = (v4360 ^ v4358)
   t82 = (v4362 * v4358)
   t83 = (v4373 >> 0x3c)
   t84 = (v4382 >> 0x20)
   t85 = (v4384 >> (zext<64>(extract<7:0>(v4375)) & 0x3f))
   t86 = (v4391 ^ v4369)
   t87 = (v4398 * v4358)
   t88 = (v4405 ^ v4236)
   t89 = concat(0x0, ((v4431 == 1) ? 0x1 : 0x0))
   t90 = (v3993 ^ v4452)
   t91 = (v4454 * v4452)
   t92 = (v4465 >> 0x3c)
   t93 = (v4474 >> 0x20)
   t94 = (v4476 >> (zext<64>(extract<7:0>(v4467)) & 0x3f))
   t95 = (v4483 ^ v4461)
   t96 = (v4499 * v4452)
   t97 = (v4506 ^ v4236)
   t98 = (v4510 - v4088)
   t99 = (v4541 + v4533)
  t100 = (v4088 + v4551)
  t101 = (v4577 + v4569)
  t102 = (v4612 - v4619)
  t103 = (v4629 + v4621)
  t104 = (v4639 * v3641)
  t105 = (v4645 + v4641)
  t106 = (v4669 + v4661)
  t107 = (v4693 + v4685)
  t108 = (v4715 + v4707)
  t109 = (v4792 - v4785)
  t110 = (v4802 + v4794)
  t111 = (v4814 * v4816)
  t112 = (v4822 + v4818)
  t113 = (v4081 - v3526)
  t114 = (v4842 + v4834)
  t115 = (v3467 + v3993)
  t116 = (v5052 - v5054)
  t117 = (v5050 - v5087)
  t118 = (v4922 - v5120)
  t119 = (v5130 + v5122)
  t120 = (v5305 + v2792)
  t121 = (v5315 + v5307)
  t122 = (v5346 * v3641)
  t123 = (v5348 + v2818)
  t124 = (v5392 + v5384)
  t125 = (v5394 + v4591)
  t126 = extract<63:56>(v2059)
  t127 = extract<55:48>(v2059)
  t128 = extract<47:40>(v2059)
  t129 = extract<39:32>(v2059)
  t130 = extract<31:24>(v2059)
  t131 = extract<23:16>(v2059)
  t132 = extract<15:8>(v2059)
  t133 = extract<63:56>(v2050)
  t134 = extract<55:48>(v2050)
  t135 = extract<47:40>(v2050)
  t136 = extract<39:32>(v2050)
  t137 = extract<31:24>(v2050)
  t138 = extract<23:16>(v2050)
  t139 = extract<15:8>(v2050)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2049)
  t155 = extract<55:48>(v2049)
  t156 = extract<47:40>(v2049)
  t157 = extract<39:32>(v2049)
  t158 = extract<31:24>(v2049)
  t159 = extract<23:16>(v2049)
  t160 = extract<15:8>(v2049)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2247)
  t183 = extract<55:48>(v2247)
  t184 = extract<47:40>(v2247)
  t185 = extract<39:32>(v2247)
  t186 = extract<31:24>(v2247)
  t187 = extract<23:16>(v2247)
  t188 = extract<15:8>(v2247)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2053)
  t197 = extract<55:48>(v2053)
  t198 = extract<47:40>(v2053)
  t199 = extract<39:32>(v2053)
  t200 = extract<31:24>(v2053)
  t201 = extract<23:16>(v2053)
  t202 = extract<15:8>(v2053)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2805)
  t211 = extract<55:48>(v2805)
  t212 = extract<47:40>(v2805)
  t213 = extract<39:32>(v2805)
  t214 = extract<31:24>(v2805)
  t215 = extract<23:16>(v2805)
  t216 = extract<15:8>(v2805)
  t217 = extract<63:56>(v2820)
  t218 = extract<55:48>(v2820)
  t219 = extract<47:40>(v2820)
  t220 = extract<39:32>(v2820)
  t221 = extract<31:24>(v2820)
  t222 = extract<23:16>(v2820)
  t223 = extract<15:8>(v2820)
  t224 = extract<63:56>(v2933)
  t225 = extract<55:48>(v2933)
  t226 = extract<47:40>(v2933)
  t227 = extract<39:32>(v2933)
  t228 = extract<31:24>(v2933)
  t229 = extract<23:16>(v2933)
  t230 = extract<15:8>(v2933)
  t231 = extract<63:56>(v2959)
  t232 = extract<55:48>(v2959)
  t233 = extract<47:40>(v2959)
  t234 = extract<39:32>(v2959)
  t235 = extract<31:24>(v2959)
  t236 = extract<23:16>(v2959)
  t237 = extract<15:8>(v2959)
  t238 = extract<63:56>(v3016)
  t239 = extract<55:48>(v3016)
  t240 = extract<47:40>(v3016)
  t241 = extract<39:32>(v3016)
  t242 = extract<31:24>(v3016)
  t243 = extract<23:16>(v3016)
  t244 = extract<15:8>(v3016)
  t245 = extract<63:56>(v3029)
  t246 = extract<55:48>(v3029)
  t247 = extract<47:40>(v3029)
  t248 = extract<39:32>(v3029)
  t249 = extract<31:24>(v3029)
  t250 = extract<23:16>(v3029)
  t251 = extract<15:8>(v3029)
  t252 = extract<63:56>(v3083)
  t253 = extract<55:48>(v3083)
  t254 = extract<47:40>(v3083)
  t255 = extract<39:32>(v3083)
  t256 = extract<31:24>(v3083)
  t257 = extract<23:16>(v3083)
  t258 = extract<15:8>(v3083)
  t259 = extract<63:56>(v3226)
  t260 = extract<55:48>(v3226)
  t261 = extract<47:40>(v3226)
  t262 = extract<39:32>(v3226)
  t263 = extract<31:24>(v3226)
  t264 = extract<23:16>(v3226)
  t265 = extract<15:8>(v3226)
  t266 = extract<63:56>(v3486)
  t267 = extract<55:48>(v3486)
  t268 = extract<47:40>(v3486)
  t269 = extract<39:32>(v3486)
  t270 = extract<31:24>(v3486)
  t271 = extract<23:16>(v3486)
  t272 = extract<15:8>(v3486)
  t273 = extract<63:56>(v3526)
  t274 = extract<55:48>(v3526)
  t275 = extract<47:40>(v3526)
  t276 = extract<39:32>(v3526)
  t277 = extract<31:24>(v3526)
  t278 = extract<23:16>(v3526)
  t279 = extract<15:8>(v3526)
  t280 = (v3619 - v3626)
  t281 = (extract<31:0>(v3638) & extract<31:0>(v3568))
  t282 = extract<63:56>(v3641)
  t283 = extract<55:48>(v3641)
  t284 = extract<47:40>(v3641)
  t285 = extract<39:32>(v3641)
  t286 = extract<31:24>(v3640)
  t287 = extract<23:16>(v3640)
  t288 = extract<15:8>(v3640)
  t289 = extract<63:56>(v3980)
  t290 = extract<55:48>(v3980)
  t291 = extract<47:40>(v3980)
  t292 = extract<39:32>(v3980)
  t293 = extract<31:24>(v3980)
  t294 = extract<23:16>(v3980)
  t295 = extract<15:8>(v3980)
  t296 = (v4409 - v4416)
  t297 = extract<63:56>((v3467 + v3993))
  t298 = extract<55:48>((v3467 + v3993))
  t299 = extract<47:40>((v3467 + v3993))
  t300 = extract<39:32>((v3467 + v3993))
  t301 = extract<31:24>((v3467 + v3993))
  t302 = extract<23:16>((v3467 + v3993))
  t303 = extract<15:8>((v3467 + v3993))
  t304 = extract<63:56>(v4591)
  t305 = extract<55:48>(v4591)
  t306 = extract<47:40>(v4591)
  t307 = extract<39:32>(v4591)
  t308 = extract<31:24>(v4591)
  t309 = extract<23:16>(v4591)
  t310 = extract<15:8>(v4591)
  t311 = extract<63:56>(v4751)
  t312 = extract<55:48>(v4751)
  t313 = extract<47:40>(v4751)
  t314 = extract<39:32>(v4751)
  t315 = extract<31:24>(v4751)
  t316 = extract<23:16>(v4751)
  t317 = extract<15:8>(v4751)
  t318 = extract<63:56>(v5068)
  t319 = extract<55:48>(v5068)
  t320 = extract<47:40>(v5068)
  t321 = extract<39:32>(v5068)
  t322 = extract<31:24>(v5068)
  t323 = extract<23:16>(v5068)
  t324 = extract<15:8>(v5068)
  t325 = extract<63:56>(v5101)
  t326 = extract<55:48>(v5101)
  t327 = extract<47:40>(v5101)
  t328 = extract<39:32>(v5101)
  t329 = extract<31:24>(v5101)
  t330 = extract<23:16>(v5101)
  t331 = extract<15:8>(v5101)
  t332 = extract<63:56>(v5144)
  t333 = extract<55:48>(v5144)
  t334 = extract<47:40>(v5144)
  t335 = extract<39:32>(v5144)
  t336 = extract<31:24>(v5144)
  t337 = extract<23:16>(v5144)
  t338 = extract<15:8>(v5144)
  t339 = extract<63:56>(v5325)
  t340 = extract<55:48>(v5325)
  t341 = extract<47:40>(v5325)
  t342 = extract<39:32>(v5325)
  t343 = extract<31:24>(v5325)
  t344 = extract<23:16>(v5325)
  t345 = extract<15:8>(v5325)
  t346 = extract<63:56>(v5458)
  t347 = extract<55:48>(v5458)
  t348 = extract<47:40>(v5458)
  t349 = extract<39:32>(v5458)
  t350 = extract<31:24>(v5458)
  t351 = extract<23:16>(v5458)
  t352 = extract<15:8>(v5458)
  t353 = extract<63:56>(v5462)
  t354 = extract<55:48>(v5462)
  t355 = extract<47:40>(v5462)
  t356 = extract<39:32>(v5462)
  t357 = extract<31:24>(v5462)
  t358 = extract<23:16>(v5462)
  t359 = extract<15:8>(v5462)
  t360 = extract<63:56>(v5478)
  t361 = extract<55:48>(v5478)
  t362 = extract<47:40>(v5478)
  t363 = extract<39:32>(v5478)
  t364 = extract<31:24>(v5478)
  t365 = extract<23:16>(v5478)
  t366 = extract<15:8>(v5478)
  t367 = extract<63:56>(v5436)
  t368 = extract<55:48>(v5436)
  t369 = extract<47:40>(v5436)
  t370 = extract<39:32>(v5436)
  t371 = extract<31:24>(v5436)
  t372 = extract<23:16>(v5436)
  t373 = extract<15:8>(v5436)
  t374 = extract<63:56>(v5470)
  t375 = extract<55:48>(v5470)
  t376 = extract<47:40>(v5470)
  t377 = extract<39:32>(v5470)
  t378 = extract<31:24>(v5470)
  t379 = extract<23:16>(v5470)
  t380 = extract<15:8>(v5470)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180eb8c51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808fae42: mov rbp, rsp
    rbp = v2770;

    // 0x1808fae4c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808fae54: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808fae60: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1808fae65: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1808fae71: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1808faec6: mov rsi, rax
    rsi = v2901;

    // 0x1808faec9: mov r10, rax
    r10 = v2901;

    // 0x1808faedf: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1808faef1: imul rdi, rdx
    rdi = v2925;

    // 0x1808faef5: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1808faf26: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1808faf35: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1808faf50: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1808faf58: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1808faf73: lea rsi, [rdi + rax]
    rsi = t1;

    // 0x1808faf77: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1808faf8d: mov rcx, r8
    rcx = v2818;

    // 0x1808faf90: mov r14, r8
    r14 = v2818;

    // 0x1808fafa7: mov rsi, r9
    rsi = v2833;

    // 0x1808fafd7: mov r9, rdx
    r9 = v3055;

    // 0x1808fafda: xor r9, r8
    r9 = t2;

    // 0x1808fafdd: imul r9, r8
    r9 = t3;

    // 0x1808fafe1: mov rcx, r9
    rcx = v3180;

    // 0x1808fafe4: shr rcx, 0x3c
    rcx = t4;

    // 0x1808fafe8: mov r10, r9
    r10 = v3180;

    // 0x1808fafeb: shr r10, 0x20
    r10 = t5;

    // 0x1808fafef: shr r10, cl
    r10 = t6;

    // 0x1808fafff: xor r10, r9
    r10 = t7;

    // 0x1808fb002: imul r10, r8
    r10 = t8;

    // 0x1808fb014: mov r9, rdx
    r9 = v3055;

    // 0x1808fb017: xor r9, rdi
    r9 = t9;

    // 0x1808fb01a: imul r9, rdi
    r9 = t10;

    // 0x1808fb01e: mov rcx, r9
    rcx = v3252;

    // 0x1808fb021: shr rcx, 0x3c
    rcx = t11;

    // 0x1808fb025: mov r8, r9
    r8 = v3252;

    // 0x1808fb028: shr r8, 0x20
    r8 = t12;

    // 0x1808fb02c: shr r8, cl
    r8 = t13;

    // 0x1808fb02f: xor r8, r9
    r8 = t14;

    // 0x1808fb03c: mov rbx, rdx
    rbx = v3055;

    // 0x1808fb03f: xor rbx, r10
    rbx = t15;

    // 0x1808fb042: imul rbx, r10
    rbx = t16;

    // 0x1808fb046: mov rcx, rbx
    rcx = v3299;

    // 0x1808fb049: shr rcx, 0x3c
    rcx = t17;

    // 0x1808fb04d: mov r9, rbx
    r9 = v3299;

    // 0x1808fb050: shr r9, 0x20
    r9 = t18;

    // 0x1808fb054: shr r9, cl
    r9 = t19;

    // 0x1808fb057: imul r8, rdi
    r8 = t20;

    // 0x1808fb05b: xor r9, rbx
    r9 = t21;

    // 0x1808fb05e: imul r9, r10
    r9 = t22;

    // 0x1808fb062: xor r9, r8
    r9 = t23;

    // 0x1808fb06f: mov r10, rdx
    r10 = v3055;

    // 0x1808fb072: xor r10, rdi
    r10 = t24;

    // 0x1808fb075: imul r10, rdi
    r10 = t25;

    // 0x1808fb079: mov rcx, r10
    rcx = v3361;

    // 0x1808fb07c: shr rcx, 0x3c
    rcx = t26;

    // 0x1808fb080: mov rbx, r10
    rbx = v3361;

    // 0x1808fb083: shr rbx, 0x20
    rbx = t27;

    // 0x1808fb087: shr rbx, cl
    rbx = t28;

    // 0x1808fb094: xor rcx, r9
    rcx = t29;

    // 0x1808fb097: xor rbx, r10
    rbx = t30;

    // 0x1808fb09a: imul rbx, rdi
    rbx = t31;

    // 0x1808fb09e: xor rbx, r8
    rbx = t32;

    // 0x1808fb0ab: xor r9, rbx
    r9 = t33;

    // 0x1808fb0d7: add rax, rdi
    rax = t34;

    // 0x1808fb0ea: mov r15, qword ptr [rbp - 8]
    r15 = v3226;

    // 0x1808fb0ee: xor r15, r8
    r15 = t35;

    // 0x1808fb0ff: add rdi, r15
    rdi = t36;

    // 0x1808fb104: or r9, rcx
    r9 = t37;

    // 0x1808fb107: sete bl
    rbx = t38;

    // 0x1808fb114: xor rdx, r9
    rdx = t39;

    // 0x1808fb117: imul rdx, r9
    rdx = t40;

    // 0x1808fb11b: mov rcx, rdx
    rcx = v3579;

    // 0x1808fb11e: shr rcx, 0x3c
    rcx = t41;

    // 0x1808fb122: mov r10, rdx
    r10 = v3579;

    // 0x1808fb125: shr r10, 0x20
    r10 = t42;

    // 0x1808fb129: shr r10, cl
    r10 = t43;

    // 0x1808fb12c: xor r10, rdx
    r10 = t44;

    // 0x1808fb12f: imul r10, r9
    r10 = t45;

    // 0x1808fb133: xor r10, r8
    r10 = t46;

    // 0x1808fb148: sete al
    rax = t47;

    // 0x1808fb14b: and eax, ebx
    rax = t48;

    // 0x1808fb15b: mov r14, qword ptr [rbp - 0x38]
    r14 = v3057;

    // 0x1808fb15f: mov r9, r14
    r9 = v3661;

    // 0x1808fb162: xor r9, rdx
    r9 = v3659;

    // 0x1808fb169: mov rcx, r9
    rcx = v3672;

    // 0x1808fb170: mov r8, r9
    r8 = v3672;

    // 0x1808fb184: mov rbx, r14
    rbx = v3661;

    // 0x1808fb187: mov r15, r14
    r15 = v3661;

    // 0x1808fb18a: xor rbx, r10
    rbx = v3701;

    // 0x1808fb191: mov rcx, rbx
    rcx = v3714;

    // 0x1808fb198: mov r14, rbx
    r14 = v3714;

    // 0x1808fb1ca: mov r14, r15
    r14 = v3705;

    // 0x1808fb1cd: mov r10, r15
    r10 = v3705;

    // 0x1808fb1d0: xor r10, rdx
    r10 = v3781;

    // 0x1808fb1d7: mov rcx, r10
    rcx = v3794;

    // 0x1808fb1de: mov rbx, r10
    rbx = v3794;

    // 0x1808fb1ff: imul rdi, rax
    rdi = t49;

    // 0x1808fb21a: sub rdx, rdi
    rdx = t50;

    // 0x1808fb231: mov r10, r14
    r10 = v3783;

    // 0x1808fb234: mov rsi, r14
    rsi = v3783;

    // 0x1808fb237: xor r10, r9
    r10 = v3899;

    // 0x1808fb23e: mov rcx, r10
    rcx = v3912;

    // 0x1808fb245: mov r14, r10
    r14 = v3912;

    // 0x1808fb273: mov rax, qword ptr [r11 + rcx]
    rax = v3083;

    // 0x1808fb27b: mov r15, qword ptr [r13 + rcx]
    r15 = v3083;

    // 0x1808fb28e: mov r9, rcx
    r9 = v4001;

    // 0x1808fb29f: xor rsi, rax
    rsi = v4021;

    // 0x1808fb2a6: mov rcx, rsi
    rcx = v4030;

    // 0x1808fb2b1: mov r12, rsi
    r12 = v4030;

    // 0x1808fb2c5: add rdx, rdi
    rdx = v3850;

    // 0x1808fb2c8: mov rax, r12
    rax = v4081;

    // 0x1808fb2cb: sub rax, rdx
    rax = t51;

    // 0x1808fb2d8: add rdi, rax
    rdi = t52;

    // 0x1808fb2e9: sub r8, rdx
    r8 = t53;

    // 0x1808fb2ec: sub r8, rdi
    r8 = v4122;

    // 0x1808fb2f9: mov r10, r15
    r10 = v3993;

    // 0x1808fb2fc: xor r10, r13
    r10 = t54;

    // 0x1808fb2ff: imul r10, r13
    r10 = t55;

    // 0x1808fb303: mov rcx, r10
    rcx = v4149;

    // 0x1808fb306: shr rcx, 0x3c
    rcx = t56;

    // 0x1808fb30a: mov rbx, r10
    rbx = v4149;

    // 0x1808fb30d: shr rbx, 0x20
    rbx = t57;

    // 0x1808fb311: shr rbx, cl
    rbx = t58;

    // 0x1808fb31e: mov r9, r15
    r9 = v3993;

    // 0x1808fb321: xor r9, r14
    r9 = t59;

    // 0x1808fb324: imul r9, r14
    r9 = t60;

    // 0x1808fb328: mov rcx, r9
    rcx = v4189;

    // 0x1808fb32b: shr rcx, 0x3c
    rcx = t61;

    // 0x1808fb32f: mov rax, r9
    rax = v4189;

    // 0x1808fb332: shr rax, 0x20
    rax = t62;

    // 0x1808fb336: shr rax, cl
    rax = t63;

    // 0x1808fb339: xor rbx, r10
    rbx = t64;

    // 0x1808fb33c: imul rbx, r13
    rbx = t65;

    // 0x1808fb340: xor rax, r9
    rax = t66;

    // 0x1808fb343: imul rax, r14
    rax = t67;

    // 0x1808fb347: xor rbx, rax
    rbx = t68;

    // 0x1808fb354: xor r10, rbx
    r10 = t69;

    // 0x1808fb361: mov rbx, r15
    rbx = v3993;

    // 0x1808fb364: xor rbx, r9
    rbx = t70;

    // 0x1808fb367: imul rbx, r9
    rbx = t71;

    // 0x1808fb36b: mov rcx, rbx
    rcx = v4267;

    // 0x1808fb36e: shr rcx, 0x3c
    rcx = t72;

    // 0x1808fb372: mov r14, rbx
    r14 = v4267;

    // 0x1808fb375: shr r14, 0x20
    r14 = t73;

    // 0x1808fb379: shr r14, cl
    r14 = t74;

    // 0x1808fb37c: xor r14, rbx
    r14 = t75;

    // 0x1808fb37f: imul r14, r9
    r14 = t76;

    // 0x1808fb383: xor r14, rax
    r14 = t77;

    // 0x1808fb390: xor rcx, r14
    rcx = t78;

    // 0x1808fb393: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3125;

    // 0x1808fb399: mov r9, qword ptr [rbp - 0x10]
    r9 = v2861;

    // 0x1808fb3a8: or rcx, r10
    rcx = t79;

    // 0x1808fb3ab: sete bl
    rbx = t80;

    // 0x1808fb3bb: mov r10, r15
    r10 = v3993;

    // 0x1808fb3be: xor r10, r9
    r10 = t81;

    // 0x1808fb3c1: imul r10, r9
    r10 = t82;

    // 0x1808fb3c5: mov rcx, r10
    rcx = v4369;

    // 0x1808fb3c8: shr rcx, 0x3c
    rcx = t83;

    // 0x1808fb3cc: mov r14, r10
    r14 = v4369;

    // 0x1808fb3cf: shr r14, 0x20
    r14 = t84;

    // 0x1808fb3d3: shr r14, cl
    r14 = t85;

    // 0x1808fb3d6: xor r14, r10
    r14 = t86;

    // 0x1808fb3d9: imul r14, r9
    r14 = t87;

    // 0x1808fb3dd: xor r14, rax
    r14 = t88;

    // 0x1808fb3f0: sete r11b
    r11 = t89;

    // 0x1808fb402: xor r15, r9
    r15 = t90;

    // 0x1808fb405: imul r15, r9
    r15 = t91;

    // 0x1808fb409: mov rcx, r15
    rcx = v4461;

    // 0x1808fb40c: shr rcx, 0x3c
    rcx = t92;

    // 0x1808fb410: mov r10, r15
    r10 = v4461;

    // 0x1808fb413: shr r10, 0x20
    r10 = t93;

    // 0x1808fb417: shr r10, cl
    r10 = t94;

    // 0x1808fb420: xor r10, r15
    r10 = t95;

    // 0x1808fb423: imul r10, r9
    r10 = t96;

    // 0x1808fb427: xor r10, rax
    r10 = t97;

    // 0x1808fb42a: sub r10, rdx
    r10 = t98;

    // 0x1808fb42d: sub r10, rdi
    r10 = v4517;

    // 0x1808fb430: sub r10, r8
    r10 = v4525;

    // 0x1808fb43d: add rax, r10
    rax = t99;

    // 0x1808fb440: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2792;

    // 0x1808fb444: add rdx, rbx
    rdx = t100;

    // 0x1808fb447: add rdx, rdi
    rdx = v4553;

    // 0x1808fb44a: add rdx, r8
    rdx = v4561;

    // 0x1808fb457: add rdi, rdx
    rdi = t101;

    // 0x1808fb45e: add rdi, rax
    rdi = v4579;

    // 0x1808fb472: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x1808fb479: sub rcx, rdx
    rcx = t102;

    // 0x1808fb486: add rax, rcx
    rax = t103;

    // 0x1808fb493: imul rcx, qword ptr [rbp - 0x40]
    rcx = t104;

    // 0x1808fb4a2: add r14, rcx
    r14 = t105;

    // 0x1808fb4a5: mov r8, qword ptr [rbp - 0x70]
    r8 = v3858;

    // 0x1808fb4ad: sub rcx, r14
    rcx = v4641;

    // 0x1808fb4ba: add r10, rcx
    r10 = t106;

    // 0x1808fb4bd: mov r15, qword ptr [rbp - 0x68]
    r15 = v4001;

    // 0x1808fb4c5: sub rcx, r10
    rcx = v4661;

    // 0x1808fb4d2: add r9, rcx
    r9 = t107;

    // 0x1808fb4d9: sub rcx, r9
    rcx = v4685;

    // 0x1808fb4e6: add rsi, rcx
    rsi = t108;

    // 0x1808fb4f1: or r11, r13
    r11 = v4336;

    // 0x1808fb4f8: add rax, rdx
    rax = v4619;

    // 0x1808fb4fb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x1808fb514: mov rax, qword ptr [rbp - 0xb8]
    rax = v2820;

    // 0x1808fb51b: sub rax, rsi
    rax = t109;

    // 0x1808fb528: add rdx, rax
    rdx = t110;

    // 0x1808fb539: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2933;

    // 0x1808fb53d: imul rax, rcx
    rax = t111;

    // 0x1808fb546: add r13, rax
    r13 = t112;

    // 0x1808fb549: sub r12, qword ptr [rbp - 8]
    r12 = t113;

    // 0x1808fb557: add rdi, r12
    rdi = t114;

    // 0x1808fb55e: sub rcx, r13
    rcx = v4816;

    // 0x1808fb584: sub rbx, r12
    rbx = v4893;

    // 0x1808fb58f: or r15, r8
    r15 = v4655;

    // 0x1808fb596: mov r8, qword ptr [rbp - 0x98]
    r8 = v2997;

    // 0x1808fb59d: mov rax, r8
    rax = v4922;

    // 0x1808fb5a3: sub rax, rdx
    rax = v4926;

    // 0x1808fb5b3: add rdx, rsi
    rdx = v4785;

    // 0x1808fb5c7: add rax, rcx
    rax = v4962;

    // 0x1808fb5ca: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2673;

    // 0x1808fb5d7: mov rcx, qword ptr [rbp - 0x48]
    rcx = t115;

    // 0x1808fb5db: sub rcx, r15
    rcx = v4999;

    // 0x1808fb5de: add r15, qword ptr [rbp - 0x80]
    r15 = v3446;

    // 0x1808fb5f3: add rax, rcx
    rax = v5019;

    // 0x1808fb5fd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3980;

    // 0x1808fb601: mov rax, rdx
    rax = v5050;

    // 0x1808fb604: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2959;

    // 0x1808fb60b: sub rax, rcx
    rax = t116;

    // 0x1808fb612: add rax, rcx
    rax = v5054;

    // 0x1808fb61c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3016;

    // 0x1808fb623: sub rdx, rax
    rdx = t117;

    // 0x1808fb62a: add rdx, rax
    rdx = v5087;

    // 0x1808fb634: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3029;

    // 0x1808fb63b: sub r8, rcx
    r8 = t118;

    // 0x1808fb648: add rax, r8
    rax = t119;

    // 0x1808fb64f: add rax, rcx
    rax = v5120;

    // 0x1808fb659: mov rax, qword ptr [rbp - 0x20]
    rax = v4864;

    // 0x1808fb65d: add rax, r13
    rax = v4852;

    // 0x1808fb660: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3042;

    // 0x1808fb664: add rcx, rax
    rcx = v5173;

    // 0x1808fb66e: add rax, rcx
    rax = v5175;

    // 0x1808fb682: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3057;

    // 0x1808fb68e: add rax, rcx
    rax = v5216;

    // 0x1808fb6a2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3070;

    // 0x1808fb6b1: add rax, rcx
    rax = v5247;

    // 0x1808fb6c5: add rax, r12
    rax = v5276;

    // 0x1808fb6c8: add rax, rbx
    rax = v5278;

    // 0x1808fb6d2: mov rcx, qword ptr [rbp - 8]
    rcx = v3526;

    // 0x1808fb6d6: add rcx, qword ptr [rbp - 0x50]
    rcx = t120;

    // 0x1808fb6e4: add rax, rcx
    rax = t121;

    // 0x1808fb6e7: add rax, rdi
    rax = v5317;

    // 0x1808fb6f1: mov r12, rsi
    r12 = v4982;

    // 0x1808fb6fe: imul rax, qword ptr [rbp - 0x40]
    rax = t122;

    // 0x1808fb703: add rax, qword ptr [rbp - 0x90]
    rax = t123;

    // 0x1808fb70a: add rax, r14
    rax = v5352;

    // 0x1808fb70d: add rax, r10
    rax = v5360;

    // 0x1808fb710: add rax, r9
    rax = v5368;

    // 0x1808fb713: add rax, qword ptr [rbp - 0x60]
    rax = v5376;

    // 0x1808fb721: add rcx, rax
    rcx = t124;

    // 0x1808fb724: add rcx, qword ptr [rbp - 0x10]
    rcx = t125;

    // 0x1808fb72f: pop rbp
    rbp = v2057;

    // 0x1803a5ea6: mov rsp, r12
    rsp = v5344;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4751;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4974;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5031;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5068;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5101;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5144;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5195;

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
    rax = v5226;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5257;

    // 0x180198963: mov rdi, rcx
    rdi = v5450;

    // 0x180198970: mov r8, rcx
    r8 = v5450;

    // 0x180198977: mov r14, r8
    r14 = v5588;

    // 0x18019897e: mov rcx, r8
    rcx = v5588;

    // 0x180198988: mov rsi, rdx
    rsi = v5452;

    // 0x180198992: xor r14, rdi
    r14 = 0x913ce946f7ef323c;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v5689;

    // 0x18000fb7c: mov r9, rcx
    r9 = v5653;

    // 0x18000fb89: mov rdx, r8
    rdx = v5706;

    // 0x18000fb90: mov r10, rdx
    r10 = v5785;

    // 0x18000fb97: mov rcx, rdx
    rcx = v5785;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v5840;

    // 0x18000fc04: mov rax, r10
    rax = v5877;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t126;
    *(uint8_t*)0x7fff001fee4e = t127;
    *(uint8_t*)0x7fff001fee4d = t128;
    *(uint8_t*)0x7fff001fee4c = t129;
    *(uint8_t*)0x7fff001fee4b = t130;
    *(uint8_t*)0x7fff001fee4a = t131;
    *(uint8_t*)0x7fff001fee49 = t132;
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
    *(uint8_t*)0x7fff001fee7f = t133;
    *(uint8_t*)0x7fff001fee7e = t134;
    *(uint8_t*)0x7fff001fee7d = t135;
    *(uint8_t*)0x7fff001fee7c = t136;
    *(uint8_t*)0x7fff001fee7b = t137;
    *(uint8_t*)0x7fff001fee7a = t138;
    *(uint8_t*)0x7fff001fee79 = t139;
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
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001feebf = t147;
    *(uint8_t*)0x7fff001feebe = t148;
    *(uint8_t*)0x7fff001feebd = t149;
    *(uint8_t*)0x7fff001feebc = t150;
    *(uint8_t*)0x7fff001feebb = t151;
    *(uint8_t*)0x7fff001feeba = t152;
    *(uint8_t*)0x7fff001feeb9 = t153;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t154;
    *(uint8_t*)0x7fff001feec6 = t155;
    *(uint8_t*)0x7fff001feec5 = t156;
    *(uint8_t*)0x7fff001feec4 = t157;
    *(uint8_t*)0x7fff001feec3 = t158;
    *(uint8_t*)0x7fff001feec2 = t159;
    *(uint8_t*)0x7fff001feec1 = t160;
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
    *(uint8_t*)0x7fff001feee7 = t161;
    *(uint8_t*)0x7fff001feee6 = t162;
    *(uint8_t*)0x7fff001feee5 = t163;
    *(uint8_t*)0x7fff001feee4 = t164;
    *(uint8_t*)0x7fff001feee3 = t165;
    *(uint8_t*)0x7fff001feee2 = t166;
    *(uint8_t*)0x7fff001feee1 = t167;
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
    *(uint8_t*)0x7fff001feeff = t168;
    *(uint8_t*)0x7fff001feefe = t169;
    *(uint8_t*)0x7fff001feefd = t170;
    *(uint8_t*)0x7fff001feefc = t171;
    *(uint8_t*)0x7fff001feefb = t172;
    *(uint8_t*)0x7fff001feefa = t173;
    *(uint8_t*)0x7fff001feef9 = t174;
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
    *(uint8_t*)0x7fff001fef0f = t175;
    *(uint8_t*)0x7fff001fef0e = t176;
    *(uint8_t*)0x7fff001fef0d = t177;
    *(uint8_t*)0x7fff001fef0c = t178;
    *(uint8_t*)0x7fff001fef0b = t179;
    *(uint8_t*)0x7fff001fef0a = t180;
    *(uint8_t*)0x7fff001fef09 = t181;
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
    *(uint8_t*)0x7fff001fef37 = t182;
    *(uint8_t*)0x7fff001fef36 = t183;
    *(uint8_t*)0x7fff001fef35 = t184;
    *(uint8_t*)0x7fff001fef34 = t185;
    *(uint8_t*)0x7fff001fef33 = t186;
    *(uint8_t*)0x7fff001fef32 = t187;
    *(uint8_t*)0x7fff001fef31 = t188;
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
    *(uint8_t*)0x7fff001fef67 = t189;
    *(uint8_t*)0x7fff001fef66 = t190;
    *(uint8_t*)0x7fff001fef65 = t191;
    *(uint8_t*)0x7fff001fef64 = t192;
    *(uint8_t*)0x7fff001fef63 = t193;
    *(uint8_t*)0x7fff001fef62 = t194;
    *(uint8_t*)0x7fff001fef61 = t195;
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
    *(uint8_t*)0x7fff001fef7f = t196;
    *(uint8_t*)0x7fff001fef7e = t197;
    *(uint8_t*)0x7fff001fef7d = t198;
    *(uint8_t*)0x7fff001fef7c = t199;
    *(uint8_t*)0x7fff001fef7b = t200;
    *(uint8_t*)0x7fff001fef7a = t201;
    *(uint8_t*)0x7fff001fef79 = t202;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t203;
    *(uint8_t*)0x7fff001fefbe = t204;
    *(uint8_t*)0x7fff001fefbd = t205;
    *(uint8_t*)0x7fff001fefbc = t206;
    *(uint8_t*)0x7fff001fefbb = t207;
    *(uint8_t*)0x7fff001fefba = t208;
    *(uint8_t*)0x7fff001fefb9 = t209;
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

    // 0x1803c27d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180eb8c62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180eb8c73: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808fae41: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808fae50: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xc4;
    *(uint8_t*)0x7fff001fede6 = 0xb6;
    *(uint8_t*)0x7fff001fede5 = 0x62;
    *(uint8_t*)0x7fff001fede4 = 0xc;
    *(uint8_t*)0x7fff001fede3 = 0x71;
    *(uint8_t*)0x7fff001fede2 = 0x2e;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1808fae59: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t210;
    *(uint8_t*)0x7fff001fedae = t211;
    *(uint8_t*)0x7fff001fedad = t212;
    *(uint8_t*)0x7fff001fedac = t213;
    *(uint8_t*)0x7fff001fedab = t214;
    *(uint8_t*)0x7fff001fedaa = t215;
    *(uint8_t*)0x7fff001feda9 = t216;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1808fae6a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t217;
    *(uint8_t*)0x7fff001fed7e = t218;
    *(uint8_t*)0x7fff001fed7d = t219;
    *(uint8_t*)0x7fff001fed7c = t220;
    *(uint8_t*)0x7fff001fed7b = t221;
    *(uint8_t*)0x7fff001fed7a = t222;
    *(uint8_t*)0x7fff001fed79 = t223;
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x1808fae93: cmp r9, rax
    *(bytes<0>*)<sym> = 0x843a0b57eb2b481e;

    // 0x1808faea6: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xab89cab917b223ae;

    // 0x1808faeac: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1808faeb9: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xab89cab917b223ad;

    // 0x1808faee7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t224;
    *(uint8_t*)0x7fff001fee16 = t225;
    *(uint8_t*)0x7fff001fee15 = t226;
    *(uint8_t*)0x7fff001fee14 = t227;
    *(uint8_t*)0x7fff001fee13 = t228;
    *(uint8_t*)0x7fff001fee12 = t229;
    *(uint8_t*)0x7fff001fee11 = t230;
    *(uint64_t*)0x7fff001fee10 = v2933;

    // 0x1808faefd: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t231;
    *(uint8_t*)0x7fff001fed86 = t232;
    *(uint8_t*)0x7fff001fed85 = t233;
    *(uint8_t*)0x7fff001fed84 = t234;
    *(uint8_t*)0x7fff001fed83 = t235;
    *(uint8_t*)0x7fff001fed82 = t236;
    *(uint8_t*)0x7fff001fed81 = t237;
    *(uint64_t*)0x7fff001fed80 = v2959;

    // 0x1808faf1f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x5b;
    *(uint8_t*)0x7fff001fed9e = 0xf5;
    *(uint8_t*)0x7fff001fed9d = 0xac;
    *(uint8_t*)0x7fff001fed9c = 0x31;
    *(uint8_t*)0x7fff001fed9b = 0x1c;
    *(uint8_t*)0x7fff001fed9a = 0xcc;
    *(uint8_t*)0x7fff001fed99 = 0x98;
    *(uint64_t*)0x7fff001fed98 = v2997;

    // 0x1808faf2e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t238;
    *(uint8_t*)0x7fff001fed96 = t239;
    *(uint8_t*)0x7fff001fed95 = t240;
    *(uint8_t*)0x7fff001fed94 = t241;
    *(uint8_t*)0x7fff001fed93 = t242;
    *(uint8_t*)0x7fff001fed92 = t243;
    *(uint8_t*)0x7fff001fed91 = t244;
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x1808faf3d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t245;
    *(uint8_t*)0x7fff001fed8e = t246;
    *(uint8_t*)0x7fff001fed8d = t247;
    *(uint8_t*)0x7fff001fed8c = t248;
    *(uint8_t*)0x7fff001fed8b = t249;
    *(uint8_t*)0x7fff001fed8a = t250;
    *(uint8_t*)0x7fff001fed89 = t251;
    *(uint64_t*)0x7fff001fed88 = v3029;

    // 0x1808faf4c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3042;

    // 0x1808faf60: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3057;

    // 0x1808faf6c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3070;

    // 0x1808faf89: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001fed6f = t252;
    *(uint8_t*)0x7fff001fed6e = t253;
    *(uint8_t*)0x7fff001fed6d = t254;
    *(uint8_t*)0x7fff001fed6c = t255;
    *(uint8_t*)0x7fff001fed6b = t256;
    *(uint8_t*)0x7fff001fed6a = t257;
    *(uint8_t*)0x7fff001fed69 = t258;
    *(uint64_t*)0x7fff001fed68 = v3083;

    // 0x1808faf93: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x1808fb006: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t259;
    *(uint8_t*)0x7fff001fee2e = t260;
    *(uint8_t*)0x7fff001fee2d = t261;
    *(uint8_t*)0x7fff001fee2c = t262;
    *(uint8_t*)0x7fff001fee2b = t263;
    *(uint8_t*)0x7fff001fee2a = t264;
    *(uint8_t*)0x7fff001fee29 = t265;
    *(uint64_t*)0x7fff001fee28 = v3226;

    // 0x1808fb0b8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x3d;
    *(uint8_t*)0x7fff001fee0e = 0x2f;
    *(uint8_t*)0x7fff001fee0d = 0x4d;
    *(uint8_t*)0x7fff001fee0c = 0x9e;
    *(uint8_t*)0x7fff001fee0b = 0x42;
    *(uint8_t*)0x7fff001fee0a = 0xe2;
    *(uint8_t*)0x7fff001fee09 = 0xc5;
    *(uint64_t*)0x7fff001fee08 = v3125;

    // 0x1808fb0c2: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x39;
    *(uint8_t*)0x7fff001fedb6 = 0x90;
    *(uint8_t*)0x7fff001fedb5 = 0xa7;
    *(uint8_t*)0x7fff001fedb4 = 0xb1;
    *(uint8_t*)0x7fff001fedb3 = 0x11;
    *(uint8_t*)0x7fff001fedb2 = 0x9c;
    *(uint8_t*)0x7fff001fedb1 = 0x80;
    *(uint64_t*)0x7fff001fedb0 = v3446;

    // 0x1808fb0d3: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3467;

    // 0x1808fb0da: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t266;
    *(uint8_t*)0x7fff001fedbe = t267;
    *(uint8_t*)0x7fff001fedbd = t268;
    *(uint8_t*)0x7fff001fedbc = t269;
    *(uint8_t*)0x7fff001fedbb = t270;
    *(uint8_t*)0x7fff001fedba = t271;
    *(uint8_t*)0x7fff001fedb9 = t272;
    *(uint64_t*)0x7fff001fedb8 = v3486;

    // 0x1808fb0de: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x1808fb0f1: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t273;
    *(uint8_t*)0x7fff001fee2e = t274;
    *(uint8_t*)0x7fff001fee2d = t275;
    *(uint8_t*)0x7fff001fee2c = t276;
    *(uint8_t*)0x7fff001fee2b = t277;
    *(uint8_t*)0x7fff001fee2a = t278;
    *(uint8_t*)0x7fff001fee29 = t279;
    *(uint64_t*)0x7fff001fee28 = v3526;

    // 0x1808fb140: cmp r10, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x1808fb14b: and eax, ebx
    *(bytes<0>*)<sym> = t281;

    // 0x1808fb14d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t282;
    *(uint8_t*)0x7fff001fedf6 = t283;
    *(uint8_t*)0x7fff001fedf5 = t284;
    *(uint8_t*)0x7fff001fedf4 = t285;
    *(uint8_t*)0x7fff001fedf3 = t286;
    *(uint8_t*)0x7fff001fedf2 = t287;
    *(uint8_t*)0x7fff001fedf1 = t288;
    *(uint64_t*)0x7fff001fedf0 = v3641;

    // 0x1808fb20c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3858;

    // 0x1808fb269: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb8c9a7ab64ccbe3a;

    // 0x1808fb277: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t289;
    *(uint8_t*)0x7fff001fee1e = t290;
    *(uint8_t*)0x7fff001fee1d = t291;
    *(uint8_t*)0x7fff001fee1c = t292;
    *(uint8_t*)0x7fff001fee1b = t293;
    *(uint8_t*)0x7fff001fee1a = t294;
    *(uint8_t*)0x7fff001fee19 = t295;
    *(uint64_t*)0x7fff001fee18 = v3980;

    // 0x1808fb291: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4001;

    // 0x1808fb2ad: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1808fb3ed: cmp r14, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x1808fb3f4: add qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t297;
    *(uint8_t*)0x7fff001fedee = t298;
    *(uint8_t*)0x7fff001feded = t299;
    *(uint8_t*)0x7fff001fedec = t300;
    *(uint8_t*)0x7fff001fedeb = t301;
    *(uint8_t*)0x7fff001fedea = t302;
    *(uint8_t*)0x7fff001fede9 = t303;
    *(uint64_t*)0x7fff001fede8 = t115;

    // 0x1808fb461: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
    *(uint64_t*)0x7fff001fee20 = v4591;

    // 0x1808fb4ed: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4725;

    // 0x1808fb4ff: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t304;
    *(uint8_t*)0x7fff001fee46 = t305;
    *(uint8_t*)0x7fff001fee45 = t306;
    *(uint8_t*)0x7fff001fee44 = t307;
    *(uint8_t*)0x7fff001fee43 = t308;
    *(uint8_t*)0x7fff001fee42 = t309;
    *(uint8_t*)0x7fff001fee41 = t310;
    *(uint64_t*)0x7fff001fee40 = v4591;

    // 0x1808fb502: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t311;
    *(uint8_t*)0x7fff001fee7e = t312;
    *(uint8_t*)0x7fff001fee7d = t313;
    *(uint8_t*)0x7fff001fee7c = t314;
    *(uint8_t*)0x7fff001fee7b = t315;
    *(uint8_t*)0x7fff001fee7a = t316;
    *(uint8_t*)0x7fff001fee79 = t317;
    *(uint64_t*)0x7fff001fee78 = v4751;

    // 0x1808fb565: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4864;

    // 0x1808fb5ce: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x1e;
    *(uint8_t*)0x7fff001feebe = 0x8f;
    *(uint8_t*)0x7fff001feebd = 0xc7;
    *(uint8_t*)0x7fff001feebc = 0xa7;
    *(uint8_t*)0x7fff001feebb = 0x1;
    *(uint8_t*)0x7fff001feeba = 0x69;
    *(uint8_t*)0x7fff001feeb9 = 0x83;
    *(uint64_t*)0x7fff001feeb8 = v4974;

    // 0x1808fb5f6: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x30;
    *(uint8_t*)0x7fff001feec1 = 0xa1;
    *(uint64_t*)0x7fff001feec0 = v5031;

    // 0x1808fb615: mov qword ptr [rsi + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t318;
    *(uint8_t*)0x7fff001feefe = t319;
    *(uint8_t*)0x7fff001feefd = t320;
    *(uint8_t*)0x7fff001feefc = t321;
    *(uint8_t*)0x7fff001feefb = t322;
    *(uint8_t*)0x7fff001feefa = t323;
    *(uint8_t*)0x7fff001feef9 = t324;
    *(uint64_t*)0x7fff001feef8 = v5068;

    // 0x1808fb62d: mov qword ptr [rsi + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t325;
    *(uint8_t*)0x7fff001fef0e = t326;
    *(uint8_t*)0x7fff001fef0d = t327;
    *(uint8_t*)0x7fff001fef0c = t328;
    *(uint8_t*)0x7fff001fef0b = t329;
    *(uint8_t*)0x7fff001fef0a = t330;
    *(uint8_t*)0x7fff001fef09 = t331;
    *(uint64_t*)0x7fff001fef08 = v5101;

    // 0x1808fb652: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t332;
    *(uint8_t*)0x7fff001fef36 = t333;
    *(uint8_t*)0x7fff001fef35 = t334;
    *(uint8_t*)0x7fff001fef34 = t335;
    *(uint8_t*)0x7fff001fef33 = t336;
    *(uint8_t*)0x7fff001fef32 = t337;
    *(uint8_t*)0x7fff001fef31 = t338;
    *(uint64_t*)0x7fff001fef30 = v5144;

    // 0x1808fb671: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5195;

    // 0x1808fb691: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5226;

    // 0x1808fb6b4: mov qword ptr [rsi + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v5257;

    // 0x1808fb6cb: mov qword ptr [rsi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5286;

    // 0x1808fb6ea: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t339;
    *(uint8_t*)0x7fff001fefe6 = t340;
    *(uint8_t*)0x7fff001fefe5 = t341;
    *(uint8_t*)0x7fff001fefe4 = t342;
    *(uint8_t*)0x7fff001fefe3 = t343;
    *(uint8_t*)0x7fff001fefe2 = t344;
    *(uint8_t*)0x7fff001fefe1 = t345;
    *(uint64_t*)0x7fff001fefe0 = v5325;

    // 0x1803a5ea9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1803a5eae;

    // 0x1803a5eb6: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1803a5ebb;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t346;
    *(uint8_t*)0x7fff001feff6 = t347;
    *(uint8_t*)0x7fff001feff5 = t348;
    *(uint8_t*)0x7fff001feff4 = t349;
    *(uint8_t*)0x7fff001feff3 = t350;
    *(uint8_t*)0x7fff001feff2 = t351;
    *(uint8_t*)0x7fff001feff1 = t352;
    *(uint64_t*)0x7fff001feff0 = v5458;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t353;
    *(uint8_t*)0x7fff001fefee = t354;
    *(uint8_t*)0x7fff001fefed = t355;
    *(uint8_t*)0x7fff001fefec = t356;
    *(uint8_t*)0x7fff001fefeb = t357;
    *(uint8_t*)0x7fff001fefea = t358;
    *(uint8_t*)0x7fff001fefe9 = t359;
    *(uint64_t*)0x7fff001fefe8 = v5462;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t360;
    *(uint8_t*)0x7fff001fefe6 = t361;
    *(uint8_t*)0x7fff001fefe5 = t362;
    *(uint8_t*)0x7fff001fefe4 = t363;
    *(uint8_t*)0x7fff001fefe3 = t364;
    *(uint8_t*)0x7fff001fefe2 = t365;
    *(uint8_t*)0x7fff001fefe1 = t366;
    *(uint64_t*)0x7fff001fefe0 = v5478;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t367;
    *(uint8_t*)0x7fff001fefde = t368;
    *(uint8_t*)0x7fff001fefdd = t369;
    *(uint8_t*)0x7fff001fefdc = t370;
    *(uint8_t*)0x7fff001fefdb = t371;
    *(uint8_t*)0x7fff001fefda = t372;
    *(uint8_t*)0x7fff001fefd9 = t373;
    *(uint64_t*)0x7fff001fefd8 = v5436;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t374;
    *(uint8_t*)0x7fff001fefd6 = t375;
    *(uint8_t*)0x7fff001fefd5 = t376;
    *(uint8_t*)0x7fff001fefd4 = t377;
    *(uint8_t*)0x7fff001fefd3 = t378;
    *(uint8_t*)0x7fff001fefd2 = t379;
    *(uint8_t*)0x7fff001fefd1 = t380;
    *(uint64_t*)0x7fff001fefd0 = v5470;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x1;
    *(uint8_t*)0x7fff001fefa3 = 0x80;
    *(uint8_t*)0x7fff001fefa2 = 0x30;
    *(uint8_t*)0x7fff001fefa1 = 0xa1;
    *(uint64_t*)0x7fff001fefa0 = v5617;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x1e;
    *(uint8_t*)0x7fff001fef9e = 0x8f;
    *(uint8_t*)0x7fff001fef9d = 0xc7;
    *(uint8_t*)0x7fff001fef9c = 0xa7;
    *(uint8_t*)0x7fff001fef9b = 0x1;
    *(uint8_t*)0x7fff001fef9a = 0x69;
    *(uint8_t*)0x7fff001fef99 = 0x83;
    *(uint64_t*)0x7fff001fef98 = v5582;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v5671;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
