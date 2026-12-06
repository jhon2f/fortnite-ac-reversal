# Devirtualized pseudocode — chain driver_14038d80a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038d80a` |
| seed | `0xdee1dbbfbf14c351` |
| insns_emulated | `10000` |
| expected_insns | `1053` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x456a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 998 |
| raw mem_writes | 18946 |
| stmts after lifting | 19944 |
| constant-only writes before fold | 19150 |
| constant-only writes after fold  | 19150 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 18525 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x456c
```

## CSE common sub-expressions

```
    t1 = (v4534 - v4536)
    t2 = (v4503 + v4538)
    t3 = (v4554 + v4546)
    t4 = (v4578 + v4538)
    t5 = (v4637 + v4629)
    t6 = (v5291 ^ v5287)
    t7 = (v5293 * v5287)
    t8 = (v5304 >> 0x3c)
    t9 = (v5313 >> 0x20)
   t10 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
   t11 = (v5322 ^ v5300)
   t12 = (v5360 * v5287)
   t13 = (v5373 ^ v5371)
   t14 = (v5377 * v5371)
   t15 = (v5388 >> 0x3c)
   t16 = (v5397 >> 0x20)
   t17 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
   t18 = (v5406 ^ v5384)
   t19 = (v5413 * v5371)
   t20 = (v5420 ^ v5367)
   t21 = (v5433 ^ v5431)
   t22 = (v5435 * v5431)
   t23 = (v5446 >> 0x3c)
   t24 = (v5455 >> 0x20)
   t25 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
   t26 = (v5471 ^ v5424)
   t27 = (v5464 ^ v5442)
   t28 = (v5480 * v5431)
   t29 = (v5487 ^ v5367)
   t30 = (v5498 ^ v5491)
   t31 = (v5500 | v5473)
   t32 = (v5516 ^ v5514)
   t33 = (v5518 * v5514)
   t34 = (v5529 >> 0x3c)
   t35 = (v5538 >> 0x20)
   t36 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
   t37 = (v5547 ^ v5525)
   t38 = (v5554 * v5514)
   t39 = (v5561 ^ v5367)
   t40 = (v5572 ^ v5565)
   t41 = (v5574 | v5507)
   t42 = concat(0x0, ((v5644 == 1) ? 0x1 : 0x0))
   t43 = (v5650 ^ v5648)
   t44 = (v5652 * v5648)
   t45 = (v5663 >> 0x3c)
   t46 = (v5672 >> 0x20)
   t47 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t48 = (v5681 ^ v5659)
   t49 = (v5688 * v5648)
   t50 = (v5695 ^ v5367)
   t51 = (v5735 + v5727)
   t52 = -(v6373)
   t53 = (v6383 * v6385)
   t54 = (v6385 - v6371)
   t55 = (v6424 + v6439)
   t56 = (v6387 + v6439)
   t57 = (v6472 + v6439)
   t58 = (v6678 - v6680)
   t59 = (v6754 + v6680)
   t60 = -(v6787)
   t61 = (v6848 + v2981)
   t62 = (v6856 + v3371)
   t63 = (v6777 * v6787)
   t64 = (v6946 | v6948)
   t65 = (v6944 + v6948)
   t66 = (v6957 - v6950)
   t67 = (v6969 & v6971)
   t68 = (v6959 & v6971)
   t69 = (v6996 >> 0x23)
   t70 = zext<?>(v7007)
   t71 = zext<?>(v7023)
   t72 = (v6961 & v6971)
   t73 = zext<?>(v7047)
   t74 = (v7048 << 0x23)
   t75 = (v7056 | v7032)
   t76 = (v7070 - v7072)
   t77 = (v7086 * v7072)
   t78 = -(v7072)
   t79 = (v7237 + v7222)
   t80 = (v7320 * v7300)
   t81 = concat(extract<63:8>(v7387), 0x1)
   t82 = concat(extract<63:8>(v7409), 0x1)
   t83 = (v7478 * v7480)
   t84 = (v7509 * v7511)
   t85 = (v7511 - v7063)
   t86 = (v7063 + v7525)
   t87 = (v7513 - v7529)
   t88 = (v7561 - v7549)
   t89 = (v7576 + v7568)
   t90 = (v7517 - v7586)
   t91 = -(v7549)
   t92 = (v7652 + v7644)
   t93 = (v7870 + v7868)
   t94 = (v7880 - v7872)
   t95 = (v7921 + v7890)
   t96 = extract<63:56>(v2048)
   t97 = extract<55:48>(v2048)
   t98 = extract<47:40>(v2048)
   t99 = extract<39:32>(v2048)
  t100 = extract<31:24>(v2048)
  t101 = extract<23:16>(v2048)
  t102 = extract<15:8>(v2048)
  t103 = extract<63:56>(v2050)
  t104 = extract<55:48>(v2050)
  t105 = extract<47:40>(v2050)
  t106 = extract<39:32>(v2050)
  t107 = extract<31:24>(v2050)
  t108 = extract<23:16>(v2050)
  t109 = extract<15:8>(v2050)
  t110 = extract<63:56>(v2054)
  t111 = extract<55:48>(v2054)
  t112 = extract<47:40>(v2054)
  t113 = extract<39:32>(v2054)
  t114 = extract<31:24>(v2054)
  t115 = extract<23:16>(v2054)
  t116 = extract<15:8>(v2054)
  t117 = extract<63:56>(v2058)
  t118 = extract<55:48>(v2058)
  t119 = extract<47:40>(v2058)
  t120 = extract<39:32>(v2058)
  t121 = extract<31:24>(v2058)
  t122 = extract<23:16>(v2058)
  t123 = extract<15:8>(v2058)
  t124 = extract<63:56>(v2056)
  t125 = extract<55:48>(v2056)
  t126 = extract<47:40>(v2056)
  t127 = extract<39:32>(v2056)
  t128 = extract<31:24>(v2056)
  t129 = extract<23:16>(v2056)
  t130 = extract<15:8>(v2056)
  t131 = extract<63:56>(v2051)
  t132 = extract<55:48>(v2051)
  t133 = extract<47:40>(v2051)
  t134 = extract<39:32>(v2051)
  t135 = extract<31:24>(v2051)
  t136 = extract<23:16>(v2051)
  t137 = extract<15:8>(v2051)
  t138 = extract<63:56>(v2053)
  t139 = extract<55:48>(v2053)
  t140 = extract<47:40>(v2053)
  t141 = extract<39:32>(v2053)
  t142 = extract<31:24>(v2053)
  t143 = extract<23:16>(v2053)
  t144 = extract<15:8>(v2053)
  t145 = extract<63:56>(v2055)
  t146 = extract<55:48>(v2055)
  t147 = extract<47:40>(v2055)
  t148 = extract<39:32>(v2055)
  t149 = extract<31:24>(v2055)
  t150 = extract<23:16>(v2055)
  t151 = extract<15:8>(v2055)
  t152 = extract<63:56>(v2057)
  t153 = extract<55:48>(v2057)
  t154 = extract<47:40>(v2057)
  t155 = extract<39:32>(v2057)
  t156 = extract<31:24>(v2057)
  t157 = extract<23:16>(v2057)
  t158 = extract<15:8>(v2057)
  t159 = extract<63:56>(v2403)
  t160 = extract<55:48>(v2403)
  t161 = extract<47:40>(v2403)
  t162 = extract<39:32>(v2403)
  t163 = extract<31:24>(v2403)
  t164 = extract<23:16>(v2403)
  t165 = extract<15:8>(v2403)
  t166 = extract<63:56>(v2059)
  t167 = extract<55:48>(v2059)
  t168 = extract<47:40>(v2059)
  t169 = extract<39:32>(v2059)
  t170 = extract<31:24>(v2059)
  t171 = extract<23:16>(v2059)
  t172 = extract<15:8>(v2059)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2805)
  t181 = extract<55:48>(v2805)
  t182 = extract<47:40>(v2805)
  t183 = extract<39:32>(v2805)
  t184 = extract<31:24>(v2805)
  t185 = extract<23:16>(v2805)
  t186 = extract<15:8>(v2805)
  t187 = extract<63:56>(v2818)
  t188 = extract<55:48>(v2818)
  t189 = extract<47:40>(v2818)
  t190 = extract<39:32>(v2818)
  t191 = extract<31:24>(v2818)
  t192 = extract<23:16>(v2818)
  t193 = extract<15:8>(v2818)
  t194 = extract<63:56>(v2968)
  t195 = extract<55:48>(v2968)
  t196 = extract<47:40>(v2968)
  t197 = extract<39:32>(v2968)
  t198 = extract<31:24>(v2968)
  t199 = extract<23:16>(v2968)
  t200 = extract<15:8>(v2968)
  t201 = extract<63:56>(v2999)
  t202 = extract<55:48>(v2999)
  t203 = extract<47:40>(v2999)
  t204 = extract<39:32>(v2999)
  t205 = extract<31:24>(v2999)
  t206 = extract<23:16>(v2999)
  t207 = extract<15:8>(v2999)
  t208 = extract<63:56>(v3014)
  t209 = extract<55:48>(v3014)
  t210 = extract<47:40>(v3014)
  t211 = extract<39:32>(v3014)
  t212 = extract<31:24>(v3014)
  t213 = extract<23:16>(v3014)
  t214 = extract<15:8>(v3014)
  t215 = extract<63:56>(v3040)
  t216 = extract<55:48>(v3040)
  t217 = extract<47:40>(v3040)
  t218 = extract<39:32>(v3040)
  t219 = extract<31:24>(v3040)
  t220 = extract<23:16>(v3040)
  t221 = extract<15:8>(v3040)
  t222 = extract<63:56>(v3053)
  t223 = extract<55:48>(v3053)
  t224 = extract<47:40>(v3053)
  t225 = extract<39:32>(v3053)
  t226 = extract<31:24>(v3053)
  t227 = extract<23:16>(v3053)
  t228 = extract<15:8>(v3053)
  t229 = extract<63:56>(v3066)
  t230 = extract<55:48>(v3066)
  t231 = extract<47:40>(v3066)
  t232 = extract<39:32>(v3066)
  t233 = extract<31:24>(v3066)
  t234 = extract<23:16>(v3066)
  t235 = extract<15:8>(v3066)
  t236 = extract<63:56>(v3079)
  t237 = extract<55:48>(v3079)
  t238 = extract<47:40>(v3079)
  t239 = extract<39:32>(v3079)
  t240 = extract<31:24>(v3079)
  t241 = extract<23:16>(v3079)
  t242 = extract<15:8>(v3079)
  t243 = extract<63:56>(v3118)
  t244 = extract<55:48>(v3118)
  t245 = extract<47:40>(v3118)
  t246 = extract<39:32>(v3118)
  t247 = extract<31:24>(v3118)
  t248 = extract<23:16>(v3118)
  t249 = extract<15:8>(v3118)
  t250 = extract<63:56>(v4295)
  t251 = extract<55:48>(v4295)
  t252 = extract<47:40>(v4295)
  t253 = extract<39:32>(v4295)
  t254 = extract<31:24>(v4295)
  t255 = extract<23:16>(v4295)
  t256 = extract<15:8>(v4295)
  t257 = extract<63:56>(v5699)
  t258 = extract<55:48>(v5699)
  t259 = extract<47:40>(v5699)
  t260 = extract<39:32>(v5699)
  t261 = extract<31:24>(v5699)
  t262 = extract<23:16>(v5699)
  t263 = extract<15:8>(v5699)
  t264 = extract<63:56>(v6633)
  t265 = extract<55:48>(v6633)
  t266 = extract<47:40>(v6633)
  t267 = extract<39:32>(v6633)
  t268 = extract<31:24>(v6633)
  t269 = extract<23:16>(v6633)
  t270 = extract<15:8>(v6633)
  t271 = extract<63:56>(v6758)
  t272 = extract<55:48>(v6758)
  t273 = extract<47:40>(v6758)
  t274 = extract<39:32>(v6758)
  t275 = extract<31:24>(v6758)
  t276 = extract<23:16>(v6758)
  t277 = extract<15:8>(v6758)
  t278 = (0xdd0b023 | extract<31:0>(v6998))
  t279 = (v6980 - v6973)
  t280 = ((0xdd0b023 + extract<31:0>(v6998)) + zext<?>(v7017))
  t281 = (v6980 - v7032)
  t282 = (v7023 - (v7007 + zext<?>(v7041)))
  t283 = extract<63:56>(v6936)
  t284 = extract<55:48>(v6936)
  t285 = extract<47:40>(v6936)
  t286 = extract<39:32>(v6936)
  t287 = extract<31:24>(v6936)
  t288 = extract<23:16>(v6936)
  t289 = extract<15:8>(v6936)
  t290 = extract<63:56>(v7279)
  t291 = extract<55:48>(v7279)
  t292 = extract<47:40>(v7279)
  t293 = extract<39:32>(v7279)
  t294 = extract<31:24>(v7279)
  t295 = extract<23:16>(v7279)
  t296 = extract<15:8>(v7279)
  t297 = extract<63:56>(v7409)
  t298 = extract<55:48>(v7409)
  t299 = extract<47:40>(v7409)
  t300 = extract<39:32>(v7409)
  t301 = extract<31:24>(v7409)
  t302 = extract<23:16>(v7409)
  t303 = extract<15:8>(v7409)
  t304 = extract<63:56>(v7490)
  t305 = extract<55:48>(v7490)
  t306 = extract<47:40>(v7490)
  t307 = extract<39:32>(v7490)
  t308 = extract<31:24>(v7490)
  t309 = extract<23:16>(v7490)
  t310 = extract<15:8>(v7490)
  t311 = extract<63:56>(v7666)
  t312 = extract<55:48>(v7666)
  t313 = extract<47:40>(v7666)
  t314 = extract<39:32>(v7666)
  t315 = extract<31:24>(v7666)
  t316 = extract<23:16>(v7666)
  t317 = extract<15:8>(v7666)
  t318 = extract<63:56>(v7805)
  t319 = extract<55:48>(v7805)
  t320 = extract<47:40>(v7805)
  t321 = extract<39:32>(v7805)
  t322 = extract<31:24>(v7805)
  t323 = extract<23:16>(v7805)
  t324 = extract<15:8>(v7805)
  t325 = extract<63:56>(v7931)
  t326 = extract<55:48>(v7931)
  t327 = extract<47:40>(v7931)
  t328 = extract<39:32>(v7931)
  t329 = extract<31:24>(v7931)
  t330 = extract<23:16>(v7931)
  t331 = extract<15:8>(v7931)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141200f7f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142149736: mov rbp, rsp
    rbp = v2770;

    // 0x142149740: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14214974b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142149754: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14214975d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142149765: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142149781: mov rcx, r11
    rcx = v2844;

    // 0x1421497e1: mov r9, rsi
    r9 = v2833;

    // 0x1421497f0: imul rcx, rdx
    rcx = v2866;

    // 0x1421497f4: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142149800: mov rdx, rdi
    rdx = v2831;

    // 0x142149809: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142149815: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14214981d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14214982c: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142149838: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142149847: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142149856: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142149865: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14214988f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1421498b0: mov rcx, rdx
    rcx = v2981;

    // 0x1421498b3: mov r10, rdx
    r10 = v2981;

    // 0x142149961: mov rsi, r15
    rsi = v3335;

    // 0x142149967: mov rdx, rsi
    rdx = v3339;

    // 0x14214996a: mov r14, rsi
    r14 = v3339;

    // 0x14214999a: mov r10, rax
    r10 = v3392;

    // 0x14214999d: add rsi, rdx
    rsi = v3371;

    // 0x1421499c5: mov rdx, r14
    rdx = v3349;

    // 0x1421499ec: add rdx, rsi
    rdx = v3488;

    // 0x142149a1e: mov rdx, r14
    rdx = v3349;

    // 0x142149a45: add rdx, rsi
    rdx = v3581;

    // 0x142149a6a: mov r13, r9
    r13 = v2947;

    // 0x142149a6d: mov rdx, r14
    rdx = v3349;

    // 0x142149a70: mov rbx, r14
    rbx = v3349;

    // 0x142149a97: mov r9, r10
    r9 = v3403;

    // 0x142149aa2: add r14, rsi
    r14 = v3683;

    // 0x142149ab2: mov rdx, rbx
    rdx = v3642;

    // 0x142149ad9: add r10, rsi
    r10 = v3755;

    // 0x142149af4: mov rax, r15
    rax = v3335;

    // 0x142149b2c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3133;

    // 0x142149b30: mov rax, r8
    rax = v3905;

    // 0x142149b41: mov rcx, r8
    rcx = v3905;

    // 0x142149b5a: mov r15, r8
    r15 = v3905;

    // 0x142149b7b: mov rsi, r8
    rsi = v3905;

    // 0x142149b7e: xor rsi, r11
    rsi = v4007;

    // 0x142149b85: mov rcx, rsi
    rcx = v4018;

    // 0x142149b8c: mov rdi, rsi
    rdi = v4018;

    // 0x142149ba0: mov rdx, r8
    rdx = v3905;

    // 0x142149ba3: xor rdx, r9
    rdx = v4047;

    // 0x142149baa: mov rcx, rdx
    rcx = v4058;

    // 0x142149bb1: mov rax, rdx
    rax = v4058;

    // 0x142149be3: mov rdx, r8
    rdx = v3905;

    // 0x142149be6: mov r9, r8
    r9 = v3905;

    // 0x142149be9: xor rdx, rax
    rdx = v4125;

    // 0x142149bf0: mov rcx, rdx
    rcx = v4138;

    // 0x142149bf7: mov r8, rdx
    r8 = v4138;

    // 0x142149c22: mov r8, r9
    r8 = v4129;

    // 0x142149c25: xor r8, rdx
    r8 = v4194;

    // 0x142149c2c: mov rcx, r8
    rcx = v4205;

    // 0x142149c33: mov r11, r8
    r11 = v4205;

    // 0x142149c66: mov rax, qword ptr [rbp - 0xa0]
    rax = v3040;

    // 0x142149c81: mov r9, qword ptr [rbp - 0x50]
    r9 = v3886;

    // 0x142149c85: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3777;

    // 0x142149ca8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3848;

    // 0x142149cb0: add rax, rcx
    rax = v4345;

    // 0x142149cc0: mov r8, qword ptr [rbp - 0x48]
    r8 = v3808;

    // 0x142149cc4: mov rdx, r8
    rdx = v4406;

    // 0x142149cda: mov r11, qword ptr [rbp - 0x10]
    r11 = v3403;

    // 0x142149ce2: add rcx, rsi
    rcx = v4428;

    // 0x142149ce5: mov r15, qword ptr [rbp - 0x20]
    r15 = v2924;

    // 0x142149ced: add rdi, rax
    rdi = v4297;

    // 0x142149cf0: sub rcx, rax
    rcx = v4442;

    // 0x142149d00: mov r9, qword ptr [rbp - 0x78]
    r9 = v2905;

    // 0x142149d1d: mov rax, r8
    rax = v4406;

    // 0x142149d20: mov rbx, r8
    rbx = v4406;

    // 0x142149d33: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3012;

    // 0x142149d3a: mov rsi, rdi
    rsi = v4532;

    // 0x142149d3d: mov r8, qword ptr [rbp - 0x68]
    r8 = v3079;

    // 0x142149d41: sub rsi, r8
    rsi = t1;

    // 0x142149d44: add rcx, rsi
    rcx = t2;

    // 0x142149d51: add rax, rcx
    rax = t3;

    // 0x142149d58: add rax, rdx
    rax = v4556;

    // 0x142149d78: add rcx, rsi
    rcx = t4;

    // 0x142149d7f: mov rbx, r11
    rbx = v4436;

    // 0x142149d82: add rcx, rdx
    rcx = v4603;

    // 0x142149d89: sub rcx, rax
    rcx = v4617;

    // 0x142149d96: add rdx, rcx
    rdx = t5;

    // 0x142149d99: add rax, r8
    rax = v4536;

    // 0x142149da0: mov r11, r9
    r11 = v4482;

    // 0x142149db4: mov r14, qword ptr [rbp - 0x18]
    r14 = v3349;

    // 0x142149db8: mov rax, r14
    rax = v4672;

    // 0x142149dec: add rcx, rsi
    rcx = v4713;

    // 0x142149dfc: mov rax, r14
    rax = v4672;

    // 0x142149e16: add rdx, rsi
    rdx = v4766;

    // 0x142149e1d: sub rdx, rcx
    rdx = v4774;

    // 0x142149e34: add r8, rcx
    r8 = v4804;

    // 0x142149e3b: add r8, rsi
    r8 = v4812;

    // 0x142149e58: mov rcx, rdi
    rcx = v4532;

    // 0x142149e5f: sub rcx, r9
    rcx = v4851;

    // 0x142149e79: sub rdi, rsi
    rdi = v4889;

    // 0x142149e89: add rsi, r9
    rsi = v4661;

    // 0x142149e9a: mov rax, qword ptr [rbp - 0x28]
    rax = v3027;

    // 0x142149e9e: mov r10, rax
    r10 = v4933;

    // 0x142149ea1: xor r10, r9
    r10 = v4931;

    // 0x142149ea8: mov rcx, r10
    rcx = v4944;

    // 0x142149eaf: mov rdi, r10
    rdi = v4944;

    // 0x142149eb9: add rdx, rsi
    rdx = v4919;

    // 0x142149ecd: mov r10, rax
    r10 = v4933;

    // 0x142149ed0: xor r10, r9
    r10 = v4992;

    // 0x142149ed7: mov rcx, r10
    rcx = v5003;

    // 0x142149ede: mov rsi, r10
    rsi = v5003;

    // 0x142149ee5: shr rsi, cl
    rsi = v5018;

    // 0x142149f09: mov rbx, rax
    rbx = v4933;

    // 0x142149f0c: xor rbx, r10
    rbx = v5060;

    // 0x142149f13: mov rcx, rbx
    rcx = v5071;

    // 0x142149f1a: mov rdi, rbx
    rdi = v5071;

    // 0x142149f38: mov rbx, rax
    rbx = v4933;

    // 0x142149f3b: xor rbx, r10
    rbx = v5118;

    // 0x142149f42: mov rcx, rbx
    rcx = v5129;

    // 0x142149f49: mov r14, rbx
    r14 = v5129;

    // 0x142149f8a: xor rax, r10
    rax = v5210;

    // 0x142149f91: mov rcx, rax
    rcx = v5219;

    // 0x142149f98: mov rbx, rax
    rbx = v5219;

    // 0x142149fbf: mov r14, rsi
    r14 = v5283;

    // 0x142149fcc: mov rax, qword ptr [rbp - 0x30]
    rax = v2999;

    // 0x142149fd0: mov rbx, rax
    rbx = v5289;

    // 0x142149fd3: xor rbx, r10
    rbx = t6;

    // 0x142149fd6: imul rbx, r10
    rbx = t7;

    // 0x142149fda: mov rcx, rbx
    rcx = v5300;

    // 0x142149fdd: shr rcx, 0x3c
    rcx = t8;

    // 0x142149fe1: mov rsi, rbx
    rsi = v5300;

    // 0x142149fe4: shr rsi, 0x20
    rsi = t9;

    // 0x142149fe8: shr rsi, cl
    rsi = t10;

    // 0x14214a000: xor rsi, rbx
    rsi = t11;

    // 0x14214a003: imul rsi, r10
    rsi = t12;

    // 0x14214a011: mov rdi, rax
    rdi = v5289;

    // 0x14214a014: mov rbx, rax
    rbx = v5289;

    // 0x14214a017: xor rdi, rdx
    rdi = t13;

    // 0x14214a01a: imul rdi, rdx
    rdi = t14;

    // 0x14214a01e: mov rcx, rdi
    rcx = v5384;

    // 0x14214a021: shr rcx, 0x3c
    rcx = t15;

    // 0x14214a025: mov rax, rdi
    rax = v5384;

    // 0x14214a028: shr rax, 0x20
    rax = t16;

    // 0x14214a02c: shr rax, cl
    rax = t17;

    // 0x14214a02f: xor rax, rdi
    rax = t18;

    // 0x14214a032: imul rax, rdx
    rax = t19;

    // 0x14214a036: xor rax, rsi
    rax = t20;

    // 0x14214a043: mov rdi, rbx
    rdi = v5375;

    // 0x14214a046: xor rdi, rdx
    rdi = t21;

    // 0x14214a049: imul rdi, rdx
    rdi = t22;

    // 0x14214a04d: mov rcx, rdi
    rcx = v5442;

    // 0x14214a050: shr rcx, 0x3c
    rcx = t23;

    // 0x14214a054: mov r10, rdi
    r10 = v5442;

    // 0x14214a057: shr r10, 0x20
    r10 = t24;

    // 0x14214a05b: shr r10, cl
    r10 = t25;

    // 0x14214a068: xor rcx, rax
    rcx = t26;

    // 0x14214a06b: xor r10, rdi
    r10 = t27;

    // 0x14214a06e: imul r10, rdx
    r10 = t28;

    // 0x14214a072: xor r10, rsi
    r10 = t29;

    // 0x14214a07f: xor rax, r10
    rax = t30;

    // 0x14214a082: or rax, rcx
    rax = t31;

    // 0x14214a08f: mov rdi, rbx
    rdi = v5375;

    // 0x14214a092: xor rdi, rdx
    rdi = t32;

    // 0x14214a095: imul rdi, rdx
    rdi = t33;

    // 0x14214a099: mov rcx, rdi
    rcx = v5525;

    // 0x14214a09c: shr rcx, 0x3c
    rcx = t34;

    // 0x14214a0a0: mov r10, rdi
    r10 = v5525;

    // 0x14214a0a3: shr r10, 0x20
    r10 = t35;

    // 0x14214a0a7: shr r10, cl
    r10 = t36;

    // 0x14214a0aa: xor r10, rdi
    r10 = t37;

    // 0x14214a0ad: imul r10, rdx
    r10 = t38;

    // 0x14214a0b1: xor r10, rsi
    r10 = t39;

    // 0x14214a0be: xor rcx, r10
    rcx = t40;

    // 0x14214a0c5: mov r14, r13
    r14 = v3638;

    // 0x14214a0e0: sub rdx, r9
    rdx = v5618;

    // 0x14214a0ea: or rcx, rax
    rcx = t41;

    // 0x14214a0ed: sete r8b
    r8 = t42;

    // 0x14214a0fb: mov rdi, rbx
    rdi = v5375;

    // 0x14214a0fe: xor rdi, rax
    rdi = t43;

    // 0x14214a101: imul rdi, rax
    rdi = t44;

    // 0x14214a105: mov rcx, rdi
    rcx = v5659;

    // 0x14214a108: shr rcx, 0x3c
    rcx = t45;

    // 0x14214a10c: mov r10, rdi
    r10 = v5659;

    // 0x14214a10f: shr r10, 0x20
    r10 = t46;

    // 0x14214a113: shr r10, cl
    r10 = t47;

    // 0x14214a116: xor r10, rdi
    r10 = t48;

    // 0x14214a119: imul r10, rax
    r10 = t49;

    // 0x14214a11d: xor r10, rsi
    r10 = t50;

    // 0x14214a127: add rdx, r9
    rdx = v5581;

    // 0x14214a12a: mov rcx, r10
    rcx = v5699;

    // 0x14214a12d: sub rcx, rdx
    rcx = v5725;

    // 0x14214a13a: add rax, rcx
    rax = t51;

    // 0x14214a13d: mov rcx, r15
    rcx = v4450;

    // 0x14214a14e: add rax, rdx
    rax = v5717;

    // 0x14214a15b: mov r10, qword ptr [rbp - 0x38]
    r10 = v4488;

    // 0x14214a15f: mov rdi, r10
    rdi = v5786;

    // 0x14214a169: mov rcx, rdi
    rcx = v5797;

    // 0x14214a170: mov rsi, rdi
    rsi = v5797;

    // 0x14214a184: mov rbx, r10
    rbx = v5786;

    // 0x14214a18e: mov rcx, rbx
    rcx = v5837;

    // 0x14214a195: mov r15, rbx
    r15 = v5837;

    // 0x14214a1bf: mov r8, r13
    r8 = v5901;

    // 0x14214a1c2: sub r8, rax
    r8 = v5903;

    // 0x14214a1dd: sub r9, r14
    r9 = v5928;

    // 0x14214a209: mov r15, r10
    r15 = v5786;

    // 0x14214a20c: mov rdx, r10
    rdx = v5786;

    // 0x14214a216: mov rcx, r15
    rcx = v5988;

    // 0x14214a21d: mov r12, r15
    r12 = v5988;

    // 0x14214a253: mov r15, r10
    r15 = v5786;

    // 0x14214a25d: mov rcx, r15
    rcx = v6068;

    // 0x14214a264: mov r12, r15
    r12 = v6068;

    // 0x14214a2ae: mov rcx, rdx
    rcx = v6158;

    // 0x14214a2b5: mov r12, rdx
    r12 = v6158;

    // 0x14214a2c9: sub r12, rax
    r12 = v6198;

    // 0x14214a2cc: sub r12, r8
    r12 = v6205;

    // 0x14214a2cf: sub r12, r9
    r12 = v6213;

    // 0x14214a2e3: mov r15, r10
    r15 = v6142;

    // 0x14214a2ea: add r14, r9
    r14 = v5951;

    // 0x14214a2ed: add r14, rcx
    r14 = v6239;

    // 0x14214a2f0: sub r13, r14
    r13 = v5901;

    // 0x14214a2f3: add rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x14214a2fa: add rax, r8
    rax = v6280;

    // 0x14214a2fd: add rax, r9
    rax = v6288;

    // 0x14214a300: add rax, rcx
    rax = v6296;

    // 0x14214a310: mov rax, qword ptr [rbp - 0x10]
    rax = v3403;

    // 0x14214a31e: mov r12, rax
    r12 = v6331;

    // 0x14214a325: add rcx, r13
    rcx = v6314;

    // 0x14214a328: mov rax, rcx
    rax = v6350;

    // 0x14214a332: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2968;

    // 0x14214a339: mov r10, rbx
    r10 = v6371;

    // 0x14214a33c: neg r10
    r10 = t52;

    // 0x14214a349: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2805;

    // 0x14214a34d: imul rsi, rdx
    rsi = t53;

    // 0x14214a351: sub rdx, rbx
    rdx = t54;

    // 0x14214a354: mov r11, rbx
    r11 = v6371;

    // 0x14214a357: mov r13, qword ptr [rbp - 0x70]
    r13 = v3638;

    // 0x14214a364: mov r9, qword ptr [rbp - 0x38]
    r9 = v4488;

    // 0x14214a368: mov r8, r9
    r8 = v6420;

    // 0x14214a36e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5342;

    // 0x14214a376: mov r14, r10
    r14 = v6375;

    // 0x14214a379: sub r14, rdi
    r14 = v6437;

    // 0x14214a37c: add r8, r14
    r8 = t55;

    // 0x14214a38b: add rsi, r14
    rsi = t56;

    // 0x14214a38e: add r9, r14
    r9 = t57;

    // 0x14214a391: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5600;

    // 0x14214a399: add rdi, r8
    rdi = v6497;

    // 0x14214a39c: sub rsi, r8
    rsi = v6479;

    // 0x14214a39f: sub r9, r8
    r9 = v6487;

    // 0x14214a3a2: sub rdx, rdi
    rdx = v6391;

    // 0x14214a3a5: lea rcx, [rdi + r11]
    rcx = v6399;

    // 0x14214a3a9: mov r8, qword ptr [rbp - 0x18]
    r8 = v5888;

    // 0x14214a3ad: mov r11, r8
    r11 = v6535;

    // 0x14214a3b0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5747;

    // 0x14214a3b4: or r11, rdi
    r11 = v6539;

    // 0x14214a3c2: add rcx, rsi
    rcx = v6533;

    // 0x14214a3c5: sub r9, rsi
    r9 = v6517;

    // 0x14214a3c8: sub rdx, rsi
    rdx = v6525;

    // 0x14214a3cb: mov r14, qword ptr [rbp - 0x20]
    r14 = v5938;

    // 0x14214a3d3: add rcx, r9
    rcx = v6563;

    // 0x14214a3d6: sub rdx, r9
    rdx = v6579;

    // 0x14214a3d9: or r15, r12
    r15 = v6337;

    // 0x14214a3e0: mov r12, r15
    r12 = v6609;

    // 0x14214a3e7: add rdx, rcx
    rdx = v6593;

    // 0x14214a3ea: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2673;

    // 0x14214a403: mov rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x14214a407: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3066;

    // 0x14214a40e: sub rax, rcx
    rax = t58;

    // 0x14214a41c: or r11, rdi
    r11 = v6699;

    // 0x14214a422: mov rsi, r8
    rsi = v6535;

    // 0x14214a435: or r15, r12
    r15 = v6740;

    // 0x14214a438: imul rax, r15
    rax = v6682;

    // 0x14214a43c: add rax, rcx
    rax = t59;

    // 0x14214a451: mov r12, qword ptr [rbp - 0x80]
    r12 = v3133;

    // 0x14214a459: mov rax, qword ptr [rbp - 0x88]
    rax = v2968;

    // 0x14214a460: sub r12, rax
    r12 = t60;

    // 0x14214a463: or rdi, rbx
    rdi = v6495;

    // 0x14214a46a: sub r10, rdi
    r10 = v6375;

    // 0x14214a46d: add r10, r8
    r10 = v6808;

    // 0x14214a474: lea r8, [rdi + rax]
    r8 = v6787;

    // 0x14214a478: add rdi, r10
    rdi = v6824;

    // 0x14214a47e: mov r12, rdi
    r12 = v6838;

    // 0x14214a481: sub r12, rax
    r12 = t60;

    // 0x14214a484: add r12, qword ptr [rbp - 0x98]
    r12 = t61;

    // 0x14214a48b: add r12, qword ptr [rbp - 0xd0]
    r12 = t62;

    // 0x14214a492: imul rdx, rax
    rdx = t63;

    // 0x14214a496: add r10, r8
    r10 = v6828;

    // 0x14214a49d: sub rdi, r12
    rdi = v6838;

    // 0x14214a4a0: add r10, r12
    r10 = v6876;

    // 0x14214a4a3: add rdx, rdi
    rdx = v6872;

    // 0x14214a4ab: sub rdx, rdi
    rdx = v6904;

    // 0x14214a4ae: add r10, rdi
    r10 = v6896;

    // 0x14214a4b6: add r10, rdx
    r10 = v6924;

    // 0x14214a4b9: mov r9, qword ptr [rbp - 0x38]
    r9 = v4488;

    // 0x14214a4bd: mov rdx, r9
    rdx = v6944;

    // 0x14214a4c0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3079;

    // 0x14214a4c4: or rdx, rcx
    rdx = t64;

    // 0x14214a4c7: lea rdi, [r9 + rcx]
    rdi = t65;

    // 0x14214a4cb: mov r12, rdi
    r12 = v6957;

    // 0x14214a4ce: sub rdi, rdx
    rdi = t66;

    // 0x14214a4d1: mov rdx, rcx
    rdx = v6948;

    // 0x14214a4de: and rdx, rsi
    rdx = t67;

    // 0x14214a4e1: and r12, rsi
    r12 = t68;

    // 0x14214a4e4: mov r8, r9
    r8 = v6944;

    // 0x14214a4eb: mov rax, rcx
    rax = v6948;

    // 0x14214a4ee: shr rax, 0x23
    rax = t69;

    // 0x14214a4f5: or ecx, eax
    rcx = t70;

    // 0x14214a4fa: adc r8d, eax
    r8 = t71;

    // 0x14214a4fd: and rdi, rsi
    rdi = t72;

    // 0x14214a503: sbb r8d, ecx
    r8 = t73;

    // 0x14214a506: shl r8, 0x23
    r8 = t74;

    // 0x14214a50a: or r8, rdi
    r8 = t75;

    // 0x14214a50d: mov rax, r8
    rax = v7063;

    // 0x14214a510: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3014;

    // 0x14214a517: sub rax, rsi
    rax = t76;

    // 0x14214a528: imul rdx, rsi
    rdx = t77;

    // 0x14214a52c: sub rdx, rax
    rdx = v7088;

    // 0x14214a537: add rdx, rax
    rdx = v7082;

    // 0x14214a53a: mov rax, r9
    rax = v6944;

    // 0x14214a577: lea rax, [rdx + rsi]
    rax = v7072;

    // 0x14214a57e: mov rcx, rdx
    rcx = v7212;

    // 0x14214a581: sub rcx, rsi
    rcx = t78;

    // 0x14214a58b: add rdi, rcx
    rdi = t79;

    // 0x14214a58e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5938;

    // 0x14214a596: add rax, rdi
    rax = v7210;

    // 0x14214a599: sub rdx, rdi
    rdx = v7212;

    // 0x14214a5a1: add rdx, rax
    rdx = v7259;

    // 0x14214a5ab: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5747;

    // 0x14214a5af: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3040;

    // 0x14214a5c8: add rax, rdi
    rax = v7300;

    // 0x14214a5d5: imul rdx, rdi
    rdx = t80;

    // 0x14214a5e7: add rdx, rdi
    rdx = v7322;

    // 0x14214a5ea: mov r9, qword ptr [rbp - 0x18]
    r9 = v5888;

    // 0x14214a5ee: mov rcx, r9
    rcx = v7340;

    // 0x14214a5f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6142;

    // 0x14214a5f9: mov r10, rsi
    r10 = v7348;

    // 0x14214a5fc: or r10, rbx
    r10 = v7253;

    // 0x14214a5ff: sub rdi, rcx
    rdi = v7328;

    // 0x14214a606: add rax, rcx
    rax = v7312;

    // 0x14214a609: sub rdx, rcx
    rdx = v7332;

    // 0x14214a60c: add rax, rdi
    rax = v7371;

    // 0x14214a60f: sub rdx, rdi
    rdx = v7379;

    // 0x14214a612: mov r14, qword ptr [rbp - 0x10]
    r14 = v6331;

    // 0x14214a61a: add rdx, rax
    rdx = v7387;

    // 0x14214a62a: mov al, byte ptr [rbp - 4]
    rax = t81;

    // 0x14214a62d: or al, byte ptr [rbp - 1]
    rax = t81;

    // 0x14214a630: mov dl, byte ptr [rbp - 2]
    rdx = t82;

    // 0x14214a633: or dl, byte ptr [rbp - 3]
    rdx = t82;

    // 0x14214a636: or dl, al
    rdx = t82;

    // 0x14214a63f: or rcx, r14
    rcx = v7403;

    // 0x14214a64c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3053;

    // 0x14214a653: imul rdx, rax
    rdx = t83;

    // 0x14214a65b: add rdx, rax
    rdx = v7480;

    // 0x14214a66f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3079;

    // 0x14214a673: imul rcx, rdx
    rcx = t84;

    // 0x14214a677: sub rdx, r8
    rdx = t85;

    // 0x14214a67a: imul r11, rdx
    r11 = v7517;

    // 0x14214a67e: add r8, r11
    r8 = t86;

    // 0x14214a681: sub rcx, r8
    rcx = t87;

    // 0x14214a688: add r8, rcx
    r8 = v7529;

    // 0x14214a695: mov r9, qword ptr [rbp - 0x70]
    r9 = v3638;

    // 0x14214a69c: sub rdi, r8
    rdi = t88;

    // 0x14214a6a9: add r10, rdi
    r10 = t89;

    // 0x14214a6ac: add rcx, r11
    rcx = v7525;

    // 0x14214a6af: sub rdx, rcx
    rdx = t90;

    // 0x14214a6b6: sub rdx, r10
    rdx = v7594;

    // 0x14214a6b9: lea rcx, [r8 + r10]
    rcx = v7549;

    // 0x14214a6bd: neg r8
    r8 = t91;

    // 0x14214a6c0: sub r8, r10
    r8 = v7616;

    // 0x14214a6c7: add rcx, rdx
    rcx = v7614;

    // 0x14214a6ca: sub r8, rdx
    r8 = v7624;

    // 0x14214a6d7: add rdx, r8
    rdx = t92;

    // 0x14214a6de: add rdx, rcx
    rdx = v7636;

    // 0x14214a6e8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3105;

    // 0x14214a6ef: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3211;

    // 0x14214a6f6: sub r8, rsi
    r8 = v7687;

    // 0x14214a6f9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3092;

    // 0x14214a700: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3232;

    // 0x14214a707: sbb rdx, rcx
    rdx = v7699;

    // 0x14214a70a: mov rax, qword ptr [rbp - 0x78]
    rax = v2905;

    // 0x14214a714: or rax, r14
    rax = v7403;

    // 0x14214a71b: mov rdi, rdx
    rdi = v7732;

    // 0x14214a721: add rdx, rdi
    rdx = v7736;

    // 0x14214a724: add rax, rsi
    rax = v7685;

    // 0x14214a738: mov rax, qword ptr [rbp - 0x110]
    rax = v3118;

    // 0x14214a73f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4661;

    // 0x14214a743: sub rax, rcx
    rax = v7789;

    // 0x14214a746: imul rax, r15
    rax = v7793;

    // 0x14214a74a: add rax, rcx
    rax = v7801;

    // 0x14214a75e: mov r11, qword ptr [rbp - 0x48]
    r11 = v5342;

    // 0x14214a770: add rcx, rax
    rcx = v7832;

    // 0x14214a778: sub rax, rcx
    rax = v7828;

    // 0x14214a785: add rdx, rax
    rdx = v7854;

    // 0x14214a78d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2792;

    // 0x14214a794: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5699;

    // 0x14214a79b: add rsi, r10
    rsi = t93;

    // 0x14214a7a8: sub rdi, rsi
    rdi = t94;

    // 0x14214a7ab: mov rbx, rsi
    rbx = v7872;

    // 0x14214a7ae: sub rax, rdx
    rax = v7846;

    // 0x14214a7bb: lea rsi, [rax + r8]
    rsi = v7900;

    // 0x14214a7bf: mov r9, qword ptr [rbp - 0x18]
    r9 = v5888;

    // 0x14214a7c7: or r9, r14
    r9 = v7403;

    // 0x14214a7d8: add rdi, rbx
    rdi = t95;

    // 0x14214a7db: add rdi, r9
    rdi = v7923;

    // 0x14214a807: sub rax, rsi
    rax = v7892;

    // 0x14214a814: add r9, rax
    r9 = v7985;

    // 0x14214a81c: sub rax, r9
    rax = v7977;

    // 0x14214a829: add r10, rax
    r10 = v8007;

    // 0x14214a831: sub rax, r10
    rax = v7999;

    // 0x14214a834: add rax, r8
    rax = v7900;

    // 0x14214a83b: add rdi, qword ptr [rbp - 0x90]
    rdi = v3012;

    // 0x14214a842: add rdi, rcx
    rdi = v8041;

    // 0x14214a845: add rdi, rdx
    rdi = v8049;

    // 0x14214a848: add rdi, rsi
    rdi = v8057;

    // 0x14214a84b: add rdi, r9
    rdi = v8065;

    // 0x14214a84e: add rdi, r10
    rdi = v8073;

    // 0x14214a851: add rdi, rax
    rdi = v8081;

    // 0x14214a868: mov r12, r13
    r12 = v6641;

    // 0x14214a872: pop rbp
    rbp = v2057;

    // 0x14045df1a: mov rsp, r12
    rsp = v8115;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6633;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6758;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6936;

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
    r9 = v7279;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7409;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7490;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7666;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7805;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045df2a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t96;
    *(uint8_t*)0x7fff001fee4e = t97;
    *(uint8_t*)0x7fff001fee4d = t98;
    *(uint8_t*)0x7fff001fee4c = t99;
    *(uint8_t*)0x7fff001fee4b = t100;
    *(uint8_t*)0x7fff001fee4a = t101;
    *(uint8_t*)0x7fff001fee49 = t102;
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
    *(uint8_t*)0x7fff001fee77 = t103;
    *(uint8_t*)0x7fff001fee76 = t104;
    *(uint8_t*)0x7fff001fee75 = t105;
    *(uint8_t*)0x7fff001fee74 = t106;
    *(uint8_t*)0x7fff001fee73 = t107;
    *(uint8_t*)0x7fff001fee72 = t108;
    *(uint8_t*)0x7fff001fee71 = t109;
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
    *(uint8_t*)0x7fff001fee97 = t110;
    *(uint8_t*)0x7fff001fee96 = t111;
    *(uint8_t*)0x7fff001fee95 = t112;
    *(uint8_t*)0x7fff001fee94 = t113;
    *(uint8_t*)0x7fff001fee93 = t114;
    *(uint8_t*)0x7fff001fee92 = t115;
    *(uint8_t*)0x7fff001fee91 = t116;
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
    *(uint8_t*)0x7fff001feecf = t117;
    *(uint8_t*)0x7fff001feece = t118;
    *(uint8_t*)0x7fff001feecd = t119;
    *(uint8_t*)0x7fff001feecc = t120;
    *(uint8_t*)0x7fff001feecb = t121;
    *(uint8_t*)0x7fff001feeca = t122;
    *(uint8_t*)0x7fff001feec9 = t123;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t124;
    *(uint8_t*)0x7fff001fee26 = t125;
    *(uint8_t*)0x7fff001fee25 = t126;
    *(uint8_t*)0x7fff001fee24 = t127;
    *(uint8_t*)0x7fff001fee23 = t128;
    *(uint8_t*)0x7fff001fee22 = t129;
    *(uint8_t*)0x7fff001fee21 = t130;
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
    *(uint8_t*)0x7fff001fef2f = t131;
    *(uint8_t*)0x7fff001fef2e = t132;
    *(uint8_t*)0x7fff001fef2d = t133;
    *(uint8_t*)0x7fff001fef2c = t134;
    *(uint8_t*)0x7fff001fef2b = t135;
    *(uint8_t*)0x7fff001fef2a = t136;
    *(uint8_t*)0x7fff001fef29 = t137;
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
    *(uint8_t*)0x7fff001fef3f = t138;
    *(uint8_t*)0x7fff001fef3e = t139;
    *(uint8_t*)0x7fff001fef3d = t140;
    *(uint8_t*)0x7fff001fef3c = t141;
    *(uint8_t*)0x7fff001fef3b = t142;
    *(uint8_t*)0x7fff001fef3a = t143;
    *(uint8_t*)0x7fff001fef39 = t144;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t145;
    *(uint8_t*)0x7fff001fef46 = t146;
    *(uint8_t*)0x7fff001fef45 = t147;
    *(uint8_t*)0x7fff001fef44 = t148;
    *(uint8_t*)0x7fff001fef43 = t149;
    *(uint8_t*)0x7fff001fef42 = t150;
    *(uint8_t*)0x7fff001fef41 = t151;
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
    *(uint8_t*)0x7fff001fef67 = t152;
    *(uint8_t*)0x7fff001fef66 = t153;
    *(uint8_t*)0x7fff001fef65 = t154;
    *(uint8_t*)0x7fff001fef64 = t155;
    *(uint8_t*)0x7fff001fef63 = t156;
    *(uint8_t*)0x7fff001fef62 = t157;
    *(uint8_t*)0x7fff001fef61 = t158;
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
    *(uint8_t*)0x7fff001fef97 = t159;
    *(uint8_t*)0x7fff001fef96 = t160;
    *(uint8_t*)0x7fff001fef95 = t161;
    *(uint8_t*)0x7fff001fef94 = t162;
    *(uint8_t*)0x7fff001fef93 = t163;
    *(uint8_t*)0x7fff001fef92 = t164;
    *(uint8_t*)0x7fff001fef91 = t165;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t166;
    *(uint8_t*)0x7fff001fef9e = t167;
    *(uint8_t*)0x7fff001fef9d = t168;
    *(uint8_t*)0x7fff001fef9c = t169;
    *(uint8_t*)0x7fff001fef9b = t170;
    *(uint8_t*)0x7fff001fef9a = t171;
    *(uint8_t*)0x7fff001fef99 = t172;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t173;
    *(uint8_t*)0x7fff001fefb6 = t174;
    *(uint8_t*)0x7fff001fefb5 = t175;
    *(uint8_t*)0x7fff001fefb4 = t176;
    *(uint8_t*)0x7fff001fefb3 = t177;
    *(uint8_t*)0x7fff001fefb2 = t178;
    *(uint8_t*)0x7fff001fefb1 = t179;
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

    // 0x14038d821: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141200f90: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141200fa1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142149735: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142149744: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x5e;
    *(uint8_t*)0x7fff001fed8e = 0xca;
    *(uint8_t*)0x7fff001fed8d = 0x6c;
    *(uint8_t*)0x7fff001fed8c = 0x21;
    *(uint8_t*)0x7fff001fed8b = 0x49;
    *(uint8_t*)0x7fff001fed8a = 0x41;
    *(uint8_t*)0x7fff001fed89 = 0xf4;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x142149750: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t180;
    *(uint8_t*)0x7fff001fedde = t181;
    *(uint8_t*)0x7fff001feddd = t182;
    *(uint8_t*)0x7fff001feddc = t183;
    *(uint8_t*)0x7fff001feddb = t184;
    *(uint8_t*)0x7fff001fedda = t185;
    *(uint8_t*)0x7fff001fedd9 = t186;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x142149759: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t187;
    *(uint8_t*)0x7fff001fedd6 = t188;
    *(uint8_t*)0x7fff001fedd5 = t189;
    *(uint8_t*)0x7fff001fedd4 = t190;
    *(uint8_t*)0x7fff001fedd3 = t191;
    *(uint8_t*)0x7fff001fedd2 = t192;
    *(uint8_t*)0x7fff001fedd1 = t193;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x1421497a1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9cd58d1e422de057;

    // 0x1421497a4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421497b5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9cd58d1e422de058;

    // 0x1421497c9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfe0342c347c20926;

    // 0x1421497d0: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2924;

    // 0x1421497de: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfe0342c347c20925;

    // 0x1421497e7: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1421497f9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t194;
    *(uint8_t*)0x7fff001fedae = t195;
    *(uint8_t*)0x7fff001fedad = t196;
    *(uint8_t*)0x7fff001fedac = t197;
    *(uint8_t*)0x7fff001fedab = t198;
    *(uint8_t*)0x7fff001fedaa = t199;
    *(uint8_t*)0x7fff001feda9 = t200;
    *(uint64_t*)0x7fff001feda8 = v2968;

    // 0x142149811: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t201;
    *(uint8_t*)0x7fff001fee06 = t202;
    *(uint8_t*)0x7fff001fee05 = t203;
    *(uint8_t*)0x7fff001fee04 = t204;
    *(uint8_t*)0x7fff001fee03 = t205;
    *(uint8_t*)0x7fff001fee02 = t206;
    *(uint8_t*)0x7fff001fee01 = t207;
    *(uint64_t*)0x7fff001fee00 = v2999;

    // 0x142149825: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t208;
    *(uint8_t*)0x7fff001fed56 = t209;
    *(uint8_t*)0x7fff001fed55 = t210;
    *(uint8_t*)0x7fff001fed54 = t211;
    *(uint8_t*)0x7fff001fed53 = t212;
    *(uint8_t*)0x7fff001fed52 = t213;
    *(uint8_t*)0x7fff001fed51 = t214;
    *(uint64_t*)0x7fff001fed50 = v3014;

    // 0x142149834: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3027;

    // 0x142149840: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t215;
    *(uint8_t*)0x7fff001fed96 = t216;
    *(uint8_t*)0x7fff001fed95 = t217;
    *(uint8_t*)0x7fff001fed94 = t218;
    *(uint8_t*)0x7fff001fed93 = t219;
    *(uint8_t*)0x7fff001fed92 = t220;
    *(uint8_t*)0x7fff001fed91 = t221;
    *(uint64_t*)0x7fff001fed90 = v3040;

    // 0x14214984f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t222;
    *(uint8_t*)0x7fff001fed4e = t223;
    *(uint8_t*)0x7fff001fed4d = t224;
    *(uint8_t*)0x7fff001fed4c = t225;
    *(uint8_t*)0x7fff001fed4b = t226;
    *(uint8_t*)0x7fff001fed4a = t227;
    *(uint8_t*)0x7fff001fed49 = t228;
    *(uint64_t*)0x7fff001fed48 = v3053;

    // 0x14214985e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t229;
    *(uint8_t*)0x7fff001fed5e = t230;
    *(uint8_t*)0x7fff001fed5d = t231;
    *(uint8_t*)0x7fff001fed5c = t232;
    *(uint8_t*)0x7fff001fed5b = t233;
    *(uint8_t*)0x7fff001fed5a = t234;
    *(uint8_t*)0x7fff001fed59 = t235;
    *(uint64_t*)0x7fff001fed58 = v3066;

    // 0x14214986d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t236;
    *(uint8_t*)0x7fff001fedce = t237;
    *(uint8_t*)0x7fff001fedcd = t238;
    *(uint8_t*)0x7fff001fedcc = t239;
    *(uint8_t*)0x7fff001fedcb = t240;
    *(uint8_t*)0x7fff001fedca = t241;
    *(uint8_t*)0x7fff001fedc9 = t242;
    *(uint64_t*)0x7fff001fedc8 = v3079;

    // 0x142149879: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3092;

    // 0x142149888: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3105;

    // 0x142149897: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t243;
    *(uint8_t*)0x7fff001fed26 = t244;
    *(uint8_t*)0x7fff001fed25 = t245;
    *(uint8_t*)0x7fff001fed24 = t246;
    *(uint8_t*)0x7fff001fed23 = t247;
    *(uint8_t*)0x7fff001fed22 = t248;
    *(uint8_t*)0x7fff001fed21 = t249;
    *(uint64_t*)0x7fff001fed20 = v3118;

    // 0x1421498ac: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3133;

    // 0x1421498b6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2981;

    // 0x1421498fb: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0x85;
    *(uint8_t*)0x7fff001fed45 = 0x81;
    *(uint8_t*)0x7fff001fed44 = 0x19;
    *(uint8_t*)0x7fff001fed43 = 0xc;
    *(uint8_t*)0x7fff001fed42 = 0xd9;
    *(uint8_t*)0x7fff001fed41 = 0x5e;
    *(uint64_t*)0x7fff001fed40 = v3211;

    // 0x14214990b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3232;

    // 0x14214998a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x90;
    *(uint8_t*)0x7fff001fed66 = 0x8a;
    *(uint8_t*)0x7fff001fed65 = 0x7e;
    *(uint8_t*)0x7fff001fed64 = 0xe8;
    *(uint8_t*)0x7fff001fed63 = 0xd8;
    *(uint8_t*)0x7fff001fed62 = 0xe4;
    *(uint8_t*)0x7fff001fed61 = 0xa7;
    *(uint64_t*)0x7fff001fed60 = v3371;

    // 0x142149a0d: mov qword ptr [rdx + r11], rsi
    *(uint64_t*)0x7fff001fed10 = v3519;

    // 0x142149a59: mov dword ptr [rdx + r11], eax
    *(uint32_t*)0x7fff001fed10 = 0x9912a038;

    // 0x142149a73: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3349;

    // 0x142149a9a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3403;

    // 0x142149ae9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3777;

    // 0x142149aed: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3012;

    // 0x142149afa: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3808;

    // 0x142149b01: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x142149b15: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3848;

    // 0x142149b19: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2905;

    // 0x142149b28: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3886;

    // 0x142149b4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3929;

    // 0x142149c5d: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0xc2;

    // 0x142149c74: mov qword ptr [r14 + rdi], rax
    *(uint8_t*)0x7fff001fed17 = t250;
    *(uint8_t*)0x7fff001fed16 = t251;
    *(uint8_t*)0x7fff001fed15 = t252;
    *(uint8_t*)0x7fff001fed14 = t253;
    *(uint8_t*)0x7fff001fed13 = t254;
    *(uint8_t*)0x7fff001fed12 = t255;
    *(uint8_t*)0x7fff001fed11 = t256;
    *(uint64_t*)0x7fff001fed10 = v4295;

    // 0x142149c78: movdqu xmmword ptr [r10 + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x6e;
    *(uint8_t*)0x7fff001fed16 = 0x85;
    *(uint8_t*)0x7fff001fed15 = 0x81;
    *(uint8_t*)0x7fff001fed14 = 0x19;
    *(uint8_t*)0x7fff001fed13 = 0xc;
    *(uint8_t*)0x7fff001fed12 = 0xd9;
    *(uint8_t*)0x7fff001fed11 = 0x5e;
    *(uint128_t*)0x7fff001fed10 = 0x6e8581190cd95e18;

    // 0x142149d0c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x6e;
    *(uint8_t*)0x7fff001fedfe = 0x85;
    *(uint8_t*)0x7fff001fedfd = 0x81;
    *(uint8_t*)0x7fff001fedfc = 0x19;
    *(uint8_t*)0x7fff001fedfb = 0xc;
    *(uint8_t*)0x7fff001fedfa = 0xd9;
    *(uint8_t*)0x7fff001fedf9 = 0x5e;
    *(uint64_t*)0x7fff001fedf8 = v4488;

    // 0x142149e5b: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4661;

    // 0x142149fb8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe975068371bd098;

    // 0x142149ff5: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4973;

    // 0x142149ffc: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5342;

    // 0x14214a0c8: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x7d;
    *(uint8_t*)0x7fff001fedc6 = 0xef;
    *(uint8_t*)0x7fff001fedc5 = 0xe3;
    *(uint8_t*)0x7fff001fedc4 = 0x57;
    *(uint8_t*)0x7fff001fedc3 = 0x4a;
    *(uint8_t*)0x7fff001fedc2 = 0x96;
    *(uint8_t*)0x7fff001fedc1 = 0xb0;
    *(uint64_t*)0x7fff001fedc0 = v3638;

    // 0x14214a0d2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5600;

    // 0x14214a120: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t257;
    *(uint8_t*)0x7fff001fed76 = t258;
    *(uint8_t*)0x7fff001fed75 = t259;
    *(uint8_t*)0x7fff001fed74 = t260;
    *(uint8_t*)0x7fff001fed73 = t261;
    *(uint8_t*)0x7fff001fed72 = t262;
    *(uint8_t*)0x7fff001fed71 = t263;
    *(uint64_t*)0x7fff001fed70 = v5699;

    // 0x14214a143: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5747;

    // 0x14214a1b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5888;

    // 0x14214a1e3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5938;

    // 0x14214a1fb: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14214a23e: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14214a285: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd4fde9f938e34b73;

    // 0x14214a292: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14214a2e6: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6142;

    // 0x14214a321: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6331;

    // 0x14214a32b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe7;
    *(uint8_t*)0x7fff001fed7e = 0x7b;
    *(uint8_t*)0x7fff001fed7d = 0x7;
    *(uint8_t*)0x7fff001fed7c = 0x5d;
    *(uint8_t*)0x7fff001fed7b = 0x63;
    *(uint8_t*)0x7fff001fed7a = 0x73;
    *(uint8_t*)0x7fff001fed79 = 0x93;
    *(uint64_t*)0x7fff001fed78 = v6350;

    // 0x14214a3b7: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6541;

    // 0x14214a3e3: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6609;

    // 0x14214a3f1: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0xe7;
    *(uint8_t*)0x7fff001fee46 = 0x7b;
    *(uint8_t*)0x7fff001fee45 = 0x7;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0x63;
    *(uint8_t*)0x7fff001fee42 = 0x73;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v6358;

    // 0x14214a3f5: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
    *(uint64_t*)0x7fff001fee48 = v6633;

    // 0x14214a42b: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0xc3;

    // 0x14214a43f: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
    *(uint64_t*)0x7fff001fee70 = v6758;

    // 0x14214a4f5: or ecx, eax
    *(bytes<0>*)<sym> = t278;

    // 0x14214a4f7: cmp r12, rdx
    *(bytes<0>*)<sym> = t279;

    // 0x14214a4fa: adc r8d, eax
    *(bytes<0>*)<sym> = t280;

    // 0x14214a500: cmp r12, rdi
    *(bytes<0>*)<sym> = t281;

    // 0x14214a503: sbb r8d, ecx
    *(bytes<0>*)<sym> = t282;

    // 0x14214a55f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfffffff90cd95e18;

    // 0x14214a56b: cmp r12, r9
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14214a571: mov qword ptr [r13 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
    *(uint64_t*)0x7fff001fee90 = v6936;

    // 0x14214a5a4: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v7279;

    // 0x14214a61d: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
    *(uint64_t*)0x7fff001fef40 = v7409;

    // 0x14214a65e: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
    *(uint64_t*)0x7fff001fef60 = v7490;

    // 0x14214a6e1: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
    *(uint64_t*)0x7fff001fef98 = v7666;

    // 0x14214a72a: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7751;

    // 0x14214a731: mov qword ptr [r13 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7759;

    // 0x14214a74d: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
    *(uint64_t*)0x7fff001fefb0 = v7805;

    // 0x14214a7de: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t325;
    *(uint8_t*)0x7fff001fefde = t326;
    *(uint8_t*)0x7fff001fefdd = t327;
    *(uint8_t*)0x7fff001fefdc = t328;
    *(uint8_t*)0x7fff001fefdb = t329;
    *(uint8_t*)0x7fff001fefda = t330;
    *(uint8_t*)0x7fff001fefd9 = t331;
    *(uint64_t*)0x7fff001fefd8 = v7931;

    // 0x14214a7f2: mov qword ptr [r13 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0xa6;
    *(uint8_t*)0x7fff001fefe6 = 0x80;
    *(uint8_t*)0x7fff001fefe5 = 0x6e;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0xd7;
    *(uint8_t*)0x7fff001fefe2 = 0xea;
    *(uint8_t*)0x7fff001fefe1 = 0x6f;
    *(uint64_t*)0x7fff001fefe0 = v7952;

    // 0x14045df1d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x14045df22;

    // 0x14045df2a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x14045df2e;

    // 0x456a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
