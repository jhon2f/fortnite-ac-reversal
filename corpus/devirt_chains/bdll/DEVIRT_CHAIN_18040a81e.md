# Devirtualized pseudocode — chain bdll_18040a81e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040a81e` |
| seed | `0x20f79c3465185ef6` |
| insns_emulated | `3450` |
| expected_insns | `742` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b227a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 743 |
| raw mem_writes | 6320 |
| stmts after lifting | 1943 |
| constant-only writes before fold | 1180 |
| constant-only writes after fold  | 1180 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 569 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b227c
```

## CSE common sub-expressions

```
    t1 = (v3218 - v3008)
    t2 = (v3335 - v3328)
    t3 = (v3345 + v3337)
    t4 = (v3328 + v3008)
    t5 = (v3359 + v3355)
    t6 = (v3410 - v3403)
    t7 = (v3420 + v3412)
    t8 = (v3403 + v3008)
    t9 = (v3434 + v3430)
   t10 = (v3220 - v3476)
   t11 = (v3491 + v3483)
   t12 = (v3476 + v3008)
   t13 = (v3516 + v3501)
   t14 = (v3647 - v2820)
   t15 = (v3649 - v3640)
   t16 = (v3676 + v3668)
   t17 = (v3699 - v3686)
   t18 = (v3715 + v3707)
   t19 = (v3725 + v3686)
   t20 = (v3837 ^ v3835)
   t21 = (v3839 * v3835)
   t22 = (v3850 >> 0x3c)
   t23 = (v3876 >> 0x1a)
   t24 = zext<?>(v3887)
   t25 = (v3880 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
   t26 = (v3890 ^ v3846)
   t27 = (v3914 * v3835)
   t28 = (v3927 ^ v3925)
   t29 = (v3929 * v3925)
   t30 = (v3940 >> 0x3c)
   t31 = (v3949 >> 0x1a)
   t32 = zext<?>(v3960)
   t33 = (v3953 >> (zext<64>(extract<7:0>(v3942)) & 0x3f))
   t34 = (v3963 ^ v3936)
   t35 = (v3970 * v3925)
   t36 = (v3977 ^ v3921)
   t37 = (v3988 + v3981)
   t38 = (v4000 ^ v3998)
   t39 = (v4002 * v3998)
   t40 = (v4013 >> 0x3c)
   t41 = (v4022 >> 0x1a)
   t42 = zext<?>(v4033)
   t43 = (v4026 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
   t44 = (v4036 ^ v4009)
   t45 = (v4043 * v3998)
   t46 = (v4050 ^ v3921)
   t47 = (v4061 ^ v4054)
   t48 = (v4072 ^ v4070)
   t49 = (v4074 * v4070)
   t50 = (v4085 >> 0x3c)
   t51 = (v4094 >> 0x1a)
   t52 = zext<?>(v4105)
   t53 = (v4098 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t54 = (v4108 ^ v4081)
   t55 = (v4115 * v4070)
   t56 = (v4122 ^ v3921)
   t57 = (v4133 ^ v4126)
   t58 = (v4135 | v4063)
   t59 = concat(0x0, ((v4175 == 1) ? 0x1 : 0x0))
   t60 = (v2805 ^ v4179)
   t61 = (v4181 * v4179)
   t62 = (v4192 >> 0x3c)
   t63 = (v4201 >> 0x1a)
   t64 = zext<?>(v4212)
   t65 = (v4205 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
   t66 = (v4215 ^ v4188)
   t67 = (v4222 * v4179)
   t68 = (v4229 ^ v3921)
   t69 = concat(0x0, ((v4248 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4254)
   t71 = (v3990 * v4262)
   t72 = (v4428 - v4413)
   t73 = (v4451 + v4413)
   t74 = (v4772 - v4779)
   t75 = (v4795 + v4787)
   t76 = (v4894 - v4779)
   t77 = (v5286 - v4779)
   t78 = (v5317 + v5309)
   t79 = (v4779 + v2792)
   t80 = (v5351 + v5343)
   t81 = (v5408 - v5415)
   t82 = (v5425 + v5417)
   t83 = (v5500 - v5496)
   t84 = (v5516 + v5508)
   t85 = (v5562 - v5564)
   t86 = (v5574 + v5564)
   t87 = (v5597 - v5599)
   t88 = -(v5599)
   t89 = (v5615 - v5609)
   t90 = (v5635 + v5599)
   t91 = (v5661 * v5655)
   t92 = (v5669 * v5663)
   t93 = (v5671 + v5657)
   t94 = (v5663 * v5651)
   t95 = (v5687 + v5683)
   t96 = (v5699 + v5691)
   t97 = (v5707 * v5699)
   t98 = (v5709 + v5691)
   t99 = (v5675 + v5703)
  t100 = (v5713 - v5703)
  t101 = concat(extract<63:8>(v5884), 0x1)
  t102 = concat(extract<63:8>(v5884), 0x0)
  t103 = (v6205 * v6207)
  t104 = (v6213 * v6207)
  t105 = (v6219 + v6215)
  t106 = (v6215 - v6229)
  t107 = (v6241 + v6233)
  t108 = (v6263 + v6255)
  t109 = (v6285 + v6277)
  t110 = (v6209 + v2939)
  t111 = (v6299 + v6229)
  t112 = (v6331 + v5385)
  t113 = (v6347 + v6339)
  t114 = (v6535 * v6533)
  t115 = (v6541 >> 0x20)
  t116 = (v6550 >> 0x3c)
  t117 = (v6543 >> (zext<64>(extract<7:0>(v6552)) & 0x3f))
  t118 = (v6559 ^ v6537)
  t119 = (v6568 * v6533)
  t120 = (v6575 ^ v6531)
  t121 = (v6586 * v6579)
  t122 = -(v6588)
  t123 = (v6604 * v6579)
  t124 = -(v6606)
  t125 = (v6622 * v6579)
  t126 = -(v6624)
  t127 = (v6640 * v6579)
  t128 = (v6646 ^ v6531)
  t129 = (v6648 ^ v6642)
  t130 = (v6662 * v6579)
  t131 = (v6668 - v6664)
  t132 = extract<63:56>(v2059)
  t133 = extract<55:48>(v2059)
  t134 = extract<47:40>(v2059)
  t135 = extract<39:32>(v2059)
  t136 = extract<31:24>(v2059)
  t137 = extract<23:16>(v2059)
  t138 = extract<15:8>(v2059)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2247)
  t189 = extract<55:48>(v2247)
  t190 = extract<47:40>(v2247)
  t191 = extract<39:32>(v2247)
  t192 = extract<31:24>(v2247)
  t193 = extract<23:16>(v2247)
  t194 = extract<15:8>(v2247)
  t195 = extract<63:56>(v2058)
  t196 = extract<55:48>(v2058)
  t197 = extract<47:40>(v2058)
  t198 = extract<39:32>(v2058)
  t199 = extract<31:24>(v2058)
  t200 = extract<23:16>(v2058)
  t201 = extract<15:8>(v2058)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2807)
  t217 = extract<55:48>(v2807)
  t218 = extract<47:40>(v2807)
  t219 = extract<39:32>(v2807)
  t220 = extract<31:24>(v2807)
  t221 = extract<23:16>(v2807)
  t222 = extract<15:8>(v2807)
  t223 = extract<63:56>(v2956)
  t224 = extract<55:48>(v2956)
  t225 = extract<47:40>(v2956)
  t226 = extract<39:32>(v2956)
  t227 = extract<31:24>(v2956)
  t228 = extract<23:16>(v2956)
  t229 = extract<15:8>(v2956)
  t230 = extract<63:56>(v2969)
  t231 = extract<55:48>(v2969)
  t232 = extract<47:40>(v2969)
  t233 = extract<39:32>(v2969)
  t234 = extract<31:24>(v2969)
  t235 = extract<23:16>(v2969)
  t236 = extract<15:8>(v2969)
  t237 = extract<63:56>(v2982)
  t238 = extract<55:48>(v2982)
  t239 = extract<47:40>(v2982)
  t240 = extract<39:32>(v2982)
  t241 = extract<31:24>(v2982)
  t242 = extract<23:16>(v2982)
  t243 = extract<15:8>(v2982)
  t244 = extract<63:56>(v3012)
  t245 = extract<55:48>(v3012)
  t246 = extract<47:40>(v3012)
  t247 = extract<39:32>(v3012)
  t248 = extract<31:24>(v3012)
  t249 = extract<23:16>(v3012)
  t250 = extract<15:8>(v3012)
  t251 = extract<63:56>(v3008)
  t252 = extract<55:48>(v3008)
  t253 = extract<47:40>(v3008)
  t254 = extract<39:32>(v3008)
  t255 = extract<31:24>(v3008)
  t256 = extract<23:16>(v3008)
  t257 = extract<15:8>(v3008)
  t258 = extract<31:0>(v3852)
  t259 = extract<31:0>(v3942)
  t260 = extract<31:0>(v4015)
  t261 = extract<31:0>(v4087)
  t262 = extract<31:0>(v4194)
  t263 = (v4233 - v4240)
  t264 = (extract<31:0>(v4252) & extract<31:0>(v4177))
  t265 = extract<63:56>(v4255)
  t266 = extract<55:48>(v4255)
  t267 = extract<47:40>(v4255)
  t268 = extract<39:32>(v4255)
  t269 = extract<31:24>(v4254)
  t270 = extract<23:16>(v4254)
  t271 = extract<15:8>(v4254)
  t272 = extract<63:56>(v5385)
  t273 = extract<55:48>(v5385)
  t274 = extract<47:40>(v5385)
  t275 = extract<39:32>(v5385)
  t276 = extract<31:24>(v5385)
  t277 = extract<23:16>(v5385)
  t278 = extract<15:8>(v5385)
  t279 = extract<63:56>(v5578)
  t280 = extract<55:48>(v5578)
  t281 = extract<47:40>(v5578)
  t282 = extract<39:32>(v5578)
  t283 = extract<31:24>(v5578)
  t284 = extract<23:16>(v5578)
  t285 = extract<15:8>(v5578)
  t286 = extract<63:56>(v5816)
  t287 = extract<55:48>(v5816)
  t288 = extract<47:40>(v5816)
  t289 = extract<39:32>(v5816)
  t290 = extract<31:24>(v5816)
  t291 = extract<23:16>(v5816)
  t292 = extract<15:8>(v5816)
  t293 = extract<63:56>(v5446)
  t294 = extract<55:48>(v5446)
  t295 = extract<47:40>(v5446)
  t296 = extract<39:32>(v5446)
  t297 = extract<31:24>(v5446)
  t298 = extract<23:16>(v5446)
  t299 = extract<15:8>(v5446)
  t300 = extract<63:56>(v5538)
  t301 = extract<55:48>(v5538)
  t302 = extract<47:40>(v5538)
  t303 = extract<39:32>(v5538)
  t304 = extract<31:24>(v5538)
  t305 = extract<23:16>(v5538)
  t306 = extract<15:8>(v5538)
  t307 = extract<63:56>(v5643)
  t308 = extract<55:48>(v5643)
  t309 = extract<47:40>(v5643)
  t310 = extract<39:32>(v5643)
  t311 = extract<31:24>(v5643)
  t312 = extract<23:16>(v5643)
  t313 = extract<15:8>(v5643)
  t314 = extract<63:56>(v5741)
  t315 = extract<55:48>(v5741)
  t316 = extract<47:40>(v5741)
  t317 = extract<39:32>(v5741)
  t318 = extract<31:24>(v5741)
  t319 = extract<23:16>(v5741)
  t320 = extract<15:8>(v5741)
  t321 = extract<63:56>(v5884)
  t322 = extract<55:48>(v5884)
  t323 = extract<47:40>(v5884)
  t324 = extract<39:32>(v5884)
  t325 = extract<31:24>(v5884)
  t326 = extract<23:16>(v5884)
  t327 = extract<15:8>(v5884)
  t328 = extract<63:56>(v6407)
  t329 = extract<55:48>(v6407)
  t330 = extract<47:40>(v6407)
  t331 = extract<39:32>(v6407)
  t332 = extract<31:24>(v6407)
  t333 = extract<23:16>(v6407)
  t334 = extract<15:8>(v6407)
  t335 = extract<63:56>(v6411)
  t336 = extract<55:48>(v6411)
  t337 = extract<47:40>(v6411)
  t338 = extract<39:32>(v6411)
  t339 = extract<31:24>(v6411)
  t340 = extract<23:16>(v6411)
  t341 = extract<15:8>(v6411)
  t342 = extract<63:56>(v6427)
  t343 = extract<55:48>(v6427)
  t344 = extract<47:40>(v6427)
  t345 = extract<39:32>(v6427)
  t346 = extract<31:24>(v6427)
  t347 = extract<23:16>(v6427)
  t348 = extract<15:8>(v6427)
  t349 = extract<63:56>(v6385)
  t350 = extract<55:48>(v6385)
  t351 = extract<47:40>(v6385)
  t352 = extract<39:32>(v6385)
  t353 = extract<31:24>(v6385)
  t354 = extract<23:16>(v6385)
  t355 = extract<63:56>(v6419)
  t356 = extract<55:48>(v6419)
  t357 = extract<47:40>(v6419)
  t358 = extract<39:32>(v6419)
  t359 = extract<31:24>(v6419)
  t360 = extract<23:16>(v6419)
  t361 = extract<15:8>(v6419)
  t362 = extract<7:0>(v6664)
  t363 = (0x2 * extract<7:0>(v6664))
  t364 = (0x3 * extract<7:0>(v6664))
  t365 = (0x4 * extract<7:0>(v6664))
  t366 = (0x5 * extract<7:0>(v6664))
  t367 = (0x6 * extract<7:0>(v6664))
  t368 = (0x7 * extract<7:0>(v6664))
  t369 = (0x8 * extract<7:0>(v6664))
  t370 = (0x9 * extract<7:0>(v6664))
  t371 = (0xa * extract<7:0>(v6664))
  t372 = (0xb * extract<7:0>(v6664))
  t373 = (0xc * extract<7:0>(v6664))
  t374 = (0xd * extract<7:0>(v6664))
  t375 = (0xe * extract<7:0>(v6664))
  t376 = (0xf * extract<7:0>(v6664))
  t377 = (0x10 * extract<7:0>(v6664))
  t378 = (0x11 * extract<7:0>(v6664))
  t379 = (0x12 * extract<7:0>(v6664))
  t380 = (0x13 * extract<7:0>(v6664))
  t381 = (0x14 * extract<7:0>(v6664))
  t382 = (0x15 * extract<7:0>(v6664))
  t383 = (0x16 * extract<7:0>(v6664))
  t384 = (0x17 * extract<7:0>(v6664))
  t385 = (0x18 * extract<7:0>(v6664))
  t386 = (0x19 * extract<7:0>(v6664))
  t387 = (0x1a * extract<7:0>(v6664))
  t388 = (0x1b * extract<7:0>(v6664))
  t389 = (0x1c * extract<7:0>(v6664))
  t390 = (0x1d * extract<7:0>(v6664))
  t391 = (0x1e * extract<7:0>(v6664))
  t392 = (0x1f * extract<7:0>(v6664))
  t393 = (0x20 * extract<7:0>(v6664))
  t394 = (0x21 * extract<7:0>(v6664))
  t395 = (0x22 * extract<7:0>(v6664))
  t396 = (0x23 * extract<7:0>(v6664))
  t397 = (0x24 * extract<7:0>(v6664))
  t398 = (0x25 * extract<7:0>(v6664))
  t399 = (0x26 * extract<7:0>(v6664))
  t400 = (0x27 * extract<7:0>(v6664))
  t401 = (0x28 * extract<7:0>(v6664))
  t402 = (0x29 * extract<7:0>(v6664))
  t403 = (0x2a * extract<7:0>(v6664))
  t404 = (0x2b * extract<7:0>(v6664))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18171592e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18148c790: mov rbp, rsp
    rbp = v2770;

    // 0x18148c79a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18148c7a2: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18148c7a7: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18148c7b3: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18148c7bb: mov r9, r12
    r9 = v2673;

    // 0x18148c7be: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18148c7ee: mov rcx, r15
    rcx = v2820;

    // 0x18148c83c: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x18148c84b: mov r10, rdi
    r10 = v2952;

    // 0x18148c84e: mov rdi, qword ptr [r9 + 0x80]
    rdi = v2049;

    // 0x18148c85c: mov rdi, qword ptr [r9 + 0xc8]
    rdi = v2051;

    // 0x18148c86a: mov rdi, qword ptr [r9 + 0xf0]
    rdi = v2247;

    // 0x18148c883: mov r14, qword ptr [r9 + 0x138]
    r14 = v2053;

    // 0x18148c88a: mov rbx, qword ptr [r9 + 0x170]
    rbx = v2411;

    // 0x18148c891: mov r13, qword ptr [r9 + 0x178]
    r13 = v2057;

    // 0x18148c8d0: mov rdx, r11
    rdx = v2854;

    // 0x18148c8f0: mov rdi, r15
    rdi = v2820;

    // 0x18148c8f9: imul rcx, r10
    rcx = v3095;

    // 0x18148c914: add rcx, rdx
    rcx = v3152;

    // 0x18148c917: mov rax, r13
    rax = v3012;

    // 0x18148c921: sub rax, rbx
    rax = v3172;

    // 0x18148c928: add rax, rbx
    rax = v3010;

    // 0x18148c939: mov rax, r11
    rax = v2854;

    // 0x18148c93c: sub rax, r14
    rax = t1;

    // 0x18148c93f: mov rcx, r10
    rcx = v2954;

    // 0x18148c942: imul rcx, rax
    rcx = v3220;

    // 0x18148c99c: mov rdx, rax
    rdx = v3220;

    // 0x18148c99f: sub rdx, rcx
    rdx = t2;

    // 0x18148c9ac: add rdi, rdx
    rdi = t3;

    // 0x18148c9af: imul rdi, r10
    rdi = v3347;

    // 0x18148c9b3: add rcx, r14
    rcx = t4;

    // 0x18148c9b6: add rcx, rdi
    rcx = t5;

    // 0x18148c9e2: mov rdx, rax
    rdx = v3220;

    // 0x18148c9e5: sub rdx, rcx
    rdx = t6;

    // 0x18148c9f2: add rdi, rdx
    rdi = t7;

    // 0x18148c9f5: imul rdi, r10
    rdi = v3422;

    // 0x18148c9f9: add rcx, r14
    rcx = t8;

    // 0x18148c9fc: add rcx, rdi
    rcx = t9;

    // 0x18148ca29: sub rax, rcx
    rax = t10;

    // 0x18148ca36: add rdx, rax
    rdx = t11;

    // 0x18148ca39: imul rdx, r10
    rdx = v3493;

    // 0x18148ca41: add rcx, r14
    rcx = t12;

    // 0x18148ca44: add rcx, rdx
    rcx = t13;

    // 0x18148ca68: mov rcx, r11
    rcx = v2854;

    // 0x18148ca7e: imul rdx, r10
    rdx = v3584;

    // 0x18148caad: mov rcx, r14
    rcx = v3008;

    // 0x18148cab0: sub rcx, r15
    rcx = t14;

    // 0x18148caba: sub rcx, rax
    rcx = t15;

    // 0x18148cac7: add rdx, rcx
    rdx = t16;

    // 0x18148caca: imul rdx, r10
    rdx = v3678;

    // 0x18148cade: sub rcx, rdx
    rcx = t17;

    // 0x18148caeb: add rdi, rcx
    rdi = t18;

    // 0x18148caf1: add rax, rdx
    rax = t19;

    // 0x18148cafc: add rax, rdi
    rax = v3733;

    // 0x18148cb1e: mov r15, r13
    r15 = v3766;

    // 0x18148cb31: or r15, rcx
    r15 = v3772;

    // 0x18148cb47: mov r8, rsi
    r8 = v2805;

    // 0x18148cb4a: xor r8, rdi
    r8 = t20;

    // 0x18148cb4d: imul r8, rdi
    r8 = t21;

    // 0x18148cb51: mov rdx, r8
    rdx = v3846;

    // 0x18148cb54: shr rdx, 0x3c
    rdx = t22;

    // 0x18148cb5f: mov r10, r8
    r10 = v3846;

    // 0x18148cb64: shr r10, cl
    r10 = t23;

    // 0x18148cb67: mov ecx, edx
    rcx = t24;

    // 0x18148cb69: shr r10, cl
    r10 = t25;

    // 0x18148cb77: xor r10, r8
    r10 = t26;

    // 0x18148cb7a: imul r10, rdi
    r10 = t27;

    // 0x18148cb88: mov r8, rsi
    r8 = v2805;

    // 0x18148cb8b: xor r8, rdi
    r8 = t28;

    // 0x18148cb8e: imul r8, rdi
    r8 = t29;

    // 0x18148cb92: mov rdx, r8
    rdx = v3936;

    // 0x18148cb95: shr rdx, 0x3c
    rdx = t30;

    // 0x18148cb99: mov r11, r8
    r11 = v3936;

    // 0x18148cb9e: shr r11, cl
    r11 = t31;

    // 0x18148cba1: mov ecx, edx
    rcx = t32;

    // 0x18148cba3: shr r11, cl
    r11 = t33;

    // 0x18148cba6: xor r11, r8
    r11 = t34;

    // 0x18148cba9: imul r11, rdi
    r11 = t35;

    // 0x18148cbad: xor r11, r10
    r11 = t36;

    // 0x18148cbba: add r8, r11
    r8 = t37;

    // 0x18148cbc7: mov r11, rsi
    r11 = v2805;

    // 0x18148cbca: xor r11, rdi
    r11 = t38;

    // 0x18148cbcd: imul r11, rdi
    r11 = t39;

    // 0x18148cbd1: mov rdx, r11
    rdx = v4009;

    // 0x18148cbd4: shr rdx, 0x3c
    rdx = t40;

    // 0x18148cbd8: mov rbx, r11
    rbx = v4009;

    // 0x18148cbdd: shr rbx, cl
    rbx = t41;

    // 0x18148cbe0: mov ecx, edx
    rcx = t42;

    // 0x18148cbe2: shr rbx, cl
    rbx = t43;

    // 0x18148cbe5: xor rbx, r11
    rbx = t44;

    // 0x18148cbe8: imul rbx, rdi
    rbx = t45;

    // 0x18148cbec: xor rbx, r10
    rbx = t46;

    // 0x18148cbf9: xor r11, rbx
    r11 = t47;

    // 0x18148cc06: mov rbx, rsi
    rbx = v2805;

    // 0x18148cc09: xor rbx, rdi
    rbx = t48;

    // 0x18148cc0c: imul rbx, rdi
    rbx = t49;

    // 0x18148cc10: mov rdx, rbx
    rdx = v4081;

    // 0x18148cc13: shr rdx, 0x3c
    rdx = t50;

    // 0x18148cc17: mov r14, rbx
    r14 = v4081;

    // 0x18148cc1c: shr r14, cl
    r14 = t51;

    // 0x18148cc1f: mov ecx, edx
    rcx = t52;

    // 0x18148cc21: shr r14, cl
    r14 = t53;

    // 0x18148cc24: xor r14, rbx
    r14 = t54;

    // 0x18148cc27: imul r14, rdi
    r14 = t55;

    // 0x18148cc2b: xor r14, r10
    r14 = t56;

    // 0x18148cc38: xor rcx, r14
    rcx = t57;

    // 0x18148cc49: or rcx, r11
    rcx = t58;

    // 0x18148cc4c: sete bl
    rbx = t59;

    // 0x18148cc59: xor rsi, r11
    rsi = t60;

    // 0x18148cc5c: imul rsi, r11
    rsi = t61;

    // 0x18148cc60: mov rdx, rsi
    rdx = v4188;

    // 0x18148cc63: shr rdx, 0x3c
    rdx = t62;

    // 0x18148cc67: mov r14, rsi
    r14 = v4188;

    // 0x18148cc6c: shr r14, cl
    r14 = t63;

    // 0x18148cc6f: mov ecx, edx
    rcx = t64;

    // 0x18148cc71: shr r14, cl
    r14 = t65;

    // 0x18148cc74: xor r14, rsi
    r14 = t66;

    // 0x18148cc77: imul r14, r11
    r14 = t67;

    // 0x18148cc7b: xor r14, r10
    r14 = t68;

    // 0x18148cc90: sete al
    rax = t69;

    // 0x18148cc93: and eax, ebx
    rax = t70;

    // 0x18148cc95: mov rdi, rax
    rdi = v4255;

    // 0x18148cca6: mov r11, r13
    r11 = v3766;

    // 0x18148cca9: xor r11, rsi
    r11 = v4275;

    // 0x18148ccb0: mov rax, r11
    rax = v4286;

    // 0x18148ccc4: mov r10, r11
    r10 = v4286;

    // 0x18148cce2: mov r11, r13
    r11 = v3766;

    // 0x18148cce5: xor r11, rsi
    r11 = v4358;

    // 0x18148ccec: mov rax, r11
    rax = v4369;

    // 0x18148ccf3: mov rbx, r11
    rbx = v4369;

    // 0x18148cd07: imul r8, rdi
    r8 = t71;

    // 0x18148cd0b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2954;

    // 0x18148cd1e: sub r14, r8
    r14 = t72;

    // 0x18148cd28: imul r14, rax
    r14 = v4430;

    // 0x18148cd55: mov r12, r13
    r12 = v3766;

    // 0x18148cd58: mov r11, r13
    r11 = v3766;

    // 0x18148cd5b: xor r11, rsi
    r11 = v4488;

    // 0x18148cd62: mov rax, r11
    rax = v4501;

    // 0x18148cd69: mov rbx, r11
    rbx = v4501;

    // 0x18148cdae: xor r13, r11
    r13 = v4592;

    // 0x18148cdb5: mov rsi, r13
    rsi = v4612;

    // 0x18148cdbc: mov rbx, r13
    rbx = v4612;

    // 0x18148ce04: mov rsi, r12
    rsi = v4490;

    // 0x18148ce07: xor rsi, rax
    rsi = v4717;

    // 0x18148ce0e: mov rbx, rsi
    rbx = v4728;

    // 0x18148ce15: mov r13, rsi
    r13 = v4728;

    // 0x18148ce2c: add r14, r8
    r14 = t73;

    // 0x18148ce2f: sub r13, r14
    r13 = t74;

    // 0x18148ce3c: add r12, r13
    r12 = t75;

    // 0x18148ce57: mov r13, qword ptr [rbp - 0x68]
    r13 = v2995;

    // 0x18148ce5b: mov r8, r13
    r8 = v4831;

    // 0x18148ce65: mov rsi, r8
    rsi = v4842;

    // 0x18148ce6c: mov r9, qword ptr [rbp - 0x20]
    r9 = v2824;

    // 0x18148ce79: mov r11, r8
    r11 = v4842;

    // 0x18148ce90: sub r10, r14
    r10 = t76;

    // 0x18148ce93: sub r10, r12
    r10 = v4896;

    // 0x18148cea7: mov r8, r13
    r8 = v4831;

    // 0x18148ceaa: mov rdi, r13
    rdi = v4831;

    // 0x18148ceb4: mov rsi, r8
    rsi = v4936;

    // 0x18148cebb: mov r13, r8
    r13 = v4936;

    // 0x18148ced2: mov r9, qword ptr [rbp - 0x50]
    r9 = v2843;

    // 0x18148cf02: mov r8, rdi
    r8 = v4927;

    // 0x18148cf0c: mov rsi, r8
    rsi = v5040;

    // 0x18148cf13: mov r13, r8
    r13 = v5040;

    // 0x18148cf20: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3899;

    // 0x18148cf54: mov rax, rdi
    rax = v4927;

    // 0x18148cf5e: mov rsi, rdi
    rsi = v5136;

    // 0x18148cf65: mov r13, rdi
    r13 = v5136;

    // 0x18148cfa8: mov rsi, rax
    rsi = v5127;

    // 0x18148cfb2: mov rax, rsi
    rax = v5242;

    // 0x18148cfb9: mov r13, rsi
    r13 = v5242;

    // 0x18148cfd0: sub r13, r14
    r13 = t77;

    // 0x18148cfd3: sub r13, r12
    r13 = v5293;

    // 0x18148cfd6: sub r13, r10
    r13 = v5301;

    // 0x18148cfe3: add rax, r13
    rax = t78;

    // 0x18148cfe6: add r14, qword ptr [rbp - 0x78]
    r14 = t79;

    // 0x18148cfea: add r14, r12
    r14 = v5327;

    // 0x18148cfed: add r14, r10
    r14 = v5335;

    // 0x18148cffa: add rcx, r14
    rcx = t80;

    // 0x18148d00b: add rcx, rax
    rcx = v5353;

    // 0x18148d01c: mov r12, qword ptr [rbp - 0x20]
    r12 = v2824;

    // 0x18148d023: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2807;

    // 0x18148d02a: sub rax, rcx
    rax = t81;

    // 0x18148d037: add rbx, rax
    rbx = t82;

    // 0x18148d03a: or rdx, qword ptr [rbp - 0x58]
    rdx = v4991;

    // 0x18148d042: add rbx, rcx
    rbx = v5415;

    // 0x18148d059: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3012;

    // 0x18148d060: mov r8, qword ptr [rbp - 0x80]
    r8 = v3766;

    // 0x18148d064: sub rcx, r8
    rcx = v5471;

    // 0x18148d067: mov r9, qword ptr [rbp - 0x40]
    r9 = v4807;

    // 0x18148d06b: mov r14, r9
    r14 = v5483;

    // 0x18148d06e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4438;

    // 0x18148d072: or r14, rdi
    r14 = v5487;

    // 0x18148d075: imul rcx, r14
    rcx = v5475;

    // 0x18148d079: sub rax, r8
    rax = v5463;

    // 0x18148d07c: sub rax, rcx
    rax = t83;

    // 0x18148d089: add r11, rax
    r11 = t84;

    // 0x18148d08c: add rcx, r8
    rcx = v5496;

    // 0x18148d093: add r11, rcx
    r11 = v5526;

    // 0x18148d096: mov r10, rdx
    r10 = v5435;

    // 0x18148d099: or r10, rdi
    r10 = v5487;

    // 0x18148d09c: or r10, r9
    r10 = v5548;

    // 0x18148d09f: mov rax, qword ptr [rbp - 0x28]
    rax = v3008;

    // 0x18148d0a3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2982;

    // 0x18148d0aa: sub rax, rcx
    rax = t85;

    // 0x18148d0ad: imul rax, r10
    rax = v5566;

    // 0x18148d0b1: add rax, rcx
    rax = t86;

    // 0x18148d0b8: mov rax, rcx
    rax = v5564;

    // 0x18148d0bb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2956;

    // 0x18148d0c2: sub rax, rcx
    rax = t87;

    // 0x18148d0c5: imul rax, r14
    rax = v5601;

    // 0x18148d0c9: mov r15, r8
    r15 = v5473;

    // 0x18148d0cc: sub r15, rcx
    r15 = t88;

    // 0x18148d0cf: sub r15, rax
    r15 = t89;

    // 0x18148d0d6: add r15, rax
    r15 = v5609;

    // 0x18148d0d9: add r15, rcx
    r15 = t90;

    // 0x18148d0ea: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3625;

    // 0x18148d0f5: mov r13, qword ptr [rbp - 0x70]
    r13 = v4255;

    // 0x18148d0f9: imul r13, r9
    r13 = t91;

    // 0x18148d10b: imul rax, r13
    rax = t92;

    // 0x18148d10f: add rax, rdi
    rax = t93;

    // 0x18148d116: imul r13, rsi
    r13 = t94;

    // 0x18148d11a: add r13, r9
    r13 = t95;

    // 0x18148d11d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2969;

    // 0x18148d124: lea rcx, [rdi + r13]
    rcx = t96;

    // 0x18148d128: imul rcx, r14
    rcx = v5701;

    // 0x18148d136: imul rsi, rdi
    rsi = t97;

    // 0x18148d13a: add rsi, r13
    rsi = t98;

    // 0x18148d13d: add rax, rcx
    rax = t99;

    // 0x18148d140: sub rsi, rcx
    rsi = t100;

    // 0x18148d147: add rsi, rax
    rsi = v5721;

    // 0x18148d14a: mov r9, qword ptr [rbp - 0x88]
    r9 = v4688;

    // 0x18148d15d: mov r12, qword ptr [rbp - 0x68]
    r12 = v2995;

    // 0x18148d161: mov rcx, r12
    rcx = v5762;

    // 0x18148d164: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3010;

    // 0x18148d16b: sub rcx, rdi
    rcx = v5764;

    // 0x18148d16e: imul rcx, r10
    rcx = v5768;

    // 0x18148d172: add rcx, rdi
    rcx = v5776;

    // 0x18148d175: sub rdi, r8
    rdi = v5766;

    // 0x18148d178: mov r14, rdi
    r14 = v5788;

    // 0x18148d189: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2822;

    // 0x18148d190: mov r13, qword ptr [rbp - 0x10]
    r13 = v5385;

    // 0x18148d1b4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5578;

    // 0x18148d1bf: setne cl
    rcx = t101;

    // 0x18148d1c2: or cl, dil
    rcx = t101;

    // 0x18148d1c5: and cl, al
    rcx = t102;

    // 0x18148d1ca: or rax, rdx
    rax = v5435;

    // 0x18148d1d1: add rax, r8
    rax = v5473;

    // 0x18148d1d4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3038;

    // 0x18148d1ec: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3025;

    // 0x18148d206: mov rcx, rsi
    rcx = v5966;

    // 0x18148d217: mov r11, qword ptr [rbp - 0x20]
    r11 = v2824;

    // 0x18148d21f: mov rax, qword ptr [rbp - 0x60]
    rax = v2954;

    // 0x18148d22b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2843;

    // 0x18148d24f: mov rax, qword ptr [rbp - 0xa0]
    rax = v4579;

    // 0x18148d25e: mul rdx
    rax = v5958;

    // 0x18148d261: or rdx, rcx
    rdx = v6093;

    // 0x18148d280: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3051;

    // 0x18148d28a: imul rcx, r10
    rcx = v6149;

    // 0x18148d2bf: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4255;

    // 0x18148d2c3: imul rax, rdx
    rax = t103;

    // 0x18148d2d1: imul rcx, rdx
    rcx = t104;

    // 0x18148d2df: add rdx, rcx
    rdx = t105;

    // 0x18148d2e2: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6221;

    // 0x18148d2e7: sub rcx, rdx
    rcx = t106;

    // 0x18148d2f4: add rsi, rcx
    rsi = t107;

    // 0x18148d2fc: sub rcx, rsi
    rcx = v6233;

    // 0x18148d309: add rdi, rcx
    rdi = t108;

    // 0x18148d311: sub rcx, rdi
    rcx = v6255;

    // 0x18148d31e: add r8, rcx
    r8 = t109;

    // 0x18148d326: add rax, qword ptr [rbp - 0x120]
    rax = t110;

    // 0x18148d32d: add rax, rdx
    rax = t111;

    // 0x18148d330: add rax, rsi
    rax = v6307;

    // 0x18148d333: add rax, rdi
    rax = v6315;

    // 0x18148d336: add rax, r8
    rax = v6323;

    // 0x18148d339: add rax, qword ptr [rbp - 0x10]
    rax = t112;

    // 0x18148d347: add rcx, rax
    rcx = t113;

    // 0x18148d34a: mov r12, r9
    r12 = v5814;

    // 0x18148d354: pop rbp
    rbp = v2057;

    // 0x180403171: mov rsp, r12
    rsp = v6357;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5446;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5538;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5643;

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
    r9 = v5741;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5780;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5884;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5926;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6161;

    // 0x180198963: mov rdi, rcx
    rdi = v6399;

    // 0x180198970: mov r8, rcx
    r8 = v6399;

    // 0x180198973: imul r8, rax
    r8 = t114;

    // 0x180198977: mov r14, r8
    r14 = v6537;

    // 0x18019897a: shr r14, 0x20
    r14 = t115;

    // 0x18019897e: mov rcx, r8
    rcx = v6537;

    // 0x180198981: shr rcx, 0x3c
    rcx = t116;

    // 0x180198985: shr r14, cl
    r14 = t117;

    // 0x180198988: mov rsi, rdx
    rsi = v6401;

    // 0x18019898b: xor r14, r8
    r14 = t118;

    // 0x18019898e: imul r14, rax
    r14 = t119;

    // 0x180198992: xor r14, rdi
    r14 = t120;

    // 0x18019899f: imul rax, r14
    rax = t121;

    // 0x1801989aa: neg rax
    rax = t122;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t123;

    // 0x1801989c6: neg rax
    rax = t124;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t125;

    // 0x1801989e2: neg rax
    rax = t126;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t127;

    // 0x180198a01: xor r8, rdi
    r8 = t128;

    // 0x180198a04: xor r8, rax
    r8 = t129;

    // 0x180198a11: imul rax, r14
    rax = t130;

    // 0x180198a1c: sub r9, rax
    r9 = t131;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee7f = t139;
    *(uint8_t*)0x7fff001fee7e = t140;
    *(uint8_t*)0x7fff001fee7d = t141;
    *(uint8_t*)0x7fff001fee7c = t142;
    *(uint8_t*)0x7fff001fee7b = t143;
    *(uint8_t*)0x7fff001fee7a = t144;
    *(uint8_t*)0x7fff001fee79 = t145;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint8_t*)0x7fff001feebf = t153;
    *(uint8_t*)0x7fff001feebe = t154;
    *(uint8_t*)0x7fff001feebd = t155;
    *(uint8_t*)0x7fff001feebc = t156;
    *(uint8_t*)0x7fff001feebb = t157;
    *(uint8_t*)0x7fff001feeba = t158;
    *(uint8_t*)0x7fff001feeb9 = t159;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t160;
    *(uint8_t*)0x7fff001feec6 = t161;
    *(uint8_t*)0x7fff001feec5 = t162;
    *(uint8_t*)0x7fff001feec4 = t163;
    *(uint8_t*)0x7fff001feec3 = t164;
    *(uint8_t*)0x7fff001feec2 = t165;
    *(uint8_t*)0x7fff001feec1 = t166;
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
    *(uint8_t*)0x7fff001feee7 = t167;
    *(uint8_t*)0x7fff001feee6 = t168;
    *(uint8_t*)0x7fff001feee5 = t169;
    *(uint8_t*)0x7fff001feee4 = t170;
    *(uint8_t*)0x7fff001feee3 = t171;
    *(uint8_t*)0x7fff001feee2 = t172;
    *(uint8_t*)0x7fff001feee1 = t173;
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
    *(uint8_t*)0x7fff001feeff = t174;
    *(uint8_t*)0x7fff001feefe = t175;
    *(uint8_t*)0x7fff001feefd = t176;
    *(uint8_t*)0x7fff001feefc = t177;
    *(uint8_t*)0x7fff001feefb = t178;
    *(uint8_t*)0x7fff001feefa = t179;
    *(uint8_t*)0x7fff001feef9 = t180;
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
    *(uint8_t*)0x7fff001fef0f = t181;
    *(uint8_t*)0x7fff001fef0e = t182;
    *(uint8_t*)0x7fff001fef0d = t183;
    *(uint8_t*)0x7fff001fef0c = t184;
    *(uint8_t*)0x7fff001fef0b = t185;
    *(uint8_t*)0x7fff001fef0a = t186;
    *(uint8_t*)0x7fff001fef09 = t187;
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
    *(uint8_t*)0x7fff001fef37 = t188;
    *(uint8_t*)0x7fff001fef36 = t189;
    *(uint8_t*)0x7fff001fef35 = t190;
    *(uint8_t*)0x7fff001fef34 = t191;
    *(uint8_t*)0x7fff001fef33 = t192;
    *(uint8_t*)0x7fff001fef32 = t193;
    *(uint8_t*)0x7fff001fef31 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef7f = t202;
    *(uint8_t*)0x7fff001fef7e = t203;
    *(uint8_t*)0x7fff001fef7d = t204;
    *(uint8_t*)0x7fff001fef7c = t205;
    *(uint8_t*)0x7fff001fef7b = t206;
    *(uint8_t*)0x7fff001fef7a = t207;
    *(uint8_t*)0x7fff001fef79 = t208;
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
    *(uint8_t*)0x7fff001fefbf = t209;
    *(uint8_t*)0x7fff001fefbe = t210;
    *(uint8_t*)0x7fff001fefbd = t211;
    *(uint8_t*)0x7fff001fefbc = t212;
    *(uint8_t*)0x7fff001fefbb = t213;
    *(uint8_t*)0x7fff001fefba = t214;
    *(uint8_t*)0x7fff001fefb9 = t215;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040a835: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18171593f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181715950: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18148c78f: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18148c79e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xd;
    *(uint8_t*)0x7fff001fedbe = 0xcc;
    *(uint8_t*)0x7fff001fedbd = 0xa6;
    *(uint8_t*)0x7fff001fedbc = 0x2d;
    *(uint8_t*)0x7fff001fedbb = 0x69;
    *(uint8_t*)0x7fff001fedba = 0xf;
    *(uint8_t*)0x7fff001fedb9 = 0xe7;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x18148c7ac: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t216;
    *(uint8_t*)0x7fff001fed6e = t217;
    *(uint8_t*)0x7fff001fed6d = t218;
    *(uint8_t*)0x7fff001fed6c = t219;
    *(uint8_t*)0x7fff001fed6b = t220;
    *(uint8_t*)0x7fff001fed6a = t221;
    *(uint8_t*)0x7fff001fed69 = t222;
    *(uint64_t*)0x7fff001fed68 = v2807;

    // 0x18148c7d3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x72af37c15127ef24;

    // 0x18148c81f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2121bbd3ce30d31b;

    // 0x18148c822: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18148c832: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2121bbd3ce30d31c;

    // 0x18148c835: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2822;

    // 0x18148c840: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2939;

    // 0x18148c855: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t223;
    *(uint8_t*)0x7fff001fed56 = t224;
    *(uint8_t*)0x7fff001fed55 = t225;
    *(uint8_t*)0x7fff001fed54 = t226;
    *(uint8_t*)0x7fff001fed53 = t227;
    *(uint8_t*)0x7fff001fed52 = t228;
    *(uint8_t*)0x7fff001fed51 = t229;
    *(uint64_t*)0x7fff001fed50 = v2956;

    // 0x18148c863: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t230;
    *(uint8_t*)0x7fff001fed46 = t231;
    *(uint8_t*)0x7fff001fed45 = t232;
    *(uint8_t*)0x7fff001fed44 = t233;
    *(uint8_t*)0x7fff001fed43 = t234;
    *(uint8_t*)0x7fff001fed42 = t235;
    *(uint8_t*)0x7fff001fed41 = t236;
    *(uint64_t*)0x7fff001fed40 = v2969;

    // 0x18148c871: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t237;
    *(uint8_t*)0x7fff001fed5e = t238;
    *(uint8_t*)0x7fff001fed5d = t239;
    *(uint8_t*)0x7fff001fed5c = t240;
    *(uint8_t*)0x7fff001fed5b = t241;
    *(uint8_t*)0x7fff001fed5a = t242;
    *(uint8_t*)0x7fff001fed59 = t243;
    *(uint64_t*)0x7fff001fed58 = v2982;

    // 0x18148c87f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x18148c898: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t244;
    *(uint8_t*)0x7fff001fed7e = t245;
    *(uint8_t*)0x7fff001fed7d = t246;
    *(uint8_t*)0x7fff001fed7c = t247;
    *(uint8_t*)0x7fff001fed7b = t248;
    *(uint8_t*)0x7fff001fed7a = t249;
    *(uint8_t*)0x7fff001fed79 = t250;
    *(uint64_t*)0x7fff001fed78 = v3012;

    // 0x18148c8a6: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3025;

    // 0x18148c8b4: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3038;

    // 0x18148c8c2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3051;

    // 0x18148c8c9: mov qword ptr [rdx + r11], r14
    *(uint8_t*)0x7fff001fed07 = t251;
    *(uint8_t*)0x7fff001fed06 = t252;
    *(uint8_t*)0x7fff001fed05 = t253;
    *(uint8_t*)0x7fff001fed04 = t254;
    *(uint8_t*)0x7fff001fed03 = t255;
    *(uint8_t*)0x7fff001fed02 = t256;
    *(uint8_t*)0x7fff001fed01 = t257;
    *(uint64_t*)0x7fff001fed00 = v3008;

    // 0x18148c91a: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3010;

    // 0x18148c935: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fed00 = v3197;

    // 0x18148c953: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0xa3;
    *(uint8_t*)0x7fff001fed4e = 0xd1;
    *(uint8_t*)0x7fff001fed4d = 0xc3;
    *(uint8_t*)0x7fff001fed4c = 0xc2;
    *(uint8_t*)0x7fff001fed4b = 0xd2;
    *(uint8_t*)0x7fff001fed4a = 0x98;
    *(uint8_t*)0x7fff001fed49 = 0x5a;
    *(uint64_t*)0x7fff001fed48 = v3236;

    // 0x18148c969: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xca;
    *(uint8_t*)0x7fff001fed2e = 0x81;
    *(uint8_t*)0x7fff001fed2d = 0xdc;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xe4;
    *(uint8_t*)0x7fff001fed2a = 0x20;
    *(uint8_t*)0x7fff001fed29 = 0x98;
    *(uint64_t*)0x7fff001fed28 = v3263;

    // 0x18148c974: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v3282;

    // 0x18148c989: movdqu xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint8_t*)0x7fff001fed07 = 0xca;
    *(uint8_t*)0x7fff001fed06 = 0x81;
    *(uint8_t*)0x7fff001fed05 = 0xdc;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffffca81dc00e420989e;

    // 0x18148c9d2: mov dword ptr [rdi + rcx], edx
    *(uint8_t*)0x7fff001fed03 = 0xfc;
    *(uint8_t*)0x7fff001fed02 = 0x19;
    *(uint32_t*)0x7fff001fed00 = 0xfc19876e;

    // 0x18148ca18: mov word ptr [rdi + rcx], dx
    *(uint8_t*)0x7fff001fed01 = 0x78;
    *(uint16_t*)0x7fff001fed00 = 0x789a;

    // 0x18148ca3d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t251;
    *(uint8_t*)0x7fff001fee0e = t252;
    *(uint8_t*)0x7fff001fee0d = t253;
    *(uint8_t*)0x7fff001fee0c = t254;
    *(uint8_t*)0x7fff001fee0b = t255;
    *(uint8_t*)0x7fff001fee0a = t256;
    *(uint8_t*)0x7fff001fee09 = t257;
    *(uint64_t*)0x7fff001fee08 = v3008;

    // 0x18148ca82: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2954;

    // 0x18148ca99: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0xfc;
    *(uint8_t*)0x7fff001fed82 = 0x19;
    *(uint8_t*)0x7fff001fed81 = 0x78;
    *(uint64_t*)0x7fff001fed80 = v3625;

    // 0x18148cab3: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x18148caf4: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2843;

    // 0x18148cb25: cmp rcx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148cb67: mov ecx, edx
    *(bytes<0>*)<sym> = t258;

    // 0x18148cb73: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3899;

    // 0x18148cba1: mov ecx, edx
    *(bytes<0>*)<sym> = t259;

    // 0x18148cbe0: mov ecx, edx
    *(bytes<0>*)<sym> = t260;

    // 0x18148cc1f: mov ecx, edx
    *(bytes<0>*)<sym> = t261;

    // 0x18148cc6f: mov ecx, edx
    *(bytes<0>*)<sym> = t262;

    // 0x18148cc88: cmp r14, rax
    *(bytes<0>*)<sym> = t263;

    // 0x18148cc93: and eax, ebx
    *(bytes<0>*)<sym> = t264;

    // 0x18148cc98: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t265;
    *(uint8_t*)0x7fff001fedc6 = t266;
    *(uint8_t*)0x7fff001fedc5 = t267;
    *(uint8_t*)0x7fff001fedc4 = t268;
    *(uint8_t*)0x7fff001fedc3 = t269;
    *(uint8_t*)0x7fff001fedc2 = t270;
    *(uint8_t*)0x7fff001fedc1 = t271;
    *(uint64_t*)0x7fff001fedc0 = v4255;

    // 0x18148ccb7: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x5b;
    *(uint8_t*)0x7fff001fee16 = 0xe9;
    *(uint8_t*)0x7fff001fee15 = 0x6d;
    *(uint8_t*)0x7fff001fee14 = 0x8a;
    *(uint8_t*)0x7fff001fee13 = 0x75;
    *(uint8_t*)0x7fff001fee12 = 0x46;
    *(uint8_t*)0x7fff001fee11 = 0x65;
    *(uint64_t*)0x7fff001fee10 = v2824;

    // 0x18148cd24: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4438;

    // 0x18148cd3c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x73;
    *(uint8_t*)0x7fff001fed9e = 0x8b;
    *(uint8_t*)0x7fff001fed9d = 0x85;
    *(uint8_t*)0x7fff001fed9c = 0xfb;
    *(uint8_t*)0x7fff001fed9b = 0x25;
    *(uint8_t*)0x7fff001fed9a = 0x8a;
    *(uint8_t*)0x7fff001fed99 = 0xe1;
    *(uint64_t*)0x7fff001fed98 = v4464;

    // 0x18148cd47: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18148cd8f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe3;
    *(uint8_t*)0x7fff001feda6 = 0xec;
    *(uint8_t*)0x7fff001feda5 = 0xa9;
    *(uint8_t*)0x7fff001feda4 = 0xfb;
    *(uint8_t*)0x7fff001feda3 = 0xc5;
    *(uint8_t*)0x7fff001feda2 = 0x3f;
    *(uint8_t*)0x7fff001feda1 = 0x39;
    *(uint64_t*)0x7fff001feda0 = v4561;

    // 0x18148cd99: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4579;

    // 0x18148cdaa: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3766;

    // 0x18148cdeb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xa;
    *(uint8_t*)0x7fff001fedae = 0x8d;
    *(uint8_t*)0x7fff001fedad = 0xd5;
    *(uint8_t*)0x7fff001fedac = 0x52;
    *(uint8_t*)0x7fff001fedab = 0x90;
    *(uint8_t*)0x7fff001fedaa = 0xe4;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v4688;

    // 0x18148cdf7: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18148ce45: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4807;

    // 0x18148cedc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4991;

    // 0x18148cef1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5096351ab77a5d47;

    // 0x18148cef4: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18148cf27: mov byte ptr [rcx + r15], bl
    *(uint8_t*)0x28 = 0x1;

    // 0x18148cf41: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa80c539924a9b4d1;

    // 0x18148cf47: mov dword ptr [rbp - 0x30], ebx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18148cf92: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd6af88245142c59;

    // 0x18148cf9b: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x18148d007: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5363;

    // 0x18148d00e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
    *(uint64_t*)0x7fff001fee20 = v5385;

    // 0x18148d0b4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t279;
    *(uint8_t*)0x7fff001fee0e = t280;
    *(uint8_t*)0x7fff001fee0d = t281;
    *(uint8_t*)0x7fff001fee0c = t282;
    *(uint8_t*)0x7fff001fee0b = t283;
    *(uint8_t*)0x7fff001fee0a = t284;
    *(uint8_t*)0x7fff001fee09 = t285;
    *(uint64_t*)0x7fff001fee08 = v5578;

    // 0x18148d194: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t286;
    *(uint8_t*)0x7fff001fee46 = t287;
    *(uint8_t*)0x7fff001fee45 = t288;
    *(uint8_t*)0x7fff001fee44 = t289;
    *(uint8_t*)0x7fff001fee43 = t290;
    *(uint8_t*)0x7fff001fee42 = t291;
    *(uint8_t*)0x7fff001fee41 = t292;
    *(uint64_t*)0x7fff001fee40 = v5816;

    // 0x18148d197: mov qword ptr [r9 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t293;
    *(uint8_t*)0x7fff001fee7e = t294;
    *(uint8_t*)0x7fff001fee7d = t295;
    *(uint8_t*)0x7fff001fee7c = t296;
    *(uint8_t*)0x7fff001fee7b = t297;
    *(uint8_t*)0x7fff001fee7a = t298;
    *(uint8_t*)0x7fff001fee79 = t299;
    *(uint64_t*)0x7fff001fee78 = v5446;

    // 0x18148d19b: mov qword ptr [r9 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t300;
    *(uint8_t*)0x7fff001feebe = t301;
    *(uint8_t*)0x7fff001feebd = t302;
    *(uint8_t*)0x7fff001feebc = t303;
    *(uint8_t*)0x7fff001feebb = t304;
    *(uint8_t*)0x7fff001feeba = t305;
    *(uint8_t*)0x7fff001feeb9 = t306;
    *(uint64_t*)0x7fff001feeb8 = v5538;

    // 0x18148d19f: mov qword ptr [r9 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t307;
    *(uint8_t*)0x7fff001feec6 = t308;
    *(uint8_t*)0x7fff001feec5 = t309;
    *(uint8_t*)0x7fff001feec4 = t310;
    *(uint8_t*)0x7fff001feec3 = t311;
    *(uint8_t*)0x7fff001feec2 = t312;
    *(uint8_t*)0x7fff001feec1 = t313;
    *(uint64_t*)0x7fff001feec0 = v5643;

    // 0x18148d1a6: mov qword ptr [r9 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t314;
    *(uint8_t*)0x7fff001fef0e = t315;
    *(uint8_t*)0x7fff001fef0d = t316;
    *(uint8_t*)0x7fff001fef0c = t317;
    *(uint8_t*)0x7fff001fef0b = t318;
    *(uint8_t*)0x7fff001fef0a = t319;
    *(uint8_t*)0x7fff001fef09 = t320;
    *(uint64_t*)0x7fff001fef08 = v5741;

    // 0x18148d1ad: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5780;

    // 0x18148d1b8: mov qword ptr [r9 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t321;
    *(uint8_t*)0x7fff001fef7e = t322;
    *(uint8_t*)0x7fff001fef7d = t323;
    *(uint8_t*)0x7fff001fef7c = t324;
    *(uint8_t*)0x7fff001fef7b = t325;
    *(uint8_t*)0x7fff001fef7a = t326;
    *(uint8_t*)0x7fff001fef79 = t327;
    *(uint64_t*)0x7fff001fef78 = v5884;

    // 0x18148d209: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5926;

    // 0x18148d272: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6109;

    // 0x18148d279: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6117;

    // 0x18148d291: mov qword ptr [r9 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v6161;

    // 0x18148d2ae: mov qword ptr [r9 + 0x199], rax
    *(uint64_t*)0x7fff001fefd9 = v6186;

    // 0x180403174: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x180403179;

    // 0x180403181: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x180403186;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t328;
    *(uint8_t*)0x7fff001feff6 = t329;
    *(uint8_t*)0x7fff001feff5 = t330;
    *(uint8_t*)0x7fff001feff4 = t331;
    *(uint8_t*)0x7fff001feff3 = t332;
    *(uint8_t*)0x7fff001feff2 = t333;
    *(uint8_t*)0x7fff001feff1 = t334;
    *(uint64_t*)0x7fff001feff0 = v6407;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t335;
    *(uint8_t*)0x7fff001fefee = t336;
    *(uint8_t*)0x7fff001fefed = t337;
    *(uint8_t*)0x7fff001fefec = t338;
    *(uint8_t*)0x7fff001fefeb = t339;
    *(uint8_t*)0x7fff001fefea = t340;
    *(uint8_t*)0x7fff001fefe9 = t341;
    *(uint64_t*)0x7fff001fefe8 = v6411;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t342;
    *(uint8_t*)0x7fff001fefe6 = t343;
    *(uint8_t*)0x7fff001fefe5 = t344;
    *(uint8_t*)0x7fff001fefe4 = t345;
    *(uint8_t*)0x7fff001fefe3 = t346;
    *(uint8_t*)0x7fff001fefe2 = t347;
    *(uint8_t*)0x7fff001fefe1 = t348;
    *(uint64_t*)0x7fff001fefe0 = v6427;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t349;
    *(uint8_t*)0x7fff001fefde = t350;
    *(uint8_t*)0x7fff001fefdd = t351;
    *(uint8_t*)0x7fff001fefdc = t352;
    *(uint8_t*)0x7fff001fefdb = t353;
    *(uint8_t*)0x7fff001fefda = t354;
    *(uint64_t*)0x7fff001fefd8 = v6385;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t355;
    *(uint8_t*)0x7fff001fefd6 = t356;
    *(uint8_t*)0x7fff001fefd5 = t357;
    *(uint8_t*)0x7fff001fefd4 = t358;
    *(uint8_t*)0x7fff001fefd3 = t359;
    *(uint8_t*)0x7fff001fefd2 = t360;
    *(uint8_t*)0x7fff001fefd1 = t361;
    *(uint64_t*)0x7fff001fefd0 = v6419;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;
```
