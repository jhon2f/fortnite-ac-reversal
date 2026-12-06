# Devirtualized pseudocode — chain driver_1403d2a62

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d2a62` |
| seed | `0x24f202d0be61f1ab` |
| insns_emulated | `4000` |
| expected_insns | `844` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x182c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 793 |
| raw mem_writes | 7361 |
| stmts after lifting | 8154 |
| constant-only writes before fold | 7337 |
| constant-only writes after fold  | 7337 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6739 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x182e
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2807)
    t2 = (v2935 - v2807)
    t3 = (v3723 ^ v3719)
    t4 = (v3725 * v3719)
    t5 = (v3736 >> 0x3c)
    t6 = (v3745 >> 0x20)
    t7 = (v3747 >> (zext<64>(extract<7:0>(v3738)) & 0x3f))
    t8 = (v3763 ^ v3761)
    t9 = (v3765 * v3761)
   t10 = (v3776 >> 0x3c)
   t11 = (v3785 >> 0x20)
   t12 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t13 = (v3754 ^ v3732)
   t14 = (v3801 * v3719)
   t15 = (v3794 ^ v3772)
   t16 = (v3812 * v3761)
   t17 = (v3825 ^ v3823)
   t18 = (v3827 * v3823)
   t19 = (v3838 >> 0x3c)
   t20 = (v3847 >> 0x20)
   t21 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t22 = (v3856 ^ v3834)
   t23 = (v3863 * v3823)
   t24 = (v3870 ^ v3808)
   t25 = (v3883 ^ v3881)
   t26 = (v3885 * v3881)
   t27 = (v3896 >> 0x3c)
   t28 = (v3905 >> 0x20)
   t29 = (v3907 >> (zext<64>(extract<7:0>(v3898)) & 0x3f))
   t30 = (v3921 ^ v3874)
   t31 = (v3914 ^ v3892)
   t32 = (v3930 * v3881)
   t33 = (v3937 ^ v3808)
   t34 = (v3948 ^ v3941)
   t35 = (v3819 ^ v3808)
   t36 = (v4103 + v4085)
   t37 = (v3950 | v3923)
   t38 = concat(0x0, ((v4125 == 1) ? 0x1 : 0x0))
   t39 = (v3721 ^ v4129)
   t40 = (v4131 * v4129)
   t41 = (v4142 >> 0x3c)
   t42 = (v4151 >> 0x20)
   t43 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t44 = (v4160 ^ v4138)
   t45 = (v4180 * v4129)
   t46 = (v4187 ^ v3808)
   t47 = concat(0x0, ((v4213 == 1) ? 0x1 : 0x0))
   t48 = (v4223 ^ v4219)
   t49 = (v4225 * v4219)
   t50 = (v4236 >> 0x3c)
   t51 = (v4245 >> 0x20)
   t52 = (v4247 >> (zext<64>(extract<7:0>(v4238)) & 0x3f))
   t53 = zext<?>(v4261)
   t54 = (v4254 ^ v4232)
   t55 = (v4282 * v4219)
   t56 = (v4295 ^ v4293)
   t57 = (v4299 * v4293)
   t58 = (v4310 >> 0x3c)
   t59 = (v4319 >> 0x20)
   t60 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t61 = (v4328 ^ v4306)
   t62 = (v4335 * v4293)
   t63 = (v4342 ^ v4289)
   t64 = (v4353 ^ v4346)
   t65 = (v4364 ^ v4362)
   t66 = (v4366 * v4362)
   t67 = (v4377 >> 0x3c)
   t68 = (v4386 >> 0x20)
   t69 = (v4388 >> (zext<64>(extract<7:0>(v4379)) & 0x3f))
   t70 = (v4395 ^ v4373)
   t71 = (v4402 * v4362)
   t72 = (v4409 ^ v4289)
   t73 = (v4422 ^ v4420)
   t74 = (v4426 * v4420)
   t75 = (v4437 >> 0x3c)
   t76 = (v4446 >> 0x20)
   t77 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t78 = (v4462 ^ v4413)
   t79 = (v4464 | v4355)
   t80 = (v4455 ^ v4433)
   t81 = (v4478 * v4420)
   t82 = (v4485 ^ v4289)
   t83 = (v4496 ^ v4489)
   t84 = (v4105 * v4269)
   t85 = (v4533 - v4505)
   t86 = (v4498 | v4471)
   t87 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
   t88 = (v4567 ^ v4565)
   t89 = (v4569 * v4565)
   t90 = (v4580 >> 0x3c)
   t91 = (v4589 >> 0x20)
   t92 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t93 = (v4598 ^ v4576)
   t94 = (v4623 * v4565)
   t95 = (v4630 ^ v4289)
   t96 = (v4660 - v4652)
   t97 = (v4670 + v4662)
   t98 = -(v4916)
   t99 = (v4926 - v4684)
  t100 = (v5250 + v5240)
  t101 = (v5326 + v5278)
  t102 = (v5240 + v5662)
  t103 = (v5693 + v5685)
  t104 = (v4684 + v3000)
  t105 = (v5727 + v5719)
  t106 = (v5764 & v5760)
  t107 = (v5766 + v5766)
  t108 = (v5760 + v5762)
  t109 = (v5781 - v5773)
  t110 = (v5801 & v5799)
  t111 = (v5789 & v5799)
  t112 = (v5791 & v5799)
  t113 = (v5826 - v5828)
  t114 = (v5838 * v5830)
  t115 = (v5844 >> 0x26)
  t116 = (v5853 >> 0x25)
  t117 = zext<?>(v5862)
  t118 = concat(0x0, (((~(v5879) & ~(v5883)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v5887)
  t120 = zext<?>(v5903)
  t121 = zext<?>(v5912)
  t122 = zext<?>(v5921)
  t123 = (v5922 << 0x26)
  t124 = (v5840 + v5828)
  t125 = (v5817 - v5937)
  t126 = (v5939 + v5930)
  t127 = (v5830 - v5959)
  t128 = (v5986 - v5937)
  t129 = (v5988 + v5979)
  t130 = (v6026 + v6024)
  t131 = (v6036 * v5824)
  t132 = (v6038 - v5937)
  t133 = (v6139 - v6141)
  t134 = concat(extract<63:8>(v6195), 0x1)
  t135 = (v6244 + v6141)
  t136 = -(v6302)
  t137 = -(v5762)
  t138 = (v6368 * v6370)
  t139 = -(v6399)
  t140 = -(v6434)
  t141 = -(v6469)
  t142 = (v6511 - v6469)
  t143 = (v6538 - v6469)
  t144 = (v6545 - v6530)
  t145 = (v6561 + v6553)
  t146 = (v6530 + v6469)
  t147 = (v6628 - v6626)
  t148 = (v6638 + v6630)
  t149 = (v6660 - v6652)
  t150 = (v6670 + v6662)
  t151 = -(v6652)
  t152 = (v6696 - v6694)
  t153 = (v6712 + v6704)
  t154 = (v6652 + v6694)
  t155 = (v6738 + v6730)
  t156 = (v6856 * v6858)
  t157 = (v6864 + v6860)
  t158 = (v6878 + v6854)
  t159 = (v6900 + v6892)
  t160 = (v6858 * v6854)
  t161 = (v6854 + v6918)
  t162 = (v6946 + v6938)
  t163 = (v6914 + v6815)
  t164 = (v7008 + v7000)
  t165 = (v7010 + v5741)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2050)
  t174 = extract<55:48>(v2050)
  t175 = extract<47:40>(v2050)
  t176 = extract<39:32>(v2050)
  t177 = extract<31:24>(v2050)
  t178 = extract<23:16>(v2050)
  t179 = extract<15:8>(v2050)
  t180 = extract<63:56>(v2054)
  t181 = extract<55:48>(v2054)
  t182 = extract<47:40>(v2054)
  t183 = extract<39:32>(v2054)
  t184 = extract<31:24>(v2054)
  t185 = extract<23:16>(v2054)
  t186 = extract<15:8>(v2054)
  t187 = extract<63:56>(v2058)
  t188 = extract<55:48>(v2058)
  t189 = extract<47:40>(v2058)
  t190 = extract<39:32>(v2058)
  t191 = extract<31:24>(v2058)
  t192 = extract<23:16>(v2058)
  t193 = extract<15:8>(v2058)
  t194 = extract<63:56>(v2056)
  t195 = extract<55:48>(v2056)
  t196 = extract<47:40>(v2056)
  t197 = extract<39:32>(v2056)
  t198 = extract<31:24>(v2056)
  t199 = extract<23:16>(v2056)
  t200 = extract<15:8>(v2056)
  t201 = extract<63:56>(v2051)
  t202 = extract<55:48>(v2051)
  t203 = extract<47:40>(v2051)
  t204 = extract<39:32>(v2051)
  t205 = extract<31:24>(v2051)
  t206 = extract<23:16>(v2051)
  t207 = extract<15:8>(v2051)
  t208 = extract<63:56>(v2053)
  t209 = extract<55:48>(v2053)
  t210 = extract<47:40>(v2053)
  t211 = extract<39:32>(v2053)
  t212 = extract<31:24>(v2053)
  t213 = extract<23:16>(v2053)
  t214 = extract<15:8>(v2053)
  t215 = extract<63:56>(v2055)
  t216 = extract<55:48>(v2055)
  t217 = extract<47:40>(v2055)
  t218 = extract<39:32>(v2055)
  t219 = extract<31:24>(v2055)
  t220 = extract<23:16>(v2055)
  t221 = extract<15:8>(v2055)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v2403)
  t230 = extract<55:48>(v2403)
  t231 = extract<47:40>(v2403)
  t232 = extract<39:32>(v2403)
  t233 = extract<31:24>(v2403)
  t234 = extract<23:16>(v2403)
  t235 = extract<15:8>(v2403)
  t236 = extract<63:56>(v2059)
  t237 = extract<55:48>(v2059)
  t238 = extract<47:40>(v2059)
  t239 = extract<39:32>(v2059)
  t240 = extract<31:24>(v2059)
  t241 = extract<23:16>(v2059)
  t242 = extract<15:8>(v2059)
  t243 = extract<63:56>(v2049)
  t244 = extract<55:48>(v2049)
  t245 = extract<47:40>(v2049)
  t246 = extract<39:32>(v2049)
  t247 = extract<31:24>(v2049)
  t248 = extract<23:16>(v2049)
  t249 = extract<15:8>(v2049)
  t250 = extract<63:56>(v2807)
  t251 = extract<55:48>(v2807)
  t252 = extract<47:40>(v2807)
  t253 = extract<39:32>(v2807)
  t254 = extract<31:24>(v2807)
  t255 = extract<23:16>(v2807)
  t256 = extract<15:8>(v2807)
  t257 = extract<63:56>(v3017)
  t258 = extract<55:48>(v3017)
  t259 = extract<47:40>(v3017)
  t260 = extract<39:32>(v3017)
  t261 = extract<31:24>(v3017)
  t262 = extract<23:16>(v3017)
  t263 = extract<15:8>(v3017)
  t264 = extract<63:56>(v3030)
  t265 = extract<55:48>(v3030)
  t266 = extract<47:40>(v3030)
  t267 = extract<39:32>(v3030)
  t268 = extract<31:24>(v3030)
  t269 = extract<23:16>(v3030)
  t270 = extract<15:8>(v3030)
  t271 = extract<63:56>(v3043)
  t272 = extract<55:48>(v3043)
  t273 = extract<47:40>(v3043)
  t274 = extract<39:32>(v3043)
  t275 = extract<31:24>(v3043)
  t276 = extract<23:16>(v3043)
  t277 = extract<15:8>(v3043)
  t278 = extract<63:56>(v3056)
  t279 = extract<55:48>(v3056)
  t280 = extract<47:40>(v3056)
  t281 = extract<39:32>(v3056)
  t282 = extract<31:24>(v3056)
  t283 = extract<23:16>(v3056)
  t284 = extract<15:8>(v3056)
  t285 = extract<63:56>(v3084)
  t286 = extract<55:48>(v3084)
  t287 = extract<47:40>(v3084)
  t288 = extract<39:32>(v3084)
  t289 = extract<31:24>(v3084)
  t290 = extract<23:16>(v3084)
  t291 = extract<15:8>(v3084)
  t292 = extract<63:56>(v3097)
  t293 = extract<55:48>(v3097)
  t294 = extract<47:40>(v3097)
  t295 = extract<39:32>(v3097)
  t296 = extract<31:24>(v3097)
  t297 = extract<23:16>(v3097)
  t298 = extract<15:8>(v3097)
  t299 = extract<63:56>(v3110)
  t300 = extract<55:48>(v3110)
  t301 = extract<47:40>(v3110)
  t302 = extract<39:32>(v3110)
  t303 = extract<31:24>(v3110)
  t304 = extract<23:16>(v3110)
  t305 = extract<15:8>(v3110)
  t306 = extract<63:56>(v3123)
  t307 = extract<55:48>(v3123)
  t308 = extract<47:40>(v3123)
  t309 = extract<39:32>(v3123)
  t310 = extract<31:24>(v3123)
  t311 = extract<23:16>(v3123)
  t312 = extract<15:8>(v3123)
  t313 = extract<63:56>(v3136)
  t314 = extract<55:48>(v3136)
  t315 = extract<47:40>(v3136)
  t316 = extract<39:32>(v3136)
  t317 = extract<31:24>(v3136)
  t318 = extract<23:16>(v3136)
  t319 = extract<15:8>(v3136)
  t320 = extract<63:56>(v4085)
  t321 = extract<55:48>(v4085)
  t322 = extract<47:40>(v4085)
  t323 = extract<39:32>(v4085)
  t324 = extract<31:24>(v4085)
  t325 = extract<23:16>(v4085)
  t326 = extract<15:8>(v4085)
  t327 = (v4191 - v4198)
  t328 = (extract<31:0>(v4217) & extract<31:0>(v4127))
  t329 = extract<63:56>(v4262)
  t330 = extract<55:48>(v4262)
  t331 = extract<47:40>(v4262)
  t332 = extract<39:32>(v4262)
  t333 = extract<31:24>(v4261)
  t334 = extract<23:16>(v4261)
  t335 = extract<15:8>(v4261)
  t336 = extract<63:56>(v4634)
  t337 = extract<55:48>(v4634)
  t338 = extract<47:40>(v4634)
  t339 = extract<39:32>(v4634)
  t340 = extract<31:24>(v4634)
  t341 = extract<23:16>(v4634)
  t342 = extract<15:8>(v4634)
  t343 = extract<63:56>(v5741)
  t344 = extract<55:48>(v5741)
  t345 = extract<47:40>(v5741)
  t346 = extract<39:32>(v5741)
  t347 = extract<31:24>(v5741)
  t348 = extract<23:16>(v5741)
  t349 = extract<15:8>(v5741)
  t350 = (extract<31:0>(v5855) & 0x1a3ccd0)
  t351 = (v5817 - v5810)
  t352 = (extract<31:0>(v5885) | v5862)
  t353 = (v5810 - v5803)
  t354 = (extract<31:0>(v5846) + zext<?>(v5897))
  t355 = (v5903 - v5887)
  t356 = (v5912 + 0xd1e668)
  t357 = extract<63:56>(v6195)
  t358 = extract<55:48>(v6195)
  t359 = extract<47:40>(v6195)
  t360 = extract<39:32>(v6195)
  t361 = extract<31:24>(v6195)
  t362 = extract<23:16>(v6195)
  t363 = extract<15:8>(v6195)
  t364 = extract<63:56>(v6122)
  t365 = extract<55:48>(v6122)
  t366 = extract<47:40>(v6122)
  t367 = extract<39:32>(v6122)
  t368 = extract<31:24>(v6122)
  t369 = extract<23:16>(v6122)
  t370 = extract<15:8>(v6122)
  t371 = extract<63:56>(v6248)
  t372 = extract<55:48>(v6248)
  t373 = extract<47:40>(v6248)
  t374 = extract<39:32>(v6248)
  t375 = extract<31:24>(v6248)
  t376 = extract<23:16>(v6248)
  t377 = extract<15:8>(v6248)
  t378 = extract<63:56>(v6316)
  t379 = extract<55:48>(v6316)
  t380 = extract<47:40>(v6316)
  t381 = extract<39:32>(v6316)
  t382 = extract<31:24>(v6316)
  t383 = extract<23:16>(v6316)
  t384 = extract<15:8>(v6316)
  t385 = extract<63:56>(v6349)
  t386 = extract<55:48>(v6349)
  t387 = extract<47:40>(v6349)
  t388 = extract<39:32>(v6349)
  t389 = extract<31:24>(v6349)
  t390 = extract<23:16>(v6349)
  t391 = extract<15:8>(v6349)
  t392 = extract<63:56>(v6380)
  t393 = extract<55:48>(v6380)
  t394 = extract<47:40>(v6380)
  t395 = extract<39:32>(v6380)
  t396 = extract<31:24>(v6380)
  t397 = extract<23:16>(v6380)
  t398 = extract<15:8>(v6380)
  t399 = extract<63:56>(v6415)
  t400 = extract<55:48>(v6415)
  t401 = extract<47:40>(v6415)
  t402 = extract<39:32>(v6415)
  t403 = extract<31:24>(v6415)
  t404 = extract<23:16>(v6415)
  t405 = extract<15:8>(v6415)
  t406 = extract<63:56>(v6450)
  t407 = extract<55:48>(v6450)
  t408 = extract<47:40>(v6450)
  t409 = extract<39:32>(v6450)
  t410 = extract<31:24>(v6450)
  t411 = extract<23:16>(v6450)
  t412 = extract<15:8>(v6450)
  t413 = extract<63:56>(v6485)
  t414 = extract<55:48>(v6485)
  t415 = extract<47:40>(v6485)
  t416 = extract<39:32>(v6485)
  t417 = extract<31:24>(v6485)
  t418 = extract<23:16>(v6485)
  t419 = extract<15:8>(v6485)
  t420 = extract<63:56>(v6607)
  t421 = extract<55:48>(v6607)
  t422 = extract<47:40>(v6607)
  t423 = extract<39:32>(v6607)
  t424 = extract<31:24>(v6607)
  t425 = extract<23:16>(v6607)
  t426 = extract<15:8>(v6607)
  t427 = extract<63:56>(v6752)
  t428 = extract<55:48>(v6752)
  t429 = extract<47:40>(v6752)
  t430 = extract<39:32>(v6752)
  t431 = extract<31:24>(v6752)
  t432 = extract<23:16>(v6752)
  t433 = extract<15:8>(v6752)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414e59b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141050bea: mov rbp, rsp
    rbp = v2770;

    // 0x141050bf4: mov r13, r12
    r13 = v2673;

    // 0x141050c03: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141050c0b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141050c17: sub rax, rdi
    rax = t1;

    // 0x141050c33: mov r14, rdx
    r14 = v2849;

    // 0x141050c51: mov rdx, r11
    rdx = v2881;

    // 0x141050c5c: lea rcx, [rdx + rdi]
    rcx = v2807;

    // 0x141050c85: mov rsi, r9
    rsi = v2794;

    // 0x141050c88: sub rsi, rdi
    rsi = t2;

    // 0x141050c8b: sub rsi, rdx
    rsi = v2937;

    // 0x141050c92: add rcx, rsi
    rcx = v2900;

    // 0x141050ca9: sub rax, rdx
    rax = v2813;

    // 0x141050cac: sub rax, rsi
    rax = v2984;

    // 0x141050caf: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x141050cbe: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x141050cc9: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x141050cd4: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x141050cdc: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x141050ce7: mov r15, qword ptr [r13 + 0xa8]
    r15 = v2315;

    // 0x141050cee: mov r9, qword ptr [r13 + 0xc0]
    r9 = v2390;

    // 0x141050cfc: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141050d0a: mov rdx, qword ptr [r13 + 0x100]
    rdx = v2055;

    // 0x141050d18: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141050d26: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x141050d34: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x141050d78: add rax, rcx
    rax = v3164;

    // 0x141050db0: sub rcx, rdx
    rcx = v3261;

    // 0x141050dca: add rax, rdx
    rax = v3287;

    // 0x141050dd1: add rax, rdi
    rax = v3306;

    // 0x141050de4: mov rdx, rsi
    rdx = v3149;

    // 0x141050df7: mov rdx, r14
    rdx = v2851;

    // 0x141050dfa: or rdx, r10
    rdx = v3363;

    // 0x141050dfd: imul rdi, rdx
    rdi = v3355;

    // 0x141050e35: add r11, r8
    r11 = v3429;

    // 0x141050e38: mov rcx, r15
    rcx = v3069;

    // 0x141050f33: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3056;

    // 0x141050f37: mov r9, rdx
    r9 = v3721;

    // 0x141050f3a: xor r9, r8
    r9 = t3;

    // 0x141050f3d: imul r9, r8
    r9 = t4;

    // 0x141050f41: mov rcx, r9
    rcx = v3732;

    // 0x141050f44: shr rcx, 0x3c
    rcx = t5;

    // 0x141050f48: mov rdi, r9
    rdi = v3732;

    // 0x141050f4b: shr rdi, 0x20
    rdi = t6;

    // 0x141050f4f: shr rdi, cl
    rdi = t7;

    // 0x141050f5c: mov r14, rdx
    r14 = v3721;

    // 0x141050f5f: xor r14, rbx
    r14 = t8;

    // 0x141050f62: imul r14, rbx
    r14 = t9;

    // 0x141050f66: mov rcx, r14
    rcx = v3772;

    // 0x141050f69: shr rcx, 0x3c
    rcx = t10;

    // 0x141050f6d: mov r15, r14
    r15 = v3772;

    // 0x141050f70: shr r15, 0x20
    r15 = t11;

    // 0x141050f74: shr r15, cl
    r15 = t12;

    // 0x141050f77: xor rdi, r9
    rdi = t13;

    // 0x141050f7a: imul rdi, r8
    rdi = t14;

    // 0x141050f7e: xor r15, r14
    r15 = t15;

    // 0x141050f81: imul r15, rbx
    r15 = t16;

    // 0x141050f8f: mov rbx, rdx
    rbx = v3721;

    // 0x141050f92: xor rbx, r9
    rbx = t17;

    // 0x141050f95: imul rbx, r9
    rbx = t18;

    // 0x141050f99: mov rcx, rbx
    rcx = v3834;

    // 0x141050f9c: shr rcx, 0x3c
    rcx = t19;

    // 0x141050fa0: mov r8, rbx
    r8 = v3834;

    // 0x141050fa3: shr r8, 0x20
    r8 = t20;

    // 0x141050fa7: shr r8, cl
    r8 = t21;

    // 0x141050faa: xor r8, rbx
    r8 = t22;

    // 0x141050fad: imul r8, r9
    r8 = t23;

    // 0x141050fb1: xor r8, rdi
    r8 = t24;

    // 0x141050fbe: mov rbx, rdx
    rbx = v3721;

    // 0x141050fc1: xor rbx, r9
    rbx = t25;

    // 0x141050fc4: imul rbx, r9
    rbx = t26;

    // 0x141050fc8: mov rcx, rbx
    rcx = v3892;

    // 0x141050fcb: shr rcx, 0x3c
    rcx = t27;

    // 0x141050fcf: mov r14, rbx
    r14 = v3892;

    // 0x141050fd2: shr r14, 0x20
    r14 = t28;

    // 0x141050fd6: shr r14, cl
    r14 = t29;

    // 0x141050fe3: xor rcx, r8
    rcx = t30;

    // 0x141050fe6: xor r14, rbx
    r14 = t31;

    // 0x141050fe9: imul r14, r9
    r14 = t32;

    // 0x141050fed: xor r14, rdi
    r14 = t33;

    // 0x141050ffa: xor r9, r14
    r9 = t34;

    // 0x141051004: mov r8, qword ptr [rbp - 0x18]
    r8 = v3472;

    // 0x141051010: mov r8, qword ptr [rbp - 0x10]
    r8 = v3521;

    // 0x14105101c: mov r8, qword ptr [rbp - 0x30]
    r8 = v3559;

    // 0x141051028: mov r8, qword ptr [rbp - 0x28]
    r8 = v3597;

    // 0x141051034: mov r8, qword ptr [rbp - 0x20]
    r8 = v3635;

    // 0x141051040: mov r8, qword ptr [rbp - 0x60]
    r8 = v3673;

    // 0x141051057: xor r15, rdi
    r15 = t35;

    // 0x14105106b: add r8, r15
    r8 = t36;

    // 0x141051070: or r9, rcx
    r9 = t37;

    // 0x141051073: sete bl
    rbx = t38;

    // 0x141051080: xor rdx, r9
    rdx = t39;

    // 0x141051083: imul rdx, r9
    rdx = t40;

    // 0x141051087: mov rcx, rdx
    rcx = v4138;

    // 0x14105108a: shr rcx, 0x3c
    rcx = t41;

    // 0x14105108e: mov r15, rdx
    r15 = v4138;

    // 0x141051091: shr r15, 0x20
    r15 = t42;

    // 0x141051095: shr r15, cl
    r15 = t43;

    // 0x1410510a6: xor r15, rdx
    r15 = t44;

    // 0x1410510a9: imul r15, r9
    r15 = t45;

    // 0x1410510ad: xor r15, rdi
    r15 = t46;

    // 0x1410510bf: sete cl
    rcx = t47;

    // 0x1410510c2: mov r14, rcx
    r14 = v4215;

    // 0x1410510cf: mov r9, qword ptr [rbp - 0x58]
    r9 = v3043;

    // 0x1410510d3: mov rdi, r9
    rdi = v4221;

    // 0x1410510d6: xor rdi, rdx
    rdi = t48;

    // 0x1410510d9: imul rdi, rdx
    rdi = t49;

    // 0x1410510dd: mov rcx, rdi
    rcx = v4232;

    // 0x1410510e0: shr rcx, 0x3c
    rcx = t50;

    // 0x1410510e4: mov rax, rdi
    rax = v4232;

    // 0x1410510e7: shr rax, 0x20
    rax = t51;

    // 0x1410510eb: shr rax, cl
    rax = t52;

    // 0x1410510ee: and r14d, ebx
    r14 = t53;

    // 0x1410510f1: mov rsi, r14
    rsi = v4262;

    // 0x1410510f8: xor rax, rdi
    rax = t54;

    // 0x1410510fb: imul rax, rdx
    rax = t55;

    // 0x141051109: mov rdi, r9
    rdi = v4221;

    // 0x14105110c: mov r10, r9
    r10 = v4221;

    // 0x14105110f: xor rdi, rdx
    rdi = t56;

    // 0x141051112: imul rdi, rdx
    rdi = t57;

    // 0x141051116: mov rcx, rdi
    rcx = v4306;

    // 0x141051119: shr rcx, 0x3c
    rcx = t58;

    // 0x14105111d: mov r9, rdi
    r9 = v4306;

    // 0x141051120: shr r9, 0x20
    r9 = t59;

    // 0x141051124: shr r9, cl
    r9 = t60;

    // 0x141051127: xor r9, rdi
    r9 = t61;

    // 0x14105112a: imul r9, rdx
    r9 = t62;

    // 0x14105112e: xor r9, rax
    r9 = t63;

    // 0x14105113b: xor rdx, r9
    rdx = t64;

    // 0x141051148: mov rbx, r10
    rbx = v4297;

    // 0x14105114b: xor rbx, r9
    rbx = t65;

    // 0x14105114e: imul rbx, r9
    rbx = t66;

    // 0x141051152: mov rcx, rbx
    rcx = v4373;

    // 0x141051155: shr rcx, 0x3c
    rcx = t67;

    // 0x141051159: mov rdi, rbx
    rdi = v4373;

    // 0x14105115c: shr rdi, 0x20
    rdi = t68;

    // 0x141051160: shr rdi, cl
    rdi = t69;

    // 0x141051163: xor rdi, rbx
    rdi = t70;

    // 0x141051166: imul rdi, r9
    rdi = t71;

    // 0x14105116a: xor rdi, rax
    rdi = t72;

    // 0x141051177: mov rbx, r10
    rbx = v4297;

    // 0x14105117a: mov r11, r10
    r11 = v4297;

    // 0x14105117d: xor rbx, r9
    rbx = t73;

    // 0x141051180: imul rbx, r9
    rbx = t74;

    // 0x141051184: mov rcx, rbx
    rcx = v4433;

    // 0x141051187: shr rcx, 0x3c
    rcx = t75;

    // 0x14105118b: mov r14, rbx
    r14 = v4433;

    // 0x14105118e: shr r14, 0x20
    r14 = t76;

    // 0x141051192: shr r14, cl
    r14 = t77;

    // 0x14105119f: xor rcx, rdi
    rcx = t78;

    // 0x1410511a2: or rcx, rdx
    rcx = t79;

    // 0x1410511a5: xor r14, rbx
    r14 = t80;

    // 0x1410511a8: imul r14, r9
    r14 = t81;

    // 0x1410511ac: xor r14, rax
    r14 = t82;

    // 0x1410511b9: xor rdi, r14
    rdi = t83;

    // 0x1410511bc: imul r8, rsi
    r8 = t84;

    // 0x1410511c0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2809;

    // 0x1410511c7: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2881;

    // 0x1410511df: sub rdx, r8
    rdx = t85;

    // 0x1410511e9: or rdi, rcx
    rdi = t86;

    // 0x1410511ec: sete r9b
    r9 = t87;

    // 0x1410511f0: mov r10, r9
    r10 = v4561;

    // 0x1410511fd: mov r9, r11
    r9 = v4424;

    // 0x141051200: xor r9, rdi
    r9 = t88;

    // 0x141051203: imul r9, rdi
    r9 = t89;

    // 0x141051207: mov rcx, r9
    rcx = v4576;

    // 0x14105120a: shr rcx, 0x3c
    rcx = t90;

    // 0x14105120e: mov r11, r9
    r11 = v4576;

    // 0x141051211: shr r11, 0x20
    r11 = t91;

    // 0x141051215: shr r11, cl
    r11 = t92;

    // 0x14105121f: xor r11, r9
    r11 = t93;

    // 0x141051222: imul r11, rdi
    r11 = t94;

    // 0x141051226: xor r11, rax
    r11 = t95;

    // 0x141051230: add rdx, r8
    rdx = v4505;

    // 0x141051233: mov rax, r11
    rax = v4634;

    // 0x141051236: sub rax, rdx
    rax = t96;

    // 0x141051243: add r12, rax
    r12 = t97;

    // 0x14105124a: add r12, rdx
    r12 = v4652;

    // 0x141051257: mov r14, qword ptr [rbp - 0x48]
    r14 = v3149;

    // 0x14105125b: mov rax, r14
    rax = v4694;

    // 0x14105125e: xor rax, r8
    rax = v4692;

    // 0x141051265: mov rcx, rax
    rcx = v4705;

    // 0x14105126c: mov rdx, rax
    rdx = v4705;

    // 0x141051283: mov r10, r14
    r10 = v4694;

    // 0x141051286: xor r10, r9
    r10 = v4741;

    // 0x14105128d: mov rcx, r10
    rcx = v4752;

    // 0x141051294: mov rax, r10
    rax = v4752;

    // 0x1410512b6: mov r9, r14
    r9 = v4694;

    // 0x1410512b9: xor r9, r8
    r9 = v4803;

    // 0x1410512c0: mov rcx, r9
    rcx = v4814;

    // 0x1410512c7: mov r10, r9
    r10 = v4814;

    // 0x1410512de: mov rdi, rcx
    rdi = v4845;

    // 0x141051308: mov r15, rsi
    r15 = v4509;

    // 0x14105130b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2933;

    // 0x141051312: mov r10, r12
    r10 = v4684;

    // 0x141051315: neg r10
    r10 = t98;

    // 0x141051322: sub r9, r12
    r9 = t99;

    // 0x141051330: mov rcx, rdi
    rcx = v4852;

    // 0x141051346: mov r11, r14
    r11 = v4694;

    // 0x141051349: xor r11, r8
    r11 = v4971;

    // 0x141051350: mov rcx, r11
    rcx = v4982;

    // 0x141051357: mov rbx, r11
    rbx = v4982;

    // 0x14105138d: mov r8, rsi
    r8 = v5055;

    // 0x14105139e: mov rsi, r14
    rsi = v4694;

    // 0x1410513a1: xor rsi, rdx
    rsi = v5075;

    // 0x1410513a8: mov rcx, rsi
    rcx = v5086;

    // 0x1410513b6: mov rdi, rsi
    rdi = v5086;

    // 0x1410513ca: mov rdx, rdi
    rdx = v5137;

    // 0x1410513d5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3970;

    // 0x1410513e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3987;

    // 0x1410513f3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4004;

    // 0x1410513ff: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4021;

    // 0x14105140b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4038;

    // 0x141051417: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4055;

    // 0x14105141f: mov rsi, r10
    rsi = v4918;

    // 0x141051422: sub rsi, r9
    rsi = v5238;

    // 0x141051432: add rdi, rsi
    rdi = t100;

    // 0x141051439: add r9, rdi
    r9 = v5266;

    // 0x14105143c: sub r10, r9
    r10 = v4918;

    // 0x141051449: mov rbx, r13
    rbx = v5236;

    // 0x14105144c: xor rbx, r11
    rbx = v5286;

    // 0x141051453: mov rcx, rbx
    rcx = v5297;

    // 0x14105145a: mov rax, rbx
    rax = v5297;

    // 0x14105146e: add r8, r10
    r8 = t101;

    // 0x141051482: mov rbx, r13
    rbx = v5236;

    // 0x141051485: xor rbx, r11
    rbx = v5347;

    // 0x14105148c: mov rcx, rbx
    rcx = v5358;

    // 0x141051493: mov r10, rbx
    r10 = v5358;

    // 0x1410514b1: mov r14, r13
    r14 = v5236;

    // 0x1410514b4: xor r14, r11
    r14 = v5405;

    // 0x1410514bb: mov rcx, r14
    rcx = v5416;

    // 0x1410514c2: mov rbx, r14
    rbx = v5416;

    // 0x1410514f3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2982;

    // 0x141051514: mov r15, r13
    r15 = v5236;

    // 0x141051517: xor r15, r10
    r15 = v5507;

    // 0x14105151e: mov rcx, r15
    rcx = v5518;

    // 0x141051525: mov r14, r15
    r14 = v5518;

    // 0x141051557: mov r15, r13
    r15 = v5236;

    // 0x14105155a: xor r15, r14
    r15 = v5591;

    // 0x141051561: mov rcx, r15
    rcx = v5602;

    // 0x141051568: mov r10, r15
    r10 = v5602;

    // 0x141051585: add rsi, r10
    rsi = t102;

    // 0x141051588: sub rsi, rdi
    rsi = v5669;

    // 0x14105158b: sub rsi, r8
    rsi = v5677;

    // 0x141051598: add rax, rsi
    rax = t103;

    // 0x14105159b: add r12, qword ptr [rbp - 0x90]
    r12 = t104;

    // 0x1410515a2: add r12, r9
    r12 = v5703;

    // 0x1410515a5: add r12, r8
    r12 = v5711;

    // 0x1410515b2: add rcx, r12
    rcx = t105;

    // 0x1410515b9: add rcx, rax
    rcx = v5729;

    // 0x1410515ca: mov r12, qword ptr [rbp - 0x70]
    r12 = v3056;

    // 0x1410515ce: mov rdx, r12
    rdx = v5762;

    // 0x1410515d1: and rdx, rax
    rdx = t106;

    // 0x1410515d4: add rdx, rdx
    rdx = t107;

    // 0x1410515d7: add rax, r12
    rax = t108;

    // 0x1410515da: mov rsi, rax
    rsi = v5781;

    // 0x1410515dd: sub rax, rdx
    rax = t109;

    // 0x1410515ea: mov r8, r12
    r8 = v5762;

    // 0x1410515ed: and r8, rdx
    r8 = t110;

    // 0x1410515f0: and rsi, rdx
    rsi = t111;

    // 0x1410515f3: and rax, rdx
    rax = t112;

    // 0x1410515f6: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3017;

    // 0x1410515fd: mov rdx, r15
    rdx = v5824;

    // 0x141051600: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3043;

    // 0x141051604: sub rdx, rcx
    rdx = t113;

    // 0x141051607: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4262;

    // 0x14105160b: imul rdi, rdx
    rdi = t114;

    // 0x14105160f: mov r9, r12
    r9 = v5762;

    // 0x141051612: shr r9, 0x26
    r9 = t115;

    // 0x141051616: mov rbx, r12
    rbx = v5762;

    // 0x141051619: shr rbx, 0x25
    rbx = t116;

    // 0x14105161d: and ebx, 0x1a3ccd0
    rbx = t117;

    // 0x141051629: seta r14b
    r14 = t118;

    // 0x14105162d: or r14d, ebx
    r14 = t119;

    // 0x141051633: adc r9d, 0
    r9 = t120;

    // 0x141051637: sub r9d, r14d
    r9 = t121;

    // 0x14105163a: add r9d, 0xd1e668
    r9 = t122;

    // 0x141051641: shl r9, 0x26
    r9 = t123;

    // 0x141051645: lea rsi, [rdi + rcx]
    rsi = t124;

    // 0x141051649: sub rax, rsi
    rax = t125;

    // 0x14105164c: add rax, r9
    rax = t126;

    // 0x141051657: add rdi, rax
    rdi = v5840;

    // 0x14105165a: sub rdx, rdi
    rdx = t127;

    // 0x141051667: mov r9, qword ptr [rbp - 0x50]
    r9 = v2809;

    // 0x14105166e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3069;

    // 0x141051675: sub r8, rsi
    r8 = t128;

    // 0x141051678: add r8, rdi
    r8 = t129;

    // 0x141051680: sub r8, rax
    r8 = v5996;

    // 0x141051683: sub r8, rdx
    r8 = v6008;

    // 0x141051686: mov rdi, r8
    rdi = v6016;

    // 0x141051693: add r8, rdi
    r8 = t130;

    // 0x1410516a0: imul rdi, r15
    rdi = t131;

    // 0x1410516a4: sub rdi, rsi
    rdi = t132;

    // 0x1410516a7: add rsi, rax
    rsi = v5937;

    // 0x1410516aa: sub rdi, rax
    rdi = v6042;

    // 0x1410516ad: add rsi, rdx
    rsi = v6050;

    // 0x1410516b0: sub rdi, rdx
    rdi = v6058;

    // 0x1410516b3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5055;

    // 0x1410516b7: or rdx, qword ptr [rbp - 0x40]
    rdx = v4936;

    // 0x1410516bf: add rsi, r8
    rsi = v6066;

    // 0x1410516c2: sub rdi, r8
    rdi = v6074;

    // 0x1410516c5: or r11, qword ptr [rbp - 0x10]
    r11 = v5633;

    // 0x1410516cd: add rdi, rsi
    rdi = v6095;

    // 0x1410516d0: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5031;

    // 0x1410516de: mov r14, qword ptr [rbp - 0x100]
    r14 = v3030;

    // 0x1410516e5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3097;

    // 0x1410516ec: sub r14, rcx
    r14 = t133;

    // 0x14105170c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4070;

    // 0x14105171b: mov r15, qword ptr [rbp - 0x98]
    r15 = v2792;

    // 0x141051722: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5741;

    // 0x14105172d: setne bl
    rbx = t134;

    // 0x141051730: or bl, r9b
    rbx = t134;

    // 0x141051733: and bl, r8b
    rbx = t134;

    // 0x141051739: or rdi, r11
    rdi = v6235;

    // 0x14105173c: imul rdi, r14
    rdi = v6143;

    // 0x141051740: add rdi, rcx
    rdi = t135;

    // 0x141051747: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2794;

    // 0x14105174e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5221;

    // 0x141051759: add rcx, rdi
    rcx = v6267;

    // 0x141051760: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3043;

    // 0x141051764: sub r13, rdi
    r13 = t136;

    // 0x14105176b: add r13, rdi
    r13 = v6302;

    // 0x141051772: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5206;

    // 0x141051776: sub rcx, r12
    rcx = t137;

    // 0x14105177d: add rcx, r12
    rcx = v5762;

    // 0x141051791: mov r8, qword ptr [rbp - 0x110]
    r8 = v3084;

    // 0x141051798: imul rdi, r8
    rdi = t138;

    // 0x1410517a0: add rdi, r8
    rdi = v6370;

    // 0x1410517aa: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3110;

    // 0x1410517b1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5176;

    // 0x1410517b8: sub rcx, rdi
    rcx = t139;

    // 0x1410517bf: add rcx, rdi
    rcx = v6399;

    // 0x1410517c9: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3123;

    // 0x1410517d0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5161;

    // 0x1410517d7: sub rcx, rdi
    rcx = t140;

    // 0x1410517de: add rcx, rdi
    rcx = v6434;

    // 0x1410517e8: mov r9, qword ptr [rbp - 0x138]
    r9 = v2807;

    // 0x1410517ef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5191;

    // 0x1410517f3: sub rcx, r9
    rcx = t141;

    // 0x1410517fa: add rcx, r9
    rcx = v6469;

    // 0x141051804: or rsi, qword ptr [rbp - 0x108]
    rsi = v2849;

    // 0x14105180b: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3136;

    // 0x141051812: sub rbx, r9
    rbx = t142;

    // 0x141051815: mov r14, qword ptr [rbp - 0x78]
    r14 = v4605;

    // 0x141051819: or rsi, r14
    rsi = v6504;

    // 0x14105181c: imul rsi, rbx
    rsi = v6513;

    // 0x14105182a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2809;

    // 0x141051831: sub rdi, r9
    rdi = t143;

    // 0x141051834: sub rdi, rsi
    rdi = t144;

    // 0x141051841: add r8, rdi
    r8 = t145;

    // 0x141051848: lea rdx, [rsi + r9]
    rdx = t146;

    // 0x14105184c: mov rdi, rbx
    rdi = v6513;

    // 0x141051852: add rdx, r8
    rdx = v6575;

    // 0x141051855: sub rdi, r8
    rdi = v6579;

    // 0x14105185c: add rdi, rdx
    rdi = v6587;

    // 0x141051866: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4085;

    // 0x14105186d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4634;

    // 0x141051874: sub rsi, rcx
    rsi = t147;

    // 0x141051881: add rdx, rsi
    rdx = t148;

    // 0x141051888: add rdx, rcx
    rdx = v6626;

    // 0x14105188b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5137;

    // 0x14105188f: sub rcx, rdx
    rcx = t149;

    // 0x14105189c: add rsi, rcx
    rsi = t150;

    // 0x14105189f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5055;

    // 0x1410518a7: sub rax, rdx
    rax = t151;

    // 0x1410518aa: mov r8, qword ptr [rbp - 0x90]
    r8 = v3000;

    // 0x1410518b1: sub rax, rsi
    rax = v6686;

    // 0x1410518b4: sub rax, r8
    rax = t152;

    // 0x1410518c1: add rdi, rax
    rdi = t153;

    // 0x1410518c4: add rdx, r8
    rdx = t154;

    // 0x1410518c7: add rdx, rsi
    rdx = v6722;

    // 0x1410518d4: add rax, rdx
    rax = t155;

    // 0x1410518db: add rax, rdi
    rax = v6740;

    // 0x141051918: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3071;

    // 0x14105192f: add rdx, rax
    rdx = v6827;

    // 0x14105194d: mov r8, qword ptr [rbp - 0x80]
    r8 = v4262;

    // 0x141051951: imul rsi, r8
    rsi = t156;

    // 0x14105195f: add rdx, rsi
    rdx = t157;

    // 0x14105196a: sub rsi, rdx
    rsi = v6860;

    // 0x14105196d: lea rdi, [rsi + rax]
    rdi = t158;

    // 0x141051975: sub rsi, rdi
    rsi = v6878;

    // 0x141051982: add r9, rsi
    r9 = t159;

    // 0x14105198a: imul r8, rax
    r8 = t160;

    // 0x14105198e: sub rsi, r9
    rsi = v6892;

    // 0x141051991: add rax, rsi
    rax = t161;

    // 0x141051998: sub rsi, rax
    rsi = v6918;

    // 0x1410519a5: add r10, rsi
    r10 = t162;

    // 0x1410519ac: add r8, rbx
    r8 = t163;

    // 0x1410519af: add r8, rdx
    r8 = v6960;

    // 0x1410519b2: add r8, rdi
    r8 = v6968;

    // 0x1410519b5: add r8, r9
    r8 = v6976;

    // 0x1410519b8: add r8, rax
    r8 = v6984;

    // 0x1410519bb: add r8, r10
    r8 = v6992;

    // 0x1410519c8: add rax, r8
    rax = t164;

    // 0x1410519cb: add rax, qword ptr [rbp - 0x18]
    rax = t165;

    // 0x1410519cf: mov r12, r15
    r12 = v6193;

    // 0x1410519d9: pop rbp
    rbp = v2057;

    // 0x1403aa187: mov rsp, r12
    rsp = v7026;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6122;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6248;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6283;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6316;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6349;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6380;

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
    rbp = v6415;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6450;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6485;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6607;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403aa197: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t166;
    *(uint8_t*)0x7fff001fee4e = t167;
    *(uint8_t*)0x7fff001fee4d = t168;
    *(uint8_t*)0x7fff001fee4c = t169;
    *(uint8_t*)0x7fff001fee4b = t170;
    *(uint8_t*)0x7fff001fee4a = t171;
    *(uint8_t*)0x7fff001fee49 = t172;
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
    *(uint8_t*)0x7fff001fee77 = t173;
    *(uint8_t*)0x7fff001fee76 = t174;
    *(uint8_t*)0x7fff001fee75 = t175;
    *(uint8_t*)0x7fff001fee74 = t176;
    *(uint8_t*)0x7fff001fee73 = t177;
    *(uint8_t*)0x7fff001fee72 = t178;
    *(uint8_t*)0x7fff001fee71 = t179;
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
    *(uint8_t*)0x7fff001fee97 = t180;
    *(uint8_t*)0x7fff001fee96 = t181;
    *(uint8_t*)0x7fff001fee95 = t182;
    *(uint8_t*)0x7fff001fee94 = t183;
    *(uint8_t*)0x7fff001fee93 = t184;
    *(uint8_t*)0x7fff001fee92 = t185;
    *(uint8_t*)0x7fff001fee91 = t186;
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
    *(uint8_t*)0x7fff001feecf = t187;
    *(uint8_t*)0x7fff001feece = t188;
    *(uint8_t*)0x7fff001feecd = t189;
    *(uint8_t*)0x7fff001feecc = t190;
    *(uint8_t*)0x7fff001feecb = t191;
    *(uint8_t*)0x7fff001feeca = t192;
    *(uint8_t*)0x7fff001feec9 = t193;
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
    *(uint8_t*)0x7fff001fee27 = t194;
    *(uint8_t*)0x7fff001fee26 = t195;
    *(uint8_t*)0x7fff001fee25 = t196;
    *(uint8_t*)0x7fff001fee24 = t197;
    *(uint8_t*)0x7fff001fee23 = t198;
    *(uint8_t*)0x7fff001fee22 = t199;
    *(uint8_t*)0x7fff001fee21 = t200;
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
    *(uint8_t*)0x7fff001fef2f = t201;
    *(uint8_t*)0x7fff001fef2e = t202;
    *(uint8_t*)0x7fff001fef2d = t203;
    *(uint8_t*)0x7fff001fef2c = t204;
    *(uint8_t*)0x7fff001fef2b = t205;
    *(uint8_t*)0x7fff001fef2a = t206;
    *(uint8_t*)0x7fff001fef29 = t207;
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
    *(uint8_t*)0x7fff001fef3f = t208;
    *(uint8_t*)0x7fff001fef3e = t209;
    *(uint8_t*)0x7fff001fef3d = t210;
    *(uint8_t*)0x7fff001fef3c = t211;
    *(uint8_t*)0x7fff001fef3b = t212;
    *(uint8_t*)0x7fff001fef3a = t213;
    *(uint8_t*)0x7fff001fef39 = t214;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t215;
    *(uint8_t*)0x7fff001fef46 = t216;
    *(uint8_t*)0x7fff001fef45 = t217;
    *(uint8_t*)0x7fff001fef44 = t218;
    *(uint8_t*)0x7fff001fef43 = t219;
    *(uint8_t*)0x7fff001fef42 = t220;
    *(uint8_t*)0x7fff001fef41 = t221;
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
    *(uint8_t*)0x7fff001fef67 = t222;
    *(uint8_t*)0x7fff001fef66 = t223;
    *(uint8_t*)0x7fff001fef65 = t224;
    *(uint8_t*)0x7fff001fef64 = t225;
    *(uint8_t*)0x7fff001fef63 = t226;
    *(uint8_t*)0x7fff001fef62 = t227;
    *(uint8_t*)0x7fff001fef61 = t228;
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
    *(uint8_t*)0x7fff001fef97 = t229;
    *(uint8_t*)0x7fff001fef96 = t230;
    *(uint8_t*)0x7fff001fef95 = t231;
    *(uint8_t*)0x7fff001fef94 = t232;
    *(uint8_t*)0x7fff001fef93 = t233;
    *(uint8_t*)0x7fff001fef92 = t234;
    *(uint8_t*)0x7fff001fef91 = t235;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t236;
    *(uint8_t*)0x7fff001fef9e = t237;
    *(uint8_t*)0x7fff001fef9d = t238;
    *(uint8_t*)0x7fff001fef9c = t239;
    *(uint8_t*)0x7fff001fef9b = t240;
    *(uint8_t*)0x7fff001fef9a = t241;
    *(uint8_t*)0x7fff001fef99 = t242;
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
    *(uint8_t*)0x7fff001fefb7 = t243;
    *(uint8_t*)0x7fff001fefb6 = t244;
    *(uint8_t*)0x7fff001fefb5 = t245;
    *(uint8_t*)0x7fff001fefb4 = t246;
    *(uint8_t*)0x7fff001fefb3 = t247;
    *(uint8_t*)0x7fff001fefb2 = t248;
    *(uint8_t*)0x7fff001fefb1 = t249;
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

    // 0x1403d2a79: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414e59c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414e59d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141050be9: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141050bfc: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2794;

    // 0x141050c1a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t250;
    *(uint8_t*)0x7fff001fecfe = t251;
    *(uint8_t*)0x7fff001fecfd = t252;
    *(uint8_t*)0x7fff001fecfc = t253;
    *(uint8_t*)0x7fff001fecfb = t254;
    *(uint8_t*)0x7fff001fecfa = t255;
    *(uint8_t*)0x7fff001fecf9 = t256;
    *(uint64_t*)0x7fff001fecf8 = v2807;

    // 0x141050c2d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf938a7b5d8f8d3f7;

    // 0x141050c36: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2849;

    // 0x141050c4a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf938a7b5d8f8d3f8;

    // 0x141050c54: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2881;

    // 0x141050c6a: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xc05e878b1b975b85;

    // 0x141050c6d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141050c7e: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xc05e878b1b975b86;

    // 0x141050ca2: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x79203630bd3e394a;

    // 0x141050cb3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x17;
    *(uint8_t*)0x7fff001feda6 = 0xa2;
    *(uint8_t*)0x7fff001feda5 = 0x68;
    *(uint8_t*)0x7fff001feda4 = 0xda;
    *(uint8_t*)0x7fff001feda3 = 0xf5;
    *(uint8_t*)0x7fff001feda2 = 0x74;
    *(uint8_t*)0x7fff001feda1 = 0x52;
    *(uint64_t*)0x7fff001feda0 = v3000;

    // 0x141050cc2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t257;
    *(uint8_t*)0x7fff001fed46 = t258;
    *(uint8_t*)0x7fff001fed45 = t259;
    *(uint8_t*)0x7fff001fed44 = t260;
    *(uint8_t*)0x7fff001fed43 = t261;
    *(uint8_t*)0x7fff001fed42 = t262;
    *(uint8_t*)0x7fff001fed41 = t263;
    *(uint64_t*)0x7fff001fed40 = v3017;

    // 0x141050ccd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t264;
    *(uint8_t*)0x7fff001fed36 = t265;
    *(uint8_t*)0x7fff001fed35 = t266;
    *(uint8_t*)0x7fff001fed34 = t267;
    *(uint8_t*)0x7fff001fed33 = t268;
    *(uint8_t*)0x7fff001fed32 = t269;
    *(uint8_t*)0x7fff001fed31 = t270;
    *(uint64_t*)0x7fff001fed30 = v3030;

    // 0x141050cd8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t271;
    *(uint8_t*)0x7fff001fedde = t272;
    *(uint8_t*)0x7fff001feddd = t273;
    *(uint8_t*)0x7fff001feddc = t274;
    *(uint8_t*)0x7fff001feddb = t275;
    *(uint8_t*)0x7fff001fedda = t276;
    *(uint8_t*)0x7fff001fedd9 = t277;
    *(uint64_t*)0x7fff001fedd8 = v3043;

    // 0x141050ce3: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t278;
    *(uint8_t*)0x7fff001fedc6 = t279;
    *(uint8_t*)0x7fff001fedc5 = t280;
    *(uint8_t*)0x7fff001fedc4 = t281;
    *(uint8_t*)0x7fff001fedc3 = t282;
    *(uint8_t*)0x7fff001fedc2 = t283;
    *(uint8_t*)0x7fff001fedc1 = t284;
    *(uint64_t*)0x7fff001fedc0 = v3056;

    // 0x141050cf5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3071;

    // 0x141050d03: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t285;
    *(uint8_t*)0x7fff001fed26 = t286;
    *(uint8_t*)0x7fff001fed25 = t287;
    *(uint8_t*)0x7fff001fed24 = t288;
    *(uint8_t*)0x7fff001fed23 = t289;
    *(uint8_t*)0x7fff001fed22 = t290;
    *(uint8_t*)0x7fff001fed21 = t291;
    *(uint64_t*)0x7fff001fed20 = v3084;

    // 0x141050d11: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t292;
    *(uint8_t*)0x7fff001fed3e = t293;
    *(uint8_t*)0x7fff001fed3d = t294;
    *(uint8_t*)0x7fff001fed3c = t295;
    *(uint8_t*)0x7fff001fed3b = t296;
    *(uint8_t*)0x7fff001fed3a = t297;
    *(uint8_t*)0x7fff001fed39 = t298;
    *(uint64_t*)0x7fff001fed38 = v3097;

    // 0x141050d1f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t299;
    *(uint8_t*)0x7fff001fed1e = t300;
    *(uint8_t*)0x7fff001fed1d = t301;
    *(uint8_t*)0x7fff001fed1c = t302;
    *(uint8_t*)0x7fff001fed1b = t303;
    *(uint8_t*)0x7fff001fed1a = t304;
    *(uint8_t*)0x7fff001fed19 = t305;
    *(uint64_t*)0x7fff001fed18 = v3110;

    // 0x141050d2d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t306;
    *(uint8_t*)0x7fff001fed0e = t307;
    *(uint8_t*)0x7fff001fed0d = t308;
    *(uint8_t*)0x7fff001fed0c = t309;
    *(uint8_t*)0x7fff001fed0b = t310;
    *(uint8_t*)0x7fff001fed0a = t311;
    *(uint8_t*)0x7fff001fed09 = t312;
    *(uint64_t*)0x7fff001fed08 = v3123;

    // 0x141050d3b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t313;
    *(uint8_t*)0x7fff001fed06 = t314;
    *(uint8_t*)0x7fff001fed05 = t315;
    *(uint8_t*)0x7fff001fed04 = t316;
    *(uint8_t*)0x7fff001fed03 = t317;
    *(uint8_t*)0x7fff001fed02 = t318;
    *(uint8_t*)0x7fff001fed01 = t319;
    *(uint64_t*)0x7fff001fed00 = v3136;

    // 0x141050d46: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3149;

    // 0x141050d98: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2933;

    // 0x141050dc3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3069;

    // 0x141050e5f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3472;

    // 0x141050e70: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x7;
    *(uint8_t*)0x7fff001fede6 = 0x2d;
    *(uint8_t*)0x7fff001fede5 = 0x4e;
    *(uint8_t*)0x7fff001fede4 = 0x6b;
    *(uint8_t*)0x7fff001fede3 = 0xf7;
    *(uint8_t*)0x7fff001fede2 = 0x9c;
    *(uint8_t*)0x7fff001fede1 = 0x79;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x141050e84: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3521;

    // 0x141050ea5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3559;

    // 0x141050ec6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3597;

    // 0x141050ee7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3635;

    // 0x141050f08: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x141050ffd: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2982;

    // 0x14105100c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3970;

    // 0x141051018: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3987;

    // 0x141051024: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4004;

    // 0x141051030: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4021;

    // 0x14105103c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4038;

    // 0x141051048: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4055;

    // 0x141051050: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4070;

    // 0x14105105a: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t320;
    *(uint8_t*)0x7fff001fed56 = t321;
    *(uint8_t*)0x7fff001fed55 = t322;
    *(uint8_t*)0x7fff001fed54 = t323;
    *(uint8_t*)0x7fff001fed53 = t324;
    *(uint8_t*)0x7fff001fed52 = t325;
    *(uint8_t*)0x7fff001fed51 = t326;
    *(uint64_t*)0x7fff001fed50 = v4085;

    // 0x1410510a2: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3433;

    // 0x1410510bc: cmp r15, rax
    *(bytes<0>*)<sym> = t327;

    // 0x1410510ee: and r14d, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x1410510f4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t329;
    *(uint8_t*)0x7fff001fedb6 = t330;
    *(uint8_t*)0x7fff001fedb5 = t331;
    *(uint8_t*)0x7fff001fedb4 = t332;
    *(uint8_t*)0x7fff001fedb3 = t333;
    *(uint8_t*)0x7fff001fedb2 = t334;
    *(uint8_t*)0x7fff001fedb1 = t335;
    *(uint64_t*)0x7fff001fedb0 = v4262;

    // 0x1410511ce: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4515;

    // 0x14105121b: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4605;

    // 0x141051229: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t336;
    *(uint8_t*)0x7fff001fed66 = t337;
    *(uint8_t*)0x7fff001fed65 = t338;
    *(uint8_t*)0x7fff001fed64 = t339;
    *(uint8_t*)0x7fff001fed63 = t340;
    *(uint8_t*)0x7fff001fed62 = t341;
    *(uint8_t*)0x7fff001fed61 = t342;
    *(uint64_t*)0x7fff001fed60 = v4634;

    // 0x1410512e1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x80;
    *(uint8_t*)0x7fff001fed8e = 0xcd;
    *(uint8_t*)0x7fff001fed8d = 0x11;
    *(uint8_t*)0x7fff001fed8c = 0xbf;
    *(uint8_t*)0x7fff001fed8b = 0x8b;
    *(uint8_t*)0x7fff001fed8a = 0x57;
    *(uint8_t*)0x7fff001fed89 = 0xd2;
    *(uint64_t*)0x7fff001fed88 = v4845;

    // 0x1410512ff: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x72;
    *(uint8_t*)0x7fff001fed7e = 0x4a;
    *(uint8_t*)0x7fff001fed7d = 0xd1;
    *(uint8_t*)0x7fff001fed7c = 0xcf;
    *(uint8_t*)0x7fff001fed7b = 0x31;
    *(uint8_t*)0x7fff001fed7a = 0x16;
    *(uint8_t*)0x7fff001fed79 = 0xbd;
    *(uint64_t*)0x7fff001fed78 = v4885;

    // 0x141051328: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4936;

    // 0x141051378: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb;
    *(uint8_t*)0x7fff001fed96 = 0x83;
    *(uint8_t*)0x7fff001fed95 = 0xc4;
    *(uint8_t*)0x7fff001fed94 = 0xca;
    *(uint8_t*)0x7fff001fed93 = 0x5a;
    *(uint8_t*)0x7fff001fed92 = 0x80;
    *(uint8_t*)0x7fff001fed91 = 0x71;
    *(uint64_t*)0x7fff001fed90 = v5031;

    // 0x141051390: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5055;

    // 0x1410513af: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1410513cd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xa4;
    *(uint8_t*)0x7fff001fedee = 0x1e;
    *(uint8_t*)0x7fff001feded = 0x98;
    *(uint8_t*)0x7fff001fedec = 0xfd;
    *(uint8_t*)0x7fff001fedeb = 0x41;
    *(uint8_t*)0x7fff001fedea = 0x62;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v5137;

    // 0x1410513dd: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5161;

    // 0x1410513ec: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5176;

    // 0x1410513fb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5191;

    // 0x141051407: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5206;

    // 0x141051413: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5221;

    // 0x141051547: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9288fc1b8d01f167;

    // 0x141051577: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5633;

    // 0x1410515bc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t343;
    *(uint8_t*)0x7fff001fee1e = t344;
    *(uint8_t*)0x7fff001fee1d = t345;
    *(uint8_t*)0x7fff001fee1c = t346;
    *(uint8_t*)0x7fff001fee1b = t347;
    *(uint8_t*)0x7fff001fee1a = t348;
    *(uint8_t*)0x7fff001fee19 = t349;
    *(uint64_t*)0x7fff001fee18 = v5741;

    // 0x14105161d: and ebx, 0x1a3ccd0
    *(bytes<0>*)<sym> = t350;

    // 0x141051626: cmp rax, rsi
    *(bytes<0>*)<sym> = t351;

    // 0x14105162d: or r14d, ebx
    *(bytes<0>*)<sym> = t352;

    // 0x141051630: cmp rsi, r8
    *(bytes<0>*)<sym> = t353;

    // 0x141051633: adc r9d, 0
    *(bytes<0>*)<sym> = t354;

    // 0x141051637: sub r9d, r14d
    *(bytes<0>*)<sym> = t355;

    // 0x14105163a: add r9d, 0xd1e668
    *(bytes<0>*)<sym> = t356;

    // 0x141051726: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t357;
    *(uint8_t*)0x7fff001fee46 = t358;
    *(uint8_t*)0x7fff001fee45 = t359;
    *(uint8_t*)0x7fff001fee44 = t360;
    *(uint8_t*)0x7fff001fee43 = t361;
    *(uint8_t*)0x7fff001fee42 = t362;
    *(uint8_t*)0x7fff001fee41 = t363;
    *(uint64_t*)0x7fff001fee40 = v6195;

    // 0x141051729: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
    *(uint64_t*)0x7fff001fee48 = v6122;

    // 0x141051743: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
    *(uint64_t*)0x7fff001fee70 = v6248;

    // 0x14105175c: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6283;

    // 0x14105176e: mov qword ptr [r15 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
    *(uint64_t*)0x7fff001fee90 = v6316;

    // 0x141051780: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t385;
    *(uint8_t*)0x7fff001feece = t386;
    *(uint8_t*)0x7fff001feecd = t387;
    *(uint8_t*)0x7fff001feecc = t388;
    *(uint8_t*)0x7fff001feecb = t389;
    *(uint8_t*)0x7fff001feeca = t390;
    *(uint8_t*)0x7fff001feec9 = t391;
    *(uint64_t*)0x7fff001feec8 = v6349;

    // 0x1410517a3: mov qword ptr [r15 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v6380;

    // 0x1410517c2: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
    *(uint64_t*)0x7fff001fef60 = v6415;

    // 0x1410517e1: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v6450;

    // 0x1410517fd: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
    *(uint64_t*)0x7fff001fef98 = v6485;

    // 0x14105185f: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
    *(uint64_t*)0x7fff001fefb0 = v6607;

    // 0x1410518de: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t427;
    *(uint8_t*)0x7fff001fefde = t428;
    *(uint8_t*)0x7fff001fefdd = t429;
    *(uint8_t*)0x7fff001fefdc = t430;
    *(uint8_t*)0x7fff001fefdb = t431;
    *(uint8_t*)0x7fff001fefda = t432;
    *(uint8_t*)0x7fff001fefd9 = t433;
    *(uint64_t*)0x7fff001fefd8 = v6752;

    // 0x1410518ff: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x29;
    *(uint8_t*)0x7fff001fefe6 = 0x8a;
    *(uint8_t*)0x7fff001fefe5 = 0x23;
    *(uint8_t*)0x7fff001fefe4 = 0x55;
    *(uint8_t*)0x7fff001fefe3 = 0x9f;
    *(uint8_t*)0x7fff001fefe2 = 0x7e;
    *(uint8_t*)0x7fff001fefe1 = 0x3a;
    *(uint64_t*)0x7fff001fefe0 = v6782;

    // 0x141051932: mov qword ptr [r15 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0x2f;
    *(uint64_t*)0x7fff001fefe8 = v6835;

    // 0x1403aa18a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x1403aa18f;

    // 0x1403aa197: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x1403aa19b;

    // 0x182c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
