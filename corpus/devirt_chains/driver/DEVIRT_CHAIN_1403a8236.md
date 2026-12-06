# Devirtualized pseudocode — chain driver_1403a8236

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a8236` |
| seed | `0xe4b721cd859f9e0f` |
| insns_emulated | `10000` |
| expected_insns | `966` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4618` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 920 |
| raw mem_writes | 19026 |
| stmts after lifting | 19946 |
| constant-only writes before fold | 19195 |
| constant-only writes after fold  | 19195 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 18576 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x461a
```

## CSE common sub-expressions

```
    t1 = (v5498 ^ v5494)
    t2 = (v5500 * v5494)
    t3 = (v5511 >> 0x3c)
    t4 = (v5520 >> 0x20)
    t5 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
    t6 = (v5529 ^ v5507)
    t7 = (v5546 * v5494)
    t8 = (v5559 ^ v5557)
    t9 = (v5561 * v5557)
   t10 = (v5572 >> 0x3c)
   t11 = (v5581 >> 0x20)
   t12 = (v5583 >> (zext<64>(extract<7:0>(v5574)) & 0x3f))
   t13 = (v5590 ^ v5568)
   t14 = (v5597 * v5557)
   t15 = (v5604 ^ v5553)
   t16 = (v5615 ^ v5608)
   t17 = (v5626 ^ v5624)
   t18 = (v5628 * v5624)
   t19 = (v5639 >> 0x3c)
   t20 = (v5648 >> 0x20)
   t21 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
   t22 = (v5657 ^ v5635)
   t23 = (v5664 * v5624)
   t24 = (v5671 ^ v5553)
   t25 = (v5682 ^ v5675)
   t26 = (v5684 | v5617)
   t27 = concat(extract<63:8>(v5617), ((v5748 == 1) ? 0x1 : 0x0))
   t28 = (v5754 ^ v5752)
   t29 = (v5756 * v5752)
   t30 = (v5767 >> 0x3c)
   t31 = (v5776 >> 0x20)
   t32 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
   t33 = concat(extract<63:8>(v5617), 0x0)
   t34 = (v5785 ^ v5763)
   t35 = (v5799 * v5752)
   t36 = (v5806 ^ v5553)
   t37 = concat(0x0, ((v5832 == 1) ? 0x1 : 0x0))
   t38 = (v5840 ^ v5838)
   t39 = (v5842 * v5838)
   t40 = (v5853 >> 0x3c)
   t41 = (v5862 >> 0x20)
   t42 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
   t43 = (v5871 ^ v5849)
   t44 = (v5887 * v5838)
   t45 = (v5894 ^ v5553)
   t46 = (v5916 - v5032)
   t47 = (v5950 + v5942)
   t48 = zext<?>(v6015)
   t49 = zext<?>(v6018)
   t50 = zext<?>(v6026)
   t51 = zext<?>(v6029)
   t52 = zext<?>(v6037)
   t53 = zext<?>(v6046)
   t54 = zext<?>(v6049)
   t55 = zext<?>(v6057)
   t56 = zext<?>(v6066)
   t57 = zext<?>(v6075)
   t58 = zext<?>(v6084)
   t59 = (v6092 >> 0x1b)
   t60 = zext<?>(v6101)
   t61 = zext<?>(v6104)
   t62 = (v6112 >> 0x1a)
   t63 = zext<?>(v6121)
   t64 = concat(0x0, (((~(v6138) & ~(v6142)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v6154)
   t66 = zext<?>(v6165)
   t67 = zext<?>(v6174)
   t68 = (v6175 << 0x1b)
   t69 = (v6085 | v6185)
   t70 = zext<?>(v6199)
   t71 = zext<?>(v6207)
   t72 = (v6215 >> 0x36)
   t73 = (v6013 >> 0x35)
   t74 = zext<?>(v6231)
   t75 = zext<?>(v6239)
   t76 = zext<?>(v6248)
   t77 = concat(0x0, ((v6269 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6273)
   t79 = concat(0x0, (((~(v6290) & ~(v6294)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6298)
   t81 = zext<?>(v6306)
   t82 = concat(extract<63:16>(v6217), (extract<15:0>(v6217) + zext<?>(v6317)))
   t83 = zext<?>(v6348)
   t84 = (v6357 & v6192)
   t85 = zext<?>(v6366)
   t86 = (v6367 << 0x36)
   t87 = (v6359 | v6375)
   t88 = (v6420 - v6382)
   t89 = (v6382 + v6430)
   t90 = -(v6434)
   t91 = (v6422 - v6458)
   t92 = (v6485 - v6434)
   t93 = (v6487 + v6478)
   t94 = (v6529 + v6521)
   t95 = (v6604 - v6606)
   t96 = (v6672 + v6606)
   t97 = (v7097 * v7099)
   t98 = (v7139 - v7135)
   t99 = (v7105 - v7135)
  t100 = (v7312 - v7314)
  t101 = (v7324 - v7314)
  t102 = (v7314 + v7336)
  t103 = (v7326 - v7336)
  t104 = (v7316 - v7336)
  t105 = (v7436 - v7414)
  t106 = (v7458 + v7450)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2054)
  t122 = extract<55:48>(v2054)
  t123 = extract<47:40>(v2054)
  t124 = extract<39:32>(v2054)
  t125 = extract<31:24>(v2054)
  t126 = extract<23:16>(v2054)
  t127 = extract<15:8>(v2054)
  t128 = extract<63:56>(v2058)
  t129 = extract<55:48>(v2058)
  t130 = extract<47:40>(v2058)
  t131 = extract<39:32>(v2058)
  t132 = extract<31:24>(v2058)
  t133 = extract<23:16>(v2058)
  t134 = extract<15:8>(v2058)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2053)
  t150 = extract<55:48>(v2053)
  t151 = extract<47:40>(v2053)
  t152 = extract<39:32>(v2053)
  t153 = extract<31:24>(v2053)
  t154 = extract<23:16>(v2053)
  t155 = extract<15:8>(v2053)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v2403)
  t171 = extract<55:48>(v2403)
  t172 = extract<47:40>(v2403)
  t173 = extract<39:32>(v2403)
  t174 = extract<31:24>(v2403)
  t175 = extract<23:16>(v2403)
  t176 = extract<15:8>(v2403)
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v3373)
  t192 = extract<55:48>(v3373)
  t193 = extract<47:40>(v3373)
  t194 = extract<39:32>(v3373)
  t195 = extract<31:24>(v3373)
  t196 = extract<23:16>(v3373)
  t197 = extract<15:8>(v3373)
  t198 = extract<63:56>(v3386)
  t199 = extract<55:48>(v3386)
  t200 = extract<47:40>(v3386)
  t201 = extract<39:32>(v3386)
  t202 = extract<31:24>(v3386)
  t203 = extract<23:16>(v3386)
  t204 = extract<15:8>(v3386)
  t205 = extract<63:56>(v3412)
  t206 = extract<55:48>(v3412)
  t207 = extract<47:40>(v3412)
  t208 = extract<39:32>(v3412)
  t209 = extract<31:24>(v3412)
  t210 = extract<23:16>(v3412)
  t211 = extract<15:8>(v3412)
  t212 = extract<63:56>(v3438)
  t213 = extract<55:48>(v3438)
  t214 = extract<47:40>(v3438)
  t215 = extract<39:32>(v3438)
  t216 = extract<31:24>(v3438)
  t217 = extract<23:16>(v3438)
  t218 = extract<15:8>(v3438)
  t219 = extract<63:56>(v3451)
  t220 = extract<55:48>(v3451)
  t221 = extract<47:40>(v3451)
  t222 = extract<39:32>(v3451)
  t223 = extract<31:24>(v3451)
  t224 = extract<23:16>(v3451)
  t225 = extract<15:8>(v3451)
  t226 = extract<63:56>(v3464)
  t227 = extract<55:48>(v3464)
  t228 = extract<47:40>(v3464)
  t229 = extract<39:32>(v3464)
  t230 = extract<31:24>(v3464)
  t231 = extract<23:16>(v3464)
  t232 = extract<15:8>(v3464)
  t233 = extract<63:56>(v3477)
  t234 = extract<55:48>(v3477)
  t235 = extract<47:40>(v3477)
  t236 = extract<39:32>(v3477)
  t237 = extract<31:24>(v3477)
  t238 = extract<23:16>(v3477)
  t239 = extract<15:8>(v3477)
  t240 = extract<63:56>(v3490)
  t241 = extract<55:48>(v3490)
  t242 = extract<47:40>(v3490)
  t243 = extract<39:32>(v3490)
  t244 = extract<31:24>(v3490)
  t245 = extract<23:16>(v3490)
  t246 = extract<15:8>(v3490)
  t247 = (v5810 - v5817)
  t248 = extract<63:56>(v5898)
  t249 = extract<55:48>(v5898)
  t250 = extract<47:40>(v5898)
  t251 = extract<39:32>(v5898)
  t252 = extract<31:24>(v5898)
  t253 = extract<23:16>(v5898)
  t254 = extract<15:8>(v5898)
  t255 = extract<31:0>(v6013)
  t256 = (v6015 & 0x7ffffff)
  t257 = (v6026 & 0x30d01ae)
  t258 = (v6029 + v6029)
  t259 = extract<31:0>((0x70d01ae + v5496))
  t260 = (v6046 & 0x7ffffff)
  t261 = -(v6037)
  t262 = (v6057 + extract<31:0>(v5496))
  t263 = (v6066 + 0x70d01ae)
  t264 = (v6075 & 0x7ffffff)
  t265 = extract<31:0>(v6094)
  t266 = (v6101 & 0x7ffffff)
  t267 = (extract<31:0>(v6114) & 0x217f9df)
  t268 = (v6084 - v6049)
  t269 = (v6049 - v6018)
  t270 = ((extract<31:0>(v6094) + 0x50bfcef) + zext<?>(v6148))
  t271 = (v6154 - v6121)
  t272 = (v6165 - extract<31:0>(v6144))
  t273 = (v6174 & 0x7ffffff)
  t274 = (v6154 & 0x7ffffff)
  t275 = (extract<31:0>(v6224) & 0x349)
  t276 = (v6121 + extract<31:0>(v6144))
  t277 = -(v6239)
  t278 = (v6248 & 0x7ffffff)
  t279 = (extract<31:0>(v6271) & extract<31:0>(v6144))
  t280 = (v6199 - v6207)
  t281 = (extract<31:0>(v6296) | v6273)
  t282 = (v6298 + v6231)
  t283 = (v6207 - v6104)
  t284 = (extract<31:0>(v6323) - v6306)
  t285 = (v6348 + 0x1a4)
  t286 = extract<63:56>(v6592)
  t287 = extract<55:48>(v6592)
  t288 = extract<47:40>(v6592)
  t289 = extract<39:32>(v6592)
  t290 = extract<31:24>(v6592)
  t291 = extract<23:16>(v6592)
  t292 = extract<15:8>(v6592)
  t293 = extract<63:56>(v6684)
  t294 = extract<55:48>(v6684)
  t295 = extract<47:40>(v6684)
  t296 = extract<39:32>(v6684)
  t297 = extract<31:24>(v6684)
  t298 = extract<23:16>(v6684)
  t299 = extract<15:8>(v6684)
  t300 = extract<63:56>(v6842)
  t301 = extract<55:48>(v6842)
  t302 = extract<47:40>(v6842)
  t303 = extract<39:32>(v6842)
  t304 = extract<31:24>(v6842)
  t305 = extract<23:16>(v6842)
  t306 = extract<15:8>(v6842)
  t307 = extract<63:56>(v7076)
  t308 = extract<55:48>(v7076)
  t309 = extract<47:40>(v7076)
  t310 = extract<39:32>(v7076)
  t311 = extract<31:24>(v7076)
  t312 = extract<23:16>(v7076)
  t313 = extract<15:8>(v7076)
  t314 = extract<63:56>(v7293)
  t315 = extract<55:48>(v7293)
  t316 = extract<47:40>(v7293)
  t317 = extract<39:32>(v7293)
  t318 = extract<31:24>(v7293)
  t319 = extract<23:16>(v7293)
  t320 = extract<15:8>(v7293)
  t321 = extract<63:56>(v7395)
  t322 = extract<55:48>(v7395)
  t323 = extract<47:40>(v7395)
  t324 = extract<39:32>(v7395)
  t325 = extract<31:24>(v7395)
  t326 = extract<23:16>(v7395)
  t327 = extract<15:8>(v7395)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401c291a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419348d8: mov rbp, rsp
    rbp = v2770;

    // 0x1419348e2: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1419348ea: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141934983: add rdx, rcx
    rdx = v2963;

    // 0x1419349db: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1419349ed: mov r9, rax
    r9 = v3063;

    // 0x1419349f0: mov rsi, rax
    rsi = v3063;

    // 0x1419349f3: xor r9, r8
    r9 = v3065;

    // 0x1419349fa: mov rcx, r9
    rcx = v3078;

    // 0x141934a01: mov rdi, r9
    rdi = v3078;

    // 0x141934a15: mov rax, r12
    rax = v2673;

    // 0x141934a18: mov r12, rsi
    r12 = v3069;

    // 0x141934a1b: xor r12, r15
    r12 = v3107;

    // 0x141934a22: mov rcx, r12
    rcx = v3120;

    // 0x141934a29: mov r13, r12
    r13 = v3120;

    // 0x141934a5b: mov r8, rsi
    r8 = v3069;

    // 0x141934a5e: mov r12, rsi
    r12 = v3069;

    // 0x141934a65: xor r8, rdi
    r8 = v3187;

    // 0x141934a6c: mov rcx, r8
    rcx = v3211;

    // 0x141934a73: mov r15, r8
    r15 = v3211;

    // 0x141934a87: mov rdi, r13
    rdi = v3167;

    // 0x141934a9b: imul r10, qword ptr [rbp - 0x10]
    r10 = v3018;

    // 0x141934aa3: or rcx, r9
    rcx = v3180;

    // 0x141934abb: xor r12, r9
    r12 = v3311;

    // 0x141934ac2: mov rcx, r12
    rcx = v3320;

    // 0x141934ac9: mov r13, r12
    r13 = v3320;

    // 0x141934ada: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141934ae1: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141934aec: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141934aff: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x141934b0d: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141934b18: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141934b26: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141934b31: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x141934b3f: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141934b4d: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141934ba9: imul r14, rax
    r14 = v3055;

    // 0x141934bb0: mov r13, qword ptr [rbp - 0x18]
    r13 = v2880;

    // 0x141934bc4: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x141934bde: sub rdx, rcx
    rdx = v3641;

    // 0x141934bf2: add r10, rcx
    r10 = v3667;

    // 0x141934bf9: mov rbx, rax
    rbx = v3630;

    // 0x141934c00: add r10, rsi
    r10 = v3675;

    // 0x141934c1c: mov rsi, rcx
    rsi = v3728;

    // 0x141934c1f: or rsi, rdx
    rsi = v3730;

    // 0x141934c25: add rsi, rcx
    rsi = v3741;

    // 0x141934c2f: add rcx, rdx
    rcx = v3730;

    // 0x141934c54: or rcx, r8
    rcx = v3815;

    // 0x141934c57: mov rdx, rcx
    rdx = v3822;

    // 0x141934c71: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3425;

    // 0x141934c86: lea r10, [r9 + rdx]
    r10 = v3865;

    // 0x141934c8a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2910;

    // 0x141934c8e: imul r10, r8
    r10 = v3873;

    // 0x141934ca2: mov r11, qword ptr [rbp - 0x50]
    r11 = v3069;

    // 0x141934ca6: mov rcx, r11
    rcx = v3899;

    // 0x141934cb7: mov rax, rcx
    rax = v3903;

    // 0x141934cbd: mov rsi, rax
    rsi = v3914;

    // 0x141934cd0: mov rax, r11
    rax = v3899;

    // 0x141934ce3: add rax, rsi
    rax = v3919;

    // 0x141934cf2: add rcx, rax
    rcx = v3967;

    // 0x141934d02: add rdi, rdi
    rdi = v3979;

    // 0x141934d05: mov rsi, rcx
    rsi = v3969;

    // 0x141934d08: sub rcx, rdi
    rcx = v3969;

    // 0x141934d0b: mov rdi, rax
    rdi = v3951;

    // 0x141934d17: mov rdi, rax
    rdi = v3951;

    // 0x141934d54: sub r9, r12
    r9 = v4137;

    // 0x141934d57: add r10, r12
    r10 = v4145;

    // 0x141934d6b: add rax, r9
    rax = v4179;

    // 0x141934d7f: mov rsi, r11
    rsi = v3899;

    // 0x141934d82: xor rsi, rax
    rsi = v4202;

    // 0x141934d89: mov rcx, rsi
    rcx = v4213;

    // 0x141934d90: mov rdi, rsi
    rdi = v4213;

    // 0x141934da4: mov r10, r11
    r10 = v3899;

    // 0x141934da7: xor r10, r9
    r10 = v4242;

    // 0x141934dae: mov rcx, r10
    rcx = v4253;

    // 0x141934db5: mov rdx, r10
    rdx = v4253;

    // 0x141934dd7: mov r9, r11
    r9 = v3899;

    // 0x141934dda: xor r9, rsi
    r9 = v4304;

    // 0x141934de1: mov rcx, r9
    rcx = v4315;

    // 0x141934de8: mov rax, r9
    rax = v4315;

    // 0x141934e06: mov r9, r11
    r9 = v3899;

    // 0x141934e09: xor r9, rsi
    r9 = v4362;

    // 0x141934e10: mov rcx, r9
    rcx = v4373;

    // 0x141934e17: mov r10, r9
    r10 = v4373;

    // 0x141934e6f: mov r10, r11
    r10 = v3899;

    // 0x141934e72: mov rbx, r11
    rbx = v3899;

    // 0x141934e75: xor r10, r9
    r10 = v4482;

    // 0x141934e7c: mov rcx, r10
    rcx = v4495;

    // 0x141934e83: mov r14, r10
    r14 = v4495;

    // 0x141934ea9: mov rdi, rdx
    rdi = v4559;

    // 0x141934eb6: mov r9, r15
    r9 = v3505;

    // 0x141934eb9: xor r9, rdx
    r9 = v4563;

    // 0x141934ec0: mov rcx, r9
    rcx = v4574;

    // 0x141934ec7: mov r10, r9
    r10 = v4574;

    // 0x141934ee8: mov rsi, r15
    rsi = v3505;

    // 0x141934eeb: xor rsi, rdx
    rsi = v4632;

    // 0x141934ef2: mov rcx, rsi
    rcx = v4643;

    // 0x141934ef9: mov r9, rsi
    r9 = v4643;

    // 0x141934f0e: mov r13, qword ptr [rbp - 0x20]
    r13 = v2794;

    // 0x141934f29: sub rdx, rax
    rdx = v4709;

    // 0x141934f2c: imul rdx, rcx
    rdx = v4711;

    // 0x141934f4e: mov r14, r15
    r14 = v3505;

    // 0x141934f51: xor r14, r9
    r14 = v4743;

    // 0x141934f58: mov rcx, r14
    rcx = v4754;

    // 0x141934f5f: mov r12, r14
    r12 = v4754;

    // 0x141934f95: mov r14, r15
    r14 = v3505;

    // 0x141934f98: xor r14, r9
    r14 = v4823;

    // 0x141934f9f: mov rcx, r14
    rcx = v4834;

    // 0x141934fa6: mov r12, r14
    r12 = v4834;

    // 0x141934fd0: mov rdi, rsi
    rdi = v4905;

    // 0x141934fe5: xor r15, r9
    r15 = v4915;

    // 0x141934fec: mov rcx, r15
    rcx = v4924;

    // 0x141934ff3: mov r11, r15
    r11 = v4924;

    // 0x141935017: add rdx, rax
    rdx = v4719;

    // 0x14193501a: mov rax, r11
    rax = v4982;

    // 0x141935031: add r14, rdx
    r14 = v5000;

    // 0x14193503e: mov r12, qword ptr [rbp - 0x60]
    r12 = v3399;

    // 0x141935042: mov rsi, r12
    rsi = v5042;

    // 0x14193504c: mov rcx, rsi
    rcx = v5053;

    // 0x141935053: mov rax, rsi
    rax = v5053;

    // 0x14193506a: mov r10, r12
    r10 = v5042;

    // 0x141935074: mov rcx, r10
    rcx = v5100;

    // 0x14193507b: mov rsi, r10
    rsi = v5100;

    // 0x14193509d: mov r9, r12
    r9 = v5042;

    // 0x1419350a7: mov rcx, r9
    rcx = v5162;

    // 0x1419350ae: mov r10, r9
    r10 = v5162;

    // 0x1419350c5: mov r8, rcx
    r8 = v5193;

    // 0x1419350e6: mov r10, rcx
    r10 = v5233;

    // 0x1419350f7: mov rsi, r12
    rsi = v5042;

    // 0x141935101: mov rcx, rsi
    rcx = v5264;

    // 0x141935108: mov r9, rsi
    r9 = v5264;

    // 0x141935129: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2880;

    // 0x14193512f: mov rdi, r13
    rdi = v4687;

    // 0x14193514d: mov rax, r10
    rax = v5240;

    // 0x141935161: mov r8, rax
    r8 = v5380;

    // 0x14193516e: mov rdx, rbx
    rdx = v4486;

    // 0x141935171: xor rdx, rax
    rdx = v5389;

    // 0x141935178: mov rcx, rdx
    rcx = v5400;

    // 0x14193517f: mov r9, rdx
    r9 = v5400;

    // 0x1419351a2: mov rdx, r9
    rdx = v5458;

    // 0x1419351a8: sub rdx, r13
    rdx = v5478;

    // 0x1419351b5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3477;

    // 0x1419351bc: mov rbx, r9
    rbx = v5496;

    // 0x1419351bf: xor rbx, r11
    rbx = t1;

    // 0x1419351c2: imul rbx, r11
    rbx = t2;

    // 0x1419351c6: mov rcx, rbx
    rcx = v5507;

    // 0x1419351c9: shr rcx, 0x3c
    rcx = t3;

    // 0x1419351cd: mov rsi, rbx
    rsi = v5507;

    // 0x1419351d0: shr rsi, 0x20
    rsi = t4;

    // 0x1419351d4: shr rsi, cl
    rsi = t5;

    // 0x1419351e4: xor rsi, rbx
    rsi = t6;

    // 0x1419351e7: imul rsi, r11
    rsi = t7;

    // 0x1419351f5: mov r11, r9
    r11 = v5496;

    // 0x1419351f8: xor r11, rdx
    r11 = t8;

    // 0x1419351fb: imul r11, rdx
    r11 = t9;

    // 0x1419351ff: mov rcx, r11
    rcx = v5568;

    // 0x141935202: shr rcx, 0x3c
    rcx = t10;

    // 0x141935206: mov r15, r11
    r15 = v5568;

    // 0x141935209: shr r15, 0x20
    r15 = t11;

    // 0x14193520d: shr r15, cl
    r15 = t12;

    // 0x141935210: xor r15, r11
    r15 = t13;

    // 0x141935213: imul r15, rdx
    r15 = t14;

    // 0x141935217: xor r15, rsi
    r15 = t15;

    // 0x141935224: xor rbx, r15
    rbx = t16;

    // 0x141935231: mov r11, r9
    r11 = v5496;

    // 0x141935234: xor r11, rdx
    r11 = t17;

    // 0x141935237: imul r11, rdx
    r11 = t18;

    // 0x14193523b: mov rcx, r11
    rcx = v5635;

    // 0x14193523e: shr rcx, 0x3c
    rcx = t19;

    // 0x141935242: mov r15, r11
    r15 = v5635;

    // 0x141935245: shr r15, 0x20
    r15 = t20;

    // 0x141935249: shr r15, cl
    r15 = t21;

    // 0x14193524c: xor r15, r11
    r15 = t22;

    // 0x14193524f: imul r15, rdx
    r15 = t23;

    // 0x141935253: xor r15, rsi
    r15 = t24;

    // 0x141935260: xor rcx, r15
    rcx = t25;

    // 0x14193526a: mov r8, qword ptr [rbp - 0x40]
    r8 = v3630;

    // 0x141935275: add r11, r14
    r11 = v5032;

    // 0x141935291: or rcx, rbx
    rcx = t26;

    // 0x141935294: sete bl
    rbx = t27;

    // 0x1419352a1: mov rax, r9
    rax = v5496;

    // 0x1419352a4: xor rax, r15
    rax = t28;

    // 0x1419352a7: imul rax, r15
    rax = t29;

    // 0x1419352ab: mov rcx, rax
    rcx = v5763;

    // 0x1419352ae: shr rcx, 0x3c
    rcx = t30;

    // 0x1419352b2: mov rdi, rax
    rdi = v5763;

    // 0x1419352b5: shr rdi, 0x20
    rdi = t31;

    // 0x1419352b9: shr rdi, cl
    rdi = t32;

    // 0x1419352bc: and bl, r8b
    rbx = t33;

    // 0x1419352bf: xor rdi, rax
    rdi = t34;

    // 0x1419352c2: imul rdi, r15
    rdi = t35;

    // 0x1419352c6: xor rdi, rsi
    rdi = t36;

    // 0x1419352d8: sete cl
    rcx = t37;

    // 0x1419352db: mov r8, rcx
    r8 = v5834;

    // 0x1419352e8: mov rdi, r9
    rdi = v5496;

    // 0x1419352eb: xor rdi, rax
    rdi = t38;

    // 0x1419352ee: imul rdi, rax
    rdi = t39;

    // 0x1419352f2: mov rcx, rdi
    rcx = v5849;

    // 0x1419352f5: shr rcx, 0x3c
    rcx = t40;

    // 0x1419352f9: mov r15, rdi
    r15 = v5849;

    // 0x1419352fc: shr r15, 0x20
    r15 = t41;

    // 0x141935300: shr r15, cl
    r15 = t42;

    // 0x141935309: xor r15, rdi
    r15 = t43;

    // 0x14193530c: imul r15, rax
    r15 = t44;

    // 0x141935310: xor r15, rsi
    r15 = t45;

    // 0x141935317: mov rax, r15
    rax = v5898;

    // 0x14193531a: sub rax, r14
    rax = t46;

    // 0x14193531d: sub rax, r13
    rax = v5918;

    // 0x141935320: sub rax, r10
    rax = v5926;

    // 0x141935323: sub rax, rdx
    rax = v5934;

    // 0x141935330: add rsi, rax
    rsi = t47;

    // 0x141935337: add r11, rdx
    r11 = v5960;

    // 0x14193534b: mov r15, r8
    r15 = v5880;

    // 0x14193534e: add rax, rsi
    rax = v5978;

    // 0x14193535b: mov rcx, r9
    rcx = v5496;

    // 0x14193535e: mov r13d, ecx
    r13 = t48;

    // 0x141935361: and r13d, r11d
    r13 = t49;

    // 0x141935364: mov eax, ecx
    rax = t50;

    // 0x141935366: and eax, 0x30d01ae
    rax = t51;

    // 0x14193536b: add eax, eax
    rax = t52;

    // 0x14193536d: lea edi, [r9 + 0x70d01ae]
    rdi = t53;

    // 0x141935374: and edi, r11d
    rdi = t54;

    // 0x141935377: neg eax
    rax = t55;

    // 0x141935379: add eax, r9d
    rax = t56;

    // 0x14193537c: add eax, 0x70d01ae
    rax = t57;

    // 0x141935381: and eax, r11d
    rax = t58;

    // 0x141935384: mov rdx, r9
    rdx = v5496;

    // 0x141935387: shr rdx, 0x1b
    rdx = t59;

    // 0x14193538b: mov esi, edx
    rsi = t60;

    // 0x14193538d: and esi, r11d
    rsi = t61;

    // 0x141935390: mov rbx, r9
    rbx = v5496;

    // 0x141935393: shr rbx, 0x1a
    rbx = t62;

    // 0x141935397: and ebx, 0x217f9df
    rbx = t63;

    // 0x1419353a2: seta r14b
    r14 = t64;

    // 0x1419353a9: adc edx, 0x50bfcef
    rdx = t65;

    // 0x1419353af: mov edi, edx
    rdi = t65;

    // 0x1419353b1: sub edi, ebx
    rdi = t66;

    // 0x1419353b3: sub edi, r14d
    rdi = t67;

    // 0x1419353b6: mov r13d, edi
    r13 = t67;

    // 0x1419353b9: shl rdi, 0x1b
    rdi = t68;

    // 0x1419353bd: or rax, rdi
    rax = t69;

    // 0x1419353c0: and r13d, r11d
    r13 = t70;

    // 0x1419353c3: and edx, r11d
    rdx = t71;

    // 0x1419353c6: mov r11, r9
    r11 = v5496;

    // 0x1419353c9: shr r11, 0x36
    r11 = t72;

    // 0x1419353cd: shr rcx, 0x35
    rcx = t73;

    // 0x1419353d1: and ecx, 0x349
    rcx = t74;

    // 0x1419353d7: add ebx, r14d
    rbx = t75;

    // 0x1419353da: neg ebx
    rbx = t76;

    // 0x1419353e4: sete dil
    rdi = t77;

    // 0x1419353e8: and edi, r14d
    rdi = t78;

    // 0x1419353f0: seta bl
    rbx = t79;

    // 0x1419353f3: or ebx, edi
    rbx = t80;

    // 0x1419353f5: add ebx, ecx
    rbx = t81;

    // 0x1419353f9: adc r11w, 0
    r11 = t82;

    // 0x141935408: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3700;

    // 0x14193540c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4183;

    // 0x141935417: sub r11d, ebx
    r11 = t83;

    // 0x141935424: and rdx, rax
    rdx = t84;

    // 0x141935427: add r11d, 0x1a4
    r11 = t85;

    // 0x14193542e: shl r11, 0x36
    r11 = t86;

    // 0x141935432: or rdx, r11
    rdx = t87;

    // 0x141935435: mov r13, qword ptr [rbp - 0x90]
    r13 = v4953;

    // 0x14193543c: mov rax, r13
    rax = v6389;

    // 0x14193543f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4691;

    // 0x141935446: or rax, rbx
    rax = v6393;

    // 0x14193544d: or rax, qword ptr [rbp - 0x28]
    rax = v6395;

    // 0x141935451: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3373;

    // 0x141935458: sub rdi, rdx
    rdi = t88;

    // 0x14193545b: imul rax, rdi
    rax = v6422;

    // 0x14193545f: add rdx, rax
    rdx = t89;

    // 0x141935462: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3069;

    // 0x141935466: sub rsi, rdx
    rsi = t90;

    // 0x141935469: mov r9, qword ptr [rbp - 0x78]
    r9 = v5343;

    // 0x141935471: add rax, rsi
    rax = v6430;

    // 0x141935474: sub rdi, rax
    rdi = t91;

    // 0x141935481: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x141935488: mov r8, qword ptr [rbp - 0x58]
    r8 = v3425;

    // 0x14193548c: sub r8, rdx
    r8 = t92;

    // 0x14193548f: add r8, rax
    r8 = t93;

    // 0x141935492: lea rax, [rdx + rsi]
    rax = v6434;

    // 0x141935496: sub r8, rsi
    r8 = v6495;

    // 0x141935499: mov rdx, rdi
    rdx = v6466;

    // 0x14193549c: mov r10, qword ptr [rbp - 0x30]
    r10 = v5429;

    // 0x1419354a4: sub r8, rdx
    r8 = v6505;

    // 0x1419354b1: add rsi, r8
    rsi = t94;

    // 0x1419354b4: add rax, rdx
    rax = v6503;

    // 0x1419354b7: sub rdi, rdx
    rdi = v6466;

    // 0x1419354ba: mov r11, qword ptr [rbp - 0x38]
    r11 = v5726;

    // 0x1419354c2: add rax, rsi
    rax = v6539;

    // 0x1419354c5: sub rdi, rsi
    rdi = v6547;

    // 0x1419354d0: add rdi, rax
    rdi = v6561;

    // 0x1419354d8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3386;

    // 0x1419354df: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3399;

    // 0x1419354e3: sub rdx, rcx
    rdx = t95;

    // 0x1419354ee: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2850;

    // 0x1419354f5: or r14, rsi
    r14 = v6625;

    // 0x1419354f8: mov rax, r15
    rax = v5990;

    // 0x1419354fb: or rax, r11
    rax = v6555;

    // 0x1419354fe: or r14, rax
    r14 = v6627;

    // 0x141935501: mov r15, rax
    r15 = v6636;

    // 0x141935508: or r14, r10
    r14 = v6643;

    // 0x14193550b: mov rax, rdx
    rax = v6608;

    // 0x14193550e: imul rax, r14
    rax = v6670;

    // 0x141935512: add rax, rcx
    rax = t96;

    // 0x141935515: mov r8, rax
    r8 = v6676;

    // 0x14193553b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3527;

    // 0x141935542: or r10, qword ptr [rbp - 0xf8]
    r10 = v3291;

    // 0x141935549: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3109;

    // 0x141935550: mov r10, qword ptr [rbp - 0x18]
    r10 = v5992;

    // 0x14193556e: or rdx, r15
    rdx = v6812;

    // 0x14193557b: imul rax, rdx
    rax = v6826;

    // 0x14193558c: imul rdx, qword ptr [rbp - 0x100]
    rdx = v3412;

    // 0x1419355aa: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3822;

    // 0x1419355b5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3069;

    // 0x1419355b9: sub r8, rcx
    r8 = v6861;

    // 0x1419355c4: sub rax, rdx
    rax = v6863;

    // 0x1419355cb: mov r15, r13
    r15 = v6389;

    // 0x1419355ce: add rdx, rax
    rdx = v6891;

    // 0x1419355d1: add rax, r8
    rax = v6877;

    // 0x1419355d4: mov r10, rax
    r10 = v6905;

    // 0x1419355da: mov r8, r10
    r8 = v6915;

    // 0x1419355dd: sub r10, rcx
    r10 = v6915;

    // 0x1419355e0: add r10, qword ptr [rbp - 0xc0]
    r10 = v4111;

    // 0x1419355ef: sub rsi, rax
    rsi = v6945;

    // 0x1419355f2: sub rsi, r8
    rsi = v6949;

    // 0x1419355f5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5429;

    // 0x1419355fd: sub r10, r8
    r10 = v6933;

    // 0x141935600: add r8, rsi
    r8 = v6967;

    // 0x141935603: sub r10, rsi
    r10 = v6971;

    // 0x141935606: add rdx, r8
    rdx = v6979;

    // 0x141935609: add rax, r8
    rax = v6979;

    // 0x141935610: add rdx, r10
    rdx = v7011;

    // 0x141935613: add rax, r10
    rax = v7011;

    // 0x14193561e: add rax, rdx
    rax = v7015;

    // 0x141935629: mov rax, qword ptr [rbp - 0x68]
    rax = v3451;

    // 0x14193562d: sub rax, rcx
    rax = v7062;

    // 0x141935630: imul rax, r14
    rax = v7064;

    // 0x141935634: add rax, rcx
    rax = v7072;

    // 0x14193564b: mov r10, qword ptr [rbp - 0x110]
    r10 = v3464;

    // 0x141935652: imul rdx, r10
    rdx = t97;

    // 0x141935656: sub r10, rax
    r10 = v7099;

    // 0x141935672: add r11, r14
    r11 = v7119;

    // 0x141935675: mov rsi, rbx
    rsi = v6393;

    // 0x141935678: imul r11, rbx
    r11 = v7121;

    // 0x14193567c: imul rsi, r10
    rsi = v7105;

    // 0x141935680: sub rdx, rax
    rdx = v7101;

    // 0x141935683: lea r13, [rsi + rax]
    r13 = v7135;

    // 0x141935687: sub rdx, rsi
    rdx = t98;

    // 0x14193568a: sub r10, rsi
    r10 = t99;

    // 0x14193568d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4438;

    // 0x141935694: mov rax, qword ptr [rbp - 0xb8]
    rax = v4982;

    // 0x1419356ab: mov rax, r15
    rax = v6895;

    // 0x1419356cb: add r13, rax
    r13 = v7147;

    // 0x1419356ce: sub r10, rax
    r10 = v7157;

    // 0x1419356d1: sub rdx, rax
    rdx = v7149;

    // 0x1419356d4: mov rax, r10
    rax = v7221;

    // 0x1419356db: add r13, rax
    r13 = v7213;

    // 0x1419356de: sub rdx, rax
    rdx = v7229;

    // 0x1419356e1: sub r10, rax
    r10 = v7221;

    // 0x1419356e8: add r13, rdx
    r13 = v7243;

    // 0x1419356eb: sub r10, rdx
    r10 = v7259;

    // 0x1419356ee: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6636;

    // 0x1419356f6: add r10, r13
    r10 = v7271;

    // 0x141935701: mov r10, qword ptr [rbp - 0x118]
    r10 = v3490;

    // 0x141935708: mov rax, qword ptr [rbp - 0x68]
    rax = v3451;

    // 0x14193570c: sub r10, rax
    r10 = t100;

    // 0x14193570f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3438;

    // 0x141935716: sub rdx, rax
    rdx = t101;

    // 0x141935719: mov r13, qword ptr [rbp - 0x48]
    r13 = v6395;

    // 0x14193571d: imul r13, r10
    r13 = v7316;

    // 0x141935721: add rax, r13
    rax = t102;

    // 0x141935724: sub rdx, r13
    rdx = t103;

    // 0x141935727: sub r10, r13
    r10 = t104;

    // 0x14193572e: add rax, rdx
    rax = v7340;

    // 0x141935731: sub r10, rdx
    r10 = v7356;

    // 0x141935734: or rcx, rdi
    rcx = v6965;

    // 0x14193573b: add r10, rax
    r10 = v7368;

    // 0x141935746: lea rax, [rbx + rsi]
    rax = v7165;

    // 0x14193574a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5458;

    // 0x141935761: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5898;

    // 0x141935765: sub rcx, rax
    rcx = t105;

    // 0x14193576c: sub rcx, rdx
    rcx = v7438;

    // 0x141935779: add rax, rcx
    rax = t106;

    // 0x141935780: add rbx, rsi
    rbx = v7468;

    // 0x141935783: add rbx, rdx
    rbx = v7476;

    // 0x141935793: mov r10, qword ptr [rbp - 0x10]
    r10 = v5990;

    // 0x14193579b: add rdx, rax
    rdx = v7494;

    // 0x1419357a6: sub r14, r15
    r14 = v7193;

    // 0x1419357ba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4603;

    // 0x1419357c2: sub r14, rsi
    r14 = v7527;

    // 0x1419357cc: sub r14, r8
    r14 = v7555;

    // 0x1419357e1: sub r14, rax
    r14 = v7575;

    // 0x1419357f5: add rdx, qword ptr [rbp - 0x58]
    rdx = v3425;

    // 0x1419357fc: add rdx, r15
    rdx = v7627;

    // 0x1419357ff: add rdx, rsi
    rdx = v7635;

    // 0x141935802: add rdx, r8
    rdx = v7643;

    // 0x141935805: add rdx, rax
    rdx = v7651;

    // 0x141935808: add rdx, rdi
    rdx = v7659;

    // 0x141935823: pop rbp
    rbp = v2057;

    // 0x1403e26d8: mov rsp, r12
    rsp = v6757;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6592;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6684;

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
    rsi = v6842;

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
    rax = v7043;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7076;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7293;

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
    rdx = v7395;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e26e8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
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
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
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
    *(uint8_t*)0x7fff001fee97 = t121;
    *(uint8_t*)0x7fff001fee96 = t122;
    *(uint8_t*)0x7fff001fee95 = t123;
    *(uint8_t*)0x7fff001fee94 = t124;
    *(uint8_t*)0x7fff001fee93 = t125;
    *(uint8_t*)0x7fff001fee92 = t126;
    *(uint8_t*)0x7fff001fee91 = t127;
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
    *(uint8_t*)0x7fff001feecf = t128;
    *(uint8_t*)0x7fff001feece = t129;
    *(uint8_t*)0x7fff001feecd = t130;
    *(uint8_t*)0x7fff001feecc = t131;
    *(uint8_t*)0x7fff001feecb = t132;
    *(uint8_t*)0x7fff001feeca = t133;
    *(uint8_t*)0x7fff001feec9 = t134;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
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
    *(uint8_t*)0x7fff001fef2f = t142;
    *(uint8_t*)0x7fff001fef2e = t143;
    *(uint8_t*)0x7fff001fef2d = t144;
    *(uint8_t*)0x7fff001fef2c = t145;
    *(uint8_t*)0x7fff001fef2b = t146;
    *(uint8_t*)0x7fff001fef2a = t147;
    *(uint8_t*)0x7fff001fef29 = t148;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t149;
    *(uint8_t*)0x7fff001fef3e = t150;
    *(uint8_t*)0x7fff001fef3d = t151;
    *(uint8_t*)0x7fff001fef3c = t152;
    *(uint8_t*)0x7fff001fef3b = t153;
    *(uint8_t*)0x7fff001fef3a = t154;
    *(uint8_t*)0x7fff001fef39 = t155;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t156;
    *(uint8_t*)0x7fff001fef46 = t157;
    *(uint8_t*)0x7fff001fef45 = t158;
    *(uint8_t*)0x7fff001fef44 = t159;
    *(uint8_t*)0x7fff001fef43 = t160;
    *(uint8_t*)0x7fff001fef42 = t161;
    *(uint8_t*)0x7fff001fef41 = t162;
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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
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
    *(uint8_t*)0x7fff001fef97 = t170;
    *(uint8_t*)0x7fff001fef96 = t171;
    *(uint8_t*)0x7fff001fef95 = t172;
    *(uint8_t*)0x7fff001fef94 = t173;
    *(uint8_t*)0x7fff001fef93 = t174;
    *(uint8_t*)0x7fff001fef92 = t175;
    *(uint8_t*)0x7fff001fef91 = t176;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t177;
    *(uint8_t*)0x7fff001fef9e = t178;
    *(uint8_t*)0x7fff001fef9d = t179;
    *(uint8_t*)0x7fff001fef9c = t180;
    *(uint8_t*)0x7fff001fef9b = t181;
    *(uint8_t*)0x7fff001fef9a = t182;
    *(uint8_t*)0x7fff001fef99 = t183;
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
    *(uint8_t*)0x7fff001fefb7 = t184;
    *(uint8_t*)0x7fff001fefb6 = t185;
    *(uint8_t*)0x7fff001fefb5 = t186;
    *(uint8_t*)0x7fff001fefb4 = t187;
    *(uint8_t*)0x7fff001fefb3 = t188;
    *(uint8_t*)0x7fff001fefb2 = t189;
    *(uint8_t*)0x7fff001fefb1 = t190;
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

    // 0x1403a824d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401c292b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401c293c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419348d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141934925: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xff3d49d471394269;

    // 0x14193492b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2850;

    // 0x14193493e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xff3d49d47139426a;

    // 0x141934944: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x141934955: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2ebac674b265cb1a;

    // 0x14193495c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x14193496a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2ebac674b265cb19;

    // 0x141934970: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14193497c: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1419349a0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x141934a61: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3069;

    // 0x141934a8a: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3167;

    // 0x141934aa6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3291;

    // 0x141934ad3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3109;

    // 0x141934add: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xe4;
    *(uint8_t*)0x7fff001fedc6 = 0x6d;
    *(uint8_t*)0x7fff001fedc5 = 0xa;
    *(uint8_t*)0x7fff001fedc4 = 0xdb;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xb5;
    *(uint8_t*)0x7fff001fedc1 = 0x35;
    *(uint64_t*)0x7fff001fedc0 = v3360;

    // 0x141934ae5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t191;
    *(uint8_t*)0x7fff001fed6e = t192;
    *(uint8_t*)0x7fff001fed6d = t193;
    *(uint8_t*)0x7fff001fed6c = t194;
    *(uint8_t*)0x7fff001fed6b = t195;
    *(uint8_t*)0x7fff001fed6a = t196;
    *(uint8_t*)0x7fff001fed69 = t197;
    *(uint64_t*)0x7fff001fed68 = v3373;

    // 0x141934af0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t198;
    *(uint8_t*)0x7fff001fed56 = t199;
    *(uint8_t*)0x7fff001fed55 = t200;
    *(uint8_t*)0x7fff001fed54 = t201;
    *(uint8_t*)0x7fff001fed53 = t202;
    *(uint8_t*)0x7fff001fed52 = t203;
    *(uint8_t*)0x7fff001fed51 = t204;
    *(uint64_t*)0x7fff001fed50 = v3386;

    // 0x141934afb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v3399;

    // 0x141934b06: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t205;
    *(uint8_t*)0x7fff001fed36 = t206;
    *(uint8_t*)0x7fff001fed35 = t207;
    *(uint8_t*)0x7fff001fed34 = t208;
    *(uint8_t*)0x7fff001fed33 = t209;
    *(uint8_t*)0x7fff001fed32 = t210;
    *(uint8_t*)0x7fff001fed31 = t211;
    *(uint64_t*)0x7fff001fed30 = v3412;

    // 0x141934b14: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3425;

    // 0x141934b1f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t212;
    *(uint8_t*)0x7fff001fed16 = t213;
    *(uint8_t*)0x7fff001fed15 = t214;
    *(uint8_t*)0x7fff001fed14 = t215;
    *(uint8_t*)0x7fff001fed13 = t216;
    *(uint8_t*)0x7fff001fed12 = t217;
    *(uint8_t*)0x7fff001fed11 = t218;
    *(uint64_t*)0x7fff001fed10 = v3438;

    // 0x141934b2d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t219;
    *(uint8_t*)0x7fff001fedce = t220;
    *(uint8_t*)0x7fff001fedcd = t221;
    *(uint8_t*)0x7fff001fedcc = t222;
    *(uint8_t*)0x7fff001fedcb = t223;
    *(uint8_t*)0x7fff001fedca = t224;
    *(uint8_t*)0x7fff001fedc9 = t225;
    *(uint64_t*)0x7fff001fedc8 = v3451;

    // 0x141934b38: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t226;
    *(uint8_t*)0x7fff001fed26 = t227;
    *(uint8_t*)0x7fff001fed25 = t228;
    *(uint8_t*)0x7fff001fed24 = t229;
    *(uint8_t*)0x7fff001fed23 = t230;
    *(uint8_t*)0x7fff001fed22 = t231;
    *(uint8_t*)0x7fff001fed21 = t232;
    *(uint64_t*)0x7fff001fed20 = v3464;

    // 0x141934b46: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t233;
    *(uint8_t*)0x7fff001fed8e = t234;
    *(uint8_t*)0x7fff001fed8d = t235;
    *(uint8_t*)0x7fff001fed8c = t236;
    *(uint8_t*)0x7fff001fed8b = t237;
    *(uint8_t*)0x7fff001fed8a = t238;
    *(uint8_t*)0x7fff001fed89 = t239;
    *(uint64_t*)0x7fff001fed88 = v3477;

    // 0x141934b54: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t240;
    *(uint8_t*)0x7fff001fed1e = t241;
    *(uint8_t*)0x7fff001fed1d = t242;
    *(uint8_t*)0x7fff001fed1c = t243;
    *(uint8_t*)0x7fff001fed1b = t244;
    *(uint8_t*)0x7fff001fed1a = t245;
    *(uint8_t*)0x7fff001fed19 = t246;
    *(uint64_t*)0x7fff001fed18 = v3490;

    // 0x141934b80: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3527;

    // 0x141934b92: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3549;

    // 0x141934bc8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xdbfae1be0274d014;

    // 0x141934bfc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3630;

    // 0x141934c03: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3700;

    // 0x141934c35: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141934c3c: cmp rcx, rsi
    *(bytes<0>*)<sym> = v3765;

    // 0x141934c5a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3822;

    // 0x141934d29: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4036;

    // 0x141934d32: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141934d44: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xfe;
    *(uint8_t*)0x7fff001fed76 = 0x35;
    *(uint8_t*)0x7fff001fed75 = 0x73;
    *(uint8_t*)0x7fff001fed74 = 0x3f;
    *(uint8_t*)0x7fff001fed73 = 0x51;
    *(uint8_t*)0x7fff001fed72 = 0xdf;
    *(uint8_t*)0x7fff001fed71 = 0x71;
    *(uint64_t*)0x7fff001fed70 = v4111;

    // 0x141934d6e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4183;

    // 0x141934e48: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xd2;
    *(uint8_t*)0x7fff001fed66 = 0x6e;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0xa6;
    *(uint8_t*)0x7fff001fed63 = 0xe1;
    *(uint8_t*)0x7fff001fed62 = 0xdd;
    *(uint8_t*)0x7fff001fed61 = 0xbf;
    *(uint64_t*)0x7fff001fed60 = v4438;

    // 0x141934ea3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2fadb1dafa99f77b;

    // 0x141934ed3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4603;

    // 0x141934f18: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4691;

    // 0x141934f40: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141934f80: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141934fc9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9fce97ca4b8d26cf;

    // 0x141934fd7: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141934fff: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4953;

    // 0x141935010: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xdf;
    *(uint8_t*)0x7fff001fed7e = 0x77;
    *(uint8_t*)0x7fff001fed7d = 0x1a;
    *(uint8_t*)0x7fff001fed7c = 0xd2;
    *(uint8_t*)0x7fff001fed7b = 0xe0;
    *(uint8_t*)0x7fff001fed7a = 0x8;
    *(uint8_t*)0x7fff001fed79 = 0x60;
    *(uint64_t*)0x7fff001fed78 = v4982;

    // 0x1419350c8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x53;
    *(uint8_t*)0x7fff001fedae = 0x8d;
    *(uint8_t*)0x7fff001fedad = 0x5e;
    *(uint8_t*)0x7fff001fedac = 0xe4;
    *(uint8_t*)0x7fff001fedab = 0x18;
    *(uint8_t*)0x7fff001fedaa = 0x59;
    *(uint8_t*)0x7fff001feda9 = 0x8a;
    *(uint64_t*)0x7fff001feda8 = v5193;

    // 0x1419350e9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x5e;
    *(uint8_t*)0x7fff001fedb6 = 0xe2;
    *(uint8_t*)0x7fff001fedb5 = 0x3c;
    *(uint8_t*)0x7fff001fedb4 = 0x71;
    *(uint8_t*)0x7fff001fedb3 = 0xc3;
    *(uint8_t*)0x7fff001fedb2 = 0x3b;
    *(uint8_t*)0x7fff001fedb1 = 0x1b;
    *(uint64_t*)0x7fff001fedb0 = v5233;

    // 0x141935145: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5343;

    // 0x14193518c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5429;

    // 0x14193519b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x9f;
    *(uint8_t*)0x7fff001fed96 = 0x61;
    *(uint8_t*)0x7fff001fed95 = 0xf1;
    *(uint8_t*)0x7fff001fed94 = 0x74;
    *(uint8_t*)0x7fff001fed93 = 0x1;
    *(uint8_t*)0x7fff001fed92 = 0x9a;
    *(uint8_t*)0x7fff001fed91 = 0xc;
    *(uint64_t*)0x7fff001fed90 = v5458;

    // 0x141935289: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5726;

    // 0x1419352d5: cmp rdi, rax
    *(bytes<0>*)<sym> = t247;

    // 0x141935313: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t248;
    *(uint8_t*)0x7fff001fedf6 = t249;
    *(uint8_t*)0x7fff001fedf5 = t250;
    *(uint8_t*)0x7fff001fedf4 = t251;
    *(uint8_t*)0x7fff001fedf3 = t252;
    *(uint8_t*)0x7fff001fedf2 = t253;
    *(uint8_t*)0x7fff001fedf1 = t254;
    *(uint64_t*)0x7fff001fedf0 = v5898;

    // 0x141935351: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x20;
    *(uint8_t*)0x7fff001fee1e = 0xb8;
    *(uint8_t*)0x7fff001fee1d = 0xc;
    *(uint8_t*)0x7fff001fee1c = 0xcd;
    *(uint8_t*)0x7fff001fee1b = 0xbd;
    *(uint8_t*)0x7fff001fee1a = 0x35;
    *(uint8_t*)0x7fff001fee19 = 0x2c;
    *(uint64_t*)0x7fff001fee18 = v5992;

    // 0x14193535e: mov r13d, ecx
    *(bytes<0>*)<sym> = t255;

    // 0x141935361: and r13d, r11d
    *(bytes<0>*)<sym> = t256;

    // 0x141935364: mov eax, ecx
    *(bytes<0>*)<sym> = t255;

    // 0x141935366: and eax, 0x30d01ae
    *(bytes<0>*)<sym> = t257;

    // 0x14193536b: add eax, eax
    *(bytes<0>*)<sym> = t258;

    // 0x14193536d: lea edi, [r9 + 0x70d01ae]
    *(bytes<0>*)<sym> = t259;

    // 0x141935374: and edi, r11d
    *(bytes<0>*)<sym> = t260;

    // 0x141935377: neg eax
    *(bytes<0>*)<sym> = t261;

    // 0x141935379: add eax, r9d
    *(bytes<0>*)<sym> = t262;

    // 0x14193537c: add eax, 0x70d01ae
    *(bytes<0>*)<sym> = t263;

    // 0x141935381: and eax, r11d
    *(bytes<0>*)<sym> = t264;

    // 0x14193538b: mov esi, edx
    *(bytes<0>*)<sym> = t265;

    // 0x14193538d: and esi, r11d
    *(bytes<0>*)<sym> = t266;

    // 0x141935397: and ebx, 0x217f9df
    *(bytes<0>*)<sym> = t267;

    // 0x1419353a0: cmp eax, edi
    *(bytes<0>*)<sym> = t268;

    // 0x1419353a6: cmp edi, r13d
    *(bytes<0>*)<sym> = t269;

    // 0x1419353a9: adc edx, 0x50bfcef
    *(bytes<0>*)<sym> = t270;

    // 0x1419353b1: sub edi, ebx
    *(bytes<0>*)<sym> = t271;

    // 0x1419353b3: sub edi, r14d
    *(bytes<0>*)<sym> = t272;

    // 0x1419353c0: and r13d, r11d
    *(bytes<0>*)<sym> = t273;

    // 0x1419353c3: and edx, r11d
    *(bytes<0>*)<sym> = t274;

    // 0x1419353d1: and ecx, 0x349
    *(bytes<0>*)<sym> = t275;

    // 0x1419353d7: add ebx, r14d
    *(bytes<0>*)<sym> = t276;

    // 0x1419353da: neg ebx
    *(bytes<0>*)<sym> = t277;

    // 0x1419353de: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t278;

    // 0x1419353e8: and edi, r14d
    *(bytes<0>*)<sym> = t279;

    // 0x1419353ed: cmp r13d, edx
    *(bytes<0>*)<sym> = t280;

    // 0x1419353f3: or ebx, edi
    *(bytes<0>*)<sym> = t281;

    // 0x1419353f5: add ebx, ecx
    *(bytes<0>*)<sym> = t282;

    // 0x1419353f7: cmp edx, esi
    *(bytes<0>*)<sym> = t283;

    // 0x141935413: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6335;

    // 0x141935417: sub r11d, ebx
    *(bytes<0>*)<sym> = t284;

    // 0x141935427: add r11d, 0x1a4
    *(bytes<0>*)<sym> = t285;

    // 0x141935449: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6395;

    // 0x1419354c8: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5990;

    // 0x141935504: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6636;

    // 0x141935554: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x20;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0xc;
    *(uint8_t*)0x7fff001fee44 = 0xcd;
    *(uint8_t*)0x7fff001fee43 = 0xbd;
    *(uint8_t*)0x7fff001fee42 = 0x35;
    *(uint8_t*)0x7fff001fee41 = 0x2c;
    *(uint64_t*)0x7fff001fee40 = v6759;

    // 0x141935558: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
    *(uint64_t*)0x7fff001fee48 = v6592;

    // 0x14193555d: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v6684;

    // 0x141935594: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
    *(uint64_t*)0x7fff001feec8 = v6842;

    // 0x141935621: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7043;

    // 0x141935637: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t307;
    *(uint8_t*)0x7fff001fef46 = t308;
    *(uint8_t*)0x7fff001fef45 = t309;
    *(uint8_t*)0x7fff001fef44 = t310;
    *(uint8_t*)0x7fff001fef43 = t311;
    *(uint8_t*)0x7fff001fef42 = t312;
    *(uint8_t*)0x7fff001fef41 = t313;
    *(uint64_t*)0x7fff001fef40 = v7076;

    // 0x1419356f9: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
    *(uint64_t*)0x7fff001fef60 = v7293;

    // 0x14193573e: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
    *(uint64_t*)0x7fff001fefb0 = v7395;

    // 0x14193579e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc0;
    *(uint8_t*)0x7fff001fefde = 0xe9;
    *(uint8_t*)0x7fff001fefdd = 0x46;
    *(uint8_t*)0x7fff001fefdc = 0xf9;
    *(uint8_t*)0x7fff001fefdb = 0x78;
    *(uint8_t*)0x7fff001fefda = 0xd5;
    *(uint8_t*)0x7fff001fefd9 = 0xd6;
    *(uint64_t*)0x7fff001fefd8 = v7508;

    // 0x1403e26db: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x1403e26e0;

    // 0x1403e26e8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x26;
    *(uint64_t*)0x7fff001feff8 = 0x1403e26ec;

    // 0x4618: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
