# Devirtualized pseudocode — chain driver_1403bc465

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bc465` |
| seed | `0xdee83aea8ef0cad4` |
| insns_emulated | `4000` |
| expected_insns | `899` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef774` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 847 |
| raw mem_writes | 7206 |
| stmts after lifting | 8053 |
| constant-only writes before fold | 7326 |
| constant-only writes after fold  | 7326 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 6718 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef776
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2792)
    t2 = (v4680 ^ v4678)
    t3 = (v4682 * v4678)
    t4 = (v4693 >> 0x3c)
    t5 = (v4702 >> 0x20)
    t6 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
    t7 = (v4720 ^ v4718)
    t8 = (v4722 * v4718)
    t9 = (v4733 >> 0x3c)
   t10 = (v4742 >> 0x20)
   t11 = (v4744 >> (zext<64>(extract<7:0>(v4735)) & 0x3f))
   t12 = (v4711 ^ v4689)
   t13 = (v4758 * v4678)
   t14 = (v4751 ^ v4729)
   t15 = (v4769 * v4718)
   t16 = (v4765 ^ v4776)
   t17 = (v4787 ^ v4780)
   t18 = (v4798 ^ v4796)
   t19 = (v4800 * v4796)
   t20 = (v4811 >> 0x3c)
   t21 = (v4820 >> 0x20)
   t22 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t23 = (v4829 ^ v4807)
   t24 = (v4836 * v4796)
   t25 = (v4843 ^ v4776)
   t26 = (v4854 ^ v4847)
   t27 = (v4865 ^ v4863)
   t28 = (v4878 * v4863)
   t29 = (v4889 >> 0x3c)
   t30 = (v4898 >> 0x20)
   t31 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t32 = (v4856 | v4789)
   t33 = (v4907 ^ v4885)
   t34 = (v4921 * v4863)
   t35 = (v4928 ^ v4776)
   t36 = (v4939 ^ v4932)
   t37 = (v4941 | v4914)
   t38 = concat(0x0, ((v4991 == 1) ? 0x1 : 0x0))
   t39 = (v5019 ^ v5017)
   t40 = (v5021 * v5017)
   t41 = (v5032 >> 0x3c)
   t42 = (v5041 >> 0x20)
   t43 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
   t44 = (v5050 ^ v5028)
   t45 = (v5057 * v5017)
   t46 = (v5064 ^ v4776)
   t47 = (v5093 + v5085)
   t48 = concat(extract<63:8>(v4098), 0x0)
   t49 = (v5647 * v5649)
   t50 = (v5649 - v5655)
   t51 = -(v5671)
   t52 = (v5651 - v5671)
   t53 = (v5869 & v5865)
   t54 = (v5871 + v5871)
   t55 = (v5867 + v5865)
   t56 = (v5886 - v5878)
   t57 = (v5888 & v5898)
   t58 = (v5907 >> 0x25)
   t59 = (v5916 >> 0x24)
   t60 = zext<?>(v5927)
   t61 = (v5890 & v5898)
   t62 = concat(0x0, (((~(v5951) & ~(v5955)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5976)
   t64 = zext<?>(v6020)
   t65 = zext<?>(v6042)
   t66 = zext<?>(v6051)
   t67 = (v6052 << 0x25)
   t68 = (v6060 | v5935)
   t69 = (v6092 - v6067)
   t70 = (v6136 + v6067)
   t71 = (v5918 - v6067)
   t72 = (v6167 + v6067)
   t73 = (v6506 & 0xffffffffffffff00)
   t74 = (v6515 | v6508)
   t75 = (v6524 * v6517)
   t76 = (v6556 * v6504)
   t77 = (v6526 - v6504)
   t78 = (v5068 - v6608)
   t79 = (v6624 + v6616)
   t80 = (v6673 - v6671)
   t81 = -(v6671)
   t82 = extract<63:56>(v2048)
   t83 = extract<55:48>(v2048)
   t84 = extract<47:40>(v2048)
   t85 = extract<39:32>(v2048)
   t86 = extract<31:24>(v2048)
   t87 = extract<23:16>(v2048)
   t88 = extract<15:8>(v2048)
   t89 = extract<63:56>(v2050)
   t90 = extract<55:48>(v2050)
   t91 = extract<47:40>(v2050)
   t92 = extract<39:32>(v2050)
   t93 = extract<31:24>(v2050)
   t94 = extract<23:16>(v2050)
   t95 = extract<15:8>(v2050)
   t96 = extract<63:56>(v2054)
   t97 = extract<55:48>(v2054)
   t98 = extract<47:40>(v2054)
   t99 = extract<39:32>(v2054)
  t100 = extract<31:24>(v2054)
  t101 = extract<23:16>(v2054)
  t102 = extract<15:8>(v2054)
  t103 = extract<63:56>(v2058)
  t104 = extract<55:48>(v2058)
  t105 = extract<47:40>(v2058)
  t106 = extract<39:32>(v2058)
  t107 = extract<31:24>(v2058)
  t108 = extract<23:16>(v2058)
  t109 = extract<15:8>(v2058)
  t110 = extract<63:56>(v2056)
  t111 = extract<55:48>(v2056)
  t112 = extract<47:40>(v2056)
  t113 = extract<39:32>(v2056)
  t114 = extract<31:24>(v2056)
  t115 = extract<23:16>(v2056)
  t116 = extract<15:8>(v2056)
  t117 = extract<63:56>(v2051)
  t118 = extract<55:48>(v2051)
  t119 = extract<47:40>(v2051)
  t120 = extract<39:32>(v2051)
  t121 = extract<31:24>(v2051)
  t122 = extract<23:16>(v2051)
  t123 = extract<15:8>(v2051)
  t124 = extract<63:56>(v2053)
  t125 = extract<55:48>(v2053)
  t126 = extract<47:40>(v2053)
  t127 = extract<39:32>(v2053)
  t128 = extract<31:24>(v2053)
  t129 = extract<23:16>(v2053)
  t130 = extract<15:8>(v2053)
  t131 = extract<63:56>(v2055)
  t132 = extract<55:48>(v2055)
  t133 = extract<47:40>(v2055)
  t134 = extract<39:32>(v2055)
  t135 = extract<31:24>(v2055)
  t136 = extract<23:16>(v2055)
  t137 = extract<15:8>(v2055)
  t138 = extract<63:56>(v2057)
  t139 = extract<55:48>(v2057)
  t140 = extract<47:40>(v2057)
  t141 = extract<39:32>(v2057)
  t142 = extract<31:24>(v2057)
  t143 = extract<23:16>(v2057)
  t144 = extract<15:8>(v2057)
  t145 = extract<63:56>(v2403)
  t146 = extract<55:48>(v2403)
  t147 = extract<47:40>(v2403)
  t148 = extract<39:32>(v2403)
  t149 = extract<31:24>(v2403)
  t150 = extract<23:16>(v2403)
  t151 = extract<15:8>(v2403)
  t152 = extract<63:56>(v2059)
  t153 = extract<55:48>(v2059)
  t154 = extract<47:40>(v2059)
  t155 = extract<39:32>(v2059)
  t156 = extract<31:24>(v2059)
  t157 = extract<23:16>(v2059)
  t158 = extract<15:8>(v2059)
  t159 = extract<63:56>(v2049)
  t160 = extract<55:48>(v2049)
  t161 = extract<47:40>(v2049)
  t162 = extract<39:32>(v2049)
  t163 = extract<31:24>(v2049)
  t164 = extract<23:16>(v2049)
  t165 = extract<15:8>(v2049)
  t166 = extract<63:56>(v2792)
  t167 = extract<55:48>(v2792)
  t168 = extract<47:40>(v2792)
  t169 = extract<39:32>(v2792)
  t170 = extract<31:24>(v2792)
  t171 = extract<23:16>(v2792)
  t172 = extract<15:8>(v2792)
  t173 = extract<63:56>(v3016)
  t174 = extract<55:48>(v3016)
  t175 = extract<47:40>(v3016)
  t176 = extract<39:32>(v3016)
  t177 = extract<31:24>(v3016)
  t178 = extract<23:16>(v3016)
  t179 = extract<15:8>(v3016)
  t180 = extract<63:56>(v4059)
  t181 = extract<55:48>(v4059)
  t182 = extract<47:40>(v4059)
  t183 = extract<39:32>(v4059)
  t184 = extract<31:24>(v4059)
  t185 = extract<23:16>(v4059)
  t186 = extract<15:8>(v4059)
  t187 = extract<63:56>(v4072)
  t188 = extract<55:48>(v4072)
  t189 = extract<47:40>(v4072)
  t190 = extract<39:32>(v4072)
  t191 = extract<31:24>(v4072)
  t192 = extract<23:16>(v4072)
  t193 = extract<15:8>(v4072)
  t194 = extract<63:56>(v4085)
  t195 = extract<55:48>(v4085)
  t196 = extract<47:40>(v4085)
  t197 = extract<39:32>(v4085)
  t198 = extract<31:24>(v4085)
  t199 = extract<23:16>(v4085)
  t200 = extract<15:8>(v4085)
  t201 = extract<63:56>(v4100)
  t202 = extract<55:48>(v4100)
  t203 = extract<47:40>(v4100)
  t204 = extract<39:32>(v4100)
  t205 = extract<31:24>(v4100)
  t206 = extract<23:16>(v4100)
  t207 = extract<15:8>(v4100)
  t208 = extract<63:56>(v4113)
  t209 = extract<55:48>(v4113)
  t210 = extract<47:40>(v4113)
  t211 = extract<39:32>(v4113)
  t212 = extract<31:24>(v4113)
  t213 = extract<23:16>(v4113)
  t214 = extract<15:8>(v4113)
  t215 = extract<63:56>(v4126)
  t216 = extract<55:48>(v4126)
  t217 = extract<47:40>(v4126)
  t218 = extract<39:32>(v4126)
  t219 = extract<31:24>(v4126)
  t220 = extract<23:16>(v4126)
  t221 = extract<15:8>(v4126)
  t222 = extract<63:56>(v4139)
  t223 = extract<55:48>(v4139)
  t224 = extract<47:40>(v4139)
  t225 = extract<39:32>(v4139)
  t226 = extract<31:24>(v4139)
  t227 = extract<23:16>(v4139)
  t228 = extract<15:8>(v4139)
  t229 = extract<63:56>(v4098)
  t230 = extract<55:48>(v4098)
  t231 = extract<47:40>(v4098)
  t232 = extract<39:32>(v4098)
  t233 = extract<31:24>(v4098)
  t234 = extract<23:16>(v4098)
  t235 = extract<15:8>(v4098)
  t236 = (extract<31:0>(v5920) & 0x5ce5012)
  t237 = (v5935 - v5900)
  t238 = (extract<31:0>(v5957) | v5927)
  t239 = (v5900 - v5865)
  t240 = (extract<31:0>(v5909) + zext<?>(v5986))
  t241 = extract<63:56>(v5857)
  t242 = extract<55:48>(v5857)
  t243 = extract<47:40>(v5857)
  t244 = extract<39:32>(v5857)
  t245 = extract<31:24>(v5857)
  t246 = extract<23:16>(v5857)
  t247 = extract<15:8>(v5857)
  t248 = (v6020 - v5976)
  t249 = (v6042 + 0x6e72809)
  t250 = extract<63:56>(v6140)
  t251 = extract<55:48>(v6140)
  t252 = extract<47:40>(v6140)
  t253 = extract<39:32>(v6140)
  t254 = extract<31:24>(v6140)
  t255 = extract<23:16>(v6140)
  t256 = extract<15:8>(v6140)
  t257 = extract<63:56>(v6184)
  t258 = extract<55:48>(v6184)
  t259 = extract<47:40>(v6184)
  t260 = extract<39:32>(v6184)
  t261 = extract<31:24>(v6184)
  t262 = extract<23:16>(v6184)
  t263 = extract<15:8>(v6184)
  t264 = extract<63:56>(v6387)
  t265 = extract<55:48>(v6387)
  t266 = extract<47:40>(v6387)
  t267 = extract<39:32>(v6387)
  t268 = extract<31:24>(v6387)
  t269 = extract<23:16>(v6387)
  t270 = extract<15:8>(v6387)
  t271 = extract<63:56>(v6675)
  t272 = extract<55:48>(v6675)
  t273 = extract<47:40>(v6675)
  t274 = extract<39:32>(v6675)
  t275 = extract<31:24>(v6675)
  t276 = extract<23:16>(v6675)
  t277 = extract<15:8>(v6675)
  t278 = extract<63:56>(v6978)
  t279 = extract<55:48>(v6978)
  t280 = extract<47:40>(v6978)
  t281 = extract<39:32>(v6978)
  t282 = extract<31:24>(v6978)
  t283 = extract<23:16>(v6978)
  t284 = extract<15:8>(v6978)
  t285 = extract<63:56>(v7047)
  t286 = extract<55:48>(v7047)
  t287 = extract<47:40>(v7047)
  t288 = extract<39:32>(v7047)
  t289 = extract<31:24>(v7047)
  t290 = extract<23:16>(v7047)
  t291 = extract<15:8>(v7047)
  t292 = extract<63:56>(v7102)
  t293 = extract<55:48>(v7102)
  t294 = extract<47:40>(v7102)
  t295 = extract<39:32>(v7102)
  t296 = extract<31:24>(v7102)
  t297 = extract<23:16>(v7102)
  t298 = extract<15:8>(v7102)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141df8c37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d74a2d: mov rbp, rsp
    rbp = v2770;

    // 0x140d74a37: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140d74a43: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140d74a52: mov rdx, rax
    rdx = v2807;

    // 0x140d74a55: sub rdx, rcx
    rdx = t1;

    // 0x140d74a58: mov r15, rdx
    r15 = v2811;

    // 0x140d74a6d: mov r11, rdx
    r11 = v2838;

    // 0x140d74a70: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140d74a8a: mov r14, rdx
    r14 = v2861;

    // 0x140d74aa3: mov r9, rdx
    r9 = v2893;

    // 0x140d74ab7: mov rcx, rax
    rcx = v2807;

    // 0x140d74abd: mov rdx, rcx
    rdx = v2919;

    // 0x140d74ad0: mov rdx, r9
    rdx = v2895;

    // 0x140d74ad3: or rdx, r11
    rdx = v2947;

    // 0x140d74ad6: mov r8, r11
    r8 = v2840;

    // 0x140d74add: imul rsi, rdx
    rsi = v2939;

    // 0x140d74b04: imul r15, rdx
    r15 = v2819;

    // 0x140d74b0c: imul rsi, rdx
    rsi = v3008;

    // 0x140d74b13: mov r9, rdi
    r9 = v2842;

    // 0x140d74b55: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140d74b61: sub rax, rdx
    rax = v3115;

    // 0x140d74b77: add r11, rdx
    r11 = v3162;

    // 0x140d74b7e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140d74b86: mov rcx, r8
    rcx = v3182;

    // 0x140d74b97: mov rax, rcx
    rax = v3186;

    // 0x140d74b9d: mov rsi, rax
    rsi = v3197;

    // 0x140d74ba0: add r11, rdi
    r11 = v3170;

    // 0x140d74bc9: add rax, rsi
    rax = v3202;

    // 0x140d74c00: mov rcx, rax
    rcx = v3251;

    // 0x140d74c0b: mov r14, rax
    r14 = v3251;

    // 0x140d74c3f: mov r13, rax
    r13 = v3251;

    // 0x140d74cb6: mov r9, rcx
    r9 = v3618;

    // 0x140d74cca: mov rdi, r8
    rdi = v3182;

    // 0x140d74ccd: xor rdi, rdx
    rdi = v3663;

    // 0x140d74cd4: mov rcx, rdi
    rcx = v3674;

    // 0x140d74cdb: mov rsi, rdi
    rsi = v3674;

    // 0x140d74d03: mov rdi, r8
    rdi = v3182;

    // 0x140d74d06: xor rdi, rax
    rdi = v3724;

    // 0x140d74d0d: mov rcx, rdi
    rcx = v3735;

    // 0x140d74d14: mov rdx, rdi
    rdx = v3735;

    // 0x140d74d32: mov r14, r8
    r14 = v3182;

    // 0x140d74d35: xor r14, r11
    r14 = v3782;

    // 0x140d74d3c: mov rcx, r14
    rcx = v3793;

    // 0x140d74d43: mov rdi, r14
    rdi = v3793;

    // 0x140d74d6e: mov r11, r8
    r11 = v3182;

    // 0x140d74d75: xor r11, rsi
    r11 = v3850;

    // 0x140d74d7c: mov rcx, r11
    rcx = v3872;

    // 0x140d74d83: mov r14, r11
    r14 = v3872;

    // 0x140d74db1: mov r12, qword ptr [rbp - 0x30]
    r12 = v2861;

    // 0x140d74db9: add r15, r9
    r15 = v3650;

    // 0x140d74dd6: xor r8, rdi
    r8 = v3978;

    // 0x140d74ddd: mov rcx, r8
    rcx = v3987;

    // 0x140d74de4: mov r14, r8
    r14 = v3987;

    // 0x140d74e05: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x140d74e09: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x140d74e13: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x140d74e1e: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x140d74e29: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x140d74e31: mov r13, qword ptr [rcx + 0x88]
    r13 = v2058;

    // 0x140d74e38: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x140d74e43: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x140d74e51: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x140d74e5f: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140d74e6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2792;

    // 0x140d74e71: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3016;

    // 0x140d74e97: mov r11, rcx
    r11 = v4177;

    // 0x140d74ea8: mov r8, r15
    r8 = v4171;

    // 0x140d74eab: xor r8, rdi
    r8 = v4197;

    // 0x140d74eb2: mov rcx, r8
    rcx = v4208;

    // 0x140d74eb9: mov rsi, r8
    rsi = v4208;

    // 0x140d74ecd: mov rbx, r15
    rbx = v4171;

    // 0x140d74ed0: xor rbx, r9
    rbx = v4237;

    // 0x140d74ed7: mov rcx, rbx
    rcx = v4248;

    // 0x140d74ede: mov rdx, rbx
    rdx = v4248;

    // 0x140d74f10: mov r8, r15
    r8 = v4171;

    // 0x140d74f13: xor r8, rsi
    r8 = v4315;

    // 0x140d74f1a: mov rcx, r8
    rcx = v4326;

    // 0x140d74f21: mov r9, r8
    r9 = v4326;

    // 0x140d74f52: mov r14, r10
    r14 = v2805;

    // 0x140d74f66: sub rsi, rax
    rsi = v4421;

    // 0x140d74f88: mov r8, r15
    r8 = v4171;

    // 0x140d74f8b: xor r8, rdi
    r8 = v4452;

    // 0x140d74f92: mov rcx, r8
    rcx = v4474;

    // 0x140d74f99: mov r9, r8
    r9 = v4474;

    // 0x140d74fc3: mov r9, rdi
    r9 = v4545;

    // 0x140d74fd0: mov r8, r15
    r8 = v4171;

    // 0x140d74fd3: xor r8, rdi
    r8 = v4549;

    // 0x140d74fda: mov rcx, r8
    rcx = v4560;

    // 0x140d74fe1: mov r10, r8
    r10 = v4560;

    // 0x140d75007: add rsi, rax
    rsi = v4382;

    // 0x140d7500a: mov rax, r10
    rax = v4620;

    // 0x140d7500d: sub rax, rsi
    rax = v4646;

    // 0x140d75021: add rdi, rsi
    rdi = v4638;

    // 0x140d7502e: mov r8, r13
    r8 = v4098;

    // 0x140d75031: xor r8, rdx
    r8 = t2;

    // 0x140d75034: imul r8, rdx
    r8 = t3;

    // 0x140d75038: mov rcx, r8
    rcx = v4689;

    // 0x140d7503b: shr rcx, 0x3c
    rcx = t4;

    // 0x140d7503f: mov rsi, r8
    rsi = v4689;

    // 0x140d75042: shr rsi, 0x20
    rsi = t5;

    // 0x140d75046: shr rsi, cl
    rsi = t6;

    // 0x140d75053: mov r10, r13
    r10 = v4098;

    // 0x140d75056: xor r10, r9
    r10 = t7;

    // 0x140d75059: imul r10, r9
    r10 = t8;

    // 0x140d7505d: mov rcx, r10
    rcx = v4729;

    // 0x140d75060: shr rcx, 0x3c
    rcx = t9;

    // 0x140d75064: mov rax, r10
    rax = v4729;

    // 0x140d75067: shr rax, 0x20
    rax = t10;

    // 0x140d7506b: shr rax, cl
    rax = t11;

    // 0x140d7506e: xor rsi, r8
    rsi = t12;

    // 0x140d75071: imul rsi, rdx
    rsi = t13;

    // 0x140d75075: xor rax, r10
    rax = t14;

    // 0x140d75078: imul rax, r9
    rax = t15;

    // 0x140d7507c: xor rsi, rax
    rsi = t16;

    // 0x140d75089: xor rdx, rsi
    rdx = t17;

    // 0x140d75096: mov r8, r13
    r8 = v4098;

    // 0x140d75099: xor r8, rsi
    r8 = t18;

    // 0x140d7509c: imul r8, rsi
    r8 = t19;

    // 0x140d750a0: mov rcx, r8
    rcx = v4807;

    // 0x140d750a3: shr rcx, 0x3c
    rcx = t20;

    // 0x140d750a7: mov r9, r8
    r9 = v4807;

    // 0x140d750aa: shr r9, 0x20
    r9 = t21;

    // 0x140d750ae: shr r9, cl
    r9 = t22;

    // 0x140d750b1: xor r9, r8
    r9 = t23;

    // 0x140d750b4: imul r9, rsi
    r9 = t24;

    // 0x140d750b8: xor r9, rax
    r9 = t25;

    // 0x140d750c5: xor r8, r9
    r8 = t26;

    // 0x140d750d2: mov r9, r13
    r9 = v4098;

    // 0x140d750dc: xor r9, rsi
    r9 = t27;

    // 0x140d750df: imul r9, rsi
    r9 = t28;

    // 0x140d750e3: mov rcx, r9
    rcx = v4885;

    // 0x140d750e6: shr rcx, 0x3c
    rcx = t29;

    // 0x140d750ea: mov r10, r9
    r10 = v4885;

    // 0x140d750ed: shr r10, 0x20
    r10 = t30;

    // 0x140d750f1: shr r10, cl
    r10 = t31;

    // 0x140d750f4: or r8, rdx
    r8 = t32;

    // 0x140d750f7: xor r10, r9
    r10 = t33;

    // 0x140d750fa: imul r10, rsi
    r10 = t34;

    // 0x140d750fe: xor r10, rax
    r10 = t35;

    // 0x140d7510b: xor rcx, r10
    rcx = t36;

    // 0x140d7510e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2840;

    // 0x140d75122: sub rsi, rdi
    rsi = v4959;

    // 0x140d75130: or rcx, r8
    rcx = t37;

    // 0x140d75138: sete cl
    rcx = t38;

    // 0x140d7513e: mov r9, rcx
    r9 = v4997;

    // 0x140d7514f: mov r8, r13
    r8 = v4098;

    // 0x140d75152: xor r8, rdx
    r8 = t39;

    // 0x140d75155: imul r8, rdx
    r8 = t40;

    // 0x140d75159: mov rcx, r8
    rcx = v5028;

    // 0x140d7515c: shr rcx, 0x3c
    rcx = t41;

    // 0x140d75160: mov r11, r8
    r11 = v5028;

    // 0x140d75163: shr r11, 0x20
    r11 = t42;

    // 0x140d75167: shr r11, cl
    r11 = t43;

    // 0x140d7516a: xor r11, r8
    r11 = t44;

    // 0x140d7516d: imul r11, rdx
    r11 = t45;

    // 0x140d75171: xor r11, rax
    r11 = t46;

    // 0x140d75174: mov rax, r11
    rax = v5068;

    // 0x140d75177: sub rax, rdi
    rax = v5075;

    // 0x140d7517a: sub rax, rsi
    rax = v5077;

    // 0x140d75187: add rdx, rax
    rdx = t47;

    // 0x140d751ac: mov r8, r14
    r8 = v4401;

    // 0x140d751b3: seta r13b
    r13 = t48;

    // 0x140d751c1: mov r10, qword ptr [rbp - 0x58]
    r10 = v3182;

    // 0x140d751c5: mov rbx, r10
    rbx = v5148;

    // 0x140d751c8: xor rbx, r9
    rbx = v5146;

    // 0x140d751cf: mov rcx, rbx
    rcx = v5159;

    // 0x140d751d6: mov rax, rbx
    rax = v5159;

    // 0x140d751f1: mov rbx, r10
    rbx = v5148;

    // 0x140d751f4: xor rbx, r9
    rbx = v5199;

    // 0x140d751fb: mov rcx, rbx
    rcx = v5210;

    // 0x140d75202: mov r15, rbx
    r15 = v5210;

    // 0x140d7522d: mov rbx, r10
    rbx = v5148;

    // 0x140d75230: xor rbx, rax
    rbx = v5266;

    // 0x140d75237: mov rcx, rbx
    rcx = v5277;

    // 0x140d7523e: mov r14, rbx
    r14 = v5277;

    // 0x140d75269: add r8, rdi
    r8 = v4670;

    // 0x140d75276: sub r14, r8
    r14 = v5352;

    // 0x140d75297: mov rax, r10
    rax = v5148;

    // 0x140d7529a: xor rax, r9
    rax = v5388;

    // 0x140d752a1: mov rcx, rax
    rcx = v5399;

    // 0x140d752a8: mov r12, rax
    r12 = v5399;

    // 0x140d752d6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3056;

    // 0x140d752ef: mov rbx, rcx
    rbx = v5486;

    // 0x140d752fc: mov r9, r10
    r9 = v5148;

    // 0x140d752ff: xor r9, rax
    r9 = v5495;

    // 0x140d75306: mov rcx, r9
    rcx = v5506;

    // 0x140d7530d: mov r10, r9
    r10 = v5506;

    // 0x140d75328: mov rax, r10
    rax = v5546;

    // 0x140d7532b: sub rax, rdi
    rax = v5564;

    // 0x140d7532e: sub rax, rsi
    rax = v5566;

    // 0x140d75331: sub rax, rdx
    rax = v5574;

    // 0x140d75334: sub rax, r14
    rax = v5582;

    // 0x140d75344: add r8, qword ptr [rbp - 0xb8]
    r8 = v4046;

    // 0x140d7534b: add r8, r14
    r8 = v5608;

    // 0x140d75359: add r8, rcx
    r8 = v5616;

    // 0x140d75366: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4059;

    // 0x140d7536d: imul rdx, rsi
    rdx = t49;

    // 0x140d75371: mov r9, qword ptr [rbp - 0x38]
    r9 = v4085;

    // 0x140d75375: sub rsi, r9
    rsi = t50;

    // 0x140d75378: mov rax, qword ptr [rbp - 0x18]
    rax = v4177;

    // 0x140d75380: add r9, rax
    r9 = v5655;

    // 0x140d75383: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4401;

    // 0x140d7538d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4171;

    // 0x140d75394: sub rdi, r9
    rdi = t51;

    // 0x140d7539c: add rax, rdi
    rax = v5713;

    // 0x140d7539f: sub rsi, rax
    rsi = v5657;

    // 0x140d753a2: sub rdx, r9
    rdx = t52;

    // 0x140d753a5: lea rcx, [r9 + rdi]
    rcx = v5671;

    // 0x140d753a9: sub rdx, rdi
    rdx = v5733;

    // 0x140d753ac: mov rax, qword ptr [rbp - 0x30]
    rax = v4591;

    // 0x140d753b4: add rcx, rax
    rcx = v5741;

    // 0x140d753b7: sub rdx, rax
    rdx = v5743;

    // 0x140d753ba: sub rsi, rax
    rsi = v5725;

    // 0x140d753bd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4997;

    // 0x140d753c1: or rdi, qword ptr [rbp - 0x50]
    rdi = v4969;

    // 0x140d753c9: mov rax, rdx
    rax = v5765;

    // 0x140d753d0: add rcx, rax
    rcx = v5757;

    // 0x140d753d3: sub rsi, rax
    rsi = v5773;

    // 0x140d753d6: sub rdx, rax
    rdx = v5765;

    // 0x140d753d9: mov r10, qword ptr [rbp - 0x98]
    r10 = v5362;

    // 0x140d753e4: add rcx, rsi
    rcx = v5807;

    // 0x140d753e7: sub rdx, rsi
    rdx = v5823;

    // 0x140d753ee: add rdx, rcx
    rdx = v5837;

    // 0x140d753fb: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4098;

    // 0x140d75402: mov rcx, r14
    rcx = v5867;

    // 0x140d75405: and rcx, rax
    rcx = t53;

    // 0x140d75408: add rcx, rcx
    rcx = t54;

    // 0x140d7540b: lea rdi, [r14 + rax]
    rdi = t55;

    // 0x140d7540f: mov r9, rdi
    r9 = v5886;

    // 0x140d75412: sub rdi, rcx
    rdi = t56;

    // 0x140d7541f: and r9, r15
    r9 = t57;

    // 0x140d75422: mov rsi, r14
    rsi = v5867;

    // 0x140d75425: shr rsi, 0x25
    rsi = t58;

    // 0x140d75429: mov rbx, r14
    rbx = v5867;

    // 0x140d7542c: mov rcx, r14
    rcx = v5867;

    // 0x140d7542f: shr rbx, 0x24
    rbx = t59;

    // 0x140d75433: and ebx, 0x5ce5012
    rbx = t60;

    // 0x140d75439: and rdi, r15
    rdi = t61;

    // 0x140d75442: seta r14b
    r14 = t62;

    // 0x140d75450: mov r12, qword ptr [rbp - 0x68]
    r12 = v3204;

    // 0x140d75454: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3943;

    // 0x140d7545f: or r14d, ebx
    r14 = t63;

    // 0x140d7547b: mov rax, qword ptr [rbp - 0x80]
    rax = v2673;

    // 0x140d75482: adc esi, 0
    rsi = t64;

    // 0x140d75489: mov r8, rax
    r8 = v6007;

    // 0x140d7548c: sub esi, r14d
    rsi = t65;

    // 0x140d7548f: add esi, 0x6e72809
    rsi = t66;

    // 0x140d75495: shl rsi, 0x25
    rsi = t67;

    // 0x140d75499: or rsi, rdi
    rsi = t68;

    // 0x140d754a5: or rbx, qword ptr [rbp - 0x78]
    rbx = v2893;

    // 0x140d754a9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4072;

    // 0x140d754b0: sub rdx, rsi
    rdx = t69;

    // 0x140d754b3: or rbx, r10
    rbx = v6085;

    // 0x140d754b6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5493;

    // 0x140d754bd: or rbx, rdi
    rbx = v6102;

    // 0x140d754c0: mov r9, qword ptr [rbp - 0x38]
    r9 = v5783;

    // 0x140d754c4: or rbx, r9
    rbx = v6111;

    // 0x140d754c7: mov r10, qword ptr [rbp - 0x30]
    r10 = v4591;

    // 0x140d754cb: or rbx, r10
    rbx = v6120;

    // 0x140d754ce: imul rdx, rbx
    rdx = v6094;

    // 0x140d754d2: add rdx, rsi
    rdx = t70;

    // 0x140d754d9: sub rcx, rsi
    rcx = t71;

    // 0x140d754dc: imul rcx, rbx
    rcx = v6159;

    // 0x140d754e0: mov r14, rbx
    r14 = v6129;

    // 0x140d754e7: add rcx, rsi
    rcx = t72;

    // 0x140d75509: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3123;

    // 0x140d75515: add rdx, rsi
    rdx = v6235;

    // 0x140d7551f: mov rcx, r8
    rcx = v6040;

    // 0x140d75522: mov r8, qword ptr [rbp - 0x48]
    r8 = v4171;

    // 0x140d75526: mov rax, r8
    rax = v6266;

    // 0x140d7553a: mov r9, r8
    r9 = v6266;

    // 0x140d75547: and rdi, rbx
    rdi = v6292;

    // 0x140d75557: mov rax, r9
    rax = v6290;

    // 0x140d7556a: or r8, rax
    r8 = v6328;

    // 0x140d7556d: mov rax, qword ptr [rbp - 0x60]
    rax = v4100;

    // 0x140d75571: sub rax, r8
    rax = v6373;

    // 0x140d75574: imul rax, r14
    rax = v6375;

    // 0x140d75578: add rax, r8
    rax = v6383;

    // 0x140d75582: mov rax, qword ptr [rbp - 0x58]
    rax = v3182;

    // 0x140d75586: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3618;

    // 0x140d75594: mov rdi, rax
    rdi = v6410;

    // 0x140d75597: mov r15, qword ptr [rbp - 0x18]
    r15 = v4177;

    // 0x140d755ad: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4401;

    // 0x140d755b7: sub rax, rdi
    rax = v6459;

    // 0x140d755c7: mov rax, rdx
    rax = v6450;

    // 0x140d755ce: mov rcx, rax
    rcx = v6494;

    // 0x140d755d1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4126;

    // 0x140d755d8: mov rax, rdx
    rax = v6504;

    // 0x140d755db: and rax, 0xffffffffffffff00
    rax = t73;

    // 0x140d755e4: or rcx, rax
    rcx = t74;

    // 0x140d755f1: imul r9, rcx
    r9 = t75;

    // 0x140d755f5: mov rdi, r10
    rdi = v6127;

    // 0x140d755f8: mov r10, qword ptr [rbp - 0x20]
    r10 = v4403;

    // 0x140d755fc: or rdi, r10
    rdi = v6532;

    // 0x140d75611: imul r8, rdx
    r8 = t76;

    // 0x140d75623: add r8, rax
    r8 = v6558;

    // 0x140d75626: sub r9, rdx
    r9 = t77;

    // 0x140d75629: add r9, rax
    r9 = v6576;

    // 0x140d75636: mov rax, qword ptr [rbp - 0xe8]
    rax = v4620;

    // 0x140d75645: add rdi, rax
    rdi = v6594;

    // 0x140d75648: sub r11, rdi
    r11 = t78;

    // 0x140d75655: add r14, r11
    r14 = t79;

    // 0x140d7566a: sub r13, r14
    r13 = v6640;

    // 0x140d75675: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4113;

    // 0x140d7567c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4139;

    // 0x140d75683: sub rdx, rcx
    rdx = t80;

    // 0x140d75695: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5467;

    // 0x140d75699: sub rdx, rcx
    rdx = t81;

    // 0x140d7569c: sub rdx, r15
    rdx = v6711;

    // 0x140d7569f: mov rax, r10
    rax = v6532;

    // 0x140d756c6: mov r11, r8
    r11 = v6568;

    // 0x140d756c9: mov r12, qword ptr [rbp - 0x38]
    r12 = v5783;

    // 0x140d756d1: sub r9, r11
    r9 = v6584;

    // 0x140d756d4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5362;

    // 0x140d756ed: lea r15, [rax + rcx]
    r15 = v6782;

    // 0x140d756f1: mov r10, qword ptr [rbp - 0x30]
    r10 = v4591;

    // 0x140d756fd: sub rax, r15
    rax = v6752;

    // 0x140d7570a: add r15, rax
    r15 = v6811;

    // 0x140d75715: sub rax, r15
    rax = v6803;

    // 0x140d7571c: add rcx, rax
    rcx = v6782;

    // 0x140d75727: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5493;

    // 0x140d7572e: or rdx, rbx
    rdx = v6878;

    // 0x140d75731: or rdx, r12
    rdx = v6758;

    // 0x140d75734: or rdx, r10
    rdx = v6786;

    // 0x140d75737: mov rax, qword ptr [rbp - 0xa0]
    rax = v3618;

    // 0x140d7573e: mov r10, qword ptr [rbp - 0x48]
    r10 = v6433;

    // 0x140d75742: lea rcx, [r10 + rax]
    rcx = v6901;

    // 0x140d75746: mov rax, qword ptr [rbp - 0x58]
    rax = v6410;

    // 0x140d7574a: sub rax, r10
    rax = v6907;

    // 0x140d7574d: mov r10, qword ptr [rbp - 0x70]
    r10 = v6656;

    // 0x140d75751: add rcx, r10
    rcx = v6905;

    // 0x140d75754: sub rax, r10
    rax = v6909;

    // 0x140d7575b: add rax, rcx
    rax = v6919;

    // 0x140d7575e: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x140d7576a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4113;

    // 0x140d75771: mov rcx, r15
    rcx = v6960;

    // 0x140d75774: mov rax, qword ptr [rbp - 0xf0]
    rax = v4156;

    // 0x140d7577b: sub rcx, rax
    rcx = v6962;

    // 0x140d7577e: imul rcx, qword ptr [rbp - 0x78]
    rcx = v6966;

    // 0x140d75783: add rcx, rax
    rcx = v6974;

    // 0x140d7579d: add rcx, qword ptr [rbp - 0xa8]
    rcx = v4126;

    // 0x140d757a4: add rcx, r11
    rcx = v7003;

    // 0x140d757a7: sub r8, r11
    r8 = v6568;

    // 0x140d757aa: add rcx, r9
    rcx = v7011;

    // 0x140d757ad: sub r8, r9
    r8 = v7019;

    // 0x140d757b4: add r8, rcx
    r8 = v7027;

    // 0x140d757bf: mov r8, qword ptr [rbp - 0x18]
    r8 = v6694;

    // 0x140d757c3: lea rcx, [r8 + r15]
    rcx = v6960;

    // 0x140d757c7: mov rax, qword ptr [rbp - 0x88]
    rax = v6675;

    // 0x140d757ce: sub rax, r8
    rax = v7070;

    // 0x140d757d1: mov r8, qword ptr [rbp - 0x28]
    r8 = v6729;

    // 0x140d757d5: add rcx, r8
    rcx = v7068;

    // 0x140d757d8: sub rax, r8
    rax = v7072;

    // 0x140d757df: add rax, rcx
    rax = v7082;

    // 0x140d757ea: mov rax, qword ptr [rbp - 0xc8]
    rax = v5546;

    // 0x140d757f4: sub rax, r14
    rax = v7123;

    // 0x140d757f7: sub rax, r13
    rax = v7131;

    // 0x140d757fa: mov rcx, rax
    rcx = v7139;

    // 0x140d75811: add rdi, r14
    rdi = v7159;

    // 0x140d75814: add rdi, r13
    rdi = v7167;

    // 0x140d75828: add rcx, rax
    rcx = v7185;

    // 0x140d75833: mov rax, qword ptr [rbp - 0x20]
    rax = v6836;

    // 0x140d75837: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6863;

    // 0x140d7583b: sub rax, rcx
    rax = v7216;

    // 0x140d75848: add rax, rdi
    rax = v7228;

    // 0x140d7584f: add rsi, qword ptr [rbp - 0xf8]
    rsi = v2842;

    // 0x140d75856: add rsi, qword ptr [rbp - 0x50]
    rsi = v7242;

    // 0x140d7585a: add rsi, qword ptr [rbp - 0x10]
    rsi = v7250;

    // 0x140d7585e: add rsi, rcx
    rsi = v7258;

    // 0x140d75861: add rsi, rax
    rsi = v7266;

    // 0x140d7587c: pop rbp
    rbp = v2057;

    // 0x1403b9071: mov rsp, r12
    rsp = v6947;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5857;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6140;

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
    rsi = v6184;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6387;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6939;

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
    rbx = v6978;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7047;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7102;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b9081: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t82;
    *(uint8_t*)0x7fff001fee4e = t83;
    *(uint8_t*)0x7fff001fee4d = t84;
    *(uint8_t*)0x7fff001fee4c = t85;
    *(uint8_t*)0x7fff001fee4b = t86;
    *(uint8_t*)0x7fff001fee4a = t87;
    *(uint8_t*)0x7fff001fee49 = t88;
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
    *(uint8_t*)0x7fff001fee77 = t89;
    *(uint8_t*)0x7fff001fee76 = t90;
    *(uint8_t*)0x7fff001fee75 = t91;
    *(uint8_t*)0x7fff001fee74 = t92;
    *(uint8_t*)0x7fff001fee73 = t93;
    *(uint8_t*)0x7fff001fee72 = t94;
    *(uint8_t*)0x7fff001fee71 = t95;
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
    *(uint8_t*)0x7fff001fee97 = t96;
    *(uint8_t*)0x7fff001fee96 = t97;
    *(uint8_t*)0x7fff001fee95 = t98;
    *(uint8_t*)0x7fff001fee94 = t99;
    *(uint8_t*)0x7fff001fee93 = t100;
    *(uint8_t*)0x7fff001fee92 = t101;
    *(uint8_t*)0x7fff001fee91 = t102;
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
    *(uint8_t*)0x7fff001feecf = t103;
    *(uint8_t*)0x7fff001feece = t104;
    *(uint8_t*)0x7fff001feecd = t105;
    *(uint8_t*)0x7fff001feecc = t106;
    *(uint8_t*)0x7fff001feecb = t107;
    *(uint8_t*)0x7fff001feeca = t108;
    *(uint8_t*)0x7fff001feec9 = t109;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t110;
    *(uint8_t*)0x7fff001fee26 = t111;
    *(uint8_t*)0x7fff001fee25 = t112;
    *(uint8_t*)0x7fff001fee24 = t113;
    *(uint8_t*)0x7fff001fee23 = t114;
    *(uint8_t*)0x7fff001fee22 = t115;
    *(uint8_t*)0x7fff001fee21 = t116;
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
    *(uint8_t*)0x7fff001fef2f = t117;
    *(uint8_t*)0x7fff001fef2e = t118;
    *(uint8_t*)0x7fff001fef2d = t119;
    *(uint8_t*)0x7fff001fef2c = t120;
    *(uint8_t*)0x7fff001fef2b = t121;
    *(uint8_t*)0x7fff001fef2a = t122;
    *(uint8_t*)0x7fff001fef29 = t123;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t124;
    *(uint8_t*)0x7fff001fef3e = t125;
    *(uint8_t*)0x7fff001fef3d = t126;
    *(uint8_t*)0x7fff001fef3c = t127;
    *(uint8_t*)0x7fff001fef3b = t128;
    *(uint8_t*)0x7fff001fef3a = t129;
    *(uint8_t*)0x7fff001fef39 = t130;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t131;
    *(uint8_t*)0x7fff001fef46 = t132;
    *(uint8_t*)0x7fff001fef45 = t133;
    *(uint8_t*)0x7fff001fef44 = t134;
    *(uint8_t*)0x7fff001fef43 = t135;
    *(uint8_t*)0x7fff001fef42 = t136;
    *(uint8_t*)0x7fff001fef41 = t137;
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
    *(uint8_t*)0x7fff001fef67 = t138;
    *(uint8_t*)0x7fff001fef66 = t139;
    *(uint8_t*)0x7fff001fef65 = t140;
    *(uint8_t*)0x7fff001fef64 = t141;
    *(uint8_t*)0x7fff001fef63 = t142;
    *(uint8_t*)0x7fff001fef62 = t143;
    *(uint8_t*)0x7fff001fef61 = t144;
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
    *(uint8_t*)0x7fff001fef97 = t145;
    *(uint8_t*)0x7fff001fef96 = t146;
    *(uint8_t*)0x7fff001fef95 = t147;
    *(uint8_t*)0x7fff001fef94 = t148;
    *(uint8_t*)0x7fff001fef93 = t149;
    *(uint8_t*)0x7fff001fef92 = t150;
    *(uint8_t*)0x7fff001fef91 = t151;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t152;
    *(uint8_t*)0x7fff001fef9e = t153;
    *(uint8_t*)0x7fff001fef9d = t154;
    *(uint8_t*)0x7fff001fef9c = t155;
    *(uint8_t*)0x7fff001fef9b = t156;
    *(uint8_t*)0x7fff001fef9a = t157;
    *(uint8_t*)0x7fff001fef99 = t158;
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
    *(uint8_t*)0x7fff001fefb7 = t159;
    *(uint8_t*)0x7fff001fefb6 = t160;
    *(uint8_t*)0x7fff001fefb5 = t161;
    *(uint8_t*)0x7fff001fefb4 = t162;
    *(uint8_t*)0x7fff001fefb3 = t163;
    *(uint8_t*)0x7fff001fefb2 = t164;
    *(uint8_t*)0x7fff001fefb1 = t165;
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

    // 0x1403bc47c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141df8c48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141df8c59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d74a2c: push rbp
    *(uint8_t*)0x7fff001fee37 = t138;
    *(uint8_t*)0x7fff001fee36 = t139;
    *(uint8_t*)0x7fff001fee35 = t140;
    *(uint8_t*)0x7fff001fee34 = t141;
    *(uint8_t*)0x7fff001fee33 = t142;
    *(uint8_t*)0x7fff001fee32 = t143;
    *(uint8_t*)0x7fff001fee31 = t144;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d74a3f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t166;
    *(uint8_t*)0x7fff001fee16 = t167;
    *(uint8_t*)0x7fff001fee15 = t168;
    *(uint8_t*)0x7fff001fee14 = t169;
    *(uint8_t*)0x7fff001fee13 = t170;
    *(uint8_t*)0x7fff001fee12 = t171;
    *(uint8_t*)0x7fff001fee11 = t172;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x140d74a67: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbe6716156ea96806;

    // 0x140d74a84: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf77f8e19a5d5cf56;

    // 0x140d74a8d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2861;

    // 0x140d74a9d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf77f8e19a5d5cf55;

    // 0x140d74aa6: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2893;

    // 0x140d74ad9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2840;

    // 0x140d74b08: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t173;
    *(uint8_t*)0x7fff001fee1e = t174;
    *(uint8_t*)0x7fff001fee1d = t175;
    *(uint8_t*)0x7fff001fee1c = t176;
    *(uint8_t*)0x7fff001fee1b = t177;
    *(uint8_t*)0x7fff001fee1a = t178;
    *(uint8_t*)0x7fff001fee19 = t179;
    *(uint64_t*)0x7fff001fee18 = v3016;

    // 0x140d74b16: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2842;

    // 0x140d74b20: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3056;

    // 0x140d74b5d: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3123;

    // 0x140d74ba3: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3204;

    // 0x140d74bd9: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140d74c1c: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d74c23: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x6edfb6;

    // 0x140d74c62: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d74c73: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d74c80: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x2d970c1;

    // 0x140d74cb9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x45;
    *(uint8_t*)0x7fff001fed96 = 0x8b;
    *(uint8_t*)0x7fff001fed95 = 0x65;
    *(uint8_t*)0x7fff001fed94 = 0xc3;
    *(uint8_t*)0x7fff001fed93 = 0x4;
    *(uint8_t*)0x7fff001fed92 = 0x6e;
    *(uint8_t*)0x7fff001fed91 = 0xdf;
    *(uint64_t*)0x7fff001fed90 = v3618;

    // 0x140d74d71: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3182;

    // 0x140d74dbc: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x45;
    *(uint8_t*)0x7fff001fed5e = 0x8b;
    *(uint8_t*)0x7fff001fed5d = 0x65;
    *(uint8_t*)0x7fff001fed5c = 0xc3;
    *(uint8_t*)0x7fff001fed5b = 0x4;
    *(uint8_t*)0x7fff001fed5a = 0x6e;
    *(uint8_t*)0x7fff001fed59 = 0xdf;
    *(uint64_t*)0x7fff001fed58 = v3943;

    // 0x140d74e02: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa8bef929022fb292;

    // 0x140d74e0c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x2d;
    *(uint8_t*)0x7fff001fed7e = 0x33;
    *(uint8_t*)0x7fff001fed7d = 0xe6;
    *(uint8_t*)0x7fff001fed7c = 0x4e;
    *(uint8_t*)0x7fff001fed7b = 0xc;
    *(uint8_t*)0x7fff001fed7a = 0xa4;
    *(uint8_t*)0x7fff001fed79 = 0x3f;
    *(uint64_t*)0x7fff001fed78 = v4046;

    // 0x140d74e17: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t180;
    *(uint8_t*)0x7fff001fed66 = t181;
    *(uint8_t*)0x7fff001fed65 = t182;
    *(uint8_t*)0x7fff001fed64 = t183;
    *(uint8_t*)0x7fff001fed63 = t184;
    *(uint8_t*)0x7fff001fed62 = t185;
    *(uint8_t*)0x7fff001fed61 = t186;
    *(uint64_t*)0x7fff001fed60 = v4059;

    // 0x140d74e22: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t187;
    *(uint8_t*)0x7fff001fed56 = t188;
    *(uint8_t*)0x7fff001fed55 = t189;
    *(uint8_t*)0x7fff001fed54 = t190;
    *(uint8_t*)0x7fff001fed53 = t191;
    *(uint8_t*)0x7fff001fed52 = t192;
    *(uint8_t*)0x7fff001fed51 = t193;
    *(uint64_t*)0x7fff001fed50 = v4072;

    // 0x140d74e2d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t194;
    *(uint8_t*)0x7fff001fedfe = t195;
    *(uint8_t*)0x7fff001fedfd = t196;
    *(uint8_t*)0x7fff001fedfc = t197;
    *(uint8_t*)0x7fff001fedfb = t198;
    *(uint8_t*)0x7fff001fedfa = t199;
    *(uint8_t*)0x7fff001fedf9 = t200;
    *(uint64_t*)0x7fff001fedf8 = v4085;

    // 0x140d74e3f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t201;
    *(uint8_t*)0x7fff001fedd6 = t202;
    *(uint8_t*)0x7fff001fedd5 = t203;
    *(uint8_t*)0x7fff001fedd4 = t204;
    *(uint8_t*)0x7fff001fedd3 = t205;
    *(uint8_t*)0x7fff001fedd2 = t206;
    *(uint8_t*)0x7fff001fedd1 = t207;
    *(uint64_t*)0x7fff001fedd0 = v4100;

    // 0x140d74e4a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t208;
    *(uint8_t*)0x7fff001fed86 = t209;
    *(uint8_t*)0x7fff001fed85 = t210;
    *(uint8_t*)0x7fff001fed84 = t211;
    *(uint8_t*)0x7fff001fed83 = t212;
    *(uint8_t*)0x7fff001fed82 = t213;
    *(uint8_t*)0x7fff001fed81 = t214;
    *(uint64_t*)0x7fff001fed80 = v4113;

    // 0x140d74e58: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t215;
    *(uint8_t*)0x7fff001fed8e = t216;
    *(uint8_t*)0x7fff001fed8d = t217;
    *(uint8_t*)0x7fff001fed8c = t218;
    *(uint8_t*)0x7fff001fed8b = t219;
    *(uint8_t*)0x7fff001fed8a = t220;
    *(uint8_t*)0x7fff001fed89 = t221;
    *(uint64_t*)0x7fff001fed88 = v4126;

    // 0x140d74e66: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t222;
    *(uint8_t*)0x7fff001fedae = t223;
    *(uint8_t*)0x7fff001fedad = t224;
    *(uint8_t*)0x7fff001fedac = t225;
    *(uint8_t*)0x7fff001fedab = t226;
    *(uint8_t*)0x7fff001fedaa = t227;
    *(uint8_t*)0x7fff001feda9 = t228;
    *(uint64_t*)0x7fff001feda8 = v4139;

    // 0x140d74e78: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4156;

    // 0x140d74e9a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4177;

    // 0x140d74f4c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x34;

    // 0x140d74f58: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4403;

    // 0x140d74f84: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4171;

    // 0x140d74fbc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf2064c6e5601010;

    // 0x140d74ff2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4591;

    // 0x140d75000: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x21;
    *(uint8_t*)0x7fff001fed4e = 0x82;
    *(uint8_t*)0x7fff001fed4d = 0x54;
    *(uint8_t*)0x7fff001fed4c = 0x57;
    *(uint8_t*)0x7fff001fed4b = 0x8f;
    *(uint8_t*)0x7fff001fed4a = 0x44;
    *(uint8_t*)0x7fff001fed49 = 0x95;
    *(uint64_t*)0x7fff001fed48 = v4620;

    // 0x140d750d5: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t229;
    *(uint8_t*)0x7fff001fed76 = t230;
    *(uint8_t*)0x7fff001fed75 = t231;
    *(uint8_t*)0x7fff001fed74 = t232;
    *(uint8_t*)0x7fff001fed73 = t233;
    *(uint8_t*)0x7fff001fed72 = t234;
    *(uint8_t*)0x7fff001fed71 = t235;
    *(uint64_t*)0x7fff001fed70 = v4098;

    // 0x140d75128: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4969;

    // 0x140d75141: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4997;

    // 0x140d75198: cmp r14, rax
    *(bytes<0>*)<sym> = 0x845fb5b5c912426d;

    // 0x140d7519b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140d751a9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x845fb5b5c912426e;

    // 0x140d751af: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4401;

    // 0x140d7527c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5362;

    // 0x140d752c9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x93ab01723329084;

    // 0x140d752de: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5467;

    // 0x140d75321: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xae;
    *(uint8_t*)0x7fff001fed6e = 0x51;
    *(uint8_t*)0x7fff001fed6d = 0x96;
    *(uint8_t*)0x7fff001fed6c = 0x9b;
    *(uint8_t*)0x7fff001fed6b = 0x98;
    *(uint8_t*)0x7fff001fed6a = 0x2;
    *(uint8_t*)0x7fff001fed69 = 0xb5;
    *(uint64_t*)0x7fff001fed68 = v5546;

    // 0x140d75352: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5493;

    // 0x140d753c5: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5783;

    // 0x140d75433: and ebx, 0x5ce5012
    *(bytes<0>*)<sym> = t236;

    // 0x140d7543f: cmp rdi, r9
    *(bytes<0>*)<sym> = t237;

    // 0x140d7545b: mov qword ptr [r15 + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v5963;

    // 0x140d7545f: or r14d, ebx
    *(bytes<0>*)<sym> = t238;

    // 0x140d75462: cmp r9, rax
    *(bytes<0>*)<sym> = t239;

    // 0x140d75477: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x10;
    *(uint8_t*)0x7fff001fedce = 0xdc;
    *(uint8_t*)0x7fff001fedcd = 0x8c;
    *(uint8_t*)0x7fff001fedcc = 0x8a;
    *(uint8_t*)0x7fff001fedcb = 0x4e;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0x86;
    *(uint64_t*)0x7fff001fedc8 = v5994;

    // 0x140d7547f: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = 0x10;
    *(uint8_t*)0x7fff001fee46 = 0xdc;
    *(uint8_t*)0x7fff001fee45 = 0x8c;
    *(uint8_t*)0x7fff001fee44 = 0x8a;
    *(uint8_t*)0x7fff001fee43 = 0x4e;
    *(uint8_t*)0x7fff001fee42 = 0xc4;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v5994;

    // 0x140d75482: adc esi, 0
    *(bytes<0>*)<sym> = t240;

    // 0x140d75485: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
    *(uint64_t*)0x7fff001fee48 = v5857;

    // 0x140d7548c: sub esi, r14d
    *(bytes<0>*)<sym> = t248;

    // 0x140d7548f: add esi, 0x6e72809
    *(bytes<0>*)<sym> = t249;

    // 0x140d754d5: mov qword ptr [r8 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
    *(uint64_t*)0x7fff001fee70 = v6140;

    // 0x140d754e3: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6129;

    // 0x140d754ea: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t257;
    *(uint8_t*)0x7fff001feece = t258;
    *(uint8_t*)0x7fff001feecd = t259;
    *(uint8_t*)0x7fff001feecc = t260;
    *(uint8_t*)0x7fff001feecb = t261;
    *(uint8_t*)0x7fff001feeca = t262;
    *(uint8_t*)0x7fff001feec9 = t263;
    *(uint64_t*)0x7fff001feec8 = v6184;

    // 0x140d75518: mov qword ptr [r8 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6245;

    // 0x140d7554d: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d7555d: cmp rdi, rax
    *(bytes<0>*)<sym> = v6294;

    // 0x140d7557b: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v6387;

    // 0x140d75590: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xba;
    *(uint8_t*)0x7fff001fedde = 0x74;
    *(uint8_t*)0x7fff001feddd = 0x9a;
    *(uint8_t*)0x7fff001feddc = 0x3c;
    *(uint8_t*)0x7fff001feddb = 0xfb;
    *(uint8_t*)0x7fff001fedda = 0x91;
    *(uint8_t*)0x7fff001fedd9 = 0x20;
    *(uint64_t*)0x7fff001fedd8 = v6410;

    // 0x140d7559f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6433;

    // 0x140d75603: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6541;

    // 0x140d75671: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6656;

    // 0x140d75686: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t271;
    *(uint8_t*)0x7fff001fedae = t272;
    *(uint8_t*)0x7fff001fedad = t273;
    *(uint8_t*)0x7fff001fedac = t274;
    *(uint8_t*)0x7fff001fedab = t275;
    *(uint8_t*)0x7fff001fedaa = t276;
    *(uint8_t*)0x7fff001feda9 = t277;
    *(uint64_t*)0x7fff001feda8 = v6675;

    // 0x140d75691: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6694;

    // 0x140d756a6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6729;

    // 0x140d756f9: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6788;

    // 0x140d75711: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6821;

    // 0x140d75718: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6836;

    // 0x140d75723: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6863;

    // 0x140d75762: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v6939;

    // 0x140d75786: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v6978;

    // 0x140d757b7: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
    *(uint64_t*)0x7fff001fef98 = v7047;

    // 0x140d757e2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
    *(uint64_t*)0x7fff001fefb0 = v7102;

    // 0x140d7582b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf0;
    *(uint8_t*)0x7fff001fefde = 0x9a;
    *(uint8_t*)0x7fff001fefdd = 0xba;
    *(uint8_t*)0x7fff001fefdc = 0x99;
    *(uint8_t*)0x7fff001fefdb = 0xfd;
    *(uint8_t*)0x7fff001fefda = 0x2f;
    *(uint8_t*)0x7fff001fefd9 = 0x3c;
    *(uint64_t*)0x7fff001fefd8 = v7197;

    // 0x1403b9074: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1403b9079;

    // 0x1403b9081: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1403b9085;

    // 0x458b65c3046ef774: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0x40;
```
