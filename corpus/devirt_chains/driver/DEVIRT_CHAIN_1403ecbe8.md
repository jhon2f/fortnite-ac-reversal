# Devirtualized pseudocode — chain driver_1403ecbe8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ecbe8` |
| seed | `0xf3cf9f9aaf82242e` |
| insns_emulated | `3360` |
| expected_insns | `731` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2324422ef848bcb8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 726 |
| raw mem_writes | 6064 |
| stmts after lifting | 1794 |
| constant-only writes before fold | 1141 |
| constant-only writes after fold  | 1141 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 554 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0xcc059b3dc5935d98
   rcx = 0x64342802f008b5d7
   rdx = 0x2324422ef848a8e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x2324422ef848bcba
```

## CSE common sub-expressions

```
    t1 = (v4423 ^ v4421)
    t2 = (v4425 * v4421)
    t3 = (v4436 >> 0x3c)
    t4 = (v4445 >> 0x20)
    t5 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
    t6 = (v4454 ^ v4432)
    t7 = (v4470 ^ v4468)
    t8 = (v4474 * v4468)
    t9 = (v4485 >> 0x3c)
   t10 = (v4494 >> 0x20)
   t11 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t12 = (v4461 * v4421)
   t13 = (v4503 ^ v4481)
   t14 = (v4514 * v4468)
   t15 = (v4521 ^ v4510)
   t16 = (v4534 ^ v4532)
   t17 = (v4536 * v4532)
   t18 = (v4547 >> 0x3c)
   t19 = (v4556 >> 0x20)
   t20 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t21 = (v4572 ^ v4525)
   t22 = (v4565 ^ v4543)
   t23 = (v4581 * v4532)
   t24 = (v4588 ^ v4510)
   t25 = (v4599 ^ v4592)
   t26 = (v4601 | v4574)
   t27 = concat(extract<63:8>(v4661), ((v4666 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4661), 0x0)
   t29 = (v4472 ^ v4677)
   t30 = (v4692 * v4677)
   t31 = (v4703 >> 0x3c)
   t32 = (v4712 >> 0x20)
   t33 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
   t34 = (v4721 ^ v4699)
   t35 = (v4728 * v4677)
   t36 = (v4735 ^ v4510)
   t37 = concat(0x0, ((v4761 == 1) ? 0x1 : 0x0))
   t38 = (v4769 ^ v4767)
   t39 = (v4771 * v4767)
   t40 = (v4782 >> 0x3c)
   t41 = (v4791 >> 0x20)
   t42 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t43 = (v4800 ^ v4778)
   t44 = (v4829 * v4767)
   t45 = (v4836 ^ v4510)
   t46 = (v4858 - v4415)
   t47 = (v4940 + v4879)
   t48 = (v5758 + v4840)
   t49 = (v5777 - v5779)
   t50 = (v5789 + v5779)
   t51 = (v5801 - v5793)
   t52 = (v5732 ^ v5880)
   t53 = (v5882 - v5793)
   t54 = (v6000 ^ v5880)
   t55 = (v6015 - v6008)
   t56 = (v6210 - v6008)
   t57 = (v6224 - v6008)
   t58 = (v6522 * v6520)
   t59 = (v6528 >> 0x20)
   t60 = (v6537 >> 0x3c)
   t61 = (v6530 >> (zext<64>(extract<7:0>(v6539)) & 0x3f))
   t62 = (v6546 ^ v6524)
   t63 = (v6553 * v6520)
   t64 = (v6560 ^ v6464)
   t65 = concat(extract<63:8>(v6458), vip_ctx_208)
   t66 = (v6575 * v6564)
   t67 = (v6581 ^ v6464)
   t68 = (v6583 ^ v6577)
   t69 = (v6597 * v6564)
   t70 = (v6603 - v6599)
   t71 = extract<63:56>(v2048)
   t72 = extract<55:48>(v2048)
   t73 = extract<47:40>(v2048)
   t74 = extract<39:32>(v2048)
   t75 = extract<31:24>(v2048)
   t76 = extract<23:16>(v2048)
   t77 = extract<15:8>(v2048)
   t78 = extract<63:56>(v2050)
   t79 = extract<55:48>(v2050)
   t80 = extract<47:40>(v2050)
   t81 = extract<39:32>(v2050)
   t82 = extract<31:24>(v2050)
   t83 = extract<23:16>(v2050)
   t84 = extract<15:8>(v2050)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2058)
   t93 = extract<55:48>(v2058)
   t94 = extract<47:40>(v2058)
   t95 = extract<39:32>(v2058)
   t96 = extract<31:24>(v2058)
   t97 = extract<23:16>(v2058)
   t98 = extract<15:8>(v2058)
   t99 = extract<63:56>(v2056)
  t100 = extract<55:48>(v2056)
  t101 = extract<47:40>(v2056)
  t102 = extract<39:32>(v2056)
  t103 = extract<31:24>(v2056)
  t104 = extract<23:16>(v2056)
  t105 = extract<15:8>(v2056)
  t106 = extract<63:56>(v2051)
  t107 = extract<55:48>(v2051)
  t108 = extract<47:40>(v2051)
  t109 = extract<39:32>(v2051)
  t110 = extract<31:24>(v2051)
  t111 = extract<23:16>(v2051)
  t112 = extract<15:8>(v2051)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2055)
  t121 = extract<55:48>(v2055)
  t122 = extract<47:40>(v2055)
  t123 = extract<39:32>(v2055)
  t124 = extract<31:24>(v2055)
  t125 = extract<23:16>(v2055)
  t126 = extract<15:8>(v2055)
  t127 = extract<63:56>(v2057)
  t128 = extract<55:48>(v2057)
  t129 = extract<47:40>(v2057)
  t130 = extract<39:32>(v2057)
  t131 = extract<31:24>(v2057)
  t132 = extract<23:16>(v2057)
  t133 = extract<15:8>(v2057)
  t134 = extract<63:56>(v2403)
  t135 = extract<55:48>(v2403)
  t136 = extract<47:40>(v2403)
  t137 = extract<39:32>(v2403)
  t138 = extract<31:24>(v2403)
  t139 = extract<23:16>(v2403)
  t140 = extract<15:8>(v2403)
  t141 = extract<63:56>(v2059)
  t142 = extract<55:48>(v2059)
  t143 = extract<47:40>(v2059)
  t144 = extract<39:32>(v2059)
  t145 = extract<31:24>(v2059)
  t146 = extract<23:16>(v2059)
  t147 = extract<15:8>(v2059)
  t148 = extract<63:56>(v2049)
  t149 = extract<55:48>(v2049)
  t150 = extract<47:40>(v2049)
  t151 = extract<39:32>(v2049)
  t152 = extract<31:24>(v2049)
  t153 = extract<23:16>(v2049)
  t154 = extract<15:8>(v2049)
  t155 = extract<63:56>(v4472)
  t156 = extract<55:48>(v4472)
  t157 = extract<47:40>(v4472)
  t158 = extract<39:32>(v4472)
  t159 = extract<31:24>(v4472)
  t160 = extract<23:16>(v4472)
  t161 = extract<15:8>(v4472)
  t162 = (v4739 - v4746)
  t163 = extract<63:56>(v4840)
  t164 = extract<55:48>(v4840)
  t165 = extract<47:40>(v4840)
  t166 = extract<39:32>(v4840)
  t167 = extract<31:24>(v4840)
  t168 = extract<23:16>(v4840)
  t169 = extract<15:8>(v4840)
  t170 = extract<63:56>(v5226)
  t171 = extract<55:48>(v5226)
  t172 = extract<47:40>(v5226)
  t173 = extract<39:32>(v5226)
  t174 = extract<31:24>(v5226)
  t175 = extract<23:16>(v5226)
  t176 = extract<15:8>(v5226)
  t177 = extract<63:56>(v5252)
  t178 = extract<55:48>(v5252)
  t179 = extract<47:40>(v5252)
  t180 = extract<39:32>(v5252)
  t181 = extract<31:24>(v5252)
  t182 = extract<23:16>(v5252)
  t183 = extract<15:8>(v5252)
  t184 = extract<63:56>(v5265)
  t185 = extract<55:48>(v5265)
  t186 = extract<47:40>(v5265)
  t187 = extract<39:32>(v5265)
  t188 = extract<31:24>(v5265)
  t189 = extract<23:16>(v5265)
  t190 = extract<15:8>(v5265)
  t191 = extract<63:56>(v5278)
  t192 = extract<55:48>(v5278)
  t193 = extract<47:40>(v5278)
  t194 = extract<39:32>(v5278)
  t195 = extract<31:24>(v5278)
  t196 = extract<23:16>(v5278)
  t197 = extract<15:8>(v5278)
  t198 = extract<63:56>(v5917)
  t199 = extract<55:48>(v5917)
  t200 = extract<47:40>(v5917)
  t201 = extract<39:32>(v5917)
  t202 = extract<31:24>(v5917)
  t203 = extract<23:16>(v5917)
  t204 = extract<15:8>(v5917)
  t205 = extract<63:56>(v6043)
  t206 = extract<55:48>(v6043)
  t207 = extract<47:40>(v6043)
  t208 = extract<39:32>(v6043)
  t209 = extract<31:24>(v6043)
  t210 = extract<23:16>(v6043)
  t211 = extract<15:8>(v6043)
  t212 = extract<63:56>(v6254)
  t213 = extract<55:48>(v6254)
  t214 = extract<47:40>(v6254)
  t215 = extract<39:32>(v6254)
  t216 = extract<31:24>(v6254)
  t217 = extract<23:16>(v6254)
  t218 = extract<15:8>(v6254)
  t219 = extract<63:56>(v6428)
  t220 = extract<55:48>(v6428)
  t221 = extract<47:40>(v6428)
  t222 = extract<39:32>(v6428)
  t223 = extract<31:24>(v6428)
  t224 = extract<23:16>(v6428)
  t225 = extract<15:8>(v6428)
  t226 = extract<63:56>(v6458)
  t227 = extract<55:48>(v6458)
  t228 = extract<47:40>(v6458)
  t229 = extract<39:32>(v6458)
  t230 = extract<31:24>(v6458)
  t231 = extract<23:16>(v6458)
  t232 = extract<15:8>(v6458)
  t233 = extract<7:0>(v6599)
  t234 = (0x2 * extract<7:0>(v6599))
  t235 = (0x3 * extract<7:0>(v6599))
  t236 = (0x4 * extract<7:0>(v6599))
  t237 = (0x5 * extract<7:0>(v6599))
  t238 = (0x6 * extract<7:0>(v6599))
  t239 = (0x7 * extract<7:0>(v6599))
  t240 = (0x8 * extract<7:0>(v6599))
  t241 = (0x9 * extract<7:0>(v6599))
  t242 = (0xa * extract<7:0>(v6599))
  t243 = (0xb * extract<7:0>(v6599))
  t244 = (0xc * extract<7:0>(v6599))
  t245 = (0xd * extract<7:0>(v6599))
  t246 = (0xe * extract<7:0>(v6599))
  t247 = (0xf * extract<7:0>(v6599))
  t248 = (0x10 * extract<7:0>(v6599))
  t249 = (0x11 * extract<7:0>(v6599))
  t250 = (0x12 * extract<7:0>(v6599))
  t251 = (0x13 * extract<7:0>(v6599))
  t252 = (0x14 * extract<7:0>(v6599))
  t253 = (0x15 * extract<7:0>(v6599))
  t254 = (0x16 * extract<7:0>(v6599))
  t255 = (0x17 * extract<7:0>(v6599))
  t256 = (0x18 * extract<7:0>(v6599))
  t257 = (0x19 * extract<7:0>(v6599))
  t258 = (0x1a * extract<7:0>(v6599))
  t259 = (0x1b * extract<7:0>(v6599))
  t260 = (0x1c * extract<7:0>(v6599))
  t261 = (0x1d * extract<7:0>(v6599))
  t262 = (0x1e * extract<7:0>(v6599))
  t263 = (0x1f * extract<7:0>(v6599))
  t264 = (0x20 * extract<7:0>(v6599))
  t265 = (0x21 * extract<7:0>(v6599))
  t266 = (0x22 * extract<7:0>(v6599))
  t267 = (0x23 * extract<7:0>(v6599))
  t268 = (0x24 * extract<7:0>(v6599))
  t269 = (0x25 * extract<7:0>(v6599))
  t270 = (0x26 * extract<7:0>(v6599))
  t271 = (0x27 * extract<7:0>(v6599))
  t272 = (0x28 * extract<7:0>(v6599))
  t273 = (0x29 * extract<7:0>(v6599))
  t274 = (0x2a * extract<7:0>(v6599))
  t275 = (0x2b * extract<7:0>(v6599))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14141e719: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14072f9c9: mov rbp, rsp
    rbp = v2770;

    // 0x14072f9d3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14072f9db: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14072fa17: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14072fa3c: imul r10, rax
    r10 = v2870;

    // 0x14072fa6b: mov rax, rdi
    rax = v2794;

    // 0x14072faaa: mov r9, rdi
    r9 = v3001;

    // 0x14072fac1: sub rdx, rsi
    rdx = v3025;

    // 0x14072fad8: add r10, rsi
    r10 = v3055;

    // 0x14072fadb: add r10, rdi
    r10 = v3063;

    // 0x14072fae7: mov r10, r12
    r10 = v2673;

    // 0x14072faee: mov r9, r8
    r9 = v2849;

    // 0x14072faf1: mov r12, r8
    r12 = v2849;

    // 0x14072faf7: mov r13, r8
    r13 = v2849;

    // 0x14072fb08: mov rdx, r11
    rdx = v3132;

    // 0x14072fb16: mov rcx, rdi
    rcx = v3145;

    // 0x14072fb24: add rcx, rbx
    rcx = v3158;

    // 0x14072fb27: mov r14, rcx
    r14 = v3162;

    // 0x14072fb2a: add rcx, rdx
    rcx = v3138;

    // 0x14072fb47: mov r15, rcx
    r15 = v3172;

    // 0x14072fb4d: add r15, r15
    r15 = v3200;

    // 0x14072fb50: add rcx, rsi
    rcx = v3196;

    // 0x14072fb53: mov r8, rcx
    r8 = v3215;

    // 0x14072fb56: sub rcx, r15
    rcx = v3215;

    // 0x14072fb8b: mov r12, r9
    r12 = v3105;

    // 0x14072fba3: mov r12, rdx
    r12 = v3189;

    // 0x14072fbda: mov rsi, qword ptr [r10 + 0xc0]
    rsi = v2390;

    // 0x14072fc13: mov rcx, rsi
    rcx = v3435;

    // 0x14072fc30: mov r10, rax
    r10 = v2929;

    // 0x14072fc36: mov rax, qword ptr [rbp - 0x20]
    rax = v2836;

    // 0x14072fc3a: imul rdx, rax
    rdx = v3518;

    // 0x14072fc52: mov r12, qword ptr [rbp - 0x38]
    r12 = v3001;

    // 0x14072fc5a: add rdi, rcx
    rdi = v3569;

    // 0x14072fc6b: mov r8, r9
    r8 = v3105;

    // 0x14072fc6e: xor r8, rdx
    r8 = v3596;

    // 0x14072fc75: mov rcx, r8
    rcx = v3607;

    // 0x14072fc7c: mov rdi, r8
    rdi = v3607;

    // 0x14072fc90: mov rbx, r9
    rbx = v3105;

    // 0x14072fc93: xor rbx, r11
    rbx = v3636;

    // 0x14072fc9a: mov rcx, rbx
    rcx = v3647;

    // 0x14072fca1: mov rsi, rbx
    rsi = v3647;

    // 0x14072fcd3: mov r8, r9
    r8 = v3105;

    // 0x14072fcd6: xor r8, rdi
    r8 = v3715;

    // 0x14072fcdd: mov rcx, r8
    rcx = v3726;

    // 0x14072fce4: mov r11, r8
    r11 = v3726;

    // 0x14072fd0f: mov r11, r9
    r11 = v3105;

    // 0x14072fd12: xor r11, rdi
    r11 = v3782;

    // 0x14072fd19: mov rcx, r11
    rcx = v3793;

    // 0x14072fd20: mov rbx, r11
    rbx = v3793;

    // 0x14072fd54: mov r11, r9
    r11 = v3105;

    // 0x14072fd57: xor r11, r8
    r11 = v3865;

    // 0x14072fd5e: mov rcx, r11
    rcx = v3876;

    // 0x14072fd65: mov rbx, r11
    rbx = v3876;

    // 0x14072fd8c: mov rbx, rsi
    rbx = v3940;

    // 0x14072fd99: mov r8, r9
    r8 = v3105;

    // 0x14072fd9c: xor r8, rsi
    r8 = v3944;

    // 0x14072fda3: mov rcx, r8
    rcx = v3955;

    // 0x14072fdaa: mov r11, r8
    r11 = v3955;

    // 0x14072fdb6: mov r14, rbx
    r14 = v3984;

    // 0x14072fdce: mov r8, r9
    r8 = v3105;

    // 0x14072fdd1: mov r15, r9
    r15 = v3105;

    // 0x14072fdd4: xor r8, rdi
    r8 = v4015;

    // 0x14072fddb: mov rcx, r8
    rcx = v4028;

    // 0x14072fde2: mov rsi, r8
    rsi = v4028;

    // 0x14072fe0d: mov r11, r9
    r11 = v3105;

    // 0x14072fe10: xor r11, rdi
    r11 = v4084;

    // 0x14072fe17: mov rcx, r11
    rcx = v4095;

    // 0x14072fe1e: mov rbx, r11
    rbx = v4095;

    // 0x14072fe43: mov r9, r10
    r9 = v3535;

    // 0x14072fe4f: mov r13, r10
    r13 = v3535;

    // 0x14072fe63: sub rdi, rdx
    rdi = v4190;

    // 0x14072fe66: imul rdi, r10
    rdi = v4192;

    // 0x14072fe7a: mov r11, r15
    r11 = v4019;

    // 0x14072fe7d: xor r11, r8
    r11 = v4213;

    // 0x14072fe84: mov rcx, r11
    rcx = v4224;

    // 0x14072fe8b: mov r14, r11
    r14 = v4224;

    // 0x14072feb5: mov r9, r8
    r9 = v4295;

    // 0x14072fec5: mov r11, r15
    r11 = v4019;

    // 0x14072fec8: xor r11, r8
    r11 = v4301;

    // 0x14072fecf: mov rcx, r11
    rcx = v4312;

    // 0x14072fed6: mov rbx, r11
    rbx = v4312;

    // 0x14072fef1: add rdi, rdx
    rdi = v4200;

    // 0x14072ff08: add rax, rdi
    rax = v4377;

    // 0x14072ff0b: mov r10, rax
    r10 = v4407;

    // 0x14072ff0e: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x14072ff12: mov rax, qword ptr [rax + 0x50]
    rax = v2054;

    // 0x14072ff20: mov rdi, rax
    rdi = v4419;

    // 0x14072ff23: xor rdi, rdx
    rdi = t1;

    // 0x14072ff26: imul rdi, rdx
    rdi = t2;

    // 0x14072ff2a: mov rcx, rdi
    rcx = v4432;

    // 0x14072ff2d: shr rcx, 0x3c
    rcx = t3;

    // 0x14072ff31: mov rsi, rdi
    rsi = v4432;

    // 0x14072ff34: shr rsi, 0x20
    rsi = t4;

    // 0x14072ff38: shr rsi, cl
    rsi = t5;

    // 0x14072ff3b: xor rsi, rdi
    rsi = t6;

    // 0x14072ff48: mov r11, rax
    r11 = v4419;

    // 0x14072ff4b: mov r9, rax
    r9 = v4419;

    // 0x14072ff4e: xor r11, r8
    r11 = t7;

    // 0x14072ff51: imul r11, r8
    r11 = t8;

    // 0x14072ff55: mov rcx, r11
    rcx = v4481;

    // 0x14072ff58: shr rcx, 0x3c
    rcx = t9;

    // 0x14072ff5c: mov rdi, r11
    rdi = v4481;

    // 0x14072ff5f: shr rdi, 0x20
    rdi = t10;

    // 0x14072ff63: shr rdi, cl
    rdi = t11;

    // 0x14072ff66: imul rsi, rdx
    rsi = t12;

    // 0x14072ff6a: xor rdi, r11
    rdi = t13;

    // 0x14072ff6d: imul rdi, r8
    rdi = t14;

    // 0x14072ff71: xor rdi, rsi
    rdi = t15;

    // 0x14072ff7e: mov r8, rax
    r8 = v4419;

    // 0x14072ff81: xor r8, rdx
    r8 = t16;

    // 0x14072ff84: imul r8, rdx
    r8 = t17;

    // 0x14072ff88: mov rcx, r8
    rcx = v4543;

    // 0x14072ff8b: shr rcx, 0x3c
    rcx = t18;

    // 0x14072ff8f: mov r11, r8
    r11 = v4543;

    // 0x14072ff92: shr r11, 0x20
    r11 = t19;

    // 0x14072ff96: shr r11, cl
    r11 = t20;

    // 0x14072ffa3: xor rcx, rdi
    rcx = t21;

    // 0x14072ffa6: xor r11, r8
    r11 = t22;

    // 0x14072ffa9: imul r11, rdx
    r11 = t23;

    // 0x14072ffad: xor r11, rsi
    r11 = t24;

    // 0x14072ffba: xor rdi, r11
    rdi = t25;

    // 0x14072ffbd: mov rax, r13
    rax = v4170;

    // 0x14072ffc6: mov r8, qword ptr [rbp - 0x10]
    r8 = v2931;

    // 0x14072ffe6: mov r14, rdx
    r14 = v4655;

    // 0x14072ffe9: or rdi, rcx
    rdi = t26;

    // 0x14072ffec: sete dil
    rdi = t27;

    // 0x14072fff0: and dil, r8b
    rdi = t28;

    // 0x14072fffd: mov rbx, r9
    rbx = v4472;

    // 0x140730004: xor r9, r8
    r9 = t29;

    // 0x140730007: imul r9, r8
    r9 = t30;

    // 0x14073000b: mov rcx, r9
    rcx = v4699;

    // 0x14073000e: shr rcx, 0x3c
    rcx = t31;

    // 0x140730012: mov r11, r9
    r11 = v4699;

    // 0x140730015: shr r11, 0x20
    r11 = t32;

    // 0x140730019: shr r11, cl
    r11 = t33;

    // 0x14073001c: xor r11, r9
    r11 = t34;

    // 0x14073001f: imul r11, r8
    r11 = t35;

    // 0x140730023: xor r11, rsi
    r11 = t36;

    // 0x140730036: sete r8b
    r8 = t37;

    // 0x14073003a: mov r11, r8
    r11 = v4763;

    // 0x140730047: mov r9, rbx
    r9 = v4679;

    // 0x14073004a: xor r9, r8
    r9 = t38;

    // 0x14073004d: imul r9, r8
    r9 = t39;

    // 0x140730051: mov rcx, r9
    rcx = v4778;

    // 0x140730054: shr rcx, 0x3c
    rcx = t40;

    // 0x140730058: mov rbx, r9
    rbx = v4778;

    // 0x14073005b: shr rbx, 0x20
    rbx = t41;

    // 0x14073005f: shr rbx, cl
    rbx = t42;

    // 0x140730069: mov rdx, r11
    rdx = v4809;

    // 0x140730073: xor rbx, r9
    rbx = t43;

    // 0x140730076: imul rbx, r8
    rbx = t44;

    // 0x14073007a: xor rbx, rsi
    rbx = t45;

    // 0x140730084: mov rsi, rbx
    rsi = v4840;

    // 0x140730087: sub rsi, r10
    rsi = t46;

    // 0x14073008e: sub rsi, r14
    rsi = v4860;

    // 0x14073009f: mov r9, r15
    r9 = v4019;

    // 0x1407300a2: mov r8, r15
    r8 = v4019;

    // 0x1407300a5: xor r8, rdi
    r8 = v4898;

    // 0x1407300ac: mov rcx, r8
    rcx = v4911;

    // 0x1407300b3: mov r13, r8
    r13 = v4911;

    // 0x1407300c7: add r15, rsi
    r15 = t47;

    // 0x1407300db: mov rdi, r9
    rdi = v4900;

    // 0x1407300de: mov r11, r9
    r11 = v4900;

    // 0x1407300e1: xor rdi, rsi
    rdi = v4961;

    // 0x1407300e8: mov rcx, rdi
    rcx = v4974;

    // 0x1407300ef: mov r9, rdi
    r9 = v4974;

    // 0x14073011a: mov rdi, r11
    rdi = v4965;

    // 0x14073011d: xor rdi, rsi
    rdi = v5030;

    // 0x140730124: mov rcx, rdi
    rcx = v5041;

    // 0x14073012b: mov r9, rdi
    r9 = v5041;

    // 0x140730153: mov rax, r12
    rax = v3571;

    // 0x14073015d: add rsi, r10
    rsi = v4415;

    // 0x14073018d: mov r14, r11
    r14 = v4965;

    // 0x140730190: mov rdx, r11
    rdx = v4965;

    // 0x14073019a: xor r14, r9
    r14 = v5158;

    // 0x1407301a1: mov rcx, r14
    rcx = v5182;

    // 0x1407301a8: mov r12, r14
    r12 = v5182;

    // 0x1407301b2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x1407301b6: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x1407301c0: mov r11, qword ptr [rcx + 8]
    r11 = v2048;

    // 0x1407301d3: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x1407301e1: mov r11, qword ptr [rcx + 0x150]
    r11 = v2403;

    // 0x1407301ef: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x140730207: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3071;

    // 0x14073020b: mov r11, qword ptr [rbp - 0x40]
    r11 = v3577;

    // 0x140730242: xor rdx, r8
    rdx = v5361;

    // 0x140730249: mov rcx, rdx
    rcx = v5370;

    // 0x140730250: mov r14, rdx
    r14 = v5370;

    // 0x140730268: sub r14, qword ptr [rbp - 0x30]
    r14 = v5417;

    // 0x14073026c: sub r14, r15
    r14 = v5425;

    // 0x14073026f: sub r14, rdi
    r14 = v5433;

    // 0x140730282: add rsi, rdi
    rsi = v5459;

    // 0x140730296: add rcx, rax
    rcx = v5477;

    // 0x1407302b6: add rcx, rax
    rcx = v5514;

    // 0x1407302b9: mov r9, qword ptr [rbp - 0x68]
    r9 = v4172;

    // 0x1407302bd: imul rcx, r9
    rcx = v5516;

    // 0x1407302de: sub rax, rcx
    rax = v5541;

    // 0x1407302ee: mov r12, qword ptr [rbp - 0x58]
    r12 = v4642;

    // 0x1407302fa: sub rax, rcx
    rax = v5574;

    // 0x14073030a: mov r11, qword ptr [rbp - 0x90]
    r11 = v4809;

    // 0x140730319: sub rax, rcx
    rax = v5609;

    // 0x140730329: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5132;

    // 0x140730338: sub rax, rdx
    rax = v5644;

    // 0x140730350: mov r10, rbx
    r10 = v5354;

    // 0x140730353: or r10, rcx
    r10 = v5662;

    // 0x14073037a: or rdx, qword ptr [rbp - 0xe0]
    rdx = v2899;

    // 0x14073038b: add r15, qword ptr [rbp - 0xc8]
    r15 = t48;

    // 0x140730396: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5239;

    // 0x14073039a: mov rax, rdi
    rax = v5775;

    // 0x14073039d: mov r8, qword ptr [rbp - 0x60]
    r8 = v4472;

    // 0x1407303a1: sub rax, r8
    rax = t49;

    // 0x1407303a4: imul rax, r9
    rax = v5781;

    // 0x1407303a8: add rax, r8
    rax = t50;

    // 0x1407303ab: mov r8, qword ptr [rbp - 0x98]
    r8 = v5226;

    // 0x1407303b2: sub r8, rax
    r8 = t51;

    // 0x1407303b5: mov rbx, r11
    rbx = v5627;

    // 0x1407303b8: or rdx, r11
    rdx = v5751;

    // 0x1407303c3: mov r11, r14
    r11 = v5822;

    // 0x1407303c6: or r11, r12
    r11 = v5592;

    // 0x1407303c9: or r11, rbx
    r11 = v5811;

    // 0x1407303cc: mov r13, r10
    r13 = v5714;

    // 0x1407303cf: or r13, rbx
    r13 = v5811;

    // 0x1407303d6: or rbx, r12
    rbx = v5592;

    // 0x1407303d9: mov r9, qword ptr [rbp - 0x20]
    r9 = v4341;

    // 0x1407303dd: or rbx, r9
    rbx = v5865;

    // 0x1407303e0: mov rsi, r8
    rsi = v5803;

    // 0x1407303e7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5265;

    // 0x1407303ee: xor rcx, r8
    rcx = t52;

    // 0x1407303f1: sub rcx, rax
    rcx = t53;

    // 0x1407303f4: add rax, rsi
    rax = v5793;

    // 0x1407303f7: sub rcx, rsi
    rcx = v5889;

    // 0x1407303fe: add rcx, rax
    rcx = v5897;

    // 0x140730401: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x140730405: mov rax, qword ptr [rbp - 0x18]
    rax = v5489;

    // 0x140730412: or rdx, r10
    rdx = v5813;

    // 0x14073041f: imul rax, rdx
    rax = v5958;

    // 0x140730430: imul rcx, rdi
    rcx = v5775;

    // 0x140730454: xor rsi, r8
    rsi = t54;

    // 0x140730457: mov rax, qword ptr [rbp - 0x60]
    rax = v4472;

    // 0x14073045b: sub rax, rsi
    rax = t55;

    // 0x14073045e: or r11, r10
    r11 = v5714;

    // 0x140730461: or r11, r9
    r11 = v5865;

    // 0x140730468: add rax, rsi
    rax = v6008;

    // 0x140730470: or r9, qword ptr [rbp - 0x68]
    r9 = v4172;

    // 0x14073047e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4965;

    // 0x140730489: mov rax, r8
    rax = v6071;

    // 0x14073048c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3471;

    // 0x140730496: imul r9, rax
    r9 = v6081;

    // 0x1407304ab: add rdi, rdx
    rdi = v6109;

    // 0x1407304ae: sub rax, rdx
    rax = v6121;

    // 0x1407304b5: add rax, rdi
    rax = v6129;

    // 0x1407304c3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5252;

    // 0x1407304ca: sub rcx, rax
    rcx = v6170;

    // 0x1407304d1: add rcx, rax
    rcx = v6168;

    // 0x1407304dc: or rbx, r14
    rbx = v5822;

    // 0x1407304df: mov rax, qword ptr [rbp - 0xc0]
    rax = v5278;

    // 0x1407304e6: sub rax, rsi
    rax = t56;

    // 0x1407304ed: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5239;

    // 0x1407304f1: sub rcx, rsi
    rcx = t57;

    // 0x1407304f4: sub rcx, rbx
    rcx = v6226;

    // 0x1407304fb: add rcx, rbx
    rcx = v6220;

    // 0x1407304fe: add rcx, rsi
    rcx = v6008;

    // 0x14073051a: add rax, r15
    rax = v6275;

    // 0x140730534: add rax, qword ptr [rbp - 0xd8]
    rax = v3435;

    // 0x14073053f: add rax, qword ptr [rbp - 0x38]
    rax = v6316;

    // 0x140730543: add rax, qword ptr [rbp - 0x30]
    rax = v6324;

    // 0x140730547: add rax, qword ptr [rbp - 0x28]
    rax = v6332;

    // 0x14073054b: add rax, qword ptr [rbp - 0x80]
    rax = v6340;

    // 0x14073054f: add rax, qword ptr [rbp - 0x78]
    rax = v6348;

    // 0x14073056b: pop rbp
    rbp = v2057;

    // 0x14044bd76: mov rsp, r12
    rsp = v5925;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5917;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5974;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6043;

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
    rax = v6149;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6184;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v6254;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140015fa8: mov rax, rcx
    rax = v6408;

    // 0x140015fab: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140015fb5: mov r9, rdx
    r9 = v6464;

    // 0x140015fb8: imul r9, r8
    r9 = t58;

    // 0x140015fbc: mov r10, r9
    r10 = v6524;

    // 0x140015fbf: shr r10, 0x20
    r10 = t59;

    // 0x140015fc3: mov rcx, r9
    rcx = v6524;

    // 0x140015fc6: shr rcx, 0x3c
    rcx = t60;

    // 0x140015fca: shr r10, cl
    r10 = t61;

    // 0x140015fcd: xor r10, r9
    r10 = t62;

    // 0x140015fd0: imul r10, r8
    r10 = t63;

    // 0x140015fd4: xor r10, rdx
    r10 = t64;

    // 0x140015fd7: mov bl, byte ptr [rax + 8]
    rbx = t65;

    // 0x140015fda: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140015fed: imul rax, r10
    rax = t66;

    // 0x140015ffb: xor rcx, rdx
    rcx = t67;

    // 0x140015ffe: xor rcx, rax
    rcx = t68;

    // 0x14001600b: imul rax, r10
    rax = t69;

    // 0x140016016: sub rdx, rax
    rdx = t70;

    // 0x140016019: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t71;
    *(uint8_t*)0x7fff001fee4e = t72;
    *(uint8_t*)0x7fff001fee4d = t73;
    *(uint8_t*)0x7fff001fee4c = t74;
    *(uint8_t*)0x7fff001fee4b = t75;
    *(uint8_t*)0x7fff001fee4a = t76;
    *(uint8_t*)0x7fff001fee49 = t77;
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
    *(uint8_t*)0x7fff001fee77 = t78;
    *(uint8_t*)0x7fff001fee76 = t79;
    *(uint8_t*)0x7fff001fee75 = t80;
    *(uint8_t*)0x7fff001fee74 = t81;
    *(uint8_t*)0x7fff001fee73 = t82;
    *(uint8_t*)0x7fff001fee72 = t83;
    *(uint8_t*)0x7fff001fee71 = t84;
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
    *(uint8_t*)0x7fff001fee97 = t85;
    *(uint8_t*)0x7fff001fee96 = t86;
    *(uint8_t*)0x7fff001fee95 = t87;
    *(uint8_t*)0x7fff001fee94 = t88;
    *(uint8_t*)0x7fff001fee93 = t89;
    *(uint8_t*)0x7fff001fee92 = t90;
    *(uint8_t*)0x7fff001fee91 = t91;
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
    *(uint8_t*)0x7fff001feecf = t92;
    *(uint8_t*)0x7fff001feece = t93;
    *(uint8_t*)0x7fff001feecd = t94;
    *(uint8_t*)0x7fff001feecc = t95;
    *(uint8_t*)0x7fff001feecb = t96;
    *(uint8_t*)0x7fff001feeca = t97;
    *(uint8_t*)0x7fff001feec9 = t98;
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
    *(uint8_t*)0x7fff001fee27 = t99;
    *(uint8_t*)0x7fff001fee26 = t100;
    *(uint8_t*)0x7fff001fee25 = t101;
    *(uint8_t*)0x7fff001fee24 = t102;
    *(uint8_t*)0x7fff001fee23 = t103;
    *(uint8_t*)0x7fff001fee22 = t104;
    *(uint8_t*)0x7fff001fee21 = t105;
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
    *(uint8_t*)0x7fff001fef2f = t106;
    *(uint8_t*)0x7fff001fef2e = t107;
    *(uint8_t*)0x7fff001fef2d = t108;
    *(uint8_t*)0x7fff001fef2c = t109;
    *(uint8_t*)0x7fff001fef2b = t110;
    *(uint8_t*)0x7fff001fef2a = t111;
    *(uint8_t*)0x7fff001fef29 = t112;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t113;
    *(uint8_t*)0x7fff001fef3e = t114;
    *(uint8_t*)0x7fff001fef3d = t115;
    *(uint8_t*)0x7fff001fef3c = t116;
    *(uint8_t*)0x7fff001fef3b = t117;
    *(uint8_t*)0x7fff001fef3a = t118;
    *(uint8_t*)0x7fff001fef39 = t119;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t120;
    *(uint8_t*)0x7fff001fef46 = t121;
    *(uint8_t*)0x7fff001fef45 = t122;
    *(uint8_t*)0x7fff001fef44 = t123;
    *(uint8_t*)0x7fff001fef43 = t124;
    *(uint8_t*)0x7fff001fef42 = t125;
    *(uint8_t*)0x7fff001fef41 = t126;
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
    *(uint8_t*)0x7fff001fef67 = t127;
    *(uint8_t*)0x7fff001fef66 = t128;
    *(uint8_t*)0x7fff001fef65 = t129;
    *(uint8_t*)0x7fff001fef64 = t130;
    *(uint8_t*)0x7fff001fef63 = t131;
    *(uint8_t*)0x7fff001fef62 = t132;
    *(uint8_t*)0x7fff001fef61 = t133;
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
    *(uint8_t*)0x7fff001fef97 = t134;
    *(uint8_t*)0x7fff001fef96 = t135;
    *(uint8_t*)0x7fff001fef95 = t136;
    *(uint8_t*)0x7fff001fef94 = t137;
    *(uint8_t*)0x7fff001fef93 = t138;
    *(uint8_t*)0x7fff001fef92 = t139;
    *(uint8_t*)0x7fff001fef91 = t140;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t141;
    *(uint8_t*)0x7fff001fef9e = t142;
    *(uint8_t*)0x7fff001fef9d = t143;
    *(uint8_t*)0x7fff001fef9c = t144;
    *(uint8_t*)0x7fff001fef9b = t145;
    *(uint8_t*)0x7fff001fef9a = t146;
    *(uint8_t*)0x7fff001fef99 = t147;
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
    *(uint8_t*)0x7fff001fefb7 = t148;
    *(uint8_t*)0x7fff001fefb6 = t149;
    *(uint8_t*)0x7fff001fefb5 = t150;
    *(uint8_t*)0x7fff001fefb4 = t151;
    *(uint8_t*)0x7fff001fefb3 = t152;
    *(uint8_t*)0x7fff001fefb2 = t153;
    *(uint8_t*)0x7fff001fefb1 = t154;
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

    // 0x1403ecbff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14141e72a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14141e73b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14072f9c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t127;
    *(uint8_t*)0x7fff001fee36 = t128;
    *(uint8_t*)0x7fff001fee35 = t129;
    *(uint8_t*)0x7fff001fee34 = t130;
    *(uint8_t*)0x7fff001fee33 = t131;
    *(uint8_t*)0x7fff001fee32 = t132;
    *(uint8_t*)0x7fff001fee31 = t133;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14072f9fa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1e0f916de8a2779d;

    // 0x14072f9fd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14072fa0d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x1e0f916de8a2779e;

    // 0x14072fa13: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x14072fa4d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xbdf3c028478c36a9;

    // 0x14072fa54: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2899;

    // 0x14072fa68: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xbdf3c028478c36aa;

    // 0x14072fa72: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2931;

    // 0x14072faa3: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x8662ceba5dce579c;

    // 0x14072faad: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x14072fade: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3071;

    // 0x14072faea: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x14072fb6c: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072fbad: cmp rbx, r14
    *(bytes<0>*)<sym> = v3158;

    // 0x14072fbb4: cmp rdx, r14
    *(bytes<0>*)<sym> = v3189;

    // 0x14072fbd4: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072fbe1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3435;

    // 0x14072fc19: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x3a;
    *(uint8_t*)0x7fff001fed66 = 0x62;
    *(uint8_t*)0x7fff001fed65 = 0xd2;
    *(uint8_t*)0x7fff001fed64 = 0xb;
    *(uint8_t*)0x7fff001fed63 = 0xab;
    *(uint8_t*)0x7fff001fed62 = 0xfe;
    *(uint8_t*)0x7fff001fed61 = 0x7b;
    *(uint64_t*)0x7fff001fed60 = v3471;

    // 0x14072fc5d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3577;

    // 0x14072fd85: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x829778f64afcd277;

    // 0x14072fdb9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3984;

    // 0x14072fe4c: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xf2;

    // 0x14072fe55: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4172;

    // 0x14072feae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8bc534ffad8ea235;

    // 0x14072fee3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4341;

    // 0x14072ffc0: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x4b;
    *(uint8_t*)0x7fff001fede6 = 0x27;
    *(uint8_t*)0x7fff001fede5 = 0x23;
    *(uint8_t*)0x7fff001fede4 = 0x5a;
    *(uint8_t*)0x7fff001fede3 = 0x88;
    *(uint8_t*)0x7fff001fede2 = 0xda;
    *(uint8_t*)0x7fff001fede1 = 0x54;
    *(uint64_t*)0x7fff001fede0 = v4170;

    // 0x14072ffde: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4642;

    // 0x140730000: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t155;
    *(uint8_t*)0x7fff001fedd6 = t156;
    *(uint8_t*)0x7fff001fedd5 = t157;
    *(uint8_t*)0x7fff001fedd4 = t158;
    *(uint8_t*)0x7fff001fedd3 = t159;
    *(uint8_t*)0x7fff001fedd2 = t160;
    *(uint8_t*)0x7fff001fedd1 = t161;
    *(uint64_t*)0x7fff001fedd0 = v4472;

    // 0x140730033: cmp r11, rcx
    *(bytes<0>*)<sym> = t162;

    // 0x14073006c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4809;

    // 0x14073007d: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t163;
    *(uint8_t*)0x7fff001fed6e = t164;
    *(uint8_t*)0x7fff001fed6d = t165;
    *(uint8_t*)0x7fff001fed6c = t166;
    *(uint8_t*)0x7fff001fed6b = t167;
    *(uint8_t*)0x7fff001fed6a = t168;
    *(uint8_t*)0x7fff001fed69 = t169;
    *(uint64_t*)0x7fff001fed68 = v4840;

    // 0x14073008a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4415;

    // 0x140730091: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4659;

    // 0x140730171: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5132;

    // 0x140730193: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4965;

    // 0x1407301b9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xc0;
    *(uint8_t*)0x7fff001fed8e = 0xb9;
    *(uint8_t*)0x7fff001fed8d = 0xf0;
    *(uint8_t*)0x7fff001fed8c = 0x40;
    *(uint8_t*)0x7fff001fed8b = 0xd3;
    *(uint8_t*)0x7fff001fed8a = 0x9e;
    *(uint8_t*)0x7fff001fed89 = 0x6c;
    *(uint64_t*)0x7fff001fed88 = v5213;

    // 0x1407301c4: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t170;
    *(uint8_t*)0x7fff001fed9e = t171;
    *(uint8_t*)0x7fff001fed9d = t172;
    *(uint8_t*)0x7fff001fed9c = t173;
    *(uint8_t*)0x7fff001fed9b = t174;
    *(uint8_t*)0x7fff001fed9a = t175;
    *(uint8_t*)0x7fff001fed99 = t176;
    *(uint64_t*)0x7fff001fed98 = v5226;

    // 0x1407301cf: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v5239;

    // 0x1407301da: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t177;
    *(uint8_t*)0x7fff001fed7e = t178;
    *(uint8_t*)0x7fff001fed7d = t179;
    *(uint8_t*)0x7fff001fed7c = t180;
    *(uint8_t*)0x7fff001fed7b = t181;
    *(uint8_t*)0x7fff001fed7a = t182;
    *(uint8_t*)0x7fff001fed79 = t183;
    *(uint64_t*)0x7fff001fed78 = v5252;

    // 0x1407301e8: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t184;
    *(uint8_t*)0x7fff001fed96 = t185;
    *(uint8_t*)0x7fff001fed95 = t186;
    *(uint8_t*)0x7fff001fed94 = t187;
    *(uint8_t*)0x7fff001fed93 = t188;
    *(uint8_t*)0x7fff001fed92 = t189;
    *(uint8_t*)0x7fff001fed91 = t190;
    *(uint64_t*)0x7fff001fed90 = v5265;

    // 0x1407301f6: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t191;
    *(uint8_t*)0x7fff001fed76 = t192;
    *(uint8_t*)0x7fff001fed75 = t193;
    *(uint8_t*)0x7fff001fed74 = t194;
    *(uint8_t*)0x7fff001fed73 = t195;
    *(uint8_t*)0x7fff001fed72 = t196;
    *(uint8_t*)0x7fff001fed71 = t197;
    *(uint64_t*)0x7fff001fed70 = v5278;

    // 0x14073020f: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v5295;

    // 0x14073022c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa94ec92cb977ab2b;

    // 0x140730299: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x6c;
    *(uint8_t*)0x7fff001fee1e = 0x73;
    *(uint8_t*)0x7fff001fee1d = 0xfc;
    *(uint8_t*)0x7fff001fee1c = 0x3e;
    *(uint8_t*)0x7fff001fee1b = 0x71;
    *(uint8_t*)0x7fff001fee1a = 0xbf;
    *(uint8_t*)0x7fff001fee19 = 0x56;
    *(uint64_t*)0x7fff001fee18 = v5489;

    // 0x1407302c1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xfa;
    *(uint8_t*)0x7fff001fedf6 = 0xbb;
    *(uint8_t*)0x7fff001fedf5 = 0xe8;
    *(uint8_t*)0x7fff001fedf4 = 0xc6;
    *(uint8_t*)0x7fff001fedf3 = 0xd8;
    *(uint8_t*)0x7fff001fedf2 = 0x73;
    *(uint8_t*)0x7fff001fedf1 = 0x19;
    *(uint64_t*)0x7fff001fedf0 = v5526;

    // 0x1407302da: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5559;

    // 0x1407302f6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5594;

    // 0x140730315: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5629;

    // 0x140730334: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5664;

    // 0x14073034c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5697;

    // 0x140730409: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x6c;
    *(uint8_t*)0x7fff001fee46 = 0x73;
    *(uint8_t*)0x7fff001fee45 = 0xfc;
    *(uint8_t*)0x7fff001fee44 = 0x3e;
    *(uint8_t*)0x7fff001fee43 = 0x71;
    *(uint8_t*)0x7fff001fee42 = 0xbf;
    *(uint8_t*)0x7fff001fee41 = 0x56;
    *(uint64_t*)0x7fff001fee40 = v5927;

    // 0x14073040d: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
    *(uint64_t*)0x7fff001fee48 = v5917;

    // 0x140730434: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5974;

    // 0x14073046b: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t205;
    *(uint8_t*)0x7fff001fee96 = t206;
    *(uint8_t*)0x7fff001fee95 = t207;
    *(uint8_t*)0x7fff001fee94 = t208;
    *(uint8_t*)0x7fff001fee93 = t209;
    *(uint8_t*)0x7fff001fee92 = t210;
    *(uint8_t*)0x7fff001fee91 = t211;
    *(uint64_t*)0x7fff001fee90 = v6043;

    // 0x1407304b8: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6149;

    // 0x1407304d4: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6184;

    // 0x140730501: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t212;
    *(uint8_t*)0x7fff001fefb6 = t213;
    *(uint8_t*)0x7fff001fefb5 = t214;
    *(uint8_t*)0x7fff001fefb4 = t215;
    *(uint8_t*)0x7fff001fefb3 = t216;
    *(uint8_t*)0x7fff001fefb2 = t217;
    *(uint8_t*)0x7fff001fefb1 = t218;
    *(uint64_t*)0x7fff001fefb0 = v6254;

    // 0x14073051d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x91;
    *(uint8_t*)0x7fff001fefde = 0xc2;
    *(uint8_t*)0x7fff001fefdd = 0x74;
    *(uint8_t*)0x7fff001fefdc = 0x38;
    *(uint8_t*)0x7fff001fefdb = 0x8b;
    *(uint8_t*)0x7fff001fefda = 0x82;
    *(uint8_t*)0x7fff001fefd9 = 0x8d;
    *(uint64_t*)0x7fff001fefd8 = v6283;

    // 0x14044bd79: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x14044bd7e;

    // 0x14044bd86: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x14044bd8a;

    // 0x140015fa2: push rsi
    *(uint8_t*)0x7fff001feff7 = t219;
    *(uint8_t*)0x7fff001feff6 = t220;
    *(uint8_t*)0x7fff001feff5 = t221;
    *(uint8_t*)0x7fff001feff4 = t222;
    *(uint8_t*)0x7fff001feff3 = t223;
    *(uint8_t*)0x7fff001feff2 = t224;
    *(uint8_t*)0x7fff001feff1 = t225;
    *(uint64_t*)0x7fff001feff0 = v6428;

    // 0x140015fa3: push rbx
    *(uint8_t*)0x7fff001fefef = t226;
    *(uint8_t*)0x7fff001fefee = t227;
    *(uint8_t*)0x7fff001fefed = t228;
    *(uint8_t*)0x7fff001fefec = t229;
    *(uint8_t*)0x7fff001fefeb = t230;
    *(uint8_t*)0x7fff001fefea = t231;
    *(uint8_t*)0x7fff001fefe9 = t232;
    *(uint64_t*)0x7fff001fefe8 = v6458;

    // 0x140016019: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x14001601b;

    // 0x2324422ef848a8e0: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t233;
    *(uint8_t*)0xcc059b3dc5935d98 = t233;

    // 0x2324422ef848a8e2: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t234;
    *(uint8_t*)0xcc059b3dc5935d98 = t234;

    // 0x2324422ef848a8e4: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t235;
    *(uint8_t*)0xcc059b3dc5935d98 = t235;

    // 0x2324422ef848a8e6: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t236;
    *(uint8_t*)0xcc059b3dc5935d98 = t236;

    // 0x2324422ef848a8e8: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t237;
    *(uint8_t*)0xcc059b3dc5935d98 = t237;

    // 0x2324422ef848a8ea: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t238;
    *(uint8_t*)0xcc059b3dc5935d98 = t238;

    // 0x2324422ef848a8ec: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t239;
    *(uint8_t*)0xcc059b3dc5935d98 = t239;

    // 0x2324422ef848a8ee: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t240;
    *(uint8_t*)0xcc059b3dc5935d98 = t240;

    // 0x2324422ef848a8f0: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t241;
    *(uint8_t*)0xcc059b3dc5935d98 = t241;

    // 0x2324422ef848a8f2: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t242;
    *(uint8_t*)0xcc059b3dc5935d98 = t242;

    // 0x2324422ef848a8f4: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t243;
    *(uint8_t*)0xcc059b3dc5935d98 = t243;

    // 0x2324422ef848a8f6: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t244;
    *(uint8_t*)0xcc059b3dc5935d98 = t244;

    // 0x2324422ef848a8f8: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t245;
    *(uint8_t*)0xcc059b3dc5935d98 = t245;

    // 0x2324422ef848a8fa: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t246;
    *(uint8_t*)0xcc059b3dc5935d98 = t246;

    // 0x2324422ef848a8fc: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t247;
    *(uint8_t*)0xcc059b3dc5935d98 = t247;

    // 0x2324422ef848a8fe: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t248;
    *(uint8_t*)0xcc059b3dc5935d98 = t248;

    // 0x2324422ef848a900: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t249;
    *(uint8_t*)0xcc059b3dc5935d98 = t249;

    // 0x2324422ef848a902: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t250;
    *(uint8_t*)0xcc059b3dc5935d98 = t250;

    // 0x2324422ef848a904: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t251;
    *(uint8_t*)0xcc059b3dc5935d98 = t251;

    // 0x2324422ef848a906: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t252;
    *(uint8_t*)0xcc059b3dc5935d98 = t252;

    // 0x2324422ef848a908: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t253;
    *(uint8_t*)0xcc059b3dc5935d98 = t253;

    // 0x2324422ef848a90a: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t254;
    *(uint8_t*)0xcc059b3dc5935d98 = t254;

    // 0x2324422ef848a90c: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t255;
    *(uint8_t*)0xcc059b3dc5935d98 = t255;

    // 0x2324422ef848a90e: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t256;
    *(uint8_t*)0xcc059b3dc5935d98 = t256;

    // 0x2324422ef848a910: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t257;
    *(uint8_t*)0xcc059b3dc5935d98 = t257;

    // 0x2324422ef848a912: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t258;
    *(uint8_t*)0xcc059b3dc5935d98 = t258;

    // 0x2324422ef848a914: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t259;
    *(uint8_t*)0xcc059b3dc5935d98 = t259;

    // 0x2324422ef848a916: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t260;
    *(uint8_t*)0xcc059b3dc5935d98 = t260;

    // 0x2324422ef848a918: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t261;
    *(uint8_t*)0xcc059b3dc5935d98 = t261;

    // 0x2324422ef848a91a: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t262;
    *(uint8_t*)0xcc059b3dc5935d98 = t262;

    // 0x2324422ef848a91c: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t263;
    *(uint8_t*)0xcc059b3dc5935d98 = t263;

    // 0x2324422ef848a91e: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t264;
    *(uint8_t*)0xcc059b3dc5935d98 = t264;

    // 0x2324422ef848a920: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t265;
    *(uint8_t*)0xcc059b3dc5935d98 = t265;

    // 0x2324422ef848a922: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t266;
    *(uint8_t*)0xcc059b3dc5935d98 = t266;

    // 0x2324422ef848a924: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t267;
    *(uint8_t*)0xcc059b3dc5935d98 = t267;

    // 0x2324422ef848a926: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t268;
    *(uint8_t*)0xcc059b3dc5935d98 = t268;

    // 0x2324422ef848a928: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t269;
    *(uint8_t*)0xcc059b3dc5935d98 = t269;

    // 0x2324422ef848a92a: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t270;
    *(uint8_t*)0xcc059b3dc5935d98 = t270;

    // 0x2324422ef848a92c: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t271;
    *(uint8_t*)0xcc059b3dc5935d98 = t271;

    // 0x2324422ef848a92e: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t272;
    *(uint8_t*)0xcc059b3dc5935d98 = t272;

    // 0x2324422ef848a930: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t273;
    *(uint8_t*)0xcc059b3dc5935d98 = t273;

    // 0x2324422ef848a932: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t274;
    *(uint8_t*)0xcc059b3dc5935d98 = t274;

    // 0x2324422ef848a934: add byte ptr [rax], al
    *(uint8_t*)0xcc059b3dc5935d98 = t275;
    *(uint8_t*)0xcc059b3dc5935d98 = t275;
```
