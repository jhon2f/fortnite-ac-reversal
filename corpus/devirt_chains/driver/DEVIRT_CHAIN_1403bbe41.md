# Devirtualized pseudocode — chain driver_1403bbe41

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bbe41` |
| seed | `0x973bab08eba5b4a2` |
| insns_emulated | `4000` |
| expected_insns | `688` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1964` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 667 |
| raw mem_writes | 7397 |
| stmts after lifting | 8064 |
| constant-only writes before fold | 7407 |
| constant-only writes after fold  | 7407 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 6879 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1966
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v2908 ^ v2403)
    t3 = (v3329 ^ v3327)
    t4 = (v3331 * v3327)
    t5 = (v3342 >> 0x3c)
    t6 = (v3351 >> 0x20)
    t7 = (v3353 >> (zext<64>(extract<7:0>(v3344)) & 0x3f))
    t8 = (v3360 ^ v3338)
    t9 = (v3376 ^ v3374)
   t10 = (v3378 * v3374)
   t11 = (v3389 >> 0x3c)
   t12 = (v3398 >> 0x20)
   t13 = (v3400 >> (zext<64>(extract<7:0>(v3391)) & 0x3f))
   t14 = (v3367 * v3327)
   t15 = (v3407 ^ v3385)
   t16 = (v3418 * v3374)
   t17 = (v3425 ^ v3414)
   t18 = (v3438 ^ v3436)
   t19 = (v3440 * v3436)
   t20 = (v3451 >> 0x3c)
   t21 = (v3460 >> 0x20)
   t22 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
   t23 = (v3476 + v3429)
   t24 = (v3469 ^ v3447)
   t25 = (v3486 * v3436)
   t26 = (v3493 ^ v3414)
   t27 = (v3504 ^ v3497)
   t28 = (v3515 ^ v3513)
   t29 = (v3528 * v3513)
   t30 = (v3539 >> 0x3c)
   t31 = (v3548 >> 0x20)
   t32 = (v3550 >> (zext<64>(extract<7:0>(v3541)) & 0x3f))
   t33 = (v3557 ^ v3535)
   t34 = (v3564 * v3513)
   t35 = (v3571 ^ v3414)
   t36 = (v3582 ^ v3575)
   t37 = (v3584 | v3506)
   t38 = concat(0x0, ((v3618 == 1) ? 0x1 : 0x0))
   t39 = (v3624 ^ v3622)
   t40 = (v3626 * v3622)
   t41 = (v3637 >> 0x3c)
   t42 = (v3646 >> 0x20)
   t43 = (v3648 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t44 = (v3655 ^ v3633)
   t45 = (v3662 * v3622)
   t46 = (v3669 ^ v3414)
   t47 = concat(0x0, ((v3695 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3699)
   t49 = (v3700 * v3478)
   t50 = (v3920 - v3707)
   t51 = (v3922 + 0x83056)
   t52 = (v4128 + v3707)
   t53 = (v3707 + v3938)
   t54 = (v4157 - v4149)
   t55 = (v4167 + v4159)
   t56 = (v4179 ^ v4177)
   t57 = (v4181 * v4177)
   t58 = (v4192 >> 0x3c)
   t59 = (v4201 >> 0x20)
   t60 = (v4203 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
   t61 = (v4210 ^ v4188)
   t62 = (v4226 ^ v4224)
   t63 = (v4228 * v4224)
   t64 = (v4239 >> 0x3c)
   t65 = (v4248 >> 0x20)
   t66 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
   t67 = (v4217 * v4177)
   t68 = (v4257 ^ v4235)
   t69 = (v4268 * v4224)
   t70 = (v4275 ^ v4264)
   t71 = (v4288 ^ v4286)
   t72 = (v4290 * v4286)
   t73 = (v4301 >> 0x3c)
   t74 = (v4310 >> 0x20)
   t75 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t76 = (v4326 ^ v4279)
   t77 = (v4319 ^ v4297)
   t78 = (v4335 * v4286)
   t79 = (v4342 ^ v4264)
   t80 = (v4353 ^ v4346)
   t81 = (v4355 | v4328)
   t82 = (v4371 ^ v4369)
   t83 = (v4373 * v4369)
   t84 = (v4384 >> 0x3c)
   t85 = (v4393 >> 0x20)
   t86 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
   t87 = (v4402 ^ v4380)
   t88 = (v4409 * v4369)
   t89 = (v4416 ^ v4264)
   t90 = (v4427 ^ v4420)
   t91 = (v4470 - v4462)
   t92 = (v4429 | v4362)
   t93 = concat(0x0, ((v4509 == 1) ? 0x1 : 0x0))
   t94 = (v4517 ^ v4515)
   t95 = (v4519 * v4515)
   t96 = (v4530 >> 0x3c)
   t97 = (v4539 >> 0x20)
   t98 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
   t99 = (v4548 ^ v4526)
  t100 = (v4573 * v4515)
  t101 = (v4580 ^ v4264)
  t102 = (v4602 - v4462)
  t103 = (v4620 + v4612)
  t104 = (v4655 - v4647)
  t105 = (v4667 ^ v4665)
  t106 = (v4669 * v4665)
  t107 = (v4680 >> 0x3c)
  t108 = (v4689 >> 0x20)
  t109 = (v4691 >> (zext<64>(extract<7:0>(v4682)) & 0x3f))
  t110 = (v4698 ^ v4676)
  t111 = (v4714 ^ v4712)
  t112 = (v4716 * v4712)
  t113 = (v4727 >> 0x3c)
  t114 = (v4736 >> 0x20)
  t115 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
  t116 = (v4705 * v4665)
  t117 = (v4745 ^ v4723)
  t118 = (v4756 * v4712)
  t119 = (v4763 ^ v4752)
  t120 = (v4776 ^ v4774)
  t121 = (v4778 * v4774)
  t122 = (v4789 >> 0x3c)
  t123 = (v4798 >> 0x20)
  t124 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
  t125 = (v4814 ^ v4767)
  t126 = (v4807 ^ v4785)
  t127 = (v4823 * v4774)
  t128 = (v4830 ^ v4752)
  t129 = (v4841 ^ v4834)
  t130 = (v4843 | v4816)
  t131 = (v4859 ^ v4857)
  t132 = (v4861 * v4857)
  t133 = (v4872 >> 0x3c)
  t134 = (v4881 >> 0x20)
  t135 = (v4883 >> (zext<64>(extract<7:0>(v4874)) & 0x3f))
  t136 = (v4890 ^ v4868)
  t137 = (v4897 * v4857)
  t138 = (v4904 ^ v4752)
  t139 = (v4915 ^ v4908)
  t140 = (v4917 | v4850)
  t141 = concat(0x0, ((v4964 == 1) ? 0x1 : 0x0))
  t142 = (v4972 ^ v4970)
  t143 = (v4974 * v4970)
  t144 = (v4985 >> 0x3c)
  t145 = (v4994 >> 0x20)
  t146 = (v4996 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
  t147 = (v5003 ^ v4981)
  t148 = (v5017 * v4970)
  t149 = (v5024 ^ v4752)
  t150 = (v5028 - v4462)
  t151 = (v5067 + v5059)
  t152 = (v3938 + v4130)
  t153 = (v5109 + v5101)
  t154 = (v3174 - v5155)
  t155 = (v5174 + v5155)
  t156 = (v5374 - v5178)
  t157 = (v5543 - v5178)
  t158 = (v5589 + v5574)
  t159 = (v5678 - v5680)
  t160 = (v5670 - v5713)
  t161 = (v5759 ^ v5713)
  t162 = (v5774 - v5776)
  t163 = (v5776 - v5809)
  t164 = (v5767 - v5809)
  t165 = (v5881 + v4584)
  t166 = (v5931 + v5929)
  t167 = (v5988 + v4130)
  t168 = (v6173 + v5625)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2050)
  t177 = extract<55:48>(v2050)
  t178 = extract<47:40>(v2050)
  t179 = extract<39:32>(v2050)
  t180 = extract<31:24>(v2050)
  t181 = extract<23:16>(v2050)
  t182 = extract<15:8>(v2050)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2053)
  t212 = extract<55:48>(v2053)
  t213 = extract<47:40>(v2053)
  t214 = extract<39:32>(v2053)
  t215 = extract<31:24>(v2053)
  t216 = extract<23:16>(v2053)
  t217 = extract<15:8>(v2053)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v2403)
  t233 = extract<55:48>(v2403)
  t234 = extract<47:40>(v2403)
  t235 = extract<39:32>(v2403)
  t236 = extract<31:24>(v2403)
  t237 = extract<23:16>(v2403)
  t238 = extract<15:8>(v2403)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v2805)
  t254 = extract<55:48>(v2805)
  t255 = extract<47:40>(v2805)
  t256 = extract<39:32>(v2805)
  t257 = extract<31:24>(v2805)
  t258 = extract<23:16>(v2805)
  t259 = extract<15:8>(v2805)
  t260 = extract<63:56>(v2916)
  t261 = extract<55:48>(v2916)
  t262 = extract<47:40>(v2916)
  t263 = extract<39:32>(v2916)
  t264 = extract<31:24>(v2916)
  t265 = extract<23:16>(v2916)
  t266 = extract<15:8>(v2916)
  t267 = extract<63:56>(v3161)
  t268 = extract<55:48>(v3161)
  t269 = extract<47:40>(v3161)
  t270 = extract<39:32>(v3161)
  t271 = extract<31:24>(v3161)
  t272 = extract<23:16>(v3161)
  t273 = extract<15:8>(v3161)
  t274 = extract<63:56>(v3202)
  t275 = extract<55:48>(v3202)
  t276 = extract<47:40>(v3202)
  t277 = extract<39:32>(v3202)
  t278 = extract<31:24>(v3202)
  t279 = extract<23:16>(v3202)
  t280 = extract<15:8>(v3202)
  t281 = extract<63:56>(v3215)
  t282 = extract<55:48>(v3215)
  t283 = extract<47:40>(v3215)
  t284 = extract<39:32>(v3215)
  t285 = extract<31:24>(v3215)
  t286 = extract<23:16>(v3215)
  t287 = extract<15:8>(v3215)
  t288 = extract<63:56>(v3159)
  t289 = extract<55:48>(v3159)
  t290 = extract<47:40>(v3159)
  t291 = extract<39:32>(v3159)
  t292 = extract<31:24>(v3159)
  t293 = extract<23:16>(v3159)
  t294 = extract<15:8>(v3159)
  t295 = (v3673 - v3680)
  t296 = (extract<31:0>(v3697) & extract<31:0>(v3620))
  t297 = extract<63:56>(v4130)
  t298 = extract<55:48>(v4130)
  t299 = extract<47:40>(v4130)
  t300 = extract<39:32>(v4130)
  t301 = extract<31:24>(v4130)
  t302 = extract<23:16>(v4130)
  t303 = extract<15:8>(v4130)
  t304 = extract<63:56>(v4584)
  t305 = extract<55:48>(v4584)
  t306 = extract<47:40>(v4584)
  t307 = extract<39:32>(v4584)
  t308 = extract<31:24>(v4584)
  t309 = extract<23:16>(v4584)
  t310 = extract<15:8>(v4584)
  t311 = extract<63:56>(v5136)
  t312 = extract<55:48>(v5136)
  t313 = extract<47:40>(v5136)
  t314 = extract<39:32>(v5136)
  t315 = extract<31:24>(v5136)
  t316 = extract<23:16>(v5136)
  t317 = extract<15:8>(v5136)
  t318 = extract<63:56>(v5625)
  t319 = extract<55:48>(v5625)
  t320 = extract<47:40>(v5625)
  t321 = extract<39:32>(v5625)
  t322 = extract<31:24>(v5625)
  t323 = extract<23:16>(v5625)
  t324 = extract<15:8>(v5625)
  t325 = extract<63:56>(v5617)
  t326 = extract<55:48>(v5617)
  t327 = extract<47:40>(v5617)
  t328 = extract<39:32>(v5617)
  t329 = extract<31:24>(v5617)
  t330 = extract<23:16>(v5617)
  t331 = extract<15:8>(v5617)
  t332 = extract<63:56>(v5694)
  t333 = extract<55:48>(v5694)
  t334 = extract<47:40>(v5694)
  t335 = extract<39:32>(v5694)
  t336 = extract<31:24>(v5694)
  t337 = extract<23:16>(v5694)
  t338 = extract<15:8>(v5694)
  t339 = extract<63:56>(v5727)
  t340 = extract<55:48>(v5727)
  t341 = extract<47:40>(v5727)
  t342 = extract<39:32>(v5727)
  t343 = extract<31:24>(v5727)
  t344 = extract<23:16>(v5727)
  t345 = extract<15:8>(v5727)
  t346 = extract<63:56>(v5790)
  t347 = extract<55:48>(v5790)
  t348 = extract<47:40>(v5790)
  t349 = extract<39:32>(v5790)
  t350 = extract<31:24>(v5790)
  t351 = extract<23:16>(v5790)
  t352 = extract<15:8>(v5790)
  t353 = extract<63:56>(v5851)
  t354 = extract<55:48>(v5851)
  t355 = extract<47:40>(v5851)
  t356 = extract<39:32>(v5851)
  t357 = extract<31:24>(v5851)
  t358 = extract<23:16>(v5851)
  t359 = extract<15:8>(v5851)
  t360 = extract<63:56>(v5996)
  t361 = extract<55:48>(v5996)
  t362 = extract<47:40>(v5996)
  t363 = extract<39:32>(v5996)
  t364 = extract<31:24>(v5996)
  t365 = extract<23:16>(v5996)
  t366 = extract<15:8>(v5996)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd122c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14232c2c3: mov rbp, rsp
    rbp = v2770;

    // 0x14232c2cd: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14232c2dc: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14232c2e4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14232c2f3: mov rcx, rdx
    rcx = v2809;

    // 0x14232c2f6: mov r11, rdx
    r11 = v2809;

    // 0x14232c2f9: sub rcx, r10
    rcx = t1;

    // 0x14232c35f: xor rsi, qword ptr [r12 + 0x150]
    rsi = t2;

    // 0x14232c37b: mov rcx, r8
    rcx = v2792;

    // 0x14232c391: imul rsi, r15
    rsi = v2963;

    // 0x14232c3bc: add r11, r8
    r11 = v2975;

    // 0x14232c3ed: sub rdi, r8
    rdi = v3077;

    // 0x14232c41b: mov r8, r12
    r8 = v2673;

    // 0x14232c425: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14232c42d: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x14232c432: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14232c43e: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x14232c443: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2390;

    // 0x14232c451: mov rdx, qword ptr [r8 + 0xf0]
    rdx = v2406;

    // 0x14232c45c: mov rdi, qword ptr [r8 + 0x120]
    rdi = v2057;

    // 0x14232c46a: mov rdi, qword ptr [r8 + 0x170]
    rdi = v2049;

    // 0x14232c47c: sub rcx, rax
    rcx = v3176;

    // 0x14232c496: add rax, rsi
    rax = v3263;

    // 0x14232c499: sub rdi, rsi
    rdi = v3255;

    // 0x14232c4b1: add rcx, rax
    rcx = v3267;

    // 0x14232c4c5: mov rdi, rbx
    rdi = v3159;

    // 0x14232c4c8: xor rdi, rsi
    rdi = t3;

    // 0x14232c4cb: imul rdi, rsi
    rdi = t4;

    // 0x14232c4cf: mov rcx, rdi
    rcx = v3338;

    // 0x14232c4d2: shr rcx, 0x3c
    rcx = t5;

    // 0x14232c4d6: mov rax, rdi
    rax = v3338;

    // 0x14232c4d9: shr rax, 0x20
    rax = t6;

    // 0x14232c4dd: shr rax, cl
    rax = t7;

    // 0x14232c4e0: xor rax, rdi
    rax = t8;

    // 0x14232c4ed: mov r9, rbx
    r9 = v3159;

    // 0x14232c4f0: xor r9, r8
    r9 = t9;

    // 0x14232c4f3: imul r9, r8
    r9 = t10;

    // 0x14232c4f7: mov rcx, r9
    rcx = v3385;

    // 0x14232c4fa: shr rcx, 0x3c
    rcx = t11;

    // 0x14232c4fe: mov rdi, r9
    rdi = v3385;

    // 0x14232c501: shr rdi, 0x20
    rdi = t12;

    // 0x14232c505: shr rdi, cl
    rdi = t13;

    // 0x14232c508: imul rax, rsi
    rax = t14;

    // 0x14232c50c: xor rdi, r9
    rdi = t15;

    // 0x14232c50f: imul rdi, r8
    rdi = t16;

    // 0x14232c513: xor rdi, rax
    rdi = t17;

    // 0x14232c520: mov r9, rbx
    r9 = v3159;

    // 0x14232c523: xor r9, r8
    r9 = t18;

    // 0x14232c526: imul r9, r8
    r9 = t19;

    // 0x14232c52a: mov rcx, r9
    rcx = v3447;

    // 0x14232c52d: shr rcx, 0x3c
    rcx = t20;

    // 0x14232c531: mov r10, r9
    r10 = v3447;

    // 0x14232c534: shr r10, 0x20
    r10 = t21;

    // 0x14232c538: shr r10, cl
    r10 = t22;

    // 0x14232c545: add rsi, rdi
    rsi = t23;

    // 0x14232c548: xor r10, r9
    r10 = t24;

    // 0x14232c54b: imul r10, r8
    r10 = t25;

    // 0x14232c54f: xor r10, rax
    r10 = t26;

    // 0x14232c55c: xor r8, r10
    r8 = t27;

    // 0x14232c569: mov r9, rbx
    r9 = v3159;

    // 0x14232c570: xor r9, rdi
    r9 = t28;

    // 0x14232c573: imul r9, rdi
    r9 = t29;

    // 0x14232c577: mov rcx, r9
    rcx = v3535;

    // 0x14232c57a: shr rcx, 0x3c
    rcx = t30;

    // 0x14232c57e: mov r10, r9
    r10 = v3535;

    // 0x14232c581: shr r10, 0x20
    r10 = t31;

    // 0x14232c585: shr r10, cl
    r10 = t32;

    // 0x14232c588: xor r10, r9
    r10 = t33;

    // 0x14232c58b: imul r10, rdi
    r10 = t34;

    // 0x14232c58f: xor r10, rax
    r10 = t35;

    // 0x14232c59c: xor rcx, r10
    rcx = t36;

    // 0x14232c5a9: or rcx, r8
    rcx = t37;

    // 0x14232c5ac: sete dil
    rdi = t38;

    // 0x14232c5ba: mov r9, rbx
    r9 = v3159;

    // 0x14232c5bd: xor r9, r8
    r9 = t39;

    // 0x14232c5c0: imul r9, r8
    r9 = t40;

    // 0x14232c5c4: mov rcx, r9
    rcx = v3633;

    // 0x14232c5c7: shr rcx, 0x3c
    rcx = t41;

    // 0x14232c5cb: mov r10, r9
    r10 = v3633;

    // 0x14232c5ce: shr r10, 0x20
    r10 = t42;

    // 0x14232c5d2: shr r10, cl
    r10 = t43;

    // 0x14232c5d5: xor r10, r9
    r10 = t44;

    // 0x14232c5d8: imul r10, r8
    r10 = t45;

    // 0x14232c5dc: xor r10, rax
    r10 = t46;

    // 0x14232c5ee: sete bl
    rbx = t47;

    // 0x14232c5f1: and ebx, edi
    rbx = t48;

    // 0x14232c5f3: imul rbx, rsi
    rbx = t49;

    // 0x14232c601: mov r9, qword ptr [rbp - 0x28]
    r9 = v3189;

    // 0x14232c605: mov rdi, r9
    rdi = v3713;

    // 0x14232c608: xor rdi, rax
    rdi = v3711;

    // 0x14232c60f: mov rcx, rdi
    rcx = v3724;

    // 0x14232c616: mov rsi, rdi
    rsi = v3724;

    // 0x14232c62d: mov r10, r9
    r10 = v3713;

    // 0x14232c630: xor r10, r8
    r10 = v3760;

    // 0x14232c637: mov rcx, r10
    rcx = v3771;

    // 0x14232c63e: mov rdi, r10
    rdi = v3771;

    // 0x14232c660: mov r8, r9
    r8 = v3713;

    // 0x14232c663: xor r8, rax
    r8 = v3822;

    // 0x14232c66a: mov rcx, r8
    rcx = v3833;

    // 0x14232c671: mov r10, r8
    r10 = v3833;

    // 0x14232c69f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2807;

    // 0x14232c6b7: sub rdi, rbx
    rdi = t50;

    // 0x14232c6ba: add rdi, 0x83056
    rdi = t51;

    // 0x14232c6c1: imul rdi, r8
    rdi = v3930;

    // 0x14232c6d5: mov r10, r9
    r10 = v3713;

    // 0x14232c6d8: mov rdx, r9
    rdx = v3713;

    // 0x14232c6db: xor r10, r8
    r10 = v3951;

    // 0x14232c6e2: mov rcx, r10
    rcx = v3964;

    // 0x14232c6e9: mov r11, r10
    r11 = v3964;

    // 0x14232c712: mov r9, rcx
    r9 = v4035;

    // 0x14232c71f: mov r8, rdx
    r8 = v3955;

    // 0x14232c722: xor r8, rax
    r8 = v4039;

    // 0x14232c729: mov rcx, r8
    rcx = v4050;

    // 0x14232c730: mov rdx, r8
    rdx = v4050;

    // 0x14232c753: mov rax, qword ptr [rbp - 0x50]
    rax = v3146;

    // 0x14232c757: add rax, rbx
    rax = t52;

    // 0x14232c75e: add rbx, rdi
    rbx = t53;

    // 0x14232c761: mov rax, rdx
    rax = v4110;

    // 0x14232c764: sub rax, rbx
    rax = t54;

    // 0x14232c771: add r11, rax
    r11 = t55;

    // 0x14232c77e: mov rsi, r12
    rsi = v3174;

    // 0x14232c781: xor rsi, rax
    rsi = t56;

    // 0x14232c784: imul rsi, rax
    rsi = t57;

    // 0x14232c788: mov rcx, rsi
    rcx = v4188;

    // 0x14232c78b: shr rcx, 0x3c
    rcx = t58;

    // 0x14232c78f: mov rdx, rsi
    rdx = v4188;

    // 0x14232c792: shr rdx, 0x20
    rdx = t59;

    // 0x14232c796: shr rdx, cl
    rdx = t60;

    // 0x14232c799: xor rdx, rsi
    rdx = t61;

    // 0x14232c7a6: mov r10, r12
    r10 = v3174;

    // 0x14232c7a9: xor r10, r8
    r10 = t62;

    // 0x14232c7ac: imul r10, r8
    r10 = t63;

    // 0x14232c7b0: mov rcx, r10
    rcx = v4235;

    // 0x14232c7b3: shr rcx, 0x3c
    rcx = t64;

    // 0x14232c7b7: mov rsi, r10
    rsi = v4235;

    // 0x14232c7ba: shr rsi, 0x20
    rsi = t65;

    // 0x14232c7be: shr rsi, cl
    rsi = t66;

    // 0x14232c7c1: imul rdx, rax
    rdx = t67;

    // 0x14232c7c5: xor rsi, r10
    rsi = t68;

    // 0x14232c7c8: imul rsi, r8
    rsi = t69;

    // 0x14232c7cc: xor rsi, rdx
    rsi = t70;

    // 0x14232c7d9: mov r8, r12
    r8 = v3174;

    // 0x14232c7dc: xor r8, rax
    r8 = t71;

    // 0x14232c7df: imul r8, rax
    r8 = t72;

    // 0x14232c7e3: mov rcx, r8
    rcx = v4297;

    // 0x14232c7e6: shr rcx, 0x3c
    rcx = t73;

    // 0x14232c7ea: mov r10, r8
    r10 = v4297;

    // 0x14232c7ed: shr r10, 0x20
    r10 = t74;

    // 0x14232c7f1: shr r10, cl
    r10 = t75;

    // 0x14232c7fe: xor rcx, rsi
    rcx = t76;

    // 0x14232c801: xor r10, r8
    r10 = t77;

    // 0x14232c804: imul r10, rax
    r10 = t78;

    // 0x14232c808: xor r10, rdx
    r10 = t79;

    // 0x14232c815: xor rax, r10
    rax = t80;

    // 0x14232c818: or rax, rcx
    rax = t81;

    // 0x14232c825: mov r8, r12
    r8 = v3174;

    // 0x14232c828: xor r8, rsi
    r8 = t82;

    // 0x14232c82b: imul r8, rsi
    r8 = t83;

    // 0x14232c82f: mov rcx, r8
    rcx = v4380;

    // 0x14232c832: shr rcx, 0x3c
    rcx = t84;

    // 0x14232c836: mov r10, r8
    r10 = v4380;

    // 0x14232c839: shr r10, 0x20
    r10 = t85;

    // 0x14232c83d: shr r10, cl
    r10 = t86;

    // 0x14232c840: xor r10, r8
    r10 = t87;

    // 0x14232c843: imul r10, rsi
    r10 = t88;

    // 0x14232c847: xor r10, rdx
    r10 = t89;

    // 0x14232c854: xor rcx, r10
    rcx = t90;

    // 0x14232c85f: mov r15, r14
    r15 = v3898;

    // 0x14232c868: add rbx, r11
    rbx = v4149;

    // 0x14232c875: sub r9, rbx
    r9 = t91;

    // 0x14232c886: or rcx, rax
    rcx = t92;

    // 0x14232c889: sete sil
    rsi = t93;

    // 0x14232c88d: mov r8, rsi
    r8 = v4511;

    // 0x14232c89a: mov rsi, r12
    rsi = v3174;

    // 0x14232c89d: xor rsi, rax
    rsi = t94;

    // 0x14232c8a0: imul rsi, rax
    rsi = t95;

    // 0x14232c8a4: mov rcx, rsi
    rcx = v4526;

    // 0x14232c8a7: shr rcx, 0x3c
    rcx = t96;

    // 0x14232c8ab: mov r10, rsi
    r10 = v4526;

    // 0x14232c8ae: shr r10, 0x20
    r10 = t97;

    // 0x14232c8b2: shr r10, cl
    r10 = t98;

    // 0x14232c8bc: xor r10, rsi
    r10 = t99;

    // 0x14232c8bf: imul r10, rax
    r10 = t100;

    // 0x14232c8c3: xor r10, rdx
    r10 = t101;

    // 0x14232c8ca: mov rax, r10
    rax = v4584;

    // 0x14232c8cd: sub rax, rbx
    rax = t102;

    // 0x14232c8d0: sub rax, r9
    rax = v4604;

    // 0x14232c8dd: add rsi, rax
    rsi = t103;

    // 0x14232c8ec: add rax, rbx
    rax = v4462;

    // 0x14232c8f9: sub r8, rax
    r8 = t104;

    // 0x14232c906: mov r13, r12
    r13 = v3174;

    // 0x14232c909: xor r13, r10
    r13 = t105;

    // 0x14232c90c: imul r13, r10
    r13 = t106;

    // 0x14232c910: mov rcx, r13
    rcx = v4676;

    // 0x14232c913: shr rcx, 0x3c
    rcx = t107;

    // 0x14232c917: mov rax, r13
    rax = v4676;

    // 0x14232c91a: shr rax, 0x20
    rax = t108;

    // 0x14232c91e: shr rax, cl
    rax = t109;

    // 0x14232c921: xor rax, r13
    rax = t110;

    // 0x14232c92e: mov r14, r12
    r14 = v3174;

    // 0x14232c931: xor r14, rdx
    r14 = t111;

    // 0x14232c934: imul r14, rdx
    r14 = t112;

    // 0x14232c938: mov rcx, r14
    rcx = v4723;

    // 0x14232c93b: shr rcx, 0x3c
    rcx = t113;

    // 0x14232c93f: mov r13, r14
    r13 = v4723;

    // 0x14232c942: shr r13, 0x20
    r13 = t114;

    // 0x14232c946: shr r13, cl
    r13 = t115;

    // 0x14232c949: imul rax, r10
    rax = t116;

    // 0x14232c94d: xor r13, r14
    r13 = t117;

    // 0x14232c950: imul r13, rdx
    r13 = t118;

    // 0x14232c954: xor r13, rax
    r13 = t119;

    // 0x14232c961: mov r10, r12
    r10 = v3174;

    // 0x14232c964: xor r10, rdx
    r10 = t120;

    // 0x14232c967: imul r10, rdx
    r10 = t121;

    // 0x14232c96b: mov rcx, r10
    rcx = v4785;

    // 0x14232c96e: shr rcx, 0x3c
    rcx = t122;

    // 0x14232c972: mov r14, r10
    r14 = v4785;

    // 0x14232c975: shr r14, 0x20
    r14 = t123;

    // 0x14232c979: shr r14, cl
    r14 = t124;

    // 0x14232c986: xor rcx, r13
    rcx = t125;

    // 0x14232c989: xor r14, r10
    r14 = t126;

    // 0x14232c98c: imul r14, rdx
    r14 = t127;

    // 0x14232c990: xor r14, rax
    r14 = t128;

    // 0x14232c99d: xor r10, r14
    r10 = t129;

    // 0x14232c9a0: or r10, rcx
    r10 = t130;

    // 0x14232c9ad: mov r14, r12
    r14 = v3174;

    // 0x14232c9b0: xor r14, rdx
    r14 = t131;

    // 0x14232c9b3: imul r14, rdx
    r14 = t132;

    // 0x14232c9b7: mov rcx, r14
    rcx = v4868;

    // 0x14232c9ba: shr rcx, 0x3c
    rcx = t133;

    // 0x14232c9be: mov r13, r14
    r13 = v4868;

    // 0x14232c9c1: shr r13, 0x20
    r13 = t134;

    // 0x14232c9c5: shr r13, cl
    r13 = t135;

    // 0x14232c9c8: xor r13, r14
    r13 = t136;

    // 0x14232c9cb: imul r13, rdx
    r13 = t137;

    // 0x14232c9cf: xor r13, rax
    r13 = t138;

    // 0x14232c9dc: xor rcx, r13
    rcx = t139;

    // 0x14232c9df: mov r11, qword ptr [rbp - 0x10]
    r11 = v3058;

    // 0x14232c9f6: or rcx, r10
    rcx = t140;

    // 0x14232c9f9: sete dl
    rdx = t141;

    // 0x14232c9fc: mov r15, rdx
    r15 = v4966;

    // 0x14232ca09: mov r10, r12
    r10 = v3174;

    // 0x14232ca0c: xor r10, rdx
    r10 = t142;

    // 0x14232ca0f: imul r10, rdx
    r10 = t143;

    // 0x14232ca13: mov rcx, r10
    rcx = v4981;

    // 0x14232ca16: shr rcx, 0x3c
    rcx = t144;

    // 0x14232ca1a: mov r14, r10
    r14 = v4981;

    // 0x14232ca1d: shr r14, 0x20
    r14 = t145;

    // 0x14232ca21: shr r14, cl
    r14 = t146;

    // 0x14232ca27: xor r14, r10
    r14 = t147;

    // 0x14232ca2a: imul r14, rdx
    r14 = t148;

    // 0x14232ca2e: xor r14, rax
    r14 = t149;

    // 0x14232ca31: sub r14, rbx
    r14 = t150;

    // 0x14232ca34: sub r14, r9
    r14 = v5035;

    // 0x14232ca37: sub r14, rsi
    r14 = v5043;

    // 0x14232ca3a: sub r14, r8
    r14 = v5051;

    // 0x14232ca47: add rax, r14
    rax = t151;

    // 0x14232ca4a: add rdi, qword ptr [rbp - 0x48]
    rdi = t152;

    // 0x14232ca4e: add rdi, qword ptr [rbp - 8]
    rdi = v5077;

    // 0x14232ca52: add rdi, qword ptr [rbp - 0x60]
    rdi = v5085;

    // 0x14232ca56: add rdi, r8
    rdi = v5093;

    // 0x14232ca63: add rcx, rdi
    rcx = t153;

    // 0x14232ca6a: mov r10, r15
    r10 = v5010;

    // 0x14232ca71: add rcx, rax
    rcx = v5111;

    // 0x14232ca78: mov rax, qword ptr [rbp - 0x70]
    rax = v3159;

    // 0x14232ca7c: sub r12, rax
    r12 = t154;

    // 0x14232ca7f: mov r9, qword ptr [rbp - 0x38]
    r9 = v4081;

    // 0x14232ca83: or r9, qword ptr [rbp - 0x58]
    r9 = v3902;

    // 0x14232ca87: imul r9, r12
    r9 = v5157;

    // 0x14232ca8b: add r9, rax
    r9 = t155;

    // 0x14232ca93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3189;

    // 0x14232ca97: mov rdx, rsi
    rdx = v5188;

    // 0x14232ca9d: mov rcx, rsi
    rcx = v5188;

    // 0x14232caae: mov rdi, r8
    rdi = v5215;

    // 0x14232cabc: mov r14, r11
    r14 = v5228;

    // 0x14232caca: add r14, r13
    r14 = v5241;

    // 0x14232cacd: mov rbx, r14
    rbx = v5245;

    // 0x14232cad0: add r14, rdi
    r14 = v5221;

    // 0x14232cae0: add rax, rax
    rax = v5265;

    // 0x14232caed: add rdi, r14
    rdi = v5280;

    // 0x14232caf0: mov r15, rdi
    r15 = v5282;

    // 0x14232caf3: sub rdi, rax
    rdi = v5282;

    // 0x14232cb1f: mov r11, qword ptr [rbp - 0x30]
    r11 = v4555;

    // 0x14232cb23: or r11, qword ptr [rbp - 0x40]
    r11 = v4480;

    // 0x14232cb27: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2916;

    // 0x14232cb2e: sub r8, r9
    r8 = t156;

    // 0x14232cb35: or r10, qword ptr [rbp - 0x20]
    r10 = v4935;

    // 0x14232cb49: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x14232cb60: mov rdx, rcx
    rdx = v5404;

    // 0x14232cb74: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3022;

    // 0x14232cb7b: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3308;

    // 0x14232cb82: mov r13, qword ptr [rbp - 0x80]
    r13 = v3591;

    // 0x14232cbc0: sub rdi, r9
    rdi = t157;

    // 0x14232cbc3: sub rdi, r8
    rdi = v5581;

    // 0x14232cbc6: add rdi, rdx
    rdi = t158;

    // 0x14232cbc9: add r8, r9
    r8 = v5178;

    // 0x14232cbd0: add r8, rdi
    r8 = v5605;

    // 0x14232cbd3: mov rbx, qword ptr [rbp - 8]
    rbx = v5136;

    // 0x14232cbfb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2807;

    // 0x14232cc05: mov rcx, rax
    rcx = v5670;

    // 0x14232cc08: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3161;

    // 0x14232cc0f: sub rcx, rsi
    rcx = t159;

    // 0x14232cc16: add rcx, rsi
    rcx = v5680;

    // 0x14232cc1e: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3202;

    // 0x14232cc25: sub rax, rdi
    rax = t160;

    // 0x14232cc2c: add rax, rdi
    rax = v5713;

    // 0x14232cc44: mov rsi, rdx
    rsi = v5661;

    // 0x14232cc54: xor rcx, rdi
    rcx = t161;

    // 0x14232cc57: mov rax, rdi
    rax = v5713;

    // 0x14232cc5a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2805;

    // 0x14232cc61: sub rax, rdx
    rax = t162;

    // 0x14232cc68: add rax, rdx
    rax = v5776;

    // 0x14232cc73: mov rax, qword ptr [rbp - 0xc0]
    rax = v3215;

    // 0x14232cc7a: sub rdx, rax
    rdx = t163;

    // 0x14232cc81: sub rcx, rax
    rcx = t164;

    // 0x14232cc84: add rax, rdx
    rax = v5809;

    // 0x14232cc87: sub rcx, rdx
    rcx = v5823;

    // 0x14232cc8e: add rcx, rax
    rcx = v5831;

    // 0x14232cca6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3146;

    // 0x14232ccbe: add rdx, qword ptr [rbp - 0x68]
    rdx = t165;

    // 0x14232ccc2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4081;

    // 0x14232ccca: sub rdx, rcx
    rdx = v5907;

    // 0x14232cccd: mov rsi, rdx
    rsi = v5921;

    // 0x14232ccda: add rdx, rsi
    rdx = t166;

    // 0x14232ccdd: add rcx, rax
    rcx = v5872;

    // 0x14232cced: mov r8, qword ptr [rbp - 0x30]
    r8 = v4555;

    // 0x14232ccf5: add rax, rdx
    rax = v5951;

    // 0x14232cd0a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3176;

    // 0x14232cd14: add rax, qword ptr [rbp - 0x48]
    rax = t167;

    // 0x14232cd20: mov r10, qword ptr [rbp - 0x58]
    r10 = v3902;

    // 0x14232cd24: mov rax, r10
    rax = v6015;

    // 0x14232cd31: imul r10, rcx
    r10 = v6019;

    // 0x14232cd47: sub r10, rdx
    r10 = v6021;

    // 0x14232cd5c: sub r10, rsi
    r10 = v6033;

    // 0x14232cd66: sub r10, rcx
    r10 = v6055;

    // 0x14232cd85: imul rax, r8
    rax = v6097;

    // 0x14232cd89: sub r10, rdi
    r10 = v6075;

    // 0x14232cd97: add rax, rdx
    rax = v6123;

    // 0x14232cd9a: add rax, rsi
    rax = v6131;

    // 0x14232cd9d: add rax, rcx
    rax = v6139;

    // 0x14232cda0: add rax, rdi
    rax = v6147;

    // 0x14232cda3: add rax, r10
    rax = v6155;

    // 0x14232cdb3: add rcx, rbx
    rcx = t168;

    // 0x14232cdbd: pop rbp
    rbp = v2057;

    // 0x140410573: mov rsp, r12
    rsp = v5411;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5617;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5694;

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
    rbp = v5727;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5790;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5851;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140410583: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t169;
    *(uint8_t*)0x7fff001fee4e = t170;
    *(uint8_t*)0x7fff001fee4d = t171;
    *(uint8_t*)0x7fff001fee4c = t172;
    *(uint8_t*)0x7fff001fee4b = t173;
    *(uint8_t*)0x7fff001fee4a = t174;
    *(uint8_t*)0x7fff001fee49 = t175;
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
    *(uint8_t*)0x7fff001fee77 = t176;
    *(uint8_t*)0x7fff001fee76 = t177;
    *(uint8_t*)0x7fff001fee75 = t178;
    *(uint8_t*)0x7fff001fee74 = t179;
    *(uint8_t*)0x7fff001fee73 = t180;
    *(uint8_t*)0x7fff001fee72 = t181;
    *(uint8_t*)0x7fff001fee71 = t182;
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
    *(uint8_t*)0x7fff001fee97 = t183;
    *(uint8_t*)0x7fff001fee96 = t184;
    *(uint8_t*)0x7fff001fee95 = t185;
    *(uint8_t*)0x7fff001fee94 = t186;
    *(uint8_t*)0x7fff001fee93 = t187;
    *(uint8_t*)0x7fff001fee92 = t188;
    *(uint8_t*)0x7fff001fee91 = t189;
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
    *(uint8_t*)0x7fff001feecf = t190;
    *(uint8_t*)0x7fff001feece = t191;
    *(uint8_t*)0x7fff001feecd = t192;
    *(uint8_t*)0x7fff001feecc = t193;
    *(uint8_t*)0x7fff001feecb = t194;
    *(uint8_t*)0x7fff001feeca = t195;
    *(uint8_t*)0x7fff001feec9 = t196;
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
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint8_t*)0x7fff001fef2f = t204;
    *(uint8_t*)0x7fff001fef2e = t205;
    *(uint8_t*)0x7fff001fef2d = t206;
    *(uint8_t*)0x7fff001fef2c = t207;
    *(uint8_t*)0x7fff001fef2b = t208;
    *(uint8_t*)0x7fff001fef2a = t209;
    *(uint8_t*)0x7fff001fef29 = t210;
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
    *(uint8_t*)0x7fff001fef3f = t211;
    *(uint8_t*)0x7fff001fef3e = t212;
    *(uint8_t*)0x7fff001fef3d = t213;
    *(uint8_t*)0x7fff001fef3c = t214;
    *(uint8_t*)0x7fff001fef3b = t215;
    *(uint8_t*)0x7fff001fef3a = t216;
    *(uint8_t*)0x7fff001fef39 = t217;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t218;
    *(uint8_t*)0x7fff001fef46 = t219;
    *(uint8_t*)0x7fff001fef45 = t220;
    *(uint8_t*)0x7fff001fef44 = t221;
    *(uint8_t*)0x7fff001fef43 = t222;
    *(uint8_t*)0x7fff001fef42 = t223;
    *(uint8_t*)0x7fff001fef41 = t224;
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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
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
    *(uint8_t*)0x7fff001fef97 = t232;
    *(uint8_t*)0x7fff001fef96 = t233;
    *(uint8_t*)0x7fff001fef95 = t234;
    *(uint8_t*)0x7fff001fef94 = t235;
    *(uint8_t*)0x7fff001fef93 = t236;
    *(uint8_t*)0x7fff001fef92 = t237;
    *(uint8_t*)0x7fff001fef91 = t238;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t239;
    *(uint8_t*)0x7fff001fef9e = t240;
    *(uint8_t*)0x7fff001fef9d = t241;
    *(uint8_t*)0x7fff001fef9c = t242;
    *(uint8_t*)0x7fff001fef9b = t243;
    *(uint8_t*)0x7fff001fef9a = t244;
    *(uint8_t*)0x7fff001fef99 = t245;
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
    *(uint8_t*)0x7fff001fefb7 = t246;
    *(uint8_t*)0x7fff001fefb6 = t247;
    *(uint8_t*)0x7fff001fefb5 = t248;
    *(uint8_t*)0x7fff001fefb4 = t249;
    *(uint8_t*)0x7fff001fefb3 = t250;
    *(uint8_t*)0x7fff001fefb2 = t251;
    *(uint8_t*)0x7fff001fefb1 = t252;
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

    // 0x1403bbe58: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd123d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd124e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14232c2c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14232c2d5: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x14232c2fc: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t253;
    *(uint8_t*)0x7fff001fed7e = t254;
    *(uint8_t*)0x7fff001fed7d = t255;
    *(uint8_t*)0x7fff001fed7c = t256;
    *(uint8_t*)0x7fff001fed7b = t257;
    *(uint8_t*)0x7fff001fed7a = t258;
    *(uint8_t*)0x7fff001fed79 = t259;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x14232c310: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb2d1b5339e82474e;

    // 0x14232c324: cmp r9, rax
    *(bytes<0>*)<sym> = 0x72871cf0e1d0244;

    // 0x14232c335: cmp r9, rax
    *(bytes<0>*)<sym> = 0x72871cf0e1d0243;

    // 0x14232c367: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t260;
    *(uint8_t*)0x7fff001fed96 = t261;
    *(uint8_t*)0x7fff001fed95 = t262;
    *(uint8_t*)0x7fff001fed94 = t263;
    *(uint8_t*)0x7fff001fed93 = t264;
    *(uint8_t*)0x7fff001fed92 = t265;
    *(uint8_t*)0x7fff001fed91 = t266;
    *(uint64_t*)0x7fff001fed90 = v2916;

    // 0x14232c3bf: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3022;

    // 0x14232c3d3: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x826ddd460435267a;

    // 0x14232c407: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x81;
    *(uint8_t*)0x7fff001fee1e = 0x8;
    *(uint8_t*)0x7fff001fee1d = 0xed;
    *(uint8_t*)0x7fff001fee1c = 0xcc;
    *(uint8_t*)0x7fff001fee1b = 0x24;
    *(uint8_t*)0x7fff001fee1a = 0x71;
    *(uint8_t*)0x7fff001fee19 = 0xae;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x14232c41e: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x14232c429: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x5f;
    *(uint8_t*)0x7fff001fede6 = 0xff;
    *(uint8_t*)0x7fff001fede5 = 0xe3;
    *(uint8_t*)0x7fff001fede4 = 0xfd;
    *(uint8_t*)0x7fff001fede3 = 0x80;
    *(uint8_t*)0x7fff001fede2 = 0x43;
    *(uint8_t*)0x7fff001fede1 = 0x55;
    *(uint64_t*)0x7fff001fede0 = v3146;

    // 0x14232c437: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t267;
    *(uint8_t*)0x7fff001fed8e = t268;
    *(uint8_t*)0x7fff001fed8d = t269;
    *(uint8_t*)0x7fff001fed8c = t270;
    *(uint8_t*)0x7fff001fed8b = t271;
    *(uint8_t*)0x7fff001fed8a = t272;
    *(uint8_t*)0x7fff001fed89 = t273;
    *(uint64_t*)0x7fff001fed88 = v3161;

    // 0x14232c44a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3176;

    // 0x14232c458: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3189;

    // 0x14232c463: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t274;
    *(uint8_t*)0x7fff001fed86 = t275;
    *(uint8_t*)0x7fff001fed85 = t276;
    *(uint8_t*)0x7fff001fed84 = t277;
    *(uint8_t*)0x7fff001fed83 = t278;
    *(uint8_t*)0x7fff001fed82 = t279;
    *(uint8_t*)0x7fff001fed81 = t280;
    *(uint64_t*)0x7fff001fed80 = v3202;

    // 0x14232c471: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t281;
    *(uint8_t*)0x7fff001fed76 = t282;
    *(uint8_t*)0x7fff001fed75 = t283;
    *(uint8_t*)0x7fff001fed74 = t284;
    *(uint8_t*)0x7fff001fed73 = t285;
    *(uint8_t*)0x7fff001fed72 = t286;
    *(uint8_t*)0x7fff001fed71 = t287;
    *(uint64_t*)0x7fff001fed70 = v3215;

    // 0x14232c4ad: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3058;

    // 0x14232c4b4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3308;

    // 0x14232c56c: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t288;
    *(uint8_t*)0x7fff001fedc6 = t289;
    *(uint8_t*)0x7fff001fedc5 = t290;
    *(uint8_t*)0x7fff001fedc4 = t291;
    *(uint8_t*)0x7fff001fedc3 = t292;
    *(uint8_t*)0x7fff001fedc2 = t293;
    *(uint8_t*)0x7fff001fedc1 = t294;
    *(uint64_t*)0x7fff001fedc0 = v3159;

    // 0x14232c5a3: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3591;

    // 0x14232c5eb: cmp r10, rax
    *(bytes<0>*)<sym> = t295;

    // 0x14232c5f1: and ebx, edi
    *(bytes<0>*)<sym> = t296;

    // 0x14232c6a9: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3902;

    // 0x14232c70c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2c58565979b0f252;

    // 0x14232c741: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4081;

    // 0x14232c74f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xaa;
    *(uint8_t*)0x7fff001fedbe = 0xf8;
    *(uint8_t*)0x7fff001fedbd = 0xe1;
    *(uint8_t*)0x7fff001fedbc = 0x51;
    *(uint8_t*)0x7fff001fedbb = 0x39;
    *(uint8_t*)0x7fff001fedba = 0xfd;
    *(uint8_t*)0x7fff001fedb9 = 0x51;
    *(uint64_t*)0x7fff001fedb8 = v4110;

    // 0x14232c75a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t297;
    *(uint8_t*)0x7fff001fedee = t298;
    *(uint8_t*)0x7fff001feded = t299;
    *(uint8_t*)0x7fff001fedec = t300;
    *(uint8_t*)0x7fff001fedeb = t301;
    *(uint8_t*)0x7fff001fedea = t302;
    *(uint8_t*)0x7fff001fede9 = t303;
    *(uint64_t*)0x7fff001fede8 = v4130;

    // 0x14232c85b: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4436;

    // 0x14232c87c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4480;

    // 0x14232c8b8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4555;

    // 0x14232c8c6: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t304;
    *(uint8_t*)0x7fff001fedce = t305;
    *(uint8_t*)0x7fff001fedcd = t306;
    *(uint8_t*)0x7fff001fedcc = t307;
    *(uint8_t*)0x7fff001fedcb = t308;
    *(uint8_t*)0x7fff001fedca = t309;
    *(uint8_t*)0x7fff001fedc9 = t310;
    *(uint64_t*)0x7fff001fedc8 = v4584;

    // 0x14232c8e8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4634;

    // 0x14232c9ec: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4935;

    // 0x14232ca6d: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5010;

    // 0x14232ca74: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t311;
    *(uint8_t*)0x7fff001fee2e = t312;
    *(uint8_t*)0x7fff001fee2d = t313;
    *(uint8_t*)0x7fff001fee2c = t314;
    *(uint8_t*)0x7fff001fee2b = t315;
    *(uint8_t*)0x7fff001fee2a = t316;
    *(uint8_t*)0x7fff001fee29 = t317;
    *(uint64_t*)0x7fff001fee28 = v5136;

    // 0x14232cb69: cmp r13, rbx
    *(bytes<0>*)<sym> = v5241;

    // 0x14232cb6f: cmp rcx, rbx
    *(bytes<0>*)<sym> = v5404;

    // 0x14232cb86: mov qword ptr [r13 + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5473;

    // 0x14232cb9f: cmp r15, r14
    *(bytes<0>*)<sym> = v5422;

    // 0x14232cbb1: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14232cbd7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t318;
    *(uint8_t*)0x7fff001fee46 = t319;
    *(uint8_t*)0x7fff001fee45 = t320;
    *(uint8_t*)0x7fff001fee44 = t321;
    *(uint8_t*)0x7fff001fee43 = t322;
    *(uint8_t*)0x7fff001fee42 = t323;
    *(uint8_t*)0x7fff001fee41 = t324;
    *(uint64_t*)0x7fff001fee40 = v5625;

    // 0x14232cbdb: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
    *(uint64_t*)0x7fff001fee48 = v5617;

    // 0x14232cc19: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
    *(uint64_t*)0x7fff001fee70 = v5694;

    // 0x14232cc2f: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
    *(uint64_t*)0x7fff001fef60 = v5727;

    // 0x14232cc6b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t346;
    *(uint8_t*)0x7fff001fef9e = t347;
    *(uint8_t*)0x7fff001fef9d = t348;
    *(uint8_t*)0x7fff001fef9c = t349;
    *(uint8_t*)0x7fff001fef9b = t350;
    *(uint8_t*)0x7fff001fef9a = t351;
    *(uint8_t*)0x7fff001fef99 = t352;
    *(uint64_t*)0x7fff001fef98 = v5790;

    // 0x14232cc91: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
    *(uint64_t*)0x7fff001fefb0 = v5851;

    // 0x14232ccf8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd;
    *(uint8_t*)0x7fff001fefde = 0xbb;
    *(uint8_t*)0x7fff001fefdd = 0xb2;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint8_t*)0x7fff001fefdb = 0x4d;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0x73;
    *(uint64_t*)0x7fff001fefd8 = v5965;

    // 0x14232cd18: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t360;
    *(uint8_t*)0x7fff001fefe6 = t361;
    *(uint8_t*)0x7fff001fefe5 = t362;
    *(uint8_t*)0x7fff001fefe4 = t363;
    *(uint8_t*)0x7fff001fefe3 = t364;
    *(uint8_t*)0x7fff001fefe2 = t365;
    *(uint8_t*)0x7fff001fefe1 = t366;
    *(uint64_t*)0x7fff001fefe0 = v5996;

    // 0x140410576: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x14041057b;

    // 0x140410583: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x140410587;

    // 0x1964: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
