# Devirtualized pseudocode — chain bdll_1803c3565

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3565` |
| seed | `0x55b01172b960bb31` |
| insns_emulated | `3307` |
| expected_insns | `559` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b49` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 600 |
| raw mem_writes | 6280 |
| stmts after lifting | 1732 |
| constant-only writes before fold | 995 |
| constant-only writes after fold  | 995 |
| byte-stores coalesced | 191 |
| stmts killed by DCE | 503 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8cbf8910ec83ee11
   r12 = 0x0
   r13 = 0x7340773573407735
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b4b
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3055 - v2992)
    t3 = (v3068 - v3048)
    t4 = (v3084 + v3076)
    t5 = (v3096 + v2992)
    t6 = (v4027 ^ v4025)
    t7 = (v4029 * v4025)
    t8 = (v4040 >> 0x3c)
    t9 = (v4049 >> 0x20)
   t10 = (v4051 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t11 = (v4058 ^ v4036)
   t12 = (v4083 * v4025)
   t13 = (v4096 ^ v4094)
   t14 = (v4098 * v4094)
   t15 = (v4109 >> 0x3c)
   t16 = (v4118 >> 0x20)
   t17 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t18 = (v4127 ^ v4105)
   t19 = (v4134 * v4094)
   t20 = (v4141 ^ v4090)
   t21 = (v4154 ^ v4152)
   t22 = (v4156 * v4152)
   t23 = (v4167 >> 0x3c)
   t24 = (v4176 >> 0x20)
   t25 = (v4178 >> (zext<64>(extract<7:0>(v4169)) & 0x3f))
   t26 = (v4192 ^ v4145)
   t27 = (v4185 ^ v4163)
   t28 = (v4201 * v4152)
   t29 = (v4208 ^ v4090)
   t30 = (v4219 ^ v4212)
   t31 = (v4221 | v4194)
   t32 = (v4237 ^ v4235)
   t33 = (v4239 * v4235)
   t34 = (v4250 >> 0x3c)
   t35 = (v4259 >> 0x20)
   t36 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t37 = (v4268 ^ v4246)
   t38 = (v4275 * v4235)
   t39 = (v4282 ^ v4090)
   t40 = (v4293 ^ v4286)
   t41 = (v4295 | v4228)
   t42 = concat(0x0, ((v4344 == 1) ? 0x1 : 0x0))
   t43 = (v4359 ^ v4357)
   t44 = (v4361 * v4357)
   t45 = (v4372 >> 0x3c)
   t46 = (v4381 >> 0x20)
   t47 = (v4383 >> (zext<64>(extract<7:0>(v4374)) & 0x3f))
   t48 = (v4390 ^ v4368)
   t49 = (v4397 * v4357)
   t50 = (v4404 ^ v4090)
   t51 = (v4426 - v3993)
   t52 = (v4452 + v4444)
   t53 = (v4536 - v4534)
   t54 = (v4699 * v4695)
   t55 = (v2977 + v4701)
   t56 = (v4681 + v4701)
   t57 = (v4691 + v4701)
   t58 = (v4749 - v4759)
   t59 = (v4771 + v4763)
   t60 = (v4781 * v4697)
   t61 = (v4787 * v4697)
   t62 = (v4794 - v4759)
   t63 = (v4995 - v4991)
   t64 = (v4991 + v4783)
   t65 = (v4783 + v4759)
   t66 = (v5109 + v5091)
   t67 = (v5119 + v5101)
   t68 = (v5144 - v5142)
   t69 = (v5091 + v5142)
   t70 = (v5187 + v5101)
   t71 = (v5340 + v5332)
   t72 = (v5685 * v5683)
   t73 = (v5691 >> 0x20)
   t74 = (v5700 >> 0x3c)
   t75 = (v5693 >> (zext<64>(extract<7:0>(v5702)) & 0x3f))
   t76 = (v5687 ^ v5709)
   t77 = (v5747 * v5683)
   t78 = (v5754 ^ v5521)
   t79 = (v5809 * v5758)
   t80 = (v5815 ^ v5811)
   t81 = zext<?>(v5837)
   t82 = (v5835 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
   t83 = (v5847 * v5758)
   t84 = (v5853 ^ v5849)
   t85 = (v5862 ^ v5840)
   t86 = (v5840 + v5801)
   t87 = (((v5881 | v5885) == 1) ? v5799 : v5871)
   t88 = (((~(v5902) & ~(v5906)) == 1) ? v5855 : v5898)
   t89 = (v5910 * v5758)
   t90 = (v5916 ^ v5521)
   t91 = (v5929 ^ v5912)
   t92 = (v5943 * v5758)
   t93 = (v5949 - v5945)
   t94 = extract<63:56>(v2059)
   t95 = extract<55:48>(v2059)
   t96 = extract<47:40>(v2059)
   t97 = extract<39:32>(v2059)
   t98 = extract<31:24>(v2059)
   t99 = extract<23:16>(v2059)
  t100 = extract<15:8>(v2059)
  t101 = extract<63:56>(v2050)
  t102 = extract<55:48>(v2050)
  t103 = extract<47:40>(v2050)
  t104 = extract<39:32>(v2050)
  t105 = extract<31:24>(v2050)
  t106 = extract<23:16>(v2050)
  t107 = extract<15:8>(v2050)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2048)
  t116 = extract<55:48>(v2048)
  t117 = extract<47:40>(v2048)
  t118 = extract<39:32>(v2048)
  t119 = extract<31:24>(v2048)
  t120 = extract<23:16>(v2048)
  t121 = extract<15:8>(v2048)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2051)
  t144 = extract<55:48>(v2051)
  t145 = extract<47:40>(v2051)
  t146 = extract<39:32>(v2051)
  t147 = extract<31:24>(v2051)
  t148 = extract<23:16>(v2051)
  t149 = extract<15:8>(v2051)
  t150 = extract<63:56>(v2247)
  t151 = extract<55:48>(v2247)
  t152 = extract<47:40>(v2247)
  t153 = extract<39:32>(v2247)
  t154 = extract<31:24>(v2247)
  t155 = extract<23:16>(v2247)
  t156 = extract<15:8>(v2247)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2053)
  t165 = extract<55:48>(v2053)
  t166 = extract<47:40>(v2053)
  t167 = extract<39:32>(v2053)
  t168 = extract<31:24>(v2053)
  t169 = extract<23:16>(v2053)
  t170 = extract<15:8>(v2053)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2870)
  t179 = extract<55:48>(v2870)
  t180 = extract<47:40>(v2870)
  t181 = extract<39:32>(v2870)
  t182 = extract<31:24>(v2870)
  t183 = extract<23:16>(v2870)
  t184 = extract<15:8>(v2870)
  t185 = extract<63:56>(v2979)
  t186 = extract<55:48>(v2979)
  t187 = extract<47:40>(v2979)
  t188 = extract<39:32>(v2979)
  t189 = extract<31:24>(v2979)
  t190 = extract<23:16>(v2979)
  t191 = extract<15:8>(v2979)
  t192 = extract<63:56>(v3007)
  t193 = extract<55:48>(v3007)
  t194 = extract<47:40>(v3007)
  t195 = extract<39:32>(v3007)
  t196 = extract<31:24>(v3007)
  t197 = extract<23:16>(v3007)
  t198 = extract<15:8>(v3007)
  t199 = extract<63:56>(v3020)
  t200 = extract<55:48>(v3020)
  t201 = extract<47:40>(v3020)
  t202 = extract<39:32>(v3020)
  t203 = extract<31:24>(v3020)
  t204 = extract<23:16>(v3020)
  t205 = extract<15:8>(v3020)
  t206 = extract<63:56>(v2992)
  t207 = extract<55:48>(v2992)
  t208 = extract<47:40>(v2992)
  t209 = extract<39:32>(v2992)
  t210 = extract<31:24>(v2992)
  t211 = extract<23:16>(v2992)
  t212 = extract<15:8>(v2992)
  t213 = extract<63:56>(v4408)
  t214 = extract<55:48>(v4408)
  t215 = extract<47:40>(v4408)
  t216 = extract<39:32>(v4408)
  t217 = extract<31:24>(v4408)
  t218 = extract<23:16>(v4408)
  t219 = extract<15:8>(v4408)
  t220 = extract<63:56>(v4639)
  t221 = extract<55:48>(v4639)
  t222 = extract<47:40>(v4639)
  t223 = extract<39:32>(v4639)
  t224 = extract<31:24>(v4639)
  t225 = extract<23:16>(v4639)
  t226 = extract<15:8>(v4639)
  t227 = extract<63:56>(v4701)
  t228 = extract<55:48>(v4701)
  t229 = extract<47:40>(v4701)
  t230 = extract<39:32>(v4701)
  t231 = extract<31:24>(v4701)
  t232 = extract<23:16>(v4701)
  t233 = extract<15:8>(v4701)
  t234 = extract<63:56>(v4722)
  t235 = extract<55:48>(v4722)
  t236 = extract<47:40>(v4722)
  t237 = extract<39:32>(v4722)
  t238 = extract<31:24>(v4722)
  t239 = extract<23:16>(v4722)
  t240 = extract<15:8>(v4722)
  t241 = extract<63:56>(v5017)
  t242 = extract<55:48>(v5017)
  t243 = extract<47:40>(v5017)
  t244 = extract<39:32>(v5017)
  t245 = extract<31:24>(v5017)
  t246 = extract<23:16>(v5017)
  t247 = extract<15:8>(v5017)
  t248 = extract<63:56>(v5054)
  t249 = extract<55:48>(v5054)
  t250 = extract<47:40>(v5054)
  t251 = extract<39:32>(v5054)
  t252 = extract<31:24>(v5054)
  t253 = extract<23:16>(v5054)
  t254 = extract<15:8>(v5054)
  t255 = extract<63:56>(v5123)
  t256 = extract<55:48>(v5123)
  t257 = extract<47:40>(v5123)
  t258 = extract<39:32>(v5123)
  t259 = extract<31:24>(v5123)
  t260 = extract<23:16>(v5123)
  t261 = extract<15:8>(v5123)
  t262 = extract<63:56>(v5160)
  t263 = extract<55:48>(v5160)
  t264 = extract<47:40>(v5160)
  t265 = extract<39:32>(v5160)
  t266 = extract<31:24>(v5160)
  t267 = extract<23:16>(v5160)
  t268 = extract<15:8>(v5160)
  t269 = extract<63:56>(v5191)
  t270 = extract<55:48>(v5191)
  t271 = extract<47:40>(v5191)
  t272 = extract<39:32>(v5191)
  t273 = extract<31:24>(v5191)
  t274 = extract<23:16>(v5191)
  t275 = extract<15:8>(v5191)
  t276 = extract<63:56>(v5515)
  t277 = extract<55:48>(v5515)
  t278 = extract<47:40>(v5515)
  t279 = extract<39:32>(v5515)
  t280 = extract<31:24>(v5515)
  t281 = extract<23:16>(v5515)
  t282 = extract<15:8>(v5515)
  t283 = extract<63:56>(v5519)
  t284 = extract<55:48>(v5519)
  t285 = extract<47:40>(v5519)
  t286 = extract<39:32>(v5519)
  t287 = extract<31:24>(v5519)
  t288 = extract<23:16>(v5519)
  t289 = extract<15:8>(v5519)
  t290 = extract<63:56>(v5539)
  t291 = extract<55:48>(v5539)
  t292 = extract<47:40>(v5539)
  t293 = extract<39:32>(v5539)
  t294 = extract<31:24>(v5539)
  t295 = extract<23:16>(v5539)
  t296 = extract<15:8>(v5539)
  t297 = extract<63:56>(v5535)
  t298 = extract<55:48>(v5535)
  t299 = extract<47:40>(v5535)
  t300 = extract<39:32>(v5535)
  t301 = extract<31:24>(v5535)
  t302 = extract<23:16>(v5535)
  t303 = extract<15:8>(v5535)
  t304 = extract<63:56>(v5493)
  t305 = extract<55:48>(v5493)
  t306 = extract<47:40>(v5493)
  t307 = extract<39:32>(v5493)
  t308 = extract<31:24>(v5493)
  t309 = extract<23:16>(v5493)
  t310 = extract<15:8>(v5493)
  t311 = extract<63:56>(v5549)
  t312 = extract<55:48>(v5549)
  t313 = extract<47:40>(v5549)
  t314 = extract<39:32>(v5549)
  t315 = extract<31:24>(v5549)
  t316 = extract<23:16>(v5549)
  t317 = extract<15:8>(v5549)
  t318 = extract<63:56>(v5527)
  t319 = extract<55:48>(v5527)
  t320 = extract<47:40>(v5527)
  t321 = extract<39:32>(v5527)
  t322 = extract<31:24>(v5527)
  t323 = extract<23:16>(v5527)
  t324 = extract<15:8>(v5527)
  t325 = extract<63:56>(v5675)
  t326 = extract<55:48>(v5675)
  t327 = extract<47:40>(v5675)
  t328 = extract<39:32>(v5675)
  t329 = extract<31:24>(v5675)
  t330 = extract<23:16>(v5675)
  t331 = extract<15:8>(v5675)
  t332 = extract<63:56>(v5677)
  t333 = extract<55:48>(v5677)
  t334 = extract<47:40>(v5677)
  t335 = extract<39:32>(v5677)
  t336 = extract<31:24>(v5677)
  t337 = extract<23:16>(v5677)
  t338 = extract<15:8>(v5677)
  t339 = extract<31:0>(v5817)
  t340 = (v5871 - v5799)
  t341 = (v5801 - v5864)
  t342 = extract<63:56>(v5521)
  t343 = extract<55:48>(v5521)
  t344 = extract<47:40>(v5521)
  t345 = extract<39:32>(v5521)
  t346 = extract<31:24>(v5521)
  t347 = extract<23:16>(v5521)
  t348 = extract<15:8>(v5521)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180149a31: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180700ba6: mov rbp, rsp
    rbp = v2770;

    // 0x180700bb0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180700bb8: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180700bc0: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180700bcf: mov rsi, rax
    rsi = v2809;

    // 0x180700bd2: sub rsi, rdx
    rsi = t1;

    // 0x180700c00: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180700c52: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180700c5b: mov r13, qword ptr [r12 + 0x78]
    r13 = v2048;

    // 0x180700c60: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180700c6f: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x180700c77: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180700c83: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x180700c92: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180700ca1: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180700cba: mov rsi, rax
    rsi = v2809;

    // 0x180700cc1: sub rsi, rbx
    rsi = t2;

    // 0x180700cc4: sub rsi, rdx
    rsi = t3;

    // 0x180700cd1: add r8, rsi
    r8 = t4;

    // 0x180700ce5: lea rdx, [rsi + rbx]
    rdx = t5;

    // 0x180700cfa: mov r12, r10
    r12 = v2807;

    // 0x180700d18: add r8, rdx
    r8 = v3134;

    // 0x180700d33: mov rsi, r11
    rsi = v3033;

    // 0x180700d36: xor rsi, rax
    rsi = v3185;

    // 0x180700d3d: mov rcx, rsi
    rcx = v3196;

    // 0x180700d44: mov rdx, rsi
    rdx = v3196;

    // 0x180700d5b: mov r8, r11
    r8 = v3033;

    // 0x180700d5e: mov r10, r11
    r10 = v3033;

    // 0x180700d61: xor r8, rsi
    r8 = v3232;

    // 0x180700d68: mov rcx, r8
    rcx = v3245;

    // 0x180700d6f: mov r9, r8
    r9 = v3245;

    // 0x180700d76: shr r9, cl
    r9 = v3260;

    // 0x180700d84: mov r11, r9
    r11 = v3285;

    // 0x180700d91: mov rsi, r10
    rsi = v3236;

    // 0x180700d94: xor rsi, rax
    rsi = v3291;

    // 0x180700d9b: mov rcx, rsi
    rcx = v3302;

    // 0x180700da2: mov r9, rsi
    r9 = v3302;

    // 0x180700dcd: mov rsi, r10
    rsi = v3236;

    // 0x180700dd7: xor rsi, rax
    rsi = v3358;

    // 0x180700dde: mov rcx, rsi
    rcx = v3380;

    // 0x180700de5: mov r9, rsi
    r9 = v3380;

    // 0x180700dec: shr r9, cl
    r9 = v3395;

    // 0x180700e30: mov r9, r10
    r9 = v3236;

    // 0x180700e33: xor r9, r8
    r9 = v3480;

    // 0x180700e3a: mov rcx, r9
    rcx = v3491;

    // 0x180700e41: mov r10, r9
    r10 = v3491;

    // 0x180700e48: shr r10, cl
    r10 = v3506;

    // 0x180700e6c: mov r14, rcx
    r14 = v3552;

    // 0x180700e7d: mov r11, rbx
    r11 = v3110;

    // 0x180700e80: mov r8, rbx
    r8 = v3110;

    // 0x180700e83: xor r8, rsi
    r8 = v3572;

    // 0x180700e8a: mov rcx, r8
    rcx = v3585;

    // 0x180700e91: mov rdx, r8
    rdx = v3585;

    // 0x180700ea8: mov r10, rbx
    r10 = v3110;

    // 0x180700eab: xor r10, r9
    r10 = v3621;

    // 0x180700eb2: mov rcx, r10
    rcx = v3632;

    // 0x180700eb9: mov r8, r10
    r8 = v3632;

    // 0x180700edb: mov r9, rbx
    r9 = v3110;

    // 0x180700ede: xor r9, rsi
    r9 = v3683;

    // 0x180700ee5: mov rcx, r9
    rcx = v3694;

    // 0x180700eec: mov r10, r9
    r10 = v3694;

    // 0x180700f35: sub r14, rax
    r14 = v3785;

    // 0x180700f38: imul r14, rsi
    r14 = v3787;

    // 0x180700f50: mov r9, r11
    r9 = v3574;

    // 0x180700f57: xor r9, rsi
    r9 = v3819;

    // 0x180700f5e: mov rcx, r9
    rcx = v3841;

    // 0x180700f65: mov r10, r9
    r10 = v3841;

    // 0x180700f8e: mov r8, rcx
    r8 = v3911;

    // 0x180700f9b: mov r10, r11
    r10 = v3574;

    // 0x180700f9e: xor r10, rsi
    r10 = v3915;

    // 0x180700fa5: mov rcx, r10
    rcx = v3926;

    // 0x180700fac: mov r12, r10
    r12 = v3926;

    // 0x180700fce: add r14, rax
    r14 = v3795;

    // 0x180700fd1: mov rcx, r12
    rcx = v3986;

    // 0x180700ff2: mov rdi, r13
    rdi = v2977;

    // 0x180700ff5: xor rdi, rsi
    rdi = t6;

    // 0x180700ff8: imul rdi, rsi
    rdi = t7;

    // 0x180700ffc: mov rcx, rdi
    rcx = v4036;

    // 0x180700fff: shr rcx, 0x3c
    rcx = t8;

    // 0x180701003: mov rdx, rdi
    rdx = v4036;

    // 0x180701006: shr rdx, 0x20
    rdx = t9;

    // 0x18070100a: shr rdx, cl
    rdx = t10;

    // 0x18070101a: sub r10, rax
    r10 = v4067;

    // 0x18070101d: xor rdx, rdi
    rdx = t11;

    // 0x180701020: imul rdx, rsi
    rdx = t12;

    // 0x18070102e: mov rbx, r13
    rbx = v2977;

    // 0x180701031: xor rbx, rdi
    rbx = t13;

    // 0x180701034: imul rbx, rdi
    rbx = t14;

    // 0x180701038: mov rcx, rbx
    rcx = v4105;

    // 0x18070103b: shr rcx, 0x3c
    rcx = t15;

    // 0x18070103f: mov rsi, rbx
    rsi = v4105;

    // 0x180701042: shr rsi, 0x20
    rsi = t16;

    // 0x180701046: shr rsi, cl
    rsi = t17;

    // 0x180701049: xor rsi, rbx
    rsi = t18;

    // 0x18070104c: imul rsi, rdi
    rsi = t19;

    // 0x180701050: xor rsi, rdx
    rsi = t20;

    // 0x18070105d: mov rbx, r13
    rbx = v2977;

    // 0x180701060: xor rbx, rdi
    rbx = t21;

    // 0x180701063: imul rbx, rdi
    rbx = t22;

    // 0x180701067: mov rcx, rbx
    rcx = v4163;

    // 0x18070106a: shr rcx, 0x3c
    rcx = t23;

    // 0x18070106e: mov r15, rbx
    r15 = v4163;

    // 0x180701071: shr r15, 0x20
    r15 = t24;

    // 0x180701075: shr r15, cl
    r15 = t25;

    // 0x180701082: xor rcx, rsi
    rcx = t26;

    // 0x180701085: xor r15, rbx
    r15 = t27;

    // 0x180701088: imul r15, rdi
    r15 = t28;

    // 0x18070108c: xor r15, rdx
    r15 = t29;

    // 0x180701099: xor rsi, r15
    rsi = t30;

    // 0x18070109c: or rsi, rcx
    rsi = t31;

    // 0x1807010a9: mov rbx, r13
    rbx = v2977;

    // 0x1807010ac: xor rbx, rdi
    rbx = t32;

    // 0x1807010af: imul rbx, rdi
    rbx = t33;

    // 0x1807010b3: mov rcx, rbx
    rcx = v4246;

    // 0x1807010b6: shr rcx, 0x3c
    rcx = t34;

    // 0x1807010ba: mov r15, rbx
    r15 = v4246;

    // 0x1807010bd: shr r15, 0x20
    r15 = t35;

    // 0x1807010c1: shr r15, cl
    r15 = t36;

    // 0x1807010c4: xor r15, rbx
    r15 = t37;

    // 0x1807010c7: imul r15, rdi
    r15 = t38;

    // 0x1807010cb: xor r15, rdx
    r15 = t39;

    // 0x1807010d8: xor rcx, r15
    rcx = t40;

    // 0x1807010db: mov r15, qword ptr [rbp - 0x28]
    r15 = v2807;

    // 0x1807010e2: mov r11, qword ptr [rbp - 0x20]
    r11 = v2838;

    // 0x1807010f7: or rcx, rsi
    rcx = t41;

    // 0x1807010fa: sete dil
    rdi = t42;

    // 0x180701101: mov rdi, r11
    rdi = v4348;

    // 0x18070110e: mov rbx, r13
    rbx = v2977;

    // 0x180701111: xor rbx, rsi
    rbx = t43;

    // 0x180701114: imul rbx, rsi
    rbx = t44;

    // 0x180701118: mov rcx, rbx
    rcx = v4368;

    // 0x18070111b: shr rcx, 0x3c
    rcx = t45;

    // 0x18070111f: mov r11, rbx
    r11 = v4368;

    // 0x180701122: shr r11, 0x20
    r11 = t46;

    // 0x180701126: shr r11, cl
    r11 = t47;

    // 0x180701129: xor r11, rbx
    r11 = t48;

    // 0x18070112c: imul r11, rsi
    r11 = t49;

    // 0x180701130: xor r11, rdx
    r11 = t50;

    // 0x180701137: mov rcx, r11
    rcx = v4408;

    // 0x18070113a: sub rcx, r14
    rcx = t51;

    // 0x18070113d: sub rcx, rax
    rcx = v4428;

    // 0x180701140: sub rcx, r10
    rcx = v4436;

    // 0x18070114d: add rdx, rcx
    rdx = t52;

    // 0x180701150: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2792;

    // 0x180701157: add r14, rax
    r14 = v4464;

    // 0x18070115a: add r14, r10
    r14 = v4472;

    // 0x18070115d: mov rsi, rdi
    rsi = v4355;

    // 0x180701175: add r14, rdx
    r14 = v4507;

    // 0x18070117c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2992;

    // 0x180701180: mov rdi, qword ptr [rbp - 8]
    rdi = v2870;

    // 0x180701184: sub rdi, rdx
    rdi = t53;

    // 0x180701187: mov r11, qword ptr [rbp - 0x30]
    r11 = v2673;

    // 0x18070118b: or rsi, r8
    rsi = v4315;

    // 0x1807011b0: or rcx, rsi
    rcx = v4548;

    // 0x1807011b7: mov rax, rdi
    rax = v4538;

    // 0x1807011be: add rax, rdx
    rax = v4534;

    // 0x1807011d2: mov rdx, r15
    rdx = v4302;

    // 0x1807011d5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2994;

    // 0x180701201: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2979;

    // 0x180701208: mov rcx, rsi
    rcx = v4697;

    // 0x18070120b: imul rcx, r8
    rcx = t54;

    // 0x180701213: add r13, rcx
    r13 = t55;

    // 0x18070121a: add r10, rcx
    r10 = t56;

    // 0x18070121d: add rax, rcx
    rax = t57;

    // 0x180701220: mov r11, qword ptr [rbp - 0x78]
    r11 = v3772;

    // 0x180701224: imul r10, r11
    r10 = v4741;

    // 0x180701228: sub rax, r10
    rax = t58;

    // 0x180701235: add r15, rax
    r15 = t59;

    // 0x180701242: imul r9, rsi
    r9 = t60;

    // 0x180701249: imul r8, rsi
    r8 = t61;

    // 0x18070125e: mov rcx, rbx
    rcx = v4462;

    // 0x180701274: mov rax, qword ptr [rbp - 0x88]
    rax = v3957;

    // 0x18070128f: sub rcx, rdi
    rcx = v4858;

    // 0x1807012b8: add rdx, r13
    rdx = v4890;

    // 0x1807012bb: mov rcx, r11
    rcx = v4757;

    // 0x1807012be: imul rdx, r11
    rdx = v4892;

    // 0x1807012de: sub r13, rbx
    r13 = v4906;

    // 0x1807012f2: sub r8, r10
    r8 = t62;

    // 0x1807012f5: sub r8, r15
    r8 = v4952;

    // 0x1807012f8: mov r12, qword ptr [rbp - 8]
    r12 = v4548;

    // 0x180701308: or r12, rax
    r12 = v4843;

    // 0x18070130b: mov rax, qword ptr [rbp - 0x38]
    rax = v4701;

    // 0x18070130f: imul rax, rcx
    rax = v4989;

    // 0x180701313: mov r13, qword ptr [rbp - 0x18]
    r13 = v4722;

    // 0x180701317: sub r13, rax
    r13 = t63;

    // 0x18070131a: add rax, r9
    rax = t64;

    // 0x180701321: add r13, rax
    r13 = v5005;

    // 0x180701324: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x18070132c: add r9, r10
    r9 = t65;

    // 0x18070132f: add r9, r15
    r9 = v5038;

    // 0x180701332: add r8, r9
    r8 = v5046;

    // 0x18070134a: or r12, rcx
    r12 = v4900;

    // 0x180701367: mov r8, qword ptr [rbp - 0x40]
    r8 = v2992;

    // 0x18070136b: add r8, r9
    r8 = t66;

    // 0x18070136e: imul r8, r12
    r8 = v5111;

    // 0x180701372: add r8, r10
    r8 = t67;

    // 0x18070137c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3020;

    // 0x180701383: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3007;

    // 0x18070138a: sub r15, r8
    r15 = t68;

    // 0x18070138d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4615;

    // 0x180701395: add r15, r8
    r15 = v5142;

    // 0x18070139f: add r9, r8
    r9 = t69;

    // 0x1807013a2: imul r9, r12
    r9 = v5179;

    // 0x1807013a6: add r9, r10
    r9 = t70;

    // 0x1807013b0: mov r9, qword ptr [rbp - 0x98]
    r9 = v3236;

    // 0x1807013cf: add r8, qword ptr [rbp - 0xb8]
    r8 = v2934;

    // 0x1807013dd: add rdi, rsi
    rdi = v4807;

    // 0x1807013ed: add rsi, r14
    rsi = v5263;

    // 0x1807013f7: mov r12, rax
    r12 = v5025;

    // 0x18070140b: mov r10, qword ptr [rbp - 0x50]
    r10 = v3552;

    // 0x180701418: sub rsi, rax
    rsi = v5308;

    // 0x180701420: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4408;

    // 0x180701424: sub rcx, rax
    rcx = v5322;

    // 0x180701427: sub rcx, rsi
    rcx = v5324;

    // 0x180701434: add r8, rcx
    r8 = t71;

    // 0x18070143c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2792;

    // 0x180701440: mov r9, qword ptr [rbp - 0x58]
    r9 = v2964;

    // 0x180701447: add rdi, rax
    rdi = v5358;

    // 0x18070144a: add rdi, rsi
    rdi = v5366;

    // 0x18070145a: add rax, r8
    rax = v5384;

    // 0x180701473: add rax, r9
    rax = v5356;

    // 0x180701479: add rax, rbx
    rax = v5425;

    // 0x18070147c: add rax, r11
    rax = v5433;

    // 0x180701497: pop rbp
    rbp = v2057;

    // 0x1803e7621: mov rsp, r12
    rsp = v5290;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4639;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5017;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5054;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5123;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5160;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5191;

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
    rax = v5234;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v5499;

    // 0x180019c53: mov rbp, rdx
    rbp = v5509;

    // 0x180019c56: mov rsi, rcx
    rsi = v5507;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3096;

    // 0x180019c6b: mov rdi, r9
    rdi = v5521;

    // 0x180019c6e: imul rdi, rdx
    rdi = t72;

    // 0x180019c72: mov r8, rdi
    r8 = v5687;

    // 0x180019c75: shr r8, 0x20
    r8 = t73;

    // 0x180019c79: mov rcx, rdi
    rcx = v5687;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t74;

    // 0x180019c80: shr r8, cl
    r8 = t75;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v5726;

    // 0x180019c97: sub rcx, r12
    rcx = v5728;

    // 0x180019ca3: xor rdi, r8
    rdi = t76;

    // 0x180019ca6: imul rdi, rdx
    rdi = t77;

    // 0x180019caa: xor rdi, r9
    rdi = t78;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = v2934;

    // 0x180019cb5: mov rcx, r12
    rcx = v5724;

    // 0x180019cd1: imul rcx, rdi
    rcx = t79;

    // 0x180019cdf: xor r15, rcx
    r15 = t80;

    // 0x180019ce7: mov rbp, rax
    rbp = v5801;

    // 0x180019cea: mov ecx, r15d
    rcx = t81;

    // 0x180019ced: shr rbp, cl
    rbp = t82;

    // 0x180019cfa: imul rcx, rdi
    rcx = t83;

    // 0x180019d08: xor rdx, rcx
    rdx = t84;

    // 0x180019d0b: mov rcx, rdx
    rcx = v5855;

    // 0x180019d0e: xor rcx, rbp
    rcx = t85;

    // 0x180019d11: add rbp, rax
    rbp = t86;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t87;

    // 0x180019d23: cmova rbp, rdx
    rbp = t88;

    // 0x180019d31: imul rax, rdi
    rax = t89;

    // 0x180019d44: xor rcx, r9
    rcx = t90;

    // 0x180019d47: xor rcx, rax
    rcx = t91;

    // 0x180019d54: imul rax, rdi
    rax = t92;

    // 0x180019d5f: sub r8, rax
    r8 = t93;

    // 0x180019d62: mov rdx, rbp
    rdx = v5908;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t94;
    *(uint8_t*)0x7fff001fee4e = t95;
    *(uint8_t*)0x7fff001fee4d = t96;
    *(uint8_t*)0x7fff001fee4c = t97;
    *(uint8_t*)0x7fff001fee4b = t98;
    *(uint8_t*)0x7fff001fee4a = t99;
    *(uint8_t*)0x7fff001fee49 = t100;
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
    *(uint8_t*)0x7fff001fee7f = t101;
    *(uint8_t*)0x7fff001fee7e = t102;
    *(uint8_t*)0x7fff001fee7d = t103;
    *(uint8_t*)0x7fff001fee7c = t104;
    *(uint8_t*)0x7fff001fee7b = t105;
    *(uint8_t*)0x7fff001fee7a = t106;
    *(uint8_t*)0x7fff001fee79 = t107;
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
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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
    *(uint8_t*)0x7fff001feebf = t115;
    *(uint8_t*)0x7fff001feebe = t116;
    *(uint8_t*)0x7fff001feebd = t117;
    *(uint8_t*)0x7fff001feebc = t118;
    *(uint8_t*)0x7fff001feebb = t119;
    *(uint8_t*)0x7fff001feeba = t120;
    *(uint8_t*)0x7fff001feeb9 = t121;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t122;
    *(uint8_t*)0x7fff001feec6 = t123;
    *(uint8_t*)0x7fff001feec5 = t124;
    *(uint8_t*)0x7fff001feec4 = t125;
    *(uint8_t*)0x7fff001feec3 = t126;
    *(uint8_t*)0x7fff001feec2 = t127;
    *(uint8_t*)0x7fff001feec1 = t128;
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
    *(uint8_t*)0x7fff001feee7 = t129;
    *(uint8_t*)0x7fff001feee6 = t130;
    *(uint8_t*)0x7fff001feee5 = t131;
    *(uint8_t*)0x7fff001feee4 = t132;
    *(uint8_t*)0x7fff001feee3 = t133;
    *(uint8_t*)0x7fff001feee2 = t134;
    *(uint8_t*)0x7fff001feee1 = t135;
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
    *(uint8_t*)0x7fff001feeff = t136;
    *(uint8_t*)0x7fff001feefe = t137;
    *(uint8_t*)0x7fff001feefd = t138;
    *(uint8_t*)0x7fff001feefc = t139;
    *(uint8_t*)0x7fff001feefb = t140;
    *(uint8_t*)0x7fff001feefa = t141;
    *(uint8_t*)0x7fff001feef9 = t142;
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
    *(uint8_t*)0x7fff001fef0f = t143;
    *(uint8_t*)0x7fff001fef0e = t144;
    *(uint8_t*)0x7fff001fef0d = t145;
    *(uint8_t*)0x7fff001fef0c = t146;
    *(uint8_t*)0x7fff001fef0b = t147;
    *(uint8_t*)0x7fff001fef0a = t148;
    *(uint8_t*)0x7fff001fef09 = t149;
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
    *(uint8_t*)0x7fff001fef37 = t150;
    *(uint8_t*)0x7fff001fef36 = t151;
    *(uint8_t*)0x7fff001fef35 = t152;
    *(uint8_t*)0x7fff001fef34 = t153;
    *(uint8_t*)0x7fff001fef33 = t154;
    *(uint8_t*)0x7fff001fef32 = t155;
    *(uint8_t*)0x7fff001fef31 = t156;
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
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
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
    *(uint8_t*)0x7fff001fef7f = t164;
    *(uint8_t*)0x7fff001fef7e = t165;
    *(uint8_t*)0x7fff001fef7d = t166;
    *(uint8_t*)0x7fff001fef7c = t167;
    *(uint8_t*)0x7fff001fef7b = t168;
    *(uint8_t*)0x7fff001fef7a = t169;
    *(uint8_t*)0x7fff001fef79 = t170;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t171;
    *(uint8_t*)0x7fff001fefbe = t172;
    *(uint8_t*)0x7fff001fefbd = t173;
    *(uint8_t*)0x7fff001fefbc = t174;
    *(uint8_t*)0x7fff001fefbb = t175;
    *(uint8_t*)0x7fff001fefba = t176;
    *(uint8_t*)0x7fff001fefb9 = t177;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c357c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180149a42: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180149a53: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180700ba5: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180700bb4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x38;
    *(uint8_t*)0x7fff001fedee = 0x1d;
    *(uint8_t*)0x7fff001feded = 0xbd;
    *(uint8_t*)0x7fff001fedec = 0xb9;
    *(uint8_t*)0x7fff001fedeb = 0xb7;
    *(uint8_t*)0x7fff001fedea = 0x63;
    *(uint8_t*)0x7fff001fede9 = 0xbc;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180700be2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaffc598ef8cd67b0;

    // 0x180700be9: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x180700bf9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4457291f4993f94;

    // 0x180700c05: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t178;
    *(uint8_t*)0x7fff001fee2e = t179;
    *(uint8_t*)0x7fff001fee2d = t180;
    *(uint8_t*)0x7fff001fee2c = t181;
    *(uint8_t*)0x7fff001fee2b = t182;
    *(uint8_t*)0x7fff001fee2a = t183;
    *(uint8_t*)0x7fff001fee29 = t184;
    *(uint64_t*)0x7fff001fee28 = v2870;

    // 0x180700c13: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4457291f4993f93;

    // 0x180700c33: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xc7;
    *(uint8_t*)0x7fff001fed76 = 0xca;
    *(uint8_t*)0x7fff001fed75 = 0xad;
    *(uint8_t*)0x7fff001fed74 = 0x3b;
    *(uint8_t*)0x7fff001fed73 = 0x3a;
    *(uint8_t*)0x7fff001fed72 = 0xc2;
    *(uint8_t*)0x7fff001fed71 = 0x47;
    *(uint64_t*)0x7fff001fed70 = v2914;

    // 0x180700c47: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x73;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x77;
    *(uint8_t*)0x7fff001fed7c = 0x35;
    *(uint8_t*)0x7fff001fed7b = 0x73;
    *(uint8_t*)0x7fff001fed7a = 0x40;
    *(uint8_t*)0x7fff001fed79 = 0x77;
    *(uint64_t*)0x7fff001fed78 = v2934;

    // 0x180700c4e: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x180700c57: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x7f;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v2964;

    // 0x180700c68: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t185;
    *(uint8_t*)0x7fff001feda6 = t186;
    *(uint8_t*)0x7fff001feda5 = t187;
    *(uint8_t*)0x7fff001feda4 = t188;
    *(uint8_t*)0x7fff001feda3 = t189;
    *(uint8_t*)0x7fff001feda2 = t190;
    *(uint8_t*)0x7fff001feda1 = t191;
    *(uint64_t*)0x7fff001feda0 = v2979;

    // 0x180700c7f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2994;

    // 0x180700c8b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t192;
    *(uint8_t*)0x7fff001fed86 = t193;
    *(uint8_t*)0x7fff001fed85 = t194;
    *(uint8_t*)0x7fff001fed84 = t195;
    *(uint8_t*)0x7fff001fed83 = t196;
    *(uint8_t*)0x7fff001fed82 = t197;
    *(uint8_t*)0x7fff001fed81 = t198;
    *(uint64_t*)0x7fff001fed80 = v3007;

    // 0x180700c9a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t199;
    *(uint8_t*)0x7fff001fed8e = t200;
    *(uint8_t*)0x7fff001fed8d = t201;
    *(uint8_t*)0x7fff001fed8c = t202;
    *(uint8_t*)0x7fff001fed8b = t203;
    *(uint8_t*)0x7fff001fed8a = t204;
    *(uint8_t*)0x7fff001fed89 = t205;
    *(uint64_t*)0x7fff001fed88 = v3020;

    // 0x180700ca9: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7 = 0x73;
    *(uint8_t*)0x6 = 0x40;
    *(uint8_t*)0x5 = 0x77;
    *(uint8_t*)0x4 = 0x35;
    *(uint8_t*)0x3 = 0x73;
    *(uint8_t*)0x2 = 0x40;
    *(uint8_t*)0x1 = 0x77;
    *(uint64_t*)0x0 = v2934;

    // 0x180700cbd: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t206;
    *(uint8_t*)0x7fff001fedf6 = t207;
    *(uint8_t*)0x7fff001fedf5 = t208;
    *(uint8_t*)0x7fff001fedf4 = t209;
    *(uint8_t*)0x7fff001fedf3 = t210;
    *(uint8_t*)0x7fff001fedf2 = t211;
    *(uint8_t*)0x7fff001fedf1 = t212;
    *(uint64_t*)0x7fff001fedf0 = v2992;

    // 0x180700cfd: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x88;
    *(uint8_t*)0x7fff001fee0e = 0x23;
    *(uint8_t*)0x7fff001fee0d = 0xb2;
    *(uint8_t*)0x7fff001fee0c = 0x2b;
    *(uint8_t*)0x7fff001fee0b = 0x88;
    *(uint8_t*)0x7fff001fee0a = 0x46;
    *(uint8_t*)0x7fff001fee09 = 0x25;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x180700d25: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3096;

    // 0x180700dd0: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3236;

    // 0x180700e09: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x6;
    *(uint8_t*)0x7fff001fed96 = 0xc3;
    *(uint8_t*)0x7fff001fed95 = 0x8;
    *(uint8_t*)0x7fff001fed94 = 0x37;
    *(uint8_t*)0x7fff001fed93 = 0x2d;
    *(uint8_t*)0x7fff001fed92 = 0x88;
    *(uint8_t*)0x7fff001fed91 = 0x6e;
    *(uint64_t*)0x7fff001fed90 = v3436;

    // 0x180700e5f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x545aa555fee4c509;

    // 0x180700e6f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3552;

    // 0x180700f27: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3772;

    // 0x180700f3f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xee;
    *(uint8_t*)0x7fff001fedd6 = 0xf3;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xd7;
    *(uint8_t*)0x7fff001fedd3 = 0x8b;
    *(uint8_t*)0x7fff001fedd2 = 0xf5;
    *(uint8_t*)0x7fff001fedd1 = 0xb3;
    *(uint64_t*)0x7fff001fedd0 = v3799;

    // 0x180700f53: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3574;

    // 0x180700fbd: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3957;

    // 0x1807010f1: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4315;

    // 0x180701133: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t213;
    *(uint8_t*)0x7fff001fedb6 = t214;
    *(uint8_t*)0x7fff001fedb5 = t215;
    *(uint8_t*)0x7fff001fedb4 = t216;
    *(uint8_t*)0x7fff001fedb3 = t217;
    *(uint8_t*)0x7fff001fedb2 = t218;
    *(uint8_t*)0x7fff001fedb1 = t219;
    *(uint64_t*)0x7fff001fedb0 = v4408;

    // 0x180701160: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4355;

    // 0x180701178: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0xc2;
    *(uint8_t*)0x7fff001fedc6 = 0xd1;
    *(uint8_t*)0x7fff001fedc5 = 0x66;
    *(uint8_t*)0x7fff001fedc4 = 0xe1;
    *(uint8_t*)0x7fff001fedc3 = 0x25;
    *(uint8_t*)0x7fff001fedc2 = 0x8;
    *(uint8_t*)0x7fff001fedc1 = 0x9c;
    *(uint64_t*)0x7fff001fedc0 = v4515;

    // 0x18070118e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4548;

    // 0x1807011aa: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = 0xc2;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0x66;
    *(uint8_t*)0x7fff001fee44 = 0xe1;
    *(uint8_t*)0x7fff001fee43 = 0x25;
    *(uint8_t*)0x7fff001fee42 = 0x8;
    *(uint8_t*)0x7fff001fee41 = 0x9c;
    *(uint64_t*)0x7fff001fee40 = v4515;

    // 0x1807011b3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4615;

    // 0x1807011c1: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t220;
    *(uint8_t*)0x7fff001fee7e = t221;
    *(uint8_t*)0x7fff001fee7d = t222;
    *(uint8_t*)0x7fff001fee7c = t223;
    *(uint8_t*)0x7fff001fee7b = t224;
    *(uint8_t*)0x7fff001fee7a = t225;
    *(uint8_t*)0x7fff001fee79 = t226;
    *(uint64_t*)0x7fff001fee78 = v4639;

    // 0x18070120f: add qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t227;
    *(uint8_t*)0x7fff001fedfe = t228;
    *(uint8_t*)0x7fff001fedfd = t229;
    *(uint8_t*)0x7fff001fedfc = t230;
    *(uint8_t*)0x7fff001fedfb = t231;
    *(uint8_t*)0x7fff001fedfa = t232;
    *(uint8_t*)0x7fff001fedf9 = t233;
    *(uint64_t*)0x7fff001fedf8 = v4701;

    // 0x180701216: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t234;
    *(uint8_t*)0x7fff001fee1e = t235;
    *(uint8_t*)0x7fff001fee1d = t236;
    *(uint8_t*)0x7fff001fee1c = t237;
    *(uint8_t*)0x7fff001fee1b = t238;
    *(uint8_t*)0x7fff001fee1a = t239;
    *(uint8_t*)0x7fff001fee19 = t240;
    *(uint64_t*)0x7fff001fee18 = v4722;

    // 0x180701328: mov qword ptr [rax + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t241;
    *(uint8_t*)0x7fff001feebe = t242;
    *(uint8_t*)0x7fff001feebd = t243;
    *(uint8_t*)0x7fff001feebc = t244;
    *(uint8_t*)0x7fff001feebb = t245;
    *(uint8_t*)0x7fff001feeba = t246;
    *(uint8_t*)0x7fff001feeb9 = t247;
    *(uint64_t*)0x7fff001feeb8 = v5017;

    // 0x180701335: mov qword ptr [rax + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t248;
    *(uint8_t*)0x7fff001feec6 = t249;
    *(uint8_t*)0x7fff001feec5 = t250;
    *(uint8_t*)0x7fff001feec4 = t251;
    *(uint8_t*)0x7fff001feec3 = t252;
    *(uint8_t*)0x7fff001feec2 = t253;
    *(uint8_t*)0x7fff001feec1 = t254;
    *(uint64_t*)0x7fff001feec0 = v5054;

    // 0x180701375: mov qword ptr [rax + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t255;
    *(uint8_t*)0x7fff001feefe = t256;
    *(uint8_t*)0x7fff001feefd = t257;
    *(uint8_t*)0x7fff001feefc = t258;
    *(uint8_t*)0x7fff001feefb = t259;
    *(uint8_t*)0x7fff001feefa = t260;
    *(uint8_t*)0x7fff001feef9 = t261;
    *(uint64_t*)0x7fff001feef8 = v5123;

    // 0x180701398: mov qword ptr [rax + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t262;
    *(uint8_t*)0x7fff001fef0e = t263;
    *(uint8_t*)0x7fff001fef0d = t264;
    *(uint8_t*)0x7fff001fef0c = t265;
    *(uint8_t*)0x7fff001fef0b = t266;
    *(uint8_t*)0x7fff001fef0a = t267;
    *(uint8_t*)0x7fff001fef09 = t268;
    *(uint64_t*)0x7fff001fef08 = v5160;

    // 0x1807013a9: mov qword ptr [rax + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
    *(uint64_t*)0x7fff001fef30 = v5191;

    // 0x1807013d6: mov qword ptr [rax + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v5234;

    // 0x1807013f0: mov qword ptr [rax + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5271;

    // 0x18070145d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5392;

    // 0x1803e7624: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7629;

    // 0x1803e7631: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7636;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t276;
    *(uint8_t*)0x7fff001feff6 = t277;
    *(uint8_t*)0x7fff001feff5 = t278;
    *(uint8_t*)0x7fff001feff4 = t279;
    *(uint8_t*)0x7fff001feff3 = t280;
    *(uint8_t*)0x7fff001feff2 = t281;
    *(uint8_t*)0x7fff001feff1 = t282;
    *(uint64_t*)0x7fff001feff0 = v5515;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t283;
    *(uint8_t*)0x7fff001fefee = t284;
    *(uint8_t*)0x7fff001fefed = t285;
    *(uint8_t*)0x7fff001fefec = t286;
    *(uint8_t*)0x7fff001fefeb = t287;
    *(uint8_t*)0x7fff001fefea = t288;
    *(uint8_t*)0x7fff001fefe9 = t289;
    *(uint64_t*)0x7fff001fefe8 = v5519;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t290;
    *(uint8_t*)0x7fff001fefe6 = t291;
    *(uint8_t*)0x7fff001fefe5 = t292;
    *(uint8_t*)0x7fff001fefe4 = t293;
    *(uint8_t*)0x7fff001fefe3 = t294;
    *(uint8_t*)0x7fff001fefe2 = t295;
    *(uint8_t*)0x7fff001fefe1 = t296;
    *(uint64_t*)0x7fff001fefe0 = v5539;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5529;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t297;
    *(uint8_t*)0x7fff001fefd6 = t298;
    *(uint8_t*)0x7fff001fefd5 = t299;
    *(uint8_t*)0x7fff001fefd4 = t300;
    *(uint8_t*)0x7fff001fefd3 = t301;
    *(uint8_t*)0x7fff001fefd2 = t302;
    *(uint8_t*)0x7fff001fefd1 = t303;
    *(uint64_t*)0x7fff001fefd0 = v5535;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t304;
    *(uint8_t*)0x7fff001fefce = t305;
    *(uint8_t*)0x7fff001fefcd = t306;
    *(uint8_t*)0x7fff001fefcc = t307;
    *(uint8_t*)0x7fff001fefcb = t308;
    *(uint8_t*)0x7fff001fefca = t309;
    *(uint8_t*)0x7fff001fefc9 = t310;
    *(uint64_t*)0x7fff001fefc8 = v5493;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t311;
    *(uint8_t*)0x7fff001fefc6 = t312;
    *(uint8_t*)0x7fff001fefc5 = t313;
    *(uint8_t*)0x7fff001fefc4 = t314;
    *(uint8_t*)0x7fff001fefc3 = t315;
    *(uint8_t*)0x7fff001fefc2 = t316;
    *(uint8_t*)0x7fff001fefc1 = t317;
    *(uint64_t*)0x7fff001fefc0 = v5549;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t318;
    *(uint8_t*)0x7fff001fefbe = t319;
    *(uint8_t*)0x7fff001fefbd = t320;
    *(uint8_t*)0x7fff001fefbc = t321;
    *(uint8_t*)0x7fff001fefbb = t322;
    *(uint8_t*)0x7fff001fefba = t323;
    *(uint8_t*)0x7fff001fefb9 = t324;
    *(uint64_t*)0x7fff001fefb8 = v5527;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v5681;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v5681;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
    *(uint64_t*)0x7fff001fefb0 = v5675;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x8c;
    *(uint8_t*)0x7fff001fef9e = 0xbf;
    *(uint8_t*)0x7fff001fef9d = 0x88;
    *(uint8_t*)0x7fff001fef9c = 0xca;
    *(uint8_t*)0x7fff001fef9b = 0x8c;
    *(uint8_t*)0x7fff001fef9a = 0xbf;
    *(uint8_t*)0x7fff001fef99 = 0x88;
    *(uint64_t*)0x7fff001fef98 = v5780;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t332;
    *(uint8_t*)0x7fff001fef86 = t333;
    *(uint8_t*)0x7fff001fef85 = t334;
    *(uint8_t*)0x7fff001fef84 = t335;
    *(uint8_t*)0x7fff001fef83 = t336;
    *(uint8_t*)0x7fff001fef82 = t337;
    *(uint8_t*)0x7fff001fef81 = t338;
    *(uint64_t*)0x7fff001fef80 = v5677;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t339;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t340;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x8c;
    *(uint8_t*)0x7fff001fefae = 0xbf;
    *(uint8_t*)0x7fff001fefad = 0x88;
    *(uint8_t*)0x7fff001fefac = 0xca;
    *(uint8_t*)0x7fff001fefab = 0x8c;
    *(uint8_t*)0x7fff001fefaa = 0xbf;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = v5799;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t341;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t342;
    *(uint8_t*)0x7fff001fefa6 = t343;
    *(uint8_t*)0x7fff001fefa5 = t344;
    *(uint8_t*)0x7fff001fefa4 = t345;
    *(uint8_t*)0x7fff001fefa3 = t346;
    *(uint8_t*)0x7fff001fefa2 = t347;
    *(uint8_t*)0x7fff001fefa1 = t348;
    *(uint64_t*)0x7fff001fefa0 = v5521;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;
```
