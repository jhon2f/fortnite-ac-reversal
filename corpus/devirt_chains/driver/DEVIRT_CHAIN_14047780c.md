# Devirtualized pseudocode — chain driver_14047780c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047780c` |
| seed | `0xcc51279e73696c5d` |
| insns_emulated | `3212` |
| expected_insns | `537` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x68b4d7ef79b5de58` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 521 |
| raw mem_writes | 6049 |
| stmts after lifting | 1428 |
| constant-only writes before fold | 823 |
| constant-only writes after fold  | 823 |
| byte-stores coalesced | 75 |
| stmts killed by DCE | 356 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x68b4d7ef79b5c9ee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x68b4d7ef79b5de5a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3557 ^ v3555)
    t3 = (v3559 * v3555)
    t4 = (v3570 >> 0x3c)
    t5 = (v3579 >> 0x20)
    t6 = (v3581 >> (zext<64>(extract<7:0>(v3572)) & 0x3f))
    t7 = (v3601 ^ v3566)
    t8 = (v3664 * v3555)
    t9 = (v3677 ^ v3675)
   t10 = (v3679 * v3675)
   t11 = (v3690 >> 0x3c)
   t12 = (v3699 >> 0x20)
   t13 = (v3701 >> (zext<64>(extract<7:0>(v3692)) & 0x3f))
   t14 = (v3708 ^ v3686)
   t15 = (v3715 * v3675)
   t16 = (v3722 ^ v3671)
   t17 = (v3733 + v3726)
   t18 = (v3745 ^ v3743)
   t19 = (v3747 * v3743)
   t20 = (v3758 >> 0x3c)
   t21 = (v3767 >> 0x20)
   t22 = (v3769 >> (zext<64>(extract<7:0>(v3760)) & 0x3f))
   t23 = (v3776 ^ v3754)
   t24 = (v3783 * v3743)
   t25 = (v3790 ^ v3671)
   t26 = (v3803 ^ v3801)
   t27 = (v3805 * v3801)
   t28 = (v3816 >> 0x3c)
   t29 = (v3825 >> 0x20)
   t30 = (v3827 >> (zext<64>(extract<7:0>(v3818)) & 0x3f))
   t31 = (v3841 ^ v3794)
   t32 = (v3834 ^ v3812)
   t33 = (v3850 * v3801)
   t34 = (v3857 ^ v3671)
   t35 = (v3868 ^ v3861)
   t36 = (v3870 | v3843)
   t37 = concat(0x0, ((v3889 == 1) ? 0x1 : 0x0))
   t38 = (v3483 ^ v3893)
   t39 = (v3895 * v3893)
   t40 = (v3906 >> 0x3c)
   t41 = (v3915 >> 0x20)
   t42 = (v3917 >> (zext<64>(extract<7:0>(v3908)) & 0x3f))
   t43 = (v3924 ^ v3902)
   t44 = (v3931 * v3893)
   t45 = (v3938 ^ v3671)
   t46 = concat(0x0, ((v3964 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3968)
   t48 = (v3980 ^ v3976)
   t49 = (v3982 * v3976)
   t50 = (v3993 >> 0x3c)
   t51 = (v4002 >> 0x20)
   t52 = (v4004 >> (zext<64>(extract<7:0>(v3995)) & 0x3f))
   t53 = (v3969 * v3735)
   t54 = (v4011 ^ v3989)
   t55 = (v4022 * v3976)
   t56 = (v4035 ^ v4033)
   t57 = (v4037 * v4033)
   t58 = (v4048 >> 0x3c)
   t59 = (v4057 >> 0x20)
   t60 = (v4059 >> (zext<64>(extract<7:0>(v4050)) & 0x3f))
   t61 = (v4066 ^ v4044)
   t62 = (v4073 * v4033)
   t63 = (v4029 ^ v4080)
   t64 = (v4091 ^ v4084)
   t65 = (v4115 ^ v4113)
   t66 = (v4117 * v4113)
   t67 = (v4128 >> 0x3c)
   t68 = (v4137 >> 0x20)
   t69 = (v4139 >> (zext<64>(extract<7:0>(v4130)) & 0x3f))
   t70 = (v4146 ^ v4124)
   t71 = (v4153 * v4113)
   t72 = (v4160 ^ v4080)
   t73 = (v4171 ^ v4164)
   t74 = (v4213 - v4018)
   t75 = (v4215 + 0xe97c6)
   t76 = (v4235 | v4173)
   t77 = concat(extract<63:8>(v4173), ((v4242 == 1) ? 0x1 : 0x0))
   t78 = (v3978 ^ v4246)
   t79 = (v4261 * v4246)
   t80 = (v4272 >> 0x3c)
   t81 = (v4281 >> 0x20)
   t82 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t83 = (v4290 ^ v4268)
   t84 = (v4297 * v4246)
   t85 = concat(0x0, (0x1 & ((v4242 == 1) ? 0x1 : 0x0)))
   t86 = (v4304 ^ v4080)
   t87 = (v4324 ^ v4317)
   t88 = concat(0x0, ((v4338 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4356)
   t90 = (v4361 ^ v4359)
   t91 = (v4363 * v4359)
   t92 = (v4374 >> 0x3c)
   t93 = (v4383 >> 0x20)
   t94 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t95 = zext<?>(v4399)
   t96 = (v4392 ^ v4370)
   t97 = (v4418 * v4359)
   t98 = (v4425 ^ v4080)
   t99 = (v3588 + v4018)
  t100 = (v4018 + v4231)
  t101 = (v4457 - v4449)
  t102 = (v4467 + v4459)
  t103 = (v4469 * v4400)
  t104 = (v4523 - v4449)
  t105 = (v4525 - v4477)
  t106 = (v4873 - v4449)
  t107 = (v4880 - v4477)
  t108 = (v4904 + v4896)
  t109 = (v4231 + v4914)
  t110 = (v4916 + v4477)
  t111 = (v4940 + v4932)
  t112 = (v4969 | v4093)
  t113 = (v4984 - v4986)
  t114 = (v4971 | v4173)
  t115 = concat(extract<63:8>(v5005), ((v5010 == 0) ? 0x1 : 0x0))
  t116 = concat(extract<63:8>(v5005), (((v5010 == 0) ? 0x1 : 0x0) & 0x18))
  t117 = zext<?>(v5042)
  t118 = (v5052 * v5045)
  t119 = (v5054 + v4986)
  t120 = (v5077 - v4986)
  t121 = (v5114 * v5045)
  t122 = (v5122 + v5112)
  t123 = (v5166 + v4429)
  t124 = (v5174 * v5192)
  t125 = (v5184 + v5194)
  t126 = (v5221 + v4914)
  t127 = (v5264 * v5192)
  t128 = (v5258 - v5272)
  t129 = (v5286 + v5284)
  t130 = (v5300 + v5272)
  t131 = (v5324 + v5316)
  t132 = (v5326 + v4954)
  t133 = extract<63:56>(v2048)
  t134 = extract<55:48>(v2048)
  t135 = extract<47:40>(v2048)
  t136 = extract<39:32>(v2048)
  t137 = extract<31:24>(v2048)
  t138 = extract<23:16>(v2048)
  t139 = extract<15:8>(v2048)
  t140 = extract<63:56>(v2050)
  t141 = extract<55:48>(v2050)
  t142 = extract<47:40>(v2050)
  t143 = extract<39:32>(v2050)
  t144 = extract<31:24>(v2050)
  t145 = extract<23:16>(v2050)
  t146 = extract<15:8>(v2050)
  t147 = extract<63:56>(v2054)
  t148 = extract<55:48>(v2054)
  t149 = extract<47:40>(v2054)
  t150 = extract<39:32>(v2054)
  t151 = extract<31:24>(v2054)
  t152 = extract<23:16>(v2054)
  t153 = extract<15:8>(v2054)
  t154 = extract<63:56>(v2058)
  t155 = extract<55:48>(v2058)
  t156 = extract<47:40>(v2058)
  t157 = extract<39:32>(v2058)
  t158 = extract<31:24>(v2058)
  t159 = extract<23:16>(v2058)
  t160 = extract<15:8>(v2058)
  t161 = extract<63:56>(v2056)
  t162 = extract<55:48>(v2056)
  t163 = extract<47:40>(v2056)
  t164 = extract<39:32>(v2056)
  t165 = extract<31:24>(v2056)
  t166 = extract<23:16>(v2056)
  t167 = extract<15:8>(v2056)
  t168 = extract<63:56>(v2051)
  t169 = extract<55:48>(v2051)
  t170 = extract<47:40>(v2051)
  t171 = extract<39:32>(v2051)
  t172 = extract<31:24>(v2051)
  t173 = extract<23:16>(v2051)
  t174 = extract<15:8>(v2051)
  t175 = extract<63:56>(v2053)
  t176 = extract<55:48>(v2053)
  t177 = extract<47:40>(v2053)
  t178 = extract<39:32>(v2053)
  t179 = extract<31:24>(v2053)
  t180 = extract<23:16>(v2053)
  t181 = extract<15:8>(v2053)
  t182 = extract<63:56>(v2055)
  t183 = extract<55:48>(v2055)
  t184 = extract<47:40>(v2055)
  t185 = extract<39:32>(v2055)
  t186 = extract<31:24>(v2055)
  t187 = extract<23:16>(v2055)
  t188 = extract<15:8>(v2055)
  t189 = extract<63:56>(v2057)
  t190 = extract<55:48>(v2057)
  t191 = extract<47:40>(v2057)
  t192 = extract<39:32>(v2057)
  t193 = extract<31:24>(v2057)
  t194 = extract<23:16>(v2057)
  t195 = extract<15:8>(v2057)
  t196 = extract<63:56>(v2403)
  t197 = extract<55:48>(v2403)
  t198 = extract<47:40>(v2403)
  t199 = extract<39:32>(v2403)
  t200 = extract<31:24>(v2403)
  t201 = extract<23:16>(v2403)
  t202 = extract<15:8>(v2403)
  t203 = extract<63:56>(v2059)
  t204 = extract<55:48>(v2059)
  t205 = extract<47:40>(v2059)
  t206 = extract<39:32>(v2059)
  t207 = extract<31:24>(v2059)
  t208 = extract<23:16>(v2059)
  t209 = extract<15:8>(v2059)
  t210 = extract<63:56>(v2049)
  t211 = extract<55:48>(v2049)
  t212 = extract<47:40>(v2049)
  t213 = extract<39:32>(v2049)
  t214 = extract<31:24>(v2049)
  t215 = extract<23:16>(v2049)
  t216 = extract<15:8>(v2049)
  t217 = extract<63:56>(v3608)
  t218 = extract<55:48>(v3608)
  t219 = extract<47:40>(v3608)
  t220 = extract<39:32>(v3608)
  t221 = extract<31:24>(v3608)
  t222 = extract<23:16>(v3608)
  t223 = extract<15:8>(v3608)
  t224 = (v3942 - v3949)
  t225 = (extract<31:0>(v3966) & extract<31:0>(v3891))
  t226 = extract<63:56>(v4093)
  t227 = extract<55:48>(v4093)
  t228 = extract<47:40>(v4093)
  t229 = extract<39:32>(v4093)
  t230 = extract<31:24>(v4093)
  t231 = extract<23:16>(v4093)
  t232 = extract<15:8>(v4093)
  t233 = extract<63:56>(v4173)
  t234 = extract<55:48>(v4173)
  t235 = extract<47:40>(v4173)
  t236 = extract<39:32>(v4173)
  t237 = extract<31:24>(v4173)
  t238 = extract<23:16>(v4173)
  t239 = extract<15:8>(v4173)
  t240 = extract<63:56>(v3978)
  t241 = extract<55:48>(v3978)
  t242 = extract<47:40>(v3978)
  t243 = extract<39:32>(v3978)
  t244 = extract<31:24>(v3978)
  t245 = extract<23:16>(v3978)
  t246 = extract<15:8>(v3978)
  t247 = extract<63:56>(v4333)
  t248 = extract<55:48>(v4333)
  t249 = extract<47:40>(v4333)
  t250 = extract<39:32>(v4333)
  t251 = extract<31:24>(v4333)
  t252 = extract<23:16>(v4333)
  t253 = extract<15:8>(v4333)
  t254 = (0x1 & ((v4242 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v4355)
  t256 = (extract<31:0>(v4353) & v4356)
  t257 = extract<63:56>(v4400)
  t258 = extract<55:48>(v4400)
  t259 = extract<47:40>(v4400)
  t260 = extract<39:32>(v4400)
  t261 = extract<31:24>(v4399)
  t262 = extract<23:16>(v4399)
  t263 = extract<15:8>(v4399)
  t264 = extract<63:56>(v4436)
  t265 = extract<55:48>(v4436)
  t266 = extract<47:40>(v4436)
  t267 = extract<39:32>(v4436)
  t268 = extract<31:24>(v4436)
  t269 = extract<23:16>(v4436)
  t270 = extract<15:8>(v4436)
  t271 = extract<63:56>(v4954)
  t272 = extract<55:48>(v4954)
  t273 = extract<47:40>(v4954)
  t274 = extract<39:32>(v4954)
  t275 = extract<31:24>(v4954)
  t276 = extract<23:16>(v4954)
  t277 = extract<15:8>(v4954)
  t278 = (((v5010 == 0) ? 0x1 : 0x0) & 0x18)
  t279 = zext<?>(v5041)
  t280 = extract<63:56>(v5058)
  t281 = extract<55:48>(v5058)
  t282 = extract<47:40>(v5058)
  t283 = extract<39:32>(v5058)
  t284 = extract<31:24>(v5058)
  t285 = extract<23:16>(v5058)
  t286 = extract<15:8>(v5058)
  t287 = extract<63:56>(v5091)
  t288 = extract<55:48>(v5091)
  t289 = extract<47:40>(v5091)
  t290 = extract<39:32>(v5091)
  t291 = extract<31:24>(v5091)
  t292 = extract<23:16>(v5091)
  t293 = extract<15:8>(v5091)
  t294 = extract<63:56>(v5126)
  t295 = extract<55:48>(v5126)
  t296 = extract<47:40>(v5126)
  t297 = extract<39:32>(v5126)
  t298 = extract<31:24>(v5126)
  t299 = extract<23:16>(v5126)
  t300 = extract<15:8>(v5126)
  t301 = extract<63:56>(v5198)
  t302 = extract<55:48>(v5198)
  t303 = extract<47:40>(v5198)
  t304 = extract<39:32>(v5198)
  t305 = extract<31:24>(v5198)
  t306 = extract<23:16>(v5198)
  t307 = extract<15:8>(v5198)
  t308 = extract<63:56>(v5229)
  t309 = extract<55:48>(v5229)
  t310 = extract<47:40>(v5229)
  t311 = extract<39:32>(v5229)
  t312 = extract<31:24>(v5229)
  t313 = extract<23:16>(v5229)
  t314 = extract<15:8>(v5229)
  t315 = extract<7:0>(v5400)
  t316 = (0x2 * extract<7:0>(v5400))
  t317 = (0x3 * extract<7:0>(v5400))
  t318 = (0x4 * extract<7:0>(v5400))
  t319 = (0x5 * extract<7:0>(v5400))
  t320 = (0x6 * extract<7:0>(v5400))
  t321 = (0x7 * extract<7:0>(v5400))
  t322 = (0x8 * extract<7:0>(v5400))
  t323 = (0x9 * extract<7:0>(v5400))
  t324 = (0xa * extract<7:0>(v5400))
  t325 = (0xb * extract<7:0>(v5400))
  t326 = (0xc * extract<7:0>(v5400))
  t327 = (0xd * extract<7:0>(v5400))
  t328 = (0xe * extract<7:0>(v5400))
  t329 = (0xf * extract<7:0>(v5400))
  t330 = (0x10 * extract<7:0>(v5400))
  t331 = (0x11 * extract<7:0>(v5400))
  t332 = (0x12 * extract<7:0>(v5400))
  t333 = (0x13 * extract<7:0>(v5400))
  t334 = (0x14 * extract<7:0>(v5400))
  t335 = (0x15 * extract<7:0>(v5400))
  t336 = (0x16 * extract<7:0>(v5400))
  t337 = (0x17 * extract<7:0>(v5400))
  t338 = (0x18 * extract<7:0>(v5400))
  t339 = (0x19 * extract<7:0>(v5400))
  t340 = (0x1a * extract<7:0>(v5400))
  t341 = (0x1b * extract<7:0>(v5400))
  t342 = (0x1c * extract<7:0>(v5400))
  t343 = (0x1d * extract<7:0>(v5400))
  t344 = (0x1e * extract<7:0>(v5400))
  t345 = (0x1f * extract<7:0>(v5400))
  t346 = (0x20 * extract<7:0>(v5400))
  t347 = (0x21 * extract<7:0>(v5400))
  t348 = (0x22 * extract<7:0>(v5400))
  t349 = (0x23 * extract<7:0>(v5400))
  t350 = (0x24 * extract<7:0>(v5400))
  t351 = (0x25 * extract<7:0>(v5400))
  t352 = (0x26 * extract<7:0>(v5400))
  t353 = (0x27 * extract<7:0>(v5400))
  t354 = (0x28 * extract<7:0>(v5400))
  t355 = (0x29 * extract<7:0>(v5400))
  t356 = (0x2a * extract<7:0>(v5400))
  t357 = (0x2b * extract<7:0>(v5400))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b99513: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400a3505: mov rbp, rsp
    rbp = v2783;

    // 0x1400a350f: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1400a351e: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1400a3526: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x1400a3566: seta bl
    rbx = t1;

    // 0x1400a35a0: add rcx, rax
    rcx = v2842;

    // 0x1400a35b0: mov r15, r13
    r15 = v2818;

    // 0x1400a35bd: mov rdx, r11
    rdx = v2982;

    // 0x1400a35d2: mov rcx, r14
    rcx = v3009;

    // 0x1400a35e4: add rcx, rax
    rcx = v3022;

    // 0x1400a35e7: mov r10, rcx
    r10 = v3037;

    // 0x1400a35ea: add rcx, rdx
    rcx = v2988;

    // 0x1400a3628: mov rdi, rdx
    rdi = v3064;

    // 0x1400a3683: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x1400a3697: mov r9, rdx
    r9 = v3064;

    // 0x1400a36ea: mov r10, qword ptr [rbp - 0x30]
    r10 = v2673;

    // 0x1400a36ee: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x1400a3718: mov r9, rcx
    r9 = v3535;

    // 0x1400a372c: mov rdi, rdx
    rdi = v3483;

    // 0x1400a372f: xor rdi, rax
    rdi = t2;

    // 0x1400a3732: imul rdi, rax
    rdi = t3;

    // 0x1400a3736: mov rcx, rdi
    rcx = v3566;

    // 0x1400a3739: shr rcx, 0x3c
    rcx = t4;

    // 0x1400a373d: mov rsi, rdi
    rsi = v3566;

    // 0x1400a3740: shr rsi, 0x20
    rsi = t5;

    // 0x1400a3744: mov r11, qword ptr [r10]
    r11 = v2710;

    // 0x1400a374b: shr rsi, cl
    rsi = t6;

    // 0x1400a374e: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x1400a3756: mov rbx, qword ptr [r10 + 0x88]
    rbx = v2058;

    // 0x1400a375d: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x1400a3768: mov rcx, qword ptr [r10 + 0x198]
    rcx = v2729;

    // 0x1400a377d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2941;

    // 0x1400a3785: xor rsi, rdi
    rsi = t7;

    // 0x1400a3788: imul rsi, rax
    rsi = t8;

    // 0x1400a3796: mov rdi, rdx
    rdi = v3483;

    // 0x1400a3799: xor rdi, rax
    rdi = t9;

    // 0x1400a379c: imul rdi, rax
    rdi = t10;

    // 0x1400a37a0: mov rcx, rdi
    rcx = v3686;

    // 0x1400a37a3: shr rcx, 0x3c
    rcx = t11;

    // 0x1400a37a7: mov r8, rdi
    r8 = v3686;

    // 0x1400a37aa: shr r8, 0x20
    r8 = t12;

    // 0x1400a37ae: shr r8, cl
    r8 = t13;

    // 0x1400a37b1: xor r8, rdi
    r8 = t14;

    // 0x1400a37b4: imul r8, rax
    r8 = t15;

    // 0x1400a37b8: xor r8, rsi
    r8 = t16;

    // 0x1400a37c5: add rax, r8
    rax = t17;

    // 0x1400a37d2: mov r9, rdx
    r9 = v3483;

    // 0x1400a37d5: xor r9, r8
    r9 = t18;

    // 0x1400a37d8: imul r9, r8
    r9 = t19;

    // 0x1400a37dc: mov rcx, r9
    rcx = v3754;

    // 0x1400a37df: shr rcx, 0x3c
    rcx = t20;

    // 0x1400a37e3: mov rdi, r9
    rdi = v3754;

    // 0x1400a37e6: shr rdi, 0x20
    rdi = t21;

    // 0x1400a37ea: shr rdi, cl
    rdi = t22;

    // 0x1400a37ed: xor rdi, r9
    rdi = t23;

    // 0x1400a37f0: imul rdi, r8
    rdi = t24;

    // 0x1400a37f4: xor rdi, rsi
    rdi = t25;

    // 0x1400a3801: mov r9, rdx
    r9 = v3483;

    // 0x1400a3804: xor r9, r8
    r9 = t26;

    // 0x1400a3807: imul r9, r8
    r9 = t27;

    // 0x1400a380b: mov rcx, r9
    rcx = v3812;

    // 0x1400a380e: shr rcx, 0x3c
    rcx = t28;

    // 0x1400a3812: mov r10, r9
    r10 = v3812;

    // 0x1400a3815: shr r10, 0x20
    r10 = t29;

    // 0x1400a3819: shr r10, cl
    r10 = t30;

    // 0x1400a3826: xor rcx, rdi
    rcx = t31;

    // 0x1400a3829: xor r10, r9
    r10 = t32;

    // 0x1400a382c: imul r10, r8
    r10 = t33;

    // 0x1400a3830: xor r10, rsi
    r10 = t34;

    // 0x1400a383d: xor r8, r10
    r8 = t35;

    // 0x1400a3842: or r8, rcx
    r8 = t36;

    // 0x1400a3845: sete dil
    rdi = t37;

    // 0x1400a3853: xor rdx, r8
    rdx = t38;

    // 0x1400a3856: imul rdx, r8
    rdx = t39;

    // 0x1400a385a: mov rcx, rdx
    rcx = v3902;

    // 0x1400a385d: shr rcx, 0x3c
    rcx = t40;

    // 0x1400a3861: mov r9, rdx
    r9 = v3902;

    // 0x1400a3864: shr r9, 0x20
    r9 = t41;

    // 0x1400a3868: shr r9, cl
    r9 = t42;

    // 0x1400a386b: xor r9, rdx
    r9 = t43;

    // 0x1400a386e: imul r9, r8
    r9 = t44;

    // 0x1400a3872: xor r9, rsi
    r9 = t45;

    // 0x1400a3885: sete r13b
    r13 = t46;

    // 0x1400a3889: and r13d, edi
    r13 = t47;

    // 0x1400a3896: mov r8, rbx
    r8 = v3621;

    // 0x1400a3899: mov rdi, rbx
    rdi = v3621;

    // 0x1400a389c: xor rdi, rsi
    rdi = t48;

    // 0x1400a389f: imul rdi, rsi
    rdi = t49;

    // 0x1400a38a3: mov rcx, rdi
    rcx = v3989;

    // 0x1400a38a6: shr rcx, 0x3c
    rcx = t50;

    // 0x1400a38aa: mov rdx, rdi
    rdx = v3989;

    // 0x1400a38ad: shr rdx, 0x20
    rdx = t51;

    // 0x1400a38b1: shr rdx, cl
    rdx = t52;

    // 0x1400a38b4: imul r13, rax
    r13 = t53;

    // 0x1400a38b8: xor rdx, rdi
    rdx = t54;

    // 0x1400a38bb: imul rdx, rsi
    rdx = t55;

    // 0x1400a38c9: mov rdi, rbx
    rdi = v3621;

    // 0x1400a38cc: xor rdi, rsi
    rdi = t56;

    // 0x1400a38cf: imul rdi, rsi
    rdi = t57;

    // 0x1400a38d3: mov rcx, rdi
    rcx = v4044;

    // 0x1400a38d6: shr rcx, 0x3c
    rcx = t58;

    // 0x1400a38da: mov rax, rdi
    rax = v4044;

    // 0x1400a38dd: shr rax, 0x20
    rax = t59;

    // 0x1400a38e1: shr rax, cl
    rax = t60;

    // 0x1400a38e4: xor rax, rdi
    rax = t61;

    // 0x1400a38e7: imul rax, rsi
    rax = t62;

    // 0x1400a38eb: xor rdx, rax
    rdx = t63;

    // 0x1400a38f8: xor rcx, rdx
    rcx = t64;

    // 0x1400a38fb: mov r9, rcx
    r9 = v4093;

    // 0x1400a390c: mov rsi, rbx
    rsi = v3621;

    // 0x1400a390f: xor rsi, rdx
    rsi = t65;

    // 0x1400a3912: imul rsi, rdx
    rsi = t66;

    // 0x1400a3916: mov rcx, rsi
    rcx = v4124;

    // 0x1400a3919: shr rcx, 0x3c
    rcx = t67;

    // 0x1400a391d: mov rdi, rsi
    rdi = v4124;

    // 0x1400a3920: shr rdi, 0x20
    rdi = t68;

    // 0x1400a3924: shr rdi, cl
    rdi = t69;

    // 0x1400a3927: xor rdi, rsi
    rdi = t70;

    // 0x1400a392a: imul rdi, rdx
    rdi = t71;

    // 0x1400a392e: xor rdi, rax
    rdi = t72;

    // 0x1400a393b: xor rdx, rdi
    rdx = t73;

    // 0x1400a3942: mov r15, qword ptr [rbp - 0x28]
    r15 = v2820;

    // 0x1400a395a: sub rdi, r13
    rdi = t74;

    // 0x1400a395d: add rdi, 0xe97c6
    rdi = t75;

    // 0x1400a3964: imul rdi, r15
    rdi = v4223;

    // 0x1400a3968: mov rcx, r9
    rcx = v4100;

    // 0x1400a396b: or rcx, rdx
    rcx = t76;

    // 0x1400a396e: sete dl
    rdx = t77;

    // 0x1400a397b: mov r10, r8
    r10 = v3978;

    // 0x1400a3982: xor r8, rsi
    r8 = t78;

    // 0x1400a3985: imul r8, rsi
    r8 = t79;

    // 0x1400a3989: mov rcx, r8
    rcx = v4268;

    // 0x1400a398c: shr rcx, 0x3c
    rcx = t80;

    // 0x1400a3990: mov r9, r8
    r9 = v4268;

    // 0x1400a3993: shr r9, 0x20
    r9 = t81;

    // 0x1400a3997: shr r9, cl
    r9 = t82;

    // 0x1400a399a: xor r9, r8
    r9 = t83;

    // 0x1400a399d: imul r9, rsi
    r9 = t84;

    // 0x1400a39a3: and cl, dl
    rcx = t85;

    // 0x1400a39a5: xor r9, rax
    r9 = t86;

    // 0x1400a39b4: xor rsi, r9
    rsi = t87;

    // 0x1400a39bb: sete dl
    rdx = t88;

    // 0x1400a39be: mov r8, rdx
    r8 = v4351;

    // 0x1400a39c1: movzx edx, cl
    rdx = t89;

    // 0x1400a39ce: mov r9, r10
    r9 = v4248;

    // 0x1400a39d1: xor r9, rsi
    r9 = t90;

    // 0x1400a39d4: imul r9, rsi
    r9 = t91;

    // 0x1400a39d8: mov rcx, r9
    rcx = v4370;

    // 0x1400a39db: shr rcx, 0x3c
    rcx = t92;

    // 0x1400a39df: mov r10, r9
    r10 = v4370;

    // 0x1400a39e2: shr r10, 0x20
    r10 = t93;

    // 0x1400a39e6: shr r10, cl
    r10 = t94;

    // 0x1400a39e9: and r8d, edx
    r8 = t95;

    // 0x1400a39f0: xor r10, r9
    r10 = t96;

    // 0x1400a39f3: imul r10, rsi
    r10 = t97;

    // 0x1400a39f7: xor r10, rax
    r10 = t98;

    // 0x1400a39fa: lea rax, [r11 + r13]
    rax = t99;

    // 0x1400a3a02: add r13, rdi
    r13 = t100;

    // 0x1400a3a05: mov rax, r10
    rax = v4429;

    // 0x1400a3a08: sub rax, r13
    rax = t101;

    // 0x1400a3a15: add r15, rax
    r15 = t102;

    // 0x1400a3a18: imul r15, r8
    r15 = t103;

    // 0x1400a3a26: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x1400a3a2d: mov r14, rsi
    r14 = v4483;

    // 0x1400a3a37: mov rcx, r14
    rcx = v4494;

    // 0x1400a3a3e: mov rdx, r14
    rdx = v4494;

    // 0x1400a3a52: sub rbx, r13
    rbx = t104;

    // 0x1400a3a55: sub rbx, r15
    rbx = t105;

    // 0x1400a3a69: mov r12, rsi
    r12 = v4483;

    // 0x1400a3a6c: mov r8, rsi
    r8 = v4483;

    // 0x1400a3a76: mov rcx, r12
    rcx = v4565;

    // 0x1400a3a7d: mov rsi, r12
    rsi = v4565;

    // 0x1400a3a9b: mov rax, r8
    rax = v4556;

    // 0x1400a3a9e: mov r11, r8
    r11 = v4556;

    // 0x1400a3aa8: mov rcx, rax
    rcx = v4625;

    // 0x1400a3aaf: mov r12, rax
    r12 = v4625;

    // 0x1400a3add: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2820;

    // 0x1400a3b04: mov rax, r11
    rax = v4616;

    // 0x1400a3b07: mov r14, r11
    r14 = v4616;

    // 0x1400a3b11: mov rcx, rax
    rcx = v4740;

    // 0x1400a3b18: mov rdx, rax
    rdx = v4740;

    // 0x1400a3b54: mov rax, r14
    rax = v4822;

    // 0x1400a3b5b: mov r9, r14
    r9 = v4822;

    // 0x1400a3b78: sub r9, r13
    r9 = t106;

    // 0x1400a3b7b: sub r9, r15
    r9 = t107;

    // 0x1400a3b7e: sub r9, rbx
    r9 = v4888;

    // 0x1400a3b8b: add rdx, r9
    rdx = t108;

    // 0x1400a3b8e: mov r11, qword ptr [rbp - 0x48]
    r11 = v4436;

    // 0x1400a3b92: add rdi, r11
    rdi = t109;

    // 0x1400a3b95: add rdi, r15
    rdi = t110;

    // 0x1400a3b98: add rdi, rbx
    rdi = v4924;

    // 0x1400a3ba5: add rcx, rdi
    rcx = t111;

    // 0x1400a3bac: add rcx, rdx
    rcx = v4942;

    // 0x1400a3baf: or r8, qword ptr [rbp - 0x40]
    r8 = v4701;

    // 0x1400a3bb3: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4333;

    // 0x1400a3bb7: or rbx, qword ptr [rbp - 0x68]
    rbx = t112;

    // 0x1400a3bbb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2820;

    // 0x1400a3bc3: mov rax, qword ptr [rbp - 0x78]
    rax = v3608;

    // 0x1400a3bc7: mov r9, qword ptr [rbp - 0x50]
    r9 = v3978;

    // 0x1400a3bcb: sub rax, r9
    rax = t113;

    // 0x1400a3bd5: or rbx, qword ptr [rbp - 0x70]
    rbx = t114;

    // 0x1400a3bd9: setne bl
    rbx = t115;

    // 0x1400a3bdc: or bl, sil
    rbx = t115;

    // 0x1400a3bdf: and bl, dl
    rbx = t116;

    // 0x1400a3be1: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x1400a3be9: movzx edx, bl
    rdx = t117;

    // 0x1400a3bec: or rdx, r8
    rdx = v5043;

    // 0x1400a3bef: mov rsi, rax
    rsi = v4988;

    // 0x1400a3bf2: imul rsi, rdx
    rsi = t118;

    // 0x1400a3bf6: add rsi, r9
    rsi = t119;

    // 0x1400a3bfe: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3636;

    // 0x1400a3c02: sub rsi, r9
    rsi = t120;

    // 0x1400a3c09: add rsi, r9
    rsi = v4986;

    // 0x1400a3c14: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2818;

    // 0x1400a3c18: mov rax, qword ptr [rbp - 0x88]
    rax = v3535;

    // 0x1400a3c22: imul rsi, rdx
    rsi = t121;

    // 0x1400a3c26: add rsi, rax
    rsi = t122;

    // 0x1400a3c3e: mov rax, qword ptr [rbp - 0x60]
    rax = v3588;

    // 0x1400a3c52: add rsi, r10
    rsi = t123;

    // 0x1400a3c62: mov r9, qword ptr [rbp - 0x18]
    r9 = v4400;

    // 0x1400a3c66: imul rsi, r9
    rsi = t124;

    // 0x1400a3c6a: add rdi, rsi
    rdi = t125;

    // 0x1400a3c7f: mov rax, qword ptr [rbp - 0x20]
    rax = v3623;

    // 0x1400a3c86: add rdx, r11
    rdx = t126;

    // 0x1400a3c9b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4195;

    // 0x1400a3c9f: imul rdx, rdi
    rdx = v5248;

    // 0x1400a3cad: imul rdi, rsi
    rdi = v5256;

    // 0x1400a3cbe: imul rsi, r9
    rsi = t127;

    // 0x1400a3cc2: sub rdi, rsi
    rdi = t128;

    // 0x1400a3cc5: mov r9, rdi
    r9 = v5276;

    // 0x1400a3cd2: add rdi, r9
    rdi = t129;

    // 0x1400a3cdc: add rdx, rsi
    rdx = t130;

    // 0x1400a3cdf: add rdx, rdi
    rdx = v5308;

    // 0x1400a3cec: add rax, rdx
    rax = t131;

    // 0x1400a3cef: add rax, rcx
    rax = t132;

    // 0x1400a3cf9: pop rbp
    rbp = v2057;

    // 0x140476ce3: mov rsp, r12
    rsp = v5028;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5058;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v5091;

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
    rax = v5126;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140476cf3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t133;
    *(uint8_t*)0x7fff001fee4e = t134;
    *(uint8_t*)0x7fff001fee4d = t135;
    *(uint8_t*)0x7fff001fee4c = t136;
    *(uint8_t*)0x7fff001fee4b = t137;
    *(uint8_t*)0x7fff001fee4a = t138;
    *(uint8_t*)0x7fff001fee49 = t139;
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
    *(uint8_t*)0x7fff001fee77 = t140;
    *(uint8_t*)0x7fff001fee76 = t141;
    *(uint8_t*)0x7fff001fee75 = t142;
    *(uint8_t*)0x7fff001fee74 = t143;
    *(uint8_t*)0x7fff001fee73 = t144;
    *(uint8_t*)0x7fff001fee72 = t145;
    *(uint8_t*)0x7fff001fee71 = t146;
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
    *(uint8_t*)0x7fff001fee97 = t147;
    *(uint8_t*)0x7fff001fee96 = t148;
    *(uint8_t*)0x7fff001fee95 = t149;
    *(uint8_t*)0x7fff001fee94 = t150;
    *(uint8_t*)0x7fff001fee93 = t151;
    *(uint8_t*)0x7fff001fee92 = t152;
    *(uint8_t*)0x7fff001fee91 = t153;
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
    *(uint8_t*)0x7fff001feecf = t154;
    *(uint8_t*)0x7fff001feece = t155;
    *(uint8_t*)0x7fff001feecd = t156;
    *(uint8_t*)0x7fff001feecc = t157;
    *(uint8_t*)0x7fff001feecb = t158;
    *(uint8_t*)0x7fff001feeca = t159;
    *(uint8_t*)0x7fff001feec9 = t160;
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
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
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
    *(uint8_t*)0x7fff001fef2f = t168;
    *(uint8_t*)0x7fff001fef2e = t169;
    *(uint8_t*)0x7fff001fef2d = t170;
    *(uint8_t*)0x7fff001fef2c = t171;
    *(uint8_t*)0x7fff001fef2b = t172;
    *(uint8_t*)0x7fff001fef2a = t173;
    *(uint8_t*)0x7fff001fef29 = t174;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t175;
    *(uint8_t*)0x7fff001fef3e = t176;
    *(uint8_t*)0x7fff001fef3d = t177;
    *(uint8_t*)0x7fff001fef3c = t178;
    *(uint8_t*)0x7fff001fef3b = t179;
    *(uint8_t*)0x7fff001fef3a = t180;
    *(uint8_t*)0x7fff001fef39 = t181;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t182;
    *(uint8_t*)0x7fff001fef46 = t183;
    *(uint8_t*)0x7fff001fef45 = t184;
    *(uint8_t*)0x7fff001fef44 = t185;
    *(uint8_t*)0x7fff001fef43 = t186;
    *(uint8_t*)0x7fff001fef42 = t187;
    *(uint8_t*)0x7fff001fef41 = t188;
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
    *(uint8_t*)0x7fff001fef67 = t189;
    *(uint8_t*)0x7fff001fef66 = t190;
    *(uint8_t*)0x7fff001fef65 = t191;
    *(uint8_t*)0x7fff001fef64 = t192;
    *(uint8_t*)0x7fff001fef63 = t193;
    *(uint8_t*)0x7fff001fef62 = t194;
    *(uint8_t*)0x7fff001fef61 = t195;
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
    *(uint8_t*)0x7fff001fef97 = t196;
    *(uint8_t*)0x7fff001fef96 = t197;
    *(uint8_t*)0x7fff001fef95 = t198;
    *(uint8_t*)0x7fff001fef94 = t199;
    *(uint8_t*)0x7fff001fef93 = t200;
    *(uint8_t*)0x7fff001fef92 = t201;
    *(uint8_t*)0x7fff001fef91 = t202;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t203;
    *(uint8_t*)0x7fff001fef9e = t204;
    *(uint8_t*)0x7fff001fef9d = t205;
    *(uint8_t*)0x7fff001fef9c = t206;
    *(uint8_t*)0x7fff001fef9b = t207;
    *(uint8_t*)0x7fff001fef9a = t208;
    *(uint8_t*)0x7fff001fef99 = t209;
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
    *(uint8_t*)0x7fff001fefb7 = t210;
    *(uint8_t*)0x7fff001fefb6 = t211;
    *(uint8_t*)0x7fff001fefb5 = t212;
    *(uint8_t*)0x7fff001fefb4 = t213;
    *(uint8_t*)0x7fff001fefb3 = t214;
    *(uint8_t*)0x7fff001fefb2 = t215;
    *(uint8_t*)0x7fff001fefb1 = t216;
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

    // 0x140477823: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b99524: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b99532: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141b99547: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1400a3504: push rbp
    *(uint8_t*)0x7fff001fee37 = t189;
    *(uint8_t*)0x7fff001fee36 = t190;
    *(uint8_t*)0x7fff001fee35 = t191;
    *(uint8_t*)0x7fff001fee34 = t192;
    *(uint8_t*)0x7fff001fee33 = t193;
    *(uint8_t*)0x7fff001fee32 = t194;
    *(uint8_t*)0x7fff001fee31 = t195;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400a3517: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1400a352e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x88;
    *(uint8_t*)0x7fff001fee0e = 0xd6;
    *(uint8_t*)0x7fff001fee0d = 0x8a;
    *(uint8_t*)0x7fff001fee0c = 0xd8;
    *(uint8_t*)0x7fff001fee0b = 0xae;
    *(uint8_t*)0x7fff001fee0a = 0xb8;
    *(uint8_t*)0x7fff001fee09 = 0x7e;
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1400a3563: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xff51cd3d2cb5e210;

    // 0x1400a3569: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1400a3579: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x16daa4c7ac94c7c;

    // 0x1400a3580: mov dword ptr [rbp - 0x18], r8d
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1400a358e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x16daa4c7ac94c7b;

    // 0x1400a3594: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1400a35a3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2941;

    // 0x1400a35ac: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1400a35e0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3022;

    // 0x1400a362f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1400a3646: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400a364c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x9b5c9ee;

    // 0x1400a36a1: cmp qword ptr [rbp - 0x20], r10
    *(bytes<0>*)<sym> = v3022;

    // 0x1400a36ae: cmp r10, rdx
    *(bytes<0>*)<sym> = v3057;

    // 0x1400a36cb: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400a36d5: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400a36f2: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xb4d7ef7;

    // 0x1400a371b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x68;
    *(uint8_t*)0x7fff001fedae = 0xb4;
    *(uint8_t*)0x7fff001fedad = 0xd7;
    *(uint8_t*)0x7fff001fedac = 0xef;
    *(uint8_t*)0x7fff001fedab = 0x79;
    *(uint8_t*)0x7fff001fedaa = 0xb5;
    *(uint8_t*)0x7fff001feda9 = 0xc9;
    *(uint64_t*)0x7fff001feda8 = v3535;

    // 0x1400a3747: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xac;
    *(uint8_t*)0x7fff001fedd6 = 0x63;
    *(uint8_t*)0x7fff001fedd5 = 0xa9;
    *(uint8_t*)0x7fff001fedd4 = 0x5;
    *(uint8_t*)0x7fff001fedd3 = 0x5a;
    *(uint8_t*)0x7fff001fedd2 = 0x9f;
    *(uint8_t*)0x7fff001fedd1 = 0x60;
    *(uint64_t*)0x7fff001fedd0 = v3588;

    // 0x1400a3752: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t217;
    *(uint8_t*)0x7fff001fedbe = t218;
    *(uint8_t*)0x7fff001fedbd = t219;
    *(uint8_t*)0x7fff001fedbc = t220;
    *(uint8_t*)0x7fff001fedbb = t221;
    *(uint8_t*)0x7fff001fedba = t222;
    *(uint8_t*)0x7fff001fedb9 = t223;
    *(uint64_t*)0x7fff001fedb8 = v3608;

    // 0x1400a3764: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v3623;

    // 0x1400a376f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x43;
    *(uint8_t*)0x7fff001fedb6 = 0xbd;
    *(uint8_t*)0x7fff001fedb5 = 0xed;
    *(uint8_t*)0x7fff001fedb4 = 0xe4;
    *(uint8_t*)0x7fff001fedb3 = 0x16;
    *(uint8_t*)0x7fff001fedb2 = 0xb8;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint64_t*)0x7fff001fedb0 = v3636;

    // 0x1400a3781: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x68;
    *(uint8_t*)0x7fff001ff00e = 0xb4;
    *(uint8_t*)0x7fff001ff00d = 0xd7;
    *(uint8_t*)0x7fff001ff00c = 0xef;
    *(uint8_t*)0x7fff001ff00b = 0x79;
    *(uint8_t*)0x7fff001ff00a = 0xb5;
    *(uint8_t*)0x7fff001ff009 = 0xc9;
    *(uint64_t*)0x7fff001ff008 = v3542;

    // 0x1400a3882: cmp r9, rcx
    *(bytes<0>*)<sym> = t224;

    // 0x1400a3889: and r13d, edi
    *(bytes<0>*)<sym> = t225;

    // 0x1400a38fe: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t226;
    *(uint8_t*)0x7fff001fedce = t227;
    *(uint8_t*)0x7fff001fedcd = t228;
    *(uint8_t*)0x7fff001fedcc = t229;
    *(uint8_t*)0x7fff001fedcb = t230;
    *(uint8_t*)0x7fff001fedca = t231;
    *(uint8_t*)0x7fff001fedc9 = t232;
    *(uint64_t*)0x7fff001fedc8 = v4093;

    // 0x1400a393e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t233;
    *(uint8_t*)0x7fff001fedc6 = t234;
    *(uint8_t*)0x7fff001fedc5 = t235;
    *(uint8_t*)0x7fff001fedc4 = t236;
    *(uint8_t*)0x7fff001fedc3 = t237;
    *(uint8_t*)0x7fff001fedc2 = t238;
    *(uint8_t*)0x7fff001fedc1 = t239;
    *(uint64_t*)0x7fff001fedc0 = v4173;

    // 0x1400a394c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4195;

    // 0x1400a397e: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t240;
    *(uint8_t*)0x7fff001fede6 = t241;
    *(uint8_t*)0x7fff001fede5 = t242;
    *(uint8_t*)0x7fff001fede4 = t243;
    *(uint8_t*)0x7fff001fede3 = t244;
    *(uint8_t*)0x7fff001fede2 = t245;
    *(uint8_t*)0x7fff001fede1 = t246;
    *(uint64_t*)0x7fff001fede0 = v3978;

    // 0x1400a39b7: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t247;
    *(uint8_t*)0x7fff001fedde = t248;
    *(uint8_t*)0x7fff001feddd = t249;
    *(uint8_t*)0x7fff001feddc = t250;
    *(uint8_t*)0x7fff001feddb = t251;
    *(uint8_t*)0x7fff001fedda = t252;
    *(uint8_t*)0x7fff001fedd9 = t253;
    *(uint64_t*)0x7fff001fedd8 = v4333;

    // 0x1400a39c1: movzx edx, cl
    *(bytes<0>*)<sym> = t254;
    *(bytes<0>*)<sym> = t255;

    // 0x1400a39e9: and r8d, edx
    *(bytes<0>*)<sym> = t256;

    // 0x1400a39ec: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t257;
    *(uint8_t*)0x7fff001fee1e = t258;
    *(uint8_t*)0x7fff001fee1d = t259;
    *(uint8_t*)0x7fff001fee1c = t260;
    *(uint8_t*)0x7fff001fee1b = t261;
    *(uint8_t*)0x7fff001fee1a = t262;
    *(uint8_t*)0x7fff001fee19 = t263;
    *(uint64_t*)0x7fff001fee18 = v4400;

    // 0x1400a39fe: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t264;
    *(uint8_t*)0x7fff001fedee = t265;
    *(uint8_t*)0x7fff001feded = t266;
    *(uint8_t*)0x7fff001fedec = t267;
    *(uint8_t*)0x7fff001fedeb = t268;
    *(uint8_t*)0x7fff001fedea = t269;
    *(uint8_t*)0x7fff001fede9 = t270;
    *(uint64_t*)0x7fff001fede8 = v4436;

    // 0x1400a3aeb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4701;

    // 0x1400a3b3c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6b38fe03d452787a;

    // 0x1400a3be5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t271;
    *(uint8_t*)0x7fff001fee46 = t272;
    *(uint8_t*)0x7fff001fee45 = t273;
    *(uint8_t*)0x7fff001fee44 = t274;
    *(uint8_t*)0x7fff001fee43 = t275;
    *(uint8_t*)0x7fff001fee42 = t276;
    *(uint8_t*)0x7fff001fee41 = t277;
    *(uint64_t*)0x7fff001fee40 = v4954;

    // 0x1400a3be9: movzx edx, bl
    *(bytes<0>*)<sym> = t278;
    *(bytes<0>*)<sym> = t279;

    // 0x1400a3bf9: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
    *(uint64_t*)0x7fff001fee48 = v5058;

    // 0x1400a3c0c: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
    *(uint64_t*)0x7fff001feec8 = v5091;

    // 0x1400a3c29: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t294;
    *(uint8_t*)0x7fff001fef36 = t295;
    *(uint8_t*)0x7fff001fef35 = t296;
    *(uint8_t*)0x7fff001fef34 = t297;
    *(uint8_t*)0x7fff001fef33 = t298;
    *(uint8_t*)0x7fff001fef32 = t299;
    *(uint8_t*)0x7fff001fef31 = t300;
    *(uint64_t*)0x7fff001fef30 = v5126;

    // 0x1400a3c6d: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t301;
    *(uint8_t*)0x7fff001fefde = t302;
    *(uint8_t*)0x7fff001fefdd = t303;
    *(uint8_t*)0x7fff001fefdc = t304;
    *(uint8_t*)0x7fff001fefdb = t305;
    *(uint8_t*)0x7fff001fefda = t306;
    *(uint8_t*)0x7fff001fefd9 = t307;
    *(uint64_t*)0x7fff001fefd8 = v5198;

    // 0x1400a3c89: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t308;
    *(uint8_t*)0x7fff001fefe6 = t309;
    *(uint8_t*)0x7fff001fefe5 = t310;
    *(uint8_t*)0x7fff001fefe4 = t311;
    *(uint8_t*)0x7fff001fefe3 = t312;
    *(uint8_t*)0x7fff001fefe2 = t313;
    *(uint8_t*)0x7fff001fefe1 = t314;
    *(uint64_t*)0x7fff001fefe0 = v5229;

    // 0x140476ce6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x140476ceb;

    // 0x140476cf3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x140476cf7;

    // 0x68b4d7ef79b5c9ee: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t315;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t315;

    // 0x68b4d7ef79b5c9f0: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t316;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t316;

    // 0x68b4d7ef79b5c9f2: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t317;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t317;

    // 0x68b4d7ef79b5c9f4: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t318;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t318;

    // 0x68b4d7ef79b5c9f6: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t319;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t319;

    // 0x68b4d7ef79b5c9f8: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t320;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t320;

    // 0x68b4d7ef79b5c9fa: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t321;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t321;

    // 0x68b4d7ef79b5c9fc: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t322;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t322;

    // 0x68b4d7ef79b5c9fe: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t323;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t323;

    // 0x68b4d7ef79b5ca00: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t324;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t324;

    // 0x68b4d7ef79b5ca02: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t325;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t325;

    // 0x68b4d7ef79b5ca04: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t326;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t326;

    // 0x68b4d7ef79b5ca06: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t327;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t327;

    // 0x68b4d7ef79b5ca08: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t328;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t328;

    // 0x68b4d7ef79b5ca0a: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t329;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t329;

    // 0x68b4d7ef79b5ca0c: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t330;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t330;

    // 0x68b4d7ef79b5ca0e: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t331;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t331;

    // 0x68b4d7ef79b5ca10: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t332;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t332;

    // 0x68b4d7ef79b5ca12: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t333;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t333;

    // 0x68b4d7ef79b5ca14: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t334;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t334;

    // 0x68b4d7ef79b5ca16: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t335;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t335;

    // 0x68b4d7ef79b5ca18: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t336;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t336;

    // 0x68b4d7ef79b5ca1a: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t337;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t337;

    // 0x68b4d7ef79b5ca1c: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t338;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t338;

    // 0x68b4d7ef79b5ca1e: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t339;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t339;

    // 0x68b4d7ef79b5ca20: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t340;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t340;

    // 0x68b4d7ef79b5ca22: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t341;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t341;

    // 0x68b4d7ef79b5ca24: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t342;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t342;

    // 0x68b4d7ef79b5ca26: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t343;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t343;

    // 0x68b4d7ef79b5ca28: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t344;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t344;

    // 0x68b4d7ef79b5ca2a: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t345;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t345;

    // 0x68b4d7ef79b5ca2c: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t346;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t346;

    // 0x68b4d7ef79b5ca2e: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t347;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t347;

    // 0x68b4d7ef79b5ca30: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t348;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t348;

    // 0x68b4d7ef79b5ca32: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t349;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t349;

    // 0x68b4d7ef79b5ca34: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t350;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t350;

    // 0x68b4d7ef79b5ca36: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t351;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t351;

    // 0x68b4d7ef79b5ca38: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t352;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t352;

    // 0x68b4d7ef79b5ca3a: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t353;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t353;

    // 0x68b4d7ef79b5ca3c: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t354;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t354;

    // 0x68b4d7ef79b5ca3e: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t355;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t355;

    // 0x68b4d7ef79b5ca40: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t356;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t356;

    // 0x68b4d7ef79b5ca42: add byte ptr [rax], al
    *(uint8_t*)0x68b4d7ef79b5c9ee = t357;
    *(uint8_t*)0x68b4d7ef79b5c9ee = t357;
```
