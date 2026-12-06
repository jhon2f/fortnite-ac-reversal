# Devirtualized pseudocode — chain bdll_1803f1d49

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f1d49` |
| seed | `0x545733e2347505db` |
| insns_emulated | `992` |
| expected_insns | `900` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 1139 |
| stmts after lifting | 2023 |
| constant-only writes before fold | 1235 |
| constant-only writes after fold  | 1235 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 580 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x9f37ac59fca8b1c3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2820)
    t2 = -(v3148)
    t3 = (v3304 + v3366)
    t4 = (v3306 + v3366)
    t5 = (v3532 - v3308)
    t6 = concat(extract<63:8>(v3148), 0x0)
    t7 = concat(extract<63:8>(v3148), 0x1)
    t8 = (v3974 - v3308)
    t9 = (v4005 + v4001)
   t10 = (v4060 + v4012)
   t11 = (v5582 + v5601)
   t12 = (v5615 - v5601)
   t13 = -(v5601)
   t14 = (v5406 - v5601)
   t15 = (v5607 + v5647)
   t16 = (v5627 - v5647)
   t17 = (v5643 - v5647)
   t18 = (v5683 + v5709)
   t19 = (v5699 - v5709)
   t20 = (v5767 - v5765)
   t21 = (v5849 - v5765)
   t22 = (v5851 - v5792)
   t23 = (v5867 + v5792)
   t24 = (v5765 + v5873)
   t25 = (v5769 - v5873)
   t26 = -(v5873)
   t27 = (v5911 + v5937)
   t28 = (v5927 - v5937)
   t29 = (v5969 * v5971)
   t30 = (v5973 - v5977)
   t31 = -(v5991)
   t32 = (v6024 - v5991)
   t33 = (v6034 - v5991)
   t34 = (v6044 - v5991)
   t35 = (v5991 + v6009)
   t36 = (v6026 - v6009)
   t37 = (v6036 - v6009)
   t38 = (v6046 - v6009)
   t39 = (v6062 + v6086)
   t40 = (v6054 + v6096)
   t41 = (v6070 - v6096)
   t42 = (v6078 - v6096)
   t43 = (v6130 + v6156)
   t44 = (v6146 - v6156)
   t45 = (v6190 - v5820)
   t46 = (v6192 - v6015)
   t47 = (v6208 + v6200)
   t48 = concat(extract<63:8>(v5961), 0x1)
   t49 = concat(extract<63:8>(v5961), 0x0)
   t50 = (v6330 + v6361)
   t51 = (v6384 - v6386)
   t52 = (v6386 + v6398)
   t53 = (v6412 - v6402)
   t54 = (v6398 + v6422)
   t55 = (v6422 + v6402)
   t56 = -(v6428)
   t57 = (v6458 - v6436)
   t58 = (v6476 - v6494)
   t59 = (v6484 + v6494)
   t60 = (v6537 - v3215)
   t61 = (v6539 - v5800)
   t62 = (v6555 + v6547)
   t63 = (v6565 + v5830)
   t64 = zext<?>(v6590)
   t65 = zext<?>(v6593)
   t66 = (v6601 * v6594)
   t67 = zext<?>(v6607)
   t68 = (v6608 * 0x47f3026d)
   t69 = (v6615 + v6603)
   t70 = zext<?>(v6627)
   t71 = zext<?>(v6630)
   t72 = (v6631 * 0x2)
   t73 = (v6628 + v6649)
   t74 = (v6659 - v6647)
   t75 = concat(0x0, ((v6678 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6694)
   t77 = (v6703 & v6661)
   t78 = (v6695 << 0x2a)
   t79 = (v6705 | v6712)
   t80 = -(v6719)
   t81 = -(v6748)
   t82 = (v6928 - v6748)
   t83 = (v6748 + v6920)
   t84 = (v6935 - v6920)
   t85 = (v6959 + v6951)
   t86 = (v6969 + v6943)
   t87 = (v7441 * v7439)
   t88 = (v7447 >> 0x20)
   t89 = (v7456 >> 0x3c)
   t90 = (v7449 >> (zext<64>(extract<7:0>(v7458)) & 0x3f))
   t91 = (v7465 ^ v7443)
   t92 = (v7472 * v7439)
   t93 = (v7479 ^ v7437)
   t94 = (v7490 * v7483)
   t95 = (v7496 ^ v7492)
   t96 = (v7483 * v7513)
   t97 = (v7519 ^ v7515)
   t98 = (v7538 * v7435)
   t99 = extract<127:64>((zext<?>(v7538) * zext<?>(v7435)))
  t100 = extract<63:0>(bvudiv(concat(v7541, v7540), zext<?>(v7327)))
  t101 = extract<63:0>(bvurem(concat(v7541, v7540), zext<?>(v7327)))
  t102 = extract<63:56>(v2059)
  t103 = extract<55:48>(v2059)
  t104 = extract<47:40>(v2059)
  t105 = extract<39:32>(v2059)
  t106 = extract<31:24>(v2059)
  t107 = extract<23:16>(v2059)
  t108 = extract<15:8>(v2059)
  t109 = extract<63:56>(v2050)
  t110 = extract<55:48>(v2050)
  t111 = extract<47:40>(v2050)
  t112 = extract<39:32>(v2050)
  t113 = extract<31:24>(v2050)
  t114 = extract<23:16>(v2050)
  t115 = extract<15:8>(v2050)
  t116 = extract<63:56>(v2056)
  t117 = extract<55:48>(v2056)
  t118 = extract<47:40>(v2056)
  t119 = extract<39:32>(v2056)
  t120 = extract<31:24>(v2056)
  t121 = extract<23:16>(v2056)
  t122 = extract<15:8>(v2056)
  t123 = extract<63:56>(v2048)
  t124 = extract<55:48>(v2048)
  t125 = extract<47:40>(v2048)
  t126 = extract<39:32>(v2048)
  t127 = extract<31:24>(v2048)
  t128 = extract<23:16>(v2048)
  t129 = extract<15:8>(v2048)
  t130 = extract<63:56>(v2049)
  t131 = extract<55:48>(v2049)
  t132 = extract<47:40>(v2049)
  t133 = extract<39:32>(v2049)
  t134 = extract<31:24>(v2049)
  t135 = extract<23:16>(v2049)
  t136 = extract<15:8>(v2049)
  t137 = extract<63:56>(v2055)
  t138 = extract<55:48>(v2055)
  t139 = extract<47:40>(v2055)
  t140 = extract<39:32>(v2055)
  t141 = extract<31:24>(v2055)
  t142 = extract<23:16>(v2055)
  t143 = extract<15:8>(v2055)
  t144 = extract<63:56>(v2054)
  t145 = extract<55:48>(v2054)
  t146 = extract<47:40>(v2054)
  t147 = extract<39:32>(v2054)
  t148 = extract<31:24>(v2054)
  t149 = extract<23:16>(v2054)
  t150 = extract<15:8>(v2054)
  t151 = extract<63:56>(v2051)
  t152 = extract<55:48>(v2051)
  t153 = extract<47:40>(v2051)
  t154 = extract<39:32>(v2051)
  t155 = extract<31:24>(v2051)
  t156 = extract<23:16>(v2051)
  t157 = extract<15:8>(v2051)
  t158 = extract<63:56>(v2247)
  t159 = extract<55:48>(v2247)
  t160 = extract<47:40>(v2247)
  t161 = extract<39:32>(v2247)
  t162 = extract<31:24>(v2247)
  t163 = extract<23:16>(v2247)
  t164 = extract<15:8>(v2247)
  t165 = extract<63:56>(v2058)
  t166 = extract<55:48>(v2058)
  t167 = extract<47:40>(v2058)
  t168 = extract<39:32>(v2058)
  t169 = extract<31:24>(v2058)
  t170 = extract<23:16>(v2058)
  t171 = extract<15:8>(v2058)
  t172 = extract<63:56>(v2053)
  t173 = extract<55:48>(v2053)
  t174 = extract<47:40>(v2053)
  t175 = extract<39:32>(v2053)
  t176 = extract<31:24>(v2053)
  t177 = extract<23:16>(v2053)
  t178 = extract<15:8>(v2053)
  t179 = extract<63:56>(v2057)
  t180 = extract<55:48>(v2057)
  t181 = extract<47:40>(v2057)
  t182 = extract<39:32>(v2057)
  t183 = extract<31:24>(v2057)
  t184 = extract<23:16>(v2057)
  t185 = extract<15:8>(v2057)
  t186 = extract<63:56>(v2792)
  t187 = extract<55:48>(v2792)
  t188 = extract<47:40>(v2792)
  t189 = extract<39:32>(v2792)
  t190 = extract<31:24>(v2792)
  t191 = extract<23:16>(v2792)
  t192 = extract<15:8>(v2792)
  t193 = extract<63:56>(v3135)
  t194 = extract<55:48>(v3135)
  t195 = extract<47:40>(v3135)
  t196 = extract<39:32>(v3135)
  t197 = extract<31:24>(v3135)
  t198 = extract<23:16>(v3135)
  t199 = extract<15:8>(v3135)
  t200 = extract<63:56>(v3176)
  t201 = extract<55:48>(v3176)
  t202 = extract<47:40>(v3176)
  t203 = extract<39:32>(v3176)
  t204 = extract<31:24>(v3176)
  t205 = extract<23:16>(v3176)
  t206 = extract<15:8>(v3176)
  t207 = extract<63:56>(v3189)
  t208 = extract<55:48>(v3189)
  t209 = extract<47:40>(v3189)
  t210 = extract<39:32>(v3189)
  t211 = extract<31:24>(v3189)
  t212 = extract<23:16>(v3189)
  t213 = extract<15:8>(v3189)
  t214 = extract<63:56>(v3202)
  t215 = extract<55:48>(v3202)
  t216 = extract<47:40>(v3202)
  t217 = extract<39:32>(v3202)
  t218 = extract<31:24>(v3202)
  t219 = extract<23:16>(v3202)
  t220 = extract<15:8>(v3202)
  t221 = extract<63:56>(v3228)
  t222 = extract<55:48>(v3228)
  t223 = extract<47:40>(v3228)
  t224 = extract<39:32>(v3228)
  t225 = extract<31:24>(v3228)
  t226 = extract<23:16>(v3228)
  t227 = extract<15:8>(v3228)
  t228 = extract<63:56>(v3241)
  t229 = extract<55:48>(v3241)
  t230 = extract<47:40>(v3241)
  t231 = extract<39:32>(v3241)
  t232 = extract<31:24>(v3241)
  t233 = extract<23:16>(v3241)
  t234 = extract<15:8>(v3241)
  t235 = extract<63:56>(v3254)
  t236 = extract<55:48>(v3254)
  t237 = extract<47:40>(v3254)
  t238 = extract<39:32>(v3254)
  t239 = extract<31:24>(v3254)
  t240 = extract<23:16>(v3254)
  t241 = extract<15:8>(v3254)
  t242 = extract<63:56>(v3267)
  t243 = extract<55:48>(v3267)
  t244 = extract<47:40>(v3267)
  t245 = extract<39:32>(v3267)
  t246 = extract<31:24>(v3267)
  t247 = extract<23:16>(v3267)
  t248 = extract<15:8>(v3267)
  t249 = extract<63:56>(v3148)
  t250 = extract<55:48>(v3148)
  t251 = extract<47:40>(v3148)
  t252 = extract<39:32>(v3148)
  t253 = extract<31:24>(v3148)
  t254 = extract<23:16>(v3148)
  t255 = extract<15:8>(v3148)
  t256 = extract<63:56>(v3366)
  t257 = extract<55:48>(v3366)
  t258 = extract<47:40>(v3366)
  t259 = extract<39:32>(v3366)
  t260 = extract<31:24>(v3366)
  t261 = extract<23:16>(v3366)
  t262 = extract<15:8>(v3366)
  t263 = extract<63:56>(v3385)
  t264 = extract<55:48>(v3385)
  t265 = extract<47:40>(v3385)
  t266 = extract<39:32>(v3385)
  t267 = extract<31:24>(v3385)
  t268 = extract<23:16>(v3385)
  t269 = extract<15:8>(v3385)
  t270 = extract<63:56>(v3404)
  t271 = extract<55:48>(v3404)
  t272 = extract<47:40>(v3404)
  t273 = extract<39:32>(v3404)
  t274 = extract<31:24>(v3404)
  t275 = extract<23:16>(v3404)
  t276 = extract<15:8>(v3404)
  t277 = extract<63:56>(v5746)
  t278 = extract<55:48>(v5746)
  t279 = extract<47:40>(v5746)
  t280 = extract<39:32>(v5746)
  t281 = extract<31:24>(v5746)
  t282 = extract<23:16>(v5746)
  t283 = extract<15:8>(v5746)
  t284 = extract<63:56>(v6293)
  t285 = extract<55:48>(v6293)
  t286 = extract<47:40>(v6293)
  t287 = extract<39:32>(v6293)
  t288 = extract<31:24>(v6293)
  t289 = extract<23:16>(v6293)
  t290 = extract<15:8>(v6293)
  t291 = extract<63:56>(v5961)
  t292 = extract<55:48>(v5961)
  t293 = extract<47:40>(v5961)
  t294 = extract<39:32>(v5961)
  t295 = extract<31:24>(v5961)
  t296 = extract<23:16>(v5961)
  t297 = extract<15:8>(v5961)
  t298 = extract<63:56>(v6182)
  t299 = extract<55:48>(v6182)
  t300 = extract<47:40>(v6182)
  t301 = extract<39:32>(v6182)
  t302 = extract<31:24>(v6182)
  t303 = extract<23:16>(v6182)
  t304 = extract<15:8>(v6182)
  t305 = extract<63:56>(v6365)
  t306 = extract<55:48>(v6365)
  t307 = extract<47:40>(v6365)
  t308 = extract<39:32>(v6365)
  t309 = extract<31:24>(v6365)
  t310 = extract<23:16>(v6365)
  t311 = extract<15:8>(v6365)
  t312 = extract<63:56>(v6518)
  t313 = extract<55:48>(v6518)
  t314 = extract<47:40>(v6518)
  t315 = extract<39:32>(v6518)
  t316 = extract<31:24>(v6518)
  t317 = extract<23:16>(v6518)
  t318 = extract<15:8>(v6518)
  t319 = extract<63:56>(v6569)
  t320 = extract<55:48>(v6569)
  t321 = extract<47:40>(v6569)
  t322 = extract<39:32>(v6569)
  t323 = extract<31:24>(v6569)
  t324 = extract<23:16>(v6569)
  t325 = extract<15:8>(v6569)
  t326 = extract<31:0>(v6588)
  t327 = (extract<31:0>(v6588) >> 0x15)
  t328 = (v6590 & 0x1fffff)
  t329 = extract<31:0>(v6619)
  t330 = (extract<31:0>(v6619) & 0x4c2c0307)
  t331 = (v6651 - v6649)
  t332 = (v6651 - v6661)
  t333 = (extract<31:0>(v6684) - zext<?>(v6688))
  t334 = extract<63:56>(v6973)
  t335 = extract<55:48>(v6973)
  t336 = extract<47:40>(v6973)
  t337 = extract<39:32>(v6973)
  t338 = extract<31:24>(v6973)
  t339 = extract<23:16>(v6973)
  t340 = extract<15:8>(v6973)
  t341 = extract<63:56>(v7363)
  t342 = extract<55:48>(v7363)
  t343 = extract<47:40>(v7363)
  t344 = extract<39:32>(v7363)
  t345 = extract<31:24>(v7363)
  t346 = extract<23:16>(v7363)
  t347 = extract<15:8>(v7363)
  t348 = extract<63:56>(v7321)
  t349 = extract<55:48>(v7321)
  t350 = extract<47:40>(v7321)
  t351 = extract<39:32>(v7321)
  t352 = extract<31:24>(v7321)
  t353 = extract<23:16>(v7321)
  t354 = extract<15:8>(v7321)
  t355 = extract<63:56>(v7355)
  t356 = extract<55:48>(v7355)
  t357 = extract<47:40>(v7355)
  t358 = extract<39:32>(v7355)
  t359 = extract<31:24>(v7355)
  t360 = extract<23:16>(v7355)
  t361 = extract<15:8>(v7355)
  t362 = (v7349 & v7498)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a0379f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806ed20d: mov rbp, rsp
    rbp = v2770;

    // 0x1806ed217: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1806ed226: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1806ed22e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1806ed241: sub rsi, rax
    rsi = t1;

    // 0x1806ed258: imul rsi, r15
    rsi = v2822;

    // 0x1806ed266: mov rdi, r14
    rdi = v2805;

    // 0x1806ed269: xor rdi, rax
    rdi = v2853;

    // 0x1806ed270: mov rcx, rdi
    rcx = v2864;

    // 0x1806ed277: mov rdx, rdi
    rdx = v2864;

    // 0x1806ed28b: mov r9, r14
    r9 = v2805;

    // 0x1806ed28e: xor r9, r8
    r9 = v2893;

    // 0x1806ed295: mov rcx, r9
    rcx = v2904;

    // 0x1806ed29c: mov r10, r9
    r10 = v2904;

    // 0x1806ed2ce: mov r8, r14
    r8 = v2805;

    // 0x1806ed2d1: xor r8, rax
    r8 = v2971;

    // 0x1806ed2d8: mov rcx, r8
    rcx = v2982;

    // 0x1806ed2df: mov r9, r8
    r9 = v2982;

    // 0x1806ed312: mov r8, r14
    r8 = v2805;

    // 0x1806ed315: xor r8, rdi
    r8 = v3054;

    // 0x1806ed31c: mov rcx, r8
    rcx = v3065;

    // 0x1806ed323: mov r9, r8
    r9 = v3065;

    // 0x1806ed32a: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x1806ed34f: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1806ed35b: mov rbx, qword ptr [r12 + 0x38]
    rbx = v2050;

    // 0x1806ed36a: mov r8, rcx
    r8 = v3154;

    // 0x1806ed371: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1806ed376: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1806ed382: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806ed38e: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x1806ed39d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1806ed3a9: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1806ed3b8: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1806ed3c7: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1806ed3d3: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1806ed3f2: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x1806ed43f: sub r12, rbx
    r12 = t2;

    // 0x1806ed446: add r13, r12
    r13 = t3;

    // 0x1806ed450: add rcx, r12
    rcx = t4;

    // 0x1806ed469: add rax, rsi
    rax = v3453;

    // 0x1806ed476: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x1806ed48d: imul rax, r15
    rax = v3461;

    // 0x1806ed4af: mov rax, r10
    rax = v3202;

    // 0x1806ed4b2: sub rax, r9
    rax = t5;

    // 0x1806ed4b5: imul rax, r15
    rax = v3534;

    // 0x1806ed4ca: mov rdi, r11
    rdi = v3174;

    // 0x1806ed4cd: mov r10, r11
    r10 = v3174;

    // 0x1806ed50b: imul rsi, r15
    rsi = v3599;

    // 0x1806ed51c: setb bl
    rbx = t6;

    // 0x1806ed554: imul rax, r12
    rax = v3702;

    // 0x1806ed5b3: imul r8, r11
    r8 = v3774;

    // 0x1806ed5d7: sub rsi, r14
    rsi = v3847;

    // 0x1806ed5e7: imul rdi, r15
    rdi = v3837;

    // 0x1806ed5eb: imul r8, r15
    r8 = v3864;

    // 0x1806ed5ef: add r8, r14
    r8 = v3876;

    // 0x1806ed604: mov r8, r13
    r8 = v3471;

    // 0x1806ed60d: mov rsi, r9
    rsi = v3308;

    // 0x1806ed620: or bl, r11b
    rbx = t7;

    // 0x1806ed626: imul rsi, rdi
    rsi = v3941;

    // 0x1806ed63a: mov rax, qword ptr [rbp - 0x10]
    rax = v3267;

    // 0x1806ed63e: sub rax, r9
    rax = t8;

    // 0x1806ed641: mov r13, r15
    r13 = v2847;

    // 0x1806ed648: imul r13, rax
    r13 = v3976;

    // 0x1806ed64c: mov rcx, rax
    rcx = v3976;

    // 0x1806ed65c: add rax, rcx
    rax = t9;

    // 0x1806ed669: mov r10, r14
    r10 = v2805;

    // 0x1806ed66c: xor r10, rsi
    r10 = v4020;

    // 0x1806ed673: mov rcx, r10
    rcx = v4031;

    // 0x1806ed67a: mov rdi, r10
    rdi = v4031;

    // 0x1806ed68e: add r9, rax
    r9 = t10;

    // 0x1806ed69b: mov r14, rdi
    r14 = v4081;

    // 0x1806ed6af: mov r8, rbx
    r8 = v3972;

    // 0x1806ed6b2: mov r10, rbx
    r10 = v3972;

    // 0x1806ed6b5: xor r10, rdi
    r10 = v4101;

    // 0x1806ed6bc: mov rcx, r10
    rcx = v4114;

    // 0x1806ed6c3: mov rax, r10
    rax = v4114;

    // 0x1806ed6d7: mov rdx, r8
    rdx = v4103;

    // 0x1806ed6da: xor rdx, rbx
    rdx = v4143;

    // 0x1806ed6e1: mov rcx, rdx
    rcx = v4154;

    // 0x1806ed6e8: mov rsi, rdx
    rsi = v4154;

    // 0x1806ed71a: mov rdi, r8
    rdi = v4103;

    // 0x1806ed71d: xor rdi, rax
    rdi = v4221;

    // 0x1806ed724: mov rcx, rdi
    rcx = v4232;

    // 0x1806ed72b: mov r10, rdi
    r10 = v4232;

    // 0x1806ed74c: imul r9, r15
    r9 = v4062;

    // 0x1806ed765: mov r15, qword ptr [rbp - 0x18]
    r15 = v2807;

    // 0x1806ed776: sub r10, rax
    r10 = v4317;

    // 0x1806ed783: imul r10, rdi
    r10 = v4319;

    // 0x1806ed797: mov r14, r8
    r14 = v4103;

    // 0x1806ed7a1: xor r14, rdx
    r14 = v4353;

    // 0x1806ed7a8: mov rcx, r14
    rcx = v4375;

    // 0x1806ed7af: mov rdi, r14
    rdi = v4375;

    // 0x1806ed7da: mov rcx, qword ptr [r13 + rdx]
    rcx = v3524;

    // 0x1806ed7f7: mov rbx, rdx
    rbx = v4462;

    // 0x1806ed808: mov rdi, r8
    rdi = v4103;

    // 0x1806ed80b: xor rdi, rdx
    rdi = v4482;

    // 0x1806ed812: mov rcx, rdi
    rcx = v4493;

    // 0x1806ed819: mov r8, rdi
    r8 = v4493;

    // 0x1806ed834: add r10, rax
    r10 = v4340;

    // 0x1806ed837: mov rax, r8
    rax = v4533;

    // 0x1806ed854: mov r8, qword ptr [rbp - 0x70]
    r8 = v2805;

    // 0x1806ed858: mov rsi, r8
    rsi = v4581;

    // 0x1806ed85b: xor rsi, rdx
    rsi = v4579;

    // 0x1806ed862: mov rcx, rsi
    rcx = v4592;

    // 0x1806ed869: mov rax, rsi
    rax = v4592;

    // 0x1806ed877: add r12, r10
    r12 = v4551;

    // 0x1806ed88b: mov rdi, r8
    rdi = v4581;

    // 0x1806ed88e: xor rdi, rsi
    rdi = v4644;

    // 0x1806ed895: mov rcx, rdi
    rcx = v4655;

    // 0x1806ed89c: mov rdx, rdi
    rdx = v4655;

    // 0x1806ed8ba: mov rdi, r8
    rdi = v4581;

    // 0x1806ed8bd: mov r14, r8
    r14 = v4581;

    // 0x1806ed8c0: xor rdi, rsi
    rdi = v4702;

    // 0x1806ed8c7: mov rcx, rdi
    rcx = v4715;

    // 0x1806ed8ce: mov r8, rdi
    r8 = v4715;

    // 0x1806ed8e5: mov rbx, rcx
    rbx = v4746;

    // 0x1806ed92a: imul r10, rcx
    r10 = v4815;

    // 0x1806ed92e: mov rcx, rbx
    rcx = v4753;

    // 0x1806ed944: mov rdi, r14
    rdi = v4706;

    // 0x1806ed947: xor rdi, rsi
    rdi = v4858;

    // 0x1806ed94e: mov rcx, rdi
    rcx = v4869;

    // 0x1806ed955: mov r8, rdi
    r8 = v4869;

    // 0x1806ed982: mov r11, rcx
    r11 = v4943;

    // 0x1806ed98f: mov rdi, r14
    rdi = v4706;

    // 0x1806ed992: xor rdi, rsi
    rdi = v4947;

    // 0x1806ed999: mov rcx, rdi
    rcx = v4958;

    // 0x1806ed9a0: mov r8, rdi
    r8 = v4958;

    // 0x1806ed9b0: mov r14, r11
    r14 = v4989;

    // 0x1806ed9c8: mov rdx, r8
    rdx = v5020;

    // 0x1806ed9db: mov rbx, r9
    rbx = v4454;

    // 0x1806ed9de: mov rdi, r9
    rdi = v4454;

    // 0x1806ed9e1: xor rdi, rax
    rdi = v5056;

    // 0x1806ed9e8: mov rcx, rdi
    rcx = v5069;

    // 0x1806ed9ef: mov rsi, rdi
    rsi = v5069;

    // 0x1806eda17: mov rdx, rbx
    rdx = v5058;

    // 0x1806eda1a: xor rdx, rax
    rdx = v5119;

    // 0x1806eda21: mov rcx, rdx
    rcx = v5130;

    // 0x1806eda28: mov rdi, rdx
    rdi = v5130;

    // 0x1806eda53: mov rdi, rbx
    rdi = v5058;

    // 0x1806eda56: xor rdi, rdx
    rdi = v5186;

    // 0x1806eda5d: mov rcx, rdi
    rcx = v5197;

    // 0x1806eda64: mov r11, rdi
    r11 = v5197;

    // 0x1806eda89: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2847;

    // 0x1806eda93: lea rdi, [r10 + r9]
    rdi = v4836;

    // 0x1806edaaf: imul r8, r11
    r8 = v5280;

    // 0x1806edac3: mov r13, rbx
    r13 = v5058;

    // 0x1806edac6: xor r13, r11
    r13 = v5314;

    // 0x1806edacd: mov rcx, r13
    rcx = v5325;

    // 0x1806edad4: mov r14, r13
    r14 = v5325;

    // 0x1806edb04: mov rdx, rcx
    rdx = v5395;

    // 0x1806edb07: mov r15, qword ptr [rbp - 0x28]
    r15 = v3366;

    // 0x1806edb0b: add r15, rbx
    r15 = v5404;

    // 0x1806edb18: xor rbx, r14
    rbx = v5414;

    // 0x1806edb1f: mov rcx, rbx
    rcx = v5423;

    // 0x1806edb26: mov r13, rbx
    r13 = v5423;

    // 0x1806edb41: mov rax, r13
    rax = v5463;

    // 0x1806edb4a: sub rax, r9
    rax = v5491;

    // 0x1806edb74: mov r8, rdx
    r8 = v5402;

    // 0x1806edb7b: add rax, rcx
    rax = v5543;

    // 0x1806edb91: add rax, qword ptr [rbp - 0xe0]
    rax = v3148;

    // 0x1806edb98: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4462;

    // 0x1806edb9c: or rcx, qword ptr [rbp - 0x88]
    rcx = v4327;

    // 0x1806edba3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3385;

    // 0x1806edbaa: imul rsi, rcx
    rsi = v5599;

    // 0x1806edbae: mov rdi, rcx
    rdi = v5592;

    // 0x1806edbb1: add rax, rsi
    rax = t11;

    // 0x1806edbb4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3404;

    // 0x1806edbb8: sub rdx, rsi
    rdx = t12;

    // 0x1806edbbb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3351;

    // 0x1806edbbf: sub rcx, rsi
    rcx = t13;

    // 0x1806edbc2: sub r15, rsi
    r15 = t14;

    // 0x1806edbc5: mov rsi, r15
    rsi = v5635;

    // 0x1806edbc8: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4823;

    // 0x1806edbcf: imul rdx, r15
    rdx = v5617;

    // 0x1806edbd3: add rax, rdx
    rax = t15;

    // 0x1806edbd6: sub rcx, rdx
    rcx = t16;

    // 0x1806edbd9: sub rsi, rdx
    rsi = t17;

    // 0x1806edbdc: mov rdx, rcx
    rdx = v5659;

    // 0x1806edbdf: mov r12, qword ptr [rbp - 0x58]
    r12 = v4989;

    // 0x1806edbe7: add rax, rdx
    rax = v5651;

    // 0x1806edbea: sub rsi, rdx
    rsi = v5667;

    // 0x1806edbed: sub rcx, rdx
    rcx = v5659;

    // 0x1806edbf0: mov r11, qword ptr [rbp - 0x68]
    r11 = v5288;

    // 0x1806edbf4: imul rsi, r11
    rsi = v5691;

    // 0x1806edbf8: add rax, rsi
    rax = t18;

    // 0x1806edbfb: sub rcx, rsi
    rcx = t19;

    // 0x1806edc02: mov r9, r8
    r9 = v5551;

    // 0x1806edc09: add rcx, rax
    rcx = v5713;

    // 0x1806edc10: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3176;

    // 0x1806edc17: mov r8, qword ptr [rbp - 0x48]
    r8 = v3254;

    // 0x1806edc1b: sub r8, rcx
    r8 = t20;

    // 0x1806edc1e: mov rax, rdi
    rax = v5605;

    // 0x1806edc21: mov r10, rdi
    r10 = v5605;

    // 0x1806edc28: imul rax, r8
    rax = v5769;

    // 0x1806edc36: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2807;

    // 0x1806edc4b: mov r13, qword ptr [rbp - 0x80]
    r13 = v3215;

    // 0x1806edc59: mov rdi, rsi
    rdi = v5830;

    // 0x1806edc5c: sub rdi, rcx
    rdi = t21;

    // 0x1806edc5f: sub rdi, rax
    rdi = t22;

    // 0x1806edc62: imul rdi, r15
    rdi = v5859;

    // 0x1806edc66: mov rsi, r15
    rsi = v5645;

    // 0x1806edc69: add rdi, rax
    rdi = t23;

    // 0x1806edc6c: add rcx, rdi
    rcx = t24;

    // 0x1806edc6f: sub r8, rdi
    r8 = t25;

    // 0x1806edc72: neg rdi
    rdi = t26;

    // 0x1806edc75: mov rax, rdi
    rax = v5897;

    // 0x1806edc7c: add rcx, rax
    rcx = v5881;

    // 0x1806edc7f: sub r8, rax
    r8 = v5889;

    // 0x1806edc82: sub rdi, rax
    rdi = v5897;

    // 0x1806edc85: mov rax, r8
    rax = v5919;

    // 0x1806edc88: imul rax, r11
    rax = v5935;

    // 0x1806edc8c: add rcx, rax
    rcx = t27;

    // 0x1806edc8f: sub rdi, rax
    rdi = t28;

    // 0x1806edc96: add rdi, rcx
    rdi = v5941;

    // 0x1806edca3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3189;

    // 0x1806edca7: imul r8, rcx
    r8 = t29;

    // 0x1806edcab: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3202;

    // 0x1806edcb2: sub r8, r15
    r8 = t30;

    // 0x1806edcba: add r8, r15
    r8 = v5977;

    // 0x1806edcbd: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4103;

    // 0x1806edcc4: sub r14, r8
    r14 = t31;

    // 0x1806edcc7: imul r14, r10
    r14 = v6001;

    // 0x1806edcdc: mov r9, r10
    r9 = v6022;

    // 0x1806edcdf: sub r9, r8
    r9 = t32;

    // 0x1806edce2: mov rdx, rcx
    rdx = v5971;

    // 0x1806edce5: sub rdx, r8
    rdx = t33;

    // 0x1806edce8: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3618;

    // 0x1806edcef: sub rbx, r8
    rbx = t34;

    // 0x1806edcf2: add r8, r14
    r8 = t35;

    // 0x1806edcf5: sub r9, r14
    r9 = t36;

    // 0x1806edcf8: sub rdx, r14
    rdx = t37;

    // 0x1806edcfb: sub rbx, r14
    rbx = t38;

    // 0x1806edd08: add r9, r14
    r9 = t39;

    // 0x1806edd0b: imul r9, rsi
    r9 = v6088;

    // 0x1806edd0f: add r8, r9
    r8 = t40;

    // 0x1806edd12: sub rdx, r9
    rdx = t41;

    // 0x1806edd15: sub rbx, r9
    rbx = t42;

    // 0x1806edd18: mov r9, rdx
    r9 = v6108;

    // 0x1806edd1f: add r8, r9
    r8 = v6100;

    // 0x1806edd22: sub rbx, r9
    rbx = v6116;

    // 0x1806edd25: sub rdx, r9
    rdx = v6108;

    // 0x1806edd28: mov r12, r11
    r12 = v5707;

    // 0x1806edd2b: imul rbx, r11
    rbx = v6138;

    // 0x1806edd2f: add r8, rbx
    r8 = t43;

    // 0x1806edd32: sub rdx, rbx
    rdx = t44;

    // 0x1806edd35: mov r11, qword ptr [rbp - 0x20]
    r11 = v5551;

    // 0x1806edd3d: add rdx, r8
    rdx = v6160;

    // 0x1806edd40: mov r8, r15
    r8 = v5977;

    // 0x1806edd43: sub r8, r13
    r8 = t45;

    // 0x1806edd46: sub r8, rax
    r8 = t46;

    // 0x1806edd53: add r15, r8
    r15 = t47;

    // 0x1806edd56: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4925;

    // 0x1806edd64: mov rcx, r11
    rcx = v6176;

    // 0x1806edd67: mov r13, r11
    r13 = v6176;

    // 0x1806edd6a: or rcx, r12
    rcx = v6154;

    // 0x1806edd71: mov rax, qword ptr [rbp - 0x18]
    rax = v2807;

    // 0x1806edd8c: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1806edd90: mov r11, qword ptr [rbp - 0x28]
    r11 = v5557;

    // 0x1806edd98: mov r11, qword ptr [rbp - 0x60]
    r11 = v5746;

    // 0x1806eddae: setne dil
    rdi = t48;

    // 0x1806eddb5: or dil, al
    rdi = t48;

    // 0x1806eddb8: and dil, r9b
    rdi = t49;

    // 0x1806eddbf: or rdi, rcx
    rdi = v6231;

    // 0x1806eddc2: imul r15, rdi
    r15 = v6210;

    // 0x1806eddc6: add r10, r15
    r10 = t50;

    // 0x1806eddd1: mov rax, qword ptr [rbp - 0x118]
    rax = v3241;

    // 0x1806eddd8: mov r9, qword ptr [rbp - 0x120]
    r9 = v3228;

    // 0x1806edddf: sub rax, r9
    rax = t51;

    // 0x1806edde2: mov r15, qword ptr [rbp - 0x38]
    r15 = v5605;

    // 0x1806edde6: imul rax, r15
    rax = v6388;

    // 0x1806eddea: add r9, rax
    r9 = t52;

    // 0x1806edded: mov r14, qword ptr [rbp - 0x128]
    r14 = v3135;

    // 0x1806eddf4: mov r10, r14
    r10 = v6410;

    // 0x1806eddf7: sub r10, r9
    r10 = t53;

    // 0x1806eddfa: imul r10, rsi
    r10 = v6414;

    // 0x1806eddfe: mov rbx, rsi
    rbx = v5871;

    // 0x1806ede01: add rax, r10
    rax = t54;

    // 0x1806ede04: add r10, r9
    r10 = t55;

    // 0x1806ede07: neg rax
    rax = t56;

    // 0x1806ede0a: mov r9, rax
    r9 = v6444;

    // 0x1806ede12: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4441;

    // 0x1806ede19: sub rcx, r10
    rcx = t57;

    // 0x1806ede1c: sub rcx, r9
    rcx = v6460;

    // 0x1806ede1f: sub rax, r9
    rax = v6444;

    // 0x1806ede22: add r10, r9
    r10 = v6436;

    // 0x1806ede25: mov r9, qword ptr [rbp - 0x68]
    r9 = v5288;

    // 0x1806ede29: imul rcx, r9
    rcx = v6468;

    // 0x1806ede2d: sub rax, rcx
    rax = t58;

    // 0x1806ede30: add r10, rcx
    r10 = t59;

    // 0x1806ede37: add r10, rax
    r10 = v6506;

    // 0x1806ede42: mov rax, qword ptr [rbp - 0x138]
    rax = v2792;

    // 0x1806ede49: sub rax, qword ptr [rbp - 0x80]
    rax = t60;

    // 0x1806ede4d: sub rax, qword ptr [rbp - 0x40]
    rax = t61;

    // 0x1806ede5b: add rdx, rax
    rdx = t62;

    // 0x1806ede5e: imul rdx, rdi
    rdx = v6557;

    // 0x1806ede62: add rdx, qword ptr [rbp - 0x48]
    rdx = t63;

    // 0x1806ede6e: mov rax, r14
    rax = v6410;

    // 0x1806ede71: mov edx, eax
    rdx = t64;

    // 0x1806ede73: shr eax, 0x15
    rax = t65;

    // 0x1806ede80: imul rsi, rax
    rsi = t66;

    // 0x1806ede84: and edx, 0x1fffff
    rdx = t67;

    // 0x1806ede8a: imul rdx, rdx, 0x47f3026d
    rdx = t68;

    // 0x1806ede91: add rdx, rsi
    rdx = t69;

    // 0x1806ede94: mov esi, edx
    rsi = t70;

    // 0x1806ede96: and edx, 0x4c2c0307
    rdx = t71;

    // 0x1806edea3: lea rdx, [rdi + rdx*2]
    rdx = t72;

    // 0x1806edeac: add rsi, rdi
    rsi = t73;

    // 0x1806edeaf: mov r8, rsi
    r8 = v6651;

    // 0x1806edeb2: sub r8, rdx
    r8 = t74;

    // 0x1806edeba: setb dl
    rdx = t75;

    // 0x1806edec0: sbb edx, 0
    rdx = t76;

    // 0x1806edecd: and rsi, r8
    rsi = t77;

    // 0x1806eded0: shl rdx, 0x2a
    rdx = t78;

    // 0x1806eded4: or rsi, rdx
    rsi = t79;

    // 0x1806edee1: mov rax, qword ptr [rbp - 0x70]
    rax = v2805;

    // 0x1806edee9: sub r8, rsi
    r8 = t80;

    // 0x1806edeec: mov r12, qword ptr [rbp - 0x30]
    r12 = v3154;

    // 0x1806edef4: add r8, rsi
    r8 = v6719;

    // 0x1806edf0f: add r11, rdi
    r11 = v6762;

    // 0x1806edf12: imul r11, qword ptr [rbp - 0x88]
    r11 = v6764;

    // 0x1806edf1a: mov rcx, r15
    rcx = v6396;

    // 0x1806edf35: sub rdi, rsi
    rdi = v6785;

    // 0x1806edf45: imul r10, rbx
    r10 = v6817;

    // 0x1806edf59: mov r13, qword ptr [rbp - 0x58]
    r13 = v4989;

    // 0x1806edf61: sub rdi, r14
    rdi = v6829;

    // 0x1806edf71: imul r15, r9
    r15 = v6863;

    // 0x1806edf75: or r9, r12
    r9 = v6492;

    // 0x1806edf78: or r9, r13
    r9 = v6875;

    // 0x1806edf7b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5551;

    // 0x1806edf7f: or r9, rbx
    r9 = v6882;

    // 0x1806edf85: or rcx, r13
    rcx = v6778;

    // 0x1806edf88: sub rax, r8
    rax = t81;

    // 0x1806edf8b: imul rax, rcx
    rax = v6912;

    // 0x1806edf99: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2807;

    // 0x1806edfa0: sub rcx, r8
    rcx = t82;

    // 0x1806edfa3: add r8, rax
    r8 = t83;

    // 0x1806edfa6: sub rcx, rax
    rcx = t84;

    // 0x1806edfb3: add rax, rcx
    rax = t85;

    // 0x1806edfb6: imul rax, qword ptr [rbp - 0x50]
    rax = v6961;

    // 0x1806edfbb: add rax, r8
    rax = t86;

    // 0x1806edfbe: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1806edfd7: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3280;

    // 0x1806edfee: imul r9, rcx
    r9 = v7015;

    // 0x1806ee00a: mov r8, qword ptr [rbp - 0x110]
    r8 = v4081;

    // 0x1806ee011: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4533;

    // 0x1806ee02d: lea rcx, [r8 + rax]
    rcx = v7056;

    // 0x1806ee031: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5020;

    // 0x1806ee04c: add rcx, rdx
    rcx = v7082;

    // 0x1806ee04f: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5463;

    // 0x1806ee06d: add r8, rax
    r8 = v7136;

    // 0x1806ee070: add r8, rdx
    r8 = v7144;

    // 0x1806ee084: add rax, rcx
    rax = v7162;

    // 0x1806ee0b2: add rax, qword ptr [rbp - 0x130]
    rax = v3174;

    // 0x1806ee0bc: add rax, rsi
    rax = v7229;

    // 0x1806ee0c2: add rax, r14
    rax = v7245;

    // 0x1806ee0c8: add rax, rcx
    rax = v7261;

    // 0x1806ee0e3: pop rbp
    rbp = v2057;

    // 0x1803d468d: mov rsp, r12
    rsp = v6981;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6293;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5961;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6182;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6365;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6518;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6569;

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
    rax = v6973;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7037;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7337;

    // 0x18014a178: mov rax, rcx
    rax = v7335;

    // 0x18014a185: mov rsi, rcx
    rsi = v7335;

    // 0x18014a188: imul rsi, r11
    rsi = t87;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7443;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t88;

    // 0x18014a193: mov rcx, rsi
    rcx = v7443;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t89;

    // 0x18014a19a: shr rdx, cl
    rdx = t90;

    // 0x18014a19d: xor rdx, rsi
    rdx = t91;

    // 0x18014a1a0: imul rdx, r11
    rdx = t92;

    // 0x18014a1a4: xor rdx, rax
    rdx = t93;

    // 0x18014a1b1: imul rax, rdx
    rax = t94;

    // 0x18014a1bf: xor rcx, rax
    rcx = t95;

    // 0x18014a1d1: imul rdx, rax
    rdx = t96;

    // 0x18014a1df: xor rsi, rdx
    rsi = t97;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7498;

    // 0x18014a1ea: mov rax, r11
    rax = v7528;

    // 0x18014a1ed: mul r10
    rax = t98;
    rdx = t99;

    // 0x18014a1f0: div r8
    rax = t100;
    rdx = t101;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t102;
    *(uint8_t*)0x7fff001fee4e = t103;
    *(uint8_t*)0x7fff001fee4d = t104;
    *(uint8_t*)0x7fff001fee4c = t105;
    *(uint8_t*)0x7fff001fee4b = t106;
    *(uint8_t*)0x7fff001fee4a = t107;
    *(uint8_t*)0x7fff001fee49 = t108;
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
    *(uint8_t*)0x7fff001fee7f = t109;
    *(uint8_t*)0x7fff001fee7e = t110;
    *(uint8_t*)0x7fff001fee7d = t111;
    *(uint8_t*)0x7fff001fee7c = t112;
    *(uint8_t*)0x7fff001fee7b = t113;
    *(uint8_t*)0x7fff001fee7a = t114;
    *(uint8_t*)0x7fff001fee79 = t115;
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
    *(uint8_t*)0x7fff001fee27 = t116;
    *(uint8_t*)0x7fff001fee26 = t117;
    *(uint8_t*)0x7fff001fee25 = t118;
    *(uint8_t*)0x7fff001fee24 = t119;
    *(uint8_t*)0x7fff001fee23 = t120;
    *(uint8_t*)0x7fff001fee22 = t121;
    *(uint8_t*)0x7fff001fee21 = t122;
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
    *(uint8_t*)0x7fff001feebf = t123;
    *(uint8_t*)0x7fff001feebe = t124;
    *(uint8_t*)0x7fff001feebd = t125;
    *(uint8_t*)0x7fff001feebc = t126;
    *(uint8_t*)0x7fff001feebb = t127;
    *(uint8_t*)0x7fff001feeba = t128;
    *(uint8_t*)0x7fff001feeb9 = t129;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t130;
    *(uint8_t*)0x7fff001feec6 = t131;
    *(uint8_t*)0x7fff001feec5 = t132;
    *(uint8_t*)0x7fff001feec4 = t133;
    *(uint8_t*)0x7fff001feec3 = t134;
    *(uint8_t*)0x7fff001feec2 = t135;
    *(uint8_t*)0x7fff001feec1 = t136;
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
    *(uint8_t*)0x7fff001feee7 = t137;
    *(uint8_t*)0x7fff001feee6 = t138;
    *(uint8_t*)0x7fff001feee5 = t139;
    *(uint8_t*)0x7fff001feee4 = t140;
    *(uint8_t*)0x7fff001feee3 = t141;
    *(uint8_t*)0x7fff001feee2 = t142;
    *(uint8_t*)0x7fff001feee1 = t143;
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
    *(uint8_t*)0x7fff001feeff = t144;
    *(uint8_t*)0x7fff001feefe = t145;
    *(uint8_t*)0x7fff001feefd = t146;
    *(uint8_t*)0x7fff001feefc = t147;
    *(uint8_t*)0x7fff001feefb = t148;
    *(uint8_t*)0x7fff001feefa = t149;
    *(uint8_t*)0x7fff001feef9 = t150;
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
    *(uint8_t*)0x7fff001fef0f = t151;
    *(uint8_t*)0x7fff001fef0e = t152;
    *(uint8_t*)0x7fff001fef0d = t153;
    *(uint8_t*)0x7fff001fef0c = t154;
    *(uint8_t*)0x7fff001fef0b = t155;
    *(uint8_t*)0x7fff001fef0a = t156;
    *(uint8_t*)0x7fff001fef09 = t157;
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
    *(uint8_t*)0x7fff001fef37 = t158;
    *(uint8_t*)0x7fff001fef36 = t159;
    *(uint8_t*)0x7fff001fef35 = t160;
    *(uint8_t*)0x7fff001fef34 = t161;
    *(uint8_t*)0x7fff001fef33 = t162;
    *(uint8_t*)0x7fff001fef32 = t163;
    *(uint8_t*)0x7fff001fef31 = t164;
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
    *(uint8_t*)0x7fff001fef67 = t165;
    *(uint8_t*)0x7fff001fef66 = t166;
    *(uint8_t*)0x7fff001fef65 = t167;
    *(uint8_t*)0x7fff001fef64 = t168;
    *(uint8_t*)0x7fff001fef63 = t169;
    *(uint8_t*)0x7fff001fef62 = t170;
    *(uint8_t*)0x7fff001fef61 = t171;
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
    *(uint8_t*)0x7fff001fef7f = t172;
    *(uint8_t*)0x7fff001fef7e = t173;
    *(uint8_t*)0x7fff001fef7d = t174;
    *(uint8_t*)0x7fff001fef7c = t175;
    *(uint8_t*)0x7fff001fef7b = t176;
    *(uint8_t*)0x7fff001fef7a = t177;
    *(uint8_t*)0x7fff001fef79 = t178;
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
    *(uint8_t*)0x7fff001fefbf = t179;
    *(uint8_t*)0x7fff001fefbe = t180;
    *(uint8_t*)0x7fff001fefbd = t181;
    *(uint8_t*)0x7fff001fefbc = t182;
    *(uint8_t*)0x7fff001fefbb = t183;
    *(uint8_t*)0x7fff001fefba = t184;
    *(uint8_t*)0x7fff001fefb9 = t185;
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

    // 0x1803f1d60: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a037b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a037c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806ed20c: push rbp
    *(uint8_t*)0x7fff001fee37 = t179;
    *(uint8_t*)0x7fff001fee36 = t180;
    *(uint8_t*)0x7fff001fee35 = t181;
    *(uint8_t*)0x7fff001fee34 = t182;
    *(uint8_t*)0x7fff001fee33 = t183;
    *(uint8_t*)0x7fff001fee32 = t184;
    *(uint8_t*)0x7fff001fee31 = t185;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806ed21f: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t186;
    *(uint8_t*)0x7fff001fecfe = t187;
    *(uint8_t*)0x7fff001fecfd = t188;
    *(uint8_t*)0x7fff001fecfc = t189;
    *(uint8_t*)0x7fff001fecfb = t190;
    *(uint8_t*)0x7fff001fecfa = t191;
    *(uint8_t*)0x7fff001fecf9 = t192;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1806ed236: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xdd;
    *(uint8_t*)0x7fff001fee1e = 0x92;
    *(uint8_t*)0x7fff001fee1d = 0x8e;
    *(uint8_t*)0x7fff001fee1c = 0x5b;
    *(uint8_t*)0x7fff001fee1b = 0x16;
    *(uint8_t*)0x7fff001fee1a = 0x50;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x1806ed251: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x49228e5162d6e73a;

    // 0x1806ed32e: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x48;
    *(uint8_t*)0x7fff001feda6 = 0x4b;
    *(uint8_t*)0x7fff001feda5 = 0xc1;
    *(uint8_t*)0x7fff001feda4 = 0xfe;
    *(uint8_t*)0x7fff001feda3 = 0xae;
    *(uint8_t*)0x7fff001feda2 = 0xa0;
    *(uint8_t*)0x7fff001feda1 = 0xa5;
    *(uint64_t*)0x7fff001feda0 = v3087;

    // 0x1806ed34c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x417f54f5b3280e3d;

    // 0x1806ed354: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t193;
    *(uint8_t*)0x7fff001fed0e = t194;
    *(uint8_t*)0x7fff001fed0d = t195;
    *(uint8_t*)0x7fff001fed0c = t196;
    *(uint8_t*)0x7fff001fed0b = t197;
    *(uint8_t*)0x7fff001fed0a = t198;
    *(uint8_t*)0x7fff001fed09 = t199;
    *(uint64_t*)0x7fff001fed08 = v3135;

    // 0x1806ed36d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3154;

    // 0x1806ed37b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t200;
    *(uint8_t*)0x7fff001fed36 = t201;
    *(uint8_t*)0x7fff001fed35 = t202;
    *(uint8_t*)0x7fff001fed34 = t203;
    *(uint8_t*)0x7fff001fed33 = t204;
    *(uint8_t*)0x7fff001fed32 = t205;
    *(uint8_t*)0x7fff001fed31 = t206;
    *(uint64_t*)0x7fff001fed30 = v3176;

    // 0x1806ed38a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t207;
    *(uint8_t*)0x7fff001fede6 = t208;
    *(uint8_t*)0x7fff001fede5 = t209;
    *(uint8_t*)0x7fff001fede4 = t210;
    *(uint8_t*)0x7fff001fede3 = t211;
    *(uint8_t*)0x7fff001fede2 = t212;
    *(uint8_t*)0x7fff001fede1 = t213;
    *(uint64_t*)0x7fff001fede0 = v3189;

    // 0x1806ed396: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t214;
    *(uint8_t*)0x7fff001fed46 = t215;
    *(uint8_t*)0x7fff001fed45 = t216;
    *(uint8_t*)0x7fff001fed44 = t217;
    *(uint8_t*)0x7fff001fed43 = t218;
    *(uint8_t*)0x7fff001fed42 = t219;
    *(uint8_t*)0x7fff001fed41 = t220;
    *(uint64_t*)0x7fff001fed40 = v3202;

    // 0x1806ed3a5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3215;

    // 0x1806ed3b1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t221;
    *(uint8_t*)0x7fff001fed16 = t222;
    *(uint8_t*)0x7fff001fed15 = t223;
    *(uint8_t*)0x7fff001fed14 = t224;
    *(uint8_t*)0x7fff001fed13 = t225;
    *(uint8_t*)0x7fff001fed12 = t226;
    *(uint8_t*)0x7fff001fed11 = t227;
    *(uint64_t*)0x7fff001fed10 = v3228;

    // 0x1806ed3c0: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t228;
    *(uint8_t*)0x7fff001fed1e = t229;
    *(uint8_t*)0x7fff001fed1d = t230;
    *(uint8_t*)0x7fff001fed1c = t231;
    *(uint8_t*)0x7fff001fed1b = t232;
    *(uint8_t*)0x7fff001fed1a = t233;
    *(uint8_t*)0x7fff001fed19 = t234;
    *(uint64_t*)0x7fff001fed18 = v3241;

    // 0x1806ed3cf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t235;
    *(uint8_t*)0x7fff001fedee = t236;
    *(uint8_t*)0x7fff001feded = t237;
    *(uint8_t*)0x7fff001fedec = t238;
    *(uint8_t*)0x7fff001fedeb = t239;
    *(uint8_t*)0x7fff001fedea = t240;
    *(uint8_t*)0x7fff001fede9 = t241;
    *(uint64_t*)0x7fff001fede8 = v3254;

    // 0x1806ed3db: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
    *(uint64_t*)0x7fff001fee20 = v3267;

    // 0x1806ed3e7: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3280;

    // 0x1806ed3ee: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1806ed41e: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t249;
    *(uint8_t*)0x7fff001fed56 = t250;
    *(uint8_t*)0x7fff001fed55 = t251;
    *(uint8_t*)0x7fff001fed54 = t252;
    *(uint8_t*)0x7fff001fed53 = t253;
    *(uint8_t*)0x7fff001fed52 = t254;
    *(uint8_t*)0x7fff001fed51 = t255;
    *(uint64_t*)0x7fff001fed50 = v3148;

    // 0x1806ed429: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3334;

    // 0x1806ed43b: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v3351;

    // 0x1806ed442: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t256;
    *(uint8_t*)0x7fff001fee0e = t257;
    *(uint8_t*)0x7fff001fee0d = t258;
    *(uint8_t*)0x7fff001fee0c = t259;
    *(uint8_t*)0x7fff001fee0b = t260;
    *(uint8_t*)0x7fff001fee0a = t261;
    *(uint8_t*)0x7fff001fee09 = t262;
    *(uint64_t*)0x7fff001fee08 = v3366;

    // 0x1806ed449: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t263;
    *(uint8_t*)0x7fff001fed4e = t264;
    *(uint8_t*)0x7fff001fed4d = t265;
    *(uint8_t*)0x7fff001fed4c = t266;
    *(uint8_t*)0x7fff001fed4b = t267;
    *(uint8_t*)0x7fff001fed4a = t268;
    *(uint8_t*)0x7fff001fed49 = t269;
    *(uint64_t*)0x7fff001fed48 = v3385;

    // 0x1806ed453: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t270;
    *(uint8_t*)0x7fff001fedf6 = t271;
    *(uint8_t*)0x7fff001fedf5 = t272;
    *(uint8_t*)0x7fff001fedf4 = t273;
    *(uint8_t*)0x7fff001fedf3 = t274;
    *(uint8_t*)0x7fff001fedf2 = t275;
    *(uint8_t*)0x7fff001fedf1 = t276;
    *(uint64_t*)0x7fff001fedf0 = v3404;

    // 0x1806ed45b: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ed491: mov qword ptr [rax + r9], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3490;

    // 0x1806ed4b9: mov qword ptr [rax + r9], rsi
    *(uint8_t*)0x7 = 0x82;
    *(uint8_t*)0x6 = 0xd5;
    *(uint8_t*)0x5 = 0xaa;
    *(uint8_t*)0x4 = 0xc6;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x48;
    *(uint8_t*)0x1 = 0x74;
    *(uint64_t*)0x0 = v3524;

    // 0x1806ed4d0: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3174;

    // 0x1806ed504: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xa2;
    *(uint8_t*)0x7fff001fed3a = 0x5e;
    *(uint8_t*)0x7fff001fed39 = 0x26;
    *(uint64_t*)0x7fff001fed38 = v3618;

    // 0x1806ed519: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa8dbf8dcf8259f5f;

    // 0x1806ed52c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa8dbf8dcf8259f60;

    // 0x1806ed533: mov qword ptr [rsi + r9], r11
    *(uint8_t*)0x180320a6f = 0x0;
    *(uint8_t*)0x180320a6e = 0x0;
    *(uint8_t*)0x180320a6d = 0x0;
    *(uint8_t*)0x180320a6c = 0x0;
    *(uint8_t*)0x180320a6b = 0xa2;
    *(uint8_t*)0x180320a6a = 0x5e;
    *(uint8_t*)0x180320a69 = 0x26;
    *(uint64_t*)0x180320a68 = v3618;

    // 0x1806ed562: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x7f2f56019369b42f;

    // 0x1806ed565: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1806ed576: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x7f2f56019369b430;

    // 0x1806ed5f2: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1806ed5f6: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x180320a77 = 0x0;
    *(uint8_t*)0x180320a76 = 0x0;
    *(uint8_t*)0x180320a75 = 0x0;
    *(uint8_t*)0x180320a74 = 0x0;
    *(uint8_t*)0x180320a73 = 0x7f;
    *(uint8_t*)0x180320a72 = 0xa1;
    *(uint8_t*)0x180320a71 = 0x25;
    *(uint64_t*)0x180320a70 = v3880;

    // 0x1806ed644: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2847;

    // 0x1806ed69e: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xd4;
    *(uint8_t*)0x7fff001fed26 = 0x4a;
    *(uint8_t*)0x7fff001fed25 = 0x17;
    *(uint8_t*)0x7fff001fed24 = 0xb;
    *(uint8_t*)0x7fff001fed23 = 0x33;
    *(uint8_t*)0x7fff001fed22 = 0xbf;
    *(uint8_t*)0x7fff001fed21 = 0x79;
    *(uint64_t*)0x7fff001fed20 = v4081;

    // 0x1806ed77c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4327;

    // 0x1806ed79a: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4103;

    // 0x1806ed7d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3dfdb4c3d6440c2;

    // 0x1806ed7df: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x82;
    *(uint8_t*)0x7fff001fed66 = 0xd5;
    *(uint8_t*)0x7fff001fed65 = 0xaa;
    *(uint8_t*)0x7fff001fed64 = 0xc6;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x48;
    *(uint8_t*)0x7fff001fed61 = 0x74;
    *(uint64_t*)0x7fff001fed60 = v4441;

    // 0x1806ed7fa: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4462;

    // 0x1806ed82d: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x2d;
    *(uint8_t*)0x7fff001fed2e = 0xf4;
    *(uint8_t*)0x7fff001fed2d = 0x82;
    *(uint8_t*)0x7fff001fed2c = 0x79;
    *(uint8_t*)0x7fff001fed2b = 0xa0;
    *(uint8_t*)0x7fff001fed2a = 0x5d;
    *(uint8_t*)0x7fff001fed29 = 0x44;
    *(uint64_t*)0x7fff001fed28 = v4533;

    // 0x1806ed8e8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x85;
    *(uint8_t*)0x7fff001fed86 = 0xed;
    *(uint8_t*)0x7fff001fed85 = 0xcf;
    *(uint8_t*)0x7fff001fed84 = 0x46;
    *(uint8_t*)0x7fff001fed83 = 0xfc;
    *(uint8_t*)0x7fff001fed82 = 0xf6;
    *(uint8_t*)0x7fff001fed81 = 0xb7;
    *(uint64_t*)0x7fff001fed80 = v4746;

    // 0x1806ed906: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x6b;
    *(uint8_t*)0x7fff001fed7e = 0x3d;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0xb6;
    *(uint8_t*)0x7fff001fed7b = 0x57;
    *(uint8_t*)0x7fff001fed7a = 0x22;
    *(uint8_t*)0x7fff001fed79 = 0x69;
    *(uint64_t*)0x7fff001fed78 = v4786;

    // 0x1806ed923: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4823;

    // 0x1806ed978: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x2d;
    *(uint8_t*)0x7fff001fed8e = 0xa;
    *(uint8_t*)0x7fff001fed8d = 0xa8;
    *(uint8_t*)0x7fff001fed8c = 0x50;
    *(uint8_t*)0x7fff001fed8b = 0xd7;
    *(uint8_t*)0x7fff001fed8a = 0x2c;
    *(uint8_t*)0x7fff001fed89 = 0x6d;
    *(uint64_t*)0x7fff001fed88 = v4925;

    // 0x1806ed9b3: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4989;

    // 0x1806ed9c1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x57;
    *(uint8_t*)0x7fff001fed5e = 0x98;
    *(uint8_t*)0x7fff001fed5d = 0x35;
    *(uint8_t*)0x7fff001fed5c = 0x24;
    *(uint8_t*)0x7fff001fed5b = 0x2f;
    *(uint8_t*)0x7fff001fed5a = 0xd5;
    *(uint8_t*)0x7fff001fed59 = 0xa6;
    *(uint64_t*)0x7fff001fed58 = v5020;

    // 0x1806edaab: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5288;

    // 0x1806edaf4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb8b03684324d58ab;

    // 0x1806edb3a: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0xe2;
    *(uint8_t*)0x7fff001fed6e = 0x63;
    *(uint8_t*)0x7fff001fed6d = 0xe9;
    *(uint8_t*)0x7fff001fed6c = 0x34;
    *(uint8_t*)0x7fff001fed6b = 0x6d;
    *(uint8_t*)0x7fff001fed6a = 0xd8;
    *(uint8_t*)0x7fff001fed69 = 0x7a;
    *(uint64_t*)0x7fff001fed68 = v5463;

    // 0x1806edb7e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xd1;
    *(uint8_t*)0x7fff001fee0e = 0x5b;
    *(uint8_t*)0x7fff001fee0d = 0x64;
    *(uint8_t*)0x7fff001fee0c = 0x5d;
    *(uint8_t*)0x7fff001fee0b = 0x52;
    *(uint8_t*)0x7fff001fee0a = 0x42;
    *(uint8_t*)0x7fff001fee09 = 0x76;
    *(uint64_t*)0x7fff001fee08 = v5557;

    // 0x1806edc05: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5551;

    // 0x1806edc0c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t277;
    *(uint8_t*)0x7fff001fedd6 = t278;
    *(uint8_t*)0x7fff001fedd5 = t279;
    *(uint8_t*)0x7fff001fedd4 = t280;
    *(uint8_t*)0x7fff001fedd3 = t281;
    *(uint8_t*)0x7fff001fedd2 = t282;
    *(uint8_t*)0x7fff001fedd1 = t283;
    *(uint64_t*)0x7fff001fedd0 = v5746;

    // 0x1806edc24: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5605;

    // 0x1806edc3d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x5c;
    *(uint8_t*)0x7fff001fedf6 = 0x87;
    *(uint8_t*)0x7fff001fedf5 = 0xaf;
    *(uint8_t*)0x7fff001fedf4 = 0x7;
    *(uint8_t*)0x7fff001fedf3 = 0x79;
    *(uint8_t*)0x7fff001fedf2 = 0x3f;
    *(uint8_t*)0x7fff001fedf1 = 0x42;
    *(uint64_t*)0x7fff001fedf0 = v5800;

    // 0x1806edc55: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x58;
    *(uint8_t*)0x7fff001fedee = 0xac;
    *(uint8_t*)0x7fff001feded = 0xb6;
    *(uint8_t*)0x7fff001fedec = 0x96;
    *(uint8_t*)0x7fff001fedeb = 0x89;
    *(uint8_t*)0x7fff001fedea = 0xfb;
    *(uint8_t*)0x7fff001fede9 = 0xbc;
    *(uint64_t*)0x7fff001fede8 = v5830;

    // 0x1806edd6d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6231;

    // 0x1806edd94: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xd1;
    *(uint8_t*)0x7fff001fee46 = 0x5b;
    *(uint8_t*)0x7fff001fee45 = 0x64;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0x52;
    *(uint8_t*)0x7fff001fee42 = 0x42;
    *(uint8_t*)0x7fff001fee41 = 0x76;
    *(uint64_t*)0x7fff001fee40 = v6280;

    // 0x1806edd9c: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t284;
    *(uint8_t*)0x7fff001fee7e = t285;
    *(uint8_t*)0x7fff001fee7d = t286;
    *(uint8_t*)0x7fff001fee7c = t287;
    *(uint8_t*)0x7fff001fee7b = t288;
    *(uint8_t*)0x7fff001fee7a = t289;
    *(uint8_t*)0x7fff001fee79 = t290;
    *(uint64_t*)0x7fff001fee78 = v6293;

    // 0x1806edda1: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t291;
    *(uint8_t*)0x7fff001feebe = t292;
    *(uint8_t*)0x7fff001feebd = t293;
    *(uint8_t*)0x7fff001feebc = t294;
    *(uint8_t*)0x7fff001feebb = t295;
    *(uint8_t*)0x7fff001feeba = t296;
    *(uint8_t*)0x7fff001feeb9 = t297;
    *(uint64_t*)0x7fff001feeb8 = v5961;

    // 0x1806edda6: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t298;
    *(uint8_t*)0x7fff001feec6 = t299;
    *(uint8_t*)0x7fff001feec5 = t300;
    *(uint8_t*)0x7fff001feec4 = t301;
    *(uint8_t*)0x7fff001feec3 = t302;
    *(uint8_t*)0x7fff001feec2 = t303;
    *(uint8_t*)0x7fff001feec1 = t304;
    *(uint64_t*)0x7fff001feec0 = v6182;

    // 0x1806eddc9: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t305;
    *(uint8_t*)0x7fff001feee6 = t306;
    *(uint8_t*)0x7fff001feee5 = t307;
    *(uint8_t*)0x7fff001feee4 = t308;
    *(uint8_t*)0x7fff001feee3 = t309;
    *(uint8_t*)0x7fff001feee2 = t310;
    *(uint8_t*)0x7fff001feee1 = t311;
    *(uint64_t*)0x7fff001feee0 = v6365;

    // 0x1806ede3a: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t312;
    *(uint8_t*)0x7fff001fef0e = t313;
    *(uint8_t*)0x7fff001fef0d = t314;
    *(uint8_t*)0x7fff001fef0c = t315;
    *(uint8_t*)0x7fff001fef0b = t316;
    *(uint8_t*)0x7fff001fef0a = t317;
    *(uint8_t*)0x7fff001fef09 = t318;
    *(uint64_t*)0x7fff001fef08 = v6518;

    // 0x1806ede66: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t319;
    *(uint8_t*)0x7fff001fef36 = t320;
    *(uint8_t*)0x7fff001fef35 = t321;
    *(uint8_t*)0x7fff001fef34 = t322;
    *(uint8_t*)0x7fff001fef33 = t323;
    *(uint8_t*)0x7fff001fef32 = t324;
    *(uint8_t*)0x7fff001fef31 = t325;
    *(uint64_t*)0x7fff001fef30 = v6569;

    // 0x1806ede71: mov edx, eax
    *(bytes<0>*)<sym> = t326;

    // 0x1806ede73: shr eax, 0x15
    *(bytes<0>*)<sym> = t327;

    // 0x1806ede84: and edx, 0x1fffff
    *(bytes<0>*)<sym> = t328;

    // 0x1806ede94: mov esi, edx
    *(bytes<0>*)<sym> = t329;

    // 0x1806ede96: and edx, 0x4c2c0307
    *(bytes<0>*)<sym> = t330;

    // 0x1806edeb7: cmp rsi, rdi
    *(bytes<0>*)<sym> = t331;

    // 0x1806edebd: cmp rsi, r8
    *(bytes<0>*)<sym> = t332;

    // 0x1806edec0: sbb edx, 0
    *(bytes<0>*)<sym> = t333;

    // 0x1806edfc2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v6973;

    // 0x1806ee002: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7037;

    // 0x1806ee087: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0x70;
    *(uint8_t*)0x7fff001fefdd = 0x67;
    *(uint8_t*)0x7fff001fefdc = 0x54;
    *(uint8_t*)0x7fff001fefdb = 0x2a;
    *(uint8_t*)0x7fff001fefda = 0x48;
    *(uint8_t*)0x7fff001fefd9 = 0x89;
    *(uint64_t*)0x7fff001fefd8 = v7174;

    // 0x1803d4690: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1803d4695;

    // 0x1803d469d: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1803d46a2;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t341;
    *(uint8_t*)0x7fff001feff6 = t342;
    *(uint8_t*)0x7fff001feff5 = t343;
    *(uint8_t*)0x7fff001feff4 = t344;
    *(uint8_t*)0x7fff001feff3 = t345;
    *(uint8_t*)0x7fff001feff2 = t346;
    *(uint8_t*)0x7fff001feff1 = t347;
    *(uint64_t*)0x7fff001feff0 = v7363;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t348;
    *(uint8_t*)0x7fff001fefee = t349;
    *(uint8_t*)0x7fff001fefed = t350;
    *(uint8_t*)0x7fff001fefec = t351;
    *(uint8_t*)0x7fff001fefeb = t352;
    *(uint8_t*)0x7fff001fefea = t353;
    *(uint8_t*)0x7fff001fefe9 = t354;
    *(uint64_t*)0x7fff001fefe8 = v7321;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t355;
    *(uint8_t*)0x7fff001fefe6 = t356;
    *(uint8_t*)0x7fff001fefe5 = t357;
    *(uint8_t*)0x7fff001fefe4 = t358;
    *(uint8_t*)0x7fff001fefe3 = t359;
    *(uint8_t*)0x7fff001fefe2 = t360;
    *(uint8_t*)0x7fff001fefe1 = t361;
    *(uint64_t*)0x7fff001fefe0 = v7355;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7349;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t362;
```
