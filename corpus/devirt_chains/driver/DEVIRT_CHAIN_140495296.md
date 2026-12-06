# Devirtualized pseudocode — chain driver_140495296

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140495296` |
| seed | `0x8722a15d1321f51a` |
| insns_emulated | `4000` |
| expected_insns | `725` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9749bcb8abc98f19` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 687 |
| raw mem_writes | 7450 |
| stmts after lifting | 8137 |
| constant-only writes before fold | 7520 |
| constant-only writes after fold  | 7520 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6927 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x9749bcb8abc975ff
   rcx = 0x7fff001ff070
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9749bcb8abc98f1b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v3001), 0x0)
    t2 = (v3408 - v3066)
    t3 = (v3423 + v3415)
    t4 = zext<?>(v3540)
    t5 = concat(extract<63:8>(v3541), 0x0)
    t6 = (v4371 ^ v4367)
    t7 = (v4373 * v4367)
    t8 = (v4384 >> 0x3c)
    t9 = (v4393 >> 0x20)
   t10 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
   t11 = (v4402 ^ v4380)
   t12 = (v4416 * v4367)
   t13 = (v4429 ^ v4427)
   t14 = (v4431 * v4427)
   t15 = (v4442 >> 0x3c)
   t16 = (v4451 >> 0x20)
   t17 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
   t18 = (v4460 ^ v4438)
   t19 = (v4467 * v4427)
   t20 = (v4423 ^ v4474)
   t21 = (v4485 + v4478)
   t22 = (v4497 ^ v4495)
   t23 = (v4499 * v4495)
   t24 = (v4510 >> 0x3c)
   t25 = (v4519 >> 0x20)
   t26 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t27 = (v4528 ^ v4506)
   t28 = (v4535 * v4495)
   t29 = (v4542 ^ v4474)
   t30 = (v4555 ^ v4553)
   t31 = (v4557 * v4553)
   t32 = (v4568 >> 0x3c)
   t33 = (v4577 >> 0x20)
   t34 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t35 = (v4593 ^ v4546)
   t36 = (v4586 ^ v4564)
   t37 = (v4602 * v4553)
   t38 = (v4609 ^ v4474)
   t39 = (v4620 ^ v4613)
   t40 = (v4622 | v4595)
   t41 = concat(0x0, ((v4687 == 1) ? 0x1 : 0x0))
   t42 = (v4693 ^ v4691)
   t43 = (v4695 * v4691)
   t44 = (v4706 >> 0x3c)
   t45 = (v4715 >> 0x20)
   t46 = (v4717 >> (zext<64>(extract<7:0>(v4708)) & 0x3f))
   t47 = (v4724 ^ v4702)
   t48 = (v4744 * v4691)
   t49 = (v4751 ^ v4474)
   t50 = concat(0x0, ((v4777 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4823)
   t52 = (v4487 * v4824)
   t53 = (v5030 - v5013)
   t54 = (v5053 + v5013)
   t55 = (v5241 - v5248)
   t56 = (v5264 + v5256)
   t57 = (v5282 ^ v5278)
   t58 = (v5284 * v5278)
   t59 = (v5295 >> 0x3c)
   t60 = (v5304 >> 0x20)
   t61 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t62 = (v5320 - v5248)
   t63 = (v5313 ^ v5291)
   t64 = (v5338 * v5278)
   t65 = (v5351 ^ v5349)
   t66 = (v5353 * v5349)
   t67 = (v5364 >> 0x3c)
   t68 = (v5373 >> 0x20)
   t69 = (v5375 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
   t70 = (v5382 ^ v5360)
   t71 = (v5389 * v5349)
   t72 = (v5345 ^ v5396)
   t73 = (v5409 ^ v5407)
   t74 = (v5411 * v5407)
   t75 = (v5422 >> 0x3c)
   t76 = (v5431 >> 0x20)
   t77 = (v5433 >> (zext<64>(extract<7:0>(v5424)) & 0x3f))
   t78 = (v5447 ^ v5400)
   t79 = (v5440 ^ v5418)
   t80 = (v5456 * v5407)
   t81 = (v5463 ^ v5396)
   t82 = (v5474 ^ v5467)
   t83 = (v5476 | v5449)
   t84 = (v5492 ^ v5490)
   t85 = (v5494 * v5490)
   t86 = (v5505 >> 0x3c)
   t87 = (v5514 >> 0x20)
   t88 = (v5516 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
   t89 = (v5523 ^ v5501)
   t90 = (v5530 * v5490)
   t91 = (v5537 ^ v5396)
   t92 = (v5548 ^ v5541)
   t93 = (v5550 | v5483)
   t94 = concat(0x0, ((v5597 == 1) ? 0x1 : 0x0))
   t95 = (v5609 ^ v5607)
   t96 = (v5611 * v5607)
   t97 = (v5622 >> 0x3c)
   t98 = (v5631 >> 0x20)
   t99 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
  t100 = (v5640 ^ v5618)
  t101 = (v5669 * v5607)
  t102 = (v5676 ^ v5396)
  t103 = (v5687 - v5248)
  t104 = (v5713 + v5705)
  t105 = (v5248 + v2792)
  t106 = (v5747 + v5739)
  t107 = (v5780 - v5782)
  t108 = (v5784 - v5773)
  t109 = (v5800 + v5792)
  t110 = (v6088 * v3068)
  t111 = (v6102 + v6096)
  t112 = (v6110 ^ v3001)
  t113 = (v6125 * v6118)
  t114 = (v6131 * v6118)
  t115 = (v6133 + v3053)
  t116 = (v6145 * v6147)
  t117 = (v6153 * v6147)
  t118 = (v6147 | v6159)
  t119 = (v6177 * v6137)
  t120 = (v6184 + v6127)
  t121 = (v5680 + v6232)
  t122 = (v6262 + v6254)
  t123 = (v6320 + v6155)
  t124 = (v6155 - v6330)
  t125 = (v6342 + v6334)
  t126 = (v6149 + v6232)
  t127 = (v6356 + v6330)
  t128 = (v6380 + v6372)
  t129 = (v6382 + v5761)
  t130 = extract<63:56>(v2048)
  t131 = extract<55:48>(v2048)
  t132 = extract<47:40>(v2048)
  t133 = extract<39:32>(v2048)
  t134 = extract<31:24>(v2048)
  t135 = extract<23:16>(v2048)
  t136 = extract<15:8>(v2048)
  t137 = extract<63:56>(v2050)
  t138 = extract<55:48>(v2050)
  t139 = extract<47:40>(v2050)
  t140 = extract<39:32>(v2050)
  t141 = extract<31:24>(v2050)
  t142 = extract<23:16>(v2050)
  t143 = extract<15:8>(v2050)
  t144 = extract<63:56>(v2054)
  t145 = extract<55:48>(v2054)
  t146 = extract<47:40>(v2054)
  t147 = extract<39:32>(v2054)
  t148 = extract<31:24>(v2054)
  t149 = extract<23:16>(v2054)
  t150 = extract<15:8>(v2054)
  t151 = extract<63:56>(v2058)
  t152 = extract<55:48>(v2058)
  t153 = extract<47:40>(v2058)
  t154 = extract<39:32>(v2058)
  t155 = extract<31:24>(v2058)
  t156 = extract<23:16>(v2058)
  t157 = extract<15:8>(v2058)
  t158 = extract<63:56>(v2056)
  t159 = extract<55:48>(v2056)
  t160 = extract<47:40>(v2056)
  t161 = extract<39:32>(v2056)
  t162 = extract<31:24>(v2056)
  t163 = extract<23:16>(v2056)
  t164 = extract<15:8>(v2056)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2053)
  t173 = extract<55:48>(v2053)
  t174 = extract<47:40>(v2053)
  t175 = extract<39:32>(v2053)
  t176 = extract<31:24>(v2053)
  t177 = extract<23:16>(v2053)
  t178 = extract<15:8>(v2053)
  t179 = extract<63:56>(v2055)
  t180 = extract<55:48>(v2055)
  t181 = extract<47:40>(v2055)
  t182 = extract<39:32>(v2055)
  t183 = extract<31:24>(v2055)
  t184 = extract<23:16>(v2055)
  t185 = extract<15:8>(v2055)
  t186 = extract<63:56>(v2057)
  t187 = extract<55:48>(v2057)
  t188 = extract<47:40>(v2057)
  t189 = extract<39:32>(v2057)
  t190 = extract<31:24>(v2057)
  t191 = extract<23:16>(v2057)
  t192 = extract<15:8>(v2057)
  t193 = extract<63:56>(v2403)
  t194 = extract<55:48>(v2403)
  t195 = extract<47:40>(v2403)
  t196 = extract<39:32>(v2403)
  t197 = extract<31:24>(v2403)
  t198 = extract<23:16>(v2403)
  t199 = extract<15:8>(v2403)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<63:56>(v2805)
  t215 = extract<55:48>(v2805)
  t216 = extract<47:40>(v2805)
  t217 = extract<39:32>(v2805)
  t218 = extract<31:24>(v2805)
  t219 = extract<23:16>(v2805)
  t220 = extract<15:8>(v2805)
  t221 = extract<63:56>(v2929)
  t222 = extract<55:48>(v2929)
  t223 = extract<47:40>(v2929)
  t224 = extract<39:32>(v2929)
  t225 = extract<31:24>(v2929)
  t226 = extract<23:16>(v2929)
  t227 = extract<15:8>(v2929)
  t228 = extract<63:56>(v2950)
  t229 = extract<55:48>(v2950)
  t230 = extract<47:40>(v2950)
  t231 = extract<39:32>(v2950)
  t232 = extract<31:24>(v2950)
  t233 = extract<23:16>(v2950)
  t234 = extract<15:8>(v2950)
  t235 = extract<63:56>(v2969)
  t236 = extract<55:48>(v2969)
  t237 = extract<47:40>(v2969)
  t238 = extract<39:32>(v2969)
  t239 = extract<31:24>(v2969)
  t240 = extract<23:16>(v2969)
  t241 = extract<15:8>(v2969)
  t242 = extract<63:56>(v3001)
  t243 = extract<55:48>(v3001)
  t244 = extract<47:40>(v3001)
  t245 = extract<39:32>(v3001)
  t246 = extract<31:24>(v3001)
  t247 = extract<23:16>(v3001)
  t248 = extract<15:8>(v3001)
  t249 = extract<63:56>(v3014)
  t250 = extract<55:48>(v3014)
  t251 = extract<47:40>(v3014)
  t252 = extract<39:32>(v3014)
  t253 = extract<31:24>(v3014)
  t254 = extract<23:16>(v3014)
  t255 = extract<15:8>(v3014)
  t256 = extract<63:56>(v3053)
  t257 = extract<55:48>(v3053)
  t258 = extract<47:40>(v3053)
  t259 = extract<39:32>(v3053)
  t260 = extract<31:24>(v3053)
  t261 = extract<23:16>(v3053)
  t262 = extract<15:8>(v3053)
  t263 = extract<63:56>(v3068)
  t264 = extract<55:48>(v3068)
  t265 = extract<47:40>(v3068)
  t266 = extract<39:32>(v3068)
  t267 = extract<31:24>(v3068)
  t268 = extract<23:16>(v3068)
  t269 = extract<15:8>(v3068)
  t270 = extract<63:56>(v3066)
  t271 = extract<55:48>(v3066)
  t272 = extract<47:40>(v3066)
  t273 = extract<39:32>(v3066)
  t274 = extract<31:24>(v3066)
  t275 = extract<23:16>(v3066)
  t276 = extract<15:8>(v3066)
  t277 = extract<63:56>(v3437)
  t278 = extract<55:48>(v3437)
  t279 = extract<47:40>(v3437)
  t280 = extract<39:32>(v3437)
  t281 = extract<31:24>(v3437)
  t282 = extract<23:16>(v3437)
  t283 = extract<15:8>(v3437)
  t284 = extract<31:0>(v3312)
  t285 = (v4755 - v4762)
  t286 = (extract<31:0>(v4781) & extract<31:0>(v4689))
  t287 = extract<63:56>(v4824)
  t288 = extract<55:48>(v4824)
  t289 = extract<47:40>(v4824)
  t290 = extract<39:32>(v4824)
  t291 = extract<31:24>(v4823)
  t292 = extract<23:16>(v4823)
  t293 = extract<15:8>(v4823)
  t294 = extract<63:56>(v5761)
  t295 = extract<55:48>(v5761)
  t296 = extract<47:40>(v5761)
  t297 = extract<39:32>(v5761)
  t298 = extract<31:24>(v5761)
  t299 = extract<23:16>(v5761)
  t300 = extract<15:8>(v5761)
  t301 = extract<63:56>(v6188)
  t302 = extract<55:48>(v6188)
  t303 = extract<47:40>(v6188)
  t304 = extract<39:32>(v6188)
  t305 = extract<31:24>(v6188)
  t306 = extract<23:16>(v6188)
  t307 = extract<15:8>(v6188)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b25354: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140abe7b3: mov rbp, rsp
    rbp = v2770;

    // 0x140abe7bd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140abe7c5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140abe7d1: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140abe7d9: mov rsi, r12
    rsi = v2673;

    // 0x140abe7dc: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140abe80c: mov rax, r9
    rax = v2818;

    // 0x140abe84e: mov r8, qword ptr [rsi + 0x30]
    r8 = v2050;

    // 0x140abe852: add r8, rcx
    r8 = v2927;

    // 0x140abe85c: mov r8, qword ptr [rsi + 0xe8]
    r8 = v2051;

    // 0x140abe863: add r8, rcx
    r8 = v2948;

    // 0x140abe86d: add rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x140abe883: mov r11, qword ptr [rsi + 0x50]
    r11 = v2054;

    // 0x140abe88e: mov r8, qword ptr [rsi + 0x88]
    r8 = v2058;

    // 0x140abe899: mov r14, qword ptr [rsi + 0xc0]
    r14 = v2390;

    // 0x140abe8a7: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x140abe8b2: mov r10, qword ptr [rsi + 0x100]
    r10 = v2055;

    // 0x140abe8c0: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x140abe8c7: mov rbx, qword ptr [rsi + 0x150]
    rbx = v2403;

    // 0x140abe99f: setb r11b
    r11 = t1;

    // 0x140abe9e5: mov r10, rdi
    r10 = v2822;

    // 0x140abe9f8: mov r13, rdi
    r13 = v3385;

    // 0x140abea0c: sub rsi, rcx
    rsi = t2;

    // 0x140abea19: add rdi, rsi
    rdi = t3;

    // 0x140abea20: add rdi, rcx
    rdi = v3066;

    // 0x140abea23: imul rdx, r8
    rdx = v3356;

    // 0x140abea2b: mov rcx, r13
    rcx = v3393;

    // 0x140abea4c: mov rcx, r12
    rcx = v2852;

    // 0x140abea52: mov rdx, rcx
    rdx = v3512;

    // 0x140abea65: mov edx, r11d
    rdx = t4;

    // 0x140abea68: or dl, r15b
    rdx = t5;

    // 0x140abea6b: mov r13, r15
    r13 = v2841;

    // 0x140abea7c: add rbx, rsi
    rbx = v3569;

    // 0x140abea8c: mov rsi, rcx
    rsi = v3512;

    // 0x140abeaad: add r11, rdi
    r11 = v3618;

    // 0x140abead8: add rdi, rsi
    rdi = v3687;

    // 0x140abeb13: imul rdx, r8
    rdx = v3744;

    // 0x140abeb2b: mov r9, rcx
    r9 = v3802;

    // 0x140abeb33: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3040;

    // 0x140abeb37: mov rcx, rsi
    rcx = v3814;

    // 0x140abeb3d: mov rax, rsi
    rax = v3814;

    // 0x140abeb40: mov r12, rsi
    r12 = v3814;

    // 0x140abeb51: mov rdx, r11
    rdx = v3843;

    // 0x140abeb5f: mov r8, r15
    r8 = v3856;

    // 0x140abeb6d: add r8, r14
    r8 = v3869;

    // 0x140abeb70: mov rdi, r8
    rdi = v3873;

    // 0x140abeb73: add r8, rdx
    r8 = v3849;

    // 0x140abebdb: mov rcx, r12
    rcx = v3827;

    // 0x140abebf4: mov rax, rsi
    rax = v3915;

    // 0x140abec15: mov r14, qword ptr [rbp - 0x10]
    r14 = v2988;

    // 0x140abecab: mov r10, qword ptr [rbp - 0x20]
    r10 = v3014;

    // 0x140abecaf: mov rdi, r10
    rdi = v4369;

    // 0x140abecb2: xor rdi, rsi
    rdi = t6;

    // 0x140abecb5: imul rdi, rsi
    rdi = t7;

    // 0x140abecb9: mov rcx, rdi
    rcx = v4380;

    // 0x140abecbc: shr rcx, 0x3c
    rcx = t8;

    // 0x140abecc0: mov rdx, rdi
    rdx = v4380;

    // 0x140abecc3: shr rdx, 0x20
    rdx = t9;

    // 0x140abecc7: shr rdx, cl
    rdx = t10;

    // 0x140abeccd: xor rdx, rdi
    rdx = t11;

    // 0x140abecd0: imul rdx, rsi
    rdx = t12;

    // 0x140abecde: mov rdi, r10
    rdi = v4369;

    // 0x140abece1: xor rdi, rsi
    rdi = t13;

    // 0x140abece4: imul rdi, rsi
    rdi = t14;

    // 0x140abece8: mov rcx, rdi
    rcx = v4438;

    // 0x140abeceb: shr rcx, 0x3c
    rcx = t15;

    // 0x140abecef: mov rax, rdi
    rax = v4438;

    // 0x140abecf2: shr rax, 0x20
    rax = t16;

    // 0x140abecf6: shr rax, cl
    rax = t17;

    // 0x140abecf9: xor rax, rdi
    rax = t18;

    // 0x140abecfc: imul rax, rsi
    rax = t19;

    // 0x140abed00: xor rdx, rax
    rdx = t20;

    // 0x140abed0d: add r8, rdx
    r8 = t21;

    // 0x140abed1a: mov rdi, r10
    rdi = v4369;

    // 0x140abed1d: xor rdi, rsi
    rdi = t22;

    // 0x140abed20: imul rdi, rsi
    rdi = t23;

    // 0x140abed24: mov rcx, rdi
    rcx = v4506;

    // 0x140abed27: shr rcx, 0x3c
    rcx = t24;

    // 0x140abed2b: mov rdx, rdi
    rdx = v4506;

    // 0x140abed2e: shr rdx, 0x20
    rdx = t25;

    // 0x140abed32: shr rdx, cl
    rdx = t26;

    // 0x140abed35: xor rdx, rdi
    rdx = t27;

    // 0x140abed38: imul rdx, rsi
    rdx = t28;

    // 0x140abed3c: xor rdx, rax
    rdx = t29;

    // 0x140abed49: mov rdi, r10
    rdi = v4369;

    // 0x140abed4c: xor rdi, rsi
    rdi = t30;

    // 0x140abed4f: imul rdi, rsi
    rdi = t31;

    // 0x140abed53: mov rcx, rdi
    rcx = v4564;

    // 0x140abed56: shr rcx, 0x3c
    rcx = t32;

    // 0x140abed5a: mov r9, rdi
    r9 = v4564;

    // 0x140abed5d: shr r9, 0x20
    r9 = t33;

    // 0x140abed61: shr r9, cl
    r9 = t34;

    // 0x140abed6e: xor rcx, rdx
    rcx = t35;

    // 0x140abed71: xor r9, rdi
    r9 = t36;

    // 0x140abed74: imul r9, rsi
    r9 = t37;

    // 0x140abed78: xor r9, rax
    r9 = t38;

    // 0x140abed85: xor rsi, r9
    rsi = t39;

    // 0x140abed88: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3385;

    // 0x140abed93: mov r13, qword ptr [rbp - 0x58]
    r13 = v2841;

    // 0x140abed9b: add rdx, r11
    rdx = v4409;

    // 0x140abeda4: or rsi, rcx
    rsi = t40;

    // 0x140abeda7: sete dl
    rdx = t41;

    // 0x140abedb4: mov r9, r10
    r9 = v4369;

    // 0x140abedb7: xor r9, rsi
    r9 = t42;

    // 0x140abedba: imul r9, rsi
    r9 = t43;

    // 0x140abedbe: mov rcx, r9
    rcx = v4702;

    // 0x140abedc1: shr rcx, 0x3c
    rcx = t44;

    // 0x140abedc5: mov rdi, r9
    rdi = v4702;

    // 0x140abedc8: shr rdi, 0x20
    rdi = t45;

    // 0x140abedcc: shr rdi, cl
    rdi = t46;

    // 0x140abedd9: mov r10, r14
    r10 = v4112;

    // 0x140abeddc: mov r11, qword ptr [rbp - 0x18]
    r11 = v3637;

    // 0x140abede4: xor rdi, r9
    rdi = t47;

    // 0x140abede7: imul rdi, rsi
    rdi = t48;

    // 0x140abedeb: xor rdi, rax
    rdi = t49;

    // 0x140abedfd: sete cl
    rcx = t50;

    // 0x140abee00: mov r9, rcx
    r9 = v4779;

    // 0x140abee0d: mov rdi, r12
    rdi = v3827;

    // 0x140abee10: xor rdi, rsi
    rdi = v4783;

    // 0x140abee17: mov rcx, rdi
    rcx = v4794;

    // 0x140abee1e: mov rax, rdi
    rax = v4794;

    // 0x140abee28: and r9d, edx
    r9 = t51;

    // 0x140abee40: mov rsi, r12
    rsi = v3827;

    // 0x140abee43: xor rsi, rdx
    rsi = v4853;

    // 0x140abee4a: mov rcx, rsi
    rcx = v4864;

    // 0x140abee51: mov rdi, rsi
    rdi = v4864;

    // 0x140abee72: mov rbx, rcx
    rbx = v4913;

    // 0x140abee83: mov rsi, r12
    rsi = v3827;

    // 0x140abee86: xor rsi, rdx
    rsi = v4933;

    // 0x140abee8d: mov rcx, rsi
    rcx = v4944;

    // 0x140abee94: mov rdi, rsi
    rdi = v4944;

    // 0x140abeeb5: mov rdx, rcx
    rdx = v4993;

    // 0x140abeebc: imul r8, r9
    r8 = t52;

    // 0x140abeec0: mov r11, qword ptr [rbp - 0x28]
    r11 = v3335;

    // 0x140abeec7: mov r15, qword ptr [rbp - 0x48]
    r15 = v3373;

    // 0x140abeed8: sub rsi, r8
    rsi = t53;

    // 0x140abeee2: imul rsi, rcx
    rsi = v5032;

    // 0x140abeee6: mov rcx, rbx
    rcx = v4920;

    // 0x140abeef9: mov r9, r12
    r9 = v3827;

    // 0x140abeefc: xor r9, rdi
    r9 = v5068;

    // 0x140abef03: mov rcx, r9
    rcx = v5079;

    // 0x140abef0a: mov rbx, r9
    rbx = v5079;

    // 0x140abef1e: mov r14, qword ptr [rbp - 0x30]
    r14 = v3695;

    // 0x140abef52: mov r10, rdi
    r10 = v5170;

    // 0x140abef63: mov rdi, r12
    rdi = v3827;

    // 0x140abef66: xor rdi, rdx
    rdi = v5190;

    // 0x140abef6d: mov rcx, rdi
    rcx = v5201;

    // 0x140abef74: mov r9, rdi
    r9 = v5201;

    // 0x140abef88: add rsi, r8
    rsi = t54;

    // 0x140abef8b: sub r9, rsi
    r9 = t55;

    // 0x140abef98: add r8, r9
    r8 = t56;

    // 0x140abefa9: mov r12, qword ptr [rbp - 0x90]
    r12 = v2805;

    // 0x140abefb0: mov r9, r12
    r9 = v5280;

    // 0x140abefb3: xor r9, rax
    r9 = t57;

    // 0x140abefb6: imul r9, rax
    r9 = t58;

    // 0x140abefba: mov rcx, r9
    rcx = v5291;

    // 0x140abefbd: shr rcx, 0x3c
    rcx = t59;

    // 0x140abefc1: mov rdx, r9
    rdx = v5291;

    // 0x140abefc4: shr rdx, 0x20
    rdx = t60;

    // 0x140abefc8: shr rdx, cl
    rdx = t61;

    // 0x140abefd5: sub rdi, rsi
    rdi = t62;

    // 0x140abefd8: sub rdi, r8
    rdi = v5322;

    // 0x140abefdb: xor rdx, r9
    rdx = t63;

    // 0x140abefde: imul rdx, rax
    rdx = t64;

    // 0x140abefec: mov rbx, r12
    rbx = v5280;

    // 0x140abefef: xor rbx, r9
    rbx = t65;

    // 0x140abeff2: imul rbx, r9
    rbx = t66;

    // 0x140abeff6: mov rcx, rbx
    rcx = v5360;

    // 0x140abeff9: shr rcx, 0x3c
    rcx = t67;

    // 0x140abeffd: mov rax, rbx
    rax = v5360;

    // 0x140abf000: shr rax, 0x20
    rax = t68;

    // 0x140abf004: shr rax, cl
    rax = t69;

    // 0x140abf007: xor rax, rbx
    rax = t70;

    // 0x140abf00a: imul rax, r9
    rax = t71;

    // 0x140abf00e: xor rdx, rax
    rdx = t72;

    // 0x140abf01b: mov rbx, r12
    rbx = v5280;

    // 0x140abf01e: xor rbx, r9
    rbx = t73;

    // 0x140abf021: imul rbx, r9
    rbx = t74;

    // 0x140abf025: mov rcx, rbx
    rcx = v5418;

    // 0x140abf028: shr rcx, 0x3c
    rcx = t75;

    // 0x140abf02c: mov r14, rbx
    r14 = v5418;

    // 0x140abf02f: shr r14, 0x20
    r14 = t76;

    // 0x140abf033: shr r14, cl
    r14 = t77;

    // 0x140abf040: xor rcx, rdx
    rcx = t78;

    // 0x140abf043: xor r14, rbx
    r14 = t79;

    // 0x140abf046: imul r14, r9
    r14 = t80;

    // 0x140abf04a: xor r14, rax
    r14 = t81;

    // 0x140abf057: xor rdx, r14
    rdx = t82;

    // 0x140abf05a: or rdx, rcx
    rdx = t83;

    // 0x140abf067: mov rbx, r12
    rbx = v5280;

    // 0x140abf06a: xor rbx, r9
    rbx = t84;

    // 0x140abf06d: imul rbx, r9
    rbx = t85;

    // 0x140abf071: mov rcx, rbx
    rcx = v5501;

    // 0x140abf074: shr rcx, 0x3c
    rcx = t86;

    // 0x140abf078: mov r14, rbx
    r14 = v5501;

    // 0x140abf07b: shr r14, 0x20
    r14 = t87;

    // 0x140abf07f: shr r14, cl
    r14 = t88;

    // 0x140abf082: xor r14, rbx
    r14 = t89;

    // 0x140abf085: imul r14, r9
    r14 = t90;

    // 0x140abf089: xor r14, rax
    r14 = t91;

    // 0x140abf096: xor rcx, r14
    rcx = t92;

    // 0x140abf099: mov r9, r13
    r9 = v4650;

    // 0x140abf0b1: or rcx, rdx
    rcx = t93;

    // 0x140abf0bb: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3777;

    // 0x140abf0c3: sete r10b
    r10 = t94;

    // 0x140abf0d1: mov r13, r12
    r13 = v5280;

    // 0x140abf0d4: xor r13, r14
    r13 = t95;

    // 0x140abf0d7: imul r13, r14
    r13 = t96;

    // 0x140abf0db: mov rcx, r13
    rcx = v5618;

    // 0x140abf0de: shr rcx, 0x3c
    rcx = t97;

    // 0x140abf0e2: mov rdx, r13
    rdx = v5618;

    // 0x140abf0e5: shr rdx, 0x20
    rdx = t98;

    // 0x140abf0e9: shr rdx, cl
    rdx = t99;

    // 0x140abf0ec: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3891;

    // 0x140abf0f0: mov r15, qword ptr [rbp - 0x38]
    r15 = v4656;

    // 0x140abf0fb: xor rdx, r13
    rdx = t100;

    // 0x140abf0fe: imul rdx, r14
    rdx = t101;

    // 0x140abf102: xor rdx, rax
    rdx = t102;

    // 0x140abf105: mov rax, rdx
    rax = v5680;

    // 0x140abf108: sub rax, rsi
    rax = t103;

    // 0x140abf10b: sub rax, r8
    rax = v5689;

    // 0x140abf10e: sub rax, rdi
    rax = v5697;

    // 0x140abf11b: add rbx, rax
    rbx = t104;

    // 0x140abf11e: add rsi, qword ptr [rbp - 0x50]
    rsi = t105;

    // 0x140abf122: add rsi, r8
    rsi = v5723;

    // 0x140abf125: add rsi, rdi
    rsi = v5731;

    // 0x140abf132: add r13, rsi
    r13 = t106;

    // 0x140abf139: add r13, rbx
    r13 = v5749;

    // 0x140abf146: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3373;

    // 0x140abf14d: mov rax, r12
    rax = v5280;

    // 0x140abf150: mov r12, qword ptr [rbp - 0x88]
    r12 = v2818;

    // 0x140abf157: sub rax, r12
    rax = t107;

    // 0x140abf15a: sub rax, rsi
    rax = t108;

    // 0x140abf167: add rdi, rax
    rdi = t109;

    // 0x140abf16a: mov r8, qword ptr [rbp - 0x28]
    r8 = v5146;

    // 0x140abf172: mov r9, r10
    r9 = v5662;

    // 0x140abf175: or r9, r11
    r9 = v5568;

    // 0x140abf17a: mov rax, rcx
    rax = v5771;

    // 0x140abf191: mov rcx, r12
    rcx = v5782;

    // 0x140abf1ab: or rsi, r9
    rsi = v5821;

    // 0x140abf1b2: add r11, rdi
    r11 = v5864;

    // 0x140abf1b5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2820;

    // 0x140abf1d6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2929;

    // 0x140abf1e1: add r8, rdi
    r8 = v5933;

    // 0x140abf207: add r11, rcx
    r11 = v5860;

    // 0x140abf212: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2950;

    // 0x140abf21d: add r8, rdi
    r8 = v5933;

    // 0x140abf228: mov r8, qword ptr [rbp - 0x40]
    r8 = v3040;

    // 0x140abf22c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4409;

    // 0x140abf237: add r8, rcx
    r8 = v6035;

    // 0x140abf269: imul rbx, qword ptr [rbp - 0xa0]
    rbx = t110;

    // 0x140abf27e: add r14, rbx
    r14 = t111;

    // 0x140abf281: xor r14, qword ptr [rbp - 0xc8]
    r14 = t112;

    // 0x140abf292: imul r8, r14
    r8 = t113;

    // 0x140abf2a0: imul r11, r14
    r11 = t114;

    // 0x140abf2a4: add r11, qword ptr [rbp - 0xd0]
    r11 = t115;

    // 0x140abf2b5: mov r15, qword ptr [rbp - 0x20]
    r15 = v4824;

    // 0x140abf2b9: imul rbx, r15
    rbx = t116;

    // 0x140abf2c7: imul r14, r15
    r14 = t117;

    // 0x140abf2cb: mov rax, qword ptr [rbp - 0x18]
    rax = v5040;

    // 0x140abf2cf: or r15, rax
    r15 = t118;

    // 0x140abf2d2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5170;

    // 0x140abf2d6: or r15, rcx
    r15 = v6161;

    // 0x140abf2d9: or r15, r9
    r15 = v6170;

    // 0x140abf2dc: imul r15, r11
    r15 = t119;

    // 0x140abf2e0: add r15, r8
    r15 = t120;

    // 0x140abf2f3: add rsi, rdi
    rsi = v5933;

    // 0x140abf308: mov r8, qword ptr [rbp - 0x98]
    r8 = v3027;

    // 0x140abf317: add rdx, r8
    rdx = t121;

    // 0x140abf31a: sub rdx, rsi
    rdx = v6246;

    // 0x140abf327: add rdi, rdx
    rdi = t122;

    // 0x140abf32e: add rsi, qword ptr [rbp - 0x50]
    rsi = v2792;

    // 0x140abf33f: add rdx, rdi
    rdx = v6286;

    // 0x140abf34a: or rcx, rax
    rcx = v6159;

    // 0x140abf357: add rdx, r14
    rdx = t123;

    // 0x140abf35a: imul rcx, rdx
    rcx = v6322;

    // 0x140abf35e: sub r14, rcx
    r14 = t124;

    // 0x140abf36b: add rdx, r14
    rdx = t125;

    // 0x140abf372: add rbx, r8
    rbx = t126;

    // 0x140abf375: add rbx, rcx
    rbx = t127;

    // 0x140abf378: add rbx, rdx
    rbx = v6364;

    // 0x140abf385: add rax, rbx
    rax = t128;

    // 0x140abf388: add rax, r13
    rax = t129;

    // 0x140abf392: pop rbp
    rbp = v2057;

    // 0x14042564c: mov rsp, r12
    rsp = v5907;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5899;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5947;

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
    r9 = v6014;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6049;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6188;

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
    rdx = v6211;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042565c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t130;
    *(uint8_t*)0x7fff001fee4e = t131;
    *(uint8_t*)0x7fff001fee4d = t132;
    *(uint8_t*)0x7fff001fee4c = t133;
    *(uint8_t*)0x7fff001fee4b = t134;
    *(uint8_t*)0x7fff001fee4a = t135;
    *(uint8_t*)0x7fff001fee49 = t136;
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
    *(uint8_t*)0x7fff001fee77 = t137;
    *(uint8_t*)0x7fff001fee76 = t138;
    *(uint8_t*)0x7fff001fee75 = t139;
    *(uint8_t*)0x7fff001fee74 = t140;
    *(uint8_t*)0x7fff001fee73 = t141;
    *(uint8_t*)0x7fff001fee72 = t142;
    *(uint8_t*)0x7fff001fee71 = t143;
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
    *(uint8_t*)0x7fff001fee97 = t144;
    *(uint8_t*)0x7fff001fee96 = t145;
    *(uint8_t*)0x7fff001fee95 = t146;
    *(uint8_t*)0x7fff001fee94 = t147;
    *(uint8_t*)0x7fff001fee93 = t148;
    *(uint8_t*)0x7fff001fee92 = t149;
    *(uint8_t*)0x7fff001fee91 = t150;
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
    *(uint8_t*)0x7fff001feecf = t151;
    *(uint8_t*)0x7fff001feece = t152;
    *(uint8_t*)0x7fff001feecd = t153;
    *(uint8_t*)0x7fff001feecc = t154;
    *(uint8_t*)0x7fff001feecb = t155;
    *(uint8_t*)0x7fff001feeca = t156;
    *(uint8_t*)0x7fff001feec9 = t157;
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
    *(uint8_t*)0x7fff001fee27 = t158;
    *(uint8_t*)0x7fff001fee26 = t159;
    *(uint8_t*)0x7fff001fee25 = t160;
    *(uint8_t*)0x7fff001fee24 = t161;
    *(uint8_t*)0x7fff001fee23 = t162;
    *(uint8_t*)0x7fff001fee22 = t163;
    *(uint8_t*)0x7fff001fee21 = t164;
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
    *(uint8_t*)0x7fff001fef2f = t165;
    *(uint8_t*)0x7fff001fef2e = t166;
    *(uint8_t*)0x7fff001fef2d = t167;
    *(uint8_t*)0x7fff001fef2c = t168;
    *(uint8_t*)0x7fff001fef2b = t169;
    *(uint8_t*)0x7fff001fef2a = t170;
    *(uint8_t*)0x7fff001fef29 = t171;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t172;
    *(uint8_t*)0x7fff001fef3e = t173;
    *(uint8_t*)0x7fff001fef3d = t174;
    *(uint8_t*)0x7fff001fef3c = t175;
    *(uint8_t*)0x7fff001fef3b = t176;
    *(uint8_t*)0x7fff001fef3a = t177;
    *(uint8_t*)0x7fff001fef39 = t178;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t179;
    *(uint8_t*)0x7fff001fef46 = t180;
    *(uint8_t*)0x7fff001fef45 = t181;
    *(uint8_t*)0x7fff001fef44 = t182;
    *(uint8_t*)0x7fff001fef43 = t183;
    *(uint8_t*)0x7fff001fef42 = t184;
    *(uint8_t*)0x7fff001fef41 = t185;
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
    *(uint8_t*)0x7fff001fef67 = t186;
    *(uint8_t*)0x7fff001fef66 = t187;
    *(uint8_t*)0x7fff001fef65 = t188;
    *(uint8_t*)0x7fff001fef64 = t189;
    *(uint8_t*)0x7fff001fef63 = t190;
    *(uint8_t*)0x7fff001fef62 = t191;
    *(uint8_t*)0x7fff001fef61 = t192;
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
    *(uint8_t*)0x7fff001fef97 = t193;
    *(uint8_t*)0x7fff001fef96 = t194;
    *(uint8_t*)0x7fff001fef95 = t195;
    *(uint8_t*)0x7fff001fef94 = t196;
    *(uint8_t*)0x7fff001fef93 = t197;
    *(uint8_t*)0x7fff001fef92 = t198;
    *(uint8_t*)0x7fff001fef91 = t199;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t200;
    *(uint8_t*)0x7fff001fef9e = t201;
    *(uint8_t*)0x7fff001fef9d = t202;
    *(uint8_t*)0x7fff001fef9c = t203;
    *(uint8_t*)0x7fff001fef9b = t204;
    *(uint8_t*)0x7fff001fef9a = t205;
    *(uint8_t*)0x7fff001fef99 = t206;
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
    *(uint8_t*)0x7fff001fefb7 = t207;
    *(uint8_t*)0x7fff001fefb6 = t208;
    *(uint8_t*)0x7fff001fefb5 = t209;
    *(uint8_t*)0x7fff001fefb4 = t210;
    *(uint8_t*)0x7fff001fefb3 = t211;
    *(uint8_t*)0x7fff001fefb2 = t212;
    *(uint8_t*)0x7fff001fefb1 = t213;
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

    // 0x1404952ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b25365: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b25376: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140abe7b2: push rbp
    *(uint8_t*)0x7fff001fee37 = t186;
    *(uint8_t*)0x7fff001fee36 = t187;
    *(uint8_t*)0x7fff001fee35 = t188;
    *(uint8_t*)0x7fff001fee34 = t189;
    *(uint8_t*)0x7fff001fee33 = t190;
    *(uint8_t*)0x7fff001fee32 = t191;
    *(uint8_t*)0x7fff001fee31 = t192;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140abe7c1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x12;
    *(uint8_t*)0x7fff001fede6 = 0x3e;
    *(uint8_t*)0x7fff001fede5 = 0xf8;
    *(uint8_t*)0x7fff001fede4 = 0x6f;
    *(uint8_t*)0x7fff001fede3 = 0xda;
    *(uint8_t*)0x7fff001fede2 = 0x10;
    *(uint8_t*)0x7fff001fede1 = 0x79;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x140abe7ca: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t214;
    *(uint8_t*)0x7fff001feda6 = t215;
    *(uint8_t*)0x7fff001feda5 = t216;
    *(uint8_t*)0x7fff001feda4 = t217;
    *(uint8_t*)0x7fff001feda3 = t218;
    *(uint8_t*)0x7fff001feda2 = t219;
    *(uint8_t*)0x7fff001feda1 = t220;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x140abe7f1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe35f4786ea216a46;

    // 0x140abe833: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x92;
    *(uint8_t*)0x7fff001fed7e = 0x92;
    *(uint8_t*)0x7fff001fed7d = 0xe;
    *(uint8_t*)0x7fff001fed7c = 0xdc;
    *(uint8_t*)0x7fff001fed7b = 0x70;
    *(uint8_t*)0x7fff001fed7a = 0x24;
    *(uint8_t*)0x7fff001fed79 = 0x72;
    *(uint64_t*)0x7fff001fed78 = v2888;

    // 0x140abe847: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x140abe855: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t221;
    *(uint8_t*)0x7fff001fed86 = t222;
    *(uint8_t*)0x7fff001fed85 = t223;
    *(uint8_t*)0x7fff001fed84 = t224;
    *(uint8_t*)0x7fff001fed83 = t225;
    *(uint8_t*)0x7fff001fed82 = t226;
    *(uint8_t*)0x7fff001fed81 = t227;
    *(uint64_t*)0x7fff001fed80 = v2929;

    // 0x140abe866: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t228;
    *(uint8_t*)0x7fff001fed76 = t229;
    *(uint8_t*)0x7fff001fed75 = t230;
    *(uint8_t*)0x7fff001fed74 = t231;
    *(uint8_t*)0x7fff001fed73 = t232;
    *(uint8_t*)0x7fff001fed72 = t233;
    *(uint8_t*)0x7fff001fed71 = t234;
    *(uint64_t*)0x7fff001fed70 = v2950;

    // 0x140abe874: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t235;
    *(uint8_t*)0x7fff001fed5e = t236;
    *(uint8_t*)0x7fff001fed5d = t237;
    *(uint8_t*)0x7fff001fed5c = t238;
    *(uint8_t*)0x7fff001fed5b = t239;
    *(uint8_t*)0x7fff001fed5a = t240;
    *(uint8_t*)0x7fff001fed59 = t241;
    *(uint64_t*)0x7fff001fed58 = v2969;

    // 0x140abe87f: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x140abe887: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t242;
    *(uint8_t*)0x7fff001fed6e = t243;
    *(uint8_t*)0x7fff001fed6d = t244;
    *(uint8_t*)0x7fff001fed6c = t245;
    *(uint8_t*)0x7fff001fed6b = t246;
    *(uint8_t*)0x7fff001fed6a = t247;
    *(uint8_t*)0x7fff001fed69 = t248;
    *(uint64_t*)0x7fff001fed68 = v3001;

    // 0x140abe895: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t249;
    *(uint8_t*)0x7fff001fee16 = t250;
    *(uint8_t*)0x7fff001fee15 = t251;
    *(uint8_t*)0x7fff001fee14 = t252;
    *(uint8_t*)0x7fff001fee13 = t253;
    *(uint8_t*)0x7fff001fee12 = t254;
    *(uint8_t*)0x7fff001fee11 = t255;
    *(uint64_t*)0x7fff001fee10 = v3014;

    // 0x140abe8a0: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3027;

    // 0x140abe8ae: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3040;

    // 0x140abe8b9: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t256;
    *(uint8_t*)0x7fff001fed66 = t257;
    *(uint8_t*)0x7fff001fed65 = t258;
    *(uint8_t*)0x7fff001fed64 = t259;
    *(uint8_t*)0x7fff001fed63 = t260;
    *(uint8_t*)0x7fff001fed62 = t261;
    *(uint8_t*)0x7fff001fed61 = t262;
    *(uint64_t*)0x7fff001fed60 = v3053;

    // 0x140abe8ce: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t263;
    *(uint8_t*)0x7fff001fed96 = t264;
    *(uint8_t*)0x7fff001fed95 = t265;
    *(uint8_t*)0x7fff001fed94 = t266;
    *(uint8_t*)0x7fff001fed93 = t267;
    *(uint8_t*)0x7fff001fed92 = t268;
    *(uint8_t*)0x7fff001fed91 = t269;
    *(uint64_t*)0x7fff001fed90 = v3068;

    // 0x140abe8d5: mov qword ptr [rdx + r12], r10
    *(uint8_t*)0x7fff001fed57 = t256;
    *(uint8_t*)0x7fff001fed56 = t257;
    *(uint8_t*)0x7fff001fed55 = t258;
    *(uint8_t*)0x7fff001fed54 = t259;
    *(uint8_t*)0x7fff001fed53 = t260;
    *(uint8_t*)0x7fff001fed52 = t261;
    *(uint8_t*)0x7fff001fed51 = t262;
    *(uint64_t*)0x7fff001fed50 = v3053;

    // 0x140abe8fa: mov qword ptr [rsi + r12], r11
    *(uint8_t*)0x7fff001fed57 = t242;
    *(uint8_t*)0x7fff001fed56 = t243;
    *(uint8_t*)0x7fff001fed55 = t244;
    *(uint8_t*)0x7fff001fed54 = t245;
    *(uint8_t*)0x7fff001fed53 = t246;
    *(uint8_t*)0x7fff001fed52 = t247;
    *(uint8_t*)0x7fff001fed51 = t248;
    *(uint64_t*)0x7fff001fed50 = v3001;

    // 0x140abe91f: mov qword ptr [rsi + r12], r13
    *(uint64_t*)0x7fff001fed50 = v2988;

    // 0x140abe944: mov qword ptr [rsi + r12], r8
    *(uint8_t*)0x7fff001fed57 = t249;
    *(uint8_t*)0x7fff001fed56 = t250;
    *(uint8_t*)0x7fff001fed55 = t251;
    *(uint8_t*)0x7fff001fed54 = t252;
    *(uint8_t*)0x7fff001fed53 = t253;
    *(uint8_t*)0x7fff001fed52 = t254;
    *(uint8_t*)0x7fff001fed51 = t255;
    *(uint64_t*)0x7fff001fed50 = v3014;

    // 0x140abe969: mov qword ptr [rsi + r12], rcx
    *(uint8_t*)0x7fff001fed57 = t270;
    *(uint8_t*)0x7fff001fed56 = t271;
    *(uint8_t*)0x7fff001fed55 = t272;
    *(uint8_t*)0x7fff001fed54 = t273;
    *(uint8_t*)0x7fff001fed53 = t274;
    *(uint8_t*)0x7fff001fed52 = t275;
    *(uint8_t*)0x7fff001fed51 = t276;
    *(uint64_t*)0x7fff001fed50 = v3066;

    // 0x140abe98e: mov qword ptr [rsi + r12], rbx
    *(uint8_t*)0x7fff001fed57 = t263;
    *(uint8_t*)0x7fff001fed56 = t264;
    *(uint8_t*)0x7fff001fed55 = t265;
    *(uint8_t*)0x7fff001fed54 = t266;
    *(uint8_t*)0x7fff001fed53 = t267;
    *(uint8_t*)0x7fff001fed52 = t268;
    *(uint8_t*)0x7fff001fed51 = t269;
    *(uint64_t*)0x7fff001fed50 = v3068;

    // 0x140abe99c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x11d0553bdfb1a52d;

    // 0x140abe9a3: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140abe9b4: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x11d0553bdfb1a52e;

    // 0x140abe9fb: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3385;

    // 0x140abea27: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3335;

    // 0x140abea3b: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff03f = t277;
    *(uint8_t*)0x7fff001ff03e = t278;
    *(uint8_t*)0x7fff001ff03d = t279;
    *(uint8_t*)0x7fff001ff03c = t280;
    *(uint8_t*)0x7fff001ff03b = t281;
    *(uint8_t*)0x7fff001ff03a = t282;
    *(uint8_t*)0x7fff001ff039 = t283;
    *(uint64_t*)0x7fff001ff038 = v3437;

    // 0x140abea65: mov edx, r11d
    *(bytes<0>*)<sym> = t284;

    // 0x140abea6e: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2841;

    // 0x140abeaa6: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x140abeab0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3637;

    // 0x140abeadb: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3695;

    // 0x140abeae9: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x6f;
    *(uint8_t*)0x7fff001fedee = 0x65;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x76;
    *(uint8_t*)0x7fff001fedeb = 0x6c;
    *(uint8_t*)0x7fff001fedea = 0x66;
    *(uint8_t*)0x7fff001fede9 = 0xd1;
    *(uint64_t*)0x7fff001fede8 = v3373;

    // 0x140abeb17: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x2;
    *(uint64_t*)0x7fff001fedb0 = v3777;

    // 0x140abeb7a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3891;

    // 0x140abebc2: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140abebfe: cmp r14, rdi
    *(bytes<0>*)<sym> = v3869;

    // 0x140abec05: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3915;

    // 0x140abec19: mov dword ptr [rcx + rbx], r14d
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x4;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x400;

    // 0x140abec3c: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x2bc975ff;

    // 0x140abec66: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140abec71: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140abec84: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1d26f2e2;

    // 0x140abed8c: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x97;
    *(uint8_t*)0x7fff001fedc6 = 0x49;
    *(uint8_t*)0x7fff001fedc5 = 0xbc;
    *(uint8_t*)0x7fff001fedc4 = 0xb8;
    *(uint8_t*)0x7fff001fedc3 = 0xab;
    *(uint8_t*)0x7fff001fedc2 = 0xc9;
    *(uint8_t*)0x7fff001fedc1 = 0x75;
    *(uint64_t*)0x7fff001fedc0 = v4409;

    // 0x140abed9e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x97;
    *(uint8_t*)0x7fff001fedfe = 0x49;
    *(uint8_t*)0x7fff001fedfd = 0xbc;
    *(uint8_t*)0x7fff001fedfc = 0xb8;
    *(uint8_t*)0x7fff001fedfb = 0xab;
    *(uint8_t*)0x7fff001fedfa = 0xc9;
    *(uint8_t*)0x7fff001fedf9 = 0x75;
    *(uint64_t*)0x7fff001fedf8 = v4656;

    // 0x140abede0: mov dword ptr [rcx + r11], r10d
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x4;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x400;

    // 0x140abedfa: cmp rdi, rax
    *(bytes<0>*)<sym> = t285;

    // 0x140abee28: and r9d, edx
    *(bytes<0>*)<sym> = t286;

    // 0x140abee2b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t287;
    *(uint8_t*)0x7fff001fee16 = t288;
    *(uint8_t*)0x7fff001fee15 = t289;
    *(uint8_t*)0x7fff001fee14 = t290;
    *(uint8_t*)0x7fff001fee13 = t291;
    *(uint8_t*)0x7fff001fee12 = t292;
    *(uint8_t*)0x7fff001fee11 = t293;
    *(uint64_t*)0x7fff001fee10 = v4824;

    // 0x140abee75: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x56;
    *(uint8_t*)0x7fff001fedd6 = 0x32;
    *(uint8_t*)0x7fff001fedd5 = 0x79;
    *(uint8_t*)0x7fff001fedd4 = 0x4d;
    *(uint8_t*)0x7fff001fedd3 = 0x11;
    *(uint8_t*)0x7fff001fedd2 = 0x4a;
    *(uint8_t*)0x7fff001fedd1 = 0xe1;
    *(uint64_t*)0x7fff001fedd0 = v4913;

    // 0x140abeeb8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xee;
    *(uint8_t*)0x7fff001fedce = 0x2c;
    *(uint8_t*)0x7fff001fedcd = 0x29;
    *(uint8_t*)0x7fff001fedcc = 0x36;
    *(uint8_t*)0x7fff001fedcb = 0x42;
    *(uint8_t*)0x7fff001fedca = 0xef;
    *(uint8_t*)0x7fff001fedc9 = 0x4d;
    *(uint64_t*)0x7fff001fedc8 = v4993;

    // 0x140abeede: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5040;

    // 0x140abef22: mov dword ptr [rcx + r14], r10d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x400;

    // 0x140abef40: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x11;
    *(uint8_t*)0x7fff001fee0e = 0x1;
    *(uint8_t*)0x7fff001fee0d = 0x2f;
    *(uint8_t*)0x7fff001fee0c = 0x81;
    *(uint8_t*)0x7fff001fee0b = 0x4c;
    *(uint8_t*)0x7fff001fee0a = 0x45;
    *(uint8_t*)0x7fff001fee09 = 0xa0;
    *(uint64_t*)0x7fff001fee08 = v5146;

    // 0x140abef55: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5170;

    // 0x140abf0aa: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5568;

    // 0x140abf0f4: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x97;
    *(uint8_t*)0x7fff001ff00e = 0x49;
    *(uint8_t*)0x7fff001ff00d = 0xbc;
    *(uint8_t*)0x7fff001ff00c = 0xb8;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0xc9;
    *(uint8_t*)0x7fff001ff009 = 0x75;
    *(uint64_t*)0x7fff001ff008 = v5649;

    // 0x140abf1bc: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t294;
    *(uint8_t*)0x7fff001fee46 = t295;
    *(uint8_t*)0x7fff001fee45 = t296;
    *(uint8_t*)0x7fff001fee44 = t297;
    *(uint8_t*)0x7fff001fee43 = t298;
    *(uint8_t*)0x7fff001fee42 = t299;
    *(uint8_t*)0x7fff001fee41 = t300;
    *(uint64_t*)0x7fff001fee40 = v5761;

    // 0x140abf1c0: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v5899;

    // 0x140abf1e4: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5947;

    // 0x140abf20a: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5989;

    // 0x140abf220: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6014;

    // 0x140abf23a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x97;
    *(uint8_t*)0x7fff001fef36 = 0x49;
    *(uint8_t*)0x7fff001fef35 = 0xbc;
    *(uint8_t*)0x7fff001fef34 = 0xb8;
    *(uint8_t*)0x7fff001fef33 = 0xab;
    *(uint8_t*)0x7fff001fef32 = 0xc9;
    *(uint8_t*)0x7fff001fef31 = 0x75;
    *(uint64_t*)0x7fff001fef30 = v6049;

    // 0x140abf2e3: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
    *(uint64_t*)0x7fff001fef40 = v6188;

    // 0x140abf2f6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6211;

    // 0x140abf342: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0xd1;
    *(uint8_t*)0x7fff001fefdd = 0x66;
    *(uint8_t*)0x7fff001fefdc = 0x4;
    *(uint8_t*)0x7fff001fefdb = 0xdf;
    *(uint8_t*)0x7fff001fefda = 0x4;
    *(uint8_t*)0x7fff001fefd9 = 0xc4;
    *(uint64_t*)0x7fff001fefd8 = v6294;

    // 0x14042564f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x140425654;

    // 0x14042565c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x140425660;

    // 0x9749bcb8abc98f19: add byte ptr [rax], al
    *(uint8_t*)0x9749bcb8abc975ff = 0x72;
```
