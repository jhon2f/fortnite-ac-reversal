# Devirtualized pseudocode — chain bdll_1803af30f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af30f` |
| seed | `0xccff065135bc11ec` |
| insns_emulated | `801` |
| expected_insns | `709` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 714 |
| raw mem_writes | 978 |
| stmts after lifting | 1692 |
| constant-only writes before fold | 990 |
| constant-only writes after fold  | 990 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 440 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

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
    t1 = (v4199 ^ v4195)
    t2 = (v4201 * v4195)
    t3 = (v4212 >> 0x3c)
    t4 = (v4221 >> 0x20)
    t5 = (v4223 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
    t6 = (v4239 ^ v4237)
    t7 = (v4241 * v4237)
    t8 = (v4252 >> 0x3c)
    t9 = (v4261 >> 0x20)
   t10 = (v4263 >> (zext<64>(extract<7:0>(v4254)) & 0x3f))
   t11 = (v4230 ^ v4208)
   t12 = (v4277 * v4195)
   t13 = (v4270 ^ v4248)
   t14 = (v4288 * v4237)
   t15 = (v4284 ^ v4295)
   t16 = (v4306 ^ v4299)
   t17 = (v4317 ^ v4315)
   t18 = (v4319 * v4315)
   t19 = (v4330 >> 0x3c)
   t20 = (v4339 >> 0x20)
   t21 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
   t22 = (v4348 ^ v4326)
   t23 = (v4355 * v4315)
   t24 = (v4362 ^ v4295)
   t25 = (v4373 ^ v4366)
   t26 = (v4375 | v4308)
   t27 = concat(0x0, ((v4425 == 1) ? 0x1 : 0x0))
   t28 = (v4431 ^ v4429)
   t29 = (v4433 * v4429)
   t30 = (v4444 >> 0x3c)
   t31 = (v4453 >> 0x20)
   t32 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t33 = concat(0x0, (((v4425 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v4462 ^ v4440)
   t35 = (v4476 * v4429)
   t36 = (v4483 ^ v4295)
   t37 = concat(0x0, ((v4509 == 1) ? 0x1 : 0x0))
   t38 = (v4197 ^ v4513)
   t39 = (v4515 * v4513)
   t40 = (v4526 >> 0x3c)
   t41 = (v4535 >> 0x20)
   t42 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t43 = zext<?>(v4552)
   t44 = zext<?>(v4555)
   t45 = (v4544 ^ v4522)
   t46 = (v4563 * v4513)
   t47 = (v4570 ^ v4295)
   t48 = (v4574 - v4187)
   t49 = (v4581 - v4416)
   t50 = (v4637 + v4589)
   t51 = (v4639 * v4556)
   t52 = (v4416 + v4794)
   t53 = (v4809 + v4187)
   t54 = (v4819 - v4811)
   t55 = (v5046 - v4794)
   t56 = (v5054 - v4842)
   t57 = (v5070 + v5062)
   t58 = (v4811 + v2792)
   t59 = (v5080 + v4842)
   t60 = (v5096 + v5088)
   t61 = (v5129 - v5131)
   t62 = (v5149 - v5151)
   t63 = (v5180 - v5167)
   t64 = (v5153 - v5207)
   t65 = -(v5207)
   t66 = (v5231 - v5151)
   t67 = (v5241 - v5131)
   t68 = (v5376 * v4556)
   t69 = (v4556 | v5351)
   t70 = (v5406 + v5263)
   t71 = (v5133 - v5263)
   t72 = (v5233 + v5468)
   t73 = (v5526 + v5518)
   t74 = (v5545 | v5399)
   t75 = (v5528 * v5399)
   t76 = (v5563 | v5536)
   t77 = -(v5438)
   t78 = (v5581 * v5574)
   t79 = (v5589 + v5436)
   t80 = (v5645 - v5627)
   t81 = (v5647 - v5450)
   t82 = (v5665 + v5663)
   t83 = (v5675 - v5677)
   t84 = (v5667 * v5695)
   t85 = (v5702 + v5637)
   t86 = (v5637 - v5677)
   t87 = (v5677 + v5736)
   t88 = (v5752 - v5736)
   t89 = -(v5776)
   t90 = (v5784 * v5574)
   t91 = (v5792 + v5768)
   t92 = (v5827 - v5627)
   t93 = (v5829 - v5459)
   t94 = (v5855 + v5853)
   t95 = (v5857 * v5695)
   t96 = (v5865 + v5837)
   t97 = (v5879 - v5919)
   t98 = (v5963 * v5574)
   t99 = (v5971 + v5947)
  t100 = (v5368 - v6029)
  t101 = (v6039 + v6031)
  t102 = (v6031 - v6051)
  t103 = (v6063 + v6055)
  t104 = (v6092 - v5559)
  t105 = (v6112 + v5167)
  t106 = (v6122 + v5559)
  t107 = (v6130 + v6108)
  t108 = (v6231 + v6029)
  t109 = (v6239 + v6051)
  t110 = (v6263 + v6255)
  t111 = (v6265 + v5110)
  t112 = (v6427 * v6425)
  t113 = (v6433 >> 0x20)
  t114 = (v6442 >> 0x3c)
  t115 = (v6435 >> (zext<64>(extract<7:0>(v6444)) & 0x3f))
  t116 = (v6451 ^ v6429)
  t117 = (v6458 * v6425)
  t118 = (v6465 ^ v6423)
  t119 = (v6476 * v6469)
  t120 = (v6482 ^ v6478)
  t121 = (v6469 * v6499)
  t122 = (v6505 ^ v6501)
  t123 = (v6524 * v6421)
  t124 = extract<127:64>((zext<?>(v6524) * zext<?>(v6421)))
  t125 = extract<63:0>(bvudiv(concat(v6527, v6526), zext<?>(v6313)))
  t126 = extract<63:0>(bvurem(concat(v6527, v6526), zext<?>(v6313)))
  t127 = extract<63:56>(v2059)
  t128 = extract<55:48>(v2059)
  t129 = extract<47:40>(v2059)
  t130 = extract<39:32>(v2059)
  t131 = extract<31:24>(v2059)
  t132 = extract<23:16>(v2059)
  t133 = extract<15:8>(v2059)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2048)
  t149 = extract<55:48>(v2048)
  t150 = extract<47:40>(v2048)
  t151 = extract<39:32>(v2048)
  t152 = extract<31:24>(v2048)
  t153 = extract<23:16>(v2048)
  t154 = extract<15:8>(v2048)
  t155 = extract<63:56>(v2049)
  t156 = extract<55:48>(v2049)
  t157 = extract<47:40>(v2049)
  t158 = extract<39:32>(v2049)
  t159 = extract<31:24>(v2049)
  t160 = extract<23:16>(v2049)
  t161 = extract<15:8>(v2049)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2247)
  t184 = extract<55:48>(v2247)
  t185 = extract<47:40>(v2247)
  t186 = extract<39:32>(v2247)
  t187 = extract<31:24>(v2247)
  t188 = extract<23:16>(v2247)
  t189 = extract<15:8>(v2247)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2057)
  t205 = extract<55:48>(v2057)
  t206 = extract<47:40>(v2057)
  t207 = extract<39:32>(v2057)
  t208 = extract<31:24>(v2057)
  t209 = extract<23:16>(v2057)
  t210 = extract<15:8>(v2057)
  t211 = extract<63:56>(v2805)
  t212 = extract<55:48>(v2805)
  t213 = extract<47:40>(v2805)
  t214 = extract<39:32>(v2805)
  t215 = extract<31:24>(v2805)
  t216 = extract<23:16>(v2805)
  t217 = extract<15:8>(v2805)
  t218 = extract<63:56>(v2818)
  t219 = extract<55:48>(v2818)
  t220 = extract<47:40>(v2818)
  t221 = extract<39:32>(v2818)
  t222 = extract<31:24>(v2818)
  t223 = extract<23:16>(v2818)
  t224 = extract<15:8>(v2818)
  t225 = extract<63:56>(v3054)
  t226 = extract<55:48>(v3054)
  t227 = extract<47:40>(v3054)
  t228 = extract<39:32>(v3054)
  t229 = extract<31:24>(v3054)
  t230 = extract<23:16>(v3054)
  t231 = extract<15:8>(v3054)
  t232 = extract<63:56>(v3101)
  t233 = extract<55:48>(v3101)
  t234 = extract<47:40>(v3101)
  t235 = extract<39:32>(v3101)
  t236 = extract<31:24>(v3101)
  t237 = extract<23:16>(v3101)
  t238 = extract<15:8>(v3101)
  t239 = extract<63:56>(v3114)
  t240 = extract<55:48>(v3114)
  t241 = extract<47:40>(v3114)
  t242 = extract<39:32>(v3114)
  t243 = extract<31:24>(v3114)
  t244 = extract<23:16>(v3114)
  t245 = extract<15:8>(v3114)
  t246 = extract<63:56>(v3127)
  t247 = extract<55:48>(v3127)
  t248 = extract<47:40>(v3127)
  t249 = extract<39:32>(v3127)
  t250 = extract<31:24>(v3127)
  t251 = extract<23:16>(v3127)
  t252 = extract<15:8>(v3127)
  t253 = extract<63:56>(v3153)
  t254 = extract<55:48>(v3153)
  t255 = extract<47:40>(v3153)
  t256 = extract<39:32>(v3153)
  t257 = extract<31:24>(v3153)
  t258 = extract<23:16>(v3153)
  t259 = extract<15:8>(v3153)
  t260 = extract<63:56>(v3166)
  t261 = extract<55:48>(v3166)
  t262 = extract<47:40>(v3166)
  t263 = extract<39:32>(v3166)
  t264 = extract<31:24>(v3166)
  t265 = extract<23:16>(v3166)
  t266 = extract<15:8>(v3166)
  t267 = extract<63:56>(v3192)
  t268 = extract<55:48>(v3192)
  t269 = extract<47:40>(v3192)
  t270 = extract<39:32>(v3192)
  t271 = extract<31:24>(v3192)
  t272 = extract<23:16>(v3192)
  t273 = extract<15:8>(v3192)
  t274 = (v4487 - v4494)
  t275 = (((v4425 == 1) ? 0x1 : 0x0) & 0x1)
  t276 = zext<?>(v4551)
  t277 = (extract<31:0>(v4511) & v4552)
  t278 = extract<63:56>(v5110)
  t279 = extract<55:48>(v5110)
  t280 = extract<47:40>(v5110)
  t281 = extract<39:32>(v5110)
  t282 = extract<31:24>(v5110)
  t283 = extract<23:16>(v5110)
  t284 = extract<15:8>(v5110)
  t285 = extract<63:56>(v5192)
  t286 = extract<55:48>(v5192)
  t287 = extract<47:40>(v5192)
  t288 = extract<39:32>(v5192)
  t289 = extract<31:24>(v5192)
  t290 = extract<23:16>(v5192)
  t291 = extract<15:8>(v5192)
  t292 = extract<63:56>(v5384)
  t293 = extract<55:48>(v5384)
  t294 = extract<47:40>(v5384)
  t295 = extract<39:32>(v5384)
  t296 = extract<31:24>(v5384)
  t297 = extract<23:16>(v5384)
  t298 = extract<15:8>(v5384)
  t299 = extract<63:56>(v5601)
  t300 = extract<55:48>(v5601)
  t301 = extract<47:40>(v5601)
  t302 = extract<39:32>(v5601)
  t303 = extract<31:24>(v5601)
  t304 = extract<23:16>(v5601)
  t305 = extract<15:8>(v5601)
  t306 = extract<63:56>(v5593)
  t307 = extract<55:48>(v5593)
  t308 = extract<47:40>(v5593)
  t309 = extract<39:32>(v5593)
  t310 = extract<31:24>(v5593)
  t311 = extract<23:16>(v5593)
  t312 = extract<15:8>(v5593)
  t313 = extract<63:56>(v5796)
  t314 = extract<55:48>(v5796)
  t315 = extract<47:40>(v5796)
  t316 = extract<39:32>(v5796)
  t317 = extract<31:24>(v5796)
  t318 = extract<23:16>(v5796)
  t319 = extract<15:8>(v5796)
  t320 = extract<63:56>(v5975)
  t321 = extract<55:48>(v5975)
  t322 = extract<47:40>(v5975)
  t323 = extract<39:32>(v5975)
  t324 = extract<31:24>(v5975)
  t325 = extract<23:16>(v5975)
  t326 = extract<15:8>(v5975)
  t327 = extract<63:56>(v5891)
  t328 = extract<55:48>(v5891)
  t329 = extract<47:40>(v5891)
  t330 = extract<39:32>(v5891)
  t331 = extract<31:24>(v5891)
  t332 = extract<23:16>(v5891)
  t333 = extract<15:8>(v5891)
  t334 = extract<63:56>(v6138)
  t335 = extract<55:48>(v6138)
  t336 = extract<47:40>(v6138)
  t337 = extract<39:32>(v6138)
  t338 = extract<31:24>(v6138)
  t339 = extract<23:16>(v6138)
  t340 = extract<15:8>(v6138)
  t341 = extract<63:56>(v5706)
  t342 = extract<55:48>(v5706)
  t343 = extract<47:40>(v5706)
  t344 = extract<39:32>(v5706)
  t345 = extract<31:24>(v5706)
  t346 = extract<23:16>(v5706)
  t347 = extract<15:8>(v5706)
  t348 = extract<63:56>(v6349)
  t349 = extract<55:48>(v6349)
  t350 = extract<47:40>(v6349)
  t351 = extract<39:32>(v6349)
  t352 = extract<31:24>(v6349)
  t353 = extract<23:16>(v6349)
  t354 = extract<15:8>(v6349)
  t355 = extract<63:56>(v6307)
  t356 = extract<55:48>(v6307)
  t357 = extract<47:40>(v6307)
  t358 = extract<39:32>(v6307)
  t359 = extract<31:24>(v6307)
  t360 = extract<23:16>(v6307)
  t361 = extract<15:8>(v6307)
  t362 = extract<63:56>(v6341)
  t363 = extract<55:48>(v6341)
  t364 = extract<47:40>(v6341)
  t365 = extract<39:32>(v6341)
  t366 = extract<31:24>(v6341)
  t367 = extract<23:16>(v6341)
  t368 = extract<15:8>(v6341)
  t369 = (v6335 & v6484)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180172ab1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ade6b6: mov rbp, rsp
    rbp = v2770;

    // 0x180ade6c0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ade6c8: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ade6d1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ade6da: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180ade737: imul rcx, rdx
    rcx = v2910;

    // 0x180ade76f: imul rsi, r15
    rsi = v2968;

    // 0x180ade787: mov r11, r8
    r11 = v2997;

    // 0x180ade7aa: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180ade7b5: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180ade7c1: imul r8, r11
    r8 = v3028;

    // 0x180ade7d0: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180ade7df: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180ade7ee: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ade7fa: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180ade809: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180ade815: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180ade830: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180ade83f: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180ade883: imul rcx, rdx
    rcx = v3260;

    // 0x180ade8a7: imul rdi, r15
    rdi = v3299;

    // 0x180ade8b8: mov r12, r10
    r12 = v2831;

    // 0x180ade8d8: imul r8, r11
    r8 = v3351;

    // 0x180ade8f7: mov r9, r13
    r9 = v3389;

    // 0x180ade8fa: xor r9, rsi
    r9 = v3391;

    // 0x180ade901: mov rcx, r9
    rcx = v3402;

    // 0x180ade908: mov r8, r9
    r8 = v3402;

    // 0x180ade91c: mov r11, r13
    r11 = v3389;

    // 0x180ade91f: xor r11, r10
    r11 = v3431;

    // 0x180ade926: mov rcx, r11
    rcx = v3442;

    // 0x180ade92d: mov rdi, r11
    rdi = v3442;

    // 0x180ade95f: mov r9, r13
    r9 = v3389;

    // 0x180ade962: xor r9, r8
    r9 = v3510;

    // 0x180ade969: mov rcx, r9
    rcx = v3521;

    // 0x180ade970: mov r10, r9
    r10 = v3521;

    // 0x180ade99b: mov r10, r13
    r10 = v3389;

    // 0x180ade99e: xor r10, r8
    r10 = v3577;

    // 0x180ade9a5: mov rcx, r10
    rcx = v3588;

    // 0x180ade9ac: mov r11, r10
    r11 = v3588;

    // 0x180ade9e1: mov r10, r13
    r10 = v3389;

    // 0x180ade9e4: xor r10, r9
    r10 = v3660;

    // 0x180ade9eb: mov rcx, r10
    rcx = v3671;

    // 0x180ade9f2: mov r11, r10
    r11 = v3671;

    // 0x180adea2c: mov r9, rbx
    r9 = v3205;

    // 0x180adea2f: xor r9, r8
    r9 = v3750;

    // 0x180adea36: mov rcx, r9
    rcx = v3761;

    // 0x180adea3d: mov rdi, r9
    rdi = v3761;

    // 0x180adea51: mov r11, rbx
    r11 = v3205;

    // 0x180adea54: xor r11, r10
    r11 = v3790;

    // 0x180adea5b: mov rcx, r11
    rcx = v3801;

    // 0x180adea62: mov r14, r11
    r14 = v3801;

    // 0x180adea94: mov r10, rbx
    r10 = v3205;

    // 0x180adea97: xor r10, r8
    r10 = v3868;

    // 0x180adea9e: mov rcx, r10
    rcx = v3879;

    // 0x180adeaa5: mov r11, r10
    r11 = v3879;

    // 0x180adeadd: sub r8, rsi
    r8 = v3959;

    // 0x180adeae0: imul r8, rax
    r8 = v3961;

    // 0x180adeaf5: mov r11, rbx
    r11 = v3205;

    // 0x180adeaf8: xor r11, r10
    r11 = v3982;

    // 0x180adeaff: mov rcx, r11
    rcx = v3993;

    // 0x180adeb06: mov r14, r11
    r14 = v3993;

    // 0x180adeb31: mov rax, r9
    rax = v4064;

    // 0x180adeb3e: xor rbx, r9
    rbx = v4068;

    // 0x180adeb45: mov rcx, rbx
    rcx = v4077;

    // 0x180adeb4c: mov r10, rbx
    r10 = v4077;

    // 0x180adeb70: add r8, rsi
    r8 = v3969;

    // 0x180adeb73: mov rcx, r10
    rcx = v4137;

    // 0x180adeb8a: add r12, r8
    r12 = v4155;

    // 0x180adeb97: mov rax, qword ptr [rbp - 0x40]
    rax = v3127;

    // 0x180adeb9b: mov r9, rax
    r9 = v4197;

    // 0x180adeb9e: xor r9, r8
    r9 = t1;

    // 0x180adeba1: imul r9, r8
    r9 = t2;

    // 0x180adeba5: mov rcx, r9
    rcx = v4208;

    // 0x180adeba8: shr rcx, 0x3c
    rcx = t3;

    // 0x180adebac: mov rsi, r9
    rsi = v4208;

    // 0x180adebaf: shr rsi, 0x20
    rsi = t4;

    // 0x180adebb3: shr rsi, cl
    rsi = t5;

    // 0x180adebc0: mov r11, rax
    r11 = v4197;

    // 0x180adebc3: xor r11, r10
    r11 = t6;

    // 0x180adebc6: imul r11, r10
    r11 = t7;

    // 0x180adebca: mov rcx, r11
    rcx = v4248;

    // 0x180adebcd: shr rcx, 0x3c
    rcx = t8;

    // 0x180adebd1: mov rdi, r11
    rdi = v4248;

    // 0x180adebd4: shr rdi, 0x20
    rdi = t9;

    // 0x180adebd8: shr rdi, cl
    rdi = t10;

    // 0x180adebdb: xor rsi, r9
    rsi = t11;

    // 0x180adebde: imul rsi, r8
    rsi = t12;

    // 0x180adebe2: xor rdi, r11
    rdi = t13;

    // 0x180adebe5: imul rdi, r10
    rdi = t14;

    // 0x180adebe9: xor rsi, rdi
    rsi = t15;

    // 0x180adebf6: xor r8, rsi
    r8 = t16;

    // 0x180adec03: mov r9, rax
    r9 = v4197;

    // 0x180adec06: xor r9, rsi
    r9 = t17;

    // 0x180adec09: imul r9, rsi
    r9 = t18;

    // 0x180adec0d: mov rcx, r9
    rcx = v4326;

    // 0x180adec10: shr rcx, 0x3c
    rcx = t19;

    // 0x180adec14: mov r10, r9
    r10 = v4326;

    // 0x180adec17: shr r10, 0x20
    r10 = t20;

    // 0x180adec1b: shr r10, cl
    r10 = t21;

    // 0x180adec1e: xor r10, r9
    r10 = t22;

    // 0x180adec21: imul r10, rsi
    r10 = t23;

    // 0x180adec25: xor r10, rdi
    r10 = t24;

    // 0x180adec32: xor rcx, r10
    rcx = t25;

    // 0x180adec35: mov r14, qword ptr [rbp - 0x48]
    r14 = v2831;

    // 0x180adec57: imul rsi, r9
    rsi = v4395;

    // 0x180adec5b: or rcx, r8
    rcx = t26;

    // 0x180adec5e: sete r9b
    r9 = t27;

    // 0x180adec6c: mov r10, rax
    r10 = v4197;

    // 0x180adec6f: xor r10, r8
    r10 = t28;

    // 0x180adec72: imul r10, r8
    r10 = t29;

    // 0x180adec76: mov rcx, r10
    rcx = v4440;

    // 0x180adec79: shr rcx, 0x3c
    rcx = t30;

    // 0x180adec7d: mov r11, r10
    r11 = v4440;

    // 0x180adec80: shr r11, 0x20
    r11 = t31;

    // 0x180adec84: shr r11, cl
    r11 = t32;

    // 0x180adec87: and r9b, r15b
    r9 = t33;

    // 0x180adec8a: xor r11, r10
    r11 = t34;

    // 0x180adec8d: imul r11, r8
    r11 = t35;

    // 0x180adec91: xor r11, rdi
    r11 = t36;

    // 0x180adeca3: sete bl
    rbx = t37;

    // 0x180adecb0: xor rax, r11
    rax = t38;

    // 0x180adecb3: imul rax, r11
    rax = t39;

    // 0x180adecb7: mov rcx, rax
    rcx = v4522;

    // 0x180adecba: shr rcx, 0x3c
    rcx = t40;

    // 0x180adecbe: mov r8, rax
    r8 = v4522;

    // 0x180adecc1: shr r8, 0x20
    r8 = t41;

    // 0x180adecc5: shr r8, cl
    r8 = t42;

    // 0x180adecc8: movzx ecx, r9b
    rcx = t43;

    // 0x180adeccc: and ebx, ecx
    rbx = t44;

    // 0x180adecce: xor r8, rax
    r8 = t45;

    // 0x180adecd1: imul r8, r11
    r8 = t46;

    // 0x180adecd5: xor r8, rdi
    r8 = t47;

    // 0x180adecd8: sub r8, r12
    r8 = t48;

    // 0x180adecdb: sub r8, rsi
    r8 = t49;

    // 0x180adece8: mov r10, r13
    r10 = v3389;

    // 0x180adeceb: xor r10, r9
    r10 = v4597;

    // 0x180adecf2: mov rcx, r10
    rcx = v4608;

    // 0x180adecf9: mov rdi, r10
    rdi = v4608;

    // 0x180aded0d: add rdx, r8
    rdx = t50;

    // 0x180aded21: mov r9, r13
    r9 = v3389;

    // 0x180aded24: xor r9, r8
    r9 = v4658;

    // 0x180aded2b: mov rcx, r9
    rcx = v4669;

    // 0x180aded32: mov r11, r9
    r11 = v4669;

    // 0x180aded5d: mov r9, r13
    r9 = v3389;

    // 0x180aded60: mov r15, r13
    r15 = v3389;

    // 0x180aded63: xor r9, r8
    r9 = v4725;

    // 0x180aded6a: mov rcx, r9
    rcx = v4738;

    // 0x180aded71: mov r11, r9
    r11 = v4738;

    // 0x180aded92: imul rdx, rbx
    rdx = t51;

    // 0x180aded99: mov r13, qword ptr [rbp - 8]
    r13 = v2999;

    // 0x180adeda0: lea r8, [rsi + rdx]
    r8 = t52;

    // 0x180adeda4: add r8, r12
    r8 = t53;

    // 0x180adedb1: sub r9, r8
    r9 = t54;

    // 0x180adedbc: imul r9, rax
    r9 = v4821;

    // 0x180adedd1: mov r14, r15
    r14 = v4729;

    // 0x180adedd4: mov rax, r15
    rax = v4729;

    // 0x180adedde: xor r14, r11
    r14 = v4855;

    // 0x180adede5: mov rcx, r14
    rcx = v4879;

    // 0x180adedec: mov r15, r14
    r15 = v4879;

    // 0x180adee2f: mov r14, rax
    r14 = v4859;

    // 0x180adee32: xor r14, r10
    r14 = v4967;

    // 0x180adee39: mov rcx, r14
    rcx = v4978;

    // 0x180adee40: mov rax, r14
    rax = v4978;

    // 0x180adee5b: mov rcx, rax
    rcx = v5018;

    // 0x180adee64: sub rcx, rdx
    rcx = t55;

    // 0x180adee67: sub rcx, r9
    rcx = t56;

    // 0x180adee74: add rax, rcx
    rax = t57;

    // 0x180adee77: add r8, qword ptr [rbp - 0x70]
    r8 = t58;

    // 0x180adee7b: add r8, r9
    r8 = t59;

    // 0x180adee88: add rcx, r8
    rcx = t60;

    // 0x180adee8f: add rcx, rax
    rcx = v5098;

    // 0x180adee96: mov r13, qword ptr [rbp - 0x10]
    r13 = v2818;

    // 0x180adee9a: mov r15, qword ptr [rbp - 0x40]
    r15 = v3127;

    // 0x180adee9e: sub r13, r15
    r13 = t61;

    // 0x180adeea1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3732;

    // 0x180adeea5: mov rax, rdi
    rax = v5141;

    // 0x180adeeac: mov r10, qword ptr [rbp - 0x28]
    r10 = v3153;

    // 0x180adeeb0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3179;

    // 0x180adeeb4: sub r10, rdx
    r10 = t62;

    // 0x180adeeb7: mov r14, rdi
    r14 = v5141;

    // 0x180adeebe: lea r8, [rdx + r14]
    r8 = v5151;

    // 0x180adeec6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x180adeeca: sub rcx, r8
    rcx = t63;

    // 0x180adeecd: mov r11, qword ptr [rbp - 0x60]
    r11 = v3941;

    // 0x180adeed1: imul rcx, r11
    rcx = v5182;

    // 0x180adeed9: add r14, rcx
    r14 = v5192;

    // 0x180adeedc: sub r10, r14
    r10 = t64;

    // 0x180adeedf: neg r14
    r14 = t65;

    // 0x180adeee2: mov r8, r14
    r8 = v5223;

    // 0x180adeee5: sub r8, rdx
    r8 = t66;

    // 0x180adeee8: mov rcx, rdx
    rcx = v5151;

    // 0x180adeeeb: sub rcx, r15
    rcx = t67;

    // 0x180adeeee: sub rcx, rax
    rcx = v5243;

    // 0x180adeef1: imul rcx, r11
    rcx = v5251;

    // 0x180adeef5: add rcx, rax
    rcx = v5259;

    // 0x180adef10: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x180adef14: lea r9, [rdx + rdi]
    r9 = v5277;

    // 0x180adef18: imul r9, r11
    r9 = v5281;

    // 0x180adef30: mov r11, qword ptr [rbp - 0x68]
    r11 = v4108;

    // 0x180adef3f: sub rdx, rax
    rdx = v5298;

    // 0x180adef4f: mov rax, qword ptr [rbp - 0xa0]
    rax = v4403;

    // 0x180adef56: imul r9, rax
    r9 = v5343;

    // 0x180adef64: imul rdi, rbx
    rdi = t68;

    // 0x180adef6c: or rbx, rax
    rbx = t69;

    // 0x180adef6f: mov rax, r15
    rax = v5131;

    // 0x180adef72: add rax, rcx
    rax = t70;

    // 0x180adef75: sub r13, rcx
    r13 = t71;

    // 0x180adef7c: add rax, r13
    rax = v5408;

    // 0x180adef7f: mov rdi, rax
    rdi = v5428;

    // 0x180adef82: add r13, rcx
    r13 = v5263;

    // 0x180adef8f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2831;

    // 0x180adefba: or rsi, qword ptr [rbp - 0xe8]
    rsi = v2859;

    // 0x180adefc1: add r8, rcx
    r8 = t72;

    // 0x180adefc4: mov rcx, r10
    rcx = v5215;

    // 0x180adefcf: sub r8, rcx
    r8 = v5493;

    // 0x180adefdc: add r15, r8
    r15 = t73;

    // 0x180adefdf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4829;

    // 0x180adefe3: or rsi, rcx
    rsi = v5536;

    // 0x180adefe6: or rsi, r11
    rsi = v5538;

    // 0x180adefe9: or rsi, rbx
    rsi = t74;

    // 0x180adefec: imul r15, rbx
    r15 = t75;

    // 0x180adeff0: mov r11, rbx
    r11 = v5399;

    // 0x180adeff3: or r11, rcx
    r11 = t76;

    // 0x180adeff6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4949;

    // 0x180adeffa: or r11, rcx
    r11 = v5565;

    // 0x180adeffd: neg r13
    r13 = t77;

    // 0x180adf000: imul r13, r11
    r13 = t78;

    // 0x180adf004: add r13, rdi
    r13 = t79;

    // 0x180adf007: mov rdi, qword ptr [rbp - 8]
    rdi = v5110;

    // 0x180adf01e: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3140;

    // 0x180adf02b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3166;

    // 0x180adf032: sub rdi, r13
    rdi = t80;

    // 0x180adf035: sub rdi, rax
    rdi = t81;

    // 0x180adf038: mov rax, rdi
    rax = v5655;

    // 0x180adf045: add rdi, rax
    rdi = t82;

    // 0x180adf048: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3054;

    // 0x180adf04f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3192;

    // 0x180adf056: sub r10, rax
    r10 = t83;

    // 0x180adf059: mov r12, qword ptr [rbp - 0x58]
    r12 = v3732;

    // 0x180adf05d: mov rbx, r12
    rbx = v5687;

    // 0x180adf064: or rsi, rcx
    rsi = v5552;

    // 0x180adf067: imul rdi, rsi
    rdi = t84;

    // 0x180adf06b: add rdi, r8
    rdi = t85;

    // 0x180adf06e: sub r8, rax
    r8 = t86;

    // 0x180adf071: sub r8, rbx
    r8 = v5714;

    // 0x180adf074: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3941;

    // 0x180adf078: imul r8, rcx
    r8 = v5722;

    // 0x180adf07c: add r8, rbx
    r8 = v5732;

    // 0x180adf07f: add rax, r8
    rax = t87;

    // 0x180adf082: mov rbx, r10
    rbx = v5679;

    // 0x180adf085: sub rbx, r8
    rbx = t88;

    // 0x180adf088: mov r10, qword ptr [rbp - 0x68]
    r10 = v4108;

    // 0x180adf090: add rax, rbx
    rax = v5744;

    // 0x180adf093: add rbx, r8
    rbx = v5736;

    // 0x180adf096: neg rbx
    rbx = t89;

    // 0x180adf099: imul rbx, r11
    rbx = t90;

    // 0x180adf09d: add rbx, rax
    rbx = t91;

    // 0x180adf0a0: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x180adf0b5: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3114;

    // 0x180adf0bc: sub rbx, r13
    rbx = t92;

    // 0x180adf0c2: sub rbx, r9
    rbx = t93;

    // 0x180adf0c5: mov r9, rbx
    r9 = v5845;

    // 0x180adf0d2: add rbx, r9
    rbx = t94;

    // 0x180adf0d5: imul rbx, rsi
    rbx = t95;

    // 0x180adf0e7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3101;

    // 0x180adf0ee: mov rax, qword ptr [rbp - 0x98]
    rax = v4729;

    // 0x180adf0f5: sub r9, rax
    r9 = v5875;

    // 0x180adf0fc: add rbx, r8
    rbx = t96;

    // 0x180adf0ff: sub r8, rax
    r8 = v5837;

    // 0x180adf102: sub r8, r12
    r8 = v5899;

    // 0x180adf105: imul r8, rcx
    r8 = v5907;

    // 0x180adf109: add r8, r12
    r8 = v5915;

    // 0x180adf10c: sub r9, r8
    r9 = t97;

    // 0x180adf113: add rax, r8
    rax = v5919;

    // 0x180adf116: add rax, r9
    rax = v5939;

    // 0x180adf119: add r9, r8
    r9 = v5919;

    // 0x180adf11f: imul r9, r11
    r9 = t98;

    // 0x180adf123: add r9, rax
    r9 = t99;

    // 0x180adf126: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x180adf13a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4137;

    // 0x180adf141: mov rax, qword ptr [rbp - 0x90]
    rax = v5018;

    // 0x180adf158: mov r10, qword ptr [rbp - 0x78]
    r10 = v5384;

    // 0x180adf15c: sub rdx, r10
    rdx = t100;

    // 0x180adf169: add rcx, rdx
    rcx = t101;

    // 0x180adf16c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4829;

    // 0x180adf170: imul rcx, rbx
    rcx = v6041;

    // 0x180adf174: sub rdx, rcx
    rdx = t102;

    // 0x180adf181: add r11, rdx
    r11 = t103;

    // 0x180adf184: mov rax, qword ptr [rbp - 0x38]
    rax = v4949;

    // 0x180adf190: or rax, rbx
    rax = v6049;

    // 0x180adf193: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5503;

    // 0x180adf197: sub r14, rdx
    r14 = v5223;

    // 0x180adf19a: sub r14, r15
    r14 = t104;

    // 0x180adf19d: imul r14, rax
    r14 = v6100;

    // 0x180adf1a1: mov rax, qword ptr [rbp - 0x30]
    rax = v5192;

    // 0x180adf1a5: add rax, qword ptr [rbp - 0x10]
    rax = t105;

    // 0x180adf1a9: add rax, rdx
    rax = v6114;

    // 0x180adf1ac: add rax, r15
    rax = t106;

    // 0x180adf1af: add rax, r14
    rax = t107;

    // 0x180adf1c2: mov rdx, r9
    rdx = v6007;

    // 0x180adf1d6: add rax, r8
    rax = v6180;

    // 0x180adf1e1: add rsi, qword ptr [rbp - 0xe0]
    rsi = v3036;

    // 0x180adf1ec: add rsi, qword ptr [rbp - 0x88]
    rsi = v6215;

    // 0x180adf1f7: add rsi, r10
    rsi = t108;

    // 0x180adf1fa: add rsi, rcx
    rsi = t109;

    // 0x180adf1fd: add rsi, r11
    rsi = v6247;

    // 0x180adf20a: add rax, rsi
    rax = t110;

    // 0x180adf20d: add rax, qword ptr [rbp - 8]
    rax = t111;

    // 0x180adf218: pop rbp
    rbp = v2057;

    // 0x1804083e1: mov rsp, r12
    rsp = v5983;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5593;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5796;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5975;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5891;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6138;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5706;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6323;

    // 0x18014a178: mov rax, rcx
    rax = v6321;

    // 0x18014a185: mov rsi, rcx
    rsi = v6321;

    // 0x18014a188: imul rsi, r11
    rsi = t112;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6429;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t113;

    // 0x18014a193: mov rcx, rsi
    rcx = v6429;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t114;

    // 0x18014a19a: shr rdx, cl
    rdx = t115;

    // 0x18014a19d: xor rdx, rsi
    rdx = t116;

    // 0x18014a1a0: imul rdx, r11
    rdx = t117;

    // 0x18014a1a4: xor rdx, rax
    rdx = t118;

    // 0x18014a1b1: imul rax, rdx
    rax = t119;

    // 0x18014a1bf: xor rcx, rax
    rcx = t120;

    // 0x18014a1d1: imul rdx, rax
    rdx = t121;

    // 0x18014a1df: xor rsi, rdx
    rsi = t122;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6484;

    // 0x18014a1ea: mov rax, r11
    rax = v6514;

    // 0x18014a1ed: mul r10
    rax = t123;
    rdx = t124;

    // 0x18014a1f0: div r8
    rax = t125;
    rdx = t126;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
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
    *(uint8_t*)0x7fff001fee7f = t134;
    *(uint8_t*)0x7fff001fee7e = t135;
    *(uint8_t*)0x7fff001fee7d = t136;
    *(uint8_t*)0x7fff001fee7c = t137;
    *(uint8_t*)0x7fff001fee7b = t138;
    *(uint8_t*)0x7fff001fee7a = t139;
    *(uint8_t*)0x7fff001fee79 = t140;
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
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001feebf = t148;
    *(uint8_t*)0x7fff001feebe = t149;
    *(uint8_t*)0x7fff001feebd = t150;
    *(uint8_t*)0x7fff001feebc = t151;
    *(uint8_t*)0x7fff001feebb = t152;
    *(uint8_t*)0x7fff001feeba = t153;
    *(uint8_t*)0x7fff001feeb9 = t154;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t155;
    *(uint8_t*)0x7fff001feec6 = t156;
    *(uint8_t*)0x7fff001feec5 = t157;
    *(uint8_t*)0x7fff001feec4 = t158;
    *(uint8_t*)0x7fff001feec3 = t159;
    *(uint8_t*)0x7fff001feec2 = t160;
    *(uint8_t*)0x7fff001feec1 = t161;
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
    *(uint8_t*)0x7fff001feee7 = t162;
    *(uint8_t*)0x7fff001feee6 = t163;
    *(uint8_t*)0x7fff001feee5 = t164;
    *(uint8_t*)0x7fff001feee4 = t165;
    *(uint8_t*)0x7fff001feee3 = t166;
    *(uint8_t*)0x7fff001feee2 = t167;
    *(uint8_t*)0x7fff001feee1 = t168;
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
    *(uint8_t*)0x7fff001feeff = t169;
    *(uint8_t*)0x7fff001feefe = t170;
    *(uint8_t*)0x7fff001feefd = t171;
    *(uint8_t*)0x7fff001feefc = t172;
    *(uint8_t*)0x7fff001feefb = t173;
    *(uint8_t*)0x7fff001feefa = t174;
    *(uint8_t*)0x7fff001feef9 = t175;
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
    *(uint8_t*)0x7fff001fef0f = t176;
    *(uint8_t*)0x7fff001fef0e = t177;
    *(uint8_t*)0x7fff001fef0d = t178;
    *(uint8_t*)0x7fff001fef0c = t179;
    *(uint8_t*)0x7fff001fef0b = t180;
    *(uint8_t*)0x7fff001fef0a = t181;
    *(uint8_t*)0x7fff001fef09 = t182;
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
    *(uint8_t*)0x7fff001fef37 = t183;
    *(uint8_t*)0x7fff001fef36 = t184;
    *(uint8_t*)0x7fff001fef35 = t185;
    *(uint8_t*)0x7fff001fef34 = t186;
    *(uint8_t*)0x7fff001fef33 = t187;
    *(uint8_t*)0x7fff001fef32 = t188;
    *(uint8_t*)0x7fff001fef31 = t189;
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
    *(uint8_t*)0x7fff001fef67 = t190;
    *(uint8_t*)0x7fff001fef66 = t191;
    *(uint8_t*)0x7fff001fef65 = t192;
    *(uint8_t*)0x7fff001fef64 = t193;
    *(uint8_t*)0x7fff001fef63 = t194;
    *(uint8_t*)0x7fff001fef62 = t195;
    *(uint8_t*)0x7fff001fef61 = t196;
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
    *(uint8_t*)0x7fff001fef7f = t197;
    *(uint8_t*)0x7fff001fef7e = t198;
    *(uint8_t*)0x7fff001fef7d = t199;
    *(uint8_t*)0x7fff001fef7c = t200;
    *(uint8_t*)0x7fff001fef7b = t201;
    *(uint8_t*)0x7fff001fef7a = t202;
    *(uint8_t*)0x7fff001fef79 = t203;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t204;
    *(uint8_t*)0x7fff001fefbe = t205;
    *(uint8_t*)0x7fff001fefbd = t206;
    *(uint8_t*)0x7fff001fefbc = t207;
    *(uint8_t*)0x7fff001fefbb = t208;
    *(uint8_t*)0x7fff001fefba = t209;
    *(uint8_t*)0x7fff001fefb9 = t210;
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

    // 0x1803af326: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180172ac2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180172ad3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ade6b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t204;
    *(uint8_t*)0x7fff001fee36 = t205;
    *(uint8_t*)0x7fff001fee35 = t206;
    *(uint8_t*)0x7fff001fee34 = t207;
    *(uint8_t*)0x7fff001fee33 = t208;
    *(uint8_t*)0x7fff001fee32 = t209;
    *(uint8_t*)0x7fff001fee31 = t210;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ade6c4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa7;
    *(uint8_t*)0x7fff001fedc6 = 0x8b;
    *(uint8_t*)0x7fff001fedc5 = 0x41;
    *(uint8_t*)0x7fff001fedc4 = 0xcd;
    *(uint8_t*)0x7fff001fedc3 = 0x73;
    *(uint8_t*)0x7fff001fedc2 = 0xf2;
    *(uint8_t*)0x7fff001fedc1 = 0x33;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x180ade6cd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t211;
    *(uint8_t*)0x7fff001fee06 = t212;
    *(uint8_t*)0x7fff001fee05 = t213;
    *(uint8_t*)0x7fff001fee04 = t214;
    *(uint8_t*)0x7fff001fee03 = t215;
    *(uint8_t*)0x7fff001fee02 = t216;
    *(uint8_t*)0x7fff001fee01 = t217;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x180ade6d6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x180ade6fb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x91ce64045e3c12e7;

    // 0x180ade701: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2859;

    // 0x180ade714: cmp r10, rax
    *(bytes<0>*)<sym> = 0x91ce64045e3c12e8;

    // 0x180ade748: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x3a7d822693128d76;

    // 0x180ade780: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x1ffa4c65d0550726;

    // 0x180ade7ba: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t225;
    *(uint8_t*)0x7fff001fed6e = t226;
    *(uint8_t*)0x7fff001fed6d = t227;
    *(uint8_t*)0x7fff001fed6c = t228;
    *(uint8_t*)0x7fff001fed6b = t229;
    *(uint8_t*)0x7fff001fed6a = t230;
    *(uint8_t*)0x7fff001fed69 = t231;
    *(uint64_t*)0x7fff001fed68 = v3054;

    // 0x180ade7c5: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2999;

    // 0x180ade7cc: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x180ade7d8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t232;
    *(uint8_t*)0x7fff001fed5e = t233;
    *(uint8_t*)0x7fff001fed5d = t234;
    *(uint8_t*)0x7fff001fed5c = t235;
    *(uint8_t*)0x7fff001fed5b = t236;
    *(uint8_t*)0x7fff001fed5a = t237;
    *(uint8_t*)0x7fff001fed59 = t238;
    *(uint64_t*)0x7fff001fed58 = v3101;

    // 0x180ade7e7: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t239;
    *(uint8_t*)0x7fff001fed66 = t240;
    *(uint8_t*)0x7fff001fed65 = t241;
    *(uint8_t*)0x7fff001fed64 = t242;
    *(uint8_t*)0x7fff001fed63 = t243;
    *(uint8_t*)0x7fff001fed62 = t244;
    *(uint8_t*)0x7fff001fed61 = t245;
    *(uint64_t*)0x7fff001fed60 = v3114;

    // 0x180ade7f6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t246;
    *(uint8_t*)0x7fff001fedf6 = t247;
    *(uint8_t*)0x7fff001fedf5 = t248;
    *(uint8_t*)0x7fff001fedf4 = t249;
    *(uint8_t*)0x7fff001fedf3 = t250;
    *(uint8_t*)0x7fff001fedf2 = t251;
    *(uint8_t*)0x7fff001fedf1 = t252;
    *(uint64_t*)0x7fff001fedf0 = v3127;

    // 0x180ade802: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3140;

    // 0x180ade811: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t253;
    *(uint8_t*)0x7fff001fee0e = t254;
    *(uint8_t*)0x7fff001fee0d = t255;
    *(uint8_t*)0x7fff001fee0c = t256;
    *(uint8_t*)0x7fff001fee0b = t257;
    *(uint8_t*)0x7fff001fee0a = t258;
    *(uint8_t*)0x7fff001fee09 = t259;
    *(uint64_t*)0x7fff001fee08 = v3153;

    // 0x180ade81d: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t260;
    *(uint8_t*)0x7fff001fed86 = t261;
    *(uint8_t*)0x7fff001fed85 = t262;
    *(uint8_t*)0x7fff001fed84 = t263;
    *(uint8_t*)0x7fff001fed83 = t264;
    *(uint8_t*)0x7fff001fed82 = t265;
    *(uint8_t*)0x7fff001fed81 = t266;
    *(uint64_t*)0x7fff001fed80 = v3166;

    // 0x180ade82c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3179;

    // 0x180ade838: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t267;
    *(uint8_t*)0x7fff001fed76 = t268;
    *(uint8_t*)0x7fff001fed75 = t269;
    *(uint8_t*)0x7fff001fed74 = t270;
    *(uint8_t*)0x7fff001fed73 = t271;
    *(uint8_t*)0x7fff001fed72 = t272;
    *(uint8_t*)0x7fff001fed71 = t273;
    *(uint64_t*)0x7fff001fed70 = v3192;

    // 0x180ade851: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x180330faf = 0x0;
    *(uint8_t*)0x180330fae = 0x0;
    *(uint8_t*)0x180330fad = 0x0;
    *(uint8_t*)0x180330fac = 0x0;
    *(uint8_t*)0x180330fab = 0x0;
    *(uint8_t*)0x180330faa = 0x0;
    *(uint8_t*)0x180330fa9 = 0x0;
    *(uint64_t*)0x180330fa8 = v3205;

    // 0x180ade86c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3036;

    // 0x180ade8bb: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xee;
    *(uint8_t*)0x7fff001fedee = 0xa8;
    *(uint8_t*)0x7fff001feded = 0x65;
    *(uint8_t*)0x7fff001fedec = 0x88;
    *(uint8_t*)0x7fff001fedeb = 0x3a;
    *(uint8_t*)0x7fff001fedea = 0x17;
    *(uint8_t*)0x7fff001fede9 = 0xbe;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x180adea10: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbfccdad038774c9;

    // 0x180adea1e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3732;

    // 0x180adeacf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3941;

    // 0x180adeb2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x30b80ed421197c12;

    // 0x180adeb5b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4108;

    // 0x180adeb69: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x3a;
    *(uint8_t*)0x7fff001fed8e = 0xc;
    *(uint8_t*)0x7fff001fed8d = 0xb;
    *(uint8_t*)0x7fff001fed8c = 0x17;
    *(uint8_t*)0x7fff001fed8b = 0x87;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0x9e;
    *(uint64_t*)0x7fff001fed88 = v4137;

    // 0x180adec50: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4403;

    // 0x180adeca0: cmp r11, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x180adecc8: movzx ecx, r9b
    *(bytes<0>*)<sym> = t275;
    *(bytes<0>*)<sym> = t276;

    // 0x180adeccc: and ebx, ecx
    *(bytes<0>*)<sym> = t277;

    // 0x180adedb8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4829;

    // 0x180adedd7: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4729;

    // 0x180adee0d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc06cac08ce24898e;

    // 0x180adee21: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4949;

    // 0x180adee54: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xa4;
    *(uint8_t*)0x7fff001feda6 = 0xa0;
    *(uint8_t*)0x7fff001feda5 = 0x10;
    *(uint8_t*)0x7fff001feda4 = 0xf6;
    *(uint8_t*)0x7fff001feda3 = 0x55;
    *(uint8_t*)0x7fff001feda2 = 0x6a;
    *(uint8_t*)0x7fff001feda1 = 0x3e;
    *(uint64_t*)0x7fff001feda0 = v5018;

    // 0x180adee92: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t278;
    *(uint8_t*)0x7fff001fee2e = t279;
    *(uint8_t*)0x7fff001fee2d = t280;
    *(uint8_t*)0x7fff001fee2c = t281;
    *(uint8_t*)0x7fff001fee2b = t282;
    *(uint8_t*)0x7fff001fee2a = t283;
    *(uint8_t*)0x7fff001fee29 = t284;
    *(uint64_t*)0x7fff001fee28 = v5110;

    // 0x180adeec2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v5167;

    // 0x180adeed5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t285;
    *(uint8_t*)0x7fff001fee06 = t286;
    *(uint8_t*)0x7fff001fee05 = t287;
    *(uint8_t*)0x7fff001fee04 = t288;
    *(uint8_t*)0x7fff001fee03 = t289;
    *(uint8_t*)0x7fff001fee02 = t290;
    *(uint8_t*)0x7fff001fee01 = t291;
    *(uint64_t*)0x7fff001fee00 = v5192;

    // 0x180adef1c: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x13;
    *(uint8_t*)0x7fff001fee1e = 0x16;
    *(uint8_t*)0x7fff001fee1d = 0x77;
    *(uint8_t*)0x7fff001fee1c = 0x83;
    *(uint8_t*)0x7fff001fee1b = 0x18;
    *(uint8_t*)0x7fff001fee1a = 0x34;
    *(uint8_t*)0x7fff001fee19 = 0x18;
    *(uint64_t*)0x7fff001fee18 = v5283;

    // 0x180adef38: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5318;

    // 0x180adef5a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x2a;
    *(uint8_t*)0x7fff001fedb6 = 0x86;
    *(uint8_t*)0x7fff001fedb5 = 0x7a;
    *(uint8_t*)0x7fff001fedb4 = 0x6c;
    *(uint8_t*)0x7fff001fedb3 = 0x9e;
    *(uint8_t*)0x7fff001fedb2 = 0xe8;
    *(uint8_t*)0x7fff001fedb1 = 0x1b;
    *(uint64_t*)0x7fff001fedb0 = v5353;

    // 0x180adef68: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t292;
    *(uint8_t*)0x7fff001fedbe = t293;
    *(uint8_t*)0x7fff001fedbd = t294;
    *(uint8_t*)0x7fff001fedbc = t295;
    *(uint8_t*)0x7fff001fedbb = t296;
    *(uint8_t*)0x7fff001fedba = t297;
    *(uint8_t*)0x7fff001fedb9 = t298;
    *(uint64_t*)0x7fff001fedb8 = v5384;

    // 0x180adefcb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5503;

    // 0x180adf00b: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t299;
    *(uint8_t*)0x7fff001fee46 = t300;
    *(uint8_t*)0x7fff001fee45 = t301;
    *(uint8_t*)0x7fff001fee44 = t302;
    *(uint8_t*)0x7fff001fee43 = t303;
    *(uint8_t*)0x7fff001fee42 = t304;
    *(uint8_t*)0x7fff001fee41 = t305;
    *(uint64_t*)0x7fff001fee40 = v5601;

    // 0x180adf00f: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t306;
    *(uint8_t*)0x7fff001fee7e = t307;
    *(uint8_t*)0x7fff001fee7d = t308;
    *(uint8_t*)0x7fff001fee7c = t309;
    *(uint8_t*)0x7fff001fee7b = t310;
    *(uint8_t*)0x7fff001fee7a = t311;
    *(uint8_t*)0x7fff001fee79 = t312;
    *(uint64_t*)0x7fff001fee78 = v5593;

    // 0x180adf0a4: mov qword ptr [rax + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t313;
    *(uint8_t*)0x7fff001feebe = t314;
    *(uint8_t*)0x7fff001feebd = t315;
    *(uint8_t*)0x7fff001feebc = t316;
    *(uint8_t*)0x7fff001feebb = t317;
    *(uint8_t*)0x7fff001feeba = t318;
    *(uint8_t*)0x7fff001feeb9 = t319;
    *(uint64_t*)0x7fff001feeb8 = v5796;

    // 0x180adf12a: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t320;
    *(uint8_t*)0x7fff001feec6 = t321;
    *(uint8_t*)0x7fff001feec5 = t322;
    *(uint8_t*)0x7fff001feec4 = t323;
    *(uint8_t*)0x7fff001feec3 = t324;
    *(uint8_t*)0x7fff001feec2 = t325;
    *(uint8_t*)0x7fff001feec1 = t326;
    *(uint64_t*)0x7fff001feec0 = v5975;

    // 0x180adf132: mov qword ptr [r12 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t327;
    *(uint8_t*)0x7fff001feee6 = t328;
    *(uint8_t*)0x7fff001feee5 = t329;
    *(uint8_t*)0x7fff001feee4 = t330;
    *(uint8_t*)0x7fff001feee3 = t331;
    *(uint8_t*)0x7fff001feee2 = t332;
    *(uint8_t*)0x7fff001feee1 = t333;
    *(uint64_t*)0x7fff001feee0 = v5891;

    // 0x180adf1b2: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t334;
    *(uint8_t*)0x7fff001fef0e = t335;
    *(uint8_t*)0x7fff001fef0d = t336;
    *(uint8_t*)0x7fff001fef0c = t337;
    *(uint8_t*)0x7fff001fef0b = t338;
    *(uint8_t*)0x7fff001fef0a = t339;
    *(uint8_t*)0x7fff001fef09 = t340;
    *(uint64_t*)0x7fff001fef08 = v6138;

    // 0x180adf1ba: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t341;
    *(uint8_t*)0x7fff001fef36 = t342;
    *(uint8_t*)0x7fff001fef35 = t343;
    *(uint8_t*)0x7fff001fef34 = t344;
    *(uint8_t*)0x7fff001fef33 = t345;
    *(uint8_t*)0x7fff001fef32 = t346;
    *(uint8_t*)0x7fff001fef31 = t347;
    *(uint64_t*)0x7fff001fef30 = v5706;

    // 0x180adf1d9: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0xec;
    *(uint8_t*)0x7fff001fefdd = 0x79;
    *(uint8_t*)0x7fff001fefdc = 0x9;
    *(uint8_t*)0x7fff001fefdb = 0x61;
    *(uint8_t*)0x7fff001fefda = 0xe5;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v6188;

    // 0x1804083e4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x1804083e9;

    // 0x1804083f1: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x1804083f6;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t348;
    *(uint8_t*)0x7fff001feff6 = t349;
    *(uint8_t*)0x7fff001feff5 = t350;
    *(uint8_t*)0x7fff001feff4 = t351;
    *(uint8_t*)0x7fff001feff3 = t352;
    *(uint8_t*)0x7fff001feff2 = t353;
    *(uint8_t*)0x7fff001feff1 = t354;
    *(uint64_t*)0x7fff001feff0 = v6349;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t355;
    *(uint8_t*)0x7fff001fefee = t356;
    *(uint8_t*)0x7fff001fefed = t357;
    *(uint8_t*)0x7fff001fefec = t358;
    *(uint8_t*)0x7fff001fefeb = t359;
    *(uint8_t*)0x7fff001fefea = t360;
    *(uint8_t*)0x7fff001fefe9 = t361;
    *(uint64_t*)0x7fff001fefe8 = v6307;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t362;
    *(uint8_t*)0x7fff001fefe6 = t363;
    *(uint8_t*)0x7fff001fefe5 = t364;
    *(uint8_t*)0x7fff001fefe4 = t365;
    *(uint8_t*)0x7fff001fefe3 = t366;
    *(uint8_t*)0x7fff001fefe2 = t367;
    *(uint8_t*)0x7fff001fefe1 = t368;
    *(uint64_t*)0x7fff001fefe0 = v6341;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6335;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t369;
```
