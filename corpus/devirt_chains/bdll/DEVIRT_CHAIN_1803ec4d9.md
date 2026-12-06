# Devirtualized pseudocode — chain bdll_1803ec4d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec4d9` |
| seed | `0x611283410bbcb74c` |
| insns_emulated | `961` |
| expected_insns | `869` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 1193 |
| stmts after lifting | 2042 |
| constant-only writes before fold | 1309 |
| constant-only writes after fold  | 1309 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xd01e8fd9ceeeeba3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2818)
    t2 = (v3098 + v3167)
    t3 = (v3100 + v3167)
    t4 = (v3102 + v3226)
    t5 = (v3460 - v3462)
    t6 = (v4048 - v4050)
    t7 = (v4052 - v4079)
    t8 = (v4094 + v4086)
    t9 = (v4130 - v4106)
   t10 = (v4146 + v4138)
   t11 = (v4096 - v4106)
   t12 = (v4079 + v4050)
   t13 = (v4164 + v4106)
   t14 = (v4156 - v4180)
   t15 = (v4172 + v4180)
   t16 = (v5601 ^ v5597)
   t17 = (v5603 * v5597)
   t18 = (v5614 >> 0x3c)
   t19 = (v5623 >> 0x20)
   t20 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t21 = (v5632 ^ v5610)
   t22 = (v5649 * v5597)
   t23 = (v5662 ^ v5660)
   t24 = (v5664 * v5660)
   t25 = (v5675 >> 0x3c)
   t26 = (v5684 >> 0x20)
   t27 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
   t28 = (v5693 ^ v5671)
   t29 = (v5700 * v5660)
   t30 = (v5656 ^ v5707)
   t31 = (v5720 ^ v5718)
   t32 = (v5722 * v5718)
   t33 = (v5733 >> 0x3c)
   t34 = (v5742 >> 0x20)
   t35 = (v5744 >> (zext<64>(extract<7:0>(v5735)) & 0x3f))
   t36 = (v5758 ^ v5711)
   t37 = (v5751 ^ v5729)
   t38 = (v5767 * v5718)
   t39 = (v5774 ^ v5707)
   t40 = (v5785 ^ v5778)
   t41 = (v5787 | v5760)
   t42 = (v5803 ^ v5801)
   t43 = (v5805 * v5801)
   t44 = (v5816 >> 0x3c)
   t45 = (v5825 >> 0x20)
   t46 = (v5827 >> (zext<64>(extract<7:0>(v5818)) & 0x3f))
   t47 = (v5834 ^ v5812)
   t48 = (v5841 * v5801)
   t49 = (v5848 ^ v5707)
   t50 = (v5859 ^ v5852)
   t51 = (v5861 | v5794)
   t52 = concat(0x0, ((v5934 == 1) ? 0x1 : 0x0))
   t53 = (v5599 ^ v5951)
   t54 = (v5953 * v5951)
   t55 = (v5964 >> 0x3c)
   t56 = (v5973 >> 0x20)
   t57 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
   t58 = (v5982 ^ v5960)
   t59 = (v5989 * v5951)
   t60 = (v5996 ^ v5707)
   t61 = (v6000 - v5189)
   t62 = (v6007 - v5595)
   t63 = (v6039 + v6031)
   t64 = -(v6115)
   t65 = concat(extract<63:8>(v5707), 0x1)
   t66 = concat(extract<63:8>(v5707), 0x0)
   t67 = (v6408 + v6115)
   t68 = (v6420 - v6412)
   t69 = (v6434 - v6412)
   t70 = (v6508 - v2805)
   t71 = (v6539 - v6535)
   t72 = (v6533 - v6535)
   t73 = (v6535 + v6500)
   t74 = (v6682 - v6668)
   t75 = (v6684 - v6708)
   t76 = (v6781 - v6617)
   t77 = (v6783 - v6610)
   t78 = (v6801 + v6799)
   t79 = (v6623 + v6818)
   t80 = (v6841 + v2805)
   t81 = (v6860 - v6843)
   t82 = (v6853 - v6843)
   t83 = (v6898 + v6890)
   t84 = (v6931 + v2818)
   t85 = (v6941 + v6500)
   t86 = (v7339 * v7337)
   t87 = (v7345 >> 0x20)
   t88 = (v7354 >> 0x3c)
   t89 = (v7347 >> (zext<64>(extract<7:0>(v7356)) & 0x3f))
   t90 = (v7363 ^ v7341)
   t91 = (v7370 * v7337)
   t92 = (v7377 ^ v7335)
   t93 = (v7388 * v7381)
   t94 = (v7394 ^ v7390)
   t95 = (v7381 * v7411)
   t96 = (v7417 ^ v7413)
   t97 = (v7436 * v7333)
   t98 = extract<127:64>((zext<?>(v7436) * 0x85555863))
   t99 = extract<63:0>(bvudiv(concat(v7439, v7438), zext<?>(v7225)))
  t100 = extract<63:0>(bvurem(concat(v7439, v7438), zext<?>(v7225)))
  t101 = extract<63:56>(v2059)
  t102 = extract<55:48>(v2059)
  t103 = extract<47:40>(v2059)
  t104 = extract<39:32>(v2059)
  t105 = extract<31:24>(v2059)
  t106 = extract<23:16>(v2059)
  t107 = extract<15:8>(v2059)
  t108 = extract<63:56>(v2050)
  t109 = extract<55:48>(v2050)
  t110 = extract<47:40>(v2050)
  t111 = extract<39:32>(v2050)
  t112 = extract<31:24>(v2050)
  t113 = extract<23:16>(v2050)
  t114 = extract<15:8>(v2050)
  t115 = extract<63:56>(v2056)
  t116 = extract<55:48>(v2056)
  t117 = extract<47:40>(v2056)
  t118 = extract<39:32>(v2056)
  t119 = extract<31:24>(v2056)
  t120 = extract<23:16>(v2056)
  t121 = extract<15:8>(v2056)
  t122 = extract<63:56>(v2048)
  t123 = extract<55:48>(v2048)
  t124 = extract<47:40>(v2048)
  t125 = extract<39:32>(v2048)
  t126 = extract<31:24>(v2048)
  t127 = extract<23:16>(v2048)
  t128 = extract<15:8>(v2048)
  t129 = extract<63:56>(v2049)
  t130 = extract<55:48>(v2049)
  t131 = extract<47:40>(v2049)
  t132 = extract<39:32>(v2049)
  t133 = extract<31:24>(v2049)
  t134 = extract<23:16>(v2049)
  t135 = extract<15:8>(v2049)
  t136 = extract<63:56>(v2055)
  t137 = extract<55:48>(v2055)
  t138 = extract<47:40>(v2055)
  t139 = extract<39:32>(v2055)
  t140 = extract<31:24>(v2055)
  t141 = extract<23:16>(v2055)
  t142 = extract<15:8>(v2055)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2051)
  t151 = extract<55:48>(v2051)
  t152 = extract<47:40>(v2051)
  t153 = extract<39:32>(v2051)
  t154 = extract<31:24>(v2051)
  t155 = extract<23:16>(v2051)
  t156 = extract<15:8>(v2051)
  t157 = extract<63:56>(v2247)
  t158 = extract<55:48>(v2247)
  t159 = extract<47:40>(v2247)
  t160 = extract<39:32>(v2247)
  t161 = extract<31:24>(v2247)
  t162 = extract<23:16>(v2247)
  t163 = extract<15:8>(v2247)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2057)
  t179 = extract<55:48>(v2057)
  t180 = extract<47:40>(v2057)
  t181 = extract<39:32>(v2057)
  t182 = extract<31:24>(v2057)
  t183 = extract<23:16>(v2057)
  t184 = extract<15:8>(v2057)
  t185 = extract<63:56>(v2805)
  t186 = extract<55:48>(v2805)
  t187 = extract<47:40>(v2805)
  t188 = extract<39:32>(v2805)
  t189 = extract<31:24>(v2805)
  t190 = extract<23:16>(v2805)
  t191 = extract<15:8>(v2805)
  t192 = extract<63:56>(v2818)
  t193 = extract<55:48>(v2818)
  t194 = extract<47:40>(v2818)
  t195 = extract<39:32>(v2818)
  t196 = extract<31:24>(v2818)
  t197 = extract<23:16>(v2818)
  t198 = extract<15:8>(v2818)
  t199 = extract<63:56>(v2959)
  t200 = extract<55:48>(v2959)
  t201 = extract<47:40>(v2959)
  t202 = extract<39:32>(v2959)
  t203 = extract<31:24>(v2959)
  t204 = extract<23:16>(v2959)
  t205 = extract<15:8>(v2959)
  t206 = extract<63:56>(v3007)
  t207 = extract<55:48>(v3007)
  t208 = extract<47:40>(v3007)
  t209 = extract<39:32>(v3007)
  t210 = extract<31:24>(v3007)
  t211 = extract<23:16>(v3007)
  t212 = extract<15:8>(v3007)
  t213 = extract<63:56>(v3020)
  t214 = extract<55:48>(v3020)
  t215 = extract<47:40>(v3020)
  t216 = extract<39:32>(v3020)
  t217 = extract<31:24>(v3020)
  t218 = extract<23:16>(v3020)
  t219 = extract<15:8>(v3020)
  t220 = extract<63:56>(v3046)
  t221 = extract<55:48>(v3046)
  t222 = extract<47:40>(v3046)
  t223 = extract<39:32>(v3046)
  t224 = extract<31:24>(v3046)
  t225 = extract<23:16>(v3046)
  t226 = extract<15:8>(v3046)
  t227 = extract<63:56>(v3059)
  t228 = extract<55:48>(v3059)
  t229 = extract<47:40>(v3059)
  t230 = extract<39:32>(v3059)
  t231 = extract<31:24>(v3059)
  t232 = extract<23:16>(v3059)
  t233 = extract<15:8>(v3059)
  t234 = extract<63:56>(v3085)
  t235 = extract<55:48>(v3085)
  t236 = extract<47:40>(v3085)
  t237 = extract<39:32>(v3085)
  t238 = extract<31:24>(v3085)
  t239 = extract<23:16>(v3085)
  t240 = extract<15:8>(v3085)
  t241 = extract<63:56>(v3186)
  t242 = extract<55:48>(v3186)
  t243 = extract<47:40>(v3186)
  t244 = extract<39:32>(v3186)
  t245 = extract<31:24>(v3186)
  t246 = extract<23:16>(v3186)
  t247 = extract<15:8>(v3186)
  t248 = extract<63:56>(v3205)
  t249 = extract<55:48>(v3205)
  t250 = extract<47:40>(v3205)
  t251 = extract<39:32>(v3205)
  t252 = extract<31:24>(v3205)
  t253 = extract<23:16>(v3205)
  t254 = extract<15:8>(v3205)
  t255 = extract<63:56>(v3245)
  t256 = extract<55:48>(v3245)
  t257 = extract<47:40>(v3245)
  t258 = extract<39:32>(v3245)
  t259 = extract<31:24>(v3245)
  t260 = extract<23:16>(v3245)
  t261 = extract<15:8>(v3245)
  t262 = extract<63:56>(v4204)
  t263 = extract<55:48>(v4204)
  t264 = extract<47:40>(v4204)
  t265 = extract<39:32>(v4204)
  t266 = extract<31:24>(v4204)
  t267 = extract<23:16>(v4204)
  t268 = extract<15:8>(v4204)
  t269 = extract<63:56>(v6464)
  t270 = extract<55:48>(v6464)
  t271 = extract<47:40>(v6464)
  t272 = extract<39:32>(v6464)
  t273 = extract<31:24>(v6464)
  t274 = extract<23:16>(v6464)
  t275 = extract<15:8>(v6464)
  t276 = extract<63:56>(v6518)
  t277 = extract<55:48>(v6518)
  t278 = extract<47:40>(v6518)
  t279 = extract<39:32>(v6518)
  t280 = extract<31:24>(v6518)
  t281 = extract<23:16>(v6518)
  t282 = extract<15:8>(v6518)
  t283 = extract<63:56>(v6589)
  t284 = extract<55:48>(v6589)
  t285 = extract<47:40>(v6589)
  t286 = extract<39:32>(v6589)
  t287 = extract<31:24>(v6589)
  t288 = extract<23:16>(v6589)
  t289 = extract<15:8>(v6589)
  t290 = extract<63:56>(v6822)
  t291 = extract<55:48>(v6822)
  t292 = extract<47:40>(v6822)
  t293 = extract<39:32>(v6822)
  t294 = extract<31:24>(v6822)
  t295 = extract<23:16>(v6822)
  t296 = extract<15:8>(v6822)
  t297 = extract<63:56>(v6912)
  t298 = extract<55:48>(v6912)
  t299 = extract<47:40>(v6912)
  t300 = extract<39:32>(v6912)
  t301 = extract<31:24>(v6912)
  t302 = extract<23:16>(v6912)
  t303 = extract<15:8>(v6912)
  t304 = extract<63:56>(v6945)
  t305 = extract<55:48>(v6945)
  t306 = extract<47:40>(v6945)
  t307 = extract<39:32>(v6945)
  t308 = extract<31:24>(v6945)
  t309 = extract<23:16>(v6945)
  t310 = extract<15:8>(v6945)
  t311 = extract<63:56>(v7261)
  t312 = extract<55:48>(v7261)
  t313 = extract<47:40>(v7261)
  t314 = extract<39:32>(v7261)
  t315 = extract<31:24>(v7261)
  t316 = extract<23:16>(v7261)
  t317 = extract<15:8>(v7261)
  t318 = extract<63:56>(v7219)
  t319 = extract<55:48>(v7219)
  t320 = extract<47:40>(v7219)
  t321 = extract<39:32>(v7219)
  t322 = extract<31:24>(v7219)
  t323 = extract<23:16>(v7219)
  t324 = extract<15:8>(v7219)
  t325 = extract<63:56>(v7253)
  t326 = extract<55:48>(v7253)
  t327 = extract<47:40>(v7253)
  t328 = extract<39:32>(v7253)
  t329 = extract<31:24>(v7253)
  t330 = extract<23:16>(v7253)
  t331 = extract<15:8>(v7253)
  t332 = (v7247 & v7396)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813b810e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814b5c88: mov rbp, rsp
    rbp = v2770;

    // 0x1814b5c92: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814b5c9d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1814b5ca9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1814b5cb1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1814b5cbd: sub rax, rdx
    rax = t1;

    // 0x1814b5d03: mov r10, r8
    r10 = v2904;

    // 0x1814b5d2f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814b5d46: or rcx, rsi
    rcx = v2860;

    // 0x1814b5d51: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1814b5d56: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1814b5d65: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1814b5d71: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1814b5d80: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1814b5d8f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814b5d9e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1814b5daa: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1814b5db6: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x1814b5dbe: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1814b5dc3: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1814b5dd9: mov rdx, r14
    rdx = v3104;

    // 0x1814b5e00: mov r13, r9
    r13 = v2820;

    // 0x1814b5e21: add r10, rcx
    r10 = t2;

    // 0x1814b5e2b: add r8, rcx
    r8 = t3;

    // 0x1814b5e49: add rsi, rcx
    rsi = t4;

    // 0x1814b5e53: mov rcx, r14
    rcx = v3104;

    // 0x1814b5e64: or rcx, rdi
    rcx = v3119;

    // 0x1814b5e91: mov r8, r11
    r8 = v3005;

    // 0x1814b5ea4: mov r10, qword ptr [rbp - 0x30]
    r10 = v2936;

    // 0x1814b5ea8: imul r9, r10
    r9 = v3331;

    // 0x1814b5eb3: mov rdx, rax
    rdx = v3373;

    // 0x1814b5eb9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2983;

    // 0x1814b5efc: imul rdi, r10
    rdi = v3430;

    // 0x1814b5f03: mov rcx, rax
    rcx = v3373;

    // 0x1814b5f06: mov r11, qword ptr [rbp - 0x88]
    r11 = v3007;

    // 0x1814b5f0d: sub rcx, r11
    rcx = t5;

    // 0x1814b5f25: mov rdi, rax
    rdi = v3373;

    // 0x1814b5f3b: mov rdi, rdx
    rdi = v3516;

    // 0x1814b5f3e: mov r15, qword ptr [rbp - 0x20]
    r15 = v2904;

    // 0x1814b5f42: imul rdi, r15
    rdi = v3524;

    // 0x1814b5f73: imul r11, r10
    r11 = v3559;

    // 0x1814b5f7d: mov r11, qword ptr [rbp - 0x38]
    r11 = v2860;

    // 0x1814b5f85: add rcx, rdx
    rcx = v3614;

    // 0x1814b5fb3: mov rdx, rsi
    rdx = v3666;

    // 0x1814b5fb6: imul rdx, r10
    rdx = v3685;

    // 0x1814b6009: imul r9, r15
    r9 = v3761;

    // 0x1814b602d: imul rdx, r10
    rdx = v3800;

    // 0x1814b6031: mov rbx, r10
    rbx = v3359;

    // 0x1814b605a: mov r10, r11
    r10 = v3622;

    // 0x1814b6061: add r9, rdi
    r9 = v3857;

    // 0x1814b6071: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3072;

    // 0x1814b60bd: mov rdx, rsi
    rdx = v3900;

    // 0x1814b60c7: mov r11, rsi
    r11 = v3900;

    // 0x1814b60ca: imul r11, r15
    r11 = v3980;

    // 0x1814b60ce: mov rcx, rdi
    rcx = v3927;

    // 0x1814b60d4: imul rcx, rbx
    rcx = v3988;

    // 0x1814b60d8: mov rax, rbx
    rax = v3812;

    // 0x1814b60e4: add r11, rcx
    r11 = v3996;

    // 0x1814b60eb: add r11, rdx
    r11 = v4026;

    // 0x1814b60f2: mov rdx, rsi
    rdx = v4046;

    // 0x1814b60f5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3085;

    // 0x1814b60f9: sub rdx, rbx
    rdx = t6;

    // 0x1814b60fc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2983;

    // 0x1814b6115: sub rdx, r8
    rdx = t7;

    // 0x1814b6122: add rcx, rdx
    rcx = t8;

    // 0x1814b6125: mov rdx, rcx
    rdx = v4096;

    // 0x1814b6128: imul rdx, r15
    rdx = v4104;

    // 0x1814b6143: sub rdi, rdx
    rdi = t9;

    // 0x1814b6150: add r15, rdi
    r15 = t10;

    // 0x1814b6153: sub rcx, rdx
    rcx = t11;

    // 0x1814b6156: add r8, rbx
    r8 = t12;

    // 0x1814b6159: add r8, rdx
    r8 = t13;

    // 0x1814b615c: imul r15, rax
    r15 = v4148;

    // 0x1814b6160: sub rcx, r15
    rcx = t14;

    // 0x1814b6163: add r8, r15
    r8 = t15;

    // 0x1814b616a: add r8, rcx
    r8 = v4192;

    // 0x1814b617e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3339;

    // 0x1814b6195: mov rsi, rax
    rsi = v4252;

    // 0x1814b61a2: mov rdi, r14
    rdi = v3104;

    // 0x1814b61a5: xor rdi, rdx
    rdi = v4262;

    // 0x1814b61ac: mov rcx, rdi
    rcx = v4273;

    // 0x1814b61b3: mov rax, rdi
    rax = v4273;

    // 0x1814b61d1: mov r12, r14
    r12 = v3104;

    // 0x1814b61d4: xor r12, r15
    r12 = v4309;

    // 0x1814b61db: mov rcx, r12
    rcx = v4331;

    // 0x1814b61e2: mov rdi, r12
    rdi = v4331;

    // 0x1814b6201: mov r15, r14
    r15 = v3104;

    // 0x1814b6204: xor r15, rdx
    r15 = v4375;

    // 0x1814b620b: mov rcx, r15
    rcx = v4386;

    // 0x1814b6212: mov r12, r15
    r12 = v4386;

    // 0x1814b623d: mov r12, r14
    r12 = v3104;

    // 0x1814b6240: xor r12, rdx
    r12 = v4442;

    // 0x1814b6247: mov rcx, r12
    rcx = v4453;

    // 0x1814b624e: mov r13, r12
    r13 = v4453;

    // 0x1814b62a2: xor r14, r15
    r14 = v4568;

    // 0x1814b62a9: mov rcx, r14
    rcx = v4577;

    // 0x1814b62b0: mov r13, r14
    r13 = v4577;

    // 0x1814b62e4: mov rsi, rcx
    rsi = v4654;

    // 0x1814b62f1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3072;

    // 0x1814b62f5: mov rdi, rbx
    rdi = v4660;

    // 0x1814b62f8: xor rdi, r13
    rdi = v4658;

    // 0x1814b62ff: mov rcx, rdi
    rcx = v4671;

    // 0x1814b6306: mov rax, rdi
    rax = v4671;

    // 0x1814b6310: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4062;

    // 0x1814b6314: mov r8, qword ptr [rbp - 0x28]
    r8 = v3085;

    // 0x1814b6318: mov r10, qword ptr [rcx + r8]
    r10 = v3452;

    // 0x1814b631f: mov r8, rsi
    r8 = v4706;

    // 0x1814b6333: mov r9, rbx
    r9 = v4660;

    // 0x1814b6336: xor r9, rdi
    r9 = v4733;

    // 0x1814b633d: mov rcx, r9
    rcx = v4744;

    // 0x1814b6344: mov rsi, r9
    rsi = v4744;

    // 0x1814b6366: mov r9, rbx
    r9 = v4660;

    // 0x1814b6369: xor r9, rdi
    r9 = v4795;

    // 0x1814b6370: mov rcx, r9
    rcx = v4806;

    // 0x1814b6377: mov r11, r9
    r11 = v4806;

    // 0x1814b638e: mov r15, rcx
    r15 = v4837;

    // 0x1814b63b4: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3144;

    // 0x1814b63be: mov r8, qword ptr [rbp - 0x20]
    r8 = v2904;

    // 0x1814b63d3: sub rsi, rdx
    rsi = v4923;

    // 0x1814b63d6: imul rsi, rcx
    rsi = v4925;

    // 0x1814b63da: mov rcx, r15
    rcx = v4844;

    // 0x1814b63ee: mov r11, rbx
    r11 = v4660;

    // 0x1814b63f1: xor r11, r9
    r11 = v4948;

    // 0x1814b63f8: mov rcx, r11
    rcx = v4959;

    // 0x1814b63ff: mov r15, r11
    r15 = v4959;

    // 0x1814b6406: shr r15, cl
    r15 = v4974;

    // 0x1814b6410: mov rcx, r8
    rcx = v4903;

    // 0x1814b6438: mov r8, rdi
    r8 = v5041;

    // 0x1814b6449: mov r11, rbx
    r11 = v4660;

    // 0x1814b644c: xor r11, rdi
    r11 = v5061;

    // 0x1814b6453: mov rcx, r11
    rcx = v5072;

    // 0x1814b645a: mov r9, r11
    r9 = v5072;

    // 0x1814b646e: add rsi, rdx
    rsi = v4933;

    // 0x1814b648f: mov r8, r10
    r8 = v4704;

    // 0x1814b6499: mov rcx, r8
    rcx = v5160;

    // 0x1814b64a0: mov rdx, r8
    rdx = v5160;

    // 0x1814b64aa: add r11, rsi
    r11 = v5119;

    // 0x1814b64be: mov r8, r10
    r8 = v4704;

    // 0x1814b64c8: mov rcx, r8
    rcx = v5219;

    // 0x1814b64cf: mov rsi, r8
    rsi = v5219;

    // 0x1814b64f0: mov rdx, r10
    rdx = v4704;

    // 0x1814b64fa: mov rcx, rdx
    rcx = v5284;

    // 0x1814b6501: mov r8, rdx
    r8 = v5284;

    // 0x1814b6525: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2936;

    // 0x1814b6544: imul rdx, rax
    rdx = v5353;

    // 0x1814b6559: mov r9, r10
    r9 = v4704;

    // 0x1814b655c: mov r15, r10
    r15 = v4704;

    // 0x1814b656a: mov rcx, r9
    rcx = v5411;

    // 0x1814b6571: mov r10, r9
    r10 = v5411;

    // 0x1814b659a: mov r10, rax
    r10 = v5482;

    // 0x1814b65a7: mov r9, r15
    r9 = v5391;

    // 0x1814b65b1: mov rcx, r9
    rcx = v5497;

    // 0x1814b65b8: mov rax, r9
    rax = v5497;

    // 0x1814b65c9: mov r13, r10
    r13 = v5528;

    // 0x1814b65de: mov r8, rax
    r8 = v5559;

    // 0x1814b65e7: mov r10, rdx
    r10 = v5374;

    // 0x1814b65f4: mov r15, qword ptr [rbp - 0x78]
    r15 = v3020;

    // 0x1814b65f8: mov rbx, r15
    rbx = v5599;

    // 0x1814b65fb: xor rbx, r9
    rbx = t16;

    // 0x1814b65fe: imul rbx, r9
    rbx = t17;

    // 0x1814b6602: mov rcx, rbx
    rcx = v5610;

    // 0x1814b6605: shr rcx, 0x3c
    rcx = t18;

    // 0x1814b6609: mov rdi, rbx
    rdi = v5610;

    // 0x1814b660c: shr rdi, 0x20
    rdi = t19;

    // 0x1814b6610: shr rdi, cl
    rdi = t20;

    // 0x1814b6620: xor rdi, rbx
    rdi = t21;

    // 0x1814b6623: imul rdi, r9
    rdi = t22;

    // 0x1814b6631: mov rbx, r15
    rbx = v5599;

    // 0x1814b6634: xor rbx, r8
    rbx = t23;

    // 0x1814b6637: imul rbx, r8
    rbx = t24;

    // 0x1814b663b: mov rcx, rbx
    rcx = v5671;

    // 0x1814b663e: shr rcx, 0x3c
    rcx = t25;

    // 0x1814b6642: mov r9, rbx
    r9 = v5671;

    // 0x1814b6645: shr r9, 0x20
    r9 = t26;

    // 0x1814b6649: shr r9, cl
    r9 = t27;

    // 0x1814b664c: xor r9, rbx
    r9 = t28;

    // 0x1814b664f: imul r9, r8
    r9 = t29;

    // 0x1814b6653: xor rdi, r9
    rdi = t30;

    // 0x1814b6660: mov rbx, r15
    rbx = v5599;

    // 0x1814b6663: xor rbx, r8
    rbx = t31;

    // 0x1814b6666: imul rbx, r8
    rbx = t32;

    // 0x1814b666a: mov rcx, rbx
    rcx = v5729;

    // 0x1814b666d: shr rcx, 0x3c
    rcx = t33;

    // 0x1814b6671: mov r12, rbx
    r12 = v5729;

    // 0x1814b6674: shr r12, 0x20
    r12 = t34;

    // 0x1814b6678: shr r12, cl
    r12 = t35;

    // 0x1814b6685: xor rcx, rdi
    rcx = t36;

    // 0x1814b6688: xor r12, rbx
    r12 = t37;

    // 0x1814b668b: imul r12, r8
    r12 = t38;

    // 0x1814b668f: xor r12, r9
    r12 = t39;

    // 0x1814b669c: xor rdi, r12
    rdi = t40;

    // 0x1814b669f: or rdi, rcx
    rdi = t41;

    // 0x1814b66ac: mov rbx, r15
    rbx = v5599;

    // 0x1814b66af: xor rbx, r8
    rbx = t42;

    // 0x1814b66b2: imul rbx, r8
    rbx = t43;

    // 0x1814b66b6: mov rcx, rbx
    rcx = v5812;

    // 0x1814b66b9: shr rcx, 0x3c
    rcx = t44;

    // 0x1814b66bd: mov r12, rbx
    r12 = v5812;

    // 0x1814b66c0: shr r12, 0x20
    r12 = t45;

    // 0x1814b66c4: shr r12, cl
    r12 = t46;

    // 0x1814b66c7: xor r12, rbx
    r12 = t47;

    // 0x1814b66ca: imul r12, r8
    r12 = t48;

    // 0x1814b66ce: xor r12, r9
    r12 = t49;

    // 0x1814b66db: xor rcx, r12
    rcx = t50;

    // 0x1814b66e2: mov rax, qword ptr [rbp - 0x38]
    rax = v2860;

    // 0x1814b66e8: mov rdx, r14
    rdx = v4899;

    // 0x1814b66ed: lea r12, [r10 + rsi]
    r12 = v5595;

    // 0x1814b6712: or rcx, rdi
    rcx = t51;

    // 0x1814b671f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4204;

    // 0x1814b6727: sete bl
    rbx = t52;

    // 0x1814b6736: xor r15, r8
    r15 = t53;

    // 0x1814b6739: imul r15, r8
    r15 = t54;

    // 0x1814b673d: mov rcx, r15
    rcx = v5960;

    // 0x1814b6740: shr rcx, 0x3c
    rcx = t55;

    // 0x1814b6744: mov r14, r15
    r14 = v5960;

    // 0x1814b6747: shr r14, 0x20
    r14 = t56;

    // 0x1814b674b: shr r14, cl
    r14 = t57;

    // 0x1814b674e: xor r14, r15
    r14 = t58;

    // 0x1814b6751: imul r14, r8
    r14 = t59;

    // 0x1814b6755: xor r14, r9
    r14 = t60;

    // 0x1814b6758: sub r14, r11
    r14 = t61;

    // 0x1814b675b: sub r14, r10
    r14 = t62;

    // 0x1814b675e: sub r14, rsi
    r14 = v6015;

    // 0x1814b6761: sub r14, r13
    r14 = v6023;

    // 0x1814b676e: add rax, r14
    rax = t63;

    // 0x1814b6778: add r12, r13
    r12 = v6049;

    // 0x1814b678c: add rcx, rax
    rcx = v6067;

    // 0x1814b678f: mov r11, rcx
    r11 = v6079;

    // 0x1814b6799: mov rax, qword ptr [rbp - 0x40]
    rax = v5017;

    // 0x1814b67a4: mov r15, rdx
    r15 = v5876;

    // 0x1814b67aa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3059;

    // 0x1814b67b1: sub rdi, rdx
    rdi = t64;

    // 0x1814b67c2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4509;

    // 0x1814b67cd: setne r9b
    r9 = t65;

    // 0x1814b67ea: add rsi, rax
    rsi = v6166;

    // 0x1814b67ed: imul rsi, qword ptr [rbp - 0x70]
    rsi = v6168;

    // 0x1814b680f: sub rax, rsi
    rax = v6191;

    // 0x1814b681f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5361;

    // 0x1814b6826: imul r8, r13
    r8 = v6234;

    // 0x1814b683e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5528;

    // 0x1814b684a: sub rax, r8
    rax = v6259;

    // 0x1814b685a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5905;

    // 0x1814b686c: sub rax, r14
    rax = v6294;

    // 0x1814b6884: or rbx, r8
    rbx = v6312;

    // 0x1814b6887: or r9b, cl
    r9 = t65;

    // 0x1814b688a: and r9b, r12b
    r9 = t66;

    // 0x1814b688d: mov r12, rbx
    r12 = v6362;

    // 0x1814b6890: or r12, r13
    r12 = v6242;

    // 0x1814b6897: or r12, rax
    r12 = v6385;

    // 0x1814b689a: or rax, r13
    rax = v6242;

    // 0x1814b689d: imul rdi, rax
    rdi = v6117;

    // 0x1814b68a1: add rdi, rdx
    rdi = t67;

    // 0x1814b68a4: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2959;

    // 0x1814b68ab: sub rcx, rdi
    rcx = t68;

    // 0x1814b68b2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3020;

    // 0x1814b68b6: sub rdx, rdi
    rdx = t69;

    // 0x1814b68b9: add rdi, rcx
    rdi = v6412;

    // 0x1814b68bc: sub rdx, rcx
    rdx = v6436;

    // 0x1814b68c3: add rdx, rdi
    rdx = v6444;

    // 0x1814b68c6: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x1814b68d4: mov r11, r8
    r11 = v6472;

    // 0x1814b68e8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4704;

    // 0x1814b68ec: sub rcx, qword ptr [rbp - 0x90]
    rcx = t70;

    // 0x1814b68f3: imul rcx, rax
    rcx = v6510;

    // 0x1814b68fb: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3186;

    // 0x1814b6902: imul rax, rcx
    rax = v6533;

    // 0x1814b6906: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3205;

    // 0x1814b690d: sub rdx, rax
    rdx = t71;

    // 0x1814b6914: sub rcx, rax
    rcx = t72;

    // 0x1814b6917: sub rcx, rdx
    rcx = v6553;

    // 0x1814b691a: add rax, r14
    rax = t73;

    // 0x1814b691d: add rax, rdx
    rax = v6569;

    // 0x1814b6924: add rax, rcx
    rax = v6577;

    // 0x1814b6938: mov r10, qword ptr [rbp - 0x128]
    r10 = v3033;

    // 0x1814b6964: mov r9, qword ptr [rbp - 0x20]
    r9 = v5041;

    // 0x1814b6968: or r9, qword ptr [rbp - 0x70]
    r9 = v4905;

    // 0x1814b696c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6145;

    // 0x1814b6970: add rcx, qword ptr [rbp - 0x130]
    rcx = v3226;

    // 0x1814b6977: imul rax, r9
    rax = v6641;

    // 0x1814b697b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3666;

    // 0x1814b6985: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3245;

    // 0x1814b698c: sub rdx, rax
    rdx = t74;

    // 0x1814b6999: imul rsi, r13
    rsi = v6674;

    // 0x1814b699d: sub rdx, rsi
    rdx = t75;

    // 0x1814b69a6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5528;

    // 0x1814b69ae: sub rcx, rdx
    rcx = v6720;

    // 0x1814b69b1: add rax, rdx
    rax = v6728;

    // 0x1814b69b8: add rax, rcx
    rax = v6750;

    // 0x1814b69c2: mov rax, qword ptr [rbp - 0x88]
    rax = v3007;

    // 0x1814b69c9: sub rax, r10
    rax = t76;

    // 0x1814b69cc: sub rax, r8
    rax = t77;

    // 0x1814b69cf: mov rcx, rax
    rcx = v6791;

    // 0x1814b69dc: add rax, rcx
    rax = t78;

    // 0x1814b69df: or r12, rsi
    r12 = v6394;

    // 0x1814b69e2: imul rax, r12
    rax = v6803;

    // 0x1814b69e6: add rdi, rax
    rdi = t79;

    // 0x1814b69f0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6518;

    // 0x1814b69f4: add rdx, qword ptr [rbp - 0x90]
    rdx = t80;

    // 0x1814b6a08: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3046;

    // 0x1814b6a0f: sub rcx, rdx
    rcx = t81;

    // 0x1814b6a16: sub rax, rdx
    rax = t82;

    // 0x1814b6a19: add rdx, rcx
    rdx = v6843;

    // 0x1814b6a1c: sub rax, rcx
    rax = v6874;

    // 0x1814b6a29: add rcx, rax
    rcx = t83;

    // 0x1814b6a30: add rcx, rdx
    rcx = v6882;

    // 0x1814b6a3a: mov rax, qword ptr [rbp - 0x148]
    rax = v3167;

    // 0x1814b6a41: add rax, qword ptr [rbp - 0x150]
    rax = t84;

    // 0x1814b6a48: imul rax, r12
    rax = v6933;

    // 0x1814b6a4c: add rax, r14
    rax = t85;

    // 0x1814b6a56: mov rax, qword ptr [rbp - 0xe0]
    rax = v3900;

    // 0x1814b6a5d: imul r9, rax
    r9 = v6964;

    // 0x1814b6a61: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3927;

    // 0x1814b6a6b: imul rcx, r13
    rcx = v6972;

    // 0x1814b6a6f: or rbx, rsi
    rbx = v6736;

    // 0x1814b6a83: add r9, rcx
    r9 = v6980;

    // 0x1814b6a86: add r9, rax
    r9 = v7019;

    // 0x1814b6a90: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4524;

    // 0x1814b6a97: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5559;

    // 0x1814b6ab6: mov rdx, rcx
    rdx = v7072;

    // 0x1814b6ac6: add rcx, rax
    rcx = v7084;

    // 0x1814b6adf: add rax, qword ptr [rbp - 0x80]
    rax = v3339;

    // 0x1814b6ae7: add rax, qword ptr [rbp - 0x58]
    rax = v7125;

    // 0x1814b6aef: add rax, qword ptr [rbp - 0x48]
    rax = v7141;

    // 0x1814b6af3: add rax, qword ptr [rbp - 0xa0]
    rax = v7149;

    // 0x1814b6afa: add rax, qword ptr [rbp - 0x40]
    rax = v7157;

    // 0x1814b6b12: mov r12, r11
    r12 = v6496;

    // 0x1814b6b1c: pop rbp
    rbp = v2057;

    // 0x1803f4602: mov rsp, r12
    rsp = v7191;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6464;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6589;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6762;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6822;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6912;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6945;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v7027;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7235;

    // 0x18014a178: mov rax, rcx
    rax = v7233;

    // 0x18014a185: mov rsi, rcx
    rsi = v7233;

    // 0x18014a188: imul rsi, r11
    rsi = t86;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7341;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t87;

    // 0x18014a193: mov rcx, rsi
    rcx = v7341;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t88;

    // 0x18014a19a: shr rdx, cl
    rdx = t89;

    // 0x18014a19d: xor rdx, rsi
    rdx = t90;

    // 0x18014a1a0: imul rdx, r11
    rdx = t91;

    // 0x18014a1a4: xor rdx, rax
    rdx = t92;

    // 0x18014a1b1: imul rax, rdx
    rax = t93;

    // 0x18014a1bf: xor rcx, rax
    rcx = t94;

    // 0x18014a1d1: imul rdx, rax
    rdx = t95;

    // 0x18014a1df: xor rsi, rdx
    rsi = t96;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7396;

    // 0x18014a1ea: mov rax, r11
    rax = v7426;

    // 0x18014a1ed: mul r10
    rax = t97;
    rdx = t98;

    // 0x18014a1f0: div r8
    rax = t99;
    rdx = t100;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t101;
    *(uint8_t*)0x7fff001fee4e = t102;
    *(uint8_t*)0x7fff001fee4d = t103;
    *(uint8_t*)0x7fff001fee4c = t104;
    *(uint8_t*)0x7fff001fee4b = t105;
    *(uint8_t*)0x7fff001fee4a = t106;
    *(uint8_t*)0x7fff001fee49 = t107;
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
    *(uint8_t*)0x7fff001fee7f = t108;
    *(uint8_t*)0x7fff001fee7e = t109;
    *(uint8_t*)0x7fff001fee7d = t110;
    *(uint8_t*)0x7fff001fee7c = t111;
    *(uint8_t*)0x7fff001fee7b = t112;
    *(uint8_t*)0x7fff001fee7a = t113;
    *(uint8_t*)0x7fff001fee79 = t114;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t115;
    *(uint8_t*)0x7fff001fee26 = t116;
    *(uint8_t*)0x7fff001fee25 = t117;
    *(uint8_t*)0x7fff001fee24 = t118;
    *(uint8_t*)0x7fff001fee23 = t119;
    *(uint8_t*)0x7fff001fee22 = t120;
    *(uint8_t*)0x7fff001fee21 = t121;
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
    *(uint8_t*)0x7fff001feebf = t122;
    *(uint8_t*)0x7fff001feebe = t123;
    *(uint8_t*)0x7fff001feebd = t124;
    *(uint8_t*)0x7fff001feebc = t125;
    *(uint8_t*)0x7fff001feebb = t126;
    *(uint8_t*)0x7fff001feeba = t127;
    *(uint8_t*)0x7fff001feeb9 = t128;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t129;
    *(uint8_t*)0x7fff001feec6 = t130;
    *(uint8_t*)0x7fff001feec5 = t131;
    *(uint8_t*)0x7fff001feec4 = t132;
    *(uint8_t*)0x7fff001feec3 = t133;
    *(uint8_t*)0x7fff001feec2 = t134;
    *(uint8_t*)0x7fff001feec1 = t135;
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
    *(uint8_t*)0x7fff001feee7 = t136;
    *(uint8_t*)0x7fff001feee6 = t137;
    *(uint8_t*)0x7fff001feee5 = t138;
    *(uint8_t*)0x7fff001feee4 = t139;
    *(uint8_t*)0x7fff001feee3 = t140;
    *(uint8_t*)0x7fff001feee2 = t141;
    *(uint8_t*)0x7fff001feee1 = t142;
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
    *(uint8_t*)0x7fff001feeff = t143;
    *(uint8_t*)0x7fff001feefe = t144;
    *(uint8_t*)0x7fff001feefd = t145;
    *(uint8_t*)0x7fff001feefc = t146;
    *(uint8_t*)0x7fff001feefb = t147;
    *(uint8_t*)0x7fff001feefa = t148;
    *(uint8_t*)0x7fff001feef9 = t149;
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
    *(uint8_t*)0x7fff001fef0f = t150;
    *(uint8_t*)0x7fff001fef0e = t151;
    *(uint8_t*)0x7fff001fef0d = t152;
    *(uint8_t*)0x7fff001fef0c = t153;
    *(uint8_t*)0x7fff001fef0b = t154;
    *(uint8_t*)0x7fff001fef0a = t155;
    *(uint8_t*)0x7fff001fef09 = t156;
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
    *(uint8_t*)0x7fff001fef37 = t157;
    *(uint8_t*)0x7fff001fef36 = t158;
    *(uint8_t*)0x7fff001fef35 = t159;
    *(uint8_t*)0x7fff001fef34 = t160;
    *(uint8_t*)0x7fff001fef33 = t161;
    *(uint8_t*)0x7fff001fef32 = t162;
    *(uint8_t*)0x7fff001fef31 = t163;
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
    *(uint8_t*)0x7fff001fef67 = t164;
    *(uint8_t*)0x7fff001fef66 = t165;
    *(uint8_t*)0x7fff001fef65 = t166;
    *(uint8_t*)0x7fff001fef64 = t167;
    *(uint8_t*)0x7fff001fef63 = t168;
    *(uint8_t*)0x7fff001fef62 = t169;
    *(uint8_t*)0x7fff001fef61 = t170;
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
    *(uint8_t*)0x7fff001fef7f = t171;
    *(uint8_t*)0x7fff001fef7e = t172;
    *(uint8_t*)0x7fff001fef7d = t173;
    *(uint8_t*)0x7fff001fef7c = t174;
    *(uint8_t*)0x7fff001fef7b = t175;
    *(uint8_t*)0x7fff001fef7a = t176;
    *(uint8_t*)0x7fff001fef79 = t177;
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
    *(uint8_t*)0x7fff001fefbf = t178;
    *(uint8_t*)0x7fff001fefbe = t179;
    *(uint8_t*)0x7fff001fefbd = t180;
    *(uint8_t*)0x7fff001fefbc = t181;
    *(uint8_t*)0x7fff001fefbb = t182;
    *(uint8_t*)0x7fff001fefba = t183;
    *(uint8_t*)0x7fff001fefb9 = t184;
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

    // 0x1803ec4f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813b811f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813b8130: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814b5c87: push rbp
    *(uint8_t*)0x7fff001fee37 = t178;
    *(uint8_t*)0x7fff001fee36 = t179;
    *(uint8_t*)0x7fff001fee35 = t180;
    *(uint8_t*)0x7fff001fee34 = t181;
    *(uint8_t*)0x7fff001fee33 = t182;
    *(uint8_t*)0x7fff001fee32 = t183;
    *(uint8_t*)0x7fff001fee31 = t184;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814b5c96: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xd;
    *(uint8_t*)0x7fff001fed9e = 0x14;
    *(uint8_t*)0x7fff001fed9d = 0x72;
    *(uint8_t*)0x7fff001fed9c = 0xe4;
    *(uint8_t*)0x7fff001fed9b = 0x8d;
    *(uint8_t*)0x7fff001fed9a = 0x9b;
    *(uint8_t*)0x7fff001fed99 = 0x3;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1814b5ca2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t185;
    *(uint8_t*)0x7fff001feda6 = t186;
    *(uint8_t*)0x7fff001feda5 = t187;
    *(uint8_t*)0x7fff001feda4 = t188;
    *(uint8_t*)0x7fff001feda3 = t189;
    *(uint8_t*)0x7fff001feda2 = t190;
    *(uint8_t*)0x7fff001feda1 = t191;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1814b5cc0: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t192;
    *(uint8_t*)0x7fff001fece6 = t193;
    *(uint8_t*)0x7fff001fece5 = t194;
    *(uint8_t*)0x7fff001fece4 = t195;
    *(uint8_t*)0x7fff001fece3 = t196;
    *(uint8_t*)0x7fff001fece2 = t197;
    *(uint8_t*)0x7fff001fece1 = t198;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x1814b5cd3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd0905fd93c960564;

    // 0x1814b5cda: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2860;

    // 0x1814b5ce8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x778656bb6512390b;

    // 0x1814b5ceb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814b5cfc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x778656bb6512390c;

    // 0x1814b5d06: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x1814b5d17: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x41bc56dde985986;

    // 0x1814b5d1e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2936;

    // 0x1814b5d2c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x41bc56dde985985;

    // 0x1814b5d34: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t199;
    *(uint8_t*)0x7fff001fecf6 = t200;
    *(uint8_t*)0x7fff001fecf5 = t201;
    *(uint8_t*)0x7fff001fecf4 = t202;
    *(uint8_t*)0x7fff001fecf3 = t203;
    *(uint8_t*)0x7fff001fecf2 = t204;
    *(uint8_t*)0x7fff001fecf1 = t205;
    *(uint64_t*)0x7fff001fecf0 = v2959;

    // 0x1814b5d49: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2983;

    // 0x1814b5d5e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t206;
    *(uint8_t*)0x7fff001fedae = t207;
    *(uint8_t*)0x7fff001fedad = t208;
    *(uint8_t*)0x7fff001fedac = t209;
    *(uint8_t*)0x7fff001fedab = t210;
    *(uint8_t*)0x7fff001fedaa = t211;
    *(uint8_t*)0x7fff001feda9 = t212;
    *(uint64_t*)0x7fff001feda8 = v3007;

    // 0x1814b5d6d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t213;
    *(uint8_t*)0x7fff001fedbe = t214;
    *(uint8_t*)0x7fff001fedbd = t215;
    *(uint8_t*)0x7fff001fedbc = t216;
    *(uint8_t*)0x7fff001fedbb = t217;
    *(uint8_t*)0x7fff001fedba = t218;
    *(uint8_t*)0x7fff001fedb9 = t219;
    *(uint64_t*)0x7fff001fedb8 = v3020;

    // 0x1814b5d79: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v3033;

    // 0x1814b5d88: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t220;
    *(uint8_t*)0x7fff001fecde = t221;
    *(uint8_t*)0x7fff001fecdd = t222;
    *(uint8_t*)0x7fff001fecdc = t223;
    *(uint8_t*)0x7fff001fecdb = t224;
    *(uint8_t*)0x7fff001fecda = t225;
    *(uint8_t*)0x7fff001fecd9 = t226;
    *(uint64_t*)0x7fff001fecd8 = v3046;

    // 0x1814b5d97: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t227;
    *(uint8_t*)0x7fff001fed5e = t228;
    *(uint8_t*)0x7fff001fed5d = t229;
    *(uint8_t*)0x7fff001fed5c = t230;
    *(uint8_t*)0x7fff001fed5b = t231;
    *(uint8_t*)0x7fff001fed5a = t232;
    *(uint8_t*)0x7fff001fed59 = t233;
    *(uint64_t*)0x7fff001fed58 = v3059;

    // 0x1814b5da6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3072;

    // 0x1814b5db2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t234;
    *(uint8_t*)0x7fff001fee0e = t235;
    *(uint8_t*)0x7fff001fee0d = t236;
    *(uint8_t*)0x7fff001fee0c = t237;
    *(uint8_t*)0x7fff001fee0b = t238;
    *(uint8_t*)0x7fff001fee0a = t239;
    *(uint8_t*)0x7fff001fee09 = t240;
    *(uint64_t*)0x7fff001fee08 = v3085;

    // 0x1814b5e06: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xcc;
    *(uint8_t*)0x7fff001fed26 = 0x35;
    *(uint8_t*)0x7fff001fed25 = 0x7d;
    *(uint8_t*)0x7fff001fed24 = 0x2a;
    *(uint8_t*)0x7fff001fed23 = 0xfd;
    *(uint8_t*)0x7fff001fed22 = 0xd6;
    *(uint8_t*)0x7fff001fed21 = 0x7b;
    *(uint64_t*)0x7fff001fed20 = v3146;

    // 0x1814b5e1a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x28;
    *(uint8_t*)0x7fff001fecee = 0x95;
    *(uint8_t*)0x7fff001feced = 0xa6;
    *(uint8_t*)0x7fff001fecec = 0x59;
    *(uint8_t*)0x7fff001feceb = 0x9b;
    *(uint8_t*)0x7fff001fecea = 0x1d;
    *(uint8_t*)0x7fff001fece9 = 0x8;
    *(uint64_t*)0x7fff001fece8 = v3167;

    // 0x1814b5e24: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t241;
    *(uint8_t*)0x7fff001fed1e = t242;
    *(uint8_t*)0x7fff001fed1d = t243;
    *(uint8_t*)0x7fff001fed1c = t244;
    *(uint8_t*)0x7fff001fed1b = t245;
    *(uint8_t*)0x7fff001fed1a = t246;
    *(uint8_t*)0x7fff001fed19 = t247;
    *(uint64_t*)0x7fff001fed18 = v3186;

    // 0x1814b5e2e: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t248;
    *(uint8_t*)0x7fff001fed16 = t249;
    *(uint8_t*)0x7fff001fed15 = t250;
    *(uint8_t*)0x7fff001fed14 = t251;
    *(uint8_t*)0x7fff001fed13 = t252;
    *(uint8_t*)0x7fff001fed12 = t253;
    *(uint8_t*)0x7fff001fed11 = t254;
    *(uint64_t*)0x7fff001fed10 = v3205;

    // 0x1814b5e42: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x57;
    *(uint8_t*)0x7fff001fed06 = 0x78;
    *(uint8_t*)0x7fff001fed05 = 0xe0;
    *(uint8_t*)0x7fff001fed04 = 0xda;
    *(uint8_t*)0x7fff001fed03 = 0xe;
    *(uint8_t*)0x7fff001fed02 = 0x4a;
    *(uint8_t*)0x7fff001fed01 = 0x80;
    *(uint64_t*)0x7fff001fed00 = v3226;

    // 0x1814b5e4c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t255;
    *(uint8_t*)0x7fff001fecfe = t256;
    *(uint8_t*)0x7fff001fecfd = t257;
    *(uint8_t*)0x7fff001fecfc = t258;
    *(uint8_t*)0x7fff001fecfb = t259;
    *(uint8_t*)0x7fff001fecfa = t260;
    *(uint8_t*)0x7fff001fecf9 = t261;
    *(uint64_t*)0x7fff001fecf8 = v3245;

    // 0x1814b5e5a: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3119;

    // 0x1814b5ec1: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3365;

    // 0x1814b5f14: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7 = 0x5c;
    *(uint8_t*)0x6 = 0x75;
    *(uint8_t*)0x5 = 0x16;
    *(uint8_t*)0x4 = 0x63;
    *(uint8_t*)0x3 = 0x33;
    *(uint8_t*)0x2 = 0xf8;
    *(uint8_t*)0x1 = 0x5c;
    *(uint64_t*)0x0 = v3452;

    // 0x1814b5f6c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3339;

    // 0x1814b5f95: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x7d;
    *(uint8_t*)0x7fff001fed3e = 0x97;
    *(uint8_t*)0x7fff001fed3d = 0xb8;
    *(uint8_t*)0x7fff001fed3c = 0x59;
    *(uint8_t*)0x7fff001fed3b = 0xfa;
    *(uint8_t*)0x7fff001fed3a = 0xba;
    *(uint8_t*)0x7fff001fed39 = 0x2c;
    *(uint64_t*)0x7fff001fed38 = v3128;

    // 0x1814b5fac: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x57;
    *(uint8_t*)0x7fff001fed2e = 0x78;
    *(uint8_t*)0x7fff001fed2d = 0xe0;
    *(uint8_t*)0x7fff001fed2c = 0xda;
    *(uint8_t*)0x7fff001fed2b = 0x93;
    *(uint8_t*)0x7fff001fed2a = 0x9f;
    *(uint8_t*)0x7fff001fed29 = 0xd8;
    *(uint64_t*)0x7fff001fed28 = v3666;

    // 0x1814b5fc7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xa8;
    *(uint8_t*)0x7fff001fed36 = 0x87;
    *(uint8_t*)0x7fff001fed35 = 0x1f;
    *(uint8_t*)0x7fff001fed34 = 0x25;
    *(uint8_t*)0x7fff001fed33 = 0xf1;
    *(uint8_t*)0x7fff001fed32 = 0xb5;
    *(uint8_t*)0x7fff001fed31 = 0x7f;
    *(uint64_t*)0x7fff001fed30 = v3693;

    // 0x1814b5fdb: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x180320cdf = 0x0;
    *(uint8_t*)0x180320cde = 0x0;
    *(uint8_t*)0x180320cdd = 0x0;
    *(uint8_t*)0x180320cdc = 0x0;
    *(uint8_t*)0x180320cdb = 0x85;
    *(uint8_t*)0x180320cda = 0x55;
    *(uint8_t*)0x180320cd9 = 0x58;
    *(uint64_t*)0x180320cd8 = v3712;

    // 0x1814b60a2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x57;
    *(uint8_t*)0x7fff001fed46 = 0x81;
    *(uint8_t*)0x7fff001fed45 = 0x1f;
    *(uint8_t*)0x7fff001fed44 = 0x53;
    *(uint8_t*)0x7fff001fed43 = 0xf9;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0xea;
    *(uint64_t*)0x7fff001fed40 = v3927;

    // 0x1814b60b6: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xa8;
    *(uint8_t*)0x7fff001fed4e = 0x7e;
    *(uint8_t*)0x7fff001fed4d = 0xe0;
    *(uint8_t*)0x7fff001fed4c = 0xac;
    *(uint8_t*)0x7fff001fed4b = 0xc8;
    *(uint8_t*)0x7fff001fed4a = 0xc5;
    *(uint8_t*)0x7fff001fed49 = 0xe9;
    *(uint64_t*)0x7fff001fed48 = v3948;

    // 0x1814b60c0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x57;
    *(uint8_t*)0x7fff001fed56 = 0x81;
    *(uint8_t*)0x7fff001fed55 = 0x1f;
    *(uint8_t*)0x7fff001fed54 = 0x53;
    *(uint8_t*)0x7fff001fed53 = 0x37;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x16;
    *(uint64_t*)0x7fff001fed50 = v3900;

    // 0x1814b6104: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4062;

    // 0x1814b6139: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xa6;
    *(uint8_t*)0x7fff001fed86 = 0x9e;
    *(uint8_t*)0x7fff001fed85 = 0x5c;
    *(uint8_t*)0x7fff001fed84 = 0xaf;
    *(uint8_t*)0x7fff001fed83 = 0x6e;
    *(uint8_t*)0x7fff001fed82 = 0x10;
    *(uint8_t*)0x7fff001fed81 = 0x46;
    *(uint64_t*)0x7fff001fed80 = v3144;

    // 0x1814b616d: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t262;
    *(uint8_t*)0x7fff001fedd6 = t263;
    *(uint8_t*)0x7fff001fedd5 = t264;
    *(uint8_t*)0x7fff001fedd4 = t265;
    *(uint8_t*)0x7fff001fedd3 = t266;
    *(uint8_t*)0x7fff001fedd2 = t267;
    *(uint8_t*)0x7fff001fedd1 = t268;
    *(uint64_t*)0x7fff001fedd0 = v4204;

    // 0x1814b61ca: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1814b6273: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4509;

    // 0x1814b627a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x5f;
    *(uint8_t*)0x7fff001fed66 = 0x86;
    *(uint8_t*)0x7fff001fed65 = 0x8;
    *(uint8_t*)0x7fff001fed64 = 0xc6;
    *(uint8_t*)0x7fff001fed63 = 0x34;
    *(uint8_t*)0x7fff001fed62 = 0x1b;
    *(uint8_t*)0x7fff001fed61 = 0x70;
    *(uint64_t*)0x7fff001fed60 = v4524;

    // 0x1814b62c4: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x180320ce7 = 0x0;
    *(uint8_t*)0x180320ce6 = 0x0;
    *(uint8_t*)0x180320ce5 = 0x0;
    *(uint8_t*)0x180320ce4 = 0x0;
    *(uint8_t*)0x180320ce3 = 0xc2;
    *(uint8_t*)0x180320ce2 = 0xbd;
    *(uint8_t*)0x180320ce1 = 0xd4;
    *(uint64_t*)0x180320ce0 = v4038;

    // 0x1814b62de: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf73b943ef651aff7;

    // 0x1814b6322: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4706;

    // 0x1814b6391: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4837;

    // 0x1814b63ac: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4877;

    // 0x1814b63c5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4905;

    // 0x1814b6426: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5017;

    // 0x1814b643b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5041;

    // 0x1814b653d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5361;

    // 0x1814b655f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4704;

    // 0x1814b6594: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe6abf70e59ac6ede;

    // 0x1814b65cc: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5528;

    // 0x1814b65da: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x36;
    *(uint8_t*)0x7fff001fee06 = 0x27;
    *(uint8_t*)0x7fff001fee05 = 0xc5;
    *(uint8_t*)0x7fff001fee04 = 0x92;
    *(uint8_t*)0x7fff001fee03 = 0x8f;
    *(uint8_t*)0x7fff001fee02 = 0x82;
    *(uint8_t*)0x7fff001fee01 = 0x51;
    *(uint64_t*)0x7fff001fee00 = v5559;

    // 0x1814b6705: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5905;

    // 0x1814b6792: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xa0;
    *(uint8_t*)0x7fff001fed8e = 0xac;
    *(uint8_t*)0x7fff001fed8d = 0xf9;
    *(uint8_t*)0x7fff001fed8c = 0x82;
    *(uint8_t*)0x7fff001fed8b = 0xfa;
    *(uint8_t*)0x7fff001fed8a = 0x77;
    *(uint8_t*)0x7fff001fed89 = 0xef;
    *(uint64_t*)0x7fff001fed88 = v6079;

    // 0x1814b67c9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6145;

    // 0x1814b67f2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xe3;
    *(uint8_t*)0x7fff001fedd6 = 0xe3;
    *(uint8_t*)0x7fff001fedd5 = 0x83;
    *(uint8_t*)0x7fff001fedd4 = 0xdc;
    *(uint8_t*)0x7fff001fedd3 = 0xb7;
    *(uint8_t*)0x7fff001fedd2 = 0xb4;
    *(uint8_t*)0x7fff001fedd1 = 0x7f;
    *(uint64_t*)0x7fff001fedd0 = v6176;

    // 0x1814b680b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6209;

    // 0x1814b682a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x95;
    *(uint8_t*)0x7fff001fede6 = 0x9b;
    *(uint8_t*)0x7fff001fede5 = 0x6a;
    *(uint8_t*)0x7fff001fede4 = 0x89;
    *(uint8_t*)0x7fff001fede3 = 0xe6;
    *(uint8_t*)0x7fff001fede2 = 0x9c;
    *(uint8_t*)0x7fff001fede1 = 0x36;
    *(uint64_t*)0x7fff001fede0 = v6244;

    // 0x1814b6846: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6279;

    // 0x1814b6865: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6314;

    // 0x1814b6880: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6347;

    // 0x1814b68cd: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = 0xa0;
    *(uint8_t*)0x7fff001fee46 = 0xac;
    *(uint8_t*)0x7fff001fee45 = 0xf9;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0xfa;
    *(uint8_t*)0x7fff001fee42 = 0x77;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v6087;

    // 0x1814b68d0: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t269;
    *(uint8_t*)0x7fff001fee7e = t270;
    *(uint8_t*)0x7fff001fee7d = t271;
    *(uint8_t*)0x7fff001fee7c = t272;
    *(uint8_t*)0x7fff001fee7b = t273;
    *(uint8_t*)0x7fff001fee7a = t274;
    *(uint8_t*)0x7fff001fee79 = t275;
    *(uint64_t*)0x7fff001fee78 = v6464;

    // 0x1814b68f7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
    *(uint64_t*)0x7fff001fee20 = v6518;

    // 0x1814b6927: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t283;
    *(uint8_t*)0x7fff001feebe = t284;
    *(uint8_t*)0x7fff001feebd = t285;
    *(uint8_t*)0x7fff001feebc = t286;
    *(uint8_t*)0x7fff001feebb = t287;
    *(uint8_t*)0x7fff001feeba = t288;
    *(uint8_t*)0x7fff001feeb9 = t289;
    *(uint64_t*)0x7fff001feeb8 = v6589;

    // 0x1814b69bb: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x85;
    *(uint8_t*)0x7fff001feec2 = 0x55;
    *(uint8_t*)0x7fff001feec1 = 0x58;
    *(uint64_t*)0x7fff001feec0 = v6762;

    // 0x1814b69e9: mov qword ptr [r11 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t290;
    *(uint8_t*)0x7fff001feee6 = t291;
    *(uint8_t*)0x7fff001feee5 = t292;
    *(uint8_t*)0x7fff001feee4 = t293;
    *(uint8_t*)0x7fff001feee3 = t294;
    *(uint8_t*)0x7fff001feee2 = t295;
    *(uint8_t*)0x7fff001feee1 = t296;
    *(uint64_t*)0x7fff001feee0 = v6822;

    // 0x1814b6a33: mov qword ptr [r11 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t297;
    *(uint8_t*)0x7fff001fef0e = t298;
    *(uint8_t*)0x7fff001fef0d = t299;
    *(uint8_t*)0x7fff001fef0c = t300;
    *(uint8_t*)0x7fff001fef0b = t301;
    *(uint8_t*)0x7fff001fef0a = t302;
    *(uint8_t*)0x7fff001fef09 = t303;
    *(uint64_t*)0x7fff001fef08 = v6912;

    // 0x1814b6a4f: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t304;
    *(uint8_t*)0x7fff001fef36 = t305;
    *(uint8_t*)0x7fff001fef35 = t306;
    *(uint8_t*)0x7fff001fef34 = t307;
    *(uint8_t*)0x7fff001fef33 = t308;
    *(uint8_t*)0x7fff001fef32 = t309;
    *(uint8_t*)0x7fff001fef31 = t310;
    *(uint64_t*)0x7fff001fef30 = v6945;

    // 0x1814b6a89: mov qword ptr [r11 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xc2;
    *(uint8_t*)0x7fff001fefb2 = 0xbd;
    *(uint8_t*)0x7fff001fefb1 = 0xd4;
    *(uint64_t*)0x7fff001fefb0 = v7027;

    // 0x1814b6ac9: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x5d;
    *(uint8_t*)0x7fff001fefde = 0xd2;
    *(uint8_t*)0x7fff001fefdd = 0x4d;
    *(uint8_t*)0x7fff001fefdc = 0xa9;
    *(uint8_t*)0x7fff001fefdb = 0xef;
    *(uint8_t*)0x7fff001fefda = 0x95;
    *(uint8_t*)0x7fff001fefd9 = 0xec;
    *(uint64_t*)0x7fff001fefd8 = v7092;

    // 0x1803f4605: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1803f460a;

    // 0x1803f4612: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1803f4617;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t311;
    *(uint8_t*)0x7fff001feff6 = t312;
    *(uint8_t*)0x7fff001feff5 = t313;
    *(uint8_t*)0x7fff001feff4 = t314;
    *(uint8_t*)0x7fff001feff3 = t315;
    *(uint8_t*)0x7fff001feff2 = t316;
    *(uint8_t*)0x7fff001feff1 = t317;
    *(uint64_t*)0x7fff001feff0 = v7261;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t318;
    *(uint8_t*)0x7fff001fefee = t319;
    *(uint8_t*)0x7fff001fefed = t320;
    *(uint8_t*)0x7fff001fefec = t321;
    *(uint8_t*)0x7fff001fefeb = t322;
    *(uint8_t*)0x7fff001fefea = t323;
    *(uint8_t*)0x7fff001fefe9 = t324;
    *(uint64_t*)0x7fff001fefe8 = v7219;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t325;
    *(uint8_t*)0x7fff001fefe6 = t326;
    *(uint8_t*)0x7fff001fefe5 = t327;
    *(uint8_t*)0x7fff001fefe4 = t328;
    *(uint8_t*)0x7fff001fefe3 = t329;
    *(uint8_t*)0x7fff001fefe2 = t330;
    *(uint8_t*)0x7fff001fefe1 = t331;
    *(uint64_t*)0x7fff001fefe0 = v7253;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7247;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t332;
```
