# Devirtualized pseudocode — chain driver_140463fab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463fab` |
| seed | `0x9d2d7b9a05896f39` |
| insns_emulated | `4000` |
| expected_insns | `1040` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1022 |
| raw mem_writes | 6928 |
| stmts after lifting | 7950 |
| constant-only writes before fold | 7198 |
| constant-only writes after fold  | 7198 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6508 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c6e
```

## CSE common sub-expressions

```
    t1 = (v4986 - v4977)
    t2 = (v4996 + v4988)
    t3 = (v5028 * v4984)
    t4 = (v5038 + v5044)
    t5 = (v5063 >> 0x3f)
    t6 = (v5078 >> 0x3f)
    t7 = (v5036 ^ v5087)
    t8 = (v5091 * v5087)
    t9 = (v5102 >> 0x3c)
   t10 = (v5111 >> 0x20)
   t11 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t12 = zext<?>(v5127)
   t13 = concat(extract<63:8>(v5128), (extract<7:0>(v5080) & extract<7:0>(v5071)))
   t14 = concat(extract<63:8>(v5128), ((extract<7:0>(v5080) & extract<7:0>(v5071)) ^ extract<7:0>(v5071)))
   t15 = (v5120 ^ v5098)
   t16 = (v5144 * v5087)
   t17 = (v5157 ^ v5155)
   t18 = (v5161 * v5155)
   t19 = (v5172 >> 0x3c)
   t20 = (v5181 >> 0x20)
   t21 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t22 = (v5190 ^ v5168)
   t23 = (v5197 * v5155)
   t24 = (v5204 ^ v5151)
   t25 = (v5217 ^ v5215)
   t26 = (v5219 * v5215)
   t27 = (v5230 >> 0x3c)
   t28 = (v5239 >> 0x20)
   t29 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t30 = (v5255 ^ v5208)
   t31 = (v5248 ^ v5226)
   t32 = (v5264 * v5215)
   t33 = (v5271 ^ v5151)
   t34 = (v5282 ^ v5275)
   t35 = (v5284 | v5257)
   t36 = (v5300 ^ v5298)
   t37 = (v5302 * v5298)
   t38 = (v5313 >> 0x3c)
   t39 = (v5322 >> 0x20)
   t40 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
   t41 = (v5331 ^ v5309)
   t42 = (v5338 * v5298)
   t43 = (v5345 ^ v5151)
   t44 = (v5356 ^ v5349)
   t45 = concat(extract<63:8>(v5128), (((extract<7:0>(v5080) & extract<7:0>(v5071)) ^ extract<7:0>(v5071)) ^ 0x1))
   t46 = (v5358 | v5291)
   t47 = concat(extract<63:8>(v5291), ((v5455 == 0) ? 0x1 : 0x0))
   t48 = concat(extract<63:8>(v5291), (((v5455 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5080) & extract<7:0>(v5071)) ^ extract<7:0>(v5071)) ^ 0x1)))
   t49 = concat(extract<63:8>(v5080), (extract<7:0>(v5080) & (((v5455 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5080) & extract<7:0>(v5071)) ^ extract<7:0>(v5071)) ^ 0x1))))
   t50 = concat(extract<63:8>(v5080), ((extract<7:0>(v5080) & (((v5455 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5080) & extract<7:0>(v5071)) ^ extract<7:0>(v5071)) ^ 0x1))) ^ (((v5455 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5080) & extract<7:0>(v5071)) ^ extract<7:0>(v5071)) ^ 0x1))))
   t51 = zext<?>(v5481)
   t52 = (v5482 * v4998)
   t53 = (v4977 + v5484)
   t54 = zext<?>(v5507)
   t55 = zext<?>(v5510)
   t56 = zext<?>(v5519)
   t57 = zext<?>(v5527)
   t58 = zext<?>(v5532)
   t59 = zext<?>(v5535)
   t60 = zext<?>(v5544)
   t61 = zext<?>(v5885)
   t62 = (v5893 * v5886)
   t63 = (v5949 * v5488)
   t64 = (v5951 - v5955)
   t65 = (v5965 + v5957)
   t66 = (v5977 + v5484)
   t67 = (v6038 - v6045)
   t68 = (v6055 + v6047)
   t69 = (v6707 + v3034)
   t70 = (v6709 + v6703)
   t71 = (v6767 + v6761)
   t72 = (v7508 & 0xffffffffffffff00)
   t73 = (v7506 - v7517)
   t74 = (v7540 - v7517)
   t75 = extract<63:56>(v2048)
   t76 = extract<55:48>(v2048)
   t77 = extract<47:40>(v2048)
   t78 = extract<39:32>(v2048)
   t79 = extract<31:24>(v2048)
   t80 = extract<23:16>(v2048)
   t81 = extract<15:8>(v2048)
   t82 = extract<63:56>(v2050)
   t83 = extract<55:48>(v2050)
   t84 = extract<47:40>(v2050)
   t85 = extract<39:32>(v2050)
   t86 = extract<31:24>(v2050)
   t87 = extract<23:16>(v2050)
   t88 = extract<15:8>(v2050)
   t89 = extract<63:56>(v2054)
   t90 = extract<55:48>(v2054)
   t91 = extract<47:40>(v2054)
   t92 = extract<39:32>(v2054)
   t93 = extract<31:24>(v2054)
   t94 = extract<23:16>(v2054)
   t95 = extract<15:8>(v2054)
   t96 = extract<63:56>(v2058)
   t97 = extract<55:48>(v2058)
   t98 = extract<47:40>(v2058)
   t99 = extract<39:32>(v2058)
  t100 = extract<31:24>(v2058)
  t101 = extract<23:16>(v2058)
  t102 = extract<15:8>(v2058)
  t103 = extract<63:56>(v2056)
  t104 = extract<55:48>(v2056)
  t105 = extract<47:40>(v2056)
  t106 = extract<39:32>(v2056)
  t107 = extract<31:24>(v2056)
  t108 = extract<23:16>(v2056)
  t109 = extract<15:8>(v2056)
  t110 = extract<63:56>(v2051)
  t111 = extract<55:48>(v2051)
  t112 = extract<47:40>(v2051)
  t113 = extract<39:32>(v2051)
  t114 = extract<31:24>(v2051)
  t115 = extract<23:16>(v2051)
  t116 = extract<15:8>(v2051)
  t117 = extract<63:56>(v2053)
  t118 = extract<55:48>(v2053)
  t119 = extract<47:40>(v2053)
  t120 = extract<39:32>(v2053)
  t121 = extract<31:24>(v2053)
  t122 = extract<23:16>(v2053)
  t123 = extract<15:8>(v2053)
  t124 = extract<63:56>(v2055)
  t125 = extract<55:48>(v2055)
  t126 = extract<47:40>(v2055)
  t127 = extract<39:32>(v2055)
  t128 = extract<31:24>(v2055)
  t129 = extract<23:16>(v2055)
  t130 = extract<15:8>(v2055)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v2403)
  t139 = extract<55:48>(v2403)
  t140 = extract<47:40>(v2403)
  t141 = extract<39:32>(v2403)
  t142 = extract<31:24>(v2403)
  t143 = extract<23:16>(v2403)
  t144 = extract<15:8>(v2403)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2049)
  t153 = extract<55:48>(v2049)
  t154 = extract<47:40>(v2049)
  t155 = extract<39:32>(v2049)
  t156 = extract<31:24>(v2049)
  t157 = extract<23:16>(v2049)
  t158 = extract<15:8>(v2049)
  t159 = extract<63:56>(v2954)
  t160 = extract<55:48>(v2954)
  t161 = extract<47:40>(v2954)
  t162 = extract<39:32>(v2954)
  t163 = extract<31:24>(v2954)
  t164 = extract<23:16>(v2954)
  t165 = extract<15:8>(v2954)
  t166 = extract<63:56>(v2967)
  t167 = extract<55:48>(v2967)
  t168 = extract<47:40>(v2967)
  t169 = extract<39:32>(v2967)
  t170 = extract<31:24>(v2967)
  t171 = extract<23:16>(v2967)
  t172 = extract<15:8>(v2967)
  t173 = extract<63:56>(v2993)
  t174 = extract<55:48>(v2993)
  t175 = extract<47:40>(v2993)
  t176 = extract<39:32>(v2993)
  t177 = extract<31:24>(v2993)
  t178 = extract<23:16>(v2993)
  t179 = extract<15:8>(v2993)
  t180 = extract<63:56>(v3006)
  t181 = extract<55:48>(v3006)
  t182 = extract<47:40>(v3006)
  t183 = extract<39:32>(v3006)
  t184 = extract<31:24>(v3006)
  t185 = extract<23:16>(v3006)
  t186 = extract<15:8>(v3006)
  t187 = extract<63:56>(v3021)
  t188 = extract<55:48>(v3021)
  t189 = extract<47:40>(v3021)
  t190 = extract<39:32>(v3021)
  t191 = extract<31:24>(v3021)
  t192 = extract<23:16>(v3021)
  t193 = extract<15:8>(v3021)
  t194 = extract<63:56>(v3034)
  t195 = extract<55:48>(v3034)
  t196 = extract<47:40>(v3034)
  t197 = extract<39:32>(v3034)
  t198 = extract<31:24>(v3034)
  t199 = extract<23:16>(v3034)
  t200 = extract<15:8>(v3034)
  t201 = extract<63:56>(v3060)
  t202 = extract<55:48>(v3060)
  t203 = extract<47:40>(v3060)
  t204 = extract<39:32>(v3060)
  t205 = extract<31:24>(v3060)
  t206 = extract<23:16>(v3060)
  t207 = extract<15:8>(v3060)
  t208 = extract<63:56>(v3073)
  t209 = extract<55:48>(v3073)
  t210 = extract<47:40>(v3073)
  t211 = extract<39:32>(v3073)
  t212 = extract<31:24>(v3073)
  t213 = extract<23:16>(v3073)
  t214 = extract<15:8>(v3073)
  t215 = extract<63:56>(v4998)
  t216 = extract<55:48>(v4998)
  t217 = extract<47:40>(v4998)
  t218 = extract<39:32>(v4998)
  t219 = extract<31:24>(v4998)
  t220 = extract<23:16>(v4998)
  t221 = extract<15:8>(v4998)
  t222 = extract<31:0>(v5080)
  t223 = ((extract<7:0>(v5080) & (((v5455 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5080) & extract<7:0>(v5071)) ^ extract<7:0>(v5071)) ^ 0x1))) ^ (((v5455 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5080) & extract<7:0>(v5071)) ^ extract<7:0>(v5071)) ^ 0x1)))
  t224 = zext<?>(v5480)
  t225 = extract<63:56>(v5488)
  t226 = extract<55:48>(v5488)
  t227 = extract<47:40>(v5488)
  t228 = extract<39:32>(v5488)
  t229 = extract<31:24>(v5488)
  t230 = extract<23:16>(v5488)
  t231 = extract<15:8>(v5488)
  t232 = extract<31:0>((v5488 + v5436))
  t233 = (v5507 + 0xdd69325e)
  t234 = (0xdfc7fd74 & v5510)
  t235 = (v5519 * 0xdf3705b3)
  t236 = extract<31:0>((v5395 + v5528))
  t237 = (v5532 + 0xa5ab3fc0)
  t238 = (v5535 >> 0x1f)
  t239 = (0xa037f204 & v5510)
  t240 = extract<63:56>(v6089)
  t241 = extract<55:48>(v6089)
  t242 = extract<47:40>(v6089)
  t243 = extract<39:32>(v6089)
  t244 = extract<31:24>(v6089)
  t245 = extract<23:16>(v6089)
  t246 = extract<15:8>(v6089)
  t247 = extract<63:56>(v7430)
  t248 = extract<55:48>(v7430)
  t249 = extract<47:40>(v7430)
  t250 = extract<39:32>(v7430)
  t251 = extract<31:24>(v7430)
  t252 = extract<23:16>(v7430)
  t253 = extract<15:8>(v7430)
  t254 = extract<63:56>(v6775)
  t255 = extract<55:48>(v6775)
  t256 = extract<47:40>(v6775)
  t257 = extract<39:32>(v6775)
  t258 = extract<31:24>(v6775)
  t259 = extract<23:16>(v6775)
  t260 = extract<15:8>(v6775)
  t261 = extract<63:56>(v7572)
  t262 = extract<55:48>(v7572)
  t263 = extract<47:40>(v7572)
  t264 = extract<39:32>(v7572)
  t265 = extract<31:24>(v7572)
  t266 = extract<23:16>(v7572)
  t267 = extract<15:8>(v7572)
  t268 = extract<63:56>(v8162)
  t269 = extract<55:48>(v8162)
  t270 = extract<47:40>(v8162)
  t271 = extract<39:32>(v8162)
  t272 = extract<31:24>(v8162)
  t273 = extract<23:16>(v8162)
  t274 = extract<15:8>(v8162)
  t275 = extract<63:56>(v8202)
  t276 = extract<55:48>(v8202)
  t277 = extract<47:40>(v8202)
  t278 = extract<39:32>(v8202)
  t279 = extract<31:24>(v8202)
  t280 = extract<23:16>(v8202)
  t281 = extract<15:8>(v8202)
  t282 = extract<63:56>(v8200)
  t283 = extract<55:48>(v8200)
  t284 = extract<47:40>(v8200)
  t285 = extract<39:32>(v8200)
  t286 = extract<31:24>(v8200)
  t287 = extract<23:16>(v8200)
  t288 = extract<15:8>(v8200)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426888c5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c14c28: mov rbp, rsp
    rbp = v2770;

    // 0x141c14c32: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141c14c3a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c14c46: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141c14c69: mov rax, rdx
    rax = v2827;

    // 0x141c14c9d: mov rcx, rdi
    rcx = v2874;

    // 0x141c14ca6: sub r9, r10
    r9 = v2886;

    // 0x141c14cac: add r8, r10
    r8 = v2902;

    // 0x141c14caf: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x141c14cbe: add r8, r9
    r8 = v2910;

    // 0x141c14cc8: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x141c14cd1: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x141c14ce3: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141c14cef: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141c14cfb: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141c14d03: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x141c14d0f: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x141c14d2d: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141c14d3c: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141c14d7e: sub r9, r10
    r9 = v3115;

    // 0x141c14d84: add r8, r10
    r8 = v3131;

    // 0x141c14d8b: add r8, r9
    r8 = v3139;

    // 0x141c14db0: mov r12, rsi
    r12 = v2807;

    // 0x141c14dd1: sub r9, r10
    r9 = v3217;

    // 0x141c14dd7: add r8, r10
    r8 = v3233;

    // 0x141c14dda: mov rsi, rbx
    rsi = v2872;

    // 0x141c14de1: add r8, r9
    r8 = v3241;

    // 0x141c14e1d: sub r9, rdx
    r9 = v3305;

    // 0x141c14e2a: add r8, rdx
    r8 = v3325;

    // 0x141c14e31: add r8, r9
    r8 = v3344;

    // 0x141c14e6e: sub rdi, r8
    rdi = v3404;

    // 0x141c14e7b: add rdx, r8
    rdx = v3431;

    // 0x141c14e82: add rdx, rdi
    rdx = v3439;

    // 0x141c14ebe: mov rbx, r15
    rbx = v2820;

    // 0x141c14ec5: sub rdi, rax
    rdi = v3501;

    // 0x141c14ecb: add rdx, rax
    rdx = v3534;

    // 0x141c14ed2: add rdx, rdi
    rdx = v3542;

    // 0x141c14f0a: mov rdi, r13
    rdi = v3088;

    // 0x141c14f0d: xor rdi, rdx
    rdi = v3602;

    // 0x141c14f14: mov rcx, rdi
    rcx = v3613;

    // 0x141c14f1b: mov rax, rdi
    rax = v3613;

    // 0x141c14f32: mov r9, r13
    r9 = v3088;

    // 0x141c14f35: xor r9, r8
    r9 = v3649;

    // 0x141c14f3c: mov rcx, r9
    rcx = v3660;

    // 0x141c14f43: mov rdi, r9
    rdi = v3660;

    // 0x141c14f65: mov r9, r13
    r9 = v3088;

    // 0x141c14f68: xor r9, r8
    r9 = v3711;

    // 0x141c14f6f: mov rcx, r9
    rcx = v3722;

    // 0x141c14f76: mov r10, r9
    r10 = v3722;

    // 0x141c14fae: mov r9, r13
    r9 = v3088;

    // 0x141c14fb8: xor r9, rdi
    r9 = v3788;

    // 0x141c14fbf: mov rcx, r9
    rcx = v3810;

    // 0x141c14fc6: mov r10, r9
    r10 = v3810;

    // 0x141c14ffa: xor r13, r8
    r13 = v3882;

    // 0x141c15001: mov rcx, r13
    rcx = v3891;

    // 0x141c15008: mov r10, r13
    r10 = v3891;

    // 0x141c1500f: shr r10, cl
    r10 = v3906;

    // 0x141c15045: sub r15, rdx
    r15 = v3974;

    // 0x141c1504c: add r15, rdx
    r15 = v3970;

    // 0x141c15059: mov r13, qword ptr [rbp - 0x18]
    r13 = v2794;

    // 0x141c1505d: mov r9, r13
    r9 = v3998;

    // 0x141c15060: xor r9, rdx
    r9 = v3996;

    // 0x141c15067: mov rcx, r9
    rcx = v4009;

    // 0x141c1506e: mov rax, r9
    rax = v4009;

    // 0x141c15082: mov r11, r13
    r11 = v3998;

    // 0x141c15085: xor r11, r10
    r11 = v4038;

    // 0x141c1508c: mov rcx, r11
    rcx = v4049;

    // 0x141c15093: mov rdi, r11
    rdi = v4049;

    // 0x141c150c5: mov rdx, r13
    rdx = v3998;

    // 0x141c150c8: xor rdx, rax
    rdx = v4116;

    // 0x141c150cf: mov rcx, rdx
    rcx = v4127;

    // 0x141c150d6: mov r10, rdx
    r10 = v4127;

    // 0x141c1510d: sub rdx, r15
    rdx = v4203;

    // 0x141c15124: mov r10, r13
    r10 = v3998;

    // 0x141c15127: xor r10, r9
    r10 = v4226;

    // 0x141c1512e: mov rcx, r10
    rcx = v4237;

    // 0x141c15135: mov r11, r10
    r11 = v4237;

    // 0x141c1515e: mov r8, rcx
    r8 = v4308;

    // 0x141c1516f: mov r9, r13
    r9 = v3998;

    // 0x141c15172: xor r9, rsi
    r9 = v4314;

    // 0x141c15179: mov rcx, r9
    rcx = v4325;

    // 0x141c15180: mov r10, r9
    r10 = v4325;

    // 0x141c151a2: mov rax, r10
    rax = v4383;

    // 0x141c151a5: sub rax, r15
    rax = v4401;

    // 0x141c151a8: sub rax, rdx
    rax = v4403;

    // 0x141c151e5: mov rbx, r12
    rbx = v3183;

    // 0x141c151fc: mov r8, qword ptr [rbp - 0x10]
    r8 = v2980;

    // 0x141c15200: mov rdi, r8
    rdi = v4495;

    // 0x141c1520a: mov rcx, rdi
    rcx = v4506;

    // 0x141c15211: mov rax, rdi
    rax = v4506;

    // 0x141c15228: mov r11, r8
    r11 = v4495;

    // 0x141c15232: mov rcx, r11
    rcx = v4553;

    // 0x141c15239: mov rdi, r11
    rdi = v4553;

    // 0x141c1525b: mov r10, r8
    r10 = v4495;

    // 0x141c15265: mov rcx, r10
    rcx = v4615;

    // 0x141c1526c: mov r11, r10
    r11 = v4615;

    // 0x141c152a7: mov r10, r8
    r10 = v4495;

    // 0x141c152aa: mov r14, r8
    r14 = v4495;

    // 0x141c152b4: mov rcx, r10
    rcx = v4700;

    // 0x141c152bb: mov r11, r10
    r11 = v4700;

    // 0x141c152dc: mov r10, rbx
    r10 = v4480;

    // 0x141c152ea: add r8, r15
    r8 = v3988;

    // 0x141c152fb: sub r13, r8
    r13 = v4797;

    // 0x141c15325: mov r9, r14
    r9 = v4691;

    // 0x141c1532f: mov rcx, r9
    rcx = v4862;

    // 0x141c15336: mov r8, r9
    r8 = v4862;

    // 0x141c15351: mov rax, r8
    rax = v4902;

    // 0x141c15354: sub rax, r15
    rax = v4920;

    // 0x141c15357: sub rax, rdx
    rax = v4922;

    // 0x141c1535a: sub rax, rsi
    rax = v4930;

    // 0x141c1535d: sub rax, r13
    rax = v4938;

    // 0x141c1537e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3034;

    // 0x141c15385: mov rax, rcx
    rax = v4984;

    // 0x141c15388: sub rax, r11
    rax = t1;

    // 0x141c15395: add rsi, rax
    rsi = t2;

    // 0x141c153b6: mov rax, rcx
    rax = v4984;

    // 0x141c153b9: imul rdx, rcx
    rdx = t3;

    // 0x141c153ce: add rdx, rcx
    rdx = t4;

    // 0x141c153d1: shr rdx, 0x3f
    rdx = t5;

    // 0x141c153d5: mov rdi, rax
    rdi = v5036;

    // 0x141c153d8: shr rdi, 0x3f
    rdi = t6;

    // 0x141c153e6: mov r8, rax
    r8 = v5036;

    // 0x141c153e9: xor rax, r14
    rax = t7;

    // 0x141c153ec: imul rax, r14
    rax = t8;

    // 0x141c153f0: mov rcx, rax
    rcx = v5098;

    // 0x141c153f3: shr rcx, 0x3c
    rcx = t9;

    // 0x141c153f7: mov rsi, rax
    rsi = v5098;

    // 0x141c153fa: shr rsi, 0x20
    rsi = t10;

    // 0x141c153fe: shr rsi, cl
    rsi = t11;

    // 0x141c15401: mov ebx, edi
    rbx = t12;

    // 0x141c15403: and bl, dl
    rbx = t13;

    // 0x141c15405: xor bl, dl
    rbx = t14;

    // 0x141c15407: xor rsi, rax
    rsi = t15;

    // 0x141c1540a: imul rsi, r14
    rsi = t16;

    // 0x141c15418: mov r14, r8
    r14 = v5089;

    // 0x141c1541b: mov r10, r8
    r10 = v5089;

    // 0x141c1541e: xor r14, rax
    r14 = t17;

    // 0x141c15421: imul r14, rax
    r14 = t18;

    // 0x141c15425: mov rcx, r14
    rcx = v5168;

    // 0x141c15428: shr rcx, 0x3c
    rcx = t19;

    // 0x141c1542c: mov rdx, r14
    rdx = v5168;

    // 0x141c1542f: shr rdx, 0x20
    rdx = t20;

    // 0x141c15433: shr rdx, cl
    rdx = t21;

    // 0x141c15436: xor rdx, r14
    rdx = t22;

    // 0x141c15439: imul rdx, rax
    rdx = t23;

    // 0x141c1543d: xor rdx, rsi
    rdx = t24;

    // 0x141c1544a: mov rax, r10
    rax = v5159;

    // 0x141c1544d: xor rax, r8
    rax = t25;

    // 0x141c15450: imul rax, r8
    rax = t26;

    // 0x141c15454: mov rcx, rax
    rcx = v5226;

    // 0x141c15457: shr rcx, 0x3c
    rcx = t27;

    // 0x141c1545b: mov r14, rax
    r14 = v5226;

    // 0x141c1545e: shr r14, 0x20
    r14 = t28;

    // 0x141c15462: shr r14, cl
    r14 = t29;

    // 0x141c1546f: xor rcx, rdx
    rcx = t30;

    // 0x141c15472: xor r14, rax
    r14 = t31;

    // 0x141c15475: imul r14, r8
    r14 = t32;

    // 0x141c15479: xor r14, rsi
    r14 = t33;

    // 0x141c15486: xor rdx, r14
    rdx = t34;

    // 0x141c15489: or rdx, rcx
    rdx = t35;

    // 0x141c15496: mov r8, r10
    r8 = v5159;

    // 0x141c15499: xor r8, rax
    r8 = t36;

    // 0x141c1549c: imul r8, rax
    r8 = t37;

    // 0x141c154a0: mov rcx, r8
    rcx = v5309;

    // 0x141c154a3: shr rcx, 0x3c
    rcx = t38;

    // 0x141c154a7: mov r14, r8
    r14 = v5309;

    // 0x141c154aa: shr r14, 0x20
    r14 = t39;

    // 0x141c154ae: shr r14, cl
    r14 = t40;

    // 0x141c154b1: xor r14, r8
    r14 = t41;

    // 0x141c154b4: imul r14, rax
    r14 = t42;

    // 0x141c154b8: xor r14, rsi
    r14 = t43;

    // 0x141c154c5: xor rsi, r14
    rsi = t44;

    // 0x141c154c8: mov rax, qword ptr [rbp - 0x20]
    rax = v4838;

    // 0x141c154db: mov r8, qword ptr [rbp - 0x50]
    r8 = v4756;

    // 0x141c1550e: xor bl, 1
    rbx = t45;

    // 0x141c15511: or rsi, rdx
    rsi = t46;

    // 0x141c15514: setne dl
    rdx = t47;

    // 0x141c15517: and dl, bl
    rdx = t48;

    // 0x141c15519: and dil, dl
    rdi = t49;

    // 0x141c1551c: xor dil, dl
    rdi = t50;

    // 0x141c1551f: movzx r10d, dil
    r10 = t51;

    // 0x141c15523: imul r10, qword ptr [rbp - 0x28]
    r10 = t52;

    // 0x141c15528: add r11, r10
    r11 = t53;

    // 0x141c15532: lea ebx, [r11 + r8]
    rbx = t54;

    // 0x141c15536: add ebx, 0xdd69325e
    rbx = t55;

    // 0x141c1553c: and r14d, ebx
    r14 = t56;

    // 0x141c1553f: imul r14d, ecx
    r14 = t57;

    // 0x141c15543: lea esi, [rax + r14]
    rsi = t58;

    // 0x141c15547: add esi, 0xa5ab3fc0
    rsi = t59;

    // 0x141c1554d: shr esi, 0x1f
    rsi = t60;

    // 0x141c15553: mov rax, qword ptr [rbp - 0x30]
    rax = v4778;

    // 0x141c15557: add rax, r13
    rax = v4820;

    // 0x141c1555a: add rax, r12
    rax = v5387;

    // 0x141c1555d: mov rcx, rax
    rcx = v5569;

    // 0x141c1556a: sub rax, rcx
    rax = v5579;

    // 0x141c1556d: add r15, qword ptr [rbp - 0xb0]
    r15 = v2918;

    // 0x141c15574: add r15, qword ptr [rbp - 0x38]
    r15 = v5589;

    // 0x141c15578: add r15, r13
    r15 = v5597;

    // 0x141c1557b: add r15, r12
    r15 = v5605;

    // 0x141c15593: add rcx, rax
    rcx = v5623;

    // 0x141c1559a: mov r12, qword ptr [rbp - 0x50]
    r12 = v4756;

    // 0x141c155a7: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3265;

    // 0x141c155ae: mov rdx, r14
    rdx = v5684;

    // 0x141c155b4: mov r8, qword ptr [rbp - 0x48]
    r8 = v2954;

    // 0x141c155b8: sub r8, rdx
    r8 = v5695;

    // 0x141c155bb: mov r11, qword ptr [rbp - 0x88]
    r11 = v4185;

    // 0x141c155c2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2820;

    // 0x141c155c6: or r11, rcx
    r11 = v5707;

    // 0x141c155c9: or r11, qword ptr [rbp - 0x78]
    r11 = v4354;

    // 0x141c155cd: or r11, qword ptr [rbp - 0x68]
    r11 = v3952;

    // 0x141c155d1: mov r9, qword ptr [rbp - 8]
    r9 = v2967;

    // 0x141c155d5: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3461;

    // 0x141c155dc: sub r9, r15
    r9 = v5730;

    // 0x141c155e3: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4807;

    // 0x141c155ea: or r11, rdi
    r11 = v5746;

    // 0x141c155ed: mov rax, r8
    rax = v5697;

    // 0x141c15616: mov r13, rcx
    r13 = v5783;

    // 0x141c15619: sub r13, rdx
    r13 = v5802;

    // 0x141c1561c: sub r13, rax
    r13 = v5804;

    // 0x141c1561f: or rsi, qword ptr [rbp - 0x20]
    rsi = v5369;

    // 0x141c15627: add r13, rax
    r13 = v5757;

    // 0x141c1562a: add r13, rdx
    r13 = v5688;

    // 0x141c15631: add r9, r15
    r9 = v5732;

    // 0x141c15634: mov r15, r12
    r15 = v5665;

    // 0x141c15648: and r13d, ebx
    r13 = t61;

    // 0x141c15655: imul rcx, r13
    rcx = t62;

    // 0x141c15659: sub rcx, r9
    rcx = v5895;

    // 0x141c15660: mov r12, rdi
    r12 = v5746;

    // 0x141c15663: sub r13, r9
    r13 = v5886;

    // 0x141c15666: add r9, rcx
    r9 = v5907;

    // 0x141c15669: sub r13, rcx
    r13 = v5913;

    // 0x141c15670: add r13, r9
    r13 = v5921;

    // 0x141c1567d: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t63;

    // 0x141c15685: mov rax, qword ptr [rbp - 0x10]
    rax = v2980;

    // 0x141c15689: sub rcx, rax
    rcx = t64;

    // 0x141c15696: add rdx, rcx
    rdx = t65;

    // 0x141c15699: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5044;

    // 0x141c156a0: add rdi, r10
    rdi = t66;

    // 0x141c156a7: sub rdi, rdx
    rdi = v5985;

    // 0x141c156ae: add rdi, rdx
    rdi = v5993;

    // 0x141c156b1: add rdi, rax
    rdi = v5955;

    // 0x141c156c5: mov rax, qword ptr [rbp - 0xe8]
    rax = v2993;

    // 0x141c156cc: sub rcx, rax
    rcx = t67;

    // 0x141c156d9: add rdx, rcx
    rdx = t68;

    // 0x141c156e0: mov rcx, rsi
    rcx = v5820;

    // 0x141c156e3: or rcx, r12
    rcx = v5911;

    // 0x141c156ea: add rcx, rax
    rcx = v6045;

    // 0x141c156f1: mov rax, qword ptr [rbp - 0x70]
    rax = v3006;

    // 0x141c156f5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3088;

    // 0x141c156fc: sub rax, rcx
    rax = v6108;

    // 0x141c156ff: mov rdx, rsi
    rdx = v5820;

    // 0x141c15702: or rdx, r11
    rdx = v5748;

    // 0x141c15709: add rax, rcx
    rax = v6110;

    // 0x141c15715: mov rax, r14
    rax = v5684;

    // 0x141c1571e: mov rbx, r14
    rbx = v5684;

    // 0x141c15763: or rax, r15
    rax = v6263;

    // 0x141c157b3: mov rsi, rax
    rsi = v6277;

    // 0x141c157b9: or rsi, rcx
    rsi = v6392;

    // 0x141c157bc: mov rax, qword ptr [rbp - 0x80]
    rax = v3021;

    // 0x141c157c0: sub rax, rsi
    rax = v6417;

    // 0x141c157c7: add rax, rsi
    rax = v6410;

    // 0x141c157d8: mov r14, qword ptr [rbp - 0x50]
    r14 = v4756;

    // 0x141c157e9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x141c15802: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3952;

    // 0x141c15806: or rbx, qword ptr [rbp - 0x60]
    rbx = v2820;

    // 0x141c1581c: sub r9, rbx
    r9 = v6492;

    // 0x141c1581f: add rdx, r9
    rdx = v6500;

    // 0x141c15825: add rsi, r9
    rsi = v6500;

    // 0x141c1582e: add rbx, rdi
    rbx = v6454;

    // 0x141c15839: sub rcx, rdx
    rcx = v6516;

    // 0x141c15841: sub rsi, rdx
    rsi = v6540;

    // 0x141c15844: sub rsi, rcx
    rsi = v6572;

    // 0x141c1584e: sub r8, rdx
    r8 = v6592;

    // 0x141c15851: sub r8, rcx
    r8 = v6600;

    // 0x141c15854: sub r8, rsi
    r8 = v6608;

    // 0x141c15864: add rbx, rdx
    rbx = v6548;

    // 0x141c15867: add rbx, rcx
    rbx = v6634;

    // 0x141c1586a: add rbx, rsi
    rbx = v6642;

    // 0x141c1587a: mov r12, qword ptr [rbp - 8]
    r12 = v5820;

    // 0x141c15882: add rax, rdi
    rax = v6660;

    // 0x141c15893: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2792;

    // 0x141c158b6: add rcx, qword ptr [rbp - 0x98]
    rcx = t69;

    // 0x141c158bd: add rcx, rdx
    rcx = t70;

    // 0x141c158ca: mov rdx, r14
    rdx = v6452;

    // 0x141c158d8: or rdi, qword ptr [rbp - 0xc0]
    rdi = v4450;

    // 0x141c158df: or rdi, r12
    rdi = v6747;

    // 0x141c158e2: imul rdi, rcx
    rdi = v6717;

    // 0x141c158f3: add r8, rdi
    r8 = t71;

    // 0x141c158fd: mov rax, r9
    rax = v6783;

    // 0x141c15900: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3047;

    // 0x141c15907: sub rax, rcx
    rax = v6791;

    // 0x141c1591b: add rdi, rcx
    rdi = v6793;

    // 0x141c1591e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3161;

    // 0x141c15928: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3088;

    // 0x141c1593e: mov rcx, rsi
    rcx = v6825;

    // 0x141c15945: mov rax, rdx
    rax = v6829;

    // 0x141c15970: or r15, r14
    r15 = v6942;

    // 0x141c159c6: or r15, rax
    r15 = v7093;

    // 0x141c159d3: mov r10, r15
    r10 = v7100;

    // 0x141c159d6: xor r10, rbx
    r10 = v7107;

    // 0x141c159dd: mov rcx, r10
    rcx = v7118;

    // 0x141c159e4: mov rax, r10
    rax = v7118;

    // 0x141c159fb: mov r12, r15
    r12 = v7100;

    // 0x141c159fe: xor r12, r14
    r12 = v7154;

    // 0x141c15a05: mov rcx, r12
    rcx = v7165;

    // 0x141c15a0c: mov r10, r12
    r10 = v7165;

    // 0x141c15a2e: mov r14, r15
    r14 = v7100;

    // 0x141c15a31: xor r14, rbx
    r14 = v7216;

    // 0x141c15a38: mov rcx, r14
    rcx = v7227;

    // 0x141c15a3f: mov r12, r14
    r12 = v7227;

    // 0x141c15a6d: or rax, rcx
    rax = v7258;

    // 0x141c15a7a: xor r15, rbx
    r15 = v7299;

    // 0x141c15a81: mov rcx, r15
    rcx = v7308;

    // 0x141c15a88: mov r14, r15
    r14 = v7308;

    // 0x141c15aac: or rcx, rax
    rcx = v7292;

    // 0x141c15aaf: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x141c15ab6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5646;

    // 0x141c15abe: mov rax, qword ptr [rbp - 0x30]
    rax = v5839;

    // 0x141c15acc: mov rax, qword ptr [rbp - 0x58]
    rax = v6017;

    // 0x141c15ad5: mov rax, qword ptr [rbp - 0x10]
    rax = v6089;

    // 0x141c15ade: mov rax, qword ptr [rbp - 0x70]
    rax = v6133;

    // 0x141c15aea: mov rax, qword ptr [rbp - 0x80]
    rax = v6431;

    // 0x141c15af6: mov rax, qword ptr [rbp - 0x18]
    rax = v6674;

    // 0x141c15b16: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3060;

    // 0x141c15b1d: mov rax, rdx
    rax = v7506;

    // 0x141c15b20: and rax, 0xffffffffffffff00
    rax = t72;

    // 0x141c15b26: or r10, rax
    r10 = v7510;

    // 0x141c15b29: sub rdx, r10
    rdx = t73;

    // 0x141c15b2c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5748;

    // 0x141c15b34: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5783;

    // 0x141c15b38: mov rax, rdi
    rax = v7538;

    // 0x141c15b3b: sub rax, r10
    rax = t74;

    // 0x141c15b3e: sub rax, rdx
    rax = v7542;

    // 0x141c15b41: mov r15, qword ptr [rbp - 8]
    r15 = v5820;

    // 0x141c15b49: add rax, rdx
    rax = v7534;

    // 0x141c15b4c: add rax, r10
    rax = v7517;

    // 0x141c15b57: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3073;

    // 0x141c15b5e: mov rax, qword ptr [rbp - 0x110]
    rax = v3366;

    // 0x141c15b65: sub rcx, rax
    rcx = v7591;

    // 0x141c15b6c: mov rdx, rdi
    rdx = v7538;

    // 0x141c15b6f: sub rdx, rax
    rdx = v7607;

    // 0x141c15b72: add rax, rcx
    rax = v7603;

    // 0x141c15b75: sub rdx, rcx
    rdx = v7609;

    // 0x141c15b7c: add rdx, rax
    rdx = v7617;

    // 0x141c15b91: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4185;

    // 0x141c15b9c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3019;

    // 0x141c15bb0: add rax, rcx
    rax = v7668;

    // 0x141c15bba: mov r11, qword ptr [rbp - 0x78]
    r11 = v4354;

    // 0x141c15bc2: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2918;

    // 0x141c15bcc: mov rdx, rcx
    rdx = v7700;

    // 0x141c15bcf: sub rdx, rax
    rdx = v7708;

    // 0x141c15be2: mov r14, qword ptr [rbp - 0x90]
    r14 = v4807;

    // 0x141c15bed: sub rcx, rax
    rcx = v7728;

    // 0x141c15bf0: sub rcx, rdi
    rcx = v7742;

    // 0x141c15c0e: mov r9, rsi
    r9 = v7658;

    // 0x141c15c11: add rcx, r8
    rcx = v7698;

    // 0x141c15c14: add rcx, rax
    rcx = v7776;

    // 0x141c15c17: add rcx, rdi
    rcx = v7784;

    // 0x141c15c2b: add rax, rdx
    rax = v7802;

    // 0x141c15c53: sub rax, rcx
    rax = v7833;

    // 0x141c15c72: add rax, rcx
    rax = v7879;

    // 0x141c15c75: add rax, rdx
    rax = v7881;

    // 0x141c15cb1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3952;

    // 0x141c15cd1: add rcx, rdx
    rcx = v7956;

    // 0x141c15cd9: sub rdx, rcx
    rdx = v7952;

    // 0x141c15ce6: add rsi, rdx
    rsi = v7978;

    // 0x141c15ced: sub rdx, rsi
    rdx = v7970;

    // 0x141c15cfa: add rdi, rdx
    rdi = v8000;

    // 0x141c15d01: sub rdx, rdi
    rdx = v7992;

    // 0x141c15d0e: add r8, rdx
    r8 = v8022;

    // 0x141c15d15: sub rdx, r8
    rdx = v8014;

    // 0x141c15d22: add r9, rdx
    r9 = v8044;

    // 0x141c15d29: add rax, r10
    rax = v7664;

    // 0x141c15d2c: add rax, rcx
    rax = v8058;

    // 0x141c15d2f: add rax, rsi
    rax = v8066;

    // 0x141c15d32: add rax, rdi
    rax = v8074;

    // 0x141c15d35: add rax, r8
    rax = v8082;

    // 0x141c15d38: add rax, r9
    rax = v8090;

    // 0x141c15d52: pop rbp
    rbp = v2057;

    // 0x14040314b: mov rsp, r12
    rsp = v7378;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7393;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5941;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7417;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7430;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7443;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7456;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7469;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6775;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6817;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7572;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7637;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8156;

    // 0x14014ff7b: mov rax, rcx
    rax = v8150;

    // 0x14014ff88: mov r10, rsi
    r10 = v8284;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8292;

    // 0x14014ff96: mov rcx, r10
    rcx = v8292;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8206;

    // 0x14014ffa3: xor rbx, r10
    rbx = v8314;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v8330;

    // 0x14014ffb1: or rax, r9
    rax = v8180;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v8379;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v8381;

    // 0x140150003: sub r9, rdx
    r9 = v8401;

    // 0x140150006: mov rdx, rax
    rdx = v8348;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t75;
    *(uint8_t*)0x7fff001fee4e = t76;
    *(uint8_t*)0x7fff001fee4d = t77;
    *(uint8_t*)0x7fff001fee4c = t78;
    *(uint8_t*)0x7fff001fee4b = t79;
    *(uint8_t*)0x7fff001fee4a = t80;
    *(uint8_t*)0x7fff001fee49 = t81;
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
    *(uint8_t*)0x7fff001fee77 = t82;
    *(uint8_t*)0x7fff001fee76 = t83;
    *(uint8_t*)0x7fff001fee75 = t84;
    *(uint8_t*)0x7fff001fee74 = t85;
    *(uint8_t*)0x7fff001fee73 = t86;
    *(uint8_t*)0x7fff001fee72 = t87;
    *(uint8_t*)0x7fff001fee71 = t88;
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
    *(uint8_t*)0x7fff001fee97 = t89;
    *(uint8_t*)0x7fff001fee96 = t90;
    *(uint8_t*)0x7fff001fee95 = t91;
    *(uint8_t*)0x7fff001fee94 = t92;
    *(uint8_t*)0x7fff001fee93 = t93;
    *(uint8_t*)0x7fff001fee92 = t94;
    *(uint8_t*)0x7fff001fee91 = t95;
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
    *(uint8_t*)0x7fff001feecf = t96;
    *(uint8_t*)0x7fff001feece = t97;
    *(uint8_t*)0x7fff001feecd = t98;
    *(uint8_t*)0x7fff001feecc = t99;
    *(uint8_t*)0x7fff001feecb = t100;
    *(uint8_t*)0x7fff001feeca = t101;
    *(uint8_t*)0x7fff001feec9 = t102;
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
    *(uint8_t*)0x7fff001fee27 = t103;
    *(uint8_t*)0x7fff001fee26 = t104;
    *(uint8_t*)0x7fff001fee25 = t105;
    *(uint8_t*)0x7fff001fee24 = t106;
    *(uint8_t*)0x7fff001fee23 = t107;
    *(uint8_t*)0x7fff001fee22 = t108;
    *(uint8_t*)0x7fff001fee21 = t109;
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
    *(uint8_t*)0x7fff001fef2f = t110;
    *(uint8_t*)0x7fff001fef2e = t111;
    *(uint8_t*)0x7fff001fef2d = t112;
    *(uint8_t*)0x7fff001fef2c = t113;
    *(uint8_t*)0x7fff001fef2b = t114;
    *(uint8_t*)0x7fff001fef2a = t115;
    *(uint8_t*)0x7fff001fef29 = t116;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t117;
    *(uint8_t*)0x7fff001fef3e = t118;
    *(uint8_t*)0x7fff001fef3d = t119;
    *(uint8_t*)0x7fff001fef3c = t120;
    *(uint8_t*)0x7fff001fef3b = t121;
    *(uint8_t*)0x7fff001fef3a = t122;
    *(uint8_t*)0x7fff001fef39 = t123;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t124;
    *(uint8_t*)0x7fff001fef46 = t125;
    *(uint8_t*)0x7fff001fef45 = t126;
    *(uint8_t*)0x7fff001fef44 = t127;
    *(uint8_t*)0x7fff001fef43 = t128;
    *(uint8_t*)0x7fff001fef42 = t129;
    *(uint8_t*)0x7fff001fef41 = t130;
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
    *(uint8_t*)0x7fff001fef67 = t131;
    *(uint8_t*)0x7fff001fef66 = t132;
    *(uint8_t*)0x7fff001fef65 = t133;
    *(uint8_t*)0x7fff001fef64 = t134;
    *(uint8_t*)0x7fff001fef63 = t135;
    *(uint8_t*)0x7fff001fef62 = t136;
    *(uint8_t*)0x7fff001fef61 = t137;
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
    *(uint8_t*)0x7fff001fef97 = t138;
    *(uint8_t*)0x7fff001fef96 = t139;
    *(uint8_t*)0x7fff001fef95 = t140;
    *(uint8_t*)0x7fff001fef94 = t141;
    *(uint8_t*)0x7fff001fef93 = t142;
    *(uint8_t*)0x7fff001fef92 = t143;
    *(uint8_t*)0x7fff001fef91 = t144;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t145;
    *(uint8_t*)0x7fff001fef9e = t146;
    *(uint8_t*)0x7fff001fef9d = t147;
    *(uint8_t*)0x7fff001fef9c = t148;
    *(uint8_t*)0x7fff001fef9b = t149;
    *(uint8_t*)0x7fff001fef9a = t150;
    *(uint8_t*)0x7fff001fef99 = t151;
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
    *(uint8_t*)0x7fff001fefb7 = t152;
    *(uint8_t*)0x7fff001fefb6 = t153;
    *(uint8_t*)0x7fff001fefb5 = t154;
    *(uint8_t*)0x7fff001fefb4 = t155;
    *(uint8_t*)0x7fff001fefb3 = t156;
    *(uint8_t*)0x7fff001fefb2 = t157;
    *(uint8_t*)0x7fff001fefb1 = t158;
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

    // 0x140463fc2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426888d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426888e7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c14c27: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c14c42: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x141c14c90: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xec8c4354a1935a90;

    // 0x141c14cb3: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0xc;
    *(uint8_t*)0x7fff001fed86 = 0x5a;
    *(uint8_t*)0x7fff001fed85 = 0xb4;
    *(uint8_t*)0x7fff001fed84 = 0xe7;
    *(uint8_t*)0x7fff001fed83 = 0x1a;
    *(uint8_t*)0x7fff001fed82 = 0xa4;
    *(uint8_t*)0x7fff001fed81 = 0x61;
    *(uint64_t*)0x7fff001fed80 = v2918;

    // 0x141c14cc1: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141c14ccd: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t159;
    *(uint8_t*)0x7fff001fedee = t160;
    *(uint8_t*)0x7fff001feded = t161;
    *(uint8_t*)0x7fff001fedec = t162;
    *(uint8_t*)0x7fff001fedeb = t163;
    *(uint8_t*)0x7fff001fedea = t164;
    *(uint8_t*)0x7fff001fede9 = t165;
    *(uint64_t*)0x7fff001fede8 = v2954;

    // 0x141c14cd6: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t166;
    *(uint8_t*)0x7fff001fee2e = t167;
    *(uint8_t*)0x7fff001fee2d = t168;
    *(uint8_t*)0x7fff001fee2c = t169;
    *(uint8_t*)0x7fff001fee2b = t170;
    *(uint8_t*)0x7fff001fee2a = t171;
    *(uint8_t*)0x7fff001fee29 = t172;
    *(uint64_t*)0x7fff001fee28 = v2967;

    // 0x141c14cdf: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2980;

    // 0x141c14ce8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t173;
    *(uint8_t*)0x7fff001fed4e = t174;
    *(uint8_t*)0x7fff001fed4d = t175;
    *(uint8_t*)0x7fff001fed4c = t176;
    *(uint8_t*)0x7fff001fed4b = t177;
    *(uint8_t*)0x7fff001fed4a = t178;
    *(uint8_t*)0x7fff001fed49 = t179;
    *(uint64_t*)0x7fff001fed48 = v2993;

    // 0x141c14cf7: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t180;
    *(uint8_t*)0x7fff001fedc6 = t181;
    *(uint8_t*)0x7fff001fedc5 = t182;
    *(uint8_t*)0x7fff001fedc4 = t183;
    *(uint8_t*)0x7fff001fedc3 = t184;
    *(uint8_t*)0x7fff001fedc2 = t185;
    *(uint8_t*)0x7fff001fedc1 = t186;
    *(uint64_t*)0x7fff001fedc0 = v3006;

    // 0x141c14d0b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t187;
    *(uint8_t*)0x7fff001fedb6 = t188;
    *(uint8_t*)0x7fff001fedb5 = t189;
    *(uint8_t*)0x7fff001fedb4 = t190;
    *(uint8_t*)0x7fff001fedb3 = t191;
    *(uint8_t*)0x7fff001fedb2 = t192;
    *(uint8_t*)0x7fff001fedb1 = t193;
    *(uint64_t*)0x7fff001fedb0 = v3021;

    // 0x141c14d17: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t194;
    *(uint8_t*)0x7fff001fed9e = t195;
    *(uint8_t*)0x7fff001fed9d = t196;
    *(uint8_t*)0x7fff001fed9c = t197;
    *(uint8_t*)0x7fff001fed9b = t198;
    *(uint8_t*)0x7fff001fed9a = t199;
    *(uint8_t*)0x7fff001fed99 = t200;
    *(uint64_t*)0x7fff001fed98 = v3034;

    // 0x141c14d26: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3047;

    // 0x141c14d35: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t201;
    *(uint8_t*)0x7fff001fed1e = t202;
    *(uint8_t*)0x7fff001fed1d = t203;
    *(uint8_t*)0x7fff001fed1c = t204;
    *(uint8_t*)0x7fff001fed1b = t205;
    *(uint8_t*)0x7fff001fed1a = t206;
    *(uint8_t*)0x7fff001fed19 = t207;
    *(uint64_t*)0x7fff001fed18 = v3060;

    // 0x141c14d44: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t208;
    *(uint8_t*)0x7fff001fed16 = t209;
    *(uint8_t*)0x7fff001fed15 = t210;
    *(uint8_t*)0x7fff001fed14 = t211;
    *(uint8_t*)0x7fff001fed13 = t212;
    *(uint8_t*)0x7fff001fed12 = t213;
    *(uint8_t*)0x7fff001fed11 = t214;
    *(uint64_t*)0x7fff001fed10 = v3073;

    // 0x141c14d9c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3161;

    // 0x141c14df2: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3265;

    // 0x141c14e23: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3019;

    // 0x141c14e42: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3366;

    // 0x141c14e71: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141c14e93: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3461;

    // 0x141c14ec1: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x141c14efc: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3581;

    // 0x141c14fb1: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3088;

    // 0x141c15026: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbd66b1c5fa698491;

    // 0x141c15033: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3952;

    // 0x141c150fc: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4185;

    // 0x141c15158: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb9ee8c91291c784f;

    // 0x141c1518d: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4354;

    // 0x141c1519b: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xaf;
    *(uint8_t*)0x7fff001fed3e = 0x6f;
    *(uint8_t*)0x7fff001fed3d = 0xd3;
    *(uint8_t*)0x7fff001fed3c = 0x88;
    *(uint8_t*)0x7fff001fed3b = 0x19;
    *(uint8_t*)0x7fff001fed3a = 0x7a;
    *(uint8_t*)0x7fff001fed39 = 0xc8;
    *(uint64_t*)0x7fff001fed38 = v4383;

    // 0x141c151c8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd09aaaa0cdc0655b;

    // 0x141c151cf: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4450;

    // 0x141c151e2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd09aaaa0cdc0655c;

    // 0x141c151ef: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141c152e6: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4765;

    // 0x141c152ed: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4778;

    // 0x141c15302: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4807;

    // 0x141c15317: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4838;

    // 0x141c1534a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x20;
    *(uint8_t*)0x7fff001fed56 = 0xac;
    *(uint8_t*)0x7fff001fed55 = 0x2e;
    *(uint8_t*)0x7fff001fed54 = 0xf8;
    *(uint8_t*)0x7fff001fed53 = 0xa2;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0x6a;
    *(uint64_t*)0x7fff001fed50 = v4902;

    // 0x141c15377: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xb8;
    *(uint8_t*)0x7fff001fede6 = 0x47;
    *(uint8_t*)0x7fff001fede5 = 0x1;
    *(uint8_t*)0x7fff001fede4 = 0xf1;
    *(uint8_t*)0x7fff001fede3 = 0xc8;
    *(uint8_t*)0x7fff001fede2 = 0x17;
    *(uint8_t*)0x7fff001fede1 = 0x80;
    *(uint64_t*)0x7fff001fede0 = v4756;

    // 0x141c15398: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t215;
    *(uint8_t*)0x7fff001fee0e = t216;
    *(uint8_t*)0x7fff001fee0d = t217;
    *(uint8_t*)0x7fff001fee0c = t218;
    *(uint8_t*)0x7fff001fee0b = t219;
    *(uint8_t*)0x7fff001fee0a = t220;
    *(uint8_t*)0x7fff001fee09 = t221;
    *(uint64_t*)0x7fff001fee08 = v4998;

    // 0x141c153ca: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5044;

    // 0x141c15401: mov ebx, edi
    *(bytes<0>*)<sym> = t222;

    // 0x141c154d3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5369;

    // 0x141c1551f: movzx r10d, dil
    *(bytes<0>*)<sym> = t223;
    *(bytes<0>*)<sym> = t224;

    // 0x141c1552b: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t225;
    *(uint8_t*)0x7fff001fed7e = t226;
    *(uint8_t*)0x7fff001fed7d = t227;
    *(uint8_t*)0x7fff001fed7c = t228;
    *(uint8_t*)0x7fff001fed7b = t229;
    *(uint8_t*)0x7fff001fed7a = t230;
    *(uint8_t*)0x7fff001fed79 = t231;
    *(uint64_t*)0x7fff001fed78 = v5488;

    // 0x141c15532: lea ebx, [r11 + r8]
    *(bytes<0>*)<sym> = t232;

    // 0x141c15536: add ebx, 0xdd69325e
    *(bytes<0>*)<sym> = t233;

    // 0x141c1553c: and r14d, ebx
    *(bytes<0>*)<sym> = t234;

    // 0x141c1553f: imul r14d, ecx
    *(bytes<0>*)<sym> = t235;

    // 0x141c15543: lea esi, [rax + r14]
    *(bytes<0>*)<sym> = t236;

    // 0x141c15547: add esi, 0xa5ab3fc0
    *(bytes<0>*)<sym> = t237;

    // 0x141c1554d: shr esi, 0x1f
    *(bytes<0>*)<sym> = t238;

    // 0x141c1558f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5552;

    // 0x141c15596: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x48;
    *(uint8_t*)0x7fff001fedfe = 0x53;
    *(uint8_t*)0x7fff001fedfd = 0xd4;
    *(uint8_t*)0x7fff001fedfc = 0xcc;
    *(uint8_t*)0x7fff001fedfb = 0x4f;
    *(uint8_t*)0x7fff001fedfa = 0x1c;
    *(uint8_t*)0x7fff001fedf9 = 0xa8;
    *(uint64_t*)0x7fff001fedf8 = v5646;

    // 0x141c155f4: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5748;

    // 0x141c15612: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x3f;
    *(uint8_t*)0x7fff001fedee = 0x34;
    *(uint8_t*)0x7fff001feded = 0x9f;
    *(uint8_t*)0x7fff001fedec = 0x6e;
    *(uint8_t*)0x7fff001fedeb = 0x61;
    *(uint8_t*)0x7fff001fedea = 0x39;
    *(uint8_t*)0x7fff001fede9 = 0xd;
    *(uint64_t*)0x7fff001fede8 = v5783;

    // 0x141c1562d: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5839;

    // 0x141c15648: and r13d, ebx
    *(bytes<0>*)<sym> = t239;

    // 0x141c156b4: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v6017;

    // 0x141c156dc: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5820;

    // 0x141c156ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
    *(uint64_t*)0x7fff001fee20 = v6089;

    // 0x141c1570c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6133;

    // 0x141c15737: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c15740: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x141c15772: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1577e: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1578b: test edi, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x141c15797: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x141c157ca: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6431;

    // 0x141c15885: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v6674;

    // 0x141c1594e: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c15957: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c15986: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1598d: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1599b: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c15aba: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x53;
    *(uint8_t*)0x7fff001fee45 = 0xd4;
    *(uint8_t*)0x7fff001fee44 = 0xcc;
    *(uint8_t*)0x7fff001fee43 = 0x4f;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0xa8;
    *(uint64_t*)0x7fff001fee40 = v7380;

    // 0x141c15ac2: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7393;

    // 0x141c15ac7: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5941;

    // 0x141c15ad0: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7417;

    // 0x141c15ad9: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t247;
    *(uint8_t*)0x7fff001fee96 = t248;
    *(uint8_t*)0x7fff001fee95 = t249;
    *(uint8_t*)0x7fff001fee94 = t250;
    *(uint8_t*)0x7fff001fee93 = t251;
    *(uint8_t*)0x7fff001fee92 = t252;
    *(uint8_t*)0x7fff001fee91 = t253;
    *(uint64_t*)0x7fff001fee90 = v7430;

    // 0x141c15ae2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7443;

    // 0x141c15aee: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7456;

    // 0x141c15afa: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7469;

    // 0x141c15b02: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v6775;

    // 0x141c15b0a: mov qword ptr [r12 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6817;

    // 0x141c15b4f: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v7572;

    // 0x141c15b7f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7637;

    // 0x141c15c2e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7814;

    // 0x141c15c78: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7889;

    // 0x141c15c8a: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7908;

    // 0x141c15c9f: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7923;

    // 0x14040314e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x140403153;

    // 0x14040315b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x14040315f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t268;
    *(uint8_t*)0x7fff001feff6 = t269;
    *(uint8_t*)0x7fff001feff5 = t270;
    *(uint8_t*)0x7fff001feff4 = t271;
    *(uint8_t*)0x7fff001feff3 = t272;
    *(uint8_t*)0x7fff001feff2 = t273;
    *(uint8_t*)0x7fff001feff1 = t274;
    *(uint64_t*)0x7fff001feff0 = v8162;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8170;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t275;
    *(uint8_t*)0x7fff001fefe6 = t276;
    *(uint8_t*)0x7fff001fefe5 = t277;
    *(uint8_t*)0x7fff001fefe4 = t278;
    *(uint8_t*)0x7fff001fefe3 = t279;
    *(uint8_t*)0x7fff001fefe2 = t280;
    *(uint8_t*)0x7fff001fefe1 = t281;
    *(uint64_t*)0x7fff001fefe0 = v8202;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t282;
    *(uint8_t*)0x7fff001fefde = t283;
    *(uint8_t*)0x7fff001fefdd = t284;
    *(uint8_t*)0x7fff001fefdc = t285;
    *(uint8_t*)0x7fff001fefdb = t286;
    *(uint8_t*)0x7fff001fefda = t287;
    *(uint8_t*)0x7fff001fefd9 = t288;
    *(uint64_t*)0x7fff001fefd8 = v8200;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25c6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
