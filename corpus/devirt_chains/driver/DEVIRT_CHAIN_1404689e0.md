# Devirtualized pseudocode — chain driver_1404689e0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404689e0` |
| seed | `0x8cad938e75ea7e5` |
| insns_emulated | `944` |
| expected_insns | `817` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x140222fa1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140222fa1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 836 |
| raw mem_writes | 1100 |
| stmts after lifting | 1936 |
| constant-only writes before fold | 1258 |
| constant-only writes after fold  | 1258 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 731 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xfa0219242ce14246
   rcx = 0xb9f5f3c3
   rdx = 0x12cd9d83e479462c
   r12 = 0x216cbad58da5e72f
   r13 = 0x7cdd98485123659b
   rsp = 0x7fff001fef70
   rip = 0x140222fa1
```

## CSE common sub-expressions

```
    t1 = (v4799 ^ v4797)
    t2 = (v4801 * v4797)
    t3 = (v4812 >> 0x3c)
    t4 = (v4821 >> 0x20)
    t5 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
    t6 = (v4830 ^ v4808)
    t7 = (v4849 * v4797)
    t8 = (v4862 ^ v4860)
    t9 = (v4864 * v4860)
   t10 = (v4875 >> 0x3c)
   t11 = (v4884 >> 0x20)
   t12 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
   t13 = (v4893 ^ v4871)
   t14 = (v4900 * v4860)
   t15 = (v4856 ^ v4907)
   t16 = (v4920 ^ v4918)
   t17 = (v4922 * v4918)
   t18 = (v4933 >> 0x3c)
   t19 = (v4942 >> 0x20)
   t20 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
   t21 = (v4958 ^ v4911)
   t22 = (v4951 ^ v4929)
   t23 = (v4967 * v4918)
   t24 = (v4974 ^ v4907)
   t25 = (v4985 ^ v4978)
   t26 = (v4987 | v4960)
   t27 = concat(0x3dc4db, ((v5041 == 1) ? 0x1 : 0x0))
   t28 = (v5054 ^ v5052)
   t29 = (v5056 * v5052)
   t30 = (v5067 >> 0x3c)
   t31 = (v5076 >> 0x20)
   t32 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
   t33 = (v5085 ^ v5063)
   t34 = (v5092 * v5052)
   t35 = (v5099 ^ v4907)
   t36 = concat(0x0, ((v5125 == 1) ? 0x1 : 0x0))
   t37 = (v5137 ^ v5135)
   t38 = (v5139 * v5135)
   t39 = (v5150 >> 0x3c)
   t40 = (v5159 >> 0x20)
   t41 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
   t42 = (v5168 ^ v5146)
   t43 = (v5195 * v5135)
   t44 = (v5202 ^ v4907)
   t45 = (v5206 - v4841)
   t46 = (v5269 + v5221)
   t47 = (v5743 & v4598)
   t48 = (v5745 + v5745)
   t49 = (v4598 + v5760)
   t50 = (v5762 - v5752)
   t51 = (v5764 & v5774)
   t52 = (v5783 >> 0x24)
   t53 = (v4598 >> 0x23)
   t54 = zext<?>(v5799)
   t55 = zext<?>(v5815)
   t56 = (v5766 & v5774)
   t57 = zext<?>(v5839)
   t58 = zext<?>(v5848)
   t59 = (v5849 << 0x24)
   t60 = (v5857 | v5824)
   t61 = (v5871 * v5864)
   t62 = (v5864 - v5877)
   t63 = (v5873 - v5877)
   t64 = (v5893 - v5889)
   t65 = (v6461 * v6463)
   t66 = (v6463 + v5915)
   t67 = (v6465 - v5915)
   t68 = -(v5915)
   t69 = (v6653 - v6659)
   t70 = (v6661 + v5925)
   t71 = (v6677 + v6669)
   t72 = (v6655 - v6659)
   t73 = (v6691 - v6687)
   t74 = (v6707 + v6699)
   t75 = (v6659 + v6721)
   t76 = -(v6721)
   t77 = (v6926 * v7110)
   t78 = (v7116 >> 0x20)
   t79 = (v7112 >> 0x3c)
   t80 = (v7118 >> (zext<64>(extract<7:0>(v7127)) & 0x3f))
   t81 = (v7125 ^ v7134)
   t82 = (v7154 * v7110)
   t83 = (v7161 ^ v7108)
   t84 = (v7172 * v7165)
   t85 = (v7178 ^ v7108)
   t86 = (v7180 ^ v7174)
   t87 = (v7205 * v7165)
   t88 = (v7211 ^ v7207)
   t89 = (v7231 * v7165)
   t90 = (v7237 * v7165)
   t91 = (v7243 ^ v7108)
   t92 = (v7245 ^ v7239)
   t93 = (v7259 ^ v7233)
   t94 = (v7279 * v7165)
   t95 = (v7285 - v7281)
   t96 = (v7295 * v7165)
   t97 = (v7301 - v7297)
   t98 = (v7311 * v7165)
   t99 = (v7317 - v7313)
  t100 = (v7327 * v7165)
  t101 = (v7344 - v7340)
  t102 = zext<?>(v7363)
  t103 = zext<?>(v7368)
  t104 = extract<63:56>(v2048)
  t105 = extract<55:48>(v2048)
  t106 = extract<47:40>(v2048)
  t107 = extract<39:32>(v2048)
  t108 = extract<31:24>(v2048)
  t109 = extract<23:16>(v2048)
  t110 = extract<15:8>(v2048)
  t111 = extract<63:56>(v2050)
  t112 = extract<55:48>(v2050)
  t113 = extract<47:40>(v2050)
  t114 = extract<39:32>(v2050)
  t115 = extract<31:24>(v2050)
  t116 = extract<23:16>(v2050)
  t117 = extract<15:8>(v2050)
  t118 = extract<63:56>(v2054)
  t119 = extract<55:48>(v2054)
  t120 = extract<47:40>(v2054)
  t121 = extract<39:32>(v2054)
  t122 = extract<31:24>(v2054)
  t123 = extract<23:16>(v2054)
  t124 = extract<15:8>(v2054)
  t125 = extract<63:56>(v2058)
  t126 = extract<55:48>(v2058)
  t127 = extract<47:40>(v2058)
  t128 = extract<39:32>(v2058)
  t129 = extract<31:24>(v2058)
  t130 = extract<23:16>(v2058)
  t131 = extract<15:8>(v2058)
  t132 = extract<63:56>(v2056)
  t133 = extract<55:48>(v2056)
  t134 = extract<47:40>(v2056)
  t135 = extract<39:32>(v2056)
  t136 = extract<31:24>(v2056)
  t137 = extract<23:16>(v2056)
  t138 = extract<15:8>(v2056)
  t139 = extract<63:56>(v2051)
  t140 = extract<55:48>(v2051)
  t141 = extract<47:40>(v2051)
  t142 = extract<39:32>(v2051)
  t143 = extract<31:24>(v2051)
  t144 = extract<23:16>(v2051)
  t145 = extract<15:8>(v2051)
  t146 = extract<63:56>(v2053)
  t147 = extract<55:48>(v2053)
  t148 = extract<47:40>(v2053)
  t149 = extract<39:32>(v2053)
  t150 = extract<31:24>(v2053)
  t151 = extract<23:16>(v2053)
  t152 = extract<15:8>(v2053)
  t153 = extract<63:56>(v2055)
  t154 = extract<55:48>(v2055)
  t155 = extract<47:40>(v2055)
  t156 = extract<39:32>(v2055)
  t157 = extract<31:24>(v2055)
  t158 = extract<23:16>(v2055)
  t159 = extract<15:8>(v2055)
  t160 = extract<63:56>(v2057)
  t161 = extract<55:48>(v2057)
  t162 = extract<47:40>(v2057)
  t163 = extract<39:32>(v2057)
  t164 = extract<31:24>(v2057)
  t165 = extract<23:16>(v2057)
  t166 = extract<15:8>(v2057)
  t167 = extract<63:56>(v2403)
  t168 = extract<55:48>(v2403)
  t169 = extract<47:40>(v2403)
  t170 = extract<39:32>(v2403)
  t171 = extract<31:24>(v2403)
  t172 = extract<23:16>(v2403)
  t173 = extract<15:8>(v2403)
  t174 = extract<63:56>(v2059)
  t175 = extract<55:48>(v2059)
  t176 = extract<47:40>(v2059)
  t177 = extract<39:32>(v2059)
  t178 = extract<31:24>(v2059)
  t179 = extract<23:16>(v2059)
  t180 = extract<15:8>(v2059)
  t181 = extract<63:56>(v2049)
  t182 = extract<55:48>(v2049)
  t183 = extract<47:40>(v2049)
  t184 = extract<39:32>(v2049)
  t185 = extract<31:24>(v2049)
  t186 = extract<23:16>(v2049)
  t187 = extract<15:8>(v2049)
  t188 = extract<63:56>(v4585)
  t189 = extract<55:48>(v4585)
  t190 = extract<47:40>(v4585)
  t191 = extract<39:32>(v4585)
  t192 = extract<31:24>(v4585)
  t193 = extract<23:16>(v4585)
  t194 = extract<15:8>(v4585)
  t195 = extract<63:56>(v4600)
  t196 = extract<55:48>(v4600)
  t197 = extract<47:40>(v4600)
  t198 = extract<39:32>(v4600)
  t199 = extract<31:24>(v4600)
  t200 = extract<23:16>(v4600)
  t201 = extract<15:8>(v4600)
  t202 = extract<63:56>(v4613)
  t203 = extract<55:48>(v4613)
  t204 = extract<47:40>(v4613)
  t205 = extract<39:32>(v4613)
  t206 = extract<31:24>(v4613)
  t207 = extract<23:16>(v4613)
  t208 = extract<15:8>(v4613)
  t209 = (v5103 - v5110)
  t210 = (extract<31:0>(v5792) & 0x1ec4bf9)
  t211 = (v5776 - v5760)
  t212 = (extract<31:0>(v5785) + zext<?>(v5809))
  t213 = (v5776 - v5824)
  t214 = (v5815 - (v5799 + zext<?>(v5833)))
  t215 = (v5839 + 0x8f625fc)
  t216 = extract<63:56>(v6517)
  t217 = extract<55:48>(v6517)
  t218 = extract<47:40>(v6517)
  t219 = extract<39:32>(v6517)
  t220 = extract<31:24>(v6517)
  t221 = extract<23:16>(v6517)
  t222 = extract<15:8>(v6517)
  t223 = extract<63:56>(v6636)
  t224 = extract<55:48>(v6636)
  t225 = extract<47:40>(v6636)
  t226 = extract<39:32>(v6636)
  t227 = extract<31:24>(v6636)
  t228 = extract<23:16>(v6636)
  t229 = extract<15:8>(v6636)
  t230 = extract<63:56>(v6756)
  t231 = extract<55:48>(v6756)
  t232 = extract<47:40>(v6756)
  t233 = extract<39:32>(v6756)
  t234 = extract<31:24>(v6756)
  t235 = extract<23:16>(v6756)
  t236 = extract<15:8>(v6756)
  t237 = extract<63:56>(v6962)
  t238 = extract<55:48>(v6962)
  t239 = extract<47:40>(v6962)
  t240 = extract<39:32>(v6962)
  t241 = extract<31:24>(v6962)
  t242 = extract<23:16>(v6962)
  t243 = extract<15:8>(v6962)
  t244 = extract<63:56>(v6938)
  t245 = extract<55:48>(v6938)
  t246 = extract<47:40>(v6938)
  t247 = extract<39:32>(v6938)
  t248 = extract<31:24>(v6938)
  t249 = extract<23:16>(v6938)
  t250 = extract<15:8>(v6938)
  t251 = extract<63:56>(v6960)
  t252 = extract<55:48>(v6960)
  t253 = extract<47:40>(v6960)
  t254 = extract<39:32>(v6960)
  t255 = extract<31:24>(v6960)
  t256 = extract<23:16>(v6960)
  t257 = extract<15:8>(v6960)
  t258 = extract<63:56>(v6946)
  t259 = extract<55:48>(v6946)
  t260 = extract<47:40>(v6946)
  t261 = extract<39:32>(v6946)
  t262 = extract<31:24>(v6946)
  t263 = extract<23:16>(v6946)
  t264 = extract<15:8>(v6946)
  t265 = extract<63:56>(v6978)
  t266 = extract<55:48>(v6978)
  t267 = extract<47:40>(v6978)
  t268 = extract<39:32>(v6978)
  t269 = extract<31:24>(v6978)
  t270 = extract<23:16>(v6978)
  t271 = extract<15:8>(v6978)
  t272 = extract<63:56>(v6968)
  t273 = extract<55:48>(v6968)
  t274 = extract<47:40>(v6968)
  t275 = extract<39:32>(v6968)
  t276 = extract<31:24>(v6968)
  t277 = extract<23:16>(v6968)
  t278 = extract<15:8>(v6968)
  t279 = extract<63:56>(v6976)
  t280 = extract<55:48>(v6976)
  t281 = extract<47:40>(v6976)
  t282 = extract<39:32>(v6976)
  t283 = extract<31:24>(v6976)
  t284 = extract<23:16>(v6976)
  t285 = extract<15:8>(v6976)
  t286 = -(v6982)
  t287 = extract<63:56>(v7187)
  t288 = extract<55:48>(v7187)
  t289 = extract<47:40>(v7187)
  t290 = extract<39:32>(v7187)
  t291 = extract<31:24>(v7187)
  t292 = extract<23:16>(v7187)
  t293 = extract<15:8>(v7187)
  t294 = extract<63:56>(v7213)
  t295 = extract<55:48>(v7213)
  t296 = extract<47:40>(v7213)
  t297 = extract<39:32>(v7213)
  t298 = extract<31:24>(v7213)
  t299 = extract<23:16>(v7213)
  t300 = extract<15:8>(v7213)
  t301 = extract<63:56>(v7261)
  t302 = extract<55:48>(v7261)
  t303 = extract<47:40>(v7261)
  t304 = extract<39:32>(v7261)
  t305 = extract<31:24>(v7261)
  t306 = extract<23:16>(v7261)
  t307 = extract<15:8>(v7261)
  t308 = extract<63:56>(v7165)
  t309 = extract<55:48>(v7165)
  t310 = extract<47:40>(v7165)
  t311 = extract<39:32>(v7165)
  t312 = extract<31:24>(v7165)
  t313 = extract<23:16>(v7165)
  t314 = extract<15:8>(v7165)
  t315 = -(v7152)
  t316 = (extract<31:0>(v7165) * 0xc87a45c3)
  t317 = (v7363 ^ 0xa1ec6e9c)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423899d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ebb596: mov rbp, rsp
    rbp = v2770;

    // 0x140ebb5a0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140ebb5af: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140ebb5be: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140ebb5dd: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140ebb609: imul rax, rdi
    rax = v2881;

    // 0x140ebb639: mov r10, r8
    r10 = v2940;

    // 0x140ebb64d: mov r8, rdx
    r8 = v2818;

    // 0x140ebb650: mov rdx, rsi
    rdx = v2805;

    // 0x140ebb66d: add r11, rax
    r11 = v2889;

    // 0x140ebb689: mov rsi, rcx
    rsi = v3042;

    // 0x140ebb699: mov r15, r13
    r15 = v2850;

    // 0x140ebb6ad: mov rdx, r9
    rdx = v3093;

    // 0x140ebb6bb: mov rcx, r10
    rcx = v3106;

    // 0x140ebb6cd: add rcx, rax
    rcx = v3119;

    // 0x140ebb6d0: mov rdi, rcx
    rdi = v3134;

    // 0x140ebb6d3: add rcx, rdx
    rcx = v3099;

    // 0x140ebb730: mov r14, rcx
    r14 = v3144;

    // 0x140ebb742: mov r8, r12
    r8 = v3247;

    // 0x140ebb7a5: mov rax, qword ptr [rbp - 0x18]
    rax = v2850;

    // 0x140ebb7ce: mov r15, r12
    r15 = v3247;

    // 0x140ebb7d7: mov r9, qword ptr [rbp - 0x28]
    r9 = v3229;

    // 0x140ebb836: mov rcx, r15
    rcx = v3668;

    // 0x140ebb856: mov rax, qword ptr [rbp - 0x38]
    rax = v3198;

    // 0x140ebb864: mov rdx, rax
    rdx = v3812;

    // 0x140ebb89d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2850;

    // 0x140ebb8a1: mov rsi, r10
    rsi = v3879;

    // 0x140ebb8a4: xor rsi, rdx
    rsi = v3877;

    // 0x140ebb8ab: mov rcx, rsi
    rcx = v3890;

    // 0x140ebb8b2: mov rdi, rsi
    rdi = v3890;

    // 0x140ebb8bc: add r13, rax
    r13 = v3865;

    // 0x140ebb8c6: mov r9, rdi
    r9 = v3934;

    // 0x140ebb8d3: mov rsi, r10
    rsi = v3879;

    // 0x140ebb8d6: xor rsi, rax
    rsi = v3940;

    // 0x140ebb8dd: mov rcx, rsi
    rcx = v3951;

    // 0x140ebb8e4: mov rdx, rsi
    rdx = v3951;

    // 0x140ebb8fb: mov r8, r10
    r8 = v3879;

    // 0x140ebb8fe: xor r8, rdi
    r8 = v3987;

    // 0x140ebb905: mov rcx, r8
    rcx = v3998;

    // 0x140ebb90c: mov rsi, r8
    rsi = v3998;

    // 0x140ebb92e: mov rdi, r10
    rdi = v3879;

    // 0x140ebb931: xor rdi, rax
    rdi = v4049;

    // 0x140ebb938: mov rcx, rdi
    rcx = v4060;

    // 0x140ebb93f: mov r8, rdi
    r8 = v4060;

    // 0x140ebb96d: mov rax, r10
    rax = v3879;

    // 0x140ebb970: mov r8, r10
    r8 = v3879;

    // 0x140ebb9ad: mov r9, r10
    r9 = v3879;

    // 0x140ebb9b0: xor r9, rdi
    r9 = v4198;

    // 0x140ebb9b7: mov rcx, r9
    rcx = v4209;

    // 0x140ebb9be: mov r10, r9
    r10 = v4209;

    // 0x140ebb9e9: mov rbx, rcx
    rbx = v4270;

    // 0x140ebb9fa: mov r9, rax
    r9 = v4125;

    // 0x140ebb9fd: xor r9, rdi
    r9 = v4290;

    // 0x140ebba04: mov rcx, r9
    rcx = v4301;

    // 0x140ebba0b: mov rsi, r9
    rsi = v4301;

    // 0x140ebba1f: mov r11, rax
    r11 = v4125;

    // 0x140ebba22: xor r11, r10
    r11 = v4330;

    // 0x140ebba29: mov rcx, r11
    rcx = v4341;

    // 0x140ebba30: mov rdx, r11
    rdx = v4341;

    // 0x140ebba62: mov r11, rax
    r11 = v4125;

    // 0x140ebba65: mov r9, rax
    r9 = v4125;

    // 0x140ebba68: xor r9, rsi
    r9 = v4408;

    // 0x140ebba6f: mov rcx, r9
    rcx = v4421;

    // 0x140ebba76: mov r10, r9
    r10 = v4421;

    // 0x140ebba9b: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2964;

    // 0x140ebbaa5: mov rax, qword ptr [rbp - 0x20]
    rax = v2837;

    // 0x140ebbaba: sub rsi, r14
    rsi = v4505;

    // 0x140ebbabd: imul rsi, r8
    rsi = v4507;

    // 0x140ebbad1: mov r10, r11
    r10 = v4410;

    // 0x140ebbad4: mov r8, r11
    r8 = v4410;

    // 0x140ebbad7: xor r10, rdi
    r10 = v4528;

    // 0x140ebbade: mov rcx, r10
    rcx = v4541;

    // 0x140ebbae5: mov r11, r10
    r11 = v4541;

    // 0x140ebbaef: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x140ebbaf3: mov r9, qword ptr [rcx]
    r9 = v2710;

    // 0x140ebbafa: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x140ebbb02: mov r9, qword ptr [rcx + 0x50]
    r9 = v2054;

    // 0x140ebbb06: mov r12, qword ptr [rcx + 0x100]
    r12 = v2055;

    // 0x140ebbb14: mov r12, qword ptr [rcx + 0x170]
    r12 = v2049;

    // 0x140ebbb22: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3154;

    // 0x140ebbb26: mov r12, qword ptr [rbp - 0x48]
    r12 = v3181;

    // 0x140ebbb55: mov r11, rdi
    r11 = v4682;

    // 0x140ebbb66: xor r8, rdi
    r8 = v4702;

    // 0x140ebbb6d: mov rcx, r8
    rcx = v4711;

    // 0x140ebbb74: mov rax, r8
    rax = v4711;

    // 0x140ebbb8f: add rsi, r14
    rsi = v4515;

    // 0x140ebbb92: mov rcx, rax
    rcx = v4751;

    // 0x140ebbbaf: mov r10, r9
    r10 = v4598;

    // 0x140ebbbb2: xor r10, r8
    r10 = t1;

    // 0x140ebbbb5: imul r10, r8
    r10 = t2;

    // 0x140ebbbb9: mov rcx, r10
    rcx = v4808;

    // 0x140ebbbbc: shr rcx, 0x3c
    rcx = t3;

    // 0x140ebbbc0: mov rdi, r10
    rdi = v4808;

    // 0x140ebbbc3: shr rdi, 0x20
    rdi = t4;

    // 0x140ebbbc7: shr rdi, cl
    rdi = t5;

    // 0x140ebbbce: add rdx, rsi
    rdx = v4769;

    // 0x140ebbbd1: xor rdi, r10
    rdi = t6;

    // 0x140ebbbd4: imul rdi, r8
    rdi = t7;

    // 0x140ebbbe2: mov r10, r9
    r10 = v4598;

    // 0x140ebbbe5: xor r10, r8
    r10 = t8;

    // 0x140ebbbe8: imul r10, r8
    r10 = t9;

    // 0x140ebbbec: mov rcx, r10
    rcx = v4871;

    // 0x140ebbbef: shr rcx, 0x3c
    rcx = t10;

    // 0x140ebbbf3: mov rsi, r10
    rsi = v4871;

    // 0x140ebbbf6: shr rsi, 0x20
    rsi = t11;

    // 0x140ebbbfa: shr rsi, cl
    rsi = t12;

    // 0x140ebbbfd: xor rsi, r10
    rsi = t13;

    // 0x140ebbc00: imul rsi, r8
    rsi = t14;

    // 0x140ebbc04: xor rdi, rsi
    rdi = t15;

    // 0x140ebbc11: mov r10, r9
    r10 = v4598;

    // 0x140ebbc14: xor r10, r8
    r10 = t16;

    // 0x140ebbc17: imul r10, r8
    r10 = t17;

    // 0x140ebbc1b: mov rcx, r10
    rcx = v4929;

    // 0x140ebbc1e: shr rcx, 0x3c
    rcx = t18;

    // 0x140ebbc22: mov r11, r10
    r11 = v4929;

    // 0x140ebbc25: shr r11, 0x20
    r11 = t19;

    // 0x140ebbc29: shr r11, cl
    r11 = t20;

    // 0x140ebbc36: xor rcx, rdi
    rcx = t21;

    // 0x140ebbc39: xor r11, r10
    r11 = t22;

    // 0x140ebbc3c: imul r11, r8
    r11 = t23;

    // 0x140ebbc40: xor r11, rsi
    r11 = t24;

    // 0x140ebbc4d: xor rdi, r11
    rdi = t25;

    // 0x140ebbc53: mov r13, r15
    r13 = v4481;

    // 0x140ebbc56: mov r11, qword ptr [rbp - 0x10]
    r11 = v2940;

    // 0x140ebbc71: mov r10, r8
    r10 = v5009;

    // 0x140ebbc78: or rdi, rcx
    rdi = t26;

    // 0x140ebbc7b: sete bl
    rbx = t27;

    // 0x140ebbc8b: mov r11, r9
    r11 = v4598;

    // 0x140ebbc8e: xor r11, rdi
    r11 = t28;

    // 0x140ebbc91: imul r11, rdi
    r11 = t29;

    // 0x140ebbc95: mov rcx, r11
    rcx = v5063;

    // 0x140ebbc98: shr rcx, 0x3c
    rcx = t30;

    // 0x140ebbc9c: mov r14, r11
    r14 = v5063;

    // 0x140ebbc9f: shr r14, 0x20
    r14 = t31;

    // 0x140ebbca3: shr r14, cl
    r14 = t32;

    // 0x140ebbca6: xor r14, r11
    r14 = t33;

    // 0x140ebbca9: imul r14, rdi
    r14 = t34;

    // 0x140ebbcad: xor r14, rsi
    r14 = t35;

    // 0x140ebbcc4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4139;

    // 0x140ebbccc: sete r12b
    r12 = t36;

    // 0x140ebbcda: mov r11, r9
    r11 = v4598;

    // 0x140ebbcdd: xor r11, rax
    r11 = t37;

    // 0x140ebbce0: imul r11, rax
    r11 = t38;

    // 0x140ebbce4: mov rcx, r11
    rcx = v5146;

    // 0x140ebbce7: shr rcx, 0x3c
    rcx = t39;

    // 0x140ebbceb: mov rdi, r11
    rdi = v5146;

    // 0x140ebbcee: shr rdi, 0x20
    rdi = t40;

    // 0x140ebbcf2: shr rdi, cl
    rdi = t41;

    // 0x140ebbcff: xor rdi, r11
    rdi = t42;

    // 0x140ebbd02: imul rdi, rax
    rdi = t43;

    // 0x140ebbd06: xor rdi, rsi
    rdi = t44;

    // 0x140ebbd09: sub rdi, rdx
    rdi = t45;

    // 0x140ebbd0c: sub rdi, r10
    rdi = v5213;

    // 0x140ebbd19: mov rbx, r15
    rbx = v5131;

    // 0x140ebbd1c: xor rbx, r11
    rbx = v5229;

    // 0x140ebbd23: mov rcx, rbx
    rcx = v5240;

    // 0x140ebbd2a: mov rax, rbx
    rax = v5240;

    // 0x140ebbd3e: add rsi, rdi
    rsi = t46;

    // 0x140ebbd52: mov r11, r15
    r11 = v5131;

    // 0x140ebbd55: xor r11, rdi
    r11 = v5290;

    // 0x140ebbd5c: mov rcx, r11
    rcx = v5301;

    // 0x140ebbd63: mov rbx, r11
    rbx = v5301;

    // 0x140ebbd8e: mov rbx, r15
    rbx = v5131;

    // 0x140ebbd91: xor rbx, r11
    rbx = v5357;

    // 0x140ebbd98: mov rcx, rbx
    rcx = v5368;

    // 0x140ebbd9f: mov r14, rbx
    r14 = v5368;

    // 0x140ebbdc7: mov r11, qword ptr [rbp - 8]
    r11 = v3042;

    // 0x140ebbdce: sub r8, r10
    r8 = v5009;

    // 0x140ebbdd1: sub r8, rsi
    r8 = v5439;

    // 0x140ebbdf2: mov r11, r15
    r11 = v5131;

    // 0x140ebbdf5: mov r12, r15
    r12 = v5131;

    // 0x140ebbdf8: xor r11, rdi
    r11 = v5488;

    // 0x140ebbdff: mov rcx, r11
    rcx = v5501;

    // 0x140ebbe06: mov r14, r11
    r14 = v5501;

    // 0x140ebbe3e: mov rbx, r12
    rbx = v5492;

    // 0x140ebbe41: xor rbx, r11
    rbx = v5576;

    // 0x140ebbe48: mov rcx, rbx
    rcx = v5587;

    // 0x140ebbe4f: mov rdi, rbx
    rdi = v5587;

    // 0x140ebbe56: shr rdi, cl
    rdi = v5602;

    // 0x140ebbe63: mov rax, rdi
    rax = v5627;

    // 0x140ebbe69: sub rax, r10
    rax = v5636;

    // 0x140ebbe6c: sub rax, rsi
    rax = v5644;

    // 0x140ebbe6f: sub rax, r8
    rax = v5652;

    // 0x140ebbe83: add rdx, r10
    rdx = v5678;

    // 0x140ebbe86: add rdx, rsi
    rdx = v5686;

    // 0x140ebbe89: add rdx, r8
    rdx = v5694;

    // 0x140ebbe9d: add rax, rcx
    rax = v5712;

    // 0x140ebbeae: and rcx, r9
    rcx = t47;

    // 0x140ebbeb1: add rcx, rcx
    rcx = t48;

    // 0x140ebbebe: lea rax, [r9 + rdx]
    rax = t49;

    // 0x140ebbec2: mov rsi, rax
    rsi = v5762;

    // 0x140ebbec5: sub rax, rcx
    rax = t50;

    // 0x140ebbed2: and rsi, r8
    rsi = t51;

    // 0x140ebbed5: mov rcx, r9
    rcx = v4598;

    // 0x140ebbed8: shr rcx, 0x24
    rcx = t52;

    // 0x140ebbedc: shr r9, 0x23
    r9 = t53;

    // 0x140ebbee0: and r9d, 0x1ec4bf9
    r9 = t54;

    // 0x140ebbeea: adc ecx, 0
    rcx = t55;

    // 0x140ebbeed: and rax, r8
    rax = t56;

    // 0x140ebbef3: sbb ecx, r9d
    rcx = t57;

    // 0x140ebbef6: add ecx, 0x8f625fc
    rcx = t58;

    // 0x140ebbefc: shl rcx, 0x24
    rcx = t59;

    // 0x140ebbf00: or rcx, rax
    rcx = t60;

    // 0x140ebbf0d: imul r14, rcx
    r14 = t61;

    // 0x140ebbf11: mov rax, qword ptr [rbp - 0x78]
    rax = v4585;

    // 0x140ebbf15: sub rcx, rax
    rcx = t62;

    // 0x140ebbf18: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4487;

    // 0x140ebbf1c: imul rcx, rdx
    rcx = v5879;

    // 0x140ebbf20: sub r14, rax
    r14 = t63;

    // 0x140ebbf23: sub r14, rcx
    r14 = t64;

    // 0x140ebbf26: mov r10, qword ptr [rbp - 0x20]
    r10 = v4682;

    // 0x140ebbf2e: add r14, rcx
    r14 = v5889;

    // 0x140ebbf52: or r11, qword ptr [rbp - 0x68]
    r11 = v2910;

    // 0x140ebbf56: mov rax, qword ptr [rbp - 0x58]
    rax = v3676;

    // 0x140ebbf5e: mov r8, qword ptr [rbp - 0x60]
    r8 = v3394;

    // 0x140ebbf72: mov rax, qword ptr [rbp - 0xa8]
    rax = v3766;

    // 0x140ebbf93: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2850;

    // 0x140ebbf97: sub rax, rcx
    rax = v6016;

    // 0x140ebbf9a: mov r9, qword ptr [rbp - 0x50]
    r9 = v5017;

    // 0x140ebbfa2: add rcx, rax
    rcx = v6032;

    // 0x140ebbfa5: sub r8, rcx
    r8 = v6007;

    // 0x140ebbfa8: mov r13, qword ptr [rbp - 0x40]
    r13 = v5177;

    // 0x140ebbfb0: mov rsi, r12
    rsi = v5492;

    // 0x140ebbfb3: sub rsi, rcx
    rsi = v6058;

    // 0x140ebbfb6: add rcx, r8
    rcx = v6054;

    // 0x140ebbfbd: sub rsi, r8
    rsi = v6060;

    // 0x140ebbfc4: add r8, rax
    r8 = v6032;

    // 0x140ebbfd8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4270;

    // 0x140ebbfe0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4751;

    // 0x140ebbfe7: sub rsi, rax
    rsi = v6130;

    // 0x140ebbffb: add rbx, rax
    rbx = v6126;

    // 0x140ebbffe: or r11, r13
    r11 = v5956;

    // 0x140ebc001: mov r12, r13
    r12 = v6052;

    // 0x140ebc01c: add rcx, rax
    rcx = v6177;

    // 0x140ebc01f: imul rcx, rdx
    rcx = v6179;

    // 0x140ebc03b: sub rax, r13
    rax = v6202;

    // 0x140ebc04c: mov rcx, r9
    rcx = v6030;

    // 0x140ebc057: sub rax, rdx
    rax = v6224;

    // 0x140ebc067: mov rdx, r12
    rdx = v6169;

    // 0x140ebc06e: or rdx, rcx
    rdx = v6236;

    // 0x140ebc071: mov r12, rdx
    r12 = v6277;

    // 0x140ebc078: mov rdx, rcx
    rdx = v6236;

    // 0x140ebc085: sub rcx, rbx
    rcx = v6299;

    // 0x140ebc08c: sub rdi, rbx
    rdi = v5627;

    // 0x140ebc08f: add rbx, rcx
    rbx = v6309;

    // 0x140ebc092: sub rdi, rcx
    rdi = v6313;

    // 0x140ebc09f: sub rdx, rbx
    rdx = v6337;

    // 0x140ebc0a2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5455;

    // 0x140ebc0aa: sub rdi, rdx
    rdi = v6329;

    // 0x140ebc0ba: sub rax, r9
    rax = v6253;

    // 0x140ebc0c4: sub rax, r10
    rax = v6371;

    // 0x140ebc0d4: mov rax, qword ptr [rbp - 8]
    rax = v6087;

    // 0x140ebc0e0: add r8, rax
    r8 = v6411;

    // 0x140ebc0f2: or r15, rcx
    r15 = v6347;

    // 0x140ebc0ff: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4585;

    // 0x140ebc103: imul rax, rcx
    rax = t65;

    // 0x140ebc107: add rcx, r14
    rcx = t66;

    // 0x140ebc10a: sub rax, r14
    rax = t67;

    // 0x140ebc10d: neg r14
    r14 = t68;

    // 0x140ebc114: add rcx, r14
    rcx = v6469;

    // 0x140ebc117: sub rax, r14
    rax = v6477;

    // 0x140ebc11e: add rax, rcx
    rax = v6497;

    // 0x140ebc121: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x140ebc125: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5724;

    // 0x140ebc132: or r11, r15
    r11 = v6162;

    // 0x140ebc13f: imul rax, r11
    rax = v6558;

    // 0x140ebc150: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2792;

    // 0x140ebc157: imul rcx, r14
    rcx = v6574;

    // 0x140ebc163: mov rax, qword ptr [rbp - 0x18]
    rax = v6068;

    // 0x140ebc167: add rax, qword ptr [rbp - 8]
    rax = v6411;

    // 0x140ebc16b: add r8, rax
    r8 = v6593;

    // 0x140ebc180: imul rax, r11
    rax = v6620;

    // 0x140ebc191: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v4600;

    // 0x140ebc1ab: mov rcx, r14
    rcx = v6574;

    // 0x140ebc1b2: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4613;

    // 0x140ebc1b9: sub rcx, r11
    rcx = t69;

    // 0x140ebc1bc: add rcx, qword ptr [rbp - 0x90]
    rcx = t70;

    // 0x140ebc1cd: add r8, rcx
    r8 = t71;

    // 0x140ebc1d0: imul r8, qword ptr [rbp - 0x28]
    r8 = v6679;

    // 0x140ebc1d5: sub rax, r11
    rax = t72;

    // 0x140ebc1d8: sub rax, r8
    rax = t73;

    // 0x140ebc1e5: add rcx, rax
    rcx = t74;

    // 0x140ebc1ed: add rcx, r8
    rcx = v6687;

    // 0x140ebc1f0: or r15, qword ptr [rbp - 0x58]
    r15 = v6277;

    // 0x140ebc1f4: add r11, rcx
    r11 = t75;

    // 0x140ebc1f7: neg rcx
    rcx = t76;

    // 0x140ebc1fe: add rcx, r11
    rcx = v6736;

    // 0x140ebc209: add rbx, qword ptr [rbp - 0x38]
    rbx = v4572;

    // 0x140ebc20d: add rbx, rdx
    rbx = v6775;

    // 0x140ebc21d: add rax, rsi
    rax = v6793;

    // 0x140ebc237: add rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x140ebc242: add rax, r13
    rax = v6834;

    // 0x140ebc245: add rax, qword ptr [rbp - 0x60]
    rax = v6842;

    // 0x140ebc249: add rax, r9
    rax = v6850;

    // 0x140ebc24c: add rax, r10
    rax = v6858;

    // 0x140ebc24f: add rax, rdi
    rax = v6866;

    // 0x140ebc26a: pop rbp
    rbp = v2057;

    // 0x14039e670: mov rsp, r12
    rsp = v6525;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6517;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6601;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6636;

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
    rdx = v6756;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140222df7: sub rsp, 0x48
    rsp = 0x7fff001fef70;

    // 0x140222dfb: mov rax, rcx
    rax = v6926;

    // 0x140222dfe: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140222e08: imul rcx, r8
    rcx = t77;

    // 0x140222e0c: mov r9, rcx
    r9 = v7112;

    // 0x140222e0f: shr r9, 0x20
    r9 = t78;

    // 0x140222e13: mov r10, rcx
    r10 = v7112;

    // 0x140222e16: shr rcx, 0x3c
    rcx = t79;

    // 0x140222e1a: shr r9, cl
    r9 = t80;

    // 0x140222e1d: mov rdi, qword ptr [rdx]
    rdi = 0x0;

    // 0x140222e29: mov rsi, rdx
    rsi = v6982;

    // 0x140222e2c: xor r10, r9
    r10 = t81;

    // 0x140222e2f: imul r10, r8
    r10 = t82;

    // 0x140222e33: xor r10, rax
    r10 = t83;

    // 0x140222e40: imul rcx, r10
    rcx = t84;

    // 0x140222e4e: xor rdx, rax
    rdx = t85;

    // 0x140222e51: xor rdx, rcx
    rdx = t86;

    // 0x140222e63: imul rcx, r10
    rcx = t87;

    // 0x140222e71: xor rdx, rcx
    rdx = t88;

    // 0x140222e83: imul rcx, r10
    rcx = t89;

    // 0x140222e91: imul rdx, r10
    rdx = t90;

    // 0x140222e9f: xor r14, rax
    r14 = t91;

    // 0x140222ea2: xor r14, rdx
    r14 = t92;

    // 0x140222eaf: xor rax, rcx
    rax = t93;

    // 0x140222ec1: imul rax, r10
    rax = t94;

    // 0x140222ecc: sub r12, rax
    r12 = t95;

    // 0x140222ed9: imul rax, r10
    rax = t96;

    // 0x140222ee4: sub r13, rax
    r13 = t97;

    // 0x140222ef1: imul rax, r10
    rax = t98;

    // 0x140222efc: sub rbx, rax
    rbx = t99;

    // 0x140222f0e: imul rax, r10
    rax = t100;

    // 0x140222f19: sub rbp, rax
    rbp = t101;

    // 0x140222f93: imul ecx, dword ptr [rsp + 0x28], 0xc87a45c3
    rcx = t102;

    // 0x140222f9b: xor ecx, 0xa1ec6e9c
    rcx = t103;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t104;
    *(uint8_t*)0x7fff001fee4e = t105;
    *(uint8_t*)0x7fff001fee4d = t106;
    *(uint8_t*)0x7fff001fee4c = t107;
    *(uint8_t*)0x7fff001fee4b = t108;
    *(uint8_t*)0x7fff001fee4a = t109;
    *(uint8_t*)0x7fff001fee49 = t110;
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
    *(uint8_t*)0x7fff001fee77 = t111;
    *(uint8_t*)0x7fff001fee76 = t112;
    *(uint8_t*)0x7fff001fee75 = t113;
    *(uint8_t*)0x7fff001fee74 = t114;
    *(uint8_t*)0x7fff001fee73 = t115;
    *(uint8_t*)0x7fff001fee72 = t116;
    *(uint8_t*)0x7fff001fee71 = t117;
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
    *(uint8_t*)0x7fff001fee97 = t118;
    *(uint8_t*)0x7fff001fee96 = t119;
    *(uint8_t*)0x7fff001fee95 = t120;
    *(uint8_t*)0x7fff001fee94 = t121;
    *(uint8_t*)0x7fff001fee93 = t122;
    *(uint8_t*)0x7fff001fee92 = t123;
    *(uint8_t*)0x7fff001fee91 = t124;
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
    *(uint8_t*)0x7fff001feecf = t125;
    *(uint8_t*)0x7fff001feece = t126;
    *(uint8_t*)0x7fff001feecd = t127;
    *(uint8_t*)0x7fff001feecc = t128;
    *(uint8_t*)0x7fff001feecb = t129;
    *(uint8_t*)0x7fff001feeca = t130;
    *(uint8_t*)0x7fff001feec9 = t131;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t132;
    *(uint8_t*)0x7fff001fee26 = t133;
    *(uint8_t*)0x7fff001fee25 = t134;
    *(uint8_t*)0x7fff001fee24 = t135;
    *(uint8_t*)0x7fff001fee23 = t136;
    *(uint8_t*)0x7fff001fee22 = t137;
    *(uint8_t*)0x7fff001fee21 = t138;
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
    *(uint8_t*)0x7fff001fef2f = t139;
    *(uint8_t*)0x7fff001fef2e = t140;
    *(uint8_t*)0x7fff001fef2d = t141;
    *(uint8_t*)0x7fff001fef2c = t142;
    *(uint8_t*)0x7fff001fef2b = t143;
    *(uint8_t*)0x7fff001fef2a = t144;
    *(uint8_t*)0x7fff001fef29 = t145;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t146;
    *(uint8_t*)0x7fff001fef3e = t147;
    *(uint8_t*)0x7fff001fef3d = t148;
    *(uint8_t*)0x7fff001fef3c = t149;
    *(uint8_t*)0x7fff001fef3b = t150;
    *(uint8_t*)0x7fff001fef3a = t151;
    *(uint8_t*)0x7fff001fef39 = t152;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t153;
    *(uint8_t*)0x7fff001fef46 = t154;
    *(uint8_t*)0x7fff001fef45 = t155;
    *(uint8_t*)0x7fff001fef44 = t156;
    *(uint8_t*)0x7fff001fef43 = t157;
    *(uint8_t*)0x7fff001fef42 = t158;
    *(uint8_t*)0x7fff001fef41 = t159;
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
    *(uint8_t*)0x7fff001fef67 = t160;
    *(uint8_t*)0x7fff001fef66 = t161;
    *(uint8_t*)0x7fff001fef65 = t162;
    *(uint8_t*)0x7fff001fef64 = t163;
    *(uint8_t*)0x7fff001fef63 = t164;
    *(uint8_t*)0x7fff001fef62 = t165;
    *(uint8_t*)0x7fff001fef61 = t166;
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
    *(uint8_t*)0x7fff001fef97 = t167;
    *(uint8_t*)0x7fff001fef96 = t168;
    *(uint8_t*)0x7fff001fef95 = t169;
    *(uint8_t*)0x7fff001fef94 = t170;
    *(uint8_t*)0x7fff001fef93 = t171;
    *(uint8_t*)0x7fff001fef92 = t172;
    *(uint8_t*)0x7fff001fef91 = t173;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t174;
    *(uint8_t*)0x7fff001fef9e = t175;
    *(uint8_t*)0x7fff001fef9d = t176;
    *(uint8_t*)0x7fff001fef9c = t177;
    *(uint8_t*)0x7fff001fef9b = t178;
    *(uint8_t*)0x7fff001fef9a = t179;
    *(uint8_t*)0x7fff001fef99 = t180;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t181;
    *(uint8_t*)0x7fff001fefb6 = t182;
    *(uint8_t*)0x7fff001fefb5 = t183;
    *(uint8_t*)0x7fff001fefb4 = t184;
    *(uint8_t*)0x7fff001fefb3 = t185;
    *(uint8_t*)0x7fff001fefb2 = t186;
    *(uint8_t*)0x7fff001fefb1 = t187;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404689f7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423899e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423899f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ebb595: push rbp
    *(uint8_t*)0x7fff001fee37 = t160;
    *(uint8_t*)0x7fff001fee36 = t161;
    *(uint8_t*)0x7fff001fee35 = t162;
    *(uint8_t*)0x7fff001fee34 = t163;
    *(uint8_t*)0x7fff001fee33 = t164;
    *(uint8_t*)0x7fff001fee32 = t165;
    *(uint8_t*)0x7fff001fee31 = t166;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ebb5a8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140ebb5b7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x140ebb5d2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x54b5f983293672c;

    // 0x140ebb5d9: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x140ebb61a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf7fe8ca9e4c8c36d;

    // 0x140ebb621: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2910;

    // 0x140ebb632: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf7fe8ca9e4c8c36e;

    // 0x140ebb63c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x140ebb67c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x950052817d20edca;

    // 0x140ebb67f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x34;
    *(uint8_t*)0x7fff001fed96 = 0xfa;
    *(uint8_t*)0x7fff001fed95 = 0x57;
    *(uint8_t*)0x7fff001fed94 = 0xf8;
    *(uint8_t*)0x7fff001fed93 = 0x3d;
    *(uint8_t*)0x7fff001fed92 = 0xc4;
    *(uint8_t*)0x7fff001fed91 = 0xdb;
    *(uint64_t*)0x7fff001fed90 = v2964;

    // 0x140ebb68c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3042;

    // 0x140ebb695: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x140ebb6c9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3119;

    // 0x140ebb6de: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3154;

    // 0x140ebb6e9: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3181;

    // 0x140ebb6fa: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3198;

    // 0x140ebb6fe: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140ebb70f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3229;

    // 0x140ebb75d: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x5dd613;

    // 0x140ebb76e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3394;

    // 0x140ebb774: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ebb77b: cmp edi, esi
    *(bytes<0>*)<sym> = 0x7c66fd;

    // 0x140ebb7db: cmp qword ptr [rbp - 0x30], r9
    *(bytes<0>*)<sym> = v3119;

    // 0x140ebb7e3: cmp r12, r9
    *(bytes<0>*)<sym> = v3247;

    // 0x140ebb7f3: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x6ad462;

    // 0x140ebb811: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3676;

    // 0x140ebb81a: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ebb828: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ebb83b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3766;

    // 0x140ebb842: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x4c4d32;

    // 0x140ebb97f: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4139;

    // 0x140ebb986: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x51;
    *(uint8_t*)0x7fff001fed7e = 0xf9;
    *(uint8_t*)0x7fff001fed7d = 0x2d;
    *(uint8_t*)0x7fff001fed7c = 0x72;
    *(uint8_t*)0x7fff001fed7b = 0xd3;
    *(uint8_t*)0x7fff001fed7a = 0xfb;
    *(uint8_t*)0x7fff001fed79 = 0x95;
    *(uint64_t*)0x7fff001fed78 = v4154;

    // 0x140ebb9dc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x51aace5541ca73c9;

    // 0x140ebb9ec: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4270;

    // 0x140ebbaac: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4487;

    // 0x140ebbaf6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x28;
    *(uint8_t*)0x7fff001fedfe = 0xc8;
    *(uint8_t*)0x7fff001fedfd = 0x74;
    *(uint8_t*)0x7fff001fedfc = 0xad;
    *(uint8_t*)0x7fff001fedfb = 0xbb;
    *(uint8_t*)0x7fff001fedfa = 0x25;
    *(uint8_t*)0x7fff001fedf9 = 0x98;
    *(uint64_t*)0x7fff001fedf8 = v4572;

    // 0x140ebbafe: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t188;
    *(uint8_t*)0x7fff001fedbe = t189;
    *(uint8_t*)0x7fff001fedbd = t190;
    *(uint8_t*)0x7fff001fedbc = t191;
    *(uint8_t*)0x7fff001fedbb = t192;
    *(uint8_t*)0x7fff001fedba = t193;
    *(uint8_t*)0x7fff001fedb9 = t194;
    *(uint64_t*)0x7fff001fedb8 = v4585;

    // 0x140ebbb0d: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t195;
    *(uint8_t*)0x7fff001fed86 = t196;
    *(uint8_t*)0x7fff001fed85 = t197;
    *(uint8_t*)0x7fff001fed84 = t198;
    *(uint8_t*)0x7fff001fed83 = t199;
    *(uint8_t*)0x7fff001fed82 = t200;
    *(uint8_t*)0x7fff001fed81 = t201;
    *(uint64_t*)0x7fff001fed80 = v4600;

    // 0x140ebbb1b: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t202;
    *(uint8_t*)0x7fff001fed76 = t203;
    *(uint8_t*)0x7fff001fed75 = t204;
    *(uint8_t*)0x7fff001fed74 = t205;
    *(uint8_t*)0x7fff001fed73 = t206;
    *(uint8_t*)0x7fff001fed72 = t207;
    *(uint8_t*)0x7fff001fed71 = t208;
    *(uint64_t*)0x7fff001fed70 = v4613;

    // 0x140ebbb2a: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x2d;
    *(uint64_t*)0x7fff001ff008 = v3919;

    // 0x140ebbb44: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1adf853c8e5f1883;

    // 0x140ebbb58: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4682;

    // 0x140ebbb88: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xf4;
    *(uint8_t*)0x7fff001fed9e = 0xa7;
    *(uint8_t*)0x7fff001fed9d = 0x5b;
    *(uint8_t*)0x7fff001fed9c = 0xb4;
    *(uint8_t*)0x7fff001fed9b = 0x10;
    *(uint8_t*)0x7fff001fed9a = 0x29;
    *(uint8_t*)0x7fff001fed99 = 0xb8;
    *(uint64_t*)0x7fff001fed98 = v4751;

    // 0x140ebbc6d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5017;

    // 0x140ebbcbd: cmp r14, rcx
    *(bytes<0>*)<sym> = t209;

    // 0x140ebbcfb: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5177;

    // 0x140ebbdd7: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5455;

    // 0x140ebbe27: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa1f9d555675d733d;

    // 0x140ebbea0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x62;
    *(uint8_t*)0x7fff001fee26 = 0x69;
    *(uint8_t*)0x7fff001fee25 = 0x33;
    *(uint8_t*)0x7fff001fee24 = 0xdb;
    *(uint8_t*)0x7fff001fee23 = 0x13;
    *(uint8_t*)0x7fff001fee22 = 0xbc;
    *(uint8_t*)0x7fff001fee21 = 0xbe;
    *(uint64_t*)0x7fff001fee20 = v5724;

    // 0x140ebbee0: and r9d, 0x1ec4bf9
    *(bytes<0>*)<sym> = t210;

    // 0x140ebbee7: cmp rsi, rdx
    *(bytes<0>*)<sym> = t211;

    // 0x140ebbeea: adc ecx, 0
    *(bytes<0>*)<sym> = t212;

    // 0x140ebbef0: cmp rsi, rax
    *(bytes<0>*)<sym> = t213;

    // 0x140ebbef3: sbb ecx, r9d
    *(bytes<0>*)<sym> = t214;

    // 0x140ebbef6: add ecx, 0x8f625fc
    *(bytes<0>*)<sym> = t215;

    // 0x140ebbf3e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x50;
    *(uint8_t*)0x7fff001feda6 = 0xf;
    *(uint8_t*)0x7fff001feda5 = 0xc7;
    *(uint8_t*)0x7fff001feda4 = 0x2a;
    *(uint8_t*)0x7fff001feda3 = 0xdc;
    *(uint8_t*)0x7fff001feda2 = 0xbf;
    *(uint8_t*)0x7fff001feda1 = 0x56;
    *(uint64_t*)0x7fff001feda0 = v5925;

    // 0x140ebbfb9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6068;

    // 0x140ebbfc0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6087;

    // 0x140ebc023: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x55;
    *(uint8_t*)0x7fff001fedce = 0x34;
    *(uint8_t*)0x7fff001fedcd = 0x18;
    *(uint8_t*)0x7fff001fedcc = 0x3f;
    *(uint8_t*)0x7fff001fedcb = 0x3;
    *(uint8_t*)0x7fff001fedca = 0xa7;
    *(uint8_t*)0x7fff001fedc9 = 0xb;
    *(uint64_t*)0x7fff001fedc8 = v6187;

    // 0x140ebc053: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6238;

    // 0x140ebc074: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6277;

    // 0x140ebc0dc: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6411;

    // 0x140ebc129: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x62;
    *(uint8_t*)0x7fff001fee46 = 0x69;
    *(uint8_t*)0x7fff001fee45 = 0x33;
    *(uint8_t*)0x7fff001fee44 = 0xdb;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0xbe;
    *(uint64_t*)0x7fff001fee40 = v6527;

    // 0x140ebc12d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
    *(uint64_t*)0x7fff001fee48 = v6517;

    // 0x140ebc15b: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6576;

    // 0x140ebc16e: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6601;

    // 0x140ebc199: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t223;
    *(uint8_t*)0x7fff001fef46 = t224;
    *(uint8_t*)0x7fff001fef45 = t225;
    *(uint8_t*)0x7fff001fef44 = t226;
    *(uint8_t*)0x7fff001fef43 = t227;
    *(uint8_t*)0x7fff001fef42 = t228;
    *(uint8_t*)0x7fff001fef41 = t229;
    *(uint64_t*)0x7fff001fef40 = v6636;

    // 0x140ebc201: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
    *(uint64_t*)0x7fff001fefb0 = v6756;

    // 0x140ebc220: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6801;

    // 0x14039e673: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14039e678;

    // 0x14039e680: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14039e684;

    // 0x140222deb: push r15
    *(uint8_t*)0x7fff001feff7 = t237;
    *(uint8_t*)0x7fff001feff6 = t238;
    *(uint8_t*)0x7fff001feff5 = t239;
    *(uint8_t*)0x7fff001feff4 = t240;
    *(uint8_t*)0x7fff001feff3 = t241;
    *(uint8_t*)0x7fff001feff2 = t242;
    *(uint8_t*)0x7fff001feff1 = t243;
    *(uint64_t*)0x7fff001feff0 = v6962;

    // 0x140222ded: push r14
    *(uint8_t*)0x7fff001fefef = t244;
    *(uint8_t*)0x7fff001fefee = t245;
    *(uint8_t*)0x7fff001fefed = t246;
    *(uint8_t*)0x7fff001fefec = t247;
    *(uint8_t*)0x7fff001fefeb = t248;
    *(uint8_t*)0x7fff001fefea = t249;
    *(uint8_t*)0x7fff001fefe9 = t250;
    *(uint64_t*)0x7fff001fefe8 = v6938;

    // 0x140222def: push r13
    *(uint8_t*)0x7fff001fefe7 = t251;
    *(uint8_t*)0x7fff001fefe6 = t252;
    *(uint8_t*)0x7fff001fefe5 = t253;
    *(uint8_t*)0x7fff001fefe4 = t254;
    *(uint8_t*)0x7fff001fefe3 = t255;
    *(uint8_t*)0x7fff001fefe2 = t256;
    *(uint8_t*)0x7fff001fefe1 = t257;
    *(uint64_t*)0x7fff001fefe0 = v6960;

    // 0x140222df1: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6936;

    // 0x140222df3: push rsi
    *(uint8_t*)0x7fff001fefd7 = t258;
    *(uint8_t*)0x7fff001fefd6 = t259;
    *(uint8_t*)0x7fff001fefd5 = t260;
    *(uint8_t*)0x7fff001fefd4 = t261;
    *(uint8_t*)0x7fff001fefd3 = t262;
    *(uint8_t*)0x7fff001fefd2 = t263;
    *(uint8_t*)0x7fff001fefd1 = t264;
    *(uint64_t*)0x7fff001fefd0 = v6946;

    // 0x140222df4: push rdi
    *(uint8_t*)0x7fff001fefcf = t265;
    *(uint8_t*)0x7fff001fefce = t266;
    *(uint8_t*)0x7fff001fefcd = t267;
    *(uint8_t*)0x7fff001fefcc = t268;
    *(uint8_t*)0x7fff001fefcb = t269;
    *(uint8_t*)0x7fff001fefca = t270;
    *(uint8_t*)0x7fff001fefc9 = t271;
    *(uint64_t*)0x7fff001fefc8 = v6978;

    // 0x140222df5: push rbp
    *(uint8_t*)0x7fff001fefc7 = t272;
    *(uint8_t*)0x7fff001fefc6 = t273;
    *(uint8_t*)0x7fff001fefc5 = t274;
    *(uint8_t*)0x7fff001fefc4 = t275;
    *(uint8_t*)0x7fff001fefc3 = t276;
    *(uint8_t*)0x7fff001fefc2 = t277;
    *(uint8_t*)0x7fff001fefc1 = t278;
    *(uint64_t*)0x7fff001fefc0 = v6968;

    // 0x140222df6: push rbx
    *(uint8_t*)0x7fff001fefbf = t279;
    *(uint8_t*)0x7fff001fefbe = t280;
    *(uint8_t*)0x7fff001fefbd = t281;
    *(uint8_t*)0x7fff001fefbc = t282;
    *(uint8_t*)0x7fff001fefbb = t283;
    *(uint8_t*)0x7fff001fefba = t284;
    *(uint8_t*)0x7fff001fefb9 = t285;
    *(uint64_t*)0x7fff001fefb8 = v6976;

    // 0x140222e20: cmp rdi, rdx
    *(bytes<0>*)<sym> = t286;

    // 0x140222e54: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
    *(uint64_t*)0x7fff001fefb0 = v7187;

    // 0x140222e74: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = t294;
    *(uint8_t*)0x7fff001fefae = t295;
    *(uint8_t*)0x7fff001fefad = t296;
    *(uint8_t*)0x7fff001fefac = t297;
    *(uint8_t*)0x7fff001fefab = t298;
    *(uint8_t*)0x7fff001fefaa = t299;
    *(uint8_t*)0x7fff001fefa9 = t300;
    *(uint64_t*)0x7fff001fefa8 = v7213;

    // 0x140222eb2: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fefa7 = t301;
    *(uint8_t*)0x7fff001fefa6 = t302;
    *(uint8_t*)0x7fff001fefa5 = t303;
    *(uint8_t*)0x7fff001fefa4 = t304;
    *(uint8_t*)0x7fff001fefa3 = t305;
    *(uint8_t*)0x7fff001fefa2 = t306;
    *(uint8_t*)0x7fff001fefa1 = t307;
    *(uint64_t*)0x7fff001fefa0 = v7261;

    // 0x140222f09: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
    *(uint64_t*)0x7fff001fef98 = v7165;

    // 0x140222f1c: cmp qword ptr [rdi + 8], rsi
    *(bytes<0>*)<sym> = t315;

    // 0x140222f93: imul ecx, dword ptr [rsp + 0x28], 0xc87a45c3
    *(bytes<0>*)<sym> = t316;

    // 0x140222f9b: xor ecx, 0xa1ec6e9c
    *(bytes<0>*)<sym> = t317;
```
