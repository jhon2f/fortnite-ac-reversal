# Devirtualized pseudocode — chain driver_14046fabd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046fabd` |
| seed | `0xa5976a5af75243b9` |
| insns_emulated | `3617` |
| expected_insns | `902` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 886 |
| raw mem_writes | 6397 |
| stmts after lifting | 2135 |
| constant-only writes before fold | 1368 |
| constant-only writes after fold  | 1368 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 712 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a84
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4105)
    t2 = (v5252 ^ v5248)
    t3 = (v5254 * v5248)
    t4 = (v5265 >> 0x3c)
    t5 = (v5274 >> 0x20)
    t6 = (v5276 >> (zext<64>(extract<7:0>(v5267)) & 0x3f))
    t7 = (v5283 ^ v5261)
    t8 = (v5300 * v5248)
    t9 = (v5313 ^ v5311)
   t10 = (v5315 * v5311)
   t11 = (v5326 >> 0x3c)
   t12 = (v5335 >> 0x20)
   t13 = (v5337 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
   t14 = (v5344 ^ v5322)
   t15 = (v5351 * v5311)
   t16 = (v5358 ^ v5307)
   t17 = concat(0x0, ((v5388 == 1) ? 0x1 : 0x0))
   t18 = (v5394 ^ v5392)
   t19 = (v5396 * v5392)
   t20 = (v5407 >> 0x3c)
   t21 = (v5416 >> 0x20)
   t22 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
   t23 = (v5425 ^ v5403)
   t24 = (v5432 * v5392)
   t25 = (v5439 ^ v5307)
   t26 = concat(0x0, ((v5472 == 1) ? 0x1 : 0x0))
   t27 = (v5495 ^ v5493)
   t28 = (v5497 * v5493)
   t29 = (v5508 >> 0x3c)
   t30 = (v5517 >> 0x20)
   t31 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
   t32 = (v5526 ^ v5504)
   t33 = (v5550 * v5493)
   t34 = (v5557 ^ v5307)
   t35 = concat(0x0, ((v5583 == 1) ? 0x1 : 0x0))
   t36 = (v5250 ^ v5587)
   t37 = (v5589 * v5587)
   t38 = (v5600 >> 0x3c)
   t39 = (v5609 >> 0x20)
   t40 = (v5611 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
   t41 = zext<?>(v5625)
   t42 = (v5618 ^ v5596)
   t43 = (v5640 * v5587)
   t44 = (v5647 ^ v5307)
   t45 = (v5702 + v5694)
   t46 = (v5973 - v5975)
   t47 = (v6080 & v6092)
   t48 = (v6069 >> 0x21)
   t49 = zext<?>(v6124)
   t50 = zext<?>(v6140)
   t51 = zext<?>(v6164)
   t52 = (v6165 << 0x21)
   t53 = (v6187 - v6180)
   t54 = (v6636 + v5651)
   t55 = zext<?>(v6899)
   t56 = zext<?>(v6902)
   t57 = (v6644 >> 0x20)
   t58 = zext<?>(v6940)
   t59 = (v7474 * v7472)
   t60 = (v7480 >> 0x20)
   t61 = (v7489 >> 0x3c)
   t62 = (v7482 >> (zext<64>(extract<7:0>(v7491)) & 0x3f))
   t63 = (v7498 ^ v7476)
   t64 = (v7507 * v7472)
   t65 = (v7514 ^ v7468)
   t66 = (v7539 * v7518)
   t67 = -(v7541)
   t68 = (v7557 * v7518)
   t69 = (v7563 ^ v7468)
   t70 = (v7565 ^ v7559)
   t71 = (v7579 * v7518)
   t72 = (v7585 - v7581)
   t73 = extract<63:56>(v2048)
   t74 = extract<55:48>(v2048)
   t75 = extract<47:40>(v2048)
   t76 = extract<39:32>(v2048)
   t77 = extract<31:24>(v2048)
   t78 = extract<23:16>(v2048)
   t79 = extract<15:8>(v2048)
   t80 = extract<63:56>(v2050)
   t81 = extract<55:48>(v2050)
   t82 = extract<47:40>(v2050)
   t83 = extract<39:32>(v2050)
   t84 = extract<31:24>(v2050)
   t85 = extract<23:16>(v2050)
   t86 = extract<15:8>(v2050)
   t87 = extract<63:56>(v2054)
   t88 = extract<55:48>(v2054)
   t89 = extract<47:40>(v2054)
   t90 = extract<39:32>(v2054)
   t91 = extract<31:24>(v2054)
   t92 = extract<23:16>(v2054)
   t93 = extract<15:8>(v2054)
   t94 = extract<63:56>(v2058)
   t95 = extract<55:48>(v2058)
   t96 = extract<47:40>(v2058)
   t97 = extract<39:32>(v2058)
   t98 = extract<31:24>(v2058)
   t99 = extract<23:16>(v2058)
  t100 = extract<15:8>(v2058)
  t101 = extract<63:56>(v2056)
  t102 = extract<55:48>(v2056)
  t103 = extract<47:40>(v2056)
  t104 = extract<39:32>(v2056)
  t105 = extract<31:24>(v2056)
  t106 = extract<23:16>(v2056)
  t107 = extract<15:8>(v2056)
  t108 = extract<63:56>(v2051)
  t109 = extract<55:48>(v2051)
  t110 = extract<47:40>(v2051)
  t111 = extract<39:32>(v2051)
  t112 = extract<31:24>(v2051)
  t113 = extract<23:16>(v2051)
  t114 = extract<15:8>(v2051)
  t115 = extract<63:56>(v2053)
  t116 = extract<55:48>(v2053)
  t117 = extract<47:40>(v2053)
  t118 = extract<39:32>(v2053)
  t119 = extract<31:24>(v2053)
  t120 = extract<23:16>(v2053)
  t121 = extract<15:8>(v2053)
  t122 = extract<63:56>(v2055)
  t123 = extract<55:48>(v2055)
  t124 = extract<47:40>(v2055)
  t125 = extract<39:32>(v2055)
  t126 = extract<31:24>(v2055)
  t127 = extract<23:16>(v2055)
  t128 = extract<15:8>(v2055)
  t129 = extract<63:56>(v2057)
  t130 = extract<55:48>(v2057)
  t131 = extract<47:40>(v2057)
  t132 = extract<39:32>(v2057)
  t133 = extract<31:24>(v2057)
  t134 = extract<23:16>(v2057)
  t135 = extract<15:8>(v2057)
  t136 = extract<63:56>(v2403)
  t137 = extract<55:48>(v2403)
  t138 = extract<47:40>(v2403)
  t139 = extract<39:32>(v2403)
  t140 = extract<31:24>(v2403)
  t141 = extract<23:16>(v2403)
  t142 = extract<15:8>(v2403)
  t143 = extract<63:56>(v2059)
  t144 = extract<55:48>(v2059)
  t145 = extract<47:40>(v2059)
  t146 = extract<39:32>(v2059)
  t147 = extract<31:24>(v2059)
  t148 = extract<23:16>(v2059)
  t149 = extract<15:8>(v2059)
  t150 = extract<63:56>(v2049)
  t151 = extract<55:48>(v2049)
  t152 = extract<47:40>(v2049)
  t153 = extract<39:32>(v2049)
  t154 = extract<31:24>(v2049)
  t155 = extract<23:16>(v2049)
  t156 = extract<15:8>(v2049)
  t157 = extract<63:56>(v4066)
  t158 = extract<55:48>(v4066)
  t159 = extract<47:40>(v4066)
  t160 = extract<39:32>(v4066)
  t161 = extract<31:24>(v4066)
  t162 = extract<23:16>(v4066)
  t163 = extract<15:8>(v4066)
  t164 = extract<63:56>(v4079)
  t165 = extract<55:48>(v4079)
  t166 = extract<47:40>(v4079)
  t167 = extract<39:32>(v4079)
  t168 = extract<31:24>(v4079)
  t169 = extract<23:16>(v4079)
  t170 = extract<15:8>(v4079)
  t171 = extract<63:56>(v4092)
  t172 = extract<55:48>(v4092)
  t173 = extract<47:40>(v4092)
  t174 = extract<39:32>(v4092)
  t175 = extract<31:24>(v4092)
  t176 = extract<23:16>(v4092)
  t177 = extract<15:8>(v4092)
  t178 = extract<31:0>(v2053)
  t179 = extract<63:56>(v4106)
  t180 = extract<55:48>(v4106)
  t181 = extract<47:40>(v4106)
  t182 = extract<39:32>(v4106)
  t183 = extract<63:56>(v4119)
  t184 = extract<55:48>(v4119)
  t185 = extract<47:40>(v4119)
  t186 = extract<39:32>(v4119)
  t187 = extract<31:24>(v4119)
  t188 = extract<23:16>(v4119)
  t189 = extract<15:8>(v4119)
  t190 = extract<63:56>(v4132)
  t191 = extract<55:48>(v4132)
  t192 = extract<47:40>(v4132)
  t193 = extract<39:32>(v4132)
  t194 = extract<31:24>(v4132)
  t195 = extract<23:16>(v4132)
  t196 = extract<15:8>(v4132)
  t197 = extract<63:56>(v4145)
  t198 = extract<55:48>(v4145)
  t199 = extract<47:40>(v4145)
  t200 = extract<39:32>(v4145)
  t201 = extract<31:24>(v4145)
  t202 = extract<23:16>(v4145)
  t203 = extract<15:8>(v4145)
  t204 = extract<63:56>(v4158)
  t205 = extract<55:48>(v4158)
  t206 = extract<47:40>(v4158)
  t207 = extract<39:32>(v4158)
  t208 = extract<31:24>(v4158)
  t209 = extract<23:16>(v4158)
  t210 = extract<15:8>(v4158)
  t211 = (v5366 - v5373)
  t212 = (v5450 - v5457)
  t213 = (v5561 - v5568)
  t214 = (extract<31:0>(v5585) & extract<31:0>(v5491))
  t215 = extract<63:56>(v6046)
  t216 = extract<55:48>(v6046)
  t217 = extract<47:40>(v6046)
  t218 = extract<39:32>(v6046)
  t219 = extract<31:24>(v6046)
  t220 = extract<23:16>(v6046)
  t221 = extract<15:8>(v6046)
  t222 = extract<31:0>(v6108)
  t223 = (extract<31:0>(v6108) + zext<?>(v6134))
  t224 = (v6140 - (v6124 + zext<?>(v6158)))
  t225 = extract<63:56>(v6201)
  t226 = extract<55:48>(v6201)
  t227 = extract<47:40>(v6201)
  t228 = extract<39:32>(v6201)
  t229 = extract<31:24>(v6201)
  t230 = extract<23:16>(v6201)
  t231 = extract<15:8>(v6201)
  t232 = extract<31:0>(v6644)
  t233 = (v6899 - 0x5af9f93b)
  t234 = (extract<31:0>(v6933) - 0xfa6a3aa9)
  t235 = extract<63:56>(v7346)
  t236 = extract<55:48>(v7346)
  t237 = extract<47:40>(v7346)
  t238 = extract<39:32>(v7346)
  t239 = extract<31:24>(v7346)
  t240 = extract<23:16>(v7346)
  t241 = extract<15:8>(v7346)
  t242 = extract<63:56>(v7354)
  t243 = extract<55:48>(v7354)
  t244 = extract<47:40>(v7354)
  t245 = extract<39:32>(v7354)
  t246 = extract<31:24>(v7354)
  t247 = extract<23:16>(v7354)
  t248 = extract<15:8>(v7354)
  t249 = extract<63:56>(v7386)
  t250 = extract<55:48>(v7386)
  t251 = extract<47:40>(v7386)
  t252 = extract<39:32>(v7386)
  t253 = extract<31:24>(v7386)
  t254 = extract<23:16>(v7386)
  t255 = extract<15:8>(v7386)
  t256 = extract<63:56>(v7384)
  t257 = extract<55:48>(v7384)
  t258 = extract<47:40>(v7384)
  t259 = extract<39:32>(v7384)
  t260 = extract<31:24>(v7384)
  t261 = extract<23:16>(v7384)
  t262 = extract<15:8>(v7384)
  t263 = extract<7:0>(v7532)
  t264 = (0x2 * extract<7:0>(v7532))
  t265 = (0x3 * extract<7:0>(v7532))
  t266 = (0x4 * extract<7:0>(v7532))
  t267 = (0x5 * extract<7:0>(v7532))
  t268 = (0x6 * extract<7:0>(v7532))
  t269 = (0x7 * extract<7:0>(v7532))
  t270 = (0x8 * extract<7:0>(v7532))
  t271 = (0x9 * extract<7:0>(v7532))
  t272 = (0xa * extract<7:0>(v7532))
  t273 = (0xb * extract<7:0>(v7532))
  t274 = (0xc * extract<7:0>(v7532))
  t275 = (0xd * extract<7:0>(v7532))
  t276 = (0xe * extract<7:0>(v7532))
  t277 = (0xf * extract<7:0>(v7532))
  t278 = (0x10 * extract<7:0>(v7532))
  t279 = (0x11 * extract<7:0>(v7532))
  t280 = (0x12 * extract<7:0>(v7532))
  t281 = (0x13 * extract<7:0>(v7532))
  t282 = (0x14 * extract<7:0>(v7532))
  t283 = (0x15 * extract<7:0>(v7532))
  t284 = (0x16 * extract<7:0>(v7532))
  t285 = (0x17 * extract<7:0>(v7532))
  t286 = (0x18 * extract<7:0>(v7532))
  t287 = (0x19 * extract<7:0>(v7532))
  t288 = (0x1a * extract<7:0>(v7532))
  t289 = (0x1b * extract<7:0>(v7532))
  t290 = (0x1c * extract<7:0>(v7532))
  t291 = (0x1d * extract<7:0>(v7532))
  t292 = (0x1e * extract<7:0>(v7532))
  t293 = (0x1f * extract<7:0>(v7532))
  t294 = (0x20 * extract<7:0>(v7532))
  t295 = (0x21 * extract<7:0>(v7532))
  t296 = (0x22 * extract<7:0>(v7532))
  t297 = (0x23 * extract<7:0>(v7532))
  t298 = (0x24 * extract<7:0>(v7532))
  t299 = (0x25 * extract<7:0>(v7532))
  t300 = (0x26 * extract<7:0>(v7532))
  t301 = (0x27 * extract<7:0>(v7532))
  t302 = (0x28 * extract<7:0>(v7532))
  t303 = (0x29 * extract<7:0>(v7532))
  t304 = (0x2a * extract<7:0>(v7532))
  t305 = (0x2b * extract<7:0>(v7532))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140010279: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14146c8d1: mov rbp, rsp
    rbp = v2770;

    // 0x14146c8db: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14146c8e3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14146c8f8: mov rsi, rax
    rsi = v2794;

    // 0x14146c8fb: mov r11, rax
    r11 = v2794;

    // 0x14146c910: mov rax, rsi
    rax = v2820;

    // 0x14146c916: mov rdi, rax
    rdi = v2831;

    // 0x14146c928: mov rax, rcx
    rax = v2798;

    // 0x14146c92e: add rax, rdi
    rax = v2836;

    // 0x14146c93d: mov rsi, rax
    rsi = v2857;

    // 0x14146c955: add rcx, rax
    rcx = v2893;

    // 0x14146c958: add rdi, rdi
    rdi = v2886;

    // 0x14146c95b: mov r8, rcx
    r8 = v2895;

    // 0x14146c961: sub rcx, rdi
    rcx = v2895;

    // 0x14146c967: mov rdi, rax
    rdi = v2857;

    // 0x14146c98b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14146c9a0: mov r10, rdi
    r10 = v3032;

    // 0x14146c9cf: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14146c9eb: mov rsi, r15
    rsi = v2792;

    // 0x14146c9f5: mov rax, rcx
    rax = v3111;

    // 0x14146ca36: add rdi, r8
    rdi = v3174;

    // 0x14146ca40: mov r15, rdx
    r15 = v3203;

    // 0x14146ca46: mov r11, r14
    r11 = v3083;

    // 0x14146ca65: mov r10, rdx
    r10 = v3203;

    // 0x14146ca6b: mov rbx, r10
    rbx = v3246;

    // 0x14146ca71: sub rbx, rdi
    rbx = v3256;

    // 0x14146ca84: add rax, rdi
    rax = v3282;

    // 0x14146ca8b: add rax, r14
    rax = v3290;

    // 0x14146ca9b: mov rbx, rcx
    rbx = v3111;

    // 0x14146cad2: add rsi, r14
    rsi = v3366;

    // 0x14146cadc: sub r10, rsi
    r10 = v3390;

    // 0x14146caf6: add rbx, rsi
    rbx = v3427;

    // 0x14146cb01: add rbx, rdi
    rbx = v3435;

    // 0x14146cb49: add rcx, rdi
    rcx = v3523;

    // 0x14146cb50: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2792;

    // 0x14146cb5a: sub rdx, rcx
    rdx = v3557;

    // 0x14146cb6d: add r10, rcx
    r10 = v3583;

    // 0x14146cb74: add r10, rsi
    r10 = v3591;

    // 0x14146cbc0: add rdx, rsi
    rdx = v3679;

    // 0x14146cbd1: mov r10, qword ptr [rbp - 0x60]
    r10 = v2794;

    // 0x14146cbd5: mov rdi, r10
    rdi = v3712;

    // 0x14146cbd8: xor rdi, rsi
    rdi = v3710;

    // 0x14146cbdf: mov rcx, rdi
    rcx = v3723;

    // 0x14146cbe6: mov rdx, rdi
    rdx = v3723;

    // 0x14146cbfd: mov rbx, r10
    rbx = v3712;

    // 0x14146cc00: mov r13, r10
    r13 = v3712;

    // 0x14146cc03: xor rbx, r9
    rbx = v3759;

    // 0x14146cc0a: mov rcx, rbx
    rcx = v3772;

    // 0x14146cc11: mov rdi, rbx
    rdi = v3772;

    // 0x14146cc33: mov rbx, r10
    rbx = v3712;

    // 0x14146cc36: xor rbx, rsi
    rbx = v3823;

    // 0x14146cc3d: mov rcx, rbx
    rcx = v3834;

    // 0x14146cc44: mov r14, rbx
    r14 = v3834;

    // 0x14146cc7c: mov rbx, r10
    rbx = v3712;

    // 0x14146cc7f: xor rbx, rsi
    rbx = v3900;

    // 0x14146cc86: mov rcx, rbx
    rcx = v3911;

    // 0x14146cc8d: mov r14, rbx
    r14 = v3911;

    // 0x14146ccc1: mov rbx, r10
    rbx = v3712;

    // 0x14146ccc4: xor rbx, rdi
    rbx = v3983;

    // 0x14146cccb: mov rcx, rbx
    rcx = v3994;

    // 0x14146ccd2: mov r14, rbx
    r14 = v3994;

    // 0x14146ccf3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x14146ccf7: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14146ccfe: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x14146cd09: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x14146cd11: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x14146cd1f: mov ecx, dword ptr [rdx + 0xf8]
    rcx = t1;

    // 0x14146cd2c: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x14146cd3a: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x14146cd45: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x14146cd50: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x14146cd5e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3032;

    // 0x14146cd96: mov r10, qword ptr [rbp - 0x20]
    r10 = v3015;

    // 0x14146cda0: mov rdi, r11
    rdi = v3215;

    // 0x14146cdb1: sub r12, r9
    r12 = v4249;

    // 0x14146cdb8: add r12, r9
    r12 = v4221;

    // 0x14146cdc5: mov rsi, r15
    rsi = v4188;

    // 0x14146cdc8: xor rsi, rdx
    rsi = v4271;

    // 0x14146cdcf: mov rcx, rsi
    rcx = v4282;

    // 0x14146cdd6: mov rax, rsi
    rax = v4282;

    // 0x14146cdea: mov r11, r15
    r11 = v4188;

    // 0x14146cded: xor r11, r9
    r11 = v4311;

    // 0x14146cdf4: mov rcx, r11
    rcx = v4322;

    // 0x14146cdfb: mov rbx, r11
    rbx = v4322;

    // 0x14146ce2d: mov r9, r15
    r9 = v4188;

    // 0x14146ce30: xor r9, rsi
    r9 = v4389;

    // 0x14146ce37: mov rcx, r9
    rcx = v4400;

    // 0x14146ce3e: mov r11, r9
    r11 = v4400;

    // 0x14146ce62: mov r9, r10
    r9 = v4225;

    // 0x14146ce75: sub r10, r12
    r10 = v4471;

    // 0x14146ce84: mov r11, r10
    r11 = v4494;

    // 0x14146ce97: mov rsi, r15
    rsi = v4188;

    // 0x14146ce9a: xor rsi, rdx
    rsi = v4509;

    // 0x14146cea1: mov rcx, rsi
    rcx = v4520;

    // 0x14146cea8: mov r8, rsi
    r8 = v4520;

    // 0x14146ced1: mov r10, rdx
    r10 = v4591;

    // 0x14146cede: mov r8, r15
    r8 = v4188;

    // 0x14146cee1: xor r8, rsi
    r8 = v4595;

    // 0x14146cee8: mov rcx, r8
    rcx = v4606;

    // 0x14146ceef: mov rdx, r8
    rdx = v4606;

    // 0x14146cf0d: sub rdx, r12
    rdx = v4666;

    // 0x14146cf10: mov rdi, r11
    rdi = v4498;

    // 0x14146cf1a: sub rdx, r11
    rdx = v4673;

    // 0x14146cf27: mov r8, r13
    r8 = v3763;

    // 0x14146cf2a: mov rsi, r13
    rsi = v3763;

    // 0x14146cf2d: xor rsi, rax
    rsi = v4702;

    // 0x14146cf34: mov rcx, rsi
    rcx = v4715;

    // 0x14146cf3b: mov r13, rsi
    r13 = v4715;

    // 0x14146cf63: mov rdx, r8
    rdx = v4704;

    // 0x14146cf66: mov r11, r8
    r11 = v4704;

    // 0x14146cf69: xor rdx, rax
    rdx = v4765;

    // 0x14146cf70: mov rcx, rdx
    rcx = v4778;

    // 0x14146cf77: mov rsi, rdx
    rsi = v4778;

    // 0x14146cf90: mov r10, qword ptr [rbp - 0x38]
    r10 = v3242;

    // 0x14146cf9e: add r8, r12
    r8 = v4263;

    // 0x14146cfb2: sub r14, r8
    r14 = v4865;

    // 0x14146cfee: mov rdx, r11
    rdx = v4769;

    // 0x14146cff1: xor rdx, rax
    rdx = v4938;

    // 0x14146cff8: mov rcx, rdx
    rcx = v4949;

    // 0x14146cfff: mov rsi, rdx
    rsi = v4949;

    // 0x14146d03c: mov rsi, r11
    rsi = v4769;

    // 0x14146d03f: mov r9, r11
    r9 = v4769;

    // 0x14146d042: xor rsi, rdx
    rsi = v5033;

    // 0x14146d049: mov rcx, rsi
    rcx = v5046;

    // 0x14146d050: mov r11, rsi
    r11 = v5046;

    // 0x14146d085: mov rbx, rcx
    rbx = v5123;

    // 0x14146d099: mov rdx, r9
    rdx = v5037;

    // 0x14146d09c: xor rdx, rax
    rdx = v5143;

    // 0x14146d0a3: mov rcx, rdx
    rcx = v5154;

    // 0x14146d0aa: mov rsi, rdx
    rsi = v5154;

    // 0x14146d0c5: mov rdx, rsi
    rdx = v5194;

    // 0x14146d0c8: sub rdx, r12
    rdx = v5212;

    // 0x14146d0cb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4498;

    // 0x14146d0d2: sub rdx, rdi
    rdx = v5214;

    // 0x14146d0d5: sub rdx, qword ptr [rbp - 0x18]
    rdx = v5224;

    // 0x14146d0d9: sub rdx, r14
    rdx = v5232;

    // 0x14146d0e6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4106;

    // 0x14146d0ed: mov r11, r9
    r11 = v5250;

    // 0x14146d0f0: xor r11, rsi
    r11 = t2;

    // 0x14146d0f3: imul r11, rsi
    r11 = t3;

    // 0x14146d0f7: mov rcx, r11
    rcx = v5261;

    // 0x14146d0fa: shr rcx, 0x3c
    rcx = t4;

    // 0x14146d0fe: mov rax, r11
    rax = v5261;

    // 0x14146d101: shr rax, 0x20
    rax = t5;

    // 0x14146d105: shr rax, cl
    rax = t6;

    // 0x14146d115: xor rax, r11
    rax = t7;

    // 0x14146d118: imul rax, rsi
    rax = t8;

    // 0x14146d126: mov rsi, r9
    rsi = v5250;

    // 0x14146d129: xor rsi, rdx
    rsi = t9;

    // 0x14146d12c: imul rsi, rdx
    rsi = t10;

    // 0x14146d130: mov rcx, rsi
    rcx = v5322;

    // 0x14146d133: shr rcx, 0x3c
    rcx = t11;

    // 0x14146d137: mov r11, rsi
    r11 = v5322;

    // 0x14146d13a: shr r11, 0x20
    r11 = t12;

    // 0x14146d13e: shr r11, cl
    r11 = t13;

    // 0x14146d141: xor r11, rsi
    r11 = t14;

    // 0x14146d144: imul r11, rdx
    r11 = t15;

    // 0x14146d14c: xor r11, rax
    r11 = t16;

    // 0x14146d15e: sete dl
    rdx = t17;

    // 0x14146d16b: mov r12, r9
    r12 = v5250;

    // 0x14146d16e: xor r12, rsi
    r12 = t18;

    // 0x14146d171: imul r12, rsi
    r12 = t19;

    // 0x14146d175: mov rcx, r12
    rcx = v5403;

    // 0x14146d178: shr rcx, 0x3c
    rcx = t20;

    // 0x14146d17c: mov r11, r12
    r11 = v5403;

    // 0x14146d17f: shr r11, 0x20
    r11 = t21;

    // 0x14146d183: shr r11, cl
    r11 = t22;

    // 0x14146d186: xor r11, r12
    r11 = t23;

    // 0x14146d189: imul r11, rsi
    r11 = t24;

    // 0x14146d190: xor r11, rax
    r11 = t25;

    // 0x14146d1ac: mov r10, qword ptr [rbp - 0x90]
    r10 = v3458;

    // 0x14146d1be: sete sil
    rsi = t26;

    // 0x14146d1cc: mov r10, r9
    r10 = v5250;

    // 0x14146d1cf: xor r10, r11
    r10 = t27;

    // 0x14146d1d2: imul r10, r11
    r10 = t28;

    // 0x14146d1d6: mov rcx, r10
    rcx = v5504;

    // 0x14146d1d9: shr rcx, 0x3c
    rcx = t29;

    // 0x14146d1dd: mov r12, r10
    r12 = v5504;

    // 0x14146d1e0: shr r12, 0x20
    r12 = t30;

    // 0x14146d1e4: shr r12, cl
    r12 = t31;

    // 0x14146d1f1: mov r14, qword ptr [rbp - 0x88]
    r14 = v3603;

    // 0x14146d1f8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3691;

    // 0x14146d200: xor r12, r10
    r12 = t32;

    // 0x14146d203: imul r12, r11
    r12 = t33;

    // 0x14146d207: xor r12, rax
    r12 = t34;

    // 0x14146d21a: sete r14b
    r14 = t35;

    // 0x14146d228: xor r9, r10
    r9 = t36;

    // 0x14146d22b: imul r9, r10
    r9 = t37;

    // 0x14146d22f: mov rcx, r9
    rcx = v5596;

    // 0x14146d232: shr rcx, 0x3c
    rcx = t38;

    // 0x14146d236: mov r12, r9
    r12 = v5596;

    // 0x14146d239: shr r12, 0x20
    r12 = t39;

    // 0x14146d23d: shr r12, cl
    r12 = t40;

    // 0x14146d240: and r14d, esi
    r14 = t41;

    // 0x14146d246: xor r12, r9
    r12 = t42;

    // 0x14146d249: imul r12, r10
    r12 = t43;

    // 0x14146d24d: xor r12, rax
    r12 = t44;

    // 0x14146d250: mov rax, r12
    rax = v5651;

    // 0x14146d253: sub rax, qword ptr [rbp - 0xd8]
    rax = v5658;

    // 0x14146d25a: sub rax, rdi
    rax = v5660;

    // 0x14146d25d: sub rax, qword ptr [rbp - 0x18]
    rax = v5668;

    // 0x14146d261: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4888;

    // 0x14146d268: sub rax, rdx
    rax = v5676;

    // 0x14146d26b: sub rax, r13
    rax = v5686;

    // 0x14146d278: add rcx, rax
    rcx = t45;

    // 0x14146d27b: add r8, qword ptr [rbp - 0x48]
    r8 = v4053;

    // 0x14146d27f: add r8, rdx
    r8 = v5712;

    // 0x14146d282: add r8, r13
    r8 = v5720;

    // 0x14146d292: mov r13, r14
    r13 = v5633;

    // 0x14146d29d: add rax, rcx
    rax = v5738;

    // 0x14146d2a0: mov r10, rax
    r10 = v5763;

    // 0x14146d2a7: mov r11, qword ptr [rbp - 0x20]
    r11 = v3015;

    // 0x14146d2b4: mov rax, r15
    rax = v4188;

    // 0x14146d2ba: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4066;

    // 0x14146d2c1: sub rdx, rax
    rdx = v5812;

    // 0x14146d2c4: mov rcx, rdx
    rcx = v5814;

    // 0x14146d2c7: mov r8, rdx
    r8 = v5814;

    // 0x14146d2ca: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4194;

    // 0x14146d2d2: mov rdx, r15
    rdx = v4188;

    // 0x14146d2d5: sub rdx, rax
    rdx = v5832;

    // 0x14146d2d8: add rax, rcx
    rax = v5828;

    // 0x14146d2db: sub rdx, rcx
    rdx = v5834;

    // 0x14146d2de: sub r8, rcx
    r8 = v5824;

    // 0x14146d2e1: mov r9, qword ptr [rbp - 0x50]
    r9 = v4229;

    // 0x14146d2e9: add rax, rdx
    rax = v5868;

    // 0x14146d2ec: sub r8, rdx
    r8 = v5858;

    // 0x14146d2ef: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4875;

    // 0x14146d2f3: mov rcx, rsi
    rcx = v5888;

    // 0x14146d2f6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4481;

    // 0x14146d2fa: or rcx, rbx
    rcx = v5892;

    // 0x14146d2fd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5123;

    // 0x14146d304: or rcx, rdx
    rcx = v5901;

    // 0x14146d307: or rcx, r14
    rcx = v5633;

    // 0x14146d30a: mov r14, qword ptr [rbp - 0x30]
    r14 = v4637;

    // 0x14146d30e: or rcx, r14
    rcx = v5917;

    // 0x14146d31c: add r8, rax
    r8 = v5872;

    // 0x14146d31f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x14146d32a: mov rax, qword ptr [rbp - 0x70]
    rax = v4079;

    // 0x14146d32e: mov r8, qword ptr [rbp - 0x68]
    r8 = v4132;

    // 0x14146d332: sub rax, r8
    rax = t46;

    // 0x14146d335: mov r10, r9
    r10 = v5866;

    // 0x14146d338: or r10, rbx
    r10 = v5892;

    // 0x14146d33b: or r10, rdi
    r10 = v5826;

    // 0x14146d33e: or rsi, rdx
    rsi = v5901;

    // 0x14146d341: or rsi, r10
    rsi = v5994;

    // 0x14146d344: or rsi, r13
    rsi = v5746;

    // 0x14146d347: or rsi, r14
    rsi = v5917;

    // 0x14146d34e: mov rdi, rsi
    rdi = v6022;

    // 0x14146d355: add rax, r8
    rax = v5975;

    // 0x14146d35c: mov r8, rcx
    r8 = v5949;

    // 0x14146d35f: mov rax, r15
    rax = v4188;

    // 0x14146d362: mov r13, qword ptr [rbp - 0x80]
    r13 = v4145;

    // 0x14146d366: or rax, r13
    rax = v6069;

    // 0x14146d369: lea rcx, [r15 + r13]
    rcx = v6069;

    // 0x14146d36d: mov rdx, rcx
    rdx = v6078;

    // 0x14146d373: mov rax, r15
    rax = v4188;

    // 0x14146d383: and rdx, r9
    rdx = t47;

    // 0x14146d386: shr r13, 0x21
    r13 = t48;

    // 0x14146d391: or esi, r13d
    rsi = t49;

    // 0x14146d397: adc r15d, r13d
    r15 = t50;

    // 0x14146d3a0: sbb r15d, esi
    r15 = t51;

    // 0x14146d3a3: shl r15, 0x21
    r15 = t52;

    // 0x14146d3a7: or r15, rcx
    r15 = v6173;

    // 0x14146d3aa: mov rax, qword ptr [rbp - 0x98]
    rax = v4092;

    // 0x14146d3b1: sub rax, r15
    rax = t53;

    // 0x14146d3b8: add rax, r15
    rax = v6180;

    // 0x14146d3c2: or r10, r14
    r10 = v5917;

    // 0x14146d3c5: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x14146d3c9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3032;

    // 0x14146d3f2: sub rax, r10
    rax = v6274;

    // 0x14146d402: mov r10, rcx
    r10 = v6292;

    // 0x14146d408: mov rax, qword ptr [rbp - 0x38]
    rax = v3242;

    // 0x14146d45d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3085;

    // 0x14146d492: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4053;

    // 0x14146d505: mov rdx, rax
    rdx = v6605;

    // 0x14146d519: add r13, r12
    r13 = t54;

    // 0x14146d535: add rax, rdi
    rax = v6658;

    // 0x14146d541: sub rdi, rax
    rdi = v6654;

    // 0x14146d54e: lea rcx, [rdi + rax]
    rcx = v6691;

    // 0x14146d55b: sub rdi, rcx
    rdi = v6683;

    // 0x14146d568: add rsi, rdi
    rsi = v6718;

    // 0x14146d574: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4875;

    // 0x14146d580: sub rdi, rsi
    rdi = v6710;

    // 0x14146d58d: add rsi, rdi
    rsi = v6768;

    // 0x14146d598: sub rdi, rsi
    rdi = v6760;

    // 0x14146d5a5: add r12, rdi
    r12 = v6801;

    // 0x14146d5a8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5123;

    // 0x14146d5b3: sub rdi, r12
    rdi = v6793;

    // 0x14146d5b6: add rdi, rax
    rdi = v6691;

    // 0x14146d5bf: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5633;

    // 0x14146d5e0: mov rax, rdx
    rax = v6628;

    // 0x14146d5e6: mov edx, r13d
    rdx = t55;

    // 0x14146d5e9: sub edx, r15d
    rdx = t56;

    // 0x14146d5f7: shr r13, 0x20
    r13 = t57;

    // 0x14146d5fb: sub r13d, eax
    r13 = t58;

    // 0x14146d606: or rcx, rsi
    rcx = v6811;

    // 0x14146d609: mov rax, qword ptr [rbp - 0xa0]
    rax = v3032;

    // 0x14146d610: mov r8, qword ptr [rbp - 0x98]
    r8 = v6250;

    // 0x14146d617: add rax, r8
    rax = v6964;

    // 0x14146d61a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6231;

    // 0x14146d61e: sub rsi, r8
    rsi = v6976;

    // 0x14146d621: mov r8, qword ptr [rbp - 0x30]
    r8 = v6745;

    // 0x14146d625: add rax, r8
    rax = v6968;

    // 0x14146d628: sub rsi, r8
    rsi = v6978;

    // 0x14146d62f: add rsi, rax
    rsi = v6988;

    // 0x14146d632: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x14146d63d: mov rax, qword ptr [rbp - 0x100]
    rax = v4119;

    // 0x14146d644: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4173;

    // 0x14146d64b: sub rax, rsi
    rax = v7029;

    // 0x14146d653: add rax, rsi
    rax = v7031;

    // 0x14146d666: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4194;

    // 0x14146d66c: mov r8, rcx
    r8 = v7075;

    // 0x14146d66f: or rax, qword ptr [rbp - 0x88]
    rax = v5919;

    // 0x14146d676: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4158;

    // 0x14146d67d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5478;

    // 0x14146d684: sub rcx, rsi
    rcx = v7093;

    // 0x14146d68b: add rax, rsi
    rax = v7095;

    // 0x14146d68e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x14146d699: mov rax, qword ptr [rbp - 0x20]
    rax = v6382;

    // 0x14146d6ab: mov rax, qword ptr [rbp - 0x80]
    rax = v6441;

    // 0x14146d6bc: mov rax, qword ptr [rbp - 0x68]
    rax = v6523;

    // 0x14146d6f1: mov rdx, rcx
    rdx = v7117;

    // 0x14146d702: add rax, qword ptr [rbp - 0xc0]
    rax = v3085;

    // 0x14146d709: add rax, qword ptr [rbp - 0x50]
    rax = v7232;

    // 0x14146d70d: add rax, qword ptr [rbp - 0x48]
    rax = v7240;

    // 0x14146d711: add rax, qword ptr [rbp - 0x40]
    rax = v7248;

    // 0x14146d715: add rax, qword ptr [rbp - 0x38]
    rax = v7256;

    // 0x14146d719: add rax, r12
    rax = v7264;

    // 0x14146d71c: add rax, rdi
    rax = v7272;

    // 0x14146d730: mov r12, rdx
    r12 = v7224;

    // 0x14146d73a: pop rbp
    rbp = v2057;

    // 0x1403f41f9: mov rsp, r12
    rsp = v7306;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5941;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6046;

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
    r9 = v6201;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7008;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7045;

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
    rdx = v7109;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7340;

    // 0x14014ff7b: mov rax, rcx
    rax = v7334;

    // 0x14014ff88: mov r10, rsi
    r10 = v7468;

    // 0x14014ff8b: imul r10, r8
    r10 = t59;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7476;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t60;

    // 0x14014ff96: mov rcx, r10
    rcx = v7476;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t61;

    // 0x14014ff9d: shr rbx, cl
    rbx = t62;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7390;

    // 0x14014ffa3: xor rbx, r10
    rbx = t63;

    // 0x14014ffa6: imul rbx, r8
    rbx = t64;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t65;

    // 0x14014ffb1: or rax, r9
    rax = v7364;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t66;

    // 0x14014ffc9: neg rcx
    rcx = t67;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t68;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t69;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t70;

    // 0x14014fff8: imul rdx, rbx
    rdx = t71;

    // 0x140150003: sub r9, rdx
    r9 = t72;

    // 0x140150006: mov rdx, rax
    rdx = v7532;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t73;
    *(uint8_t*)0x7fff001fee4e = t74;
    *(uint8_t*)0x7fff001fee4d = t75;
    *(uint8_t*)0x7fff001fee4c = t76;
    *(uint8_t*)0x7fff001fee4b = t77;
    *(uint8_t*)0x7fff001fee4a = t78;
    *(uint8_t*)0x7fff001fee49 = t79;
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
    *(uint8_t*)0x7fff001fee77 = t80;
    *(uint8_t*)0x7fff001fee76 = t81;
    *(uint8_t*)0x7fff001fee75 = t82;
    *(uint8_t*)0x7fff001fee74 = t83;
    *(uint8_t*)0x7fff001fee73 = t84;
    *(uint8_t*)0x7fff001fee72 = t85;
    *(uint8_t*)0x7fff001fee71 = t86;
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
    *(uint8_t*)0x7fff001fee97 = t87;
    *(uint8_t*)0x7fff001fee96 = t88;
    *(uint8_t*)0x7fff001fee95 = t89;
    *(uint8_t*)0x7fff001fee94 = t90;
    *(uint8_t*)0x7fff001fee93 = t91;
    *(uint8_t*)0x7fff001fee92 = t92;
    *(uint8_t*)0x7fff001fee91 = t93;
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
    *(uint8_t*)0x7fff001feecf = t94;
    *(uint8_t*)0x7fff001feece = t95;
    *(uint8_t*)0x7fff001feecd = t96;
    *(uint8_t*)0x7fff001feecc = t97;
    *(uint8_t*)0x7fff001feecb = t98;
    *(uint8_t*)0x7fff001feeca = t99;
    *(uint8_t*)0x7fff001feec9 = t100;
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
    *(uint8_t*)0x7fff001fee27 = t101;
    *(uint8_t*)0x7fff001fee26 = t102;
    *(uint8_t*)0x7fff001fee25 = t103;
    *(uint8_t*)0x7fff001fee24 = t104;
    *(uint8_t*)0x7fff001fee23 = t105;
    *(uint8_t*)0x7fff001fee22 = t106;
    *(uint8_t*)0x7fff001fee21 = t107;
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
    *(uint8_t*)0x7fff001fef2f = t108;
    *(uint8_t*)0x7fff001fef2e = t109;
    *(uint8_t*)0x7fff001fef2d = t110;
    *(uint8_t*)0x7fff001fef2c = t111;
    *(uint8_t*)0x7fff001fef2b = t112;
    *(uint8_t*)0x7fff001fef2a = t113;
    *(uint8_t*)0x7fff001fef29 = t114;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t115;
    *(uint8_t*)0x7fff001fef3e = t116;
    *(uint8_t*)0x7fff001fef3d = t117;
    *(uint8_t*)0x7fff001fef3c = t118;
    *(uint8_t*)0x7fff001fef3b = t119;
    *(uint8_t*)0x7fff001fef3a = t120;
    *(uint8_t*)0x7fff001fef39 = t121;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t122;
    *(uint8_t*)0x7fff001fef46 = t123;
    *(uint8_t*)0x7fff001fef45 = t124;
    *(uint8_t*)0x7fff001fef44 = t125;
    *(uint8_t*)0x7fff001fef43 = t126;
    *(uint8_t*)0x7fff001fef42 = t127;
    *(uint8_t*)0x7fff001fef41 = t128;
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
    *(uint8_t*)0x7fff001fef67 = t129;
    *(uint8_t*)0x7fff001fef66 = t130;
    *(uint8_t*)0x7fff001fef65 = t131;
    *(uint8_t*)0x7fff001fef64 = t132;
    *(uint8_t*)0x7fff001fef63 = t133;
    *(uint8_t*)0x7fff001fef62 = t134;
    *(uint8_t*)0x7fff001fef61 = t135;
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
    *(uint8_t*)0x7fff001fef97 = t136;
    *(uint8_t*)0x7fff001fef96 = t137;
    *(uint8_t*)0x7fff001fef95 = t138;
    *(uint8_t*)0x7fff001fef94 = t139;
    *(uint8_t*)0x7fff001fef93 = t140;
    *(uint8_t*)0x7fff001fef92 = t141;
    *(uint8_t*)0x7fff001fef91 = t142;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t143;
    *(uint8_t*)0x7fff001fef9e = t144;
    *(uint8_t*)0x7fff001fef9d = t145;
    *(uint8_t*)0x7fff001fef9c = t146;
    *(uint8_t*)0x7fff001fef9b = t147;
    *(uint8_t*)0x7fff001fef9a = t148;
    *(uint8_t*)0x7fff001fef99 = t149;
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
    *(uint8_t*)0x7fff001fefb7 = t150;
    *(uint8_t*)0x7fff001fefb6 = t151;
    *(uint8_t*)0x7fff001fefb5 = t152;
    *(uint8_t*)0x7fff001fefb4 = t153;
    *(uint8_t*)0x7fff001fefb3 = t154;
    *(uint8_t*)0x7fff001fefb2 = t155;
    *(uint8_t*)0x7fff001fefb1 = t156;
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

    // 0x14046fad4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14001028a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14001029b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14146c8d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t129;
    *(uint8_t*)0x7fff001fee36 = t130;
    *(uint8_t*)0x7fff001fee35 = t131;
    *(uint8_t*)0x7fff001fee34 = t132;
    *(uint8_t*)0x7fff001fee33 = t133;
    *(uint8_t*)0x7fff001fee32 = t134;
    *(uint8_t*)0x7fff001fee31 = t135;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14146c8fe: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14146c979: cmp r8, rsi
    *(bytes<0>*)<sym> = v2913;

    // 0x14146c982: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146c987: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x14146c9a3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xe4;
    *(uint8_t*)0x7fff001fed96 = 0x74;
    *(uint8_t*)0x7fff001fed95 = 0x44;
    *(uint8_t*)0x7fff001fed94 = 0x77;
    *(uint8_t*)0x7fff001fed93 = 0xb2;
    *(uint8_t*)0x7fff001fed92 = 0x4d;
    *(uint8_t*)0x7fff001fed91 = 0xe7;
    *(uint64_t*)0x7fff001fed90 = v3032;

    // 0x14146c9b4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa6561b55615b1223;

    // 0x14146c9b7: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14146c9c8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa6561b55615b1224;

    // 0x14146c9ee: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14146ca5e: cmp r9, r10
    *(bytes<0>*)<sym> = 0x549294f72c317738;

    // 0x14146caec: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3085;

    // 0x14146caf9: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3242;

    // 0x14146cb04: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3458;

    // 0x14146cb77: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3603;

    // 0x14146cb88: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3015;

    // 0x14146cbc3: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3691;

    // 0x14146ccf0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9145781ef4ddca80;

    // 0x14146ccfa: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4053;

    // 0x14146cd02: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t157;
    *(uint8_t*)0x7fff001fed46 = t158;
    *(uint8_t*)0x7fff001fed45 = t159;
    *(uint8_t*)0x7fff001fed44 = t160;
    *(uint8_t*)0x7fff001fed43 = t161;
    *(uint8_t*)0x7fff001fed42 = t162;
    *(uint8_t*)0x7fff001fed41 = t163;
    *(uint64_t*)0x7fff001fed40 = v4066;

    // 0x14146cd0d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t164;
    *(uint8_t*)0x7fff001fedc6 = t165;
    *(uint8_t*)0x7fff001fedc5 = t166;
    *(uint8_t*)0x7fff001fedc4 = t167;
    *(uint8_t*)0x7fff001fedc3 = t168;
    *(uint8_t*)0x7fff001fedc2 = t169;
    *(uint8_t*)0x7fff001fedc1 = t170;
    *(uint64_t*)0x7fff001fedc0 = v4079;

    // 0x14146cd18: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t171;
    *(uint8_t*)0x7fff001fed9e = t172;
    *(uint8_t*)0x7fff001fed9d = t173;
    *(uint8_t*)0x7fff001fed9c = t174;
    *(uint8_t*)0x7fff001fed9b = t175;
    *(uint8_t*)0x7fff001fed9a = t176;
    *(uint8_t*)0x7fff001fed99 = t177;
    *(uint64_t*)0x7fff001fed98 = v4092;

    // 0x14146cd1f: mov ecx, dword ptr [rdx + 0xf8]
    *(bytes<0>*)<sym> = t178;

    // 0x14146cd25: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t179;
    *(uint8_t*)0x7fff001fed56 = t180;
    *(uint8_t*)0x7fff001fed55 = t181;
    *(uint8_t*)0x7fff001fed54 = t182;
    *(uint8_t*)0x7fff001fed53 = t119;
    *(uint8_t*)0x7fff001fed52 = t120;
    *(uint8_t*)0x7fff001fed51 = t121;
    *(uint64_t*)0x7fff001fed50 = v4106;

    // 0x14146cd33: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t183;
    *(uint8_t*)0x7fff001fed36 = t184;
    *(uint8_t*)0x7fff001fed35 = t185;
    *(uint8_t*)0x7fff001fed34 = t186;
    *(uint8_t*)0x7fff001fed33 = t187;
    *(uint8_t*)0x7fff001fed32 = t188;
    *(uint8_t*)0x7fff001fed31 = t189;
    *(uint64_t*)0x7fff001fed30 = v4119;

    // 0x14146cd41: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t190;
    *(uint8_t*)0x7fff001fedce = t191;
    *(uint8_t*)0x7fff001fedcd = t192;
    *(uint8_t*)0x7fff001fedcc = t193;
    *(uint8_t*)0x7fff001fedcb = t194;
    *(uint8_t*)0x7fff001fedca = t195;
    *(uint8_t*)0x7fff001fedc9 = t196;
    *(uint64_t*)0x7fff001fedc8 = v4132;

    // 0x14146cd4c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t197;
    *(uint8_t*)0x7fff001fedb6 = t198;
    *(uint8_t*)0x7fff001fedb5 = t199;
    *(uint8_t*)0x7fff001fedb4 = t200;
    *(uint8_t*)0x7fff001fedb3 = t201;
    *(uint8_t*)0x7fff001fedb2 = t202;
    *(uint8_t*)0x7fff001fedb1 = t203;
    *(uint64_t*)0x7fff001fedb0 = v4145;

    // 0x14146cd57: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t204;
    *(uint8_t*)0x7fff001fed2e = t205;
    *(uint8_t*)0x7fff001fed2d = t206;
    *(uint8_t*)0x7fff001fed2c = t207;
    *(uint8_t*)0x7fff001fed2b = t208;
    *(uint8_t*)0x7fff001fed2a = t209;
    *(uint8_t*)0x7fff001fed29 = t210;
    *(uint64_t*)0x7fff001fed28 = v4158;

    // 0x14146cd69: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4173;

    // 0x14146cd88: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4194;

    // 0x14146cda3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4229;

    // 0x14146ce68: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x84;

    // 0x14146ce7c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4481;

    // 0x14146cecb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x58d4855c9c872614;

    // 0x14146ceff: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4637;

    // 0x14146cf13: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4498;

    // 0x14146cf8c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4818;

    // 0x14146cfa1: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4263;

    // 0x14146cfb8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4875;

    // 0x14146cfc0: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4888;

    // 0x14146cfd6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xcf2cceedb8980ff4;

    // 0x14146cfde: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x14146d024: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x454450bede648963;

    // 0x14146d02c: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14146d06e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1606a7dd9ac2f439;

    // 0x14146d079: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14146d088: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5123;

    // 0x14146d0be: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x2a;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0x16;
    *(uint8_t*)0x7fff001fed4c = 0x4f;
    *(uint8_t*)0x7fff001fed4b = 0x17;
    *(uint8_t*)0x7fff001fed4a = 0x78;
    *(uint8_t*)0x7fff001fed49 = 0x12;
    *(uint64_t*)0x7fff001fed48 = v5194;

    // 0x14146d15b: cmp r11, rcx
    *(bytes<0>*)<sym> = t211;

    // 0x14146d19f: cmp r11, rcx
    *(bytes<0>*)<sym> = t212;

    // 0x14146d1b7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5478;

    // 0x14146d1fc: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5537;

    // 0x14146d217: cmp r12, rcx
    *(bytes<0>*)<sym> = t213;

    // 0x14146d240: and r14d, esi
    *(bytes<0>*)<sym> = t214;

    // 0x14146d295: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5633;

    // 0x14146d2a3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x8b;
    *(uint8_t*)0x7fff001fee1e = 0x92;
    *(uint8_t*)0x7fff001fee1d = 0x5e;
    *(uint8_t*)0x7fff001fee1c = 0x70;
    *(uint8_t*)0x7fff001fee1b = 0x1b;
    *(uint8_t*)0x7fff001fee1a = 0xb4;
    *(uint8_t*)0x7fff001fee19 = 0xab;
    *(uint64_t*)0x7fff001fee18 = v5763;

    // 0x14146d311: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5919;

    // 0x14146d323: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0x92;
    *(uint8_t*)0x7fff001fee45 = 0x5e;
    *(uint8_t*)0x7fff001fee44 = 0x70;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0xb4;
    *(uint8_t*)0x7fff001fee41 = 0xab;
    *(uint64_t*)0x7fff001fee40 = v5771;

    // 0x14146d326: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5941;

    // 0x14146d351: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6022;

    // 0x14146d358: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
    *(uint64_t*)0x7fff001fee70 = v6046;

    // 0x14146d391: or esi, r13d
    *(bytes<0>*)<sym> = t222;

    // 0x14146d394: cmp rdx, rax
    *(bytes<0>*)<sym> = v6101;

    // 0x14146d397: adc r15d, r13d
    *(bytes<0>*)<sym> = t223;

    // 0x14146d39d: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6101;

    // 0x14146d3a0: sbb r15d, esi
    *(bytes<0>*)<sym> = t224;

    // 0x14146d3bb: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v6201;

    // 0x14146d3d3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x1b;
    *(uint8_t*)0x7fff001fedd6 = 0x8b;
    *(uint8_t*)0x7fff001fedd5 = 0xbb;
    *(uint8_t*)0x7fff001fedd4 = 0x88;
    *(uint8_t*)0x7fff001fedd3 = 0x4d;
    *(uint8_t*)0x7fff001fedd2 = 0xb2;
    *(uint8_t*)0x7fff001fedd1 = 0x18;
    *(uint64_t*)0x7fff001fedd0 = v6231;

    // 0x14146d3db: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6250;

    // 0x14146d44f: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6382;

    // 0x14146d484: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6441;

    // 0x14146d4bf: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6523;

    // 0x14146d53d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6668;

    // 0x14146d557: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6695;

    // 0x14146d570: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6728;

    // 0x14146d57c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6745;

    // 0x14146d594: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6778;

    // 0x14146d5e6: mov edx, r13d
    *(bytes<0>*)<sym> = t232;

    // 0x14146d5e9: sub edx, r15d
    *(bytes<0>*)<sym> = t233;

    // 0x14146d5f3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xfa;
    *(uint8_t*)0x7fff001fee0a = 0x6a;
    *(uint8_t*)0x7fff001fee09 = 0x3a;
    *(uint64_t*)0x7fff001fee08 = v6915;

    // 0x14146d5fb: sub r13d, eax
    *(bytes<0>*)<sym> = t234;

    // 0x14146d636: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0xe4;
    *(uint8_t*)0x7fff001fef36 = 0x74;
    *(uint8_t*)0x7fff001fef35 = 0x44;
    *(uint8_t*)0x7fff001fef34 = 0x77;
    *(uint8_t*)0x7fff001fef33 = 0xb2;
    *(uint8_t*)0x7fff001fef32 = 0x4d;
    *(uint8_t*)0x7fff001fef31 = 0xe7;
    *(uint64_t*)0x7fff001fef30 = v7008;

    // 0x14146d656: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7045;

    // 0x14146d692: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7109;

    // 0x14146d6a5: mov dword ptr [rcx + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0xbf432d4;

    // 0x14146d6b6: mov dword ptr [rcx + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x8e8b39af;

    // 0x14146d6c8: mov dword ptr [rcx + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x895054c6;

    // 0x14146d6d7: mov dword ptr [rcx + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0xe0ae9c25;

    // 0x14146d6e0: mov dword ptr [rcx + 0x1a8], edx
    *(uint32_t*)0x7fff001fefe8 = 0x5af9f93b;

    // 0x14146d6ea: mov dword ptr [rcx + 0x1ac], r13d
    *(uint32_t*)0x7fff001fefec = 0xfa6a3aa9;

    // 0x1403f41fc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1403f4201;

    // 0x1403f4209: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1403f420d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t235;
    *(uint8_t*)0x7fff001feff6 = t236;
    *(uint8_t*)0x7fff001feff5 = t237;
    *(uint8_t*)0x7fff001feff4 = t238;
    *(uint8_t*)0x7fff001feff3 = t239;
    *(uint8_t*)0x7fff001feff2 = t240;
    *(uint8_t*)0x7fff001feff1 = t241;
    *(uint64_t*)0x7fff001feff0 = v7346;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t242;
    *(uint8_t*)0x7fff001fefee = t243;
    *(uint8_t*)0x7fff001fefed = t244;
    *(uint8_t*)0x7fff001fefec = t245;
    *(uint8_t*)0x7fff001fefeb = t246;
    *(uint8_t*)0x7fff001fefea = t247;
    *(uint8_t*)0x7fff001fefe9 = t248;
    *(uint64_t*)0x7fff001fefe8 = v7354;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t249;
    *(uint8_t*)0x7fff001fefe6 = t250;
    *(uint8_t*)0x7fff001fefe5 = t251;
    *(uint8_t*)0x7fff001fefe4 = t252;
    *(uint8_t*)0x7fff001fefe3 = t253;
    *(uint8_t*)0x7fff001fefe2 = t254;
    *(uint8_t*)0x7fff001fefe1 = t255;
    *(uint64_t*)0x7fff001fefe0 = v7386;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t256;
    *(uint8_t*)0x7fff001fefde = t257;
    *(uint8_t*)0x7fff001fefdd = t258;
    *(uint8_t*)0x7fff001fefdc = t259;
    *(uint8_t*)0x7fff001fefdb = t260;
    *(uint8_t*)0x7fff001fefda = t261;
    *(uint8_t*)0x7fff001fefd9 = t262;
    *(uint64_t*)0x7fff001fefd8 = v7384;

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
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;
```
