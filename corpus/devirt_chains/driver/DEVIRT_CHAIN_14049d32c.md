# Devirtualized pseudocode — chain driver_14049d32c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049d32c` |
| seed | `0x103e46af713d4324` |
| insns_emulated | `4000` |
| expected_insns | `1171` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x159e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1090 |
| raw mem_writes | 6879 |
| stmts after lifting | 2519 |
| constant-only writes before fold | 1620 |
| constant-only writes after fold  | 1620 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 843 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xc4
   rdx = 0x7fff001ff030
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15a0
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2794)
    t2 = (v3516 - v2807)
    t3 = (v3943 + v3529)
    t4 = (v3958 + v3950)
    t5 = (v2807 - v4139)
    t6 = (v4149 - v4132)
    t7 = (v4159 + v4151)
    t8 = (v4132 + v4139)
    t9 = (v4193 + v4189)
   t10 = (v4229 - v4222)
   t11 = (v4239 + v4231)
   t12 = (v4222 + v4139)
   t13 = (v4253 + v4249)
   t14 = (v4141 - v4282)
   t15 = (v4297 + v4289)
   t16 = (v4282 + v4139)
   t17 = (v4311 + v4307)
   t18 = (v5551 ^ v5547)
   t19 = (v5553 * v5547)
   t20 = (v5564 >> 0x3c)
   t21 = (v5573 >> 0x20)
   t22 = (v5575 >> (zext<64>(extract<7:0>(v5566)) & 0x3f))
   t23 = (v5591 ^ v5589)
   t24 = (v5593 * v5589)
   t25 = (v5604 >> 0x3c)
   t26 = (v5613 >> 0x20)
   t27 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t28 = (v5582 ^ v5560)
   t29 = (v5629 * v5547)
   t30 = (v5622 ^ v5600)
   t31 = (v5640 * v5589)
   t32 = (v5636 ^ v5647)
   t33 = concat(extract<63:8>(v5677), ((v5692 == 1) ? 0x1 : 0x0))
   t34 = (v5706 ^ v5704)
   t35 = (v5708 * v5704)
   t36 = (v5719 >> 0x3c)
   t37 = (v5728 >> 0x20)
   t38 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
   t39 = (v5737 ^ v5715)
   t40 = (v5769 * v5704)
   t41 = (v5776 ^ v5647)
   t42 = concat(0xed6c1060166bc1, ((v5795 == 1) ? 0x1 : 0x0))
   t43 = (v5805 ^ v5803)
   t44 = (v5807 * v5803)
   t45 = (v5818 >> 0x3c)
   t46 = (v5827 >> 0x20)
   t47 = (v5829 >> (zext<64>(extract<7:0>(v5820)) & 0x3f))
   t48 = (v5836 ^ v5814)
   t49 = (v5858 * v5803)
   t50 = (v5865 ^ v5647)
   t51 = concat(extract<63:8>(v5869), ((v5884 == 1) ? 0x1 : 0x0))
   t52 = (v5894 ^ v5892)
   t53 = (v5896 * v5892)
   t54 = (v5907 >> 0x3c)
   t55 = (v5916 >> 0x20)
   t56 = (v5918 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
   t57 = (v5925 ^ v5903)
   t58 = (v5932 * v5892)
   t59 = (v5939 ^ v5647)
   t60 = (v6008 + v5958)
   t61 = zext<?>(v6049)
   t62 = concat(extract<63:8>(v6050), (((v5795 == 1) ? 0x1 : 0x0) & ((v5692 == 1) ? 0x1 : 0x0)))
   t63 = concat(extract<63:8>(v6050), ((((v5795 == 1) ? 0x1 : 0x0) & ((v5692 == 1) ? 0x1 : 0x0)) & ((v5884 == 1) ? 0x1 : 0x0)))
   t64 = zext<?>(v6067)
   t65 = (v6694 & v3724)
   t66 = (v6675 ^ v6711)
   t67 = (v6718 - v6704)
   t68 = (v6725 + v6733)
   t69 = (v6757 - v6749)
   t70 = (v6759 + v6733)
   t71 = (v6931 - v6924)
   t72 = (v6941 + v6933)
   t73 = (v7081 - v7074)
   t74 = (v7091 + v7083)
   t75 = -(v6711)
   t76 = (v6711 + v7160)
   t77 = (v7174 - v7164)
   t78 = (v7228 + v7178)
   t79 = (v7337 - v7164)
   t80 = (v7361 + v7353)
   t81 = (v7145 - v7379)
   t82 = concat(0x0, ((v5795 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, (((v5795 == 1) ? 0x1 : 0x0) & ((v5884 == 1) ? 0x1 : 0x0)))
   t84 = concat(0x0, ((((v5795 == 1) ? 0x1 : 0x0) & ((v5884 == 1) ? 0x1 : 0x0)) & ((v5692 == 1) ? 0x1 : 0x0)))
   t85 = zext<?>(v7883)
   t86 = (v8320 >> 0x25)
   t87 = (v8322 - v8295)
   t88 = (v8329 + v8337)
   t89 = (v8361 - v8353)
   t90 = (v8363 + v8337)
   t91 = extract<63:56>(v2048)
   t92 = extract<55:48>(v2048)
   t93 = extract<47:40>(v2048)
   t94 = extract<39:32>(v2048)
   t95 = extract<31:24>(v2048)
   t96 = extract<23:16>(v2048)
   t97 = extract<15:8>(v2048)
   t98 = extract<63:56>(v2050)
   t99 = extract<55:48>(v2050)
  t100 = extract<47:40>(v2050)
  t101 = extract<39:32>(v2050)
  t102 = extract<31:24>(v2050)
  t103 = extract<23:16>(v2050)
  t104 = extract<15:8>(v2050)
  t105 = extract<63:56>(v2054)
  t106 = extract<55:48>(v2054)
  t107 = extract<47:40>(v2054)
  t108 = extract<39:32>(v2054)
  t109 = extract<31:24>(v2054)
  t110 = extract<23:16>(v2054)
  t111 = extract<15:8>(v2054)
  t112 = extract<63:56>(v2058)
  t113 = extract<55:48>(v2058)
  t114 = extract<47:40>(v2058)
  t115 = extract<39:32>(v2058)
  t116 = extract<31:24>(v2058)
  t117 = extract<23:16>(v2058)
  t118 = extract<15:8>(v2058)
  t119 = extract<63:56>(v2056)
  t120 = extract<55:48>(v2056)
  t121 = extract<47:40>(v2056)
  t122 = extract<39:32>(v2056)
  t123 = extract<31:24>(v2056)
  t124 = extract<23:16>(v2056)
  t125 = extract<15:8>(v2056)
  t126 = extract<63:56>(v2051)
  t127 = extract<55:48>(v2051)
  t128 = extract<47:40>(v2051)
  t129 = extract<39:32>(v2051)
  t130 = extract<31:24>(v2051)
  t131 = extract<23:16>(v2051)
  t132 = extract<15:8>(v2051)
  t133 = extract<63:56>(v2053)
  t134 = extract<55:48>(v2053)
  t135 = extract<47:40>(v2053)
  t136 = extract<39:32>(v2053)
  t137 = extract<31:24>(v2053)
  t138 = extract<23:16>(v2053)
  t139 = extract<15:8>(v2053)
  t140 = extract<63:56>(v2055)
  t141 = extract<55:48>(v2055)
  t142 = extract<47:40>(v2055)
  t143 = extract<39:32>(v2055)
  t144 = extract<31:24>(v2055)
  t145 = extract<23:16>(v2055)
  t146 = extract<15:8>(v2055)
  t147 = extract<63:56>(v2057)
  t148 = extract<55:48>(v2057)
  t149 = extract<47:40>(v2057)
  t150 = extract<39:32>(v2057)
  t151 = extract<31:24>(v2057)
  t152 = extract<23:16>(v2057)
  t153 = extract<15:8>(v2057)
  t154 = extract<63:56>(v2403)
  t155 = extract<55:48>(v2403)
  t156 = extract<47:40>(v2403)
  t157 = extract<39:32>(v2403)
  t158 = extract<31:24>(v2403)
  t159 = extract<23:16>(v2403)
  t160 = extract<15:8>(v2403)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2049)
  t169 = extract<55:48>(v2049)
  t170 = extract<47:40>(v2049)
  t171 = extract<39:32>(v2049)
  t172 = extract<31:24>(v2049)
  t173 = extract<23:16>(v2049)
  t174 = extract<15:8>(v2049)
  t175 = extract<63:56>(v2794)
  t176 = extract<55:48>(v2794)
  t177 = extract<47:40>(v2794)
  t178 = extract<39:32>(v2794)
  t179 = extract<31:24>(v2794)
  t180 = extract<23:16>(v2794)
  t181 = extract<15:8>(v2794)
  t182 = extract<63:56>(v3516)
  t183 = extract<55:48>(v3516)
  t184 = extract<47:40>(v3516)
  t185 = extract<39:32>(v3516)
  t186 = extract<31:24>(v3516)
  t187 = extract<23:16>(v3516)
  t188 = extract<15:8>(v3516)
  t189 = extract<63:56>(v3659)
  t190 = extract<55:48>(v3659)
  t191 = extract<47:40>(v3659)
  t192 = extract<39:32>(v3659)
  t193 = extract<31:24>(v3659)
  t194 = extract<23:16>(v3659)
  t195 = extract<15:8>(v3659)
  t196 = extract<63:56>(v3672)
  t197 = extract<55:48>(v3672)
  t198 = extract<47:40>(v3672)
  t199 = extract<39:32>(v3672)
  t200 = extract<31:24>(v3672)
  t201 = extract<23:16>(v3672)
  t202 = extract<15:8>(v3672)
  t203 = extract<63:56>(v3685)
  t204 = extract<55:48>(v3685)
  t205 = extract<47:40>(v3685)
  t206 = extract<39:32>(v3685)
  t207 = extract<31:24>(v3685)
  t208 = extract<23:16>(v3685)
  t209 = extract<15:8>(v3685)
  t210 = extract<63:56>(v3711)
  t211 = extract<55:48>(v3711)
  t212 = extract<47:40>(v3711)
  t213 = extract<39:32>(v3711)
  t214 = extract<31:24>(v3711)
  t215 = extract<23:16>(v3711)
  t216 = extract<15:8>(v3711)
  t217 = extract<63:56>(v3724)
  t218 = extract<55:48>(v3724)
  t219 = extract<47:40>(v3724)
  t220 = extract<39:32>(v3724)
  t221 = extract<31:24>(v3724)
  t222 = extract<23:16>(v3724)
  t223 = extract<15:8>(v3724)
  t224 = extract<63:56>(v3737)
  t225 = extract<55:48>(v3737)
  t226 = extract<47:40>(v3737)
  t227 = extract<39:32>(v3737)
  t228 = extract<31:24>(v3737)
  t229 = extract<23:16>(v3737)
  t230 = extract<15:8>(v3737)
  t231 = extract<63:56>(v3776)
  t232 = extract<55:48>(v3776)
  t233 = extract<47:40>(v3776)
  t234 = extract<39:32>(v3776)
  t235 = extract<31:24>(v3776)
  t236 = extract<23:16>(v3776)
  t237 = extract<15:8>(v3776)
  t238 = extract<63:56>(v4201)
  t239 = extract<55:48>(v4201)
  t240 = extract<47:40>(v4201)
  t241 = extract<39:32>(v4201)
  t242 = extract<31:24>(v4201)
  t243 = extract<23:16>(v4201)
  t244 = extract<15:8>(v4201)
  t245 = extract<63:56>(v4261)
  t246 = extract<55:48>(v4261)
  t247 = extract<47:40>(v4261)
  t248 = extract<39:32>(v4261)
  t249 = extract<31:24>(v4261)
  t250 = extract<23:16>(v4261)
  t251 = extract<15:8>(v4261)
  t252 = extract<63:56>(v4319)
  t253 = extract<55:48>(v4319)
  t254 = extract<47:40>(v4319)
  t255 = extract<39:32>(v4319)
  t256 = extract<31:24>(v4319)
  t257 = extract<23:16>(v4319)
  t258 = extract<15:8>(v4319)
  t259 = (v5677 - v5684)
  t260 = (v5780 - v5787)
  t261 = ((v5795 == 1) ? 0x1 : 0x0)
  t262 = (v5869 - v5876)
  t263 = extract<31:0>(v5797)
  t264 = ((((v5795 == 1) ? 0x1 : 0x0) & ((v5692 == 1) ? 0x1 : 0x0)) & ((v5884 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v6066)
  t266 = extract<63:56>(v7251)
  t267 = extract<55:48>(v7251)
  t268 = extract<47:40>(v7251)
  t269 = extract<39:32>(v7251)
  t270 = extract<31:24>(v7251)
  t271 = extract<23:16>(v7251)
  t272 = extract<15:8>(v7251)
  t273 = extract<63:56>(v7419)
  t274 = extract<55:48>(v7419)
  t275 = extract<47:40>(v7419)
  t276 = extract<39:32>(v7419)
  t277 = extract<31:24>(v7419)
  t278 = extract<23:16>(v7419)
  t279 = extract<15:8>(v7419)
  t280 = ((((v5795 == 1) ? 0x1 : 0x0) & ((v5884 == 1) ? 0x1 : 0x0)) & ((v5692 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v7882)
  t282 = extract<63:56>(v8061)
  t283 = extract<55:48>(v8061)
  t284 = extract<47:40>(v8061)
  t285 = extract<39:32>(v8061)
  t286 = extract<31:24>(v8061)
  t287 = extract<23:16>(v8061)
  t288 = extract<15:8>(v8061)
  t289 = extract<63:56>(v8195)
  t290 = extract<55:48>(v8195)
  t291 = extract<47:40>(v8195)
  t292 = extract<39:32>(v8195)
  t293 = extract<31:24>(v8195)
  t294 = extract<23:16>(v8195)
  t295 = extract<15:8>(v8195)
  t296 = extract<7:0>(v8819)
  t297 = (0x2 * extract<7:0>(v8819))
  t298 = (0x3 * extract<7:0>(v8819))
  t299 = (0x4 * extract<7:0>(v8819))
  t300 = (0x5 * extract<7:0>(v8819))
  t301 = (0x6 * extract<7:0>(v8819))
  t302 = (0x7 * extract<7:0>(v8819))
  t303 = (0x8 * extract<7:0>(v8819))
  t304 = (0x9 * extract<7:0>(v8819))
  t305 = (0xa * extract<7:0>(v8819))
  t306 = (0xb * extract<7:0>(v8819))
  t307 = (0xc * extract<7:0>(v8819))
  t308 = (0xd * extract<7:0>(v8819))
  t309 = (0xe * extract<7:0>(v8819))
  t310 = (0xf * extract<7:0>(v8819))
  t311 = (0x10 * extract<7:0>(v8819))
  t312 = (0x11 * extract<7:0>(v8819))
  t313 = (0x12 * extract<7:0>(v8819))
  t314 = (0x13 * extract<7:0>(v8819))
  t315 = (0x14 * extract<7:0>(v8819))
  t316 = (0x15 * extract<7:0>(v8819))
  t317 = (0x16 * extract<7:0>(v8819))
  t318 = (0x17 * extract<7:0>(v8819))
  t319 = (0x18 * extract<7:0>(v8819))
  t320 = (0x19 * extract<7:0>(v8819))
  t321 = (0x1a * extract<7:0>(v8819))
  t322 = (0x1b * extract<7:0>(v8819))
  t323 = (0x1c * extract<7:0>(v8819))
  t324 = (0x1d * extract<7:0>(v8819))
  t325 = (0x1e * extract<7:0>(v8819))
  t326 = (0x1f * extract<7:0>(v8819))
  t327 = (0x20 * extract<7:0>(v8819))
  t328 = (0x21 * extract<7:0>(v8819))
  t329 = (0x22 * extract<7:0>(v8819))
  t330 = (0x23 * extract<7:0>(v8819))
  t331 = (0x24 * extract<7:0>(v8819))
  t332 = (0x25 * extract<7:0>(v8819))
  t333 = (0x26 * extract<7:0>(v8819))
  t334 = (0x27 * extract<7:0>(v8819))
  t335 = (0x28 * extract<7:0>(v8819))
  t336 = (0x29 * extract<7:0>(v8819))
  t337 = (0x2a * extract<7:0>(v8819))
  t338 = (0x2b * extract<7:0>(v8819))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14170e10e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ebaece: mov rbp, rsp
    rbp = v2770;

    // 0x141ebaed8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141ebaee0: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141ebaef3: mov rdx, r10
    rdx = v2807;

    // 0x141ebaef6: sub rdx, rcx
    rdx = t1;

    // 0x141ebaef9: mov rsi, rdx
    rsi = v2811;

    // 0x141ebaefc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141ebaf82: mov rsi, rax
    rsi = v2792;

    // 0x141ebaf9c: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141ebafae: mov rdx, r13
    rdx = v3008;

    // 0x141ebafb1: xor rdx, r15
    rdx = v3010;

    // 0x141ebafb8: mov rcx, rdx
    rcx = v3021;

    // 0x141ebafbf: mov rbx, rdx
    rbx = v3021;

    // 0x141ebafdd: mov r12, r13
    r12 = v3008;

    // 0x141ebafe0: xor r12, rdx
    r12 = v3057;

    // 0x141ebafe7: mov rcx, r12
    rcx = v3079;

    // 0x141ebafee: mov rax, r12
    rax = v3079;

    // 0x141ebb02b: mov rbx, r13
    rbx = v3008;

    // 0x141ebb032: xor rbx, rdx
    rbx = v3158;

    // 0x141ebb039: mov rcx, rbx
    rcx = v3180;

    // 0x141ebb040: mov r15, rbx
    r15 = v3180;

    // 0x141ebb06a: mov r12, rdx
    r12 = v3255;

    // 0x141ebb07e: xor r13, rdx
    r13 = v3270;

    // 0x141ebb085: mov rcx, r13
    rcx = v3279;

    // 0x141ebb08c: mov r15, r13
    r15 = v3279;

    // 0x141ebb0bb: mov rbx, rsi
    rbx = v2977;

    // 0x141ebb0d4: imul r11, r12
    r11 = v3000;

    // 0x141ebb0d8: mov r13, r12
    r13 = v3387;

    // 0x141ebb12f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2958;

    // 0x141ebb143: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2673;

    // 0x141ebb14a: mov r9, qword ptr [rsi + 0x50]
    r9 = v2054;

    // 0x141ebb152: sub r9, r10
    r9 = t2;

    // 0x141ebb155: mov r8, qword ptr [rbp - 0x68]
    r8 = v2870;

    // 0x141ebb159: mov rax, r8
    rax = v3537;

    // 0x141ebb163: sub rdx, rax
    rdx = v3545;

    // 0x141ebb173: imul r11, r13
    r11 = v3506;

    // 0x141ebb17a: add rax, r10
    rax = v2807;

    // 0x141ebb1b0: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x141ebb1ba: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x141ebb1c5: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x141ebb1d0: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x141ebb1db: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x141ebb1e9: mov rdx, qword ptr [rsi + 0xe8]
    rdx = v2051;

    // 0x141ebb1f7: mov rdx, qword ptr [rsi + 0x150]
    rdx = v2403;

    // 0x141ebb205: mov rdx, qword ptr [rsi + 0x158]
    rdx = v2059;

    // 0x141ebb22f: mov rdx, qword ptr [rsi + 0x170]
    rdx = v2049;

    // 0x141ebb23d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2794;

    // 0x141ebb241: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2883;

    // 0x141ebb26f: mov r11, rdx
    r11 = v3830;

    // 0x141ebb2a8: add r11, rax
    r11 = v3838;

    // 0x141ebb2b2: adc rsi, rdx
    rsi = v3865;

    // 0x141ebb2c6: add rax, r9
    rax = t3;

    // 0x141ebb2d3: add r12, rax
    r12 = t4;

    // 0x141ebb2e3: mov r9, qword ptr [rbp - 0x10]
    r9 = v2958;

    // 0x141ebb2e7: mov rdx, r9
    rdx = v3977;

    // 0x141ebb301: sub rax, r12
    rax = v3999;

    // 0x141ebb311: mov r8, qword ptr [rbp - 0x18]
    r8 = v3387;

    // 0x141ebb315: imul r15, r8
    r15 = v3991;

    // 0x141ebb31c: mov rsi, rdx
    rsi = v4035;

    // 0x141ebb35d: add rcx, rbx
    rcx = v4091;

    // 0x141ebb364: add r12, r10
    r12 = v2807;

    // 0x141ebb374: mov r11, qword ptr [rbp - 0x60]
    r11 = v3516;

    // 0x141ebb378: sub r10, r11
    r10 = t5;

    // 0x141ebb37b: mov rax, r10
    rax = v4141;

    // 0x141ebb37e: sub rax, rcx
    rax = t6;

    // 0x141ebb38b: add rdx, rax
    rdx = t7;

    // 0x141ebb38e: mov rax, qword ptr [rbp - 0xf0]
    rax = v2840;

    // 0x141ebb395: or rax, rdi
    rax = v4169;

    // 0x141ebb39f: imul rdx, rax
    rdx = v4161;

    // 0x141ebb3a3: add rcx, r11
    rcx = t8;

    // 0x141ebb3a6: add rcx, rdx
    rcx = t9;

    // 0x141ebb3bd: mov rdx, r10
    rdx = v4141;

    // 0x141ebb3c0: sub rdx, rcx
    rdx = t10;

    // 0x141ebb3cd: add rbx, rdx
    rbx = t11;

    // 0x141ebb3d0: imul rbx, rax
    rbx = v4241;

    // 0x141ebb3d4: add rcx, r11
    rcx = t12;

    // 0x141ebb3d7: add rcx, rbx
    rcx = t13;

    // 0x141ebb3ee: sub r10, rcx
    r10 = t14;

    // 0x141ebb3fb: add rdx, r10
    rdx = t15;

    // 0x141ebb3fe: imul rdx, rax
    rdx = v4299;

    // 0x141ebb402: add rcx, r11
    rcx = t16;

    // 0x141ebb405: add rcx, rdx
    rcx = t17;

    // 0x141ebb41c: mov rax, r9
    rax = v3977;

    // 0x141ebb43d: mov rdx, rax
    rdx = v4367;

    // 0x141ebb440: mov r11, rax
    r11 = v4367;

    // 0x141ebb443: xor rdx, r15
    rdx = v4369;

    // 0x141ebb44a: mov rcx, rdx
    rcx = v4382;

    // 0x141ebb451: mov r9, rdx
    r9 = v4382;

    // 0x141ebb458: shr r9, cl
    r9 = v4397;

    // 0x141ebb468: xor rax, rdx
    rax = v4418;

    // 0x141ebb46f: mov rcx, rax
    rcx = v4427;

    // 0x141ebb476: mov r13, rax
    r13 = v4427;

    // 0x141ebb4f5: mov rdx, r11
    rdx = v4373;

    // 0x141ebb4f8: xor rdx, rax
    rdx = v4592;

    // 0x141ebb4ff: mov rcx, rdx
    rcx = v4614;

    // 0x141ebb506: mov r15, rdx
    r15 = v4614;

    // 0x141ebb536: mov r15, r11
    r15 = v4373;

    // 0x141ebb539: xor r15, rax
    r15 = v4680;

    // 0x141ebb540: mov rcx, r15
    rcx = v4691;

    // 0x141ebb547: mov r13, r15
    r13 = v4691;

    // 0x141ebb575: mov rax, rcx
    rax = v4769;

    // 0x141ebb595: imul r10, r11
    r10 = v4359;

    // 0x141ebb5a9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2958;

    // 0x141ebb5bd: imul rdx, r8
    rdx = v4844;

    // 0x141ebb5c7: mov r13, qword ptr [rbp - 0x68]
    r13 = v2870;

    // 0x141ebb5cf: sub rax, rcx
    rax = v4864;

    // 0x141ebb5e6: add rsi, rcx
    rsi = v4896;

    // 0x141ebb5e9: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2945;

    // 0x141ebb5f4: add rsi, rdx
    rsi = v4904;

    // 0x141ebb619: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3793;

    // 0x141ebb61d: sub rax, rsi
    rax = v4957;

    // 0x141ebb631: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3737;

    // 0x141ebb638: sub rdx, rsi
    rdx = v4989;

    // 0x141ebb63b: sub rdx, rcx
    rdx = v4991;

    // 0x141ebb642: add rdx, rcx
    rdx = v4985;

    // 0x141ebb645: add rdx, rsi
    rdx = v4965;

    // 0x141ebb659: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3008;

    // 0x141ebb65d: mov r15, rdi
    r15 = v5040;

    // 0x141ebb660: xor r15, r10
    r15 = v5038;

    // 0x141ebb667: mov rcx, r15
    rcx = v5051;

    // 0x141ebb66e: mov rbx, r15
    rbx = v5051;

    // 0x141ebb682: mov rdx, rdi
    rdx = v5040;

    // 0x141ebb685: mov rsi, rdi
    rsi = v5040;

    // 0x141ebb688: xor rdx, rax
    rdx = v5080;

    // 0x141ebb68f: mov rcx, rdx
    rcx = v5093;

    // 0x141ebb696: mov rdi, rdx
    rdi = v5093;

    // 0x141ebb6c8: mov rdx, rsi
    rdx = v5084;

    // 0x141ebb6cb: xor rdx, rax
    rdx = v5161;

    // 0x141ebb6d2: mov rcx, rdx
    rcx = v5172;

    // 0x141ebb6d9: mov rbx, rdx
    rbx = v5172;

    // 0x141ebb704: mov rbx, rsi
    rbx = v5084;

    // 0x141ebb707: xor rbx, rdx
    rbx = v5228;

    // 0x141ebb70e: mov rcx, rbx
    rcx = v5239;

    // 0x141ebb715: mov r15, rbx
    r15 = v5239;

    // 0x141ebb748: mov rdx, rsi
    rdx = v5084;

    // 0x141ebb74b: xor rdx, rax
    rdx = v5311;

    // 0x141ebb752: mov rcx, rdx
    rcx = v5322;

    // 0x141ebb759: mov r15, rdx
    r15 = v5322;

    // 0x141ebb760: shr r15, cl
    r15 = v5337;

    // 0x141ebb78a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4373;

    // 0x141ebb78e: xor rdx, rax
    rdx = v5388;

    // 0x141ebb795: mov rcx, rdx
    rcx = v5399;

    // 0x141ebb79c: mov rdi, rdx
    rdi = v5399;

    // 0x141ebb7b9: mov rcx, rdi
    rcx = v5457;

    // 0x141ebb7c7: mov r8, r13
    r8 = v4872;

    // 0x141ebb7da: sub rdi, r10
    rdi = v5492;

    // 0x141ebb7eb: add rdi, r10
    rdi = v5477;

    // 0x141ebb7ee: mov rax, rcx
    rax = v5464;

    // 0x141ebb7f1: sub rax, rdi
    rax = v5527;

    // 0x141ebb80b: mov r15, qword ptr [rbp - 0x58]
    r15 = v3685;

    // 0x141ebb80f: mov rax, r15
    rax = v5549;

    // 0x141ebb812: xor rax, r13
    rax = t18;

    // 0x141ebb815: imul rax, r13
    rax = t19;

    // 0x141ebb819: mov rcx, rax
    rcx = v5560;

    // 0x141ebb81c: shr rcx, 0x3c
    rcx = t20;

    // 0x141ebb820: mov rbx, rax
    rbx = v5560;

    // 0x141ebb823: shr rbx, 0x20
    rbx = t21;

    // 0x141ebb827: shr rbx, cl
    rbx = t22;

    // 0x141ebb834: mov r10, r15
    r10 = v5549;

    // 0x141ebb837: xor r10, rsi
    r10 = t23;

    // 0x141ebb83a: imul r10, rsi
    r10 = t24;

    // 0x141ebb83e: mov rcx, r10
    rcx = v5600;

    // 0x141ebb841: shr rcx, 0x3c
    rcx = t25;

    // 0x141ebb845: mov rdx, r10
    rdx = v5600;

    // 0x141ebb848: shr rdx, 0x20
    rdx = t26;

    // 0x141ebb84c: shr rdx, cl
    rdx = t27;

    // 0x141ebb84f: xor rbx, rax
    rbx = t28;

    // 0x141ebb852: imul rbx, r13
    rbx = t29;

    // 0x141ebb856: xor rdx, r10
    rdx = t30;

    // 0x141ebb859: imul rdx, rsi
    rdx = t31;

    // 0x141ebb85d: mov rax, r11
    rax = v4804;

    // 0x141ebb867: mov r11, r8
    r11 = v5481;

    // 0x141ebb86e: xor rbx, rdx
    rbx = t32;

    // 0x141ebb88b: sete bl
    rbx = t33;

    // 0x141ebb89b: mov rsi, r15
    rsi = v5549;

    // 0x141ebb89e: xor rsi, rax
    rsi = t34;

    // 0x141ebb8a1: imul rsi, rax
    rsi = t35;

    // 0x141ebb8a5: mov rcx, rsi
    rcx = v5715;

    // 0x141ebb8a8: shr rcx, 0x3c
    rcx = t36;

    // 0x141ebb8ac: mov r10, rsi
    r10 = v5715;

    // 0x141ebb8af: shr r10, 0x20
    r10 = t37;

    // 0x141ebb8b3: shr r10, cl
    r10 = t38;

    // 0x141ebb8b9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3583;

    // 0x141ebb8bd: mov r8, qword ptr [rbp - 0x38]
    r8 = v3602;

    // 0x141ebb8c6: xor r10, rsi
    r10 = t39;

    // 0x141ebb8c9: imul r10, rax
    r10 = t40;

    // 0x141ebb8cd: xor r10, rdx
    r10 = t41;

    // 0x141ebb8dd: sete r9b
    r9 = t42;

    // 0x141ebb8ef: mov rsi, r15
    rsi = v5549;

    // 0x141ebb8f2: xor rsi, rax
    rsi = t43;

    // 0x141ebb8f5: imul rsi, rax
    rsi = t44;

    // 0x141ebb8f9: mov rcx, rsi
    rcx = v5814;

    // 0x141ebb8fc: shr rcx, 0x3c
    rcx = t45;

    // 0x141ebb900: mov r10, rsi
    r10 = v5814;

    // 0x141ebb903: shr r10, 0x20
    r10 = t46;

    // 0x141ebb907: shr r10, cl
    r10 = t47;

    // 0x141ebb90a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4103;

    // 0x141ebb90e: mov r8, qword ptr [rbp - 0x70]
    r8 = v4471;

    // 0x141ebb916: xor r10, rsi
    r10 = t48;

    // 0x141ebb919: imul r10, rax
    r10 = t49;

    // 0x141ebb91d: xor r10, rdx
    r10 = t50;

    // 0x141ebb92d: sete r10b
    r10 = t51;

    // 0x141ebb93f: mov rsi, r15
    rsi = v5549;

    // 0x141ebb942: xor rsi, rax
    rsi = t52;

    // 0x141ebb945: imul rsi, rax
    rsi = t53;

    // 0x141ebb949: mov rcx, rsi
    rcx = v5903;

    // 0x141ebb94c: shr rcx, 0x3c
    rcx = t54;

    // 0x141ebb950: mov r8, rsi
    r8 = v5903;

    // 0x141ebb953: shr r8, 0x20
    r8 = t55;

    // 0x141ebb957: shr r8, cl
    r8 = t56;

    // 0x141ebb95a: xor r8, rsi
    r8 = t57;

    // 0x141ebb95d: imul r8, rax
    r8 = t58;

    // 0x141ebb961: xor r8, rdx
    r8 = t59;

    // 0x141ebb964: add r14, rdi
    r14 = v5519;

    // 0x141ebb967: sub r8, r14
    r8 = v5943;

    // 0x141ebb974: mov r15, qword ptr [rbp - 0x20]
    r15 = v3008;

    // 0x141ebb978: mov rdx, r15
    rdx = v5968;

    // 0x141ebb97b: xor rdx, rax
    rdx = v5966;

    // 0x141ebb982: mov rcx, rdx
    rcx = v5979;

    // 0x141ebb989: mov rsi, rdx
    rsi = v5979;

    // 0x141ebb99d: add rdi, r8
    rdi = t60;

    // 0x141ebb9ab: mov rcx, rsi
    rcx = v6029;

    // 0x141ebb9b5: mov eax, r9d
    rax = t61;

    // 0x141ebb9b8: and al, bl
    rax = t62;

    // 0x141ebb9ba: and al, r10b
    rax = t63;

    // 0x141ebb9bd: movzx eax, al
    rax = t64;

    // 0x141ebb9cb: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2945;

    // 0x141ebb9e8: sub r8, rsi
    r8 = v6105;

    // 0x141ebb9f6: mov rax, rcx
    rax = v6036;

    // 0x141ebb9f9: sub rax, r14
    rax = v6132;

    // 0x141ebb9fc: sub rax, rdi
    rax = v6134;

    // 0x141ebb9ff: sub rax, r8
    rax = v6142;

    // 0x141ebba19: mov rax, r15
    rax = v5968;

    // 0x141ebba1c: xor rax, r11
    rax = v6168;

    // 0x141ebba23: mov rcx, rax
    rcx = v6179;

    // 0x141ebba2a: mov r12, rax
    r12 = v6179;

    // 0x141ebba3e: mov r13, r15
    r13 = v5968;

    // 0x141ebba41: xor r13, rdx
    r13 = v6208;

    // 0x141ebba48: mov rcx, r13
    rcx = v6219;

    // 0x141ebba4f: mov r10, r13
    r10 = v6219;

    // 0x141ebba67: mov rax, qword ptr [rbp - 0x18]
    rax = v3387;

    // 0x141ebba96: mov rdx, r15
    rdx = v5968;

    // 0x141ebba99: xor rdx, rax
    rdx = v6320;

    // 0x141ebbaa0: mov rcx, rdx
    rcx = v6331;

    // 0x141ebbaa7: mov r13, rdx
    r13 = v6331;

    // 0x141ebbadc: mov rdx, r15
    rdx = v5968;

    // 0x141ebbadf: xor rdx, rax
    rdx = v6404;

    // 0x141ebbae6: mov rcx, rdx
    rcx = v6415;

    // 0x141ebbaed: mov r13, rdx
    r13 = v6415;

    // 0x141ebbb1c: mov rbx, rax
    rbx = v6483;

    // 0x141ebbb29: mov rdx, r15
    rdx = v5968;

    // 0x141ebbb2c: xor rdx, rax
    rdx = v6492;

    // 0x141ebbb33: mov rcx, rdx
    rcx = v6503;

    // 0x141ebbb3a: mov r11, rdx
    r11 = v6503;

    // 0x141ebbb4e: sub r11, r14
    r11 = v6543;

    // 0x141ebbb51: sub r11, rdi
    r11 = v6550;

    // 0x141ebbb54: sub r11, r8
    r11 = v6558;

    // 0x141ebbb57: sub r11, r9
    r11 = v6566;

    // 0x141ebbb67: add rsi, qword ptr [rbp - 0x120]
    rsi = v3646;

    // 0x141ebbb6e: add rsi, r8
    rsi = v6592;

    // 0x141ebbb71: add rsi, r9
    rsi = v6600;

    // 0x141ebbb85: mov r12, rbx
    r12 = v6490;

    // 0x141ebbb8c: add rcx, rax
    rcx = v6618;

    // 0x141ebbb9d: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2821;

    // 0x141ebbbdb: and rax, qword ptr [rbp - 0x110]
    rax = t65;

    // 0x141ebbbe2: xor rcx, rax
    rcx = t66;

    // 0x141ebbbe5: sub rcx, rdx
    rcx = t67;

    // 0x141ebbbf2: add rcx, rsi
    rcx = t68;

    // 0x141ebbbf5: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5502;

    // 0x141ebbc00: add rcx, rdx
    rcx = v6704;

    // 0x141ebbc03: mov r8, qword ptr [rbp - 0x90]
    r8 = v3659;

    // 0x141ebbc0a: sub r8, rcx
    r8 = t69;

    // 0x141ebbc0d: add r8, rsi
    r8 = t70;

    // 0x141ebbc10: mov r10, qword ptr [rbp - 0x48]
    r10 = v5653;

    // 0x141ebbc14: mov r14, r10
    r14 = v6775;

    // 0x141ebbc17: mov r11, qword ptr [rbp - 0x50]
    r11 = v6070;

    // 0x141ebbc1b: or r14, r11
    r14 = v6779;

    // 0x141ebbc1e: mov rsi, r14
    rsi = v6781;

    // 0x141ebbc39: sub rdx, rsi
    rdx = v6814;

    // 0x141ebbc49: sub r8, rsi
    r8 = v6767;

    // 0x141ebbc4c: add rsi, rcx
    rsi = v6749;

    // 0x141ebbc4f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6115;

    // 0x141ebbc57: sub r8, rdi
    r8 = v6840;

    // 0x141ebbc5a: add rsi, rdi
    rsi = v6848;

    // 0x141ebbc6a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6272;

    // 0x141ebbc6e: or rcx, r12
    rcx = v6630;

    // 0x141ebbc75: mov rdi, rcx
    rdi = v6890;

    // 0x141ebbc78: add rdx, r8
    rdx = v6880;

    // 0x141ebbc8f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3672;

    // 0x141ebbc96: sub rsi, rcx
    rsi = t71;

    // 0x141ebbca3: add rdx, rsi
    rdx = t72;

    // 0x141ebbcb3: mov rcx, r9
    rcx = v6743;

    // 0x141ebbcb6: or rcx, rbx
    rcx = v6856;

    // 0x141ebbcb9: mov r12, rbx
    r12 = v6856;

    // 0x141ebbcbc: or rcx, r11
    rcx = v6779;

    // 0x141ebbcbf: mov r8, rdi
    r8 = v6901;

    // 0x141ebbcc9: or rcx, rdi
    rcx = v6901;

    // 0x141ebbccc: or rcx, r10
    rcx = v6775;

    // 0x141ebbcd3: add rsi, rdx
    rsi = v6953;

    // 0x141ebbce2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3685;

    // 0x141ebbce6: sub rdi, r15
    rdi = v7033;

    // 0x141ebbcef: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2915;

    // 0x141ebbcf6: or rbx, rsi
    rbx = v7052;

    // 0x141ebbcf9: or rbx, r8
    rbx = v7054;

    // 0x141ebbcfc: imul rbx, rdi
    rbx = v7035;

    // 0x141ebbd0d: mov r8, qword ptr [rbp - 0x170]
    r8 = v3711;

    // 0x141ebbd14: sub r8, rdx
    r8 = t73;

    // 0x141ebbd21: add rdi, r8
    rdi = t74;

    // 0x141ebbd35: add rcx, rdi
    rcx = v7101;

    // 0x141ebbd3c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2840;

    // 0x141ebbd43: or r10, rsi
    r10 = v7134;

    // 0x141ebbd46: mov rcx, r15
    rcx = v5968;

    // 0x141ebbd49: sub r15, rax
    r15 = t75;

    // 0x141ebbd4c: or r10, r14
    r10 = v7136;

    // 0x141ebbd4f: imul r10, r15
    r10 = v7145;

    // 0x141ebbd53: add rax, r10
    rax = t76;

    // 0x141ebbd68: sub rdx, rax
    rdx = t77;

    // 0x141ebbd75: mov r9, rcx
    r9 = v7143;

    // 0x141ebbd78: mov r11, rcx
    r11 = v7143;

    // 0x141ebbd7b: xor r9, r8
    r9 = v7186;

    // 0x141ebbd82: mov rcx, r9
    rcx = v7199;

    // 0x141ebbd89: mov rdi, r9
    rdi = v7199;

    // 0x141ebbd9d: add rsi, rdx
    rsi = t78;

    // 0x141ebbda7: mov r9, r11
    r9 = v7190;

    // 0x141ebbdaa: add rbx, r11
    rbx = v7068;

    // 0x141ebbdbe: xor r9, rdx
    r9 = v7270;

    // 0x141ebbdc5: mov rcx, r9
    rcx = v7279;

    // 0x141ebbdcc: mov r8, r9
    r8 = v7279;

    // 0x141ebbdff: sub rdx, rax
    rdx = t79;

    // 0x141ebbe02: sub rdx, rsi
    rdx = v7345;

    // 0x141ebbe0f: add rcx, rdx
    rcx = t80;

    // 0x141ebbe12: add rax, rsi
    rax = v7164;

    // 0x141ebbe15: add rsi, r10
    rsi = v7160;

    // 0x141ebbe18: sub r15, rsi
    r15 = t81;

    // 0x141ebbe20: add rax, rcx
    rax = v7371;

    // 0x141ebbe23: sub r15, rcx
    r15 = v7387;

    // 0x141ebbe2b: add r15, rax
    r15 = v7399;

    // 0x141ebbe32: mov r10, r13
    r10 = v6664;

    // 0x141ebbe3b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3763;

    // 0x141ebbe42: mov rdi, rdx
    rdi = v7449;

    // 0x141ebbe4e: mov r15, qword ptr [rbp - 0x178]
    r15 = v3750;

    // 0x141ebbe55: sbb r9, r15
    r9 = v7461;

    // 0x141ebbe62: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4201;

    // 0x141ebbe74: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3838;

    // 0x141ebbe78: sub rcx, rdx
    rcx = v7486;

    // 0x141ebbe7b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3865;

    // 0x141ebbe7f: sbb rsi, r15
    rsi = v7496;

    // 0x141ebbe92: mov r13, rcx
    r13 = v7521;

    // 0x141ebbe95: add r13, rdx
    r13 = v7449;

    // 0x141ebbe98: mov r11, rsi
    r11 = v7506;

    // 0x141ebbe9e: mov r8, rcx
    r8 = v7521;

    // 0x141ebbeb5: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4261;

    // 0x141ebbec8: sub rdi, rcx
    rdi = v7453;

    // 0x141ebbecb: sbb r9, rsi
    r9 = v7465;

    // 0x141ebbed8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4373;

    // 0x141ebbedc: mov r14, rdx
    r14 = v7612;

    // 0x141ebbedf: xor r14, rbx
    r14 = v7610;

    // 0x141ebbee6: mov rcx, r14
    rcx = v7623;

    // 0x141ebbeed: mov rax, r14
    rax = v7623;

    // 0x141ebbf01: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4319;

    // 0x141ebbf21: xor rdx, rbx
    rdx = v7673;

    // 0x141ebbf28: mov rcx, rdx
    rcx = v7682;

    // 0x141ebbf2f: mov r14, rdx
    r14 = v7682;

    // 0x141ebbf5a: mov rax, rcx
    rax = v7731;

    // 0x141ebbf7e: add rax, rdi
    rax = v7742;

    // 0x141ebbf81: adc r14, r9
    r14 = v7763;

    // 0x141ebbfa8: mov rax, qword ptr [rbp - 0x140]
    rax = v4918;

    // 0x141ebbfaf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5019;

    // 0x141ebbfba: mov rax, qword ptr [rbp - 0x150]
    rax = v4769;

    // 0x141ebbfc1: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2870;

    // 0x141ebbfd5: add r13, rsi
    r13 = v7846;

    // 0x141ebbfdb: mov al, byte ptr [rbp - 1]
    rax = t82;

    // 0x141ebbfde: and al, byte ptr [rbp - 0x78]
    rax = t83;

    // 0x141ebbfe1: and al, byte ptr [rbp - 0x80]
    rax = t84;

    // 0x141ebbfe4: movzx r14d, al
    r14 = t85;

    // 0x141ebbfeb: add rcx, rdi
    rcx = v7731;

    // 0x141ebbff8: adc rax, r9
    rax = v7901;

    // 0x141ebbffb: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x141ebc002: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6643;

    // 0x141ebc00a: sub rcx, rsi
    rcx = v7893;

    // 0x141ebc00d: sbb rax, rdx
    rax = v7903;

    // 0x141ebc010: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6903;

    // 0x141ebc03e: add r13, rdi
    r13 = v7979;

    // 0x141ebc047: mov rbx, r10
    rbx = v7438;

    // 0x141ebc04a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2945;

    // 0x141ebc054: mov r9, qword ptr [rbp - 0x100]
    r9 = v3445;

    // 0x141ebc05b: sub r9, qword ptr [rbp - 0xe8]
    r9 = v8012;

    // 0x141ebc062: mov r14, qword ptr [rbp - 0x108]
    r14 = v3466;

    // 0x141ebc069: sbb r14, r15
    r14 = v8022;

    // 0x141ebc06c: mov r15, qword ptr [rbp - 0x98]
    r15 = v7010;

    // 0x141ebc078: sub r9, qword ptr [rbp - 0x30]
    r9 = v8014;

    // 0x141ebc07c: sbb r14, qword ptr [rbp - 0x28]
    r14 = v8024;

    // 0x141ebc080: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7251;

    // 0x141ebc08f: sub r9, rsi
    r9 = v8045;

    // 0x141ebc092: sbb r14, rdx
    r14 = v8053;

    // 0x141ebc095: sub r9, rdi
    r9 = v8074;

    // 0x141ebc098: sbb r14, rcx
    r14 = v8082;

    // 0x141ebc0a3: add r13, r9
    r13 = v8110;

    // 0x141ebc0a6: mov r15, r9
    r15 = v8110;

    // 0x141ebc0ac: mov rax, qword ptr [rbp - 0x58]
    rax = v7115;

    // 0x141ebc0c1: mov r9, qword ptr [rbp - 0x188]
    r9 = v3255;

    // 0x141ebc0d6: sub r8, rsi
    r8 = v7558;

    // 0x141ebc0e0: sbb rax, rdx
    rax = v8185;

    // 0x141ebc0e3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7419;

    // 0x141ebc0ef: sub r8, rdi
    r8 = v8177;

    // 0x141ebc0f2: sbb rax, rcx
    rax = v8187;

    // 0x141ebc0f5: sub r8, r15
    r8 = v8208;

    // 0x141ebc0f8: sbb rax, r14
    rax = v8216;

    // 0x141ebc103: add r8, r13
    r8 = v8114;

    // 0x141ebc135: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3724;

    // 0x141ebc13c: shr rsi, cl
    rsi = t86;

    // 0x141ebc13f: sub rsi, rax
    rsi = t87;

    // 0x141ebc14c: add rsi, rcx
    rsi = t88;

    // 0x141ebc14f: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5502;

    // 0x141ebc15a: add rsi, rax
    rsi = v8295;

    // 0x141ebc15d: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3776;

    // 0x141ebc164: sub rdx, rsi
    rdx = t89;

    // 0x141ebc167: add rdx, rcx
    rdx = t90;

    // 0x141ebc16a: mov rax, qword ptr [rbp - 0x70]
    rax = v6781;

    // 0x141ebc172: add rsi, rax
    rsi = v8353;

    // 0x141ebc175: sub rdx, rax
    rdx = v8371;

    // 0x141ebc185: mov r9, qword ptr [rbp - 0x38]
    r9 = v6115;

    // 0x141ebc18d: sub rdx, rax
    rdx = v8393;

    // 0x141ebc198: add rax, rsi
    rax = v8385;

    // 0x141ebc1a8: add rcx, rdx
    rcx = v8439;

    // 0x141ebc1bd: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5457;

    // 0x141ebc1cb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6029;

    // 0x141ebc1d5: sub rcx, rax
    rcx = v8484;

    // 0x141ebc1d8: mov rsi, rcx
    rsi = v8492;

    // 0x141ebc1ef: mov r11, qword ptr [rbp - 0x18]
    r11 = v6272;

    // 0x141ebc1f7: add rdx, rax
    rdx = v8512;

    // 0x141ebc207: add rax, rcx
    rax = v8536;

    // 0x141ebc21c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5428;

    // 0x141ebc23f: add rdx, rsi
    rdx = v8577;

    // 0x141ebc246: sub rsi, rdx
    rsi = v8573;

    // 0x141ebc253: lea rdi, [rsi + rcx]
    rdi = v8599;

    // 0x141ebc25c: sub rsi, rdi
    rsi = v8591;

    // 0x141ebc25f: mov r8, qword ptr [rbp - 0x50]
    r8 = v6070;

    // 0x141ebc267: sub rsi, r8
    rsi = v8607;

    // 0x141ebc26a: mov r10, r8
    r10 = v8617;

    // 0x141ebc277: add r8, rsi
    r8 = v8631;

    // 0x141ebc27e: sub rsi, r8
    rsi = v8621;

    // 0x141ebc281: add rcx, rsi
    rcx = v8599;

    // 0x141ebc288: sub rsi, rcx
    rsi = v8645;

    // 0x141ebc295: add r9, rsi
    r9 = v8673;

    // 0x141ebc29d: add rax, qword ptr [rbp - 0xb8]
    rax = v3698;

    // 0x141ebc2a4: add rax, rdx
    rax = v8687;

    // 0x141ebc2a7: add rax, rdi
    rax = v8695;

    // 0x141ebc2aa: add rax, r10
    rax = v8703;

    // 0x141ebc2ad: add rax, r8
    rax = v8711;

    // 0x141ebc2b0: add rax, rcx
    rax = v8719;

    // 0x141ebc2b3: add rax, r9
    rax = v8727;

    // 0x141ebc2ce: pop rbp
    rbp = v2057;

    // 0x140497022: mov rsp, r12
    rsp = v7911;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7942;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8032;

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
    rsi = v8061;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8132;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8195;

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
    rdx = v8447;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140497032: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t91;
    *(uint8_t*)0x7fff001fee4e = t92;
    *(uint8_t*)0x7fff001fee4d = t93;
    *(uint8_t*)0x7fff001fee4c = t94;
    *(uint8_t*)0x7fff001fee4b = t95;
    *(uint8_t*)0x7fff001fee4a = t96;
    *(uint8_t*)0x7fff001fee49 = t97;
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
    *(uint8_t*)0x7fff001fee77 = t98;
    *(uint8_t*)0x7fff001fee76 = t99;
    *(uint8_t*)0x7fff001fee75 = t100;
    *(uint8_t*)0x7fff001fee74 = t101;
    *(uint8_t*)0x7fff001fee73 = t102;
    *(uint8_t*)0x7fff001fee72 = t103;
    *(uint8_t*)0x7fff001fee71 = t104;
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
    *(uint8_t*)0x7fff001fee97 = t105;
    *(uint8_t*)0x7fff001fee96 = t106;
    *(uint8_t*)0x7fff001fee95 = t107;
    *(uint8_t*)0x7fff001fee94 = t108;
    *(uint8_t*)0x7fff001fee93 = t109;
    *(uint8_t*)0x7fff001fee92 = t110;
    *(uint8_t*)0x7fff001fee91 = t111;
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
    *(uint8_t*)0x7fff001feecf = t112;
    *(uint8_t*)0x7fff001feece = t113;
    *(uint8_t*)0x7fff001feecd = t114;
    *(uint8_t*)0x7fff001feecc = t115;
    *(uint8_t*)0x7fff001feecb = t116;
    *(uint8_t*)0x7fff001feeca = t117;
    *(uint8_t*)0x7fff001feec9 = t118;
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
    *(uint8_t*)0x7fff001fee27 = t119;
    *(uint8_t*)0x7fff001fee26 = t120;
    *(uint8_t*)0x7fff001fee25 = t121;
    *(uint8_t*)0x7fff001fee24 = t122;
    *(uint8_t*)0x7fff001fee23 = t123;
    *(uint8_t*)0x7fff001fee22 = t124;
    *(uint8_t*)0x7fff001fee21 = t125;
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
    *(uint8_t*)0x7fff001fef2f = t126;
    *(uint8_t*)0x7fff001fef2e = t127;
    *(uint8_t*)0x7fff001fef2d = t128;
    *(uint8_t*)0x7fff001fef2c = t129;
    *(uint8_t*)0x7fff001fef2b = t130;
    *(uint8_t*)0x7fff001fef2a = t131;
    *(uint8_t*)0x7fff001fef29 = t132;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t133;
    *(uint8_t*)0x7fff001fef3e = t134;
    *(uint8_t*)0x7fff001fef3d = t135;
    *(uint8_t*)0x7fff001fef3c = t136;
    *(uint8_t*)0x7fff001fef3b = t137;
    *(uint8_t*)0x7fff001fef3a = t138;
    *(uint8_t*)0x7fff001fef39 = t139;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t140;
    *(uint8_t*)0x7fff001fef46 = t141;
    *(uint8_t*)0x7fff001fef45 = t142;
    *(uint8_t*)0x7fff001fef44 = t143;
    *(uint8_t*)0x7fff001fef43 = t144;
    *(uint8_t*)0x7fff001fef42 = t145;
    *(uint8_t*)0x7fff001fef41 = t146;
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
    *(uint8_t*)0x7fff001fef67 = t147;
    *(uint8_t*)0x7fff001fef66 = t148;
    *(uint8_t*)0x7fff001fef65 = t149;
    *(uint8_t*)0x7fff001fef64 = t150;
    *(uint8_t*)0x7fff001fef63 = t151;
    *(uint8_t*)0x7fff001fef62 = t152;
    *(uint8_t*)0x7fff001fef61 = t153;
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
    *(uint8_t*)0x7fff001fef97 = t154;
    *(uint8_t*)0x7fff001fef96 = t155;
    *(uint8_t*)0x7fff001fef95 = t156;
    *(uint8_t*)0x7fff001fef94 = t157;
    *(uint8_t*)0x7fff001fef93 = t158;
    *(uint8_t*)0x7fff001fef92 = t159;
    *(uint8_t*)0x7fff001fef91 = t160;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t161;
    *(uint8_t*)0x7fff001fef9e = t162;
    *(uint8_t*)0x7fff001fef9d = t163;
    *(uint8_t*)0x7fff001fef9c = t164;
    *(uint8_t*)0x7fff001fef9b = t165;
    *(uint8_t*)0x7fff001fef9a = t166;
    *(uint8_t*)0x7fff001fef99 = t167;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t168;
    *(uint8_t*)0x7fff001fefb6 = t169;
    *(uint8_t*)0x7fff001fefb5 = t170;
    *(uint8_t*)0x7fff001fefb4 = t171;
    *(uint8_t*)0x7fff001fefb3 = t172;
    *(uint8_t*)0x7fff001fefb2 = t173;
    *(uint8_t*)0x7fff001fefb1 = t174;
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

    // 0x14049d343: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14170e11f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14170e130: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ebaecd: push rbp
    *(uint8_t*)0x7fff001fee37 = t147;
    *(uint8_t*)0x7fff001fee36 = t148;
    *(uint8_t*)0x7fff001fee35 = t149;
    *(uint8_t*)0x7fff001fee34 = t150;
    *(uint8_t*)0x7fff001fee33 = t151;
    *(uint8_t*)0x7fff001fee32 = t152;
    *(uint8_t*)0x7fff001fee31 = t153;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ebaee8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t175;
    *(uint8_t*)0x7fff001fee06 = t176;
    *(uint8_t*)0x7fff001fee05 = t177;
    *(uint8_t*)0x7fff001fee04 = t178;
    *(uint8_t*)0x7fff001fee03 = t179;
    *(uint8_t*)0x7fff001fee02 = t180;
    *(uint8_t*)0x7fff001fee01 = t181;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x141ebaf10: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2b898d868771c01;

    // 0x141ebaf16: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2840;

    // 0x141ebaf29: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2b898d868771c02;

    // 0x141ebaf2f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2870;

    // 0x141ebaf37: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2883;

    // 0x141ebaf47: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbb54d5b480669283;

    // 0x141ebaf4d: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2915;

    // 0x141ebaf60: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbb54d5b480669284;

    // 0x141ebaf7e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x141ebaf85: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141ebafd6: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141ebb012: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ebb01b: mov dword ptr [rbp - 0xcc], edx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x141ebb02e: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3008;

    // 0x141ebb054: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3119;

    // 0x141ebb064: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ebb06d: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3255;

    // 0x141ebb0af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ebb0b5: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x1;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x141ebb0db: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3387;

    // 0x141ebb10b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x6b;
    *(uint8_t*)0x7fff001fed36 = 0xd4;
    *(uint8_t*)0x7fff001fed35 = 0x3d;
    *(uint8_t*)0x7fff001fed34 = 0xb6;
    *(uint8_t*)0x7fff001fed33 = 0x46;
    *(uint8_t*)0x7fff001fed32 = 0x3a;
    *(uint8_t*)0x7fff001fed31 = 0x7a;
    *(uint64_t*)0x7fff001fed30 = v3445;

    // 0x141ebb11b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v3466;

    // 0x141ebb14e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t182;
    *(uint8_t*)0x7fff001fedd6 = t183;
    *(uint8_t*)0x7fff001fedd5 = t184;
    *(uint8_t*)0x7fff001fedd4 = t185;
    *(uint8_t*)0x7fff001fedd3 = t186;
    *(uint8_t*)0x7fff001fedd2 = t187;
    *(uint8_t*)0x7fff001fedd1 = t188;
    *(uint64_t*)0x7fff001fedd0 = v3516;

    // 0x141ebb17d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3583;

    // 0x141ebb185: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3602;

    // 0x141ebb1b3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x2d;
    *(uint8_t*)0x7fff001fed16 = 0x67;
    *(uint8_t*)0x7fff001fed15 = 0xb5;
    *(uint8_t*)0x7fff001fed14 = 0xe2;
    *(uint8_t*)0x7fff001fed13 = 0xbb;
    *(uint8_t*)0x7fff001fed12 = 0x3d;
    *(uint8_t*)0x7fff001fed11 = 0x52;
    *(uint64_t*)0x7fff001fed10 = v3646;

    // 0x141ebb1be: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t189;
    *(uint8_t*)0x7fff001feda6 = t190;
    *(uint8_t*)0x7fff001feda5 = t191;
    *(uint8_t*)0x7fff001feda4 = t192;
    *(uint8_t*)0x7fff001feda3 = t193;
    *(uint8_t*)0x7fff001feda2 = t194;
    *(uint8_t*)0x7fff001feda1 = t195;
    *(uint64_t*)0x7fff001feda0 = v3659;

    // 0x141ebb1c9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t196;
    *(uint8_t*)0x7fff001fed9e = t197;
    *(uint8_t*)0x7fff001fed9d = t198;
    *(uint8_t*)0x7fff001fed9c = t199;
    *(uint8_t*)0x7fff001fed9b = t200;
    *(uint8_t*)0x7fff001fed9a = t201;
    *(uint8_t*)0x7fff001fed99 = t202;
    *(uint64_t*)0x7fff001fed98 = v3672;

    // 0x141ebb1d7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t203;
    *(uint8_t*)0x7fff001fedde = t204;
    *(uint8_t*)0x7fff001feddd = t205;
    *(uint8_t*)0x7fff001feddc = t206;
    *(uint8_t*)0x7fff001feddb = t207;
    *(uint8_t*)0x7fff001fedda = t208;
    *(uint8_t*)0x7fff001fedd9 = t209;
    *(uint64_t*)0x7fff001fedd8 = v3685;

    // 0x141ebb1e2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3698;

    // 0x141ebb1f0: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t210;
    *(uint8_t*)0x7fff001fecc6 = t211;
    *(uint8_t*)0x7fff001fecc5 = t212;
    *(uint8_t*)0x7fff001fecc4 = t213;
    *(uint8_t*)0x7fff001fecc3 = t214;
    *(uint8_t*)0x7fff001fecc2 = t215;
    *(uint8_t*)0x7fff001fecc1 = t216;
    *(uint64_t*)0x7fff001fecc0 = v3711;

    // 0x141ebb1fe: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t217;
    *(uint8_t*)0x7fff001fed26 = t218;
    *(uint8_t*)0x7fff001fed25 = t219;
    *(uint8_t*)0x7fff001fed24 = t220;
    *(uint8_t*)0x7fff001fed23 = t221;
    *(uint8_t*)0x7fff001fed22 = t222;
    *(uint8_t*)0x7fff001fed21 = t223;
    *(uint64_t*)0x7fff001fed20 = v3724;

    // 0x141ebb20c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t224;
    *(uint8_t*)0x7fff001fed8e = t225;
    *(uint8_t*)0x7fff001fed8d = t226;
    *(uint8_t*)0x7fff001fed8c = t227;
    *(uint8_t*)0x7fff001fed8b = t228;
    *(uint8_t*)0x7fff001fed8a = t229;
    *(uint8_t*)0x7fff001fed89 = t230;
    *(uint64_t*)0x7fff001fed88 = v3737;

    // 0x141ebb21a: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3750;

    // 0x141ebb228: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3763;

    // 0x141ebb236: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t231;
    *(uint8_t*)0x7fff001fecb6 = t232;
    *(uint8_t*)0x7fff001fecb5 = t233;
    *(uint8_t*)0x7fff001fecb4 = t234;
    *(uint8_t*)0x7fff001fecb3 = t235;
    *(uint8_t*)0x7fff001fecb2 = t236;
    *(uint8_t*)0x7fff001fecb1 = t237;
    *(uint64_t*)0x7fff001fecb0 = v3776;

    // 0x141ebb249: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3793;

    // 0x141ebb27f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3838;

    // 0x141ebb29f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3865;

    // 0x141ebb2ab: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3903;

    // 0x141ebb2b5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v3922;

    // 0x141ebb360: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xe6;
    *(uint8_t*)0x7fff001fedbe = 0xe4;
    *(uint8_t*)0x7fff001fedbd = 0x41;
    *(uint8_t*)0x7fff001fedbc = 0xfa;
    *(uint8_t*)0x7fff001fedbb = 0x14;
    *(uint8_t*)0x7fff001fedba = 0x87;
    *(uint8_t*)0x7fff001fedb9 = 0xe7;
    *(uint64_t*)0x7fff001fedb8 = v4103;

    // 0x141ebb398: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2945;

    // 0x141ebb3a9: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t238;
    *(uint8_t*)0x7fff001fecce = t239;
    *(uint8_t*)0x7fff001feccd = t240;
    *(uint8_t*)0x7fff001feccc = t241;
    *(uint8_t*)0x7fff001feccb = t242;
    *(uint8_t*)0x7fff001fecca = t243;
    *(uint8_t*)0x7fff001fecc9 = t244;
    *(uint64_t*)0x7fff001fecc8 = v4201;

    // 0x141ebb3da: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t245;
    *(uint8_t*)0x7fff001fecd6 = t246;
    *(uint8_t*)0x7fff001fecd5 = t247;
    *(uint8_t*)0x7fff001fecd4 = t248;
    *(uint8_t*)0x7fff001fecd3 = t249;
    *(uint8_t*)0x7fff001fecd2 = t250;
    *(uint8_t*)0x7fff001fecd1 = t251;
    *(uint64_t*)0x7fff001fecd0 = v4261;

    // 0x141ebb408: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t252;
    *(uint8_t*)0x7fff001fecde = t253;
    *(uint8_t*)0x7fff001fecdd = t254;
    *(uint8_t*)0x7fff001fecdc = t255;
    *(uint8_t*)0x7fff001fecdb = t256;
    *(uint8_t*)0x7fff001fecda = t257;
    *(uint8_t*)0x7fff001fecd9 = t258;
    *(uint64_t*)0x7fff001fecd8 = v4319;

    // 0x141ebb48f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4471;

    // 0x141ebb4a0: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0xf4;
    *(uint8_t*)0x7fff001fed76 = 0x88;
    *(uint8_t*)0x7fff001fed75 = 0x14;
    *(uint8_t*)0x7fff001fed74 = 0xf6;
    *(uint32_t*)0x7fff001fed74 = 0xf48814f6;

    // 0x141ebb4b3: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x4e;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0x96;
    *(uint8_t*)0x7fff001fed70 = 0xfa;
    *(uint32_t*)0x7fff001fed70 = 0x4e7d96fa;

    // 0x141ebb4c0: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x6;

    // 0x141ebb4df: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ebb4f1: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4373;

    // 0x141ebb526: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ebb553: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x141ebb56f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ebb578: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4769;

    // 0x141ebb5f7: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x8f;
    *(uint8_t*)0x7fff001fecf6 = 0xf;
    *(uint8_t*)0x7fff001fecf5 = 0xda;
    *(uint8_t*)0x7fff001fecf4 = 0x17;
    *(uint8_t*)0x7fff001fecf3 = 0x7;
    *(uint8_t*)0x7fff001fecf2 = 0x82;
    *(uint8_t*)0x7fff001fecf1 = 0x21;
    *(uint64_t*)0x7fff001fecf0 = v4918;

    // 0x141ebb60b: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x65;
    *(uint8_t*)0x7fff001fed5e = 0xdf;
    *(uint8_t*)0x7fff001fed5d = 0x59;
    *(uint8_t*)0x7fff001fed5c = 0x48;
    *(uint8_t*)0x7fff001fed5b = 0xb1;
    *(uint8_t*)0x7fff001fed5a = 0x81;
    *(uint8_t*)0x7fff001fed59 = 0xf6;
    *(uint64_t*)0x7fff001fed58 = v2821;

    // 0x141ebb648: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5019;

    // 0x141ebb779: cmp r15, rax
    *(bytes<0>*)<sym> = 0x86aae81872fc497c;

    // 0x141ebb7a8: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5428;

    // 0x141ebb7bc: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xc6;
    *(uint8_t*)0x7fff001fecfe = 0xb5;
    *(uint8_t*)0x7fff001fecfd = 0x6a;
    *(uint8_t*)0x7fff001fecfc = 0x38;
    *(uint8_t*)0x7fff001fecfb = 0x26;
    *(uint8_t*)0x7fff001fecfa = 0xe;
    *(uint8_t*)0x7fff001fecf9 = 0xa0;
    *(uint64_t*)0x7fff001fecf8 = v5457;

    // 0x141ebb7e0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5502;

    // 0x141ebb863: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5653;

    // 0x141ebb87b: cmp rbx, rax
    *(bytes<0>*)<sym> = t259;

    // 0x141ebb8c1: movups xmmword ptr [r8 + rcx], xmm1
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint128_t*)0x7fff001fec80 = 0xfffffffffffffffffaeb3dfe0b77d91e;

    // 0x141ebb8da: cmp r10, rax
    *(bytes<0>*)<sym> = t260;

    // 0x141ebb8e1: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t261;
    *(uint8_t*)0x7fff001fee2f = t261;

    // 0x141ebb912: mov qword ptr [r8 + r12], rcx
    *(uint8_t*)0x7fff001fec87 = 0xe6;
    *(uint8_t*)0x7fff001fec86 = 0xe4;
    *(uint8_t*)0x7fff001fec85 = 0x41;
    *(uint8_t*)0x7fff001fec84 = 0xfa;
    *(uint64_t*)0x7fff001fec80 = v5843;

    // 0x141ebb92a: cmp r10, rax
    *(bytes<0>*)<sym> = t262;

    // 0x141ebb9ae: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x7a;
    *(uint8_t*)0x7fff001fedae = 0x44;
    *(uint8_t*)0x7fff001fedad = 0x58;
    *(uint8_t*)0x7fff001fedac = 0x3b;
    *(uint8_t*)0x7fff001fedab = 0x9e;
    *(uint8_t*)0x7fff001fedaa = 0x9a;
    *(uint8_t*)0x7fff001feda9 = 0xc0;
    *(uint64_t*)0x7fff001feda8 = v6029;

    // 0x141ebb9b5: mov eax, r9d
    *(bytes<0>*)<sym> = t263;

    // 0x141ebb9bd: movzx eax, al
    *(bytes<0>*)<sym> = t264;
    *(bytes<0>*)<sym> = t265;

    // 0x141ebb9c3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6070;

    // 0x141ebb9ee: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6115;

    // 0x141ebba6d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6272;

    // 0x141ebba85: cmp r12, rax
    *(bytes<0>*)<sym> = 0x44d873113061250d;

    // 0x141ebbacb: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd3d5d9ad300e3b78;

    // 0x141ebbb0b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x543b8cb525f08b88;

    // 0x141ebbb88: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6490;

    // 0x141ebbb8f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x6e;
    *(uint8_t*)0x7fff001fedf6 = 0xb3;
    *(uint8_t*)0x7fff001fedf5 = 0x92;
    *(uint8_t*)0x7fff001fedf4 = 0x2d;
    *(uint8_t*)0x7fff001fedf3 = 0xd2;
    *(uint8_t*)0x7fff001fedf2 = 0x6f;
    *(uint8_t*)0x7fff001fedf1 = 0xf8;
    *(uint64_t*)0x7fff001fedf0 = v6643;

    // 0x141ebbc21: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6781;

    // 0x141ebbc7b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6903;

    // 0x141ebbcc2: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6901;

    // 0x141ebbcd6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7010;

    // 0x141ebbd38: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7115;

    // 0x141ebbdad: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t266;
    *(uint8_t*)0x7fff001fed86 = t267;
    *(uint8_t*)0x7fff001fed85 = t268;
    *(uint8_t*)0x7fff001fed84 = t269;
    *(uint8_t*)0x7fff001fed83 = t270;
    *(uint8_t*)0x7fff001fed82 = t271;
    *(uint8_t*)0x7fff001fed81 = t272;
    *(uint64_t*)0x7fff001fed80 = v7251;

    // 0x141ebbe2e: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t273;
    *(uint8_t*)0x7fff001fee16 = t274;
    *(uint8_t*)0x7fff001fee15 = t275;
    *(uint8_t*)0x7fff001fee14 = t276;
    *(uint8_t*)0x7fff001fee13 = t277;
    *(uint8_t*)0x7fff001fee12 = t278;
    *(uint8_t*)0x7fff001fee11 = t279;
    *(uint64_t*)0x7fff001fee10 = v7419;

    // 0x141ebbe70: mov dword ptr [rcx + rsi], r8d
    *(uint8_t*)0x7fff001fec83 = 0xf4;
    *(uint8_t*)0x7fff001fec82 = 0x88;
    *(uint32_t*)0x7fff001fec80 = 0xf48814f6;

    // 0x141ebbe86: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7506;

    // 0x141ebbe8e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7521;

    // 0x141ebbea4: sbb qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = 0x0;

    // 0x141ebbec3: mov word ptr [rax + rdx], r14w
    *(uint8_t*)0x7fff001fec81 = 0x96;
    *(uint16_t*)0x7fff001fec80 = 0x96fa;

    // 0x141ebbfb6: mov qword ptr [r14 + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7811;

    // 0x141ebbfe4: movzx r14d, al
    *(bytes<0>*)<sym> = t280;
    *(bytes<0>*)<sym> = t281;

    // 0x141ebc006: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x6e;
    *(uint8_t*)0x7fff001fee46 = 0xb3;
    *(uint8_t*)0x7fff001fee45 = 0x92;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0xd2;
    *(uint8_t*)0x7fff001fee42 = 0x6f;
    *(uint8_t*)0x7fff001fee41 = 0xf8;
    *(uint64_t*)0x7fff001fee40 = v7913;

    // 0x141ebc017: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7942;

    // 0x141ebc073: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8032;

    // 0x141ebc087: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
    *(uint64_t*)0x7fff001feec8 = v8061;

    // 0x141ebc0b0: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8132;

    // 0x141ebc0e7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t289;
    *(uint8_t*)0x7fff001fef36 = t290;
    *(uint8_t*)0x7fff001fef35 = t291;
    *(uint8_t*)0x7fff001fef34 = t292;
    *(uint8_t*)0x7fff001fef33 = t293;
    *(uint8_t*)0x7fff001fef32 = t294;
    *(uint8_t*)0x7fff001fef31 = t295;
    *(uint64_t*)0x7fff001fef30 = v8195;

    // 0x141ebc109: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8248;

    // 0x141ebc111: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8256;

    // 0x141ebc1ab: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8447;

    // 0x141ebc20a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe7;
    *(uint8_t*)0x7fff001fefde = 0xc0;
    *(uint8_t*)0x7fff001fefdd = 0xc9;
    *(uint8_t*)0x7fff001fefdc = 0x6;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0x2d;
    *(uint64_t*)0x7fff001fefd8 = v8544;

    // 0x140497025: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x14049702a;

    // 0x140497032: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x140497036;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;
```
