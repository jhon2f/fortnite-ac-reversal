# Devirtualized pseudocode — chain driver_1404601a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404601a4` |
| seed | `0xb3961b4e495af78b` |
| insns_emulated | `3950` |
| expected_insns | `1257` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a56` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1201 |
| raw mem_writes | 6613 |
| stmts after lifting | 2710 |
| constant-only writes before fold | 1809 |
| constant-only writes after fold  | 1809 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 998 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a58
```

## CSE common sub-expressions

```
    t1 = (v7294 ^ v3057)
    t2 = (v7476 - v7478)
    t3 = (v7605 & v7615)
    t4 = (v7594 >> 0x26)
    t5 = zext<?>(v7649)
    t6 = zext<?>(v7665)
    t7 = zext<?>(v7689)
    t8 = (v7690 << 0x26)
    t9 = (v7714 * v7716)
   t10 = (v7716 - v7705)
   t11 = (v7718 - v7712)
   t12 = (v8066 - v8042)
   t13 = (v8087 + v8073)
   t14 = (v8228 - v8230)
   t15 = (v8365 + v8230)
   t16 = (v9407 * v9405)
   t17 = (v9413 >> 0x20)
   t18 = (v9422 >> 0x3c)
   t19 = (v9415 >> (zext<64>(extract<7:0>(v9424)) & 0x3f))
   t20 = (v9431 ^ v9409)
   t21 = (v9440 * v9405)
   t22 = (v9447 ^ v9401)
   t23 = (v9472 * v9451)
   t24 = -(v9474)
   t25 = (v9490 * v9451)
   t26 = (v9496 ^ v9401)
   t27 = (v9498 ^ v9492)
   t28 = (v9512 * v9451)
   t29 = (v9518 - v9514)
   t30 = extract<63:56>(v2048)
   t31 = extract<55:48>(v2048)
   t32 = extract<47:40>(v2048)
   t33 = extract<39:32>(v2048)
   t34 = extract<31:24>(v2048)
   t35 = extract<23:16>(v2048)
   t36 = extract<15:8>(v2048)
   t37 = extract<63:56>(v2050)
   t38 = extract<55:48>(v2050)
   t39 = extract<47:40>(v2050)
   t40 = extract<39:32>(v2050)
   t41 = extract<31:24>(v2050)
   t42 = extract<23:16>(v2050)
   t43 = extract<15:8>(v2050)
   t44 = extract<63:56>(v2054)
   t45 = extract<55:48>(v2054)
   t46 = extract<47:40>(v2054)
   t47 = extract<39:32>(v2054)
   t48 = extract<31:24>(v2054)
   t49 = extract<23:16>(v2054)
   t50 = extract<15:8>(v2054)
   t51 = extract<63:56>(v2058)
   t52 = extract<55:48>(v2058)
   t53 = extract<47:40>(v2058)
   t54 = extract<39:32>(v2058)
   t55 = extract<31:24>(v2058)
   t56 = extract<23:16>(v2058)
   t57 = extract<15:8>(v2058)
   t58 = extract<63:56>(v2056)
   t59 = extract<55:48>(v2056)
   t60 = extract<47:40>(v2056)
   t61 = extract<39:32>(v2056)
   t62 = extract<31:24>(v2056)
   t63 = extract<23:16>(v2056)
   t64 = extract<15:8>(v2056)
   t65 = extract<63:56>(v2051)
   t66 = extract<55:48>(v2051)
   t67 = extract<47:40>(v2051)
   t68 = extract<39:32>(v2051)
   t69 = extract<31:24>(v2051)
   t70 = extract<23:16>(v2051)
   t71 = extract<15:8>(v2051)
   t72 = extract<63:56>(v2053)
   t73 = extract<55:48>(v2053)
   t74 = extract<47:40>(v2053)
   t75 = extract<39:32>(v2053)
   t76 = extract<31:24>(v2053)
   t77 = extract<23:16>(v2053)
   t78 = extract<15:8>(v2053)
   t79 = extract<63:56>(v2055)
   t80 = extract<55:48>(v2055)
   t81 = extract<47:40>(v2055)
   t82 = extract<39:32>(v2055)
   t83 = extract<31:24>(v2055)
   t84 = extract<23:16>(v2055)
   t85 = extract<15:8>(v2055)
   t86 = extract<63:56>(v2057)
   t87 = extract<55:48>(v2057)
   t88 = extract<47:40>(v2057)
   t89 = extract<39:32>(v2057)
   t90 = extract<31:24>(v2057)
   t91 = extract<23:16>(v2057)
   t92 = extract<15:8>(v2057)
   t93 = extract<63:56>(v2403)
   t94 = extract<55:48>(v2403)
   t95 = extract<47:40>(v2403)
   t96 = extract<39:32>(v2403)
   t97 = extract<31:24>(v2403)
   t98 = extract<23:16>(v2403)
   t99 = extract<15:8>(v2403)
  t100 = extract<63:56>(v2059)
  t101 = extract<55:48>(v2059)
  t102 = extract<47:40>(v2059)
  t103 = extract<39:32>(v2059)
  t104 = extract<31:24>(v2059)
  t105 = extract<23:16>(v2059)
  t106 = extract<15:8>(v2059)
  t107 = extract<63:56>(v2049)
  t108 = extract<55:48>(v2049)
  t109 = extract<47:40>(v2049)
  t110 = extract<39:32>(v2049)
  t111 = extract<31:24>(v2049)
  t112 = extract<23:16>(v2049)
  t113 = extract<15:8>(v2049)
  t114 = extract<63:56>(v2805)
  t115 = extract<55:48>(v2805)
  t116 = extract<47:40>(v2805)
  t117 = extract<39:32>(v2805)
  t118 = extract<31:24>(v2805)
  t119 = extract<23:16>(v2805)
  t120 = extract<15:8>(v2805)
  t121 = extract<63:56>(v2960)
  t122 = extract<55:48>(v2960)
  t123 = extract<47:40>(v2960)
  t124 = extract<39:32>(v2960)
  t125 = extract<31:24>(v2960)
  t126 = extract<23:16>(v2960)
  t127 = extract<15:8>(v2960)
  t128 = extract<63:56>(v2979)
  t129 = extract<55:48>(v2979)
  t130 = extract<47:40>(v2979)
  t131 = extract<39:32>(v2979)
  t132 = extract<31:24>(v2979)
  t133 = extract<23:16>(v2979)
  t134 = extract<15:8>(v2979)
  t135 = extract<63:56>(v3005)
  t136 = extract<55:48>(v3005)
  t137 = extract<47:40>(v3005)
  t138 = extract<39:32>(v3005)
  t139 = extract<31:24>(v3005)
  t140 = extract<23:16>(v3005)
  t141 = extract<15:8>(v3005)
  t142 = extract<63:56>(v3031)
  t143 = extract<55:48>(v3031)
  t144 = extract<47:40>(v3031)
  t145 = extract<39:32>(v3031)
  t146 = extract<31:24>(v3031)
  t147 = extract<23:16>(v3031)
  t148 = extract<15:8>(v3031)
  t149 = extract<63:56>(v3044)
  t150 = extract<55:48>(v3044)
  t151 = extract<47:40>(v3044)
  t152 = extract<39:32>(v3044)
  t153 = extract<31:24>(v3044)
  t154 = extract<23:16>(v3044)
  t155 = extract<15:8>(v3044)
  t156 = extract<63:56>(v3057)
  t157 = extract<55:48>(v3057)
  t158 = extract<47:40>(v3057)
  t159 = extract<39:32>(v3057)
  t160 = extract<31:24>(v3057)
  t161 = extract<23:16>(v3057)
  t162 = extract<15:8>(v3057)
  t163 = extract<63:56>(v3070)
  t164 = extract<55:48>(v3070)
  t165 = extract<47:40>(v3070)
  t166 = extract<39:32>(v3070)
  t167 = extract<31:24>(v3070)
  t168 = extract<23:16>(v3070)
  t169 = extract<15:8>(v3070)
  t170 = extract<63:56>(v3083)
  t171 = extract<55:48>(v3083)
  t172 = extract<47:40>(v3083)
  t173 = extract<39:32>(v3083)
  t174 = extract<31:24>(v3083)
  t175 = extract<23:16>(v3083)
  t176 = extract<15:8>(v3083)
  t177 = extract<63:56>(v7321)
  t178 = extract<55:48>(v7321)
  t179 = extract<47:40>(v7321)
  t180 = extract<39:32>(v7321)
  t181 = extract<31:24>(v7321)
  t182 = extract<23:16>(v7321)
  t183 = extract<15:8>(v7321)
  t184 = extract<63:56>(v7501)
  t185 = extract<55:48>(v7501)
  t186 = extract<47:40>(v7501)
  t187 = extract<39:32>(v7501)
  t188 = extract<31:24>(v7501)
  t189 = extract<23:16>(v7501)
  t190 = extract<15:8>(v7501)
  t191 = extract<31:0>(v7633)
  t192 = (extract<31:0>(v7633) + zext<?>(v7659))
  t193 = (v7665 - (v7649 + zext<?>(v7683)))
  t194 = extract<63:56>(v8275)
  t195 = extract<55:48>(v8275)
  t196 = extract<47:40>(v8275)
  t197 = extract<39:32>(v8275)
  t198 = extract<31:24>(v8275)
  t199 = extract<23:16>(v8275)
  t200 = extract<15:8>(v8275)
  t201 = extract<63:56>(v7802)
  t202 = extract<55:48>(v7802)
  t203 = extract<47:40>(v7802)
  t204 = extract<39:32>(v7802)
  t205 = extract<31:24>(v7802)
  t206 = extract<23:16>(v7802)
  t207 = extract<15:8>(v7802)
  t208 = extract<63:56>(v8161)
  t209 = extract<55:48>(v8161)
  t210 = extract<47:40>(v8161)
  t211 = extract<39:32>(v8161)
  t212 = extract<31:24>(v8161)
  t213 = extract<23:16>(v8161)
  t214 = extract<15:8>(v8161)
  t215 = extract<63:56>(v8369)
  t216 = extract<55:48>(v8369)
  t217 = extract<47:40>(v8369)
  t218 = extract<39:32>(v8369)
  t219 = extract<31:24>(v8369)
  t220 = extract<23:16>(v8369)
  t221 = extract<15:8>(v8369)
  t222 = extract<63:56>(v9279)
  t223 = extract<55:48>(v9279)
  t224 = extract<47:40>(v9279)
  t225 = extract<39:32>(v9279)
  t226 = extract<31:24>(v9279)
  t227 = extract<23:16>(v9279)
  t228 = extract<15:8>(v9279)
  t229 = extract<63:56>(v9287)
  t230 = extract<55:48>(v9287)
  t231 = extract<47:40>(v9287)
  t232 = extract<39:32>(v9287)
  t233 = extract<31:24>(v9287)
  t234 = extract<23:16>(v9287)
  t235 = extract<15:8>(v9287)
  t236 = extract<63:56>(v9319)
  t237 = extract<55:48>(v9319)
  t238 = extract<47:40>(v9319)
  t239 = extract<39:32>(v9319)
  t240 = extract<31:24>(v9319)
  t241 = extract<23:16>(v9319)
  t242 = extract<15:8>(v9319)
  t243 = extract<63:56>(v9317)
  t244 = extract<55:48>(v9317)
  t245 = extract<47:40>(v9317)
  t246 = extract<39:32>(v9317)
  t247 = extract<31:24>(v9317)
  t248 = extract<23:16>(v9317)
  t249 = extract<15:8>(v9317)
  t250 = extract<7:0>(v9465)
  t251 = (0x2 * extract<7:0>(v9465))
  t252 = (0x3 * extract<7:0>(v9465))
  t253 = (0x4 * extract<7:0>(v9465))
  t254 = (0x5 * extract<7:0>(v9465))
  t255 = (0x6 * extract<7:0>(v9465))
  t256 = (0x7 * extract<7:0>(v9465))
  t257 = (0x8 * extract<7:0>(v9465))
  t258 = (0x9 * extract<7:0>(v9465))
  t259 = (0xa * extract<7:0>(v9465))
  t260 = (0xb * extract<7:0>(v9465))
  t261 = (0xc * extract<7:0>(v9465))
  t262 = (0xd * extract<7:0>(v9465))
  t263 = (0xe * extract<7:0>(v9465))
  t264 = (0xf * extract<7:0>(v9465))
  t265 = (0x10 * extract<7:0>(v9465))
  t266 = (0x11 * extract<7:0>(v9465))
  t267 = (0x12 * extract<7:0>(v9465))
  t268 = (0x13 * extract<7:0>(v9465))
  t269 = (0x14 * extract<7:0>(v9465))
  t270 = (0x15 * extract<7:0>(v9465))
  t271 = (0x16 * extract<7:0>(v9465))
  t272 = (0x17 * extract<7:0>(v9465))
  t273 = (0x18 * extract<7:0>(v9465))
  t274 = (0x19 * extract<7:0>(v9465))
  t275 = (0x1a * extract<7:0>(v9465))
  t276 = (0x1b * extract<7:0>(v9465))
  t277 = (0x1c * extract<7:0>(v9465))
  t278 = (0x1d * extract<7:0>(v9465))
  t279 = (0x1e * extract<7:0>(v9465))
  t280 = (0x1f * extract<7:0>(v9465))
  t281 = (0x20 * extract<7:0>(v9465))
  t282 = (0x21 * extract<7:0>(v9465))
  t283 = (0x22 * extract<7:0>(v9465))
  t284 = (0x23 * extract<7:0>(v9465))
  t285 = (0x24 * extract<7:0>(v9465))
  t286 = (0x25 * extract<7:0>(v9465))
  t287 = (0x26 * extract<7:0>(v9465))
  t288 = (0x27 * extract<7:0>(v9465))
  t289 = (0x28 * extract<7:0>(v9465))
  t290 = (0x29 * extract<7:0>(v9465))
  t291 = (0x2a * extract<7:0>(v9465))
  t292 = (0x2b * extract<7:0>(v9465))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142121667: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a5f7ed: mov rbp, rsp
    rbp = v2770;

    // 0x140a5f7f7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a5f802: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a5f80b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140a5f813: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140a5f856: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140a5f883: add rax, rdx
    rax = v2914;

    // 0x140a5f89e: add rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140a5f8ad: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140a5f8c2: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140a5f8d1: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140a5f8dd: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140a5f8ec: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140a5f8fb: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140a5f907: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140a5f916: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140a5f947: mov rdx, rdi
    rdx = v2818;

    // 0x140a5f967: mov rdi, rcx
    rdi = v3098;

    // 0x140a5f96a: mov rbx, rcx
    rbx = v3098;

    // 0x140a5f96d: xor rdi, rsi
    rdi = v3139;

    // 0x140a5f974: mov rcx, rdi
    rcx = v3152;

    // 0x140a5f97b: mov rax, rdi
    rax = v3152;

    // 0x140a5f992: mov r8, rbx
    r8 = v3143;

    // 0x140a5f995: mov r14, rbx
    r14 = v3143;

    // 0x140a5f998: xor r8, rdi
    r8 = v3188;

    // 0x140a5f99f: mov rcx, r8
    rcx = v3201;

    // 0x140a5f9a6: mov rbx, r8
    rbx = v3201;

    // 0x140a5f9e1: mov rdi, r14
    rdi = v3192;

    // 0x140a5f9eb: xor rdi, rax
    rdi = v3281;

    // 0x140a5f9f2: mov rcx, rdi
    rcx = v3303;

    // 0x140a5f9f9: mov r8, rdi
    r8 = v3303;

    // 0x140a5fa29: or rcx, rsi
    rcx = v3261;

    // 0x140a5fa39: mov rdi, r14
    rdi = v3192;

    // 0x140a5fa3c: xor rdi, rsi
    rdi = v3406;

    // 0x140a5fa43: mov rcx, rdi
    rcx = v3417;

    // 0x140a5fa4a: mov r8, rdi
    r8 = v3417;

    // 0x140a5fa9f: imul r15, rcx
    r15 = v3131;

    // 0x140a5faaa: mov rsi, r8
    rsi = v3536;

    // 0x140a5faad: mov rax, r13
    rax = v3109;

    // 0x140a5fab3: mov rdi, rsi
    rdi = v3542;

    // 0x140a5facf: imul rdx, rcx
    rdx = v3524;

    // 0x140a5fad3: mov r13, rcx
    r13 = v3498;

    // 0x140a5fae7: mov r15, rax
    r15 = v3540;

    // 0x140a5fb21: mov rdx, r11
    rdx = v2880;

    // 0x140a5fb24: xor rdx, rax
    rdx = v3699;

    // 0x140a5fb2b: mov rcx, rdx
    rcx = v3710;

    // 0x140a5fb32: mov rsi, rdx
    rsi = v3710;

    // 0x140a5fb4d: mov rdx, r11
    rdx = v2880;

    // 0x140a5fb50: xor rdx, rax
    rdx = v3750;

    // 0x140a5fb57: mov rcx, rdx
    rcx = v3761;

    // 0x140a5fb5e: mov rdi, rdx
    rdi = v3761;

    // 0x140a5fb72: mov r9, rsi
    r9 = v3746;

    // 0x140a5fb8c: mov rdx, r11
    rdx = v2880;

    // 0x140a5fb8f: xor rdx, rax
    rdx = v3819;

    // 0x140a5fb96: mov rcx, rdx
    rcx = v3830;

    // 0x140a5fb9d: mov rdi, rdx
    rdi = v3830;

    // 0x140a5fbb1: mov rbx, r9
    rbx = v3808;

    // 0x140a5fbc8: mov rax, r11
    rax = v2880;

    // 0x140a5fbce: mov r9, r15
    r9 = v3649;

    // 0x140a5fbd1: sub r9, r11
    r9 = v3909;

    // 0x140a5fbd6: or rcx, rsi
    rcx = v3812;

    // 0x140a5fbed: mov rdi, r11
    rdi = v2880;

    // 0x140a5fbf0: xor rdi, rsi
    rdi = v3946;

    // 0x140a5fbf7: mov rcx, rdi
    rcx = v3957;

    // 0x140a5fbfe: mov r8, rdi
    r8 = v3957;

    // 0x140a5fc30: imul r9, rbx
    r9 = v3911;

    // 0x140a5fc5d: mov rdx, r11
    rdx = v2880;

    // 0x140a5fc69: mov rdi, rsi
    rdi = v4090;

    // 0x140a5fc8c: mov rcx, rdx
    rcx = v4136;

    // 0x140a5fc93: mov rdx, r11
    rdx = v2880;

    // 0x140a5fcae: lea rax, [rdi + rcx]
    rax = v4121;

    // 0x140a5fcb2: mov rcx, rsi
    rcx = v4214;

    // 0x140a5fcc6: or rax, rcx
    rax = v4246;

    // 0x140a5fcc9: mov rcx, r15
    rcx = v3649;

    // 0x140a5fcdd: imul rcx, rbx
    rcx = v4262;

    // 0x140a5fce8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3018;

    // 0x140a5fd0c: imul rax, r13
    rax = v4343;

    // 0x140a5fd3d: mov r13, r10
    r13 = v2820;

    // 0x140a5fd53: imul rcx, rbx
    rcx = v4411;

    // 0x140a5fd62: add r15, rsi
    r15 = v4419;

    // 0x140a5fd6c: sub rcx, rsi
    rcx = v4431;

    // 0x140a5fd6f: mov rbx, rcx
    rbx = v4462;

    // 0x140a5fd77: mov r15, r11
    r15 = v2880;

    // 0x140a5fd7a: mov r9, r11
    r9 = v2880;

    // 0x140a5fd87: mov r12, r11
    r12 = v2880;

    // 0x140a5fd9f: mov rdx, r10
    rdx = v4523;

    // 0x140a5fdb1: add rdx, rax
    rdx = v4536;

    // 0x140a5fdbb: mov rcx, rax
    rcx = v4559;

    // 0x140a5fdc2: add rcx, rdx
    rcx = v4551;

    // 0x140a5fddf: mov rdi, rcx
    rdi = v4572;

    // 0x140a5fde5: mov r11, rcx
    r11 = v4572;

    // 0x140a5fde8: add rcx, rsi
    rcx = v4596;

    // 0x140a5fdeb: add rdi, rdi
    rdi = v4600;

    // 0x140a5fdee: mov rsi, rcx
    rsi = v4609;

    // 0x140a5fdf1: sub rcx, rdi
    rcx = v4609;

    // 0x140a5fe0e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4295;

    // 0x140a5fe68: mov r9, r8
    r9 = v4589;

    // 0x140a5fe9d: mov rax, qword ptr [rbp - 0x38]
    rax = v3560;

    // 0x140a5fea1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3590;

    // 0x140a5feba: mov rcx, r9
    rcx = v4923;

    // 0x140a5fec4: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x140a5fee8: mov rbx, r13
    rbx = v4399;

    // 0x140a5feee: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2878;

    // 0x140a5fef9: sub rcx, rdx
    rcx = v4982;

    // 0x140a5ff09: add rdx, rax
    rdx = v4945;

    // 0x140a5ff19: mov r8, rax
    r8 = v5024;

    // 0x140a5ff26: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3192;

    // 0x140a5ff2d: xor rdx, rax
    rdx = v5034;

    // 0x140a5ff34: mov rcx, rdx
    rcx = v5045;

    // 0x140a5ff3b: mov rdi, rdx
    rdi = v5045;

    // 0x140a5ff45: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3697;

    // 0x140a5ff50: add r8, rsi
    r8 = v5032;

    // 0x140a5ff7c: mov rdi, r10
    rdi = v4898;

    // 0x140a5ff7f: xor rdi, rsi
    rdi = v5127;

    // 0x140a5ff86: mov rcx, rdi
    rcx = v5138;

    // 0x140a5ff8d: mov rax, rdi
    rax = v5138;

    // 0x140a5ffa4: mov r9, r10
    r9 = v4898;

    // 0x140a5ffa7: xor r9, r8
    r9 = v5174;

    // 0x140a5ffae: mov rcx, r9
    rcx = v5185;

    // 0x140a5ffb5: mov rdi, r9
    rdi = v5185;

    // 0x140a5ffd7: mov r8, r10
    r8 = v4898;

    // 0x140a5ffda: xor r8, rsi
    r8 = v5236;

    // 0x140a5ffe1: mov rcx, r8
    rcx = v5247;

    // 0x140a5ffe8: mov r9, r8
    r9 = v5247;

    // 0x140a60016: imul rdx, qword ptr [rbp - 0x98]
    rdx = v5119;

    // 0x140a60031: mov r8, r10
    r8 = v4898;

    // 0x140a60038: xor r8, rdi
    r8 = v5332;

    // 0x140a6003f: mov rcx, r8
    rcx = v5354;

    // 0x140a60046: mov r9, r8
    r9 = v5354;

    // 0x140a60071: mov r9, rcx
    r9 = v5415;

    // 0x140a60082: mov rdi, r10
    rdi = v4898;

    // 0x140a60085: xor rdi, rsi
    rdi = v5435;

    // 0x140a6008c: mov rcx, rdi
    rcx = v5446;

    // 0x140a60093: mov r8, rdi
    r8 = v5446;

    // 0x140a600bb: add r10, rdx
    r10 = v5312;

    // 0x140a600c8: mov r12, qword ptr [rbp - 0x28]
    r12 = v2992;

    // 0x140a600cc: mov rdi, r12
    rdi = v5525;

    // 0x140a600d6: mov rcx, rdi
    rcx = v5536;

    // 0x140a600dd: mov rdx, rdi
    rdx = v5536;

    // 0x140a600f4: mov r8, r12
    r8 = v5525;

    // 0x140a600fe: mov rcx, r8
    rcx = v5583;

    // 0x140a60105: mov r11, r8
    r11 = v5583;

    // 0x140a6011c: mov rsi, rbx
    rsi = v4980;

    // 0x140a6013e: mov r14, rcx
    r14 = v5670;

    // 0x140a60172: mov rdi, r12
    rdi = v5525;

    // 0x140a6017c: mov rcx, rdi
    rcx = v5742;

    // 0x140a60183: mov r8, rdi
    r8 = v5742;

    // 0x140a601c9: mov rdi, r12
    rdi = v5525;

    // 0x140a601d3: mov rcx, rdi
    rcx = v5848;

    // 0x140a601da: mov r8, rdi
    r8 = v5848;

    // 0x140a60222: mov r9, rcx
    r9 = v5954;

    // 0x140a60236: mov r8, r12
    r8 = v5525;

    // 0x140a60240: mov rcx, r8
    rcx = v5985;

    // 0x140a60247: mov rdi, r8
    rdi = v5985;

    // 0x140a60262: mov rax, rdi
    rax = v6025;

    // 0x140a60268: sub rax, r14
    rax = v6045;

    // 0x140a60287: mov rdi, r14
    rdi = v5674;

    // 0x140a60291: add rax, r10
    rax = v5515;

    // 0x140a602ab: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2880;

    // 0x140a602b2: mov r11, r12
    r11 = v6121;

    // 0x140a602b5: xor r11, rdx
    r11 = v6119;

    // 0x140a602bc: mov rcx, r11
    rcx = v6132;

    // 0x140a602c3: mov rax, r11
    rax = v6132;

    // 0x140a602db: mov r15, r13
    r15 = v5074;

    // 0x140a602f2: sub rax, rdi
    rax = v6207;

    // 0x140a602f5: sub rax, r8
    rax = v6215;

    // 0x140a602f8: sub rax, r14
    rax = v6223;

    // 0x140a60305: mov rbx, r12
    rbx = v6121;

    // 0x140a60308: mov rdx, r12
    rdx = v6121;

    // 0x140a6030b: xor rbx, r11
    rbx = v6239;

    // 0x140a60312: mov rcx, rbx
    rcx = v6252;

    // 0x140a60319: mov r13, rbx
    r13 = v6252;

    // 0x140a60341: mov r11, r12
    r11 = v6121;

    // 0x140a60344: xor r11, rax
    r11 = v6302;

    // 0x140a6034b: mov rcx, r11
    rcx = v6313;

    // 0x140a60352: mov rbx, r11
    rbx = v6313;

    // 0x140a60363: mov rax, qword ptr [rbp - 0x40]
    rax = v4028;

    // 0x140a60392: mov rbx, r12
    rbx = v6121;

    // 0x140a60395: xor rbx, r11
    rbx = v6403;

    // 0x140a6039c: mov rcx, rbx
    rcx = v6414;

    // 0x140a603a3: mov r12, rbx
    r12 = v6414;

    // 0x140a603c9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3630;

    // 0x140a603cd: mov r9, qword ptr [rbp - 0x80]
    r9 = v3651;

    // 0x140a603e6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4047;

    // 0x140a603fb: mov r15, rdx
    r15 = v6243;

    // 0x140a603fe: xor r15, r11
    r15 = v6517;

    // 0x140a60405: mov rcx, r15
    rcx = v6528;

    // 0x140a6040c: mov r12, r15
    r12 = v6528;

    // 0x140a60416: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4671;

    // 0x140a6041e: mov rax, qword ptr [rbp - 0x130]
    rax = v4443;

    // 0x140a60425: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4686;

    // 0x140a6042c: mov r9, qword ptr [rbp - 0x108]
    r9 = v5080;

    // 0x140a6045a: mov rsi, rcx
    rsi = v6622;

    // 0x140a6046b: xor rdx, rax
    rdx = v6642;

    // 0x140a60472: mov rcx, rdx
    rcx = v6651;

    // 0x140a60479: mov r9, rdx
    r9 = v6651;

    // 0x140a60491: mov rax, r9
    rax = v6691;

    // 0x140a60497: sub rax, qword ptr [rbp - 0xf0]
    rax = v6711;

    // 0x140a6049e: sub rax, r8
    rax = v6719;

    // 0x140a604a1: sub rax, r14
    rax = v6727;

    // 0x140a604a4: sub rax, rdi
    rax = v6735;

    // 0x140a604bb: add r10, qword ptr [rbp - 0xf8]
    r10 = v6761;

    // 0x140a604c2: add r10, r14
    r10 = v6769;

    // 0x140a604c5: add r10, rdi
    r10 = v6777;

    // 0x140a604d9: add rax, rcx
    rax = v6795;

    // 0x140a604e0: mov rax, qword ptr [rbp - 0x88]
    rax = v3481;

    // 0x140a604e7: or rax, qword ptr [rbp - 0x90]
    rax = v3268;

    // 0x140a604ee: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3377;

    // 0x140a604f2: or rsi, rax
    rsi = v6828;

    // 0x140a604f9: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4980;

    // 0x140a60509: mov rax, qword ptr [rbp - 0x48]
    rax = v4898;

    // 0x140a60510: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2805;

    // 0x140a60514: sub rcx, rax
    rcx = v6883;

    // 0x140a60517: mov rdi, rsi
    rdi = v6837;

    // 0x140a6051a: or rdi, qword ptr [rbp - 0x10]
    rdi = v5415;

    // 0x140a60526: add rcx, rax
    rcx = v6876;

    // 0x140a60543: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2818;

    // 0x140a60547: mov rax, rsi
    rax = v6944;

    // 0x140a6054a: sub rax, rcx
    rax = v6946;

    // 0x140a60555: add rdx, rcx
    rdx = v6917;

    // 0x140a60566: sub rax, rdx
    rax = v6978;

    // 0x140a6057f: mov r10, qword ptr [rbp - 0x140]
    r10 = v4214;

    // 0x140a6058d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4090;

    // 0x140a60597: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4136;

    // 0x140a605a9: mov r14, qword ptr [rbp - 0x100]
    r14 = v5954;

    // 0x140a60635: sub rsi, rdx
    rsi = v7245;

    // 0x140a60638: add rsi, r8
    rsi = v7260;

    // 0x140a6065c: sub rsi, r9
    rsi = v7275;

    // 0x140a6065f: xor rdi, qword ptr [rbp - 0x68]
    rdi = t1;

    // 0x140a6066a: sub rdi, rdx
    rdi = v7321;

    // 0x140a6066d: sub rdi, r9
    rdi = v7339;

    // 0x140a60670: add r9, rdx
    r9 = v6968;

    // 0x140a60673: mov rdx, rsi
    rdx = v7313;

    // 0x140a60676: mov rax, qword ptr [rbp - 0x28]
    rax = v6190;

    // 0x140a6067e: sub rdi, rdx
    rdi = v7347;

    // 0x140a60681: sub rsi, rdx
    rsi = v7313;

    // 0x140a60684: add r9, rdx
    r9 = v7367;

    // 0x140a60687: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6355;

    // 0x140a6068f: sub rsi, rdi
    rsi = v7379;

    // 0x140a60692: add r9, rdi
    r9 = v7397;

    // 0x140a60695: mov r8, qword ptr [rbp - 0x18]
    r8 = v6622;

    // 0x140a6069d: add r9, rsi
    r9 = v7419;

    // 0x140a606a0: mov r10, qword ptr [rbp - 0x30]
    r10 = v5642;

    // 0x140a606a4: mov rsi, r10
    rsi = v7431;

    // 0x140a606a7: or rsi, rax
    rsi = v7365;

    // 0x140a606aa: mov rdx, rax
    rdx = v7365;

    // 0x140a606ad: or rsi, qword ptr [rbp - 0x10]
    rsi = v5415;

    // 0x140a606b1: or r8, rcx
    r8 = v7395;

    // 0x140a606b4: mov r13, r8
    r13 = v7451;

    // 0x140a606b7: mov r11, r14
    r11 = v7054;

    // 0x140a606ba: or r13, r14
    r13 = v7054;

    // 0x140a606bd: or r13, rsi
    r13 = v7444;

    // 0x140a606c0: mov rsi, qword ptr [rbp - 0x178]
    rsi = v2979;

    // 0x140a606c7: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3070;

    // 0x140a606ce: sub rsi, rdi
    rsi = t2;

    // 0x140a606d1: mov rax, qword ptr [rbp - 0x20]
    rax = v6837;

    // 0x140a606d5: or rax, r13
    rax = v7469;

    // 0x140a606dc: add rax, rdi
    rax = v7478;

    // 0x140a606e3: mov rax, qword ptr [rbp - 0x120]
    rax = v5707;

    // 0x140a606f1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5813;

    // 0x140a606fb: or rcx, qword ptr [rbp - 0x190]
    rcx = v7531;

    // 0x140a60702: or rcx, rdx
    rcx = v7538;

    // 0x140a60705: or rcx, r8
    rcx = v7545;

    // 0x140a60712: imul rdi, rcx
    rdi = v7559;

    // 0x140a60723: imul rax, qword ptr [rbp - 0x60]
    rax = v3018;

    // 0x140a6072c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4898;

    // 0x140a60730: mov rdi, rcx
    rdi = v7590;

    // 0x140a60733: mov rax, qword ptr [rbp - 0x188]
    rax = v3005;

    // 0x140a6073a: or rdi, rax
    rdi = v7594;

    // 0x140a6073d: lea rbx, [rcx + rax]
    rbx = v7594;

    // 0x140a60741: mov r14, rbx
    r14 = v7603;

    // 0x140a60751: mov r15, rcx
    r15 = v7590;

    // 0x140a60757: and r14, rdi
    r14 = t3;

    // 0x140a6075a: shr rax, 0x26
    rax = t4;

    // 0x140a60765: or r12d, eax
    r12 = t5;

    // 0x140a6076b: adc ecx, eax
    rcx = t6;

    // 0x140a60773: sbb ecx, r12d
    rcx = t7;

    // 0x140a60776: shl rcx, 0x26
    rcx = t8;

    // 0x140a6077a: or rcx, rbx
    rcx = v7698;

    // 0x140a6077d: mov rax, rcx
    rax = v7705;

    // 0x140a6078a: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3031;

    // 0x140a60791: imul rbx, rdi
    rbx = t9;

    // 0x140a60795: sub rdi, rcx
    rdi = t10;

    // 0x140a60798: mov r14, qword ptr [rbp - 0x50]
    r14 = v6895;

    // 0x140a6079c: mov rcx, r10
    rcx = v7431;

    // 0x140a6079f: or r14, r10
    r14 = v7431;

    // 0x140a607a6: sub rbx, rax
    rbx = t11;

    // 0x140a607a9: lea r10, [r14 + rax]
    r10 = v7712;

    // 0x140a607ad: sub rbx, r14
    rbx = v7745;

    // 0x140a607b0: sub rdi, r14
    rdi = v7722;

    // 0x140a607b7: add r10, rbx
    r10 = v7753;

    // 0x140a607ba: sub rdi, rbx
    rdi = v7763;

    // 0x140a607bd: or r8, rdx
    r8 = v7442;

    // 0x140a607c4: add rdi, r10
    rdi = v7775;

    // 0x140a607c7: mov rax, qword ptr [rbp - 0xd0]
    rax = v2880;

    // 0x140a607ce: mov r8, rax
    r8 = v7810;

    // 0x140a607d8: add r8, qword ptr [rbp - 0xe8]
    r8 = v3192;

    // 0x140a607f1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3498;

    // 0x140a607f8: mov r10, rsi
    r10 = v7837;

    // 0x140a60812: add rbx, r15
    rbx = v7833;

    // 0x140a6081d: add r10, r8
    r10 = v7861;

    // 0x140a60820: mov r15, rax
    r15 = v7810;

    // 0x140a60823: add r15, r10
    r15 = v7869;

    // 0x140a60826: mov r8, qword ptr [rbp - 0x10]
    r8 = v5415;

    // 0x140a6082e: sub r10, r8
    r10 = v7869;

    // 0x140a60831: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4923;

    // 0x140a60838: add rdx, r10
    rdx = v7901;

    // 0x140a6083f: sub r15, r8
    r15 = v7879;

    // 0x140a60842: sub r15, rdx
    r15 = v7915;

    // 0x140a60845: add r10, qword ptr [rbp - 0x88]
    r10 = v7294;

    // 0x140a6084c: add r8, rbx
    r8 = v7853;

    // 0x140a6084f: mov rcx, r11
    rcx = v7460;

    // 0x140a60852: mov rax, qword ptr [rbp - 0x28]
    rax = v6190;

    // 0x140a60856: or r11, rax
    r11 = v7949;

    // 0x140a60859: mov rbx, r15
    rbx = v7923;

    // 0x140a60860: sub r10, r11
    r10 = v7931;

    // 0x140a60863: sub r10, rdx
    r10 = v7964;

    // 0x140a60866: add r8, rdx
    r8 = v7911;

    // 0x140a60869: sub rbx, r11
    rbx = v7958;

    // 0x140a6086c: add r8, r11
    r8 = v7960;

    // 0x140a6086f: mov r15, qword ptr [rbp - 0x40]
    r15 = v6355;

    // 0x140a60877: sub rbx, r10
    rbx = v7988;

    // 0x140a6087a: add r8, r10
    r8 = v8006;

    // 0x140a6087d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6622;

    // 0x140a60885: add r8, rbx
    r8 = v8028;

    // 0x140a60888: mov r10, rcx
    r10 = v7947;

    // 0x140a6088b: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v3044;

    // 0x140a608a4: add r11, r14
    r11 = v8042;

    // 0x140a608b1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4980;

    // 0x140a608bb: sub rbx, r14
    rbx = t12;

    // 0x140a608d6: add r10, rbx
    r10 = t13;

    // 0x140a608d9: add r10, r14
    r10 = v8089;

    // 0x140a608dc: mov rbx, r10
    rbx = v8097;

    // 0x140a608e3: add r11, rbx
    r11 = v8054;

    // 0x140a608e6: sub r14, rbx
    r14 = v8083;

    // 0x140a608e9: sub r10, rbx
    r10 = v8097;

    // 0x140a608f0: add r11, r14
    r11 = v8111;

    // 0x140a608f3: sub r10, r14
    r10 = v8127;

    // 0x140a608fa: mov r15, rdx
    r15 = v8026;

    // 0x140a608fd: add r10, r11
    r10 = v8139;

    // 0x140a6090e: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v2941;

    // 0x140a6092e: add rax, rbx
    rax = v8175;

    // 0x140a60935: add r14, qword ptr [rbp - 0x1b0]
    r14 = v2960;

    // 0x140a60940: add r14, rax
    r14 = v8196;

    // 0x140a60943: mov rax, qword ptr [rbp - 0x68]
    rax = v3057;

    // 0x140a60947: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7321;

    // 0x140a6094e: sub rax, rbx
    rax = t14;

    // 0x140a60951: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4006;

    // 0x140a60958: or rdx, qword ptr [rbp - 0x180]
    rdx = v3926;

    // 0x140a6095f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x140a60966: mov r11, qword ptr [rbp - 0x58]
    r11 = v6807;

    // 0x140a60971: mov r9, qword ptr [rbp - 0x20]
    r9 = v7501;

    // 0x140a60979: mov r9, qword ptr [rbp - 0x60]
    r9 = v7575;

    // 0x140a609a0: mov rdi, rdx
    rdi = v8249;

    // 0x140a609ac: or rdx, r15
    rdx = v8356;

    // 0x140a609af: imul rdx, rax
    rdx = v8232;

    // 0x140a609b3: add rdx, rbx
    rdx = t15;

    // 0x140a609bd: mov rbx, rdi
    rbx = v8345;

    // 0x140a609ca: imul rdi, rsi
    rdi = v8390;

    // 0x140a609e4: sub rdi, rax
    rdi = v8392;

    // 0x140a609f4: mov rax, qword ptr [rbp - 0x30]
    rax = v5642;

    // 0x140a60a00: sub rdi, rdx
    rdi = v8421;

    // 0x140a60a10: mov r8, rcx
    r8 = v7947;

    // 0x140a60a17: mov rsi, rdx
    rsi = v8476;

    // 0x140a60a1e: or r8, rax
    r8 = v8439;

    // 0x140a60a21: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3083;

    // 0x140a60a28: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6489;

    // 0x140a60a2c: sub rax, rcx
    rax = v8500;

    // 0x140a60a2f: mov r10, qword ptr [rbp - 0x50]
    r10 = v6895;

    // 0x140a60a44: add rcx, r10
    rcx = v8514;

    // 0x140a60a47: mov r11, r10
    r11 = v8514;

    // 0x140a60a4a: sub r9, rcx
    r9 = v8520;

    // 0x140a60a6b: sub r8, rcx
    r8 = v8561;

    // 0x140a60a6e: sub r8, r10
    r8 = v8568;

    // 0x140a60a7e: add r11, r10
    r11 = v8555;

    // 0x140a60a81: sub rax, r11
    rax = v8504;

    // 0x140a60a84: add r10, rcx
    r10 = v8527;

    // 0x140a60a87: mov rcx, r9
    rcx = v8586;

    // 0x140a60a8a: mov r14, qword ptr [rbp - 0x28]
    r14 = v6190;

    // 0x140a60a92: sub rax, rcx
    rax = v8602;

    // 0x140a60a95: sub r9, rcx
    r9 = v8586;

    // 0x140a60a98: add r10, rcx
    r10 = v8622;

    // 0x140a60a9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6355;

    // 0x140a60aa3: sub r9, rax
    r9 = v8634;

    // 0x140a60aa6: add r10, rax
    r10 = v8652;

    // 0x140a60aad: add r10, r9
    r10 = v8672;

    // 0x140a60ad1: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x140a60ad8: mov r13, qword ptr [rbp - 0x70]
    r13 = v2818;

    // 0x140a60afe: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3697;

    // 0x140a60b30: mov r15, r11
    r15 = v8763;

    // 0x140a60b3d: sub rdi, rsi
    rdi = v8456;

    // 0x140a60b51: sub rdi, r9
    rdi = v8842;

    // 0x140a60b65: sub rdi, r11
    rdi = v8864;

    // 0x140a60b75: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6622;

    // 0x140a60bd3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x140a60c47: mov r12, rdx
    r12 = v9016;

    // 0x140a60c54: imul rax, qword ptr [rbp - 0x98]
    rax = v9161;

    // 0x140a60c60: add rax, qword ptr [rbp - 0x20]
    rax = v9167;

    // 0x140a60c64: add rax, qword ptr [rbp - 0x10]
    rax = v9175;

    // 0x140a60c68: add rax, qword ptr [rbp - 0x68]
    rax = v9183;

    // 0x140a60c6c: add rax, r9
    rax = v9191;

    // 0x140a60c6f: add rax, r11
    rax = v9199;

    // 0x140a60c72: add rax, r14
    rax = v9207;

    // 0x140a60c8d: pop rbp
    rbp = v2057;

    // 0x1404006ab: mov rsp, r12
    rsp = v9159;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7423;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8275;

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
    r9 = v7802;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8032;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8161;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8220;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8369;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8676;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9273;

    // 0x14014ff7b: mov rax, rcx
    rax = v9267;

    // 0x14014ff88: mov r10, rsi
    r10 = v9401;

    // 0x14014ff8b: imul r10, r8
    r10 = t16;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9409;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t17;

    // 0x14014ff96: mov rcx, r10
    rcx = v9409;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t18;

    // 0x14014ff9d: shr rbx, cl
    rbx = t19;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9323;

    // 0x14014ffa3: xor rbx, r10
    rbx = t20;

    // 0x14014ffa6: imul rbx, r8
    rbx = t21;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t22;

    // 0x14014ffb1: or rax, r9
    rax = v9297;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t23;

    // 0x14014ffc9: neg rcx
    rcx = t24;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t25;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t26;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t27;

    // 0x14014fff8: imul rdx, rbx
    rdx = t28;

    // 0x140150003: sub r9, rdx
    r9 = t29;

    // 0x140150006: mov rdx, rax
    rdx = v9465;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t30;
    *(uint8_t*)0x7fff001fee4e = t31;
    *(uint8_t*)0x7fff001fee4d = t32;
    *(uint8_t*)0x7fff001fee4c = t33;
    *(uint8_t*)0x7fff001fee4b = t34;
    *(uint8_t*)0x7fff001fee4a = t35;
    *(uint8_t*)0x7fff001fee49 = t36;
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
    *(uint8_t*)0x7fff001fee77 = t37;
    *(uint8_t*)0x7fff001fee76 = t38;
    *(uint8_t*)0x7fff001fee75 = t39;
    *(uint8_t*)0x7fff001fee74 = t40;
    *(uint8_t*)0x7fff001fee73 = t41;
    *(uint8_t*)0x7fff001fee72 = t42;
    *(uint8_t*)0x7fff001fee71 = t43;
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
    *(uint8_t*)0x7fff001fee97 = t44;
    *(uint8_t*)0x7fff001fee96 = t45;
    *(uint8_t*)0x7fff001fee95 = t46;
    *(uint8_t*)0x7fff001fee94 = t47;
    *(uint8_t*)0x7fff001fee93 = t48;
    *(uint8_t*)0x7fff001fee92 = t49;
    *(uint8_t*)0x7fff001fee91 = t50;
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
    *(uint8_t*)0x7fff001feecf = t51;
    *(uint8_t*)0x7fff001feece = t52;
    *(uint8_t*)0x7fff001feecd = t53;
    *(uint8_t*)0x7fff001feecc = t54;
    *(uint8_t*)0x7fff001feecb = t55;
    *(uint8_t*)0x7fff001feeca = t56;
    *(uint8_t*)0x7fff001feec9 = t57;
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
    *(uint8_t*)0x7fff001fee27 = t58;
    *(uint8_t*)0x7fff001fee26 = t59;
    *(uint8_t*)0x7fff001fee25 = t60;
    *(uint8_t*)0x7fff001fee24 = t61;
    *(uint8_t*)0x7fff001fee23 = t62;
    *(uint8_t*)0x7fff001fee22 = t63;
    *(uint8_t*)0x7fff001fee21 = t64;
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
    *(uint8_t*)0x7fff001fef2f = t65;
    *(uint8_t*)0x7fff001fef2e = t66;
    *(uint8_t*)0x7fff001fef2d = t67;
    *(uint8_t*)0x7fff001fef2c = t68;
    *(uint8_t*)0x7fff001fef2b = t69;
    *(uint8_t*)0x7fff001fef2a = t70;
    *(uint8_t*)0x7fff001fef29 = t71;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t72;
    *(uint8_t*)0x7fff001fef3e = t73;
    *(uint8_t*)0x7fff001fef3d = t74;
    *(uint8_t*)0x7fff001fef3c = t75;
    *(uint8_t*)0x7fff001fef3b = t76;
    *(uint8_t*)0x7fff001fef3a = t77;
    *(uint8_t*)0x7fff001fef39 = t78;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t79;
    *(uint8_t*)0x7fff001fef46 = t80;
    *(uint8_t*)0x7fff001fef45 = t81;
    *(uint8_t*)0x7fff001fef44 = t82;
    *(uint8_t*)0x7fff001fef43 = t83;
    *(uint8_t*)0x7fff001fef42 = t84;
    *(uint8_t*)0x7fff001fef41 = t85;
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
    *(uint8_t*)0x7fff001fef67 = t86;
    *(uint8_t*)0x7fff001fef66 = t87;
    *(uint8_t*)0x7fff001fef65 = t88;
    *(uint8_t*)0x7fff001fef64 = t89;
    *(uint8_t*)0x7fff001fef63 = t90;
    *(uint8_t*)0x7fff001fef62 = t91;
    *(uint8_t*)0x7fff001fef61 = t92;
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
    *(uint8_t*)0x7fff001fef97 = t93;
    *(uint8_t*)0x7fff001fef96 = t94;
    *(uint8_t*)0x7fff001fef95 = t95;
    *(uint8_t*)0x7fff001fef94 = t96;
    *(uint8_t*)0x7fff001fef93 = t97;
    *(uint8_t*)0x7fff001fef92 = t98;
    *(uint8_t*)0x7fff001fef91 = t99;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t100;
    *(uint8_t*)0x7fff001fef9e = t101;
    *(uint8_t*)0x7fff001fef9d = t102;
    *(uint8_t*)0x7fff001fef9c = t103;
    *(uint8_t*)0x7fff001fef9b = t104;
    *(uint8_t*)0x7fff001fef9a = t105;
    *(uint8_t*)0x7fff001fef99 = t106;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t107;
    *(uint8_t*)0x7fff001fefb6 = t108;
    *(uint8_t*)0x7fff001fefb5 = t109;
    *(uint8_t*)0x7fff001fefb4 = t110;
    *(uint8_t*)0x7fff001fefb3 = t111;
    *(uint8_t*)0x7fff001fefb2 = t112;
    *(uint8_t*)0x7fff001fefb1 = t113;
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

    // 0x1404601bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142121678: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142121689: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a5f7ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t86;
    *(uint8_t*)0x7fff001fee36 = t87;
    *(uint8_t*)0x7fff001fee35 = t88;
    *(uint8_t*)0x7fff001fee34 = t89;
    *(uint8_t*)0x7fff001fee33 = t90;
    *(uint8_t*)0x7fff001fee32 = t91;
    *(uint8_t*)0x7fff001fee31 = t92;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a5f7fb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9a;
    *(uint8_t*)0x7fff001fed8e = 0x15;
    *(uint8_t*)0x7fff001fed8d = 0xe7;
    *(uint8_t*)0x7fff001fed8c = 0x37;
    *(uint8_t*)0x7fff001fed8b = 0xaa;
    *(uint8_t*)0x7fff001fed8a = 0x7d;
    *(uint8_t*)0x7fff001fed89 = 0xd0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x140a5f807: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t114;
    *(uint8_t*)0x7fff001fede6 = t115;
    *(uint8_t*)0x7fff001fede5 = t116;
    *(uint8_t*)0x7fff001fede4 = t117;
    *(uint8_t*)0x7fff001fede3 = t118;
    *(uint8_t*)0x7fff001fede2 = t119;
    *(uint8_t*)0x7fff001fede1 = t120;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140a5f834: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb577df6768ced4c1;

    // 0x140a5f83b: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2848;

    // 0x140a5f84f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb577df6768ced4c2;

    // 0x140a5f87f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x140a5f889: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2941;

    // 0x140a5f8a6: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t121;
    *(uint8_t*)0x7fff001fec86 = t122;
    *(uint8_t*)0x7fff001fec85 = t123;
    *(uint8_t*)0x7fff001fec84 = t124;
    *(uint8_t*)0x7fff001fec83 = t125;
    *(uint8_t*)0x7fff001fec82 = t126;
    *(uint8_t*)0x7fff001fec81 = t127;
    *(uint64_t*)0x7fff001fec80 = v2960;

    // 0x140a5f8b2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t128;
    *(uint8_t*)0x7fff001fecbe = t129;
    *(uint8_t*)0x7fff001fecbd = t130;
    *(uint8_t*)0x7fff001fecbc = t131;
    *(uint8_t*)0x7fff001fecbb = t132;
    *(uint8_t*)0x7fff001fecba = t133;
    *(uint8_t*)0x7fff001fecb9 = t134;
    *(uint64_t*)0x7fff001fecb8 = v2979;

    // 0x140a5f8be: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2992;

    // 0x140a5f8ca: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t135;
    *(uint8_t*)0x7fff001fecae = t136;
    *(uint8_t*)0x7fff001fecad = t137;
    *(uint8_t*)0x7fff001fecac = t138;
    *(uint8_t*)0x7fff001fecab = t139;
    *(uint8_t*)0x7fff001fecaa = t140;
    *(uint8_t*)0x7fff001feca9 = t141;
    *(uint64_t*)0x7fff001feca8 = v3005;

    // 0x140a5f8d9: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3018;

    // 0x140a5f8e5: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t142;
    *(uint8_t*)0x7fff001fec9e = t143;
    *(uint8_t*)0x7fff001fec9d = t144;
    *(uint8_t*)0x7fff001fec9c = t145;
    *(uint8_t*)0x7fff001fec9b = t146;
    *(uint8_t*)0x7fff001fec9a = t147;
    *(uint8_t*)0x7fff001fec99 = t148;
    *(uint64_t*)0x7fff001fec98 = v3031;

    // 0x140a5f8f4: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t149;
    *(uint8_t*)0x7fff001fec96 = t150;
    *(uint8_t*)0x7fff001fec95 = t151;
    *(uint8_t*)0x7fff001fec94 = t152;
    *(uint8_t*)0x7fff001fec93 = t153;
    *(uint8_t*)0x7fff001fec92 = t154;
    *(uint8_t*)0x7fff001fec91 = t155;
    *(uint64_t*)0x7fff001fec90 = v3044;

    // 0x140a5f903: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t156;
    *(uint8_t*)0x7fff001fedce = t157;
    *(uint8_t*)0x7fff001fedcd = t158;
    *(uint8_t*)0x7fff001fedcc = t159;
    *(uint8_t*)0x7fff001fedcb = t160;
    *(uint8_t*)0x7fff001fedca = t161;
    *(uint8_t*)0x7fff001fedc9 = t162;
    *(uint64_t*)0x7fff001fedc8 = v3057;

    // 0x140a5f90f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t163;
    *(uint8_t*)0x7fff001fecc6 = t164;
    *(uint8_t*)0x7fff001fecc5 = t165;
    *(uint8_t*)0x7fff001fecc4 = t166;
    *(uint8_t*)0x7fff001fecc3 = t167;
    *(uint8_t*)0x7fff001fecc2 = t168;
    *(uint8_t*)0x7fff001fecc1 = t169;
    *(uint64_t*)0x7fff001fecc0 = v3070;

    // 0x140a5f91e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t170;
    *(uint8_t*)0x7fff001fec7e = t171;
    *(uint8_t*)0x7fff001fec7d = t172;
    *(uint8_t*)0x7fff001fec7c = t173;
    *(uint8_t*)0x7fff001fec7b = t174;
    *(uint8_t*)0x7fff001fec7a = t175;
    *(uint8_t*)0x7fff001fec79 = t176;
    *(uint64_t*)0x7fff001fec78 = v3083;

    // 0x140a5f9d0: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3268;

    // 0x140a5f9e4: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3192;

    // 0x140a5fa0d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3241;

    // 0x140a5fa23: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3377;

    // 0x140a5fa6a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a5fa71: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3481;

    // 0x140a5fabc: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint64_t*)0x7fff001fedf8 = v3560;

    // 0x140a5fac0: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2878;

    // 0x140a5facb: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3590;

    // 0x140a5fad6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3498;

    // 0x140a5fae3: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3630;

    // 0x140a5faee: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3651;

    // 0x140a5fafc: cmp r10, rax
    *(bytes<0>*)<sym> = 0x32177b35b9e30367;

    // 0x140a5faff: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a5fb10: cmp r10, rax
    *(bytes<0>*)<sym> = 0x32177b35b9e30368;

    // 0x140a5fbb4: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xa0;
    *(uint8_t*)0x7fff001fecfe = 0xc1;
    *(uint8_t*)0x7fff001fecfd = 0x90;
    *(uint8_t*)0x7fff001fecfc = 0x5b;
    *(uint8_t*)0x7fff001fecfb = 0x77;
    *(uint8_t*)0x7fff001fecfa = 0x8b;
    *(uint8_t*)0x7fff001fecf9 = 0x7;
    *(uint64_t*)0x7fff001fecf8 = v3808;

    // 0x140a5fbd9: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3926;

    // 0x140a5fc1f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4006;

    // 0x140a5fc3b: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4047;

    // 0x140a5fc4c: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x6f;
    *(uint8_t*)0x7fff001fed7e = 0xad;
    *(uint8_t*)0x7fff001fed7d = 0x1b;
    *(uint8_t*)0x7fff001fed7c = 0xfa;
    *(uint32_t*)0x7fff001fed7c = 0x6fad1bfa;

    // 0x140a5fc66: cmp esi, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a5fc6c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4090;

    // 0x140a5fc78: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4136;

    // 0x140a5fc86: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140a5fc9c: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a5fca7: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4214;

    // 0x140a5fcd9: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4028;

    // 0x140a5fce4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4295;

    // 0x140a5fd65: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v4443;

    // 0x140a5fd80: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140a5fd8a: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2880;

    // 0x140a5fdad: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4536;

    // 0x140a5fe07: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3697;

    // 0x140a5fe16: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4671;

    // 0x140a5fe1e: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4686;

    // 0x140a5fe34: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a5fe71: cmp qword ptr [rbp - 0x48], rdx
    *(bytes<0>*)<sym> = v4536;

    // 0x140a5fe78: cmp r8, rdx
    *(bytes<0>*)<sym> = v4589;

    // 0x140a5fe97: cmp rsi, r11
    *(bytes<0>*)<sym> = v4644;

    // 0x140a5febd: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0xb7;
    *(uint8_t*)0x7fff001fecde = 0x4;
    *(uint8_t*)0x7fff001fecdd = 0x87;
    *(uint8_t*)0x7fff001fecdc = 0xd1;
    *(uint8_t*)0x7fff001fecdb = 0xe8;
    *(uint8_t*)0x7fff001fecda = 0x6e;
    *(uint8_t*)0x7fff001fecd9 = 0xe6;
    *(uint64_t*)0x7fff001fecd8 = v4923;

    // 0x140a5ff53: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v5080;

    // 0x140a60034: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4898;

    // 0x140a60064: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5c27f0865fa1581b;

    // 0x140a60074: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5415;

    // 0x140a6011f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xc;
    *(uint8_t*)0x7fff001fed6e = 0xc3;
    *(uint8_t*)0x7fff001fed6d = 0x23;
    *(uint8_t*)0x7fff001fed6c = 0x13;
    *(uint8_t*)0x7fff001fed6b = 0x55;
    *(uint8_t*)0x7fff001fed6a = 0xa5;
    *(uint8_t*)0x7fff001fed69 = 0x83;
    *(uint64_t*)0x7fff001fed68 = v4980;

    // 0x140a60129: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5642;

    // 0x140a60152: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeca2b97794d10969;

    // 0x140a60159: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5707;

    // 0x140a601a5: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf6bec65c8af85603;

    // 0x140a601ac: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5813;

    // 0x140a601b9: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140a601fa: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9035662e8ae5f440;

    // 0x140a60200: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5912;

    // 0x140a6020f: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140a60225: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5954;

    // 0x140a6025b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xd9;
    *(uint8_t*)0x7fff001fecd6 = 0xe;
    *(uint8_t*)0x7fff001fecd5 = 0xda;
    *(uint8_t*)0x7fff001fecd4 = 0xb7;
    *(uint8_t*)0x7fff001fecd3 = 0x5c;
    *(uint8_t*)0x7fff001fecd2 = 0xcb;
    *(uint8_t*)0x7fff001fecd1 = 0xcc;
    *(uint64_t*)0x7fff001fecd0 = v6025;

    // 0x140a60280: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6075;

    // 0x140a6028a: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5674;

    // 0x140a602e7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6190;

    // 0x140a6036a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6355;

    // 0x140a60381: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x71a85e5edb40b7a;

    // 0x140a603c6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x88014e1747e96396;

    // 0x140a603d5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6489;

    // 0x140a6041a: mov dword ptr [rcx + r9], eax
    *(uint8_t*)0x7fff001fed83 = 0x6f;
    *(uint8_t*)0x7fff001fed82 = 0xad;
    *(uint8_t*)0x7fff001fed81 = 0x1b;
    *(uint8_t*)0x7fff001fed80 = 0xfa;
    *(uint32_t*)0x7fff001fed80 = 0x6fad1bfa;

    // 0x140a60433: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6570;

    // 0x140a6044b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x51e083cf7687c40d;

    // 0x140a6045d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6622;

    // 0x140a6048d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x66;
    *(uint8_t*)0x7fff001fedbe = 0xaa;
    *(uint8_t*)0x7fff001fedbd = 0x45;
    *(uint8_t*)0x7fff001fedbc = 0x8c;
    *(uint8_t*)0x7fff001fedbb = 0xcc;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0x19;
    *(uint64_t*)0x7fff001fedb8 = v6691;

    // 0x140a604dc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x8b;
    *(uint8_t*)0x7fff001fedde = 0x5b;
    *(uint8_t*)0x7fff001feddd = 0xc6;
    *(uint8_t*)0x7fff001feddc = 0x72;
    *(uint8_t*)0x7fff001feddb = 0x5d;
    *(uint8_t*)0x7fff001fedda = 0x55;
    *(uint8_t*)0x7fff001fedd9 = 0xa7;
    *(uint64_t*)0x7fff001fedd8 = v6807;

    // 0x140a604f5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6837;

    // 0x140a6051e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6895;

    // 0x140a605e0: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x140a605fb: test r8d, 0x1fff801
    *(bytes<0>*)<sym> = 0x1fff801;

    // 0x140a6060c: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xfffff801;

    // 0x140a60616: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x7ff;

    // 0x140a60655: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x41;
    *(uint8_t*)0x7fff001fedae = 0xb0;
    *(uint8_t*)0x7fff001fedad = 0x4c;
    *(uint8_t*)0x7fff001fedac = 0xaf;
    *(uint8_t*)0x7fff001fedab = 0xec;
    *(uint8_t*)0x7fff001fedaa = 0xe9;
    *(uint8_t*)0x7fff001feda9 = 0x7e;
    *(uint64_t*)0x7fff001feda8 = v7294;

    // 0x140a60663: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t177;
    *(uint8_t*)0x7fff001feda6 = t178;
    *(uint8_t*)0x7fff001feda5 = t179;
    *(uint8_t*)0x7fff001feda4 = t180;
    *(uint8_t*)0x7fff001feda3 = t181;
    *(uint8_t*)0x7fff001feda2 = t182;
    *(uint8_t*)0x7fff001feda1 = t183;
    *(uint64_t*)0x7fff001feda0 = v7321;

    // 0x140a606df: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t184;
    *(uint8_t*)0x7fff001fee16 = t185;
    *(uint8_t*)0x7fff001fee15 = t186;
    *(uint8_t*)0x7fff001fee14 = t187;
    *(uint8_t*)0x7fff001fee13 = t188;
    *(uint8_t*)0x7fff001fee12 = t189;
    *(uint8_t*)0x7fff001fee11 = t190;
    *(uint64_t*)0x7fff001fee10 = v7501;

    // 0x140a60728: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v7575;

    // 0x140a60765: or r12d, eax
    *(bytes<0>*)<sym> = t191;

    // 0x140a60768: cmp r14, r15
    *(bytes<0>*)<sym> = v7626;

    // 0x140a6076b: adc ecx, eax
    *(bytes<0>*)<sym> = t192;

    // 0x140a60770: cmp r14, rbx
    *(bytes<0>*)<sym> = v7626;

    // 0x140a60773: sbb ecx, r12d
    *(bytes<0>*)<sym> = t193;

    // 0x140a6096a: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0x5b;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0x72;
    *(uint8_t*)0x7fff001fee43 = 0x5d;
    *(uint8_t*)0x7fff001fee42 = 0x55;
    *(uint8_t*)0x7fff001fee41 = 0xa7;
    *(uint64_t*)0x7fff001fee40 = v8251;

    // 0x140a6096d: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7423;

    // 0x140a60975: mov qword ptr [rdx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t194;
    *(uint8_t*)0x7fff001fee76 = t195;
    *(uint8_t*)0x7fff001fee75 = t196;
    *(uint8_t*)0x7fff001fee74 = t197;
    *(uint8_t*)0x7fff001fee73 = t198;
    *(uint8_t*)0x7fff001fee72 = t199;
    *(uint8_t*)0x7fff001fee71 = t200;
    *(uint64_t*)0x7fff001fee70 = v8275;

    // 0x140a6097d: mov qword ptr [rdx + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8288;

    // 0x140a60984: mov qword ptr [rdx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t201;
    *(uint8_t*)0x7fff001fef2e = t202;
    *(uint8_t*)0x7fff001fef2d = t203;
    *(uint8_t*)0x7fff001fef2c = t204;
    *(uint8_t*)0x7fff001fef2b = t205;
    *(uint8_t*)0x7fff001fef2a = t206;
    *(uint8_t*)0x7fff001fef29 = t207;
    *(uint64_t*)0x7fff001fef28 = v7802;

    // 0x140a6098b: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8032;

    // 0x140a60992: mov qword ptr [rdx + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t208;
    *(uint8_t*)0x7fff001fef46 = t209;
    *(uint8_t*)0x7fff001fef45 = t210;
    *(uint8_t*)0x7fff001fef44 = t211;
    *(uint8_t*)0x7fff001fef43 = t212;
    *(uint8_t*)0x7fff001fef42 = t213;
    *(uint8_t*)0x7fff001fef41 = t214;
    *(uint64_t*)0x7fff001fef40 = v8161;

    // 0x140a60999: mov qword ptr [rdx + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8220;

    // 0x140a609b6: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v8369;

    // 0x140a609e0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8406;

    // 0x140a609fc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8441;

    // 0x140a60a1a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8476;

    // 0x140a60ab0: mov qword ptr [rbx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8676;

    // 0x140a60ace: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140a60bda: mov dword ptr [rdx + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0xfef4c443;

    // 0x140a60c03: mov dword ptr [rdx + 0x19c], r12d
    *(uint32_t*)0x7fff001fefdc = 0x6024bfa3;

    // 0x140a60c13: mov dword ptr [rdx + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0xb3f9607e;

    // 0x140a60c22: mov dword ptr [rdx + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x13bd12f1;

    // 0x140a60c40: mov qword ptr [rdx + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9140;

    // 0x1404006ae: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1404006b3;

    // 0x1404006bb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1404006bf;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t222;
    *(uint8_t*)0x7fff001feff6 = t223;
    *(uint8_t*)0x7fff001feff5 = t224;
    *(uint8_t*)0x7fff001feff4 = t225;
    *(uint8_t*)0x7fff001feff3 = t226;
    *(uint8_t*)0x7fff001feff2 = t227;
    *(uint8_t*)0x7fff001feff1 = t228;
    *(uint64_t*)0x7fff001feff0 = v9279;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t229;
    *(uint8_t*)0x7fff001fefee = t230;
    *(uint8_t*)0x7fff001fefed = t231;
    *(uint8_t*)0x7fff001fefec = t232;
    *(uint8_t*)0x7fff001fefeb = t233;
    *(uint8_t*)0x7fff001fefea = t234;
    *(uint8_t*)0x7fff001fefe9 = t235;
    *(uint64_t*)0x7fff001fefe8 = v9287;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t236;
    *(uint8_t*)0x7fff001fefe6 = t237;
    *(uint8_t*)0x7fff001fefe5 = t238;
    *(uint8_t*)0x7fff001fefe4 = t239;
    *(uint8_t*)0x7fff001fefe3 = t240;
    *(uint8_t*)0x7fff001fefe2 = t241;
    *(uint8_t*)0x7fff001fefe1 = t242;
    *(uint64_t*)0x7fff001fefe0 = v9319;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t243;
    *(uint8_t*)0x7fff001fefde = t244;
    *(uint8_t*)0x7fff001fefdd = t245;
    *(uint8_t*)0x7fff001fefdc = t246;
    *(uint8_t*)0x7fff001fefdb = t247;
    *(uint8_t*)0x7fff001fefda = t248;
    *(uint8_t*)0x7fff001fefd9 = t249;
    *(uint64_t*)0x7fff001fefd8 = v9317;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;
```
