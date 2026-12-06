# Devirtualized pseudocode — chain driver_1404884a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404884a8` |
| seed | `0xf5e3891f9a6168d9` |
| insns_emulated | `4000` |
| expected_insns | `958` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba33d64` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 7093 |
| stmts after lifting | 7992 |
| constant-only writes before fold | 7283 |
| constant-only writes after fold  | 7283 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 6632 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x0
   rdx = 0x7fff001ff050
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba33d66
```

## CSE common sub-expressions

```
    t1 = (v3974 ^ v3972)
    t2 = (v3978 * v3972)
    t3 = (v3989 >> 0x3c)
    t4 = (v4015 >> 0x28)
    t5 = zext<?>(v4026)
    t6 = (v4019 >> (zext<64>(extract<7:0>(v3991)) & 0x3f))
    t7 = (v4029 ^ v3985)
    t8 = (v4045 ^ v4043)
    t9 = (v4047 * v4043)
   t10 = (v4058 >> 0x3c)
   t11 = (v4067 >> 0x28)
   t12 = zext<?>(v4078)
   t13 = (v4071 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t14 = (v4036 * v3972)
   t15 = (v4081 ^ v4054)
   t16 = (v4092 * v4043)
   t17 = (v4088 ^ v4099)
   t18 = (v4110 ^ v4103)
   t19 = concat(0x0, ((v4124 == 0) ? 0x1 : 0x0))
   t20 = (v4141 ^ v4139)
   t21 = (v4156 * v4139)
   t22 = (v4167 >> 0x3c)
   t23 = (v4176 >> 0x28)
   t24 = zext<?>(v4191)
   t25 = (v4184 >> (zext<64>(extract<7:0>(v4169)) & 0x3f))
   t26 = (v4194 ^ v4163)
   t27 = (v4201 * v4139)
   t28 = (v4208 ^ v4099)
   t29 = (v4230 ^ v4212)
   t30 = concat(0x0, ((v4244 == 0) ? 0x1 : 0x0))
   t31 = (v4239 | v4119)
   t32 = concat(extract<63:8>(v4119), ((v4264 == 1) ? 0x1 : 0x0))
   t33 = (v4270 ^ v4268)
   t34 = (v4272 * v4268)
   t35 = (v4283 >> 0x3c)
   t36 = (v4292 >> 0x28)
   t37 = zext<?>(v4303)
   t38 = (v4296 >> (zext<64>(extract<7:0>(v4285)) & 0x3f))
   t39 = (v4306 ^ v4279)
   t40 = (v4313 * v4268)
   t41 = concat(extract<63:8>(v4119), 0x0)
   t42 = (v4320 ^ v4099)
   t43 = concat(0x0, ((v4360 == 0) ? 0x1 : 0x0))
   t44 = concat(0x0, ((v4360 == 1) ? 0x1 : 0x0))
   t45 = (v5366 | v5268)
   t46 = (v5368 | v4246)
   t47 = (v5375 | v4126)
   t48 = (v5403 * v5396)
   t49 = (v5409 + v5405)
   t50 = (v5411 * v2059)
   t51 = concat(extract<63:8>(v5405), 0x20)
   t52 = (v5669 ^ v5667)
   t53 = (v5671 * v5667)
   t54 = (v5682 >> 0x3c)
   t55 = concat(extract<63:8>(v5678), 0x68)
   t56 = (v5691 >> 0x28)
   t57 = zext<?>(v5704)
   t58 = (v5697 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
   t59 = (v5707 ^ v5693)
   t60 = (v5714 * v5667)
   t61 = (v5721 ^ v4099)
   t62 = (v5800 + v5792)
   t63 = (v5725 - v6278)
   t64 = (v6294 + v6286)
   t65 = -(v6312)
   t66 = (v6430 * v6432)
   t67 = (v6432 - v6438)
   t68 = (v6434 - v6438)
   t69 = (v6618 & 0xffffffffffffff00)
   t70 = (v6627 | v6620)
   t71 = (v6636 * v6616)
   t72 = (v6616 - v6629)
   t73 = (v6638 - v6629)
   t74 = concat(0x0, (((v4244 == 0) ? 0x1 : 0x0) | v4372))
   t75 = concat(0x0, (((v4124 == 0) ? 0x1 : 0x0) | 0x1))
   t76 = concat(0x0, ((((v4124 == 0) ? 0x1 : 0x0) | 0x1) | (((v4244 == 0) ? 0x1 : 0x0) | v4372)))
   t77 = concat(0x0, (((((v4124 == 0) ? 0x1 : 0x0) | 0x1) | (((v4244 == 0) ? 0x1 : 0x0) | v4372)) & 0xe9))
   t78 = zext<?>(v7124)
   t79 = (v7127 * v7115)
   t80 = (v7140 - v7134)
   t81 = (v7189 - v7191)
   t82 = (v7201 + v7193)
   t83 = (v7211 * v7203)
   t84 = (v7224 + v7218)
   t85 = (v7279 - v7281)
   t86 = (v7283 - v7291)
   t87 = (v7303 + v7301)
   t88 = extract<63:56>(v2048)
   t89 = extract<55:48>(v2048)
   t90 = extract<47:40>(v2048)
   t91 = extract<39:32>(v2048)
   t92 = extract<31:24>(v2048)
   t93 = extract<23:16>(v2048)
   t94 = extract<15:8>(v2048)
   t95 = extract<63:56>(v2050)
   t96 = extract<55:48>(v2050)
   t97 = extract<47:40>(v2050)
   t98 = extract<39:32>(v2050)
   t99 = extract<31:24>(v2050)
  t100 = extract<23:16>(v2050)
  t101 = extract<15:8>(v2050)
  t102 = extract<63:56>(v2054)
  t103 = extract<55:48>(v2054)
  t104 = extract<47:40>(v2054)
  t105 = extract<39:32>(v2054)
  t106 = extract<31:24>(v2054)
  t107 = extract<23:16>(v2054)
  t108 = extract<15:8>(v2054)
  t109 = extract<63:56>(v2058)
  t110 = extract<55:48>(v2058)
  t111 = extract<47:40>(v2058)
  t112 = extract<39:32>(v2058)
  t113 = extract<31:24>(v2058)
  t114 = extract<23:16>(v2058)
  t115 = extract<15:8>(v2058)
  t116 = extract<63:56>(v2056)
  t117 = extract<55:48>(v2056)
  t118 = extract<47:40>(v2056)
  t119 = extract<39:32>(v2056)
  t120 = extract<31:24>(v2056)
  t121 = extract<23:16>(v2056)
  t122 = extract<15:8>(v2056)
  t123 = extract<63:56>(v2051)
  t124 = extract<55:48>(v2051)
  t125 = extract<47:40>(v2051)
  t126 = extract<39:32>(v2051)
  t127 = extract<31:24>(v2051)
  t128 = extract<23:16>(v2051)
  t129 = extract<15:8>(v2051)
  t130 = extract<63:56>(v2053)
  t131 = extract<55:48>(v2053)
  t132 = extract<47:40>(v2053)
  t133 = extract<39:32>(v2053)
  t134 = extract<31:24>(v2053)
  t135 = extract<23:16>(v2053)
  t136 = extract<15:8>(v2053)
  t137 = extract<63:56>(v2055)
  t138 = extract<55:48>(v2055)
  t139 = extract<47:40>(v2055)
  t140 = extract<39:32>(v2055)
  t141 = extract<31:24>(v2055)
  t142 = extract<23:16>(v2055)
  t143 = extract<15:8>(v2055)
  t144 = extract<63:56>(v2057)
  t145 = extract<55:48>(v2057)
  t146 = extract<47:40>(v2057)
  t147 = extract<39:32>(v2057)
  t148 = extract<31:24>(v2057)
  t149 = extract<23:16>(v2057)
  t150 = extract<15:8>(v2057)
  t151 = extract<63:56>(v2403)
  t152 = extract<55:48>(v2403)
  t153 = extract<47:40>(v2403)
  t154 = extract<39:32>(v2403)
  t155 = extract<31:24>(v2403)
  t156 = extract<23:16>(v2403)
  t157 = extract<15:8>(v2403)
  t158 = extract<63:56>(v2059)
  t159 = extract<55:48>(v2059)
  t160 = extract<47:40>(v2059)
  t161 = extract<39:32>(v2059)
  t162 = extract<31:24>(v2059)
  t163 = extract<23:16>(v2059)
  t164 = extract<15:8>(v2059)
  t165 = extract<63:56>(v2049)
  t166 = extract<55:48>(v2049)
  t167 = extract<47:40>(v2049)
  t168 = extract<39:32>(v2049)
  t169 = extract<31:24>(v2049)
  t170 = extract<23:16>(v2049)
  t171 = extract<15:8>(v2049)
  t172 = extract<31:0>(v3991)
  t173 = extract<31:0>(v4060)
  t174 = extract<63:56>(v3976)
  t175 = extract<55:48>(v3976)
  t176 = extract<47:40>(v3976)
  t177 = extract<39:32>(v3976)
  t178 = extract<31:24>(v3976)
  t179 = extract<23:16>(v3976)
  t180 = extract<15:8>(v3976)
  t181 = extract<31:0>(v4169)
  t182 = extract<63:56>(v4099)
  t183 = extract<55:48>(v4099)
  t184 = extract<47:40>(v4099)
  t185 = extract<39:32>(v4099)
  t186 = extract<31:24>(v4099)
  t187 = extract<23:16>(v4099)
  t188 = extract<15:8>(v4099)
  t189 = extract<31:0>(v4285)
  t190 = (v4331 - v4338)
  t191 = extract<63:56>(v5436)
  t192 = extract<55:48>(v5436)
  t193 = extract<47:40>(v5436)
  t194 = extract<39:32>(v5436)
  t195 = extract<31:24>(v5436)
  t196 = extract<23:16>(v5436)
  t197 = extract<15:8>(v5436)
  t198 = extract<63:56>(v5451)
  t199 = extract<55:48>(v5451)
  t200 = extract<47:40>(v5451)
  t201 = extract<39:32>(v5451)
  t202 = extract<31:24>(v5451)
  t203 = extract<23:16>(v5451)
  t204 = extract<15:8>(v5451)
  t205 = extract<63:56>(v5554)
  t206 = extract<55:48>(v5554)
  t207 = extract<47:40>(v5554)
  t208 = extract<39:32>(v5554)
  t209 = extract<31:24>(v5554)
  t210 = extract<23:16>(v5554)
  t211 = extract<15:8>(v5554)
  t212 = extract<63:56>(v5567)
  t213 = extract<55:48>(v5567)
  t214 = extract<47:40>(v5567)
  t215 = extract<39:32>(v5567)
  t216 = extract<31:24>(v5567)
  t217 = extract<23:16>(v5567)
  t218 = extract<15:8>(v5567)
  t219 = extract<63:56>(v5580)
  t220 = extract<55:48>(v5580)
  t221 = extract<47:40>(v5580)
  t222 = extract<39:32>(v5580)
  t223 = extract<31:24>(v5580)
  t224 = extract<23:16>(v5580)
  t225 = extract<15:8>(v5580)
  t226 = extract<63:56>(v5593)
  t227 = extract<55:48>(v5593)
  t228 = extract<47:40>(v5593)
  t229 = extract<39:32>(v5593)
  t230 = extract<31:24>(v5593)
  t231 = extract<23:16>(v5593)
  t232 = extract<15:8>(v5593)
  t233 = extract<63:56>(v5606)
  t234 = extract<55:48>(v5606)
  t235 = extract<47:40>(v5606)
  t236 = extract<39:32>(v5606)
  t237 = extract<31:24>(v5606)
  t238 = extract<23:16>(v5606)
  t239 = extract<15:8>(v5606)
  t240 = extract<63:56>(v5619)
  t241 = extract<55:48>(v5619)
  t242 = extract<47:40>(v5619)
  t243 = extract<39:32>(v5619)
  t244 = extract<31:24>(v5619)
  t245 = extract<23:16>(v5619)
  t246 = extract<15:8>(v5619)
  t247 = extract<31:0>(v5684)
  t248 = extract<63:56>(v6525)
  t249 = extract<55:48>(v6525)
  t250 = extract<47:40>(v6525)
  t251 = extract<39:32>(v6525)
  t252 = extract<31:24>(v6525)
  t253 = extract<23:16>(v6525)
  t254 = extract<15:8>(v6525)
  t255 = extract<63:56>(v6712)
  t256 = extract<55:48>(v6712)
  t257 = extract<47:40>(v6712)
  t258 = extract<39:32>(v6712)
  t259 = extract<31:24>(v6712)
  t260 = extract<23:16>(v6712)
  t261 = extract<15:8>(v6712)
  t262 = extract<63:56>(v6932)
  t263 = extract<55:48>(v6932)
  t264 = extract<47:40>(v6932)
  t265 = extract<39:32>(v6932)
  t266 = extract<31:24>(v6932)
  t267 = extract<23:16>(v6932)
  t268 = extract<15:8>(v6932)
  t269 = (((((v4124 == 0) ? 0x1 : 0x0) | 0x1) | (((v4244 == 0) ? 0x1 : 0x0) | v4372)) & 0xe9)
  t270 = zext<?>(v7123)
  t271 = extract<63:56>(v7168)
  t272 = extract<55:48>(v7168)
  t273 = extract<47:40>(v7168)
  t274 = extract<39:32>(v7168)
  t275 = extract<31:24>(v7168)
  t276 = extract<23:16>(v7168)
  t277 = extract<15:8>(v7168)
  t278 = extract<63:56>(v7232)
  t279 = extract<55:48>(v7232)
  t280 = extract<47:40>(v7232)
  t281 = extract<39:32>(v7232)
  t282 = extract<31:24>(v7232)
  t283 = extract<23:16>(v7232)
  t284 = extract<15:8>(v7232)
  t285 = extract<63:56>(v7253)
  t286 = extract<55:48>(v7253)
  t287 = extract<47:40>(v7253)
  t288 = extract<39:32>(v7253)
  t289 = extract<31:24>(v7253)
  t290 = extract<23:16>(v7253)
  t291 = extract<15:8>(v7253)
  t292 = extract<63:56>(v7266)
  t293 = extract<55:48>(v7266)
  t294 = extract<47:40>(v7266)
  t295 = extract<39:32>(v7266)
  t296 = extract<31:24>(v7266)
  t297 = extract<23:16>(v7266)
  t298 = extract<15:8>(v7266)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141642474: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cc37ff: mov rbp, rsp
    rbp = v2783;

    // 0x140cc3809: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140cc3811: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140cc3819: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x140cc385d: mov rdx, rcx
    rdx = v2878;

    // 0x140cc3890: add rdi, rcx
    rdi = v2947;

    // 0x140cc389c: mov rbx, r13
    rbx = v2807;

    // 0x140cc38a9: mov rcx, r9
    rcx = v2985;

    // 0x140cc38b0: mov r14, r13
    r14 = v2807;

    // 0x140cc38c1: mov rdx, r8
    rdx = v3014;

    // 0x140cc38cf: add rdx, r10
    rdx = v3027;

    // 0x140cc38d2: mov r11, rdx
    r11 = v3031;

    // 0x140cc38d5: add rdx, rcx
    rdx = v2991;

    // 0x140cc3941: mov r9, rcx
    r9 = v3058;

    // 0x140cc3948: mov rbx, r13
    rbx = v2807;

    // 0x140cc3a23: mov r14, qword ptr [rbp - 0x50]
    r14 = v2809;

    // 0x140cc3a4c: mov rsi, r13
    rsi = v2807;

    // 0x140cc3a4f: xor rsi, rax
    rsi = v3627;

    // 0x140cc3a56: mov rdx, rsi
    rdx = v3638;

    // 0x140cc3a66: mov rdi, rsi
    rdi = v3638;

    // 0x140cc3a76: mov r9, rdi
    r9 = v3688;

    // 0x140cc3a83: mov r8, r13
    r8 = v2807;

    // 0x140cc3a86: xor r8, rdi
    r8 = v3697;

    // 0x140cc3a8d: mov rdx, r8
    rdx = v3708;

    // 0x140cc3a94: mov rsi, r8
    rsi = v3708;

    // 0x140cc3ab9: mov rdi, r13
    rdi = v2807;

    // 0x140cc3abc: xor rdi, rax
    rdi = v3763;

    // 0x140cc3ac3: mov rdx, rdi
    rdx = v3774;

    // 0x140cc3aca: mov r8, rdi
    r8 = v3774;

    // 0x140cc3b14: mov rdi, r13
    rdi = v2807;

    // 0x140cc3b17: xor rdi, rsi
    rdi = v3874;

    // 0x140cc3b1e: mov rdx, rdi
    rdx = v3885;

    // 0x140cc3b25: mov r8, rdi
    r8 = v3885;

    // 0x140cc3b57: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x140cc3b5b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140cc3b6a: mov r8, rcx
    r8 = v3970;

    // 0x140cc3b6d: mov rdx, rcx
    rdx = v3970;

    // 0x140cc3b70: xor r8, rax
    r8 = t1;

    // 0x140cc3b73: imul r8, rax
    r8 = t2;

    // 0x140cc3b77: mov rsi, r8
    rsi = v3985;

    // 0x140cc3b7a: shr rsi, 0x3c
    rsi = t3;

    // 0x140cc3b87: mov rdi, r8
    rdi = v3985;

    // 0x140cc3b8d: shr rdi, cl
    rdi = t4;

    // 0x140cc3b90: mov ecx, esi
    rcx = t5;

    // 0x140cc3b92: shr rdi, cl
    rdi = t6;

    // 0x140cc3b95: xor rdi, r8
    rdi = t7;

    // 0x140cc3ba2: mov r9, rdx
    r9 = v3976;

    // 0x140cc3ba5: xor r9, r8
    r9 = t8;

    // 0x140cc3ba8: imul r9, r8
    r9 = t9;

    // 0x140cc3bac: mov rsi, r9
    rsi = v4054;

    // 0x140cc3baf: shr rsi, 0x3c
    rsi = t10;

    // 0x140cc3bb3: mov rbx, r9
    rbx = v4054;

    // 0x140cc3bb9: shr rbx, cl
    rbx = t11;

    // 0x140cc3bbc: mov ecx, esi
    rcx = t12;

    // 0x140cc3bbe: shr rbx, cl
    rbx = t13;

    // 0x140cc3bc1: imul rdi, rax
    rdi = t14;

    // 0x140cc3bc5: xor rbx, r9
    rbx = t15;

    // 0x140cc3bc8: imul rbx, r8
    rbx = t16;

    // 0x140cc3bcc: xor rdi, rbx
    rdi = t17;

    // 0x140cc3bdb: xor rax, rdi
    rax = t18;

    // 0x140cc3bde: setne cl
    rcx = t19;

    // 0x140cc3bf2: mov r8, rdx
    r8 = v3976;

    // 0x140cc3bf5: mov r15, rdx
    r15 = v3976;

    // 0x140cc3bfc: xor r8, rdi
    r8 = t20;

    // 0x140cc3bff: imul r8, rdi
    r8 = t21;

    // 0x140cc3c03: mov rsi, r8
    rsi = v4163;

    // 0x140cc3c06: shr rsi, 0x3c
    rsi = t22;

    // 0x140cc3c0a: mov r9, r8
    r9 = v4163;

    // 0x140cc3c14: shr r9, cl
    r9 = t23;

    // 0x140cc3c17: mov ecx, esi
    rcx = t24;

    // 0x140cc3c19: shr r9, cl
    r9 = t25;

    // 0x140cc3c1c: xor r9, r8
    r9 = t26;

    // 0x140cc3c1f: imul r9, rdi
    r9 = t27;

    // 0x140cc3c23: xor r9, rbx
    r9 = t28;

    // 0x140cc3c39: xor rcx, r9
    rcx = t29;

    // 0x140cc3c3c: setne dl
    rdx = t30;

    // 0x140cc3c46: or rcx, rax
    rcx = t31;

    // 0x140cc3c49: sete al
    rax = t32;

    // 0x140cc3c56: mov r8, r15
    r8 = v4143;

    // 0x140cc3c59: xor r8, rdi
    r8 = t33;

    // 0x140cc3c5c: imul r8, rdi
    r8 = t34;

    // 0x140cc3c60: mov rsi, r8
    rsi = v4279;

    // 0x140cc3c63: shr rsi, 0x3c
    rsi = t35;

    // 0x140cc3c67: mov r9, r8
    r9 = v4279;

    // 0x140cc3c6d: shr r9, cl
    r9 = t36;

    // 0x140cc3c70: mov ecx, esi
    rcx = t37;

    // 0x140cc3c72: shr r9, cl
    r9 = t38;

    // 0x140cc3c75: xor r9, r8
    r9 = t39;

    // 0x140cc3c78: imul r9, rdi
    r9 = t40;

    // 0x140cc3c7c: and al, byte ptr [rbp - 0x20]
    rax = t41;

    // 0x140cc3c7f: xor r9, rbx
    r9 = t42;

    // 0x140cc3c93: setne dl
    rdx = t43;

    // 0x140cc3c9d: sete sil
    rsi = t44;

    // 0x140cc3ca1: mov rdx, rsi
    rdx = v4375;

    // 0x140cc3cae: mov r9, r13
    r9 = v2807;

    // 0x140cc3cb1: xor r9, r8
    r9 = v4379;

    // 0x140cc3cb8: mov rsi, r9
    rsi = v4390;

    // 0x140cc3cc8: mov rdi, r9
    rdi = v4390;

    // 0x140cc3ce8: mov r10, r13
    r10 = v2807;

    // 0x140cc3ceb: xor r10, rax
    r10 = v4460;

    // 0x140cc3cf2: mov rsi, r10
    rsi = v4471;

    // 0x140cc3cf9: mov r15, r10
    r15 = v4471;

    // 0x140cc3d4e: mov r8, r13
    r8 = v2807;

    // 0x140cc3d58: xor r8, rdi
    r8 = v4583;

    // 0x140cc3d5f: mov rsi, r8
    rsi = v4605;

    // 0x140cc3d66: mov r9, r8
    r9 = v4605;

    // 0x140cc3d73: shr r9, cl
    r9 = v4626;

    // 0x140cc3da5: mov r8, r13
    r8 = v2807;

    // 0x140cc3da8: xor r8, rax
    r8 = v4687;

    // 0x140cc3daf: mov rsi, r8
    rsi = v4698;

    // 0x140cc3db6: mov r9, r8
    r9 = v4698;

    // 0x140cc3e09: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x140cc3e1b: mov r12, rax
    r12 = v4813;

    // 0x140cc3e25: mov rdi, r12
    rdi = v4826;

    // 0x140cc3e35: mov r9, r12
    r9 = v4826;

    // 0x140cc3e53: mov rdi, rax
    rdi = v4813;

    // 0x140cc3e5d: mov r13, rdi
    r13 = v4898;

    // 0x140cc3e64: mov r8, rdi
    r8 = v4898;

    // 0x140cc3e72: xor r8, rdi
    r8 = v4898;

    // 0x140cc3e93: mov rdi, rax
    rdi = v4813;

    // 0x140cc3ea4: mov rdx, rdi
    rdx = v4980;

    // 0x140cc3eab: mov r13, rdi
    r13 = v4980;

    // 0x140cc3ebb: xor r13, rdi
    r13 = v4980;

    // 0x140cc3eed: mov rdi, rax
    rdi = v4813;

    // 0x140cc3ef7: mov rax, rdi
    rax = v5075;

    // 0x140cc3efe: mov r13, rdi
    r13 = v5075;

    // 0x140cc3f0b: xor r13, rdi
    r13 = v5075;

    // 0x140cc3f33: mov rax, rcx
    rax = v5149;

    // 0x140cc3f3d: or r10, qword ptr [rbp - 0x28]
    r10 = v4581;

    // 0x140cc3f44: or r11, rsi
    r11 = v4676;

    // 0x140cc3f52: or rax, rcx
    rax = v5190;

    // 0x140cc3f55: or r11, rax
    r11 = v5183;

    // 0x140cc3f58: mov r9, rax
    r9 = v5203;

    // 0x140cc3f69: imul rax, r11
    rax = v5230;

    // 0x140cc3f7a: mov r10, rcx
    r10 = v5238;

    // 0x140cc3f88: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2848;

    // 0x140cc3f8f: or rax, rdx
    rax = v5268;

    // 0x140cc3f96: or rax, rcx
    rax = v5270;

    // 0x140cc3f99: mov rsi, rcx
    rsi = v5277;

    // 0x140cc3f9c: mov r11, qword ptr [rbp - 0x30]
    r11 = v4442;

    // 0x140cc3fa0: or rax, r11
    rax = v5279;

    // 0x140cc3fa3: or rax, r9
    rax = v5290;

    // 0x140cc3fa6: mov r14, qword ptr [rbp - 0x88]
    r14 = v4781;

    // 0x140cc3fad: or rax, r14
    rax = v5297;

    // 0x140cc3fba: imul rcx, rax
    rcx = v5313;

    // 0x140cc3fcb: mov rdi, rax
    rdi = v5321;

    // 0x140cc3fce: mov rax, r9
    rax = v5217;

    // 0x140cc3fd1: or rax, rsi
    rax = v5286;

    // 0x140cc3fd4: mov rcx, rax
    rcx = v5333;

    // 0x140cc3fde: mov r13, rsi
    r13 = v5286;

    // 0x140cc3fe8: mov rax, qword ptr [rbp - 0xa8]
    rax = v4362;

    // 0x140cc3fef: or rax, rdx
    rax = t45;

    // 0x140cc3ff2: or rax, qword ptr [rbp - 0xb0]
    rax = t46;

    // 0x140cc3ff9: or rax, qword ptr [rbp - 0xc0]
    rax = t47;

    // 0x140cc4000: or rax, r14
    rax = v5382;

    // 0x140cc4003: or rax, rcx
    rax = v5389;

    // 0x140cc4010: imul rcx, rax
    rcx = t48;

    // 0x140cc401e: add rax, rcx
    rax = t49;

    // 0x140cc4021: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2673;

    // 0x140cc4031: imul rdi, qword ptr [rsi + 0x150]
    rdi = v2403;

    // 0x140cc4040: imul rax, qword ptr [rsi + 0x158]
    rax = t50;

    // 0x140cc4059: mov r9, qword ptr [rbp - 0x18]
    r9 = v3950;

    // 0x140cc4061: add rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x140cc4079: mov r12, qword ptr [rbp - 0x98]
    r12 = v2807;

    // 0x140cc4080: mov rdx, r12
    rdx = v5495;

    // 0x140cc4083: xor rdx, rax
    rdx = v5493;

    // 0x140cc408a: mov rdi, rdx
    rdi = v5506;

    // 0x140cc4091: mov r14, rdx
    r14 = v5506;

    // 0x140cc4094: mov cl, byte ptr [rbp - 0x48]
    rcx = t51;

    // 0x140cc409f: mov rcx, rsi
    rcx = v5419;

    // 0x140cc40a2: mov rsi, qword ptr [rsi]
    rsi = v2710;

    // 0x140cc40a9: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x140cc40b4: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x140cc40bf: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x140cc40ca: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x140cc40d8: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2057;

    // 0x140cc40e3: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x140cc40fb: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3565;

    // 0x140cc4102: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2955;

    // 0x140cc411f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3976;

    // 0x140cc4123: xor rcx, rdx
    rcx = t52;

    // 0x140cc4126: imul rcx, rdx
    rcx = t53;

    // 0x140cc412a: mov rax, rcx
    rax = v5678;

    // 0x140cc412d: shr rax, 0x3c
    rax = t54;

    // 0x140cc4131: mov r10, rcx
    r10 = v5678;

    // 0x140cc4134: mov rsi, rcx
    rsi = v5678;

    // 0x140cc4137: mov cl, byte ptr [rbp - 0x60]
    rcx = t55;

    // 0x140cc413a: shr r10, cl
    r10 = t56;

    // 0x140cc413d: mov ecx, eax
    rcx = t57;

    // 0x140cc413f: shr r10, cl
    r10 = t58;

    // 0x140cc4142: xor r10, rsi
    r10 = t59;

    // 0x140cc4145: imul r10, rdx
    r10 = t60;

    // 0x140cc4149: xor r10, qword ptr [rbp - 0xf0]
    r10 = t61;

    // 0x140cc4161: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2878;

    // 0x140cc4179: sub rcx, rax
    rcx = v5768;

    // 0x140cc4180: add rcx, rax
    rcx = v5742;

    // 0x140cc4183: mov rax, r10
    rax = v5725;

    // 0x140cc4186: sub rax, rcx
    rax = v5790;

    // 0x140cc4193: add r9, rax
    r9 = t62;

    // 0x140cc419a: add r9, rcx
    r9 = v5782;

    // 0x140cc419d: mov rsi, r12
    rsi = v5495;

    // 0x140cc41aa: xor rsi, rdi
    rsi = v5824;

    // 0x140cc41b1: mov rax, rsi
    rax = v5833;

    // 0x140cc41b8: mov rdx, rsi
    rdx = v5833;

    // 0x140cc41de: sub rdi, r9
    rdi = v5895;

    // 0x140cc41e5: mov rax, rdx
    rax = v5877;

    // 0x140cc41e8: sub rax, r9
    rax = v5909;

    // 0x140cc41eb: sub rax, rdi
    rax = v5911;

    // 0x140cc4207: add rbx, r9
    rbx = v5814;

    // 0x140cc4214: sub r15, rbx
    r15 = v5951;

    // 0x140cc4229: mov rax, qword ptr [rbp - 0xa0]
    rax = v4813;

    // 0x140cc4237: mov rdx, rax
    rdx = v5976;

    // 0x140cc423e: mov r13, rax
    r13 = v5976;

    // 0x140cc424c: xor r13, rax
    r13 = v5976;

    // 0x140cc4256: sub r13, r9
    r13 = v6020;

    // 0x140cc4259: sub r13, rdi
    r13 = v6027;

    // 0x140cc425c: sub r13, r12
    r13 = v6035;

    // 0x140cc425f: sub r13, r15
    r13 = v6043;

    // 0x140cc4281: mov r12, qword ptr [rbp - 0x50]
    r12 = v2809;

    // 0x140cc4288: mov r8, qword ptr [rbp - 0x80]
    r8 = v2906;

    // 0x140cc428c: mov rdx, r8
    rdx = v6084;

    // 0x140cc42ab: imul rsi, rdx
    rsi = v6098;

    // 0x140cc42af: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2805;

    // 0x140cc42e7: imul rsi, rdx
    rsi = v6162;

    // 0x140cc4303: add rbx, qword ptr [rbp - 0x48]
    rbx = v5541;

    // 0x140cc4307: add rbx, r15
    rbx = v6205;

    // 0x140cc4317: add r12, rax
    r12 = v6223;

    // 0x140cc4347: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5755;

    // 0x140cc434f: add r13, r14
    r13 = v5660;

    // 0x140cc4352: sub r10, r13
    r10 = t63;

    // 0x140cc435f: add rax, r10
    rax = t64;

    // 0x140cc4362: mov r8, rax
    r8 = v6296;

    // 0x140cc4374: mov rax, qword ptr [rbp - 0x38]
    rax = v5580;

    // 0x140cc4378: sub rdx, rax
    rdx = t65;

    // 0x140cc4383: sub rsi, rax
    rsi = t65;

    // 0x140cc4386: sub rsi, rdx
    rsi = v6337;

    // 0x140cc4389: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4442;

    // 0x140cc43a3: add r10, r15
    r10 = v6374;

    // 0x140cc43a6: mov rax, rcx
    rax = v6272;

    // 0x140cc43ad: sub r15, r10
    r15 = v6308;

    // 0x140cc43ba: add rcx, r15
    rcx = v6398;

    // 0x140cc43c5: or rbx, rax
    rbx = v6384;

    // 0x140cc43d2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5554;

    // 0x140cc43d9: imul rcx, rdx
    rcx = t66;

    // 0x140cc43dd: mov rax, qword ptr [rbp - 0x40]
    rax = v5606;

    // 0x140cc43e1: sub rdx, rax
    rdx = t67;

    // 0x140cc43e4: mov r9, rbx
    r9 = v6423;

    // 0x140cc43e7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5286;

    // 0x140cc43ee: or r9, rdi
    r9 = v6450;

    // 0x140cc43f1: mov r14, r9
    r14 = v6452;

    // 0x140cc43f8: sub rcx, rax
    rcx = t68;

    // 0x140cc43fb: sub rcx, r14
    rcx = v6465;

    // 0x140cc43fe: sub rdx, r14
    rdx = v6440;

    // 0x140cc4401: add r14, rax
    r14 = v6438;

    // 0x140cc4404: mov r8, qword ptr [rbp - 0x88]
    r8 = v4781;

    // 0x140cc440f: add r14, rcx
    r14 = v6489;

    // 0x140cc4412: sub rdx, rcx
    rdx = v6481;

    // 0x140cc4415: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5203;

    // 0x140cc441d: add rdx, r14
    rdx = v6503;

    // 0x140cc4420: mov r11, qword ptr [rbp - 0x58]
    r11 = v2673;

    // 0x140cc4435: mov rax, qword ptr [rbp - 0x50]
    rax = v2809;

    // 0x140cc4459: mov rax, qword ptr [rbp - 0xf8]
    rax = v5567;

    // 0x140cc4460: mov r12, rax
    r12 = v6616;

    // 0x140cc4463: and r12, 0xffffffffffffff00
    r12 = t69;

    // 0x140cc446d: or rdx, r12
    rdx = t70;

    // 0x140cc447a: imul r12, rax
    r12 = t71;

    // 0x140cc447e: sub rax, rdx
    rax = t72;

    // 0x140cc4485: sub r12, rdx
    r12 = t73;

    // 0x140cc4488: add rdx, r9
    rdx = v6629;

    // 0x140cc448b: sub r12, r9
    r12 = v6654;

    // 0x140cc448e: sub rax, r9
    rax = v6642;

    // 0x140cc4495: add rdx, r12
    rdx = v6662;

    // 0x140cc4498: sub rax, r12
    rax = v6678;

    // 0x140cc449b: mov r14, rcx
    r14 = v6519;

    // 0x140cc44a2: add rax, rdx
    rax = v6690;

    // 0x140cc44a9: mov rax, qword ptr [rbp - 0x108]
    rax = v5421;

    // 0x140cc44be: mov r9, qword ptr [rbp - 0x98]
    r9 = v2807;

    // 0x140cc44d7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3565;

    // 0x140cc44e1: mov r12, r9
    r12 = v6760;

    // 0x140cc44e8: add rcx, r12
    rcx = v6758;

    // 0x140cc44f5: add rcx, rax
    rcx = v6774;

    // 0x140cc44f8: sub rdx, rax
    rdx = v6794;

    // 0x140cc44fb: add rax, r12
    rax = v6770;

    // 0x140cc44fe: sub r9, rax
    r9 = v6760;

    // 0x140cc4505: add rcx, rdx
    rcx = v6802;

    // 0x140cc4508: sub r9, rdx
    r9 = v6826;

    // 0x140cc450f: add r9, rcx
    r9 = v6838;

    // 0x140cc4519: add rsi, qword ptr [rbp - 0x60]
    rsi = v6322;

    // 0x140cc451d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5580;

    // 0x140cc4521: add rcx, rsi
    rcx = v6885;

    // 0x140cc4524: or rbx, r8
    rbx = v6497;

    // 0x140cc4527: mov r12, qword ptr [rbp - 0x118]
    r12 = v5333;

    // 0x140cc452e: or rbx, r12
    rbx = v6902;

    // 0x140cc4531: or r12, r8
    r12 = v6497;

    // 0x140cc4534: mov r9, r8
    r9 = v6497;

    // 0x140cc453e: add rsi, rcx
    rsi = v6887;

    // 0x140cc4548: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6359;

    // 0x140cc4559: sub r8, rcx
    r8 = v6955;

    // 0x140cc455c: mov rax, rdi
    rax = v6450;

    // 0x140cc4563: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5877;

    // 0x140cc456a: sub rdx, rcx
    rdx = v6979;

    // 0x140cc456d: sub rdx, r8
    rdx = v6987;

    // 0x140cc4581: sub r15, qword ptr [rbp - 0x20]
    r15 = v6390;

    // 0x140cc458f: add rdi, r15
    rdi = v7025;

    // 0x140cc4596: sub r15, rdi
    r15 = v7017;

    // 0x140cc45a3: add rsi, r15
    rsi = v7047;

    // 0x140cc45aa: or r9, rax
    r9 = v6971;

    // 0x140cc45ad: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4246;

    // 0x140cc45b4: or cl, byte ptr [rbp - 0xa8]
    rcx = t74;

    // 0x140cc45ba: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2848;

    // 0x140cc45c1: mov rax, qword ptr [rbp - 0x78]
    rax = v5248;

    // 0x140cc45c7: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4126;

    // 0x140cc45ce: or r11b, dl
    r11 = t75;

    // 0x140cc45d1: or r11b, cl
    r11 = t76;

    // 0x140cc45d4: and r11b, al
    r11 = t77;

    // 0x140cc45d7: mov rax, qword ptr [rbp - 0x100]
    rax = v5593;

    // 0x140cc45de: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6192;

    // 0x140cc45e2: sub rax, rdx
    rax = v7111;

    // 0x140cc45e5: movzx r11d, r11b
    r11 = t78;

    // 0x140cc45e9: or r9, r11
    r9 = v7125;

    // 0x140cc45ec: imul r9, rax
    r9 = t79;

    // 0x140cc45f0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4813;

    // 0x140cc45f7: sub rcx, rdx
    rcx = v7138;

    // 0x140cc45fa: sub rcx, r9
    rcx = t80;

    // 0x140cc4602: add rcx, r9
    rcx = v7134;

    // 0x140cc4605: add rcx, rdx
    rcx = v7160;

    // 0x140cc4608: mov r9, qword ptr [rbp - 0x58]
    r9 = v2673;

    // 0x140cc4613: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5606;

    // 0x140cc4617: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6561;

    // 0x140cc461b: sub rcx, rdx
    rcx = t81;

    // 0x140cc4628: add rax, rcx
    rax = t82;

    // 0x140cc462b: or r12, r11
    r12 = v7125;

    // 0x140cc462e: imul r12, rax
    r12 = t83;

    // 0x140cc463f: add rax, r12
    rax = t84;

    // 0x140cc4642: mov r12, r9
    r12 = v7176;

    // 0x140cc464c: mov rax, qword ptr [rbp - 0x128]
    rax = v5436;

    // 0x140cc465a: mov rax, qword ptr [rbp - 0x120]
    rax = v5451;

    // 0x140cc4668: mov rax, qword ptr [rbp - 0x110]
    rax = v5619;

    // 0x140cc466f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2805;

    // 0x140cc4676: sub rax, rdx
    rax = t85;

    // 0x140cc4679: mov r9, qword ptr [rbp - 0x30]
    r9 = v6581;

    // 0x140cc467d: sub rax, r9
    rax = t86;

    // 0x140cc4680: mov rcx, rax
    rcx = v7293;

    // 0x140cc468d: add rax, rcx
    rax = t87;

    // 0x140cc46a4: add rax, rbx
    rax = v7327;

    // 0x140cc46b3: add r13, qword ptr [rbp - 0x18]
    r13 = v7354;

    // 0x140cc46b7: add r13, r8
    r13 = v7362;

    // 0x140cc46c7: add rax, r14
    rax = v7380;

    // 0x140cc46d2: sub r15, rsi
    r15 = v7039;

    // 0x140cc46df: add rax, r15
    rax = v7415;

    // 0x140cc46e7: add r10, qword ptr [rbp - 0x130]
    r10 = v5474;

    // 0x140cc46ee: add r10, qword ptr [rbp - 0x20]
    r10 = v7429;

    // 0x140cc46f2: add r10, rdi
    r10 = v7437;

    // 0x140cc46f5: add r10, rsi
    r10 = v7445;

    // 0x140cc46f8: add r10, rax
    r10 = v7453;

    // 0x140cc4713: pop rbp
    rbp = v2057;

    // 0x14040f896: mov rsp, r12
    rsp = v7240;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6525;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6712;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6731;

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
    rax = v6858;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6932;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7168;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7232;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7253;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7266;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7335;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040f8a6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t88;
    *(uint8_t*)0x7fff001fee4e = t89;
    *(uint8_t*)0x7fff001fee4d = t90;
    *(uint8_t*)0x7fff001fee4c = t91;
    *(uint8_t*)0x7fff001fee4b = t92;
    *(uint8_t*)0x7fff001fee4a = t93;
    *(uint8_t*)0x7fff001fee49 = t94;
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
    *(uint8_t*)0x7fff001fee77 = t95;
    *(uint8_t*)0x7fff001fee76 = t96;
    *(uint8_t*)0x7fff001fee75 = t97;
    *(uint8_t*)0x7fff001fee74 = t98;
    *(uint8_t*)0x7fff001fee73 = t99;
    *(uint8_t*)0x7fff001fee72 = t100;
    *(uint8_t*)0x7fff001fee71 = t101;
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
    *(uint8_t*)0x7fff001fee97 = t102;
    *(uint8_t*)0x7fff001fee96 = t103;
    *(uint8_t*)0x7fff001fee95 = t104;
    *(uint8_t*)0x7fff001fee94 = t105;
    *(uint8_t*)0x7fff001fee93 = t106;
    *(uint8_t*)0x7fff001fee92 = t107;
    *(uint8_t*)0x7fff001fee91 = t108;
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
    *(uint8_t*)0x7fff001feecf = t109;
    *(uint8_t*)0x7fff001feece = t110;
    *(uint8_t*)0x7fff001feecd = t111;
    *(uint8_t*)0x7fff001feecc = t112;
    *(uint8_t*)0x7fff001feecb = t113;
    *(uint8_t*)0x7fff001feeca = t114;
    *(uint8_t*)0x7fff001feec9 = t115;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t116;
    *(uint8_t*)0x7fff001fee26 = t117;
    *(uint8_t*)0x7fff001fee25 = t118;
    *(uint8_t*)0x7fff001fee24 = t119;
    *(uint8_t*)0x7fff001fee23 = t120;
    *(uint8_t*)0x7fff001fee22 = t121;
    *(uint8_t*)0x7fff001fee21 = t122;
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
    *(uint8_t*)0x7fff001fef2f = t123;
    *(uint8_t*)0x7fff001fef2e = t124;
    *(uint8_t*)0x7fff001fef2d = t125;
    *(uint8_t*)0x7fff001fef2c = t126;
    *(uint8_t*)0x7fff001fef2b = t127;
    *(uint8_t*)0x7fff001fef2a = t128;
    *(uint8_t*)0x7fff001fef29 = t129;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t130;
    *(uint8_t*)0x7fff001fef3e = t131;
    *(uint8_t*)0x7fff001fef3d = t132;
    *(uint8_t*)0x7fff001fef3c = t133;
    *(uint8_t*)0x7fff001fef3b = t134;
    *(uint8_t*)0x7fff001fef3a = t135;
    *(uint8_t*)0x7fff001fef39 = t136;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t137;
    *(uint8_t*)0x7fff001fef46 = t138;
    *(uint8_t*)0x7fff001fef45 = t139;
    *(uint8_t*)0x7fff001fef44 = t140;
    *(uint8_t*)0x7fff001fef43 = t141;
    *(uint8_t*)0x7fff001fef42 = t142;
    *(uint8_t*)0x7fff001fef41 = t143;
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
    *(uint8_t*)0x7fff001fef67 = t144;
    *(uint8_t*)0x7fff001fef66 = t145;
    *(uint8_t*)0x7fff001fef65 = t146;
    *(uint8_t*)0x7fff001fef64 = t147;
    *(uint8_t*)0x7fff001fef63 = t148;
    *(uint8_t*)0x7fff001fef62 = t149;
    *(uint8_t*)0x7fff001fef61 = t150;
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
    *(uint8_t*)0x7fff001fef97 = t151;
    *(uint8_t*)0x7fff001fef96 = t152;
    *(uint8_t*)0x7fff001fef95 = t153;
    *(uint8_t*)0x7fff001fef94 = t154;
    *(uint8_t*)0x7fff001fef93 = t155;
    *(uint8_t*)0x7fff001fef92 = t156;
    *(uint8_t*)0x7fff001fef91 = t157;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t158;
    *(uint8_t*)0x7fff001fef9e = t159;
    *(uint8_t*)0x7fff001fef9d = t160;
    *(uint8_t*)0x7fff001fef9c = t161;
    *(uint8_t*)0x7fff001fef9b = t162;
    *(uint8_t*)0x7fff001fef9a = t163;
    *(uint8_t*)0x7fff001fef99 = t164;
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
    *(uint8_t*)0x7fff001fefb7 = t165;
    *(uint8_t*)0x7fff001fefb6 = t166;
    *(uint8_t*)0x7fff001fefb5 = t167;
    *(uint8_t*)0x7fff001fefb4 = t168;
    *(uint8_t*)0x7fff001fefb3 = t169;
    *(uint8_t*)0x7fff001fefb2 = t170;
    *(uint8_t*)0x7fff001fefb1 = t171;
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

    // 0x1404884bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141642485: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141642493: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1416424a8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x3c;
    *(uint8_t*)0x7fff001fefe6 = 0xfa;
    *(uint8_t*)0x7fff001fefe5 = 0xac;
    *(uint8_t*)0x7fff001fefe4 = 0xa3;
    *(uint8_t*)0x7fff001fefe3 = 0x2c;
    *(uint8_t*)0x7fff001fefe2 = 0xa2;
    *(uint8_t*)0x7fff001fefe1 = 0xb2;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140cc37fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t144;
    *(uint8_t*)0x7fff001fee36 = t145;
    *(uint8_t*)0x7fff001fee35 = t146;
    *(uint8_t*)0x7fff001fee34 = t147;
    *(uint8_t*)0x7fff001fee33 = t148;
    *(uint8_t*)0x7fff001fee32 = t149;
    *(uint8_t*)0x7fff001fee31 = t150;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cc3821: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x3c;
    *(uint8_t*)0x7fff001fede6 = 0xfa;
    *(uint8_t*)0x7fff001fede5 = 0xac;
    *(uint8_t*)0x7fff001fede4 = 0xa3;
    *(uint8_t*)0x7fff001fede3 = 0x2c;
    *(uint8_t*)0x7fff001fede2 = 0xa2;
    *(uint8_t*)0x7fff001fede1 = 0xb2;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x140cc383e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc550f015d47e9e7d;

    // 0x140cc3844: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2848;

    // 0x140cc3857: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc550f015d47e9e7e;

    // 0x140cc3860: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2878;

    // 0x140cc386b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x140cc3875: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2906;

    // 0x140cc3893: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2955;

    // 0x140cc3900: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140cc3914: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc391d: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc3955: cmp r11, r10
    *(bytes<0>*)<sym> = v3051;

    // 0x140cc395b: cmp rcx, r11
    *(bytes<0>*)<sym> = v3058;

    // 0x140cc39be: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc39c7: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc39d9: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc39e7: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc3a10: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x98;
    *(uint8_t*)0x7fff001fed6e = 0x31;
    *(uint8_t*)0x7fff001fed6d = 0xca;
    *(uint8_t*)0x7fff001fed6c = 0xe2;
    *(uint8_t*)0x7fff001fed6b = 0x7b;
    *(uint8_t*)0x7fff001fed6a = 0xa3;
    *(uint8_t*)0x7fff001fed69 = 0x26;
    *(uint64_t*)0x7fff001fed68 = v3565;

    // 0x140cc3a27: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb7087e6ff6256c0d;

    // 0x140cc3a2d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3602;

    // 0x140cc3a3b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb7087e6ff6256c0e;

    // 0x140cc3af1: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3741;

    // 0x140cc3b46: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9f48099fbb40c7fe;

    // 0x140cc3b53: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3950;

    // 0x140cc3b90: mov ecx, esi
    *(bytes<0>*)<sym> = t172;

    // 0x140cc3bbc: mov ecx, esi
    *(bytes<0>*)<sym> = t173;

    // 0x140cc3be1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4126;

    // 0x140cc3bf8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t174;
    *(uint8_t*)0x7fff001fedce = t175;
    *(uint8_t*)0x7fff001fedcd = t176;
    *(uint8_t*)0x7fff001fedcc = t177;
    *(uint8_t*)0x7fff001fedcb = t178;
    *(uint8_t*)0x7fff001fedca = t179;
    *(uint8_t*)0x7fff001fedc9 = t180;
    *(uint64_t*)0x7fff001fedc8 = v3976;

    // 0x140cc3c17: mov ecx, esi
    *(bytes<0>*)<sym> = t181;

    // 0x140cc3c26: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t182;
    *(uint8_t*)0x7fff001fed46 = t183;
    *(uint8_t*)0x7fff001fed45 = t184;
    *(uint8_t*)0x7fff001fed44 = t185;
    *(uint8_t*)0x7fff001fed43 = t186;
    *(uint8_t*)0x7fff001fed42 = t187;
    *(uint8_t*)0x7fff001fed41 = t188;
    *(uint64_t*)0x7fff001fed40 = v4099;

    // 0x140cc3c3f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4246;

    // 0x140cc3c70: mov ecx, esi
    *(bytes<0>*)<sym> = t189;

    // 0x140cc3c90: cmp r9, rcx
    *(bytes<0>*)<sym> = t190;

    // 0x140cc3c96: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4362;

    // 0x140cc3cda: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4442;

    // 0x140cc3d23: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140cc3d51: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x140cc3d6b: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x88;

    // 0x140cc3ddc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaa833e5c97573b0b;

    // 0x140cc3df1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4781;

    // 0x140cc3e02: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8589c5fdead64c4c;

    // 0x140cc3e96: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x5e;
    *(uint8_t*)0x7fff001fed96 = 0xae;
    *(uint8_t*)0x7fff001fed95 = 0x36;
    *(uint8_t*)0x7fff001fed94 = 0x29;
    *(uint8_t*)0x7fff001fed93 = 0xae;
    *(uint8_t*)0x7fff001fed92 = 0x5d;
    *(uint8_t*)0x7fff001fed91 = 0xde;
    *(uint64_t*)0x7fff001fed90 = v4813;

    // 0x140cc3eb0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x7a;

    // 0x140cc3f22: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa2c2a4b5c1ac4c2d;

    // 0x140cc3f36: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5149;

    // 0x140cc3f4b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5190;

    // 0x140cc3f5b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5203;

    // 0x140cc3f81: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5248;

    // 0x140cc3fd7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5333;

    // 0x140cc3fe1: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5286;

    // 0x140cc402a: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v5421;

    // 0x140cc4039: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t191;
    *(uint8_t*)0x7fff001fed0e = t192;
    *(uint8_t*)0x7fff001fed0d = t193;
    *(uint8_t*)0x7fff001fed0c = t194;
    *(uint8_t*)0x7fff001fed0b = t195;
    *(uint8_t*)0x7fff001fed0a = t196;
    *(uint8_t*)0x7fff001fed09 = t197;
    *(uint64_t*)0x7fff001fed08 = v5436;

    // 0x140cc4048: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t198;
    *(uint8_t*)0x7fff001fed16 = t199;
    *(uint8_t*)0x7fff001fed15 = t200;
    *(uint8_t*)0x7fff001fed14 = t201;
    *(uint8_t*)0x7fff001fed13 = t202;
    *(uint8_t*)0x7fff001fed12 = t203;
    *(uint8_t*)0x7fff001fed11 = t204;
    *(uint64_t*)0x7fff001fed10 = v5451;

    // 0x140cc4068: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v5474;

    // 0x140cc40a5: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x42;
    *(uint8_t*)0x7fff001fedee = 0xe2;
    *(uint8_t*)0x7fff001feded = 0x74;
    *(uint8_t*)0x7fff001fedec = 0x9d;
    *(uint8_t*)0x7fff001fedeb = 0x9b;
    *(uint8_t*)0x7fff001fedea = 0x5d;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v5541;

    // 0x140cc40ad: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t205;
    *(uint8_t*)0x7fff001fed4e = t206;
    *(uint8_t*)0x7fff001fed4d = t207;
    *(uint8_t*)0x7fff001fed4c = t208;
    *(uint8_t*)0x7fff001fed4b = t209;
    *(uint8_t*)0x7fff001fed4a = t210;
    *(uint8_t*)0x7fff001fed49 = t211;
    *(uint64_t*)0x7fff001fed48 = v5554;

    // 0x140cc40b8: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t212;
    *(uint8_t*)0x7fff001fed3e = t213;
    *(uint8_t*)0x7fff001fed3d = t214;
    *(uint8_t*)0x7fff001fed3c = t215;
    *(uint8_t*)0x7fff001fed3b = t216;
    *(uint8_t*)0x7fff001fed3a = t217;
    *(uint8_t*)0x7fff001fed39 = t218;
    *(uint64_t*)0x7fff001fed38 = v5567;

    // 0x140cc40c6: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t219;
    *(uint8_t*)0x7fff001fedfe = t220;
    *(uint8_t*)0x7fff001fedfd = t221;
    *(uint8_t*)0x7fff001fedfc = t222;
    *(uint8_t*)0x7fff001fedfb = t223;
    *(uint8_t*)0x7fff001fedfa = t224;
    *(uint8_t*)0x7fff001fedf9 = t225;
    *(uint64_t*)0x7fff001fedf8 = v5580;

    // 0x140cc40d1: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t226;
    *(uint8_t*)0x7fff001fed36 = t227;
    *(uint8_t*)0x7fff001fed35 = t228;
    *(uint8_t*)0x7fff001fed34 = t229;
    *(uint8_t*)0x7fff001fed33 = t230;
    *(uint8_t*)0x7fff001fed32 = t231;
    *(uint8_t*)0x7fff001fed31 = t232;
    *(uint64_t*)0x7fff001fed30 = v5593;

    // 0x140cc40df: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t233;
    *(uint8_t*)0x7fff001fedf6 = t234;
    *(uint8_t*)0x7fff001fedf5 = t235;
    *(uint8_t*)0x7fff001fedf4 = t236;
    *(uint8_t*)0x7fff001fedf3 = t237;
    *(uint8_t*)0x7fff001fedf2 = t238;
    *(uint8_t*)0x7fff001fedf1 = t239;
    *(uint64_t*)0x7fff001fedf0 = v5606;

    // 0x140cc40ea: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t240;
    *(uint8_t*)0x7fff001fed26 = t241;
    *(uint8_t*)0x7fff001fed25 = t242;
    *(uint8_t*)0x7fff001fed24 = t243;
    *(uint8_t*)0x7fff001fed23 = t244;
    *(uint8_t*)0x7fff001fed22 = t245;
    *(uint8_t*)0x7fff001fed21 = t246;
    *(uint64_t*)0x7fff001fed20 = v5619;

    // 0x140cc4106: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x98;
    *(uint8_t*)0x7fff001ff00e = 0x31;
    *(uint8_t*)0x7fff001ff00d = 0xca;
    *(uint8_t*)0x7fff001ff00c = 0xe2;
    *(uint8_t*)0x7fff001ff00b = 0x7b;
    *(uint8_t*)0x7fff001ff00a = 0xa3;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v5634;

    // 0x140cc413d: mov ecx, eax
    *(bytes<0>*)<sym> = t247;

    // 0x140cc416b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5755;

    // 0x140cc41d0: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x9;
    *(uint8_t*)0x7fff001fedce = 0x5d;
    *(uint8_t*)0x7fff001fedcd = 0x15;
    *(uint8_t*)0x7fff001fedcc = 0x3d;
    *(uint8_t*)0x7fff001fedcb = 0xad;
    *(uint8_t*)0x7fff001fedca = 0xab;
    *(uint8_t*)0x7fff001fedc9 = 0xd7;
    *(uint64_t*)0x7fff001fedc8 = v5877;

    // 0x140cc42ff: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6192;

    // 0x140cc431a: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x85;
    *(uint8_t*)0x7fff001fedc6 = 0x8c;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0xb;
    *(uint8_t*)0x7fff001fedc3 = 0xed;
    *(uint8_t*)0x7fff001fedc2 = 0xed;
    *(uint8_t*)0x7fff001fedc1 = 0x9f;
    *(uint64_t*)0x7fff001fedc0 = v6231;

    // 0x140cc437f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6322;

    // 0x140cc4395: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6359;

    // 0x140cc43c1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6408;

    // 0x140cc4424: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = 0x85;
    *(uint8_t*)0x7fff001fee46 = 0x8c;
    *(uint8_t*)0x7fff001fee45 = 0xa0;
    *(uint8_t*)0x7fff001fee44 = 0xb;
    *(uint8_t*)0x7fff001fee43 = 0xed;
    *(uint8_t*)0x7fff001fee42 = 0xed;
    *(uint8_t*)0x7fff001fee41 = 0x9f;
    *(uint64_t*)0x7fff001fee40 = v6231;

    // 0x140cc4427: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
    *(uint64_t*)0x7fff001fee48 = v6525;

    // 0x140cc443c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x62;
    *(uint8_t*)0x7fff001fee26 = 0x28;
    *(uint8_t*)0x7fff001fee25 = 0x77;
    *(uint8_t*)0x7fff001fee24 = 0x62;
    *(uint8_t*)0x7fff001fee23 = 0x13;
    *(uint8_t*)0x7fff001fee22 = 0x16;
    *(uint8_t*)0x7fff001fee21 = 0x20;
    *(uint64_t*)0x7fff001fee20 = v6561;

    // 0x140cc444d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x16;
    *(uint8_t*)0x7fff001fee06 = 0x90;
    *(uint8_t*)0x7fff001fee05 = 0x67;
    *(uint8_t*)0x7fff001fee04 = 0xce;
    *(uint8_t*)0x7fff001fee03 = 0xaf;
    *(uint8_t*)0x7fff001fee02 = 0xf4;
    *(uint8_t*)0x7fff001fee01 = 0x23;
    *(uint64_t*)0x7fff001fee00 = v6581;

    // 0x140cc44a5: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
    *(uint64_t*)0x7fff001fee70 = v6712;

    // 0x140cc44b0: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6731;

    // 0x140cc4512: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x98;
    *(uint8_t*)0x7fff001fef36 = 0x31;
    *(uint8_t*)0x7fff001fef35 = 0xca;
    *(uint8_t*)0x7fff001fef34 = 0xe2;
    *(uint8_t*)0x7fff001fef33 = 0x7b;
    *(uint8_t*)0x7fff001fef32 = 0xa3;
    *(uint8_t*)0x7fff001fef31 = 0x26;
    *(uint64_t*)0x7fff001fef30 = v6858;

    // 0x140cc4541: mov qword ptr [r11 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v6932;

    // 0x140cc45e5: movzx r11d, r11b
    *(bytes<0>*)<sym> = t269;
    *(bytes<0>*)<sym> = t270;

    // 0x140cc460c: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
    *(uint64_t*)0x7fff001fef40 = v7168;

    // 0x140cc4645: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
    *(uint64_t*)0x7fff001fef60 = v7232;

    // 0x140cc4653: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v7253;

    // 0x140cc4661: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
    *(uint64_t*)0x7fff001fef98 = v7266;

    // 0x140cc46a7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v7335;

    // 0x140cc46ca: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0x5e;
    *(uint8_t*)0x7fff001fefdd = 0x1e;
    *(uint8_t*)0x7fff001fefdc = 0x3b;
    *(uint8_t*)0x7fff001fefdb = 0x3a;
    *(uint8_t*)0x7fff001fefda = 0x13;
    *(uint8_t*)0x7fff001fefd9 = 0x3;
    *(uint64_t*)0x7fff001fefd8 = v7388;

    // 0x14040f899: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14040f89e;

    // 0x14040f8a6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14040f8aa;

    // 0x9831cae27ba33d64: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = 0xc;
```
