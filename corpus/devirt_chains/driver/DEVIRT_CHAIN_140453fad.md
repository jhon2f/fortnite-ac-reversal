# Devirtualized pseudocode — chain driver_140453fad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140453fad` |
| seed | `0xf36a2a3fa406ef8f` |
| insns_emulated | `4000` |
| expected_insns | `1092` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x163c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1014 |
| raw mem_writes | 7031 |
| stmts after lifting | 8045 |
| constant-only writes before fold | 7160 |
| constant-only writes after fold  | 7160 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 6441 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x91
   rdx = 0x7fff001ff02e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x163e
```

## CSE common sub-expressions

```
    t1 = (v3998 + v3065)
    t2 = (v4052 - v4014)
    t3 = (v4068 + v4014)
    t4 = zext<?>(v4171)
    t5 = zext<?>(v4174)
    t6 = (v4175 + v4175)
    t7 = (v4190 + v4169)
    t8 = (v4192 - v4182)
    t9 = (v4212 & v4210)
   t10 = (v4200 & v4210)
   t11 = (v4228 >> 0x21)
   t12 = (v4237 >> 0x20)
   t13 = zext<?>(v4246)
   t14 = zext<?>(v4262)
   t15 = (v4202 & v4210)
   t16 = zext<?>(v4286)
   t17 = zext<?>(v4299)
   t18 = (v4300 << 0x21)
   t19 = (v4308 | v4271)
   t20 = (v5546 ^ v5542)
   t21 = (v5548 * v5542)
   t22 = (v5559 >> 0x3c)
   t23 = (v5568 >> 0x20)
   t24 = (v5570 >> (zext<64>(extract<7:0>(v5561)) & 0x3f))
   t25 = (v5577 ^ v5555)
   t26 = (v5596 * v5542)
   t27 = (v5609 ^ v5607)
   t28 = (v5611 * v5607)
   t29 = (v5622 >> 0x3c)
   t30 = (v5631 >> 0x20)
   t31 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t32 = (v5640 ^ v5618)
   t33 = (v5647 * v5607)
   t34 = (v5654 ^ v5603)
   t35 = (v5756 ^ v5754)
   t36 = (v5758 * v5754)
   t37 = (v5769 >> 0x3c)
   t38 = (v5778 >> 0x20)
   t39 = (v5780 >> (zext<64>(extract<7:0>(v5771)) & 0x3f))
   t40 = (v5787 ^ v5765)
   t41 = (v5794 * v5754)
   t42 = (v5801 ^ v5603)
   t43 = concat(0xb2110530db9041, ((v5820 == 1) ? 0x1 : 0x0))
   t44 = (v5830 ^ v5828)
   t45 = (v5832 * v5828)
   t46 = (v5843 >> 0x3c)
   t47 = (v5852 >> 0x20)
   t48 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
   t49 = (v5861 ^ v5839)
   t50 = (v5868 * v5828)
   t51 = (v5875 ^ v5603)
   t52 = concat(0x0, ((v5894 == 1) ? 0x1 : 0x0))
   t53 = (v5904 ^ v5902)
   t54 = (v5906 * v5902)
   t55 = (v5917 >> 0x3c)
   t56 = (v5926 >> 0x20)
   t57 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
   t58 = (v5935 ^ v5913)
   t59 = (v5959 * v5902)
   t60 = (v5966 ^ v5603)
   t61 = (v5970 - v5690)
   t62 = (v6035 + v5985)
   t63 = zext<?>(v6264)
   t64 = concat(extract<63:8>(v6265), (((v5820 == 1) ? 0x1 : 0x0) & ((v5748 == 1) ? 0x1 : 0x0)))
   t65 = concat(extract<63:8>(v6265), ((((v5820 == 1) ? 0x1 : 0x0) & ((v5748 == 1) ? 0x1 : 0x0)) & ((v5894 == 1) ? 0x1 : 0x0)))
   t66 = zext<?>(v6282)
   t67 = (v6589 - v6580)
   t68 = (v6591 - v6670)
   t69 = (v6686 * v6587)
   t70 = (v6692 - v6607)
   t71 = (v6688 - v6607)
   t72 = (v6694 - v6666)
   t73 = (v6702 - v6666)
   t74 = (v6848 - v6850)
   t75 = (v6870 - v6850)
   t76 = (v6895 + v6887)
   t77 = (v6913 + v6923)
   t78 = (v6905 - v6923)
   t79 = (v7045 - v7043)
   t80 = (v7077 + v7043)
   t81 = (v7102 - v7104)
   t82 = -(v7104)
   t83 = (v7142 + v7104)
   t84 = (v7116 - v7142)
   t85 = (v7106 - v7142)
   t86 = (v7318 - v7311)
   t87 = (v7383 - v7391)
   t88 = (v7475 - v3846)
   t89 = (v7477 + v7485)
   t90 = (v7506 - v7502)
   t91 = (v7487 - v7502)
   t92 = (v7502 + v3890)
   t93 = (v7599 - v7590)
   t94 = (v7609 + v7601)
   t95 = (v7625 + v7619)
   t96 = (v7652 * v7654)
   t97 = (v7654 - v7660)
   t98 = (v7656 - v7660)
   t99 = (v7660 + v7670)
  t100 = (v7674 - v7670)
  t101 = concat(extract<63:8>(v7702), ((v5820 == 1) ? 0x1 : 0x0))
  t102 = concat(extract<63:8>(v7702), (((v5820 == 1) ? 0x1 : 0x0) & ((v5894 == 1) ? 0x1 : 0x0)))
  t103 = concat(extract<63:8>(v7702), ((((v5820 == 1) ? 0x1 : 0x0) & ((v5894 == 1) ? 0x1 : 0x0)) & ((v5748 == 1) ? 0x1 : 0x0)))
  t104 = zext<?>(v7763)
  t105 = zext<?>(v7789)
  t106 = (v7986 - v8042)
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
  t191 = extract<63:56>(v2818)
  t192 = extract<55:48>(v2818)
  t193 = extract<47:40>(v2818)
  t194 = extract<39:32>(v2818)
  t195 = extract<31:24>(v2818)
  t196 = extract<23:16>(v2818)
  t197 = extract<15:8>(v2818)
  t198 = extract<63:56>(v2974)
  t199 = extract<55:48>(v2974)
  t200 = extract<47:40>(v2974)
  t201 = extract<39:32>(v2974)
  t202 = extract<31:24>(v2974)
  t203 = extract<23:16>(v2974)
  t204 = extract<15:8>(v2974)
  t205 = extract<63:56>(v3000)
  t206 = extract<55:48>(v3000)
  t207 = extract<47:40>(v3000)
  t208 = extract<39:32>(v3000)
  t209 = extract<31:24>(v3000)
  t210 = extract<23:16>(v3000)
  t211 = extract<15:8>(v3000)
  t212 = extract<63:56>(v3013)
  t213 = extract<55:48>(v3013)
  t214 = extract<47:40>(v3013)
  t215 = extract<39:32>(v3013)
  t216 = extract<31:24>(v3013)
  t217 = extract<23:16>(v3013)
  t218 = extract<15:8>(v3013)
  t219 = extract<63:56>(v3039)
  t220 = extract<55:48>(v3039)
  t221 = extract<47:40>(v3039)
  t222 = extract<39:32>(v3039)
  t223 = extract<31:24>(v3039)
  t224 = extract<23:16>(v3039)
  t225 = extract<15:8>(v3039)
  t226 = extract<63:56>(v3065)
  t227 = extract<55:48>(v3065)
  t228 = extract<47:40>(v3065)
  t229 = extract<39:32>(v3065)
  t230 = extract<31:24>(v3065)
  t231 = extract<23:16>(v3065)
  t232 = extract<15:8>(v3065)
  t233 = extract<63:56>(v3078)
  t234 = extract<55:48>(v3078)
  t235 = extract<47:40>(v3078)
  t236 = extract<39:32>(v3078)
  t237 = extract<31:24>(v3078)
  t238 = extract<23:16>(v3078)
  t239 = extract<15:8>(v3078)
  t240 = extract<63:56>(v3091)
  t241 = extract<55:48>(v3091)
  t242 = extract<47:40>(v3091)
  t243 = extract<39:32>(v3091)
  t244 = extract<31:24>(v3091)
  t245 = extract<23:16>(v3091)
  t246 = extract<15:8>(v3091)
  t247 = extract<63:56>(v3104)
  t248 = extract<55:48>(v3104)
  t249 = extract<47:40>(v3104)
  t250 = extract<39:32>(v3104)
  t251 = extract<31:24>(v3104)
  t252 = extract<23:16>(v3104)
  t253 = extract<15:8>(v3104)
  t254 = extract<63:56>(v3117)
  t255 = extract<55:48>(v3117)
  t256 = extract<47:40>(v3117)
  t257 = extract<39:32>(v3117)
  t258 = extract<31:24>(v3117)
  t259 = extract<23:16>(v3117)
  t260 = extract<15:8>(v3117)
  t261 = extract<63:56>(v3156)
  t262 = extract<55:48>(v3156)
  t263 = extract<47:40>(v3156)
  t264 = extract<39:32>(v3156)
  t265 = extract<31:24>(v3156)
  t266 = extract<23:16>(v3156)
  t267 = extract<15:8>(v3156)
  t268 = extract<63:56>(v3543)
  t269 = extract<55:48>(v3543)
  t270 = extract<47:40>(v3543)
  t271 = extract<39:32>(v3543)
  t272 = extract<31:24>(v3543)
  t273 = extract<23:16>(v3543)
  t274 = extract<15:8>(v3543)
  t275 = extract<63:56>(v3607)
  t276 = extract<55:48>(v3607)
  t277 = extract<47:40>(v3607)
  t278 = extract<39:32>(v3607)
  t279 = extract<31:24>(v3607)
  t280 = extract<23:16>(v3607)
  t281 = extract<15:8>(v3607)
  t282 = extract<31:0>(v4169)
  t283 = (v4171 & 0xc024c3bc)
  t284 = (extract<31:0>(v4239) & 0x5ccd2497)
  t285 = (v4221 - v4214)
  t286 = (extract<31:0>(v4230) + zext<?>(v4256))
  t287 = (v4221 - v4271)
  t288 = (v4262 - (v4246 + zext<?>(v4280)))
  t289 = (v4286 + 0x2e66924b)
  t290 = extract<63:56>(v4315)
  t291 = extract<55:48>(v4315)
  t292 = extract<47:40>(v4315)
  t293 = extract<39:32>(v4315)
  t294 = extract<31:24>(v4315)
  t295 = extract<23:16>(v4315)
  t296 = extract<15:8>(v4315)
  t297 = (v5733 - v5740)
  t298 = ((v5748 == 1) ? 0x1 : 0x0)
  t299 = (v5805 - v5812)
  t300 = ((v5820 == 1) ? 0x1 : 0x0)
  t301 = (v5879 - v5886)
  t302 = ((v5894 == 1) ? 0x1 : 0x0)
  t303 = extract<63:56>(v5944)
  t304 = extract<55:48>(v5944)
  t305 = extract<47:40>(v5944)
  t306 = extract<39:32>(v5944)
  t307 = extract<31:24>(v5944)
  t308 = extract<23:16>(v5944)
  t309 = extract<15:8>(v5944)
  t310 = extract<31:0>(v5822)
  t311 = ((((v5820 == 1) ? 0x1 : 0x0) & ((v5748 == 1) ? 0x1 : 0x0)) & ((v5894 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v6281)
  t313 = extract<63:56>(v6990)
  t314 = extract<55:48>(v6990)
  t315 = extract<47:40>(v6990)
  t316 = extract<39:32>(v6990)
  t317 = extract<31:24>(v6990)
  t318 = extract<23:16>(v6990)
  t319 = extract<15:8>(v6990)
  t320 = extract<63:56>(v7081)
  t321 = extract<55:48>(v7081)
  t322 = extract<47:40>(v7081)
  t323 = extract<39:32>(v7081)
  t324 = extract<31:24>(v7081)
  t325 = extract<23:16>(v7081)
  t326 = extract<15:8>(v7081)
  t327 = extract<63:56>(v7192)
  t328 = extract<55:48>(v7192)
  t329 = extract<47:40>(v7192)
  t330 = extract<39:32>(v7192)
  t331 = extract<31:24>(v7192)
  t332 = extract<23:16>(v7192)
  t333 = extract<15:8>(v7192)
  t334 = extract<63:56>(v7569)
  t335 = extract<55:48>(v7569)
  t336 = extract<47:40>(v7569)
  t337 = extract<39:32>(v7569)
  t338 = extract<31:24>(v7569)
  t339 = extract<23:16>(v7569)
  t340 = extract<15:8>(v7569)
  t341 = extract<63:56>(v7633)
  t342 = extract<55:48>(v7633)
  t343 = extract<47:40>(v7633)
  t344 = extract<39:32>(v7633)
  t345 = extract<31:24>(v7633)
  t346 = extract<23:16>(v7633)
  t347 = extract<15:8>(v7633)
  t348 = extract<63:56>(v7702)
  t349 = extract<55:48>(v7702)
  t350 = extract<47:40>(v7702)
  t351 = extract<39:32>(v7702)
  t352 = extract<31:24>(v7702)
  t353 = extract<23:16>(v7702)
  t354 = extract<15:8>(v7702)
  t355 = extract<31:0>(v7756)
  t356 = ((((v5820 == 1) ? 0x1 : 0x0) & ((v5894 == 1) ? 0x1 : 0x0)) & ((v5748 == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v7788)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14214f294: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410c482d: mov rbp, rsp
    rbp = v2783;

    // 0x1410c4837: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410c4842: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410c484b: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1410c4872: mov r13, rcx
    r13 = v2859;

    // 0x1410c4875: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1410c4887: mov rdx, rcx
    rdx = v2867;

    // 0x1410c489a: imul rsi, r13
    rsi = v2887;

    // 0x1410c48c2: mov rdx, r15
    rdx = v2937;

    // 0x1410c48d7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410c48ef: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1410c48fb: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1410c490a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1410c4919: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1410c4928: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1410c4934: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1410c4940: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1410c494f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1410c495b: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1410c496a: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1410c4997: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1410c49c1: mov r9, rcx
    r9 = v2867;

    // 0x1410c49d4: imul r10, r13
    r10 = v3203;

    // 0x1410c49f9: mov r9, rcx
    r9 = v2867;

    // 0x1410c4a0c: imul r10, r13
    r10 = v3265;

    // 0x1410c4a31: mov r9, rcx
    r9 = v2867;

    // 0x1410c4a44: imul r10, r13
    r10 = v3327;

    // 0x1410c4a69: mov r9, rcx
    r9 = v2867;

    // 0x1410c4a7c: imul r10, r13
    r10 = v3389;

    // 0x1410c4aa1: mov r9, rcx
    r9 = v2867;

    // 0x1410c4ab4: imul r10, r13
    r10 = v3451;

    // 0x1410c4ad9: mov r9, rcx
    r9 = v2867;

    // 0x1410c4aec: imul r10, r13
    r10 = v3513;

    // 0x1410c4b00: mov rax, qword ptr [rbp - 0x20]
    rax = v3091;

    // 0x1410c4b15: mov r8, rcx
    r8 = v2867;

    // 0x1410c4b28: imul r9, r13
    r9 = v3577;

    // 0x1410c4b3c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3104;

    // 0x1410c4b61: mov rdx, rax
    rdx = v3631;

    // 0x1410c4b99: imul rdi, r13
    rdi = v3689;

    // 0x1410c4bb5: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3026;

    // 0x1410c4bc6: mov r8, r10
    r8 = v3730;

    // 0x1410c4bd9: imul r9, r13
    r9 = v3750;

    // 0x1410c4bfe: mov r8, r10
    r8 = v3730;

    // 0x1410c4c11: imul r9, r13
    r9 = v3812;

    // 0x1410c4c2b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2917;

    // 0x1410c4c3d: imul r15, r13
    r15 = v3865;

    // 0x1410c4c68: mov rsi, r10
    rsi = v3730;

    // 0x1410c4c7b: imul r8, r13
    r8 = v3949;

    // 0x1410c4c9f: mov r9, r8
    r9 = v3988;

    // 0x1410c4ca5: add r9, qword ptr [rbp - 0x28]
    r9 = t1;

    // 0x1410c4ca9: imul r9, r13
    r9 = v4006;

    // 0x1410c4cd7: sub r8, r9
    r8 = t2;

    // 0x1410c4cdd: add rsi, r9
    rsi = t3;

    // 0x1410c4ce4: mov rdx, rax
    rdx = v4035;

    // 0x1410c4ce7: add rsi, r8
    rsi = v4076;

    // 0x1410c4d07: imul rdi, r13
    rdi = v4117;

    // 0x1410c4d0b: mov rcx, r13
    rcx = v2861;

    // 0x1410c4d1f: mov r10, qword ptr [rbp - 0x50]
    r10 = v2818;

    // 0x1410c4d23: mov edi, r10d
    rdi = t4;

    // 0x1410c4d26: and edi, 0xc024c3bc
    rdi = t5;

    // 0x1410c4d2c: add rdi, rdi
    rdi = t6;

    // 0x1410c4d39: add rax, r10
    rax = t7;

    // 0x1410c4d3c: mov r8, rax
    r8 = v4192;

    // 0x1410c4d3f: sub rax, rdi
    rax = t8;

    // 0x1410c4d4c: mov rdi, r10
    rdi = v4169;

    // 0x1410c4d4f: and rdi, r13
    rdi = t9;

    // 0x1410c4d52: and r8, r13
    r8 = t10;

    // 0x1410c4d55: mov r15, r10
    r15 = v4169;

    // 0x1410c4d58: shr r15, 0x21
    r15 = t11;

    // 0x1410c4d5c: mov r9, r10
    r9 = v4169;

    // 0x1410c4d5f: shr r9, 0x20
    r9 = t12;

    // 0x1410c4d63: and r9d, 0x5ccd2497
    r9 = t13;

    // 0x1410c4d6d: adc r15d, 0
    r15 = t14;

    // 0x1410c4d71: and rax, r13
    rax = t15;

    // 0x1410c4d77: sbb r15d, r9d
    r15 = t16;

    // 0x1410c4d88: add r15d, 0x2e66924b
    r15 = t17;

    // 0x1410c4d8f: shl r15, 0x21
    r15 = t18;

    // 0x1410c4d93: or r15, rax
    r15 = t19;

    // 0x1410c4dcb: mov r8, rcx
    r8 = v4129;

    // 0x1410c4dce: imul rdi, rcx
    rdi = v4372;

    // 0x1410c4dd5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2867;

    // 0x1410c4ddc: mov r9, rdi
    r9 = v4386;

    // 0x1410c4df0: mov r12, rdx
    r12 = v4088;

    // 0x1410c4e06: mov rdi, rsi
    rdi = v4439;

    // 0x1410c4e1d: sub rcx, rax
    rcx = v4463;

    // 0x1410c4e2d: mov rcx, r9
    rcx = v4404;

    // 0x1410c4e33: add rcx, rax
    rcx = v4491;

    // 0x1410c4e3a: mov rdx, rdi
    rdx = v4441;

    // 0x1410c4e44: add rcx, rsi
    rcx = v4499;

    // 0x1410c4e5c: mov rsi, r13
    rsi = v4297;

    // 0x1410c4e7f: imul rdi, r8
    rdi = v4566;

    // 0x1410c4e83: mov r11, r8
    r11 = v4380;

    // 0x1410c4eaa: add rcx, rax
    rcx = v4633;

    // 0x1410c4ebb: mov rsi, r13
    rsi = v4297;

    // 0x1410c4ebe: xor rsi, rax
    rsi = v4656;

    // 0x1410c4ec5: mov rcx, rsi
    rcx = v4667;

    // 0x1410c4ecc: mov rdi, rsi
    rdi = v4667;

    // 0x1410c4ee3: mov r9, r13
    r9 = v4297;

    // 0x1410c4ee6: xor r9, r8
    r9 = v4703;

    // 0x1410c4eed: mov rcx, r9
    rcx = v4714;

    // 0x1410c4ef4: mov rsi, r9
    rsi = v4714;

    // 0x1410c4f16: mov r9, r13
    r9 = v4297;

    // 0x1410c4f19: xor r9, r8
    r9 = v4765;

    // 0x1410c4f20: mov rcx, r9
    rcx = v4776;

    // 0x1410c4f27: mov r10, r9
    r10 = v4776;

    // 0x1410c4f67: mov r8, r13
    r8 = v4297;

    // 0x1410c4f6a: xor r8, rdi
    r8 = v4849;

    // 0x1410c4f71: mov rcx, r8
    rcx = v4860;

    // 0x1410c4f78: mov r9, r8
    r9 = v4860;

    // 0x1410c4faf: mov r8, r13
    r8 = v4297;

    // 0x1410c4fb2: xor r8, rdi
    r8 = v4935;

    // 0x1410c4fb9: mov rcx, r8
    rcx = v4946;

    // 0x1410c4fc0: mov r9, r8
    r9 = v4946;

    // 0x1410c4ffd: mov r14, r13
    r14 = v4297;

    // 0x1410c5000: mov rdi, r13
    rdi = v4297;

    // 0x1410c5003: xor rdi, rsi
    rdi = v5030;

    // 0x1410c500a: mov rcx, rdi
    rcx = v5043;

    // 0x1410c5011: mov r8, rdi
    r8 = v5043;

    // 0x1410c5028: mov r10, r13
    r10 = v4297;

    // 0x1410c502b: xor r10, r9
    r10 = v5079;

    // 0x1410c5032: mov rcx, r10
    rcx = v5090;

    // 0x1410c5039: mov rdi, r10
    rdi = v5090;

    // 0x1410c505c: mov r13, qword ptr [rbp - 0x48]
    r13 = v2831;

    // 0x1410c507e: sub rsi, rax
    rsi = v5191;

    // 0x1410c5081: imul rsi, rcx
    rsi = v5193;

    // 0x1410c50a7: mov r9, r14
    r9 = v5032;

    // 0x1410c50aa: xor r9, r8
    r9 = v5238;

    // 0x1410c50b1: mov rcx, r9
    rcx = v5249;

    // 0x1410c50b8: mov r10, r9
    r10 = v5249;

    // 0x1410c50eb: mov r9, r14
    r9 = v5032;

    // 0x1410c50f5: xor r9, r8
    r9 = v5312;

    // 0x1410c50fc: mov rcx, r9
    rcx = v5334;

    // 0x1410c5103: mov r10, r9
    r10 = v5334;

    // 0x1410c510a: shr r10, cl
    r10 = v5349;

    // 0x1410c5142: mov r9, r14
    r9 = v5032;

    // 0x1410c5145: xor r9, r8
    r9 = v5423;

    // 0x1410c514c: mov rcx, r9
    rcx = v5434;

    // 0x1410c5153: mov r10, r9
    r10 = v5434;

    // 0x1410c515a: shr r10, cl
    r10 = v5449;

    // 0x1410c516e: add rsi, rax
    rsi = v5201;

    // 0x1410c5171: mov rax, r10
    rax = v5474;

    // 0x1410c518a: mov rdx, rax
    rdx = v5522;

    // 0x1410c519b: mov r10, qword ptr [rbp - 0x50]
    r10 = v2818;

    // 0x1410c519f: mov r8, r10
    r8 = v5544;

    // 0x1410c51a2: xor r8, rdi
    r8 = t20;

    // 0x1410c51a5: imul r8, rdi
    r8 = t21;

    // 0x1410c51a9: mov rcx, r8
    rcx = v5555;

    // 0x1410c51ac: shr rcx, 0x3c
    rcx = t22;

    // 0x1410c51b0: mov rax, r8
    rax = v5555;

    // 0x1410c51b3: shr rax, 0x20
    rax = t23;

    // 0x1410c51b7: shr rax, cl
    rax = t24;

    // 0x1410c51be: add r9, rsi
    r9 = v5492;

    // 0x1410c51c1: xor rax, r8
    rax = t25;

    // 0x1410c51c4: imul rax, rdi
    rax = t26;

    // 0x1410c51d2: mov rdi, r10
    rdi = v5544;

    // 0x1410c51d5: xor rdi, rsi
    rdi = t27;

    // 0x1410c51d8: imul rdi, rsi
    rdi = t28;

    // 0x1410c51dc: mov rcx, rdi
    rcx = v5618;

    // 0x1410c51df: shr rcx, 0x3c
    rcx = t29;

    // 0x1410c51e3: mov r8, rdi
    r8 = v5618;

    // 0x1410c51e6: shr r8, 0x20
    r8 = t30;

    // 0x1410c51ea: shr r8, cl
    r8 = t31;

    // 0x1410c51ed: xor r8, rdi
    r8 = t32;

    // 0x1410c51f0: imul r8, rsi
    r8 = t33;

    // 0x1410c51f4: mov r15, r12
    r15 = v4420;

    // 0x1410c5211: mov r11, r9
    r11 = v5588;

    // 0x1410c5223: mov r9, rdx
    r9 = v5716;

    // 0x1410c522a: xor r8, rax
    r8 = t34;

    // 0x1410c5248: mov rdi, r10
    rdi = v5544;

    // 0x1410c524b: xor rdi, rsi
    rdi = t35;

    // 0x1410c524e: imul rdi, rsi
    rdi = t36;

    // 0x1410c5252: mov rcx, rdi
    rcx = v5765;

    // 0x1410c5255: shr rcx, 0x3c
    rcx = t37;

    // 0x1410c5259: mov r8, rdi
    r8 = v5765;

    // 0x1410c525c: shr r8, 0x20
    r8 = t38;

    // 0x1410c5260: shr r8, cl
    r8 = t39;

    // 0x1410c5263: xor r8, rdi
    r8 = t40;

    // 0x1410c5266: imul r8, rsi
    r8 = t41;

    // 0x1410c526a: xor r8, rax
    r8 = t42;

    // 0x1410c527a: sete r13b
    r13 = t43;

    // 0x1410c528c: mov rdi, r10
    rdi = v5544;

    // 0x1410c528f: xor rdi, rsi
    rdi = t44;

    // 0x1410c5292: imul rdi, rsi
    rdi = t45;

    // 0x1410c5296: mov rcx, rdi
    rcx = v5839;

    // 0x1410c5299: shr rcx, 0x3c
    rcx = t46;

    // 0x1410c529d: mov r8, rdi
    r8 = v5839;

    // 0x1410c52a0: shr r8, 0x20
    r8 = t47;

    // 0x1410c52a4: shr r8, cl
    r8 = t48;

    // 0x1410c52a7: xor r8, rdi
    r8 = t49;

    // 0x1410c52aa: imul r8, rsi
    r8 = t50;

    // 0x1410c52ae: xor r8, rax
    r8 = t51;

    // 0x1410c52be: sete bl
    rbx = t52;

    // 0x1410c52ce: mov r8, r10
    r8 = v5544;

    // 0x1410c52d1: xor r8, rsi
    r8 = t53;

    // 0x1410c52d4: imul r8, rsi
    r8 = t54;

    // 0x1410c52d8: mov rcx, r8
    rcx = v5913;

    // 0x1410c52db: shr rcx, 0x3c
    rcx = t55;

    // 0x1410c52df: mov rdi, r8
    rdi = v5913;

    // 0x1410c52e2: shr rdi, 0x20
    rdi = t56;

    // 0x1410c52e6: shr rdi, cl
    rdi = t57;

    // 0x1410c52f3: mov r10, qword ptr [rbp - 0x28]
    r10 = v4315;

    // 0x1410c52f7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4150;

    // 0x1410c52ff: xor rdi, r8
    rdi = t58;

    // 0x1410c5302: imul rdi, rsi
    rdi = t59;

    // 0x1410c5306: xor rdi, rax
    rdi = t60;

    // 0x1410c5309: sub rdi, r11
    rdi = t61;

    // 0x1410c530c: sub rdi, r9
    rdi = v5977;

    // 0x1410c5319: mov r12, qword ptr [rbp - 0x68]
    r12 = v3052;

    // 0x1410c531d: mov rdx, r12
    rdx = v5995;

    // 0x1410c5320: xor rdx, rax
    rdx = v5993;

    // 0x1410c5327: mov rcx, rdx
    rcx = v6006;

    // 0x1410c532e: mov rsi, rdx
    rsi = v6006;

    // 0x1410c5342: add r14, rdi
    r14 = t62;

    // 0x1410c5356: mov rdx, r12
    rdx = v5995;

    // 0x1410c5359: xor rdx, rax
    rdx = v6056;

    // 0x1410c5360: mov rcx, rdx
    rcx = v6067;

    // 0x1410c5367: mov rdi, rdx
    rdi = v6067;

    // 0x1410c5392: mov r10, r12
    r10 = v5995;

    // 0x1410c5395: xor r10, rdi
    r10 = v6123;

    // 0x1410c539c: mov rcx, r10
    rcx = v6134;

    // 0x1410c53a3: mov rdx, r10
    rdx = v6134;

    // 0x1410c53c1: mov r10, r12
    r10 = v5995;

    // 0x1410c53c4: xor r10, rdi
    r10 = v6181;

    // 0x1410c53cb: mov rcx, r10
    rcx = v6192;

    // 0x1410c53d2: mov r11, r10
    r11 = v6192;

    // 0x1410c5403: mov eax, r13d
    rax = t63;

    // 0x1410c5406: and al, byte ptr [rbp - 1]
    rax = t64;

    // 0x1410c5409: and al, bl
    rax = t65;

    // 0x1410c540b: movzx eax, al
    rax = t66;

    // 0x1410c5419: mov r9, qword ptr [rbp - 0x98]
    r9 = v4441;

    // 0x1410c5427: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5716;

    // 0x1410c542f: mov r8, qword ptr [rbp - 0x30]
    r8 = v5588;

    // 0x1410c5433: add rdx, r8
    rdx = v6322;

    // 0x1410c5466: mov r10, r12
    r10 = v5995;

    // 0x1410c5469: xor r10, r13
    r10 = v6375;

    // 0x1410c5470: mov rcx, r10
    rcx = v6386;

    // 0x1410c5477: mov rax, r10
    rax = v6386;

    // 0x1410c548b: mov r12, qword ptr [rbp - 0x40]
    r12 = v4637;

    // 0x1410c548f: mov r15, qword ptr [rbp - 0x38]
    r15 = v4524;

    // 0x1410c54ab: sub rax, rbx
    rax = v6461;

    // 0x1410c54ae: sub rax, r14
    rax = v6469;

    // 0x1410c54b1: sub rax, rdi
    rax = v6477;

    // 0x1410c54c8: add rdx, rdi
    rdx = v6503;

    // 0x1410c54df: add rax, rsi
    rax = v6521;

    // 0x1410c54e6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2831;

    // 0x1410c54f2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4039;

    // 0x1410c54fc: mov r9, qword ptr [rbp - 0x50]
    r9 = v2818;

    // 0x1410c5500: mov rax, r9
    rax = v6587;

    // 0x1410c5503: sub rax, rdx
    rax = t67;

    // 0x1410c5506: mov r10, qword ptr [rbp - 0x20]
    r10 = v5136;

    // 0x1410c550a: mov rsi, r10
    rsi = v6599;

    // 0x1410c5511: add rdx, rsi
    rdx = v6580;

    // 0x1410c5531: mov r12, qword ptr [rbp - 0x18]
    r12 = v5522;

    // 0x1410c5535: mov rdi, r12
    rdi = v6642;

    // 0x1410c5538: mov r13, qword ptr [rbp - 0x90]
    r13 = v5173;

    // 0x1410c553f: or rdi, r13
    rdi = v6646;

    // 0x1410c5546: imul rcx, rdi
    rcx = v6634;

    // 0x1410c554a: add rsi, rcx
    rsi = v6666;

    // 0x1410c554d: sub rax, rsi
    rax = t68;

    // 0x1410c555a: imul rsi, r9
    rsi = t69;

    // 0x1410c555e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3117;

    // 0x1410c5565: sub r8, rdx
    r8 = t70;

    // 0x1410c5568: sub rsi, rdx
    rsi = t71;

    // 0x1410c556e: sub r8, rcx
    r8 = t72;

    // 0x1410c5571: sub rsi, rcx
    rsi = t73;

    // 0x1410c5574: mov r14, qword ptr [rbp - 0x10]
    r14 = v6285;

    // 0x1410c5578: mov rcx, r14
    rcx = v6734;

    // 0x1410c557b: mov r15, qword ptr [rbp - 0x60]
    r15 = v5703;

    // 0x1410c557f: or rcx, r15
    rcx = v6738;

    // 0x1410c558a: add rdx, rax
    rdx = v6710;

    // 0x1410c558d: sub r8, rax
    r8 = v6718;

    // 0x1410c5590: sub rsi, rax
    rsi = v6726;

    // 0x1410c5593: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6342;

    // 0x1410c559e: add rdx, r8
    rdx = v6762;

    // 0x1410c55a1: sub rsi, r8
    rsi = v6778;

    // 0x1410c55a4: mov r9, r11
    r9 = v6529;

    // 0x1410c55ab: add rsi, rdx
    rsi = v6792;

    // 0x1410c55ae: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x1410c55b5: mov rax, qword ptr [rbp - 0x40]
    rax = v6540;

    // 0x1410c55c0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2974;

    // 0x1410c55c7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4315;

    // 0x1410c55cb: sub rcx, rsi
    rcx = t74;

    // 0x1410c55ce: mov r8, r10
    r8 = v6599;

    // 0x1410c55d1: mov rax, r10
    rax = v6599;

    // 0x1410c55e5: sub rdx, rsi
    rdx = t75;

    // 0x1410c55e8: mov r10, rsi
    r10 = v6850;

    // 0x1410c55eb: sub rdx, rax
    rdx = v6877;

    // 0x1410c55f8: add rsi, rdx
    rsi = t76;

    // 0x1410c55fb: sub rcx, rax
    rcx = v6852;

    // 0x1410c55fe: add rax, r10
    rax = v6885;

    // 0x1410c5601: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6648;

    // 0x1410c5605: imul rsi, rbx
    rsi = v6897;

    // 0x1410c5609: add rax, rsi
    rax = t77;

    // 0x1410c560c: sub rcx, rsi
    rcx = t78;

    // 0x1410c560f: or r15, rdi
    r15 = v6786;

    // 0x1410c5612: mov rdx, r12
    rdx = v6642;

    // 0x1410c5615: mov rsi, r14
    rsi = v6734;

    // 0x1410c5618: or rdx, r14
    rdx = v6734;

    // 0x1410c561b: or rsi, r11
    rsi = v6529;

    // 0x1410c561e: or rsi, r15
    rsi = v6943;

    // 0x1410c5629: add rcx, rax
    rcx = v6927;

    // 0x1410c562c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x1410c5637: or r8, r13
    r8 = v6646;

    // 0x1410c563a: or r15, r8
    r15 = v7011;

    // 0x1410c563d: or r15, rdx
    r15 = v7018;

    // 0x1410c5644: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3156;

    // 0x1410c564b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3000;

    // 0x1410c5652: sub rdx, rcx
    rdx = t79;

    // 0x1410c5655: mov r11, r15
    r11 = v7025;

    // 0x1410c5658: or r11, r9
    r11 = v7055;

    // 0x1410c565b: mov rdi, r9
    rdi = v6808;

    // 0x1410c5662: imul rdx, r11
    rdx = v7047;

    // 0x1410c5666: add rdx, rcx
    rdx = t80;

    // 0x1410c566d: mov r13, rax
    r13 = v6998;

    // 0x1410c5670: mov r10, qword ptr [rbp - 0x100]
    r10 = v3013;

    // 0x1410c5677: mov rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x1410c567b: sub r10, rax
    r10 = t81;

    // 0x1410c5681: sub rdx, rax
    rdx = t82;

    // 0x1410c5684: mov rsi, r8
    rsi = v7011;

    // 0x1410c5687: mov r15, qword ptr [rbp - 0x30]
    r15 = v6740;

    // 0x1410c568b: or rsi, r15
    rsi = v7124;

    // 0x1410c568e: or rsi, r12
    rsi = v7128;

    // 0x1410c5691: imul rsi, r10
    rsi = v7106;

    // 0x1410c5695: lea r9, [rsi + rax]
    r9 = t83;

    // 0x1410c5699: sub rdx, rsi
    rdx = t84;

    // 0x1410c569c: sub r10, rsi
    r10 = t85;

    // 0x1410c569f: mov rsi, r10
    rsi = v7156;

    // 0x1410c56a2: mov r14, qword ptr [rbp - 0x88]
    r14 = v6342;

    // 0x1410c56ad: add r9, rdx
    r9 = v7146;

    // 0x1410c56b0: sub rsi, rdx
    rsi = v7164;

    // 0x1410c56b7: add rsi, r9
    rsi = v7172;

    // 0x1410c56c1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4039;

    // 0x1410c56c8: mov rsi, rdx
    rsi = v7211;

    // 0x1410c56df: mov rdi, rdx
    rdi = v7211;

    // 0x1410c56f9: mov rsi, rdi
    rsi = v7235;

    // 0x1410c570f: mov r9, qword ptr [rbp - 0x138]
    r9 = v3039;

    // 0x1410c5716: sub r9, rdx
    r9 = t86;

    // 0x1410c5719: mov rsi, r9
    rsi = v7320;

    // 0x1410c571c: mov r12, r9
    r12 = v7320;

    // 0x1410c572e: mov rax, qword ptr [rbp - 0x48]
    rax = v2831;

    // 0x1410c5738: sub r9, rsi
    r9 = v7347;

    // 0x1410c5748: add rdx, rsi
    rdx = v7311;

    // 0x1410c574b: mov r9, r12
    r9 = v7330;

    // 0x1410c574e: sub r9, rsi
    r9 = v7381;

    // 0x1410c5751: imul r10, rbx
    r10 = v7365;

    // 0x1410c5758: sub r9, r10
    r9 = t87;

    // 0x1410c5760: add r9, rdx
    r9 = v7395;

    // 0x1410c576a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3631;

    // 0x1410c5778: add rdx, qword ptr [rbp - 0x68]
    rdx = v7436;

    // 0x1410c577c: imul rdx, r11
    rdx = v7444;

    // 0x1410c578e: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3078;

    // 0x1410c5795: sub rdi, qword ptr [rbp - 0x70]
    rdi = t88;

    // 0x1410c57a3: add rdi, rdx
    rdi = t89;

    // 0x1410c57a6: or r8, qword ptr [rbp - 0x18]
    r8 = v7011;

    // 0x1410c57aa: imul r8, rdi
    r8 = v7487;

    // 0x1410c57ae: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2955;

    // 0x1410c57b5: sub rsi, r8
    rsi = t90;

    // 0x1410c57bc: mov r15, qword ptr [rbp - 0x58]
    r15 = v6808;

    // 0x1410c57c0: mov rdx, r15
    rdx = v7520;

    // 0x1410c57c3: mov rbx, r14
    rbx = v7166;

    // 0x1410c57c6: or rdx, r14
    rdx = v7166;

    // 0x1410c57c9: sub rdi, r8
    rdi = t91;

    // 0x1410c57cc: sub rdi, rsi
    rdi = v7533;

    // 0x1410c57d3: add r8, qword ptr [rbp - 0x108]
    r8 = t92;

    // 0x1410c57da: add r8, rsi
    r8 = v7553;

    // 0x1410c57dd: add r8, rdi
    r8 = v7561;

    // 0x1410c57f4: mov r14, rax
    r14 = v7338;

    // 0x1410c57f7: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3104;

    // 0x1410c57fe: sub rdi, rdx
    rdi = t93;

    // 0x1410c580b: add rsi, rdi
    rsi = t94;

    // 0x1410c580e: imul rsi, r11
    rsi = v7611;

    // 0x1410c581f: add rax, rsi
    rax = t95;

    // 0x1410c5833: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3117;

    // 0x1410c583a: imul rax, rdx
    rax = t96;

    // 0x1410c583e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4315;

    // 0x1410c5842: sub rdx, rsi
    rdx = t97;

    // 0x1410c5845: imul rdx, qword ptr [rbp - 0x60]
    rdx = v7662;

    // 0x1410c584a: sub rax, rsi
    rax = t98;

    // 0x1410c584d: add rsi, rdx
    rsi = t99;

    // 0x1410c5850: sub rax, rdx
    rax = t100;

    // 0x1410c5857: add rax, rsi
    rax = v7682;

    // 0x1410c5864: mov r9, qword ptr [rbp - 0x150]
    r9 = v3143;

    // 0x1410c5873: mov r10, qword ptr [rbp - 0x158]
    r10 = v3130;

    // 0x1410c5884: mov al, byte ptr [rbp - 3]
    rax = t101;

    // 0x1410c5887: and al, byte ptr [rbp - 2]
    rax = t102;

    // 0x1410c588a: and al, byte ptr [rbp - 1]
    rax = t103;

    // 0x1410c588d: mov r8d, eax
    r8 = t104;

    // 0x1410c5890: mov rdx, r14
    rdx = v7597;

    // 0x1410c5898: mov r12, qword ptr [rbp - 0x98]
    r12 = v4441;

    // 0x1410c58a2: mov r11, r14
    r11 = v7597;

    // 0x1410c58a5: movzx edx, r8b
    rdx = t105;

    // 0x1410c58a9: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4420;

    // 0x1410c58b9: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4595;

    // 0x1410c58fa: mov r8, r10
    r8 = v7728;

    // 0x1410c58fd: imul r8, rax
    r8 = v7906;

    // 0x1410c5901: mul r9
    rax = v7716;

    // 0x1410c5904: add rdx, r8
    rdx = v7908;

    // 0x1410c590d: mov r12, r13
    r12 = v7100;

    // 0x1410c5938: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5032;

    // 0x1410c593f: sub rcx, r9
    rcx = v7043;

    // 0x1410c594c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5136;

    // 0x1410c5966: add r9, rdi
    r9 = v8008;

    // 0x1410c5969: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2863;

    // 0x1410c5970: sub r8, r9
    r8 = v8020;

    // 0x1410c5976: imul rsi, qword ptr [rbp - 0x38]
    rsi = v8030;

    // 0x1410c597b: add rdi, rsi
    rdi = v8038;

    // 0x1410c597e: sub rcx, rdi
    rcx = t106;

    // 0x1410c5981: mov r8, qword ptr [rbp - 0x160]
    r8 = v2987;

    // 0x1410c5988: sub r8, r9
    r8 = v8058;

    // 0x1410c598b: lea rdi, [r9 + rsi]
    rdi = v8038;

    // 0x1410c5992: mov rsi, rcx
    rsi = v8050;

    // 0x1410c5995: mov r11, qword ptr [rbp - 0x30]
    r11 = v6740;

    // 0x1410c599d: add rdi, rsi
    rdi = v8068;

    // 0x1410c59a0: sub r8, rsi
    r8 = v8070;

    // 0x1410c59a3: sub rcx, rsi
    rcx = v8050;

    // 0x1410c59aa: add rdi, r8
    rdi = v8086;

    // 0x1410c59ad: sub rcx, r8
    rcx = v8102;

    // 0x1410c59b4: add rcx, rdi
    rcx = v8114;

    // 0x1410c59be: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5474;

    // 0x1410c59c5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6443;

    // 0x1410c59f4: add rdi, rsi
    rdi = v8185;

    // 0x1410c5a08: add rsi, rdx
    rsi = v8216;

    // 0x1410c5a0b: imul rsi, qword ptr [rbp - 0x90]
    rsi = v8218;

    // 0x1410c5a29: sub rdx, r8
    rdx = v8230;

    // 0x1410c5a3d: sub rdx, r9
    rdx = v8246;

    // 0x1410c5a51: sub rdx, rcx
    rdx = v8268;

    // 0x1410c5a5b: add rax, qword ptr [rbp - 0xc0]
    rax = v3026;

    // 0x1410c5a65: add rax, r8
    rax = v8318;

    // 0x1410c5a68: add rax, r9
    rax = v8326;

    // 0x1410c5a6b: add rax, rcx
    rax = v8334;

    // 0x1410c5a6e: add rax, rdx
    rax = v8342;

    // 0x1410c5a89: pop rbp
    rbp = v2057;

    // 0x1403c9a39: mov rsp, r12
    rsp = v7941;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6814;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6990;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7081;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7192;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7415;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7456;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7569;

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
    rbx = v7633;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7702;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8134;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c9a49: call qword ptr [rsp + 8]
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

    // 0x140453fc4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14214f2a5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14214f2b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14214f2c8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb2;
    *(uint8_t*)0x7fff001fefe6 = 0x11;
    *(uint8_t*)0x7fff001fefe5 = 0x5;
    *(uint8_t*)0x7fff001fefe4 = 0x30;
    *(uint8_t*)0x7fff001fefe3 = 0xdb;
    *(uint8_t*)0x7fff001fefe2 = 0x90;
    *(uint8_t*)0x7fff001fefe1 = 0x41;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410c482c: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410c483b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x97;
    *(uint8_t*)0x7fff001fed66 = 0x7;
    *(uint8_t*)0x7fff001fed65 = 0x6e;
    *(uint8_t*)0x7fff001fed64 = 0xae;
    *(uint8_t*)0x7fff001fed63 = 0xc3;
    *(uint8_t*)0x7fff001fed62 = 0xd4;
    *(uint8_t*)0x7fff001fed61 = 0x80;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1410c4847: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t191;
    *(uint8_t*)0x7fff001fede6 = t192;
    *(uint8_t*)0x7fff001fede5 = t193;
    *(uint8_t*)0x7fff001fede4 = t194;
    *(uint8_t*)0x7fff001fede3 = t195;
    *(uint8_t*)0x7fff001fede2 = t196;
    *(uint8_t*)0x7fff001fede1 = t197;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1410c486c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x40294f3d12774746;

    // 0x1410c48b1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2917;

    // 0x1410c48d0: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x65;
    *(uint8_t*)0x7fff001fecee = 0x20;
    *(uint8_t*)0x7fff001feced = 0x1f;
    *(uint8_t*)0x7fff001fecec = 0xa8;
    *(uint8_t*)0x7fff001feceb = 0xe5;
    *(uint8_t*)0x7fff001fecea = 0x93;
    *(uint8_t*)0x7fff001fece9 = 0xf3;
    *(uint64_t*)0x7fff001fece8 = v2955;

    // 0x1410c48dc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t198;
    *(uint8_t*)0x7fff001fed1e = t199;
    *(uint8_t*)0x7fff001fed1d = t200;
    *(uint8_t*)0x7fff001fed1c = t201;
    *(uint8_t*)0x7fff001fed1b = t202;
    *(uint8_t*)0x7fff001fed1a = t203;
    *(uint8_t*)0x7fff001fed19 = t204;
    *(uint64_t*)0x7fff001fed18 = v2974;

    // 0x1410c48e8: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v2987;

    // 0x1410c48f4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t205;
    *(uint8_t*)0x7fff001fed0e = t206;
    *(uint8_t*)0x7fff001fed0d = t207;
    *(uint8_t*)0x7fff001fed0c = t208;
    *(uint8_t*)0x7fff001fed0b = t209;
    *(uint8_t*)0x7fff001fed0a = t210;
    *(uint8_t*)0x7fff001fed09 = t211;
    *(uint64_t*)0x7fff001fed08 = v3000;

    // 0x1410c4903: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t212;
    *(uint8_t*)0x7fff001fed36 = t213;
    *(uint8_t*)0x7fff001fed35 = t214;
    *(uint8_t*)0x7fff001fed34 = t215;
    *(uint8_t*)0x7fff001fed33 = t216;
    *(uint8_t*)0x7fff001fed32 = t217;
    *(uint8_t*)0x7fff001fed31 = t218;
    *(uint64_t*)0x7fff001fed30 = v3013;

    // 0x1410c4912: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3026;

    // 0x1410c4921: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t219;
    *(uint8_t*)0x7fff001fecfe = t220;
    *(uint8_t*)0x7fff001fecfd = t221;
    *(uint8_t*)0x7fff001fecfc = t222;
    *(uint8_t*)0x7fff001fecfb = t223;
    *(uint8_t*)0x7fff001fecfa = t224;
    *(uint8_t*)0x7fff001fecf9 = t225;
    *(uint64_t*)0x7fff001fecf8 = v3039;

    // 0x1410c4930: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3052;

    // 0x1410c493c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t226;
    *(uint8_t*)0x7fff001fee0e = t227;
    *(uint8_t*)0x7fff001fee0d = t228;
    *(uint8_t*)0x7fff001fee0c = t229;
    *(uint8_t*)0x7fff001fee0b = t230;
    *(uint8_t*)0x7fff001fee0a = t231;
    *(uint8_t*)0x7fff001fee09 = t232;
    *(uint64_t*)0x7fff001fee08 = v3065;

    // 0x1410c4948: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t233;
    *(uint8_t*)0x7fff001fecf6 = t234;
    *(uint8_t*)0x7fff001fecf5 = t235;
    *(uint8_t*)0x7fff001fecf4 = t236;
    *(uint8_t*)0x7fff001fecf3 = t237;
    *(uint8_t*)0x7fff001fecf2 = t238;
    *(uint8_t*)0x7fff001fecf1 = t239;
    *(uint64_t*)0x7fff001fecf0 = v3078;

    // 0x1410c4957: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t240;
    *(uint8_t*)0x7fff001fee16 = t241;
    *(uint8_t*)0x7fff001fee15 = t242;
    *(uint8_t*)0x7fff001fee14 = t243;
    *(uint8_t*)0x7fff001fee13 = t244;
    *(uint8_t*)0x7fff001fee12 = t245;
    *(uint8_t*)0x7fff001fee11 = t246;
    *(uint64_t*)0x7fff001fee10 = v3091;

    // 0x1410c4963: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t247;
    *(uint8_t*)0x7fff001fed7e = t248;
    *(uint8_t*)0x7fff001fed7d = t249;
    *(uint8_t*)0x7fff001fed7c = t250;
    *(uint8_t*)0x7fff001fed7b = t251;
    *(uint8_t*)0x7fff001fed7a = t252;
    *(uint8_t*)0x7fff001fed79 = t253;
    *(uint64_t*)0x7fff001fed78 = v3104;

    // 0x1410c4972: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t254;
    *(uint8_t*)0x7fff001fed6e = t255;
    *(uint8_t*)0x7fff001fed6d = t256;
    *(uint8_t*)0x7fff001fed6c = t257;
    *(uint8_t*)0x7fff001fed6b = t258;
    *(uint8_t*)0x7fff001fed6a = t259;
    *(uint8_t*)0x7fff001fed69 = t260;
    *(uint64_t*)0x7fff001fed68 = v3117;

    // 0x1410c4981: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3130;

    // 0x1410c4990: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3143;

    // 0x1410c499f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t261;
    *(uint8_t*)0x7fff001fed06 = t262;
    *(uint8_t*)0x7fff001fed05 = t263;
    *(uint8_t*)0x7fff001fed04 = t264;
    *(uint8_t*)0x7fff001fed03 = t265;
    *(uint8_t*)0x7fff001fed02 = t266;
    *(uint8_t*)0x7fff001fed01 = t267;
    *(uint64_t*)0x7fff001fed00 = v3156;

    // 0x1410c49b0: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x7fff001fecc7 = t233;
    *(uint8_t*)0x7fff001fecc6 = t234;
    *(uint8_t*)0x7fff001fecc5 = t235;
    *(uint8_t*)0x7fff001fecc4 = t236;
    *(uint8_t*)0x7fff001fecc3 = t237;
    *(uint8_t*)0x7fff001fecc2 = t238;
    *(uint8_t*)0x7fff001fecc1 = t239;
    *(uint64_t*)0x7fff001fecc0 = v3078;

    // 0x1410c49e8: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fecc7 = t205;
    *(uint8_t*)0x7fff001fecc6 = t206;
    *(uint8_t*)0x7fff001fecc5 = t207;
    *(uint8_t*)0x7fff001fecc4 = t208;
    *(uint8_t*)0x7fff001fecc3 = t209;
    *(uint8_t*)0x7fff001fecc2 = t210;
    *(uint8_t*)0x7fff001fecc1 = t211;
    *(uint64_t*)0x7fff001fecc0 = v3000;

    // 0x1410c4a20: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x7fff001fecc7 = t226;
    *(uint8_t*)0x7fff001fecc6 = t227;
    *(uint8_t*)0x7fff001fecc5 = t228;
    *(uint8_t*)0x7fff001fecc4 = t229;
    *(uint8_t*)0x7fff001fecc3 = t230;
    *(uint8_t*)0x7fff001fecc2 = t231;
    *(uint8_t*)0x7fff001fecc1 = t232;
    *(uint64_t*)0x7fff001fecc0 = v3065;

    // 0x1410c4a58: mov qword ptr [r9 + r8], rdi
    *(uint64_t*)0x7fff001fecc0 = v2987;

    // 0x1410c4a90: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x7fff001fecc7 = t212;
    *(uint8_t*)0x7fff001fecc6 = t213;
    *(uint8_t*)0x7fff001fecc5 = t214;
    *(uint8_t*)0x7fff001fecc4 = t215;
    *(uint8_t*)0x7fff001fecc3 = t216;
    *(uint8_t*)0x7fff001fecc2 = t217;
    *(uint8_t*)0x7fff001fecc1 = t218;
    *(uint64_t*)0x7fff001fecc0 = v3013;

    // 0x1410c4ac8: mov qword ptr [r9 + r8], rdx
    *(uint8_t*)0x7fff001fecc7 = t254;
    *(uint8_t*)0x7fff001fecc6 = t255;
    *(uint8_t*)0x7fff001fecc5 = t256;
    *(uint8_t*)0x7fff001fecc4 = t257;
    *(uint8_t*)0x7fff001fecc3 = t258;
    *(uint8_t*)0x7fff001fecc2 = t259;
    *(uint8_t*)0x7fff001fecc1 = t260;
    *(uint64_t*)0x7fff001fecc0 = v3117;

    // 0x1410c4b04: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fecc7 = t268;
    *(uint8_t*)0x7fff001fecc6 = t269;
    *(uint8_t*)0x7fff001fecc5 = t270;
    *(uint8_t*)0x7fff001fecc4 = t271;
    *(uint8_t*)0x7fff001fecc3 = t272;
    *(uint8_t*)0x7fff001fecc2 = t273;
    *(uint8_t*)0x7fff001fecc1 = t274;
    *(uint64_t*)0x7fff001fecc0 = v3543;

    // 0x1410c4b43: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecc7 = t275;
    *(uint8_t*)0x7fff001fecc6 = t276;
    *(uint8_t*)0x7fff001fecc5 = t277;
    *(uint8_t*)0x7fff001fecc4 = t278;
    *(uint8_t*)0x7fff001fecc3 = t279;
    *(uint8_t*)0x7fff001fecc2 = t280;
    *(uint8_t*)0x7fff001fecc1 = t281;
    *(uint64_t*)0x7fff001fecc0 = v3607;

    // 0x1410c4b64: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x51;
    *(uint8_t*)0x7fff001fed16 = 0x15;
    *(uint8_t*)0x7fff001fed15 = 0x43;
    *(uint8_t*)0x7fff001fed14 = 0x8a;
    *(uint8_t*)0x7fff001fed13 = 0x89;
    *(uint8_t*)0x7fff001fed12 = 0x77;
    *(uint8_t*)0x7fff001fed11 = 0x51;
    *(uint64_t*)0x7fff001fed10 = v3631;

    // 0x1410c4b9d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xae;
    *(uint8_t*)0x7fff001fed26 = 0xeb;
    *(uint8_t*)0x7fff001fed25 = 0x3c;
    *(uint8_t*)0x7fff001fed24 = 0x74;
    *(uint8_t*)0x7fff001fed23 = 0x76;
    *(uint8_t*)0x7fff001fed22 = 0xa8;
    *(uint8_t*)0x7fff001fed21 = 0x9e;
    *(uint64_t*)0x7fff001fed20 = v3662;

    // 0x1410c4ba4: mov qword ptr [rdi + rax], r8
    *(uint64_t*)0x7fff001fecc0 = v3681;

    // 0x1410c4bed: mov qword ptr [r8 + rdi], rax
    *(uint64_t*)0x7fff001fecc0 = v3662;

    // 0x1410c4c32: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xd0;
    *(uint8_t*)0x7fff001fedc6 = 0x3;
    *(uint8_t*)0x7fff001fedc5 = 0x27;
    *(uint8_t*)0x7fff001fedc4 = 0x8d;
    *(uint8_t*)0x7fff001fedc3 = 0xde;
    *(uint8_t*)0x7fff001fedc2 = 0x97;
    *(uint8_t*)0x7fff001fedc1 = 0xa6;
    *(uint64_t*)0x7fff001fedc0 = v3846;

    // 0x1410c4c39: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1410c4c4e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xc8;
    *(uint8_t*)0x7fff001fed2e = 0xe3;
    *(uint8_t*)0x7fff001fed2d = 0x2c;
    *(uint8_t*)0x7fff001fed2c = 0x89;
    *(uint8_t*)0x7fff001fed2b = 0x99;
    *(uint8_t*)0x7fff001fed2a = 0xaa;
    *(uint8_t*)0x7fff001fed29 = 0xe5;
    *(uint64_t*)0x7fff001fed28 = v3890;

    // 0x1410c4c55: movdqu xmmword ptr [r15 + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0xaeeb3c7476a89e0e;

    // 0x1410c4cb9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf992bd9da6ee6986;

    // 0x1410c4ccd: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0xeb;
    *(uint8_t*)0x7fff001fed8d = 0x3c;
    *(uint8_t*)0x7fff001fed8c = 0x74;
    *(uint8_t*)0x7fff001fed8b = 0x76;
    *(uint8_t*)0x7fff001fed8a = 0xa8;
    *(uint8_t*)0x7fff001fed89 = 0x9e;
    *(uint64_t*)0x7fff001fed88 = v4039;

    // 0x1410c4d11: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2863;

    // 0x1410c4d1b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4150;

    // 0x1410c4d23: mov edi, r10d
    *(bytes<0>*)<sym> = t282;

    // 0x1410c4d26: and edi, 0xc024c3bc
    *(bytes<0>*)<sym> = t283;

    // 0x1410c4d63: and r9d, 0x5ccd2497
    *(bytes<0>*)<sym> = t284;

    // 0x1410c4d6a: cmp r8, rdi
    *(bytes<0>*)<sym> = t285;

    // 0x1410c4d6d: adc r15d, 0
    *(bytes<0>*)<sym> = t286;

    // 0x1410c4d74: cmp r8, rax
    *(bytes<0>*)<sym> = t287;

    // 0x1410c4d77: sbb r15d, r9d
    *(bytes<0>*)<sym> = t288;

    // 0x1410c4d88: add r15d, 0x2e66924b
    *(bytes<0>*)<sym> = t289;

    // 0x1410c4d96: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t290;
    *(uint8_t*)0x7fff001fee0e = t291;
    *(uint8_t*)0x7fff001fee0d = t292;
    *(uint8_t*)0x7fff001fee0c = t293;
    *(uint8_t*)0x7fff001fee0b = t294;
    *(uint8_t*)0x7fff001fee0a = t295;
    *(uint8_t*)0x7fff001fee09 = t296;
    *(uint64_t*)0x7fff001fee08 = v4315;

    // 0x1410c4db7: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1410c4dff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc5d710cc74e644a8;

    // 0x1410c4e16: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xb2;
    *(uint8_t*)0x7fff001fedee = 0x11;
    *(uint8_t*)0x7fff001feded = 0x5;
    *(uint8_t*)0x7fff001fedec = 0x30;
    *(uint8_t*)0x7fff001fedeb = 0xdb;
    *(uint8_t*)0x7fff001fedea = 0x90;
    *(uint8_t*)0x7fff001fede9 = 0x41;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x1410c4e3d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4441;

    // 0x1410c4e47: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4524;

    // 0x1410c4ead: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4637;

    // 0x1410c4f52: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x21272c749b14d957;

    // 0x1410c4f59: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1410c4f98: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x83e408c35c687f46;

    // 0x1410c4fa2: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1410c4fe6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5941d090457963c1;

    // 0x1410c4ff0: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1410c5054: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5136;

    // 0x1410c5063: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4595;

    // 0x1410c506d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5173;

    // 0x1410c5094: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xedb1f9484e9b50c4;

    // 0x1410c509a: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1410c50d6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3d45d4a1926238fb;

    // 0x1410c50dd: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1410c50ee: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5032;

    // 0x1410c512a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf6fc948b5e78e0db;

    // 0x1410c5134: mov dword ptr [rbp - 0x74], r8d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1410c5167: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xf5;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x6;
    *(uint8_t*)0x7fff001fed3b = 0xbc;
    *(uint8_t*)0x7fff001fed3a = 0x16;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v5474;

    // 0x1410c518d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5522;

    // 0x1410c51f7: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4420;

    // 0x1410c5214: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5588;

    // 0x1410c521b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5703;

    // 0x1410c5226: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5716;

    // 0x1410c5237: cmp r8, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x1410c523a: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t298;
    *(uint8_t*)0x7fff001fee2f = t298;

    // 0x1410c5277: cmp r8, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x1410c527e: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t300;
    *(uint8_t*)0x7fff001fee2d = t300;

    // 0x1410c52bb: cmp r8, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x1410c52c1: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t302;
    *(uint8_t*)0x7fff001fee2e = t302;

    // 0x1410c52fb: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001fecc7 = t303;
    *(uint8_t*)0x7fff001fecc6 = t304;
    *(uint8_t*)0x7fff001fecc5 = t305;
    *(uint8_t*)0x7fff001fecc4 = t306;
    *(uint8_t*)0x7fff001fecc3 = t307;
    *(uint8_t*)0x7fff001fecc2 = t308;
    *(uint8_t*)0x7fff001fecc1 = t309;
    *(uint64_t*)0x7fff001fecc0 = v5944;

    // 0x1410c5403: mov eax, r13d
    *(bytes<0>*)<sym> = t310;

    // 0x1410c540b: movzx eax, al
    *(bytes<0>*)<sym> = t311;
    *(bytes<0>*)<sym> = t312;

    // 0x1410c5411: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6285;

    // 0x1410c5447: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6342;

    // 0x1410c5493: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6417;

    // 0x1410c54a1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xdf;
    *(uint8_t*)0x7fff001fed56 = 0x49;
    *(uint8_t*)0x7fff001fed55 = 0xf8;
    *(uint8_t*)0x7fff001fed54 = 0xa3;
    *(uint8_t*)0x7fff001fed53 = 0xd7;
    *(uint8_t*)0x7fff001fed52 = 0x78;
    *(uint8_t*)0x7fff001fed51 = 0x55;
    *(uint64_t*)0x7fff001fed50 = v6443;

    // 0x1410c54e2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xd4;
    *(uint8_t*)0x7fff001fedf6 = 0xba;
    *(uint8_t*)0x7fff001fedf5 = 0xec;
    *(uint8_t*)0x7fff001fedf4 = 0x14;
    *(uint8_t*)0x7fff001fedf3 = 0x8a;
    *(uint8_t*)0x7fff001fedf2 = 0x8a;
    *(uint8_t*)0x7fff001fedf1 = 0x35;
    *(uint64_t*)0x7fff001fedf0 = v6540;

    // 0x1410c5542: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6648;

    // 0x1410c5582: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6740;

    // 0x1410c55b9: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = 0xd4;
    *(uint8_t*)0x7fff001fee46 = 0xba;
    *(uint8_t*)0x7fff001fee45 = 0xec;
    *(uint8_t*)0x7fff001fee44 = 0x14;
    *(uint8_t*)0x7fff001fee43 = 0x8a;
    *(uint8_t*)0x7fff001fee42 = 0x8a;
    *(uint8_t*)0x7fff001fee41 = 0x35;
    *(uint64_t*)0x7fff001fee40 = v6824;

    // 0x1410c55bc: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6814;

    // 0x1410c5621: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6968;

    // 0x1410c5633: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t313;
    *(uint8_t*)0x7fff001fee76 = t314;
    *(uint8_t*)0x7fff001fee75 = t315;
    *(uint8_t*)0x7fff001fee74 = t316;
    *(uint8_t*)0x7fff001fee73 = t317;
    *(uint8_t*)0x7fff001fee72 = t318;
    *(uint8_t*)0x7fff001fee71 = t319;
    *(uint64_t*)0x7fff001fee70 = v6990;

    // 0x1410c5640: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7025;

    // 0x1410c565e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6808;

    // 0x1410c5669: mov qword ptr [rax + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t320;
    *(uint8_t*)0x7fff001fee96 = t321;
    *(uint8_t*)0x7fff001fee95 = t322;
    *(uint8_t*)0x7fff001fee94 = t323;
    *(uint8_t*)0x7fff001fee93 = t324;
    *(uint8_t*)0x7fff001fee92 = t325;
    *(uint8_t*)0x7fff001fee91 = t326;
    *(uint64_t*)0x7fff001fee90 = v7081;

    // 0x1410c56ba: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t327;
    *(uint8_t*)0x7fff001feece = t328;
    *(uint8_t*)0x7fff001feecd = t329;
    *(uint8_t*)0x7fff001feecc = t330;
    *(uint8_t*)0x7fff001feecb = t331;
    *(uint8_t*)0x7fff001feeca = t332;
    *(uint8_t*)0x7fff001feec9 = t333;
    *(uint64_t*)0x7fff001feec8 = v7192;

    // 0x1410c56f1: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfffffffe76a89e0e;

    // 0x1410c56ff: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410c5763: mov qword ptr [r13 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7415;

    // 0x1410c5787: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7456;

    // 0x1410c57e0: mov qword ptr [r13 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
    *(uint64_t*)0x7fff001fef40 = v7569;

    // 0x1410c5822: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v7633;

    // 0x1410c587d: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t348;
    *(uint8_t*)0x7fff001fef9e = t349;
    *(uint8_t*)0x7fff001fef9d = t350;
    *(uint8_t*)0x7fff001fef9c = t351;
    *(uint8_t*)0x7fff001fef9b = t352;
    *(uint8_t*)0x7fff001fef9a = t353;
    *(uint8_t*)0x7fff001fef99 = t354;
    *(uint64_t*)0x7fff001fef98 = v7702;

    // 0x1410c588d: mov r8d, eax
    *(bytes<0>*)<sym> = t355;

    // 0x1410c58a5: movzx edx, r8b
    *(bytes<0>*)<sym> = t356;
    *(bytes<0>*)<sym> = t357;

    // 0x1410c5910: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7925;

    // 0x1410c5917: mov qword ptr [r13 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7933;

    // 0x1410c59b7: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8134;

    // 0x1410c59f7: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0x9f;
    *(uint8_t*)0x7fff001fefdd = 0x82;
    *(uint8_t*)0x7fff001fefdc = 0x50;
    *(uint8_t*)0x7fff001fefdb = 0xc2;
    *(uint8_t*)0x7fff001fefda = 0xe0;
    *(uint8_t*)0x7fff001fefd9 = 0xca;
    *(uint64_t*)0x7fff001fefd8 = v8197;

    // 0x1403c9a3c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1403c9a41;

    // 0x1403c9a49: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c9a4d;

    // 0x163c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
