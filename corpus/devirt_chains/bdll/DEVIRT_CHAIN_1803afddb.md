# Devirtualized pseudocode — chain bdll_1803afddb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803afddb` |
| seed | `0x987c10c353f726d` |
| insns_emulated | `861` |
| expected_insns | `769` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 759 |
| raw mem_writes | 1029 |
| stmts after lifting | 1788 |
| constant-only writes before fold | 1145 |
| constant-only writes after fold  | 1145 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 537 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2820)
    t2 = (v3136 - v2954)
    t3 = (v2824 - v3706)
    t4 = (v3708 - v3724)
    t5 = (v3739 + v3731)
    t6 = (v3724 + v3706)
    t7 = (v3753 + v3749)
    t8 = (v5180 ^ v5176)
    t9 = (v5182 * v5176)
   t10 = (v5193 >> 0x3c)
   t11 = (v5202 >> 0x20)
   t12 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
   t13 = (v5220 ^ v5218)
   t14 = (v5222 * v5218)
   t15 = (v5233 >> 0x3c)
   t16 = (v5242 >> 0x20)
   t17 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t18 = (v5211 ^ v5189)
   t19 = (v5258 * v5176)
   t20 = (v5251 ^ v5229)
   t21 = (v5269 * v5218)
   t22 = (v5276 ^ v5265)
   t23 = (v5287 ^ v5280)
   t24 = (v5298 ^ v5296)
   t25 = (v5300 * v5296)
   t26 = (v5311 >> 0x3c)
   t27 = (v5320 >> 0x20)
   t28 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t29 = (v5329 ^ v5307)
   t30 = (v5336 * v5296)
   t31 = (v5343 ^ v5265)
   t32 = (v5354 ^ v5347)
   t33 = (v5356 | v5289)
   t34 = concat(0x0, ((v5420 == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, (((v5420 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v5433 ^ v5431)
   t37 = (v5435 * v5431)
   t38 = (v5446 >> 0x3c)
   t39 = (v5455 >> 0x20)
   t40 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
   t41 = (v5464 ^ v5442)
   t42 = (v5471 * v5431)
   t43 = (v5478 ^ v5265)
   t44 = concat(0x0, ((v5504 == 1) ? 0x1 : 0x0))
   t45 = (v5510 ^ v5508)
   t46 = (v5512 * v5508)
   t47 = (v5523 >> 0x3c)
   t48 = (v5532 >> 0x20)
   t49 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t50 = zext<?>(v5549)
   t51 = zext<?>(v5552)
   t52 = (v5541 ^ v5519)
   t53 = (v5560 * v5508)
   t54 = (v5567 ^ v5265)
   t55 = (v5571 - v4678)
   t56 = (v5578 - v4933)
   t57 = (v5594 - v5411)
   t58 = (v5610 + v5602)
   t59 = (v5612 * v5553)
   t60 = (v5638 + v5646)
   t61 = concat(extract<63:8>(v5650), 0x1)
   t62 = (v5178 - v5694)
   t63 = (v4517 - v5694)
   t64 = (v5728 - v5715)
   t65 = (v5744 + v5715)
   t66 = (v5756 + v5748)
   t67 = (v5696 - v5748)
   t68 = (v5758 + v5774)
   t69 = (v5774 + v5748)
   t70 = -(v5786)
   t71 = (v5794 * v5553)
   t72 = (v5802 + v5778)
   t73 = (v5816 - v5818)
   t74 = concat(extract<63:8>(v5602), 0x0)
   t75 = zext<?>(v5841)
   t76 = concat(extract<63:8>(v5842), 0x9c)
   t77 = concat(extract<63:8>(v5694), 0x1)
   t78 = (v5988 * v5820)
   t79 = (v5995 + v5818)
   t80 = -(v6018)
   t81 = (v6030 - v6032)
   t82 = (v6050 - v6018)
   t83 = (v6052 - v6046)
   t84 = (v6068 + v6046)
   t85 = (v6018 + v6072)
   t86 = (v6022 - v6072)
   t87 = (v6080 + v6098)
   t88 = (v6098 + v6072)
   t89 = -(v6110)
   t90 = (v6118 * v5553)
   t91 = (v6126 + v6102)
   t92 = (v6032 + v6042)
   t93 = (v6157 - v6149)
   t94 = (v6173 - v6149)
   t95 = (v6180 - v6167)
   t96 = (v6196 + v6188)
   t97 = (v6149 + v6167)
   t98 = (v6167 + v6042)
   t99 = (v6206 + v6222)
  t100 = (v6214 + v6222)
  t101 = -(v6234)
  t102 = (v6242 * v5553)
  t103 = (v6250 + v6226)
  t104 = (v6413 * v5553)
  t105 = (v5553 | v6096)
  t106 = (v6439 * v6285)
  t107 = (v6446 + v3172)
  t108 = (v6544 + v6421)
  t109 = (v6560 + v6552)
  t110 = (v6562 + v5650)
  t111 = (v6724 * v6722)
  t112 = (v6730 >> 0x20)
  t113 = (v6739 >> 0x3c)
  t114 = (v6732 >> (zext<64>(extract<7:0>(v6741)) & 0x3f))
  t115 = (v6748 ^ v6726)
  t116 = (v6755 * v6722)
  t117 = (v6762 ^ v6720)
  t118 = (v6773 * v6766)
  t119 = (v6779 ^ v6775)
  t120 = (v6766 * v6796)
  t121 = (v6802 ^ v6798)
  t122 = (v6821 * v6718)
  t123 = extract<127:64>((zext<?>(v6821) * zext<?>(v6718)))
  t124 = extract<63:0>(bvudiv(concat(v6824, v6823), zext<?>(v6610)))
  t125 = extract<63:0>(bvurem(concat(v6824, v6823), zext<?>(v6610)))
  t126 = extract<63:56>(v2059)
  t127 = extract<55:48>(v2059)
  t128 = extract<47:40>(v2059)
  t129 = extract<39:32>(v2059)
  t130 = extract<31:24>(v2059)
  t131 = extract<23:16>(v2059)
  t132 = extract<15:8>(v2059)
  t133 = extract<63:56>(v2050)
  t134 = extract<55:48>(v2050)
  t135 = extract<47:40>(v2050)
  t136 = extract<39:32>(v2050)
  t137 = extract<31:24>(v2050)
  t138 = extract<23:16>(v2050)
  t139 = extract<15:8>(v2050)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2049)
  t155 = extract<55:48>(v2049)
  t156 = extract<47:40>(v2049)
  t157 = extract<39:32>(v2049)
  t158 = extract<31:24>(v2049)
  t159 = extract<23:16>(v2049)
  t160 = extract<15:8>(v2049)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2247)
  t183 = extract<55:48>(v2247)
  t184 = extract<47:40>(v2247)
  t185 = extract<39:32>(v2247)
  t186 = extract<31:24>(v2247)
  t187 = extract<23:16>(v2247)
  t188 = extract<15:8>(v2247)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2053)
  t197 = extract<55:48>(v2053)
  t198 = extract<47:40>(v2053)
  t199 = extract<39:32>(v2053)
  t200 = extract<31:24>(v2053)
  t201 = extract<23:16>(v2053)
  t202 = extract<15:8>(v2053)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2805)
  t211 = extract<55:48>(v2805)
  t212 = extract<47:40>(v2805)
  t213 = extract<39:32>(v2805)
  t214 = extract<31:24>(v2805)
  t215 = extract<23:16>(v2805)
  t216 = extract<15:8>(v2805)
  t217 = extract<63:56>(v2899)
  t218 = extract<55:48>(v2899)
  t219 = extract<47:40>(v2899)
  t220 = extract<39:32>(v2899)
  t221 = extract<31:24>(v2899)
  t222 = extract<23:16>(v2899)
  t223 = extract<15:8>(v2899)
  t224 = extract<63:56>(v2941)
  t225 = extract<55:48>(v2941)
  t226 = extract<47:40>(v2941)
  t227 = extract<39:32>(v2941)
  t228 = extract<31:24>(v2941)
  t229 = extract<23:16>(v2941)
  t230 = extract<15:8>(v2941)
  t231 = extract<63:56>(v2956)
  t232 = extract<55:48>(v2956)
  t233 = extract<47:40>(v2956)
  t234 = extract<39:32>(v2956)
  t235 = extract<31:24>(v2956)
  t236 = extract<23:16>(v2956)
  t237 = extract<15:8>(v2956)
  t238 = extract<63:56>(v2969)
  t239 = extract<55:48>(v2969)
  t240 = extract<47:40>(v2969)
  t241 = extract<39:32>(v2969)
  t242 = extract<31:24>(v2969)
  t243 = extract<23:16>(v2969)
  t244 = extract<15:8>(v2969)
  t245 = extract<63:56>(v2995)
  t246 = extract<55:48>(v2995)
  t247 = extract<47:40>(v2995)
  t248 = extract<39:32>(v2995)
  t249 = extract<31:24>(v2995)
  t250 = extract<23:16>(v2995)
  t251 = extract<15:8>(v2995)
  t252 = extract<63:56>(v3021)
  t253 = extract<55:48>(v3021)
  t254 = extract<47:40>(v3021)
  t255 = extract<39:32>(v3021)
  t256 = extract<31:24>(v3021)
  t257 = extract<23:16>(v3021)
  t258 = extract<15:8>(v3021)
  t259 = (v5482 - v5489)
  t260 = (((v5420 == 1) ? 0x1 : 0x0) & 0x1)
  t261 = zext<?>(v5548)
  t262 = (extract<31:0>(v5506) & v5549)
  t263 = extract<63:56>(v5650)
  t264 = extract<55:48>(v5650)
  t265 = extract<47:40>(v5650)
  t266 = extract<39:32>(v5650)
  t267 = extract<31:24>(v5650)
  t268 = extract<23:16>(v5650)
  t269 = extract<15:8>(v5650)
  t270 = extract<31:0>(v5839)
  t271 = extract<63:56>(v5896)
  t272 = extract<55:48>(v5896)
  t273 = extract<47:40>(v5896)
  t274 = extract<39:32>(v5896)
  t275 = extract<31:24>(v5896)
  t276 = extract<23:16>(v5896)
  t277 = extract<15:8>(v5896)
  t278 = extract<63:56>(v5814)
  t279 = extract<55:48>(v5814)
  t280 = extract<47:40>(v5814)
  t281 = extract<39:32>(v5814)
  t282 = extract<31:24>(v5814)
  t283 = extract<23:16>(v5814)
  t284 = extract<15:8>(v5814)
  t285 = extract<63:56>(v5999)
  t286 = extract<55:48>(v5999)
  t287 = extract<47:40>(v5999)
  t288 = extract<39:32>(v5999)
  t289 = extract<31:24>(v5999)
  t290 = extract<23:16>(v5999)
  t291 = extract<15:8>(v5999)
  t292 = extract<63:56>(v6130)
  t293 = extract<55:48>(v6130)
  t294 = extract<47:40>(v6130)
  t295 = extract<39:32>(v6130)
  t296 = extract<31:24>(v6130)
  t297 = extract<23:16>(v6130)
  t298 = extract<15:8>(v6130)
  t299 = extract<63:56>(v6254)
  t300 = extract<55:48>(v6254)
  t301 = extract<47:40>(v6254)
  t302 = extract<39:32>(v6254)
  t303 = extract<31:24>(v6254)
  t304 = extract<23:16>(v6254)
  t305 = extract<15:8>(v6254)
  t306 = extract<63:56>(v6450)
  t307 = extract<55:48>(v6450)
  t308 = extract<47:40>(v6450)
  t309 = extract<39:32>(v6450)
  t310 = extract<31:24>(v6450)
  t311 = extract<23:16>(v6450)
  t312 = extract<15:8>(v6450)
  t313 = extract<63:56>(v6646)
  t314 = extract<55:48>(v6646)
  t315 = extract<47:40>(v6646)
  t316 = extract<39:32>(v6646)
  t317 = extract<31:24>(v6646)
  t318 = extract<23:16>(v6646)
  t319 = extract<15:8>(v6646)
  t320 = extract<63:56>(v6604)
  t321 = extract<55:48>(v6604)
  t322 = extract<47:40>(v6604)
  t323 = extract<39:32>(v6604)
  t324 = extract<31:24>(v6604)
  t325 = extract<23:16>(v6604)
  t326 = extract<15:8>(v6604)
  t327 = extract<63:56>(v6638)
  t328 = extract<55:48>(v6638)
  t329 = extract<47:40>(v6638)
  t330 = extract<39:32>(v6638)
  t331 = extract<31:24>(v6638)
  t332 = extract<23:16>(v6638)
  t333 = extract<15:8>(v6638)
  t334 = (v6632 & v6781)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181053191: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180603733: mov rbp, rsp
    rbp = v2770;

    // 0x18060373d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180603745: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180603751: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180603756: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18060375e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18060376d: mov rdi, rcx
    rdi = v2824;

    // 0x180603770: sub rdi, rsi
    rdi = t1;

    // 0x1806037ae: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1806037d3: imul rdi, r8
    rdi = v2828;

    // 0x1806037d7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806037e6: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1806037ee: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1806037fd: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18060381b: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18060382a: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180603839: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180603869: or rsi, r10
    rsi = v3040;

    // 0x180603889: mov rdi, rcx
    rdi = v2824;

    // 0x18060388f: imul rdi, r8
    rdi = v3113;

    // 0x180603897: mov rsi, rcx
    rsi = v2824;

    // 0x18060389a: sub rsi, rdx
    rsi = t2;

    // 0x18060389d: imul rsi, r8
    rsi = v3138;

    // 0x1806038da: mov rdx, rcx
    rdx = v2824;

    // 0x1806038e0: mov rdi, rdx
    rdi = v3213;

    // 0x1806038f3: imul r10, r8
    r10 = v3233;

    // 0x18060397b: imul rsi, r9
    rsi = v3365;

    // 0x18060399f: mov rax, r15
    rax = v2897;

    // 0x1806039a6: imul r10, r15
    r10 = v3404;

    // 0x1806039d7: mov r15, qword ptr [rbp - 0x18]
    r15 = v2867;

    // 0x1806039db: imul rbx, r15
    rbx = v3456;

    // 0x1806039ef: mov r10, r14
    r10 = v3008;

    // 0x180603a0f: imul rbx, r8
    rbx = v3526;

    // 0x180603a4e: imul rsi, r9
    rsi = v3597;

    // 0x180603a65: imul rdi, rax
    rdi = v3627;

    // 0x180603a8f: imul r10, r15
    r10 = v3666;

    // 0x180603aa4: mov rax, qword ptr [rbp - 0x20]
    rax = v3021;

    // 0x180603aa8: sub rcx, rax
    rcx = t3;

    // 0x180603aab: mov rdx, r8
    rdx = v2935;

    // 0x180603aae: imul rdx, rcx
    rdx = v3708;

    // 0x180603abf: sub rcx, rsi
    rcx = t4;

    // 0x180603acc: add rdi, rcx
    rdi = t5;

    // 0x180603acf: imul rdi, r8
    rdi = v3741;

    // 0x180603ad3: add rsi, rax
    rsi = t6;

    // 0x180603ae0: mov r14, r10
    r14 = v3704;

    // 0x180603ae3: xor r14, rbx
    r14 = v3761;

    // 0x180603aea: mov rcx, r14
    rcx = v3772;

    // 0x180603af1: mov r8, r14
    r8 = v3772;

    // 0x180603afb: add rsi, rdi
    rsi = t7;

    // 0x180603b0f: mov r14, r10
    r14 = v3704;

    // 0x180603b12: xor r14, rbx
    r14 = v3820;

    // 0x180603b19: mov rcx, r14
    rcx = v3831;

    // 0x180603b20: mov rdi, r14
    rdi = v3831;

    // 0x180603b4b: mov r14, r10
    r14 = v3704;

    // 0x180603b4e: xor r14, r8
    r14 = v3888;

    // 0x180603b55: mov rcx, r14
    rcx = v3899;

    // 0x180603b5c: mov r15, r14
    r15 = v3899;

    // 0x180603b92: mov r15, r10
    r15 = v3704;

    // 0x180603b95: xor r15, r14
    r15 = v3969;

    // 0x180603b9c: mov rcx, r15
    rcx = v3980;

    // 0x180603baa: mov r12, r15
    r12 = v3980;

    // 0x180603bde: mov r15, r10
    r15 = v3704;

    // 0x180603be1: xor r15, r14
    r15 = v4061;

    // 0x180603be8: mov rcx, r15
    rcx = v4072;

    // 0x180603bef: mov r12, r15
    r12 = v4072;

    // 0x180603c1b: mov rax, qword ptr [rbp - 0x20]
    rax = v3021;

    // 0x180603c1f: mov rax, qword ptr [rdx + rax]
    rax = v3272;

    // 0x180603c42: mov rdx, r10
    rdx = v3704;

    // 0x180603c45: xor rdx, rax
    rdx = v4182;

    // 0x180603c4c: mov rcx, rdx
    rcx = v4193;

    // 0x180603c53: mov r8, rdx
    r8 = v4193;

    // 0x180603c6a: mov r14, r10
    r14 = v3704;

    // 0x180603c6d: xor r14, rdi
    r14 = v4229;

    // 0x180603c74: mov rcx, r14
    rcx = v4240;

    // 0x180603c7b: mov rdx, r14
    rdx = v4240;

    // 0x180603c9d: mov rdi, r10
    rdi = v3704;

    // 0x180603ca0: xor rdi, rax
    rdi = v4291;

    // 0x180603ca7: mov rcx, rdi
    rcx = v4302;

    // 0x180603cae: mov r14, rdi
    r14 = v4302;

    // 0x180603cc5: mov rdx, rcx
    rdx = v4333;

    // 0x180603ce6: mov rdi, rax
    rdi = v4373;

    // 0x180603d11: sub rax, rbx
    rax = v4426;

    // 0x180603d1b: imul rax, rcx
    rax = v4428;

    // 0x180603d1f: mov rcx, rdx
    rcx = v4340;

    // 0x180603d32: mov rdi, r10
    rdi = v3704;

    // 0x180603d3c: xor r10, r14
    r10 = v4464;

    // 0x180603d43: mov rcx, r10
    rcx = v4486;

    // 0x180603d4a: mov r15, r10
    r15 = v4486;

    // 0x180603d5e: mov r11, qword ptr [rcx + rsi]
    r11 = v3272;

    // 0x180603d8e: mov r10, rsi
    r10 = v4570;

    // 0x180603d9f: mov rsi, rdi
    rsi = v4466;

    // 0x180603da2: xor rsi, rdx
    rsi = v4590;

    // 0x180603da9: mov rcx, rsi
    rcx = v4601;

    // 0x180603db0: mov r9, rsi
    r9 = v4601;

    // 0x180603dc4: add rax, rbx
    rax = v4449;

    // 0x180603ddb: add r14, rax
    r14 = v4648;

    // 0x180603de8: mov r8, r11
    r8 = v4517;

    // 0x180603df2: mov rcx, r8
    rcx = v4697;

    // 0x180603df9: mov rsi, r8
    rsi = v4697;

    // 0x180603e0d: mov rbx, r11
    rbx = v4517;

    // 0x180603e17: mov rcx, rbx
    rcx = v4737;

    // 0x180603e1e: mov rax, rbx
    rax = v4737;

    // 0x180603e50: mov r8, r11
    r8 = v4517;

    // 0x180603e5a: mov rcx, r8
    rcx = v4815;

    // 0x180603e61: mov r9, r8
    r9 = v4815;

    // 0x180603e92: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2897;

    // 0x180603ead: imul r8, rcx
    r8 = v4908;

    // 0x180603eb1: mov r10, r8
    r10 = v4929;

    // 0x180603ecb: mov r8, r11
    r8 = v4517;

    // 0x180603ed5: mov rcx, r8
    rcx = v4973;

    // 0x180603edc: mov r9, r8
    r9 = v4973;

    // 0x180603f0f: mov r8, rsi
    r8 = v5046;

    // 0x180603f20: mov rsi, r11
    rsi = v4517;

    // 0x180603f2a: mov rcx, rsi
    rcx = v5077;

    // 0x180603f31: mov rdi, rsi
    rdi = v5077;

    // 0x180603f49: mov rax, rdi
    rax = v5117;

    // 0x180603f52: mov rdi, r10
    rdi = v4933;

    // 0x180603f70: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2956;

    // 0x180603f77: mov rsi, r12
    rsi = v5178;

    // 0x180603f7a: xor rsi, rax
    rsi = t8;

    // 0x180603f7d: imul rsi, rax
    rsi = t9;

    // 0x180603f81: mov rcx, rsi
    rcx = v5189;

    // 0x180603f84: shr rcx, 0x3c
    rcx = t10;

    // 0x180603f88: mov rdx, rsi
    rdx = v5189;

    // 0x180603f8b: shr rdx, 0x20
    rdx = t11;

    // 0x180603f8f: shr rdx, cl
    rdx = t12;

    // 0x180603f9c: mov r13, r12
    r13 = v5178;

    // 0x180603f9f: xor r13, r9
    r13 = t13;

    // 0x180603fa2: imul r13, r9
    r13 = t14;

    // 0x180603fa6: mov rcx, r13
    rcx = v5229;

    // 0x180603fa9: shr rcx, 0x3c
    rcx = t15;

    // 0x180603fad: mov rbx, r13
    rbx = v5229;

    // 0x180603fb0: shr rbx, 0x20
    rbx = t16;

    // 0x180603fb4: shr rbx, cl
    rbx = t17;

    // 0x180603fb7: xor rdx, rsi
    rdx = t18;

    // 0x180603fba: imul rdx, rax
    rdx = t19;

    // 0x180603fbe: xor rbx, r13
    rbx = t20;

    // 0x180603fc1: imul rbx, r9
    rbx = t21;

    // 0x180603fc5: xor rbx, rdx
    rbx = t22;

    // 0x180603fd2: xor r9, rbx
    r9 = t23;

    // 0x180603fdf: mov rsi, r12
    rsi = v5178;

    // 0x180603fe2: xor rsi, rax
    rsi = t24;

    // 0x180603fe5: imul rsi, rax
    rsi = t25;

    // 0x180603fe9: mov rcx, rsi
    rcx = v5307;

    // 0x180603fec: shr rcx, 0x3c
    rcx = t26;

    // 0x180603ff0: mov rbx, rsi
    rbx = v5307;

    // 0x180603ff3: shr rbx, 0x20
    rbx = t27;

    // 0x180603ff7: shr rbx, cl
    rbx = t28;

    // 0x180603ffa: xor rbx, rsi
    rbx = t29;

    // 0x180603ffd: imul rbx, rax
    rbx = t30;

    // 0x180604001: xor rbx, rdx
    rbx = t31;

    // 0x18060400e: xor rcx, rbx
    rcx = t32;

    // 0x180604015: mov rax, qword ptr [rbp - 0x18]
    rax = v2867;

    // 0x18060401e: lea rsi, [rdi + r10]
    rsi = v5153;

    // 0x18060403a: imul rdi, r8
    rdi = v5390;

    // 0x18060403e: or rcx, r9
    rcx = t33;

    // 0x180604041: sete bl
    rbx = t34;

    // 0x180604044: and bl, al
    rbx = t35;

    // 0x180604050: mov rax, r12
    rax = v5178;

    // 0x180604053: xor rax, r9
    rax = t36;

    // 0x180604056: imul rax, r9
    rax = t37;

    // 0x18060405a: mov rcx, rax
    rcx = v5442;

    // 0x18060405d: shr rcx, 0x3c
    rcx = t38;

    // 0x180604061: mov r13, rax
    r13 = v5442;

    // 0x180604064: shr r13, 0x20
    r13 = t39;

    // 0x180604068: shr r13, cl
    r13 = t40;

    // 0x18060406b: xor r13, rax
    r13 = t41;

    // 0x18060406e: imul r13, r9
    r13 = t42;

    // 0x180604072: xor r13, rdx
    r13 = t43;

    // 0x180604085: sete r15b
    r15 = t44;

    // 0x180604093: mov rax, r12
    rax = v5178;

    // 0x180604096: xor rax, r8
    rax = t45;

    // 0x180604099: imul rax, r8
    rax = t46;

    // 0x18060409d: mov rcx, rax
    rcx = v5519;

    // 0x1806040a0: shr rcx, 0x3c
    rcx = t47;

    // 0x1806040a4: mov r13, rax
    r13 = v5519;

    // 0x1806040a7: shr r13, 0x20
    r13 = t48;

    // 0x1806040ab: shr r13, cl
    r13 = t49;

    // 0x1806040ae: movzx ecx, bl
    rcx = t50;

    // 0x1806040b1: and r15d, ecx
    r15 = t51;

    // 0x1806040b4: xor r13, rax
    r13 = t52;

    // 0x1806040b7: imul r13, r8
    r13 = t53;

    // 0x1806040bb: xor r13, rdx
    r13 = t54;

    // 0x1806040be: sub r13, r14
    r13 = t55;

    // 0x1806040c1: sub r13, qword ptr [rbp - 0x60]
    r13 = t56;

    // 0x1806040c5: sub r13, r10
    r13 = v5586;

    // 0x1806040c8: sub r13, rdi
    r13 = t57;

    // 0x1806040d5: add rax, r13
    rax = t58;

    // 0x1806040ec: imul rax, r15
    rax = t59;

    // 0x1806040f0: add rcx, rax
    rcx = t60;

    // 0x1806040f7: mov rax, qword ptr [rbp - 0x20]
    rax = v4436;

    // 0x1806040fe: mov cl, byte ptr [rbp - 2]
    rcx = t61;

    // 0x180604101: or cl, byte ptr [rbp - 4]
    rcx = t61;

    // 0x180604104: or cl, al
    rcx = t61;

    // 0x180604106: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x18060410d: sub r12, rdx
    r12 = t62;

    // 0x180604114: or r8, qword ptr [rbp - 0x50]
    r8 = v5704;

    // 0x180604118: mov rax, r8
    rax = v5706;

    // 0x18060411b: imul rax, r12
    rax = v5696;

    // 0x18060411f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5046;

    // 0x180604123: or r9, qword ptr [rbp - 0x48]
    r9 = v4916;

    // 0x180604127: sub r11, rdx
    r11 = t63;

    // 0x18060412a: sub r11, rax
    r11 = t64;

    // 0x18060412d: imul r11, r9
    r11 = v5736;

    // 0x180604131: add r11, rax
    r11 = t65;

    // 0x180604134: mov rax, rdx
    rax = v5694;

    // 0x180604137: add rax, r11
    rax = t66;

    // 0x18060413a: sub r12, r11
    r12 = t67;

    // 0x18060413d: imul r12, qword ptr [rbp - 0x38]
    r12 = v5766;

    // 0x180604142: add rax, r12
    rax = t68;

    // 0x180604145: add r12, r11
    r12 = t69;

    // 0x180604148: neg r12
    r12 = t70;

    // 0x18060414b: imul r12, r15
    r12 = t71;

    // 0x18060414f: add r12, rax
    r12 = t72;

    // 0x180604152: mov r10, r12
    r10 = v5806;

    // 0x180604155: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2899;

    // 0x18060415c: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2995;

    // 0x180604163: sub r11, r14
    r11 = t73;

    // 0x180604171: mov r13b, byte ptr [rbp - 5]
    r13 = t74;

    // 0x180604175: mov eax, r13d
    rax = t75;

    // 0x180604178: or al, sil
    rax = t76;

    // 0x180604181: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5022;

    // 0x180604189: setne dl
    rdx = t77;

    // 0x18060418c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4546;

    // 0x180604197: or dl, bl
    rdx = t77;

    // 0x1806041a0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1806041a7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5650;

    // 0x1806041e3: or r10d, r15d
    r10 = t51;

    // 0x1806041e6: imul r10, r11
    r10 = t78;

    // 0x1806041ea: add r10, r14
    r10 = t79;

    // 0x1806041f2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2941;

    // 0x1806041f9: mov r14, qword ptr [rbp - 0x88]
    r14 = v3704;

    // 0x180604200: sub r14, rsi
    r14 = t80;

    // 0x180604203: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2982;

    // 0x18060420a: mov r10, qword ptr [rbp - 0x100]
    r10 = v2969;

    // 0x180604211: sub r11, r10
    r11 = t81;

    // 0x180604214: imul r11, r8
    r11 = v6034;

    // 0x180604218: imul r8, r14
    r8 = v6022;

    // 0x18060421c: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3272;

    // 0x180604223: sub rbx, rsi
    rbx = t82;

    // 0x180604226: sub rbx, r8
    rbx = t83;

    // 0x180604229: imul rbx, r9
    rbx = v6060;

    // 0x18060422d: add rbx, r8
    rbx = t84;

    // 0x180604230: add rsi, rbx
    rsi = t85;

    // 0x180604233: sub r14, rbx
    r14 = t86;

    // 0x180604236: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5398;

    // 0x18060423a: imul r14, rdx
    r14 = v6088;

    // 0x18060423e: add rsi, r14
    rsi = t87;

    // 0x180604241: add r14, rbx
    r14 = t88;

    // 0x180604244: neg r14
    r14 = t89;

    // 0x180604247: imul r14, r15
    r14 = t90;

    // 0x18060424b: add r14, rsi
    r14 = t91;

    // 0x180604256: add r10, r11
    r10 = t92;

    // 0x180604259: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4154;

    // 0x180604260: sub rbx, r10
    rbx = t93;

    // 0x180604263: imul rbx, r9
    rbx = v6159;

    // 0x180604275: sub rsi, r10
    rsi = t94;

    // 0x180604278: sub rsi, rbx
    rsi = t95;

    // 0x180604285: add rdi, rsi
    rdi = t96;

    // 0x180604288: add r10, rbx
    r10 = t97;

    // 0x18060428b: add rbx, r11
    rbx = t98;

    // 0x18060428e: imul rdi, rdx
    rdi = v6198;

    // 0x180604292: add r10, rdi
    r10 = t99;

    // 0x180604295: add rbx, rdi
    rbx = t100;

    // 0x180604298: neg rbx
    rbx = t101;

    // 0x18060429b: imul rbx, r15
    rbx = t102;

    // 0x18060429f: add rbx, r10
    rbx = t103;

    // 0x1806042aa: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3008;

    // 0x1806042cf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4395;

    // 0x1806042e4: add rdi, rbx
    rdi = v6301;

    // 0x1806042e7: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6303;

    // 0x180604301: sub rbx, r8
    rbx = v6315;

    // 0x180604311: imul r10, qword ptr [rbp - 0x48]
    r10 = v6347;

    // 0x18060432b: sub rbx, r11
    rbx = v6359;

    // 0x18060433b: imul r14, rdx
    r14 = v6391;

    // 0x18060434f: imul r13, r15
    r13 = t104;

    // 0x180604353: or r15, rdx
    r15 = t105;

    // 0x180604359: or rax, r15
    rax = v6425;

    // 0x18060435c: imul rax, rsi
    rax = t106;

    // 0x180604360: add rax, qword ptr [rbp - 0x110]
    rax = t107;

    // 0x180604397: add rax, qword ptr [rbp - 0xe8]
    rax = v2818;

    // 0x1806043a1: add rax, r8
    rax = v6512;

    // 0x1806043a7: add rax, r11
    rax = v6528;

    // 0x1806043ad: add rax, r13
    rax = t108;

    // 0x1806043ba: add rdx, rax
    rdx = t109;

    // 0x1806043bd: add rdx, qword ptr [rbp - 0x18]
    rdx = t110;

    // 0x1806043c8: pop rbp
    rbp = v2057;

    // 0x1803c694f: mov rsp, r12
    rsp = v5894;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5814;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5999;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6130;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6254;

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
    rax = v6450;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6620;

    // 0x18014a178: mov rax, rcx
    rax = v6618;

    // 0x18014a185: mov rsi, rcx
    rsi = v6618;

    // 0x18014a188: imul rsi, r11
    rsi = t111;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6726;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t112;

    // 0x18014a193: mov rcx, rsi
    rcx = v6726;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t113;

    // 0x18014a19a: shr rdx, cl
    rdx = t114;

    // 0x18014a19d: xor rdx, rsi
    rdx = t115;

    // 0x18014a1a0: imul rdx, r11
    rdx = t116;

    // 0x18014a1a4: xor rdx, rax
    rdx = t117;

    // 0x18014a1b1: imul rax, rdx
    rax = t118;

    // 0x18014a1bf: xor rcx, rax
    rcx = t119;

    // 0x18014a1d1: imul rdx, rax
    rdx = t120;

    // 0x18014a1df: xor rsi, rdx
    rsi = t121;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6781;

    // 0x18014a1ea: mov rax, r11
    rax = v6811;

    // 0x18014a1ed: mul r10
    rax = t122;
    rdx = t123;

    // 0x18014a1f0: div r8
    rax = t124;
    rdx = t125;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t126;
    *(uint8_t*)0x7fff001fee4e = t127;
    *(uint8_t*)0x7fff001fee4d = t128;
    *(uint8_t*)0x7fff001fee4c = t129;
    *(uint8_t*)0x7fff001fee4b = t130;
    *(uint8_t*)0x7fff001fee4a = t131;
    *(uint8_t*)0x7fff001fee49 = t132;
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
    *(uint8_t*)0x7fff001fee7f = t133;
    *(uint8_t*)0x7fff001fee7e = t134;
    *(uint8_t*)0x7fff001fee7d = t135;
    *(uint8_t*)0x7fff001fee7c = t136;
    *(uint8_t*)0x7fff001fee7b = t137;
    *(uint8_t*)0x7fff001fee7a = t138;
    *(uint8_t*)0x7fff001fee79 = t139;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001feebf = t147;
    *(uint8_t*)0x7fff001feebe = t148;
    *(uint8_t*)0x7fff001feebd = t149;
    *(uint8_t*)0x7fff001feebc = t150;
    *(uint8_t*)0x7fff001feebb = t151;
    *(uint8_t*)0x7fff001feeba = t152;
    *(uint8_t*)0x7fff001feeb9 = t153;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t154;
    *(uint8_t*)0x7fff001feec6 = t155;
    *(uint8_t*)0x7fff001feec5 = t156;
    *(uint8_t*)0x7fff001feec4 = t157;
    *(uint8_t*)0x7fff001feec3 = t158;
    *(uint8_t*)0x7fff001feec2 = t159;
    *(uint8_t*)0x7fff001feec1 = t160;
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
    *(uint8_t*)0x7fff001feee7 = t161;
    *(uint8_t*)0x7fff001feee6 = t162;
    *(uint8_t*)0x7fff001feee5 = t163;
    *(uint8_t*)0x7fff001feee4 = t164;
    *(uint8_t*)0x7fff001feee3 = t165;
    *(uint8_t*)0x7fff001feee2 = t166;
    *(uint8_t*)0x7fff001feee1 = t167;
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
    *(uint8_t*)0x7fff001feeff = t168;
    *(uint8_t*)0x7fff001feefe = t169;
    *(uint8_t*)0x7fff001feefd = t170;
    *(uint8_t*)0x7fff001feefc = t171;
    *(uint8_t*)0x7fff001feefb = t172;
    *(uint8_t*)0x7fff001feefa = t173;
    *(uint8_t*)0x7fff001feef9 = t174;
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
    *(uint8_t*)0x7fff001fef0f = t175;
    *(uint8_t*)0x7fff001fef0e = t176;
    *(uint8_t*)0x7fff001fef0d = t177;
    *(uint8_t*)0x7fff001fef0c = t178;
    *(uint8_t*)0x7fff001fef0b = t179;
    *(uint8_t*)0x7fff001fef0a = t180;
    *(uint8_t*)0x7fff001fef09 = t181;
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
    *(uint8_t*)0x7fff001fef37 = t182;
    *(uint8_t*)0x7fff001fef36 = t183;
    *(uint8_t*)0x7fff001fef35 = t184;
    *(uint8_t*)0x7fff001fef34 = t185;
    *(uint8_t*)0x7fff001fef33 = t186;
    *(uint8_t*)0x7fff001fef32 = t187;
    *(uint8_t*)0x7fff001fef31 = t188;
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
    *(uint8_t*)0x7fff001fef67 = t189;
    *(uint8_t*)0x7fff001fef66 = t190;
    *(uint8_t*)0x7fff001fef65 = t191;
    *(uint8_t*)0x7fff001fef64 = t192;
    *(uint8_t*)0x7fff001fef63 = t193;
    *(uint8_t*)0x7fff001fef62 = t194;
    *(uint8_t*)0x7fff001fef61 = t195;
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
    *(uint8_t*)0x7fff001fef7f = t196;
    *(uint8_t*)0x7fff001fef7e = t197;
    *(uint8_t*)0x7fff001fef7d = t198;
    *(uint8_t*)0x7fff001fef7c = t199;
    *(uint8_t*)0x7fff001fef7b = t200;
    *(uint8_t*)0x7fff001fef7a = t201;
    *(uint8_t*)0x7fff001fef79 = t202;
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
    *(uint8_t*)0x7fff001fefbf = t203;
    *(uint8_t*)0x7fff001fefbe = t204;
    *(uint8_t*)0x7fff001fefbd = t205;
    *(uint8_t*)0x7fff001fefbc = t206;
    *(uint8_t*)0x7fff001fefbb = t207;
    *(uint8_t*)0x7fff001fefba = t208;
    *(uint8_t*)0x7fff001fefb9 = t209;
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

    // 0x1803afdf2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810531a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810531b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180603732: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180603741: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x91;
    *(uint8_t*)0x7fff001fedde = 0xd6;
    *(uint8_t*)0x7fff001feddd = 0xa4;
    *(uint8_t*)0x7fff001feddc = 0xf6;
    *(uint8_t*)0x7fff001feddb = 0xbb;
    *(uint8_t*)0x7fff001fedda = 0xb8;
    *(uint8_t*)0x7fff001fedd9 = 0xd8;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18060374a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t210;
    *(uint8_t*)0x7fff001fed66 = t211;
    *(uint8_t*)0x7fff001fed65 = t212;
    *(uint8_t*)0x7fff001fed64 = t213;
    *(uint8_t*)0x7fff001fed63 = t214;
    *(uint8_t*)0x7fff001fed62 = t215;
    *(uint8_t*)0x7fff001fed61 = t216;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x18060377d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7770ae3576993db;

    // 0x180603790: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7770ae3576993dc;

    // 0x180603796: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1806037a7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2d28d548e2b614e8;

    // 0x1806037b3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t217;
    *(uint8_t*)0x7fff001fed56 = t218;
    *(uint8_t*)0x7fff001fed55 = t219;
    *(uint8_t*)0x7fff001fed54 = t220;
    *(uint8_t*)0x7fff001fed53 = t221;
    *(uint8_t*)0x7fff001fed52 = t222;
    *(uint8_t*)0x7fff001fed51 = t223;
    *(uint64_t*)0x7fff001fed50 = v2899;

    // 0x1806037c4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2d28d548e2b614e7;

    // 0x1806037ca: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1806037df: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t224;
    *(uint8_t*)0x7fff001fed46 = t225;
    *(uint8_t*)0x7fff001fed45 = t226;
    *(uint8_t*)0x7fff001fed44 = t227;
    *(uint8_t*)0x7fff001fed43 = t228;
    *(uint8_t*)0x7fff001fed42 = t229;
    *(uint8_t*)0x7fff001fed41 = t230;
    *(uint64_t*)0x7fff001fed40 = v2941;

    // 0x1806037f6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t231;
    *(uint8_t*)0x7fff001fed7e = t232;
    *(uint8_t*)0x7fff001fed7d = t233;
    *(uint8_t*)0x7fff001fed7c = t234;
    *(uint8_t*)0x7fff001fed7b = t235;
    *(uint8_t*)0x7fff001fed7a = t236;
    *(uint8_t*)0x7fff001fed79 = t237;
    *(uint64_t*)0x7fff001fed78 = v2956;

    // 0x180603805: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t238;
    *(uint8_t*)0x7fff001fed36 = t239;
    *(uint8_t*)0x7fff001fed35 = t240;
    *(uint8_t*)0x7fff001fed34 = t241;
    *(uint8_t*)0x7fff001fed33 = t242;
    *(uint8_t*)0x7fff001fed32 = t243;
    *(uint8_t*)0x7fff001fed31 = t244;
    *(uint64_t*)0x7fff001fed30 = v2969;

    // 0x180603814: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2982;

    // 0x180603823: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t245;
    *(uint8_t*)0x7fff001fed76 = t246;
    *(uint8_t*)0x7fff001fed75 = t247;
    *(uint8_t*)0x7fff001fed74 = t248;
    *(uint8_t*)0x7fff001fed73 = t249;
    *(uint8_t*)0x7fff001fed72 = t250;
    *(uint8_t*)0x7fff001fed71 = t251;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x180603832: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3008;

    // 0x180603841: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t252;
    *(uint8_t*)0x7fff001fee16 = t253;
    *(uint8_t*)0x7fff001fee15 = t254;
    *(uint8_t*)0x7fff001fee14 = t255;
    *(uint8_t*)0x7fff001fee13 = t256;
    *(uint8_t*)0x7fff001fee12 = t257;
    *(uint8_t*)0x7fff001fee11 = t258;
    *(uint64_t*)0x7fff001fee10 = v3021;

    // 0x18060385e: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180603893: mov qword ptr [rdi + rsi], r10
    *(uint64_t*)0x7fff001fed18 = v3103;

    // 0x1806038ae: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x84;
    *(uint8_t*)0x7fff001fed2e = 0xb5;
    *(uint8_t*)0x7fff001fed2d = 0x7e;
    *(uint8_t*)0x7fff001fed2c = 0x95;
    *(uint8_t*)0x7fff001fed2b = 0xc5;
    *(uint8_t*)0x7fff001fed2a = 0xcb;
    *(uint8_t*)0x7fff001fed29 = 0xd7;
    *(uint64_t*)0x7fff001fed28 = v3152;

    // 0x1806038c2: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x2f;
    *(uint8_t*)0x7fff001fed26 = 0x7;
    *(uint8_t*)0x7fff001fed25 = 0xa1;
    *(uint8_t*)0x7fff001fed24 = 0xc7;
    *(uint8_t*)0x7fff001fed23 = 0x39;
    *(uint8_t*)0x7fff001fed22 = 0x15;
    *(uint8_t*)0x7fff001fed21 = 0x1d;
    *(uint64_t*)0x7fff001fed20 = v3172;

    // 0x1806038c9: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed18 = v3172;

    // 0x180603917: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x73;
    *(uint8_t*)0x7fff001fed5e = 0x4c;
    *(uint8_t*)0x7fff001fed5d = 0x92;
    *(uint8_t*)0x7fff001fed5c = 0x35;
    *(uint8_t*)0x7fff001fed5b = 0x16;
    *(uint8_t*)0x7fff001fed5a = 0x83;
    *(uint8_t*)0x7fff001fed59 = 0x2a;
    *(uint64_t*)0x7fff001fed58 = v3272;

    // 0x180603928: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fed1f = 0x73;
    *(uint8_t*)0x7fff001fed1e = 0x4c;
    *(uint8_t*)0x7fff001fed1d = 0x92;
    *(uint8_t*)0x7fff001fed1c = 0x35;
    *(uint8_t*)0x7fff001fed1b = 0x16;
    *(uint8_t*)0x7fff001fed1a = 0x83;
    *(uint8_t*)0x7fff001fed19 = 0x2a;
    *(uint64_t*)0x7fff001fed18 = v3272;

    // 0x180603943: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x87ef52e84f486579;

    // 0x180603946: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180603957: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x87ef52e84f48657a;

    // 0x1806039a2: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x1806039cd: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x180603a20: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x18031fcef = 0x0;
    *(uint8_t*)0x18031fcee = 0x0;
    *(uint8_t*)0x18031fced = 0x0;
    *(uint8_t*)0x18031fcec = 0x0;
    *(uint8_t*)0x18031fceb = 0x0;
    *(uint8_t*)0x18031fcea = 0x0;
    *(uint8_t*)0x18031fce9 = 0x0;
    *(uint64_t*)0x18031fce8 = v3548;

    // 0x180603b7d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x88b3a241913299e;

    // 0x180603b84: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180603ba3: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180603bca: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdbc33af13d521095;

    // 0x180603bd0: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180603bff: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180603c18: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2f8ca561aef6d4c6;

    // 0x180603c23: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x73;
    *(uint8_t*)0x7fff001fed86 = 0x4c;
    *(uint8_t*)0x7fff001fed85 = 0x92;
    *(uint8_t*)0x7fff001fed84 = 0x35;
    *(uint8_t*)0x7fff001fed83 = 0x16;
    *(uint8_t*)0x7fff001fed82 = 0x83;
    *(uint8_t*)0x7fff001fed81 = 0x2a;
    *(uint64_t*)0x7fff001fed80 = v4154;

    // 0x180603c31: mov dword ptr [rbp - 0x2c], edi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x180603c34: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180603cc8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x55;
    *(uint8_t*)0x7fff001fed9e = 0x64;
    *(uint8_t*)0x7fff001fed9d = 0x78;
    *(uint8_t*)0x7fff001fed9c = 0x1f;
    *(uint8_t*)0x7fff001fed9b = 0x41;
    *(uint8_t*)0x7fff001fed9a = 0x3c;
    *(uint8_t*)0x7fff001fed99 = 0x11;
    *(uint64_t*)0x7fff001fed98 = v4333;

    // 0x180603ce9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xdc;
    *(uint8_t*)0x7fff001feda6 = 0xdc;
    *(uint8_t*)0x7fff001feda5 = 0x46;
    *(uint8_t*)0x7fff001feda4 = 0xd4;
    *(uint8_t*)0x7fff001feda3 = 0x3f;
    *(uint8_t*)0x7fff001feda2 = 0xf9;
    *(uint8_t*)0x7fff001feda1 = 0x6f;
    *(uint64_t*)0x7fff001feda0 = v4373;

    // 0x180603cf6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4395;

    // 0x180603d17: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4436;

    // 0x180603d35: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3704;

    // 0x180603d7c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x25;
    *(uint8_t*)0x7fff001fedbe = 0xf6;
    *(uint8_t*)0x7fff001fedbd = 0x2d;
    *(uint8_t*)0x7fff001fedbc = 0xfb;
    *(uint8_t*)0x7fff001fedbb = 0x62;
    *(uint8_t*)0x7fff001fedba = 0xe5;
    *(uint8_t*)0x7fff001fedb9 = 0x3b;
    *(uint64_t*)0x7fff001fedb8 = v4546;

    // 0x180603d91: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4570;

    // 0x180603e82: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xd5;
    *(uint8_t*)0x7fff001fedf6 = 0x24;
    *(uint8_t*)0x7fff001fedf5 = 0xcd;
    *(uint8_t*)0x7fff001fedf4 = 0x90;
    *(uint8_t*)0x7fff001fedf3 = 0x98;
    *(uint8_t*)0x7fff001fedf2 = 0xc7;
    *(uint8_t*)0x7fff001fedf1 = 0x28;
    *(uint64_t*)0x7fff001fedf0 = v2822;

    // 0x180603e8c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x9c;

    // 0x180603ea9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4916;

    // 0x180603eb7: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xfe;
    *(uint8_t*)0x7fff001fedc6 = 0xfb;
    *(uint8_t*)0x7fff001fedc5 = 0x63;
    *(uint8_t*)0x7fff001fedc4 = 0x6c;
    *(uint8_t*)0x7fff001fedc3 = 0xde;
    *(uint8_t*)0x7fff001fedc2 = 0xfd;
    *(uint8_t*)0x7fff001fedc1 = 0x5f;
    *(uint64_t*)0x7fff001fedc0 = v4935;

    // 0x180603efd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x93;
    *(uint8_t*)0x7fff001fedce = 0xf;
    *(uint8_t*)0x7fff001fedcd = 0x90;
    *(uint8_t*)0x7fff001fedcc = 0xda;
    *(uint8_t*)0x7fff001fedcb = 0xa3;
    *(uint8_t*)0x7fff001fedca = 0x51;
    *(uint8_t*)0x7fff001fedc9 = 0x4c;
    *(uint64_t*)0x7fff001fedc8 = v5022;

    // 0x180603f12: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5046;

    // 0x180603f45: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xb5;
    *(uint8_t*)0x7fff001fedb6 = 0x6e;
    *(uint8_t*)0x7fff001fedb5 = 0x7;
    *(uint8_t*)0x7fff001fedb4 = 0x2c;
    *(uint8_t*)0x7fff001fedb3 = 0xfb;
    *(uint8_t*)0x7fff001fedb2 = 0x54;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v5117;

    // 0x180603f55: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x17;
    *(uint8_t*)0x7fff001fedd6 = 0x67;
    *(uint8_t*)0x7fff001fedd5 = 0x27;
    *(uint8_t*)0x7fff001fedd4 = 0xe;
    *(uint8_t*)0x7fff001fedd3 = 0x75;
    *(uint8_t*)0x7fff001fedd2 = 0xef;
    *(uint8_t*)0x7fff001fedd1 = 0x68;
    *(uint64_t*)0x7fff001fedd0 = v4933;

    // 0x180604036: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5398;

    // 0x180604082: cmp r13, rax
    *(bytes<0>*)<sym> = t259;

    // 0x1806040ae: movzx ecx, bl
    *(bytes<0>*)<sym> = t260;
    *(bytes<0>*)<sym> = t261;

    // 0x1806040b1: and r15d, ecx
    *(bytes<0>*)<sym> = t262;

    // 0x1806040f3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t263;
    *(uint8_t*)0x7fff001fee1e = t264;
    *(uint8_t*)0x7fff001fee1d = t265;
    *(uint8_t*)0x7fff001fee1c = t266;
    *(uint8_t*)0x7fff001fee1b = t267;
    *(uint8_t*)0x7fff001fee1a = t268;
    *(uint8_t*)0x7fff001fee19 = t269;
    *(uint64_t*)0x7fff001fee18 = v5650;

    // 0x180604175: mov eax, r13d
    *(bytes<0>*)<sym> = t270;

    // 0x1806041ab: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t271;
    *(uint8_t*)0x7fff001fee46 = t272;
    *(uint8_t*)0x7fff001fee45 = t273;
    *(uint8_t*)0x7fff001fee44 = t274;
    *(uint8_t*)0x7fff001fee43 = t275;
    *(uint8_t*)0x7fff001fee42 = t276;
    *(uint8_t*)0x7fff001fee41 = t277;
    *(uint64_t*)0x7fff001fee40 = v5896;

    // 0x1806041af: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t278;
    *(uint8_t*)0x7fff001fee7e = t279;
    *(uint8_t*)0x7fff001fee7d = t280;
    *(uint8_t*)0x7fff001fee7c = t281;
    *(uint8_t*)0x7fff001fee7b = t282;
    *(uint8_t*)0x7fff001fee7a = t283;
    *(uint8_t*)0x7fff001fee79 = t284;
    *(uint64_t*)0x7fff001fee78 = v5814;

    // 0x1806041d7: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x1806041ed: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t285;
    *(uint8_t*)0x7fff001feebe = t286;
    *(uint8_t*)0x7fff001feebd = t287;
    *(uint8_t*)0x7fff001feebc = t288;
    *(uint8_t*)0x7fff001feebb = t289;
    *(uint8_t*)0x7fff001feeba = t290;
    *(uint8_t*)0x7fff001feeb9 = t291;
    *(uint64_t*)0x7fff001feeb8 = v5999;

    // 0x18060424e: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t292;
    *(uint8_t*)0x7fff001feec6 = t293;
    *(uint8_t*)0x7fff001feec5 = t294;
    *(uint8_t*)0x7fff001feec4 = t295;
    *(uint8_t*)0x7fff001feec3 = t296;
    *(uint8_t*)0x7fff001feec2 = t297;
    *(uint8_t*)0x7fff001feec1 = t298;
    *(uint64_t*)0x7fff001feec0 = v6130;

    // 0x1806042a2: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t299;
    *(uint8_t*)0x7fff001fef0e = t300;
    *(uint8_t*)0x7fff001fef0d = t301;
    *(uint8_t*)0x7fff001fef0c = t302;
    *(uint8_t*)0x7fff001fef0b = t303;
    *(uint8_t*)0x7fff001fef0a = t304;
    *(uint8_t*)0x7fff001fef09 = t305;
    *(uint64_t*)0x7fff001fef08 = v6254;

    // 0x180604367: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
    *(uint64_t*)0x7fff001fefb0 = v6450;

    // 0x180604381: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x77;
    *(uint8_t*)0x7fff001fefde = 0x32;
    *(uint8_t*)0x7fff001fefdd = 0xe6;
    *(uint8_t*)0x7fff001fefdc = 0xf;
    *(uint8_t*)0x7fff001fefdb = 0x35;
    *(uint8_t*)0x7fff001fefda = 0x73;
    *(uint8_t*)0x7fff001fefd9 = 0xbe;
    *(uint64_t*)0x7fff001fefd8 = v6479;

    // 0x1803c6952: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1803c6957;

    // 0x1803c695f: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1803c6964;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t313;
    *(uint8_t*)0x7fff001feff6 = t314;
    *(uint8_t*)0x7fff001feff5 = t315;
    *(uint8_t*)0x7fff001feff4 = t316;
    *(uint8_t*)0x7fff001feff3 = t317;
    *(uint8_t*)0x7fff001feff2 = t318;
    *(uint8_t*)0x7fff001feff1 = t319;
    *(uint64_t*)0x7fff001feff0 = v6646;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t320;
    *(uint8_t*)0x7fff001fefee = t321;
    *(uint8_t*)0x7fff001fefed = t322;
    *(uint8_t*)0x7fff001fefec = t323;
    *(uint8_t*)0x7fff001fefeb = t324;
    *(uint8_t*)0x7fff001fefea = t325;
    *(uint8_t*)0x7fff001fefe9 = t326;
    *(uint64_t*)0x7fff001fefe8 = v6604;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t327;
    *(uint8_t*)0x7fff001fefe6 = t328;
    *(uint8_t*)0x7fff001fefe5 = t329;
    *(uint8_t*)0x7fff001fefe4 = t330;
    *(uint8_t*)0x7fff001fefe3 = t331;
    *(uint8_t*)0x7fff001fefe2 = t332;
    *(uint8_t*)0x7fff001fefe1 = t333;
    *(uint64_t*)0x7fff001fefe0 = v6638;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6632;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t334;
```
