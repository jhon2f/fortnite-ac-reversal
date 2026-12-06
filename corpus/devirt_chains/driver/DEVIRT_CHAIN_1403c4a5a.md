# Devirtualized pseudocode — chain driver_1403c4a5a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4a5a` |
| seed | `0xd785ab1b85f07dbd` |
| insns_emulated | `1289` |
| expected_insns | `843` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1189 |
| raw mem_writes | 1505 |
| stmts after lifting | 2694 |
| constant-only writes before fold | 1816 |
| constant-only writes after fold  | 1816 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1190 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xb859f88bdf2474bf
   r13 = 0x0
   rsp = 0x7fff001feec0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2955 - v2857)
    t2 = (v2965 - v2863)
    t3 = (v2975 + v2967)
    t4 = (v2863 + v2857)
    t5 = (v2991 + v2987)
    t6 = (v2957 - v3134)
    t7 = (v3149 + v3141)
    t8 = (v3134 + v2857)
    t9 = (v3163 + v3159)
   t10 = (v3117 + v3318)
   t11 = (v5962 - v5964)
   t12 = (v6030 + v5964)
   t13 = zext<?>(v6057)
   t14 = zext<?>(v6065)
   t15 = zext<?>(v6080)
   t16 = zext<?>(v6083)
   t17 = zext<?>(v6091)
   t18 = (v6106 >> 0x1b)
   t19 = zext<?>(v6115)
   t20 = zext<?>(v6118)
   t21 = zext<?>(v6135)
   t22 = zext<?>(v6138)
   t23 = concat(0x0, (((~(v6172) & ~(v6176)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v6190)
   t25 = zext<?>(v6206)
   t26 = zext<?>(v6215)
   t27 = (v6207 << 0x1b)
   t28 = (v6055 >> 0x36)
   t29 = zext<?>(v6253)
   t30 = concat(0x0, (((~(v6325) & ~(v6329)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v6350)
   t32 = zext<?>(v6359)
   t33 = concat(0x0, ((v6380 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v6384)
   t35 = zext<?>(v6392)
   t36 = zext<?>(v6400)
   t37 = zext<?>(v6409)
   t38 = zext<?>(v6426)
   t39 = (v6435 & v6230)
   t40 = (v6427 << 0x36)
   t41 = (v6437 | v6444)
   t42 = (v6458 - v6451)
   t43 = (v6470 + v6451)
   t44 = (v6662 - v6660)
   t45 = extract<63:56>(v2048)
   t46 = extract<55:48>(v2048)
   t47 = extract<47:40>(v2048)
   t48 = extract<39:32>(v2048)
   t49 = extract<31:24>(v2048)
   t50 = extract<23:16>(v2048)
   t51 = extract<15:8>(v2048)
   t52 = extract<63:56>(v2050)
   t53 = extract<55:48>(v2050)
   t54 = extract<47:40>(v2050)
   t55 = extract<39:32>(v2050)
   t56 = extract<31:24>(v2050)
   t57 = extract<23:16>(v2050)
   t58 = extract<15:8>(v2050)
   t59 = extract<63:56>(v2054)
   t60 = extract<55:48>(v2054)
   t61 = extract<47:40>(v2054)
   t62 = extract<39:32>(v2054)
   t63 = extract<31:24>(v2054)
   t64 = extract<23:16>(v2054)
   t65 = extract<15:8>(v2054)
   t66 = extract<63:56>(v2058)
   t67 = extract<55:48>(v2058)
   t68 = extract<47:40>(v2058)
   t69 = extract<39:32>(v2058)
   t70 = extract<31:24>(v2058)
   t71 = extract<23:16>(v2058)
   t72 = extract<15:8>(v2058)
   t73 = extract<63:56>(v2056)
   t74 = extract<55:48>(v2056)
   t75 = extract<47:40>(v2056)
   t76 = extract<39:32>(v2056)
   t77 = extract<31:24>(v2056)
   t78 = extract<23:16>(v2056)
   t79 = extract<15:8>(v2056)
   t80 = extract<63:56>(v2051)
   t81 = extract<55:48>(v2051)
   t82 = extract<47:40>(v2051)
   t83 = extract<39:32>(v2051)
   t84 = extract<31:24>(v2051)
   t85 = extract<23:16>(v2051)
   t86 = extract<15:8>(v2051)
   t87 = extract<63:56>(v2053)
   t88 = extract<55:48>(v2053)
   t89 = extract<47:40>(v2053)
   t90 = extract<39:32>(v2053)
   t91 = extract<31:24>(v2053)
   t92 = extract<23:16>(v2053)
   t93 = extract<15:8>(v2053)
   t94 = extract<63:56>(v2055)
   t95 = extract<55:48>(v2055)
   t96 = extract<47:40>(v2055)
   t97 = extract<39:32>(v2055)
   t98 = extract<31:24>(v2055)
   t99 = extract<23:16>(v2055)
  t100 = extract<15:8>(v2055)
  t101 = extract<63:56>(v2057)
  t102 = extract<55:48>(v2057)
  t103 = extract<47:40>(v2057)
  t104 = extract<39:32>(v2057)
  t105 = extract<31:24>(v2057)
  t106 = extract<23:16>(v2057)
  t107 = extract<15:8>(v2057)
  t108 = extract<63:56>(v2403)
  t109 = extract<55:48>(v2403)
  t110 = extract<47:40>(v2403)
  t111 = extract<39:32>(v2403)
  t112 = extract<31:24>(v2403)
  t113 = extract<23:16>(v2403)
  t114 = extract<15:8>(v2403)
  t115 = extract<63:56>(v2059)
  t116 = extract<55:48>(v2059)
  t117 = extract<47:40>(v2059)
  t118 = extract<39:32>(v2059)
  t119 = extract<31:24>(v2059)
  t120 = extract<23:16>(v2059)
  t121 = extract<15:8>(v2059)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v2844)
  t130 = extract<55:48>(v2844)
  t131 = extract<47:40>(v2844)
  t132 = extract<39:32>(v2844)
  t133 = extract<31:24>(v2844)
  t134 = extract<23:16>(v2844)
  t135 = extract<15:8>(v2844)
  t136 = extract<63:56>(v2857)
  t137 = extract<55:48>(v2857)
  t138 = extract<47:40>(v2857)
  t139 = extract<39:32>(v2857)
  t140 = extract<31:24>(v2857)
  t141 = extract<23:16>(v2857)
  t142 = extract<15:8>(v2857)
  t143 = extract<63:56>(v3031)
  t144 = extract<55:48>(v3031)
  t145 = extract<47:40>(v3031)
  t146 = extract<39:32>(v3031)
  t147 = extract<31:24>(v3031)
  t148 = extract<23:16>(v3031)
  t149 = extract<15:8>(v3031)
  t150 = extract<63:56>(v3048)
  t151 = extract<55:48>(v3048)
  t152 = extract<47:40>(v3048)
  t153 = extract<39:32>(v3048)
  t154 = extract<31:24>(v3048)
  t155 = extract<23:16>(v3048)
  t156 = extract<15:8>(v3048)
  t157 = extract<63:56>(v3063)
  t158 = extract<55:48>(v3063)
  t159 = extract<47:40>(v3063)
  t160 = extract<39:32>(v3063)
  t161 = extract<31:24>(v3063)
  t162 = extract<23:16>(v3063)
  t163 = extract<15:8>(v3063)
  t164 = extract<63:56>(v3076)
  t165 = extract<55:48>(v3076)
  t166 = extract<47:40>(v3076)
  t167 = extract<39:32>(v3076)
  t168 = extract<31:24>(v3076)
  t169 = extract<23:16>(v3076)
  t170 = extract<15:8>(v3076)
  t171 = extract<63:56>(v3089)
  t172 = extract<55:48>(v3089)
  t173 = extract<47:40>(v3089)
  t174 = extract<39:32>(v3089)
  t175 = extract<31:24>(v3089)
  t176 = extract<23:16>(v3089)
  t177 = extract<15:8>(v3089)
  t178 = extract<63:56>(v3337)
  t179 = extract<55:48>(v3337)
  t180 = extract<47:40>(v3337)
  t181 = extract<39:32>(v3337)
  t182 = extract<31:24>(v3337)
  t183 = extract<23:16>(v3337)
  t184 = extract<15:8>(v3337)
  t185 = extract<63:56>(v6034)
  t186 = extract<55:48>(v6034)
  t187 = extract<47:40>(v6034)
  t188 = extract<39:32>(v6034)
  t189 = extract<31:24>(v6034)
  t190 = extract<23:16>(v6034)
  t191 = extract<15:8>(v6034)
  t192 = extract<31:0>(v6055)
  t193 = (v6080 & 0x7ffffff)
  t194 = (v6065 & 0x7ffffff)
  t195 = extract<31:0>(v6108)
  t196 = (v6115 & 0x7ffffff)
  t197 = -(v6091)
  t198 = (v6135 & 0x7ffffff)
  t199 = -(extract<31:0>(v6178))
  t200 = (0x7ffffff & v6206)
  t201 = extract<31:0>(v6244)
  t202 = (v6215 - v6190)
  t203 = (v6138 + extract<31:0>(v6178))
  t204 = -(v6350)
  t205 = (v6359 & 0x7ffffff)
  t206 = (extract<31:0>(v6382) & extract<31:0>(v6178))
  t207 = (v6384 | extract<31:0>(v6331))
  t208 = (v6392 + v6253)
  t209 = (v6409 - v6400)
  t210 = extract<63:56>(v6558)
  t211 = extract<55:48>(v6558)
  t212 = extract<47:40>(v6558)
  t213 = extract<39:32>(v6558)
  t214 = extract<31:24>(v6558)
  t215 = extract<23:16>(v6558)
  t216 = extract<15:8>(v6558)
  t217 = extract<63:56>(v6482)
  t218 = extract<55:48>(v6482)
  t219 = extract<47:40>(v6482)
  t220 = extract<39:32>(v6482)
  t221 = extract<31:24>(v6482)
  t222 = extract<23:16>(v6482)
  t223 = extract<15:8>(v6482)
  t224 = extract<63:56>(v6676)
  t225 = extract<55:48>(v6676)
  t226 = extract<47:40>(v6676)
  t227 = extract<39:32>(v6676)
  t228 = extract<31:24>(v6676)
  t229 = extract<23:16>(v6676)
  t230 = extract<15:8>(v6676)
  t231 = extract<63:56>(v6711)
  t232 = extract<55:48>(v6711)
  t233 = extract<47:40>(v6711)
  t234 = extract<39:32>(v6711)
  t235 = extract<31:24>(v6711)
  t236 = extract<23:16>(v6711)
  t237 = extract<15:8>(v6711)
  t238 = extract<63:56>(v6746)
  t239 = extract<55:48>(v6746)
  t240 = extract<47:40>(v6746)
  t241 = extract<39:32>(v6746)
  t242 = extract<31:24>(v6746)
  t243 = extract<23:16>(v6746)
  t244 = extract<15:8>(v6746)
  t245 = extract<63:56>(v7076)
  t246 = extract<55:48>(v7076)
  t247 = extract<47:40>(v7076)
  t248 = extract<39:32>(v7076)
  t249 = extract<31:24>(v7076)
  t250 = extract<23:16>(v7076)
  t251 = extract<15:8>(v7076)
  t252 = extract<63:56>(v7052)
  t253 = extract<55:48>(v7052)
  t254 = extract<47:40>(v7052)
  t255 = extract<39:32>(v7052)
  t256 = extract<31:24>(v7052)
  t257 = extract<23:16>(v7052)
  t258 = extract<15:8>(v7052)
  t259 = extract<63:56>(v7074)
  t260 = extract<55:48>(v7074)
  t261 = extract<47:40>(v7074)
  t262 = extract<39:32>(v7074)
  t263 = extract<31:24>(v7074)
  t264 = extract<23:16>(v7074)
  t265 = extract<15:8>(v7074)
  t266 = extract<63:56>(v7060)
  t267 = extract<55:48>(v7060)
  t268 = extract<47:40>(v7060)
  t269 = extract<39:32>(v7060)
  t270 = extract<31:24>(v7060)
  t271 = extract<23:16>(v7060)
  t272 = extract<15:8>(v7060)
  t273 = extract<63:56>(v7092)
  t274 = extract<55:48>(v7092)
  t275 = extract<47:40>(v7092)
  t276 = extract<39:32>(v7092)
  t277 = extract<31:24>(v7092)
  t278 = extract<23:16>(v7092)
  t279 = extract<15:8>(v7092)
  t280 = extract<63:56>(v7082)
  t281 = extract<55:48>(v7082)
  t282 = extract<47:40>(v7082)
  t283 = extract<39:32>(v7082)
  t284 = extract<31:24>(v7082)
  t285 = extract<23:16>(v7082)
  t286 = extract<15:8>(v7082)
  t287 = extract<63:56>(v7090)
  t288 = extract<55:48>(v7090)
  t289 = extract<47:40>(v7090)
  t290 = extract<39:32>(v7090)
  t291 = extract<31:24>(v7090)
  t292 = extract<23:16>(v7090)
  t293 = extract<15:8>(v7090)
  t294 = extract<63:56>(v8324)
  t295 = extract<55:48>(v8324)
  t296 = extract<47:40>(v8324)
  t297 = extract<39:32>(v8324)
  t298 = extract<31:24>(v8324)
  t299 = extract<23:16>(v8324)
  t300 = extract<15:8>(v8324)
  t301 = extract<63:56>(v8321)
  t302 = extract<55:48>(v8321)
  t303 = extract<47:40>(v8321)
  t304 = extract<39:32>(v8321)
  t305 = extract<31:24>(v8321)
  t306 = extract<23:16>(v8321)
  t307 = extract<15:8>(v8321)
  t308 = extract<63:56>(v8411)
  t309 = extract<55:48>(v8411)
  t310 = extract<47:40>(v8411)
  t311 = extract<39:32>(v8411)
  t312 = extract<31:24>(v8411)
  t313 = extract<23:16>(v8411)
  t314 = extract<15:8>(v8411)
  t315 = extract<63:56>(v8408)
  t316 = extract<55:48>(v8408)
  t317 = extract<47:40>(v8408)
  t318 = extract<39:32>(v8408)
  t319 = extract<31:24>(v8408)
  t320 = extract<23:16>(v8408)
  t321 = extract<15:8>(v8408)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410485d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b4ca59: mov rbp, rsp
    rbp = v2809;

    // 0x141b4ca63: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b4ca6b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b4ca74: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x141b4ca7c: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x141b4cad9: mov r8, rsi
    r8 = v2953;

    // 0x141b4cadc: sub r8, r10
    r8 = t1;

    // 0x141b4cadf: mov rcx, r8
    rcx = v2957;

    // 0x141b4cae2: sub rcx, rdi
    rcx = t2;

    // 0x141b4caef: add rdx, rcx
    rdx = t3;

    // 0x141b4caf5: imul rdx, rax
    rdx = v2977;

    // 0x141b4caf9: add rdi, r10
    rdi = t4;

    // 0x141b4cb03: add rdi, rdx
    rdi = t5;

    // 0x141b4cb12: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141b4cb21: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141b4cb29: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141b4cb31: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141b4cb40: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141b4cb48: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141b4cb57: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141b4cb66: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141b4cb75: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141b4cb81: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2755;

    // 0x141b4cb89: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x141b4cba9: sub r8, rdi
    r8 = t6;

    // 0x141b4cbb6: add r9, r8
    r9 = t7;

    // 0x141b4cbb9: imul r9, rax
    r9 = v3151;

    // 0x141b4cbbd: add rdi, r10
    rdi = t8;

    // 0x141b4cbc0: add rdi, r9
    rdi = t9;

    // 0x141b4cbd0: mov r10, rsi
    r10 = v2953;

    // 0x141b4cbd6: mov r9, r10
    r9 = v3190;

    // 0x141b4cbe9: imul rbx, rax
    rbx = v3210;

    // 0x141b4cc10: imul rbx, rax
    rbx = v3257;

    // 0x141b4cc49: add r14, r10
    r14 = t10;

    // 0x141b4cca4: mov rsi, r10
    rsi = v3443;

    // 0x141b4ccbb: sub rbx, rsi
    rbx = v3466;

    // 0x141b4ccce: sub r10, rsi
    r10 = v3443;

    // 0x141b4ccd1: add rax, rsi
    rax = v3492;

    // 0x141b4ccd4: mov rbx, qword ptr [rbp - 8]
    rbx = v2917;

    // 0x141b4ccdc: sub r10, r14
    r10 = v3500;

    // 0x141b4ccdf: add rax, r14
    rax = v3508;

    // 0x141b4cce7: add rax, r10
    rax = v3530;

    // 0x141b4cd2f: add rax, r10
    rax = v3607;

    // 0x141b4cd43: mov r11, r15
    r11 = v3061;

    // 0x141b4cd46: mov rbx, r15
    rbx = v3061;

    // 0x141b4cd49: xor rbx, rsi
    rbx = v3638;

    // 0x141b4cd50: mov rcx, rbx
    rcx = v3651;

    // 0x141b4cd57: mov r10, rbx
    r10 = v3651;

    // 0x141b4cd6b: xor r15, r14
    r15 = v3680;

    // 0x141b4cd72: mov rcx, r15
    rcx = v3689;

    // 0x141b4cd80: mov r12, r15
    r12 = v3689;

    // 0x141b4cdb2: mov r14, r11
    r14 = v3640;

    // 0x141b4cdb5: xor r14, rbx
    r14 = v3768;

    // 0x141b4cdbc: mov rcx, r14
    rcx = v3779;

    // 0x141b4cdc3: mov r15, r14
    r15 = v3779;

    // 0x141b4cdee: mov r15, r11
    r15 = v3640;

    // 0x141b4cdf8: xor r15, rbx
    r15 = v3835;

    // 0x141b4cdff: mov rcx, r15
    rcx = v3857;

    // 0x141b4ce06: mov r12, r15
    r12 = v3857;

    // 0x141b4ce39: mov r15, r11
    r15 = v3640;

    // 0x141b4ce3c: xor r15, r14
    r15 = v3929;

    // 0x141b4ce43: mov rcx, r15
    rcx = v3940;

    // 0x141b4ce4a: mov r12, r15
    r12 = v3940;

    // 0x141b4ce75: mov rax, qword ptr [rcx + rdi]
    rax = v3061;

    // 0x141b4ce8a: mov rax, qword ptr [rcx + r8]
    rax = v3061;

    // 0x141b4cead: mov rbx, rdx
    rbx = v3115;

    // 0x141b4ceb7: mov rcx, rbx
    rcx = v4060;

    // 0x141b4cebe: mov r8, rbx
    r8 = v4060;

    // 0x141b4ced2: mov r15, rdx
    r15 = v3115;

    // 0x141b4cedc: mov rcx, r15
    rcx = v4100;

    // 0x141b4cee3: mov rdi, r15
    rdi = v4100;

    // 0x141b4cf0b: mov r11, rcx
    r11 = v4160;

    // 0x141b4cf1f: mov r10, rdx
    r10 = v3115;

    // 0x141b4cf29: mov rcx, r10
    rcx = v4191;

    // 0x141b4cf30: mov rbx, r10
    rbx = v4191;

    // 0x141b4cf51: mov r14, rcx
    r14 = v4240;

    // 0x141b4cf65: mov r10, rdx
    r10 = v3115;

    // 0x141b4cf6f: mov rcx, r10
    rcx = v4271;

    // 0x141b4cf76: mov rbx, r10
    rbx = v4271;

    // 0x141b4cfa5: mov r8, qword ptr [rbp - 0x10]
    r8 = v3412;

    // 0x141b4cfba: sub rbx, rsi
    rbx = v4364;

    // 0x141b4cfc1: mov rcx, r14
    rcx = v4247;

    // 0x141b4cfd8: mov r14, rdx
    r14 = v3115;

    // 0x141b4cfe2: mov rcx, r14
    rcx = v4407;

    // 0x141b4cfe9: mov rdi, r14
    rdi = v4407;

    // 0x141b4cffd: mov r12, qword ptr [rcx + r9]
    r12 = v3061;

    // 0x141b4d012: mov r10, rdx
    r10 = v3115;

    // 0x141b4d01c: mov rcx, r10
    rcx = v4462;

    // 0x141b4d023: mov r14, r10
    r14 = v4462;

    // 0x141b4d052: mov r14, rdx
    r14 = v3115;

    // 0x141b4d05c: mov rcx, r14
    rcx = v4540;

    // 0x141b4d063: mov r9, r14
    r9 = v4540;

    // 0x141b4d081: mov r14, rdx
    r14 = v3115;

    // 0x141b4d08b: mov rcx, r14
    rcx = v4598;

    // 0x141b4d092: mov r15, r14
    r15 = v4598;

    // 0x141b4d0da: mov r9, rax
    r9 = v4710;

    // 0x141b4d0f2: mov rcx, rdx
    rcx = v4739;

    // 0x141b4d0f9: mov r8, rdx
    r8 = v4739;

    // 0x141b4d114: add rbx, rsi
    rbx = v4338;

    // 0x141b4d117: mov rax, r8
    rax = v4779;

    // 0x141b4d11a: sub rax, rbx
    rax = v4805;

    // 0x141b4d134: mov rsi, r12
    rsi = v4438;

    // 0x141b4d137: xor rsi, rax
    rsi = v4825;

    // 0x141b4d13e: mov rcx, rsi
    rcx = v4836;

    // 0x141b4d145: mov rdx, rsi
    rdx = v4836;

    // 0x141b4d153: add r11, rbx
    r11 = v4797;

    // 0x141b4d167: mov rdi, r12
    rdi = v4438;

    // 0x141b4d16a: xor rdi, rsi
    rdi = v4888;

    // 0x141b4d171: mov rcx, rdi
    rcx = v4899;

    // 0x141b4d178: mov rax, rdi
    rax = v4899;

    // 0x141b4d196: mov rdi, r12
    rdi = v4438;

    // 0x141b4d199: xor rdi, rsi
    rdi = v4946;

    // 0x141b4d1a0: mov rcx, rdi
    rcx = v4957;

    // 0x141b4d1a7: mov r9, rdi
    r9 = v4957;

    // 0x141b4d1d8: mov rsi, qword ptr [rbp - 8]
    rsi = v2917;

    // 0x141b4d1e9: sub r9, r11
    r9 = v5033;

    // 0x141b4d20e: mov rdi, r12
    rdi = v4438;

    // 0x141b4d215: xor rdi, rsi
    rdi = v5087;

    // 0x141b4d21c: mov rcx, rdi
    rcx = v5109;

    // 0x141b4d223: mov r10, rdi
    r10 = v5109;

    // 0x141b4d256: mov r15, rsi
    r15 = v5182;

    // 0x141b4d267: mov rsi, r12
    rsi = v4438;

    // 0x141b4d26a: xor rsi, rdx
    rsi = v5202;

    // 0x141b4d271: mov rcx, rsi
    rcx = v5213;

    // 0x141b4d278: mov r10, rsi
    r10 = v5213;

    // 0x141b4d28c: sub r10, r11
    r10 = v5253;

    // 0x141b4d28f: sub r10, r9
    r10 = v5260;

    // 0x141b4d2a9: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3018;

    // 0x141b4d2b0: mov rdx, r12
    rdx = v5288;

    // 0x141b4d2ba: mov rcx, rdx
    rcx = v5299;

    // 0x141b4d2c1: mov rdi, rdx
    rdi = v5299;

    // 0x141b4d2d8: mov rbx, r12
    rbx = v5288;

    // 0x141b4d2e2: mov rcx, rbx
    rcx = v5346;

    // 0x141b4d2e9: mov rdx, rbx
    rdx = v5346;

    // 0x141b4d30b: mov r10, r12
    r10 = v5288;

    // 0x141b4d315: mov rcx, r10
    rcx = v5408;

    // 0x141b4d31c: mov rbx, r10
    rbx = v5408;

    // 0x141b4d357: mov rdx, r12
    rdx = v5288;

    // 0x141b4d361: mov rcx, rdx
    rcx = v5491;

    // 0x141b4d368: mov r10, rdx
    r10 = v5491;

    // 0x141b4d38d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2887;

    // 0x141b4d39b: add rdx, r11
    rdx = v4869;

    // 0x141b4d3a8: sub rsi, rdx
    rsi = v5572;

    // 0x141b4d3cd: mov rcx, r12
    rcx = v5613;

    // 0x141b4d3d4: mov rax, r12
    rax = v5613;

    // 0x141b4d3eb: sub rax, r11
    rax = v5660;

    // 0x141b4d3ee: sub rax, r9
    rax = v5667;

    // 0x141b4d3f1: sub rax, r8
    rax = v5675;

    // 0x141b4d3f4: sub rax, rsi
    rax = v5683;

    // 0x141b4d404: add rdx, qword ptr [rbp - 0x50]
    rdx = v2831;

    // 0x141b4d408: add rdx, rsi
    rdx = v5709;

    // 0x141b4d41c: add rax, rcx
    rax = v5727;

    // 0x141b4d423: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4031;

    // 0x141b4d427: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3337;

    // 0x141b4d43d: mov r10, qword ptr [rbp - 0x88]
    r10 = v4014;

    // 0x141b4d444: mov rdx, r10
    rdx = v5783;

    // 0x141b4d44d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3318;

    // 0x141b4d454: add rdx, rdi
    rdx = v5796;

    // 0x141b4d457: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3102;

    // 0x141b4d45e: sub rcx, rsi
    rcx = v5808;

    // 0x141b4d466: sub rdx, rsi
    rdx = v5798;

    // 0x141b4d469: add rsi, rcx
    rsi = v5824;

    // 0x141b4d46c: sub rdx, rcx
    rdx = v5828;

    // 0x141b4d46f: sub r8, rsi
    r8 = v5760;

    // 0x141b4d472: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4710;

    // 0x141b4d47a: mov rdi, qword ptr [rbp - 8]
    rdi = v5182;

    // 0x141b4d47e: or rdi, qword ptr [rbp - 0x30]
    rdi = v5043;

    // 0x141b4d482: sub rdx, rcx
    rdx = v5844;

    // 0x141b4d489: or r15, rbx
    r15 = v5582;

    // 0x141b4d48c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3298;

    // 0x141b4d493: add rdi, rsi
    rdi = v5894;

    // 0x141b4d496: mov rsi, r8
    rsi = v5852;

    // 0x141b4d499: sub rsi, rcx
    rsi = v5904;

    // 0x141b4d49c: add rdi, rcx
    rdi = v5896;

    // 0x141b4d49f: sub rsi, rdx
    rsi = v5906;

    // 0x141b4d4a2: add rdi, rdx
    rdi = v5914;

    // 0x141b4d4b6: add r12, rsi
    r12 = v5940;

    // 0x141b4d4bb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2844;

    // 0x141b4d4bf: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3063;

    // 0x141b4d4c6: sub rdx, rsi
    rdx = t11;

    // 0x141b4d4ce: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5158;

    // 0x141b4d4e0: or rcx, r15
    rcx = v6008;

    // 0x141b4d4e7: mov rax, rdx
    rax = v5966;

    // 0x141b4d4ea: imul rax, rcx
    rax = v6028;

    // 0x141b4d4ee: add rax, rsi
    rax = t12;

    // 0x141b4d4f8: mov r14, qword ptr [rbp - 0x100]
    r14 = v3031;

    // 0x141b4d4ff: or eax, r14d
    rax = t13;

    // 0x141b4d502: lea esi, [r10 + r14]
    rsi = t14;

    // 0x141b4d506: mov ecx, esi
    rcx = t14;

    // 0x141b4d50f: mov r9d, r14d
    r9 = t15;

    // 0x141b4d512: and r9d, ebx
    r9 = t16;

    // 0x141b4d515: and ecx, ebx
    rcx = t17;

    // 0x141b4d519: mov rdi, r14
    rdi = v6055;

    // 0x141b4d51c: shr rdi, 0x1b
    rdi = t18;

    // 0x141b4d520: mov r13d, edi
    r13 = t19;

    // 0x141b4d523: and r13d, ebx
    r13 = t20;

    // 0x141b4d526: mov r8, r10
    r8 = v5783;

    // 0x141b4d52d: lea eax, [r8 + rdi]
    rax = t21;

    // 0x141b4d531: or edi, r8d
    rdi = t22;

    // 0x141b4d543: seta r9b
    r9 = t23;

    // 0x141b4d547: add eax, r11d
    rax = t21;

    // 0x141b4d54a: mov ecx, eax
    rcx = t21;

    // 0x141b4d54c: and ecx, ebx
    rcx = t24;

    // 0x141b4d550: sub eax, r9d
    rax = t25;

    // 0x141b4d553: and ebx, eax
    rbx = t26;

    // 0x141b4d555: shl rax, 0x1b
    rax = t27;

    // 0x141b4d559: or rsi, rax
    rsi = v6223;

    // 0x141b4d560: shr r14, 0x36
    r14 = t28;

    // 0x141b4d567: or edx, r14d
    rdx = t29;

    // 0x141b4d58d: seta al
    rax = t30;

    // 0x141b4d59a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3542;

    // 0x141b4d5a1: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3619;

    // 0x141b4d5ac: add edi, r9d
    rdi = t31;

    // 0x141b4d5af: neg edi
    rdi = t32;

    // 0x141b4d5b9: sete cl
    rcx = t33;

    // 0x141b4d5bc: and ecx, r9d
    rcx = t34;

    // 0x141b4d5bf: or ecx, eax
    rcx = t35;

    // 0x141b4d5c1: add ecx, edx
    rcx = t36;

    // 0x141b4d5c3: add r10d, r14d
    r10 = t37;

    // 0x141b4d5c6: add r10d, r13d
    r10 = t37;

    // 0x141b4d5c9: sub r10d, ecx
    r10 = t38;

    // 0x141b4d5d6: and rax, rsi
    rax = t39;

    // 0x141b4d5d9: shl r10, 0x36
    r10 = t40;

    // 0x141b4d5dd: or rax, r10
    rax = t41;

    // 0x141b4d5e0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3048;

    // 0x141b4d5e7: sub rcx, rax
    rcx = t42;

    // 0x141b4d5ea: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6010;

    // 0x141b4d5ee: imul rcx, rdi
    rcx = v6460;

    // 0x141b4d5f2: add rcx, rax
    rcx = t43;

    // 0x141b4d5f5: mov rdx, rcx
    rdx = v6474;

    // 0x141b4d5f8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4667;

    // 0x141b4d609: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4320;

    // 0x141b4d620: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2673;

    // 0x141b4d627: mov r10, qword ptr [rbp - 0x18]
    r10 = v5739;

    // 0x141b4d632: mov r8, qword ptr [rbp - 0x28]
    r8 = v6034;

    // 0x141b4d641: mov r12, rsi
    r12 = v6532;

    // 0x141b4d649: mov rax, qword ptr [rbp - 0x110]
    rax = v3382;

    // 0x141b4d650: mov r8, qword ptr [rbp - 0x30]
    r8 = v5043;

    // 0x141b4d654: or rax, r8
    rax = v6593;

    // 0x141b4d65a: or rax, r15
    rax = v6604;

    // 0x141b4d65d: mov r9, qword ptr [rbp - 8]
    r9 = v5182;

    // 0x141b4d661: or rax, r9
    rax = v6611;

    // 0x141b4d664: mov rcx, rax
    rcx = v6620;

    // 0x141b4d671: imul rax, rcx
    rax = v6629;

    // 0x141b4d691: mov rax, qword ptr [rbp - 0x120]
    rax = v2857;

    // 0x141b4d698: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3102;

    // 0x141b4d69c: sub rcx, rax
    rcx = t44;

    // 0x141b4d6a3: add rcx, rax
    rcx = v6660;

    // 0x141b4d6ad: mov rax, qword ptr [rbp - 0x128]
    rax = v3076;

    // 0x141b4d6b4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3999;

    // 0x141b4d6bb: sub rax, rcx
    rax = v6695;

    // 0x141b4d6be: imul rax, rdi
    rax = v6699;

    // 0x141b4d6c2: add rax, rcx
    rax = v6707;

    // 0x141b4d6cc: mov rax, qword ptr [rbp - 0x130]
    rax = v3089;

    // 0x141b4d6d3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4438;

    // 0x141b4d6d7: sub rax, rcx
    rax = v6730;

    // 0x141b4d6da: imul rax, rdi
    rax = v6734;

    // 0x141b4d6de: add rax, rcx
    rax = v6742;

    // 0x141b4d6e8: mov r11, qword ptr [rbp - 0x108]
    r11 = v3046;

    // 0x141b4d6ef: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4779;

    // 0x141b4d706: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2831;

    // 0x141b4d71a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4710;

    // 0x141b4d722: add rcx, rax
    rcx = v6799;

    // 0x141b4d736: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4031;

    // 0x141b4d756: add rcx, rdx
    rcx = v6846;

    // 0x141b4d75e: sub rdx, rcx
    rdx = v6842;

    // 0x141b4d76b: add rsi, rdx
    rsi = v6868;

    // 0x141b4d772: sub rdx, rsi
    rdx = v6860;

    // 0x141b4d77f: add rdi, rdx
    rdi = v6890;

    // 0x141b4d786: sub rdx, rdi
    rdx = v6882;

    // 0x141b4d793: add r8, rdx
    r8 = v6912;

    // 0x141b4d79a: sub rdx, r8
    rdx = v6904;

    // 0x141b4d7a7: add r9, rdx
    r9 = v6934;

    // 0x141b4d7ae: add rax, r11
    rax = v6765;

    // 0x141b4d7b1: add rax, rcx
    rax = v6948;

    // 0x141b4d7b4: add rax, rsi
    rax = v6956;

    // 0x141b4d7b7: add rax, rdi
    rax = v6964;

    // 0x141b4d7ba: add rax, r8
    rax = v6972;

    // 0x141b4d7bd: add rax, r9
    rax = v6980;

    // 0x141b4d7d7: pop rbp
    rbp = v2057;

    // 0x1403f90ad: mov rsp, r12
    rsp = v6582;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5952;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6558;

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
    r9 = v6482;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6645;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6676;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6711;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6746;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003f36f: mov rsi, rcx
    rsi = v7040;

    // 0x14003f37c: mov rdx, rcx
    rdx = v7040;

    // 0x14003f383: mov r12, rdx
    r12 = v7228;

    // 0x14003f38a: mov rcx, rdx
    rcx = v7228;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7305;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7290;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7290;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7392;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7392;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v7469;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v7492;

    // 0x1400ccdc3: mov rax, rcx
    rax = v7454;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v7454;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v7589;

    // 0x1400ccdde: mov rcx, r9
    rcx = v7589;

    // 0x1400ccde5: mov r10, rdx
    r10 = v7595;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = v7579;

    // 0x1400cce41: mov rcx, rbx
    rcx = v7693;

    // 0x1400ccc09: mov rax, rcx
    rax = v7710;

    // 0x1400ccc5c: mov rbx, rcx
    rbx = v7710;

    // 0x1400ccc63: mov rsi, rbx
    rsi = v7828;

    // 0x1400ccc6a: mov rcx, rbx
    rcx = v7828;

    // 0x1400cccb5: or rdx, rax
    rdx = v7900;

    // 0x1400cccb8: mov rbx, rsp
    rbx = v7796;

    // 0x1400ccccb: xor r15, rdx
    r15 = v7931;

    // 0x1400cccd5: mov rdx, r15
    rdx = v7933;

    // 0x1400ccce3: mov r14, rdx
    r14 = v7953;

    // 0x1400cccf3: mov rax, rdx
    rax = v7953;

    // 0x1400ccd01: xor r14, rdx
    r14 = v8003;

    // 0x1400ccd08: xor r15, rbx
    r15 = v7916;

    // 0x1400ccd0b: xor r15, r14
    r15 = v8021;

    // 0x1400ccd0e: mov rdx, r15
    rdx = v8028;

    // 0x1400ccd15: mov rdi, rdx
    rdi = v8037;

    // 0x1400ccd1e: mov rax, rdx
    rax = v8037;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    rax = v8103;

    // 0x1400ccd6a: mov rdx, rax
    rdx = v8141;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    rdx = v8083;

    // 0x1400ccd76: mov r11, rsp
    r11 = v7796;

    // 0x1400ccd7c: mov rsi, r11
    rsi = v8180;

    // 0x1400ccd83: mov rax, rsi
    rax = v8189;

    // 0x1400ccd8c: mov rdx, rsi
    rdx = v8189;

    // 0x1400ccda8: pop rbx
    rbx = v7693;

    // 0x1400ccda9: pop rdi
    rdi = v7620;

    // 0x1400ccdaa: pop rsi
    rsi = v7581;

    // 0x1400ccdab: pop r12
    r12 = v7268;

    // 0x1400ccdad: pop r14
    r14 = v7052;

    // 0x1400ccdaf: pop r15
    r15 = v7656;

    // 0x1400cce46: mov rcx, rax
    rcx = v8235;

    // 0x1400cce49: mov r8, rax
    r8 = v8235;

    // 0x1400cce83: mov rax, rcx
    rax = v8270;

    // 0x1400cce89: add rsi, rdx
    rsi = v8290;

    // 0x1400cce8c: mov rax, rsi
    rax = v8294;

    // 0x1400cce93: pop rbx
    rbx = v7432;

    // 0x1400cce94: pop rdi
    rdi = v7386;

    // 0x1400cce95: pop rsi
    rsi = v7384;

    // 0x1400cce96: pop r14
    r14 = v7052;

    // 0x1400cce98: pop r15
    r15 = v7076;

    // 0x1401b096e: mov rdx, rsi
    rdx = v8318;

    // 0x1401b0975: pop rbx
    rbx = v7090;

    // 0x1401b0976: pop rdi
    rdi = v7092;

    // 0x1401b0977: pop rsi
    rsi = v7222;

    // 0x1401b0987: mov rsi, rdx
    rsi = v8398;

    // 0x1401b0996: mov r15, r9
    r15 = v8364;

    // 0x1401b099d: mov rdx, r15
    rdx = v8506;

    // 0x1401b09a4: mov rcx, r15
    rcx = v8506;

    // 0x1401b09be: xor r15, r9
    r15 = 0xaf996ac7ff9717d3;

    // 0x1401b09ef: mov ebp, r8d
    rbp = 0x200;

    // 0x1401b0a0d: lea r14, [rsi + rdi]
    r14 = 0x90;

    // 0x1401b0a90: mov r8, r9
    r8 = v8673;

    // 0x1401b0a93: mov r9, rax
    r9 = v8682;

    // 0x14014ff78: mov rsi, r8
    rsi = v8712;

    // 0x14014ff7b: mov rax, rcx
    rax = v8689;

    // 0x14014ff88: mov r10, rsi
    r10 = v8784;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8792;

    // 0x14014ff96: mov rcx, r10
    rcx = v8792;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8656;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v8714;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8848;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feec0;

    // 0x140097d91: mov r9, rdx
    r9 = v8911;

    // 0x140097d94: mov rax, rcx
    rax = v8888;

    // 0x140097da1: mov r10, rcx
    r10 = v8888;

    // 0x140097da8: mov rsi, r10
    rsi = v8969;

    // 0x140097daf: mov rcx, r10
    rcx = v8969;

    // 0x140097db6: shr rsi, cl
    rsi = v8975;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v9024;

    // 0x140097e1c: mov rax, r10
    rax = v9061;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t45;
    *(uint8_t*)0x7fff001fee4e = t46;
    *(uint8_t*)0x7fff001fee4d = t47;
    *(uint8_t*)0x7fff001fee4c = t48;
    *(uint8_t*)0x7fff001fee4b = t49;
    *(uint8_t*)0x7fff001fee4a = t50;
    *(uint8_t*)0x7fff001fee49 = t51;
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
    *(uint8_t*)0x7fff001fee77 = t52;
    *(uint8_t*)0x7fff001fee76 = t53;
    *(uint8_t*)0x7fff001fee75 = t54;
    *(uint8_t*)0x7fff001fee74 = t55;
    *(uint8_t*)0x7fff001fee73 = t56;
    *(uint8_t*)0x7fff001fee72 = t57;
    *(uint8_t*)0x7fff001fee71 = t58;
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
    *(uint8_t*)0x7fff001fee97 = t59;
    *(uint8_t*)0x7fff001fee96 = t60;
    *(uint8_t*)0x7fff001fee95 = t61;
    *(uint8_t*)0x7fff001fee94 = t62;
    *(uint8_t*)0x7fff001fee93 = t63;
    *(uint8_t*)0x7fff001fee92 = t64;
    *(uint8_t*)0x7fff001fee91 = t65;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t66;
    *(uint8_t*)0x7fff001feece = t67;
    *(uint8_t*)0x7fff001feecd = t68;
    *(uint8_t*)0x7fff001feecc = t69;
    *(uint8_t*)0x7fff001feecb = t70;
    *(uint8_t*)0x7fff001feeca = t71;
    *(uint8_t*)0x7fff001feec9 = t72;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t73;
    *(uint8_t*)0x7fff001fee26 = t74;
    *(uint8_t*)0x7fff001fee25 = t75;
    *(uint8_t*)0x7fff001fee24 = t76;
    *(uint8_t*)0x7fff001fee23 = t77;
    *(uint8_t*)0x7fff001fee22 = t78;
    *(uint8_t*)0x7fff001fee21 = t79;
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
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t80;
    *(uint8_t*)0x7fff001fef2e = t81;
    *(uint8_t*)0x7fff001fef2d = t82;
    *(uint8_t*)0x7fff001fef2c = t83;
    *(uint8_t*)0x7fff001fef2b = t84;
    *(uint8_t*)0x7fff001fef2a = t85;
    *(uint8_t*)0x7fff001fef29 = t86;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t87;
    *(uint8_t*)0x7fff001fef3e = t88;
    *(uint8_t*)0x7fff001fef3d = t89;
    *(uint8_t*)0x7fff001fef3c = t90;
    *(uint8_t*)0x7fff001fef3b = t91;
    *(uint8_t*)0x7fff001fef3a = t92;
    *(uint8_t*)0x7fff001fef39 = t93;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t94;
    *(uint8_t*)0x7fff001fef46 = t95;
    *(uint8_t*)0x7fff001fef45 = t96;
    *(uint8_t*)0x7fff001fef44 = t97;
    *(uint8_t*)0x7fff001fef43 = t98;
    *(uint8_t*)0x7fff001fef42 = t99;
    *(uint8_t*)0x7fff001fef41 = t100;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t101;
    *(uint8_t*)0x7fff001fef66 = t102;
    *(uint8_t*)0x7fff001fef65 = t103;
    *(uint8_t*)0x7fff001fef64 = t104;
    *(uint8_t*)0x7fff001fef63 = t105;
    *(uint8_t*)0x7fff001fef62 = t106;
    *(uint8_t*)0x7fff001fef61 = t107;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t108;
    *(uint8_t*)0x7fff001fef96 = t109;
    *(uint8_t*)0x7fff001fef95 = t110;
    *(uint8_t*)0x7fff001fef94 = t111;
    *(uint8_t*)0x7fff001fef93 = t112;
    *(uint8_t*)0x7fff001fef92 = t113;
    *(uint8_t*)0x7fff001fef91 = t114;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t115;
    *(uint8_t*)0x7fff001fef9e = t116;
    *(uint8_t*)0x7fff001fef9d = t117;
    *(uint8_t*)0x7fff001fef9c = t118;
    *(uint8_t*)0x7fff001fef9b = t119;
    *(uint8_t*)0x7fff001fef9a = t120;
    *(uint8_t*)0x7fff001fef99 = t121;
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
    *(uint8_t*)0x7fff001fefb7 = t122;
    *(uint8_t*)0x7fff001fefb6 = t123;
    *(uint8_t*)0x7fff001fefb5 = t124;
    *(uint8_t*)0x7fff001fefb4 = t125;
    *(uint8_t*)0x7fff001fefb3 = t126;
    *(uint8_t*)0x7fff001fefb2 = t127;
    *(uint8_t*)0x7fff001fefb1 = t128;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c4a71: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410485e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410485f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141048609: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14104861b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141048630: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141b4ca58: push rbp
    *(uint8_t*)0x7fff001fee37 = t101;
    *(uint8_t*)0x7fff001fee36 = t102;
    *(uint8_t*)0x7fff001fee35 = t103;
    *(uint8_t*)0x7fff001fee34 = t104;
    *(uint8_t*)0x7fff001fee33 = t105;
    *(uint8_t*)0x7fff001fee32 = t106;
    *(uint8_t*)0x7fff001fee31 = t107;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b4ca67: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x68;
    *(uint8_t*)0x7fff001fede6 = 0x1c;
    *(uint8_t*)0x7fff001fede5 = 0x57;
    *(uint8_t*)0x7fff001fede4 = 0xea;
    *(uint8_t*)0x7fff001fede3 = 0xc1;
    *(uint8_t*)0x7fff001fede2 = 0x5;
    *(uint8_t*)0x7fff001fede1 = 0x51;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x141b4ca70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t129;
    *(uint8_t*)0x7fff001fee0e = t130;
    *(uint8_t*)0x7fff001fee0d = t131;
    *(uint8_t*)0x7fff001fee0c = t132;
    *(uint8_t*)0x7fff001fee0b = t133;
    *(uint8_t*)0x7fff001fee0a = t134;
    *(uint8_t*)0x7fff001fee09 = t135;
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x141b4ca9d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x941685a503212d3a;

    // 0x141b4caa3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2887;

    // 0x141b4cab3: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc8f13190748873d4;

    // 0x141b4cab9: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2917;

    // 0x141b4cac7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc8f13190748873d3;

    // 0x141b4cafc: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t136;
    *(uint8_t*)0x7fff001fed16 = t137;
    *(uint8_t*)0x7fff001fed15 = t138;
    *(uint8_t*)0x7fff001fed14 = t139;
    *(uint8_t*)0x7fff001fed13 = t140;
    *(uint8_t*)0x7fff001fed12 = t141;
    *(uint8_t*)0x7fff001fed11 = t142;
    *(uint64_t*)0x7fff001fed10 = v2857;

    // 0x141b4cb0b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x141b4cb1a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t143;
    *(uint8_t*)0x7fff001fed36 = t144;
    *(uint8_t*)0x7fff001fed35 = t145;
    *(uint8_t*)0x7fff001fed34 = t146;
    *(uint8_t*)0x7fff001fed33 = t147;
    *(uint8_t*)0x7fff001fed32 = t148;
    *(uint8_t*)0x7fff001fed31 = t149;
    *(uint64_t*)0x7fff001fed30 = v3031;

    // 0x141b4cb39: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t150;
    *(uint8_t*)0x7fff001fed1e = t151;
    *(uint8_t*)0x7fff001fed1d = t152;
    *(uint8_t*)0x7fff001fed1c = t153;
    *(uint8_t*)0x7fff001fed1b = t154;
    *(uint8_t*)0x7fff001fed1a = t155;
    *(uint8_t*)0x7fff001fed19 = t156;
    *(uint64_t*)0x7fff001fed18 = v3048;

    // 0x141b4cb50: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t157;
    *(uint8_t*)0x7fff001fed3e = t158;
    *(uint8_t*)0x7fff001fed3d = t159;
    *(uint8_t*)0x7fff001fed3c = t160;
    *(uint8_t*)0x7fff001fed3b = t161;
    *(uint8_t*)0x7fff001fed3a = t162;
    *(uint8_t*)0x7fff001fed39 = t163;
    *(uint64_t*)0x7fff001fed38 = v3063;

    // 0x141b4cb5f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t164;
    *(uint8_t*)0x7fff001fed0e = t165;
    *(uint8_t*)0x7fff001fed0d = t166;
    *(uint8_t*)0x7fff001fed0c = t167;
    *(uint8_t*)0x7fff001fed0b = t168;
    *(uint8_t*)0x7fff001fed0a = t169;
    *(uint8_t*)0x7fff001fed09 = t170;
    *(uint64_t*)0x7fff001fed08 = v3076;

    // 0x141b4cb6e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t171;
    *(uint8_t*)0x7fff001fed06 = t172;
    *(uint8_t*)0x7fff001fed05 = t173;
    *(uint8_t*)0x7fff001fed04 = t174;
    *(uint8_t*)0x7fff001fed03 = t175;
    *(uint8_t*)0x7fff001fed02 = t176;
    *(uint8_t*)0x7fff001fed01 = t177;
    *(uint64_t*)0x7fff001fed00 = v3089;

    // 0x141b4cb7d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x62;
    *(uint8_t*)0x7fff001fedee = 0x2c;
    *(uint8_t*)0x7fff001feded = 0xb3;
    *(uint8_t*)0x7fff001fedec = 0x81;
    *(uint8_t*)0x7fff001fedeb = 0x6f;
    *(uint8_t*)0x7fff001fedea = 0xf1;
    *(uint8_t*)0x7fff001fede9 = 0xf7;
    *(uint64_t*)0x7fff001fede8 = v3102;

    // 0x141b4cb98: mov qword ptr [r9 + rdi], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3061;

    // 0x141b4cc17: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3046;

    // 0x141b4cc2e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xdb;
    *(uint8_t*)0x7fff001fed6e = 0x51;
    *(uint8_t*)0x7fff001fed6d = 0x6b;
    *(uint8_t*)0x7fff001fed6c = 0xc8;
    *(uint8_t*)0x7fff001fed6b = 0x14;
    *(uint8_t*)0x7fff001fed6a = 0xce;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v3298;

    // 0x141b4cc42: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x2e;
    *(uint8_t*)0x7fff001fed76 = 0x1;
    *(uint8_t*)0x7fff001fed75 = 0x22;
    *(uint8_t*)0x7fff001fed74 = 0xe5;
    *(uint8_t*)0x7fff001fed73 = 0xf6;
    *(uint8_t*)0x7fff001fed72 = 0x50;
    *(uint8_t*)0x7fff001fed71 = 0x70;
    *(uint64_t*)0x7fff001fed70 = v3318;

    // 0x141b4cc4c: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t178;
    *(uint8_t*)0x7fff001fed7e = t179;
    *(uint8_t*)0x7fff001fed7d = t180;
    *(uint8_t*)0x7fff001fed7c = t181;
    *(uint8_t*)0x7fff001fed7b = t182;
    *(uint8_t*)0x7fff001fed7a = t183;
    *(uint8_t*)0x7fff001fed79 = t184;
    *(uint64_t*)0x7fff001fed78 = v3337;

    // 0x141b4cc6d: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xd91ad7eb6f0f4cf5;

    // 0x141b4cc74: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3382;

    // 0x141b4cc87: cmp r13, r10
    *(bytes<0>*)<sym> = 0xd91ad7eb6f0f4cf6;

    // 0x141b4cc8d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3412;

    // 0x141b4ccea: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x23;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x23;
    *(uint8_t*)0x7fff001fed4c = 0x1e;
    *(uint8_t*)0x7fff001fed4b = 0x94;
    *(uint8_t*)0x7fff001fed4a = 0xc4;
    *(uint8_t*)0x7fff001fed49 = 0x95;
    *(uint64_t*)0x7fff001fed48 = v3542;

    // 0x141b4cd32: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x3;
    *(uint8_t*)0x7fff001fed51 = 0xf3;
    *(uint64_t*)0x7fff001fed50 = v3619;

    // 0x141b4cd79: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141b4cdf1: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3640;

    // 0x141b4ce68: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x46dcce181de340b6;

    // 0x141b4ce79: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3999;

    // 0x141b4ce8e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4014;

    // 0x141b4ce9f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4031;

    // 0x141b4cf0e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x73;
    *(uint8_t*)0x7fff001fed96 = 0x57;
    *(uint8_t*)0x7fff001fed95 = 0x81;
    *(uint8_t*)0x7fff001fed94 = 0xb4;
    *(uint8_t*)0x7fff001fed93 = 0x8d;
    *(uint8_t*)0x7fff001fed92 = 0xae;
    *(uint8_t*)0x7fff001fed91 = 0x12;
    *(uint64_t*)0x7fff001fed90 = v4160;

    // 0x141b4cf54: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xbd;
    *(uint8_t*)0x7fff001fed8e = 0x58;
    *(uint8_t*)0x7fff001fed8d = 0x66;
    *(uint8_t*)0x7fff001fed8c = 0x46;
    *(uint8_t*)0x7fff001fed8b = 0x74;
    *(uint8_t*)0x7fff001fed8a = 0xc4;
    *(uint8_t*)0x7fff001fed89 = 0x9b;
    *(uint64_t*)0x7fff001fed88 = v4240;

    // 0x141b4cf97: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xc6;
    *(uint8_t*)0x7fff001fed9e = 0x11;
    *(uint8_t*)0x7fff001fed9d = 0xb8;
    *(uint8_t*)0x7fff001fed9c = 0x5d;
    *(uint8_t*)0x7fff001fed9b = 0xc8;
    *(uint8_t*)0x7fff001fed9a = 0x1;
    *(uint8_t*)0x7fff001fed99 = 0xaa;
    *(uint64_t*)0x7fff001fed98 = v4320;

    // 0x141b4cfac: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4346;

    // 0x141b4d044: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x2c;
    *(uint8_t*)0x7fff001fedb6 = 0x23;
    *(uint8_t*)0x7fff001fedb5 = 0x4c;
    *(uint8_t*)0x7fff001fedb4 = 0x57;
    *(uint8_t*)0x7fff001fedb3 = 0x72;
    *(uint8_t*)0x7fff001fedb2 = 0xa0;
    *(uint8_t*)0x7fff001fedb1 = 0x12;
    *(uint64_t*)0x7fff001fedb0 = v4511;

    // 0x141b4d0a9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xf0;
    *(uint8_t*)0x7fff001fedbe = 0xe;
    *(uint8_t*)0x7fff001fedbd = 0x3a;
    *(uint8_t*)0x7fff001fedbc = 0xf6;
    *(uint8_t*)0x7fff001fedbb = 0xc8;
    *(uint8_t*)0x7fff001fedba = 0x72;
    *(uint8_t*)0x7fff001fedb9 = 0x1f;
    *(uint64_t*)0x7fff001fedb8 = v4629;

    // 0x141b4d0c4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x17;
    *(uint8_t*)0x7fff001fedc6 = 0x3;
    *(uint8_t*)0x7fff001fedc5 = 0x38;
    *(uint8_t*)0x7fff001fedc4 = 0xab;
    *(uint8_t*)0x7fff001fedc3 = 0x9;
    *(uint8_t*)0x7fff001fedc2 = 0x18;
    *(uint8_t*)0x7fff001fedc1 = 0xd3;
    *(uint64_t*)0x7fff001fedc0 = v4667;

    // 0x141b4d0dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4710;

    // 0x141b4d10d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x97;
    *(uint8_t*)0x7fff001feda6 = 0x7a;
    *(uint8_t*)0x7fff001feda5 = 0xfb;
    *(uint8_t*)0x7fff001feda4 = 0x81;
    *(uint8_t*)0x7fff001feda3 = 0x1;
    *(uint8_t*)0x7fff001feda2 = 0x43;
    *(uint8_t*)0x7fff001feda1 = 0x42;
    *(uint64_t*)0x7fff001feda0 = v4779;

    // 0x141b4d1ef: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5043;

    // 0x141b4d1fa: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x7f;
    *(uint8_t*)0x7fff001fedd6 = 0xfd;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xa9;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0xf7;
    *(uint8_t*)0x7fff001fedd1 = 0xfd;
    *(uint64_t*)0x7fff001fedd0 = v5060;

    // 0x141b4d211: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4438;

    // 0x141b4d244: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x25;
    *(uint8_t*)0x7fff001fedde = 0x50;
    *(uint8_t*)0x7fff001feddd = 0x30;
    *(uint8_t*)0x7fff001feddc = 0xc8;
    *(uint8_t*)0x7fff001feddb = 0x1e;
    *(uint8_t*)0x7fff001fedda = 0x9f;
    *(uint8_t*)0x7fff001fedd9 = 0xd7;
    *(uint64_t*)0x7fff001fedd8 = v5158;

    // 0x141b4d259: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5182;

    // 0x141b4d41f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xac;
    *(uint8_t*)0x7fff001fee1e = 0x86;
    *(uint8_t*)0x7fff001fee1d = 0x86;
    *(uint8_t*)0x7fff001fee1c = 0xf9;
    *(uint8_t*)0x7fff001fee1b = 0xb0;
    *(uint8_t*)0x7fff001fee1a = 0xf0;
    *(uint8_t*)0x7fff001fee19 = 0x59;
    *(uint64_t*)0x7fff001fee18 = v5739;

    // 0x141b4d4e3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6010;

    // 0x141b4d4f1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t185;
    *(uint8_t*)0x7fff001fee0e = t186;
    *(uint8_t*)0x7fff001fee0d = t187;
    *(uint8_t*)0x7fff001fee0c = t188;
    *(uint8_t*)0x7fff001fee0b = t189;
    *(uint8_t*)0x7fff001fee0a = t190;
    *(uint8_t*)0x7fff001fee09 = t191;
    *(uint64_t*)0x7fff001fee08 = v6034;

    // 0x141b4d4ff: or eax, r14d
    *(bytes<0>*)<sym> = t192;

    // 0x141b4d502: lea esi, [r10 + r14]
    *(bytes<0>*)<sym> = t192;

    // 0x141b4d50f: mov r9d, r14d
    *(bytes<0>*)<sym> = t192;

    // 0x141b4d512: and r9d, ebx
    *(bytes<0>*)<sym> = t193;

    // 0x141b4d515: and ecx, ebx
    *(bytes<0>*)<sym> = t194;

    // 0x141b4d520: mov r13d, edi
    *(bytes<0>*)<sym> = t195;

    // 0x141b4d523: and r13d, ebx
    *(bytes<0>*)<sym> = t196;

    // 0x141b4d52d: lea eax, [r8 + rdi]
    *(bytes<0>*)<sym> = t195;

    // 0x141b4d531: or edi, r8d
    *(bytes<0>*)<sym> = t195;

    // 0x141b4d537: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4d541: cmp esi, ecx
    *(bytes<0>*)<sym> = t197;

    // 0x141b4d54c: and ecx, ebx
    *(bytes<0>*)<sym> = t198;

    // 0x141b4d550: sub eax, r9d
    *(bytes<0>*)<sym> = t199;

    // 0x141b4d553: and ebx, eax
    *(bytes<0>*)<sym> = t200;

    // 0x141b4d567: or edx, r14d
    *(bytes<0>*)<sym> = t201;

    // 0x141b4d56c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4d578: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4d58b: cmp ebx, ecx
    *(bytes<0>*)<sym> = t202;

    // 0x141b4d5a8: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xf3;
    *(uint64_t*)0x7fff001ff008 = v6337;

    // 0x141b4d5ac: add edi, r9d
    *(bytes<0>*)<sym> = t203;

    // 0x141b4d5af: neg edi
    *(bytes<0>*)<sym> = t204;

    // 0x141b4d5b3: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t205;

    // 0x141b4d5bc: and ecx, r9d
    *(bytes<0>*)<sym> = t206;

    // 0x141b4d5bf: or ecx, eax
    *(bytes<0>*)<sym> = t207;

    // 0x141b4d5c1: add ecx, edx
    *(bytes<0>*)<sym> = t208;

    // 0x141b4d5c3: add r10d, r14d
    *(bytes<0>*)<sym> = t201;

    // 0x141b4d5c9: sub r10d, ecx
    *(bytes<0>*)<sym> = t209;

    // 0x141b4d62b: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = 0xac;
    *(uint8_t*)0x7fff001fee46 = 0x86;
    *(uint8_t*)0x7fff001fee45 = 0x86;
    *(uint8_t*)0x7fff001fee44 = 0xf9;
    *(uint8_t*)0x7fff001fee43 = 0xb0;
    *(uint8_t*)0x7fff001fee42 = 0xf0;
    *(uint8_t*)0x7fff001fee41 = 0x59;
    *(uint64_t*)0x7fff001fee40 = v6534;

    // 0x141b4d62e: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0xd1;
    *(uint8_t*)0x7fff001fee4e = 0xfe;
    *(uint8_t*)0x7fff001fee4d = 0xdd;
    *(uint8_t*)0x7fff001fee4c = 0x1a;
    *(uint8_t*)0x7fff001fee4b = 0x9;
    *(uint8_t*)0x7fff001fee4a = 0xaf;
    *(uint8_t*)0x7fff001fee49 = 0x8f;
    *(uint64_t*)0x7fff001fee48 = v5952;

    // 0x141b4d636: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
    *(uint64_t*)0x7fff001fee70 = v6558;

    // 0x141b4d63a: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v6482;

    // 0x141b4d68a: mov qword ptr [rsi + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6645;

    // 0x141b4d6a6: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
    *(uint64_t*)0x7fff001fef60 = v6676;

    // 0x141b4d6c5: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t231;
    *(uint8_t*)0x7fff001fef96 = t232;
    *(uint8_t*)0x7fff001fef95 = t233;
    *(uint8_t*)0x7fff001fef94 = t234;
    *(uint8_t*)0x7fff001fef93 = t235;
    *(uint8_t*)0x7fff001fef92 = t236;
    *(uint8_t*)0x7fff001fef91 = t237;
    *(uint64_t*)0x7fff001fef90 = v6711;

    // 0x141b4d6e1: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t238;
    *(uint8_t*)0x7fff001fefb6 = t239;
    *(uint8_t*)0x7fff001fefb5 = t240;
    *(uint8_t*)0x7fff001fefb4 = t241;
    *(uint8_t*)0x7fff001fefb3 = t242;
    *(uint8_t*)0x7fff001fefb2 = t243;
    *(uint8_t*)0x7fff001fefb1 = t244;
    *(uint64_t*)0x7fff001fefb0 = v6746;

    // 0x141b4d725: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6813;

    // 0x1403f90b0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1403f90b5;

    // 0x1403f90bd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1403f90c1;

    // 0x14003f35f: push r15
    *(uint8_t*)0x7fff001feff7 = t245;
    *(uint8_t*)0x7fff001feff6 = t246;
    *(uint8_t*)0x7fff001feff5 = t247;
    *(uint8_t*)0x7fff001feff4 = t248;
    *(uint8_t*)0x7fff001feff3 = t249;
    *(uint8_t*)0x7fff001feff2 = t250;
    *(uint8_t*)0x7fff001feff1 = t251;
    *(uint64_t*)0x7fff001feff0 = v7076;

    // 0x14003f361: push r14
    *(uint8_t*)0x7fff001fefef = t252;
    *(uint8_t*)0x7fff001fefee = t253;
    *(uint8_t*)0x7fff001fefed = t254;
    *(uint8_t*)0x7fff001fefec = t255;
    *(uint8_t*)0x7fff001fefeb = t256;
    *(uint8_t*)0x7fff001fefea = t257;
    *(uint8_t*)0x7fff001fefe9 = t258;
    *(uint64_t*)0x7fff001fefe8 = v7052;

    // 0x14003f363: push r13
    *(uint8_t*)0x7fff001fefe7 = t259;
    *(uint8_t*)0x7fff001fefe6 = t260;
    *(uint8_t*)0x7fff001fefe5 = t261;
    *(uint8_t*)0x7fff001fefe4 = t262;
    *(uint8_t*)0x7fff001fefe3 = t263;
    *(uint8_t*)0x7fff001fefe2 = t264;
    *(uint8_t*)0x7fff001fefe1 = t265;
    *(uint64_t*)0x7fff001fefe0 = v7074;

    // 0x14003f365: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7050;

    // 0x14003f367: push rsi
    *(uint8_t*)0x7fff001fefd7 = t266;
    *(uint8_t*)0x7fff001fefd6 = t267;
    *(uint8_t*)0x7fff001fefd5 = t268;
    *(uint8_t*)0x7fff001fefd4 = t269;
    *(uint8_t*)0x7fff001fefd3 = t270;
    *(uint8_t*)0x7fff001fefd2 = t271;
    *(uint8_t*)0x7fff001fefd1 = t272;
    *(uint64_t*)0x7fff001fefd0 = v7060;

    // 0x14003f368: push rdi
    *(uint8_t*)0x7fff001fefcf = t273;
    *(uint8_t*)0x7fff001fefce = t274;
    *(uint8_t*)0x7fff001fefcd = t275;
    *(uint8_t*)0x7fff001fefcc = t276;
    *(uint8_t*)0x7fff001fefcb = t277;
    *(uint8_t*)0x7fff001fefca = t278;
    *(uint8_t*)0x7fff001fefc9 = t279;
    *(uint64_t*)0x7fff001fefc8 = v7092;

    // 0x14003f369: push rbp
    *(uint8_t*)0x7fff001fefc7 = t280;
    *(uint8_t*)0x7fff001fefc6 = t281;
    *(uint8_t*)0x7fff001fefc5 = t282;
    *(uint8_t*)0x7fff001fefc4 = t283;
    *(uint8_t*)0x7fff001fefc3 = t284;
    *(uint8_t*)0x7fff001fefc2 = t285;
    *(uint8_t*)0x7fff001fefc1 = t286;
    *(uint64_t*)0x7fff001fefc0 = v7082;

    // 0x14003f36a: push rbx
    *(uint8_t*)0x7fff001fefbf = t287;
    *(uint8_t*)0x7fff001fefbe = t288;
    *(uint8_t*)0x7fff001fefbd = t289;
    *(uint8_t*)0x7fff001fefbc = t290;
    *(uint8_t*)0x7fff001fefbb = t291;
    *(uint8_t*)0x7fff001fefba = t292;
    *(uint8_t*)0x7fff001fefb9 = t293;
    *(uint64_t*)0x7fff001fefb8 = v7090;

    // 0x14003f3ef: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x3;
    *(uint8_t*)0x7fff001fef89 = 0xf3;
    *(uint64_t*)0x7fff001fef88 = 0x14003f3f2;

    // 0x1401b087e: push rsi
    *(uint64_t*)0x7fff001fef80 = v7222;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fef7f = t273;
    *(uint8_t*)0x7fff001fef7e = t274;
    *(uint8_t*)0x7fff001fef7d = t275;
    *(uint8_t*)0x7fff001fef7c = t276;
    *(uint8_t*)0x7fff001fef7b = t277;
    *(uint8_t*)0x7fff001fef7a = t278;
    *(uint8_t*)0x7fff001fef79 = t279;
    *(uint64_t*)0x7fff001fef78 = v7092;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fef77 = t287;
    *(uint8_t*)0x7fff001fef76 = t288;
    *(uint8_t*)0x7fff001fef75 = t289;
    *(uint8_t*)0x7fff001fef74 = t290;
    *(uint8_t*)0x7fff001fef73 = t291;
    *(uint8_t*)0x7fff001fef72 = t292;
    *(uint8_t*)0x7fff001fef71 = t293;
    *(uint64_t*)0x7fff001fef70 = v7090;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x1b;
    *(uint8_t*)0x7fff001fef49 = 0x9;
    *(uint64_t*)0x7fff001fef48 = 0x1401b090d;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
    *(uint64_t*)0x7fff001fef40 = v7076;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v7052;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7384;

    // 0x1400ccdb7: push rdi
    *(uint64_t*)0x7fff001fef28 = v7386;

    // 0x1400ccdb8: push rbx
    *(uint64_t*)0x7fff001fef20 = v7432;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0xc;
    *(uint8_t*)0x7fff001feef9 = 0xce;
    *(uint64_t*)0x7fff001feef8 = 0x1400cce46;

    // 0x1400ccbff: push r15
    *(uint8_t*)0x7fff001feef7 = 0x7d;
    *(uint8_t*)0x7fff001feef6 = 0xb7;
    *(uint8_t*)0x7fff001feef5 = 0x38;
    *(uint8_t*)0x7fff001feef4 = 0xf4;
    *(uint8_t*)0x7fff001feef3 = 0xca;
    *(uint8_t*)0x7fff001feef2 = 0x46;
    *(uint8_t*)0x7fff001feef1 = 0x99;
    *(uint64_t*)0x7fff001feef0 = v7656;

    // 0x1400ccc01: push r14
    *(uint8_t*)0x7fff001feeef = t252;
    *(uint8_t*)0x7fff001feeee = t253;
    *(uint8_t*)0x7fff001feeed = t254;
    *(uint8_t*)0x7fff001feeec = t255;
    *(uint8_t*)0x7fff001feeeb = t256;
    *(uint8_t*)0x7fff001feeea = t257;
    *(uint8_t*)0x7fff001feee9 = t258;
    *(uint64_t*)0x7fff001feee8 = v7052;

    // 0x1400ccc03: push r12
    *(uint8_t*)0x7fff001feee7 = 0xb8;
    *(uint8_t*)0x7fff001feee6 = 0x59;
    *(uint8_t*)0x7fff001feee5 = 0xf8;
    *(uint8_t*)0x7fff001feee4 = 0x8b;
    *(uint8_t*)0x7fff001feee3 = 0xdf;
    *(uint8_t*)0x7fff001feee2 = 0x24;
    *(uint8_t*)0x7fff001feee1 = 0x74;
    *(uint64_t*)0x7fff001feee0 = v7268;

    // 0x1400ccc05: push rsi
    *(uint64_t*)0x7fff001feed8 = v7581;

    // 0x1400ccc06: push rdi
    *(uint64_t*)0x7fff001feed0 = v7620;

    // 0x1400ccc07: push rbx
    *(uint64_t*)0x7fff001feec8 = v7693;

    // 0x1400ccc08: push rax
    *(uint64_t*)0x7fff001feec0 = v7702;

    // 0x1400ccc90: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cccbb: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001feec0 = v7909;

    // 0x1400ccd36: mov qword ptr [rbx], rdi
    *(uint64_t*)0x7fff001feec0 = v8083;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    *(bytes<0>*)<sym> = v8103;
    *(bytes<0>*)<sym> = v8083;
    *(bytes<0>*)<sym> = v8103;
    *(bytes<0>*)<sym> = v8103;
    *(bytes<0>*)<sym> = v8103;
    *(uint64_t*)0x14032bd98 = v8083;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    *(uint8_t*)0x14032bd9f = 0x5e;
    *(uint8_t*)0x14032bd9e = 0xde;
    *(uint8_t*)0x14032bd9d = 0x4c;
    *(uint8_t*)0x14032bd9c = 0xcb;
    *(uint8_t*)0x14032bd9b = 0x5;
    *(uint8_t*)0x14032bd9a = 0xad;
    *(uint8_t*)0x14032bd99 = 0x36;
    *(uint64_t*)0x14032bd98 = 0x5ede4ccb05ad367a;

    // 0x1400cce50: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x497a21edad19a408;

    // 0x1401b097b: push r15
    *(uint8_t*)0x7fff001fef87 = t294;
    *(uint8_t*)0x7fff001fef86 = t295;
    *(uint8_t*)0x7fff001fef85 = t296;
    *(uint8_t*)0x7fff001fef84 = t297;
    *(uint8_t*)0x7fff001fef83 = t298;
    *(uint8_t*)0x7fff001fef82 = t299;
    *(uint8_t*)0x7fff001fef81 = t300;
    *(uint64_t*)0x7fff001fef80 = v8324;

    // 0x1401b097d: push r14
    *(uint8_t*)0x7fff001fef7f = t301;
    *(uint8_t*)0x7fff001fef7e = t302;
    *(uint8_t*)0x7fff001fef7d = t303;
    *(uint8_t*)0x7fff001fef7c = t304;
    *(uint8_t*)0x7fff001fef7b = t305;
    *(uint8_t*)0x7fff001fef7a = t306;
    *(uint8_t*)0x7fff001fef79 = t307;
    *(uint64_t*)0x7fff001fef78 = v8321;

    // 0x1401b097f: push rsi
    *(uint8_t*)0x7fff001fef77 = 0xd1;
    *(uint8_t*)0x7fff001fef76 = 0xfe;
    *(uint8_t*)0x7fff001fef75 = 0xdd;
    *(uint8_t*)0x7fff001fef74 = 0x1a;
    *(uint8_t*)0x7fff001fef73 = 0x9;
    *(uint8_t*)0x7fff001fef72 = 0xaf;
    *(uint8_t*)0x7fff001fef71 = 0x8f;
    *(uint64_t*)0x7fff001fef70 = v8414;

    // 0x1401b0980: push rdi
    *(uint8_t*)0x7fff001fef6f = t308;
    *(uint8_t*)0x7fff001fef6e = t309;
    *(uint8_t*)0x7fff001fef6d = t310;
    *(uint8_t*)0x7fff001fef6c = t311;
    *(uint8_t*)0x7fff001fef6b = t312;
    *(uint8_t*)0x7fff001fef6a = t313;
    *(uint8_t*)0x7fff001fef69 = t314;
    *(uint64_t*)0x7fff001fef68 = v8411;

    // 0x1401b0981: push rbp
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
    *(uint64_t*)0x7fff001fef60 = v7082;

    // 0x1401b0982: push rbx
    *(uint8_t*)0x7fff001fef5f = t315;
    *(uint8_t*)0x7fff001fef5e = t316;
    *(uint8_t*)0x7fff001fef5d = t317;
    *(uint8_t*)0x7fff001fef5c = t318;
    *(uint8_t*)0x7fff001fef5b = t319;
    *(uint8_t*)0x7fff001fef5a = t320;
    *(uint8_t*)0x7fff001fef59 = t321;
    *(uint64_t*)0x7fff001fef58 = v8408;

    // 0x1401b09ae: test rsi, rsi
    *(bytes<0>*)<sym> = v8498;

    // 0x1401b09dc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x90;

    // 0x1401b09e2: test ebx, ebx
    *(bytes<0>*)<sym> = 0x746e6f43;

    // 0x1401b0a96: call r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x1b;
    *(uint8_t*)0x7fff001fef29 = 0xa;
    *(uint64_t*)0x7fff001fef28 = 0x1401b0a99;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8620;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8498;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v8613;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x74;
    *(uint8_t*)0x7fff001fef0a = 0x6e;
    *(uint8_t*)0x7fff001fef09 = 0x6f;
    *(uint64_t*)0x7fff001fef08 = v8500;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x15;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feed7 = 0x6e;
    *(uint8_t*)0x7fff001feed6 = 0xe;
    *(uint8_t*)0x7fff001feed5 = 0xf6;
    *(uint8_t*)0x7fff001feed4 = 0x51;
    *(uint8_t*)0x7fff001feed3 = 0x5c;
    *(uint8_t*)0x7fff001feed2 = 0x70;
    *(uint8_t*)0x7fff001feed1 = 0x10;
    *(uint64_t*)0x7fff001feed0 = v8784;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8821;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feec7 = 0x16;
    *(uint8_t*)0x7fff001feec6 = 0xe1;
    *(uint8_t*)0x7fff001feec5 = 0x72;
    *(uint8_t*)0x7fff001feec4 = 0x3a;
    *(uint8_t*)0x7fff001feec3 = 0xc;
    *(uint8_t*)0x7fff001feec2 = 0x47;
    *(uint8_t*)0x7fff001feec1 = 0x6b;
    *(uint64_t*)0x7fff001feec0 = v8834;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
