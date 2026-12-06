# Devirtualized pseudocode — chain driver_1404385bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404385bc` |
| seed | `0x968973c049b2ece7` |
| insns_emulated | `4000` |
| expected_insns | `963` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec5b83` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 907 |
| raw mem_writes | 7035 |
| stmts after lifting | 7942 |
| constant-only writes before fold | 7253 |
| constant-only writes after fold  | 7253 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 6607 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec5b85
```

## CSE common sub-expressions

```
    t1 = (v3267 * v3265)
    t2 = (v3269 + v2403)
    t3 = (v5290 ^ v5286)
    t4 = (v5292 * v5286)
    t5 = (v5303 >> 0x3c)
    t6 = (v5312 >> 0x20)
    t7 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
    t8 = (v5321 ^ v5299)
    t9 = (v5346 * v5286)
   t10 = (v5359 ^ v5357)
   t11 = (v5361 * v5357)
   t12 = (v5372 >> 0x3c)
   t13 = (v5381 >> 0x20)
   t14 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t15 = (v5390 ^ v5368)
   t16 = (v5397 * v5357)
   t17 = (v5353 ^ v5404)
   t18 = (v5417 ^ v5415)
   t19 = (v5419 * v5415)
   t20 = (v5430 >> 0x3c)
   t21 = (v5439 >> 0x20)
   t22 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
   t23 = (v5455 ^ v5408)
   t24 = (v5448 ^ v5426)
   t25 = (v5464 * v5415)
   t26 = (v5471 ^ v5404)
   t27 = (v5482 ^ v5475)
   t28 = (v5484 | v5457)
   t29 = (v5500 ^ v5498)
   t30 = (v5502 * v5498)
   t31 = (v5513 >> 0x3c)
   t32 = (v5522 >> 0x20)
   t33 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t34 = (v5531 ^ v5509)
   t35 = (v5538 * v5498)
   t36 = (v5545 ^ v5404)
   t37 = (v5556 ^ v5549)
   t38 = (v5558 | v5491)
   t39 = concat(0x0, ((v5609 == 1) ? 0x1 : 0x0))
   t40 = (v5288 ^ v5615)
   t41 = (v5617 * v5615)
   t42 = (v5628 >> 0x3c)
   t43 = (v5637 >> 0x20)
   t44 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
   t45 = (v5646 ^ v5624)
   t46 = (v5653 * v5615)
   t47 = (v5660 ^ v5404)
   t48 = (v5708 + v5700)
   t49 = (v5909 * v5911)
   t50 = (v5911 - v5917)
   t51 = (v5913 - v5933)
   t52 = -(v5917)
   t53 = (v6184 * v6186)
   t54 = (v6218 * v6212)
   t55 = (v6225 + v6188)
   t56 = (v6212 * v6182)
   t57 = (v6237 + v3273)
   t58 = (v6278 * v6280)
   t59 = (v6342 * v6336)
   t60 = (v6344 + v6282)
   t61 = (v6280 * v6340)
   t62 = (v6375 & v6385)
   t63 = (v6364 >> 0x22)
   t64 = zext<?>(v6417)
   t65 = zext<?>(v6433)
   t66 = zext<?>(v6457)
   t67 = (v6336 * v6466)
   t68 = (v6468 + v6356)
   t69 = (v6458 << 0x22)
   t70 = (v6480 + v6488)
   t71 = (v6577 ^ v6884)
   t72 = (v6893 - v6886)
   t73 = -(v6886)
   t74 = (v6909 - v6903)
   t75 = (v6903 + v6886)
   t76 = (v7008 - v7002)
   t77 = (v6990 - v7002)
   t78 = (v7582 + v5664)
   t79 = extract<63:56>(v2048)
   t80 = extract<55:48>(v2048)
   t81 = extract<47:40>(v2048)
   t82 = extract<39:32>(v2048)
   t83 = extract<31:24>(v2048)
   t84 = extract<23:16>(v2048)
   t85 = extract<15:8>(v2048)
   t86 = extract<63:56>(v2050)
   t87 = extract<55:48>(v2050)
   t88 = extract<47:40>(v2050)
   t89 = extract<39:32>(v2050)
   t90 = extract<31:24>(v2050)
   t91 = extract<23:16>(v2050)
   t92 = extract<15:8>(v2050)
   t93 = extract<63:56>(v2054)
   t94 = extract<55:48>(v2054)
   t95 = extract<47:40>(v2054)
   t96 = extract<39:32>(v2054)
   t97 = extract<31:24>(v2054)
   t98 = extract<23:16>(v2054)
   t99 = extract<15:8>(v2054)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2056)
  t108 = extract<55:48>(v2056)
  t109 = extract<47:40>(v2056)
  t110 = extract<39:32>(v2056)
  t111 = extract<31:24>(v2056)
  t112 = extract<23:16>(v2056)
  t113 = extract<15:8>(v2056)
  t114 = extract<63:56>(v2051)
  t115 = extract<55:48>(v2051)
  t116 = extract<47:40>(v2051)
  t117 = extract<39:32>(v2051)
  t118 = extract<31:24>(v2051)
  t119 = extract<23:16>(v2051)
  t120 = extract<15:8>(v2051)
  t121 = extract<63:56>(v2053)
  t122 = extract<55:48>(v2053)
  t123 = extract<47:40>(v2053)
  t124 = extract<39:32>(v2053)
  t125 = extract<31:24>(v2053)
  t126 = extract<23:16>(v2053)
  t127 = extract<15:8>(v2053)
  t128 = extract<63:56>(v2055)
  t129 = extract<55:48>(v2055)
  t130 = extract<47:40>(v2055)
  t131 = extract<39:32>(v2055)
  t132 = extract<31:24>(v2055)
  t133 = extract<23:16>(v2055)
  t134 = extract<15:8>(v2055)
  t135 = extract<63:56>(v2057)
  t136 = extract<55:48>(v2057)
  t137 = extract<47:40>(v2057)
  t138 = extract<39:32>(v2057)
  t139 = extract<31:24>(v2057)
  t140 = extract<23:16>(v2057)
  t141 = extract<15:8>(v2057)
  t142 = extract<63:56>(v2403)
  t143 = extract<55:48>(v2403)
  t144 = extract<47:40>(v2403)
  t145 = extract<39:32>(v2403)
  t146 = extract<31:24>(v2403)
  t147 = extract<23:16>(v2403)
  t148 = extract<15:8>(v2403)
  t149 = extract<63:56>(v2059)
  t150 = extract<55:48>(v2059)
  t151 = extract<47:40>(v2059)
  t152 = extract<39:32>(v2059)
  t153 = extract<31:24>(v2059)
  t154 = extract<23:16>(v2059)
  t155 = extract<15:8>(v2059)
  t156 = extract<63:56>(v2049)
  t157 = extract<55:48>(v2049)
  t158 = extract<47:40>(v2049)
  t159 = extract<39:32>(v2049)
  t160 = extract<31:24>(v2049)
  t161 = extract<23:16>(v2049)
  t162 = extract<15:8>(v2049)
  t163 = extract<63:56>(v3213)
  t164 = extract<55:48>(v3213)
  t165 = extract<47:40>(v3213)
  t166 = extract<39:32>(v3213)
  t167 = extract<31:24>(v3213)
  t168 = extract<23:16>(v3213)
  t169 = extract<15:8>(v3213)
  t170 = extract<63:56>(v3273)
  t171 = extract<55:48>(v3273)
  t172 = extract<47:40>(v3273)
  t173 = extract<39:32>(v3273)
  t174 = extract<31:24>(v3273)
  t175 = extract<23:16>(v3273)
  t176 = extract<15:8>(v3273)
  t177 = extract<63:56>(v3364)
  t178 = extract<55:48>(v3364)
  t179 = extract<47:40>(v3364)
  t180 = extract<39:32>(v3364)
  t181 = extract<31:24>(v3364)
  t182 = extract<23:16>(v3364)
  t183 = extract<15:8>(v3364)
  t184 = extract<63:56>(v3390)
  t185 = extract<55:48>(v3390)
  t186 = extract<47:40>(v3390)
  t187 = extract<39:32>(v3390)
  t188 = extract<31:24>(v3390)
  t189 = extract<23:16>(v3390)
  t190 = extract<15:8>(v3390)
  t191 = extract<63:56>(v3403)
  t192 = extract<55:48>(v3403)
  t193 = extract<47:40>(v3403)
  t194 = extract<39:32>(v3403)
  t195 = extract<31:24>(v3403)
  t196 = extract<23:16>(v3403)
  t197 = extract<15:8>(v3403)
  t198 = extract<63:56>(v3418)
  t199 = extract<55:48>(v3418)
  t200 = extract<47:40>(v3418)
  t201 = extract<39:32>(v3418)
  t202 = extract<31:24>(v3418)
  t203 = extract<23:16>(v3418)
  t204 = extract<15:8>(v3418)
  t205 = extract<63:56>(v3431)
  t206 = extract<55:48>(v3431)
  t207 = extract<47:40>(v3431)
  t208 = extract<39:32>(v3431)
  t209 = extract<31:24>(v3431)
  t210 = extract<23:16>(v3431)
  t211 = extract<15:8>(v3431)
  t212 = extract<63:56>(v3444)
  t213 = extract<55:48>(v3444)
  t214 = extract<47:40>(v3444)
  t215 = extract<39:32>(v3444)
  t216 = extract<31:24>(v3444)
  t217 = extract<23:16>(v3444)
  t218 = extract<15:8>(v3444)
  t219 = extract<63:56>(v3457)
  t220 = extract<55:48>(v3457)
  t221 = extract<47:40>(v3457)
  t222 = extract<39:32>(v3457)
  t223 = extract<31:24>(v3457)
  t224 = extract<23:16>(v3457)
  t225 = extract<15:8>(v3457)
  t226 = extract<63:56>(v3470)
  t227 = extract<55:48>(v3470)
  t228 = extract<47:40>(v3470)
  t229 = extract<39:32>(v3470)
  t230 = extract<31:24>(v3470)
  t231 = extract<23:16>(v3470)
  t232 = extract<15:8>(v3470)
  t233 = extract<63:56>(v5664)
  t234 = extract<55:48>(v5664)
  t235 = extract<47:40>(v5664)
  t236 = extract<39:32>(v5664)
  t237 = extract<31:24>(v5664)
  t238 = extract<23:16>(v5664)
  t239 = extract<15:8>(v5664)
  t240 = extract<63:56>(v6113)
  t241 = extract<55:48>(v6113)
  t242 = extract<47:40>(v6113)
  t243 = extract<39:32>(v6113)
  t244 = extract<31:24>(v6113)
  t245 = extract<23:16>(v6113)
  t246 = extract<15:8>(v6113)
  t247 = extract<63:56>(v6255)
  t248 = extract<55:48>(v6255)
  t249 = extract<47:40>(v6255)
  t250 = extract<39:32>(v6255)
  t251 = extract<31:24>(v6255)
  t252 = extract<23:16>(v6255)
  t253 = extract<15:8>(v6255)
  t254 = extract<31:0>(v6408)
  t255 = (extract<31:0>(v6408) + zext<?>(v6427))
  t256 = (v6433 - (v6417 + zext<?>(v6451)))
  t257 = extract<63:56>(v6507)
  t258 = extract<55:48>(v6507)
  t259 = extract<47:40>(v6507)
  t260 = extract<39:32>(v6507)
  t261 = extract<31:24>(v6507)
  t262 = extract<23:16>(v6507)
  t263 = extract<15:8>(v6507)
  t264 = extract<63:56>(v6969)
  t265 = extract<55:48>(v6969)
  t266 = extract<47:40>(v6969)
  t267 = extract<39:32>(v6969)
  t268 = extract<31:24>(v6969)
  t269 = extract<23:16>(v6969)
  t270 = extract<15:8>(v6969)
  t271 = extract<63:56>(v7064)
  t272 = extract<55:48>(v7064)
  t273 = extract<47:40>(v7064)
  t274 = extract<39:32>(v7064)
  t275 = extract<31:24>(v7064)
  t276 = extract<23:16>(v7064)
  t277 = extract<15:8>(v7064)
  t278 = extract<63:56>(v7085)
  t279 = extract<55:48>(v7085)
  t280 = extract<47:40>(v7085)
  t281 = extract<39:32>(v7085)
  t282 = extract<31:24>(v7085)
  t283 = extract<23:16>(v7085)
  t284 = extract<15:8>(v7085)
  t285 = extract<63:56>(v7590)
  t286 = extract<55:48>(v7590)
  t287 = extract<47:40>(v7590)
  t288 = extract<39:32>(v7590)
  t289 = extract<31:24>(v7590)
  t290 = extract<23:16>(v7590)
  t291 = extract<15:8>(v7590)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14178a3ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b93a05: mov rbp, rsp
    rbp = v2770;

    // 0x140b93a0f: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140b93a1e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140b93a26: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140b93a51: mov r15, rcx
    r15 = v2840;

    // 0x140b93a85: mov r9, r14
    r9 = v2805;

    // 0x140b93a88: xor r9, r8
    r9 = v2881;

    // 0x140b93a8f: mov rcx, r9
    rcx = v2892;

    // 0x140b93a96: mov rdi, r9
    rdi = v2892;

    // 0x140b93aad: mov r10, r14
    r10 = v2805;

    // 0x140b93ab0: xor r10, r9
    r10 = v2928;

    // 0x140b93ab7: mov rcx, r10
    rcx = v2939;

    // 0x140b93abe: mov rbx, r10
    rbx = v2939;

    // 0x140b93ac5: shr rbx, cl
    rbx = v2954;

    // 0x140b93ae0: mov r9, r14
    r9 = v2805;

    // 0x140b93ae3: xor r9, r8
    r9 = v2990;

    // 0x140b93aea: mov rcx, r9
    rcx = v3001;

    // 0x140b93af1: mov r10, r9
    r10 = v3001;

    // 0x140b93af8: shr r10, cl
    r10 = v3016;

    // 0x140b93b12: mov r13, rbx
    r13 = v2979;

    // 0x140b93b35: or r8, rcx
    r8 = v3032;

    // 0x140b93b45: mov r9, r14
    r9 = v2805;

    // 0x140b93b48: xor r9, r8
    r9 = v3105;

    // 0x140b93b4f: mov rcx, r9
    rcx = v3116;

    // 0x140b93b56: mov r10, r9
    r10 = v3116;

    // 0x140b93b81: mov r9, rcx
    r9 = v3177;

    // 0x140b93ba1: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140b93bb1: imul rax, r9
    rax = v2873;

    // 0x140b93bbc: imul rcx, r9
    rcx = v3205;

    // 0x140b93bcd: mov rdx, rsi
    rdx = v3213;

    // 0x140b93bd0: imul rdx, r8
    rdx = t1;

    // 0x140b93bd4: add rdx, qword ptr [r12 + 0x150]
    rdx = t2;

    // 0x140b93c1a: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140b93c25: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140b93c3a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140b93c43: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140b93c4f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140b93c57: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140b93c66: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140b93c75: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140b93c84: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140b93c93: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140b93ceb: sub rcx, rax
    rcx = v3563;

    // 0x140b93cfe: add r8, rax
    r8 = v3589;

    // 0x140b93d05: add r8, rsi
    r8 = v3597;

    // 0x140b93d11: mov r9, r14
    r9 = v2805;

    // 0x140b93d29: mov rax, r11
    rax = v3664;

    // 0x140b93d37: mov rcx, r10
    rcx = v3677;

    // 0x140b93d49: add rcx, rdx
    rcx = v3690;

    // 0x140b93d4c: mov rdx, rcx
    rdx = v3705;

    // 0x140b93d4f: add rcx, rax
    rcx = v3670;

    // 0x140b93d92: mov rdx, r8
    rdx = v3743;

    // 0x140b93e04: mov r9, qword ptr [rbp - 0x40]
    r9 = v2805;

    // 0x140b93e08: mov rax, r9
    rax = v4007;

    // 0x140b93e1f: mov rsi, r8
    rsi = v3743;

    // 0x140b93e28: mov rax, qword ptr [rbp - 0x28]
    rax = v3725;

    // 0x140b93e8d: mov rsi, rax
    rsi = v4243;

    // 0x140b93e9a: mov r15, qword ptr [rbp - 0x60]
    r15 = v2807;

    // 0x140b93ebe: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4282;

    // 0x140b93ed0: mov r10, rsi
    r10 = v4250;

    // 0x140b93ef1: mov r13, r9
    r13 = v4007;

    // 0x140b93ef4: mov rsi, r9
    rsi = v4007;

    // 0x140b93ef7: xor rsi, rdx
    rsi = v4341;

    // 0x140b93efe: mov rcx, rsi
    rcx = v4354;

    // 0x140b93f05: mov rax, rsi
    rax = v4354;

    // 0x140b93f19: mov r8, r9
    r8 = v4007;

    // 0x140b93f1c: xor r8, rdi
    r8 = v4383;

    // 0x140b93f23: mov rcx, r8
    rcx = v4394;

    // 0x140b93f2a: mov r9, r8
    r9 = v4394;

    // 0x140b93f4c: mov rsi, r13
    rsi = v4343;

    // 0x140b93f4f: xor rsi, rdx
    rsi = v4445;

    // 0x140b93f56: mov rcx, rsi
    rcx = v4456;

    // 0x140b93f5d: mov r8, rsi
    r8 = v4456;

    // 0x140b93f73: add r11, r10
    r11 = v4318;

    // 0x140b93fb3: mov r8, r13
    r8 = v4343;

    // 0x140b93fb6: xor r8, rsi
    r8 = v4572;

    // 0x140b93fbd: mov rcx, r8
    rcx = v4583;

    // 0x140b93fc4: mov r9, r8
    r9 = v4583;

    // 0x140b94004: mov r8, r13
    r8 = v4343;

    // 0x140b94007: xor r8, rdi
    r8 = v4675;

    // 0x140b9400e: mov rcx, r8
    rcx = v4686;

    // 0x140b94015: mov r9, r8
    r9 = v4686;

    // 0x140b94047: mov r9, rcx
    r9 = v4770;

    // 0x140b94054: mov r13, qword ptr [rbp - 0x20]
    r13 = v3377;

    // 0x140b94058: mov r8, r13
    r8 = v4776;

    // 0x140b94062: mov rcx, r8
    rcx = v4787;

    // 0x140b94069: mov rdi, r8
    rdi = v4787;

    // 0x140b9408b: mov r8, r13
    r8 = v4776;

    // 0x140b94095: mov rcx, r8
    rcx = v4856;

    // 0x140b9409c: mov rsi, r8
    rsi = v4856;

    // 0x140b940b4: mov r10, qword ptr [rbp - 0x80]
    r10 = v3511;

    // 0x140b940c9: sub rax, r14
    rax = v4922;

    // 0x140b940f2: mov r8, r13
    r8 = v4776;

    // 0x140b940fc: mov rcx, r8
    rcx = v4980;

    // 0x140b94103: mov r9, r8
    r9 = v4980;

    // 0x140b9410a: shr r9, cl
    r9 = v4995;

    // 0x140b94137: mov r8, r13
    r8 = v4776;

    // 0x140b94141: mov rcx, r8
    rcx = v5064;

    // 0x140b94148: mov r9, r8
    r9 = v5064;

    // 0x140b9415c: mov r12, qword ptr [rbp - 0x10]
    r12 = v3609;

    // 0x140b9418d: mov r8, rcx
    r8 = v5156;

    // 0x140b9419a: mov r9, r13
    r9 = v4776;

    // 0x140b941a4: mov rcx, r9
    rcx = v5176;

    // 0x140b941ab: mov rdx, r9
    rdx = v5176;

    // 0x140b941d0: add rax, r14
    rax = v4896;

    // 0x140b941d3: mov rcx, rdx
    rcx = v5236;

    // 0x140b941d6: sub rcx, rax
    rcx = v5262;

    // 0x140b941f4: mov r11, qword ptr [rbp - 0x48]
    r11 = v3403;

    // 0x140b941f8: mov r9, r11
    r9 = v5288;

    // 0x140b941fb: xor r9, r8
    r9 = t3;

    // 0x140b941fe: imul r9, r8
    r9 = t4;

    // 0x140b94202: mov rcx, r9
    rcx = v5299;

    // 0x140b94205: shr rcx, 0x3c
    rcx = t5;

    // 0x140b94209: mov rsi, r9
    rsi = v5299;

    // 0x140b9420c: shr rsi, 0x20
    rsi = t6;

    // 0x140b94210: shr rsi, cl
    rsi = t7;

    // 0x140b9421d: sub rdx, rax
    rdx = v5328;

    // 0x140b94220: sub rdx, rdi
    rdx = v5330;

    // 0x140b94223: xor rsi, r9
    rsi = t8;

    // 0x140b94226: imul rsi, r8
    rsi = t9;

    // 0x140b94234: mov r10, r11
    r10 = v5288;

    // 0x140b94237: xor r10, r9
    r10 = t10;

    // 0x140b9423a: imul r10, r9
    r10 = t11;

    // 0x140b9423e: mov rcx, r10
    rcx = v5368;

    // 0x140b94241: shr rcx, 0x3c
    rcx = t12;

    // 0x140b94245: mov r8, r10
    r8 = v5368;

    // 0x140b94248: shr r8, 0x20
    r8 = t13;

    // 0x140b9424c: shr r8, cl
    r8 = t14;

    // 0x140b9424f: xor r8, r10
    r8 = t15;

    // 0x140b94252: imul r8, r9
    r8 = t16;

    // 0x140b94256: xor rsi, r8
    rsi = t17;

    // 0x140b94263: mov r10, r11
    r10 = v5288;

    // 0x140b94266: xor r10, r9
    r10 = t18;

    // 0x140b94269: imul r10, r9
    r10 = t19;

    // 0x140b9426d: mov rcx, r10
    rcx = v5426;

    // 0x140b94270: shr rcx, 0x3c
    rcx = t20;

    // 0x140b94274: mov rbx, r10
    rbx = v5426;

    // 0x140b94277: shr rbx, 0x20
    rbx = t21;

    // 0x140b9427b: shr rbx, cl
    rbx = t22;

    // 0x140b94288: xor rcx, rsi
    rcx = t23;

    // 0x140b9428b: xor rbx, r10
    rbx = t24;

    // 0x140b9428e: imul rbx, r9
    rbx = t25;

    // 0x140b94292: xor rbx, r8
    rbx = t26;

    // 0x140b9429f: xor r9, rbx
    r9 = t27;

    // 0x140b942a2: or r9, rcx
    r9 = t28;

    // 0x140b942af: mov r10, r11
    r10 = v5288;

    // 0x140b942b2: xor r10, rsi
    r10 = t29;

    // 0x140b942b5: imul r10, rsi
    r10 = t30;

    // 0x140b942b9: mov rcx, r10
    rcx = v5509;

    // 0x140b942bc: shr rcx, 0x3c
    rcx = t31;

    // 0x140b942c0: mov rbx, r10
    rbx = v5509;

    // 0x140b942c3: shr rbx, 0x20
    rbx = t32;

    // 0x140b942c7: shr rbx, cl
    rbx = t33;

    // 0x140b942ca: xor rbx, r10
    rbx = t34;

    // 0x140b942cd: imul rbx, rsi
    rbx = t35;

    // 0x140b942d1: xor rbx, r8
    rbx = t36;

    // 0x140b942de: xor rcx, rbx
    rcx = t37;

    // 0x140b942ea: mov r10, qword ptr [rbp - 0x30]
    r10 = v2842;

    // 0x140b942f4: mov r12, r15
    r12 = v4254;

    // 0x140b94301: or rcx, r9
    rcx = t38;

    // 0x140b94304: sete sil
    rsi = t39;

    // 0x140b94308: mov r14, rsi
    r14 = v5611;

    // 0x140b94315: xor r11, r9
    r11 = t40;

    // 0x140b94318: imul r11, r9
    r11 = t41;

    // 0x140b9431c: mov rcx, r11
    rcx = v5624;

    // 0x140b9431f: shr rcx, 0x3c
    rcx = t42;

    // 0x140b94323: mov rsi, r11
    rsi = v5624;

    // 0x140b94326: shr rsi, 0x20
    rsi = t43;

    // 0x140b9432a: shr rsi, cl
    rsi = t44;

    // 0x140b9432d: xor rsi, r11
    rsi = t45;

    // 0x140b94330: imul rsi, r9
    rsi = t46;

    // 0x140b94334: xor rsi, r8
    rsi = t47;

    // 0x140b9433b: mov rcx, rsi
    rcx = v5664;

    // 0x140b9433e: sub rcx, rax
    rcx = v5682;

    // 0x140b94341: sub rcx, rdi
    rcx = v5684;

    // 0x140b94344: sub rcx, rdx
    rcx = v5692;

    // 0x140b94351: add r8, rcx
    r8 = t48;

    // 0x140b94354: mov rcx, r10
    rcx = v5578;

    // 0x140b9435a: mov r10, r14
    r10 = v5720;

    // 0x140b9435d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3184;

    // 0x140b9436d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2805;

    // 0x140b94371: xor rbx, r9
    rbx = v5738;

    // 0x140b94378: mov rcx, rbx
    rcx = v5749;

    // 0x140b9437f: mov r14, rbx
    r14 = v5749;

    // 0x140b9439b: sub r14, rax
    r14 = v5789;

    // 0x140b9439e: sub r14, rdi
    r14 = v5800;

    // 0x140b943a1: sub r14, rdx
    r14 = v5808;

    // 0x140b943a4: sub r14, r8
    r14 = v5816;

    // 0x140b943b4: add rax, qword ptr [rbp - 0x88]
    rax = v3351;

    // 0x140b943bb: add rax, rdi
    rax = v5842;

    // 0x140b943be: add rax, rdx
    rax = v5850;

    // 0x140b943c1: add rax, r8
    rax = v5858;

    // 0x140b943d5: add rdx, rcx
    rdx = v5876;

    // 0x140b943d8: mov r11, rdx
    r11 = v5888;

    // 0x140b943e9: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3364;

    // 0x140b943f0: imul rax, rdi
    rax = t49;

    // 0x140b943f4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3431;

    // 0x140b943fb: sub rdi, rcx
    rdi = t50;

    // 0x140b943fe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4816;

    // 0x140b94406: lea r8, [rcx + rdx]
    r8 = v5917;

    // 0x140b9440a: sub rax, r8
    rax = t51;

    // 0x140b9440d: mov r15, qword ptr [rbp - 0x28]
    r15 = v4904;

    // 0x140b94415: add rdx, rax
    rdx = v5945;

    // 0x140b94418: sub rdi, rdx
    rdi = v5919;

    // 0x140b9441e: mov r9, rdx
    r9 = v5965;

    // 0x140b94421: sub rdx, rcx
    rdx = t52;

    // 0x140b9442d: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3483;

    // 0x140b94434: mov rbx, r14
    rbx = v6000;

    // 0x140b9443a: add rdx, rbx
    rdx = v5975;

    // 0x140b9443d: mov rcx, rdi
    rcx = v5957;

    // 0x140b94440: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5207;

    // 0x140b94448: sub r9, rcx
    r9 = v5973;

    // 0x140b9444f: sub rdx, rcx
    rdx = v6011;

    // 0x140b94452: add rcx, r9
    rcx = v6035;

    // 0x140b94455: sub rdx, r9
    rdx = v6039;

    // 0x140b94458: add rax, r8
    rax = v5933;

    // 0x140b9445b: sub rdi, rcx
    rdi = v5957;

    // 0x140b9445e: add rax, rcx
    rax = v6063;

    // 0x140b94465: sub rdx, rdi
    rdx = v6055;

    // 0x140b94468: add rax, rdi
    rax = v6079;

    // 0x140b9446b: mov rdi, rsi
    rdi = v5731;

    // 0x140b94472: add rax, rdx
    rax = v6099;

    // 0x140b94475: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x140b94480: mov rax, r13
    rax = v5591;

    // 0x140b94483: or rax, r15
    rax = v5943;

    // 0x140b94486: or rax, qword ptr [rbp - 0xa0]
    rax = v4757;

    // 0x140b94494: or rax, rbx
    rax = v6161;

    // 0x140b944ac: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3213;

    // 0x140b944b3: imul rdx, rsi
    rdx = t53;

    // 0x140b944b7: mov r9, r10
    r9 = v5727;

    // 0x140b944c1: or rax, r10
    rax = v6175;

    // 0x140b944c4: imul rax, rsi
    rax = v6186;

    // 0x140b944d5: imul rsi, rax
    rsi = t54;

    // 0x140b944d9: add rsi, rdx
    rsi = t55;

    // 0x140b944dc: imul rax, rcx
    rax = t56;

    // 0x140b944e0: add rax, qword ptr [rbp - 0xf8]
    rax = t57;

    // 0x140b944eb: mov r11, rdi
    r11 = v6107;

    // 0x140b944ee: add rax, rsi
    rax = v6229;

    // 0x140b944f5: mov r10, r8
    r10 = v6121;

    // 0x140b94506: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3418;

    // 0x140b9450d: imul r8, rcx
    r8 = t58;

    // 0x140b9451d: or rdx, rbx
    rdx = v6297;

    // 0x140b94524: or rdx, r13
    rdx = v6304;

    // 0x140b94527: or rdx, r9
    rdx = v6322;

    // 0x140b9452a: imul rdx, rcx
    rdx = v6280;

    // 0x140b9453c: imul rdi, rdx
    rdi = t59;

    // 0x140b94540: add rdi, r8
    rdi = t60;

    // 0x140b94543: imul rcx, r9
    rcx = t61;

    // 0x140b94547: mov rsi, r14
    rsi = v6000;

    // 0x140b9454a: mov r9, r14
    r9 = v6000;

    // 0x140b9454d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3390;

    // 0x140b94551: or r9, rbx
    r9 = v6364;

    // 0x140b94554: lea r8, [r14 + rbx]
    r8 = v6364;

    // 0x140b94558: mov rax, r8
    rax = v6373;

    // 0x140b9456b: and rax, r9
    rax = t62;

    // 0x140b94572: shr rbx, 0x22
    rbx = t63;

    // 0x140b94579: or r12d, ebx
    r12 = t64;

    // 0x140b9457f: adc esi, ebx
    rsi = t65;

    // 0x140b94587: sbb esi, r12d
    rsi = t66;

    // 0x140b94594: imul rdx, rax
    rdx = t67;

    // 0x140b94598: add rdx, rcx
    rdx = t68;

    // 0x140b9459b: add rdx, r8
    rdx = v6472;

    // 0x140b9459e: shl rsi, 0x22
    rsi = t69;

    // 0x140b945a2: add rdx, rsi
    rdx = t70;

    // 0x140b945a9: add rdx, rdi
    rdx = v6348;

    // 0x140b945ac: mov rsi, r10
    rsi = v6274;

    // 0x140b945b6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4250;

    // 0x140b945bd: mov rdi, rcx
    rdi = v6528;

    // 0x140b945c0: mov r10, qword ptr [rbp - 0x18]
    r10 = v4816;

    // 0x140b945e4: add rax, rcx
    rax = v6528;

    // 0x140b9460f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x140b94617: add rdi, rdx
    rdi = v6558;

    // 0x140b9461e: add rax, rdi
    rax = v6550;

    // 0x140b94621: lea r9, [rdx + rcx]
    r9 = v6558;

    // 0x140b94625: sub r9, rdi
    r9 = v6613;

    // 0x140b9462b: sub rdx, rdi
    rdx = v6623;

    // 0x140b9462e: mov rdi, r9
    rdi = v6615;

    // 0x140b94631: mov r14, qword ptr [rbp - 0x20]
    r14 = v5207;

    // 0x140b94639: add rax, rdi
    rax = v6605;

    // 0x140b9463c: sub rdx, rdi
    rdx = v6631;

    // 0x140b9463f: sub r9, rdi
    r9 = v6615;

    // 0x140b94642: mov rdi, r13
    rdi = v5591;

    // 0x140b94649: add rax, rdx
    rax = v6647;

    // 0x140b9464c: sub r9, rdx
    r9 = v6663;

    // 0x140b9464f: mov rdx, r11
    rdx = v6253;

    // 0x140b94652: mov r13, r11
    r13 = v6253;

    // 0x140b94655: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5727;

    // 0x140b9465c: or rdx, rcx
    rdx = v6697;

    // 0x140b94667: add r9, rax
    r9 = v6677;

    // 0x140b94689: add rax, r9
    rax = v6746;

    // 0x140b94694: sub r9, rax
    r9 = v6742;

    // 0x140b946a1: add rbx, r9
    rbx = v6779;

    // 0x140b946a8: sub r9, rbx
    r9 = v6771;

    // 0x140b946b5: add r14, r9
    r14 = v6801;

    // 0x140b946b8: mov r11, rdi
    r11 = v6671;

    // 0x140b946bf: sub r9, r14
    r9 = v6793;

    // 0x140b946cc: add r15, r9
    r15 = v6825;

    // 0x140b946cf: mov r10, rcx
    r10 = v6697;

    // 0x140b946d6: sub r9, r15
    r9 = v6817;

    // 0x140b946e3: add rdx, r9
    rdx = v6849;

    // 0x140b946f4: or r9, rcx
    r9 = v6870;

    // 0x140b946f7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3457;

    // 0x140b946fe: xor r8, rcx
    r8 = t71;

    // 0x140b94701: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3470;

    // 0x140b94708: sub rdi, r8
    rdi = t72;

    // 0x140b9470b: imul rdi, r9
    rdi = v6895;

    // 0x140b9470f: mov rax, qword ptr [rbp - 0x110]
    rax = v3496;

    // 0x140b94716: sub rax, r8
    rax = t73;

    // 0x140b94719: sub rax, rdi
    rax = t74;

    // 0x140b94728: mov r12, r13
    r12 = v6695;

    // 0x140b9472b: or r12, r9
    r12 = v6877;

    // 0x140b9472e: mov r9, qword ptr [rbp - 0x40]
    r9 = v2805;

    // 0x140b94732: mov r13, qword ptr [rbp - 0x120]
    r13 = v3444;

    // 0x140b94739: sub r13, r9
    r13 = v6955;

    // 0x140b9473c: imul r12, r13
    r12 = v6957;

    // 0x140b94740: add r12, r9
    r12 = v6965;

    // 0x140b94743: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x140b9474e: sub rcx, r9
    rcx = v6884;

    // 0x140b94751: mov r12, r9
    r12 = v6953;

    // 0x140b94754: mov r13, qword ptr [rbp - 0x30]
    r13 = v6304;

    // 0x140b94758: imul r13, rcx
    r13 = v6990;

    // 0x140b9475c: lea r9, [rdi + r8]
    r9 = t75;

    // 0x140b94760: sub r8, r12
    r8 = v6886;

    // 0x140b94763: sub r8, r13
    r8 = t76;

    // 0x140b9476a: add r12, r13
    r12 = v7002;

    // 0x140b9476d: sub rcx, r13
    rcx = t77;

    // 0x140b94770: add r12, r8
    r12 = v7028;

    // 0x140b94773: sub rcx, r8
    rcx = v7036;

    // 0x140b9477b: add rcx, r12
    rcx = v7044;

    // 0x140b9477e: mov r12, rsi
    r12 = v6977;

    // 0x140b94788: add rax, r9
    rax = v7006;

    // 0x140b9479c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3351;

    // 0x140b947bb: mov r13, qword ptr [rbp - 0x60]
    r13 = v2807;

    // 0x140b947d2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4904;

    // 0x140b94809: mov r8, r13
    r8 = v7149;

    // 0x140b94877: mov r9, qword ptr [rbp - 0x90]
    r9 = v2792;

    // 0x140b94914: add rcx, qword ptr [rbp - 0x48]
    rcx = t78;

    // 0x140b9492f: add rcx, r9
    rcx = v7397;

    // 0x140b94932: add rcx, qword ptr [rbp - 0x50]
    rcx = v7615;

    // 0x140b94936: add rcx, rbx
    rcx = v7623;

    // 0x140b94939: add rcx, r14
    rcx = v7631;

    // 0x140b9493c: add rcx, r15
    rcx = v7639;

    // 0x140b9493f: add rcx, qword ptr [rbp - 0x10]
    rcx = v7647;

    // 0x140b9495b: pop rbp
    rbp = v2057;

    // 0x140446b8f: mov rsp, r12
    rsp = v7072;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6113;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6255;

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
    r9 = v6507;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6721;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6969;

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
    rdi = v7064;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7085;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140446b9f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t79;
    *(uint8_t*)0x7fff001fee4e = t80;
    *(uint8_t*)0x7fff001fee4d = t81;
    *(uint8_t*)0x7fff001fee4c = t82;
    *(uint8_t*)0x7fff001fee4b = t83;
    *(uint8_t*)0x7fff001fee4a = t84;
    *(uint8_t*)0x7fff001fee49 = t85;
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
    *(uint8_t*)0x7fff001fee77 = t86;
    *(uint8_t*)0x7fff001fee76 = t87;
    *(uint8_t*)0x7fff001fee75 = t88;
    *(uint8_t*)0x7fff001fee74 = t89;
    *(uint8_t*)0x7fff001fee73 = t90;
    *(uint8_t*)0x7fff001fee72 = t91;
    *(uint8_t*)0x7fff001fee71 = t92;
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
    *(uint8_t*)0x7fff001fee97 = t93;
    *(uint8_t*)0x7fff001fee96 = t94;
    *(uint8_t*)0x7fff001fee95 = t95;
    *(uint8_t*)0x7fff001fee94 = t96;
    *(uint8_t*)0x7fff001fee93 = t97;
    *(uint8_t*)0x7fff001fee92 = t98;
    *(uint8_t*)0x7fff001fee91 = t99;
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
    *(uint8_t*)0x7fff001feecf = t100;
    *(uint8_t*)0x7fff001feece = t101;
    *(uint8_t*)0x7fff001feecd = t102;
    *(uint8_t*)0x7fff001feecc = t103;
    *(uint8_t*)0x7fff001feecb = t104;
    *(uint8_t*)0x7fff001feeca = t105;
    *(uint8_t*)0x7fff001feec9 = t106;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t107;
    *(uint8_t*)0x7fff001fee26 = t108;
    *(uint8_t*)0x7fff001fee25 = t109;
    *(uint8_t*)0x7fff001fee24 = t110;
    *(uint8_t*)0x7fff001fee23 = t111;
    *(uint8_t*)0x7fff001fee22 = t112;
    *(uint8_t*)0x7fff001fee21 = t113;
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
    *(uint8_t*)0x7fff001fef2f = t114;
    *(uint8_t*)0x7fff001fef2e = t115;
    *(uint8_t*)0x7fff001fef2d = t116;
    *(uint8_t*)0x7fff001fef2c = t117;
    *(uint8_t*)0x7fff001fef2b = t118;
    *(uint8_t*)0x7fff001fef2a = t119;
    *(uint8_t*)0x7fff001fef29 = t120;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t121;
    *(uint8_t*)0x7fff001fef3e = t122;
    *(uint8_t*)0x7fff001fef3d = t123;
    *(uint8_t*)0x7fff001fef3c = t124;
    *(uint8_t*)0x7fff001fef3b = t125;
    *(uint8_t*)0x7fff001fef3a = t126;
    *(uint8_t*)0x7fff001fef39 = t127;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t128;
    *(uint8_t*)0x7fff001fef46 = t129;
    *(uint8_t*)0x7fff001fef45 = t130;
    *(uint8_t*)0x7fff001fef44 = t131;
    *(uint8_t*)0x7fff001fef43 = t132;
    *(uint8_t*)0x7fff001fef42 = t133;
    *(uint8_t*)0x7fff001fef41 = t134;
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
    *(uint8_t*)0x7fff001fef67 = t135;
    *(uint8_t*)0x7fff001fef66 = t136;
    *(uint8_t*)0x7fff001fef65 = t137;
    *(uint8_t*)0x7fff001fef64 = t138;
    *(uint8_t*)0x7fff001fef63 = t139;
    *(uint8_t*)0x7fff001fef62 = t140;
    *(uint8_t*)0x7fff001fef61 = t141;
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
    *(uint8_t*)0x7fff001fef97 = t142;
    *(uint8_t*)0x7fff001fef96 = t143;
    *(uint8_t*)0x7fff001fef95 = t144;
    *(uint8_t*)0x7fff001fef94 = t145;
    *(uint8_t*)0x7fff001fef93 = t146;
    *(uint8_t*)0x7fff001fef92 = t147;
    *(uint8_t*)0x7fff001fef91 = t148;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t149;
    *(uint8_t*)0x7fff001fef9e = t150;
    *(uint8_t*)0x7fff001fef9d = t151;
    *(uint8_t*)0x7fff001fef9c = t152;
    *(uint8_t*)0x7fff001fef9b = t153;
    *(uint8_t*)0x7fff001fef9a = t154;
    *(uint8_t*)0x7fff001fef99 = t155;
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
    *(uint8_t*)0x7fff001fefb7 = t156;
    *(uint8_t*)0x7fff001fefb6 = t157;
    *(uint8_t*)0x7fff001fefb5 = t158;
    *(uint8_t*)0x7fff001fefb4 = t159;
    *(uint8_t*)0x7fff001fefb3 = t160;
    *(uint8_t*)0x7fff001fefb2 = t161;
    *(uint8_t*)0x7fff001fefb1 = t162;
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

    // 0x1404385d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14178a3fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14178a40f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b93a04: push rbp
    *(uint8_t*)0x7fff001fee37 = t135;
    *(uint8_t*)0x7fff001fee36 = t136;
    *(uint8_t*)0x7fff001fee35 = t137;
    *(uint8_t*)0x7fff001fee34 = t138;
    *(uint8_t*)0x7fff001fee33 = t139;
    *(uint8_t*)0x7fff001fee32 = t140;
    *(uint8_t*)0x7fff001fee31 = t141;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b93a17: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140b93a38: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb6e6acd8835508dd;

    // 0x140b93a3b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140b93a4b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb6e6acd8835508de;

    // 0x140b93b15: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xd7;
    *(uint8_t*)0x7fff001fed66 = 0xae;
    *(uint8_t*)0x7fff001fed65 = 0x19;
    *(uint8_t*)0x7fff001fed64 = 0x37;
    *(uint8_t*)0x7fff001fed63 = 0x49;
    *(uint8_t*)0x7fff001fed62 = 0x9c;
    *(uint8_t*)0x7fff001fed61 = 0x38;
    *(uint64_t*)0x7fff001fed60 = v2979;

    // 0x140b93b74: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93ba6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t163;
    *(uint8_t*)0x7fff001fed4e = t164;
    *(uint8_t*)0x7fff001fed4d = t165;
    *(uint8_t*)0x7fff001fed4c = t166;
    *(uint8_t*)0x7fff001fed4b = t167;
    *(uint8_t*)0x7fff001fed4a = t168;
    *(uint8_t*)0x7fff001fed49 = t169;
    *(uint64_t*)0x7fff001fed48 = v3213;

    // 0x140b93bad: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3184;

    // 0x140b93bdc: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t170;
    *(uint8_t*)0x7fff001fed3e = t171;
    *(uint8_t*)0x7fff001fed3d = t172;
    *(uint8_t*)0x7fff001fed3c = t173;
    *(uint8_t*)0x7fff001fed3b = t174;
    *(uint8_t*)0x7fff001fed3a = t175;
    *(uint8_t*)0x7fff001fed39 = t176;
    *(uint64_t*)0x7fff001fed38 = v3273;

    // 0x140b93be7: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2842;

    // 0x140b93c02: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf24486c02254e379;

    // 0x140b93c13: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf24486c02254e37a;

    // 0x140b93c16: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x47;
    *(uint8_t*)0x7fff001fedd6 = 0x15;
    *(uint8_t*)0x7fff001fedd5 = 0xfb;
    *(uint8_t*)0x7fff001fedd4 = 0xee;
    *(uint8_t*)0x7fff001fedd3 = 0x4f;
    *(uint8_t*)0x7fff001fedd2 = 0x43;
    *(uint8_t*)0x7fff001fedd1 = 0xec;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x140b93c1e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x4;
    *(uint8_t*)0x7fff001fedae = 0xde;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0xb6;
    *(uint8_t*)0x7fff001fedab = 0x4c;
    *(uint8_t*)0x7fff001fedaa = 0x94;
    *(uint8_t*)0x7fff001feda9 = 0x4b;
    *(uint64_t*)0x7fff001feda8 = v3351;

    // 0x140b93c2a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t177;
    *(uint8_t*)0x7fff001fed6e = t178;
    *(uint8_t*)0x7fff001fed6d = t179;
    *(uint8_t*)0x7fff001fed6c = t180;
    *(uint8_t*)0x7fff001fed6b = t181;
    *(uint8_t*)0x7fff001fed6a = t182;
    *(uint8_t*)0x7fff001fed69 = t183;
    *(uint64_t*)0x7fff001fed68 = v3364;

    // 0x140b93c36: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3377;

    // 0x140b93c3f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t184;
    *(uint8_t*)0x7fff001fedde = t185;
    *(uint8_t*)0x7fff001feddd = t186;
    *(uint8_t*)0x7fff001feddc = t187;
    *(uint8_t*)0x7fff001feddb = t188;
    *(uint8_t*)0x7fff001fedda = t189;
    *(uint8_t*)0x7fff001fedd9 = t190;
    *(uint64_t*)0x7fff001fedd8 = v3390;

    // 0x140b93c4b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t191;
    *(uint8_t*)0x7fff001fedee = t192;
    *(uint8_t*)0x7fff001feded = t193;
    *(uint8_t*)0x7fff001fedec = t194;
    *(uint8_t*)0x7fff001fedeb = t195;
    *(uint8_t*)0x7fff001fedea = t196;
    *(uint8_t*)0x7fff001fede9 = t197;
    *(uint64_t*)0x7fff001fede8 = v3403;

    // 0x140b93c5f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t198;
    *(uint8_t*)0x7fff001fed46 = t199;
    *(uint8_t*)0x7fff001fed45 = t200;
    *(uint8_t*)0x7fff001fed44 = t201;
    *(uint8_t*)0x7fff001fed43 = t202;
    *(uint8_t*)0x7fff001fed42 = t203;
    *(uint8_t*)0x7fff001fed41 = t204;
    *(uint64_t*)0x7fff001fed40 = v3418;

    // 0x140b93c6e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t205;
    *(uint8_t*)0x7fff001fed76 = t206;
    *(uint8_t*)0x7fff001fed75 = t207;
    *(uint8_t*)0x7fff001fed74 = t208;
    *(uint8_t*)0x7fff001fed73 = t209;
    *(uint8_t*)0x7fff001fed72 = t210;
    *(uint8_t*)0x7fff001fed71 = t211;
    *(uint64_t*)0x7fff001fed70 = v3431;

    // 0x140b93c7d: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t212;
    *(uint8_t*)0x7fff001fed16 = t213;
    *(uint8_t*)0x7fff001fed15 = t214;
    *(uint8_t*)0x7fff001fed14 = t215;
    *(uint8_t*)0x7fff001fed13 = t216;
    *(uint8_t*)0x7fff001fed12 = t217;
    *(uint8_t*)0x7fff001fed11 = t218;
    *(uint64_t*)0x7fff001fed10 = v3444;

    // 0x140b93c8c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t219;
    *(uint8_t*)0x7fff001fed1e = t220;
    *(uint8_t*)0x7fff001fed1d = t221;
    *(uint8_t*)0x7fff001fed1c = t222;
    *(uint8_t*)0x7fff001fed1b = t223;
    *(uint8_t*)0x7fff001fed1a = t224;
    *(uint8_t*)0x7fff001fed19 = t225;
    *(uint64_t*)0x7fff001fed18 = v3457;

    // 0x140b93c9b: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t226;
    *(uint8_t*)0x7fff001fed2e = t227;
    *(uint8_t*)0x7fff001fed2d = t228;
    *(uint8_t*)0x7fff001fed2c = t229;
    *(uint8_t*)0x7fff001fed2b = t230;
    *(uint8_t*)0x7fff001fed2a = t231;
    *(uint8_t*)0x7fff001fed29 = t232;
    *(uint64_t*)0x7fff001fed28 = v3470;

    // 0x140b93ca6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3483;

    // 0x140b93cb1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3496;

    // 0x140b93cc0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3511;

    // 0x140b93d08: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3609;

    // 0x140b93d14: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140b93d45: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3690;

    // 0x140b93d5f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3725;

    // 0x140b93d80: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140b93da5: cmp edi, 0xec4445
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93db1: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93dd7: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93ddf: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93e2c: cmp qword ptr [rbp - 0x18], rax
    *(bytes<0>*)<sym> = v3690;

    // 0x140b93e33: cmp r8, rax
    *(bytes<0>*)<sym> = v3743;

    // 0x140b93e55: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93e62: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93ed3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x3f;
    *(uint8_t*)0x7fff001fed7e = 0x2f;
    *(uint8_t*)0x7fff001fed7d = 0x58;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0x3f;
    *(uint8_t*)0x7fff001fed7a = 0xec;
    *(uint8_t*)0x7fff001fed79 = 0x44;
    *(uint64_t*)0x7fff001fed78 = v4250;

    // 0x140b93f79: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x68;
    *(uint8_t*)0x7fff001fed36 = 0xfa;
    *(uint8_t*)0x7fff001fed35 = 0x63;
    *(uint8_t*)0x7fff001fed34 = 0x52;
    *(uint8_t*)0x7fff001fed33 = 0x85;
    *(uint8_t*)0x7fff001fed32 = 0x2a;
    *(uint8_t*)0x7fff001fed31 = 0x12;
    *(uint64_t*)0x7fff001fed30 = v4508;

    // 0x140b93fa2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4559;

    // 0x140b93fea: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4646;

    // 0x140b94037: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1625484eaf6e8515;

    // 0x140b9403d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4757;

    // 0x140b94076: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4816;

    // 0x140b940bb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4904;

    // 0x140b940df: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd5cf7c2abd59ad69;

    // 0x140b940e5: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140b94123: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed2fdd7a2a5c93dc;

    // 0x140b9412a: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140b94160: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v4500;

    // 0x140b94178: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4476359c6169776c;

    // 0x140b94183: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140b941bb: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5207;

    // 0x140b941c9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x40;
    *(uint8_t*)0x7fff001fed55 = 0xef;
    *(uint8_t*)0x7fff001fed54 = 0xa7;
    *(uint8_t*)0x7fff001fed53 = 0x59;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0x22;
    *(uint64_t*)0x7fff001fed50 = v5236;

    // 0x140b94337: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t233;
    *(uint8_t*)0x7fff001fedee = t234;
    *(uint8_t*)0x7fff001feded = t235;
    *(uint8_t*)0x7fff001fedec = t236;
    *(uint8_t*)0x7fff001fedeb = t237;
    *(uint8_t*)0x7fff001fedea = t238;
    *(uint8_t*)0x7fff001fede9 = t239;
    *(uint64_t*)0x7fff001fede8 = v5664;

    // 0x140b943db: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x95;
    *(uint8_t*)0x7fff001fedfe = 0xe9;
    *(uint8_t*)0x7fff001fedfd = 0xfb;
    *(uint8_t*)0x7fff001fedfc = 0xee;
    *(uint8_t*)0x7fff001fedfb = 0xbb;
    *(uint8_t*)0x7fff001fedfa = 0x36;
    *(uint8_t*)0x7fff001fedf9 = 0x9d;
    *(uint64_t*)0x7fff001fedf8 = v5888;

    // 0x140b94479: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0xe9;
    *(uint8_t*)0x7fff001fee45 = 0xfb;
    *(uint8_t*)0x7fff001fee44 = 0xee;
    *(uint8_t*)0x7fff001fee43 = 0xbb;
    *(uint8_t*)0x7fff001fee42 = 0x36;
    *(uint8_t*)0x7fff001fee41 = 0x9d;
    *(uint64_t*)0x7fff001fee40 = v5896;

    // 0x140b9447c: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
    *(uint64_t*)0x7fff001fee48 = v6113;

    // 0x140b944ba: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5727;

    // 0x140b944f1: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
    *(uint64_t*)0x7fff001fee70 = v6255;

    // 0x140b94520: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6304;

    // 0x140b94579: or r12d, ebx
    *(bytes<0>*)<sym> = t254;

    // 0x140b9457c: cmp rax, r14
    *(bytes<0>*)<sym> = v6394;

    // 0x140b9457f: adc esi, ebx
    *(bytes<0>*)<sym> = t255;

    // 0x140b94584: cmp rax, r8
    *(bytes<0>*)<sym> = v6394;

    // 0x140b94587: sbb esi, r12d
    *(bytes<0>*)<sym> = t256;

    // 0x140b945af: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v6507;

    // 0x140b9465f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6699;

    // 0x140b9466a: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x3f;
    *(uint8_t*)0x7fff001fef36 = 0x2f;
    *(uint8_t*)0x7fff001fef35 = 0x58;
    *(uint8_t*)0x7fff001fef34 = 0x63;
    *(uint8_t*)0x7fff001fef33 = 0x3f;
    *(uint8_t*)0x7fff001fef32 = 0xec;
    *(uint8_t*)0x7fff001fef31 = 0x44;
    *(uint64_t*)0x7fff001fef30 = v6721;

    // 0x140b94690: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6756;

    // 0x140b94724: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6929;

    // 0x140b94747: mov qword ptr [rsi + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
    *(uint64_t*)0x7fff001fef40 = v6969;

    // 0x140b94781: mov qword ptr [rsi + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
    *(uint64_t*)0x7fff001fef98 = v7064;

    // 0x140b9478b: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
    *(uint64_t*)0x7fff001fefb0 = v7085;

    // 0x140b947fd: mov dword ptr [r12 + 0x198], r8d
    *(uint8_t*)0x7fff001fefdb = 0xca;
    *(uint8_t*)0x7fff001fefda = 0xa5;
    *(uint8_t*)0x7fff001fefd9 = 0x1e;
    *(uint32_t*)0x7fff001fefd8 = 0xcaa51ecc;

    // 0x140b94842: mov dword ptr [r12 + 0x19c], r8d
    *(uint8_t*)0x7fff001fefdf = 0x2e;
    *(uint8_t*)0x7fff001fefde = 0xa6;
    *(uint8_t*)0x7fff001fefdd = 0x90;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint32_t*)0x7fff001fefdc = 0x2ea69094;

    // 0x140b9486f: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = 0x61;
    *(uint8_t*)0x7fff001fefe2 = 0x7a;
    *(uint8_t*)0x7fff001fefe1 = 0xe4;
    *(uint8_t*)0x7fff001fefe0 = 0x8a;
    *(uint32_t*)0x7fff001fefe0 = 0x617ae48a;

    // 0x140b948aa: mov dword ptr [r12 + 0x1a4], r8d
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0xde;
    *(uint8_t*)0x7fff001fefe4 = 0x86;
    *(uint32_t*)0x7fff001fefe4 = 0x403cde86;

    // 0x140b948e6: mov dword ptr [r12 + 0x1a8], edi
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x140b948ff: mov dword ptr [r12 + 0x1ac], edi
    *(uint8_t*)0x7fff001fefef = 0x3f;
    *(uint8_t*)0x7fff001fefee = 0x4b;
    *(uint8_t*)0x7fff001fefed = 0xbf;
    *(uint8_t*)0x7fff001fefec = 0xd4;
    *(uint32_t*)0x7fff001fefec = 0x3f4bbfd4;

    // 0x140b94918: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t285;
    *(uint8_t*)0x7fff001feff6 = t286;
    *(uint8_t*)0x7fff001feff5 = t287;
    *(uint8_t*)0x7fff001feff4 = t288;
    *(uint8_t*)0x7fff001feff3 = t289;
    *(uint8_t*)0x7fff001feff2 = t290;
    *(uint8_t*)0x7fff001feff1 = t291;
    *(uint64_t*)0x7fff001feff0 = v7590;

    // 0x140446b92: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x140446b97;

    // 0x140446b9f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x140446ba3;

    // 0x3f2f58633fec5b83: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = 0x20;
```
