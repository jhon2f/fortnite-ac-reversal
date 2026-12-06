# Devirtualized pseudocode — chain bdll_1803a43e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a43e2` |
| seed | `0x2a794e49a09fa3d8` |
| insns_emulated | `972` |
| expected_insns | `880` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 876 |
| raw mem_writes | 1048 |
| stmts after lifting | 1924 |
| constant-only writes before fold | 1157 |
| constant-only writes after fold  | 1157 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x1bce3e570bc233f2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2927 - v2859)
    t2 = (v3340 - v2954)
    t3 = (v3961 - v3023)
    t4 = (v3963 - v3925)
    t5 = (v3997 + v3989)
    t6 = (v3925 + v3023)
    t7 = (v4936 ^ v4932)
    t8 = (v4938 * v4932)
    t9 = (v4949 >> 0x3c)
   t10 = (v4958 >> 0x20)
   t11 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t12 = (v4967 ^ v4945)
   t13 = (v4982 * v4932)
   t14 = (v4995 ^ v4993)
   t15 = (v4999 * v4993)
   t16 = (v5010 >> 0x3c)
   t17 = (v5019 >> 0x20)
   t18 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t19 = (v5028 ^ v5006)
   t20 = (v5035 * v4993)
   t21 = (v4989 ^ v5042)
   t22 = (v5053 ^ v5046)
   t23 = (v5064 ^ v5062)
   t24 = (v5066 * v5062)
   t25 = (v5077 >> 0x3c)
   t26 = (v5086 >> 0x20)
   t27 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
   t28 = (v5095 ^ v5073)
   t29 = (v5102 * v5062)
   t30 = (v5109 ^ v5042)
   t31 = (v5122 ^ v5120)
   t32 = (v5124 * v5120)
   t33 = (v5135 >> 0x3c)
   t34 = (v5144 >> 0x20)
   t35 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t36 = (v5160 ^ v5113)
   t37 = (v5162 | v5055)
   t38 = (v5153 ^ v5131)
   t39 = (v5176 * v5120)
   t40 = (v5183 ^ v5042)
   t41 = (v5194 ^ v5187)
   t42 = (v5196 | v5169)
   t43 = concat(0x0, ((v5251 == 1) ? 0x1 : 0x0))
   t44 = (v5259 ^ v5257)
   t45 = (v5261 * v5257)
   t46 = (v5272 >> 0x3c)
   t47 = (v5281 >> 0x20)
   t48 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
   t49 = (v5290 ^ v5268)
   t50 = (v5317 * v5257)
   t51 = (v5324 ^ v5042)
   t52 = (v5368 ^ v5364)
   t53 = (v5370 * v5364)
   t54 = (v5381 >> 0x3c)
   t55 = (v5390 >> 0x20)
   t56 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t57 = (v5406 + v5356)
   t58 = (v5399 ^ v5377)
   t59 = (v5416 * v5364)
   t60 = (v5429 ^ v5427)
   t61 = (v5431 * v5427)
   t62 = (v5442 >> 0x3c)
   t63 = (v5451 >> 0x20)
   t64 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t65 = (v5460 ^ v5438)
   t66 = (v5467 * v5427)
   t67 = (v5423 ^ v5474)
   t68 = (v5487 ^ v5485)
   t69 = (v5489 * v5485)
   t70 = (v5500 >> 0x3c)
   t71 = (v5509 >> 0x20)
   t72 = (v5511 >> (zext<64>(extract<7:0>(v5502)) & 0x3f))
   t73 = (v5525 ^ v5478)
   t74 = (v5518 ^ v5496)
   t75 = (v5534 * v5485)
   t76 = (v5541 ^ v5474)
   t77 = (v5552 ^ v5545)
   t78 = (v5554 | v5527)
   t79 = (v5570 ^ v5568)
   t80 = (v5572 * v5568)
   t81 = (v5583 >> 0x3c)
   t82 = (v5592 >> 0x20)
   t83 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
   t84 = (v5601 ^ v5579)
   t85 = (v5608 * v5568)
   t86 = (v5615 ^ v5474)
   t87 = (v5626 ^ v5619)
   t88 = (v5628 | v5561)
   t89 = concat(0x0, ((v5703 == 1) ? 0x1 : 0x0))
   t90 = (v5366 ^ v5733)
   t91 = (v5735 * v5733)
   t92 = (v5746 >> 0x3c)
   t93 = (v5755 >> 0x20)
   t94 = (v5757 >> (zext<64>(extract<7:0>(v5748)) & 0x3f))
   t95 = (v5764 ^ v5742)
   t96 = (v5771 * v5733)
   t97 = (v5778 ^ v5474)
   t98 = (v5834 + v5826)
   t99 = (v6174 - v6176)
  t100 = (v6197 - v6176)
  t101 = (v6328 - v6330)
  t102 = (v6332 + v6340)
  t103 = (v6387 ^ v2859)
  t104 = (v6395 + v6410)
  t105 = (v6585 - v6587)
  t106 = (v6676 - v6678)
  t107 = (v6688 + v6680)
  t108 = (v6713 + v6707)
  t109 = (v6884 - v6882)
  t110 = (v6894 + v6886)
  t111 = (v6910 - v6882)
  t112 = (v6930 + v6928)
  t113 = (v7335 * v7333)
  t114 = (v7341 >> 0x20)
  t115 = (v7350 >> 0x3c)
  t116 = (v7343 >> (zext<64>(extract<7:0>(v7352)) & 0x3f))
  t117 = (v7359 ^ v7337)
  t118 = (v7366 * v7333)
  t119 = (v7373 ^ v7331)
  t120 = (v7384 * v7377)
  t121 = (v7390 ^ v7386)
  t122 = (v7377 * v7407)
  t123 = (v7413 ^ v7409)
  t124 = (v7432 * v7329)
  t125 = extract<127:64>((zext<?>(v7432) * 0x1111c872))
  t126 = extract<63:0>(bvudiv(concat(v7435, v7434), 0x0))
  t127 = extract<63:0>(bvurem(concat(v7435, v7434), 0x0))
  t128 = extract<63:56>(v2059)
  t129 = extract<55:48>(v2059)
  t130 = extract<47:40>(v2059)
  t131 = extract<39:32>(v2059)
  t132 = extract<31:24>(v2059)
  t133 = extract<23:16>(v2059)
  t134 = extract<15:8>(v2059)
  t135 = extract<63:56>(v2050)
  t136 = extract<55:48>(v2050)
  t137 = extract<47:40>(v2050)
  t138 = extract<39:32>(v2050)
  t139 = extract<31:24>(v2050)
  t140 = extract<23:16>(v2050)
  t141 = extract<15:8>(v2050)
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2049)
  t157 = extract<55:48>(v2049)
  t158 = extract<47:40>(v2049)
  t159 = extract<39:32>(v2049)
  t160 = extract<31:24>(v2049)
  t161 = extract<23:16>(v2049)
  t162 = extract<15:8>(v2049)
  t163 = extract<63:56>(v2055)
  t164 = extract<55:48>(v2055)
  t165 = extract<47:40>(v2055)
  t166 = extract<39:32>(v2055)
  t167 = extract<31:24>(v2055)
  t168 = extract<23:16>(v2055)
  t169 = extract<15:8>(v2055)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2051)
  t178 = extract<55:48>(v2051)
  t179 = extract<47:40>(v2051)
  t180 = extract<39:32>(v2051)
  t181 = extract<31:24>(v2051)
  t182 = extract<23:16>(v2051)
  t183 = extract<15:8>(v2051)
  t184 = extract<63:56>(v2247)
  t185 = extract<55:48>(v2247)
  t186 = extract<47:40>(v2247)
  t187 = extract<39:32>(v2247)
  t188 = extract<31:24>(v2247)
  t189 = extract<23:16>(v2247)
  t190 = extract<15:8>(v2247)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2053)
  t199 = extract<55:48>(v2053)
  t200 = extract<47:40>(v2053)
  t201 = extract<39:32>(v2053)
  t202 = extract<31:24>(v2053)
  t203 = extract<23:16>(v2053)
  t204 = extract<15:8>(v2053)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2805)
  t213 = extract<55:48>(v2805)
  t214 = extract<47:40>(v2805)
  t215 = extract<39:32>(v2805)
  t216 = extract<31:24>(v2805)
  t217 = extract<23:16>(v2805)
  t218 = extract<15:8>(v2805)
  t219 = extract<63:56>(v2818)
  t220 = extract<55:48>(v2818)
  t221 = extract<47:40>(v2818)
  t222 = extract<39:32>(v2818)
  t223 = extract<31:24>(v2818)
  t224 = extract<23:16>(v2818)
  t225 = extract<15:8>(v2818)
  t226 = extract<63:56>(v2833)
  t227 = extract<55:48>(v2833)
  t228 = extract<47:40>(v2833)
  t229 = extract<39:32>(v2833)
  t230 = extract<31:24>(v2833)
  t231 = extract<23:16>(v2833)
  t232 = extract<15:8>(v2833)
  t233 = extract<63:56>(v2846)
  t234 = extract<55:48>(v2846)
  t235 = extract<47:40>(v2846)
  t236 = extract<39:32>(v2846)
  t237 = extract<31:24>(v2846)
  t238 = extract<23:16>(v2846)
  t239 = extract<15:8>(v2846)
  t240 = extract<63:56>(v2859)
  t241 = extract<55:48>(v2859)
  t242 = extract<47:40>(v2859)
  t243 = extract<39:32>(v2859)
  t244 = extract<31:24>(v2859)
  t245 = extract<23:16>(v2859)
  t246 = extract<15:8>(v2859)
  t247 = extract<63:56>(v2956)
  t248 = extract<55:48>(v2956)
  t249 = extract<47:40>(v2956)
  t250 = extract<39:32>(v2956)
  t251 = extract<31:24>(v2956)
  t252 = extract<23:16>(v2956)
  t253 = extract<15:8>(v2956)
  t254 = extract<63:56>(v2969)
  t255 = extract<55:48>(v2969)
  t256 = extract<47:40>(v2969)
  t257 = extract<39:32>(v2969)
  t258 = extract<31:24>(v2969)
  t259 = extract<23:16>(v2969)
  t260 = extract<15:8>(v2969)
  t261 = extract<63:56>(v2995)
  t262 = extract<55:48>(v2995)
  t263 = extract<47:40>(v2995)
  t264 = extract<39:32>(v2995)
  t265 = extract<31:24>(v2995)
  t266 = extract<23:16>(v2995)
  t267 = extract<15:8>(v2995)
  t268 = extract<63:56>(v3008)
  t269 = extract<55:48>(v3008)
  t270 = extract<47:40>(v3008)
  t271 = extract<39:32>(v3008)
  t272 = extract<31:24>(v3008)
  t273 = extract<23:16>(v3008)
  t274 = extract<15:8>(v3008)
  t275 = extract<63:56>(v5328)
  t276 = extract<55:48>(v5328)
  t277 = extract<47:40>(v5328)
  t278 = extract<39:32>(v5328)
  t279 = extract<31:24>(v5328)
  t280 = extract<23:16>(v5328)
  t281 = extract<15:8>(v5328)
  t282 = extract<63:56>(v5782)
  t283 = extract<55:48>(v5782)
  t284 = extract<47:40>(v5782)
  t285 = extract<39:32>(v5782)
  t286 = extract<31:24>(v5782)
  t287 = extract<23:16>(v5782)
  t288 = extract<15:8>(v5782)
  t289 = extract<63:56>(v5967)
  t290 = extract<55:48>(v5967)
  t291 = extract<47:40>(v5967)
  t292 = extract<39:32>(v5967)
  t293 = extract<31:24>(v5967)
  t294 = extract<23:16>(v5967)
  t295 = extract<15:8>(v5967)
  t296 = extract<63:56>(v6309)
  t297 = extract<55:48>(v6309)
  t298 = extract<47:40>(v6309)
  t299 = extract<39:32>(v6309)
  t300 = extract<31:24>(v6309)
  t301 = extract<23:16>(v6309)
  t302 = extract<15:8>(v6309)
  t303 = extract<63:56>(v6721)
  t304 = extract<55:48>(v6721)
  t305 = extract<47:40>(v6721)
  t306 = extract<39:32>(v6721)
  t307 = extract<31:24>(v6721)
  t308 = extract<23:16>(v6721)
  t309 = extract<15:8>(v6721)
  t310 = extract<63:56>(v7257)
  t311 = extract<55:48>(v7257)
  t312 = extract<47:40>(v7257)
  t313 = extract<39:32>(v7257)
  t314 = extract<31:24>(v7257)
  t315 = extract<23:16>(v7257)
  t316 = extract<15:8>(v7257)
  t317 = extract<63:56>(v7215)
  t318 = extract<55:48>(v7215)
  t319 = extract<47:40>(v7215)
  t320 = extract<39:32>(v7215)
  t321 = extract<31:24>(v7215)
  t322 = extract<23:16>(v7215)
  t323 = extract<15:8>(v7215)
  t324 = extract<63:56>(v7249)
  t325 = extract<55:48>(v7249)
  t326 = extract<47:40>(v7249)
  t327 = extract<39:32>(v7249)
  t328 = extract<31:24>(v7249)
  t329 = extract<23:16>(v7249)
  t330 = extract<15:8>(v7249)
  t331 = (v7243 & v7392)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e9a8d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18174de1f: mov rbp, rsp
    rbp = v2770;

    // 0x18174de29: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18174de31: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18174de3d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18174de49: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x18174de4e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18174de5a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18174de69: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18174de71: mov rsi, r12
    rsi = v2673;

    // 0x18174de78: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18174deb3: mov rax, rcx
    rax = v2925;

    // 0x18174deb6: mov r13, rcx
    r13 = v2925;

    // 0x18174dec0: sub rax, r8
    rax = t1;

    // 0x18174dec7: mov rdx, qword ptr [rsi + 0xa0]
    rdx = v2055;

    // 0x18174dece: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v2054;

    // 0x18174ded9: mov rcx, qword ptr [rsi + 0xc8]
    rcx = v2051;

    // 0x18174def5: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2058;

    // 0x18174df00: mov rcx, qword ptr [rsi + 0x138]
    rcx = v2053;

    // 0x18174df0e: mov r14, qword ptr [rsi + 0x170]
    r14 = v2411;

    // 0x18174df15: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x18174df20: mov r8, rsi
    r8 = v3025;

    // 0x18174df44: or r8, rax
    r8 = v3040;

    // 0x18174df90: or rsi, r10
    rsi = v3128;

    // 0x18174df9a: mov r9, r13
    r9 = v2929;

    // 0x18174dfa0: add r8, rsi
    r8 = v3070;

    // 0x18174dfa3: sub r9, rsi
    r9 = v3186;

    // 0x18174dfe4: add r10, r11
    r10 = v3256;

    // 0x18174e00c: mov r10, r8
    r10 = v3293;

    // 0x18174e023: mov rsi, r13
    rsi = v2929;

    // 0x18174e026: sub rsi, rdx
    rsi = t2;

    // 0x18174e045: add r8, r9
    r8 = v3360;

    // 0x18174e07a: mov rsi, r13
    rsi = v2929;

    // 0x18174e080: mov r9, rsi
    r9 = v3440;

    // 0x18174e086: sub r9, r8
    r9 = v3450;

    // 0x18174e099: add rdx, r8
    rdx = v3476;

    // 0x18174e0a0: add rdx, r10
    rdx = v3484;

    // 0x18174e0e2: mov r8, r10
    r8 = v3554;

    // 0x18174e0fd: add r8, r10
    r8 = v3581;

    // 0x18174e13c: add rdx, r8
    rdx = v3623;

    // 0x18174e167: mov r10, r9
    r10 = v3708;

    // 0x18174e17a: sub rsi, r8
    rsi = v3721;

    // 0x18174e194: add rdx, r8
    rdx = v3747;

    // 0x18174e19b: mov r11, r10
    r11 = v3710;

    // 0x18174e19e: add rdx, r9
    rdx = v3766;

    // 0x18174e1d6: mov r8, r14
    r8 = v3021;

    // 0x18174e1dc: sub r8, r9
    r8 = v3841;

    // 0x18174e1ec: add r9, rsi
    r9 = v3790;

    // 0x18174e200: mov r15, r11
    r15 = v3778;

    // 0x18174e207: add rsi, r10
    rsi = v3877;

    // 0x18174e242: mov r11, r13
    r11 = v2929;

    // 0x18174e245: mov rsi, r13
    rsi = v2929;

    // 0x18174e248: sub rsi, rcx
    rsi = t3;

    // 0x18174e24b: mov r9, rdi
    r9 = v2923;

    // 0x18174e256: sub rsi, rdx
    rsi = t4;

    // 0x18174e259: sub rsi, r8
    rsi = v3981;

    // 0x18174e266: add r10, rsi
    r10 = t5;

    // 0x18174e269: mov rsi, qword ptr [r9 + rcx]
    rsi = v3379;

    // 0x18174e274: add rdx, rcx
    rdx = t6;

    // 0x18174e277: add rdx, r8
    rdx = v4020;

    // 0x18174e27e: add rdx, r10
    rdx = v4028;

    // 0x18174e29c: mov rdx, rbx
    rdx = v2831;

    // 0x18174e2b2: mov rbx, rcx
    rbx = v4081;

    // 0x18174e2bf: mov r8, r13
    r8 = v4050;

    // 0x18174e2c2: xor r8, rdx
    r8 = v4091;

    // 0x18174e2c9: mov rcx, r8
    rcx = v4102;

    // 0x18174e2d0: mov rsi, r8
    rsi = v4102;

    // 0x18174e2e7: mov r9, r13
    r9 = v4050;

    // 0x18174e2ea: xor r9, r8
    r9 = v4138;

    // 0x18174e2f1: mov rcx, r9
    rcx = v4149;

    // 0x18174e2f8: mov r10, r9
    r10 = v4149;

    // 0x18174e30d: mov r11, r10
    r11 = v4189;

    // 0x18174e31a: mov r8, r13
    r8 = v4050;

    // 0x18174e31d: xor r8, rdx
    r8 = v4195;

    // 0x18174e324: mov rcx, r8
    rcx = v4206;

    // 0x18174e32b: mov r9, r8
    r9 = v4206;

    // 0x18174e356: mov r9, r13
    r9 = v4050;

    // 0x18174e35d: xor r9, rdx
    r9 = v4262;

    // 0x18174e364: mov rcx, r9
    rcx = v4284;

    // 0x18174e36b: mov r10, r9
    r10 = v4284;

    // 0x18174e372: shr r10, cl
    r10 = v4299;

    // 0x18174e3bd: mov r9, r13
    r9 = v4050;

    // 0x18174e3c0: xor r9, r8
    r9 = v4399;

    // 0x18174e3c7: mov rcx, r9
    rcx = v4410;

    // 0x18174e3ce: mov r10, r9
    r10 = v4410;

    // 0x18174e3f5: mov r10, rsi
    r10 = v4474;

    // 0x18174e402: mov r8, r14
    r8 = v3021;

    // 0x18174e405: xor r8, rsi
    r8 = v4478;

    // 0x18174e40c: mov rcx, r8
    rcx = v4489;

    // 0x18174e413: mov r9, r8
    r9 = v4489;

    // 0x18174e420: mov rbx, r10
    rbx = v4518;

    // 0x18174e438: mov r10, r14
    r10 = v3021;

    // 0x18174e43b: xor r10, r8
    r10 = v4549;

    // 0x18174e442: mov rcx, r10
    rcx = v4560;

    // 0x18174e449: mov rsi, r10
    rsi = v4560;

    // 0x18174e474: mov r10, r14
    r10 = v3021;

    // 0x18174e477: xor r10, r9
    r10 = v4616;

    // 0x18174e47e: mov rcx, r10
    rcx = v4627;

    // 0x18174e485: mov r11, r10
    r11 = v4627;

    // 0x18174e4b9: sub r9, rdx
    r9 = v4696;

    // 0x18174e4de: mov r8, r14
    r8 = v3021;

    // 0x18174e4e1: xor r8, rax
    r8 = v4739;

    // 0x18174e4e8: mov rcx, r8
    rcx = v4761;

    // 0x18174e4ef: mov r10, r8
    r10 = v4761;

    // 0x18174e51d: mov r10, rcx
    r10 = v4824;

    // 0x18174e52e: mov r8, r14
    r8 = v3021;

    // 0x18174e531: xor r8, rax
    r8 = v4844;

    // 0x18174e538: mov rcx, r8
    rcx = v4855;

    // 0x18174e53f: mov r11, r8
    r11 = v4855;

    // 0x18174e553: add r9, rdx
    r9 = v4683;

    // 0x18174e556: sub r11, r9
    r11 = v4895;

    // 0x18174e574: mov r10, qword ptr [rbp - 0x30]
    r10 = v2956;

    // 0x18174e578: mov rdx, r10
    rdx = v4934;

    // 0x18174e57b: xor rdx, rax
    rdx = t7;

    // 0x18174e57e: imul rdx, rax
    rdx = t8;

    // 0x18174e582: mov rcx, rdx
    rcx = v4945;

    // 0x18174e585: shr rcx, 0x3c
    rcx = t9;

    // 0x18174e589: mov rsi, rdx
    rsi = v4945;

    // 0x18174e58c: shr rsi, 0x20
    rsi = t10;

    // 0x18174e590: shr rsi, cl
    rsi = t11;

    // 0x18174e593: add r15, r9
    r15 = v4902;

    // 0x18174e596: xor rsi, rdx
    rsi = t12;

    // 0x18174e599: imul rsi, rax
    rsi = t13;

    // 0x18174e5a7: mov r8, r10
    r8 = v4934;

    // 0x18174e5aa: mov r13, r10
    r13 = v4934;

    // 0x18174e5ad: xor r8, rdx
    r8 = t14;

    // 0x18174e5b0: imul r8, rdx
    r8 = t15;

    // 0x18174e5b4: mov rcx, r8
    rcx = v5006;

    // 0x18174e5b7: shr rcx, 0x3c
    rcx = t16;

    // 0x18174e5bb: mov rax, r8
    rax = v5006;

    // 0x18174e5be: shr rax, 0x20
    rax = t17;

    // 0x18174e5c2: shr rax, cl
    rax = t18;

    // 0x18174e5c5: xor rax, r8
    rax = t19;

    // 0x18174e5c8: imul rax, rdx
    rax = t20;

    // 0x18174e5cc: xor rsi, rax
    rsi = t21;

    // 0x18174e5d9: xor rdx, rsi
    rdx = t22;

    // 0x18174e5e6: mov r9, r10
    r9 = v4934;

    // 0x18174e5e9: xor r9, r8
    r9 = t23;

    // 0x18174e5ec: imul r9, r8
    r9 = t24;

    // 0x18174e5f0: mov rcx, r9
    rcx = v5073;

    // 0x18174e5f3: shr rcx, 0x3c
    rcx = t25;

    // 0x18174e5f7: mov rsi, r9
    rsi = v5073;

    // 0x18174e5fa: shr rsi, 0x20
    rsi = t26;

    // 0x18174e5fe: shr rsi, cl
    rsi = t27;

    // 0x18174e601: xor rsi, r9
    rsi = t28;

    // 0x18174e604: imul rsi, r8
    rsi = t29;

    // 0x18174e608: xor rsi, rax
    rsi = t30;

    // 0x18174e615: mov r9, r10
    r9 = v4934;

    // 0x18174e618: xor r9, r8
    r9 = t31;

    // 0x18174e61b: imul r9, r8
    r9 = t32;

    // 0x18174e61f: mov rcx, r9
    rcx = v5131;

    // 0x18174e622: shr rcx, 0x3c
    rcx = t33;

    // 0x18174e626: mov r11, r9
    r11 = v5131;

    // 0x18174e629: shr r11, 0x20
    r11 = t34;

    // 0x18174e62d: shr r11, cl
    r11 = t35;

    // 0x18174e63a: xor rcx, rsi
    rcx = t36;

    // 0x18174e63d: or rcx, rdx
    rcx = t37;

    // 0x18174e640: xor r11, r9
    r11 = t38;

    // 0x18174e643: imul r11, r8
    r11 = t39;

    // 0x18174e647: xor r11, rax
    r11 = t40;

    // 0x18174e654: xor rdx, r11
    rdx = t41;

    // 0x18174e666: sub r14, r15
    r14 = v5212;

    // 0x18174e676: or rdx, rcx
    rdx = t42;

    // 0x18174e679: sete sil
    rsi = t43;

    // 0x18174e67d: mov r9, rsi
    r9 = v5253;

    // 0x18174e68a: mov rsi, r10
    rsi = v4934;

    // 0x18174e68d: xor rsi, rdx
    rsi = t44;

    // 0x18174e690: imul rsi, rdx
    rsi = t45;

    // 0x18174e694: mov rcx, rsi
    rcx = v5268;

    // 0x18174e697: shr rcx, 0x3c
    rcx = t46;

    // 0x18174e69b: mov r10, rsi
    r10 = v5268;

    // 0x18174e69e: shr r10, 0x20
    r10 = t47;

    // 0x18174e6a2: shr r10, cl
    r10 = t48;

    // 0x18174e6a8: mov rbx, r9
    rbx = v5297;

    // 0x18174e6af: xor r10, rsi
    r10 = t49;

    // 0x18174e6b2: imul r10, rdx
    r10 = t50;

    // 0x18174e6b6: xor r10, rax
    r10 = t51;

    // 0x18174e6bd: mov rdx, r10
    rdx = v5328;

    // 0x18174e6c0: sub rdx, r15
    rdx = v5346;

    // 0x18174e6c3: sub rdx, r14
    rdx = v5348;

    // 0x18174e6d0: mov r8, r13
    r8 = v4997;

    // 0x18174e6d3: mov r9, r13
    r9 = v4997;

    // 0x18174e6d6: xor r9, rsi
    r9 = t52;

    // 0x18174e6d9: imul r9, rsi
    r9 = t53;

    // 0x18174e6dd: mov rcx, r9
    rcx = v5377;

    // 0x18174e6e0: shr rcx, 0x3c
    rcx = t54;

    // 0x18174e6e4: mov rax, r9
    rax = v5377;

    // 0x18174e6e7: shr rax, 0x20
    rax = t55;

    // 0x18174e6eb: shr rax, cl
    rax = t56;

    // 0x18174e6f8: add rdi, rdx
    rdi = t57;

    // 0x18174e6fb: xor rax, r9
    rax = t58;

    // 0x18174e6fe: imul rax, rsi
    rax = t59;

    // 0x18174e70c: mov r9, r13
    r9 = v4997;

    // 0x18174e70f: xor r9, rsi
    r9 = t60;

    // 0x18174e712: imul r9, rsi
    r9 = t61;

    // 0x18174e716: mov rcx, r9
    rcx = v5438;

    // 0x18174e719: shr rcx, 0x3c
    rcx = t62;

    // 0x18174e71d: mov rdx, r9
    rdx = v5438;

    // 0x18174e720: shr rdx, 0x20
    rdx = t63;

    // 0x18174e724: shr rdx, cl
    rdx = t64;

    // 0x18174e727: xor rdx, r9
    rdx = t65;

    // 0x18174e72a: imul rdx, rsi
    rdx = t66;

    // 0x18174e72e: xor rax, rdx
    rax = t67;

    // 0x18174e73b: mov r9, r13
    r9 = v4997;

    // 0x18174e73e: xor r9, rsi
    r9 = t68;

    // 0x18174e741: imul r9, rsi
    r9 = t69;

    // 0x18174e745: mov rcx, r9
    rcx = v5496;

    // 0x18174e748: shr rcx, 0x3c
    rcx = t70;

    // 0x18174e74c: mov r11, r9
    r11 = v5496;

    // 0x18174e74f: shr r11, 0x20
    r11 = t71;

    // 0x18174e753: shr r11, cl
    r11 = t72;

    // 0x18174e760: xor rcx, rax
    rcx = t73;

    // 0x18174e763: xor r11, r9
    r11 = t74;

    // 0x18174e766: imul r11, rsi
    r11 = t75;

    // 0x18174e76a: xor r11, rdx
    r11 = t76;

    // 0x18174e777: xor r9, r11
    r9 = t77;

    // 0x18174e77a: or r9, rcx
    r9 = t78;

    // 0x18174e787: mov rsi, r13
    rsi = v4997;

    // 0x18174e78a: xor rsi, rax
    rsi = t79;

    // 0x18174e78d: imul rsi, rax
    rsi = t80;

    // 0x18174e791: mov rcx, rsi
    rcx = v5579;

    // 0x18174e794: shr rcx, 0x3c
    rcx = t81;

    // 0x18174e798: mov r11, rsi
    r11 = v5579;

    // 0x18174e79b: shr r11, 0x20
    r11 = t82;

    // 0x18174e79f: shr r11, cl
    r11 = t83;

    // 0x18174e7a2: xor r11, rsi
    r11 = t84;

    // 0x18174e7a5: imul r11, rax
    r11 = t85;

    // 0x18174e7a9: xor r11, rdx
    r11 = t86;

    // 0x18174e7b6: xor rcx, r11
    rcx = t87;

    // 0x18174e7c7: mov r10, qword ptr [rbp - 8]
    r10 = v3778;

    // 0x18174e7d5: add rax, r15
    rax = v4974;

    // 0x18174e7e2: sub rsi, rax
    rsi = v5680;

    // 0x18174e7ed: mov r12, r11
    r12 = v5690;

    // 0x18174e7f0: or rcx, r9
    rcx = t88;

    // 0x18174e7fa: mov r9, qword ptr [rbp - 0x10]
    r9 = v4340;

    // 0x18174e80c: sete r11b
    r11 = t89;

    // 0x18174e81d: xor r8, r13
    r8 = t90;

    // 0x18174e820: imul r8, r13
    r8 = t91;

    // 0x18174e824: mov rcx, r8
    rcx = v5742;

    // 0x18174e827: shr rcx, 0x3c
    rcx = t92;

    // 0x18174e82b: mov r10, r8
    r10 = v5742;

    // 0x18174e82e: shr r10, 0x20
    r10 = t93;

    // 0x18174e832: shr r10, cl
    r10 = t94;

    // 0x18174e835: xor r10, r8
    r10 = t95;

    // 0x18174e838: imul r10, r13
    r10 = t96;

    // 0x18174e83c: xor r10, rdx
    r10 = t97;

    // 0x18174e843: mov rcx, r10
    rcx = v5782;

    // 0x18174e846: sub rcx, r15
    rcx = v5800;

    // 0x18174e849: sub rcx, r14
    rcx = v5802;

    // 0x18174e84c: sub rcx, rdi
    rcx = v5810;

    // 0x18174e84f: sub rcx, rsi
    rcx = v5818;

    // 0x18174e85c: add rdx, rcx
    rdx = t98;

    // 0x18174e85f: add rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x18174e863: add rax, rsi
    rax = v5844;

    // 0x18174e877: add rcx, rdx
    rcx = v5862;

    // 0x18174e87a: mov rsi, rcx
    rsi = v5874;

    // 0x18174e884: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3094;

    // 0x18174e896: mov rdx, r12
    rdx = v5696;

    // 0x18174e899: mov r15, r12
    r15 = v5696;

    // 0x18174e89c: or rdx, r10
    rdx = v5910;

    // 0x18174e89f: or rdx, qword ptr [rbp - 0x98]
    rdx = v2893;

    // 0x18174e8a9: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x18174e8b0: sub rax, rdi
    rax = v5937;

    // 0x18174e8b3: or rdx, r11
    rdx = v5928;

    // 0x18174e8b6: mov r9, qword ptr [rbp - 0x18]
    r9 = v5297;

    // 0x18174e8ba: or rdx, r9
    rdx = v5947;

    // 0x18174e8bd: imul rdx, rax
    rdx = v5939;

    // 0x18174e8c1: add rdx, rdi
    rdx = v5963;

    // 0x18174e8c4: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x18174e8cf: or r10, rcx
    r10 = v5897;

    // 0x18174e8d2: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2818;

    // 0x18174e8d9: mov rax, qword ptr [rbp - 0x80]
    rax = v4050;

    // 0x18174e8dd: sub rcx, rax
    rcx = v6006;

    // 0x18174e8e4: mov r12, qword ptr [rbp - 0x38]
    r12 = v4518;

    // 0x18174e8eb: mov rdx, r9
    rdx = v5954;

    // 0x18174e8ee: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5222;

    // 0x18174e8f2: or rdx, rsi
    rdx = v6031;

    // 0x18174e8f5: or r10, r15
    r10 = v5999;

    // 0x18174e8f8: mov r13, r11
    r13 = v5726;

    // 0x18174e8fb: or r10, r11
    r10 = v6040;

    // 0x18174e8fe: or r10, rdx
    r10 = v6049;

    // 0x18174e901: mov r11, r15
    r11 = v5919;

    // 0x18174e904: or r11, r13
    r11 = v6047;

    // 0x18174e907: or r11, rdx
    r11 = v6033;

    // 0x18174e90a: mov r14, qword ptr [rbp - 0x70]
    r14 = v4824;

    // 0x18174e90e: or rdx, r14
    rdx = v6079;

    // 0x18174e911: or rdx, r8
    rdx = v6022;

    // 0x18174e914: mov rdi, rdx
    rdi = v6088;

    // 0x18174e91b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2956;

    // 0x18174e91f: sub rbx, rax
    rbx = v6101;

    // 0x18174e926: sub rbx, rdi
    rbx = v6103;

    // 0x18174e929: sub rcx, rdi
    rcx = v6010;

    // 0x18174e930: add r9, rbx
    r9 = v6129;

    // 0x18174e933: sub rcx, rbx
    rcx = v6121;

    // 0x18174e93a: add rcx, r9
    rcx = v6133;

    // 0x18174e93d: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x18174e945: mov r9, qword ptr [rbp - 0x100]
    r9 = v2833;

    // 0x18174e94c: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3008;

    // 0x18174e953: sub r9, rbx
    r9 = t99;

    // 0x18174e956: or r8, r14
    r8 = v6079;

    // 0x18174e95d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2995;

    // 0x18174e961: sub rdi, rbx
    rdi = t100;

    // 0x18174e964: sub rdi, r8
    rdi = v6199;

    // 0x18174e967: mov rcx, rsi
    rcx = v6031;

    // 0x18174e96e: add rdi, r8
    rdi = v6193;

    // 0x18174e971: add rbx, rdi
    rbx = v6176;

    // 0x18174e974: sub r9, rdi
    r9 = v6178;

    // 0x18174e977: mov r8, r9
    r8 = v6237;

    // 0x18174e97a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5297;

    // 0x18174e982: add rbx, r8
    rbx = v6229;

    // 0x18174e985: add rdi, r8
    rdi = v6249;

    // 0x18174e988: sub r9, r8
    r9 = v6237;

    // 0x18174e992: add rbx, rdi
    rbx = v6253;

    // 0x18174e995: sub r9, rdi
    r9 = v6269;

    // 0x18174e99c: add r9, rbx
    r9 = v6289;

    // 0x18174e9a3: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2846;

    // 0x18174e9aa: mov rax, qword ptr [rbp - 0xb0]
    rax = v3506;

    // 0x18174e9b1: sub rbx, rax
    rbx = t101;

    // 0x18174e9be: add rbx, rdi
    rbx = t102;

    // 0x18174e9c5: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3554;

    // 0x18174e9cc: sub r9, r12
    r9 = v6354;

    // 0x18174e9d4: add r9, r12
    r9 = v6350;

    // 0x18174e9f2: xor r12, qword ptr [rbp - 0xf8]
    r12 = t103;

    // 0x18174e9f9: add rax, r9
    rax = v6330;

    // 0x18174e9ff: add r12, rdi
    r12 = t104;

    // 0x18174ea02: add rdi, qword ptr [rbp - 0x60]
    rdi = v6410;

    // 0x18174ea06: sub rbx, r9
    rbx = v6342;

    // 0x18174ea09: mov r8, rbx
    r8 = v6434;

    // 0x18174ea10: sub r12, r8
    r12 = v6418;

    // 0x18174ea17: sub rdi, r8
    rdi = v6426;

    // 0x18174ea1a: add r8, r12
    r8 = v6456;

    // 0x18174ea1d: sub rdi, r12
    rdi = v6460;

    // 0x18174ea20: add r9, qword ptr [rbp - 0xc8]
    r9 = v3581;

    // 0x18174ea27: sub rbx, r8
    rbx = v6434;

    // 0x18174ea2a: add r9, r8
    r9 = v6484;

    // 0x18174ea2d: mov r8, rbx
    r8 = v6492;

    // 0x18174ea34: sub rdi, r8
    rdi = v6476;

    // 0x18174ea37: sub rbx, r8
    rbx = v6492;

    // 0x18174ea3a: add r9, r8
    r9 = v6500;

    // 0x18174ea41: sub rbx, rdi
    rbx = v6522;

    // 0x18174ea44: add r9, rdi
    r9 = v6530;

    // 0x18174ea47: mov r12, r13
    r12 = v6047;

    // 0x18174ea4e: add r9, rbx
    r9 = v6550;

    // 0x18174ea51: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2673;

    // 0x18174ea5c: mov r8, qword ptr [rbp - 0x118]
    r8 = v2969;

    // 0x18174ea63: mov rax, qword ptr [rbp - 0xa0]
    rax = v4007;

    // 0x18174ea6a: sub r8, rax
    r8 = t105;

    // 0x18174ea71: mov r9, qword ptr [rbp - 0x120]
    r9 = v2982;

    // 0x18174ea7b: lea rdi, [rdx + rax]
    rdi = v6587;

    // 0x18174ea7f: sub r9, rdx
    r9 = v6603;

    // 0x18174ea82: sub r8, rdx
    r8 = v6589;

    // 0x18174ea89: mov r13, r15
    r13 = v5919;

    // 0x18174ea8c: add rdi, r9
    rdi = v6611;

    // 0x18174ea8f: sub r8, r9
    r8 = v6621;

    // 0x18174ea96: add r8, rdi
    r8 = v6635;

    // 0x18174ea99: mov rax, rsi
    rax = v6572;

    // 0x18174eaa3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2995;

    // 0x18174eaa7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3526;

    // 0x18174eaae: sub rdi, rcx
    rdi = t106;

    // 0x18174eabb: add rdx, rdi
    rdx = t107;

    // 0x18174eabe: mov rsi, r14
    rsi = v6079;

    // 0x18174eac1: or r10, r14
    r10 = v6056;

    // 0x18174eac4: imul r10, rdx
    r10 = v6690;

    // 0x18174ead5: add rdx, r10
    rdx = t108;

    // 0x18174eadf: mov r14, rax
    r14 = v6663;

    // 0x18174eae2: mov rax, qword ptr [rbp - 0x48]
    rax = v3021;

    // 0x18174eae6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3293;

    // 0x18174eafd: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3799;

    // 0x18174eb11: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4518;

    // 0x18174eb2b: mov rcx, r9
    rcx = v6766;

    // 0x18174eb2e: sub rcx, rdi
    rcx = v6792;

    // 0x18174eb3e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4706;

    // 0x18174eb46: or r11, rsi
    r11 = v6698;

    // 0x18174eb49: mov r15, rsi
    r15 = v6698;

    // 0x18174eb4c: sub r8, rdi
    r8 = v6756;

    // 0x18174eb4f: sub r8, r9
    r8 = v6827;

    // 0x18174eb56: add rdi, qword ptr [rbp - 0x108]
    rdi = v3360;

    // 0x18174eb5d: add rdi, r9
    rdi = v6847;

    // 0x18174eb60: add rdi, r8
    rdi = v6855;

    // 0x18174eb6a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4355;

    // 0x18174eb71: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5328;

    // 0x18174eb75: sub rdi, rcx
    rdi = t109;

    // 0x18174eb82: add rsi, rdi
    rsi = t110;

    // 0x18174eb85: mov r10, qword ptr [rbp - 0x18]
    r10 = v5297;

    // 0x18174eb8d: mov rdi, qword ptr [rbp - 8]
    rdi = v5782;

    // 0x18174eb91: sub rdi, rcx
    rdi = t111;

    // 0x18174eb94: sub rdi, rsi
    rdi = v6912;

    // 0x18174eb97: mov r8, rdi
    r8 = v6920;

    // 0x18174eba4: add rdi, r8
    rdi = t112;

    // 0x18174ebab: add rcx, rsi
    rcx = v6940;

    // 0x18174ebbf: add rsi, rdi
    rsi = v6958;

    // 0x18174ebd3: add rsi, rdx
    rsi = v6989;

    // 0x18174ebda: sub rdx, rsi
    rdx = v6784;

    // 0x18174ebe7: add rdi, rdx
    rdi = v7011;

    // 0x18174ebee: sub rdx, rdi
    rdx = v7003;

    // 0x18174ebfb: add r8, rdx
    r8 = v7033;

    // 0x18174ec03: sub rdx, r8
    rdx = v7025;

    // 0x18174ec10: add r9, rdx
    r9 = v7055;

    // 0x18174ec17: sub rdx, r9
    rdx = v7047;

    // 0x18174ec24: add r10, rdx
    r10 = v7077;

    // 0x18174ec2b: sub rdx, r10
    rdx = v7069;

    // 0x18174ec38: add rbx, rdx
    rbx = v7099;

    // 0x18174ec3f: add rax, qword ptr [rbp - 0xd0]
    rax = v2831;

    // 0x18174ec46: add rax, rsi
    rax = v7113;

    // 0x18174ec49: add rax, rdi
    rax = v7121;

    // 0x18174ec4c: add rax, r8
    rax = v7129;

    // 0x18174ec4f: add rax, r9
    rax = v7137;

    // 0x18174ec52: add rax, r10
    rax = v7145;

    // 0x18174ec55: add rax, rbx
    rax = v7153;

    // 0x18174ec69: mov r12, r14
    r12 = v6740;

    // 0x18174ec73: pop rbp
    rbp = v2057;

    // 0x1803e1d1b: mov rsp, r12
    rsp = v7187;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5967;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6153;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6309;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6564;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6655;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6721;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6863;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7231;

    // 0x18014a178: mov rax, rcx
    rax = v7229;

    // 0x18014a185: mov rsi, rcx
    rsi = v7229;

    // 0x18014a188: imul rsi, r11
    rsi = t113;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7337;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t114;

    // 0x18014a193: mov rcx, rsi
    rcx = v7337;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t115;

    // 0x18014a19a: shr rdx, cl
    rdx = t116;

    // 0x18014a19d: xor rdx, rsi
    rdx = t117;

    // 0x18014a1a0: imul rdx, r11
    rdx = t118;

    // 0x18014a1a4: xor rdx, rax
    rdx = t119;

    // 0x18014a1b1: imul rax, rdx
    rax = t120;

    // 0x18014a1bf: xor rcx, rax
    rcx = t121;

    // 0x18014a1d1: imul rdx, rax
    rdx = t122;

    // 0x18014a1df: xor rsi, rdx
    rsi = t123;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7392;

    // 0x18014a1ea: mov rax, r11
    rax = v7422;

    // 0x18014a1ed: mul r10
    rax = t124;
    rdx = t125;

    // 0x18014a1f0: div r8
    rax = t126;
    rdx = t127;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t128;
    *(uint8_t*)0x7fff001fee4e = t129;
    *(uint8_t*)0x7fff001fee4d = t130;
    *(uint8_t*)0x7fff001fee4c = t131;
    *(uint8_t*)0x7fff001fee4b = t132;
    *(uint8_t*)0x7fff001fee4a = t133;
    *(uint8_t*)0x7fff001fee49 = t134;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t135;
    *(uint8_t*)0x7fff001fee7e = t136;
    *(uint8_t*)0x7fff001fee7d = t137;
    *(uint8_t*)0x7fff001fee7c = t138;
    *(uint8_t*)0x7fff001fee7b = t139;
    *(uint8_t*)0x7fff001fee7a = t140;
    *(uint8_t*)0x7fff001fee79 = t141;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t149;
    *(uint8_t*)0x7fff001feebe = t150;
    *(uint8_t*)0x7fff001feebd = t151;
    *(uint8_t*)0x7fff001feebc = t152;
    *(uint8_t*)0x7fff001feebb = t153;
    *(uint8_t*)0x7fff001feeba = t154;
    *(uint8_t*)0x7fff001feeb9 = t155;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t156;
    *(uint8_t*)0x7fff001feec6 = t157;
    *(uint8_t*)0x7fff001feec5 = t158;
    *(uint8_t*)0x7fff001feec4 = t159;
    *(uint8_t*)0x7fff001feec3 = t160;
    *(uint8_t*)0x7fff001feec2 = t161;
    *(uint8_t*)0x7fff001feec1 = t162;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t163;
    *(uint8_t*)0x7fff001feee6 = t164;
    *(uint8_t*)0x7fff001feee5 = t165;
    *(uint8_t*)0x7fff001feee4 = t166;
    *(uint8_t*)0x7fff001feee3 = t167;
    *(uint8_t*)0x7fff001feee2 = t168;
    *(uint8_t*)0x7fff001feee1 = t169;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t170;
    *(uint8_t*)0x7fff001feefe = t171;
    *(uint8_t*)0x7fff001feefd = t172;
    *(uint8_t*)0x7fff001feefc = t173;
    *(uint8_t*)0x7fff001feefb = t174;
    *(uint8_t*)0x7fff001feefa = t175;
    *(uint8_t*)0x7fff001feef9 = t176;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t177;
    *(uint8_t*)0x7fff001fef0e = t178;
    *(uint8_t*)0x7fff001fef0d = t179;
    *(uint8_t*)0x7fff001fef0c = t180;
    *(uint8_t*)0x7fff001fef0b = t181;
    *(uint8_t*)0x7fff001fef0a = t182;
    *(uint8_t*)0x7fff001fef09 = t183;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t184;
    *(uint8_t*)0x7fff001fef36 = t185;
    *(uint8_t*)0x7fff001fef35 = t186;
    *(uint8_t*)0x7fff001fef34 = t187;
    *(uint8_t*)0x7fff001fef33 = t188;
    *(uint8_t*)0x7fff001fef32 = t189;
    *(uint8_t*)0x7fff001fef31 = t190;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t191;
    *(uint8_t*)0x7fff001fef66 = t192;
    *(uint8_t*)0x7fff001fef65 = t193;
    *(uint8_t*)0x7fff001fef64 = t194;
    *(uint8_t*)0x7fff001fef63 = t195;
    *(uint8_t*)0x7fff001fef62 = t196;
    *(uint8_t*)0x7fff001fef61 = t197;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t198;
    *(uint8_t*)0x7fff001fef7e = t199;
    *(uint8_t*)0x7fff001fef7d = t200;
    *(uint8_t*)0x7fff001fef7c = t201;
    *(uint8_t*)0x7fff001fef7b = t202;
    *(uint8_t*)0x7fff001fef7a = t203;
    *(uint8_t*)0x7fff001fef79 = t204;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t205;
    *(uint8_t*)0x7fff001fefbe = t206;
    *(uint8_t*)0x7fff001fefbd = t207;
    *(uint8_t*)0x7fff001fefbc = t208;
    *(uint8_t*)0x7fff001fefbb = t209;
    *(uint8_t*)0x7fff001fefba = t210;
    *(uint8_t*)0x7fff001fefb9 = t211;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a43f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e9a8e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e9a8f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18174de1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18174de2d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa4;
    *(uint8_t*)0x7fff001fedde = 0x5f;
    *(uint8_t*)0x7fff001feddd = 0x13;
    *(uint8_t*)0x7fff001feddc = 0x66;
    *(uint8_t*)0x7fff001feddb = 0x7a;
    *(uint8_t*)0x7fff001fedda = 0x72;
    *(uint8_t*)0x7fff001fedd9 = 0x1e;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18174de36: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t212;
    *(uint8_t*)0x7fff001fed8e = t213;
    *(uint8_t*)0x7fff001fed8d = t214;
    *(uint8_t*)0x7fff001fed8c = t215;
    *(uint8_t*)0x7fff001fed8b = t216;
    *(uint8_t*)0x7fff001fed8a = t217;
    *(uint8_t*)0x7fff001fed89 = t218;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x18174de42: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t219;
    *(uint8_t*)0x7fff001fed4e = t220;
    *(uint8_t*)0x7fff001fed4d = t221;
    *(uint8_t*)0x7fff001fed4c = t222;
    *(uint8_t*)0x7fff001fed4b = t223;
    *(uint8_t*)0x7fff001fed4a = t224;
    *(uint8_t*)0x7fff001fed49 = t225;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x18174de53: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t226;
    *(uint8_t*)0x7fff001fed36 = t227;
    *(uint8_t*)0x7fff001fed35 = t228;
    *(uint8_t*)0x7fff001fed34 = t229;
    *(uint8_t*)0x7fff001fed33 = t230;
    *(uint8_t*)0x7fff001fed32 = t231;
    *(uint8_t*)0x7fff001fed31 = t232;
    *(uint64_t*)0x7fff001fed30 = v2833;

    // 0x18174de62: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t233;
    *(uint8_t*)0x7fff001fed26 = t234;
    *(uint8_t*)0x7fff001fed25 = t235;
    *(uint8_t*)0x7fff001fed24 = t236;
    *(uint8_t*)0x7fff001fed23 = t237;
    *(uint8_t*)0x7fff001fed22 = t238;
    *(uint8_t*)0x7fff001fed21 = t239;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x18174de74: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x18174de8c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x993397b4b6ca770f;

    // 0x18174de92: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2893;

    // 0x18174dea5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x993397b4b6ca7710;

    // 0x18174deb9: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t240;
    *(uint8_t*)0x7fff001fed3e = t241;
    *(uint8_t*)0x7fff001fed3d = t242;
    *(uint8_t*)0x7fff001fed3c = t243;
    *(uint8_t*)0x7fff001fed3b = t244;
    *(uint8_t*)0x7fff001fed3a = t245;
    *(uint8_t*)0x7fff001fed39 = t246;
    *(uint64_t*)0x7fff001fed38 = v2859;

    // 0x18174ded5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t247;
    *(uint8_t*)0x7fff001fee06 = t248;
    *(uint8_t*)0x7fff001fee05 = t249;
    *(uint8_t*)0x7fff001fee04 = t250;
    *(uint8_t*)0x7fff001fee03 = t251;
    *(uint8_t*)0x7fff001fee02 = t252;
    *(uint8_t*)0x7fff001fee01 = t253;
    *(uint64_t*)0x7fff001fee00 = v2956;

    // 0x18174dee0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t254;
    *(uint8_t*)0x7fff001fed1e = t255;
    *(uint8_t*)0x7fff001fed1d = t256;
    *(uint8_t*)0x7fff001fed1c = t257;
    *(uint8_t*)0x7fff001fed1b = t258;
    *(uint8_t*)0x7fff001fed1a = t259;
    *(uint8_t*)0x7fff001fed19 = t260;
    *(uint64_t*)0x7fff001fed18 = v2969;

    // 0x18174deee: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2982;

    // 0x18174defc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t261;
    *(uint8_t*)0x7fff001fede6 = t262;
    *(uint8_t*)0x7fff001fede5 = t263;
    *(uint8_t*)0x7fff001fede4 = t264;
    *(uint8_t*)0x7fff001fede3 = t265;
    *(uint8_t*)0x7fff001fede2 = t266;
    *(uint8_t*)0x7fff001fede1 = t267;
    *(uint64_t*)0x7fff001fede0 = v2995;

    // 0x18174df07: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t268;
    *(uint8_t*)0x7fff001fed46 = t269;
    *(uint8_t*)0x7fff001fed45 = t270;
    *(uint8_t*)0x7fff001fed44 = t271;
    *(uint8_t*)0x7fff001fed43 = t272;
    *(uint8_t*)0x7fff001fed42 = t273;
    *(uint8_t*)0x7fff001fed41 = t274;
    *(uint64_t*)0x7fff001fed40 = v3008;

    // 0x18174df38: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174df54: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc7da509fe08b5087;

    // 0x18174df5b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3094;

    // 0x18174df6e: cmp r12, r10
    *(bytes<0>*)<sym> = 0xc7da509fe08b5088;

    // 0x18174df85: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174dfeb: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0x33;
    *(uint64_t*)0x18 = v3268;

    // 0x18174e00f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xd9;
    *(uint8_t*)0x7fff001fed56 = 0xbb;
    *(uint8_t*)0x7fff001fed55 = 0x73;
    *(uint8_t*)0x7fff001fed54 = 0x35;
    *(uint8_t*)0x7fff001fed53 = 0x5;
    *(uint8_t*)0x7fff001fed52 = 0xa5;
    *(uint8_t*)0x7fff001fed51 = 0xe7;
    *(uint64_t*)0x7fff001fed50 = v3293;

    // 0x18174e03e: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x86;
    *(uint8_t*)0x7fff001fed2e = 0x47;
    *(uint8_t*)0x7fff001fed2d = 0xe8;
    *(uint8_t*)0x7fff001fed2c = 0x76;
    *(uint8_t*)0x7fff001fed2b = 0x2f;
    *(uint8_t*)0x7fff001fed2a = 0x8a;
    *(uint8_t*)0x7fff001fed29 = 0xb;
    *(uint64_t*)0x7fff001fed28 = v3360;

    // 0x18174e048: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7 = 0x86;
    *(uint8_t*)0x6 = 0x47;
    *(uint8_t*)0x5 = 0xe8;
    *(uint8_t*)0x4 = 0x76;
    *(uint8_t*)0x3 = 0x2f;
    *(uint8_t*)0x2 = 0x8a;
    *(uint8_t*)0x1 = 0xb;
    *(uint64_t*)0x0 = v3379;

    // 0x18174e0b0: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x56;
    *(uint8_t*)0x7fff001fed86 = 0x9d;
    *(uint8_t*)0x7fff001fed85 = 0xe9;
    *(uint8_t*)0x7fff001fed84 = 0x58;
    *(uint8_t*)0x7fff001fed83 = 0xc4;
    *(uint8_t*)0x7fff001fed82 = 0x9e;
    *(uint8_t*)0x7fff001fed81 = 0xaa;
    *(uint64_t*)0x7fff001fed80 = v3506;

    // 0x18174e0c4: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x10;
    *(uint8_t*)0x7fff001fed5e = 0x43;
    *(uint8_t*)0x7fff001fed5d = 0xc1;
    *(uint8_t*)0x7fff001fed5c = 0xf7;
    *(uint8_t*)0x7fff001fed5b = 0xf;
    *(uint8_t*)0x7fff001fed5a = 0x23;
    *(uint8_t*)0x7fff001fed59 = 0xbe;
    *(uint64_t*)0x7fff001fed58 = v3526;

    // 0x18174e0db: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x21;
    *(uint8_t*)0x7fff001fed76 = 0x9e;
    *(uint8_t*)0x7fff001fed75 = 0x99;
    *(uint8_t*)0x7fff001fed74 = 0xd1;
    *(uint8_t*)0x7fff001fed73 = 0xc2;
    *(uint8_t*)0x7fff001fed72 = 0x4e;
    *(uint8_t*)0x7fff001fed71 = 0xb2;
    *(uint64_t*)0x7fff001fed70 = v3554;

    // 0x18174e0f6: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0xc8;
    *(uint64_t*)0x7fff001fed68 = v3581;

    // 0x18174e10a: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x18031fcbf = 0x0;
    *(uint8_t*)0x18031fcbe = 0x0;
    *(uint8_t*)0x18031fcbd = 0x0;
    *(uint8_t*)0x18031fcbc = 0x0;
    *(uint8_t*)0x18031fcbb = 0x11;
    *(uint8_t*)0x18031fcba = 0x11;
    *(uint8_t*)0x18031fcb9 = 0xc8;
    *(uint64_t*)0x18031fcb8 = v3600;

    // 0x18174e160: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x690699633658e792;

    // 0x18174e18d: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x18174e1bb: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x13;
    *(uint8_t*)0x7fff001fed7e = 0x1c;
    *(uint8_t*)0x7fff001fed7d = 0x63;
    *(uint8_t*)0x7fff001fed7c = 0xfc;
    *(uint8_t*)0x7fff001fed7b = 0x5f;
    *(uint8_t*)0x7fff001fed7a = 0xde;
    *(uint8_t*)0x7fff001fed79 = 0xc;
    *(uint64_t*)0x7fff001fed78 = v3799;

    // 0x18174e203: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3778;

    // 0x18174e214: mov qword ptr [r8 + rdx], rsi
    *(uint8_t*)0x18031fcc7 = 0x0;
    *(uint8_t*)0x18031fcc6 = 0x0;
    *(uint8_t*)0x18031fcc5 = 0x0;
    *(uint8_t*)0x18031fcc4 = 0x0;
    *(uint8_t*)0x18031fcc3 = 0x66;
    *(uint8_t*)0x18031fcc2 = 0xaa;
    *(uint8_t*)0x18031fcc1 = 0xf1;
    *(uint64_t*)0x18031fcc0 = v3902;

    // 0x18174e26d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x86;
    *(uint8_t*)0x7fff001fed96 = 0x47;
    *(uint8_t*)0x7fff001fed95 = 0xe8;
    *(uint8_t*)0x7fff001fed94 = 0x76;
    *(uint8_t*)0x7fff001fed93 = 0x2f;
    *(uint8_t*)0x7fff001fed92 = 0x8a;
    *(uint8_t*)0x7fff001fed91 = 0xb;
    *(uint64_t*)0x7fff001fed90 = v4007;

    // 0x18174e359: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4050;

    // 0x18174e390: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4340;

    // 0x18174e397: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x9f;
    *(uint8_t*)0x7fff001feda6 = 0xd5;
    *(uint8_t*)0x7fff001feda5 = 0x17;
    *(uint8_t*)0x7fff001feda4 = 0x6d;
    *(uint8_t*)0x7fff001feda3 = 0x3;
    *(uint8_t*)0x7fff001feda2 = 0x22;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4355;

    // 0x18174e3ee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6a281ba3f8ccd3c;

    // 0x18174e423: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4518;

    // 0x18174e4c0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4706;

    // 0x18174e4da: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3021;

    // 0x18174e50d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x62d3b6860d79e23c;

    // 0x18174e520: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4824;

    // 0x18174e66c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5222;

    // 0x18174e6ab: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5297;

    // 0x18174e6b9: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t275;
    *(uint8_t*)0x7fff001fedbe = t276;
    *(uint8_t*)0x7fff001fedbd = t277;
    *(uint8_t*)0x7fff001fedbc = t278;
    *(uint8_t*)0x7fff001fedbb = t279;
    *(uint8_t*)0x7fff001fedba = t280;
    *(uint8_t*)0x7fff001fedb9 = t281;
    *(uint64_t*)0x7fff001fedb8 = v5328;

    // 0x18174e7bd: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x4e;
    *(uint8_t*)0x7fff001fedce = 0x9a;
    *(uint8_t*)0x7fff001fedcd = 0xd5;
    *(uint8_t*)0x7fff001fedcc = 0x49;
    *(uint8_t*)0x7fff001fedcb = 0x4f;
    *(uint8_t*)0x7fff001fedca = 0x58;
    *(uint8_t*)0x7fff001fedc9 = 0xb2;
    *(uint64_t*)0x7fff001fedc8 = v2874;

    // 0x18174e802: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5709;

    // 0x18174e83f: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t282;
    *(uint8_t*)0x7fff001fee2e = t283;
    *(uint8_t*)0x7fff001fee2d = t284;
    *(uint8_t*)0x7fff001fee2c = t285;
    *(uint8_t*)0x7fff001fee2b = t286;
    *(uint8_t*)0x7fff001fee2a = t287;
    *(uint8_t*)0x7fff001fee29 = t288;
    *(uint64_t*)0x7fff001fee28 = v5782;

    // 0x18174e87d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xf0;
    *(uint8_t*)0x7fff001fee26 = 0xb8;
    *(uint8_t*)0x7fff001fee25 = 0xc8;
    *(uint8_t*)0x7fff001fee24 = 0x7;
    *(uint8_t*)0x7fff001fee23 = 0xf4;
    *(uint8_t*)0x7fff001fee22 = 0x34;
    *(uint8_t*)0x7fff001fee21 = 0xb;
    *(uint64_t*)0x7fff001fee20 = v5874;

    // 0x18174e8c8: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = 0xf0;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0xc8;
    *(uint8_t*)0x7fff001fee44 = 0x7;
    *(uint8_t*)0x7fff001fee43 = 0xf4;
    *(uint8_t*)0x7fff001fee42 = 0x34;
    *(uint8_t*)0x7fff001fee41 = 0xb;
    *(uint64_t*)0x7fff001fee40 = v5882;

    // 0x18174e8cb: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
    *(uint64_t*)0x7fff001fee48 = v5967;

    // 0x18174e941: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6153;

    // 0x18174e99f: mov qword ptr [rax + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t296;
    *(uint8_t*)0x7fff001feebe = t297;
    *(uint8_t*)0x7fff001feebd = t298;
    *(uint8_t*)0x7fff001feebc = t299;
    *(uint8_t*)0x7fff001feebb = t300;
    *(uint8_t*)0x7fff001feeba = t301;
    *(uint8_t*)0x7fff001feeb9 = t302;
    *(uint64_t*)0x7fff001feeb8 = v6309;

    // 0x18174ea55: mov qword ptr [rsi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x11;
    *(uint8_t*)0x7fff001feec2 = 0x11;
    *(uint8_t*)0x7fff001feec1 = 0xc8;
    *(uint64_t*)0x7fff001feec0 = v6564;

    // 0x18174ea9c: mov qword ptr [rsi + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0x86;
    *(uint8_t*)0x7fff001fef0e = 0x47;
    *(uint8_t*)0x7fff001fef0d = 0xe8;
    *(uint8_t*)0x7fff001fef0c = 0x76;
    *(uint8_t*)0x7fff001fef0b = 0x2f;
    *(uint8_t*)0x7fff001fef0a = 0x8a;
    *(uint8_t*)0x7fff001fef09 = 0xb;
    *(uint64_t*)0x7fff001fef08 = v6655;

    // 0x18174ead8: mov qword ptr [rax + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
    *(uint64_t*)0x7fff001fef60 = v6721;

    // 0x18174eb63: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x86;
    *(uint8_t*)0x7fff001fefb6 = 0x47;
    *(uint8_t*)0x7fff001fefb5 = 0xe8;
    *(uint8_t*)0x7fff001fefb4 = 0x76;
    *(uint8_t*)0x7fff001fefb3 = 0x2f;
    *(uint8_t*)0x7fff001fefb2 = 0x8a;
    *(uint8_t*)0x7fff001fefb1 = 0xb;
    *(uint64_t*)0x7fff001fefb0 = v6863;

    // 0x18174ebc2: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x7c;
    *(uint8_t*)0x7fff001fefde = 0xbe;
    *(uint8_t*)0x7fff001fefdd = 0x27;
    *(uint8_t*)0x7fff001fefdc = 0xbd;
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0xf8;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v6970;

    // 0x1803e1d1e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x1803e1d23;

    // 0x1803e1d2b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x1803e1d30;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t310;
    *(uint8_t*)0x7fff001feff6 = t311;
    *(uint8_t*)0x7fff001feff5 = t312;
    *(uint8_t*)0x7fff001feff4 = t313;
    *(uint8_t*)0x7fff001feff3 = t314;
    *(uint8_t*)0x7fff001feff2 = t315;
    *(uint8_t*)0x7fff001feff1 = t316;
    *(uint64_t*)0x7fff001feff0 = v7257;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t317;
    *(uint8_t*)0x7fff001fefee = t318;
    *(uint8_t*)0x7fff001fefed = t319;
    *(uint8_t*)0x7fff001fefec = t320;
    *(uint8_t*)0x7fff001fefeb = t321;
    *(uint8_t*)0x7fff001fefea = t322;
    *(uint8_t*)0x7fff001fefe9 = t323;
    *(uint64_t*)0x7fff001fefe8 = v7215;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t324;
    *(uint8_t*)0x7fff001fefe6 = t325;
    *(uint8_t*)0x7fff001fefe5 = t326;
    *(uint8_t*)0x7fff001fefe4 = t327;
    *(uint8_t*)0x7fff001fefe3 = t328;
    *(uint8_t*)0x7fff001fefe2 = t329;
    *(uint8_t*)0x7fff001fefe1 = t330;
    *(uint64_t*)0x7fff001fefe0 = v7249;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7243;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t331;
```
