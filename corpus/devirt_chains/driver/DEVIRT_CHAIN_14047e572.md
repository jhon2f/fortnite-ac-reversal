# Devirtualized pseudocode — chain driver_14047e572

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047e572` |
| seed | `0x6b71d67e88cb2f7b` |
| insns_emulated | `3055` |
| expected_insns | `355` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4a746406190afce2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 387 |
| raw mem_writes | 5950 |
| stmts after lifting | 1199 |
| constant-only writes before fold | 718 |
| constant-only writes after fold  | 718 |
| byte-stores coalesced | 63 |
| stmts killed by DCE | 257 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x77c67b58306c8d64
   rcx = 0xbf180ee70b617618
   rdx = 0x4a746406190ae87c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4a746406190afce4
```

## CSE common sub-expressions

```
    t1 = (v3302 ^ v3300)
    t2 = (v3304 * v3300)
    t3 = (v3315 >> 0x3c)
    t4 = (v3324 >> 0x20)
    t5 = (v3326 >> (zext<64>(extract<7:0>(v3317)) & 0x3f))
    t6 = (v3342 ^ v3340)
    t7 = (v3344 * v3340)
    t8 = (v3355 >> 0x3c)
    t9 = (v3364 >> 0x20)
   t10 = (v3366 >> (zext<64>(extract<7:0>(v3357)) & 0x3f))
   t11 = (v3333 ^ v3311)
   t12 = (v3380 * v3300)
   t13 = (v3373 ^ v3351)
   t14 = (v3391 * v3340)
   t15 = (v3387 ^ v3398)
   t16 = (v3409 ^ v3402)
   t17 = (v3420 ^ v3418)
   t18 = (v3422 * v3418)
   t19 = (v3433 >> 0x3c)
   t20 = (v3442 >> 0x20)
   t21 = (v3444 >> (zext<64>(extract<7:0>(v3435)) & 0x3f))
   t22 = (v3451 ^ v3429)
   t23 = (v3458 * v3418)
   t24 = (v3465 ^ v3398)
   t25 = (v3476 ^ v3469)
   t26 = (v3478 | v3411)
   t27 = concat(extract<63:8>(v3411), ((v3517 == 1) ? 0x1 : 0x0))
   t28 = (v3523 ^ v3521)
   t29 = (v3525 * v3521)
   t30 = (v3536 >> 0x3c)
   t31 = (v3545 >> 0x20)
   t32 = (v3547 >> (zext<64>(extract<7:0>(v3538)) & 0x3f))
   t33 = (v3554 ^ v3532)
   t34 = (v3561 * v3521)
   t35 = (v3568 ^ v3398)
   t36 = concat(0x0, ((v3601 == 1) ? 0x1 : 0x0))
   t37 = (v3253 ^ v3609)
   t38 = (v3611 * v3609)
   t39 = (v3622 >> 0x3c)
   t40 = (v3631 >> 0x20)
   t41 = (v3633 >> (zext<64>(extract<7:0>(v3624)) & 0x3f))
   t42 = (v3640 ^ v3618)
   t43 = (v3665 * v3609)
   t44 = (v3672 ^ v3398)
   t45 = (v3701 + v3693)
   t46 = zext<?>(v3766)
   t47 = zext<?>(v3769)
   t48 = zext<?>(v3779)
   t49 = zext<?>(v3782)
   t50 = zext<?>(v3790)
   t51 = zext<?>(v3799)
   t52 = zext<?>(v3808)
   t53 = zext<?>(v3816)
   t54 = zext<?>(v3825)
   t55 = zext<?>(v3828)
   t56 = zext<?>(v3837)
   t57 = (v3845 >> 0x1d)
   t58 = zext<?>(v3854)
   t59 = zext<?>(v3857)
   t60 = (v3865 >> 0x1c)
   t61 = zext<?>(v3874)
   t62 = concat(0x0, (((~(v3891) & ~(v3895)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v3907)
   t64 = zext<?>(v3918)
   t65 = zext<?>(v3927)
   t66 = (v3928 << 0x1d)
   t67 = (v3838 | v3938)
   t68 = zext<?>(v3952)
   t69 = zext<?>(v3960)
   t70 = (v3968 >> 0x3a)
   t71 = (v3762 >> 0x39)
   t72 = concat(extract<63:8>(v3977), (extract<7:0>(v3977) & 0x1d))
   t73 = zext<?>(v3991)
   t74 = zext<?>(v3999)
   t75 = concat(extract<63:8>(v4000), ((v4013 == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, ((((~(v3891) & ~(v3895)) == 1) ? 0x1 : 0x0) & ((v4013 == 1) ? 0x1 : 0x0)))
   t77 = concat(0x1fffff, (((~(v4026) & ~(v4030)) == 1) ? 0x1 : 0x0))
   t78 = concat(0x1fffff, ((((~(v4026) & ~(v4030)) == 1) ? 0x1 : 0x0) | ((((~(v3891) & ~(v3895)) == 1) ? 0x1 : 0x0) & ((v4013 == 1) ? 0x1 : 0x0))))
   t79 = concat(0x1fffff, (((((~(v4026) & ~(v4030)) == 1) ? 0x1 : 0x0) | ((((~(v3891) & ~(v3895)) == 1) ? 0x1 : 0x0) & ((v4013 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v3977) & 0x1d)))
   t80 = concat(extract<63:8>(v3970), (extract<7:0>(v3970) + zext<?>(v4051)))
   t81 = (v4088 & v3945)
   t82 = concat(extract<63:8>(v3970), ((extract<7:0>(v3970) + zext<?>(v4051)) - (((((~(v4026) & ~(v4030)) == 1) ? 0x1 : 0x0) | ((((~(v3891) & ~(v3895)) == 1) ? 0x1 : 0x0) & ((v4013 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v3977) & 0x1d))))
   t83 = concat(extract<63:8>(v3970), (((extract<7:0>(v3970) + zext<?>(v4051)) - (((((~(v4026) & ~(v4030)) == 1) ? 0x1 : 0x0) | ((((~(v3891) & ~(v3895)) == 1) ? 0x1 : 0x0) & ((v4013 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v3977) & 0x1d))) + 0x2e))
   t84 = zext<?>(v4114)
   t85 = (v4115 << 0x3a)
   t86 = (v4090 | v4117)
   t87 = (v4065 - v4124)
   t88 = (v4069 - v4067)
   t89 = (v4312 + v3676)
   t90 = (v4547 * v4545)
   t91 = (v4553 >> 0x20)
   t92 = (v4562 >> 0x3c)
   t93 = (v4555 >> (zext<64>(extract<7:0>(v4564)) & 0x3f))
   t94 = (v4571 ^ v4549)
   t95 = (v4578 * v4545)
   t96 = (v4585 ^ v4543)
   t97 = concat(extract<63:8>(v4483), 0x0)
   t98 = (v4600 * v4589)
   t99 = (v4606 ^ v4543)
  t100 = (v4608 ^ v4602)
  t101 = (v4622 * v4589)
  t102 = (v4628 - v4624)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v2403)
  t167 = extract<55:48>(v2403)
  t168 = extract<47:40>(v2403)
  t169 = extract<39:32>(v2403)
  t170 = extract<31:24>(v2403)
  t171 = extract<23:16>(v2403)
  t172 = extract<15:8>(v2403)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = (v3579 - v3586)
  t188 = extract<31:0>(v3762)
  t189 = (v3766 & 0x1fffffff)
  t190 = (v3779 & 0xa60f3af)
  t191 = (v3782 + v3782)
  t192 = (0xa60f3af + extract<31:0>(v3762))
  t193 = (v3799 & 0x1fffffff)
  t194 = -(v3790)
  t195 = extract<31:0>((v3817 + v3762))
  t196 = (v3825 + 0xa60f3af)
  t197 = (v3828 & 0x1fffffff)
  t198 = extract<31:0>(v3847)
  t199 = (v3854 & 0x1fffffff)
  t200 = (extract<31:0>(v3867) & 0x1a87cb7c)
  t201 = (v3837 - v3808)
  t202 = (v3808 - v3769)
  t203 = ((extract<31:0>(v3847) + 0x1d43e5be) + zext<?>(v3901))
  t204 = (v3907 - v3874)
  t205 = (v3918 - extract<31:0>(v3897))
  t206 = (v3927 & 0x1fffffff)
  t207 = (v3907 & 0x1fffffff)
  t208 = (v3874 | extract<31:0>(v3897))
  t209 = -(v3991)
  t210 = (v3999 & 0x1fffffff)
  t211 = (v3952 - v3960)
  t212 = (v3960 - v3857)
  t213 = (((extract<7:0>(v3970) + zext<?>(v4051)) - (((((~(v4026) & ~(v4030)) == 1) ? 0x1 : 0x0) | ((((~(v3891) & ~(v3895)) == 1) ? 0x1 : 0x0) & ((v4013 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v3977) & 0x1d))) + 0x2e)
  t214 = zext<?>(v4113)
  t215 = extract<63:56>(v4222)
  t216 = extract<55:48>(v4222)
  t217 = extract<47:40>(v4222)
  t218 = extract<39:32>(v4222)
  t219 = extract<31:24>(v4222)
  t220 = extract<23:16>(v4222)
  t221 = extract<15:8>(v4222)
  t222 = extract<63:56>(v4264)
  t223 = extract<55:48>(v4264)
  t224 = extract<47:40>(v4264)
  t225 = extract<39:32>(v4264)
  t226 = extract<31:24>(v4264)
  t227 = extract<23:16>(v4264)
  t228 = extract<15:8>(v4264)
  t229 = extract<63:56>(v4453)
  t230 = extract<55:48>(v4453)
  t231 = extract<47:40>(v4453)
  t232 = extract<39:32>(v4453)
  t233 = extract<31:24>(v4453)
  t234 = extract<23:16>(v4453)
  t235 = extract<15:8>(v4453)
  t236 = extract<63:56>(v4483)
  t237 = extract<55:48>(v4483)
  t238 = extract<47:40>(v4483)
  t239 = extract<39:32>(v4483)
  t240 = extract<31:24>(v4483)
  t241 = extract<23:16>(v4483)
  t242 = extract<15:8>(v4483)
  t243 = extract<7:0>(v4624)
  t244 = (0x2 * extract<7:0>(v4624))
  t245 = (0x3 * extract<7:0>(v4624))
  t246 = (0x4 * extract<7:0>(v4624))
  t247 = (0x5 * extract<7:0>(v4624))
  t248 = (0x6 * extract<7:0>(v4624))
  t249 = (0x7 * extract<7:0>(v4624))
  t250 = (0x8 * extract<7:0>(v4624))
  t251 = (0x9 * extract<7:0>(v4624))
  t252 = (0xa * extract<7:0>(v4624))
  t253 = (0xb * extract<7:0>(v4624))
  t254 = (0xc * extract<7:0>(v4624))
  t255 = (0xd * extract<7:0>(v4624))
  t256 = (0xe * extract<7:0>(v4624))
  t257 = (0xf * extract<7:0>(v4624))
  t258 = (0x10 * extract<7:0>(v4624))
  t259 = (0x11 * extract<7:0>(v4624))
  t260 = (0x12 * extract<7:0>(v4624))
  t261 = (0x13 * extract<7:0>(v4624))
  t262 = (0x14 * extract<7:0>(v4624))
  t263 = (0x15 * extract<7:0>(v4624))
  t264 = (0x16 * extract<7:0>(v4624))
  t265 = (0x17 * extract<7:0>(v4624))
  t266 = (0x18 * extract<7:0>(v4624))
  t267 = (0x19 * extract<7:0>(v4624))
  t268 = (0x1a * extract<7:0>(v4624))
  t269 = (0x1b * extract<7:0>(v4624))
  t270 = (0x1c * extract<7:0>(v4624))
  t271 = (0x1d * extract<7:0>(v4624))
  t272 = (0x1e * extract<7:0>(v4624))
  t273 = (0x1f * extract<7:0>(v4624))
  t274 = (0x20 * extract<7:0>(v4624))
  t275 = (0x21 * extract<7:0>(v4624))
  t276 = (0x22 * extract<7:0>(v4624))
  t277 = (0x23 * extract<7:0>(v4624))
  t278 = (0x24 * extract<7:0>(v4624))
  t279 = (0x25 * extract<7:0>(v4624))
  t280 = (0x26 * extract<7:0>(v4624))
  t281 = (0x27 * extract<7:0>(v4624))
  t282 = (0x28 * extract<7:0>(v4624))
  t283 = (0x29 * extract<7:0>(v4624))
  t284 = (0x2a * extract<7:0>(v4624))
  t285 = (0x2b * extract<7:0>(v4624))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009bb48: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421c0d77: mov rbp, rsp
    rbp = v2770;

    // 0x1421c0d83: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1421c0db4: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1421c0dd8: add rdi, rax
    rdi = v2824;

    // 0x1421c0dec: mov rbx, rsi
    rbx = v2794;

    // 0x1421c0e11: mov rsi, r9
    rsi = v2792;

    // 0x1421c0e1b: mov rcx, rsi
    rcx = v2950;

    // 0x1421c0e22: mov r11, rsi
    r11 = v2950;

    // 0x1421c0e36: mov r8, r9
    r8 = v2792;

    // 0x1421c0e40: mov rcx, r8
    rcx = v2990;

    // 0x1421c0e47: mov rax, r8
    rax = v2990;

    // 0x1421c0e69: mov rdi, r9
    rdi = v2792;

    // 0x1421c0e73: mov rcx, rdi
    rcx = v3052;

    // 0x1421c0e7a: mov rdx, rdi
    rdx = v3052;

    // 0x1421c0e98: mov rdi, r9
    rdi = v2792;

    // 0x1421c0ea2: mov rcx, rdi
    rcx = v3110;

    // 0x1421c0ea9: mov r8, rdi
    r8 = v3110;

    // 0x1421c0f00: mov rcx, r9
    rcx = v3217;

    // 0x1421c0f07: mov rdi, r9
    rdi = v3217;

    // 0x1421c0f14: mov r14, qword ptr [r12 + 0x30]
    r14 = v2050;

    // 0x1421c0f37: mov r9, rax
    r9 = v3280;

    // 0x1421c0f48: mov rsi, r14
    rsi = v3253;

    // 0x1421c0f4b: xor rsi, rdx
    rsi = t1;

    // 0x1421c0f4e: imul rsi, rdx
    rsi = t2;

    // 0x1421c0f52: mov rcx, rsi
    rcx = v3311;

    // 0x1421c0f55: shr rcx, 0x3c
    rcx = t3;

    // 0x1421c0f59: mov rax, rsi
    rax = v3311;

    // 0x1421c0f5c: shr rax, 0x20
    rax = t4;

    // 0x1421c0f60: shr rax, cl
    rax = t5;

    // 0x1421c0f6d: mov r8, r14
    r8 = v3253;

    // 0x1421c0f70: xor r8, rdi
    r8 = t6;

    // 0x1421c0f73: imul r8, rdi
    r8 = t7;

    // 0x1421c0f77: mov rcx, r8
    rcx = v3351;

    // 0x1421c0f7a: shr rcx, 0x3c
    rcx = t8;

    // 0x1421c0f7e: mov r13, r8
    r13 = v3351;

    // 0x1421c0f81: shr r13, 0x20
    r13 = t9;

    // 0x1421c0f85: shr r13, cl
    r13 = t10;

    // 0x1421c0f88: xor rax, rsi
    rax = t11;

    // 0x1421c0f8b: imul rax, rdx
    rax = t12;

    // 0x1421c0f8f: xor r13, r8
    r13 = t13;

    // 0x1421c0f92: imul r13, rdi
    r13 = t14;

    // 0x1421c0f96: xor rax, r13
    rax = t15;

    // 0x1421c0fa3: xor rdx, rax
    rdx = t16;

    // 0x1421c0fb0: mov rsi, r14
    rsi = v3253;

    // 0x1421c0fb3: xor rsi, rax
    rsi = t17;

    // 0x1421c0fb6: imul rsi, rax
    rsi = t18;

    // 0x1421c0fba: mov rcx, rsi
    rcx = v3429;

    // 0x1421c0fbd: shr rcx, 0x3c
    rcx = t19;

    // 0x1421c0fc1: mov rdi, rsi
    rdi = v3429;

    // 0x1421c0fc4: shr rdi, 0x20
    rdi = t20;

    // 0x1421c0fc8: shr rdi, cl
    rdi = t21;

    // 0x1421c0fcb: xor rdi, rsi
    rdi = t22;

    // 0x1421c0fce: imul rdi, rax
    rdi = t23;

    // 0x1421c0fd2: xor rdi, r13
    rdi = t24;

    // 0x1421c0fdf: xor rcx, rdi
    rcx = t25;

    // 0x1421c0ff6: sub rax, r15
    rax = v3498;

    // 0x1421c0ffd: or rcx, rdx
    rcx = t26;

    // 0x1421c1000: sete dl
    rdx = t27;

    // 0x1421c100d: mov rdi, r14
    rdi = v3253;

    // 0x1421c1010: xor rdi, rsi
    rdi = t28;

    // 0x1421c1013: imul rdi, rsi
    rdi = t29;

    // 0x1421c1017: mov rcx, rdi
    rcx = v3532;

    // 0x1421c101a: shr rcx, 0x3c
    rcx = t30;

    // 0x1421c101e: mov r8, rdi
    r8 = v3532;

    // 0x1421c1021: shr r8, 0x20
    r8 = t31;

    // 0x1421c1025: shr r8, cl
    r8 = t32;

    // 0x1421c1028: xor r8, rdi
    r8 = t33;

    // 0x1421c102b: imul r8, rsi
    r8 = t34;

    // 0x1421c1032: xor r8, r13
    r8 = t35;

    // 0x1421c1044: sete dl
    rdx = t36;

    // 0x1421c1047: mov rdi, rdx
    rdi = v3603;

    // 0x1421c1058: xor r14, rsi
    r14 = t37;

    // 0x1421c105b: imul r14, rsi
    r14 = t38;

    // 0x1421c105f: mov rcx, r14
    rcx = v3618;

    // 0x1421c1062: shr rcx, 0x3c
    rcx = t39;

    // 0x1421c1066: mov r10, r14
    r10 = v3618;

    // 0x1421c1069: shr r10, 0x20
    r10 = t40;

    // 0x1421c106d: shr r10, cl
    r10 = t41;

    // 0x1421c1076: xor r10, r14
    r10 = t42;

    // 0x1421c1079: imul r10, rsi
    r10 = t43;

    // 0x1421c107d: xor r10, r13
    r10 = t44;

    // 0x1421c1080: mov rcx, r10
    rcx = v3676;

    // 0x1421c1083: sub rcx, r15
    rcx = v3683;

    // 0x1421c1086: sub rcx, rax
    rcx = v3685;

    // 0x1421c1093: add rdx, rcx
    rdx = t45;

    // 0x1421c1096: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1421c109e: add r15, rcx
    r15 = v3711;

    // 0x1421c10a1: add r15, rax
    r15 = v3724;

    // 0x1421c10b5: add r14, rdx
    r14 = v3742;

    // 0x1421c10b8: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x1421c10c5: mov ecx, r13d
    rcx = t46;

    // 0x1421c10c8: and ecx, ebx
    rcx = t47;

    // 0x1421c10cf: mov eax, r13d
    rax = t48;

    // 0x1421c10d2: and eax, esi
    rax = t49;

    // 0x1421c10d4: add eax, eax
    rax = t50;

    // 0x1421c10d6: add esi, r13d
    rsi = t51;

    // 0x1421c10d9: and esi, ebx
    rsi = t52;

    // 0x1421c10db: neg eax
    rax = t53;

    // 0x1421c10dd: lea r8d, [rax + r13]
    r8 = t54;

    // 0x1421c10e1: add r8d, 0xa60f3af
    r8 = t55;

    // 0x1421c10e8: and r8d, ebx
    r8 = t56;

    // 0x1421c10eb: mov r15, r13
    r15 = v3762;

    // 0x1421c10ee: shr r15, 0x1d
    r15 = t57;

    // 0x1421c10f2: mov edi, r15d
    rdi = t58;

    // 0x1421c10f5: and edi, ebx
    rdi = t59;

    // 0x1421c10f7: mov rax, r13
    rax = v3762;

    // 0x1421c10fa: shr rax, 0x1c
    rax = t60;

    // 0x1421c10fe: and eax, 0x1a87cb7c
    rax = t61;

    // 0x1421c1108: seta dl
    rdx = t62;

    // 0x1421c110d: adc r15d, 0x1d43e5be
    r15 = t63;

    // 0x1421c1114: mov ecx, r15d
    rcx = t63;

    // 0x1421c1117: sub ecx, eax
    rcx = t64;

    // 0x1421c1119: sub ecx, edx
    rcx = t65;

    // 0x1421c111b: mov esi, ecx
    rsi = t65;

    // 0x1421c111d: shl rcx, 0x1d
    rcx = t66;

    // 0x1421c1121: or r8, rcx
    r8 = t67;

    // 0x1421c1124: and esi, ebx
    rsi = t68;

    // 0x1421c1126: and r15d, ebx
    r15 = t69;

    // 0x1421c1129: mov rcx, r13
    rcx = v3762;

    // 0x1421c112c: shr rcx, 0x3a
    rcx = t70;

    // 0x1421c1130: shr r13, 0x39
    r13 = t71;

    // 0x1421c1134: and r13b, 0x1d
    r13 = t72;

    // 0x1421c1138: or eax, edx
    rax = t73;

    // 0x1421c113a: neg eax
    rax = t74;

    // 0x1421c1141: sete al
    rax = t75;

    // 0x1421c1144: and dl, al
    rdx = t76;

    // 0x1421c1149: seta bl
    rbx = t77;

    // 0x1421c114c: or bl, dl
    rbx = t78;

    // 0x1421c114e: add bl, r13b
    rbx = t79;

    // 0x1421c1154: adc cl, 0
    rcx = t80;

    // 0x1421c1157: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1421c115c: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x1421c1164: mov r13, qword ptr [r12 + 0x170]
    r13 = v2049;

    // 0x1421c1176: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2869;

    // 0x1421c117a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2920;

    // 0x1421c118c: and rdi, r8
    rdi = t81;

    // 0x1421c118f: sub cl, bl
    rcx = t82;

    // 0x1421c1191: add cl, 0x2e
    rcx = t83;

    // 0x1421c1194: movzx ecx, cl
    rcx = t84;

    // 0x1421c1197: shl rcx, 0x3a
    rcx = t85;

    // 0x1421c119b: or rdi, rcx
    rdi = t86;

    // 0x1421c11ac: mov rbx, qword ptr [rbp - 8]
    rbx = v3711;

    // 0x1421c11cd: mov r8, qword ptr [rbp - 0x20]
    r8 = v3280;

    // 0x1421c11df: add rdx, rsi
    rdx = v4176;

    // 0x1421c11e2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3647;

    // 0x1421c11e6: or r9, rsi
    r9 = v4186;

    // 0x1421c11f1: or r9, r8
    r9 = v4170;

    // 0x1421c11f4: sub rax, rdi
    rax = t87;

    // 0x1421c11fb: add rax, rdi
    rax = v4124;

    // 0x1421c1207: sub r13, r15
    r13 = t88;

    // 0x1421c120e: add r13, r15
    r13 = v4067;

    // 0x1421c1226: add rax, rcx
    rax = v4285;

    // 0x1421c123b: add rax, r10
    rax = t89;

    // 0x1421c1242: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2832;

    // 0x1421c1246: mov rdi, rbx
    rdi = v4140;

    // 0x1421c1259: add rcx, rax
    rcx = v4340;

    // 0x1421c1272: add rax, rsi
    rax = v4326;

    // 0x1421c1275: add rax, rdx
    rax = v4373;

    // 0x1421c128c: pop rbp
    rbp = v2057;

    // 0x1403f99ff: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4222;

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
    rdx = v4264;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v4433;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v4433;

    // 0x140016112: imul r9, r8
    r9 = t90;

    // 0x140016116: mov r10, r9
    r10 = v4549;

    // 0x140016119: shr r10, 0x20
    r10 = t91;

    // 0x14001611d: mov rcx, r9
    rcx = v4549;

    // 0x140016120: shr rcx, 0x3c
    rcx = t92;

    // 0x140016124: shr r10, cl
    r10 = t93;

    // 0x140016127: xor r10, r9
    r10 = t94;

    // 0x14001612a: imul r10, r8
    r10 = t95;

    // 0x14001612e: xor r10, rax
    r10 = t96;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t97;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t98;

    // 0x140016155: xor rcx, rax
    rcx = t99;

    // 0x140016158: xor rcx, rdx
    rcx = t100;

    // 0x140016165: imul rax, r10
    rax = t101;

    // 0x140016170: sub rdx, rax
    rdx = t102;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee77 = t110;
    *(uint8_t*)0x7fff001fee76 = t111;
    *(uint8_t*)0x7fff001fee75 = t112;
    *(uint8_t*)0x7fff001fee74 = t113;
    *(uint8_t*)0x7fff001fee73 = t114;
    *(uint8_t*)0x7fff001fee72 = t115;
    *(uint8_t*)0x7fff001fee71 = t116;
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
    *(uint8_t*)0x7fff001fee97 = t117;
    *(uint8_t*)0x7fff001fee96 = t118;
    *(uint8_t*)0x7fff001fee95 = t119;
    *(uint8_t*)0x7fff001fee94 = t120;
    *(uint8_t*)0x7fff001fee93 = t121;
    *(uint8_t*)0x7fff001fee92 = t122;
    *(uint8_t*)0x7fff001fee91 = t123;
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
    *(uint8_t*)0x7fff001feecf = t124;
    *(uint8_t*)0x7fff001feece = t125;
    *(uint8_t*)0x7fff001feecd = t126;
    *(uint8_t*)0x7fff001feecc = t127;
    *(uint8_t*)0x7fff001feecb = t128;
    *(uint8_t*)0x7fff001feeca = t129;
    *(uint8_t*)0x7fff001feec9 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001fef2f = t138;
    *(uint8_t*)0x7fff001fef2e = t139;
    *(uint8_t*)0x7fff001fef2d = t140;
    *(uint8_t*)0x7fff001fef2c = t141;
    *(uint8_t*)0x7fff001fef2b = t142;
    *(uint8_t*)0x7fff001fef2a = t143;
    *(uint8_t*)0x7fff001fef29 = t144;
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
    *(uint8_t*)0x7fff001fef3f = t145;
    *(uint8_t*)0x7fff001fef3e = t146;
    *(uint8_t*)0x7fff001fef3d = t147;
    *(uint8_t*)0x7fff001fef3c = t148;
    *(uint8_t*)0x7fff001fef3b = t149;
    *(uint8_t*)0x7fff001fef3a = t150;
    *(uint8_t*)0x7fff001fef39 = t151;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t152;
    *(uint8_t*)0x7fff001fef46 = t153;
    *(uint8_t*)0x7fff001fef45 = t154;
    *(uint8_t*)0x7fff001fef44 = t155;
    *(uint8_t*)0x7fff001fef43 = t156;
    *(uint8_t*)0x7fff001fef42 = t157;
    *(uint8_t*)0x7fff001fef41 = t158;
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef97 = t166;
    *(uint8_t*)0x7fff001fef96 = t167;
    *(uint8_t*)0x7fff001fef95 = t168;
    *(uint8_t*)0x7fff001fef94 = t169;
    *(uint8_t*)0x7fff001fef93 = t170;
    *(uint8_t*)0x7fff001fef92 = t171;
    *(uint8_t*)0x7fff001fef91 = t172;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t173;
    *(uint8_t*)0x7fff001fef9e = t174;
    *(uint8_t*)0x7fff001fef9d = t175;
    *(uint8_t*)0x7fff001fef9c = t176;
    *(uint8_t*)0x7fff001fef9b = t177;
    *(uint8_t*)0x7fff001fef9a = t178;
    *(uint8_t*)0x7fff001fef99 = t179;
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
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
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

    // 0x14047e589: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009bb59: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009bb6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421c0d76: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421c0da5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe27a1a91f4947a06;

    // 0x1421c0dbc: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v2832;

    // 0x1421c0ddb: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x32;
    *(uint8_t*)0x7fff001fee06 = 0x44;
    *(uint8_t*)0x7fff001fee05 = 0x1f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x6b;
    *(uint8_t*)0x7fff001fee02 = 0x14;
    *(uint8_t*)0x7fff001fee01 = 0xe0;
    *(uint64_t*)0x7fff001fee00 = v2869;

    // 0x1421c0def: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x4b;
    *(uint8_t*)0x7fff001fee1e = 0x4d;
    *(uint8_t*)0x7fff001fee1d = 0x6f;
    *(uint8_t*)0x7fff001fee1c = 0xb4;
    *(uint8_t*)0x7fff001fee1b = 0x18;
    *(uint8_t*)0x7fff001fee1a = 0xe1;
    *(uint8_t*)0x7fff001fee19 = 0xcd;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x1421c0e03: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x1;
    *(uint8_t*)0x7fff001fee09 = 0x60;
    *(uint64_t*)0x7fff001fee08 = v2920;

    // 0x1421c0f2a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x25936f591a6e4d78;

    // 0x1421c0f3a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3280;

    // 0x1421c1041: cmp r8, rcx
    *(bytes<0>*)<sym> = t187;

    // 0x1421c1072: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3647;

    // 0x1421c109a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0xf0;
    *(uint8_t*)0x7fff001fee2e = 0xc4;
    *(uint8_t*)0x7fff001fee2d = 0x8c;
    *(uint8_t*)0x7fff001fee2c = 0x48;
    *(uint8_t*)0x7fff001fee2b = 0xb8;
    *(uint8_t*)0x7fff001fee2a = 0x1a;
    *(uint8_t*)0x7fff001fee29 = 0x7c;
    *(uint64_t*)0x7fff001fee28 = v3711;

    // 0x1421c10c5: mov ecx, r13d
    *(bytes<0>*)<sym> = t188;

    // 0x1421c10c8: and ecx, ebx
    *(bytes<0>*)<sym> = t189;

    // 0x1421c10cf: mov eax, r13d
    *(bytes<0>*)<sym> = t188;

    // 0x1421c10d2: and eax, esi
    *(bytes<0>*)<sym> = t190;

    // 0x1421c10d4: add eax, eax
    *(bytes<0>*)<sym> = t191;

    // 0x1421c10d6: add esi, r13d
    *(bytes<0>*)<sym> = t192;

    // 0x1421c10d9: and esi, ebx
    *(bytes<0>*)<sym> = t193;

    // 0x1421c10db: neg eax
    *(bytes<0>*)<sym> = t194;

    // 0x1421c10dd: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t195;

    // 0x1421c10e1: add r8d, 0xa60f3af
    *(bytes<0>*)<sym> = t196;

    // 0x1421c10e8: and r8d, ebx
    *(bytes<0>*)<sym> = t197;

    // 0x1421c10f2: mov edi, r15d
    *(bytes<0>*)<sym> = t198;

    // 0x1421c10f5: and edi, ebx
    *(bytes<0>*)<sym> = t199;

    // 0x1421c10fe: and eax, 0x1a87cb7c
    *(bytes<0>*)<sym> = t200;

    // 0x1421c1105: cmp r8d, esi
    *(bytes<0>*)<sym> = t201;

    // 0x1421c110b: cmp esi, ecx
    *(bytes<0>*)<sym> = t202;

    // 0x1421c110d: adc r15d, 0x1d43e5be
    *(bytes<0>*)<sym> = t203;

    // 0x1421c1117: sub ecx, eax
    *(bytes<0>*)<sym> = t204;

    // 0x1421c1119: sub ecx, edx
    *(bytes<0>*)<sym> = t205;

    // 0x1421c1124: and esi, ebx
    *(bytes<0>*)<sym> = t206;

    // 0x1421c1126: and r15d, ebx
    *(bytes<0>*)<sym> = t207;

    // 0x1421c1138: or eax, edx
    *(bytes<0>*)<sym> = t208;

    // 0x1421c113a: neg eax
    *(bytes<0>*)<sym> = t209;

    // 0x1421c113c: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t210;

    // 0x1421c1146: cmp esi, r15d
    *(bytes<0>*)<sym> = t211;

    // 0x1421c1151: cmp r15d, edi
    *(bytes<0>*)<sym> = t212;

    // 0x1421c117e: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4075;

    // 0x1421c1194: movzx ecx, cl
    *(bytes<0>*)<sym> = t213;
    *(bytes<0>*)<sym> = t214;

    // 0x1421c11fe: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x25;
    *(uint8_t*)0x7fff001fee46 = 0x78;
    *(uint8_t*)0x7fff001fee45 = 0x29;
    *(uint8_t*)0x7fff001fee44 = 0x89;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0x58;
    *(uint8_t*)0x7fff001fee41 = 0x4b;
    *(uint64_t*)0x7fff001fee40 = v3754;

    // 0x1421c1202: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v4222;

    // 0x1421c1211: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t222;
    *(uint8_t*)0x7fff001fefb6 = t223;
    *(uint8_t*)0x7fff001fefb5 = t224;
    *(uint8_t*)0x7fff001fefb4 = t225;
    *(uint8_t*)0x7fff001fefb3 = t226;
    *(uint8_t*)0x7fff001fefb2 = t227;
    *(uint8_t*)0x7fff001fefb1 = t228;
    *(uint64_t*)0x7fff001fefb0 = v4264;

    // 0x1421c1229: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x4d;
    *(uint8_t*)0x7fff001fefde = 0x6d;
    *(uint8_t*)0x7fff001fefdd = 0xb9;
    *(uint8_t*)0x7fff001fefdc = 0x1b;
    *(uint8_t*)0x7fff001fefdb = 0x96;
    *(uint8_t*)0x7fff001fefda = 0x3c;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v4293;

    // 0x1421c125c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x6a;
    *(uint64_t*)0x7fff001fefe0 = v4348;

    // 0x1403f9a02: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1403f9a07;

    // 0x1403f9a0f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1403f9a13;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t229;
    *(uint8_t*)0x7fff001feff6 = t230;
    *(uint8_t*)0x7fff001feff5 = t231;
    *(uint8_t*)0x7fff001feff4 = t232;
    *(uint8_t*)0x7fff001feff3 = t233;
    *(uint8_t*)0x7fff001feff2 = t234;
    *(uint8_t*)0x7fff001feff1 = t235;
    *(uint64_t*)0x7fff001feff0 = v4453;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t236;
    *(uint8_t*)0x7fff001fefee = t237;
    *(uint8_t*)0x7fff001fefed = t238;
    *(uint8_t*)0x7fff001fefec = t239;
    *(uint8_t*)0x7fff001fefeb = t240;
    *(uint8_t*)0x7fff001fefea = t241;
    *(uint8_t*)0x7fff001fefe9 = t242;
    *(uint64_t*)0x7fff001fefe8 = v4483;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x4a746406190ae87c: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t243;
    *(uint8_t*)0x77c67b58306c8d64 = t243;

    // 0x4a746406190ae87e: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t244;
    *(uint8_t*)0x77c67b58306c8d64 = t244;

    // 0x4a746406190ae880: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t245;
    *(uint8_t*)0x77c67b58306c8d64 = t245;

    // 0x4a746406190ae882: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t246;
    *(uint8_t*)0x77c67b58306c8d64 = t246;

    // 0x4a746406190ae884: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t247;
    *(uint8_t*)0x77c67b58306c8d64 = t247;

    // 0x4a746406190ae886: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t248;
    *(uint8_t*)0x77c67b58306c8d64 = t248;

    // 0x4a746406190ae888: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t249;
    *(uint8_t*)0x77c67b58306c8d64 = t249;

    // 0x4a746406190ae88a: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t250;
    *(uint8_t*)0x77c67b58306c8d64 = t250;

    // 0x4a746406190ae88c: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t251;
    *(uint8_t*)0x77c67b58306c8d64 = t251;

    // 0x4a746406190ae88e: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t252;
    *(uint8_t*)0x77c67b58306c8d64 = t252;

    // 0x4a746406190ae890: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t253;
    *(uint8_t*)0x77c67b58306c8d64 = t253;

    // 0x4a746406190ae892: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t254;
    *(uint8_t*)0x77c67b58306c8d64 = t254;

    // 0x4a746406190ae894: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t255;
    *(uint8_t*)0x77c67b58306c8d64 = t255;

    // 0x4a746406190ae896: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t256;
    *(uint8_t*)0x77c67b58306c8d64 = t256;

    // 0x4a746406190ae898: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t257;
    *(uint8_t*)0x77c67b58306c8d64 = t257;

    // 0x4a746406190ae89a: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t258;
    *(uint8_t*)0x77c67b58306c8d64 = t258;

    // 0x4a746406190ae89c: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t259;
    *(uint8_t*)0x77c67b58306c8d64 = t259;

    // 0x4a746406190ae89e: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t260;
    *(uint8_t*)0x77c67b58306c8d64 = t260;

    // 0x4a746406190ae8a0: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t261;
    *(uint8_t*)0x77c67b58306c8d64 = t261;

    // 0x4a746406190ae8a2: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t262;
    *(uint8_t*)0x77c67b58306c8d64 = t262;

    // 0x4a746406190ae8a4: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t263;
    *(uint8_t*)0x77c67b58306c8d64 = t263;

    // 0x4a746406190ae8a6: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t264;
    *(uint8_t*)0x77c67b58306c8d64 = t264;

    // 0x4a746406190ae8a8: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t265;
    *(uint8_t*)0x77c67b58306c8d64 = t265;

    // 0x4a746406190ae8aa: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t266;
    *(uint8_t*)0x77c67b58306c8d64 = t266;

    // 0x4a746406190ae8ac: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t267;
    *(uint8_t*)0x77c67b58306c8d64 = t267;

    // 0x4a746406190ae8ae: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t268;
    *(uint8_t*)0x77c67b58306c8d64 = t268;

    // 0x4a746406190ae8b0: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t269;
    *(uint8_t*)0x77c67b58306c8d64 = t269;

    // 0x4a746406190ae8b2: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t270;
    *(uint8_t*)0x77c67b58306c8d64 = t270;

    // 0x4a746406190ae8b4: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t271;
    *(uint8_t*)0x77c67b58306c8d64 = t271;

    // 0x4a746406190ae8b6: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t272;
    *(uint8_t*)0x77c67b58306c8d64 = t272;

    // 0x4a746406190ae8b8: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t273;
    *(uint8_t*)0x77c67b58306c8d64 = t273;

    // 0x4a746406190ae8ba: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t274;
    *(uint8_t*)0x77c67b58306c8d64 = t274;

    // 0x4a746406190ae8bc: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t275;
    *(uint8_t*)0x77c67b58306c8d64 = t275;

    // 0x4a746406190ae8be: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t276;
    *(uint8_t*)0x77c67b58306c8d64 = t276;

    // 0x4a746406190ae8c0: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t277;
    *(uint8_t*)0x77c67b58306c8d64 = t277;

    // 0x4a746406190ae8c2: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t278;
    *(uint8_t*)0x77c67b58306c8d64 = t278;

    // 0x4a746406190ae8c4: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t279;
    *(uint8_t*)0x77c67b58306c8d64 = t279;

    // 0x4a746406190ae8c6: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t280;
    *(uint8_t*)0x77c67b58306c8d64 = t280;

    // 0x4a746406190ae8c8: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t281;
    *(uint8_t*)0x77c67b58306c8d64 = t281;

    // 0x4a746406190ae8ca: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t282;
    *(uint8_t*)0x77c67b58306c8d64 = t282;

    // 0x4a746406190ae8cc: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t283;
    *(uint8_t*)0x77c67b58306c8d64 = t283;

    // 0x4a746406190ae8ce: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t284;
    *(uint8_t*)0x77c67b58306c8d64 = t284;

    // 0x4a746406190ae8d0: add byte ptr [rax], al
    *(uint8_t*)0x77c67b58306c8d64 = t285;
    *(uint8_t*)0x77c67b58306c8d64 = t285;
```
