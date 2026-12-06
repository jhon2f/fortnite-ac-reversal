# Devirtualized pseudocode — chain driver_1403e16ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e16ae` |
| seed | `0x7a5f38664a9796d4` |
| insns_emulated | `4000` |
| expected_insns | `5964` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141072921` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3552 |
| raw mem_writes | 2531 |
| stmts after lifting | 6083 |
| constant-only writes before fold | 4870 |
| constant-only writes after fold  | 4870 |
| byte-stores coalesced | 245 |
| stmts killed by DCE | 3194 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2
   rdx = 0xbce89f4
   r12 = 0xffffffffffffff
   r13 = 0xffff
   rsp = 0x7fff001fe980
   rip = 0x141072925
```

## CSE common sub-expressions

```
    t1 = (v3769 * v3419)
    t2 = (v3786 * v3788)
    t3 = (v3790 - v3805)
    t4 = (v3807 + v3771)
    t5 = (v4418 * v3788)
    t6 = (v4420 + v4424)
    t7 = (v4434 * v3419)
    t8 = (v4426 + v4436)
    t9 = (v4457 - v4450)
   t10 = (v4467 + v4459)
   t11 = (v4450 + v3815)
   t12 = (v4485 + v4477)
   t13 = (v4487 + v4506)
   t14 = (v4440 - v4522)
   t15 = (v4537 + v4529)
   t16 = (v4522 + v3815)
   t17 = (v4555 + v4547)
   t18 = (v4557 + v4565)
   t19 = (v5116 ^ v5112)
   t20 = (v5118 * v5112)
   t21 = (v5129 >> 0x3c)
   t22 = (v5138 >> 0x20)
   t23 = (v5140 >> (zext<64>(extract<7:0>(v5131)) & 0x3f))
   t24 = (v5147 ^ v5125)
   t25 = (v5162 * v5112)
   t26 = (v5175 ^ v5173)
   t27 = (v5179 * v5173)
   t28 = (v5190 >> 0x3c)
   t29 = (v5199 >> 0x20)
   t30 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t31 = (v5208 ^ v5186)
   t32 = (v5215 * v5173)
   t33 = (v5169 ^ v5222)
   t34 = (v5306 ^ v5299)
   t35 = concat(0xf6ddab7c80a22b, ((v5313 == 1) ? 0x1 : 0x0))
   t36 = (v5334 ^ v5332)
   t37 = (v5336 * v5332)
   t38 = (v5347 >> 0x3c)
   t39 = (v5356 >> 0x20)
   t40 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
   t41 = (v5365 ^ v5343)
   t42 = (v5372 * v5332)
   t43 = (v5379 ^ v5222)
   t44 = (v5390 ^ v5383)
   t45 = concat(0x4a90cd90390bb3, ((v5397 == 1) ? 0x1 : 0x0))
   t46 = (v5418 ^ v5416)
   t47 = (v5420 * v5416)
   t48 = (v5431 >> 0x3c)
   t49 = (v5440 >> 0x20)
   t50 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t51 = (v5449 ^ v5427)
   t52 = (v5464 * v5416)
   t53 = (v5471 ^ v5222)
   t54 = (v5482 ^ v5475)
   t55 = concat(extract<63:8>(v5475), ((v5489 == 1) ? 0x1 : 0x0))
   t56 = (v5510 ^ v5508)
   t57 = (v5512 * v5508)
   t58 = (v5523 >> 0x3c)
   t59 = (v5532 >> 0x20)
   t60 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t61 = (v5541 ^ v5519)
   t62 = (v5556 * v5508)
   t63 = (v5563 ^ v5222)
   t64 = (v5567 - v5271)
   t65 = (v5612 + v5604)
   t66 = zext<?>(v5626)
   t67 = concat(extract<63:8>(v5627), (((v5397 == 1) ? 0x1 : 0x0) & ((v5313 == 1) ? 0x1 : 0x0)))
   t68 = concat(extract<63:8>(v5627), ((((v5397 == 1) ? 0x1 : 0x0) & ((v5313 == 1) ? 0x1 : 0x0)) & ((v5489 == 1) ? 0x1 : 0x0)))
   t69 = zext<?>(v5644)
   t70 = (v19089 + v19053)
   t71 = (v19123 + v19121)
   t72 = (v19220 * v19222)
   t73 = (v19222 - v19212)
   t74 = (v19228 + v19236)
   t75 = (v19224 - v19212)
   t76 = (v19252 + v19236)
   t77 = (v19228 - v19272)
   t78 = (v19282 + v19274)
   t79 = (v19292 - v19212)
   t80 = (v19302 - v19268)
   t81 = (v19324 + v19236)
   t82 = (v19212 + v19272)
   t83 = (v19432 + v19424)
   t84 = extract<63:56>(v2048)
   t85 = extract<55:48>(v2048)
   t86 = extract<47:40>(v2048)
   t87 = extract<39:32>(v2048)
   t88 = extract<31:24>(v2048)
   t89 = extract<23:16>(v2048)
   t90 = extract<15:8>(v2048)
   t91 = extract<63:56>(v2050)
   t92 = extract<55:48>(v2050)
   t93 = extract<47:40>(v2050)
   t94 = extract<39:32>(v2050)
   t95 = extract<31:24>(v2050)
   t96 = extract<23:16>(v2050)
   t97 = extract<15:8>(v2050)
   t98 = extract<63:56>(v2054)
   t99 = extract<55:48>(v2054)
  t100 = extract<47:40>(v2054)
  t101 = extract<39:32>(v2054)
  t102 = extract<31:24>(v2054)
  t103 = extract<23:16>(v2054)
  t104 = extract<15:8>(v2054)
  t105 = extract<63:56>(v2058)
  t106 = extract<55:48>(v2058)
  t107 = extract<47:40>(v2058)
  t108 = extract<39:32>(v2058)
  t109 = extract<31:24>(v2058)
  t110 = extract<23:16>(v2058)
  t111 = extract<15:8>(v2058)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2053)
  t127 = extract<55:48>(v2053)
  t128 = extract<47:40>(v2053)
  t129 = extract<39:32>(v2053)
  t130 = extract<31:24>(v2053)
  t131 = extract<23:16>(v2053)
  t132 = extract<15:8>(v2053)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2057)
  t141 = extract<55:48>(v2057)
  t142 = extract<47:40>(v2057)
  t143 = extract<39:32>(v2057)
  t144 = extract<31:24>(v2057)
  t145 = extract<23:16>(v2057)
  t146 = extract<15:8>(v2057)
  t147 = extract<63:56>(v2403)
  t148 = extract<55:48>(v2403)
  t149 = extract<47:40>(v2403)
  t150 = extract<39:32>(v2403)
  t151 = extract<31:24>(v2403)
  t152 = extract<23:16>(v2403)
  t153 = extract<15:8>(v2403)
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2049)
  t162 = extract<55:48>(v2049)
  t163 = extract<47:40>(v2049)
  t164 = extract<39:32>(v2049)
  t165 = extract<31:24>(v2049)
  t166 = extract<23:16>(v2049)
  t167 = extract<15:8>(v2049)
  t168 = extract<63:56>(v3276)
  t169 = extract<55:48>(v3276)
  t170 = extract<47:40>(v3276)
  t171 = extract<39:32>(v3276)
  t172 = extract<31:24>(v3276)
  t173 = extract<23:16>(v3276)
  t174 = extract<15:8>(v3276)
  t175 = extract<63:56>(v3354)
  t176 = extract<55:48>(v3354)
  t177 = extract<47:40>(v3354)
  t178 = extract<39:32>(v3354)
  t179 = extract<31:24>(v3354)
  t180 = extract<23:16>(v3354)
  t181 = extract<15:8>(v3354)
  t182 = extract<63:56>(v3380)
  t183 = extract<55:48>(v3380)
  t184 = extract<47:40>(v3380)
  t185 = extract<39:32>(v3380)
  t186 = extract<31:24>(v3380)
  t187 = extract<23:16>(v3380)
  t188 = extract<15:8>(v3380)
  t189 = extract<63:56>(v3419)
  t190 = extract<55:48>(v3419)
  t191 = extract<47:40>(v3419)
  t192 = extract<39:32>(v3419)
  t193 = extract<31:24>(v3419)
  t194 = extract<23:16>(v3419)
  t195 = extract<15:8>(v3419)
  t196 = extract<63:56>(v3771)
  t197 = extract<55:48>(v3771)
  t198 = extract<47:40>(v3771)
  t199 = extract<39:32>(v3771)
  t200 = extract<31:24>(v3771)
  t201 = extract<23:16>(v3771)
  t202 = extract<15:8>(v3771)
  t203 = extract<63:56>(v3790)
  t204 = extract<55:48>(v3790)
  t205 = extract<47:40>(v3790)
  t206 = extract<39:32>(v3790)
  t207 = extract<31:24>(v3790)
  t208 = extract<23:16>(v3790)
  t209 = extract<15:8>(v3790)
  t210 = extract<63:56>(v5308)
  t211 = extract<55:48>(v5308)
  t212 = extract<47:40>(v5308)
  t213 = extract<39:32>(v5308)
  t214 = extract<31:24>(v5308)
  t215 = extract<23:16>(v5308)
  t216 = extract<15:8>(v5308)
  t217 = ((v5313 == 1) ? 0x1 : 0x0)
  t218 = extract<63:56>(v5392)
  t219 = extract<55:48>(v5392)
  t220 = extract<47:40>(v5392)
  t221 = extract<39:32>(v5392)
  t222 = extract<31:24>(v5392)
  t223 = extract<23:16>(v5392)
  t224 = extract<15:8>(v5392)
  t225 = ((v5397 == 1) ? 0x1 : 0x0)
  t226 = extract<63:56>(v5484)
  t227 = extract<55:48>(v5484)
  t228 = extract<47:40>(v5484)
  t229 = extract<39:32>(v5484)
  t230 = extract<31:24>(v5484)
  t231 = extract<23:16>(v5484)
  t232 = extract<15:8>(v5484)
  t233 = ((v5489 == 1) ? 0x1 : 0x0)
  t234 = extract<63:56>(v5567)
  t235 = extract<55:48>(v5567)
  t236 = extract<47:40>(v5567)
  t237 = extract<39:32>(v5567)
  t238 = extract<31:24>(v5567)
  t239 = extract<23:16>(v5567)
  t240 = extract<15:8>(v5567)
  t241 = extract<63:56>(v5585)
  t242 = extract<55:48>(v5585)
  t243 = extract<47:40>(v5585)
  t244 = extract<39:32>(v5585)
  t245 = extract<31:24>(v5585)
  t246 = extract<23:16>(v5585)
  t247 = extract<15:8>(v5585)
  t248 = extract<31:0>(v5410)
  t249 = ((((v5397 == 1) ? 0x1 : 0x0) & ((v5313 == 1) ? 0x1 : 0x0)) & ((v5489 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v5643)
  t251 = extract<63:56>(v19530)
  t252 = extract<55:48>(v19530)
  t253 = extract<47:40>(v19530)
  t254 = extract<39:32>(v19530)
  t255 = extract<31:24>(v19530)
  t256 = extract<23:16>(v19530)
  t257 = extract<15:8>(v19530)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14001292e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14106ed8a: mov rbp, rsp
    rbp = v2770;

    // 0x14106ed8d: sub rsp, 0x4b0
    rsp = 0x7fff001fe980;

    // 0x14106ed94: mov rdi, r12
    rdi = v2673;

    // 0x14106ed97: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14106ed9f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14106eda7: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14106edda: mov r10, rax
    r10 = v2796;

    // 0x14106eddd: mov rbx, rax
    rbx = v2796;

    // 0x14106ede0: xor r10, rdx
    r10 = v2821;

    // 0x14106ede7: mov rcx, r10
    rcx = v2834;

    // 0x14106edee: mov rax, r10
    rax = v2834;

    // 0x14106ee0c: mov r11, rbx
    r11 = v2825;

    // 0x14106ee0f: xor r11, r10
    r11 = v2882;

    // 0x14106ee16: mov rcx, r11
    rcx = v2893;

    // 0x14106ee1d: mov rdx, r11
    rdx = v2893;

    // 0x14106ee48: mov r11, rbx
    r11 = v2825;

    // 0x14106ee4b: mov r14, rbx
    r14 = v2825;

    // 0x14106ee55: xor r11, rax
    r11 = v2949;

    // 0x14106ee5c: mov rcx, r11
    rcx = v2973;

    // 0x14106ee63: mov rbx, r11
    rbx = v2973;

    // 0x14106ee8a: or rcx, r10
    rcx = v2942;

    // 0x14106ee9a: mov r11, r14
    r11 = v2953;

    // 0x14106ee9d: xor r11, r10
    r11 = v3056;

    // 0x14106eea4: mov rcx, r11
    rcx = v3067;

    // 0x14106eeab: mov rbx, r11
    rbx = v3067;

    // 0x14106eeda: imul r10, rcx
    r10 = v3124;

    // 0x14106eede: mov r14, rcx
    r14 = v3130;

    // 0x14106ef20: mov rdx, r15
    rdx = v2794;

    // 0x14106ef2a: add r8, r9
    r8 = v3224;

    // 0x14106ef47: mov r9, qword ptr [rdi]
    r9 = v2710;

    // 0x14106ef51: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x14106ef90: mov rax, qword ptr [rdi + 0x88]
    rax = v2058;

    // 0x14106ef9e: mov r15, qword ptr [rdi + 0xc0]
    r15 = v2390;

    // 0x14106efac: mov rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x14106efd6: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x14106f033: imul rbx, r14
    rbx = v3490;

    // 0x14106f04e: add r10, r11
    r10 = v3542;

    // 0x14106f09a: imul r10, r14
    r10 = v3628;

    // 0x14106f0af: add r8, r9
    r8 = v3658;

    // 0x14106f0f1: mov rcx, r13
    rcx = v2811;

    // 0x14106f10e: imul rcx, rax
    rcx = t1;

    // 0x14106f123: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3276;

    // 0x14106f127: imul r9, rdx
    r9 = t2;

    // 0x14106f139: sub r9, rax
    r9 = t3;

    // 0x14106f13c: add r9, rcx
    r9 = t4;

    // 0x14106f1a8: mov rbx, r12
    rbx = v3951;

    // 0x14106f1ab: xor rbx, r8
    rbx = v3958;

    // 0x14106f1b2: mov rcx, rbx
    rcx = v3969;

    // 0x14106f1b9: mov rax, rbx
    rax = v3969;

    // 0x14106f1d4: mov rbx, r12
    rbx = v3951;

    // 0x14106f1d7: xor rbx, r8
    rbx = v4009;

    // 0x14106f1de: mov rcx, rbx
    rcx = v4020;

    // 0x14106f1e5: mov r14, rbx
    r14 = v4020;

    // 0x14106f1f9: mov r15, rax
    r15 = v4005;

    // 0x14106f222: mov rbx, r12
    rbx = v3951;

    // 0x14106f22c: xor rbx, r8
    rbx = v4099;

    // 0x14106f233: mov rcx, rbx
    rcx = v4121;

    // 0x14106f23a: mov r14, rbx
    r14 = v4121;

    // 0x14106f27c: xor r12, r8
    r12 = v4209;

    // 0x14106f283: mov rcx, r12
    rcx = v4218;

    // 0x14106f28a: mov r14, r12
    r14 = v4218;

    // 0x14106f2be: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3222;

    // 0x14106f2e4: imul r10, rsi
    r10 = v3761;

    // 0x14106f2eb: mov r12, r8
    r12 = v4347;

    // 0x14106f2f8: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2798;

    // 0x14106f322: imul r11, rsi
    r11 = v4378;

    // 0x14106f326: mov rax, rsi
    rax = v4336;

    // 0x14106f336: imul rcx, rdx
    rcx = t5;

    // 0x14106f341: add rcx, rdx
    rcx = t6;

    // 0x14106f34e: imul rsi, qword ptr [rbp - 0x2f8]
    rsi = t7;

    // 0x14106f356: add rcx, rsi
    rcx = t8;

    // 0x14106f366: mov rsi, rcx
    rsi = v4440;

    // 0x14106f369: sub rsi, r10
    rsi = t9;

    // 0x14106f376: add r11, rsi
    r11 = t10;

    // 0x14106f379: add r10, r9
    r10 = t11;

    // 0x14106f386: add rdx, r10
    rdx = t12;

    // 0x14106f390: imul r11, rax
    r11 = v4469;

    // 0x14106f394: add rdx, r11
    rdx = t13;

    // 0x14106f397: mov rsi, rdx
    rsi = v4510;

    // 0x14106f3a7: sub rcx, r10
    rcx = t14;

    // 0x14106f3b4: add r11, rcx
    r11 = t15;

    // 0x14106f3b7: add r10, r9
    r10 = t16;

    // 0x14106f3c4: add rcx, r10
    rcx = t17;

    // 0x14106f3c7: imul r11, rax
    r11 = v4539;

    // 0x14106f3cb: add rcx, r11
    rcx = t18;

    // 0x14106f3ce: mov r9, rcx
    r9 = v4569;

    // 0x14106f3db: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3315;

    // 0x14106f3e2: mov rbx, rdx
    rbx = v4581;

    // 0x14106f3ec: mov rcx, rbx
    rcx = v4592;

    // 0x14106f3f3: mov r10, rbx
    r10 = v4592;

    // 0x14106f40a: mov r14, rdx
    r14 = v4581;

    // 0x14106f414: mov rcx, r14
    rcx = v4639;

    // 0x14106f41b: mov rax, r14
    rax = v4639;

    // 0x14106f43a: mov rbx, rdx
    rbx = v4581;

    // 0x14106f444: mov rcx, rbx
    rcx = v4694;

    // 0x14106f44b: mov r14, rbx
    r14 = v4694;

    // 0x14106f476: mov r14, rdx
    r14 = v4581;

    // 0x14106f480: mov rcx, r14
    rcx = v4761;

    // 0x14106f487: mov r15, r14
    r15 = v4761;

    // 0x14106f4a8: mov r13, qword ptr [rbp - 0x50]
    r13 = v3186;

    // 0x14106f4fa: mov rcx, rdx
    rcx = v4921;

    // 0x14106f508: mov r12, rdx
    r12 = v4921;

    // 0x14106f534: mov rdx, rax
    rdx = v4993;

    // 0x14106f548: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2825;

    // 0x14106f54f: xor rbx, r10
    rbx = v5013;

    // 0x14106f556: mov rcx, rbx
    rcx = v5024;

    // 0x14106f55d: mov rax, rbx
    rax = v5024;

    // 0x14106f57d: mov rcx, rax
    rcx = v5064;

    // 0x14106f580: sub rcx, r11
    rcx = v5086;

    // 0x14106f590: imul rax, qword ptr [rbp - 0xf0]
    rax = v5098;

    // 0x14106f598: mov rdi, rax
    rdi = v5106;

    // 0x14106f5a5: mov rax, qword ptr [rbp - 0xb0]
    rax = v3790;

    // 0x14106f5ac: mov rbx, rax
    rbx = v5114;

    // 0x14106f5af: xor rbx, rdx
    rbx = t19;

    // 0x14106f5b2: imul rbx, rdx
    rbx = t20;

    // 0x14106f5b6: mov rcx, rbx
    rcx = v5125;

    // 0x14106f5b9: shr rcx, 0x3c
    rcx = t21;

    // 0x14106f5bd: mov r10, rbx
    r10 = v5125;

    // 0x14106f5c0: shr r10, 0x20
    r10 = t22;

    // 0x14106f5c4: shr r10, cl
    r10 = t23;

    // 0x14106f5c7: add rdi, r11
    rdi = v5110;

    // 0x14106f5ca: xor r10, rbx
    r10 = t24;

    // 0x14106f5cd: imul r10, rdx
    r10 = t25;

    // 0x14106f5db: mov rbx, rax
    rbx = v5114;

    // 0x14106f5de: mov r14, rax
    r14 = v5114;

    // 0x14106f5e1: xor rbx, r11
    rbx = t26;

    // 0x14106f5e4: imul rbx, r11
    rbx = t27;

    // 0x14106f5e8: mov rcx, rbx
    rcx = v5186;

    // 0x14106f5eb: shr rcx, 0x3c
    rcx = t28;

    // 0x14106f5ef: mov rdx, rbx
    rdx = v5186;

    // 0x14106f5f2: shr rdx, 0x20
    rdx = t29;

    // 0x14106f5f6: shr rdx, cl
    rdx = t30;

    // 0x14106f5f9: xor rdx, rbx
    rdx = t31;

    // 0x14106f5fc: imul rdx, r11
    rdx = t32;

    // 0x14106f600: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2798;

    // 0x14106f627: mov r13, rdi
    r13 = v5154;

    // 0x14106f639: xor r10, rdx
    r10 = t33;

    // 0x14106f646: xor rax, r10
    rax = t34;

    // 0x14106f650: sete r15b
    r15 = t35;

    // 0x14106f662: mov r11, r14
    r11 = v5177;

    // 0x14106f665: xor r11, r10
    r11 = t36;

    // 0x14106f668: imul r11, r10
    r11 = t37;

    // 0x14106f66c: mov rcx, r11
    rcx = v5343;

    // 0x14106f66f: shr rcx, 0x3c
    rcx = t38;

    // 0x14106f673: mov rbx, r11
    rbx = v5343;

    // 0x14106f676: shr rbx, 0x20
    rbx = t39;

    // 0x14106f67a: shr rbx, cl
    rbx = t40;

    // 0x14106f67d: xor rbx, r11
    rbx = t41;

    // 0x14106f680: imul rbx, r10
    rbx = t42;

    // 0x14106f684: xor rbx, rdx
    rbx = t43;

    // 0x14106f691: xor rax, rbx
    rax = t44;

    // 0x14106f69b: sete r12b
    r12 = t45;

    // 0x14106f6ad: mov r11, r14
    r11 = v5177;

    // 0x14106f6b0: xor r11, r10
    r11 = t46;

    // 0x14106f6b3: imul r11, r10
    r11 = t47;

    // 0x14106f6b7: mov rcx, r11
    rcx = v5427;

    // 0x14106f6ba: shr rcx, 0x3c
    rcx = t48;

    // 0x14106f6be: mov rbx, r11
    rbx = v5427;

    // 0x14106f6c1: shr rbx, 0x20
    rbx = t49;

    // 0x14106f6c5: shr rbx, cl
    rbx = t50;

    // 0x14106f6cf: mov rax, qword ptr [rbp - 0x18]
    rax = v4819;

    // 0x14106f6d3: movdqu xmm2, xmmword ptr [rax + r9]
    zmm2 = 0x0;

    // 0x14106f6df: xor rbx, r11
    rbx = t51;

    // 0x14106f6e2: imul rbx, r10
    rbx = t52;

    // 0x14106f6e6: xor rbx, rdx
    rbx = t53;

    // 0x14106f6f3: xor rax, rbx
    rax = t54;

    // 0x14106f6fd: sete bl
    rbx = t55;

    // 0x14106f70d: mov r8, r14
    r8 = v5177;

    // 0x14106f710: xor r8, rdi
    r8 = t56;

    // 0x14106f713: imul r8, rdi
    r8 = t57;

    // 0x14106f717: mov rcx, r8
    rcx = v5519;

    // 0x14106f71a: shr rcx, 0x3c
    rcx = t58;

    // 0x14106f71e: mov rax, r8
    rax = v5519;

    // 0x14106f721: shr rax, 0x20
    rax = t59;

    // 0x14106f725: shr rax, cl
    rax = t60;

    // 0x14106f728: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4838;

    // 0x14106f72c: movdqu xmm3, xmmword ptr [rcx + r9]
    zmm3 = 0x0;

    // 0x14106f732: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4853;

    // 0x14106f73c: xor rax, r8
    rax = t61;

    // 0x14106f73f: imul rax, rdi
    rax = t62;

    // 0x14106f743: xor rax, rdx
    rax = t63;

    // 0x14106f74d: sub rax, r13
    rax = t64;

    // 0x14106f757: sub rax, rsi
    rax = v5585;

    // 0x14106f764: add rcx, rax
    rcx = t65;

    // 0x14106f767: pshufd xmm4, xmm2, 0xee
    zmm4 = 0x0;

    // 0x14106f76c: pshufd xmm5, xmm3, 0xee
    zmm5 = 0x0;

    // 0x14106f771: mov eax, r12d
    rax = t66;

    // 0x14106f774: and al, r15b
    rax = t67;

    // 0x14106f777: and al, bl
    rax = t68;

    // 0x14106f779: movzx eax, al
    rax = t69;

    // 0x14106f798: mov rdx, rax
    rdx = v5680;

    // 0x14106f7a8: mov r9, rax
    r9 = v5700;

    // 0x14106f7cd: mov r11, rax
    r11 = v5740;

    // 0x14106f7dc: mov r13, rdx
    r13 = v5684;

    // 0x14106f7e8: mov r14, r9
    r14 = v5704;

    // 0x14106f805: mov rdx, r11
    rdx = v5744;

    // 0x14106f842: mov rsi, r13
    rsi = v5771;

    // 0x14106f8a2: mov r10, rsi
    r10 = v5941;

    // 0x14106f8a5: mov rax, rsi
    rax = v5941;

    // 0x14106f8ac: mov r8, rdi
    r8 = v5722;

    // 0x14106f8d1: mov r9, r10
    r9 = v6104;

    // 0x14106f8d4: mov r13, r10
    r13 = v6104;

    // 0x14106f8db: mov rax, rdi
    rax = v5722;

    // 0x14106f91e: mov rcx, r13
    rcx = v6180;

    // 0x14106f925: mov r11, rdi
    r11 = v5722;

    // 0x14106f99b: mov rax, rdi
    rax = v5722;

    // 0x14106f9a7: mov r8, r13
    r8 = v6180;

    // 0x14106f9e7: mov rcx, rdi
    rcx = v5722;

    // 0x14106f9ee: mov r15, r13
    r15 = v6180;

    // 0x14106fb05: mov rax, rcx
    rax = v7147;

    // 0x14106fb08: mov rdi, rcx
    rdi = v7147;

    // 0x14106fb14: mov r12, r15
    r12 = v7160;

    // 0x14106fb23: mov rax, rcx
    rax = v7181;

    // 0x14106fb2a: or rsi, rax
    rsi = v7185;

    // 0x14106fb2d: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x14106fb32: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x14106fb3c: mov rax, r13
    rax = v7203;

    // 0x14106fb52: mov rdx, r14
    rdx = v7232;

    // 0x14106fb63: mov rax, r13
    rax = v7203;

    // 0x14106fb71: mov r11, rdi
    r11 = v7151;

    // 0x14106fb81: mov rdx, r14
    rdx = v7232;

    // 0x14106fb93: mov r10, r15
    r10 = v7160;

    // 0x14106fbd9: or rsi, rcx
    rsi = v7427;

    // 0x14106fbe3: mov rcx, r13
    rcx = v7203;

    // 0x14106fbf1: mov rcx, rdi
    rcx = v7151;

    // 0x14106fbf8: mov rdx, r14
    rdx = v7232;

    // 0x14106fc52: or rsi, rax
    rsi = v7616;

    // 0x14106fc55: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5704;

    // 0x14106fc59: mov rax, rdi
    rax = v7639;

    // 0x14106fc60: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5744;

    // 0x14106fc64: mov rcx, rbx
    rcx = v7650;

    // 0x14106fc74: mov rax, r15
    rax = v7671;

    // 0x14106fc88: or rsi, rax
    rsi = v7675;

    // 0x14106fc91: mov r10, rdi
    r10 = v7639;

    // 0x14106fc9e: mov r11, rbx
    r11 = v7650;

    // 0x14106fce3: or rsi, rcx
    rsi = v7814;

    // 0x14106fcef: mov r8, rdi
    r8 = v7639;

    // 0x14106fd41: or rsi, rax
    rsi = v7975;

    // 0x14106fd59: mov rax, rdx
    rax = v8026;

    // 0x14106fd6d: or rsi, rax
    rsi = v8030;

    // 0x14106fdc9: or rsi, rcx
    rsi = v8171;

    // 0x14106fe27: or rsi, rax
    rsi = v8322;

    // 0x14106fe39: mov rax, rdx
    rax = v8357;

    // 0x14106fe4d: or rsi, rax
    rsi = v8361;

    // 0x14106fe9d: or rsi, rdx
    rsi = v8483;

    // 0x14106fef4: or rsi, rax
    rsi = v8637;

    // 0x14106ff01: mov rdx, rsi
    rdx = v8653;

    // 0x14106ff04: mov rdi, rsi
    rdi = v8653;

    // 0x14106ff0e: xor rdx, rax
    rdx = v8660;

    // 0x14106ff15: mov rcx, rdx
    rcx = v8684;

    // 0x14106ff1c: mov r8, rdx
    r8 = v8684;

    // 0x14106ff30: xor rdi, rsi
    rdi = v8713;

    // 0x14106ff37: mov rcx, rdi
    rcx = v8722;

    // 0x14106ff3e: mov r10, rdi
    r10 = v8722;

    // 0x14106ff67: mov rax, r14
    rax = v7232;

    // 0x14106ff75: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7160;

    // 0x14106ff79: mov rsi, rdx
    rsi = v8822;

    // 0x14106ff80: mov rax, r13
    rax = v7203;

    // 0x14106ff8e: mov r9, qword ptr [rbp - 0x48]
    r9 = v7151;

    // 0x14106ff92: mov rcx, r9
    rcx = v8853;

    // 0x14106ffa1: mov rax, r14
    rax = v7232;

    // 0x14106ffa4: mov r11, r14
    r11 = v7232;

    // 0x14106ffb2: mov rax, rdx
    rax = v8822;

    // 0x14106ffb5: mov r10, rdx
    r10 = v8822;

    // 0x14106ffbc: mov rdx, r13
    rdx = v7203;

    // 0x14106ffca: mov rdx, r9
    rdx = v8853;

    // 0x14106ffcd: mov r14, r9
    r14 = v8853;

    // 0x14106ffff: mov rsi, r11
    rsi = v8889;

    // 0x14107000d: mov rsi, r10
    rsi = v8911;

    // 0x141070014: mov r9, r13
    r9 = v7203;

    // 0x141070022: mov r10, r14
    r10 = v8942;

    // 0x141070059: mov rax, r13
    rax = v7203;

    // 0x141070065: mov rdi, r11
    rdi = v8889;

    // 0x14107008a: mov rax, r13
    rax = v7203;

    // 0x141070096: mov rsi, r11
    rsi = v8889;

    // 0x1410700de: mov r10, r13
    r10 = v7203;

    // 0x141070128: mov r15, qword ptr [rbp - 0x10]
    r15 = v5744;

    // 0x14107012f: mov r14, qword ptr [rbp - 0x18]
    r14 = v5704;

    // 0x141070156: mov r11, qword ptr [rbp - 0x38]
    r11 = v5722;

    // 0x141070172: mov r12, qword ptr [rbp - 0x30]
    r12 = v6180;

    // 0x141070233: mov r8, qword ptr [rbp - 0x48]
    r8 = v7151;

    // 0x14107023d: mov r15, qword ptr [rbp - 0x28]
    r15 = v7160;

    // 0x141070269: mov r11, r8
    r11 = v9953;

    // 0x141070308: mov rdx, r15
    rdx = v9964;

    // 0x141070316: mov rax, rcx
    rax = v10328;

    // 0x141070319: mov rdi, rcx
    rdi = v10328;

    // 0x141070320: or r9, rax
    r9 = v10334;

    // 0x14107032f: mov r15, qword ptr [rbp - 0x20]
    r15 = v8889;

    // 0x14107036a: mov r10, rdx
    r10 = v10309;

    // 0x1410703ac: or r9, rsi
    r9 = v10536;

    // 0x14107041b: or r9, rax
    r9 = v10732;

    // 0x14107041e: mov r15, qword ptr [rbp - 0x10]
    r15 = v5744;

    // 0x141070433: mov rax, rsi
    rax = v10783;

    // 0x141070447: or r9, rax
    r9 = v10787;

    // 0x141070496: or r9, rsi
    r9 = v10919;

    // 0x1410704ee: or r9, rax
    r9 = v11085;

    // 0x1410704f1: mov r13, qword ptr [rbp - 0x38]
    r13 = v5722;

    // 0x1410704f5: mov rax, r13
    rax = v11108;

    // 0x1410704fc: mov r12, qword ptr [rbp - 0x30]
    r12 = v6180;

    // 0x141070500: mov rdx, r12
    rdx = v11119;

    // 0x14107050c: mov rax, rsi
    rax = v11138;

    // 0x141070520: or r9, rax
    r9 = v11142;

    // 0x141070528: mov rcx, r13
    rcx = v11108;

    // 0x14107052f: mov rax, r12
    rax = v11119;

    // 0x141070572: or r9, rsi
    r9 = v11274;

    // 0x141070579: mov rsi, r13
    rsi = v11108;

    // 0x141070580: mov r10, r12
    r10 = v11119;

    // 0x1410705ce: or r9, rax
    r9 = v11440;

    // 0x1410705e6: mov rax, r10
    rax = v11491;

    // 0x1410705fa: or r9, rax
    r9 = v11495;

    // 0x141070604: mov rcx, r14
    rcx = v9562;

    // 0x141070607: mov r8, r14
    r8 = v9562;

    // 0x141070613: mov rdx, r15
    rdx = v10755;

    // 0x141070657: or r9, rdi
    r9 = v11636;

    // 0x1410706b0: or r9, rax
    r9 = v11795;

    // 0x1410706bd: mov rdx, r9
    rdx = v11811;

    // 0x1410706c7: xor rdx, rax
    rdx = v11818;

    // 0x1410706ce: mov rcx, rdx
    rcx = v11840;

    // 0x1410706d5: mov rsi, rdx
    rsi = v11840;

    // 0x1410706f7: xor r9, rax
    r9 = v11891;

    // 0x1410706fe: mov rcx, r9
    rcx = v11900;

    // 0x141070705: mov rdi, r9
    rdi = v11900;

    // 0x14107070c: shr rdi, cl
    rdi = v11915;

    // 0x141070720: mov rsi, r13
    rsi = v11108;

    // 0x141070727: mov rcx, r12
    rcx = v11119;

    // 0x141070736: mov rdi, r13
    rdi = v11108;

    // 0x14107073d: mov rax, r12
    rax = v11119;

    // 0x1410707ab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8889;

    // 0x1410707ba: mov r15, qword ptr [rbp - 0x28]
    r15 = v7160;

    // 0x1410707c9: mov r13, qword ptr [rbp - 0x40]
    r13 = v7203;

    // 0x1410707d9: mov r8, qword ptr [rbp - 0x48]
    r8 = v7151;

    // 0x141070800: mov rax, rdi
    rax = v12232;

    // 0x141070803: mov r9, rdi
    r9 = v12232;

    // 0x141070811: mov rcx, r15
    rcx = v12250;

    // 0x14107081e: mov rax, r13
    rax = v12270;

    // 0x14107082c: mov rax, r8
    rax = v12288;

    // 0x141070872: mov rsi, r9
    rsi = v12350;

    // 0x141070880: mov r11, r15
    r11 = v12250;

    // 0x141070887: mov rsi, r13
    rsi = v12270;

    // 0x141070895: mov r14, r8
    r14 = v12288;

    // 0x1410708d8: mov rsi, qword ptr [rbp - 0x248]
    rsi = v7207;

    // 0x1410708df: mov rax, qword ptr [rbp - 0x198]
    rax = v7236;

    // 0x1410708fc: mov rax, rsi
    rax = v12695;

    // 0x141070916: mov r10, qword ptr [rbp - 0x240]
    r10 = v7264;

    // 0x141070920: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v7313;

    // 0x141070934: mov r9, rsi
    r9 = v12806;

    // 0x14107094b: mov rsi, r10
    rsi = v12786;

    // 0x14107099b: mov rcx, r8
    rcx = v12288;

    // 0x1410709a0: mov r13, r15
    r13 = v12250;

    // 0x1410709c6: mov r8, qword ptr [rbp - 0x40]
    r8 = v7203;

    // 0x1410709d8: mov rsi, rcx
    rsi = v12986;

    // 0x1410709e3: mov r14, qword ptr [rbp - 0x20]
    r14 = v8889;

    // 0x141070a9b: mov rax, rsi
    rax = v13068;

    // 0x141070aa2: mov rcx, r15
    rcx = v12250;

    // 0x141070ab0: mov rax, rdx
    rax = v13409;

    // 0x141070ab3: mov r9, rdx
    r9 = v13409;

    // 0x141070aba: or r12, rax
    r12 = v13415;

    // 0x141070ac2: mov rdi, rsi
    rdi = v13068;

    // 0x141070ace: mov rax, r15
    rax = v12250;

    // 0x141070b13: or r12, r10
    r12 = v13547;

    // 0x141070b1c: mov r10, rsi
    r10 = v13068;

    // 0x141070b23: mov r11, r15
    r11 = v12250;

    // 0x141070b6f: or r12, rax
    r12 = v13698;

    // 0x141070b72: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5744;

    // 0x141070b76: mov rax, rsi
    rax = v13721;

    // 0x141070b7d: mov r15, qword ptr [rbp - 0x18]
    r15 = v5704;

    // 0x141070b81: mov rdi, r15
    rdi = v13732;

    // 0x141070b90: mov rax, rcx
    rax = v13753;

    // 0x141070b93: mov r9, rcx
    r9 = v13753;

    // 0x141070ba7: or r12, rax
    r12 = v13759;

    // 0x141070baa: mov rcx, r15
    rcx = v13732;

    // 0x141070bb1: mov r14, qword ptr [rbp - 0x30]
    r14 = v6180;

    // 0x141070bc0: mov r8, qword ptr [rbp - 0x38]
    r8 = v5722;

    // 0x141070bc4: mov rcx, r8
    rcx = v13816;

    // 0x141070c15: or r12, r10
    r12 = v13920;

    // 0x141070c1d: mov r10, r8
    r10 = v13816;

    // 0x141070c6c: or r12, rax
    r12 = v14071;

    // 0x141070c6f: mov r9, r13
    r9 = v12990;

    // 0x141070c72: mov rax, r13
    rax = v12990;

    // 0x141070c79: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7151;

    // 0x141070c7d: mov r10, rsi
    r10 = v14105;

    // 0x141070c8a: mov rax, rdx
    rax = v14124;

    // 0x141070c9e: or r12, rax
    r12 = v14128;

    // 0x141070ca1: mov rax, r13
    rax = v12990;

    // 0x141070ca8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8889;

    // 0x141070cb3: mov r14, rdi
    r14 = v14160;

    // 0x141070cba: mov rax, qword ptr [rbp - 0x40]
    rax = v7203;

    // 0x141070cbe: mov r8, rax
    r8 = v14187;

    // 0x141070cd3: mov r11, rdi
    r11 = v14160;

    // 0x141070cd6: mov r8, rdi
    r8 = v14160;

    // 0x141070cdd: mov r13, rax
    r13 = v14187;

    // 0x141070ce5: mov rdi, rsi
    rdi = v14105;

    // 0x141070ce8: mov rbx, rax
    rbx = v14187;

    // 0x141070ceb: mov rsi, rax
    rsi = v14187;

    // 0x141070d35: or r12, r10
    r12 = v14344;

    // 0x141070d45: mov r10, r8
    r10 = v14226;

    // 0x141070d50: mov r10, rsi
    r10 = v14248;

    // 0x141070d53: mov r15, rsi
    r15 = v14248;

    // 0x141070da4: or r12, rax
    r12 = v14539;

    // 0x141070da7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5744;

    // 0x141070dab: mov rax, rdi
    rax = v14562;

    // 0x141070db2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5704;

    // 0x141070db6: mov rcx, rsi
    rcx = v14573;

    // 0x141070dc2: mov rax, rbx
    rax = v14592;

    // 0x141070dd6: or r12, rax
    r12 = v14596;

    // 0x141070dde: mov rdx, rdi
    rdx = v14562;

    // 0x141070de1: mov r8, rdi
    r8 = v14562;

    // 0x141070de8: mov rax, rsi
    rax = v14573;

    // 0x141070deb: mov rdi, rsi
    rdi = v14573;

    // 0x141070e2e: or r12, r15
    r12 = v14732;

    // 0x141070e34: mov r15, r8
    r15 = v14636;

    // 0x141070e3b: mov rcx, rdi
    rcx = v14647;

    // 0x141070e88: or r12, rax
    r12 = v14898;

    // 0x141070e95: mov rdx, r12
    rdx = v14914;

    // 0x141070e98: xor rdx, rax
    rdx = v14921;

    // 0x141070e9f: mov rcx, rdx
    rcx = v14932;

    // 0x141070ea6: mov rbx, rdx
    rbx = v14932;

    // 0x141070eba: mov r15, r12
    r15 = v14914;

    // 0x141070ebd: xor r15, rsi
    r15 = v14961;

    // 0x141070ec4: mov rcx, r15
    rcx = v14972;

    // 0x141070ecb: mov r13, r15
    r13 = v14972;

    // 0x141070eee: mov rcx, qword ptr [rbp - 0x120]
    rcx = v14191;

    // 0x141070efa: mov rdx, rcx
    rdx = v15053;

    // 0x141070f13: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v14250;

    // 0x141070f20: mov rdi, rsi
    rdi = v15100;

    // 0x141070f74: mov r15, qword ptr [rbp - 0x38]
    r15 = v5722;

    // 0x141070f78: mov rax, r15
    rax = v15272;

    // 0x141070f7f: mov r14, qword ptr [rbp - 0x30]
    r14 = v6180;

    // 0x141070f83: mov rdx, r14
    rdx = v15283;

    // 0x141070fa9: mov r9, r15
    r9 = v15272;

    // 0x141070fb0: mov rcx, r14
    rcx = v15283;

    // 0x141070ff6: mov rdx, r15
    rdx = v15272;

    // 0x141070ffd: mov r11, r14
    r11 = v15283;

    // 0x141071051: mov rdx, qword ptr [rbp - 0x228]
    rdx = v8804;

    // 0x141071058: mov rax, qword ptr [rbp - 0x1d8]
    rax = v8835;

    // 0x141071074: mov rcx, rdx
    rcx = v15619;

    // 0x14107107e: mov rdx, rcx
    rdx = v15668;

    // 0x141071099: mov rax, qword ptr [rbp - 0x220]
    rax = v8922;

    // 0x1410710a4: mov r9, rax
    r9 = v15721;

    // 0x1410710a7: mov rax, qword ptr [rbp - 0x208]
    rax = v8891;

    // 0x14107111b: mov rdx, r15
    rdx = v15272;

    // 0x141071120: mov rax, r14
    rax = v15283;

    // 0x1410711f4: mov rcx, rax
    rcx = v16221;

    // 0x1410711fb: or r8, rcx
    r8 = v16225;

    // 0x141071227: mov rax, qword ptr [rbp - 0x188]
    rax = v12390;

    // 0x141071232: mov r9, rax
    r9 = v16306;

    // 0x141071235: mov rax, qword ptr [rbp - 0x180]
    rax = v12352;

    // 0x141071251: or r8, rdi
    r8 = v16349;

    // 0x1410712af: or r8, rcx
    r8 = v16497;

    // 0x1410712b2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8889;

    // 0x1410712b8: mov rax, qword ptr [rbp - 0x40]
    rax = v7203;

    // 0x1410712c1: mov rdx, rdi
    rdx = v16525;

    // 0x1410712d5: or r8, rdx
    r8 = v16529;

    // 0x14107132f: or r8, r9
    r8 = v16667;

    // 0x141071388: or r8, rcx
    r8 = v16802;

    // 0x14107138b: mov r10, qword ptr [rbp - 0x10]
    r10 = v5744;

    // 0x14107138f: mov rcx, r10
    rcx = v16816;

    // 0x141071396: mov r11, qword ptr [rbp - 0x18]
    r11 = v5704;

    // 0x14107139a: mov rdx, r11
    rdx = v16827;

    // 0x1410713a9: mov rcx, r9
    rcx = v16848;

    // 0x1410713bd: or r8, rcx
    r8 = v16852;

    // 0x1410713c6: mov rdi, r10
    rdi = v16816;

    // 0x1410713d4: mov rcx, r11
    rcx = v16827;

    // 0x141071419: or r8, rsi
    r8 = v17002;

    // 0x14107146d: or r8, rcx
    r8 = v17149;

    // 0x141071482: mov rcx, rax
    rcx = v17175;

    // 0x141071496: or r8, rcx
    r8 = v17179;

    // 0x1410714ea: or r8, rdi
    r8 = v17312;

    // 0x141071546: or r8, rcx
    r8 = v17460;

    // 0x141071553: mov rsi, r8
    rsi = v17467;

    // 0x141071556: xor rsi, rdx
    rsi = v17474;

    // 0x14107155d: mov rcx, rsi
    rcx = v17485;

    // 0x141071564: mov rdi, rsi
    rdi = v17485;

    // 0x14107157b: mov r9, r8
    r9 = v17467;

    // 0x14107157e: xor r9, rsi
    r9 = v17521;

    // 0x141071585: mov rcx, r9
    rcx = v17532;

    // 0x14107158c: mov rax, r9
    rax = v17532;

    // 0x1410715b1: mov r9, rax
    r9 = v17595;

    // 0x1410715b4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5665;

    // 0x1410715bb: add rcx, qword ptr [rbp - 0x78]
    rcx = v5284;

    // 0x1410715c6: mov rax, qword ptr [rbp - 0xf8]
    rax = v5154;

    // 0x1410715cd: add rax, rcx
    rax = v17626;

    // 0x1410715d4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8784;

    // 0x1410715e8: mov r11, qword ptr [rbp - 0x110]
    r11 = v11811;

    // 0x1410715ef: mov rax, r11
    rax = v17659;

    // 0x1410715f2: xor rax, rsi
    rax = v17657;

    // 0x1410715f9: mov rcx, rax
    rcx = v17670;

    // 0x141071600: mov r13, rax
    r13 = v17670;

    // 0x14107162b: mov r9, qword ptr [rbp - 0x118]
    r9 = v11876;

    // 0x14107165b: mov rdx, r11
    rdx = v17659;

    // 0x14107165e: xor rdx, rax
    rdx = v17788;

    // 0x141071665: mov rcx, rdx
    rcx = v17799;

    // 0x14107166c: mov rsi, rdx
    rsi = v17799;

    // 0x1410716a6: mov rdx, r12
    rdx = v14914;

    // 0x1410716a9: xor rdx, rax
    rdx = v17882;

    // 0x1410716b0: mov rcx, rdx
    rcx = v17893;

    // 0x1410716b7: mov rsi, rdx
    rsi = v17893;

    // 0x1410716f2: mov rsi, r11
    rsi = v17659;

    // 0x1410716f5: xor rsi, rax
    rsi = v17980;

    // 0x1410716fc: mov rcx, rsi
    rcx = v17991;

    // 0x141071703: mov rdx, rsi
    rdx = v17991;

    // 0x14107170a: shr rdx, cl
    rdx = v18006;

    // 0x141071740: mov rdx, r12
    rdx = v14914;

    // 0x141071743: xor rdx, rax
    rdx = v18074;

    // 0x14107174a: mov rcx, rdx
    rcx = v18085;

    // 0x141071751: mov rsi, rdx
    rsi = v18085;

    // 0x141071791: xor r12, rax
    r12 = v18168;

    // 0x141071798: mov rcx, r12
    rcx = v18177;

    // 0x14107179f: mov rdx, r12
    rdx = v18177;

    // 0x1410717df: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v8653;

    // 0x1410717e6: mov rdx, r9
    rdx = v18262;

    // 0x1410717e9: xor rdx, rax
    rdx = v18260;

    // 0x1410717f0: mov rcx, rdx
    rcx = v18273;

    // 0x1410717f7: mov rsi, rdx
    rsi = v18273;

    // 0x141071808: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v8769;

    // 0x141071834: mov rsi, r8
    rsi = v17467;

    // 0x141071837: xor rsi, rax
    rsi = v18346;

    // 0x14107183e: mov rcx, rsi
    rcx = v18357;

    // 0x141071845: mov rbx, rsi
    rbx = v18357;

    // 0x141071885: mov rsi, r9
    rsi = v18262;

    // 0x141071888: xor rsi, rax
    rsi = v18440;

    // 0x14107188f: mov rcx, rsi
    rcx = v18451;

    // 0x141071896: mov rbx, rsi
    rbx = v18451;

    // 0x1410718d3: xor r9, rax
    r9 = v18534;

    // 0x1410718da: mov rcx, r9
    rcx = v18543;

    // 0x1410718e1: mov rsi, r9
    rsi = v18543;

    // 0x141071921: mov rsi, r8
    rsi = v17467;

    // 0x141071924: xor rsi, rax
    rsi = v18628;

    // 0x14107192b: mov rcx, rsi
    rcx = v18639;

    // 0x141071932: mov rbx, rsi
    rbx = v18639;

    // 0x14107196e: xor r8, rax
    r8 = v18724;

    // 0x141071975: mov rcx, r8
    rcx = v18733;

    // 0x14107197c: mov rsi, r8
    rsi = v18733;

    // 0x1410719a6: sete dil
    rdi = 0x1;

    // 0x1410719b4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3951;

    // 0x1410719bb: xor r8, rax
    r8 = v18809;

    // 0x1410719c2: mov rcx, r8
    rcx = v18820;

    // 0x1410719c9: mov rsi, r8
    rsi = v18820;

    // 0x1410719e1: mov rcx, rsi
    rcx = v18860;

    // 0x1410719e4: mov r8, rsi
    r8 = v18860;

    // 0x1410719f2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3186;

    // 0x141071a2f: mov r12, rax
    r12 = v18985;

    // 0x141071a36: sub rcx, r10
    rcx = v18882;

    // 0x141071a46: mov rbx, qword ptr [rbp - 0x278]
    rbx = v5647;

    // 0x141071a4f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4408;

    // 0x141071a58: mov r9, rcx
    r9 = v19033;

    // 0x141071a5f: mov rdx, r8
    rdx = v18869;

    // 0x141071a70: mov r14, rcx
    r14 = v19044;

    // 0x141071a7a: mov rcx, qword ptr [rbp - 0x388]
    rcx = v5585;

    // 0x141071a81: mov rsi, qword ptr [rbp - 0x88]
    rsi = v17607;

    // 0x141071a88: sub rcx, rsi
    rcx = v19085;

    // 0x141071a8b: add rcx, rdx
    rcx = t70;

    // 0x141071a8e: sub rcx, r10
    rcx = v19097;

    // 0x141071a91: sub rcx, rax
    rcx = v19105;

    // 0x141071a94: mov rdx, rcx
    rdx = v19113;

    // 0x141071aa1: add rcx, rdx
    rcx = t71;

    // 0x141071aa4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5154;

    // 0x141071ab2: add rdx, rsi
    rdx = v19135;

    // 0x141071ab5: add rdx, r10
    rdx = v19143;

    // 0x141071ab8: add rdx, rax
    rdx = v19151;

    // 0x141071abf: mov r15, r9
    r15 = v19040;

    // 0x141071ac6: add rdx, rcx
    rdx = v19159;

    // 0x141071af2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3276;

    // 0x141071af6: imul r9, rsi
    r9 = t72;

    // 0x141071afa: sub rsi, rax
    rsi = t73;

    // 0x141071b07: lea r11, [rsi + r8]
    r11 = t74;

    // 0x141071b13: sub r9, rax
    r9 = t75;

    // 0x141071b16: sub r9, r11
    r9 = v19244;

    // 0x141071b19: add r9, r8
    r9 = t76;

    // 0x141071b1c: imul r9, qword ptr [rbp - 0xf0]
    r9 = v19260;

    // 0x141071b24: lea rdx, [r11 + r9]
    rdx = v19268;

    // 0x141071b28: sub rsi, rdx
    rsi = t77;

    // 0x141071b35: add rcx, rsi
    rcx = t78;

    // 0x141071b38: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3790;

    // 0x141071b3f: sub rsi, rax
    rsi = t79;

    // 0x141071b42: sub rsi, r11
    rsi = v19294;

    // 0x141071b45: sub rsi, r9
    rsi = t80;

    // 0x141071b48: mov r9, rcx
    r9 = v19284;

    // 0x141071b53: sub rsi, r9
    rsi = v19310;

    // 0x141071b56: add rsi, r8
    rsi = t81;

    // 0x141071b59: add rax, rdx
    rax = t82;

    // 0x141071b5c: sub rcx, r9
    rcx = v19284;

    // 0x141071b5f: add rax, r9
    rax = v19340;

    // 0x141071b62: mov rdx, r12
    rdx = v18996;

    // 0x141071b65: or rdx, rbx
    rdx = v19027;

    // 0x141071b70: sub rcx, rdx
    rcx = v19348;

    // 0x141071b73: sub rsi, rdx
    rsi = v19332;

    // 0x141071b76: add rax, rdx
    rax = v19356;

    // 0x141071b7d: sub rsi, rcx
    rsi = v19396;

    // 0x141071b80: add rax, rcx
    rax = v19404;

    // 0x141071b8d: add rcx, rax
    rcx = t83;

    // 0x141071b90: mov r9, rcx
    r9 = v19434;

    // 0x141071bbc: mov r8, rax
    r8 = v19484;

    // 0x141071bbf: xor r8, r10
    r8 = v19486;

    // 0x141071bc6: mov rcx, r8
    rcx = v19497;

    // 0x141071bcd: mov rdx, r8
    rdx = v19497;

    // 0x141071bdb: add r9, rsi
    r9 = v19442;

    // 0x141071bf2: mov r9, rax
    r9 = v19484;

    // 0x141071bf5: xor r9, rsi
    r9 = v19556;

    // 0x141071bfc: mov rcx, r9
    rcx = v19567;

    // 0x141071c03: mov r8, r9
    r8 = v19567;

    // 0x141071c25: mov r11, rax
    r11 = v19484;

    // 0x141071c28: xor r11, r9
    r11 = v19618;

    // 0x141071c2f: mov rcx, r11
    rcx = v19629;

    // 0x141071c36: mov rsi, r11
    rsi = v19629;

    // 0x141071c61: xor rax, r8
    rax = v19685;

    // 0x141071c68: mov rcx, rax
    rcx = v19694;

    // 0x141071c6f: mov r9, rax
    r9 = v19694;

    // 0x141071c86: or rcx, rbx
    rcx = v19660;

    // 0x141071ca0: or rax, rcx
    rax = v19732;

    // 0x141071ca6: mov rcx, qword ptr [rbp - 0x368]
    rcx = v10906;

    // 0x141071cb6: mov rdx, qword ptr [rbp - 0x358]
    rdx = v11072;

    // 0x141071cd2: mov r9, rdx
    r9 = v19815;

    // 0x141071cd5: xor r9, r8
    r9 = v19817;

    // 0x141071cdc: mov rcx, r9
    rcx = v19828;

    // 0x141071ce3: mov rsi, r9
    rsi = v19828;

    // 0x141071cfa: mov rbx, rdx
    rbx = v19815;

    // 0x141071cfd: xor rbx, r11
    rbx = v19864;

    // 0x141071d04: mov rcx, rbx
    rcx = v19875;

    // 0x141071d0b: mov r9, rbx
    r9 = v19875;

    // 0x141071d2d: mov r11, rdx
    r11 = v19815;

    // 0x141071d30: xor r11, r8
    r11 = v19926;

    // 0x141071d37: mov rcx, r11
    rcx = v19937;

    // 0x141071d3e: mov rbx, r11
    rbx = v19937;

    // 0x141071d45: shr rbx, cl
    rbx = v19952;

    // 0x141071d6c: or r8, rcx
    r8 = v19968;

    // 0x141071d79: xor rdx, r9
    rdx = v20009;

    // 0x141071d80: mov rcx, rdx
    rcx = v20018;

    // 0x141071d87: mov r11, rdx
    r11 = v20018;

    // 0x141071dac: or rcx, r8
    rcx = v20002;

    // 0x141071dc6: mov rsi, qword ptr [rbp - 0x3b8]
    rsi = v6158;

    // 0x141071dcd: mov rax, rsi
    rax = v20117;

    // 0x141071dd0: xor rax, r8
    rax = v20115;

    // 0x141071dd7: mov rcx, rax
    rcx = v20128;

    // 0x141071dde: mov rdx, rax
    rdx = v20128;

    // 0x141071df5: mov r11, rsi
    r11 = v20117;

    // 0x141071df8: xor r11, r9
    r11 = v20164;

    // 0x141071dff: mov rcx, r11
    rcx = v20175;

    // 0x141071e06: mov rax, r11
    rax = v20175;

    // 0x141071e28: mov r9, rsi
    r9 = v20117;

    // 0x141071e2b: xor r9, r8
    r9 = v20226;

    // 0x141071e32: mov rcx, r9
    rcx = v20237;

    // 0x141071e39: mov r11, r9
    r11 = v20237;

    // 0x141071e67: or rdx, rcx
    rdx = v20268;

    // 0x141071e74: xor rsi, r8
    rsi = v20309;

    // 0x141071e7b: mov rcx, rsi
    rcx = v20318;

    // 0x141071e82: mov r9, rsi
    r9 = v20318;

    // 0x141071ea5: or rax, rdx
    rax = v20302;

    // 0x141071eab: mov r13d, 0xffff
    r13 = 0xffff;

    // 0x141071eba: mov rax, qword ptr [rbp - 0x378]
    rax = v11623;

    // 0x141071eca: mov rcx, qword ptr [rbp - 0x360]
    rcx = v11782;

    // 0x141071ee5: mov r9, rax
    r9 = v20454;

    // 0x141071ee8: xor r9, r8
    r9 = v20456;

    // 0x141071eef: mov rcx, r9
    rcx = v20467;

    // 0x141071ef6: mov rdx, r9
    rdx = v20467;

    // 0x141071f0a: mov rbx, rax
    rbx = v20454;

    // 0x141071f0d: xor rbx, r11
    rbx = v20496;

    // 0x141071f14: mov rcx, rbx
    rcx = v20507;

    // 0x141071f1b: mov r12, rbx
    r12 = v20507;

    // 0x141071f4d: mov r11, rax
    r11 = v20454;

    // 0x141071f50: xor r11, r8
    r11 = v20574;

    // 0x141071f57: mov rcx, r11
    rcx = v20585;

    // 0x141071f5e: mov rbx, r11
    rbx = v20585;

    // 0x141071f7f: or r8, r9
    r8 = v20567;

    // 0x141071f8c: xor rax, r9
    rax = v20648;

    // 0x141071f93: mov rcx, rax
    rcx = v20657;

    // 0x141071f9a: mov r11, rax
    r11 = v20657;

    // 0x141071fbd: or rax, r8
    rax = v20641;

    // 0x141071fc3: mov rax, qword ptr [rbp - 0x318]
    rax = v16989;

    // 0x141071fd3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17136;

    // 0x141071ff6: mov r9, rax
    r9 = v20785;

    // 0x141071ff9: xor r9, r8
    r9 = v20787;

    // 0x141072000: mov rcx, r9
    rcx = v20798;

    // 0x141072007: mov rdx, r9
    rdx = v20798;

    // 0x141072025: mov r9, rax
    r9 = v20785;

    // 0x141072028: xor r9, r8
    r9 = v20846;

    // 0x14107202f: mov rcx, r9
    rcx = v20857;

    // 0x141072036: mov r10, r9
    r10 = v20857;

    // 0x14107203d: shr r10, cl
    r10 = v20872;

    // 0x141072061: mov r10, rax
    r10 = v20785;

    // 0x141072064: xor r10, r9
    r10 = v20913;

    // 0x14107206b: mov rcx, r10
    rcx = v20924;

    // 0x141072072: mov r11, r10
    r11 = v20924;

    // 0x14107209d: xor rax, r10
    rax = v20980;

    // 0x1410720a4: mov rcx, rax
    rcx = v20989;

    // 0x1410720ab: mov r11, rax
    r11 = v20989;

    // 0x1410720b5: or r9, r8
    r9 = v20906;

    // 0x1410720d1: or rax, r9
    rax = v21018;

    // 0x1410720d7: mov rax, qword ptr [rbp - 0x330]
    rax = v14719;

    // 0x1410720e7: mov rcx, qword ptr [rbp - 0x328]
    rcx = v14885;

    // 0x141072104: mov r10, rax
    r10 = v21116;

    // 0x141072107: xor r10, r9
    r10 = v21118;

    // 0x14107210e: mov rcx, r10
    rcx = v21129;

    // 0x141072115: mov r8, r10
    r8 = v21129;

    // 0x141072137: mov r10, rax
    r10 = v21116;

    // 0x14107213a: xor r10, r9
    r10 = v21183;

    // 0x141072141: mov rcx, r10
    rcx = v21194;

    // 0x141072148: mov rdx, r10
    rdx = v21194;

    // 0x141072166: mov r11, rax
    r11 = v21116;

    // 0x141072169: xor r11, r10
    r11 = v21241;

    // 0x141072170: mov rcx, r11
    rcx = v21252;

    // 0x141072177: mov r9, r11
    r9 = v21252;

    // 0x1410721a2: xor rax, r8
    rax = v21308;

    // 0x1410721a9: mov rcx, rax
    rcx = v21317;

    // 0x1410721b0: mov r10, rax
    r10 = v21317;

    // 0x1410721c7: or rcx, rbx
    rcx = v21283;

    // 0x1410721e3: or rax, rcx
    rax = v21355;

    // 0x1410721e9: mov rsi, rdx
    rsi = v21403;

    // 0x1410721f0: mov rax, qword ptr [rbp - 0x128]
    rax = v7801;

    // 0x141072200: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v7962;

    // 0x14107221b: mov r9, rax
    r9 = v21458;

    // 0x14107221e: xor r9, r8
    r9 = v21460;

    // 0x141072225: mov rcx, r9
    rcx = v21471;

    // 0x14107222c: mov rdx, r9
    rdx = v21471;

    // 0x141072247: mov r10, rax
    r10 = v21458;

    // 0x14107224a: xor r10, r8
    r10 = v21511;

    // 0x141072251: mov rcx, r10
    rcx = v21522;

    // 0x141072258: mov r9, r10
    r9 = v21522;

    // 0x141072276: mov r11, rax
    r11 = v21458;

    // 0x141072279: xor r11, r10
    r11 = v21569;

    // 0x141072280: mov rcx, r11
    rcx = v21580;

    // 0x141072287: mov r8, r11
    r8 = v21580;

    // 0x1410722b2: xor rax, r9
    rax = v21636;

    // 0x1410722b9: mov rcx, rax
    rcx = v21645;

    // 0x1410722c0: mov r10, rax
    r10 = v21645;

    // 0x1410722d7: or rcx, rbx
    rcx = v21611;

    // 0x1410722fb: or rax, rcx
    rax = v21683;

    // 0x141072307: movabs rsi, 0xffffffffff
    rsi = 0xffffffffff;

    // 0x141072311: mov r9, r15
    r9 = v21165;

    // 0x141072314: and r9, rsi
    r9 = v21759;

    // 0x141072331: and r9, rcx
    r9 = v21803;

    // 0x141072337: mov rax, qword ptr [rbp - 0x348]
    rax = v13907;

    // 0x141072347: mov rcx, qword ptr [rbp - 0x340]
    rcx = v14058;

    // 0x141072362: mov rdx, rax
    rdx = v21859;

    // 0x141072365: xor rdx, r10
    rdx = v21861;

    // 0x14107236c: mov rcx, rdx
    rcx = v21872;

    // 0x141072373: mov r8, rdx
    r8 = v21872;

    // 0x14107238a: mov rbx, rax
    rbx = v21859;

    // 0x14107238d: xor rbx, r11
    rbx = v21908;

    // 0x141072394: mov rcx, rbx
    rcx = v21919;

    // 0x14107239b: mov rdx, rbx
    rdx = v21919;

    // 0x1410723bd: mov r11, rax
    r11 = v21859;

    // 0x1410723c0: xor r11, r10
    r11 = v21970;

    // 0x1410723c7: mov rcx, r11
    rcx = v21981;

    // 0x1410723ce: mov rbx, r11
    rbx = v21981;

    // 0x1410723fc: or r8, rcx
    r8 = v22012;

    // 0x141072409: xor rax, r10
    rax = v22053;

    // 0x141072410: mov rcx, rax
    rcx = v22062;

    // 0x141072417: mov r11, rax
    r11 = v22062;

    // 0x14107243a: or rax, r8
    rax = v22046;

    // 0x141072477: mov r11, rax
    r11 = v22198;

    // 0x14107247a: xor r11, r10
    r11 = v22200;

    // 0x141072481: mov rcx, r11
    rcx = v22211;

    // 0x141072488: mov r8, r11
    r8 = v22211;

    // 0x141072492: movabs r12, 0xffffffffffffff
    r12 = 0xffffffffffffff;

    // 0x14107249c: and r9, r12
    r9 = v22240;

    // 0x14107249f: or r9, rdx
    r9 = 0xffffffffffffffff;

    // 0x1410724b3: mov r11, rax
    r11 = v22198;

    // 0x1410724b6: xor r11, r10
    r11 = v22267;

    // 0x1410724bd: mov rcx, r11
    rcx = v22278;

    // 0x1410724c4: mov rdx, r11
    rdx = v22278;

    // 0x1410724e2: mov rbx, rax
    rbx = v22198;

    // 0x1410724e5: xor rbx, r11
    rbx = v22325;

    // 0x1410724ec: mov rcx, rbx
    rcx = v22336;

    // 0x1410724f3: mov r10, rbx
    r10 = v22336;

    // 0x14107251e: xor rax, r8
    rax = v22392;

    // 0x141072525: mov rcx, rax
    rcx = v22401;

    // 0x14107252c: mov r11, rax
    r11 = v22401;

    // 0x141072533: shr r11, cl
    r11 = v22416;

    // 0x141072543: or rcx, r14
    rcx = v22367;

    // 0x14107255f: or rax, rcx
    rax = v22439;

    // 0x141072597: mov r11, rax
    r11 = v22538;

    // 0x14107259a: xor r11, r10
    r11 = v22540;

    // 0x1410725a1: mov rcx, r11
    rcx = v22551;

    // 0x1410725a8: mov r8, r11
    r8 = v22551;

    // 0x1410725bc: mov r14, rax
    r14 = v22538;

    // 0x1410725bf: xor r14, rbx
    r14 = v22580;

    // 0x1410725c6: mov rcx, r14
    rcx = v22591;

    // 0x1410725cd: mov rdx, r14
    rdx = v22591;

    // 0x1410725ff: mov r11, rax
    r11 = v22538;

    // 0x141072602: xor r11, r8
    r11 = v22658;

    // 0x141072609: mov rcx, r11
    rcx = v22669;

    // 0x141072610: mov rbx, r11
    rbx = v22669;

    // 0x141072631: or r8, r10
    r8 = v22651;

    // 0x14107263e: xor rax, r10
    rax = v22732;

    // 0x141072645: mov rcx, rax
    rcx = v22741;

    // 0x14107264c: mov r11, rax
    r11 = v22741;

    // 0x141072675: or rax, r8
    rax = v22725;

    // 0x14107267b: mov rdx, rcx
    rdx = v22821;

    // 0x141072685: mov rax, qword ptr [rbp - 0x3c8]
    rax = v8470;

    // 0x141072695: mov rcx, qword ptr [rbp - 0x3c0]
    rcx = v8624;

    // 0x1410726b5: mov rbx, rax
    rbx = v22891;

    // 0x1410726b8: xor rbx, r11
    rbx = v22893;

    // 0x1410726bf: mov rcx, rbx
    rcx = v22904;

    // 0x1410726c6: mov r8, rbx
    r8 = v22904;

    // 0x1410726ec: mov rbx, rax
    rbx = v22891;

    // 0x1410726ef: xor rbx, r11
    rbx = v22960;

    // 0x1410726f6: mov rcx, rbx
    rcx = v22971;

    // 0x1410726fd: mov rdx, rbx
    rdx = v22971;

    // 0x14107271b: mov r14, rax
    r14 = v22891;

    // 0x14107271e: xor r14, rbx
    r14 = v23018;

    // 0x141072725: mov rcx, r14
    rcx = v23029;

    // 0x14107272c: mov r11, r14
    r11 = v23029;

    // 0x141072740: xor r15, r8
    r15 = 0x0;

    // 0x141072757: xor rax, r8
    rax = v23085;

    // 0x14107275e: mov rcx, rax
    rcx = v23094;

    // 0x141072765: mov rbx, rax
    rbx = v23094;

    // 0x14107277c: or rcx, r15
    rcx = v23060;

    // 0x141072798: or rax, rcx
    rax = v23132;

    // 0x1410727d2: mov r11, rax
    r11 = v23257;

    // 0x1410727d5: xor r11, r8
    r11 = v23259;

    // 0x1410727dc: mov rcx, r11
    rcx = v23270;

    // 0x1410727e3: mov rdx, r11
    rdx = v23270;

    // 0x141072801: mov r11, rax
    r11 = v23257;

    // 0x141072804: xor r11, r8
    r11 = v23317;

    // 0x14107280b: mov rcx, r11
    rcx = v23328;

    // 0x141072812: mov rbx, r11
    rbx = v23328;

    // 0x14107283d: mov rbx, rax
    rbx = v23257;

    // 0x141072840: xor rbx, r11
    rbx = v23384;

    // 0x141072847: mov rcx, rbx
    rcx = v23395;

    // 0x14107284e: mov r14, rbx
    r14 = v23395;

    // 0x141072879: xor rax, rbx
    rax = v23451;

    // 0x141072880: mov rcx, rax
    rcx = v23460;

    // 0x141072887: mov r14, rax
    r14 = v23460;

    // 0x141072891: or r11, r8
    r11 = v23377;

    // 0x1410728ab: or rax, r11
    rax = v23489;

    // 0x1410728ca: or r10d, eax
    r10 = 0xffffffff;

    // 0x1410728e9: movzx eax, al
    rax = 0x0;

    // 0x1410728ec: movabs r8, 0x9899d15b62ab5923
    r8 = 0x9899d15b62ab5923;

    // 0x1410728f6: mov r11, rax
    r11 = v23616;

    // 0x1410728f9: xor r11, r8
    r11 = v23618;

    // 0x1410728fc: imul r11, r8
    r11 = 0x2f3a27d0ffcb5ac9;

    // 0x141072900: mov rcx, r11
    rcx = v23629;

    // 0x141072903: shr rcx, 0x3c
    rcx = 0x2;

    // 0x141072907: mov rdx, r11
    rdx = v23629;

    // 0x14107290e: shr rdx, cl
    rdx = 0xbce89f4;

    // 0x141072911: movabs rbx, 0xdb889d27562eaead
    rbx = 0xdb889d27562eaead;

    // 0x14107291b: mov r14, rax
    r14 = v23616;

    // 0x14107291e: xor r14, rbx
    r14 = v23658;

    // 0x141072921: imul r14, rbx
    r14 = 0x374cd095795ba0e9;

    // 0x1403e16b6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1403e16bb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t84;
    *(uint8_t*)0x7fff001fee4e = t85;
    *(uint8_t*)0x7fff001fee4d = t86;
    *(uint8_t*)0x7fff001fee4c = t87;
    *(uint8_t*)0x7fff001fee4b = t88;
    *(uint8_t*)0x7fff001fee4a = t89;
    *(uint8_t*)0x7fff001fee49 = t90;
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
    *(uint8_t*)0x7fff001fee77 = t91;
    *(uint8_t*)0x7fff001fee76 = t92;
    *(uint8_t*)0x7fff001fee75 = t93;
    *(uint8_t*)0x7fff001fee74 = t94;
    *(uint8_t*)0x7fff001fee73 = t95;
    *(uint8_t*)0x7fff001fee72 = t96;
    *(uint8_t*)0x7fff001fee71 = t97;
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
    *(uint8_t*)0x7fff001fee97 = t98;
    *(uint8_t*)0x7fff001fee96 = t99;
    *(uint8_t*)0x7fff001fee95 = t100;
    *(uint8_t*)0x7fff001fee94 = t101;
    *(uint8_t*)0x7fff001fee93 = t102;
    *(uint8_t*)0x7fff001fee92 = t103;
    *(uint8_t*)0x7fff001fee91 = t104;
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
    *(uint8_t*)0x7fff001feecf = t105;
    *(uint8_t*)0x7fff001feece = t106;
    *(uint8_t*)0x7fff001feecd = t107;
    *(uint8_t*)0x7fff001feecc = t108;
    *(uint8_t*)0x7fff001feecb = t109;
    *(uint8_t*)0x7fff001feeca = t110;
    *(uint8_t*)0x7fff001feec9 = t111;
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
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001fef2f = t119;
    *(uint8_t*)0x7fff001fef2e = t120;
    *(uint8_t*)0x7fff001fef2d = t121;
    *(uint8_t*)0x7fff001fef2c = t122;
    *(uint8_t*)0x7fff001fef2b = t123;
    *(uint8_t*)0x7fff001fef2a = t124;
    *(uint8_t*)0x7fff001fef29 = t125;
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
    *(uint8_t*)0x7fff001fef3f = t126;
    *(uint8_t*)0x7fff001fef3e = t127;
    *(uint8_t*)0x7fff001fef3d = t128;
    *(uint8_t*)0x7fff001fef3c = t129;
    *(uint8_t*)0x7fff001fef3b = t130;
    *(uint8_t*)0x7fff001fef3a = t131;
    *(uint8_t*)0x7fff001fef39 = t132;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t133;
    *(uint8_t*)0x7fff001fef46 = t134;
    *(uint8_t*)0x7fff001fef45 = t135;
    *(uint8_t*)0x7fff001fef44 = t136;
    *(uint8_t*)0x7fff001fef43 = t137;
    *(uint8_t*)0x7fff001fef42 = t138;
    *(uint8_t*)0x7fff001fef41 = t139;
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
    *(uint8_t*)0x7fff001fef67 = t140;
    *(uint8_t*)0x7fff001fef66 = t141;
    *(uint8_t*)0x7fff001fef65 = t142;
    *(uint8_t*)0x7fff001fef64 = t143;
    *(uint8_t*)0x7fff001fef63 = t144;
    *(uint8_t*)0x7fff001fef62 = t145;
    *(uint8_t*)0x7fff001fef61 = t146;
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
    *(uint8_t*)0x7fff001fef97 = t147;
    *(uint8_t*)0x7fff001fef96 = t148;
    *(uint8_t*)0x7fff001fef95 = t149;
    *(uint8_t*)0x7fff001fef94 = t150;
    *(uint8_t*)0x7fff001fef93 = t151;
    *(uint8_t*)0x7fff001fef92 = t152;
    *(uint8_t*)0x7fff001fef91 = t153;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t154;
    *(uint8_t*)0x7fff001fef9e = t155;
    *(uint8_t*)0x7fff001fef9d = t156;
    *(uint8_t*)0x7fff001fef9c = t157;
    *(uint8_t*)0x7fff001fef9b = t158;
    *(uint8_t*)0x7fff001fef9a = t159;
    *(uint8_t*)0x7fff001fef99 = t160;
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
    *(uint8_t*)0x7fff001fefb7 = t161;
    *(uint8_t*)0x7fff001fefb6 = t162;
    *(uint8_t*)0x7fff001fefb5 = t163;
    *(uint8_t*)0x7fff001fefb4 = t164;
    *(uint8_t*)0x7fff001fefb3 = t165;
    *(uint8_t*)0x7fff001fefb2 = t166;
    *(uint8_t*)0x7fff001fefb1 = t167;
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

    // 0x1403e16c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14001293f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x13;
    *(uint8_t*)0x7fff001fee46 = 0xc5;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0xfd;
    *(uint8_t*)0x7fff001fee42 = 0xf9;
    *(uint8_t*)0x7fff001fee41 = 0x44;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140012950: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x2f;
    *(uint8_t*)0x7fff001fefde = 0xc;
    *(uint8_t*)0x7fff001fefdd = 0xa5;
    *(uint8_t*)0x7fff001fefdc = 0x93;
    *(uint8_t*)0x7fff001fefdb = 0x73;
    *(uint8_t*)0x7fff001fefda = 0x3a;
    *(uint8_t*)0x7fff001fefd9 = 0x6b;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14106ed89: push rbp
    *(uint8_t*)0x7fff001fee37 = t140;
    *(uint8_t*)0x7fff001fee36 = t141;
    *(uint8_t*)0x7fff001fee35 = t142;
    *(uint8_t*)0x7fff001fee34 = t143;
    *(uint8_t*)0x7fff001fee33 = t144;
    *(uint8_t*)0x7fff001fee32 = t145;
    *(uint8_t*)0x7fff001fee31 = t146;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14106ee4e: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2825;

    // 0x14106ee77: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2929;

    // 0x14106eec9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106eeed: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf6dd87544628258b;

    // 0x14106eef3: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x14106ef06: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf6dd87544628258c;

    // 0x14106ef4a: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = 0x13;
    *(uint8_t*)0x7fff001feb36 = 0xc5;
    *(uint8_t*)0x7fff001feb35 = 0x6a;
    *(uint8_t*)0x7fff001feb34 = 0x30;
    *(uint8_t*)0x7fff001feb33 = 0xfd;
    *(uint8_t*)0x7fff001feb32 = 0xf9;
    *(uint8_t*)0x7fff001feb31 = 0x44;
    *(uint64_t*)0x7fff001feb30 = v3263;

    // 0x14106ef55: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t168;
    *(uint8_t*)0x7fff001fedb6 = t169;
    *(uint8_t*)0x7fff001fedb5 = t170;
    *(uint8_t*)0x7fff001fedb4 = t171;
    *(uint8_t*)0x7fff001fedb3 = t172;
    *(uint8_t*)0x7fff001fedb2 = t173;
    *(uint8_t*)0x7fff001fedb1 = t174;
    *(uint64_t*)0x7fff001fedb0 = v3276;

    // 0x14106ef5d: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3289;

    // 0x14106ef68: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v3302;

    // 0x14106ef73: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3315;

    // 0x14106ef7e: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3328;

    // 0x14106ef89: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3341;

    // 0x14106ef97: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = t175;
    *(uint8_t*)0x7fff001fe9be = t176;
    *(uint8_t*)0x7fff001fe9bd = t177;
    *(uint8_t*)0x7fff001fe9bc = t178;
    *(uint8_t*)0x7fff001fe9bb = t179;
    *(uint8_t*)0x7fff001fe9ba = t180;
    *(uint8_t*)0x7fff001fe9b9 = t181;
    *(uint64_t*)0x7fff001fe9b8 = v3354;

    // 0x14106efa5: mov qword ptr [rbp - 0x498], r15
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x1;
    *(uint8_t*)0x7fff001fe99b = 0x40;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x3d;
    *(uint64_t*)0x7fff001fe998 = v3367;

    // 0x14106efb3: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t182;
    *(uint8_t*)0x7fff001febc6 = t183;
    *(uint8_t*)0x7fff001febc5 = t184;
    *(uint8_t*)0x7fff001febc4 = t185;
    *(uint8_t*)0x7fff001febc3 = t186;
    *(uint8_t*)0x7fff001febc2 = t187;
    *(uint8_t*)0x7fff001febc1 = t188;
    *(uint64_t*)0x7fff001febc0 = v3380;

    // 0x14106efc1: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3393;

    // 0x14106efcf: mov qword ptr [rbp - 0x470], rax
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v3406;

    // 0x14106efdd: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = t189;
    *(uint8_t*)0x7fff001feb3e = t190;
    *(uint8_t*)0x7fff001feb3d = t191;
    *(uint8_t*)0x7fff001feb3c = t192;
    *(uint8_t*)0x7fff001feb3b = t193;
    *(uint8_t*)0x7fff001feb3a = t194;
    *(uint8_t*)0x7fff001feb39 = t195;
    *(uint64_t*)0x7fff001feb38 = v3419;

    // 0x14106efeb: mov qword ptr [rbp - 0x490], r9
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v3432;

    // 0x14106eff9: mov qword ptr [rbp - 0x488], r9
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v3445;

    // 0x14106f00a: mov qword ptr [r9 + r8], r10
    *(uint64_t*)0x7fff001fe980 = v3255;

    // 0x14106f02c: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3141;

    // 0x14106f040: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3222;

    // 0x14106f075: mov dword ptr [r9 + r8], ebx
    *(uint32_t*)0x7fff001fe980 = 0x6;

    // 0x14106f0a7: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3186;

    // 0x14106f0bc: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2798;

    // 0x14106f0e0: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x1;
    *(uint8_t*)0x7fff001fe983 = 0x40;
    *(uint8_t*)0x7fff001fe982 = 0x24;
    *(uint8_t*)0x7fff001fe981 = 0x54;
    *(uint64_t*)0x7fff001fe980 = v3719;

    // 0x14106f112: mov qword ptr [rbp - 0x480], rcx
    *(uint8_t*)0x7fff001fe9b7 = t196;
    *(uint8_t*)0x7fff001fe9b6 = t197;
    *(uint8_t*)0x7fff001fe9b5 = t198;
    *(uint8_t*)0x7fff001fe9b4 = t199;
    *(uint8_t*)0x7fff001fe9b3 = t200;
    *(uint8_t*)0x7fff001fe9b2 = t201;
    *(uint8_t*)0x7fff001fe9b1 = t202;
    *(uint64_t*)0x7fff001fe9b0 = v3771;

    // 0x14106f12b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t203;
    *(uint8_t*)0x7fff001fed86 = t204;
    *(uint8_t*)0x7fff001fed85 = t205;
    *(uint8_t*)0x7fff001fed84 = t206;
    *(uint8_t*)0x7fff001fed83 = t207;
    *(uint8_t*)0x7fff001fed82 = t208;
    *(uint8_t*)0x7fff001fed81 = t209;
    *(uint64_t*)0x7fff001fed80 = v3790;

    // 0x14106f185: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f18d: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f208: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f20e: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x1;
    *(uint32_t*)0x7fff001feb48 = 0x1;

    // 0x14106f214: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14106f225: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v3951;

    // 0x14106f24e: mov qword ptr [rbp - 0x1b8], r15
    *(uint64_t*)0x7fff001fec78 = v4067;

    // 0x14106f261: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f268: mov dword ptr [rbp - 0x2ec], esi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x1;
    *(uint32_t*)0x7fff001feb44 = 0x1;

    // 0x14106f26e: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14106f2ae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f2b4: mov dword ptr [rbp - 0x2e4], eax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x1;
    *(uint32_t*)0x7fff001feb4c = 0x1;

    // 0x14106f2ba: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14106f389: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4408;

    // 0x14106f4b0: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4819;

    // 0x14106f4bc: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4838;

    // 0x14106f4c4: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4853;

    // 0x14106f4cb: mov qword ptr [rbp - 0x468], rax
    *(uint8_t*)0x7fff001fe9cf = 0x90;
    *(uint8_t*)0x7fff001fe9ce = 0x77;
    *(uint8_t*)0x7fff001fe9cd = 0x87;
    *(uint8_t*)0x7fff001fe9cc = 0x29;
    *(uint8_t*)0x7fff001fe9cb = 0x8;
    *(uint8_t*)0x7fff001fe9ca = 0xff;
    *(uint8_t*)0x7fff001fe9c9 = 0x1;
    *(uint64_t*)0x7fff001fe9c8 = v4868;

    // 0x14106f501: mov qword ptr [rbp - 0x458], rdi
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x7f;
    *(uint8_t*)0x7fff001fe9dc = 0xff;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x1f;
    *(uint8_t*)0x7fff001fe9d9 = 0xee;
    *(uint64_t*)0x7fff001fe9d8 = v2792;

    // 0x14106f526: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x13019e3eeb973aba;

    // 0x14106f537: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4993;

    // 0x14106f572: mov qword ptr [rbp - 0x460], rax
    *(uint8_t*)0x7fff001fe9d7 = 0x3c;
    *(uint8_t*)0x7fff001fe9d6 = 0xe9;
    *(uint8_t*)0x7fff001fe9d5 = 0xc1;
    *(uint8_t*)0x7fff001fe9d4 = 0xc7;
    *(uint8_t*)0x7fff001fe9d3 = 0xed;
    *(uint8_t*)0x7fff001fe9d2 = 0xce;
    *(uint8_t*)0x7fff001fe9d1 = 0xe3;
    *(uint64_t*)0x7fff001fe9d0 = v5064;

    // 0x14106f613: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5243;

    // 0x14106f62a: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v5154;

    // 0x14106f635: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5284;

    // 0x14106f649: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = t210;
    *(uint8_t*)0x7fff001fe9ee = t211;
    *(uint8_t*)0x7fff001fe9ed = t212;
    *(uint8_t*)0x7fff001fe9ec = t213;
    *(uint8_t*)0x7fff001fe9eb = t214;
    *(uint8_t*)0x7fff001fe9ea = t215;
    *(uint8_t*)0x7fff001fe9e9 = t216;
    *(uint64_t*)0x7fff001fe9e8 = v5308;

    // 0x14106f654: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t217;
    *(uint8_t*)0x7fff001fee2d = t217;

    // 0x14106f694: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = t218;
    *(uint8_t*)0x7fff001fe9f6 = t219;
    *(uint8_t*)0x7fff001fe9f5 = t220;
    *(uint8_t*)0x7fff001fe9f4 = t221;
    *(uint8_t*)0x7fff001fe9f3 = t222;
    *(uint8_t*)0x7fff001fe9f2 = t223;
    *(uint8_t*)0x7fff001fe9f1 = t224;
    *(uint64_t*)0x7fff001fe9f0 = v5392;

    // 0x14106f69f: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t225;
    *(uint8_t*)0x7fff001fee2c = t225;

    // 0x14106f6f6: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = t226;
    *(uint8_t*)0x7fff001fe9fe = t227;
    *(uint8_t*)0x7fff001fe9fd = t228;
    *(uint8_t*)0x7fff001fe9fc = t229;
    *(uint8_t*)0x7fff001fe9fb = t230;
    *(uint8_t*)0x7fff001fe9fa = t231;
    *(uint8_t*)0x7fff001fe9f9 = t232;
    *(uint64_t*)0x7fff001fe9f8 = v5484;

    // 0x14106f700: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t233;
    *(uint8_t*)0x7fff001fee2e = t233;

    // 0x14106f746: mov qword ptr [rbp - 0x450], rax
    *(uint8_t*)0x7fff001fe9e7 = t234;
    *(uint8_t*)0x7fff001fe9e6 = t235;
    *(uint8_t*)0x7fff001fe9e5 = t236;
    *(uint8_t*)0x7fff001fe9e4 = t237;
    *(uint8_t*)0x7fff001fe9e3 = t238;
    *(uint8_t*)0x7fff001fe9e2 = t239;
    *(uint8_t*)0x7fff001fe9e1 = t240;
    *(uint64_t*)0x7fff001fe9e0 = v5567;

    // 0x14106f750: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = t241;
    *(uint8_t*)0x7fff001feaae = t242;
    *(uint8_t*)0x7fff001feaad = t243;
    *(uint8_t*)0x7fff001feaac = t244;
    *(uint8_t*)0x7fff001feaab = t245;
    *(uint8_t*)0x7fff001feaaa = t246;
    *(uint8_t*)0x7fff001feaa9 = t247;
    *(uint64_t*)0x7fff001feaa8 = v5585;

    // 0x14106f771: mov eax, r12d
    *(bytes<0>*)<sym> = t248;

    // 0x14106f779: movzx eax, al
    *(bytes<0>*)<sym> = t249;
    *(bytes<0>*)<sym> = t250;

    // 0x14106f77f: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v5647;

    // 0x14106f78a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5665;

    // 0x14106f7bf: mov dword ptr [rbp - 0x250], ecx
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x14106f7eb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5704;

    // 0x14106f808: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5744;

    // 0x14106f810: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f81c: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f848: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x14106f864: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f875: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f881: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f8c8: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v6158;

    // 0x14106f8e2: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f8eb: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14106f8ee: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f904: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x14106f92f: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f93a: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f944: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f960: mov dword ptr [rbp - 0x2e0], eax
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x14106f9ae: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f9b9: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14106f9bd: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106f9d3: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x14106f9f5: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fa07: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fa0c: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fa23: mov dword ptr [rbp - 0x2d0], eax
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint8_t*)0x7fff001feb60 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x0;

    // 0x14106fa60: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v6180;

    // 0x14106fa6a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5722;

    // 0x14106fa71: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fa7a: mov dword ptr [rbp - 0x178], edx
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14106fa80: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fa95: mov dword ptr [rbp - 0x170], r10d
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x14106fabf: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fac7: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fad5: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106faee: mov dword ptr [rbp - 0x2c0], eax
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x14106fb43: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint64_t*)0x7fff001febe8 = v7207;

    // 0x14106fb59: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v7236;

    // 0x14106fb6a: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7264;

    // 0x14106fb74: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7151;

    // 0x14106fb88: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v7313;

    // 0x14106fb8f: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v7160;

    // 0x14106fb9d: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v7351;

    // 0x14106fba4: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fba9: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fbc1: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v7414;

    // 0x14106fbea: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint64_t*)0x7fff001febf8 = v7467;

    // 0x14106fbff: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7496;

    // 0x14106fc0a: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fc10: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fc1e: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fc3a: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v7603;

    // 0x14106fca5: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fcb0: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7749;

    // 0x14106fcb7: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fccb: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v7801;

    // 0x14106fcfa: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fd08: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fd14: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fd29: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v7962;

    // 0x14106fd8d: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v8095;

    // 0x14106fd94: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fd99: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fdb1: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v8158;

    // 0x14106fdde: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fdee: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fdf4: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fe0f: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v8309;

    // 0x14106fe56: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fe60: mov qword ptr [rbp - 0x3d0], rdx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v8412;

    // 0x14106fe67: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fe85: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v8470;

    // 0x14106feab: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106feb7: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fec1: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106fedc: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v8624;

    // 0x14106ff07: mov qword ptr [rbp - 0x1c8], rsi
    *(uint64_t*)0x7fff001fec68 = v8653;

    // 0x14106ff56: mov qword ptr [rbp - 0x1c0], r10
    *(uint64_t*)0x7fff001fec70 = v8769;

    // 0x14106ff60: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x64;
    *(uint8_t*)0x7fff001fed4e = 0x5f;
    *(uint8_t*)0x7fff001fed4d = 0x83;
    *(uint8_t*)0x7fff001fed4c = 0x77;
    *(uint8_t*)0x7fff001fed4b = 0xa7;
    *(uint8_t*)0x7fff001fed4a = 0x9b;
    *(uint8_t*)0x7fff001fed49 = 0xa2;
    *(uint64_t*)0x7fff001fed48 = v8784;

    // 0x14106ff6e: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8804;

    // 0x14106ff87: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v8835;

    // 0x14106ffab: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8891;

    // 0x14106ffc3: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8922;

    // 0x14106ffd8: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106ffde: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070006: mov qword ptr [rbp - 0x1e8], rsi
    *(uint64_t*)0x7fff001fec48 = v9043;

    // 0x14107001b: mov qword ptr [rbp - 0x1e0], r9
    *(uint64_t*)0x7fff001fec50 = v9072;

    // 0x141070029: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070032: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107003c: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070080: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9264;

    // 0x141070099: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v8889;

    // 0x1410700a1: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410700ac: mov dword ptr [rbp - 0x70], r8d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1410700b0: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410700c5: mov dword ptr [rbp - 0x6c], r10d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1410700e9: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410700fb: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070100: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070117: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141070160: mov dword ptr [rbp - 0x190], edx
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14107017c: mov dword ptr [rbp - 0x1b0], eax
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x141070188: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070192: mov dword ptr [rbp - 0x2b0], esi
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x141070198: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410701ac: mov dword ptr [rbp - 0x2ac], r10d
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x1410701cf: mov dword ptr [rbp - 0x1d0], r8d
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1410701e4: mov dword ptr [rbp - 0x1a8], r8d
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1410701f2: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410701f8: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070206: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107021f: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x141070275: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107027f: mov dword ptr [rbp - 0x2dc], edi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint32_t*)0x7fff001feb54 = 0x0;

    // 0x141070285: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070299: mov dword ptr [rbp - 0x2d8], esi
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x1410702c5: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410702cc: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410702d7: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410702ee: mov dword ptr [rbp - 0x2d4], eax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint32_t*)0x7fff001feb5c = 0x0;

    // 0x141070329: mov dword ptr [rbp - 0x1f8], eax
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x141070339: mov dword ptr [rbp - 0x1f0], eax
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x141070349: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7203;

    // 0x141070350: mov dword ptr [rbp - 0x218], eax
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x141070362: mov dword ptr [rbp - 0x210], ecx
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x141070370: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107037a: mov qword ptr [rbp - 0x408], rdi
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v10469;

    // 0x141070381: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070394: mov qword ptr [rbp - 0x400], rsi
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v10523;

    // 0x1410703b8: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1410703cb: mov dword ptr [rbp - 0x200], r8d
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1410703d6: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410703e5: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410703ec: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070403: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v10719;

    // 0x14107045f: mov qword ptr [rbp - 0x370], rsi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v10843;

    // 0x141070466: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107046d: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107047e: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v10906;

    // 0x1410704a9: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410704b8: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410704bf: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410704d6: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v11072;

    // 0x14107053a: mov qword ptr [rbp - 0x3b0], rsi
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v11198;

    // 0x141070541: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070547: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107055a: mov qword ptr [rbp - 0x3a0], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v11261;

    // 0x14107058d: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070594: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107059f: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410705b6: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v11427;

    // 0x14107061a: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070626: mov qword ptr [rbp - 0x380], r10
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v11571;

    // 0x14107062d: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107063f: mov qword ptr [rbp - 0x378], rdi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v11623;

    // 0x14107066a: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070673: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107067e: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070698: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v11782;

    // 0x1410706c0: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11811;

    // 0x1410706e6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xf;
    *(uint8_t*)0x7fff001fed1e = 0xcb;
    *(uint8_t*)0x7fff001fed1d = 0xac;
    *(uint8_t*)0x7fff001fed1c = 0xec;
    *(uint64_t*)0x7fff001fed18 = v11876;

    // 0x141070719: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xa6;
    *(uint8_t*)0x7fff001fed2e = 0xf2;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0x40;
    *(uint64_t*)0x7fff001fed28 = v11940;

    // 0x141070744: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107074d: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070771: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070782: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107078b: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410707b4: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1410707d3: mov dword ptr [rbp - 0x150], esi
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1410707f6: mov qword ptr [rbp - 0x398], rax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v12328;

    // 0x14107080a: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v12352;

    // 0x141070825: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v12390;

    // 0x141070837: mov dword ptr [rbp - 0x2cc], esi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint32_t*)0x7fff001feb64 = 0x0;

    // 0x14107083d: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070843: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070857: mov dword ptr [rbp - 0x2c8], r11d
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x0;

    // 0x141070879: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v12525;

    // 0x14107088e: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v12554;

    // 0x14107089c: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410708a2: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410708ac: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410708c4: mov dword ptr [rbp - 0x2c4], eax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x141070903: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107090b: mov dword ptr [rbp - 0x248], edx
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x141070911: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070937: mov dword ptr [rbp - 0x240], edi
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x141070959: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070961: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070969: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070987: mov dword ptr [rbp - 0x238], eax
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x1410709d0: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1410709fa: mov dword ptr [rbp - 0x2bc], edi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x141070a00: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070a07: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070a1c: mov dword ptr [rbp - 0x2b8], r10d
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x141070a3b: mov dword ptr [rbp - 0x140], r8d
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x141070a5b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070a6b: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070a70: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070a87: mov dword ptr [rbp - 0x2b4], eax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x141070ad5: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070adf: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13480;

    // 0x141070ae6: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070afb: mov qword ptr [rbp - 0x3e8], r10
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v13534;

    // 0x141070b2a: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070b30: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070b3e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070b57: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v13685;

    // 0x141070bd8: mov qword ptr [rbp - 0x350], r9
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v13844;

    // 0x141070bdf: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070be5: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070bfd: mov qword ptr [rbp - 0x348], r10
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v13907;

    // 0x141070c29: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070c2e: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070c39: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070c54: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v14058;

    // 0x141070cc5: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14191;

    // 0x141070cf2: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v14250;

    // 0x141070cf9: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070d02: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v14277;

    // 0x141070d09: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070d1d: mov qword ptr [rbp - 0x3f0], r10
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v14331;

    // 0x141070d4c: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14398;

    // 0x141070d61: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070d69: cmp r13b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070d71: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070d8c: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v14526;

    // 0x141070df5: mov qword ptr [rbp - 0x338], rbx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v14656;

    // 0x141070dfc: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070e02: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070e16: mov qword ptr [rbp - 0x330], r15
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v14719;

    // 0x141070e42: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070e52: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070e59: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070e70: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v14885;

    // 0x141070f03: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070f0d: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070f3a: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070f4c: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070f57: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070f9f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15328;

    // 0x141070fb7: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070fc1: mov dword ptr [rbp - 0x120], esi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x141070fc7: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141070fe6: mov dword ptr [rbp - 0x2a4], edx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x14107100c: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071013: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071021: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071045: mov dword ptr [rbp - 0x2a0], ecx
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x14107107c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071086: mov dword ptr [rbp - 0x228], eax
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x14107108c: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410710b8: mov dword ptr [rbp - 0x220], edi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1410710ce: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410710d5: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410710e3: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107110f: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x14107114b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071154: mov dword ptr [rbp - 0x294], esi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x14107115a: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071181: mov dword ptr [rbp - 0x290], r9d
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x141071194: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410711a6: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410711ac: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410711cf: mov dword ptr [rbp - 0x28c], ecx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x141071205: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107120e: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v16267;

    // 0x141071215: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071246: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16336;

    // 0x14107125e: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071265: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071273: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410712a4: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v16484;

    // 0x1410712ee: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16580;

    // 0x1410712f5: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410712fc: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071324: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v16654;

    // 0x14107133b: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071341: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107134f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107137d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v16789;

    // 0x1410713df: mov qword ptr [rbp - 0x320], r9
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v16917;

    // 0x1410713e6: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410713ec: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107140e: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v16989;

    // 0x14107142a: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071431: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107143c: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071465: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v17136;

    // 0x1410714a0: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410714a9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17230;

    // 0x1410714b0: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410714df: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17299;

    // 0x1410714f1: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141071502: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107150b: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107153b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17447;

    // 0x1410715bf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17607;

    // 0x1410715d0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17628;

    // 0x141071621: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x4;
    *(uint8_t*)0x7fff001fed9e = 0x2e;
    *(uint8_t*)0x7fff001fed9d = 0x84;
    *(uint8_t*)0x7fff001fed9c = 0x71;
    *(uint8_t*)0x7fff001fed9b = 0xd8;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0x57;
    *(uint64_t*)0x7fff001fed98 = v17720;

    // 0x141071644: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v17761;

    // 0x14107164e: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x14107168f: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v17855;

    // 0x141071699: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1410716da: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v17949;

    // 0x1410716e4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17967;

    // 0x141071727: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v18047;

    // 0x141071732: mov dword ptr [rbp - 0x54], r13d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x141071775: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v18141;

    // 0x141071780: mov dword ptr [rbp - 0x108], r15d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1410717c3: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18233;

    // 0x1410717ce: mov dword ptr [rbp - 0x110], r14d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x14107181f: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v18324;

    // 0x141071869: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v18413;

    // 0x141071874: mov dword ptr [rbp - 0x118], r11d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x1410718b9: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18507;

    // 0x1410718c3: mov dword ptr [rbp - 0x29c], edx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x1;
    *(uint32_t*)0x7fff001feb94 = 0x1;

    // 0x141071904: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18599;

    // 0x141071911: mov dword ptr [rbp - 0x298], ecx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x1;
    *(uint32_t*)0x7fff001feb98 = 0x1;

    // 0x141071955: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v18695;

    // 0x141071961: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x14107199f: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v18789;

    // 0x1410719e7: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0xc5;
    *(uint8_t*)0x7fff001fec86 = 0x3e;
    *(uint8_t*)0x7fff001fec85 = 0xfc;
    *(uint8_t*)0x7fff001fec84 = 0xc9;
    *(uint8_t*)0x7fff001fec83 = 0x10;
    *(uint8_t*)0x7fff001fec82 = 0x7b;
    *(uint8_t*)0x7fff001fec81 = 0xa3;
    *(uint64_t*)0x7fff001fec80 = v18860;

    // 0x1410719fd: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141071a32: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18985;

    // 0x141071a65: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x8a;
    *(uint8_t*)0x7fff001fec7e = 0x7d;
    *(uint8_t*)0x7fff001fec7d = 0xf9;
    *(uint8_t*)0x7fff001fec7c = 0x92;
    *(uint8_t*)0x7fff001fec7b = 0x20;
    *(uint8_t*)0x7fff001fec7a = 0xf7;
    *(uint8_t*)0x7fff001fec79 = 0x46;
    *(uint64_t*)0x7fff001fec78 = v19053;

    // 0x141071a73: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19044;

    // 0x141071ac2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19040;

    // 0x141071ac9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x60;
    *(uint8_t*)0x7fff001fed3e = 0x30;
    *(uint8_t*)0x7fff001fed3d = 0x4d;
    *(uint8_t*)0x7fff001fed3c = 0x3a;
    *(uint8_t*)0x7fff001fed3b = 0xb2;
    *(uint8_t*)0x7fff001fed3a = 0x58;
    *(uint8_t*)0x7fff001fed39 = 0x83;
    *(uint64_t*)0x7fff001fed38 = v19184;

    // 0x141071b68: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19366;

    // 0x141071bde: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t251;
    *(uint8_t*)0x7fff001fed5e = t252;
    *(uint8_t*)0x7fff001fed5d = t253;
    *(uint8_t*)0x7fff001fed5c = t254;
    *(uint8_t*)0x7fff001fed5b = t255;
    *(uint8_t*)0x7fff001fed5a = t256;
    *(uint8_t*)0x7fff001fed59 = t257;
    *(uint64_t*)0x7fff001fed58 = v19530;

    // 0x1410721ec: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21403;

    // 0x141072304: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x14107231a: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v21770;

    // 0x141072440: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x1;

    // 0x141072568: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x14107267e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v22821;

    // 0x14107279e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23180;

    // 0x1410728b6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v23532;
```
