# Devirtualized pseudocode — chain driver_1403ad658

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ad658` |
| seed | `0x84a2628eeeee1b31` |
| insns_emulated | `4000` |
| expected_insns | `1706` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6d3abc953b816c4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1565 |
| raw mem_writes | 6083 |
| stmts after lifting | 7648 |
| constant-only writes before fold | 6607 |
| constant-only writes after fold  | 6607 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 5796 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x6d3abc953b815ade
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6d3abc953b816c50
```

## CSE common sub-expressions

```
    t1 = (v3882 - v3884)
    t2 = (v3902 - v3884)
    t3 = (v3943 & v3941)
    t4 = (v3963 >> 0x28)
    t5 = (0x8 + v3900)
    t6 = (v3972 & v3941)
    t7 = zext<?>(v3989)
    t8 = zext<?>(v3992)
    t9 = (v3993 << 0x28)
   t10 = (v3974 - v3920)
   t11 = (v4103 + v4096)
   t12 = (v4630 + v4647)
   t13 = (v4663 & v4665)
   t14 = (0x8 + v3833)
   t15 = (v4674 & v4665)
   t16 = (v4683 >> 0x28)
   t17 = zext<?>(v4700)
   t18 = zext<?>(v4703)
   t19 = (v4704 << 0x28)
   t20 = (v4712 | v4676)
   t21 = (v4726 - v4728)
   t22 = (v4738 + v4647)
   t23 = (v3900 + 0x18)
   t24 = (v4754 & v4665)
   t25 = zext<?>(v4779)
   t26 = (v4780 << 0x28)
   t27 = (v4788 | v4764)
   t28 = (v4819 - v4795)
   t29 = (v4795 - v4802)
   t30 = (v3833 + 0x18)
   t31 = (v5329 & v5337)
   t32 = zext<?>(v5354)
   t33 = (v5355 << 0x28)
   t34 = (v5363 | v5339)
   t35 = (v5410 - v5370)
   t36 = (v5370 - v5393)
   t37 = (v5472 - v5393)
   t38 = (v5408 - v5470)
   t39 = (v5956 + v5474)
   t40 = (v5972 & v5516)
   t41 = (v5981 >> 0x28)
   t42 = (0x8 + v5470)
   t43 = (v5990 & v5516)
   t44 = zext<?>(v6009)
   t45 = zext<?>(v6012)
   t46 = (v6013 << 0x28)
   t47 = (v6021 | v5992)
   t48 = (v6056 - v6028)
   t49 = (v6028 - v6035)
   t50 = (v6503 + v6066)
   t51 = (v6528 - v4719)
   t52 = (v4719 - v6035)
   t53 = (v6538 + v6544)
   t54 = (0x10 + v6570)
   t55 = (v6572 & v6574)
   t56 = zext<?>(v6591)
   t57 = zext<?>(v6594)
   t58 = (v6595 << 0x28)
   t59 = (v6603 | v6576)
   t60 = (v6515 - v6610)
   t61 = (v6610 - v6542)
   t62 = (v7119 + v6640)
   t63 = (0x18 + v6570)
   t64 = (v7135 & v6574)
   t65 = zext<?>(v7152)
   t66 = (v7153 << 0x28)
   t67 = (v7161 | v7137)
   t68 = (v7168 - v7175)
   t69 = (v6515 - v7168)
   t70 = (v7691 + v7196)
   t71 = (v7703 + v5431)
   t72 = (v9442 ^ v9438)
   t73 = (v9444 * v9438)
   t74 = (v9455 >> 0x3c)
   t75 = (v9464 >> 0x20)
   t76 = (v9466 >> (zext<64>(extract<7:0>(v9457)) & 0x3f))
   t77 = (v9473 ^ v9451)
   t78 = (v9489 ^ v9487)
   t79 = (v9493 * v9487)
   t80 = (v9504 >> 0x3c)
   t81 = (v9513 >> 0x20)
   t82 = (v9515 >> (zext<64>(extract<7:0>(v9506)) & 0x3f))
   t83 = (v9480 * v9438)
   t84 = (v9522 ^ v9500)
   t85 = (v9533 * v9487)
   t86 = (v9529 ^ v9540)
   t87 = (v9553 ^ v9551)
   t88 = (v9555 * v9551)
   t89 = (v9566 >> 0x3c)
   t90 = (v9575 >> 0x20)
   t91 = (v9577 >> (zext<64>(extract<7:0>(v9568)) & 0x3f))
   t92 = (v9591 ^ v9544)
   t93 = (v9584 ^ v9562)
   t94 = (v9600 * v9551)
   t95 = (v9607 ^ v9540)
   t96 = (v9618 ^ v9611)
   t97 = (v9620 | v9593)
   t98 = (v9636 ^ v9634)
   t99 = (v9638 * v9634)
  t100 = (v9649 >> 0x3c)
  t101 = (v9658 >> 0x20)
  t102 = (v9660 >> (zext<64>(extract<7:0>(v9651)) & 0x3f))
  t103 = (v9667 ^ v9645)
  t104 = (v9674 * v9634)
  t105 = (v9681 ^ v9540)
  t106 = (v9692 ^ v9685)
  t107 = (v9694 | v9627)
  t108 = concat(0x0, ((v9717 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v9808)
  t110 = -(v10076)
  t111 = -(v10090)
  t112 = (v10197 - v10199)
  t113 = -(v11000)
  t114 = -(v11277)
  t115 = extract<63:56>(v2048)
  t116 = extract<55:48>(v2048)
  t117 = extract<47:40>(v2048)
  t118 = extract<39:32>(v2048)
  t119 = extract<31:24>(v2048)
  t120 = extract<23:16>(v2048)
  t121 = extract<15:8>(v2048)
  t122 = extract<63:56>(v2050)
  t123 = extract<55:48>(v2050)
  t124 = extract<47:40>(v2050)
  t125 = extract<39:32>(v2050)
  t126 = extract<31:24>(v2050)
  t127 = extract<23:16>(v2050)
  t128 = extract<15:8>(v2050)
  t129 = extract<63:56>(v2054)
  t130 = extract<55:48>(v2054)
  t131 = extract<47:40>(v2054)
  t132 = extract<39:32>(v2054)
  t133 = extract<31:24>(v2054)
  t134 = extract<23:16>(v2054)
  t135 = extract<15:8>(v2054)
  t136 = extract<63:56>(v2058)
  t137 = extract<55:48>(v2058)
  t138 = extract<47:40>(v2058)
  t139 = extract<39:32>(v2058)
  t140 = extract<31:24>(v2058)
  t141 = extract<23:16>(v2058)
  t142 = extract<15:8>(v2058)
  t143 = extract<63:56>(v2056)
  t144 = extract<55:48>(v2056)
  t145 = extract<47:40>(v2056)
  t146 = extract<39:32>(v2056)
  t147 = extract<31:24>(v2056)
  t148 = extract<23:16>(v2056)
  t149 = extract<15:8>(v2056)
  t150 = extract<63:56>(v2051)
  t151 = extract<55:48>(v2051)
  t152 = extract<47:40>(v2051)
  t153 = extract<39:32>(v2051)
  t154 = extract<31:24>(v2051)
  t155 = extract<23:16>(v2051)
  t156 = extract<15:8>(v2051)
  t157 = extract<63:56>(v2053)
  t158 = extract<55:48>(v2053)
  t159 = extract<47:40>(v2053)
  t160 = extract<39:32>(v2053)
  t161 = extract<31:24>(v2053)
  t162 = extract<23:16>(v2053)
  t163 = extract<15:8>(v2053)
  t164 = extract<63:56>(v2055)
  t165 = extract<55:48>(v2055)
  t166 = extract<47:40>(v2055)
  t167 = extract<39:32>(v2055)
  t168 = extract<31:24>(v2055)
  t169 = extract<23:16>(v2055)
  t170 = extract<15:8>(v2055)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2403)
  t179 = extract<55:48>(v2403)
  t180 = extract<47:40>(v2403)
  t181 = extract<39:32>(v2403)
  t182 = extract<31:24>(v2403)
  t183 = extract<23:16>(v2403)
  t184 = extract<15:8>(v2403)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2049)
  t193 = extract<55:48>(v2049)
  t194 = extract<47:40>(v2049)
  t195 = extract<39:32>(v2049)
  t196 = extract<31:24>(v2049)
  t197 = extract<23:16>(v2049)
  t198 = extract<15:8>(v2049)
  t199 = extract<63:56>(v3945)
  t200 = extract<55:48>(v3945)
  t201 = extract<47:40>(v3945)
  t202 = extract<39:32>(v3945)
  t203 = extract<31:24>(v3945)
  t204 = extract<23:16>(v3945)
  t205 = extract<15:8>(v3945)
  t206 = (v3974 - 0x8)
  t207 = extract<31:0>(v3965)
  t208 = (v3989 + zext<?>(v3983))
  t209 = extract<63:56>(v4016)
  t210 = extract<55:48>(v4016)
  t211 = extract<47:40>(v4016)
  t212 = extract<39:32>(v4016)
  t213 = extract<31:24>(v4016)
  t214 = extract<23:16>(v4016)
  t215 = extract<15:8>(v4016)
  t216 = extract<63:56>(v4029)
  t217 = extract<55:48>(v4029)
  t218 = extract<47:40>(v4029)
  t219 = extract<39:32>(v4029)
  t220 = extract<31:24>(v4029)
  t221 = extract<23:16>(v4029)
  t222 = extract<15:8>(v4029)
  t223 = extract<63:56>(v4042)
  t224 = extract<55:48>(v4042)
  t225 = extract<47:40>(v4042)
  t226 = extract<39:32>(v4042)
  t227 = extract<31:24>(v4042)
  t228 = extract<23:16>(v4042)
  t229 = extract<15:8>(v4042)
  t230 = extract<63:56>(v4055)
  t231 = extract<55:48>(v4055)
  t232 = extract<47:40>(v4055)
  t233 = extract<39:32>(v4055)
  t234 = extract<31:24>(v4055)
  t235 = extract<23:16>(v4055)
  t236 = extract<15:8>(v4055)
  t237 = extract<63:56>(v4068)
  t238 = extract<55:48>(v4068)
  t239 = extract<47:40>(v4068)
  t240 = extract<39:32>(v4068)
  t241 = extract<31:24>(v4068)
  t242 = extract<23:16>(v4068)
  t243 = extract<15:8>(v4068)
  t244 = (v4676 - v4667)
  t245 = extract<31:0>(v4685)
  t246 = (v4700 + zext<?>(v4694))
  t247 = (v4764 - v3945)
  t248 = (extract<31:0>(v3965) + zext<?>(v4773))
  t249 = (v5339 - 0x18)
  t250 = (extract<31:0>(v4685) + zext<?>(v5348))
  t251 = extract<63:56>(v5412)
  t252 = extract<55:48>(v5412)
  t253 = extract<47:40>(v5412)
  t254 = extract<39:32>(v5412)
  t255 = extract<31:24>(v5412)
  t256 = extract<23:16>(v5412)
  t257 = extract<15:8>(v5412)
  t258 = extract<63:56>(v5431)
  t259 = extract<55:48>(v5431)
  t260 = extract<47:40>(v5431)
  t261 = extract<39:32>(v5431)
  t262 = extract<31:24>(v5431)
  t263 = extract<23:16>(v5431)
  t264 = extract<15:8>(v5431)
  t265 = (v5992 - 0x8)
  t266 = extract<31:0>(v5983)
  t267 = (v6009 + zext<?>(v6003))
  t268 = (v6576 - v5974)
  t269 = (v6591 + zext<?>(v6585))
  t270 = (v7137 - 0x18)
  t271 = (extract<31:0>(v5983) + zext<?>(v7146))
  t272 = extract<63:56>((v6515 - v7168))
  t273 = extract<55:48>((v6515 - v7168))
  t274 = extract<47:40>((v6515 - v7168))
  t275 = extract<39:32>((v6515 - v7168))
  t276 = extract<31:24>((v6515 - v7168))
  t277 = extract<23:16>((v6515 - v7168))
  t278 = extract<15:8>((v6515 - v7168))
  t279 = (extract<31:0>(v9719) | 0x1)
  t280 = extract<63:56>(v10090)
  t281 = extract<55:48>(v10090)
  t282 = extract<47:40>(v10090)
  t283 = extract<39:32>(v10090)
  t284 = extract<31:24>(v10090)
  t285 = extract<23:16>(v10090)
  t286 = extract<15:8>(v10090)
  t287 = extract<63:56>(v10267)
  t288 = extract<55:48>(v10267)
  t289 = extract<47:40>(v10267)
  t290 = extract<39:32>(v10267)
  t291 = extract<31:24>(v10267)
  t292 = extract<23:16>(v10267)
  t293 = extract<15:8>(v10267)
  t294 = extract<63:56>(v10406)
  t295 = extract<55:48>(v10406)
  t296 = extract<47:40>(v10406)
  t297 = extract<39:32>(v10406)
  t298 = extract<31:24>(v10406)
  t299 = extract<23:16>(v10406)
  t300 = extract<15:8>(v10406)
  t301 = extract<63:56>(v10519)
  t302 = extract<55:48>(v10519)
  t303 = extract<47:40>(v10519)
  t304 = extract<39:32>(v10519)
  t305 = extract<31:24>(v10519)
  t306 = extract<23:16>(v10519)
  t307 = extract<15:8>(v10519)
  t308 = extract<63:56>(v11068)
  t309 = extract<55:48>(v11068)
  t310 = extract<47:40>(v11068)
  t311 = extract<39:32>(v11068)
  t312 = extract<31:24>(v11068)
  t313 = extract<23:16>(v11068)
  t314 = extract<15:8>(v11068)
  t315 = extract<63:56>(v11155)
  t316 = extract<55:48>(v11155)
  t317 = extract<47:40>(v11155)
  t318 = extract<39:32>(v11155)
  t319 = extract<31:24>(v11155)
  t320 = extract<23:16>(v11155)
  t321 = extract<15:8>(v11155)
  t322 = extract<63:56>(v11411)
  t323 = extract<55:48>(v11411)
  t324 = extract<47:40>(v11411)
  t325 = extract<39:32>(v11411)
  t326 = extract<31:24>(v11411)
  t327 = extract<23:16>(v11411)
  t328 = extract<15:8>(v11411)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142644f6c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408ea7f3: mov rbp, rsp
    rbp = v2770;

    // 0x1408ea7fd: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1408ea84c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1408ea86f: add rsi, rax
    rsi = v2870;

    // 0x1408ea87f: mov rdi, r11
    rdi = v2878;

    // 0x1408ea8a1: mov r15, r9
    r15 = v2974;

    // 0x1408ea8a8: add r15, rcx
    r15 = v2945;

    // 0x1408ea8b2: mov rdx, r10
    rdx = v2995;

    // 0x1408ea8b9: add rdx, r15
    rdx = v2987;

    // 0x1408ea8fd: mov r8, rcx
    r8 = v3025;

    // 0x1408ea90f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2878;

    // 0x1408ea9f1: mov rsi, rax
    rsi = v3518;

    // 0x1408ea9fe: mov r9, qword ptr [rbp - 0x58]
    r9 = v2878;

    // 0x1408eaa02: mov rdx, r9
    rdx = v3529;

    // 0x1408eaa05: xor rdx, rax
    rdx = v3527;

    // 0x1408eaa0c: mov rcx, rdx
    rcx = v3540;

    // 0x1408eaa13: mov rdi, rdx
    rdi = v3540;

    // 0x1408eaa20: mov rbx, rsi
    rbx = v3569;

    // 0x1408eaa3b: mov rdx, r9
    rdx = v3529;

    // 0x1408eaa3e: xor rdx, rax
    rdx = v3600;

    // 0x1408eaa45: mov rcx, rdx
    rcx = v3611;

    // 0x1408eaa4c: mov rsi, rdx
    rsi = v3611;

    // 0x1408eaa5d: mov r8, rdi
    r8 = v3596;

    // 0x1408eaa7a: mov rsi, r9
    rsi = v3529;

    // 0x1408eaa7d: xor rsi, rax
    rsi = v3669;

    // 0x1408eaa84: mov rcx, rsi
    rcx = v3680;

    // 0x1408eaa8b: mov rdi, rsi
    rdi = v3680;

    // 0x1408eaac2: mov rdx, r9
    rdx = v3529;

    // 0x1408eaac5: xor rdx, rdi
    rdx = v3763;

    // 0x1408eaacc: mov rcx, rdx
    rcx = v3774;

    // 0x1408eaad3: mov rsi, rdx
    rsi = v3774;

    // 0x1408eaaf4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2673;

    // 0x1408eaafb: mov r15, qword ptr [rdi + 0x50]
    r15 = v2054;

    // 0x1408eab1e: add rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x1408eab2c: mov rcx, r15
    rcx = v3833;

    // 0x1408eab36: sub rcx, r12
    rcx = t1;

    // 0x1408eab39: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2857;

    // 0x1408eab41: mov r9, qword ptr [rdi + 0x88]
    r9 = v2058;

    // 0x1408eab48: mov rax, r9
    rax = v3900;

    // 0x1408eab4b: sub rax, r12
    rax = t2;

    // 0x1408eab59: mov rsi, rdx
    rsi = v3916;

    // 0x1408eab5c: mov r13, rdx
    r13 = v3916;

    // 0x1408eab73: mov rdx, r9
    rdx = v3900;

    // 0x1408eab76: and rdx, r8
    rdx = t3;

    // 0x1408eab7d: mov r14, r9
    r14 = v3900;

    // 0x1408eab80: shr r14, 0x28
    r14 = t4;

    // 0x1408eab84: lea r11, [r9 + 8]
    r11 = t5;

    // 0x1408eab88: and r11, r8
    r11 = t6;

    // 0x1408eab8f: mov esi, r14d
    rsi = t7;

    // 0x1408eab92: adc esi, 0
    rsi = t8;

    // 0x1408eab95: mov rdx, rdi
    rdx = v3831;

    // 0x1408eab98: mov r10, qword ptr [rdi]
    r10 = v2710;

    // 0x1408eaba2: mov rdi, qword ptr [rdi + 8]
    rdi = v2048;

    // 0x1408eabad: mov r10, qword ptr [rdx + 0x30]
    r10 = v2050;

    // 0x1408eabb8: mov r10, qword ptr [rdx + 0xe8]
    r10 = v2051;

    // 0x1408eabc6: mov r10, qword ptr [rdx + 0x100]
    r10 = v2055;

    // 0x1408eabd4: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x1408eabec: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2904;

    // 0x1408eabf4: shl rsi, 0x28
    rsi = t9;

    // 0x1408eabf8: sub r11, r13
    r11 = t10;

    // 0x1408eabfb: add r11, rsi
    r11 = t11;

    // 0x1408eac0d: mov rax, rsi
    rax = v4132;

    // 0x1408eac13: mov rcx, rdx
    rcx = v4119;

    // 0x1408eac1c: mov rdi, rcx
    rdi = v4153;

    // 0x1408eac23: mov rcx, rsi
    rcx = v4132;

    // 0x1408eac26: sub rcx, rdx
    rcx = v4173;

    // 0x1408eac2d: mov r10, rdx
    r10 = v4119;

    // 0x1408eac40: mov rdx, rsi
    rdx = v4183;

    // 0x1408eac53: or rdx, rcx
    rdx = v4236;

    // 0x1408eac60: mov rsi, rdx
    rsi = v4266;

    // 0x1408eac63: mov rbx, rdx
    rbx = v4266;

    // 0x1408eac66: xor rsi, rax
    rsi = v4273;

    // 0x1408eac6d: mov rcx, rsi
    rcx = v4286;

    // 0x1408eac74: mov rdx, rsi
    rdx = v4286;

    // 0x1408eac8b: mov r10, rbx
    r10 = v4277;

    // 0x1408eac8e: mov rsi, rbx
    rsi = v4277;

    // 0x1408eac91: xor r10, r12
    r10 = v4322;

    // 0x1408eac98: mov rcx, r10
    rcx = v4335;

    // 0x1408eac9f: mov rbx, r10
    rbx = v4335;

    // 0x1408eacd9: mov r10, rsi
    r10 = v4326;

    // 0x1408eacdc: mov rax, rsi
    rax = v4326;

    // 0x1408eace6: xor r10, rdi
    r10 = v4415;

    // 0x1408eaced: mov rcx, r10
    rcx = v4439;

    // 0x1408eacf4: mov rbx, r10
    rbx = v4439;

    // 0x1408ead08: mov rdi, rdx
    rdi = v4364;

    // 0x1408ead33: mov rdx, rax
    rdx = v4419;

    // 0x1408ead36: xor rdx, rbx
    rdx = v4528;

    // 0x1408ead3d: mov rcx, rdx
    rcx = v4539;

    // 0x1408ead44: mov rax, rdx
    rax = v4539;

    // 0x1408ead7d: imul r11, rax
    r11 = v4111;

    // 0x1408ead81: mov rdx, rax
    rdx = v4623;

    // 0x1408ead8b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3922;

    // 0x1408ead92: add r11, r8
    r11 = t12;

    // 0x1408ead95: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2857;

    // 0x1408ead9d: mov rax, r15
    rax = v3833;

    // 0x1408eadaa: and rax, rsi
    rax = t13;

    // 0x1408eadad: lea rcx, [r15 + 8]
    rcx = t14;

    // 0x1408eadb1: and rcx, rsi
    rcx = t15;

    // 0x1408eadb4: mov r13, r15
    r13 = v3833;

    // 0x1408eadb7: shr r13, 0x28
    r13 = t16;

    // 0x1408eadbe: mov r12d, r13d
    r12 = t17;

    // 0x1408eadc1: adc r12d, 0
    r12 = t18;

    // 0x1408eadc5: shl r12, 0x28
    r12 = t19;

    // 0x1408eadc9: or r12, rcx
    r12 = t20;

    // 0x1408eadcc: mov rax, r12
    rax = v4719;

    // 0x1408eadd6: sub rax, r10
    rax = t21;

    // 0x1408eadd9: imul rax, rdx
    rax = v4730;

    // 0x1408eaddd: add rax, r8
    rax = t22;

    // 0x1408eade4: add r9, 0x18
    r9 = t23;

    // 0x1408eade8: mov rdi, rsi
    rdi = v4665;

    // 0x1408eadeb: and r9, rsi
    r9 = t24;

    // 0x1408eadf2: adc r14d, 0
    r14 = t25;

    // 0x1408eadf6: shl r14, 0x28
    r14 = t26;

    // 0x1408eadfa: or r14, r9
    r14 = t27;

    // 0x1408eae13: mov r9, r10
    r9 = v4728;

    // 0x1408eae16: sub r9, r14
    r9 = t28;

    // 0x1408eae19: sub r14, rcx
    r14 = t29;

    // 0x1408eae1c: mov rcx, rax
    rcx = v4817;

    // 0x1408eae25: mov rdx, rsi
    rdx = v4804;

    // 0x1408eae28: sub rdx, rax
    rdx = v4854;

    // 0x1408eae40: mov rcx, rsi
    rcx = v4893;

    // 0x1408eae4c: or rcx, rdx
    rcx = v4878;

    // 0x1408eae59: mov rsi, rcx
    rsi = v4934;

    // 0x1408eae5c: mov rdi, rcx
    rdi = v4934;

    // 0x1408eae5f: xor rsi, rdx
    rsi = v4941;

    // 0x1408eae66: mov rcx, rsi
    rcx = v4954;

    // 0x1408eae6d: mov rax, rsi
    rax = v4954;

    // 0x1408eae88: mov rsi, rdi
    rsi = v4945;

    // 0x1408eae8b: mov rbx, rdi
    rbx = v4945;

    // 0x1408eae8e: xor rsi, rdx
    rsi = v4994;

    // 0x1408eae95: mov rcx, rsi
    rcx = v5007;

    // 0x1408eae9c: mov r8, rsi
    r8 = v5007;

    // 0x1408eaed9: mov rdx, rdi
    rdx = v4945;

    // 0x1408eaedc: xor rdx, rax
    rdx = v5075;

    // 0x1408eaee3: mov rcx, rdx
    rcx = v5097;

    // 0x1408eaeea: mov rsi, rdx
    rsi = v5097;

    // 0x1408eaf26: mov rsi, rbx
    rsi = v4998;

    // 0x1408eaf29: xor rsi, rdx
    rsi = v5178;

    // 0x1408eaf30: mov rcx, rsi
    rcx = v5189;

    // 0x1408eaf37: mov rbx, rsi
    rbx = v5189;

    // 0x1408eaf68: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4508;

    // 0x1408eaf6c: or rdx, qword ptr [rbp - 0x30]
    rdx = v4395;

    // 0x1408eaf8d: add r9, r14
    r9 = v4829;

    // 0x1408eaf90: mov r11, qword ptr [rbp - 0x18]
    r11 = v2857;

    // 0x1408eaf98: add r15, 0x18
    r15 = t30;

    // 0x1408eafa6: and r15, r8
    r15 = t31;

    // 0x1408eafad: adc r13d, 0
    r13 = t32;

    // 0x1408eafb1: shl r13, 0x28
    r13 = t33;

    // 0x1408eafb5: or r13, r15
    r13 = t34;

    // 0x1408eafdc: mov rax, rdi
    rax = v5408;

    // 0x1408eafdf: sub rax, r13
    rax = t35;

    // 0x1408eafe6: sub r13, rdx
    r13 = t36;

    // 0x1408eaff1: add rcx, r13
    rcx = v5431;

    // 0x1408eaff8: mov r13, r11
    r13 = v5323;

    // 0x1408eafff: mov r14, qword ptr [rbp - 0x88]
    r14 = v4016;

    // 0x1408eb006: mov rax, r14
    rax = v5470;

    // 0x1408eb009: sub rax, rdx
    rax = t37;

    // 0x1408eb00c: sub rdi, r14
    rdi = t38;

    // 0x1408eb019: mov rsi, rcx
    rsi = v5468;

    // 0x1408eb01f: mov r15, r8
    r15 = v5337;

    // 0x1408eb025: mov r8, r9
    r8 = v5395;

    // 0x1408eb028: sub r8, rcx
    r8 = v5525;

    // 0x1408eb041: mov rsi, r9
    rsi = v5564;

    // 0x1408eb04d: or rsi, r8
    rsi = v5549;

    // 0x1408eb05a: mov r9, rsi
    r9 = v5605;

    // 0x1408eb05d: mov r10, rsi
    r10 = v5605;

    // 0x1408eb060: xor r9, r8
    r9 = v5612;

    // 0x1408eb067: mov rcx, r9
    rcx = v5625;

    // 0x1408eb06e: mov rsi, r9
    rsi = v5625;

    // 0x1408eb07b: mov r9, r10
    r9 = v5616;

    // 0x1408eb07e: mov r11, r10
    r11 = v5616;

    // 0x1408eb08b: xor r9, rbx
    r9 = v5665;

    // 0x1408eb092: mov rcx, r9
    rcx = v5674;

    // 0x1408eb099: mov r10, r9
    r10 = v5674;

    // 0x1408eb0b1: mov rbx, r10
    rbx = v5714;

    // 0x1408eb0d2: mov r9, r11
    r9 = v5663;

    // 0x1408eb0dc: xor r9, rsi
    r9 = v5746;

    // 0x1408eb0e3: mov rcx, r9
    rcx = v5768;

    // 0x1408eb0ea: mov r10, r9
    r10 = v5768;

    // 0x1408eb122: mov r10, r11
    r10 = v5663;

    // 0x1408eb125: xor r10, r9
    r10 = v5845;

    // 0x1408eb12c: mov rcx, r10
    rcx = v5856;

    // 0x1408eb133: mov r11, r10
    r11 = v5856;

    // 0x1408eb168: or rcx, rdx
    rcx = v5931;

    // 0x1408eb16b: imul rcx, rdi
    rcx = v5482;

    // 0x1408eb16f: add rcx, rax
    rcx = t39;

    // 0x1408eb176: mov rdi, r14
    rdi = v5470;

    // 0x1408eb179: and rdi, r15
    rdi = t40;

    // 0x1408eb17c: mov rbx, r14
    rbx = v5470;

    // 0x1408eb17f: shr rbx, 0x28
    rbx = t41;

    // 0x1408eb183: lea rsi, [r14 + 8]
    rsi = t42;

    // 0x1408eb187: and rsi, r15
    rsi = t43;

    // 0x1408eb18a: mov rax, r15
    rax = v5516;

    // 0x1408eb191: mov r9d, ebx
    r9 = t44;

    // 0x1408eb194: adc r9d, 0
    r9 = t45;

    // 0x1408eb198: shl r9, 0x28
    r9 = t46;

    // 0x1408eb19c: or r9, rsi
    r9 = t47;

    // 0x1408eb1aa: mov rcx, r15
    rcx = v6037;

    // 0x1408eb1bc: sub r8, r9
    r8 = t48;

    // 0x1408eb1bf: sub r9, r13
    r9 = t49;

    // 0x1408eb1c2: sub rcx, qword ptr [rbp - 0x130]
    rcx = v6039;

    // 0x1408eb1d8: or r15, rcx
    r15 = v6082;

    // 0x1408eb1e5: mov r11, r15
    r11 = v6112;

    // 0x1408eb1e8: xor r11, rsi
    r11 = v6119;

    // 0x1408eb1ef: mov rcx, r11
    rcx = v6130;

    // 0x1408eb1f6: mov r10, r11
    r10 = v6130;

    // 0x1408eb20d: mov r14, r15
    r14 = v6112;

    // 0x1408eb210: xor r14, r11
    r14 = v6166;

    // 0x1408eb217: mov rcx, r14
    rcx = v6177;

    // 0x1408eb21e: mov rax, r14
    rax = v6177;

    // 0x1408eb255: mov r11, r15
    r11 = v6112;

    // 0x1408eb258: xor r11, r10
    r11 = v6253;

    // 0x1408eb25f: mov rcx, r11
    rcx = v6264;

    // 0x1408eb266: mov r14, r11
    r14 = v6264;

    // 0x1408eb299: or rcx, rsi
    rcx = v6237;

    // 0x1408eb2b4: mov r10, r15
    r10 = v6112;

    // 0x1408eb2b7: xor r10, rsi
    r10 = v6372;

    // 0x1408eb2be: mov rcx, r10
    rcx = v6383;

    // 0x1408eb2c5: mov r11, r10
    r11 = v6383;

    // 0x1408eb30a: or rcx, rdx
    rcx = v5499;

    // 0x1408eb315: imul r8, rcx
    r8 = v6058;

    // 0x1408eb319: add r8, r9
    r8 = t50;

    // 0x1408eb327: mov rsi, r9
    rsi = v6515;

    // 0x1408eb32a: sub rsi, r12
    rsi = t51;

    // 0x1408eb32d: imul rsi, rcx
    rsi = v6530;

    // 0x1408eb331: mov r10, r13
    r10 = v6035;

    // 0x1408eb334: sub r12, r13
    r12 = t52;

    // 0x1408eb337: add rsi, r12
    rsi = t53;

    // 0x1408eb33a: mov rax, qword ptr [rbp - 0x18]
    rax = v2857;

    // 0x1408eb346: mov r14, qword ptr [rbp - 0x88]
    r14 = v4016;

    // 0x1408eb34d: lea rcx, [r14 + 0x10]
    rcx = t54;

    // 0x1408eb35b: and rcx, r13
    rcx = t55;

    // 0x1408eb361: mov edx, ebx
    rdx = t56;

    // 0x1408eb363: adc edx, 0
    rdx = t57;

    // 0x1408eb366: shl rdx, 0x28
    rdx = t58;

    // 0x1408eb36a: or rdx, rcx
    rdx = t59;

    // 0x1408eb379: sub r9, rdx
    r9 = t60;

    // 0x1408eb37c: sub rdx, r10
    rdx = t61;

    // 0x1408eb37f: mov rsi, r12
    rsi = v6617;

    // 0x1408eb385: mov rdi, rcx
    rdi = v6630;

    // 0x1408eb38e: mov r8, r12
    r8 = v6617;

    // 0x1408eb391: sub r8, rcx
    r8 = v6674;

    // 0x1408eb3b5: or r12, r8
    r12 = v6698;

    // 0x1408eb3c2: mov rdi, r12
    rdi = v6752;

    // 0x1408eb3c5: xor rdi, rsi
    rdi = v6759;

    // 0x1408eb3cc: mov rcx, rdi
    rcx = v6770;

    // 0x1408eb3d3: mov r8, rdi
    r8 = v6770;

    // 0x1408eb3ea: mov r11, r12
    r11 = v6752;

    // 0x1408eb3ed: xor r11, r10
    r11 = v6806;

    // 0x1408eb3f4: mov rcx, r11
    rcx = v6817;

    // 0x1408eb3fb: mov rax, r11
    rax = v6817;

    // 0x1408eb432: mov r10, r12
    r10 = v6752;

    // 0x1408eb435: xor r10, r8
    r10 = v6893;

    // 0x1408eb43c: mov rcx, r10
    rcx = v6904;

    // 0x1408eb443: mov r11, r10
    r11 = v6904;

    // 0x1408eb477: or rcx, rsi
    rcx = v6877;

    // 0x1408eb488: mov r8, r12
    r8 = v6752;

    // 0x1408eb48b: xor r8, rsi
    r8 = v7003;

    // 0x1408eb492: mov rcx, r8
    rcx = v7014;

    // 0x1408eb499: mov r11, r8
    r11 = v7014;

    // 0x1408eb4cd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6478;

    // 0x1408eb4d1: or rcx, r8
    rcx = v7096;

    // 0x1408eb4d4: or rcx, r10
    rcx = v7098;

    // 0x1408eb4db: imul rcx, r9
    rcx = v6632;

    // 0x1408eb4df: add rcx, rdx
    rcx = t62;

    // 0x1408eb4e7: lea rdx, [r14 + 0x18]
    rdx = t63;

    // 0x1408eb4eb: and rdx, r13
    rdx = t64;

    // 0x1408eb4f2: adc ebx, 0
    rbx = t65;

    // 0x1408eb4f5: shl rbx, 0x28
    rbx = t66;

    // 0x1408eb4f9: or rbx, rdx
    rbx = t67;

    // 0x1408eb50b: sub rbx, rax
    rbx = t68;

    // 0x1408eb50e: mov rcx, rdi
    rcx = v7177;

    // 0x1408eb514: mov r11, qword ptr [rbp - 0x58]
    r11 = v2878;

    // 0x1408eb518: mov rdx, r11
    rdx = v7213;

    // 0x1408eb521: mov rsi, rdi
    rsi = v7177;

    // 0x1408eb524: sub rsi, r11
    rsi = v7232;

    // 0x1408eb546: or rdi, rsi
    rdi = v7280;

    // 0x1408eb553: mov r11, rdi
    r11 = v7310;

    // 0x1408eb556: xor r11, rdx
    r11 = v7317;

    // 0x1408eb55d: mov rcx, r11
    rcx = v7328;

    // 0x1408eb564: mov rsi, r11
    rsi = v7328;

    // 0x1408eb578: mov r9, rdi
    r9 = v7310;

    // 0x1408eb57b: xor r9, r14
    r9 = v7357;

    // 0x1408eb582: mov rcx, r9
    rcx = v7368;

    // 0x1408eb589: mov r13, r9
    r13 = v7368;

    // 0x1408eb5cd: mov r9, rdi
    r9 = v7310;

    // 0x1408eb5d0: xor r9, rdx
    r9 = v7461;

    // 0x1408eb5d7: mov rcx, r9
    rcx = v7472;

    // 0x1408eb5de: mov r14, r9
    r14 = v7472;

    // 0x1408eb61b: mov r14, rdi
    r14 = v7310;

    // 0x1408eb61e: xor r14, rdx
    r14 = v7554;

    // 0x1408eb625: mov rcx, r14
    rcx = v7565;

    // 0x1408eb62c: mov r9, r14
    r9 = v7565;

    // 0x1408eb65f: or r11, qword ptr [rbp - 0x20]
    r11 = v6478;

    // 0x1408eb663: or r13, r8
    r13 = v7094;

    // 0x1408eb666: or r13, r11
    r13 = v7647;

    // 0x1408eb669: or r14, r10
    r14 = v7001;

    // 0x1408eb66c: or r14, qword ptr [rbp - 0x30]
    r14 = v5931;

    // 0x1408eb673: mov rcx, qword ptr [rbp - 0x48]
    rcx = t69;

    // 0x1408eb677: imul rcx, r14
    rcx = v7689;

    // 0x1408eb67b: add rcx, rbx
    rcx = t70;

    // 0x1408eb67e: imul r14, qword ptr [rbp - 0x70]
    r14 = v5412;

    // 0x1408eb683: add r14, qword ptr [rbp - 0x78]
    r14 = t71;

    // 0x1408eb687: mov r13, qword ptr [rbp - 0x18]
    r13 = v2857;

    // 0x1408eb6a8: mov r9, qword ptr [rbp - 0x58]
    r9 = v2878;

    // 0x1408eb6ac: xor r9, rax
    r9 = v7729;

    // 0x1408eb6b3: mov rcx, r9
    rcx = v7740;

    // 0x1408eb6ba: mov r10, r9
    r10 = v7740;

    // 0x1408eb6c1: shr r10, cl
    r10 = v7755;

    // 0x1408eb6d3: mov r11, r10
    r11 = v7782;

    // 0x1408eb6e7: xor r15, rax
    r15 = v7802;

    // 0x1408eb6ee: mov rcx, r15
    rcx = v7811;

    // 0x1408eb6f5: mov r9, r15
    r9 = v7811;

    // 0x1408eb70e: mov r10, r8
    r10 = v7769;

    // 0x1408eb721: mov rcx, rdx
    rcx = v7723;

    // 0x1408eb724: sub rcx, r8
    rcx = v7888;

    // 0x1408eb743: mov rax, qword ptr [rbp - 0x50]
    rax = v2792;

    // 0x1408eb74a: mov r15, r13
    r15 = v7715;

    // 0x1408eb761: sub rbx, r14
    rbx = v7954;

    // 0x1408eb76c: sub r9, r14
    r9 = v7851;

    // 0x1408eb776: mov r14, r9
    r14 = v7979;

    // 0x1408eb779: sub r14, rbx
    r14 = v7998;

    // 0x1408eb7e3: or rdx, rcx
    rdx = v7898;

    // 0x1408eb7f0: mov r13, rdx
    r13 = v8182;

    // 0x1408eb7f3: xor r13, r10
    r13 = v8189;

    // 0x1408eb7fa: mov rcx, r13
    rcx = v8200;

    // 0x1408eb801: mov rbx, r13
    rbx = v8200;

    // 0x1408eb815: mov rax, rdx
    rax = v8182;

    // 0x1408eb818: xor rax, r11
    rax = v8229;

    // 0x1408eb81f: mov rcx, rax
    rcx = v8240;

    // 0x1408eb826: mov r8, rax
    r8 = v8240;

    // 0x1408eb83d: xor rdi, r9
    rdi = v8276;

    // 0x1408eb844: mov rcx, rdi
    rcx = v8285;

    // 0x1408eb84b: mov r13, rdi
    r13 = v8285;

    // 0x1408eb870: xor r12, rax
    r12 = v8343;

    // 0x1408eb877: mov rcx, r12
    rcx = v8352;

    // 0x1408eb87e: mov rsi, r12
    rsi = v8352;

    // 0x1408eb893: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8102;

    // 0x1408eb8ac: sub r14, qword ptr [rbp - 0x40]
    r14 = v8000;

    // 0x1408eb8c0: mov rdi, rsi
    rdi = v8456;

    // 0x1408eb8d1: mov rsi, rdx
    rsi = v8182;

    // 0x1408eb8d4: xor rsi, rax
    rsi = v8473;

    // 0x1408eb8db: mov rcx, rsi
    rcx = v8484;

    // 0x1408eb8e2: mov r9, rsi
    r9 = v8484;

    // 0x1408eb922: mov rsi, rdx
    rsi = v8182;

    // 0x1408eb925: xor rsi, rax
    rsi = v8574;

    // 0x1408eb92c: mov rcx, rsi
    rcx = v8585;

    // 0x1408eb933: mov r9, rsi
    r9 = v8585;

    // 0x1408eb963: xor rdx, rsi
    rdx = v8651;

    // 0x1408eb96a: mov rcx, rdx
    rcx = v8660;

    // 0x1408eb971: mov r9, rdx
    r9 = v8660;

    // 0x1408eb9b0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4326;

    // 0x1408eb9b7: xor rsi, rdx
    rsi = v8742;

    // 0x1408eb9be: mov rcx, rsi
    rcx = v8753;

    // 0x1408eb9c5: mov r10, rsi
    r10 = v8753;

    // 0x1408eb9df: mov rax, qword ptr [rbp - 0x20]
    rax = v8031;

    // 0x1408eba27: mov rsi, r10
    rsi = v8800;

    // 0x1408eba2a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8102;

    // 0x1408eba35: mov rax, qword ptr [rbp - 0x40]
    rax = v8076;

    // 0x1408eba3d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7964;

    // 0x1408eba4c: sub rsi, rax
    rsi = v8912;

    // 0x1408eba56: mov rax, qword ptr [rbp - 0x90]
    rax = v4623;

    // 0x1408eba64: mov r12, r10
    r12 = v8800;

    // 0x1408eba6e: sub r12, qword ptr [rbp - 0x70]
    r12 = v8973;

    // 0x1408eba72: mov rdx, r12
    rdx = v8986;

    // 0x1408eba75: sub rdx, rcx
    rdx = v8994;

    // 0x1408eba78: sub rdx, rdi
    rdx = v8996;

    // 0x1408eba93: sub rsi, rcx
    rsi = v8954;

    // 0x1408ebadc: mov rbx, rax
    rbx = v9162;

    // 0x1408ebae6: mov rsi, qword ptr [rbp - 0x160]
    rsi = v8000;

    // 0x1408ebaed: sub rsi, rdi
    rsi = v9182;

    // 0x1408ebaf0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9047;

    // 0x1408ebaf8: mov rax, qword ptr [rbp - 0x78]
    rax = v8456;

    // 0x1408ebaff: mov r15, qword ptr [rbp - 0x50]
    r15 = v8102;

    // 0x1408ebb10: mov r10, qword ptr [rbp - 0xe8]
    r10 = v9022;

    // 0x1408ebb17: sub rsi, r10
    rsi = v9227;

    // 0x1408ebb1a: sub rsi, rdi
    rsi = v9237;

    // 0x1408ebb1d: mov r14, rdi
    r14 = v9194;

    // 0x1408ebb40: mov rdi, rax
    rdi = v9285;

    // 0x1408ebb51: mov rax, qword ptr [rbp - 0x118]
    rax = v4945;

    // 0x1408ebb58: xor rax, rsi
    rax = v9305;

    // 0x1408ebb5f: mov rcx, rax
    rcx = v9316;

    // 0x1408ebb66: mov r11, rax
    r11 = v9316;

    // 0x1408ebb7e: sub r12, qword ptr [rbp - 0xa0]
    r12 = v8986;

    // 0x1408ebb85: mov rax, r11
    rax = v9356;

    // 0x1408ebb9c: sub r12, r10
    r12 = v9394;

    // 0x1408ebb9f: mov rbx, r10
    rbx = v9235;

    // 0x1408ebba2: sub r12, r14
    r12 = v9402;

    // 0x1408ebba5: sub r12, r9
    r12 = v9412;

    // 0x1408ebbbf: mov rax, qword ptr [rbp - 0xc8]
    rax = v4055;

    // 0x1408ebbc6: mov r8, rax
    r8 = v9440;

    // 0x1408ebbc9: xor r8, r12
    r8 = t72;

    // 0x1408ebbcc: imul r8, r12
    r8 = t73;

    // 0x1408ebbd0: mov rcx, r8
    rcx = v9451;

    // 0x1408ebbd3: shr rcx, 0x3c
    rcx = t74;

    // 0x1408ebbd7: mov r14, r8
    r14 = v9451;

    // 0x1408ebbda: shr r14, 0x20
    r14 = t75;

    // 0x1408ebbde: shr r14, cl
    r14 = t76;

    // 0x1408ebbe1: xor r14, r8
    r14 = t77;

    // 0x1408ebbee: mov r8, rax
    r8 = v9440;

    // 0x1408ebbf1: mov r10, rax
    r10 = v9440;

    // 0x1408ebbf4: xor r8, r13
    r8 = t78;

    // 0x1408ebbf7: imul r8, r13
    r8 = t79;

    // 0x1408ebbfb: mov rcx, r8
    rcx = v9500;

    // 0x1408ebbfe: shr rcx, 0x3c
    rcx = t80;

    // 0x1408ebc02: mov rax, r8
    rax = v9500;

    // 0x1408ebc05: shr rax, 0x20
    rax = t81;

    // 0x1408ebc09: shr rax, cl
    rax = t82;

    // 0x1408ebc0c: imul r14, r12
    r14 = t83;

    // 0x1408ebc10: xor rax, r8
    rax = t84;

    // 0x1408ebc13: imul rax, r13
    rax = t85;

    // 0x1408ebc17: xor r14, rax
    r14 = t86;

    // 0x1408ebc24: mov r12, r10
    r12 = v9491;

    // 0x1408ebc27: xor r12, r8
    r12 = t87;

    // 0x1408ebc2a: imul r12, r8
    r12 = t88;

    // 0x1408ebc2e: mov rcx, r12
    rcx = v9562;

    // 0x1408ebc31: shr rcx, 0x3c
    rcx = t89;

    // 0x1408ebc35: mov r13, r12
    r13 = v9562;

    // 0x1408ebc38: shr r13, 0x20
    r13 = t90;

    // 0x1408ebc3c: shr r13, cl
    r13 = t91;

    // 0x1408ebc49: xor rcx, r14
    rcx = t92;

    // 0x1408ebc4c: xor r13, r12
    r13 = t93;

    // 0x1408ebc4f: imul r13, r8
    r13 = t94;

    // 0x1408ebc53: xor r13, rax
    r13 = t95;

    // 0x1408ebc60: xor r14, r13
    r14 = t96;

    // 0x1408ebc63: or r14, rcx
    r14 = t97;

    // 0x1408ebc70: mov r12, r10
    r12 = v9491;

    // 0x1408ebc73: xor r12, r8
    r12 = t98;

    // 0x1408ebc76: imul r12, r8
    r12 = t99;

    // 0x1408ebc7a: mov rcx, r12
    rcx = v9645;

    // 0x1408ebc7d: shr rcx, 0x3c
    rcx = t100;

    // 0x1408ebc81: mov r13, r12
    r13 = v9645;

    // 0x1408ebc84: shr r13, 0x20
    r13 = t101;

    // 0x1408ebc88: shr r13, cl
    r13 = t102;

    // 0x1408ebc8b: xor r13, r12
    r13 = t103;

    // 0x1408ebc8e: imul r13, r8
    r13 = t104;

    // 0x1408ebc92: xor r13, rax
    r13 = t105;

    // 0x1408ebc9f: xor rax, r13
    rax = t106;

    // 0x1408ebca8: or rax, r14
    rax = t107;

    // 0x1408ebcab: sete dil
    rdi = t108;

    // 0x1408ebcb9: mov r8, qword ptr [rbp - 0x108]
    r8 = v5663;

    // 0x1408ebcc0: xor r8, rax
    r8 = v9721;

    // 0x1408ebcc7: mov rcx, r8
    rcx = v9732;

    // 0x1408ebcce: mov r10, r8
    r10 = v9732;

    // 0x1408ebcf9: or edi, dword ptr [rbp - 0x30]
    rdi = t109;

    // 0x1408ebd06: sub rdx, rbx
    rdx = v9834;

    // 0x1408ebd09: mov r10, qword ptr [rbp - 0x10]
    r10 = v9194;

    // 0x1408ebd0d: sub rdx, r10
    rdx = v9842;

    // 0x1408ebd10: sub rdx, r9
    rdx = v9852;

    // 0x1408ebd13: sub rdx, rsi
    rdx = v9860;

    // 0x1408ebd23: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7915;

    // 0x1408ebd27: add rcx, qword ptr [rbp - 0x158]
    rcx = v4003;

    // 0x1408ebd2e: add rcx, qword ptr [rbp - 0x68]
    rcx = v9888;

    // 0x1408ebd32: add rcx, qword ptr [rbp - 0x40]
    rcx = v9896;

    // 0x1408ebd36: add rcx, qword ptr [rbp - 0x168]
    rcx = v9904;

    // 0x1408ebd3d: add rcx, rbx
    rcx = v9912;

    // 0x1408ebd40: add rcx, r10
    rcx = v9920;

    // 0x1408ebd43: add rcx, r9
    rcx = v9928;

    // 0x1408ebd46: add rcx, rsi
    rcx = v9936;

    // 0x1408ebd49: mov rdx, rcx
    rdx = v9944;

    // 0x1408ebd5d: add rcx, rax
    rcx = v9956;

    // 0x1408ebd6e: mov rax, qword ptr [rbp - 0x180]
    rax = v7782;

    // 0x1408ebd78: mov rcx, qword ptr [rbp - 0x178]
    rcx = v7936;

    // 0x1408ebd83: add rbx, rax
    rbx = v9989;

    // 0x1408ebd86: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7851;

    // 0x1408ebd9a: mov r10, rdi
    r10 = v10015;

    // 0x1408ebda1: mov rax, qword ptr [rbp - 0x170]
    rax = v8058;

    // 0x1408ebdac: mov r8, rax
    r8 = v10046;

    // 0x1408ebdaf: or rax, rcx
    rax = v9999;

    // 0x1408ebdb6: mov rax, rcx
    rax = v9999;

    // 0x1408ebdb9: mov r14, qword ptr [rbp - 0x130]
    r14 = v4119;

    // 0x1408ebdc0: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4068;

    // 0x1408ebdc7: sub r14, rdi
    r14 = t110;

    // 0x1408ebdce: add rdi, rax
    rdi = v10076;

    // 0x1408ebdd1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6617;

    // 0x1408ebdd5: mov r12, rsi
    r12 = v10098;

    // 0x1408ebdd8: sub r12, rdi
    r12 = t111;

    // 0x1408ebde6: add rax, r8
    rax = v10121;

    // 0x1408ebde9: mov r11, r8
    r11 = v10121;

    // 0x1408ebdf0: sub r14, rax
    r14 = v10078;

    // 0x1408ebdf3: mov rax, r10
    rax = v10033;

    // 0x1408ebdf6: sub rax, rdx
    rax = v10154;

    // 0x1408ebdf9: mov r8, rdx
    r8 = v10048;

    // 0x1408ebe11: mov r15, rcx
    r15 = v10187;

    // 0x1408ebe14: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4016;

    // 0x1408ebe1b: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4055;

    // 0x1408ebe22: sub rdx, r13
    rdx = t112;

    // 0x1408ebe25: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9095;

    // 0x1408ebe2c: mov rax, r9
    rax = v10209;

    // 0x1408ebe2f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8966;

    // 0x1408ebe36: or rax, rcx
    rax = v10213;

    // 0x1408ebe4a: mov rax, rsi
    rax = v10098;

    // 0x1408ebe51: sub rax, rdi
    rax = t111;

    // 0x1408ebe54: sub rax, r11
    rax = v10241;

    // 0x1408ebe57: mov r11, qword ptr [rbp - 0x20]
    r11 = v8875;

    // 0x1408ebe5b: mov rsi, r11
    rsi = v10257;

    // 0x1408ebe62: mov rdi, rax
    rdi = v10249;

    // 0x1408ebe65: sub r14, rsi
    r14 = v10146;

    // 0x1408ebe6c: mov r10, rsi
    r10 = v10261;

    // 0x1408ebe73: mov rsi, rcx
    rsi = v10213;

    // 0x1408ebe7e: mov rax, qword ptr [rbp - 0xa8]
    rax = v8800;

    // 0x1408ebe8c: sub rax, rcx
    rax = v10311;

    // 0x1408ebea7: mov rax, rsi
    rax = v10292;

    // 0x1408ebeaa: or rax, qword ptr [rbp - 0x28]
    rax = v9285;

    // 0x1408ebeae: or rax, r9
    rax = v10209;

    // 0x1408ebeb1: or rax, qword ptr [rbp - 0x10]
    rax = v10054;

    // 0x1408ebeb5: mov r15, qword ptr [rbp - 0x30]
    r15 = v9816;

    // 0x1408ebeb9: or rax, r15
    rax = v10377;

    // 0x1408ebebc: or rax, r11
    rax = v10257;

    // 0x1408ebebf: mov r11, qword ptr [rbp - 0x90]
    r11 = v9162;

    // 0x1408ebec6: or rax, r11
    rax = v10393;

    // 0x1408ebecd: add rax, r13
    rax = v10199;

    // 0x1408ebed0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2673;

    // 0x1408ebed7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9968;

    // 0x1408ebf19: sub rdi, r10
    rdi = v10265;

    // 0x1408ebf1c: sub rdi, r14
    rdi = v10511;

    // 0x1408ebf23: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10015;

    // 0x1408ebf27: sub rdx, rcx
    rdx = v10538;

    // 0x1408ebf2a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8912;

    // 0x1408ebf38: sub rcx, r8
    rcx = v10550;

    // 0x1408ebf48: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10121;

    // 0x1408ebf4c: add rcx, r10
    rcx = v10286;

    // 0x1408ebf56: sub r12, rcx
    r12 = v10102;

    // 0x1408ebf59: sub r12, r14
    r12 = v10608;

    // 0x1408ebf73: sub rdx, r8
    rdx = v10654;

    // 0x1408ebf76: sub rdx, rsi
    rdx = v10662;

    // 0x1408ebf9c: mov rdi, r15
    rdi = v10377;

    // 0x1408ebf9f: or rdi, qword ptr [rbp - 0x28]
    rdi = v9285;

    // 0x1408ebfa6: mov r9, qword ptr [rbp - 0x20]
    r9 = v8875;

    // 0x1408ebfb4: or rdi, r11
    rdi = v10393;

    // 0x1408ebfb7: mov r14, r11
    r14 = v10393;

    // 0x1408ebfc4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2878;

    // 0x1408ebfcc: mov rax, qword ptr [rbp - 0x150]
    rax = v3569;

    // 0x1408ebfe0: lea rsi, [rdx + r12]
    rsi = v10763;

    // 0x1408ebfe4: mov r15, qword ptr [rbp - 0x10]
    r15 = v10054;

    // 0x1408ebff3: sub r8, r15
    r8 = v10777;

    // 0x1408ebff6: mov r10, r15
    r10 = v10773;

    // 0x1408ebffd: sub rdx, rsi
    rdx = v10701;

    // 0x1408ec00a: lea r15, [rdx + rax]
    r15 = v10814;

    // 0x1408ec00e: mov r11, r9
    r11 = v10716;

    // 0x1408ec01d: sub rcx, r10
    rcx = v10755;

    // 0x1408ec020: sub rcx, r11
    rcx = v10839;

    // 0x1408ec023: mov r10, rcx
    r10 = v10847;

    // 0x1408ec026: mov r13, qword ptr [rbp - 0x100]
    r13 = v10215;

    // 0x1408ec031: sub r8, r11
    r8 = v10785;

    // 0x1408ec034: sub r8, r10
    r8 = v10863;

    // 0x1408ec037: mov r9, r8
    r9 = v10871;

    // 0x1408ec03a: mov rax, r14
    rax = v10743;

    // 0x1408ec041: mov r14, qword ptr [rbp - 0x38]
    r14 = v10519;

    // 0x1408ec045: sub r14, qword ptr [rbp - 0x88]
    r14 = v10887;

    // 0x1408ec054: mov r14, qword ptr [rbp - 0x18]
    r14 = v10680;

    // 0x1408ec060: sub rdx, r15
    rdx = v10806;

    // 0x1408ec063: add r12, rdx
    r12 = v10763;

    // 0x1408ec06e: sub rdx, r12
    rdx = v10929;

    // 0x1408ec07b: add r14, rdx
    r14 = v10968;

    // 0x1408ec086: or rax, r13
    rax = v10857;

    // 0x1408ec089: mov r14, qword ptr [rbp - 0x198]
    r14 = v4029;

    // 0x1408ec090: mov r13, qword ptr [rbp - 0x190]
    r13 = v4804;

    // 0x1408ec097: sub r13, r14
    r13 = t113;

    // 0x1408ec09e: mov r13, qword ptr [rbp - 0x188]
    r13 = v5395;

    // 0x1408ec0a5: sub r13, r14
    r13 = t113;

    // 0x1408ec0a8: sub r13, rax
    r13 = v11018;

    // 0x1408ec0b0: add r13, rax
    r13 = v11012;

    // 0x1408ec0b3: add r14, r13
    r14 = v11000;

    // 0x1408ec0b9: mov r15, qword ptr [rbp - 0x30]
    r15 = v9816;

    // 0x1408ec0c1: add r13, r14
    r13 = v11046;

    // 0x1408ec0c4: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x1408ec0f3: mov r14, qword ptr [rbp - 0xd8]
    r14 = v10718;

    // 0x1408ec0fd: or rdi, r14
    rdi = v11125;

    // 0x1408ec10a: imul rax, rdi
    rax = v11139;

    // 0x1408ec11b: imul rdi, qword ptr [rbp - 0x1a0]
    rdi = v4042;

    // 0x1408ec12b: mov rax, qword ptr [rbp - 0x150]
    rax = v3569;

    // 0x1408ec132: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10773;

    // 0x1408ec136: add rax, rdi
    rax = v11170;

    // 0x1408ec139: add rax, r11
    rax = v11174;

    // 0x1408ec13c: add rax, r10
    rax = v11182;

    // 0x1408ec13f: sub rcx, r10
    rcx = v10847;

    // 0x1408ec142: add rax, r9
    rax = v11190;

    // 0x1408ec145: sub rcx, r9
    rcx = v11198;

    // 0x1408ec148: sub r8, r9
    r8 = v10871;

    // 0x1408ec14b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9285;

    // 0x1408ec153: add rax, rcx
    rax = v11206;

    // 0x1408ec156: sub r8, rcx
    r8 = v11222;

    // 0x1408ec159: mov r9, r15
    r9 = v11062;

    // 0x1408ec160: add r8, rax
    r8 = v11236;

    // 0x1408ec16b: mov r8, qword ptr [rbp - 0x120]
    r8 = v10090;

    // 0x1408ec172: mov r11, qword ptr [rbp - 0xc8]
    r11 = v10589;

    // 0x1408ec179: add r11, r8
    r11 = v11277;

    // 0x1408ec17c: mov r14, qword ptr [rbp - 0x88]
    r14 = v10624;

    // 0x1408ec183: mov r15, qword ptr [rbp - 0x108]
    r15 = v10288;

    // 0x1408ec18e: add r11, rax
    r11 = v11281;

    // 0x1408ec191: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10267;

    // 0x1408ec195: sub rcx, rax
    rcx = v11303;

    // 0x1408ec198: mov rax, qword ptr [rbp - 0x130]
    rax = v4119;

    // 0x1408ec1ad: sub rax, r8
    rax = t114;

    // 0x1408ec1b0: sub rax, qword ptr [rbp - 0x40]
    rax = v11321;

    // 0x1408ec1b4: sub rax, qword ptr [rbp - 0x110]
    rax = v11329;

    // 0x1408ec1bb: sub rax, r15
    rax = v11337;

    // 0x1408ec1be: sub rax, r14
    rax = v11345;

    // 0x1408ec1c1: mov r8, qword ptr [rbp - 0x38]
    r8 = v10897;

    // 0x1408ec1c5: add r11, r8
    r11 = v11295;

    // 0x1408ec1c8: sub rcx, r8
    rcx = v11305;

    // 0x1408ec1cb: sub rax, r8
    rax = v11353;

    // 0x1408ec1d2: add r11, rcx
    r11 = v11363;

    // 0x1408ec1d5: sub rax, rcx
    rax = v11379;

    // 0x1408ec1dc: add rax, r11
    rax = v11391;

    // 0x1408ec1e7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10321;

    // 0x1408ec1ee: mov rax, qword ptr [rbp - 0xc0]
    rax = v9375;

    // 0x1408ec1f8: mov r10, qword ptr [rbp - 0x118]
    r10 = v10350;

    // 0x1408ec1ff: sub rax, r10
    rax = v11434;

    // 0x1408ec202: mov r14, qword ptr [rbp - 0x48]
    r14 = v10639;

    // 0x1408ec206: sub rax, r14
    rax = v11444;

    // 0x1408ec209: mov r11, qword ptr [rbp - 0x18]
    r11 = v10914;

    // 0x1408ec20d: sub rax, r11
    rax = v11454;

    // 0x1408ec210: mov r8, rax
    r8 = v11464;

    // 0x1408ec22b: mov r8, rdi
    r8 = v11230;

    // 0x1408ec22e: sub rcx, r10
    rcx = v11484;

    // 0x1408ec231: sub rcx, r14
    rcx = v11498;

    // 0x1408ec234: sub rcx, r11
    rcx = v11506;

    // 0x1408ec237: sub rcx, rax
    rcx = v11514;

    // 0x1408ec23a: mov rdi, rcx
    rdi = v11522;

    // 0x1408ec251: add rbx, qword ptr [rbp - 0x70]
    rbx = v11542;

    // 0x1408ec255: add rbx, qword ptr [rbp - 0x78]
    rbx = v11550;

    // 0x1408ec259: add rbx, r10
    rbx = v11558;

    // 0x1408ec25c: add rbx, r14
    rbx = v11566;

    // 0x1408ec25f: add rbx, r11
    rbx = v11574;

    // 0x1408ec262: add rbx, rax
    rbx = v11582;

    // 0x1408ec276: add rax, rcx
    rax = v11600;

    // 0x1408ec281: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10978;

    // 0x1408ec285: sub rdx, rdi
    rdx = v10960;

    // 0x1408ec292: add rax, rdx
    rax = v11641;

    // 0x1408ec299: sub rdx, rax
    rdx = v11633;

    // 0x1408ec2a6: add rdx, rcx
    rdx = v11663;

    // 0x1408ec2ad: add rsi, qword ptr [rbp - 0x1a8]
    rsi = v3863;

    // 0x1408ec2b4: add rsi, qword ptr [rbp - 0x58]
    rsi = v11677;

    // 0x1408ec2b8: add rsi, qword ptr [rbp - 0x20]
    rsi = v11685;

    // 0x1408ec2bc: add rsi, rdi
    rsi = v11693;

    // 0x1408ec2bf: add rsi, rax
    rsi = v11701;

    // 0x1408ec2c2: add rsi, rdx
    rsi = v11709;

    // 0x1408ec2dd: pop rbp
    rbp = v2057;

    // 0x1403ec777: mov rsp, r12
    rsp = v11076;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10406;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11068;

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
    r9 = v11155;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11258;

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
    rdx = v11411;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ec787: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t115;
    *(uint8_t*)0x7fff001fee4e = t116;
    *(uint8_t*)0x7fff001fee4d = t117;
    *(uint8_t*)0x7fff001fee4c = t118;
    *(uint8_t*)0x7fff001fee4b = t119;
    *(uint8_t*)0x7fff001fee4a = t120;
    *(uint8_t*)0x7fff001fee49 = t121;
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
    *(uint8_t*)0x7fff001fee77 = t122;
    *(uint8_t*)0x7fff001fee76 = t123;
    *(uint8_t*)0x7fff001fee75 = t124;
    *(uint8_t*)0x7fff001fee74 = t125;
    *(uint8_t*)0x7fff001fee73 = t126;
    *(uint8_t*)0x7fff001fee72 = t127;
    *(uint8_t*)0x7fff001fee71 = t128;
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
    *(uint8_t*)0x7fff001fee97 = t129;
    *(uint8_t*)0x7fff001fee96 = t130;
    *(uint8_t*)0x7fff001fee95 = t131;
    *(uint8_t*)0x7fff001fee94 = t132;
    *(uint8_t*)0x7fff001fee93 = t133;
    *(uint8_t*)0x7fff001fee92 = t134;
    *(uint8_t*)0x7fff001fee91 = t135;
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
    *(uint8_t*)0x7fff001feecf = t136;
    *(uint8_t*)0x7fff001feece = t137;
    *(uint8_t*)0x7fff001feecd = t138;
    *(uint8_t*)0x7fff001feecc = t139;
    *(uint8_t*)0x7fff001feecb = t140;
    *(uint8_t*)0x7fff001feeca = t141;
    *(uint8_t*)0x7fff001feec9 = t142;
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
    *(uint8_t*)0x7fff001fee27 = t143;
    *(uint8_t*)0x7fff001fee26 = t144;
    *(uint8_t*)0x7fff001fee25 = t145;
    *(uint8_t*)0x7fff001fee24 = t146;
    *(uint8_t*)0x7fff001fee23 = t147;
    *(uint8_t*)0x7fff001fee22 = t148;
    *(uint8_t*)0x7fff001fee21 = t149;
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
    *(uint8_t*)0x7fff001fef2f = t150;
    *(uint8_t*)0x7fff001fef2e = t151;
    *(uint8_t*)0x7fff001fef2d = t152;
    *(uint8_t*)0x7fff001fef2c = t153;
    *(uint8_t*)0x7fff001fef2b = t154;
    *(uint8_t*)0x7fff001fef2a = t155;
    *(uint8_t*)0x7fff001fef29 = t156;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t157;
    *(uint8_t*)0x7fff001fef3e = t158;
    *(uint8_t*)0x7fff001fef3d = t159;
    *(uint8_t*)0x7fff001fef3c = t160;
    *(uint8_t*)0x7fff001fef3b = t161;
    *(uint8_t*)0x7fff001fef3a = t162;
    *(uint8_t*)0x7fff001fef39 = t163;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t164;
    *(uint8_t*)0x7fff001fef46 = t165;
    *(uint8_t*)0x7fff001fef45 = t166;
    *(uint8_t*)0x7fff001fef44 = t167;
    *(uint8_t*)0x7fff001fef43 = t168;
    *(uint8_t*)0x7fff001fef42 = t169;
    *(uint8_t*)0x7fff001fef41 = t170;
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
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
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
    *(uint8_t*)0x7fff001fef97 = t178;
    *(uint8_t*)0x7fff001fef96 = t179;
    *(uint8_t*)0x7fff001fef95 = t180;
    *(uint8_t*)0x7fff001fef94 = t181;
    *(uint8_t*)0x7fff001fef93 = t182;
    *(uint8_t*)0x7fff001fef92 = t183;
    *(uint8_t*)0x7fff001fef91 = t184;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t185;
    *(uint8_t*)0x7fff001fef9e = t186;
    *(uint8_t*)0x7fff001fef9d = t187;
    *(uint8_t*)0x7fff001fef9c = t188;
    *(uint8_t*)0x7fff001fef9b = t189;
    *(uint8_t*)0x7fff001fef9a = t190;
    *(uint8_t*)0x7fff001fef99 = t191;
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
    *(uint8_t*)0x7fff001fefb7 = t192;
    *(uint8_t*)0x7fff001fefb6 = t193;
    *(uint8_t*)0x7fff001fefb5 = t194;
    *(uint8_t*)0x7fff001fefb4 = t195;
    *(uint8_t*)0x7fff001fefb3 = t196;
    *(uint8_t*)0x7fff001fefb2 = t197;
    *(uint8_t*)0x7fff001fefb1 = t198;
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

    // 0x1403ad66f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142644f7d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142644f8e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408ea7f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408ea805: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1408ea822: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe1293f7750088e6b;

    // 0x1408ea828: mov dword ptr [rbp - 0x148], edx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x1;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x1408ea83a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe1293f7750088e6c;

    // 0x1408ea840: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x1408ea872: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2904;

    // 0x1408ea87b: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2878;

    // 0x1408ea88c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2945;

    // 0x1408ea8e6: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1408ea92d: cmp qword ptr [rbp - 0x90], r15
    *(bytes<0>*)<sym> = v2945;

    // 0x1408ea954: cmp rcx, r15
    *(bytes<0>*)<sym> = v3025;

    // 0x1408ea968: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x15ade;

    // 0x1408ea975: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408ea9b3: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408ea9bf: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408ea9cf: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x3254ee;

    // 0x1408eaa23: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x6d;
    *(uint8_t*)0x7fff001fece6 = 0x3a;
    *(uint8_t*)0x7fff001fece5 = 0xbc;
    *(uint8_t*)0x7fff001fece4 = 0x95;
    *(uint8_t*)0x7fff001fece3 = 0x3b;
    *(uint8_t*)0x7fff001fece2 = 0x81;
    *(uint8_t*)0x7fff001fece1 = 0x5a;
    *(uint64_t*)0x7fff001fece0 = v3569;

    // 0x1408eaa9f: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3651;

    // 0x1408eaaf1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3bd3dd2b81fd890b;

    // 0x1408eab09: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3839;

    // 0x1408eab25: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v3863;

    // 0x1408eab62: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v3922;

    // 0x1408eab79: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
    *(uint64_t*)0x7fff001fee20 = v3945;

    // 0x1408eab8b: cmp r11, 8
    *(bytes<0>*)<sym> = t206;

    // 0x1408eab8f: mov esi, r14d
    *(bytes<0>*)<sym> = t207;

    // 0x1408eab92: adc esi, 0
    *(bytes<0>*)<sym> = t208;

    // 0x1408eab9b: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0xe;
    *(uint8_t*)0x7fff001fecde = 0xb3;
    *(uint8_t*)0x7fff001fecdd = 0x2c;
    *(uint8_t*)0x7fff001fecdc = 0x47;
    *(uint8_t*)0x7fff001fecdb = 0xb6;
    *(uint8_t*)0x7fff001fecda = 0xbb;
    *(uint8_t*)0x7fff001fecd9 = 0xf8;
    *(uint64_t*)0x7fff001fecd8 = v4003;

    // 0x1408eaba6: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t209;
    *(uint8_t*)0x7fff001fedae = t210;
    *(uint8_t*)0x7fff001fedad = t211;
    *(uint8_t*)0x7fff001fedac = t212;
    *(uint8_t*)0x7fff001fedab = t213;
    *(uint8_t*)0x7fff001fedaa = t214;
    *(uint8_t*)0x7fff001feda9 = t215;
    *(uint64_t*)0x7fff001feda8 = v4016;

    // 0x1408eabb1: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t216;
    *(uint8_t*)0x7fff001fec9e = t217;
    *(uint8_t*)0x7fff001fec9d = t218;
    *(uint8_t*)0x7fff001fec9c = t219;
    *(uint8_t*)0x7fff001fec9b = t220;
    *(uint8_t*)0x7fff001fec9a = t221;
    *(uint8_t*)0x7fff001fec99 = t222;
    *(uint64_t*)0x7fff001fec98 = v4029;

    // 0x1408eabbf: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t223;
    *(uint8_t*)0x7fff001fec96 = t224;
    *(uint8_t*)0x7fff001fec95 = t225;
    *(uint8_t*)0x7fff001fec94 = t226;
    *(uint8_t*)0x7fff001fec93 = t227;
    *(uint8_t*)0x7fff001fec92 = t228;
    *(uint8_t*)0x7fff001fec91 = t229;
    *(uint64_t*)0x7fff001fec90 = v4042;

    // 0x1408eabcd: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t230;
    *(uint8_t*)0x7fff001fed6e = t231;
    *(uint8_t*)0x7fff001fed6d = t232;
    *(uint8_t*)0x7fff001fed6c = t233;
    *(uint8_t*)0x7fff001fed6b = t234;
    *(uint8_t*)0x7fff001fed6a = t235;
    *(uint8_t*)0x7fff001fed69 = t236;
    *(uint64_t*)0x7fff001fed68 = v4055;

    // 0x1408eabdb: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t237;
    *(uint8_t*)0x7fff001fed16 = t238;
    *(uint8_t*)0x7fff001fed15 = t239;
    *(uint8_t*)0x7fff001fed14 = t240;
    *(uint8_t*)0x7fff001fed13 = t241;
    *(uint8_t*)0x7fff001fed12 = t242;
    *(uint8_t*)0x7fff001fed11 = t243;
    *(uint64_t*)0x7fff001fed10 = v4068;

    // 0x1408eabf0: mov qword ptr [r10 + rdx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x6d;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xbc;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x3b;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x5a;
    *(uint64_t*)0x7fff001ff008 = v3576;

    // 0x1408eac02: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4119;

    // 0x1408eac1f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4153;

    // 0x1408eac34: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1408eac3c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4207;

    // 0x1408eac49: cmp rcx, rax
    *(bytes<0>*)<sym> = v4236;

    // 0x1408eacc7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4395;

    // 0x1408eacdf: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4326;

    // 0x1408ead0b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4364;

    // 0x1408ead21: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4508;

    // 0x1408ead67: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408ead6d: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1408ead84: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4623;

    // 0x1408eadbb: cmp rcx, rax
    *(bytes<0>*)<sym> = t244;

    // 0x1408eadbe: mov r12d, r13d
    *(bytes<0>*)<sym> = t245;

    // 0x1408eadc1: adc r12d, 0
    *(bytes<0>*)<sym> = t246;

    // 0x1408eadee: cmp r9, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t247;

    // 0x1408eadf2: adc r14d, 0
    *(bytes<0>*)<sym> = t248;

    // 0x1408eae08: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4804;

    // 0x1408eae36: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4878;

    // 0x1408eae3c: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1408eaebd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eaed2: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v4945;

    // 0x1408eaefe: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5043;

    // 0x1408eaf11: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eaf57: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eaf5f: mov dword ptr [rbp - 0x144], edx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint32_t*)0x7fff001fecec = 0x1;

    // 0x1408eafa9: cmp r15, 0x18
    *(bytes<0>*)<sym> = t249;

    // 0x1408eafad: adc r13d, 0
    *(bytes<0>*)<sym> = t250;

    // 0x1408eafbd: mov dword ptr [rbp - 0x140], esi
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x1;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x1408eafce: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5395;

    // 0x1408eafe2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t251;
    *(uint8_t*)0x7fff001fedc6 = t252;
    *(uint8_t*)0x7fff001fedc5 = t253;
    *(uint8_t*)0x7fff001fedc4 = t254;
    *(uint8_t*)0x7fff001fedc3 = t255;
    *(uint8_t*)0x7fff001fedc2 = t256;
    *(uint8_t*)0x7fff001fedc1 = t257;
    *(uint64_t*)0x7fff001fedc0 = v5412;

    // 0x1408eafe9: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t258;
    *(uint8_t*)0x7fff001fedbe = t259;
    *(uint8_t*)0x7fff001fedbd = t260;
    *(uint8_t*)0x7fff001fedbc = t261;
    *(uint8_t*)0x7fff001fedbb = t262;
    *(uint8_t*)0x7fff001fedba = t263;
    *(uint8_t*)0x7fff001fedb9 = t264;
    *(uint64_t*)0x7fff001fedb8 = v5431;

    // 0x1408eb036: cmp r8, rsi
    *(bytes<0>*)<sym> = v5549;

    // 0x1408eb03d: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1408eb0c1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb0d5: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v5663;

    // 0x1408eb0fe: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v5725;

    // 0x1408eb111: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb151: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb164: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5931;

    // 0x1408eb18d: cmp rsi, 8
    *(bytes<0>*)<sym> = t265;

    // 0x1408eb191: mov r9d, ebx
    *(bytes<0>*)<sym> = t266;

    // 0x1408eb194: adc r9d, 0
    *(bytes<0>*)<sym> = t267;

    // 0x1408eb1cc: cmp rcx, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v6082;

    // 0x1408eb248: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1408eb27a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6217;

    // 0x1408eb292: mov dword ptr [rbp - 0x80], r10d
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x1408eb2a3: mov dword ptr [rbp - 0xb0], r10d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1408eb2e5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb2ec: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1408eb2fb: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1408eb30d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6478;

    // 0x1408eb323: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6515;

    // 0x1408eb35e: cmp rcx, rdi
    *(bytes<0>*)<sym> = t268;

    // 0x1408eb361: mov edx, ebx
    *(bytes<0>*)<sym> = t266;

    // 0x1408eb363: adc edx, 0
    *(bytes<0>*)<sym> = t269;

    // 0x1408eb371: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v6617;

    // 0x1408eb39f: cmp r8, rsi
    *(bytes<0>*)<sym> = v6698;

    // 0x1408eb3a6: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1408eb457: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6857;

    // 0x1408eb46e: mov dword ptr [rbp - 0x13c], edi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint32_t*)0x7fff001fecf4 = 0x1;

    // 0x1408eb4bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb4c3: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x1;
    *(uint32_t*)0x7fff001fecf8 = 0x1;

    // 0x1408eb4ee: cmp rdx, 0x18
    *(bytes<0>*)<sym> = t270;

    // 0x1408eb4f2: adc ebx, 0
    *(bytes<0>*)<sym> = t271;

    // 0x1408eb507: sub qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t272;
    *(uint8_t*)0x7fff001fedee = t273;
    *(uint8_t*)0x7fff001feded = t274;
    *(uint8_t*)0x7fff001fedec = t275;
    *(uint8_t*)0x7fff001fedeb = t276;
    *(uint8_t*)0x7fff001fedea = t277;
    *(uint8_t*)0x7fff001fede9 = t278;
    *(uint64_t*)0x7fff001fede8 = t69;

    // 0x1408eb52f: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1408eb53c: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7280;

    // 0x1408eb5b3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb5b9: mov dword ptr [rbp - 0x134], edx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint32_t*)0x7fff001fecfc = 0x1;

    // 0x1408eb601: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb607: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1408eb64f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb655: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x1408eb6d6: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0xda;
    *(uint8_t*)0x7fff001fecb6 = 0xfe;
    *(uint8_t*)0x7fff001fecb5 = 0x4d;
    *(uint8_t*)0x7fff001fecb4 = 0x5a;
    *(uint8_t*)0x7fff001fecb3 = 0x19;
    *(uint8_t*)0x7fff001fecb2 = 0xb1;
    *(uint8_t*)0x7fff001fecb1 = 0xfd;
    *(uint64_t*)0x7fff001fecb0 = v7782;

    // 0x1408eb70a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7851;

    // 0x1408eb73f: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v7915;

    // 0x1408eb750: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7936;

    // 0x1408eb768: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v7964;

    // 0x1408eb76f: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v7979;

    // 0x1408eb789: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x4d;
    *(uint8_t*)0x7fff001fecd6 = 0x8e;
    *(uint8_t*)0x7fff001fecd5 = 0x90;
    *(uint8_t*)0x7fff001fecd4 = 0xad;
    *(uint8_t*)0x7fff001fecd3 = 0x5d;
    *(uint8_t*)0x7fff001fecd2 = 0x17;
    *(uint8_t*)0x7fff001fecd1 = 0x20;
    *(uint64_t*)0x7fff001fecd0 = v8000;

    // 0x1408eb799: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v8031;

    // 0x1408eb7a7: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8058;

    // 0x1408eb7b2: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v8076;

    // 0x1408eb7b6: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x7b;

    // 0x1408eb7c3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8102;

    // 0x1408eb7cf: cmp rcx, r10
    *(bytes<0>*)<sym> = v7898;

    // 0x1408eb7d5: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1408eb8c3: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v8456;

    // 0x1408eb90f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb915: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1408eb953: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb991: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eb9a2: mov dword ptr [rbp - 0x28], r8d
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1408eba18: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8875;

    // 0x1408eba20: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8893;

    // 0x1408eba31: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v8912;

    // 0x1408eba45: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8933;

    // 0x1408eba67: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v8800;

    // 0x1408eba8c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9022;

    // 0x1408ebaa3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9047;

    // 0x1408ebaaa: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8966;

    // 0x1408ebabe: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9095;

    // 0x1408ebadf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9162;

    // 0x1408ebb09: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x41;
    *(uint8_t*)0x7fff001fedd6 = 0x53;
    *(uint8_t*)0x7fff001fedd5 = 0xfb;
    *(uint8_t*)0x7fff001fedd4 = 0xae;
    *(uint8_t*)0x7fff001fedd3 = 0xb4;
    *(uint8_t*)0x7fff001fedd2 = 0x96;
    *(uint8_t*)0x7fff001fedd1 = 0x97;
    *(uint64_t*)0x7fff001fedd0 = v9212;

    // 0x1408ebb20: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v9194;

    // 0x1408ebb43: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9285;

    // 0x1408ebb8e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x67;
    *(uint8_t*)0x7fff001fed76 = 0x7;
    *(uint8_t*)0x7fff001fed75 = 0xa4;
    *(uint8_t*)0x7fff001fed74 = 0xe3;
    *(uint8_t*)0x7fff001fed73 = 0x67;
    *(uint8_t*)0x7fff001fed72 = 0xd7;
    *(uint8_t*)0x7fff001fed71 = 0x6f;
    *(uint64_t*)0x7fff001fed70 = v9375;

    // 0x1408ebcf2: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0xd2;
    *(uint8_t*)0x7fff001fed96 = 0xb8;
    *(uint8_t*)0x7fff001fed95 = 0xde;
    *(uint8_t*)0x7fff001fed94 = 0x91;
    *(uint8_t*)0x7fff001fed93 = 0xae;
    *(uint8_t*)0x7fff001fed92 = 0x5e;
    *(uint8_t*)0x7fff001fed91 = 0xe1;
    *(uint64_t*)0x7fff001fed90 = v9793;

    // 0x1408ebcf9: or edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t279;

    // 0x1408ebcff: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9816;

    // 0x1408ebd60: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x64;
    *(uint8_t*)0x7fff001fede6 = 0x28;
    *(uint8_t*)0x7fff001fede5 = 0xf4;
    *(uint8_t*)0x7fff001fede4 = 0xd7;
    *(uint8_t*)0x7fff001fede3 = 0xf5;
    *(uint8_t*)0x7fff001fede2 = 0xfc;
    *(uint8_t*)0x7fff001fede1 = 0x1d;
    *(uint64_t*)0x7fff001fede0 = v9968;

    // 0x1408ebd9d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v10015;

    // 0x1408ebdb2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10054;

    // 0x1408ebddb: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t280;
    *(uint8_t*)0x7fff001fed16 = t281;
    *(uint8_t*)0x7fff001fed15 = t282;
    *(uint8_t*)0x7fff001fed14 = t283;
    *(uint8_t*)0x7fff001fed13 = t284;
    *(uint8_t*)0x7fff001fed12 = t285;
    *(uint8_t*)0x7fff001fed11 = t286;
    *(uint64_t*)0x7fff001fed10 = v10090;

    // 0x1408ebdec: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10121;

    // 0x1408ebdfc: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10048;

    // 0x1408ebe39: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10215;

    // 0x1408ebe68: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t287;
    *(uint8_t*)0x7fff001fedce = t288;
    *(uint8_t*)0x7fff001fedcd = t289;
    *(uint8_t*)0x7fff001fedcc = t290;
    *(uint8_t*)0x7fff001fedcb = t291;
    *(uint8_t*)0x7fff001fedca = t292;
    *(uint8_t*)0x7fff001fedc9 = t293;
    *(uint64_t*)0x7fff001fedc8 = v10267;

    // 0x1408ebe7a: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10294;

    // 0x1408ebe8f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x42;
    *(uint8_t*)0x7fff001fed8e = 0xdb;
    *(uint8_t*)0x7fff001fed8d = 0x38;
    *(uint8_t*)0x7fff001fed8c = 0x85;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0x8f;
    *(uint8_t*)0x7fff001fed89 = 0x6c;
    *(uint64_t*)0x7fff001fed88 = v10321;

    // 0x1408ebedb: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = 0x64;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0xf4;
    *(uint8_t*)0x7fff001fee44 = 0xd7;
    *(uint8_t*)0x7fff001fee43 = 0xf5;
    *(uint8_t*)0x7fff001fee42 = 0xfc;
    *(uint8_t*)0x7fff001fee41 = 0x1d;
    *(uint64_t*)0x7fff001fee40 = v10416;

    // 0x1408ebede: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t298;
    *(uint8_t*)0x7fff001fee4a = t299;
    *(uint8_t*)0x7fff001fee49 = t300;
    *(uint64_t*)0x7fff001fee48 = v10406;

    // 0x1408ebf0b: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10286;

    // 0x1408ebf12: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10288;

    // 0x1408ebf1f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t301;
    *(uint8_t*)0x7fff001fedfe = t302;
    *(uint8_t*)0x7fff001fedfd = t303;
    *(uint8_t*)0x7fff001fedfc = t304;
    *(uint8_t*)0x7fff001fedfb = t305;
    *(uint8_t*)0x7fff001fedfa = t306;
    *(uint8_t*)0x7fff001fedf9 = t307;
    *(uint64_t*)0x7fff001fedf8 = v10519;

    // 0x1408ebf31: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10350;

    // 0x1408ebf4f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10589;

    // 0x1408ebf60: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10624;

    // 0x1408ebf6b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10639;

    // 0x1408ebf86: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10680;

    // 0x1408ebfad: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10718;

    // 0x1408ebff9: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10773;

    // 0x1408ec015: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10820;

    // 0x1408ec050: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10897;

    // 0x1408ec05c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10914;

    // 0x1408ec06a: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10945;

    // 0x1408ec082: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10978;

    // 0x1408ec0cb: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t308;
    *(uint8_t*)0x7fff001fee76 = t309;
    *(uint8_t*)0x7fff001fee75 = t310;
    *(uint8_t*)0x7fff001fee74 = t311;
    *(uint8_t*)0x7fff001fee73 = t312;
    *(uint8_t*)0x7fff001fee72 = t313;
    *(uint8_t*)0x7fff001fee71 = t314;
    *(uint64_t*)0x7fff001fee70 = v11068;

    // 0x1408ec123: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v11155;

    // 0x1408ec163: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x6d;
    *(uint8_t*)0x7fff001fef36 = 0x3a;
    *(uint8_t*)0x7fff001fef35 = 0xbc;
    *(uint8_t*)0x7fff001fef34 = 0x95;
    *(uint8_t*)0x7fff001fef33 = 0x3b;
    *(uint8_t*)0x7fff001fef32 = 0x81;
    *(uint8_t*)0x7fff001fef31 = 0x5a;
    *(uint64_t*)0x7fff001fef30 = v11258;

    // 0x1408ec1df: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
    *(uint64_t*)0x7fff001fefb0 = v11411;

    // 0x1408ec279: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xcf;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0xe0;
    *(uint8_t*)0x7fff001fefdc = 0x27;
    *(uint8_t*)0x7fff001fefdb = 0x62;
    *(uint8_t*)0x7fff001fefda = 0x59;
    *(uint8_t*)0x7fff001fefd9 = 0x5a;
    *(uint64_t*)0x7fff001fefd8 = v11612;

    // 0x1403ec77a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ec77f;

    // 0x1403ec787: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ec78b;

    // 0x6d3abc953b816c4e: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = 0x6e;
```
