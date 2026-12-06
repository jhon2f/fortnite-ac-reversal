# Devirtualized pseudocode — chain driver_1403c5c50

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c5c50` |
| seed | `0x8d6a73d0c1bb45f5` |
| insns_emulated | `3186` |
| expected_insns | `694` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 655 |
| raw mem_writes | 5931 |
| stmts after lifting | 1810 |
| constant-only writes before fold | 1061 |
| constant-only writes after fold  | 1061 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 490 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.88 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1403375d0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12fe
```

## CSE common sub-expressions

```
    t1 = (v2931 & v2794)
    t2 = (v2794 >> 0x24)
    t3 = zext<?>(v3091)
    t4 = (v3104 >> 0x1a)
    t5 = zext<?>(v3140)
    t6 = zext<?>(v3148)
    t7 = (v3156 >> 0x1b)
    t8 = zext<?>(v3183)
    t9 = concat(0x0, (((~(v3201) & ~(v3205)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3226)
   t11 = zext<?>(v3248)
   t12 = zext<?>(v3272)
   t13 = (v3264 << 0x1b)
   t14 = (v3149 | v3280)
   t15 = (v3328 >> 0x35)
   t16 = (v3064 >> 0x36)
   t17 = concat(0x0, (((~(v3367) & ~(v3371)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3375)
   t19 = concat(0x0, ((v3396 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3400)
   t21 = zext<?>(v3408)
   t22 = zext<?>(v3487)
   t23 = zext<?>(v3496)
   t24 = (v3505 << 0x36)
   t25 = (v3520 & v3287)
   t26 = (v3522 | v3513)
   t27 = (v3560 - v3562)
   t28 = (v3564 + v3553)
   t29 = (v3622 + v3572)
   t30 = (v4632 ^ v4630)
   t31 = (v4634 * v4630)
   t32 = (v4645 >> 0x3c)
   t33 = (v4654 >> 0x20)
   t34 = (v4656 >> (zext<64>(extract<7:0>(v4647)) & 0x3f))
   t35 = (v4672 ^ v4670)
   t36 = (v4674 * v4670)
   t37 = (v4685 >> 0x3c)
   t38 = (v4694 >> 0x20)
   t39 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t40 = (v4663 ^ v4641)
   t41 = (v4710 * v4630)
   t42 = (v4703 ^ v4681)
   t43 = (v4721 * v4670)
   t44 = (v4717 ^ v4728)
   t45 = (v4739 ^ v4732)
   t46 = (v4750 ^ v4748)
   t47 = (v4752 * v4748)
   t48 = (v4763 >> 0x3c)
   t49 = (v4772 >> 0x20)
   t50 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t51 = (v4781 ^ v4759)
   t52 = (v4788 * v4748)
   t53 = (v4795 ^ v4728)
   t54 = (v4806 ^ v4799)
   t55 = (v4808 | v4741)
   t56 = concat(extract<63:8>(v4843), ((v4848 == 1) ? 0x1 : 0x0))
   t57 = concat(extract<63:8>(v4843), 0x0)
   t58 = (v4861 ^ v4859)
   t59 = (v4863 * v4859)
   t60 = (v4874 >> 0x3c)
   t61 = (v4883 >> 0x20)
   t62 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t63 = (v4892 ^ v4870)
   t64 = (v4899 * v4859)
   t65 = (v4906 ^ v4728)
   t66 = concat(0x0, ((v4925 == 1) ? 0x1 : 0x0))
   t67 = (v4191 ^ v4970)
   t68 = (v4972 * v4970)
   t69 = (v4983 >> 0x3c)
   t70 = (v4992 >> 0x20)
   t71 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t72 = (v5001 ^ v4979)
   t73 = (v5008 * v4970)
   t74 = (v5015 ^ v4728)
   t75 = (v5026 - v4580)
   t76 = (v5052 + v5044)
   t77 = (v5147 - v5128)
   t78 = (v5157 + v5149)
   t79 = (v5291 * v2794)
   t80 = (v5329 + v5331)
   t81 = (v5293 - v3832)
   t82 = (v5345 - v5341)
   t83 = (v5361 + v5353)
   t84 = (v5450 + v5442)
   t85 = (v5563 * v4126)
   t86 = -(v5585)
   t87 = (v5638 * v4139)
   t88 = (v5777 * v5779)
   t89 = (v5855 * v4100)
   t90 = (v5857 + v3852)
   t91 = (v5861 - v5335)
   t92 = (v5335 + v5810)
   t93 = (v6018 * v6020)
   t94 = (v6084 * v6086)
   t95 = extract<63:56>(v2048)
   t96 = extract<55:48>(v2048)
   t97 = extract<47:40>(v2048)
   t98 = extract<39:32>(v2048)
   t99 = extract<31:24>(v2048)
  t100 = extract<23:16>(v2048)
  t101 = extract<15:8>(v2048)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2054)
  t110 = extract<55:48>(v2054)
  t111 = extract<47:40>(v2054)
  t112 = extract<39:32>(v2054)
  t113 = extract<31:24>(v2054)
  t114 = extract<23:16>(v2054)
  t115 = extract<15:8>(v2054)
  t116 = extract<63:56>(v2058)
  t117 = extract<55:48>(v2058)
  t118 = extract<47:40>(v2058)
  t119 = extract<39:32>(v2058)
  t120 = extract<31:24>(v2058)
  t121 = extract<23:16>(v2058)
  t122 = extract<15:8>(v2058)
  t123 = extract<63:56>(v2056)
  t124 = extract<55:48>(v2056)
  t125 = extract<47:40>(v2056)
  t126 = extract<39:32>(v2056)
  t127 = extract<31:24>(v2056)
  t128 = extract<23:16>(v2056)
  t129 = extract<15:8>(v2056)
  t130 = extract<63:56>(v2051)
  t131 = extract<55:48>(v2051)
  t132 = extract<47:40>(v2051)
  t133 = extract<39:32>(v2051)
  t134 = extract<31:24>(v2051)
  t135 = extract<23:16>(v2051)
  t136 = extract<15:8>(v2051)
  t137 = extract<63:56>(v2053)
  t138 = extract<55:48>(v2053)
  t139 = extract<47:40>(v2053)
  t140 = extract<39:32>(v2053)
  t141 = extract<31:24>(v2053)
  t142 = extract<23:16>(v2053)
  t143 = extract<15:8>(v2053)
  t144 = extract<63:56>(v2055)
  t145 = extract<55:48>(v2055)
  t146 = extract<47:40>(v2055)
  t147 = extract<39:32>(v2055)
  t148 = extract<31:24>(v2055)
  t149 = extract<23:16>(v2055)
  t150 = extract<15:8>(v2055)
  t151 = extract<63:56>(v2057)
  t152 = extract<55:48>(v2057)
  t153 = extract<47:40>(v2057)
  t154 = extract<39:32>(v2057)
  t155 = extract<31:24>(v2057)
  t156 = extract<23:16>(v2057)
  t157 = extract<15:8>(v2057)
  t158 = extract<63:56>(v2403)
  t159 = extract<55:48>(v2403)
  t160 = extract<47:40>(v2403)
  t161 = extract<39:32>(v2403)
  t162 = extract<31:24>(v2403)
  t163 = extract<23:16>(v2403)
  t164 = extract<15:8>(v2403)
  t165 = extract<63:56>(v2059)
  t166 = extract<55:48>(v2059)
  t167 = extract<47:40>(v2059)
  t168 = extract<39:32>(v2059)
  t169 = extract<31:24>(v2059)
  t170 = extract<23:16>(v2059)
  t171 = extract<15:8>(v2059)
  t172 = extract<63:56>(v2049)
  t173 = extract<55:48>(v2049)
  t174 = extract<47:40>(v2049)
  t175 = extract<39:32>(v2049)
  t176 = extract<31:24>(v2049)
  t177 = extract<23:16>(v2049)
  t178 = extract<15:8>(v2049)
  t179 = extract<63:56>(v2794)
  t180 = extract<55:48>(v2794)
  t181 = extract<47:40>(v2794)
  t182 = extract<39:32>(v2794)
  t183 = extract<31:24>(v2794)
  t184 = extract<23:16>(v2794)
  t185 = extract<15:8>(v2794)
  t186 = extract<31:0>(v3064)
  t187 = (v3091 & 0x7ffffff)
  t188 = extract<31:0>(v3158)
  t189 = -(v3140)
  t190 = (v3183 + extract<31:0>(v3207))
  t191 = (v3226 & 0x7ffffff)
  t192 = (0x7ffffff & v3226)
  t193 = extract<63:56>(v3064)
  t194 = extract<55:48>(v3064)
  t195 = extract<47:40>(v3064)
  t196 = extract<39:32>(v3064)
  t197 = extract<31:24>(v3064)
  t198 = extract<23:16>(v3064)
  t199 = extract<15:8>(v3064)
  t200 = -(v3248)
  t201 = (extract<31:0>(v3158) + extract<31:0>(v3207))
  t202 = (v3375 & 0x7ffffff)
  t203 = (extract<31:0>(v3398) & extract<31:0>(v3207))
  t204 = (v3400 | extract<31:0>(v3373))
  t205 = extract<31:0>(v3351)
  t206 = (v3487 + v3408)
  t207 = extract<63:56>(v3529)
  t208 = extract<55:48>(v3529)
  t209 = extract<47:40>(v3529)
  t210 = extract<39:32>(v3529)
  t211 = extract<31:24>(v3529)
  t212 = extract<23:16>(v3529)
  t213 = extract<15:8>(v3529)
  t214 = extract<63:56>(v4074)
  t215 = extract<55:48>(v4074)
  t216 = extract<47:40>(v4074)
  t217 = extract<39:32>(v4074)
  t218 = extract<31:24>(v4074)
  t219 = extract<23:16>(v4074)
  t220 = extract<15:8>(v4074)
  t221 = extract<63:56>(v4087)
  t222 = extract<55:48>(v4087)
  t223 = extract<47:40>(v4087)
  t224 = extract<39:32>(v4087)
  t225 = extract<31:24>(v4087)
  t226 = extract<23:16>(v4087)
  t227 = extract<15:8>(v4087)
  t228 = extract<63:56>(v4100)
  t229 = extract<55:48>(v4100)
  t230 = extract<47:40>(v4100)
  t231 = extract<39:32>(v4100)
  t232 = extract<31:24>(v4100)
  t233 = extract<23:16>(v4100)
  t234 = extract<15:8>(v4100)
  t235 = extract<63:56>(v4126)
  t236 = extract<55:48>(v4126)
  t237 = extract<47:40>(v4126)
  t238 = extract<39:32>(v4126)
  t239 = extract<31:24>(v4126)
  t240 = extract<23:16>(v4126)
  t241 = extract<15:8>(v4126)
  t242 = extract<63:56>(v4139)
  t243 = extract<55:48>(v4139)
  t244 = extract<47:40>(v4139)
  t245 = extract<39:32>(v4139)
  t246 = extract<31:24>(v4139)
  t247 = extract<23:16>(v4139)
  t248 = extract<15:8>(v4139)
  t249 = extract<63:56>(v4165)
  t250 = extract<55:48>(v4165)
  t251 = extract<47:40>(v4165)
  t252 = extract<39:32>(v4165)
  t253 = extract<31:24>(v4165)
  t254 = extract<23:16>(v4165)
  t255 = extract<15:8>(v4165)
  t256 = extract<63:56>(v3536)
  t257 = extract<55:48>(v3536)
  t258 = extract<47:40>(v3536)
  t259 = extract<39:32>(v3536)
  t260 = extract<31:24>(v3536)
  t261 = extract<23:16>(v3536)
  t262 = extract<15:8>(v3536)
  t263 = (v4910 - v4917)
  t264 = extract<63:56>(v5159)
  t265 = extract<55:48>(v5159)
  t266 = extract<47:40>(v5159)
  t267 = extract<39:32>(v5159)
  t268 = extract<31:24>(v5159)
  t269 = extract<23:16>(v5159)
  t270 = extract<15:8>(v5159)
  t271 = extract<63:56>(v5307)
  t272 = extract<55:48>(v5307)
  t273 = extract<47:40>(v5307)
  t274 = extract<39:32>(v5307)
  t275 = extract<31:24>(v5307)
  t276 = extract<23:16>(v5307)
  t277 = extract<15:8>(v5307)
  t278 = extract<63:56>(v5452)
  t279 = extract<55:48>(v5452)
  t280 = extract<47:40>(v5452)
  t281 = extract<39:32>(v5452)
  t282 = extract<31:24>(v5452)
  t283 = extract<23:16>(v5452)
  t284 = extract<15:8>(v5452)
  t285 = extract<63:56>(v5789)
  t286 = extract<55:48>(v5789)
  t287 = extract<47:40>(v5789)
  t288 = extract<39:32>(v5789)
  t289 = extract<31:24>(v5789)
  t290 = extract<23:16>(v5789)
  t291 = extract<15:8>(v5789)
  t292 = extract<63:56>(v5889)
  t293 = extract<55:48>(v5889)
  t294 = extract<47:40>(v5889)
  t295 = extract<39:32>(v5889)
  t296 = extract<31:24>(v5889)
  t297 = extract<23:16>(v5889)
  t298 = extract<15:8>(v5889)
  t299 = extract<63:56>(v5910)
  t300 = extract<55:48>(v5910)
  t301 = extract<47:40>(v5910)
  t302 = extract<39:32>(v5910)
  t303 = extract<31:24>(v5910)
  t304 = extract<23:16>(v5910)
  t305 = extract<15:8>(v5910)
  t306 = extract<63:56>(v5949)
  t307 = extract<55:48>(v5949)
  t308 = extract<47:40>(v5949)
  t309 = extract<39:32>(v5949)
  t310 = extract<31:24>(v5949)
  t311 = extract<23:16>(v5949)
  t312 = extract<15:8>(v5949)
  t313 = extract<63:56>(v5968)
  t314 = extract<55:48>(v5968)
  t315 = extract<47:40>(v5968)
  t316 = extract<39:32>(v5968)
  t317 = extract<31:24>(v5968)
  t318 = extract<23:16>(v5968)
  t319 = extract<15:8>(v5968)
  t320 = extract<63:56>(v6030)
  t321 = extract<55:48>(v6030)
  t322 = extract<47:40>(v6030)
  t323 = extract<39:32>(v6030)
  t324 = extract<31:24>(v6030)
  t325 = extract<23:16>(v6030)
  t326 = extract<15:8>(v6030)
  t327 = extract<63:56>(v6096)
  t328 = extract<55:48>(v6096)
  t329 = extract<47:40>(v6096)
  t330 = extract<39:32>(v6096)
  t331 = extract<31:24>(v6096)
  t332 = extract<23:16>(v6096)
  t333 = extract<15:8>(v6096)
  t334 = extract<7:0>(v6284)
  t335 = (0x2 * extract<7:0>(v6284))
  t336 = (0x3 * extract<7:0>(v6284))
  t337 = (0x4 * extract<7:0>(v6284))
  t338 = (0x5 * extract<7:0>(v6284))
  t339 = (0x6 * extract<7:0>(v6284))
  t340 = (0x7 * extract<7:0>(v6284))
  t341 = (0x8 * extract<7:0>(v6284))
  t342 = (0x9 * extract<7:0>(v6284))
  t343 = (0xa * extract<7:0>(v6284))
  t344 = (0xb * extract<7:0>(v6284))
  t345 = (0xc * extract<7:0>(v6284))
  t346 = (0xd * extract<7:0>(v6284))
  t347 = (0xe * extract<7:0>(v6284))
  t348 = (0xf * extract<7:0>(v6284))
  t349 = (0x10 * extract<7:0>(v6284))
  t350 = (0x11 * extract<7:0>(v6284))
  t351 = (0x12 * extract<7:0>(v6284))
  t352 = (0x13 * extract<7:0>(v6284))
  t353 = (0x14 * extract<7:0>(v6284))
  t354 = (0x15 * extract<7:0>(v6284))
  t355 = (0x16 * extract<7:0>(v6284))
  t356 = (0x17 * extract<7:0>(v6284))
  t357 = (0x18 * extract<7:0>(v6284))
  t358 = (0x19 * extract<7:0>(v6284))
  t359 = (0x1a * extract<7:0>(v6284))
  t360 = (0x1b * extract<7:0>(v6284))
  t361 = (0x1c * extract<7:0>(v6284))
  t362 = (0x1d * extract<7:0>(v6284))
  t363 = (0x1e * extract<7:0>(v6284))
  t364 = (0x1f * extract<7:0>(v6284))
  t365 = (0x20 * extract<7:0>(v6284))
  t366 = (0x21 * extract<7:0>(v6284))
  t367 = (0x22 * extract<7:0>(v6284))
  t368 = (0x23 * extract<7:0>(v6284))
  t369 = (0x24 * extract<7:0>(v6284))
  t370 = (0x25 * extract<7:0>(v6284))
  t371 = (0x26 * extract<7:0>(v6284))
  t372 = (0x27 * extract<7:0>(v6284))
  t373 = (0x28 * extract<7:0>(v6284))
  t374 = (0x29 * extract<7:0>(v6284))
  t375 = (0x2a * extract<7:0>(v6284))
  t376 = (0x2b * extract<7:0>(v6284))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a0624b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423d3403: mov rbp, rsp
    rbp = v2770;

    // 0x1423d340d: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1423d3415: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1423d341d: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1423d34a7: mov rdi, r9
    rdi = v2792;

    // 0x1423d34aa: mov rcx, r9
    rcx = v2792;

    // 0x1423d34b0: and rax, rsi
    rax = t1;

    // 0x1423d34b6: mov r11, rax
    r11 = v2951;

    // 0x1423d34b9: mov rcx, rdx
    rcx = v2952;

    // 0x1423d34bc: add rbx, r8
    rbx = v2899;

    // 0x1423d34bf: mov rdx, r9
    rdx = v2792;

    // 0x1423d34ce: mov rax, rsi
    rax = v2794;

    // 0x1423d34d4: mov r8, rax
    r8 = v3001;

    // 0x1423d34d7: mov r9, rdx
    r9 = v3002;

    // 0x1423d34da: shr rsi, 0x24
    rsi = t2;

    // 0x1423d34de: mov rax, rsi
    rax = v3010;

    // 0x1423d34e4: mov rdi, rax
    rdi = v3019;

    // 0x1423d34e7: add rdi, r8
    rdi = v3006;

    // 0x1423d34f6: add rdi, r11
    rdi = v2956;

    // 0x1423d34f9: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1423d350b: lea esi, [rdi + r10]
    rsi = t3;

    // 0x1423d350f: mov r11d, esi
    r11 = t3;

    // 0x1423d3512: sub esi, eax
    rsi = t3;

    // 0x1423d3514: mov rax, r10
    rax = v3064;

    // 0x1423d3517: shr rax, 0x1a
    rax = t4;

    // 0x1423d351b: mov rcx, rdi
    rcx = v3056;

    // 0x1423d3530: and r11d, r8d
    r11 = t5;

    // 0x1423d3533: and esi, r8d
    rsi = t6;

    // 0x1423d3536: mov r14, r10
    r14 = v3064;

    // 0x1423d3539: shr r14, 0x1b
    r14 = t7;

    // 0x1423d353d: mov rax, rdi
    rax = v3056;

    // 0x1423d354a: add eax, r14d
    rax = t8;

    // 0x1423d3553: seta r15b
    r15 = t9;

    // 0x1423d3561: add eax, r15d
    rax = t10;

    // 0x1423d3568: mov r12d, eax
    r12 = t10;

    // 0x1423d356b: and r12d, r8d
    r12 = t11;

    // 0x1423d356e: sub eax, ecx
    rax = t10;

    // 0x1423d3570: sub eax, r9d
    rax = t10;

    // 0x1423d3573: and r8d, eax
    r8 = t12;

    // 0x1423d3576: shl rax, 0x1b
    rax = t13;

    // 0x1423d357a: or rsi, rax
    rsi = t14;

    // 0x1423d3580: mov r11, rdi
    r11 = v3056;

    // 0x1423d3591: mov rdx, r10
    rdx = v3064;

    // 0x1423d3594: shr rdx, 0x35
    rdx = t15;

    // 0x1423d359e: shr r10, 0x36
    r10 = t16;

    // 0x1423d35a7: seta dil
    rdi = t17;

    // 0x1423d35ab: add r14d, r15d
    r14 = t18;

    // 0x1423d35b8: sete r13b
    r13 = t19;

    // 0x1423d35bc: and r13d, r15d
    r13 = t20;

    // 0x1423d35bf: or r13d, edi
    r13 = t21;

    // 0x1423d35e6: add r11d, r10d
    r11 = t22;

    // 0x1423d35e9: add r11d, r13d
    r11 = t23;

    // 0x1423d35ec: sub r11d, r8d
    r11 = t23;

    // 0x1423d35ef: shl r11, 0x36
    r11 = t24;

    // 0x1423d35fd: and rax, rsi
    rax = t25;

    // 0x1423d3600: or rax, r11
    rax = t26;

    // 0x1423d3603: mov r15, rax
    r15 = v3529;

    // 0x1423d3614: mov r8, qword ptr [rbp - 0x60]
    r8 = v2796;

    // 0x1423d361b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x1423d3626: sub rdx, rcx
    rdx = t27;

    // 0x1423d3629: add rdx, rax
    rdx = t28;

    // 0x1423d3636: mov r10, qword ptr [rbp - 0x30]
    r10 = v2792;

    // 0x1423d363a: mov rsi, r10
    rsi = v3582;

    // 0x1423d363d: xor rsi, rax
    rsi = v3580;

    // 0x1423d3644: mov rcx, rsi
    rcx = v3593;

    // 0x1423d364b: mov r14, rsi
    r14 = v3593;

    // 0x1423d365f: add rcx, rdx
    rcx = t29;

    // 0x1423d3662: mov r11, rcx
    r11 = v3624;

    // 0x1423d3676: mov rsi, r10
    rsi = v3582;

    // 0x1423d3679: xor rsi, rax
    rsi = v3645;

    // 0x1423d3680: mov rcx, rsi
    rcx = v3656;

    // 0x1423d3687: mov rdx, rsi
    rdx = v3656;

    // 0x1423d369e: mov r9, r10
    r9 = v3582;

    // 0x1423d36a1: xor r9, rdi
    r9 = v3692;

    // 0x1423d36a8: mov rcx, r9
    rcx = v3703;

    // 0x1423d36af: mov rsi, r9
    rsi = v3703;

    // 0x1423d36d1: mov rdi, r10
    rdi = v3582;

    // 0x1423d36d4: xor rdi, rax
    rdi = v3754;

    // 0x1423d36db: mov rcx, rdi
    rcx = v3765;

    // 0x1423d36e2: mov r9, rdi
    r9 = v3765;

    // 0x1423d3738: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x1423d3773: mov r9, r10
    r9 = v3582;

    // 0x1423d3776: xor r9, rsi
    r9 = v3942;

    // 0x1423d377d: mov rcx, r9
    rcx = v3953;

    // 0x1423d3784: mov r11, r9
    r11 = v3953;

    // 0x1423d37aa: mov r12, rdx
    r12 = v4017;

    // 0x1423d37b7: mov r11, r10
    r11 = v3582;

    // 0x1423d37ba: xor r11, rsi
    r11 = v4021;

    // 0x1423d37c1: mov rcx, r11
    rcx = v4032;

    // 0x1423d37c8: mov rdx, r11
    rdx = v4032;

    // 0x1423d37d2: mov r9, qword ptr [r13]
    r9 = v2710;

    // 0x1423d37dd: mov r9, qword ptr [r13 + 8]
    r9 = v2048;

    // 0x1423d37e5: mov r9, qword ptr [r13 + 0x30]
    r9 = v2050;

    // 0x1423d37f0: mov r9, qword ptr [r13 + 0x88]
    r9 = v2058;

    // 0x1423d37fb: mov r9, qword ptr [r13 + 0xc0]
    r9 = v2390;

    // 0x1423d3809: mov r9, qword ptr [r13 + 0xe8]
    r9 = v2051;

    // 0x1423d3817: mov r9, qword ptr [r13 + 0xf8]
    r9 = v2053;

    // 0x1423d3833: mov r9, qword ptr [r13 + 0x120]
    r9 = v2057;

    // 0x1423d384c: mov r9, qword ptr [r13 + 0x170]
    r9 = v2049;

    // 0x1423d3879: mov r11, r10
    r11 = v3582;

    // 0x1423d387c: xor r11, rdi
    r11 = v4235;

    // 0x1423d3883: mov rcx, r11
    rcx = v4246;

    // 0x1423d388a: mov rsi, r11
    rsi = v4246;

    // 0x1423d38a8: mov r11, r10
    r11 = v3582;

    // 0x1423d38ab: xor r11, rdi
    r11 = v4293;

    // 0x1423d38b2: mov rcx, r11
    rcx = v4304;

    // 0x1423d38b9: mov rbx, r11
    rbx = v4304;

    // 0x1423d38f4: mov r11, r10
    r11 = v3582;

    // 0x1423d38f7: xor r11, rsi
    r11 = v4376;

    // 0x1423d38fe: mov rcx, r11
    rcx = v4387;

    // 0x1423d3905: mov rbx, r11
    rbx = v4387;

    // 0x1423d392a: mov r11, r8
    r11 = v3551;

    // 0x1423d3949: sub rbx, rax
    rbx = v4473;

    // 0x1423d394c: imul rbx, rsi
    rbx = v4475;

    // 0x1423d3962: mov r8, rcx
    r8 = v4502;

    // 0x1423d3973: mov rdi, r10
    rdi = v3582;

    // 0x1423d3976: xor rdi, rsi
    rdi = v4522;

    // 0x1423d397d: mov rcx, rdi
    rcx = v4533;

    // 0x1423d3984: mov r10, rdi
    r10 = v4533;

    // 0x1423d3998: add rbx, rax
    rbx = v4483;

    // 0x1423d399b: mov rax, r10
    rax = v4573;

    // 0x1423d39bf: sub r8, rsi
    r8 = v4614;

    // 0x1423d39cc: mov r12, r9
    r12 = v4191;

    // 0x1423d39cf: xor r12, r15
    r12 = t30;

    // 0x1423d39d2: imul r12, r15
    r12 = t31;

    // 0x1423d39d6: mov rcx, r12
    rcx = v4641;

    // 0x1423d39d9: shr rcx, 0x3c
    rcx = t32;

    // 0x1423d39dd: mov rdi, r12
    rdi = v4641;

    // 0x1423d39e0: shr rdi, 0x20
    rdi = t33;

    // 0x1423d39e4: shr rdi, cl
    rdi = t34;

    // 0x1423d39f1: mov rax, r9
    rax = v4191;

    // 0x1423d39f4: xor rax, r13
    rax = t35;

    // 0x1423d39f7: imul rax, r13
    rax = t36;

    // 0x1423d39fb: mov rcx, rax
    rcx = v4681;

    // 0x1423d39fe: shr rcx, 0x3c
    rcx = t37;

    // 0x1423d3a02: mov rdx, rax
    rdx = v4681;

    // 0x1423d3a05: shr rdx, 0x20
    rdx = t38;

    // 0x1423d3a09: shr rdx, cl
    rdx = t39;

    // 0x1423d3a0c: xor rdi, r12
    rdi = t40;

    // 0x1423d3a0f: imul rdi, r15
    rdi = t41;

    // 0x1423d3a13: xor rdx, rax
    rdx = t42;

    // 0x1423d3a16: imul rdx, r13
    rdx = t43;

    // 0x1423d3a1a: xor rdi, rdx
    rdi = t44;

    // 0x1423d3a27: xor r15, rdi
    r15 = t45;

    // 0x1423d3a34: mov rdi, r9
    rdi = v4191;

    // 0x1423d3a37: xor rdi, rax
    rdi = t46;

    // 0x1423d3a3a: imul rdi, rax
    rdi = t47;

    // 0x1423d3a3e: mov rcx, rdi
    rcx = v4759;

    // 0x1423d3a41: shr rcx, 0x3c
    rcx = t48;

    // 0x1423d3a45: mov r12, rdi
    r12 = v4759;

    // 0x1423d3a48: shr r12, 0x20
    r12 = t49;

    // 0x1423d3a4c: shr r12, cl
    r12 = t50;

    // 0x1423d3a4f: xor r12, rdi
    r12 = t51;

    // 0x1423d3a52: imul r12, rax
    r12 = t52;

    // 0x1423d3a56: xor r12, rdx
    r12 = t53;

    // 0x1423d3a63: xor rax, r12
    rax = t54;

    // 0x1423d3a69: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2835;

    // 0x1423d3a7e: or rax, r15
    rax = t55;

    // 0x1423d3a81: sete al
    rax = t56;

    // 0x1423d3a84: and al, dil
    rax = t57;

    // 0x1423d3a91: mov r15, r9
    r15 = v4191;

    // 0x1423d3a94: xor r15, rdi
    r15 = t58;

    // 0x1423d3a97: imul r15, rdi
    r15 = t59;

    // 0x1423d3a9b: mov rcx, r15
    rcx = v4870;

    // 0x1423d3a9e: shr rcx, 0x3c
    rcx = t60;

    // 0x1423d3aa2: mov r12, r15
    r12 = v4870;

    // 0x1423d3aa5: shr r12, 0x20
    r12 = t61;

    // 0x1423d3aa9: shr r12, cl
    r12 = t62;

    // 0x1423d3aac: xor r12, r15
    r12 = t63;

    // 0x1423d3aaf: imul r12, rdi
    r12 = t64;

    // 0x1423d3ab3: xor r12, rdx
    r12 = t65;

    // 0x1423d3aca: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3894;

    // 0x1423d3adb: sete cl
    rcx = t66;

    // 0x1423d3ae3: mov rdi, rcx
    rdi = v4950;

    // 0x1423d3af7: xor r9, rax
    r9 = t67;

    // 0x1423d3afa: imul r9, rax
    r9 = t68;

    // 0x1423d3afe: mov rcx, r9
    rcx = v4979;

    // 0x1423d3b01: shr rcx, 0x3c
    rcx = t69;

    // 0x1423d3b05: mov r15, r9
    r15 = v4979;

    // 0x1423d3b08: shr r15, 0x20
    r15 = t70;

    // 0x1423d3b0c: shr r15, cl
    r15 = t71;

    // 0x1423d3b0f: xor r15, r9
    r15 = t72;

    // 0x1423d3b12: imul r15, rax
    r15 = t73;

    // 0x1423d3b16: xor r15, rdx
    r15 = t74;

    // 0x1423d3b19: mov rax, r15
    rax = v5019;

    // 0x1423d3b1c: sub rax, rbx
    rax = t75;

    // 0x1423d3b1f: sub rax, rsi
    rax = v5028;

    // 0x1423d3b22: sub rax, r8
    rax = v5036;

    // 0x1423d3b2f: add rcx, rax
    rcx = t76;

    // 0x1423d3b39: add rbx, rsi
    rbx = v5062;

    // 0x1423d3b3c: add rbx, r8
    rbx = v5070;

    // 0x1423d3b50: add rax, rcx
    rax = v5088;

    // 0x1423d3b72: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4074;

    // 0x1423d3b76: sub rcx, rax
    rcx = t77;

    // 0x1423d3b83: add rax, rcx
    rax = t78;

    // 0x1423d3b97: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4206;

    // 0x1423d3b9f: sub r10, rdx
    r10 = v4573;

    // 0x1423d3baf: mov r14, qword ptr [rbp - 0x48]
    r14 = v4502;

    // 0x1423d3bcf: add rsi, rax
    rsi = v5224;

    // 0x1423d3bd2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4460;

    // 0x1423d3bd6: imul rsi, rcx
    rsi = v5226;

    // 0x1423d3bf9: or r14, rcx
    r14 = v5234;

    // 0x1423d3c06: imul rsi, qword ptr [rbp - 0x10]
    rsi = t79;

    // 0x1423d3c0b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3529;

    // 0x1423d3c0f: sub rcx, qword ptr [rbp - 0x30]
    rcx = v5297;

    // 0x1423d3c13: imul rcx, r14
    rcx = v5299;

    // 0x1423d3c1b: or r14, rdi
    r14 = v5284;

    // 0x1423d3c1e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3852;

    // 0x1423d3c25: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4100;

    // 0x1423d3c29: lea r10, [rcx + rdi]
    r10 = t80;

    // 0x1423d3c2d: imul r10, r14
    r10 = v5333;

    // 0x1423d3c31: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3875;

    // 0x1423d3c35: imul r14, rcx
    r14 = v5339;

    // 0x1423d3c39: sub rsi, qword ptr [rbp - 0xa8]
    rsi = t81;

    // 0x1423d3c40: sub rsi, r14
    rsi = t82;

    // 0x1423d3c4d: add r11, rsi
    r11 = t83;

    // 0x1423d3c50: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4826;

    // 0x1423d3c57: mov r12, r8
    r12 = v5371;

    // 0x1423d3c5a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4178;

    // 0x1423d3c82: add r9, rsi
    r9 = v5394;

    // 0x1423d3c85: add rbx, rdx
    rbx = v5190;

    // 0x1423d3c92: sub r13, rbx
    r13 = v5420;

    // 0x1423d3c99: sub r15, rbx
    r15 = v5019;

    // 0x1423d3c9c: sub r15, r13
    r15 = v5434;

    // 0x1423d3ca9: add rdx, r15
    rdx = t84;

    // 0x1423d3cb0: sub rax, qword ptr [rbp - 0x20]
    rax = v5251;

    // 0x1423d3cc9: sub rax, rdx
    rax = v5471;

    // 0x1423d3cdd: mov r12, r8
    r12 = v5371;

    // 0x1423d3ce0: mov rax, rcx
    rax = v5339;

    // 0x1423d3ce6: sub rax, r11
    rax = v5530;

    // 0x1423d3ce9: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4950;

    // 0x1423d3d02: imul r8, qword ptr [rbp - 0x88]
    r8 = t85;

    // 0x1423d3d0e: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x1423d3d12: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4931;

    // 0x1423d3d16: sub rcx, rax
    rcx = v5575;

    // 0x1423d3d19: mov r15, qword ptr [rbp - 0x38]
    r15 = v5307;

    // 0x1423d3d1d: sub rcx, r15
    rcx = t86;

    // 0x1423d3d36: sub rdx, r15
    rdx = t86;

    // 0x1423d3d39: sub rdx, rcx
    rdx = v5616;

    // 0x1423d3d3c: mov r15, rdi
    r15 = v5546;

    // 0x1423d3d4d: imul rdi, qword ptr [rbp - 0x90]
    rdi = t87;

    // 0x1423d3d5d: mov rax, qword ptr [rbp - 0x10]
    rax = v5452;

    // 0x1423d3d74: or r15, r12
    r15 = v5526;

    // 0x1423d3d77: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x1423d3d90: or rcx, r15
    rcx = v5684;

    // 0x1423d3da9: add rax, rcx
    rax = v5735;

    // 0x1423d3dac: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x1423d3db0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5100;

    // 0x1423d3dc5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4087;

    // 0x1423d3dcc: imul rax, rsi
    rax = t88;

    // 0x1423d3dd4: add rax, rsi
    rax = v5779;

    // 0x1423d3def: add r14, r11
    r14 = v5818;

    // 0x1423d3df2: add r14, qword ptr [rbp - 0x58]
    r14 = v5826;

    // 0x1423d3dfa: mov rsi, rcx
    rsi = v5751;

    // 0x1423d3e07: imul rcx, qword ptr [rbp - 0x80]
    rcx = t89;

    // 0x1423d3e0c: add rcx, qword ptr [rbp - 0xb0]
    rcx = t90;

    // 0x1423d3e13: sub rcx, r10
    rcx = t91;

    // 0x1423d3e16: add r10, rax
    r10 = t92;

    // 0x1423d3e1d: add r10, rcx
    r10 = v5877;

    // 0x1423d3e20: mov rcx, rsi
    rcx = v5853;

    // 0x1423d3e2a: add r8, qword ptr [rbp - 0x88]
    r8 = v4126;

    // 0x1423d3e38: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x1423d3e3c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5307;

    // 0x1423d3e40: add rax, rsi
    rax = v5931;

    // 0x1423d3e43: add rax, qword ptr [rbp - 0x18]
    rax = v5933;

    // 0x1423d3e47: add rdx, rax
    rdx = v5941;

    // 0x1423d3e51: add rdi, qword ptr [rbp - 0x90]
    rdi = v4139;

    // 0x1423d3e69: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4152;

    // 0x1423d3e78: add rax, rdx
    rax = v5989;

    // 0x1423d3e8c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4165;

    // 0x1423d3e93: imul rax, rdx
    rax = t93;

    // 0x1423d3e9b: add rax, rdx
    rax = v6020;

    // 0x1423d3eb4: add rax, qword ptr [rbp - 0x70]
    rax = v4178;

    // 0x1423d3eb8: add r9, rax
    r9 = v6055;

    // 0x1423d3ec2: mov rdx, rcx
    rdx = v5897;

    // 0x1423d3ecf: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3064;

    // 0x1423d3ed6: imul rax, rcx
    rax = t94;

    // 0x1423d3ede: add rax, rcx
    rax = v6086;

    // 0x1423d3ee8: add rbx, qword ptr [rbp - 0x98]
    rbx = v4061;

    // 0x1423d3eef: add rbx, r13
    rbx = v6115;

    // 0x1423d3eff: add rax, qword ptr [rbp - 0x10]
    rax = v6133;

    // 0x1423d3f19: add rax, qword ptr [rbp - 0xa0]
    rax = v4113;

    // 0x1423d3f27: add rax, qword ptr [rbp - 0x20]
    rax = v6174;

    // 0x1423d3f2b: add rax, qword ptr [rbp - 0x50]
    rax = v6182;

    // 0x1423d3f2f: add rax, qword ptr [rbp - 0xc0]
    rax = v6190;

    // 0x1423d3f47: mov r12, rdx
    r12 = v6082;

    // 0x1423d3f51: pop rbp
    rbp = v2057;

    // 0x140477e82: mov rsp, r12
    rsp = v6224;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5743;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5789;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5834;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5889;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5910;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5949;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5968;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v5999;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6030;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6063;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6096;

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

    // 0x140477e92: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee77 = t102;
    *(uint8_t*)0x7fff001fee76 = t103;
    *(uint8_t*)0x7fff001fee75 = t104;
    *(uint8_t*)0x7fff001fee74 = t105;
    *(uint8_t*)0x7fff001fee73 = t106;
    *(uint8_t*)0x7fff001fee72 = t107;
    *(uint8_t*)0x7fff001fee71 = t108;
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
    *(uint8_t*)0x7fff001fee97 = t109;
    *(uint8_t*)0x7fff001fee96 = t110;
    *(uint8_t*)0x7fff001fee95 = t111;
    *(uint8_t*)0x7fff001fee94 = t112;
    *(uint8_t*)0x7fff001fee93 = t113;
    *(uint8_t*)0x7fff001fee92 = t114;
    *(uint8_t*)0x7fff001fee91 = t115;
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
    *(uint8_t*)0x7fff001feecf = t116;
    *(uint8_t*)0x7fff001feece = t117;
    *(uint8_t*)0x7fff001feecd = t118;
    *(uint8_t*)0x7fff001feecc = t119;
    *(uint8_t*)0x7fff001feecb = t120;
    *(uint8_t*)0x7fff001feeca = t121;
    *(uint8_t*)0x7fff001feec9 = t122;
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
    *(uint8_t*)0x7fff001fee27 = t123;
    *(uint8_t*)0x7fff001fee26 = t124;
    *(uint8_t*)0x7fff001fee25 = t125;
    *(uint8_t*)0x7fff001fee24 = t126;
    *(uint8_t*)0x7fff001fee23 = t127;
    *(uint8_t*)0x7fff001fee22 = t128;
    *(uint8_t*)0x7fff001fee21 = t129;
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
    *(uint8_t*)0x7fff001fef2f = t130;
    *(uint8_t*)0x7fff001fef2e = t131;
    *(uint8_t*)0x7fff001fef2d = t132;
    *(uint8_t*)0x7fff001fef2c = t133;
    *(uint8_t*)0x7fff001fef2b = t134;
    *(uint8_t*)0x7fff001fef2a = t135;
    *(uint8_t*)0x7fff001fef29 = t136;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t137;
    *(uint8_t*)0x7fff001fef3e = t138;
    *(uint8_t*)0x7fff001fef3d = t139;
    *(uint8_t*)0x7fff001fef3c = t140;
    *(uint8_t*)0x7fff001fef3b = t141;
    *(uint8_t*)0x7fff001fef3a = t142;
    *(uint8_t*)0x7fff001fef39 = t143;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t144;
    *(uint8_t*)0x7fff001fef46 = t145;
    *(uint8_t*)0x7fff001fef45 = t146;
    *(uint8_t*)0x7fff001fef44 = t147;
    *(uint8_t*)0x7fff001fef43 = t148;
    *(uint8_t*)0x7fff001fef42 = t149;
    *(uint8_t*)0x7fff001fef41 = t150;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t151;
    *(uint8_t*)0x7fff001fef66 = t152;
    *(uint8_t*)0x7fff001fef65 = t153;
    *(uint8_t*)0x7fff001fef64 = t154;
    *(uint8_t*)0x7fff001fef63 = t155;
    *(uint8_t*)0x7fff001fef62 = t156;
    *(uint8_t*)0x7fff001fef61 = t157;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t158;
    *(uint8_t*)0x7fff001fef96 = t159;
    *(uint8_t*)0x7fff001fef95 = t160;
    *(uint8_t*)0x7fff001fef94 = t161;
    *(uint8_t*)0x7fff001fef93 = t162;
    *(uint8_t*)0x7fff001fef92 = t163;
    *(uint8_t*)0x7fff001fef91 = t164;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t165;
    *(uint8_t*)0x7fff001fef9e = t166;
    *(uint8_t*)0x7fff001fef9d = t167;
    *(uint8_t*)0x7fff001fef9c = t168;
    *(uint8_t*)0x7fff001fef9b = t169;
    *(uint8_t*)0x7fff001fef9a = t170;
    *(uint8_t*)0x7fff001fef99 = t171;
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
    *(uint8_t*)0x7fff001fefb7 = t172;
    *(uint8_t*)0x7fff001fefb6 = t173;
    *(uint8_t*)0x7fff001fefb5 = t174;
    *(uint8_t*)0x7fff001fefb4 = t175;
    *(uint8_t*)0x7fff001fefb3 = t176;
    *(uint8_t*)0x7fff001fefb2 = t177;
    *(uint8_t*)0x7fff001fefb1 = t178;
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

    // 0x1403c5c67: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a0625c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a0626d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423d3402: push rbp
    *(uint8_t*)0x7fff001fee37 = t151;
    *(uint8_t*)0x7fff001fee36 = t152;
    *(uint8_t*)0x7fff001fee35 = t153;
    *(uint8_t*)0x7fff001fee34 = t154;
    *(uint8_t*)0x7fff001fee33 = t155;
    *(uint8_t*)0x7fff001fee32 = t156;
    *(uint8_t*)0x7fff001fee31 = t157;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423d3425: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x7f;
    *(uint8_t*)0x7fff001fedd6 = 0x59;
    *(uint8_t*)0x7fff001fedd5 = 0x6e;
    *(uint8_t*)0x7fff001fedd4 = 0xe4;
    *(uint8_t*)0x7fff001fedd3 = 0x19;
    *(uint8_t*)0x7fff001fedd2 = 0xc1;
    *(uint8_t*)0x7fff001fedd1 = 0xd8;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x1423d3442: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe5ea6416eb447f9e;

    // 0x1423d3448: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x1423d3458: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x31e8b36f090e389a;

    // 0x1423d345f: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1423d346c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x31e8b36f090e3899;

    // 0x1423d3472: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1423d34c2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1423d34ca: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1423d350b: lea esi, [rdi + r10]
    *(bytes<0>*)<sym> = t186;

    // 0x1423d3530: and r11d, r8d
    *(bytes<0>*)<sym> = t187;

    // 0x1423d3533: and esi, r8d
    *(bytes<0>*)<sym> = t187;

    // 0x1423d354a: add eax, r14d
    *(bytes<0>*)<sym> = t188;

    // 0x1423d3550: cmp r9d, r11d
    *(bytes<0>*)<sym> = t189;

    // 0x1423d355a: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d3561: add eax, r15d
    *(bytes<0>*)<sym> = t190;

    // 0x1423d3564: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1423d356b: and r12d, r8d
    *(bytes<0>*)<sym> = t191;

    // 0x1423d3573: and r8d, eax
    *(bytes<0>*)<sym> = t192;

    // 0x1423d358a: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t193;
    *(uint8_t*)0x7fff001fed36 = t194;
    *(uint8_t*)0x7fff001fed35 = t195;
    *(uint8_t*)0x7fff001fed34 = t196;
    *(uint8_t*)0x7fff001fed33 = t197;
    *(uint8_t*)0x7fff001fed32 = t198;
    *(uint8_t*)0x7fff001fed31 = t199;
    *(uint64_t*)0x7fff001fed30 = v3064;

    // 0x1423d35a4: cmp r13d, r12d
    *(bytes<0>*)<sym> = t200;

    // 0x1423d35ab: add r14d, r15d
    *(bytes<0>*)<sym> = t201;

    // 0x1423d35b1: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t202;

    // 0x1423d35bc: and r13d, r15d
    *(bytes<0>*)<sym> = t203;

    // 0x1423d35bf: or r13d, edi
    *(bytes<0>*)<sym> = t204;

    // 0x1423d35c4: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d35d3: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d35e6: add r11d, r10d
    *(bytes<0>*)<sym> = t205;

    // 0x1423d35e9: add r11d, r13d
    *(bytes<0>*)<sym> = t206;

    // 0x1423d3606: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t207;
    *(uint8_t*)0x7fff001fedfe = t208;
    *(uint8_t*)0x7fff001fedfd = t209;
    *(uint8_t*)0x7fff001fedfc = t210;
    *(uint8_t*)0x7fff001fedfb = t211;
    *(uint8_t*)0x7fff001fedfa = t212;
    *(uint8_t*)0x7fff001fedf9 = t213;
    *(uint64_t*)0x7fff001fedf8 = v3529;

    // 0x1423d371d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xf3;
    *(uint8_t*)0x7fff001fed8e = 0x4d;
    *(uint8_t*)0x7fff001fed8d = 0xae;
    *(uint8_t*)0x7fff001fed8c = 0xc8;
    *(uint8_t*)0x7fff001fed8b = 0x3d;
    *(uint8_t*)0x7fff001fed8a = 0x57;
    *(uint8_t*)0x7fff001fed89 = 0x17;
    *(uint64_t*)0x7fff001fed88 = v3832;

    // 0x1423d3731: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd9;
    *(uint8_t*)0x7fff001fed86 = 0xe4;
    *(uint8_t*)0x7fff001fed85 = 0x9a;
    *(uint8_t*)0x7fff001fed84 = 0x3;
    *(uint8_t*)0x7fff001fed83 = 0xe8;
    *(uint8_t*)0x7fff001fed82 = 0xcf;
    *(uint8_t*)0x7fff001fed81 = 0x54;
    *(uint64_t*)0x7fff001fed80 = v3852;

    // 0x1423d3743: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3875;

    // 0x1423d374c: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3894;

    // 0x1423d37a4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfb3c91bca5107bb;

    // 0x1423d37d6: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x8d;
    *(uint8_t*)0x7fff001fed9e = 0xb5;
    *(uint8_t*)0x7fff001fed9d = 0x1e;
    *(uint8_t*)0x7fff001fed9c = 0x5b;
    *(uint8_t*)0x7fff001fed9b = 0x7;
    *(uint8_t*)0x7fff001fed9a = 0x6d;
    *(uint8_t*)0x7fff001fed99 = 0xbf;
    *(uint64_t*)0x7fff001fed98 = v4061;

    // 0x1423d37e1: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t214;
    *(uint8_t*)0x7fff001fedf6 = t215;
    *(uint8_t*)0x7fff001fedf5 = t216;
    *(uint8_t*)0x7fff001fedf4 = t217;
    *(uint8_t*)0x7fff001fedf3 = t218;
    *(uint8_t*)0x7fff001fedf2 = t219;
    *(uint8_t*)0x7fff001fedf1 = t220;
    *(uint64_t*)0x7fff001fedf0 = v4074;

    // 0x1423d37e9: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t221;
    *(uint8_t*)0x7fff001fed4e = t222;
    *(uint8_t*)0x7fff001fed4d = t223;
    *(uint8_t*)0x7fff001fed4c = t224;
    *(uint8_t*)0x7fff001fed4b = t225;
    *(uint8_t*)0x7fff001fed4a = t226;
    *(uint8_t*)0x7fff001fed49 = t227;
    *(uint64_t*)0x7fff001fed48 = v4087;

    // 0x1423d37f7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t228;
    *(uint8_t*)0x7fff001fedb6 = t229;
    *(uint8_t*)0x7fff001fedb5 = t230;
    *(uint8_t*)0x7fff001fedb4 = t231;
    *(uint8_t*)0x7fff001fedb3 = t232;
    *(uint8_t*)0x7fff001fedb2 = t233;
    *(uint8_t*)0x7fff001fedb1 = t234;
    *(uint64_t*)0x7fff001fedb0 = v4100;

    // 0x1423d3802: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v4113;

    // 0x1423d3810: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t235;
    *(uint8_t*)0x7fff001fedae = t236;
    *(uint8_t*)0x7fff001fedad = t237;
    *(uint8_t*)0x7fff001fedac = t238;
    *(uint8_t*)0x7fff001fedab = t239;
    *(uint8_t*)0x7fff001fedaa = t240;
    *(uint8_t*)0x7fff001feda9 = t241;
    *(uint64_t*)0x7fff001feda8 = v4126;

    // 0x1423d381e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t242;
    *(uint8_t*)0x7fff001feda6 = t243;
    *(uint8_t*)0x7fff001feda5 = t244;
    *(uint8_t*)0x7fff001feda4 = t245;
    *(uint8_t*)0x7fff001feda3 = t246;
    *(uint8_t*)0x7fff001feda2 = t247;
    *(uint8_t*)0x7fff001feda1 = t248;
    *(uint64_t*)0x7fff001feda0 = v4139;

    // 0x1423d382c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4152;

    // 0x1423d383a: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t249;
    *(uint8_t*)0x7fff001fed3e = t250;
    *(uint8_t*)0x7fff001fed3d = t251;
    *(uint8_t*)0x7fff001fed3c = t252;
    *(uint8_t*)0x7fff001fed3b = t253;
    *(uint8_t*)0x7fff001fed3a = t254;
    *(uint8_t*)0x7fff001fed39 = t255;
    *(uint64_t*)0x7fff001fed38 = v4165;

    // 0x1423d3848: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4178;

    // 0x1423d385d: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = t256;
    *(uint8_t*)0x7fff001ff00e = t257;
    *(uint8_t*)0x7fff001ff00d = t258;
    *(uint8_t*)0x7fff001ff00c = t259;
    *(uint8_t*)0x7fff001ff00b = t260;
    *(uint8_t*)0x7fff001ff00a = t261;
    *(uint8_t*)0x7fff001ff009 = t262;
    *(uint64_t*)0x7fff001ff008 = v3536;

    // 0x1423d3864: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4206;

    // 0x1423d393b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4460;

    // 0x1423d395b: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1423d3965: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4502;

    // 0x1423d3a73: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4826;

    // 0x1423d3ac0: cmp r12, rcx
    *(bytes<0>*)<sym> = t263;

    // 0x1423d3ad2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4931;

    // 0x1423d3ae6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4950;

    // 0x1423d3b53: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x20;
    *(uint8_t*)0x7fff001fee0e = 0x99;
    *(uint8_t*)0x7fff001fee0d = 0x3c;
    *(uint8_t*)0x7fff001fee0c = 0x34;
    *(uint8_t*)0x7fff001fee0b = 0x8f;
    *(uint8_t*)0x7fff001fee0a = 0x3e;
    *(uint8_t*)0x7fff001fee09 = 0xa7;
    *(uint64_t*)0x7fff001fee08 = v5100;

    // 0x1423d3b6b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xac;
    *(uint8_t*)0x7fff001fed5e = 0x2d;
    *(uint8_t*)0x7fff001fed5d = 0xb4;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0xf7;
    *(uint8_t*)0x7fff001fed5a = 0x2a;
    *(uint8_t*)0x7fff001fed59 = 0xb1;
    *(uint64_t*)0x7fff001fed58 = v5128;

    // 0x1423d3b86: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t264;
    *(uint8_t*)0x7fff001fedf6 = t265;
    *(uint8_t*)0x7fff001fedf5 = t266;
    *(uint8_t*)0x7fff001fedf4 = t267;
    *(uint8_t*)0x7fff001fedf3 = t268;
    *(uint8_t*)0x7fff001fedf2 = t269;
    *(uint8_t*)0x7fff001fedf1 = t270;
    *(uint64_t*)0x7fff001fedf0 = v5159;

    // 0x1423d3bda: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x89;
    *(uint8_t*)0x7fff001fed6e = 0x6a;
    *(uint8_t*)0x7fff001fed6d = 0xbe;
    *(uint8_t*)0x7fff001fed6c = 0xce;
    *(uint8_t*)0x7fff001fed6b = 0x26;
    *(uint8_t*)0x7fff001fed6a = 0x1c;
    *(uint8_t*)0x7fff001fed69 = 0x8a;
    *(uint64_t*)0x7fff001fed68 = v5236;

    // 0x1423d3bf5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5269;

    // 0x1423d3c17: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t271;
    *(uint8_t*)0x7fff001fedfe = t272;
    *(uint8_t*)0x7fff001fedfd = t273;
    *(uint8_t*)0x7fff001fedfc = t274;
    *(uint8_t*)0x7fff001fedfb = t275;
    *(uint8_t*)0x7fff001fedfa = t276;
    *(uint8_t*)0x7fff001fedf9 = t277;
    *(uint64_t*)0x7fff001fedf8 = v5307;

    // 0x1423d3c62: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5377;

    // 0x1423d3cac: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
    *(uint64_t*)0x7fff001fee20 = v5452;

    // 0x1423d3cc5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5489;

    // 0x1423d3cf4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5548;

    // 0x1423d3d24: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5595;

    // 0x1423d3d65: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5654;

    // 0x1423d3d6d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5669;

    // 0x1423d3db4: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = 0x20;
    *(uint8_t*)0x7fff001fee46 = 0x99;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0x34;
    *(uint8_t*)0x7fff001fee43 = 0x8f;
    *(uint8_t*)0x7fff001fee42 = 0x3e;
    *(uint8_t*)0x7fff001fee41 = 0xa7;
    *(uint64_t*)0x7fff001fee40 = v5753;

    // 0x1423d3db7: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x75;
    *(uint64_t*)0x7fff001fee48 = v5743;

    // 0x1423d3dd7: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t285;
    *(uint8_t*)0x7fff001fee76 = t286;
    *(uint8_t*)0x7fff001fee75 = t287;
    *(uint8_t*)0x7fff001fee74 = t288;
    *(uint8_t*)0x7fff001fee73 = t289;
    *(uint8_t*)0x7fff001fee72 = t290;
    *(uint8_t*)0x7fff001fee71 = t291;
    *(uint64_t*)0x7fff001fee70 = v5789;

    // 0x1423d3df6: mov qword ptr [rcx + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5834;

    // 0x1423d3e23: mov qword ptr [rsi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t292;
    *(uint8_t*)0x7fff001feece = t293;
    *(uint8_t*)0x7fff001feecd = t294;
    *(uint8_t*)0x7fff001feecc = t295;
    *(uint8_t*)0x7fff001feecb = t296;
    *(uint8_t*)0x7fff001feeca = t297;
    *(uint8_t*)0x7fff001feec9 = t298;
    *(uint64_t*)0x7fff001feec8 = v5889;

    // 0x1423d3e31: mov qword ptr [rsi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v5910;

    // 0x1423d3e4a: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t306;
    *(uint8_t*)0x7fff001fef36 = t307;
    *(uint8_t*)0x7fff001fef35 = t308;
    *(uint8_t*)0x7fff001fef34 = t309;
    *(uint8_t*)0x7fff001fef33 = t310;
    *(uint8_t*)0x7fff001fef32 = t311;
    *(uint8_t*)0x7fff001fef31 = t312;
    *(uint64_t*)0x7fff001fef30 = v5949;

    // 0x1423d3e58: mov qword ptr [rcx + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t313;
    *(uint8_t*)0x7fff001fef3e = t314;
    *(uint8_t*)0x7fff001fef3d = t315;
    *(uint8_t*)0x7fff001fef3c = t316;
    *(uint8_t*)0x7fff001fef3b = t317;
    *(uint8_t*)0x7fff001fef3a = t318;
    *(uint8_t*)0x7fff001fef39 = t319;
    *(uint64_t*)0x7fff001fef38 = v5968;

    // 0x1423d3e7b: mov qword ptr [rcx + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v5999;

    // 0x1423d3e9e: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
    *(uint64_t*)0x7fff001fef60 = v6030;

    // 0x1423d3ebb: mov qword ptr [rcx + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6063;

    // 0x1423d3ee1: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v6096;

    // 0x1423d3f03: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd3;
    *(uint8_t*)0x7fff001fefde = 0xa;
    *(uint8_t*)0x7fff001fefdd = 0xeb;
    *(uint8_t*)0x7fff001fefdc = 0x69;
    *(uint8_t*)0x7fff001fefdb = 0xe1;
    *(uint8_t*)0x7fff001fefda = 0x4a;
    *(uint8_t*)0x7fff001fefd9 = 0x63;
    *(uint64_t*)0x7fff001fefd8 = v6141;

    // 0x140477e85: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x140477e8a;

    // 0x140477e92: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x7e;
    *(uint64_t*)0x7fff001feff8 = 0x140477e96;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;
```
