# Devirtualized pseudocode — chain adll_182221b63

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182221b63` |
| seed | `0x50acf4ce4d2da544` |
| insns_emulated | `963` |
| expected_insns | `872` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 860 |
| raw mem_writes | 1089 |
| stmts after lifting | 1949 |
| constant-only writes before fold | 1223 |
| constant-only writes after fold  | 1223 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 570 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x3d9d37580775d264
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2848)
    t2 = (v3071 + v3117)
    t3 = (v3487 - v2848)
    t4 = (v4029 - v2848)
    t5 = (v2848 - v4027)
    t6 = (v4065 - v4058)
    t7 = (v4083 + v4075)
    t8 = (v4058 + v4073)
    t9 = (v4229 ^ v4225)
   t10 = (v4231 * v4225)
   t11 = (v4242 >> 0x3c)
   t12 = (v4251 >> 0x20)
   t13 = (v4253 >> (zext<64>(extract<7:0>(v4244)) & 0x3f))
   t14 = (v4269 ^ v4267)
   t15 = (v4273 * v4267)
   t16 = (v4284 >> 0x3c)
   t17 = (v4293 >> 0x20)
   t18 = (v4295 >> (zext<64>(extract<7:0>(v4286)) & 0x3f))
   t19 = (v4260 ^ v4238)
   t20 = (v4309 * v4225)
   t21 = (v4302 ^ v4280)
   t22 = (v4320 * v4267)
   t23 = (v4333 ^ v4331)
   t24 = (v4335 * v4331)
   t25 = (v4346 >> 0x3c)
   t26 = (v4355 >> 0x20)
   t27 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
   t28 = (v4364 ^ v4342)
   t29 = (v4371 * v4331)
   t30 = (v4378 ^ v4316)
   t31 = (v4391 ^ v4389)
   t32 = (v4393 * v4389)
   t33 = (v4404 >> 0x3c)
   t34 = (v4413 >> 0x20)
   t35 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t36 = (v4429 ^ v4382)
   t37 = (v4422 ^ v4400)
   t38 = (v4438 * v4389)
   t39 = (v4445 ^ v4316)
   t40 = (v4456 ^ v4449)
   t41 = (v4327 ^ v4316)
   t42 = (v4483 + v4465)
   t43 = (v4458 | v4431)
   t44 = concat(0x0, ((v4505 == 1) ? 0x1 : 0x0))
   t45 = (v4511 ^ v4509)
   t46 = (v4513 * v4509)
   t47 = (v4524 >> 0x3c)
   t48 = (v4533 >> 0x20)
   t49 = (v4535 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t50 = (v4542 ^ v4520)
   t51 = (v4549 * v4509)
   t52 = (v4556 ^ v4316)
   t53 = concat(0x0, ((v4575 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4581)
   t55 = (v4485 * v4589)
   t56 = (v4824 - v4789)
   t57 = (v5045 - v5037)
   t58 = (v5055 + v5047)
   t59 = (v5295 - v5069)
   t60 = (v5491 - v5069)
   t61 = (v5556 + v5506)
   t62 = (v5738 - v5730)
   t63 = (v5916 - v5069)
   t64 = (v5955 + v5947)
   t65 = (v5730 + v2792)
   t66 = (v5981 + v5973)
   t67 = (v6042 - v6040)
   t68 = (v6044 - v6033)
   t69 = (v6064 + v6062)
   t70 = (v6164 + v6158)
   t71 = (v6204 * v4582)
   t72 = (v6210 + v6206)
   t73 = (v6245 + v6237)
   t74 = (v6280 + v6272)
   t75 = (v6304 + v6296)
   t76 = (v6329 - v6327)
   t77 = (v6343 - v6327)
   t78 = (v6421 - v6423)
   t79 = (v6425 - v6414)
   t80 = (v6441 + v6433)
   t81 = (v6451 + v6465)
   t82 = (v6762 - v6764)
   t83 = (v6786 - v6778)
   t84 = (v6800 - v6778)
   t85 = (v7007 - v7005)
   t86 = (v7017 + v7009)
   t87 = (v7005 + v2792)
   t88 = (v7039 + v7031)
   t89 = (v7070 * v4582)
   t90 = (v7084 + v7076)
   t91 = (v7106 + v7098)
   t92 = (v7072 + v3058)
   t93 = (v7176 + v7168)
   t94 = (v7178 + v6008)
   t95 = extract<63:56>(v2056)
   t96 = extract<55:48>(v2056)
   t97 = extract<47:40>(v2056)
   t98 = extract<39:32>(v2056)
   t99 = extract<31:24>(v2056)
  t100 = extract<23:16>(v2056)
  t101 = extract<15:8>(v2056)
  t102 = extract<63:56>(v2055)
  t103 = extract<55:48>(v2055)
  t104 = extract<47:40>(v2055)
  t105 = extract<39:32>(v2055)
  t106 = extract<31:24>(v2055)
  t107 = extract<23:16>(v2055)
  t108 = extract<15:8>(v2055)
  t109 = extract<63:56>(v2049)
  t110 = extract<55:48>(v2049)
  t111 = extract<47:40>(v2049)
  t112 = extract<39:32>(v2049)
  t113 = extract<31:24>(v2049)
  t114 = extract<23:16>(v2049)
  t115 = extract<15:8>(v2049)
  t116 = extract<63:56>(v2053)
  t117 = extract<55:48>(v2053)
  t118 = extract<47:40>(v2053)
  t119 = extract<39:32>(v2053)
  t120 = extract<31:24>(v2053)
  t121 = extract<23:16>(v2053)
  t122 = extract<15:8>(v2053)
  t123 = extract<63:56>(v2054)
  t124 = extract<55:48>(v2054)
  t125 = extract<47:40>(v2054)
  t126 = extract<39:32>(v2054)
  t127 = extract<31:24>(v2054)
  t128 = extract<23:16>(v2054)
  t129 = extract<15:8>(v2054)
  t130 = extract<63:56>(v2050)
  t131 = extract<55:48>(v2050)
  t132 = extract<47:40>(v2050)
  t133 = extract<39:32>(v2050)
  t134 = extract<31:24>(v2050)
  t135 = extract<23:16>(v2050)
  t136 = extract<15:8>(v2050)
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2058)
  t145 = extract<55:48>(v2058)
  t146 = extract<47:40>(v2058)
  t147 = extract<39:32>(v2058)
  t148 = extract<31:24>(v2058)
  t149 = extract<23:16>(v2058)
  t150 = extract<15:8>(v2058)
  t151 = extract<63:56>(v2057)
  t152 = extract<55:48>(v2057)
  t153 = extract<47:40>(v2057)
  t154 = extract<39:32>(v2057)
  t155 = extract<31:24>(v2057)
  t156 = extract<23:16>(v2057)
  t157 = extract<15:8>(v2057)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2805)
  t173 = extract<55:48>(v2805)
  t174 = extract<47:40>(v2805)
  t175 = extract<39:32>(v2805)
  t176 = extract<31:24>(v2805)
  t177 = extract<23:16>(v2805)
  t178 = extract<15:8>(v2805)
  t179 = extract<63:56>(v2831)
  t180 = extract<55:48>(v2831)
  t181 = extract<47:40>(v2831)
  t182 = extract<39:32>(v2831)
  t183 = extract<31:24>(v2831)
  t184 = extract<23:16>(v2831)
  t185 = extract<15:8>(v2831)
  t186 = extract<63:56>(v2896)
  t187 = extract<55:48>(v2896)
  t188 = extract<47:40>(v2896)
  t189 = extract<39:32>(v2896)
  t190 = extract<31:24>(v2896)
  t191 = extract<23:16>(v2896)
  t192 = extract<15:8>(v2896)
  t193 = extract<63:56>(v2941)
  t194 = extract<55:48>(v2941)
  t195 = extract<47:40>(v2941)
  t196 = extract<39:32>(v2941)
  t197 = extract<31:24>(v2941)
  t198 = extract<23:16>(v2941)
  t199 = extract<15:8>(v2941)
  t200 = extract<63:56>(v2954)
  t201 = extract<55:48>(v2954)
  t202 = extract<47:40>(v2954)
  t203 = extract<39:32>(v2954)
  t204 = extract<31:24>(v2954)
  t205 = extract<23:16>(v2954)
  t206 = extract<15:8>(v2954)
  t207 = extract<63:56>(v2967)
  t208 = extract<55:48>(v2967)
  t209 = extract<47:40>(v2967)
  t210 = extract<39:32>(v2967)
  t211 = extract<31:24>(v2967)
  t212 = extract<23:16>(v2967)
  t213 = extract<15:8>(v2967)
  t214 = extract<63:56>(v2980)
  t215 = extract<55:48>(v2980)
  t216 = extract<47:40>(v2980)
  t217 = extract<39:32>(v2980)
  t218 = extract<31:24>(v2980)
  t219 = extract<23:16>(v2980)
  t220 = extract<15:8>(v2980)
  t221 = extract<63:56>(v2993)
  t222 = extract<55:48>(v2993)
  t223 = extract<47:40>(v2993)
  t224 = extract<39:32>(v2993)
  t225 = extract<31:24>(v2993)
  t226 = extract<23:16>(v2993)
  t227 = extract<15:8>(v2993)
  t228 = extract<63:56>(v3006)
  t229 = extract<55:48>(v3006)
  t230 = extract<47:40>(v3006)
  t231 = extract<39:32>(v3006)
  t232 = extract<31:24>(v3006)
  t233 = extract<23:16>(v3006)
  t234 = extract<15:8>(v3006)
  t235 = extract<63:56>(v3032)
  t236 = extract<55:48>(v3032)
  t237 = extract<47:40>(v3032)
  t238 = extract<39:32>(v3032)
  t239 = extract<31:24>(v3032)
  t240 = extract<23:16>(v3032)
  t241 = extract<15:8>(v3032)
  t242 = extract<63:56>(v3136)
  t243 = extract<55:48>(v3136)
  t244 = extract<47:40>(v3136)
  t245 = extract<39:32>(v3136)
  t246 = extract<31:24>(v3136)
  t247 = extract<23:16>(v3136)
  t248 = extract<15:8>(v3136)
  t249 = extract<63:56>(v4465)
  t250 = extract<55:48>(v4465)
  t251 = extract<47:40>(v4465)
  t252 = extract<39:32>(v4465)
  t253 = extract<31:24>(v4465)
  t254 = extract<23:16>(v4465)
  t255 = extract<15:8>(v4465)
  t256 = (v4560 - v4567)
  t257 = (extract<31:0>(v4579) & extract<31:0>(v4507))
  t258 = extract<63:56>(v4582)
  t259 = extract<55:48>(v4582)
  t260 = extract<47:40>(v4582)
  t261 = extract<39:32>(v4582)
  t262 = extract<31:24>(v4581)
  t263 = extract<23:16>(v4581)
  t264 = extract<15:8>(v4581)
  t265 = extract<63:56>(v6008)
  t266 = extract<55:48>(v6008)
  t267 = extract<47:40>(v6008)
  t268 = extract<39:32>(v6008)
  t269 = extract<31:24>(v6008)
  t270 = extract<23:16>(v6008)
  t271 = extract<15:8>(v6008)
  t272 = extract<63:56>(v6016)
  t273 = extract<55:48>(v6016)
  t274 = extract<47:40>(v6016)
  t275 = extract<39:32>(v6016)
  t276 = extract<31:24>(v6016)
  t277 = extract<23:16>(v6016)
  t278 = extract<15:8>(v6016)
  t279 = extract<63:56>(v6172)
  t280 = extract<55:48>(v6172)
  t281 = extract<47:40>(v6172)
  t282 = extract<39:32>(v6172)
  t283 = extract<31:24>(v6172)
  t284 = extract<23:16>(v6172)
  t285 = extract<15:8>(v6172)
  t286 = extract<63:56>(v6473)
  t287 = extract<55:48>(v6473)
  t288 = extract<47:40>(v6473)
  t289 = extract<39:32>(v6473)
  t290 = extract<31:24>(v6473)
  t291 = extract<23:16>(v6473)
  t292 = extract<15:8>(v6473)
  t293 = extract<63:56>(v7049)
  t294 = extract<55:48>(v7049)
  t295 = extract<47:40>(v7049)
  t296 = extract<39:32>(v7049)
  t297 = extract<31:24>(v7049)
  t298 = extract<23:16>(v7049)
  t299 = extract<15:8>(v7049)
  t300 = extract<63:56>(v7266)
  t301 = extract<55:48>(v7266)
  t302 = extract<47:40>(v7266)
  t303 = extract<39:32>(v7266)
  t304 = extract<31:24>(v7266)
  t305 = extract<23:16>(v7266)
  t306 = extract<15:8>(v7266)
  t307 = extract<63:56>(v7256)
  t308 = extract<55:48>(v7256)
  t309 = extract<47:40>(v7256)
  t310 = extract<39:32>(v7256)
  t311 = extract<31:24>(v7256)
  t312 = extract<23:16>(v7256)
  t313 = extract<15:8>(v7256)
  t314 = extract<63:56>(v7222)
  t315 = extract<55:48>(v7222)
  t316 = extract<47:40>(v7222)
  t317 = extract<39:32>(v7222)
  t318 = extract<31:24>(v7222)
  t319 = extract<23:16>(v7222)
  t320 = extract<15:8>(v7222)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822db7b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822e5425: mov rbp, rsp
    rbp = v2770;

    // 0x1822e542f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822e5437: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822e544c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1822e5458: mov r8, r12
    r8 = v2673;

    // 0x1822e545b: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1822e546a: sub rsi, rdx
    rsi = t1;

    // 0x1822e5493: mov rcx, qword ptr [r8 + 0x28]
    rcx = v2055;

    // 0x1822e54b0: mov r11, rcx
    r11 = v2926;

    // 0x1822e54b3: or r11, r9
    r11 = v2928;

    // 0x1822e54b6: imul rsi, r11
    rsi = v2850;

    // 0x1822e54ba: mov rdi, qword ptr [r8 + 0x30]
    rdi = v2049;

    // 0x1822e54c5: mov rdi, qword ptr [r8 + 0x38]
    rdi = v2053;

    // 0x1822e54cd: mov rdi, qword ptr [r8 + 0x68]
    rdi = v2050;

    // 0x1822e54d8: mov rdi, qword ptr [r8 + 0xd8]
    rdi = v2059;

    // 0x1822e54e6: mov rdi, qword ptr [r8 + 0x118]
    rdi = v2058;

    // 0x1822e54f4: mov rdi, qword ptr [r8 + 0x130]
    rdi = v2057;

    // 0x1822e54ff: mov rdi, qword ptr [r8 + 0x148]
    rdi = v2484;

    // 0x1822e550a: mov rdi, qword ptr [r8 + 0x168]
    rdi = v2051;

    // 0x1822e5518: mov rdi, qword ptr [r8 + 0x188]
    rdi = v2598;

    // 0x1822e5523: mov rbx, qword ptr [r8 + 0x190]
    rbx = v2652;

    // 0x1822e5531: mov r14, qword ptr [r8 + 0x160]
    r14 = v2048;

    // 0x1822e5546: mov r8, rdi
    r8 = v3073;

    // 0x1822e5578: add r14, r15
    r14 = t2;

    // 0x1822e5582: mov rsi, rdi
    rsi = v3073;

    // 0x1822e5593: or rsi, r10
    rsi = v3088;

    // 0x1822e5596: mov r8, rdx
    r8 = v2848;

    // 0x1822e55ab: mov r15, rdi
    r15 = v3073;

    // 0x1822e55c0: mov r13, r15
    r13 = v3243;

    // 0x1822e55c7: or r10, r13
    r10 = v3210;

    // 0x1822e55f7: add rdi, r10
    rdi = v3309;

    // 0x1822e55fa: add rsi, r8
    rsi = v3187;

    // 0x1822e55fd: sub rdi, r8
    rdi = v3324;

    // 0x1822e563e: add r10, r14
    r10 = v3394;

    // 0x1822e5684: add rdi, r8
    rdi = v3467;

    // 0x1822e5687: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2805;

    // 0x1822e568b: sub rsi, rdx
    rsi = t3;

    // 0x1822e568e: imul rsi, r11
    rsi = v3489;

    // 0x1822e56a3: mov r8, rdx
    r8 = v2848;

    // 0x1822e56a9: mov rdi, r8
    rdi = v3523;

    // 0x1822e56d0: sub rdi, r10
    rdi = v3564;

    // 0x1822e56e3: add rsi, r10
    rsi = v3590;

    // 0x1822e56ea: add rsi, r14
    rsi = v3598;

    // 0x1822e56fa: mov r10, qword ptr [rbp - 0x60]
    r10 = v3097;

    // 0x1822e5715: mov rdi, r14
    rdi = v3639;

    // 0x1822e5730: add rdi, r14
    rdi = v3666;

    // 0x1822e5793: add rsi, r10
    rsi = v3708;

    // 0x1822e57c7: sub r10, r14
    r10 = v3827;

    // 0x1822e57e1: add rsi, r14
    rsi = v3853;

    // 0x1822e57e8: add rsi, r15
    rsi = v3872;

    // 0x1822e57f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v3045;

    // 0x1822e5827: sub r14, r15
    r14 = v3945;

    // 0x1822e5837: add r15, r10
    r15 = v3894;

    // 0x1822e5847: mov r15, r9
    r15 = v2875;

    // 0x1822e5852: add r10, r13
    r10 = v3981;

    // 0x1822e5863: mov r10, qword ptr [rbp - 8]
    r10 = v2954;

    // 0x1822e5867: mov rsi, r10
    rsi = v4027;

    // 0x1822e586a: sub rsi, rdx
    rsi = t4;

    // 0x1822e586d: imul rsi, r11
    rsi = v4031;

    // 0x1822e5871: mov rsi, qword ptr [rsi + rdx]
    rsi = v3479;

    // 0x1822e5889: sub rdx, r10
    rdx = t5;

    // 0x1822e588c: mov r11, r10
    r11 = v4027;

    // 0x1822e588f: sub rdx, r9
    rdx = t6;

    // 0x1822e589c: add rsi, rdx
    rsi = t7;

    // 0x1822e58b3: sub rdx, rsi
    rdx = v4106;

    // 0x1822e58c3: add r9, r11
    r9 = t8;

    // 0x1822e58c6: add r9, rsi
    r9 = v4132;

    // 0x1822e58cd: add r9, r10
    r9 = v4140;

    // 0x1822e58ed: or rcx, rdi
    rcx = v2926;

    // 0x1822e58f0: imul rcx, rdx
    rcx = v4179;

    // 0x1822e5908: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3006;

    // 0x1822e590c: mov rsi, rbx
    rsi = v4227;

    // 0x1822e590f: xor rsi, rdx
    rsi = t9;

    // 0x1822e5912: imul rsi, rdx
    rsi = t10;

    // 0x1822e5916: mov rcx, rsi
    rcx = v4238;

    // 0x1822e5919: shr rcx, 0x3c
    rcx = t11;

    // 0x1822e591d: mov r8, rsi
    r8 = v4238;

    // 0x1822e5920: shr r8, 0x20
    r8 = t12;

    // 0x1822e5924: shr r8, cl
    r8 = t13;

    // 0x1822e5931: mov r11, rbx
    r11 = v4227;

    // 0x1822e5934: mov r14, rbx
    r14 = v4227;

    // 0x1822e5937: xor r11, r10
    r11 = t14;

    // 0x1822e593a: imul r11, r10
    r11 = t15;

    // 0x1822e593e: mov rcx, r11
    rcx = v4280;

    // 0x1822e5941: shr rcx, 0x3c
    rcx = t16;

    // 0x1822e5945: mov rbx, r11
    rbx = v4280;

    // 0x1822e5948: shr rbx, 0x20
    rbx = t17;

    // 0x1822e594c: shr rbx, cl
    rbx = t18;

    // 0x1822e594f: xor r8, rsi
    r8 = t19;

    // 0x1822e5952: imul r8, rdx
    r8 = t20;

    // 0x1822e5956: xor rbx, r11
    rbx = t21;

    // 0x1822e5959: imul rbx, r10
    rbx = t22;

    // 0x1822e5967: mov r10, r14
    r10 = v4271;

    // 0x1822e596a: xor r10, rsi
    r10 = t23;

    // 0x1822e596d: imul r10, rsi
    r10 = t24;

    // 0x1822e5971: mov rcx, r10
    rcx = v4342;

    // 0x1822e5974: shr rcx, 0x3c
    rcx = t25;

    // 0x1822e5978: mov rdx, r10
    rdx = v4342;

    // 0x1822e597b: shr rdx, 0x20
    rdx = t26;

    // 0x1822e597f: shr rdx, cl
    rdx = t27;

    // 0x1822e5982: xor rdx, r10
    rdx = t28;

    // 0x1822e5985: imul rdx, rsi
    rdx = t29;

    // 0x1822e5989: xor rdx, r8
    rdx = t30;

    // 0x1822e5996: mov r10, r14
    r10 = v4271;

    // 0x1822e5999: xor r10, rsi
    r10 = t31;

    // 0x1822e599c: imul r10, rsi
    r10 = t32;

    // 0x1822e59a0: mov rcx, r10
    rcx = v4400;

    // 0x1822e59a3: shr rcx, 0x3c
    rcx = t33;

    // 0x1822e59a7: mov r11, r10
    r11 = v4400;

    // 0x1822e59aa: shr r11, 0x20
    r11 = t34;

    // 0x1822e59ae: shr r11, cl
    r11 = t35;

    // 0x1822e59bb: xor rcx, rdx
    rcx = t36;

    // 0x1822e59be: xor r11, r10
    r11 = t37;

    // 0x1822e59c1: imul r11, rsi
    r11 = t38;

    // 0x1822e59c5: xor r11, r8
    r11 = t39;

    // 0x1822e59d2: xor r10, r11
    r10 = t40;

    // 0x1822e59d5: xor rbx, r8
    rbx = t41;

    // 0x1822e59e9: add rdx, rbx
    rdx = t42;

    // 0x1822e59ee: or r10, rcx
    r10 = t43;

    // 0x1822e59f1: sete sil
    rsi = t44;

    // 0x1822e59ff: mov r11, r14
    r11 = v4271;

    // 0x1822e5a02: xor r11, r10
    r11 = t45;

    // 0x1822e5a05: imul r11, r10
    r11 = t46;

    // 0x1822e5a09: mov rcx, r11
    rcx = v4520;

    // 0x1822e5a0c: shr rcx, 0x3c
    rcx = t47;

    // 0x1822e5a10: mov r14, r11
    r14 = v4520;

    // 0x1822e5a13: shr r14, 0x20
    r14 = t48;

    // 0x1822e5a17: shr r14, cl
    r14 = t49;

    // 0x1822e5a1a: xor r14, r11
    r14 = t50;

    // 0x1822e5a1d: imul r14, r10
    r14 = t51;

    // 0x1822e5a21: xor r14, r8
    r14 = t52;

    // 0x1822e5a36: sete cl
    rcx = t53;

    // 0x1822e5a39: and ecx, esi
    rcx = t54;

    // 0x1822e5a3b: mov r13, rcx
    r13 = v4582;

    // 0x1822e5a4c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3045;

    // 0x1822e5a50: mov r10, rbx
    r10 = v4604;

    // 0x1822e5a53: xor r10, rsi
    r10 = v4602;

    // 0x1822e5a5a: mov rcx, r10
    rcx = v4615;

    // 0x1822e5a61: mov r8, r10
    r8 = v4615;

    // 0x1822e5a75: mov r14, rbx
    r14 = v4604;

    // 0x1822e5a78: xor r14, r11
    r14 = v4644;

    // 0x1822e5a7f: mov rcx, r14
    rcx = v4655;

    // 0x1822e5a86: mov r15, r14
    r15 = v4655;

    // 0x1822e5ab8: mov r11, rbx
    r11 = v4604;

    // 0x1822e5abb: xor r11, rsi
    r11 = v4722;

    // 0x1822e5ac2: mov rcx, r11
    rcx = v4733;

    // 0x1822e5ac9: mov r14, r11
    r14 = v4733;

    // 0x1822e5aea: imul rdx, r13
    rdx = t55;

    // 0x1822e5b09: sub rsi, rdx
    rsi = t56;

    // 0x1822e5b21: mov r14, rbx
    r14 = v4604;

    // 0x1822e5b24: xor r14, r11
    r14 = v4847;

    // 0x1822e5b2b: mov rcx, r14
    rcx = v4858;

    // 0x1822e5b32: mov r15, r14
    r15 = v4858;

    // 0x1822e5b6f: mov r11, r10
    r11 = v4944;

    // 0x1822e5b7f: mov r10, rbx
    r10 = v4604;

    // 0x1822e5b82: xor r10, r9
    r10 = v4950;

    // 0x1822e5b89: mov rcx, r10
    rcx = v4961;

    // 0x1822e5b90: mov r14, r10
    r14 = v4961;

    // 0x1822e5bb5: add rsi, rdx
    rsi = v4789;

    // 0x1822e5bb8: mov rax, r14
    rax = v5019;

    // 0x1822e5bbb: sub rax, rsi
    rax = t57;

    // 0x1822e5bc8: add r15, rax
    r15 = t58;

    // 0x1822e5bcf: add r15, rsi
    r15 = v5037;

    // 0x1822e5bdc: mov rdx, rbx
    rdx = v4604;

    // 0x1822e5bdf: xor rdx, rsi
    rdx = v5077;

    // 0x1822e5be6: mov rcx, rdx
    rcx = v5088;

    // 0x1822e5bed: mov rax, rdx
    rax = v5088;

    // 0x1822e5c04: mov r10, rbx
    r10 = v4604;

    // 0x1822e5c07: xor r10, r8
    r10 = v5124;

    // 0x1822e5c0e: mov rcx, r10
    rcx = v5135;

    // 0x1822e5c15: mov rdx, r10
    rdx = v5135;

    // 0x1822e5c37: mov r8, rbx
    r8 = v4604;

    // 0x1822e5c3a: xor r8, rsi
    r8 = v5186;

    // 0x1822e5c41: mov rcx, r8
    rcx = v5197;

    // 0x1822e5c48: mov r10, r8
    r10 = v5197;

    // 0x1822e5c5f: mov r9, rcx
    r9 = v5228;

    // 0x1822e5c91: sub r12, r15
    r12 = t59;

    // 0x1822e5ca2: mov rax, r9
    rax = v5235;

    // 0x1822e5cb6: mov r11, rbx
    r11 = v4604;

    // 0x1822e5cb9: xor r11, rax
    r11 = v5333;

    // 0x1822e5cc0: mov rcx, r11
    rcx = v5344;

    // 0x1822e5cc7: mov r8, r11
    r8 = v5344;

    // 0x1822e5cf0: mov r9, rax
    r9 = v5414;

    // 0x1822e5cfd: mov r8, rbx
    r8 = v4604;

    // 0x1822e5d00: xor r8, rdi
    r8 = v5418;

    // 0x1822e5d07: mov rcx, r8
    rcx = v5429;

    // 0x1822e5d0e: mov rax, r8
    rax = v5429;

    // 0x1822e5d1f: mov rbx, r9
    rbx = v5460;

    // 0x1822e5d30: sub rax, r15
    rax = t60;

    // 0x1822e5d33: sub rax, r12
    rax = v5498;

    // 0x1822e5d40: mov r11, qword ptr [rbp - 0x40]
    r11 = v4931;

    // 0x1822e5d44: mov rdi, r11
    rdi = v5516;

    // 0x1822e5d47: xor rdi, rsi
    rdi = v5514;

    // 0x1822e5d4e: mov rcx, rdi
    rcx = v5527;

    // 0x1822e5d55: mov rdx, rdi
    rdx = v5527;

    // 0x1822e5d69: add r14, rax
    r14 = t61;

    // 0x1822e5d7d: mov rdi, r11
    rdi = v5516;

    // 0x1822e5d80: xor rdi, rax
    rdi = v5577;

    // 0x1822e5d87: mov rcx, rdi
    rcx = v5588;

    // 0x1822e5d8e: mov rsi, rdi
    rsi = v5588;

    // 0x1822e5db9: mov rax, r11
    rax = v5516;

    // 0x1822e5dbc: xor rax, r9
    rax = v5644;

    // 0x1822e5dc3: mov rcx, rax
    rcx = v5655;

    // 0x1822e5dca: mov rdx, rax
    rdx = v5655;

    // 0x1822e5def: mov rax, qword ptr [rbp - 0x18]
    rax = v2846;

    // 0x1822e5df6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2875;

    // 0x1822e5e01: add rdi, r15
    rdi = v5069;

    // 0x1822e5e0e: sub r8, rdi
    r8 = t62;

    // 0x1822e5e2e: mov rdx, r11
    rdx = v5516;

    // 0x1822e5e31: xor rdx, r9
    rdx = v5774;

    // 0x1822e5e38: mov rcx, rdx
    rcx = v5785;

    // 0x1822e5e3f: mov rax, rdx
    rax = v5785;

    // 0x1822e5e78: xor r11, rax
    r11 = v5867;

    // 0x1822e5e7f: mov rcx, r11
    rcx = v5876;

    // 0x1822e5e86: mov r9, r11
    r9 = v5876;

    // 0x1822e5e9a: sub r9, r15
    r9 = t63;

    // 0x1822e5e9d: sub r9, r12
    r9 = v5923;

    // 0x1822e5ea0: sub r9, r14
    r9 = v5931;

    // 0x1822e5ea3: sub r9, r8
    r9 = v5939;

    // 0x1822e5eb0: add rax, r9
    rax = t64;

    // 0x1822e5eb3: add rdi, qword ptr [rbp - 0x68]
    rdi = t65;

    // 0x1822e5eb7: add rdi, r8
    rdi = v5965;

    // 0x1822e5ec4: add rcx, rdi
    rcx = t66;

    // 0x1822e5ec7: mov r8, rdx
    r8 = v5860;

    // 0x1822e5ed2: add rcx, rax
    rcx = v5983;

    // 0x1822e5ed5: mov r9, rcx
    r9 = v6008;

    // 0x1822e5ee9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2846;

    // 0x1822e5ef0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3019;

    // 0x1822e5ef4: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x1822e5ef8: sub rax, rdx
    rax = t67;

    // 0x1822e5efb: sub rax, rcx
    rax = t68;

    // 0x1822e5efe: mov rdi, rcx
    rdi = v6033;

    // 0x1822e5f01: mov rcx, rax
    rcx = v6052;

    // 0x1822e5f0e: add rax, rcx
    rax = t69;

    // 0x1822e5f20: or r8, qword ptr [rbp - 0x48]
    r8 = v5748;

    // 0x1822e5f37: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4206;

    // 0x1822e5f4a: or r10, r8
    r10 = v6149;

    // 0x1822e5f4d: imul rax, r10
    rax = v6066;

    // 0x1822e5f5e: add rcx, rax
    rcx = t70;

    // 0x1822e5f61: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2844;

    // 0x1822e5f79: imul r11, qword ptr [rbp - 8]
    r11 = t71;

    // 0x1822e5f88: add rax, r11
    rax = t72;

    // 0x1822e5f8b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4806;

    // 0x1822e5f9a: sub r11, rax
    r11 = v6206;

    // 0x1822e5fa7: add rax, r11
    rax = t73;

    // 0x1822e5faa: mov r9, qword ptr [rbp - 0x98]
    r9 = v4990;

    // 0x1822e5fb9: sub r11, rax
    r11 = v6237;

    // 0x1822e5fc6: add r12, r11
    r12 = t74;

    // 0x1822e5fc9: mov rax, qword ptr [rbp - 0x90]
    rax = v5305;

    // 0x1822e5fd4: sub r11, r12
    r11 = v6272;

    // 0x1822e5fe1: add r15, r11
    r15 = t75;

    // 0x1822e5fe4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5460;

    // 0x1822e5fec: or rcx, rax
    rcx = v6290;

    // 0x1822e5fef: mov rax, qword ptr [rbp - 0x120]
    rax = v2818;

    // 0x1822e5ff6: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2941;

    // 0x1822e5ffd: sub r14, rax
    r14 = t76;

    // 0x1822e6004: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2980;

    // 0x1822e600b: sub rbx, rax
    rbx = t77;

    // 0x1822e600e: sub rbx, r14
    rbx = v6345;

    // 0x1822e6015: add rbx, r14
    rbx = v6339;

    // 0x1822e6018: add rax, rbx
    rax = v6327;

    // 0x1822e6022: add rbx, rax
    rbx = v6373;

    // 0x1822e6037: mov rax, qword ptr [rbp - 0x118]
    rax = v2831;

    // 0x1822e603e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3019;

    // 0x1822e6042: sub rax, rsi
    rax = t78;

    // 0x1822e6045: sub rax, rbx
    rax = t79;

    // 0x1822e6052: add r14, rax
    r14 = t80;

    // 0x1822e6055: imul r14, r10
    r14 = v6443;

    // 0x1822e6069: add r14, r10
    r14 = t81;

    // 0x1822e6070: mov r14, qword ptr [rbp - 0x108]
    r14 = v2993;

    // 0x1822e6077: mov rax, qword ptr [rbp - 0x40]
    rax = v4931;

    // 0x1822e607b: sub r14, rax
    r14 = v6492;

    // 0x1822e6082: sub r10, rax
    r10 = v6465;

    // 0x1822e6089: mov rax, qword ptr [rbp - 0x110]
    rax = v2967;

    // 0x1822e6090: sub rax, rbx
    rax = v6518;

    // 0x1822e6097: add rbx, rax
    rbx = v6528;

    // 0x1822e609a: sub r10, r14
    r10 = v6508;

    // 0x1822e609d: sub r10, rax
    r10 = v6540;

    // 0x1822e60a0: add rax, r14
    rax = v6504;

    // 0x1822e60a7: add rbx, r10
    rbx = v6564;

    // 0x1822e60aa: add rax, r10
    rax = v6564;

    // 0x1822e60b4: mov rsi, r8
    rsi = v6104;

    // 0x1822e60b7: add rax, rbx
    rax = v6568;

    // 0x1822e60ba: mov rbx, rdi
    rbx = v6180;

    // 0x1822e60c1: add r13, qword ptr [rbp - 0xf8]
    r13 = v3117;

    // 0x1822e60cc: mov rax, qword ptr [rbp - 0x60]
    rax = v3097;

    // 0x1822e60d0: add rax, r13
    rax = v6631;

    // 0x1822e60d3: mov r8, qword ptr [rbp - 0x10]
    r8 = v6085;

    // 0x1822e60da: mov rax, qword ptr [rbp - 0x100]
    rax = v3136;

    // 0x1822e60e1: sub rax, r13
    rax = v6651;

    // 0x1822e60e8: sub r8, rax
    r8 = v6643;

    // 0x1822e60f8: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3639;

    // 0x1822e60ff: sub rdi, r13
    rdi = v6683;

    // 0x1822e6102: add r13, qword ptr [rbp - 0xd8]
    r13 = v3666;

    // 0x1822e6109: sub rdi, rax
    rdi = v6685;

    // 0x1822e610c: add r13, rax
    r13 = v6693;

    // 0x1822e6113: sub rdi, r10
    rdi = v6701;

    // 0x1822e6116: add r13, r10
    r13 = v6709;

    // 0x1822e611d: add r13, rdi
    r13 = v6729;

    // 0x1822e6127: mov r8, rbx
    r8 = v6606;

    // 0x1822e612a: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2896;

    // 0x1822e6131: mov rax, qword ptr [rbp - 0xc0]
    rax = v4043;

    // 0x1822e6138: sub rdi, rax
    rdi = t82;

    // 0x1822e613f: add rax, rdi
    rax = v6764;

    // 0x1822e6142: mov r10, qword ptr [rbp - 0x128]
    r10 = v3032;

    // 0x1822e6149: sub r10, rax
    r10 = t83;

    // 0x1822e6150: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3006;

    // 0x1822e6154: sub rbx, rax
    rbx = t84;

    // 0x1822e6157: add rax, r10
    rax = v6778;

    // 0x1822e615a: sub rbx, r10
    rbx = v6802;

    // 0x1822e615d: add r10, rdi
    r10 = v6774;

    // 0x1822e6164: add rax, rbx
    rax = v6810;

    // 0x1822e6167: add r10, rbx
    r10 = v6834;

    // 0x1822e6171: add r10, rax
    r10 = v6838;

    // 0x1822e6189: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3045;

    // 0x1822e619d: mov rbx, rdx
    rbx = v6220;

    // 0x1822e61a0: or rbx, r9
    rbx = v6255;

    // 0x1822e61a3: or rbx, rcx
    rbx = v6320;

    // 0x1822e61aa: mov rax, qword ptr [rbp - 0xd0]
    rax = v3927;

    // 0x1822e61b4: sub rax, rbx
    rax = v6936;

    // 0x1822e61b7: mov rcx, rax
    rcx = v6944;

    // 0x1822e61cb: add rbx, rdi
    rbx = v6887;

    // 0x1822e61db: add rdi, rax
    rdi = v6978;

    // 0x1822e61e5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4465;

    // 0x1822e61ec: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5019;

    // 0x1822e61f3: sub rdx, rcx
    rdx = t85;

    // 0x1822e6200: add rax, rdx
    rax = t86;

    // 0x1822e6207: add rcx, qword ptr [rbp - 0x68]
    rcx = t87;

    // 0x1822e6215: add rdi, rcx
    rdi = t88;

    // 0x1822e6218: add rdi, rax
    rdi = v7041;

    // 0x1822e6222: mov rdx, r8
    rdx = v6760;

    // 0x1822e622f: imul rax, qword ptr [rbp - 8]
    rax = t89;

    // 0x1822e6234: sub r11, r15
    r11 = v6296;

    // 0x1822e6241: add rdi, r11
    rdi = t90;

    // 0x1822e6249: sub r11, rdi
    r11 = v7076;

    // 0x1822e6256: add r8, r11
    r8 = t91;

    // 0x1822e625e: add rax, qword ptr [rbp - 0xc8]
    rax = t92;

    // 0x1822e6265: add rax, qword ptr [rbp - 0x30]
    rax = v7120;

    // 0x1822e6269: add rax, qword ptr [rbp - 0x28]
    rax = v7128;

    // 0x1822e626d: add rax, r12
    rax = v7136;

    // 0x1822e6270: add rax, r15
    rax = v7144;

    // 0x1822e6273: add rax, rdi
    rax = v7152;

    // 0x1822e6276: add rax, r8
    rax = v7160;

    // 0x1822e6283: add rcx, rax
    rcx = t93;

    // 0x1822e6286: add rcx, qword ptr [rbp - 0x88]
    rcx = t94;

    // 0x1822e628d: mov r12, rdx
    r12 = v7068;

    // 0x1822e6297: pop rbp
    rbp = v2057;

    // 0x18221c4f5: mov rsp, r12
    rsp = v7194;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6172;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6393;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6473;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6598;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6741;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6866;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6986;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7276;

    // 0x18005c632: mov rsi, rdx
    rsi = v7230;

    // 0x18005c639: mov rax, rsi
    rax = v7342;

    // 0x18005c640: mov rcx, rsi
    rcx = v7342;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7397;

    // 0x18005c697: mov rax, r11
    rax = v7427;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x3d9d37580775d264;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t102;
    *(uint8_t*)0x7fff001fee6e = t103;
    *(uint8_t*)0x7fff001fee6d = t104;
    *(uint8_t*)0x7fff001fee6c = t105;
    *(uint8_t*)0x7fff001fee6b = t106;
    *(uint8_t*)0x7fff001fee6a = t107;
    *(uint8_t*)0x7fff001fee69 = t108;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t109;
    *(uint8_t*)0x7fff001fee76 = t110;
    *(uint8_t*)0x7fff001fee75 = t111;
    *(uint8_t*)0x7fff001fee74 = t112;
    *(uint8_t*)0x7fff001fee73 = t113;
    *(uint8_t*)0x7fff001fee72 = t114;
    *(uint8_t*)0x7fff001fee71 = t115;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t116;
    *(uint8_t*)0x7fff001fee7e = t117;
    *(uint8_t*)0x7fff001fee7d = t118;
    *(uint8_t*)0x7fff001fee7c = t119;
    *(uint8_t*)0x7fff001fee7b = t120;
    *(uint8_t*)0x7fff001fee7a = t121;
    *(uint8_t*)0x7fff001fee79 = t122;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t123;
    *(uint8_t*)0x7fff001fee96 = t124;
    *(uint8_t*)0x7fff001fee95 = t125;
    *(uint8_t*)0x7fff001fee94 = t126;
    *(uint8_t*)0x7fff001fee93 = t127;
    *(uint8_t*)0x7fff001fee92 = t128;
    *(uint8_t*)0x7fff001fee91 = t129;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t130;
    *(uint8_t*)0x7fff001feeae = t131;
    *(uint8_t*)0x7fff001feead = t132;
    *(uint8_t*)0x7fff001feeac = t133;
    *(uint8_t*)0x7fff001feeab = t134;
    *(uint8_t*)0x7fff001feeaa = t135;
    *(uint8_t*)0x7fff001feea9 = t136;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t137;
    *(uint8_t*)0x7fff001fef1e = t138;
    *(uint8_t*)0x7fff001fef1d = t139;
    *(uint8_t*)0x7fff001fef1c = t140;
    *(uint8_t*)0x7fff001fef1b = t141;
    *(uint8_t*)0x7fff001fef1a = t142;
    *(uint8_t*)0x7fff001fef19 = t143;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t144;
    *(uint8_t*)0x7fff001fef5e = t145;
    *(uint8_t*)0x7fff001fef5d = t146;
    *(uint8_t*)0x7fff001fef5c = t147;
    *(uint8_t*)0x7fff001fef5b = t148;
    *(uint8_t*)0x7fff001fef5a = t149;
    *(uint8_t*)0x7fff001fef59 = t150;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t151;
    *(uint8_t*)0x7fff001fef76 = t152;
    *(uint8_t*)0x7fff001fef75 = t153;
    *(uint8_t*)0x7fff001fef74 = t154;
    *(uint8_t*)0x7fff001fef73 = t155;
    *(uint8_t*)0x7fff001fef72 = t156;
    *(uint8_t*)0x7fff001fef71 = t157;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t158;
    *(uint8_t*)0x7fff001fefa6 = t159;
    *(uint8_t*)0x7fff001fefa5 = t160;
    *(uint8_t*)0x7fff001fefa4 = t161;
    *(uint8_t*)0x7fff001fefa3 = t162;
    *(uint8_t*)0x7fff001fefa2 = t163;
    *(uint8_t*)0x7fff001fefa1 = t164;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t165;
    *(uint8_t*)0x7fff001fefae = t166;
    *(uint8_t*)0x7fff001fefad = t167;
    *(uint8_t*)0x7fff001fefac = t168;
    *(uint8_t*)0x7fff001fefab = t169;
    *(uint8_t*)0x7fff001fefaa = t170;
    *(uint8_t*)0x7fff001fefa9 = t171;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t95;
    *(uint8_t*)0x7fff001fee26 = t96;
    *(uint8_t*)0x7fff001fee25 = t97;
    *(uint8_t*)0x7fff001fee24 = t98;
    *(uint8_t*)0x7fff001fee23 = t99;
    *(uint8_t*)0x7fff001fee22 = t100;
    *(uint8_t*)0x7fff001fee21 = t101;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182221b7a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822db7c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822db7d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822e5424: push rbp
    *(uint8_t*)0x7fff001fee37 = t151;
    *(uint8_t*)0x7fff001fee36 = t152;
    *(uint8_t*)0x7fff001fee35 = t153;
    *(uint8_t*)0x7fff001fee34 = t154;
    *(uint8_t*)0x7fff001fee33 = t155;
    *(uint8_t*)0x7fff001fee32 = t156;
    *(uint8_t*)0x7fff001fee31 = t157;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822e5433: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x32;
    *(uint8_t*)0x7fff001fedce = 0x79;
    *(uint8_t*)0x7fff001fedcd = 0x8f;
    *(uint8_t*)0x7fff001fedcc = 0x8a;
    *(uint8_t*)0x7fff001fedcb = 0x6d;
    *(uint8_t*)0x7fff001fedca = 0x54;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1822e543c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t172;
    *(uint8_t*)0x7fff001fee26 = t173;
    *(uint8_t*)0x7fff001fee25 = t174;
    *(uint8_t*)0x7fff001fee24 = t175;
    *(uint8_t*)0x7fff001fee23 = t176;
    *(uint8_t*)0x7fff001fee22 = t177;
    *(uint8_t*)0x7fff001fee21 = t178;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1822e5445: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x1822e5451: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t179;
    *(uint8_t*)0x7fff001fed1e = t180;
    *(uint8_t*)0x7fff001fed1d = t181;
    *(uint8_t*)0x7fff001fed1c = t182;
    *(uint8_t*)0x7fff001fed1b = t183;
    *(uint8_t*)0x7fff001fed1a = t184;
    *(uint8_t*)0x7fff001fed19 = t185;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x1822e547a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4f1f2892b8e811d4;

    // 0x1822e548d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbce635f5b7da8db8;

    // 0x1822e5497: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t186;
    *(uint8_t*)0x7fff001fed06 = t187;
    *(uint8_t*)0x7fff001fed05 = t188;
    *(uint8_t*)0x7fff001fed04 = t189;
    *(uint8_t*)0x7fff001fed03 = t190;
    *(uint8_t*)0x7fff001fed02 = t191;
    *(uint8_t*)0x7fff001fed01 = t192;
    *(uint64_t*)0x7fff001fed00 = v2896;

    // 0x1822e54aa: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xbce635f5b7da8db7;

    // 0x1822e54be: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t193;
    *(uint8_t*)0x7fff001fed46 = t194;
    *(uint8_t*)0x7fff001fed45 = t195;
    *(uint8_t*)0x7fff001fed44 = t196;
    *(uint8_t*)0x7fff001fed43 = t197;
    *(uint8_t*)0x7fff001fed42 = t198;
    *(uint8_t*)0x7fff001fed41 = t199;
    *(uint64_t*)0x7fff001fed40 = v2941;

    // 0x1822e54c9: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t200;
    *(uint8_t*)0x7fff001fee2e = t201;
    *(uint8_t*)0x7fff001fee2d = t202;
    *(uint8_t*)0x7fff001fee2c = t203;
    *(uint8_t*)0x7fff001fee2b = t204;
    *(uint8_t*)0x7fff001fee2a = t205;
    *(uint8_t*)0x7fff001fee29 = t206;
    *(uint64_t*)0x7fff001fee28 = v2954;

    // 0x1822e54d1: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t207;
    *(uint8_t*)0x7fff001fed26 = t208;
    *(uint8_t*)0x7fff001fed25 = t209;
    *(uint8_t*)0x7fff001fed24 = t210;
    *(uint8_t*)0x7fff001fed23 = t211;
    *(uint8_t*)0x7fff001fed22 = t212;
    *(uint8_t*)0x7fff001fed21 = t213;
    *(uint64_t*)0x7fff001fed20 = v2967;

    // 0x1822e54df: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t214;
    *(uint8_t*)0x7fff001fed4e = t215;
    *(uint8_t*)0x7fff001fed4d = t216;
    *(uint8_t*)0x7fff001fed4c = t217;
    *(uint8_t*)0x7fff001fed4b = t218;
    *(uint8_t*)0x7fff001fed4a = t219;
    *(uint8_t*)0x7fff001fed49 = t220;
    *(uint64_t*)0x7fff001fed48 = v2980;

    // 0x1822e54ed: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t221;
    *(uint8_t*)0x7fff001fed2e = t222;
    *(uint8_t*)0x7fff001fed2d = t223;
    *(uint8_t*)0x7fff001fed2c = t224;
    *(uint8_t*)0x7fff001fed2b = t225;
    *(uint8_t*)0x7fff001fed2a = t226;
    *(uint8_t*)0x7fff001fed29 = t227;
    *(uint64_t*)0x7fff001fed28 = v2993;

    // 0x1822e54fb: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t228;
    *(uint8_t*)0x7fff001fede6 = t229;
    *(uint8_t*)0x7fff001fede5 = t230;
    *(uint8_t*)0x7fff001fede4 = t231;
    *(uint8_t*)0x7fff001fede3 = t232;
    *(uint8_t*)0x7fff001fede2 = t233;
    *(uint8_t*)0x7fff001fede1 = t234;
    *(uint64_t*)0x7fff001fede0 = v3006;

    // 0x1822e5506: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3019;

    // 0x1822e5511: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t235;
    *(uint8_t*)0x7fff001fed0e = t236;
    *(uint8_t*)0x7fff001fed0d = t237;
    *(uint8_t*)0x7fff001fed0c = t238;
    *(uint8_t*)0x7fff001fed0b = t239;
    *(uint8_t*)0x7fff001fed0a = t240;
    *(uint8_t*)0x7fff001fed09 = t241;
    *(uint64_t*)0x7fff001fed08 = v3032;

    // 0x1822e551f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3045;

    // 0x1822e552a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2844;

    // 0x1822e5560: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x49;
    *(uint8_t*)0x7fff001fedd6 = 0xeb;
    *(uint8_t*)0x7fff001fedd5 = 0xf8;
    *(uint8_t*)0x7fff001fedd4 = 0xec;
    *(uint8_t*)0x7fff001fedd3 = 0xad;
    *(uint8_t*)0x7fff001fedd2 = 0x39;
    *(uint8_t*)0x7fff001fedd1 = 0x46;
    *(uint64_t*)0x7fff001fedd0 = v3097;

    // 0x1822e5571: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0xfb;
    *(uint8_t*)0x7fff001fed39 = 0x3a;
    *(uint64_t*)0x7fff001fed38 = v3117;

    // 0x1822e557b: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t242;
    *(uint8_t*)0x7fff001fed36 = t243;
    *(uint8_t*)0x7fff001fed35 = t244;
    *(uint8_t*)0x7fff001fed34 = t245;
    *(uint8_t*)0x7fff001fed33 = t246;
    *(uint8_t*)0x7fff001fed32 = t247;
    *(uint8_t*)0x7fff001fed31 = t248;
    *(uint64_t*)0x7fff001fed30 = v3136;

    // 0x1822e5589: cmp r10, r8
    *(bytes<0>*)<sym> = v3088;

    // 0x1822e55b5: cmp r10d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822e55ce: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822e5645: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v3406;

    // 0x1822e5692: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7 = 0xba;
    *(uint8_t*)0x6 = 0xf0;
    *(uint8_t*)0x5 = 0x98;
    *(uint8_t*)0x4 = 0x9c;
    *(uint8_t*)0x3 = 0xd8;
    *(uint8_t*)0x2 = 0x7b;
    *(uint8_t*)0x1 = 0x1b;
    *(uint64_t*)0x0 = v3479;

    // 0x1822e570e: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0xac;
    *(uint8_t*)0x7fff001fed56 = 0xbb;
    *(uint8_t*)0x7fff001fed55 = 0x2d;
    *(uint8_t*)0x7fff001fed54 = 0x82;
    *(uint8_t*)0x7fff001fed53 = 0xcb;
    *(uint8_t*)0x7fff001fed52 = 0x26;
    *(uint8_t*)0x7fff001fed51 = 0x96;
    *(uint64_t*)0x7fff001fed50 = v3639;

    // 0x1822e5729: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0x4;
    *(uint8_t*)0x7fff001fed59 = 0xc5;
    *(uint64_t*)0x7fff001fed58 = v3666;

    // 0x1822e573d: mov qword ptr [r10 + rsi], rdi
    *(uint8_t*)0x1821d3e47 = 0x0;
    *(uint8_t*)0x1821d3e46 = 0x0;
    *(uint8_t*)0x1821d3e45 = 0x0;
    *(uint8_t*)0x1821d3e44 = 0x0;
    *(uint8_t*)0x1821d3e43 = 0xff;
    *(uint8_t*)0x1821d3e42 = 0x4;
    *(uint8_t*)0x1821d3e41 = 0xc5;
    *(uint64_t*)0x1821d3e40 = v3685;

    // 0x1822e5779: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x836c4fa385c42bdb;

    // 0x1822e578c: cmp r12, r14
    *(bytes<0>*)<sym> = 0x836c4fa385c42bdc;

    // 0x1822e57da: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xbd;
    *(uint64_t*)0x7fff001fed68 = v3058;

    // 0x1822e581d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xbc;
    *(uint8_t*)0x7fff001fed66 = 0xd8;
    *(uint8_t*)0x7fff001fed65 = 0xfe;
    *(uint8_t*)0x7fff001fed64 = 0x67;
    *(uint8_t*)0x7fff001fed63 = 0xa6;
    *(uint8_t*)0x7fff001fed62 = 0xb8;
    *(uint8_t*)0x7fff001fed61 = 0x82;
    *(uint64_t*)0x7fff001fed60 = v3927;

    // 0x1822e584a: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x1822e585f: mov qword ptr [r14 + rsi], r10
    *(uint8_t*)0x1821d3e4f = 0x0;
    *(uint8_t*)0x1821d3e4e = 0x0;
    *(uint8_t*)0x1821d3e4d = 0x0;
    *(uint8_t*)0x1821d3e4c = 0x0;
    *(uint8_t*)0x1821d3e4b = 0x6e;
    *(uint8_t*)0x1821d3e4a = 0xde;
    *(uint8_t*)0x1821d3e49 = 0x25;
    *(uint64_t*)0x1821d3e48 = v4006;

    // 0x1822e5875: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xba;
    *(uint8_t*)0x7fff001fed76 = 0xf0;
    *(uint8_t*)0x7fff001fed75 = 0x98;
    *(uint8_t*)0x7fff001fed74 = 0x9c;
    *(uint8_t*)0x7fff001fed73 = 0xd8;
    *(uint8_t*)0x7fff001fed72 = 0x7b;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v4043;

    // 0x1822e58fa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4206;

    // 0x1822e59d8: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t249;
    *(uint8_t*)0x7fff001fed86 = t250;
    *(uint8_t*)0x7fff001fed85 = t251;
    *(uint8_t*)0x7fff001fed84 = t252;
    *(uint8_t*)0x7fff001fed83 = t253;
    *(uint8_t*)0x7fff001fed82 = t254;
    *(uint8_t*)0x7fff001fed81 = t255;
    *(uint64_t*)0x7fff001fed80 = v4465;

    // 0x1822e5a2e: cmp r14, rcx
    *(bytes<0>*)<sym> = t256;

    // 0x1822e5a39: and ecx, esi
    *(bytes<0>*)<sym> = t257;

    // 0x1822e5a3e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t258;
    *(uint8_t*)0x7fff001fee2e = t259;
    *(uint8_t*)0x7fff001fee2d = t260;
    *(uint8_t*)0x7fff001fee2c = t261;
    *(uint8_t*)0x7fff001fee2b = t262;
    *(uint8_t*)0x7fff001fee2a = t263;
    *(uint8_t*)0x7fff001fee29 = t264;
    *(uint64_t*)0x7fff001fee28 = v4582;

    // 0x1822e5aee: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x20;
    *(uint8_t*)0x7fff001fee1e = 0xa8;
    *(uint8_t*)0x7fff001fee1d = 0x68;
    *(uint8_t*)0x7fff001fee1c = 0x5c;
    *(uint8_t*)0x7fff001fee1b = 0xa8;
    *(uint8_t*)0x7fff001fee1a = 0x1a;
    *(uint8_t*)0x7fff001fee19 = 0x7b;
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x1822e5af8: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4806;

    // 0x1822e5b56: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3bcb60ab0ef1e0fe;

    // 0x1822e5b67: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4931;

    // 0x1822e5b9d: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4990;

    // 0x1822e5bae: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x8c;
    *(uint8_t*)0x7fff001fed8e = 0xaa;
    *(uint8_t*)0x7fff001fed8d = 0xd0;
    *(uint8_t*)0x7fff001fed8c = 0xd0;
    *(uint8_t*)0x7fff001fed8b = 0x92;
    *(uint8_t*)0x7fff001fed8a = 0x56;
    *(uint8_t*)0x7fff001fed89 = 0xf6;
    *(uint64_t*)0x7fff001fed88 = v5019;

    // 0x1822e5c62: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xab;
    *(uint8_t*)0x7fff001fedc6 = 0x60;
    *(uint8_t*)0x7fff001fedc5 = 0xab;
    *(uint8_t*)0x7fff001fedc4 = 0xc2;
    *(uint8_t*)0x7fff001fedc3 = 0xac;
    *(uint8_t*)0x7fff001fedc2 = 0xb1;
    *(uint8_t*)0x7fff001fedc1 = 0x95;
    *(uint64_t*)0x7fff001fedc0 = v5228;

    // 0x1822e5c7d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x3d;
    *(uint8_t*)0x7fff001fedbe = 0x97;
    *(uint8_t*)0x7fff001fedbd = 0xe1;
    *(uint8_t*)0x7fff001fedbc = 0x4d;
    *(uint8_t*)0x7fff001fedbb = 0x4a;
    *(uint8_t*)0x7fff001fedba = 0xc7;
    *(uint8_t*)0x7fff001fedb9 = 0xea;
    *(uint64_t*)0x7fff001fedb8 = v5268;

    // 0x1822e5c97: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5305;

    // 0x1822e5d22: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5460;

    // 0x1822e5e15: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5748;

    // 0x1822e5e62: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x663362cbfbb4f917;

    // 0x1822e5eca: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5860;

    // 0x1822e5ed8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t265;
    *(uint8_t*)0x7fff001fedae = t266;
    *(uint8_t*)0x7fff001fedad = t267;
    *(uint8_t*)0x7fff001fedac = t268;
    *(uint8_t*)0x7fff001fedab = t269;
    *(uint8_t*)0x7fff001fedaa = t270;
    *(uint8_t*)0x7fff001feda9 = t271;
    *(uint64_t*)0x7fff001feda8 = v6008;

    // 0x1822e5f1c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x6e;
    *(uint8_t*)0x7fff001fee26 = 0x50;
    *(uint8_t*)0x7fff001fee25 = 0x35;
    *(uint8_t*)0x7fff001fee24 = 0xba;
    *(uint8_t*)0x7fff001fee23 = 0x9e;
    *(uint8_t*)0x7fff001fee22 = 0x24;
    *(uint8_t*)0x7fff001fee21 = 0x55;
    *(uint64_t*)0x7fff001fee20 = v6085;

    // 0x1822e5f68: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t272;
    *(uint8_t*)0x7fff001fee46 = t273;
    *(uint8_t*)0x7fff001fee45 = t274;
    *(uint8_t*)0x7fff001fee44 = t275;
    *(uint8_t*)0x7fff001fee43 = t276;
    *(uint8_t*)0x7fff001fee42 = t277;
    *(uint8_t*)0x7fff001fee41 = t278;
    *(uint64_t*)0x7fff001fee40 = v6016;

    // 0x1822e5f6b: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v6172;

    // 0x1822e5f96: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6222;

    // 0x1822e5fb5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6257;

    // 0x1822e6025: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6393;

    // 0x1822e606c: mov qword ptr [rdi + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
    *(uint64_t*)0x7fff001fee90 = v6473;

    // 0x1822e60bd: mov qword ptr [rdi + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6598;

    // 0x1822e6120: mov qword ptr [rbx + 0x160], r13
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xff;
    *(uint8_t*)0x7fff001fefa2 = 0x4;
    *(uint8_t*)0x7fff001fefa1 = 0xc5;
    *(uint64_t*)0x7fff001fefa0 = v6741;

    // 0x1822e6174: mov qword ptr [r8 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0xba;
    *(uint8_t*)0x7fff001fefae = 0xf0;
    *(uint8_t*)0x7fff001fefad = 0x98;
    *(uint8_t*)0x7fff001fefac = 0x9c;
    *(uint8_t*)0x7fff001fefab = 0xd8;
    *(uint8_t*)0x7fff001fefaa = 0x7b;
    *(uint8_t*)0x7fff001fefa9 = 0x1b;
    *(uint64_t*)0x7fff001fefa8 = v6866;

    // 0x1822e61de: mov qword ptr [r8 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v6986;

    // 0x1822e621b: mov qword ptr [r8 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t293;
    *(uint8_t*)0x7fff001fefde = t294;
    *(uint8_t*)0x7fff001fefdd = t295;
    *(uint8_t*)0x7fff001fefdc = t296;
    *(uint8_t*)0x7fff001fefdb = t297;
    *(uint8_t*)0x7fff001fefda = t298;
    *(uint8_t*)0x7fff001fefd9 = t299;
    *(uint64_t*)0x7fff001fefd8 = v7049;

    // 0x18221c4f8: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x18221c4fd;

    // 0x18221c505: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x18221c50a;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t300;
    *(uint8_t*)0x7fff001feff6 = t301;
    *(uint8_t*)0x7fff001feff5 = t302;
    *(uint8_t*)0x7fff001feff4 = t303;
    *(uint8_t*)0x7fff001feff3 = t304;
    *(uint8_t*)0x7fff001feff2 = t305;
    *(uint8_t*)0x7fff001feff1 = t306;
    *(uint64_t*)0x7fff001feff0 = v7266;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t307;
    *(uint8_t*)0x7fff001fefee = t308;
    *(uint8_t*)0x7fff001fefed = t309;
    *(uint8_t*)0x7fff001fefec = t310;
    *(uint8_t*)0x7fff001fefeb = t311;
    *(uint8_t*)0x7fff001fefea = t312;
    *(uint8_t*)0x7fff001fefe9 = t313;
    *(uint64_t*)0x7fff001fefe8 = v7256;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t314;
    *(uint8_t*)0x7fff001fefe6 = t315;
    *(uint8_t*)0x7fff001fefe5 = t316;
    *(uint8_t*)0x7fff001fefe4 = t317;
    *(uint8_t*)0x7fff001fefe3 = t318;
    *(uint8_t*)0x7fff001fefe2 = t319;
    *(uint8_t*)0x7fff001fefe1 = t320;
    *(uint64_t*)0x7fff001fefe0 = v7222;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7278;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x8a40801cd0590225;
```
