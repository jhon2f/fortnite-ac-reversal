# Devirtualized pseudocode — chain driver_140441f6b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140441f6b` |
| seed | `0xfad7dcef6da8409c` |
| insns_emulated | `990` |
| expected_insns | `846` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 881 |
| raw mem_writes | 1263 |
| stmts after lifting | 2144 |
| constant-only writes before fold | 1398 |
| constant-only writes after fold  | 1398 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 830 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2891)
    t2 = (v4157 ^ v4153)
    t3 = (v4159 * v4153)
    t4 = (v4170 >> 0x3c)
    t5 = (v4196 >> 0x1c)
    t6 = zext<?>(v4207)
    t7 = (v4200 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
    t8 = (v4210 ^ v4166)
    t9 = (v4226 ^ v4224)
   t10 = (v4230 * v4224)
   t11 = (v4241 >> 0x3c)
   t12 = (v4261 >> 0x1c)
   t13 = zext<?>(v4272)
   t14 = (v4265 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t15 = (v4217 * v4153)
   t16 = (v4288 ^ v4286)
   t17 = (v4290 * v4286)
   t18 = (v4301 >> 0x3c)
   t19 = (v4310 >> 0x1c)
   t20 = zext<?>(v4321)
   t21 = (v4314 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t22 = (v4275 ^ v4237)
   t23 = (v4331 * v4224)
   t24 = (v4324 ^ v4297)
   t25 = (v4342 * v4286)
   t26 = (v4349 ^ v4338)
   t27 = (v4362 ^ v4360)
   t28 = (v4364 * v4360)
   t29 = (v4375 >> 0x3c)
   t30 = (v4384 >> 0x1c)
   t31 = zext<?>(v4395)
   t32 = (v4388 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t33 = (v4405 ^ v4353)
   t34 = (v4398 ^ v4371)
   t35 = (v4414 * v4360)
   t36 = (v4421 ^ v4338)
   t37 = (v4432 ^ v4425)
   t38 = (v4282 ^ v4338)
   t39 = (v4459 + v4441)
   t40 = (v4434 | v4407)
   t41 = concat(0x0, ((v4481 == 1) ? 0x1 : 0x0))
   t42 = (v4487 ^ v4485)
   t43 = (v4489 * v4485)
   t44 = (v4500 >> 0x3c)
   t45 = (v4509 >> 0x1c)
   t46 = zext<?>(v4520)
   t47 = (v4513 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
   t48 = concat(extract<63:8>(v4502), 0xf9)
   t49 = (v4523 ^ v4496)
   t50 = (v4553 * v4485)
   t51 = (v4560 ^ v4338)
   t52 = concat(0x0, ((v4579 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4585)
   t54 = (v4461 * v4593)
   t55 = (v4852 - v4824)
   t56 = (v4862 + v4824)
   t57 = (v5072 - v5079)
   t58 = (v5095 + v5087)
   t59 = (v5344 - v5172)
   t60 = (v5534 - v5172)
   t61 = (v5557 + v5549)
   t62 = (v5624 - v5172)
   t63 = (v5698 - v5637)
   t64 = (v5724 + v5716)
   t65 = (v5637 + v2794)
   t66 = (v5750 + v5742)
   t67 = (v5802 * v4586)
   t68 = (v5808 + v5804)
   t69 = (v5804 - v5820)
   t70 = (v5843 + v5835)
   t71 = (v5878 + v5870)
   t72 = (v5913 + v5905)
   t73 = (v5971 - v5969)
   t74 = (v6141 - v6143)
   t75 = (v6153 + v6143)
   t76 = (v6165 * v6167)
   t77 = (v6167 - v6157)
   t78 = (v6169 - v6157)
   t79 = -(v6157)
   t80 = (v6311 - v6313)
   t81 = (v6315 + v6302)
   t82 = (v6331 + v6323)
   t83 = -(v6366)
   t84 = (v6376 + v6366)
   t85 = (v6397 - v6380)
   t86 = (v6399 + v6390)
   t87 = (v6417 - v6380)
   t88 = (v6439 + v6431)
   t89 = (v6558 - v6380)
   t90 = (v6629 + v6621)
   t91 = (v6662 - v6664)
   t92 = (v6664 + v2794)
   t93 = (v6684 + v6682)
   t94 = (v6717 * v4586)
   t95 = (v6733 + v6725)
   t96 = (v6755 + v6747)
   t97 = (v6719 + v2956)
   t98 = (v6769 + v5820)
   t99 = (v6825 + v6817)
  t100 = (v6827 + v5764)
  t101 = (v6927 * v7142)
  t102 = (v7148 >> 0x20)
  t103 = (v7157 >> 0x3c)
  t104 = (v7150 >> (zext<64>(extract<7:0>(v7159)) & 0x3f))
  t105 = (v7166 ^ v7144)
  t106 = (v7175 * v7142)
  t107 = (v7182 ^ v7138)
  t108 = (v7193 * v7186)
  t109 = (v7199 ^ v7195)
  t110 = concat(extract<63:8>(v7201), 0x0)
  t111 = concat(extract<63:8>(v7201), 0x8)
  t112 = extract<63:56>(v2048)
  t113 = extract<55:48>(v2048)
  t114 = extract<47:40>(v2048)
  t115 = extract<39:32>(v2048)
  t116 = extract<31:24>(v2048)
  t117 = extract<23:16>(v2048)
  t118 = extract<15:8>(v2048)
  t119 = extract<63:56>(v2050)
  t120 = extract<55:48>(v2050)
  t121 = extract<47:40>(v2050)
  t122 = extract<39:32>(v2050)
  t123 = extract<31:24>(v2050)
  t124 = extract<23:16>(v2050)
  t125 = extract<15:8>(v2050)
  t126 = extract<63:56>(v2054)
  t127 = extract<55:48>(v2054)
  t128 = extract<47:40>(v2054)
  t129 = extract<39:32>(v2054)
  t130 = extract<31:24>(v2054)
  t131 = extract<23:16>(v2054)
  t132 = extract<15:8>(v2054)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2053)
  t155 = extract<55:48>(v2053)
  t156 = extract<47:40>(v2053)
  t157 = extract<39:32>(v2053)
  t158 = extract<31:24>(v2053)
  t159 = extract<23:16>(v2053)
  t160 = extract<15:8>(v2053)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2057)
  t169 = extract<55:48>(v2057)
  t170 = extract<47:40>(v2057)
  t171 = extract<39:32>(v2057)
  t172 = extract<31:24>(v2057)
  t173 = extract<23:16>(v2057)
  t174 = extract<15:8>(v2057)
  t175 = extract<63:56>(v2403)
  t176 = extract<55:48>(v2403)
  t177 = extract<47:40>(v2403)
  t178 = extract<39:32>(v2403)
  t179 = extract<31:24>(v2403)
  t180 = extract<23:16>(v2403)
  t181 = extract<15:8>(v2403)
  t182 = extract<63:56>(v2059)
  t183 = extract<55:48>(v2059)
  t184 = extract<47:40>(v2059)
  t185 = extract<39:32>(v2059)
  t186 = extract<31:24>(v2059)
  t187 = extract<23:16>(v2059)
  t188 = extract<15:8>(v2059)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v2807)
  t197 = extract<55:48>(v2807)
  t198 = extract<47:40>(v2807)
  t199 = extract<39:32>(v2807)
  t200 = extract<31:24>(v2807)
  t201 = extract<23:16>(v2807)
  t202 = extract<15:8>(v2807)
  t203 = extract<63:56>(v2820)
  t204 = extract<55:48>(v2820)
  t205 = extract<47:40>(v2820)
  t206 = extract<39:32>(v2820)
  t207 = extract<31:24>(v2820)
  t208 = extract<23:16>(v2820)
  t209 = extract<15:8>(v2820)
  t210 = extract<63:56>(v2943)
  t211 = extract<55:48>(v2943)
  t212 = extract<47:40>(v2943)
  t213 = extract<39:32>(v2943)
  t214 = extract<31:24>(v2943)
  t215 = extract<23:16>(v2943)
  t216 = extract<15:8>(v2943)
  t217 = extract<63:56>(v2969)
  t218 = extract<55:48>(v2969)
  t219 = extract<47:40>(v2969)
  t220 = extract<39:32>(v2969)
  t221 = extract<31:24>(v2969)
  t222 = extract<23:16>(v2969)
  t223 = extract<15:8>(v2969)
  t224 = extract<63:56>(v2995)
  t225 = extract<55:48>(v2995)
  t226 = extract<47:40>(v2995)
  t227 = extract<39:32>(v2995)
  t228 = extract<31:24>(v2995)
  t229 = extract<23:16>(v2995)
  t230 = extract<15:8>(v2995)
  t231 = extract<63:56>(v3008)
  t232 = extract<55:48>(v3008)
  t233 = extract<47:40>(v3008)
  t234 = extract<39:32>(v3008)
  t235 = extract<31:24>(v3008)
  t236 = extract<23:16>(v3008)
  t237 = extract<15:8>(v3008)
  t238 = extract<63:56>(v3021)
  t239 = extract<55:48>(v3021)
  t240 = extract<47:40>(v3021)
  t241 = extract<39:32>(v3021)
  t242 = extract<31:24>(v3021)
  t243 = extract<23:16>(v3021)
  t244 = extract<15:8>(v3021)
  t245 = extract<31:0>(v4172)
  t246 = extract<31:0>(v4243)
  t247 = extract<31:0>(v4303)
  t248 = extract<31:0>(v4377)
  t249 = extract<63:56>(v4441)
  t250 = extract<55:48>(v4441)
  t251 = extract<47:40>(v4441)
  t252 = extract<39:32>(v4441)
  t253 = extract<31:24>(v4441)
  t254 = extract<23:16>(v4441)
  t255 = extract<15:8>(v4441)
  t256 = extract<31:0>(v4502)
  t257 = (v4564 - v4571)
  t258 = (extract<31:0>(v4583) & extract<31:0>(v4483))
  t259 = extract<63:56>(v4586)
  t260 = extract<55:48>(v4586)
  t261 = extract<47:40>(v4586)
  t262 = extract<39:32>(v4586)
  t263 = extract<31:24>(v4585)
  t264 = extract<23:16>(v4585)
  t265 = extract<15:8>(v4585)
  t266 = extract<63:56>(v5764)
  t267 = extract<55:48>(v5764)
  t268 = extract<47:40>(v5764)
  t269 = extract<39:32>(v5764)
  t270 = extract<31:24>(v5764)
  t271 = extract<23:16>(v5764)
  t272 = extract<15:8>(v5764)
  t273 = extract<63:56>(v5820)
  t274 = extract<55:48>(v5820)
  t275 = extract<47:40>(v5820)
  t276 = extract<39:32>(v5820)
  t277 = extract<31:24>(v5820)
  t278 = extract<23:16>(v5820)
  t279 = extract<15:8>(v5820)
  t280 = extract<63:56>(v6117)
  t281 = extract<55:48>(v6117)
  t282 = extract<47:40>(v6117)
  t283 = extract<39:32>(v6117)
  t284 = extract<31:24>(v6117)
  t285 = extract<23:16>(v6117)
  t286 = extract<15:8>(v6117)
  t287 = extract<63:56>(v6279)
  t288 = extract<55:48>(v6279)
  t289 = extract<47:40>(v6279)
  t290 = extract<39:32>(v6279)
  t291 = extract<31:24>(v6279)
  t292 = extract<23:16>(v6279)
  t293 = extract<15:8>(v6279)
  t294 = extract<63:56>(v6347)
  t295 = extract<55:48>(v6347)
  t296 = extract<47:40>(v6347)
  t297 = extract<39:32>(v6347)
  t298 = extract<31:24>(v6347)
  t299 = extract<23:16>(v6347)
  t300 = extract<15:8>(v6347)
  t301 = extract<63:56>(v6643)
  t302 = extract<55:48>(v6643)
  t303 = extract<47:40>(v6643)
  t304 = extract<39:32>(v6643)
  t305 = extract<31:24>(v6643)
  t306 = extract<23:16>(v6643)
  t307 = extract<15:8>(v6643)
  t308 = extract<63:56>(v6698)
  t309 = extract<55:48>(v6698)
  t310 = extract<47:40>(v6698)
  t311 = extract<39:32>(v6698)
  t312 = extract<31:24>(v6698)
  t313 = extract<23:16>(v6698)
  t314 = extract<15:8>(v6698)
  t315 = extract<63:56>(v6907)
  t316 = extract<55:48>(v6907)
  t317 = extract<47:40>(v6907)
  t318 = extract<39:32>(v6907)
  t319 = extract<31:24>(v6907)
  t320 = extract<23:16>(v6907)
  t321 = extract<15:8>(v6907)
  t322 = extract<63:56>(v6883)
  t323 = extract<55:48>(v6883)
  t324 = extract<47:40>(v6883)
  t325 = extract<39:32>(v6883)
  t326 = extract<31:24>(v6883)
  t327 = extract<23:16>(v6883)
  t328 = extract<15:8>(v6883)
  t329 = extract<63:56>(v6905)
  t330 = extract<55:48>(v6905)
  t331 = extract<47:40>(v6905)
  t332 = extract<39:32>(v6905)
  t333 = extract<31:24>(v6905)
  t334 = extract<23:16>(v6905)
  t335 = extract<15:8>(v6905)
  t336 = extract<63:56>(v6891)
  t337 = extract<55:48>(v6891)
  t338 = extract<47:40>(v6891)
  t339 = extract<39:32>(v6891)
  t340 = extract<31:24>(v6891)
  t341 = extract<23:16>(v6891)
  t342 = extract<15:8>(v6891)
  t343 = extract<63:56>(v6923)
  t344 = extract<55:48>(v6923)
  t345 = extract<47:40>(v6923)
  t346 = extract<39:32>(v6923)
  t347 = extract<31:24>(v6923)
  t348 = extract<23:16>(v6923)
  t349 = extract<15:8>(v6923)
  t350 = extract<63:56>(v6921)
  t351 = extract<55:48>(v6921)
  t352 = extract<47:40>(v6921)
  t353 = extract<39:32>(v6921)
  t354 = extract<31:24>(v6921)
  t355 = extract<23:16>(v6921)
  t356 = extract<15:8>(v6921)
  t357 = (v7201 - 0x40)
  t358 = (v7201 - 0x320)
  t359 = extract<63:56>(v7201)
  t360 = extract<55:48>(v7201)
  t361 = extract<47:40>(v7201)
  t362 = extract<39:32>(v7201)
  t363 = extract<31:24>(v7201)
  t364 = extract<23:16>(v7201)
  t365 = extract<15:8>(v7201)
  t366 = extract<63:56>(v7138)
  t367 = extract<55:48>(v7138)
  t368 = extract<47:40>(v7138)
  t369 = extract<39:32>(v7138)
  t370 = extract<31:24>(v7138)
  t371 = extract<23:16>(v7138)
  t372 = extract<15:8>(v7138)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142068ef4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419cf1b6: mov rbp, rsp
    rbp = v2770;

    // 0x1419cf1c0: mov r15, r12
    r15 = v2673;

    // 0x1419cf1c3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419cf1ce: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1419cf1da: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1419cf1ef: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1419cf1fb: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1419cf221: sub rcx, r13
    rcx = t1;

    // 0x1419cf246: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1419cf252: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1419cf261: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1419cf270: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1419cf27c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1419cf28b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1419cf29a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1419cf2bb: mov r11, rcx
    r11 = v3036;

    // 0x1419cf2be: mov rbx, rcx
    rbx = v3036;

    // 0x1419cf2c1: xor r11, r8
    r11 = v3043;

    // 0x1419cf2c8: mov rdx, r11
    rdx = v3056;

    // 0x1419cf2da: mov rdi, r11
    rdi = v3056;

    // 0x1419cf305: mov r8, rbx
    r8 = v3047;

    // 0x1419cf308: xor r8, rax
    r8 = v3127;

    // 0x1419cf30f: mov rdx, r8
    rdx = v3138;

    // 0x1419cf316: mov r12, r8
    r12 = v3138;

    // 0x1419cf344: mov rdi, rbx
    rdi = v3047;

    // 0x1419cf34b: xor rdi, rax
    rdi = v3198;

    // 0x1419cf352: mov rdx, rdi
    rdx = v3220;

    // 0x1419cf359: mov r11, rdi
    r11 = v3220;

    // 0x1419cf385: mov rax, r14
    rax = v2905;

    // 0x1419cf39e: mov r11, rbx
    r11 = v3047;

    // 0x1419cf3a1: xor r11, r8
    r11 = v3321;

    // 0x1419cf3a8: mov rdx, r11
    rdx = v3332;

    // 0x1419cf3af: mov rbx, r11
    rbx = v3332;

    // 0x1419cf3e7: mov r12, qword ptr [rbp - 0x18]
    r12 = v2916;

    // 0x1419cf3ff: add r10, rax
    r10 = v3297;

    // 0x1419cf402: mov rdi, r10
    rdi = v3442;

    // 0x1419cf409: mov rsi, rdx
    rsi = v3402;

    // 0x1419cf40c: add rbx, rax
    rbx = v3297;

    // 0x1419cf426: mov r10, qword ptr [rbp - 0x68]
    r10 = v2846;

    // 0x1419cf437: mov r11, qword ptr [rbp - 0x10]
    r11 = v2878;

    // 0x1419cf491: imul r8, rdx
    r8 = v3606;

    // 0x1419cf4a7: mov rdi, rdx
    rdi = v3635;

    // 0x1419cf4eb: mov r12, rdi
    r12 = v3637;

    // 0x1419cf4f1: mov rcx, r14
    rcx = v3707;

    // 0x1419cf4f7: sub rcx, rax
    rcx = v3717;

    // 0x1419cf50f: add rdi, rdx
    rdi = v3735;

    // 0x1419cf515: add r8, rax
    r8 = v3766;

    // 0x1419cf51c: add r8, rdi
    r8 = v3774;

    // 0x1419cf549: mov rdi, qword ptr [rbp - 8]
    rdi = v3574;

    // 0x1419cf54d: imul r13, rdi
    r13 = v3822;

    // 0x1419cf59a: sub r14, rax
    r14 = v3913;

    // 0x1419cf5ae: add rcx, rdx
    rcx = v3931;

    // 0x1419cf5b4: add r13, rax
    r13 = v3951;

    // 0x1419cf5bb: add r13, rcx
    r13 = v3959;

    // 0x1419cf5e8: imul rax, rdi
    rax = v4007;

    // 0x1419cf624: sub rcx, rdx
    rcx = v4078;

    // 0x1419cf63b: add rax, rdx
    rax = v4104;

    // 0x1419cf64f: add rcx, rsi
    rcx = v4122;

    // 0x1419cf660: mov r14, qword ptr [rbp - 0x80]
    r14 = v2943;

    // 0x1419cf664: mov rdi, r14
    rdi = v4155;

    // 0x1419cf667: xor rdi, rax
    rdi = t2;

    // 0x1419cf66a: imul rdi, rax
    rdi = t3;

    // 0x1419cf66e: mov rsi, rdi
    rsi = v4166;

    // 0x1419cf671: shr rsi, 0x3c
    rsi = t4;

    // 0x1419cf67e: mov r9, rdi
    r9 = v4166;

    // 0x1419cf683: shr r9, cl
    r9 = t5;

    // 0x1419cf686: mov ecx, esi
    rcx = t6;

    // 0x1419cf688: shr r9, cl
    r9 = t7;

    // 0x1419cf68b: xor r9, rdi
    r9 = t8;

    // 0x1419cf698: mov rdi, r14
    rdi = v4155;

    // 0x1419cf69b: mov r10, r14
    r10 = v4155;

    // 0x1419cf69e: xor rdi, r11
    rdi = t9;

    // 0x1419cf6a1: imul rdi, r11
    rdi = t10;

    // 0x1419cf6a5: mov rsi, rdi
    rsi = v4237;

    // 0x1419cf6a8: shr rsi, 0x3c
    rsi = t11;

    // 0x1419cf6b3: mov r12, rdi
    r12 = v4237;

    // 0x1419cf6b8: shr r12, cl
    r12 = t12;

    // 0x1419cf6bb: mov ecx, esi
    rcx = t13;

    // 0x1419cf6bd: shr r12, cl
    r12 = t14;

    // 0x1419cf6c0: imul r9, rax
    r9 = t15;

    // 0x1419cf6ce: mov rsi, r10
    rsi = v4228;

    // 0x1419cf6d1: xor rsi, r14
    rsi = t16;

    // 0x1419cf6d4: imul rsi, r14
    rsi = t17;

    // 0x1419cf6d8: mov r15, rsi
    r15 = v4297;

    // 0x1419cf6db: shr r15, 0x3c
    r15 = t18;

    // 0x1419cf6df: mov rax, rsi
    rax = v4297;

    // 0x1419cf6e4: shr rax, cl
    rax = t19;

    // 0x1419cf6e7: mov ecx, r15d
    rcx = t20;

    // 0x1419cf6ea: shr rax, cl
    rax = t21;

    // 0x1419cf6ed: xor r12, rdi
    r12 = t22;

    // 0x1419cf6f0: imul r12, r11
    r12 = t23;

    // 0x1419cf6f4: xor rax, rsi
    rax = t24;

    // 0x1419cf6f7: imul rax, r14
    rax = t25;

    // 0x1419cf6fb: xor rax, r12
    rax = t26;

    // 0x1419cf708: mov r11, r10
    r11 = v4228;

    // 0x1419cf70b: xor r11, rdi
    r11 = t27;

    // 0x1419cf70e: imul r11, rdi
    r11 = t28;

    // 0x1419cf712: mov rsi, r11
    rsi = v4371;

    // 0x1419cf715: shr rsi, 0x3c
    rsi = t29;

    // 0x1419cf719: mov r14, r11
    r14 = v4371;

    // 0x1419cf71e: shr r14, cl
    r14 = t30;

    // 0x1419cf721: mov ecx, esi
    rcx = t31;

    // 0x1419cf723: shr r14, cl
    r14 = t32;

    // 0x1419cf730: xor rcx, rax
    rcx = t33;

    // 0x1419cf733: xor r14, r11
    r14 = t34;

    // 0x1419cf736: imul r14, rdi
    r14 = t35;

    // 0x1419cf73a: xor r14, r12
    r14 = t36;

    // 0x1419cf747: xor rsi, r14
    rsi = t37;

    // 0x1419cf74a: xor r9, r12
    r9 = t38;

    // 0x1419cf75e: add r11, r9
    r11 = t39;

    // 0x1419cf763: or rsi, rcx
    rsi = t40;

    // 0x1419cf766: sete al
    rax = t41;

    // 0x1419cf773: mov r14, r10
    r14 = v4228;

    // 0x1419cf776: xor r14, rdi
    r14 = t42;

    // 0x1419cf779: imul r14, rdi
    r14 = t43;

    // 0x1419cf77d: mov rsi, r14
    rsi = v4496;

    // 0x1419cf780: shr rsi, 0x3c
    rsi = t44;

    // 0x1419cf784: mov r15, r14
    r15 = v4496;

    // 0x1419cf789: shr r15, cl
    r15 = t45;

    // 0x1419cf78c: mov ecx, esi
    rcx = t46;

    // 0x1419cf78e: shr r15, cl
    r15 = t47;

    // 0x1419cf798: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3508;

    // 0x1419cf79c: mov sil, byte ptr [rbp - 0x38]
    rsi = t48;

    // 0x1419cf7a4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3487;

    // 0x1419cf7af: xor r15, r14
    r15 = t49;

    // 0x1419cf7b2: imul r15, rdi
    r15 = t50;

    // 0x1419cf7b6: xor r15, r12
    r15 = t51;

    // 0x1419cf7cb: sete cl
    rcx = t52;

    // 0x1419cf7ce: and ecx, eax
    rcx = t53;

    // 0x1419cf7d0: mov r9, rcx
    r9 = v4586;

    // 0x1419cf7e1: mov r15, qword ptr [rbp - 0x78]
    r15 = v2982;

    // 0x1419cf7e5: mov rdi, r15
    rdi = v4608;

    // 0x1419cf7e8: xor rdi, rax
    rdi = v4606;

    // 0x1419cf7ef: mov rsi, rdi
    rsi = v4619;

    // 0x1419cf7f6: mov r12, qword ptr [rbp - 0x70]
    r12 = v2859;

    // 0x1419cf803: mov r10, rdi
    r10 = v4619;

    // 0x1419cf81d: mov r14, r15
    r14 = v4608;

    // 0x1419cf820: xor r14, rbx
    r14 = v4678;

    // 0x1419cf827: mov rsi, r14
    rsi = v4689;

    // 0x1419cf82e: mov rdi, r14
    rdi = v4689;

    // 0x1419cf853: mov rbx, r15
    rbx = v4608;

    // 0x1419cf856: xor rbx, rax
    rbx = v4744;

    // 0x1419cf85d: mov rsi, rbx
    rsi = v4755;

    // 0x1419cf864: mov r14, rbx
    r14 = v4755;

    // 0x1419cf895: imul r11, r9
    r11 = t54;

    // 0x1419cf89c: mov r9, r12
    r9 = v4632;

    // 0x1419cf89f: mov r12, qword ptr [rbp - 8]
    r12 = v3574;

    // 0x1419cf8b4: sub rbx, r11
    rbx = t55;

    // 0x1419cf8b7: imul rbx, rsi
    rbx = v4854;

    // 0x1419cf8dd: mov r14, r15
    r14 = v4608;

    // 0x1419cf8e0: mov r8, r15
    r8 = v4608;

    // 0x1419cf8e3: xor r14, r10
    r14 = v4890;

    // 0x1419cf8ea: mov rsi, r14
    rsi = v4903;

    // 0x1419cf8f1: mov r15, r14
    r15 = v4903;

    // 0x1419cf908: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4134;

    // 0x1419cf92f: mov r10, rcx
    r10 = v4993;

    // 0x1419cf93c: mov r14, r8
    r14 = v4894;

    // 0x1419cf93f: xor r14, rax
    r14 = v4997;

    // 0x1419cf946: mov rsi, r14
    rsi = v5008;

    // 0x1419cf94d: mov r15, r14
    r15 = v5008;

    // 0x1419cf957: shr r15, cl
    r15 = v5025;

    // 0x1419cf96f: add rbx, r11
    rbx = t56;

    // 0x1419cf972: sub r15, rbx
    r15 = t57;

    // 0x1419cf97f: add rax, r15
    rax = t58;

    // 0x1419cf990: mov r8, qword ptr [rbp - 0x40]
    r8 = v2833;

    // 0x1419cf994: mov r14, r8
    r14 = v5111;

    // 0x1419cf99e: mov rsi, r14
    rsi = v5122;

    // 0x1419cf9ae: mov rdi, r14
    rdi = v5122;

    // 0x1419cf9bb: add rax, rbx
    rax = v5079;

    // 0x1419cf9c8: mov r12, r8
    r12 = v5111;

    // 0x1419cf9d2: mov rsi, r12
    rsi = v5191;

    // 0x1419cf9d9: mov rbx, r12
    rbx = v5191;

    // 0x1419cfa01: mov r14, r8
    r14 = v5111;

    // 0x1419cfa0b: mov rsi, r14
    rsi = v5264;

    // 0x1419cfa12: mov r15, r14
    r15 = v5264;

    // 0x1419cfa43: mov r10, qword ptr [rbp - 0x30]
    r10 = v3705;

    // 0x1419cfa57: sub r11, rax
    r11 = t59;

    // 0x1419cfa78: mov r15, r8
    r15 = v5111;

    // 0x1419cfa82: mov rsi, r15
    rsi = v5398;

    // 0x1419cfa89: mov r12, r15
    r12 = v5398;

    // 0x1419cfabe: mov rcx, r8
    rcx = v5111;

    // 0x1419cfac8: mov rsi, rcx
    rsi = v5479;

    // 0x1419cfacf: mov r15, rcx
    r15 = v5479;

    // 0x1419cfad2: mov r8, rcx
    r8 = v5479;

    // 0x1419cfaef: sub r15, rax
    r15 = t60;

    // 0x1419cfaf2: sub r15, r11
    r15 = v5541;

    // 0x1419cfaff: add rsi, r15
    rsi = t61;

    // 0x1419cfb0c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3047;

    // 0x1419cfb10: xor rcx, rbx
    rcx = v5567;

    // 0x1419cfb17: mov rdx, rcx
    rdx = v5578;

    // 0x1419cfb1e: mov rdi, rcx
    rdi = v5578;

    // 0x1419cfb21: mov r8, rcx
    r8 = v5578;

    // 0x1419cfb42: add rdx, rax
    rdx = v5172;

    // 0x1419cfb45: sub rdi, rax
    rdi = t62;

    // 0x1419cfb48: sub rdi, r11
    rdi = v5645;

    // 0x1419cfb4b: sub rdi, rsi
    rdi = v5653;

    // 0x1419cfb4e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3456;

    // 0x1419cfb52: mov rax, qword ptr [rbp - 0x10]
    rax = v2878;

    // 0x1419cfb69: sub rsi, rdx
    rsi = t63;

    // 0x1419cfb73: mov r14, rax
    r14 = v5708;

    // 0x1419cfb76: sub rdi, rsi
    rdi = v5661;

    // 0x1419cfb83: add r11, rdi
    r11 = t64;

    // 0x1419cfb86: add rdx, qword ptr [rbp - 0x98]
    rdx = t65;

    // 0x1419cfb8d: add rdx, rsi
    rdx = v5734;

    // 0x1419cfb9a: add rax, rdx
    rax = t66;

    // 0x1419cfba1: add rax, r11
    rax = v5752;

    // 0x1419cfbcc: imul rdi, qword ptr [rbp - 0x20]
    rdi = t67;

    // 0x1419cfbdb: add rcx, rdi
    rcx = t68;

    // 0x1419cfbde: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4834;

    // 0x1419cfbe2: imul rcx, rbx
    rcx = v5810;

    // 0x1419cfbea: sub rdi, rcx
    rdi = t69;

    // 0x1419cfbf7: add rcx, rdi
    rcx = t70;

    // 0x1419cfbfa: mov r10, qword ptr [rbp - 8]
    r10 = v5043;

    // 0x1419cfc06: sub rdi, rcx
    rdi = v5835;

    // 0x1419cfc13: add rdx, rdi
    rdx = t71;

    // 0x1419cfc16: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5354;

    // 0x1419cfc22: sub rdi, rdx
    rdi = v5870;

    // 0x1419cfc2f: add rdx, rdi
    rdx = t72;

    // 0x1419cfc3a: or r13, rcx
    r13 = v5888;

    // 0x1419cfc3d: mov r15, qword ptr [rbp - 0x68]
    r15 = v2846;

    // 0x1419cfc41: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4875;

    // 0x1419cfc45: sub r15, rcx
    r15 = v5945;

    // 0x1419cfc4b: imul r8, rbx
    r8 = v5957;

    // 0x1419cfc4f: lea r12, [r8 + rcx]
    r12 = v5965;

    // 0x1419cfc53: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2807;

    // 0x1419cfc5a: sub rdx, r12
    rdx = t73;

    // 0x1419cfc61: lea rax, [r8 + r10]
    rax = v5965;

    // 0x1419cfc70: add r12, rcx
    r12 = v5969;

    // 0x1419cfc73: sub rdx, rcx
    rdx = v5973;

    // 0x1419cfc89: sub rcx, r10
    rcx = v6034;

    // 0x1419cfc8c: sub rcx, rax
    rcx = v6042;

    // 0x1419cfc8f: mov r9, r14
    r9 = v5714;

    // 0x1419cfc9a: add r12, rdx
    r12 = v6001;

    // 0x1419cfc9d: sub rcx, rdx
    rcx = v6050;

    // 0x1419cfcad: mov r11, qword ptr [rbp - 0x60]
    r11 = v5673;

    // 0x1419cfcb5: add rax, r12
    rax = v6075;

    // 0x1419cfcb8: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2792;

    // 0x1419cfcbf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5764;

    // 0x1419cfcca: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3008;

    // 0x1419cfcd1: mov rax, qword ptr [rbp - 0xc0]
    rax = v2995;

    // 0x1419cfcd8: sub r8, rax
    r8 = t74;

    // 0x1419cfcdb: imul r8, rbx
    r8 = v6145;

    // 0x1419cfcdf: add r8, rax
    r8 = t75;

    // 0x1419cfcec: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2820;

    // 0x1419cfcf3: imul rax, rcx
    rax = t76;

    // 0x1419cfcf7: sub rcx, r8
    rcx = t77;

    // 0x1419cfcfa: mov r12, qword ptr [rbp - 8]
    r12 = v5043;

    // 0x1419cfcfe: mov rdx, r12
    rdx = v6181;

    // 0x1419cfd05: sub rax, r8
    rax = t78;

    // 0x1419cfd08: sub rax, rdx
    rax = v6189;

    // 0x1419cfd13: sub rcx, r10
    rcx = v6173;

    // 0x1419cfd16: add r10, r8
    r10 = v6157;

    // 0x1419cfd19: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4875;

    // 0x1419cfd1d: mov r15, rsi
    r15 = v6227;

    // 0x1419cfd20: sub r15, r8
    r15 = t79;

    // 0x1419cfd23: sub r15, rdx
    r15 = v6231;

    // 0x1419cfd26: sub r15, rax
    r15 = v6239;

    // 0x1419cfd2d: add r10, rcx
    r10 = v6219;

    // 0x1419cfd30: sub r15, rcx
    r15 = v6247;

    // 0x1419cfd37: add r15, r10
    r15 = v6259;

    // 0x1419cfd48: mov r9, qword ptr [rbp - 0x70]
    r9 = v2859;

    // 0x1419cfd4f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2846;

    // 0x1419cfd53: mov rcx, rdx
    rcx = v6309;

    // 0x1419cfd56: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2969;

    // 0x1419cfd5d: sub rcx, r10
    rcx = t80;

    // 0x1419cfd60: add rcx, rax
    rcx = t81;

    // 0x1419cfd6d: add rax, rcx
    rax = t82;

    // 0x1419cfd74: mov r8, r11
    r8 = v6101;

    // 0x1419cfd77: add rax, r10
    rax = v6313;

    // 0x1419cfd81: mov rax, qword ptr [rbp - 0x80]
    rax = v2943;

    // 0x1419cfd85: sub rsi, rax
    rsi = t83;

    // 0x1419cfd88: imul rsi, rbx
    rsi = v6368;

    // 0x1419cfd8c: add rsi, rax
    rsi = t84;

    // 0x1419cfd9c: mov rcx, rdx
    rcx = v6309;

    // 0x1419cfd9f: sub rcx, rsi
    rcx = t85;

    // 0x1419cfda2: add rcx, rax
    rcx = t86;

    // 0x1419cfda5: mov r10, r12
    r10 = v6181;

    // 0x1419cfda8: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3021;

    // 0x1419cfdaf: sub r12, rsi
    r12 = t87;

    // 0x1419cfdb6: sub rcx, r10
    rcx = v6407;

    // 0x1419cfdc3: add rax, rcx
    rax = t88;

    // 0x1419cfdca: mov r15, qword ptr [rbp - 0x78]
    r15 = v2982;

    // 0x1419cfdee: mov r13, r15
    r13 = v6453;

    // 0x1419cfdf1: add rcx, r15
    rcx = v6453;

    // 0x1419cfe02: add r15, rdx
    r15 = v6467;

    // 0x1419cfe05: mov r11, qword ptr [rbp - 0x30]
    r11 = v5714;

    // 0x1419cfe0d: add rcx, r15
    rcx = v6497;

    // 0x1419cfe10: add r15, r13
    r15 = v6471;

    // 0x1419cfe13: add rdx, qword ptr [rbp - 0x90]
    rdx = v3487;

    // 0x1419cfe1a: sub rdx, r15
    rdx = v6517;

    // 0x1419cfe21: add rdx, rcx
    rdx = v6501;

    // 0x1419cfe3c: mov r9, r12
    r9 = v6419;

    // 0x1419cfe3f: sub r9, rdx
    r9 = v6567;

    // 0x1419cfe42: add rdx, rsi
    rdx = v6380;

    // 0x1419cfe45: sub rcx, rsi
    rcx = t89;

    // 0x1419cfe48: sub rcx, r10
    rcx = v6585;

    // 0x1419cfe4b: sub rcx, rax
    rcx = v6593;

    // 0x1419cfe52: add rdx, r9
    rdx = v6577;

    // 0x1419cfe55: sub rcx, r9
    rcx = v6601;

    // 0x1419cfe62: add rax, rcx
    rax = t90;

    // 0x1419cfe69: add rax, rdx
    rax = v6613;

    // 0x1419cfe7d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4441;

    // 0x1419cfe84: sub rax, rcx
    rax = t91;

    // 0x1419cfe87: add rcx, qword ptr [rbp - 0x98]
    rcx = t92;

    // 0x1419cfe8e: mov rdx, rcx
    rdx = v6674;

    // 0x1419cfe9b: add rcx, rdx
    rcx = t93;

    // 0x1419cfea2: add rcx, rax
    rcx = v6686;

    // 0x1419cfeb6: imul rdx, qword ptr [rbp - 0x20]
    rdx = t94;

    // 0x1419cfebb: mov r9, qword ptr [rbp - 0x40]
    r9 = v5923;

    // 0x1419cfebf: sub rdi, r9
    rdi = v5905;

    // 0x1419cfecc: add rax, rdi
    rax = t95;

    // 0x1419cfed3: sub rdi, rax
    rdi = v6725;

    // 0x1419cfee0: add rcx, rdi
    rcx = t96;

    // 0x1419cfee7: add rdx, qword ptr [rbp - 0x88]
    rdx = t97;

    // 0x1419cfeee: add rdx, qword ptr [rbp - 0x58]
    rdx = t98;

    // 0x1419cfef2: add rdx, qword ptr [rbp - 0x50]
    rdx = v6777;

    // 0x1419cfef6: add rdx, qword ptr [rbp - 0x48]
    rdx = v6785;

    // 0x1419cfefa: add rdx, r9
    rdx = v6793;

    // 0x1419cfefd: add rdx, rax
    rdx = v6801;

    // 0x1419cff00: add rdx, rcx
    rdx = v6809;

    // 0x1419cff0d: add rax, rdx
    rax = t99;

    // 0x1419cff10: add rax, qword ptr [rbp - 0x10]
    rax = t100;

    // 0x1419cff14: mov r12, r14
    r12 = v6115;

    // 0x1419cff1e: pop rbp
    rbp = v2057;

    // 0x1403f329e: mov rsp, r12
    rsp = v6843;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6107;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6279;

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
    r9 = v6347;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6537;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6643;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v6877;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v6927;

    // 0x14001ac30: mov rdi, rcx
    rdi = v6871;

    // 0x14001ac3d: imul rdx, rax
    rdx = t101;

    // 0x14001ac41: mov r15, rdx
    r15 = v7144;

    // 0x14001ac44: shr r15, 0x20
    r15 = t102;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7144;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t103;

    // 0x14001ac4f: shr r15, cl
    r15 = t104;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t105;

    // 0x14001ac5f: imul r15, rax
    r15 = t106;

    // 0x14001ac63: xor r15, rbx
    r15 = t107;

    // 0x14001ac70: imul rax, r15
    rax = t108;

    // 0x14001ac7e: xor r8, rax
    r8 = t109;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v7215;

    // 0x14027c200: mov rax, rcx
    rax = v7217;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t110;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t111;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t112;
    *(uint8_t*)0x7fff001fee4e = t113;
    *(uint8_t*)0x7fff001fee4d = t114;
    *(uint8_t*)0x7fff001fee4c = t115;
    *(uint8_t*)0x7fff001fee4b = t116;
    *(uint8_t*)0x7fff001fee4a = t117;
    *(uint8_t*)0x7fff001fee49 = t118;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t119;
    *(uint8_t*)0x7fff001fee76 = t120;
    *(uint8_t*)0x7fff001fee75 = t121;
    *(uint8_t*)0x7fff001fee74 = t122;
    *(uint8_t*)0x7fff001fee73 = t123;
    *(uint8_t*)0x7fff001fee72 = t124;
    *(uint8_t*)0x7fff001fee71 = t125;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t126;
    *(uint8_t*)0x7fff001fee96 = t127;
    *(uint8_t*)0x7fff001fee95 = t128;
    *(uint8_t*)0x7fff001fee94 = t129;
    *(uint8_t*)0x7fff001fee93 = t130;
    *(uint8_t*)0x7fff001fee92 = t131;
    *(uint8_t*)0x7fff001fee91 = t132;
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
    *(uint8_t*)0x7fff001feecf = t133;
    *(uint8_t*)0x7fff001feece = t134;
    *(uint8_t*)0x7fff001feecd = t135;
    *(uint8_t*)0x7fff001feecc = t136;
    *(uint8_t*)0x7fff001feecb = t137;
    *(uint8_t*)0x7fff001feeca = t138;
    *(uint8_t*)0x7fff001feec9 = t139;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001fef2f = t147;
    *(uint8_t*)0x7fff001fef2e = t148;
    *(uint8_t*)0x7fff001fef2d = t149;
    *(uint8_t*)0x7fff001fef2c = t150;
    *(uint8_t*)0x7fff001fef2b = t151;
    *(uint8_t*)0x7fff001fef2a = t152;
    *(uint8_t*)0x7fff001fef29 = t153;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t154;
    *(uint8_t*)0x7fff001fef3e = t155;
    *(uint8_t*)0x7fff001fef3d = t156;
    *(uint8_t*)0x7fff001fef3c = t157;
    *(uint8_t*)0x7fff001fef3b = t158;
    *(uint8_t*)0x7fff001fef3a = t159;
    *(uint8_t*)0x7fff001fef39 = t160;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t161;
    *(uint8_t*)0x7fff001fef46 = t162;
    *(uint8_t*)0x7fff001fef45 = t163;
    *(uint8_t*)0x7fff001fef44 = t164;
    *(uint8_t*)0x7fff001fef43 = t165;
    *(uint8_t*)0x7fff001fef42 = t166;
    *(uint8_t*)0x7fff001fef41 = t167;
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
    *(uint8_t*)0x7fff001fef67 = t168;
    *(uint8_t*)0x7fff001fef66 = t169;
    *(uint8_t*)0x7fff001fef65 = t170;
    *(uint8_t*)0x7fff001fef64 = t171;
    *(uint8_t*)0x7fff001fef63 = t172;
    *(uint8_t*)0x7fff001fef62 = t173;
    *(uint8_t*)0x7fff001fef61 = t174;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t175;
    *(uint8_t*)0x7fff001fef96 = t176;
    *(uint8_t*)0x7fff001fef95 = t177;
    *(uint8_t*)0x7fff001fef94 = t178;
    *(uint8_t*)0x7fff001fef93 = t179;
    *(uint8_t*)0x7fff001fef92 = t180;
    *(uint8_t*)0x7fff001fef91 = t181;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t182;
    *(uint8_t*)0x7fff001fef9e = t183;
    *(uint8_t*)0x7fff001fef9d = t184;
    *(uint8_t*)0x7fff001fef9c = t185;
    *(uint8_t*)0x7fff001fef9b = t186;
    *(uint8_t*)0x7fff001fef9a = t187;
    *(uint8_t*)0x7fff001fef99 = t188;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t189;
    *(uint8_t*)0x7fff001fefb6 = t190;
    *(uint8_t*)0x7fff001fefb5 = t191;
    *(uint8_t*)0x7fff001fefb4 = t192;
    *(uint8_t*)0x7fff001fefb3 = t193;
    *(uint8_t*)0x7fff001fefb2 = t194;
    *(uint8_t*)0x7fff001fefb1 = t195;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140441f82: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142068f05: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142068f16: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419cf1b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t168;
    *(uint8_t*)0x7fff001fee36 = t169;
    *(uint8_t*)0x7fff001fee35 = t170;
    *(uint8_t*)0x7fff001fee34 = t171;
    *(uint8_t*)0x7fff001fee33 = t172;
    *(uint8_t*)0x7fff001fee32 = t173;
    *(uint8_t*)0x7fff001fee31 = t174;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419cf1c7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xa7;
    *(uint8_t*)0x7fff001fed9e = 0x92;
    *(uint8_t*)0x7fff001fed9d = 0xfc;
    *(uint8_t*)0x7fff001fed9c = 0x82;
    *(uint8_t*)0x7fff001fed9b = 0xf;
    *(uint8_t*)0x7fff001fed9a = 0xa8;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1419cf1d3: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t196;
    *(uint8_t*)0x7fff001fed86 = t197;
    *(uint8_t*)0x7fff001fed85 = t198;
    *(uint8_t*)0x7fff001fed84 = t199;
    *(uint8_t*)0x7fff001fed83 = t200;
    *(uint8_t*)0x7fff001fed82 = t201;
    *(uint8_t*)0x7fff001fed81 = t202;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x1419cf1df: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t203;
    *(uint8_t*)0x7fff001fed66 = t204;
    *(uint8_t*)0x7fff001fed65 = t205;
    *(uint8_t*)0x7fff001fed64 = t206;
    *(uint8_t*)0x7fff001fed63 = t207;
    *(uint8_t*)0x7fff001fed62 = t208;
    *(uint8_t*)0x7fff001fed61 = t209;
    *(uint64_t*)0x7fff001fed60 = v2820;

    // 0x1419cf1eb: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x1419cf1f7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2846;

    // 0x1419cf20f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x71e4833e9f64b928;

    // 0x1419cf216: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x1419cf23f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x1419cf24e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t210;
    *(uint8_t*)0x7fff001fedb6 = t211;
    *(uint8_t*)0x7fff001fedb5 = t212;
    *(uint8_t*)0x7fff001fedb4 = t213;
    *(uint8_t*)0x7fff001fedb3 = t214;
    *(uint8_t*)0x7fff001fedb2 = t215;
    *(uint8_t*)0x7fff001fedb1 = t216;
    *(uint64_t*)0x7fff001fedb0 = v2943;

    // 0x1419cf25a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2956;

    // 0x1419cf269: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t217;
    *(uint8_t*)0x7fff001fed6e = t218;
    *(uint8_t*)0x7fff001fed6d = t219;
    *(uint8_t*)0x7fff001fed6c = t220;
    *(uint8_t*)0x7fff001fed6b = t221;
    *(uint8_t*)0x7fff001fed6a = t222;
    *(uint8_t*)0x7fff001fed69 = t223;
    *(uint64_t*)0x7fff001fed68 = v2969;

    // 0x1419cf278: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2982;

    // 0x1419cf284: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t224;
    *(uint8_t*)0x7fff001fed76 = t225;
    *(uint8_t*)0x7fff001fed75 = t226;
    *(uint8_t*)0x7fff001fed74 = t227;
    *(uint8_t*)0x7fff001fed73 = t228;
    *(uint8_t*)0x7fff001fed72 = t229;
    *(uint8_t*)0x7fff001fed71 = t230;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x1419cf293: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t231;
    *(uint8_t*)0x7fff001fed7e = t232;
    *(uint8_t*)0x7fff001fed7d = t233;
    *(uint8_t*)0x7fff001fed7c = t234;
    *(uint8_t*)0x7fff001fed7b = t235;
    *(uint8_t*)0x7fff001fed7a = t236;
    *(uint8_t*)0x7fff001fed79 = t237;
    *(uint64_t*)0x7fff001fed78 = v3008;

    // 0x1419cf2a2: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t238;
    *(uint8_t*)0x7fff001fed5e = t239;
    *(uint8_t*)0x7fff001fed5d = t240;
    *(uint8_t*)0x7fff001fed5c = t241;
    *(uint8_t*)0x7fff001fed5b = t242;
    *(uint8_t*)0x7fff001fed5a = t243;
    *(uint8_t*)0x7fff001fed59 = t244;
    *(uint64_t*)0x7fff001fed58 = v3021;

    // 0x1419cf347: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3047;

    // 0x1419cf371: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3178;

    // 0x1419cf3d2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1014ada9b5404bdd;

    // 0x1419cf430: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x45;
    *(uint8_t*)0x7fff001feda6 = 0x14;
    *(uint8_t*)0x7fff001feda5 = 0x8b;
    *(uint8_t*)0x7fff001feda4 = 0xc8;
    *(uint8_t*)0x7fff001feda3 = 0x20;
    *(uint8_t*)0x7fff001feda2 = 0xa6;
    *(uint8_t*)0x7fff001feda1 = 0x4f;
    *(uint64_t*)0x7fff001feda0 = v3487;

    // 0x1419cf43f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3508;

    // 0x1419cf46a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3c2603dcbff6c7a;

    // 0x1419cf470: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3574;

    // 0x1419cf4a1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xad8a160684edaed6;

    // 0x1419cf50b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3456;

    // 0x1419cf58f: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3705;

    // 0x1419cf61d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x55;
    *(uint8_t*)0x7fff001fedc6 = 0x77;
    *(uint8_t*)0x7fff001fedc5 = 0x86;
    *(uint8_t*)0x7fff001fedc4 = 0xdd;
    *(uint8_t*)0x7fff001fedc3 = 0x4a;
    *(uint8_t*)0x7fff001fedc2 = 0x59;
    *(uint8_t*)0x7fff001fedc1 = 0x8e;
    *(uint64_t*)0x7fff001fedc0 = v2859;

    // 0x1419cf652: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4134;

    // 0x1419cf686: mov ecx, esi
    *(bytes<0>*)<sym> = t245;

    // 0x1419cf6ac: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1419cf6bb: mov ecx, esi
    *(bytes<0>*)<sym> = t246;

    // 0x1419cf6e7: mov ecx, r15d
    *(bytes<0>*)<sym> = t247;

    // 0x1419cf721: mov ecx, esi
    *(bytes<0>*)<sym> = t248;

    // 0x1419cf74d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t249;
    *(uint8_t*)0x7fff001fed8e = t250;
    *(uint8_t*)0x7fff001fed8d = t251;
    *(uint8_t*)0x7fff001fed8c = t252;
    *(uint8_t*)0x7fff001fed8b = t253;
    *(uint8_t*)0x7fff001fed8a = t254;
    *(uint8_t*)0x7fff001fed89 = t255;
    *(uint64_t*)0x7fff001fed88 = v4441;

    // 0x1419cf78c: mov ecx, esi
    *(bytes<0>*)<sym> = t256;

    // 0x1419cf7ab: mov qword ptr [rbx + rdx], rcx
    *(uint8_t*)0x7fff001fed57 = 0x45;
    *(uint8_t*)0x7fff001fed56 = 0x14;
    *(uint8_t*)0x7fff001fed55 = 0x8b;
    *(uint8_t*)0x7fff001fed54 = 0xc8;
    *(uint8_t*)0x7fff001fed53 = 0x20;
    *(uint8_t*)0x7fff001fed52 = 0xa6;
    *(uint8_t*)0x7fff001fed51 = 0x4f;
    *(uint64_t*)0x7fff001fed50 = v4540;

    // 0x1419cf7c3: cmp r15, rcx
    *(bytes<0>*)<sym> = t257;

    // 0x1419cf7ce: and ecx, eax
    *(bytes<0>*)<sym> = t258;

    // 0x1419cf7d3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t259;
    *(uint8_t*)0x7fff001fee16 = t260;
    *(uint8_t*)0x7fff001fee15 = t261;
    *(uint8_t*)0x7fff001fee14 = t262;
    *(uint8_t*)0x7fff001fee13 = t263;
    *(uint8_t*)0x7fff001fee12 = t264;
    *(uint8_t*)0x7fff001fee11 = t265;
    *(uint64_t*)0x7fff001fee10 = v4586;

    // 0x1419cf8a6: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4834;

    // 0x1419cf8cc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4875;

    // 0x1419cf90c: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v4938;

    // 0x1419cf929: cmp r15, rax
    *(bytes<0>*)<sym> = 0xea30bd647a6b6302;

    // 0x1419cf961: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5043;

    // 0x1419cfa5d: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5354;

    // 0x1419cfaad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xeb2a211013887580;

    // 0x1419cfb58: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5673;

    // 0x1419cfba4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
    *(uint64_t*)0x7fff001fee20 = v5764;

    // 0x1419cfbe6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t273;
    *(uint8_t*)0x7fff001fedde = t274;
    *(uint8_t*)0x7fff001feddd = t275;
    *(uint8_t*)0x7fff001feddc = t276;
    *(uint8_t*)0x7fff001feddb = t277;
    *(uint8_t*)0x7fff001fedda = t278;
    *(uint8_t*)0x7fff001fedd9 = t279;
    *(uint64_t*)0x7fff001fedd8 = v5820;

    // 0x1419cfc02: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5855;

    // 0x1419cfc1e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5890;

    // 0x1419cfc36: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5923;

    // 0x1419cfc92: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5714;

    // 0x1419cfcc3: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t280;
    *(uint8_t*)0x7fff001fee46 = t281;
    *(uint8_t*)0x7fff001fee45 = t282;
    *(uint8_t*)0x7fff001fee44 = t283;
    *(uint8_t*)0x7fff001fee43 = t284;
    *(uint8_t*)0x7fff001fee42 = t285;
    *(uint8_t*)0x7fff001fee41 = t286;
    *(uint64_t*)0x7fff001fee40 = v6117;

    // 0x1419cfcc6: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v6107;

    // 0x1419cfd3a: mov qword ptr [r14 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
    *(uint64_t*)0x7fff001fee70 = v6279;

    // 0x1419cfd7a: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v6347;

    // 0x1419cfe24: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6537;

    // 0x1419cfe6c: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
    *(uint64_t*)0x7fff001fefb0 = v6643;

    // 0x1419cfea5: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t308;
    *(uint8_t*)0x7fff001fefde = t309;
    *(uint8_t*)0x7fff001fefdd = t310;
    *(uint8_t*)0x7fff001fefdc = t311;
    *(uint8_t*)0x7fff001fefdb = t312;
    *(uint8_t*)0x7fff001fefda = t313;
    *(uint8_t*)0x7fff001fefd9 = t314;
    *(uint64_t*)0x7fff001fefd8 = v6698;

    // 0x1403f32a1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1403f32a6;

    // 0x1403f32ae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1403f32b2;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t315;
    *(uint8_t*)0x7fff001feff6 = t316;
    *(uint8_t*)0x7fff001feff5 = t317;
    *(uint8_t*)0x7fff001feff4 = t318;
    *(uint8_t*)0x7fff001feff3 = t319;
    *(uint8_t*)0x7fff001feff2 = t320;
    *(uint8_t*)0x7fff001feff1 = t321;
    *(uint64_t*)0x7fff001feff0 = v6907;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t322;
    *(uint8_t*)0x7fff001fefee = t323;
    *(uint8_t*)0x7fff001fefed = t324;
    *(uint8_t*)0x7fff001fefec = t325;
    *(uint8_t*)0x7fff001fefeb = t326;
    *(uint8_t*)0x7fff001fefea = t327;
    *(uint8_t*)0x7fff001fefe9 = t328;
    *(uint64_t*)0x7fff001fefe8 = v6883;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t329;
    *(uint8_t*)0x7fff001fefe6 = t330;
    *(uint8_t*)0x7fff001fefe5 = t331;
    *(uint8_t*)0x7fff001fefe4 = t332;
    *(uint8_t*)0x7fff001fefe3 = t333;
    *(uint8_t*)0x7fff001fefe2 = t334;
    *(uint8_t*)0x7fff001fefe1 = t335;
    *(uint64_t*)0x7fff001fefe0 = v6905;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6881;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t336;
    *(uint8_t*)0x7fff001fefd6 = t337;
    *(uint8_t*)0x7fff001fefd5 = t338;
    *(uint8_t*)0x7fff001fefd4 = t339;
    *(uint8_t*)0x7fff001fefd3 = t340;
    *(uint8_t*)0x7fff001fefd2 = t341;
    *(uint8_t*)0x7fff001fefd1 = t342;
    *(uint64_t*)0x7fff001fefd0 = v6891;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t343;
    *(uint8_t*)0x7fff001fefce = t344;
    *(uint8_t*)0x7fff001fefcd = t345;
    *(uint8_t*)0x7fff001fefcc = t346;
    *(uint8_t*)0x7fff001fefcb = t347;
    *(uint8_t*)0x7fff001fefca = t348;
    *(uint8_t*)0x7fff001fefc9 = t349;
    *(uint64_t*)0x7fff001fefc8 = v6923;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t350;
    *(uint8_t*)0x7fff001fefc6 = t351;
    *(uint8_t*)0x7fff001fefc5 = t352;
    *(uint8_t*)0x7fff001fefc4 = t353;
    *(uint8_t*)0x7fff001fefc3 = t354;
    *(uint8_t*)0x7fff001fefc2 = t355;
    *(uint8_t*)0x7fff001fefc1 = t356;
    *(uint64_t*)0x7fff001fefc0 = v6921;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t357;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t358;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v7140;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v7242;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t359;
    *(uint8_t*)0x7fff001fee7e = t360;
    *(uint8_t*)0x7fff001fee7d = t361;
    *(uint8_t*)0x7fff001fee7c = t362;
    *(uint8_t*)0x7fff001fee7b = t363;
    *(uint8_t*)0x7fff001fee7a = t364;
    *(uint8_t*)0x7fff001fee79 = t365;
    *(uint64_t*)0x7fff001fee78 = v7201;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7244;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v7217;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v7238;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
    *(uint64_t*)0x7fff001fee20 = v7138;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
