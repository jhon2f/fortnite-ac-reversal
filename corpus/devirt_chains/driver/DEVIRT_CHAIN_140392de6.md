# Devirtualized pseudocode — chain driver_140392de6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140392de6` |
| seed | `0x619e0d56daba417a` |
| insns_emulated | `3407` |
| expected_insns | `946` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7017c0ab0ad76bd8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 894 |
| raw mem_writes | 5894 |
| stmts after lifting | 2074 |
| constant-only writes before fold | 1321 |
| constant-only writes after fold  | 1321 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 724 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x7017c0ab0ad7591a
   rcx = 0x0
   rdx = 0x140312384
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7017c0ab0ad76bda
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v3677), 0x1)
    t2 = (v5625 ^ v5621)
    t3 = (v5627 * v5621)
    t4 = (v5638 >> 0x3c)
    t5 = (v5647 >> 0x20)
    t6 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
    t7 = (v5656 ^ v5634)
    t8 = (v5672 ^ v5670)
    t9 = (v5674 * v5670)
   t10 = (v5685 >> 0x3c)
   t11 = (v5694 >> 0x20)
   t12 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t13 = (v5663 * v5621)
   t14 = (v5703 ^ v5681)
   t15 = (v5714 * v5670)
   t16 = (v5721 ^ v5710)
   t17 = (v5734 ^ v5732)
   t18 = (v5736 * v5732)
   t19 = (v5747 >> 0x3c)
   t20 = (v5756 >> 0x20)
   t21 = (v5758 >> (zext<64>(extract<7:0>(v5749)) & 0x3f))
   t22 = (v5772 ^ v5725)
   t23 = (v5765 ^ v5743)
   t24 = (v5781 * v5732)
   t25 = (v5788 ^ v5710)
   t26 = (v5799 ^ v5792)
   t27 = (v5801 | v5774)
   t28 = (v5817 ^ v5815)
   t29 = (v5819 * v5815)
   t30 = (v5830 >> 0x3c)
   t31 = (v5839 >> 0x20)
   t32 = (v5841 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
   t33 = (v5848 ^ v5826)
   t34 = (v5855 * v5815)
   t35 = (v5862 ^ v5710)
   t36 = (v5873 ^ v5866)
   t37 = (v5875 | v5808)
   t38 = concat(0x0, ((v5925 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5931)
   t40 = (v5943 ^ v5941)
   t41 = (v5945 * v5941)
   t42 = (v5956 >> 0x3c)
   t43 = (v5965 >> 0x20)
   t44 = (v5967 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
   t45 = (v5974 ^ v5952)
   t46 = (v5981 * v5941)
   t47 = (v5988 ^ v5710)
   t48 = (v6018 - v6010)
   t49 = (v6028 + v6020)
   t50 = (v6030 * v5939)
   t51 = (v6306 + v6010)
   t52 = (v6347 - v6321)
   t53 = (v6425 * v6401)
   t54 = -(v6433)
   t55 = (v6589 - v6321)
   t56 = (v6607 + v6599)
   t57 = (v6321 + v3009)
   t58 = (v6660 + v6674)
   t59 = (v6707 - v5623)
   t60 = (v6709 * v6737)
   t61 = (v6744 + v6705)
   t62 = (v6779 * v6737)
   t63 = (v6756 - v6804)
   t64 = (v6814 | v6408)
   t65 = (v6830 * v6806)
   t66 = (v6839 + v6804)
   t67 = (v6862 * v6737)
   t68 = (v6891 * v6401)
   t69 = (v6899 + v6889)
   t70 = zext<?>(v6911)
   t71 = (v6912 - v6903)
   t72 = (v7033 - v6903)
   t73 = (v7172 - v7164)
   t74 = (v7182 + v7174)
   t75 = (v7184 * v6737)
   t76 = (v7198 + v7192)
   t77 = (v7263 + v7261)
   t78 = (v7254 - v7265)
   t79 = (v7283 + v7273)
   t80 = (v7293 + v7281)
   t81 = (v7444 * v5939)
   t82 = (v7430 - v7452)
   t83 = (v7466 + v7464)
   t84 = (v7480 + v7452)
   t85 = (v7504 + v7496)
   t86 = (v7506 + v6684)
   t87 = extract<63:56>(v2048)
   t88 = extract<55:48>(v2048)
   t89 = extract<47:40>(v2048)
   t90 = extract<39:32>(v2048)
   t91 = extract<31:24>(v2048)
   t92 = extract<23:16>(v2048)
   t93 = extract<15:8>(v2048)
   t94 = extract<63:56>(v2050)
   t95 = extract<55:48>(v2050)
   t96 = extract<47:40>(v2050)
   t97 = extract<39:32>(v2050)
   t98 = extract<31:24>(v2050)
   t99 = extract<23:16>(v2050)
  t100 = extract<15:8>(v2050)
  t101 = extract<63:56>(v2054)
  t102 = extract<55:48>(v2054)
  t103 = extract<47:40>(v2054)
  t104 = extract<39:32>(v2054)
  t105 = extract<31:24>(v2054)
  t106 = extract<23:16>(v2054)
  t107 = extract<15:8>(v2054)
  t108 = extract<63:56>(v2058)
  t109 = extract<55:48>(v2058)
  t110 = extract<47:40>(v2058)
  t111 = extract<39:32>(v2058)
  t112 = extract<31:24>(v2058)
  t113 = extract<23:16>(v2058)
  t114 = extract<15:8>(v2058)
  t115 = extract<63:56>(v2056)
  t116 = extract<55:48>(v2056)
  t117 = extract<47:40>(v2056)
  t118 = extract<39:32>(v2056)
  t119 = extract<31:24>(v2056)
  t120 = extract<23:16>(v2056)
  t121 = extract<15:8>(v2056)
  t122 = extract<63:56>(v2051)
  t123 = extract<55:48>(v2051)
  t124 = extract<47:40>(v2051)
  t125 = extract<39:32>(v2051)
  t126 = extract<31:24>(v2051)
  t127 = extract<23:16>(v2051)
  t128 = extract<15:8>(v2051)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2055)
  t137 = extract<55:48>(v2055)
  t138 = extract<47:40>(v2055)
  t139 = extract<39:32>(v2055)
  t140 = extract<31:24>(v2055)
  t141 = extract<23:16>(v2055)
  t142 = extract<15:8>(v2055)
  t143 = extract<63:56>(v2057)
  t144 = extract<55:48>(v2057)
  t145 = extract<47:40>(v2057)
  t146 = extract<39:32>(v2057)
  t147 = extract<31:24>(v2057)
  t148 = extract<23:16>(v2057)
  t149 = extract<15:8>(v2057)
  t150 = extract<63:56>(v2403)
  t151 = extract<55:48>(v2403)
  t152 = extract<47:40>(v2403)
  t153 = extract<39:32>(v2403)
  t154 = extract<31:24>(v2403)
  t155 = extract<23:16>(v2403)
  t156 = extract<15:8>(v2403)
  t157 = extract<63:56>(v2059)
  t158 = extract<55:48>(v2059)
  t159 = extract<47:40>(v2059)
  t160 = extract<39:32>(v2059)
  t161 = extract<31:24>(v2059)
  t162 = extract<23:16>(v2059)
  t163 = extract<15:8>(v2059)
  t164 = extract<63:56>(v2049)
  t165 = extract<55:48>(v2049)
  t166 = extract<47:40>(v2049)
  t167 = extract<39:32>(v2049)
  t168 = extract<31:24>(v2049)
  t169 = extract<23:16>(v2049)
  t170 = extract<15:8>(v2049)
  t171 = extract<63:56>(v3022)
  t172 = extract<55:48>(v3022)
  t173 = extract<47:40>(v3022)
  t174 = extract<39:32>(v3022)
  t175 = extract<31:24>(v3022)
  t176 = extract<23:16>(v3022)
  t177 = extract<15:8>(v3022)
  t178 = extract<63:56>(v3035)
  t179 = extract<55:48>(v3035)
  t180 = extract<47:40>(v3035)
  t181 = extract<39:32>(v3035)
  t182 = extract<31:24>(v3035)
  t183 = extract<23:16>(v3035)
  t184 = extract<15:8>(v3035)
  t185 = extract<63:56>(v3074)
  t186 = extract<55:48>(v3074)
  t187 = extract<47:40>(v3074)
  t188 = extract<39:32>(v3074)
  t189 = extract<31:24>(v3074)
  t190 = extract<23:16>(v3074)
  t191 = extract<15:8>(v3074)
  t192 = extract<63:56>(v3087)
  t193 = extract<55:48>(v3087)
  t194 = extract<47:40>(v3087)
  t195 = extract<39:32>(v3087)
  t196 = extract<31:24>(v3087)
  t197 = extract<23:16>(v3087)
  t198 = extract<15:8>(v3087)
  t199 = extract<63:56>(v3658)
  t200 = extract<55:48>(v3658)
  t201 = extract<47:40>(v3658)
  t202 = extract<39:32>(v3658)
  t203 = extract<31:24>(v3658)
  t204 = extract<23:16>(v3658)
  t205 = extract<15:8>(v3658)
  t206 = extract<63:56>(v3677)
  t207 = extract<55:48>(v3677)
  t208 = extract<47:40>(v3677)
  t209 = extract<39:32>(v3677)
  t210 = extract<31:24>(v3677)
  t211 = extract<23:16>(v3677)
  t212 = extract<15:8>(v3677)
  t213 = (extract<31:0>(v5929) & 0x1)
  t214 = extract<63:56>(v5992)
  t215 = extract<55:48>(v5992)
  t216 = extract<47:40>(v5992)
  t217 = extract<39:32>(v5992)
  t218 = extract<31:24>(v5992)
  t219 = extract<23:16>(v5992)
  t220 = extract<15:8>(v5992)
  t221 = extract<63:56>(v5939)
  t222 = extract<55:48>(v5939)
  t223 = extract<47:40>(v5939)
  t224 = extract<39:32>(v5939)
  t225 = extract<31:24>(v5931)
  t226 = extract<23:16>(v5931)
  t227 = extract<15:8>(v5931)
  t228 = extract<63:56>(v6433)
  t229 = extract<55:48>(v6433)
  t230 = extract<47:40>(v6433)
  t231 = extract<39:32>(v6433)
  t232 = extract<31:24>(v6433)
  t233 = extract<23:16>(v6433)
  t234 = extract<15:8>(v6433)
  t235 = extract<63:56>(v6460)
  t236 = extract<55:48>(v6460)
  t237 = extract<47:40>(v6460)
  t238 = extract<39:32>(v6460)
  t239 = extract<31:24>(v6460)
  t240 = extract<23:16>(v6460)
  t241 = extract<15:8>(v6460)
  t242 = extract<63:56>(v6684)
  t243 = extract<55:48>(v6684)
  t244 = extract<47:40>(v6684)
  t245 = extract<39:32>(v6684)
  t246 = extract<31:24>(v6684)
  t247 = extract<23:16>(v6684)
  t248 = extract<15:8>(v6684)
  t249 = extract<63:56>(v6748)
  t250 = extract<55:48>(v6748)
  t251 = extract<47:40>(v6748)
  t252 = extract<39:32>(v6748)
  t253 = extract<31:24>(v6748)
  t254 = extract<23:16>(v6748)
  t255 = extract<15:8>(v6748)
  t256 = extract<63:56>(v6785)
  t257 = extract<55:48>(v6785)
  t258 = extract<47:40>(v6785)
  t259 = extract<39:32>(v6785)
  t260 = extract<31:24>(v6785)
  t261 = extract<23:16>(v6785)
  t262 = extract<15:8>(v6785)
  t263 = extract<63:56>(v6843)
  t264 = extract<55:48>(v6843)
  t265 = extract<47:40>(v6843)
  t266 = extract<39:32>(v6843)
  t267 = extract<31:24>(v6843)
  t268 = extract<23:16>(v6843)
  t269 = extract<15:8>(v6843)
  t270 = extract<63:56>(v6868)
  t271 = extract<55:48>(v6868)
  t272 = extract<47:40>(v6868)
  t273 = extract<39:32>(v6868)
  t274 = extract<31:24>(v6868)
  t275 = extract<23:16>(v6868)
  t276 = extract<15:8>(v6868)
  t277 = extract<31:0>(v3074)
  t278 = extract<63:56>(v7090)
  t279 = extract<55:48>(v7090)
  t280 = extract<47:40>(v7090)
  t281 = extract<39:32>(v7090)
  t282 = extract<31:24>(v7090)
  t283 = extract<23:16>(v7090)
  t284 = extract<15:8>(v7090)
  t285 = extract<63:56>(v7132)
  t286 = extract<55:48>(v7132)
  t287 = extract<47:40>(v7132)
  t288 = extract<39:32>(v7132)
  t289 = extract<31:24>(v7132)
  t290 = extract<23:16>(v7132)
  t291 = extract<15:8>(v7132)
  t292 = extract<63:56>(v7206)
  t293 = extract<55:48>(v7206)
  t294 = extract<47:40>(v7206)
  t295 = extract<39:32>(v7206)
  t296 = extract<31:24>(v7206)
  t297 = extract<23:16>(v7206)
  t298 = extract<15:8>(v7206)
  t299 = extract<63:56>(v7307)
  t300 = extract<55:48>(v7307)
  t301 = extract<47:40>(v7307)
  t302 = extract<39:32>(v7307)
  t303 = extract<31:24>(v7307)
  t304 = extract<23:16>(v7307)
  t305 = extract<15:8>(v7307)
  t306 = extract<7:0>(v7580)
  t307 = (0x2 * extract<7:0>(v7580))
  t308 = (0x3 * extract<7:0>(v7580))
  t309 = (0x4 * extract<7:0>(v7580))
  t310 = (0x5 * extract<7:0>(v7580))
  t311 = (0x6 * extract<7:0>(v7580))
  t312 = (0x7 * extract<7:0>(v7580))
  t313 = (0x8 * extract<7:0>(v7580))
  t314 = (0x9 * extract<7:0>(v7580))
  t315 = (0xa * extract<7:0>(v7580))
  t316 = (0xb * extract<7:0>(v7580))
  t317 = (0xc * extract<7:0>(v7580))
  t318 = (0xd * extract<7:0>(v7580))
  t319 = (0xe * extract<7:0>(v7580))
  t320 = (0xf * extract<7:0>(v7580))
  t321 = (0x10 * extract<7:0>(v7580))
  t322 = (0x11 * extract<7:0>(v7580))
  t323 = (0x12 * extract<7:0>(v7580))
  t324 = (0x13 * extract<7:0>(v7580))
  t325 = (0x14 * extract<7:0>(v7580))
  t326 = (0x15 * extract<7:0>(v7580))
  t327 = (0x16 * extract<7:0>(v7580))
  t328 = (0x17 * extract<7:0>(v7580))
  t329 = (0x18 * extract<7:0>(v7580))
  t330 = (0x19 * extract<7:0>(v7580))
  t331 = (0x1a * extract<7:0>(v7580))
  t332 = (0x1b * extract<7:0>(v7580))
  t333 = (0x1c * extract<7:0>(v7580))
  t334 = (0x1d * extract<7:0>(v7580))
  t335 = (0x1e * extract<7:0>(v7580))
  t336 = (0x1f * extract<7:0>(v7580))
  t337 = (0x20 * extract<7:0>(v7580))
  t338 = (0x21 * extract<7:0>(v7580))
  t339 = (0x22 * extract<7:0>(v7580))
  t340 = (0x23 * extract<7:0>(v7580))
  t341 = (0x24 * extract<7:0>(v7580))
  t342 = (0x25 * extract<7:0>(v7580))
  t343 = (0x26 * extract<7:0>(v7580))
  t344 = (0x27 * extract<7:0>(v7580))
  t345 = (0x28 * extract<7:0>(v7580))
  t346 = (0x29 * extract<7:0>(v7580))
  t347 = (0x2a * extract<7:0>(v7580))
  t348 = (0x2b * extract<7:0>(v7580))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017523a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427b4731: mov rbp, rsp
    rbp = v2783;

    // 0x1427b473b: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1427b4743: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1427b477c: mov rdi, rsi
    rdi = v2849;

    // 0x1427b47af: or rcx, rdi
    rcx = v2851;

    // 0x1427b47b2: mov r11, rdi
    r11 = v2851;

    // 0x1427b47bd: mov rdx, rsi
    rdx = v2928;

    // 0x1427b47c0: mov r10, rsi
    r10 = v2928;

    // 0x1427b47c6: mov rsi, rdx
    rsi = v2934;

    // 0x1427b47e0: add rax, rdi
    rax = v2966;

    // 0x1427b4800: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1427b480b: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1427b4817: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1427b4826: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1427b4835: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1427b4841: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1427b4850: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1427b485f: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1427b486b: mov r14, qword ptr [r12 + 0x30]
    r14 = v2050;

    // 0x1427b4870: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v2051;

    // 0x1427b4893: mov rsi, rdx
    rsi = v2934;

    // 0x1427b48ad: add rax, rdi
    rax = v3163;

    // 0x1427b48e8: mov rsi, rdx
    rsi = v2934;

    // 0x1427b4902: add rax, rdi
    rax = v3252;

    // 0x1427b4954: add rax, rsi
    rax = v3339;

    // 0x1427b498a: mov rcx, rdx
    rcx = v3392;

    // 0x1427b49be: mov r13, rax
    r13 = v3459;

    // 0x1427b49c1: add rcx, rsi
    rcx = v3449;

    // 0x1427b49d9: mov rdi, rdx
    rdi = v3392;

    // 0x1427b49e9: mov r11, r9
    r11 = v3484;

    // 0x1427b49ec: xor r11, r10
    r11 = v3505;

    // 0x1427b49f3: mov rcx, r11
    rcx = v3516;

    // 0x1427b49fa: mov r8, r11
    r8 = v3516;

    // 0x1427b4a22: mov r11, r9
    r11 = v3484;

    // 0x1427b4a25: xor r11, r10
    r11 = v3566;

    // 0x1427b4a2c: mov rcx, r11
    rcx = v3577;

    // 0x1427b4a33: mov rdi, r11
    rdi = v3577;

    // 0x1427b4a69: add r14, rcx
    r14 = v3113;

    // 0x1427b4a73: add rbx, rcx
    rbx = v3115;

    // 0x1427b4a8d: setne bl
    rbx = t1;

    // 0x1427b4a9a: mov r10, r9
    r10 = v3484;

    // 0x1427b4a9d: xor r10, r8
    r10 = v3715;

    // 0x1427b4aa4: mov rcx, r10
    rcx = v3726;

    // 0x1427b4aab: mov r11, r10
    r11 = v3726;

    // 0x1427b4abc: or bl, r13b
    rbx = t1;

    // 0x1427b4ae4: mov r11, r9
    r11 = v3484;

    // 0x1427b4ae7: xor r11, r10
    r11 = v3803;

    // 0x1427b4aee: mov rcx, r11
    rcx = v3814;

    // 0x1427b4af5: mov r14, r11
    r14 = v3814;

    // 0x1427b4b21: imul rcx, rax
    rcx = v3547;

    // 0x1427b4b25: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3420;

    // 0x1427b4b4c: or r9, rax
    r9 = v3927;

    // 0x1427b4b69: mov r8, r9
    r8 = v3936;

    // 0x1427b4b6c: mov r10, r9
    r10 = v3936;

    // 0x1427b4b6f: xor r8, rdi
    r8 = v3960;

    // 0x1427b4b76: mov rcx, r8
    rcx = v3973;

    // 0x1427b4b7d: mov r9, r8
    r9 = v3973;

    // 0x1427b4ba5: mov rdi, r10
    rdi = v3964;

    // 0x1427b4ba8: xor rdi, rdx
    rdi = v4023;

    // 0x1427b4baf: mov rcx, rdi
    rcx = v4034;

    // 0x1427b4bb6: mov r8, rdi
    r8 = v4034;

    // 0x1427b4bea: mov r8, r10
    r8 = v3964;

    // 0x1427b4bed: mov r11, r10
    r11 = v3964;

    // 0x1427b4bf7: xor r8, rdi
    r8 = v4110;

    // 0x1427b4bfe: mov rcx, r8
    rcx = v4134;

    // 0x1427b4c05: mov r10, r8
    r10 = v4134;

    // 0x1427b4c2d: mov r14, rcx
    r14 = v4194;

    // 0x1427b4c41: mov r8, r11
    r8 = v4114;

    // 0x1427b4c44: xor r8, rdi
    r8 = v4214;

    // 0x1427b4c4b: mov rcx, r8
    rcx = v4225;

    // 0x1427b4c52: mov r10, r8
    r10 = v4225;

    // 0x1427b4c93: imul rcx, rax
    rcx = v4004;

    // 0x1427b4caa: mov rsi, rax
    rsi = v4351;

    // 0x1427b4cce: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4391;

    // 0x1427b4ce6: mov rdi, rdx
    rdi = v4399;

    // 0x1427b4cf6: mov r8, rcx
    r8 = v4432;

    // 0x1427b4cfe: mov r13, qword ptr [rbp - 0x60]
    r13 = v3061;

    // 0x1427b4d02: mov rcx, r13
    rcx = v4444;

    // 0x1427b4d21: mov rax, r10
    rax = v4484;

    // 0x1427b4d2f: mov rcx, r15
    rcx = v4497;

    // 0x1427b4d36: add rcx, rdx
    rcx = v4469;

    // 0x1427b4d39: mov r11, rcx
    r11 = v4510;

    // 0x1427b4d3c: add rcx, rax
    rcx = v4490;

    // 0x1427b4d3f: mov rax, qword ptr [rbp - 0x58]
    rax = v2851;

    // 0x1427b4d9a: mov r12, r8
    r12 = v4590;

    // 0x1427b4dd9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3061;

    // 0x1427b4e07: mov r10, r8
    r10 = v4590;

    // 0x1427b4e9a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2807;

    // 0x1427b4ea4: mov r14, rdx
    r14 = v5086;

    // 0x1427b4ec5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3420;

    // 0x1427b4ed9: mov r15, rdx
    r15 = v5156;

    // 0x1427b4ef9: mov r13, rcx
    r13 = v5185;

    // 0x1427b4f06: mov r12, qword ptr [rbp - 0x80]
    r12 = v3100;

    // 0x1427b4f0a: mov rsi, r12
    rsi = v5197;

    // 0x1427b4f14: mov rcx, rsi
    rcx = v5208;

    // 0x1427b4f1b: mov rax, rsi
    rax = v5208;

    // 0x1427b4f2f: mov r9, r12
    r9 = v5197;

    // 0x1427b4f39: mov rcx, r9
    rcx = v5248;

    // 0x1427b4f40: mov r10, r9
    r10 = v5248;

    // 0x1427b4f72: mov rsi, r12
    rsi = v5197;

    // 0x1427b4f7c: mov rcx, rsi
    rcx = v5327;

    // 0x1427b4f83: mov r9, rsi
    r9 = v5327;

    // 0x1427b4fae: mov r9, r12
    r9 = v5197;

    // 0x1427b4fb8: mov rcx, r9
    rcx = v5394;

    // 0x1427b4fbf: mov r10, r9
    r10 = v5394;

    // 0x1427b4fe0: mov r11, qword ptr [rbp - 0x58]
    r11 = v2851;

    // 0x1427b4fe8: add r8, r14
    r8 = v5112;

    // 0x1427b5001: mov r15, r11
    r15 = v5450;

    // 0x1427b5016: mov r9, r12
    r9 = v5197;

    // 0x1427b5020: mov rcx, r9
    rcx = v5523;

    // 0x1427b5027: mov r10, r9
    r10 = v5523;

    // 0x1427b5035: mov r11, qword ptr [rbp - 0x30]
    r11 = v4530;

    // 0x1427b503d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4547;

    // 0x1427b5041: mov r11, qword ptr [rbp - 0x28]
    r11 = v4566;

    // 0x1427b5075: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3035;

    // 0x1427b507c: mov rdi, r12
    rdi = v5623;

    // 0x1427b507f: xor rdi, rsi
    rdi = t2;

    // 0x1427b5082: imul rdi, rsi
    rdi = t3;

    // 0x1427b5086: mov rcx, rdi
    rcx = v5634;

    // 0x1427b5089: shr rcx, 0x3c
    rcx = t4;

    // 0x1427b508d: mov rdx, rdi
    rdx = v5634;

    // 0x1427b5090: shr rdx, 0x20
    rdx = t5;

    // 0x1427b5094: shr rdx, cl
    rdx = t6;

    // 0x1427b5097: xor rdx, rdi
    rdx = t7;

    // 0x1427b50a4: mov r9, r12
    r9 = v5623;

    // 0x1427b50a7: xor r9, r8
    r9 = t8;

    // 0x1427b50aa: imul r9, r8
    r9 = t9;

    // 0x1427b50ae: mov rcx, r9
    rcx = v5681;

    // 0x1427b50b1: shr rcx, 0x3c
    rcx = t10;

    // 0x1427b50b5: mov rdi, r9
    rdi = v5681;

    // 0x1427b50b8: shr rdi, 0x20
    rdi = t11;

    // 0x1427b50bc: shr rdi, cl
    rdi = t12;

    // 0x1427b50bf: imul rdx, rsi
    rdx = t13;

    // 0x1427b50c3: xor rdi, r9
    rdi = t14;

    // 0x1427b50c6: imul rdi, r8
    rdi = t15;

    // 0x1427b50ca: xor rdi, rdx
    rdi = t16;

    // 0x1427b50d7: mov r8, r12
    r8 = v5623;

    // 0x1427b50da: xor r8, rsi
    r8 = t17;

    // 0x1427b50dd: imul r8, rsi
    r8 = t18;

    // 0x1427b50e1: mov rcx, r8
    rcx = v5743;

    // 0x1427b50e4: shr rcx, 0x3c
    rcx = t19;

    // 0x1427b50e8: mov r9, r8
    r9 = v5743;

    // 0x1427b50eb: shr r9, 0x20
    r9 = t20;

    // 0x1427b50ef: shr r9, cl
    r9 = t21;

    // 0x1427b50fc: xor rcx, rdi
    rcx = t22;

    // 0x1427b50ff: xor r9, r8
    r9 = t23;

    // 0x1427b5102: imul r9, rsi
    r9 = t24;

    // 0x1427b5106: xor r9, rdx
    r9 = t25;

    // 0x1427b5113: xor rsi, r9
    rsi = t26;

    // 0x1427b5116: or rsi, rcx
    rsi = t27;

    // 0x1427b5123: mov r8, r12
    r8 = v5623;

    // 0x1427b5126: xor r8, rdi
    r8 = t28;

    // 0x1427b5129: imul r8, rdi
    r8 = t29;

    // 0x1427b512d: mov rcx, r8
    rcx = v5826;

    // 0x1427b5130: shr rcx, 0x3c
    rcx = t30;

    // 0x1427b5134: mov r9, r8
    r9 = v5826;

    // 0x1427b5137: shr r9, 0x20
    r9 = t31;

    // 0x1427b513b: shr r9, cl
    r9 = t32;

    // 0x1427b513e: xor r9, r8
    r9 = t33;

    // 0x1427b5141: imul r9, rdi
    r9 = t34;

    // 0x1427b5145: xor r9, rdx
    r9 = t35;

    // 0x1427b5152: xor rcx, r9
    rcx = t36;

    // 0x1427b5158: mov r11, rbx
    r11 = v5095;

    // 0x1427b515b: mov r8, qword ptr [rbp - 0x18]
    r8 = v2870;

    // 0x1427b5170: sub rdi, rax
    rdi = v5906;

    // 0x1427b5173: imul rdi, r9
    rdi = v5908;

    // 0x1427b5177: or rcx, rsi
    rcx = t37;

    // 0x1427b517f: sete cl
    rcx = t38;

    // 0x1427b5182: and ecx, r8d
    rcx = t39;

    // 0x1427b5185: mov r10, rcx
    r10 = v5932;

    // 0x1427b5192: mov r8, r12
    r8 = v5623;

    // 0x1427b5195: xor r8, rsi
    r8 = t40;

    // 0x1427b5198: imul r8, rsi
    r8 = t41;

    // 0x1427b519c: mov rcx, r8
    rcx = v5952;

    // 0x1427b519f: shr rcx, 0x3c
    rcx = t42;

    // 0x1427b51a3: mov r9, r8
    r9 = v5952;

    // 0x1427b51a6: shr r9, 0x20
    r9 = t43;

    // 0x1427b51aa: shr r9, cl
    r9 = t44;

    // 0x1427b51ad: xor r9, r8
    r9 = t45;

    // 0x1427b51b0: imul r9, rsi
    r9 = t46;

    // 0x1427b51b4: xor r9, rdx
    r9 = t47;

    // 0x1427b51bb: add rdi, rax
    rdi = v5916;

    // 0x1427b51be: mov rax, r9
    rax = v5992;

    // 0x1427b51c1: sub rax, rdi
    rax = t48;

    // 0x1427b51ce: add r13, rax
    r13 = t49;

    // 0x1427b51db: mov rsi, r14
    rsi = v5556;

    // 0x1427b51de: xor rsi, rdx
    rsi = v6038;

    // 0x1427b51e5: mov rcx, rsi
    rcx = v6049;

    // 0x1427b51ec: mov rax, rsi
    rax = v6049;

    // 0x1427b5203: mov r9, r14
    r9 = v5556;

    // 0x1427b5206: xor r9, r8
    r9 = v6085;

    // 0x1427b520d: mov rcx, r9
    rcx = v6096;

    // 0x1427b5214: mov rsi, r9
    rsi = v6096;

    // 0x1427b5236: mov r8, r14
    r8 = v5556;

    // 0x1427b523d: xor r8, rdx
    r8 = v6147;

    // 0x1427b5244: mov rcx, r8
    rcx = v6169;

    // 0x1427b524b: mov r9, r8
    r9 = v6169;

    // 0x1427b5286: xor r14, rsi
    r14 = v6241;

    // 0x1427b528d: mov rcx, r14
    rcx = v6250;

    // 0x1427b5294: mov r9, r14
    r9 = v6250;

    // 0x1427b52b5: imul r13, r10
    r13 = t50;

    // 0x1427b52c6: add r13, rdi
    r13 = t51;

    // 0x1427b52da: sub rdx, r13
    rdx = t52;

    // 0x1427b52e1: mov rax, qword ptr [rbp - 0xb0]
    rax = v4194;

    // 0x1427b52fa: or rax, qword ptr [rbp - 0x50]
    rax = v2895;

    // 0x1427b52fe: or rax, r10
    rax = v5939;

    // 0x1427b5301: mov rdi, r10
    rdi = v5939;

    // 0x1427b5308: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3639;

    // 0x1427b530c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3074;

    // 0x1427b5313: add rcx, rsi
    rcx = v6423;

    // 0x1427b5316: imul rcx, rax
    rcx = t53;

    // 0x1427b531e: sub rsi, rcx
    rsi = t54;

    // 0x1427b5325: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5464;

    // 0x1427b532c: add rsi, qword ptr [r9 + rcx]
    rsi = v6448;

    // 0x1427b533e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5479;

    // 0x1427b5345: add r9, qword ptr [rsi + rcx]
    r9 = v6479;

    // 0x1427b535a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3964;

    // 0x1427b5361: xor r14, rsi
    r14 = v6509;

    // 0x1427b5368: mov rcx, r14
    rcx = v6520;

    // 0x1427b536f: mov r10, r14
    r10 = v6520;

    // 0x1427b537c: mov r9, qword ptr [rbp - 0x68]
    r9 = v4097;

    // 0x1427b5395: mov rcx, r10
    rcx = v6582;

    // 0x1427b5398: sub rcx, r13
    rcx = t55;

    // 0x1427b539b: sub rcx, r8
    rcx = v6591;

    // 0x1427b53a8: add rsi, rcx
    rsi = t56;

    // 0x1427b53b2: sub rdx, r8
    rdx = v6349;

    // 0x1427b53b5: add r13, qword ptr [rbp - 0x98]
    r13 = t57;

    // 0x1427b53bc: add r13, r8
    r13 = v6632;

    // 0x1427b53c3: sub rdx, rsi
    rdx = v6624;

    // 0x1427b53c6: add r13, rsi
    r13 = v6640;

    // 0x1427b53db: add r13, rcx
    r13 = t58;

    // 0x1427b53de: add r13, rdx
    r13 = v6676;

    // 0x1427b53e1: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x1427b53eb: mov rcx, r12
    rcx = v5623;

    // 0x1427b53ee: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3022;

    // 0x1427b53f5: sub rsi, r12
    rsi = t59;

    // 0x1427b53f8: mov r15, r9
    r15 = v6553;

    // 0x1427b53fb: or r15, r14
    r15 = v6668;

    // 0x1427b53fe: mov r11, r15
    r11 = v6719;

    // 0x1427b5401: or r11, rax
    r11 = v6401;

    // 0x1427b5404: mov r12, qword ptr [rbp - 0x18]
    r12 = v6329;

    // 0x1427b5408: or r11, r12
    r11 = v6728;

    // 0x1427b540b: imul rsi, r11
    rsi = t60;

    // 0x1427b540f: add rsi, rcx
    rsi = t61;

    // 0x1427b5412: mov rdx, rcx
    rdx = v6705;

    // 0x1427b542a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3658;

    // 0x1427b5431: imul rcx, r11
    rcx = t62;

    // 0x1427b5435: add rcx, r9
    rcx = v6781;

    // 0x1427b543c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3100;

    // 0x1427b5440: sub rdx, rsi
    rdx = t63;

    // 0x1427b5443: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5888;

    // 0x1427b5447: or rcx, rdi
    rcx = t64;

    // 0x1427b544a: or rcx, r15
    rcx = v6816;

    // 0x1427b544d: or rcx, r12
    rcx = v6823;

    // 0x1427b5450: mov rdi, r12
    rdi = v6735;

    // 0x1427b5453: imul rcx, rdx
    rcx = t65;

    // 0x1427b5457: add rcx, rsi
    rcx = t66;

    // 0x1427b5461: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3677;

    // 0x1427b5468: imul rcx, r11
    rcx = t67;

    // 0x1427b546c: add rcx, r9
    rcx = v6864;

    // 0x1427b5476: mov r12, qword ptr [rbp - 0x60]
    r12 = v3061;

    // 0x1427b547a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5086;

    // 0x1427b5481: imul r12, rax
    r12 = t68;

    // 0x1427b5485: add r12, rcx
    r12 = t69;

    // 0x1427b5488: mov ebx, dword ptr [rbp - 0x90]
    rbx = t70;

    // 0x1427b548e: sub rbx, r12
    rbx = t71;

    // 0x1427b5491: mov r8, rbx
    r8 = v6914;

    // 0x1427b5498: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5556;

    // 0x1427b54d5: sub rax, r12
    rax = t72;

    // 0x1427b54d8: sub rax, r8
    rax = v7040;

    // 0x1427b54e0: lea rcx, [r12 + r8]
    rcx = v6903;

    // 0x1427b54e4: sub rbx, r8
    rbx = v6914;

    // 0x1427b54e7: add rcx, rax
    rcx = v7060;

    // 0x1427b54ea: sub rbx, rax
    rbx = v7062;

    // 0x1427b54f1: add rbx, rcx
    rbx = v7070;

    // 0x1427b54f4: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1427b5503: or r15, qword ptr [rbp - 0x18]
    r15 = v6329;

    // 0x1427b5507: add r9, qword ptr [rbp - 0x48]
    r9 = v6433;

    // 0x1427b550b: mov rax, qword ptr [rbp - 0x70]
    rax = v6460;

    // 0x1427b5513: add r9, rax
    r9 = v7118;

    // 0x1427b5528: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2807;

    // 0x1427b552f: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3048;

    // 0x1427b5539: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3087;

    // 0x1427b5540: sub rdx, rax
    rdx = t73;

    // 0x1427b554d: add rcx, rdx
    rcx = t74;

    // 0x1427b5550: imul rcx, r11
    rcx = t75;

    // 0x1427b5561: add rdx, rcx
    rdx = t76;

    // 0x1427b556c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6483;

    // 0x1427b557e: add rax, rcx
    rax = v7231;

    // 0x1427b5596: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3009;

    // 0x1427b559d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5992;

    // 0x1427b55a1: add rcx, rdx
    rcx = t77;

    // 0x1427b55a4: sub rax, rcx
    rax = t78;

    // 0x1427b55a7: mov rdi, rcx
    rdi = v7265;

    // 0x1427b55b4: add rcx, rax
    rcx = t79;

    // 0x1427b55c1: add rax, rdi
    rax = t80;

    // 0x1427b55c8: add rax, rcx
    rax = v7295;

    // 0x1427b55f0: imul rcx, rax
    rcx = v7349;

    // 0x1427b55f4: mov rax, rdx
    rax = v7261;

    // 0x1427b55fd: mov rdx, rax
    rdx = v7373;

    // 0x1427b5622: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5888;

    // 0x1427b5626: imul rax, rcx
    rax = v7412;

    // 0x1427b563b: imul rdx, rcx
    rdx = v7422;

    // 0x1427b5653: imul rcx, qword ptr [rbp - 0x28]
    rcx = t81;

    // 0x1427b5658: sub rdx, rcx
    rdx = t82;

    // 0x1427b565b: mov rdi, rdx
    rdi = v7456;

    // 0x1427b5668: add rdx, rdi
    rdx = t83;

    // 0x1427b5672: add rax, rcx
    rax = t84;

    // 0x1427b5675: add rax, rdx
    rax = v7488;

    // 0x1427b5682: add rcx, rax
    rcx = t85;

    // 0x1427b5685: add rcx, r13
    rcx = t86;

    // 0x1427b568f: pop rbp
    rbp = v2057;

    // 0x14042ace3: mov rsp, r12
    rsp = v7098;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6748;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6785;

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
    rsi = v6843;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6868;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7090;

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
    rdi = v7132;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7206;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042acf3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t87;
    *(uint8_t*)0x7fff001fee4e = t88;
    *(uint8_t*)0x7fff001fee4d = t89;
    *(uint8_t*)0x7fff001fee4c = t90;
    *(uint8_t*)0x7fff001fee4b = t91;
    *(uint8_t*)0x7fff001fee4a = t92;
    *(uint8_t*)0x7fff001fee49 = t93;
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
    *(uint8_t*)0x7fff001fee77 = t94;
    *(uint8_t*)0x7fff001fee76 = t95;
    *(uint8_t*)0x7fff001fee75 = t96;
    *(uint8_t*)0x7fff001fee74 = t97;
    *(uint8_t*)0x7fff001fee73 = t98;
    *(uint8_t*)0x7fff001fee72 = t99;
    *(uint8_t*)0x7fff001fee71 = t100;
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
    *(uint8_t*)0x7fff001fee97 = t101;
    *(uint8_t*)0x7fff001fee96 = t102;
    *(uint8_t*)0x7fff001fee95 = t103;
    *(uint8_t*)0x7fff001fee94 = t104;
    *(uint8_t*)0x7fff001fee93 = t105;
    *(uint8_t*)0x7fff001fee92 = t106;
    *(uint8_t*)0x7fff001fee91 = t107;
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
    *(uint8_t*)0x7fff001feecf = t108;
    *(uint8_t*)0x7fff001feece = t109;
    *(uint8_t*)0x7fff001feecd = t110;
    *(uint8_t*)0x7fff001feecc = t111;
    *(uint8_t*)0x7fff001feecb = t112;
    *(uint8_t*)0x7fff001feeca = t113;
    *(uint8_t*)0x7fff001feec9 = t114;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t115;
    *(uint8_t*)0x7fff001fee26 = t116;
    *(uint8_t*)0x7fff001fee25 = t117;
    *(uint8_t*)0x7fff001fee24 = t118;
    *(uint8_t*)0x7fff001fee23 = t119;
    *(uint8_t*)0x7fff001fee22 = t120;
    *(uint8_t*)0x7fff001fee21 = t121;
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
    *(uint8_t*)0x7fff001fef2f = t122;
    *(uint8_t*)0x7fff001fef2e = t123;
    *(uint8_t*)0x7fff001fef2d = t124;
    *(uint8_t*)0x7fff001fef2c = t125;
    *(uint8_t*)0x7fff001fef2b = t126;
    *(uint8_t*)0x7fff001fef2a = t127;
    *(uint8_t*)0x7fff001fef29 = t128;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t129;
    *(uint8_t*)0x7fff001fef3e = t130;
    *(uint8_t*)0x7fff001fef3d = t131;
    *(uint8_t*)0x7fff001fef3c = t132;
    *(uint8_t*)0x7fff001fef3b = t133;
    *(uint8_t*)0x7fff001fef3a = t134;
    *(uint8_t*)0x7fff001fef39 = t135;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t136;
    *(uint8_t*)0x7fff001fef46 = t137;
    *(uint8_t*)0x7fff001fef45 = t138;
    *(uint8_t*)0x7fff001fef44 = t139;
    *(uint8_t*)0x7fff001fef43 = t140;
    *(uint8_t*)0x7fff001fef42 = t141;
    *(uint8_t*)0x7fff001fef41 = t142;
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
    *(uint8_t*)0x7fff001fef67 = t143;
    *(uint8_t*)0x7fff001fef66 = t144;
    *(uint8_t*)0x7fff001fef65 = t145;
    *(uint8_t*)0x7fff001fef64 = t146;
    *(uint8_t*)0x7fff001fef63 = t147;
    *(uint8_t*)0x7fff001fef62 = t148;
    *(uint8_t*)0x7fff001fef61 = t149;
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
    *(uint8_t*)0x7fff001fef97 = t150;
    *(uint8_t*)0x7fff001fef96 = t151;
    *(uint8_t*)0x7fff001fef95 = t152;
    *(uint8_t*)0x7fff001fef94 = t153;
    *(uint8_t*)0x7fff001fef93 = t154;
    *(uint8_t*)0x7fff001fef92 = t155;
    *(uint8_t*)0x7fff001fef91 = t156;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t157;
    *(uint8_t*)0x7fff001fef9e = t158;
    *(uint8_t*)0x7fff001fef9d = t159;
    *(uint8_t*)0x7fff001fef9c = t160;
    *(uint8_t*)0x7fff001fef9b = t161;
    *(uint8_t*)0x7fff001fef9a = t162;
    *(uint8_t*)0x7fff001fef99 = t163;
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
    *(uint8_t*)0x7fff001fefb7 = t164;
    *(uint8_t*)0x7fff001fefb6 = t165;
    *(uint8_t*)0x7fff001fefb5 = t166;
    *(uint8_t*)0x7fff001fefb4 = t167;
    *(uint8_t*)0x7fff001fefb3 = t168;
    *(uint8_t*)0x7fff001fefb2 = t169;
    *(uint8_t*)0x7fff001fefb1 = t170;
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

    // 0x140392dfd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017524b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140175259: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14017526e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1427b4730: push rbp
    *(uint8_t*)0x7fff001fee37 = t143;
    *(uint8_t*)0x7fff001fee36 = t144;
    *(uint8_t*)0x7fff001fee35 = t145;
    *(uint8_t*)0x7fff001fee34 = t146;
    *(uint8_t*)0x7fff001fee33 = t147;
    *(uint8_t*)0x7fff001fee32 = t148;
    *(uint8_t*)0x7fff001fee31 = t149;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427b4762: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdb165e7c42dd2bb7;

    // 0x1427b4765: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1427b4775: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdb165e7c42dd2bb8;

    // 0x1427b478b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1279aeff423ed14c;

    // 0x1427b4792: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2870;

    // 0x1427b47a0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1279aeff423ed14b;

    // 0x1427b47ab: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2895;

    // 0x1427b47b5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2851;

    // 0x1427b4804: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x42;
    *(uint8_t*)0x7fff001fed9e = 0x98;
    *(uint8_t*)0x7fff001fed9d = 0x6c;
    *(uint8_t*)0x7fff001fed9c = 0xf4;
    *(uint8_t*)0x7fff001fed9b = 0xce;
    *(uint8_t*)0x7fff001fed9a = 0x4e;
    *(uint8_t*)0x7fff001fed99 = 0x89;
    *(uint64_t*)0x7fff001fed98 = v3009;

    // 0x1427b4810: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t171;
    *(uint8_t*)0x7fff001fed46 = t172;
    *(uint8_t*)0x7fff001fed45 = t173;
    *(uint8_t*)0x7fff001fed44 = t174;
    *(uint8_t*)0x7fff001fed43 = t175;
    *(uint8_t*)0x7fff001fed42 = t176;
    *(uint8_t*)0x7fff001fed41 = t177;
    *(uint64_t*)0x7fff001fed40 = v3022;

    // 0x1427b481f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t178;
    *(uint8_t*)0x7fff001fed66 = t179;
    *(uint8_t*)0x7fff001fed65 = t180;
    *(uint8_t*)0x7fff001fed64 = t181;
    *(uint8_t*)0x7fff001fed63 = t182;
    *(uint8_t*)0x7fff001fed62 = t183;
    *(uint8_t*)0x7fff001fed61 = t184;
    *(uint64_t*)0x7fff001fed60 = v3035;

    // 0x1427b482e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3048;

    // 0x1427b483d: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3061;

    // 0x1427b4849: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t185;
    *(uint8_t*)0x7fff001feda6 = t186;
    *(uint8_t*)0x7fff001feda5 = t187;
    *(uint8_t*)0x7fff001feda4 = t188;
    *(uint8_t*)0x7fff001feda3 = t189;
    *(uint8_t*)0x7fff001feda2 = t190;
    *(uint8_t*)0x7fff001feda1 = t191;
    *(uint64_t*)0x7fff001feda0 = v3074;

    // 0x1427b4858: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t192;
    *(uint8_t*)0x7fff001fed3e = t193;
    *(uint8_t*)0x7fff001fed3d = t194;
    *(uint8_t*)0x7fff001fed3c = t195;
    *(uint8_t*)0x7fff001fed3b = t196;
    *(uint8_t*)0x7fff001fed3a = t197;
    *(uint8_t*)0x7fff001fed39 = t198;
    *(uint64_t*)0x7fff001fed38 = v3087;

    // 0x1427b4867: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xa7;
    *(uint8_t*)0x7fff001fedb6 = 0x31;
    *(uint8_t*)0x7fff001fedb5 = 0xad;
    *(uint8_t*)0x7fff001fedb4 = 0xf6;
    *(uint8_t*)0x7fff001fedb3 = 0x47;
    *(uint8_t*)0x7fff001fedb2 = 0x6a;
    *(uint8_t*)0x7fff001fedb1 = 0x14;
    *(uint64_t*)0x7fff001fedb0 = v3100;

    // 0x1427b4882: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf0;
    *(uint64_t*)0x7fff001ff038 = v3001;

    // 0x1427b48d7: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3198;

    // 0x1427b492c: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v3287;

    // 0x1427b4970: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x4;

    // 0x1427b49a0: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3420;

    // 0x1427b4a51: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x38;
    *(uint8_t*)0x7fff001fed56 = 0x5;
    *(uint8_t*)0x7fff001fed55 = 0x8;
    *(uint8_t*)0x7fff001fed54 = 0xf8;
    *(uint8_t*)0x7fff001fed53 = 0x8d;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0x5c;
    *(uint64_t*)0x7fff001fed50 = v3619;

    // 0x1427b4a65: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3639;

    // 0x1427b4a6c: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t199;
    *(uint8_t*)0x7fff001fed5e = t200;
    *(uint8_t*)0x7fff001fed5d = t201;
    *(uint8_t*)0x7fff001fed5c = t202;
    *(uint8_t*)0x7fff001fed5b = t203;
    *(uint8_t*)0x7fff001fed5a = t204;
    *(uint8_t*)0x7fff001fed59 = t205;
    *(uint64_t*)0x7fff001fed58 = v3658;

    // 0x1427b4a76: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t206;
    *(uint8_t*)0x7fff001fed4e = t207;
    *(uint8_t*)0x7fff001fed4d = t208;
    *(uint8_t*)0x7fff001fed4c = t209;
    *(uint8_t*)0x7fff001fed4b = t210;
    *(uint8_t*)0x7fff001fed4a = t211;
    *(uint8_t*)0x7fff001fed49 = t212;
    *(uint64_t*)0x7fff001fed48 = v3677;

    // 0x1427b4a8a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa839ed2c4ab351d9;

    // 0x1427b4abf: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3470;

    // 0x1427b4ad3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x30eab4c326d986dd;

    // 0x1427b4b13: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5a694257305da462;

    // 0x1427b4bdc: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4097;

    // 0x1427b4bf0: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3964;

    // 0x1427b4c19: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x3c;
    *(uint8_t*)0x7fff001fed76 = 0xe8;
    *(uint8_t*)0x7fff001fed75 = 0x3e;
    *(uint8_t*)0x7fff001fed74 = 0xe7;
    *(uint8_t*)0x7fff001fed73 = 0x75;
    *(uint8_t*)0x7fff001fed72 = 0xa3;
    *(uint8_t*)0x7fff001fed71 = 0xd0;
    *(uint64_t*)0x7fff001fed70 = v4019;

    // 0x1427b4c30: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xa6;
    *(uint8_t*)0x7fff001fed86 = 0xad;
    *(uint8_t*)0x7fff001fed85 = 0xf8;
    *(uint8_t*)0x7fff001fed84 = 0xa6;
    *(uint8_t*)0x7fff001fed83 = 0xe8;
    *(uint8_t*)0x7fff001fed82 = 0xef;
    *(uint8_t*)0x7fff001fed81 = 0xea;
    *(uint64_t*)0x7fff001fed80 = v4194;

    // 0x1427b4c73: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4274;

    // 0x1427b4c7b: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1427b4c85: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1427b4cb7: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x7a;
    *(uint8_t*)0x7fff001fedbe = 0xe9;
    *(uint8_t*)0x7fff001fedbd = 0x2c;
    *(uint8_t*)0x7fff001fedbc = 0x57;
    *(uint8_t*)0x7fff001fedbb = 0x7e;
    *(uint8_t*)0x7fff001fedba = 0xf0;
    *(uint8_t*)0x7fff001fedb9 = 0x6d;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x1427b4d16: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4469;

    // 0x1427b4d47: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4530;

    // 0x1427b4d52: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4547;

    // 0x1427b4d5a: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4566;

    // 0x1427b4d93: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1427b4dae: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b4db6: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b4e11: cmp qword ptr [rbp - 0x40], r11
    *(bytes<0>*)<sym> = v4469;

    // 0x1427b4e19: cmp r8, r11
    *(bytes<0>*)<sym> = v4590;

    // 0x1427b4e2d: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b4e36: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b4e55: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b4e62: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b4ea7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x70;
    *(uint8_t*)0x7fff001fedf6 = 0x17;
    *(uint8_t*)0x7fff001fedf5 = 0xc0;
    *(uint8_t*)0x7fff001fedf4 = 0xab;
    *(uint8_t*)0x7fff001fedf3 = 0xa;
    *(uint8_t*)0x7fff001fedf2 = 0xd7;
    *(uint8_t*)0x7fff001fedf1 = 0x59;
    *(uint64_t*)0x7fff001fedf0 = v5086;

    // 0x1427b4fef: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5464;

    // 0x1427b4ffa: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5479;

    // 0x1427b5045: mov qword ptr [r11 + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x70;
    *(uint8_t*)0x7fff001ff00e = 0x17;
    *(uint8_t*)0x7fff001ff00d = 0xc0;
    *(uint8_t*)0x7fff001ff00c = 0xab;
    *(uint8_t*)0x7fff001ff00b = 0xa;
    *(uint8_t*)0x7fff001ff00a = 0xd7;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v5456;

    // 0x1427b505f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7537e2594fdbde5c;

    // 0x1427b5162: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5888;

    // 0x1427b5182: and ecx, r8d
    *(bytes<0>*)<sym> = t213;

    // 0x1427b51b7: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t214;
    *(uint8_t*)0x7fff001fedfe = t215;
    *(uint8_t*)0x7fff001fedfd = t216;
    *(uint8_t*)0x7fff001fedfc = t217;
    *(uint8_t*)0x7fff001fedfb = t218;
    *(uint8_t*)0x7fff001fedfa = t219;
    *(uint8_t*)0x7fff001fedf9 = t220;
    *(uint64_t*)0x7fff001fedf8 = v5992;

    // 0x1427b5239: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5556;

    // 0x1427b52cc: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6329;

    // 0x1427b5304: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t221;
    *(uint8_t*)0x7fff001fee0e = t222;
    *(uint8_t*)0x7fff001fee0d = t223;
    *(uint8_t*)0x7fff001fee0c = t224;
    *(uint8_t*)0x7fff001fee0b = t225;
    *(uint8_t*)0x7fff001fee0a = t226;
    *(uint8_t*)0x7fff001fee09 = t227;
    *(uint64_t*)0x7fff001fee08 = v5939;

    // 0x1427b531a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t228;
    *(uint8_t*)0x7fff001fedee = t229;
    *(uint8_t*)0x7fff001feded = t230;
    *(uint8_t*)0x7fff001fedec = t231;
    *(uint8_t*)0x7fff001fedeb = t232;
    *(uint8_t*)0x7fff001fedea = t233;
    *(uint8_t*)0x7fff001fede9 = t234;
    *(uint64_t*)0x7fff001fede8 = v6433;

    // 0x1427b5330: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t235;
    *(uint8_t*)0x7fff001fedc6 = t236;
    *(uint8_t*)0x7fff001fedc5 = t237;
    *(uint8_t*)0x7fff001fedc4 = t238;
    *(uint8_t*)0x7fff001fedc3 = t239;
    *(uint8_t*)0x7fff001fedc2 = t240;
    *(uint8_t*)0x7fff001fedc1 = t241;
    *(uint64_t*)0x7fff001fedc0 = v6460;

    // 0x1427b5349: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xfd;
    *(uint8_t*)0x7fff001fede6 = 0x2b;
    *(uint8_t*)0x7fff001fede5 = 0xf4;
    *(uint8_t*)0x7fff001fede4 = 0xb8;
    *(uint8_t*)0x7fff001fede3 = 0xbc;
    *(uint8_t*)0x7fff001fede2 = 0x19;
    *(uint8_t*)0x7fff001fede1 = 0x66;
    *(uint64_t*)0x7fff001fede0 = v6483;

    // 0x1427b5383: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6553;

    // 0x1427b53e8: mov qword ptr [r8], r13
    *(uint8_t*)0x7fff001fee47 = t242;
    *(uint8_t*)0x7fff001fee46 = t243;
    *(uint8_t*)0x7fff001fee45 = t244;
    *(uint8_t*)0x7fff001fee44 = t245;
    *(uint8_t*)0x7fff001fee43 = t246;
    *(uint8_t*)0x7fff001fee42 = t247;
    *(uint8_t*)0x7fff001fee41 = t248;
    *(uint64_t*)0x7fff001fee40 = v6684;

    // 0x1427b5415: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
    *(uint64_t*)0x7fff001fee48 = v6748;

    // 0x1427b5438: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t256;
    *(uint8_t*)0x7fff001fee76 = t257;
    *(uint8_t*)0x7fff001fee75 = t258;
    *(uint8_t*)0x7fff001fee74 = t259;
    *(uint8_t*)0x7fff001fee73 = t260;
    *(uint8_t*)0x7fff001fee72 = t261;
    *(uint8_t*)0x7fff001fee71 = t262;
    *(uint64_t*)0x7fff001fee70 = v6785;

    // 0x1427b545a: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t263;
    *(uint8_t*)0x7fff001feece = t264;
    *(uint8_t*)0x7fff001feecd = t265;
    *(uint8_t*)0x7fff001feecc = t266;
    *(uint8_t*)0x7fff001feecb = t267;
    *(uint8_t*)0x7fff001feeca = t268;
    *(uint8_t*)0x7fff001feec9 = t269;
    *(uint64_t*)0x7fff001feec8 = v6843;

    // 0x1427b546f: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v6868;

    // 0x1427b5488: mov ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t277;

    // 0x1427b54bd: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b54fb: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t278;
    *(uint8_t*)0x7fff001fef36 = t279;
    *(uint8_t*)0x7fff001fef35 = t280;
    *(uint8_t*)0x7fff001fef34 = t281;
    *(uint8_t*)0x7fff001fef33 = t282;
    *(uint8_t*)0x7fff001fef32 = t283;
    *(uint8_t*)0x7fff001fef31 = t284;
    *(uint64_t*)0x7fff001fef30 = v7090;

    // 0x1427b5516: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
    *(uint64_t*)0x7fff001fef98 = v7132;

    // 0x1427b5564: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
    *(uint64_t*)0x7fff001fefb0 = v7206;

    // 0x1427b5581: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x2;
    *(uint8_t*)0x7fff001fefde = 0xd4;
    *(uint8_t*)0x7fff001fefdd = 0xb;
    *(uint8_t*)0x7fff001fefdc = 0x47;
    *(uint8_t*)0x7fff001fefdb = 0x43;
    *(uint8_t*)0x7fff001fefda = 0xe6;
    *(uint8_t*)0x7fff001fefd9 = 0x99;
    *(uint64_t*)0x7fff001fefd8 = v7233;

    // 0x1427b55cb: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t299;
    *(uint8_t*)0x7fff001fefe6 = t300;
    *(uint8_t*)0x7fff001fefe5 = t301;
    *(uint8_t*)0x7fff001fefe4 = t302;
    *(uint8_t*)0x7fff001fefe3 = t303;
    *(uint8_t*)0x7fff001fefe2 = t304;
    *(uint8_t*)0x7fff001fefe1 = t305;
    *(uint64_t*)0x7fff001fefe0 = v7307;

    // 0x1427b5610: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x16;
    *(uint64_t*)0x7fff001fefe8 = v7393;

    // 0x14042ace6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x14042aceb;

    // 0x14042acf3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x14042acf7;

    // 0x7017c0ab0ad7591a: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t306;
    *(uint8_t*)0x7017c0ab0ad7591a = t306;

    // 0x7017c0ab0ad7591c: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t307;
    *(uint8_t*)0x7017c0ab0ad7591a = t307;

    // 0x7017c0ab0ad7591e: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t308;
    *(uint8_t*)0x7017c0ab0ad7591a = t308;

    // 0x7017c0ab0ad75920: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t309;
    *(uint8_t*)0x7017c0ab0ad7591a = t309;

    // 0x7017c0ab0ad75922: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t310;
    *(uint8_t*)0x7017c0ab0ad7591a = t310;

    // 0x7017c0ab0ad75924: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t311;
    *(uint8_t*)0x7017c0ab0ad7591a = t311;

    // 0x7017c0ab0ad75926: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t312;
    *(uint8_t*)0x7017c0ab0ad7591a = t312;

    // 0x7017c0ab0ad75928: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t313;
    *(uint8_t*)0x7017c0ab0ad7591a = t313;

    // 0x7017c0ab0ad7592a: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t314;
    *(uint8_t*)0x7017c0ab0ad7591a = t314;

    // 0x7017c0ab0ad7592c: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t315;
    *(uint8_t*)0x7017c0ab0ad7591a = t315;

    // 0x7017c0ab0ad7592e: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t316;
    *(uint8_t*)0x7017c0ab0ad7591a = t316;

    // 0x7017c0ab0ad75930: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t317;
    *(uint8_t*)0x7017c0ab0ad7591a = t317;

    // 0x7017c0ab0ad75932: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t318;
    *(uint8_t*)0x7017c0ab0ad7591a = t318;

    // 0x7017c0ab0ad75934: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t319;
    *(uint8_t*)0x7017c0ab0ad7591a = t319;

    // 0x7017c0ab0ad75936: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t320;
    *(uint8_t*)0x7017c0ab0ad7591a = t320;

    // 0x7017c0ab0ad75938: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t321;
    *(uint8_t*)0x7017c0ab0ad7591a = t321;

    // 0x7017c0ab0ad7593a: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t322;
    *(uint8_t*)0x7017c0ab0ad7591a = t322;

    // 0x7017c0ab0ad7593c: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t323;
    *(uint8_t*)0x7017c0ab0ad7591a = t323;

    // 0x7017c0ab0ad7593e: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t324;
    *(uint8_t*)0x7017c0ab0ad7591a = t324;

    // 0x7017c0ab0ad75940: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t325;
    *(uint8_t*)0x7017c0ab0ad7591a = t325;

    // 0x7017c0ab0ad75942: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t326;
    *(uint8_t*)0x7017c0ab0ad7591a = t326;

    // 0x7017c0ab0ad75944: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t327;
    *(uint8_t*)0x7017c0ab0ad7591a = t327;

    // 0x7017c0ab0ad75946: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t328;
    *(uint8_t*)0x7017c0ab0ad7591a = t328;

    // 0x7017c0ab0ad75948: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t329;
    *(uint8_t*)0x7017c0ab0ad7591a = t329;

    // 0x7017c0ab0ad7594a: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t330;
    *(uint8_t*)0x7017c0ab0ad7591a = t330;

    // 0x7017c0ab0ad7594c: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t331;
    *(uint8_t*)0x7017c0ab0ad7591a = t331;

    // 0x7017c0ab0ad7594e: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t332;
    *(uint8_t*)0x7017c0ab0ad7591a = t332;

    // 0x7017c0ab0ad75950: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t333;
    *(uint8_t*)0x7017c0ab0ad7591a = t333;

    // 0x7017c0ab0ad75952: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t334;
    *(uint8_t*)0x7017c0ab0ad7591a = t334;

    // 0x7017c0ab0ad75954: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t335;
    *(uint8_t*)0x7017c0ab0ad7591a = t335;

    // 0x7017c0ab0ad75956: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t336;
    *(uint8_t*)0x7017c0ab0ad7591a = t336;

    // 0x7017c0ab0ad75958: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t337;
    *(uint8_t*)0x7017c0ab0ad7591a = t337;

    // 0x7017c0ab0ad7595a: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t338;
    *(uint8_t*)0x7017c0ab0ad7591a = t338;

    // 0x7017c0ab0ad7595c: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t339;
    *(uint8_t*)0x7017c0ab0ad7591a = t339;

    // 0x7017c0ab0ad7595e: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t340;
    *(uint8_t*)0x7017c0ab0ad7591a = t340;

    // 0x7017c0ab0ad75960: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t341;
    *(uint8_t*)0x7017c0ab0ad7591a = t341;

    // 0x7017c0ab0ad75962: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t342;
    *(uint8_t*)0x7017c0ab0ad7591a = t342;

    // 0x7017c0ab0ad75964: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t343;
    *(uint8_t*)0x7017c0ab0ad7591a = t343;

    // 0x7017c0ab0ad75966: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t344;
    *(uint8_t*)0x7017c0ab0ad7591a = t344;

    // 0x7017c0ab0ad75968: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t345;
    *(uint8_t*)0x7017c0ab0ad7591a = t345;

    // 0x7017c0ab0ad7596a: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t346;
    *(uint8_t*)0x7017c0ab0ad7591a = t346;

    // 0x7017c0ab0ad7596c: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t347;
    *(uint8_t*)0x7017c0ab0ad7591a = t347;

    // 0x7017c0ab0ad7596e: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = t348;
    *(uint8_t*)0x7017c0ab0ad7591a = t348;
```
