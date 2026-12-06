# Devirtualized pseudocode — chain bdll_1803a1748

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a1748` |
| seed | `0xde74c6bf10551fdd` |
| insns_emulated | `3141` |
| expected_insns | `714` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4a278b24055a020` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 713 |
| raw mem_writes | 5790 |
| stmts after lifting | 1975 |
| constant-only writes before fold | 1227 |
| constant-only writes after fold  | 1227 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 646 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0xf4a278b240558e1c
   rcx = 0x0
   rdx = 0x7fff001fef90
   r12 = 0x7fff001fef90
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xf4a278b24055a022
```

## CSE common sub-expressions

```
    t1 = (v4091 * v2930)
    t2 = (v5549 - v5551)
    t3 = (v5570 + v5551)
    t4 = (v5593 - v5595)
    t5 = (v5605 + v5595)
    t6 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
    t7 = concat(extract<63:8>(v5831), 0x0)
    t8 = concat(extract<63:8>(v5609), 0x1)
    t9 = concat(extract<63:8>(v5609), 0x0)
   t10 = (v5930 - v5814)
   t11 = (v5946 + v5938)
   t12 = (v6001 * v2930)
   t13 = (v6003 + v6007)
   t14 = (v6017 + v4093)
   t15 = (v6007 - v6040)
   t16 = (v6050 + v6040)
   t17 = (v6073 - v6075)
   t18 = (v6085 + v6075)
   t19 = (v6143 - v6145)
   t20 = (v6155 + v6145)
   t21 = (v6178 - v6180)
   t22 = (v6190 + v6180)
   t23 = (v6213 - v6215)
   t24 = (v6225 + v6215)
   t25 = (v6608 * v6606)
   t26 = (v6614 >> 0x20)
   t27 = (v6623 >> 0x3c)
   t28 = (v6616 >> (zext<64>(extract<7:0>(v6625)) & 0x3f))
   t29 = (v6634 ^ v6610)
   t30 = (v6641 * v6606)
   t31 = (v6648 ^ v6590)
   t32 = (v6598 * v6652)
   t33 = (v6685 ^ v6602)
   t34 = zext<?>(v6698)
   t35 = zext<?>(v6703)
   t36 = (v6722 * v6652)
   t37 = (v6590 ^ v6596)
   t38 = (v6728 ^ v6724)
   t39 = (v6594 * v6652)
   t40 = (v6742 ^ v6604)
   t41 = (v6600 * v6652)
   t42 = (v6757 - v6753)
   t43 = extract<63:56>(v2059)
   t44 = extract<55:48>(v2059)
   t45 = extract<47:40>(v2059)
   t46 = extract<39:32>(v2059)
   t47 = extract<31:24>(v2059)
   t48 = extract<23:16>(v2059)
   t49 = extract<15:8>(v2059)
   t50 = extract<63:56>(v2050)
   t51 = extract<55:48>(v2050)
   t52 = extract<47:40>(v2050)
   t53 = extract<39:32>(v2050)
   t54 = extract<31:24>(v2050)
   t55 = extract<23:16>(v2050)
   t56 = extract<15:8>(v2050)
   t57 = extract<63:56>(v2056)
   t58 = extract<55:48>(v2056)
   t59 = extract<47:40>(v2056)
   t60 = extract<39:32>(v2056)
   t61 = extract<31:24>(v2056)
   t62 = extract<23:16>(v2056)
   t63 = extract<15:8>(v2056)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2049)
   t72 = extract<55:48>(v2049)
   t73 = extract<47:40>(v2049)
   t74 = extract<39:32>(v2049)
   t75 = extract<31:24>(v2049)
   t76 = extract<23:16>(v2049)
   t77 = extract<15:8>(v2049)
   t78 = extract<63:56>(v2055)
   t79 = extract<55:48>(v2055)
   t80 = extract<47:40>(v2055)
   t81 = extract<39:32>(v2055)
   t82 = extract<31:24>(v2055)
   t83 = extract<23:16>(v2055)
   t84 = extract<15:8>(v2055)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2051)
   t93 = extract<55:48>(v2051)
   t94 = extract<47:40>(v2051)
   t95 = extract<39:32>(v2051)
   t96 = extract<31:24>(v2051)
   t97 = extract<23:16>(v2051)
   t98 = extract<15:8>(v2051)
   t99 = extract<63:56>(v2247)
  t100 = extract<55:48>(v2247)
  t101 = extract<47:40>(v2247)
  t102 = extract<39:32>(v2247)
  t103 = extract<31:24>(v2247)
  t104 = extract<23:16>(v2247)
  t105 = extract<15:8>(v2247)
  t106 = extract<63:56>(v2058)
  t107 = extract<55:48>(v2058)
  t108 = extract<47:40>(v2058)
  t109 = extract<39:32>(v2058)
  t110 = extract<31:24>(v2058)
  t111 = extract<23:16>(v2058)
  t112 = extract<15:8>(v2058)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2805)
  t128 = extract<55:48>(v2805)
  t129 = extract<47:40>(v2805)
  t130 = extract<39:32>(v2805)
  t131 = extract<31:24>(v2805)
  t132 = extract<23:16>(v2805)
  t133 = extract<15:8>(v2805)
  t134 = extract<63:56>(v2818)
  t135 = extract<55:48>(v2818)
  t136 = extract<47:40>(v2818)
  t137 = extract<39:32>(v2818)
  t138 = extract<31:24>(v2818)
  t139 = extract<23:16>(v2818)
  t140 = extract<15:8>(v2818)
  t141 = extract<63:56>(v2930)
  t142 = extract<55:48>(v2930)
  t143 = extract<47:40>(v2930)
  t144 = extract<39:32>(v2930)
  t145 = extract<31:24>(v2930)
  t146 = extract<23:16>(v2930)
  t147 = extract<15:8>(v2930)
  t148 = extract<63:56>(v2987)
  t149 = extract<55:48>(v2987)
  t150 = extract<47:40>(v2987)
  t151 = extract<39:32>(v2987)
  t152 = extract<31:24>(v2987)
  t153 = extract<23:16>(v2987)
  t154 = extract<15:8>(v2987)
  t155 = extract<63:56>(v3000)
  t156 = extract<55:48>(v3000)
  t157 = extract<47:40>(v3000)
  t158 = extract<39:32>(v3000)
  t159 = extract<31:24>(v3000)
  t160 = extract<23:16>(v3000)
  t161 = extract<15:8>(v3000)
  t162 = extract<63:56>(v3026)
  t163 = extract<55:48>(v3026)
  t164 = extract<47:40>(v3026)
  t165 = extract<39:32>(v3026)
  t166 = extract<31:24>(v3026)
  t167 = extract<23:16>(v3026)
  t168 = extract<15:8>(v3026)
  t169 = extract<63:56>(v3039)
  t170 = extract<55:48>(v3039)
  t171 = extract<47:40>(v3039)
  t172 = extract<39:32>(v3039)
  t173 = extract<31:24>(v3039)
  t174 = extract<23:16>(v3039)
  t175 = extract<15:8>(v3039)
  t176 = extract<63:56>(v3054)
  t177 = extract<55:48>(v3054)
  t178 = extract<47:40>(v3054)
  t179 = extract<39:32>(v3054)
  t180 = extract<31:24>(v3054)
  t181 = extract<23:16>(v3054)
  t182 = extract<15:8>(v3054)
  t183 = extract<63:56>(v4093)
  t184 = extract<55:48>(v4093)
  t185 = extract<47:40>(v4093)
  t186 = extract<39:32>(v4093)
  t187 = extract<31:24>(v4093)
  t188 = extract<23:16>(v4093)
  t189 = extract<15:8>(v4093)
  t190 = extract<15:0>(v4093)
  t191 = extract<63:56>(v5574)
  t192 = extract<55:48>(v5574)
  t193 = extract<47:40>(v5574)
  t194 = extract<39:32>(v5574)
  t195 = extract<31:24>(v5574)
  t196 = extract<23:16>(v5574)
  t197 = extract<15:8>(v5574)
  t198 = extract<63:56>(v5831)
  t199 = extract<55:48>(v5831)
  t200 = extract<47:40>(v5831)
  t201 = extract<39:32>(v5831)
  t202 = extract<31:24>(v5831)
  t203 = extract<23:16>(v5831)
  t204 = extract<15:8>(v5831)
  t205 = extract<63:56>(v5609)
  t206 = extract<55:48>(v5609)
  t207 = extract<47:40>(v5609)
  t208 = extract<39:32>(v5609)
  t209 = extract<31:24>(v5609)
  t210 = extract<23:16>(v5609)
  t211 = extract<15:8>(v5609)
  t212 = extract<63:56>(v6021)
  t213 = extract<55:48>(v6021)
  t214 = extract<47:40>(v6021)
  t215 = extract<39:32>(v6021)
  t216 = extract<31:24>(v6021)
  t217 = extract<23:16>(v6021)
  t218 = extract<15:8>(v6021)
  t219 = extract<63:56>(v6054)
  t220 = extract<55:48>(v6054)
  t221 = extract<47:40>(v6054)
  t222 = extract<39:32>(v6054)
  t223 = extract<31:24>(v6054)
  t224 = extract<23:16>(v6054)
  t225 = extract<15:8>(v6054)
  t226 = extract<63:56>(v6089)
  t227 = extract<55:48>(v6089)
  t228 = extract<47:40>(v6089)
  t229 = extract<39:32>(v6089)
  t230 = extract<31:24>(v6089)
  t231 = extract<23:16>(v6089)
  t232 = extract<15:8>(v6089)
  t233 = extract<63:56>(v6159)
  t234 = extract<55:48>(v6159)
  t235 = extract<47:40>(v6159)
  t236 = extract<39:32>(v6159)
  t237 = extract<31:24>(v6159)
  t238 = extract<23:16>(v6159)
  t239 = extract<15:8>(v6159)
  t240 = extract<63:56>(v6194)
  t241 = extract<55:48>(v6194)
  t242 = extract<47:40>(v6194)
  t243 = extract<39:32>(v6194)
  t244 = extract<31:24>(v6194)
  t245 = extract<23:16>(v6194)
  t246 = extract<15:8>(v6194)
  t247 = extract<63:56>(v6229)
  t248 = extract<55:48>(v6229)
  t249 = extract<47:40>(v6229)
  t250 = extract<39:32>(v6229)
  t251 = extract<31:24>(v6229)
  t252 = extract<23:16>(v6229)
  t253 = extract<15:8>(v6229)
  t254 = extract<63:56>(v6428)
  t255 = extract<55:48>(v6428)
  t256 = extract<47:40>(v6428)
  t257 = extract<39:32>(v6428)
  t258 = extract<31:24>(v6428)
  t259 = extract<23:16>(v6428)
  t260 = extract<15:8>(v6428)
  t261 = extract<63:56>(v6432)
  t262 = extract<55:48>(v6432)
  t263 = extract<47:40>(v6432)
  t264 = extract<39:32>(v6432)
  t265 = extract<31:24>(v6432)
  t266 = extract<23:16>(v6432)
  t267 = extract<15:8>(v6432)
  t268 = extract<63:56>(v6452)
  t269 = extract<55:48>(v6452)
  t270 = extract<47:40>(v6452)
  t271 = extract<39:32>(v6452)
  t272 = extract<31:24>(v6452)
  t273 = extract<23:16>(v6452)
  t274 = extract<15:8>(v6452)
  t275 = extract<63:56>(v6448)
  t276 = extract<55:48>(v6448)
  t277 = extract<47:40>(v6448)
  t278 = extract<39:32>(v6448)
  t279 = extract<31:24>(v6448)
  t280 = extract<23:16>(v6448)
  t281 = extract<15:8>(v6448)
  t282 = extract<63:56>(v6406)
  t283 = extract<55:48>(v6406)
  t284 = extract<47:40>(v6406)
  t285 = extract<39:32>(v6406)
  t286 = extract<31:24>(v6406)
  t287 = extract<23:16>(v6406)
  t288 = extract<15:8>(v6406)
  t289 = extract<63:56>(v6462)
  t290 = extract<55:48>(v6462)
  t291 = extract<47:40>(v6462)
  t292 = extract<39:32>(v6462)
  t293 = extract<31:24>(v6462)
  t294 = extract<23:16>(v6462)
  t295 = extract<15:8>(v6462)
  t296 = extract<63:56>(v6440)
  t297 = extract<55:48>(v6440)
  t298 = extract<47:40>(v6440)
  t299 = extract<39:32>(v6440)
  t300 = extract<31:24>(v6440)
  t301 = extract<23:16>(v6440)
  t302 = extract<15:8>(v6440)
  t303 = (extract<31:0>(v6652) * 0xffffdf6b)
  t304 = (v6698 ^ 0x4d4b)
  t305 = extract<15:8>(v6703)
  t306 = extract<15:0>(v6703)
  t307 = extract<63:56>(v6746)
  t308 = extract<55:48>(v6746)
  t309 = extract<47:40>(v6746)
  t310 = extract<39:32>(v6746)
  t311 = extract<31:24>(v6746)
  t312 = extract<23:16>(v6746)
  t313 = extract<15:8>(v6746)
  t314 = extract<7:0>(v6759)
  t315 = (0x2 * extract<7:0>(v6759))
  t316 = (0x3 * extract<7:0>(v6759))
  t317 = (0x4 * extract<7:0>(v6759))
  t318 = (0x5 * extract<7:0>(v6759))
  t319 = (0x6 * extract<7:0>(v6759))
  t320 = (0x7 * extract<7:0>(v6759))
  t321 = (0x8 * extract<7:0>(v6759))
  t322 = (0x9 * extract<7:0>(v6759))
  t323 = (0xa * extract<7:0>(v6759))
  t324 = (0xb * extract<7:0>(v6759))
  t325 = (0xc * extract<7:0>(v6759))
  t326 = (0xd * extract<7:0>(v6759))
  t327 = (0xe * extract<7:0>(v6759))
  t328 = (0xf * extract<7:0>(v6759))
  t329 = (0x10 * extract<7:0>(v6759))
  t330 = (0x11 * extract<7:0>(v6759))
  t331 = (0x12 * extract<7:0>(v6759))
  t332 = (0x13 * extract<7:0>(v6759))
  t333 = (0x14 * extract<7:0>(v6759))
  t334 = (0x15 * extract<7:0>(v6759))
  t335 = (0x16 * extract<7:0>(v6759))
  t336 = (0x17 * extract<7:0>(v6759))
  t337 = (0x18 * extract<7:0>(v6759))
  t338 = (0x19 * extract<7:0>(v6759))
  t339 = (0x1a * extract<7:0>(v6759))
  t340 = (0x1b * extract<7:0>(v6759))
  t341 = (0x1c * extract<7:0>(v6759))
  t342 = (0x1d * extract<7:0>(v6759))
  t343 = (0x1e * extract<7:0>(v6759))
  t344 = (0x1f * extract<7:0>(v6759))
  t345 = (0x20 * extract<7:0>(v6759))
  t346 = (0x21 * extract<7:0>(v6759))
  t347 = (0x22 * extract<7:0>(v6759))
  t348 = (0x23 * extract<7:0>(v6759))
  t349 = (0x24 * extract<7:0>(v6759))
  t350 = (0x25 * extract<7:0>(v6759))
  t351 = (0x26 * extract<7:0>(v6759))
  t352 = (0x27 * extract<7:0>(v6759))
  t353 = (0x28 * extract<7:0>(v6759))
  t354 = (0x29 * extract<7:0>(v6759))
  t355 = (0x2a * extract<7:0>(v6759))
  t356 = (0x2b * extract<7:0>(v6759))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181189979: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805d0738: mov rbp, rsp
    rbp = v2770;

    // 0x1805d0742: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805d074d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805d0756: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805d0762: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805d076e: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1805d0776: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1805d07ac: mov rcx, rdx
    rcx = v2889;

    // 0x1805d07af: mov r9, rdx
    r9 = v2889;

    // 0x1805d07c6: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1805d07d5: imul rdx, rsi
    rdx = v2922;

    // 0x1805d07d9: mov r11, rsi
    r11 = v2885;

    // 0x1805d07ed: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1805d07fc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1805d081a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1805d0829: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1805d0838: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1805d0840: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1805d086a: mov rcx, r9
    rcx = v2899;

    // 0x1805d087d: imul rdx, r11
    rdx = v3092;

    // 0x1805d08a1: mov rdx, rsi
    rdx = v3069;

    // 0x1805d08b8: mov r10, rax
    r10 = v3122;

    // 0x1805d08be: mov rax, r13
    rax = v3052;

    // 0x1805d08c9: mov rdi, rdx
    rdi = v3135;

    // 0x1805d08cc: mov r14, rdx
    r14 = v3135;

    // 0x1805d08e1: mov r9, r10
    r9 = v3173;

    // 0x1805d092d: or r8, rcx
    r8 = v3386;

    // 0x1805d0952: mov r14, r10
    r14 = v3173;

    // 0x1805d096a: mov rax, qword ptr [rbp - 0x70]
    rax = v3217;

    // 0x1805d09cc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3440;

    // 0x1805d09d0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3422;

    // 0x1805d09f6: or r8, rdx
    r8 = v3735;

    // 0x1805d0a05: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3052;

    // 0x1805d0a0d: mov rax, qword ptr [rbp - 0x80]
    rax = v3135;

    // 0x1805d0a11: xor rax, qword ptr [rbp - 0x78]
    rax = v3791;

    // 0x1805d0a37: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3422;

    // 0x1805d0aa1: btr r8, 0x3f
    r8 = v3751;

    // 0x1805d0aa6: or r8, rax
    r8 = v4056;

    // 0x1805d0ab0: sub rax, r8
    rax = v4073;

    // 0x1805d0ab3: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2885;

    // 0x1805d0aba: imul rax, r15
    rax = v4075;

    // 0x1805d0abe: mov rcx, rax
    rcx = v4085;

    // 0x1805d0acb: imul rax, qword ptr [rbp - 0x90]
    rax = t1;

    // 0x1805d0ae6: mov r13, qword ptr [rbp - 0x68]
    r13 = v2846;

    // 0x1805d0aed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2889;

    // 0x1805d0af1: mov rcx, rsi
    rcx = v4124;

    // 0x1805d0b04: imul rdx, r15
    rdx = v4138;

    // 0x1805d0b08: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2844;

    // 0x1805d0b47: mov rcx, rsi
    rcx = v4124;

    // 0x1805d0b5a: imul rdx, r15
    rdx = v4221;

    // 0x1805d0b6e: mov rax, qword ptr [rcx + rax]
    rax = v4179;

    // 0x1805d0b83: mov rcx, rsi
    rcx = v4124;

    // 0x1805d0b96: imul rdx, r15
    rdx = v4285;

    // 0x1805d0baa: mov rax, qword ptr [rcx + rax]
    rax = v4179;

    // 0x1805d0bbf: mov rcx, rsi
    rcx = v4124;

    // 0x1805d0bd2: imul rdx, r15
    rdx = v4349;

    // 0x1805d0be6: mov rax, qword ptr [rcx + rax]
    rax = v4179;

    // 0x1805d0bfe: mov rcx, rsi
    rcx = v4124;

    // 0x1805d0c11: imul rdx, r15
    rdx = v4413;

    // 0x1805d0c25: mov rax, qword ptr [rcx + rax]
    rax = v4179;

    // 0x1805d0c3a: mov rcx, rsi
    rcx = v4124;

    // 0x1805d0c4d: imul rdx, r15
    rdx = v4477;

    // 0x1805d0c61: mov rax, qword ptr [rcx + rax]
    rax = v4179;

    // 0x1805d0c79: mov rcx, rsi
    rcx = v4124;

    // 0x1805d0c8c: imul rdx, r15
    rdx = v4541;

    // 0x1805d0ca0: mov rax, qword ptr [rcx + rax]
    rax = v4179;

    // 0x1805d0cb8: mov rdx, rsi
    rdx = v4124;

    // 0x1805d0ccb: imul rcx, r15
    rcx = v4605;

    // 0x1805d0ccf: mov rdx, rdi
    rdx = v4150;

    // 0x1805d0ce2: mov r11, qword ptr [rcx + rax]
    r11 = v4179;

    // 0x1805d0cf3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3013;

    // 0x1805d0d20: imul rax, r15
    rax = v4685;

    // 0x1805d0d31: mov rsi, r11
    rsi = v4637;

    // 0x1805d0d3b: mov rcx, rsi
    rcx = v4724;

    // 0x1805d0d42: mov rax, rsi
    rax = v4724;

    // 0x1805d0d56: mov r9, r11
    r9 = v4637;

    // 0x1805d0d59: mov rbx, r11
    rbx = v4637;

    // 0x1805d0d63: mov rcx, r9
    rcx = v4766;

    // 0x1805d0d6a: mov r11, r9
    r11 = v4766;

    // 0x1805d0d9c: mov r8, rbx
    r8 = v4757;

    // 0x1805d0da6: mov rcx, r8
    rcx = v4845;

    // 0x1805d0dad: mov r9, r8
    r9 = v4845;

    // 0x1805d0dd8: mov r9, rbx
    r9 = v4757;

    // 0x1805d0de6: mov rcx, r9
    rcx = v4923;

    // 0x1805d0ded: mov r11, r9
    r11 = v4923;

    // 0x1805d0e21: mov r9, rbx
    r9 = v4757;

    // 0x1805d0e2b: mov rcx, r9
    rcx = v5006;

    // 0x1805d0e32: mov r11, r9
    r11 = v5006;

    // 0x1805d0e68: mov r12, qword ptr [rbp - 0x10]
    r12 = v3052;

    // 0x1805d0e6c: mov rsi, r12
    rsi = v5085;

    // 0x1805d0e6f: xor rsi, rdx
    rsi = v5083;

    // 0x1805d0e76: mov rcx, rsi
    rcx = v5096;

    // 0x1805d0e7d: mov r8, rsi
    r8 = v5096;

    // 0x1805d0e94: mov r11, r12
    r11 = v5085;

    // 0x1805d0e97: xor r11, r9
    r11 = v5132;

    // 0x1805d0e9e: mov rcx, r11
    rcx = v5143;

    // 0x1805d0ea5: mov rsi, r11
    rsi = v5143;

    // 0x1805d0ec7: mov r9, r12
    r9 = v5085;

    // 0x1805d0eca: xor r9, rdx
    r9 = v5194;

    // 0x1805d0ed1: mov rcx, r9
    rcx = v5205;

    // 0x1805d0ed8: mov r11, r9
    r11 = v5205;

    // 0x1805d0edf: shr r11, cl
    r11 = v5220;

    // 0x1805d0f13: sub r9, rax
    r9 = v5277;

    // 0x1805d0f1d: imul r9, r13
    r9 = v5287;

    // 0x1805d0f31: mov rbx, r12
    rbx = v5085;

    // 0x1805d0f34: xor rbx, rsi
    rbx = v5308;

    // 0x1805d0f3b: mov rcx, rbx
    rcx = v5319;

    // 0x1805d0f42: mov r14, rbx
    r14 = v5319;

    // 0x1805d0f7e: mov rdx, r12
    rdx = v5085;

    // 0x1805d0f81: xor rdx, rbx
    rdx = v5401;

    // 0x1805d0f88: mov rcx, rdx
    rcx = v5412;

    // 0x1805d0f8f: mov rsi, rdx
    rsi = v5412;

    // 0x1805d0fa3: mov rcx, rsi
    rcx = v5452;

    // 0x1805d0fa6: sub rcx, rax
    rcx = v5459;

    // 0x1805d0fb9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x1805d0fc0: add rax, rcx
    rax = v5487;

    // 0x1805d0fdb: add rax, r8
    rax = v5518;

    // 0x1805d0fe2: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x1805d0fe6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4379;

    // 0x1805d0fed: sub rax, rcx
    rax = t2;

    // 0x1805d0ff0: mov r10, r11
    r10 = v5394;

    // 0x1805d0ff3: or r10, r13
    r10 = v5270;

    // 0x1805d0ff6: imul rax, r10
    rax = v5553;

    // 0x1805d0ffa: add rax, rcx
    rax = t3;

    // 0x1805d1001: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3039;

    // 0x1805d1008: mov rax, qword ptr [rbp - 0xe0]
    rax = v2818;

    // 0x1805d100f: sub r8, rax
    r8 = t4;

    // 0x1805d1012: imul r8, r10
    r8 = v5597;

    // 0x1805d1016: add r8, rax
    r8 = t5;

    // 0x1805d1019: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3135;

    // 0x1805d1031: mov rax, qword ptr [rbp - 0x70]
    rax = v3217;

    // 0x1805d1049: or rdx, rax
    rdx = v5675;

    // 0x1805d106c: mov rax, qword ptr [rbp - 0x48]
    rax = v3422;

    // 0x1805d1093: or rdx, rax
    rdx = v5781;

    // 0x1805d1096: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3800;

    // 0x1805d10ae: mov rdi, qword ptr [r12 + rdi]
    rdi = t6;

    // 0x1805d10b2: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x1805d10b9: mov r12, qword ptr [rbp - 0x10]
    r12 = v5530;

    // 0x1805d10c0: mov r12, qword ptr [rbp - 0x50]
    r12 = v5574;

    // 0x1805d10c8: seta r12b
    r12 = t7;

    // 0x1805d10e1: sete r8b
    r8 = t8;

    // 0x1805d10e5: and r8b, bl
    r8 = t9;

    // 0x1805d10e8: or r8b, r12b
    r8 = t9;

    // 0x1805d10eb: xor r8b, cl
    r8 = t9;

    // 0x1805d10f6: btr rdx, 0x3f
    rdx = v5788;

    // 0x1805d10fb: or rdx, r8
    rdx = v5913;

    // 0x1805d1105: sub rsi, rdi
    rsi = t10;

    // 0x1805d1112: add r8, rsi
    r8 = t11;

    // 0x1805d1119: add r8, rdi
    r8 = v5814;

    // 0x1805d111c: sub rdi, rdx
    rdi = v5814;

    // 0x1805d111f: imul rdi, r10
    rdi = v5968;

    // 0x1805d1123: add rdi, rdx
    rdi = v5976;

    // 0x1805d1126: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1805d113c: imul rsi, qword ptr [rbp - 0x90]
    rsi = t12;

    // 0x1805d1144: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2987;

    // 0x1805d114b: add rsi, rdi
    rsi = t13;

    // 0x1805d114e: imul rsi, r10
    rsi = v6009;

    // 0x1805d1152: add rsi, qword ptr [rbp - 0x20]
    rsi = t14;

    // 0x1805d115e: mov rax, qword ptr [rbp - 0x30]
    rax = v4757;

    // 0x1805d1162: sub rdi, rax
    rdi = t15;

    // 0x1805d1165: imul rdi, r10
    rdi = v6042;

    // 0x1805d1169: add rdi, rax
    rdi = t16;

    // 0x1805d1174: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3000;

    // 0x1805d117b: mov rax, qword ptr [rbp - 0x18]
    rax = v4251;

    // 0x1805d117f: sub rsi, rax
    rsi = t17;

    // 0x1805d1182: imul rsi, r10
    rsi = v6077;

    // 0x1805d1186: add rsi, rax
    rsi = t18;

    // 0x1805d1191: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3013;

    // 0x1805d1198: mov rax, qword ptr [rbp - 0xc8]
    rax = v4507;

    // 0x1805d11a2: imul rsi, r10
    rsi = v6112;

    // 0x1805d11b1: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3026;

    // 0x1805d11b8: mov rax, qword ptr [rbp - 0x38]
    rax = v4443;

    // 0x1805d11bc: sub rsi, rax
    rsi = t19;

    // 0x1805d11bf: imul rsi, r10
    rsi = v6147;

    // 0x1805d11c3: add rsi, rax
    rsi = t20;

    // 0x1805d11ce: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3039;

    // 0x1805d11d5: mov rax, qword ptr [rbp - 0xc0]
    rax = v4571;

    // 0x1805d11dc: sub rsi, rax
    rsi = t21;

    // 0x1805d11df: imul rsi, r10
    rsi = v6182;

    // 0x1805d11e3: add rsi, rax
    rsi = t22;

    // 0x1805d11ee: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3054;

    // 0x1805d11f5: mov rax, qword ptr [rbp - 0x40]
    rax = v4315;

    // 0x1805d11f9: sub rsi, rax
    rsi = t23;

    // 0x1805d11fc: imul rsi, r10
    rsi = v6217;

    // 0x1805d1200: add rsi, rax
    rsi = t24;

    // 0x1805d1240: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2831;

    // 0x1805d1260: imul rax, r13
    rax = v6320;

    // 0x1805d126e: imul r13, rcx
    r13 = v6326;

    // 0x1805d1286: add rax, rsi
    rax = v6346;

    // 0x1805d12a1: pop rbp
    rbp = v2057;

    // 0x1803f29d5: mov rsp, r12
    rsp = v5988;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5831;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5609;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5980;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6021;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6089;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6124;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6159;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6194;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6229;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180207b8a: mov r9, r8
    r9 = v6412;

    // 0x180207b8d: mov rsi, rdx
    rsi = v6422;

    // 0x180207b90: mov r15, rcx
    r15 = v6420;

    // 0x180207b9d: movabs r10, 0xbd9906e7def65269
    r10 = 0xbd9906e7def65269;

    // 0x180207bd9: mov r8, rsi
    r8 = v6590;

    // 0x180207bdc: imul r8, rax
    r8 = t25;

    // 0x180207be0: mov rbp, r8
    rbp = v6610;

    // 0x180207be3: shr rbp, 0x20
    rbp = t26;

    // 0x180207be7: mov rcx, r8
    rcx = v6610;

    // 0x180207bea: shr rcx, 0x3c
    rcx = t27;

    // 0x180207bee: movabs rbx, 0x3d9a2c178840a4a
    rbx = 0x3d9a2c178840a4a;

    // 0x180207bf8: shr rbp, cl
    rbp = t28;

    // 0x180207bfb: xor rbp, r8
    rbp = t29;

    // 0x180207bfe: imul rbp, rax
    rbp = t30;

    // 0x180207c02: xor rbp, rsi
    rbp = t31;

    // 0x180207c14: sub r8, rax
    r8 = v6674;

    // 0x180207c81: imul rdi, rbp
    rdi = t32;

    // 0x180207c85: xor rdi, rdx
    rdi = t33;

    // 0x180207c8c: imul ecx, ebp, 0xffffdf6b
    rcx = t34;

    // 0x180207c92: xor ecx, 0x4d4b
    rcx = t35;

    // 0x180207c98: lea r12, [rsp + 0x50]
    r12 = 0x7fff001fef90;

    // 0x180207ca2: mov r8, qword ptr [rax]
    r8 = 0x0;

    // 0x180207ca5: mov rcx, qword ptr [r8 + 8]
    rcx = 0x0;

    // 0x180207cb3: imul rax, rbp
    rax = t36;

    // 0x180207cb7: xor rsi, r10
    rsi = t37;

    // 0x180207cba: xor rsi, rax
    rsi = t38;

    // 0x180207cbd: imul r11, rbp
    r11 = t39;

    // 0x180207cc1: xor r11, r13
    r11 = t40;

    // 0x180207cc4: imul r14, rbp
    r14 = t41;

    // 0x180207ccf: sub rax, r14
    rax = t42;

    // 0x180207cd7: mov rdx, r12
    rdx = v6711;

    // 0x180207cda: mov r13, r9
    r13 = v6588;

    // 0x180207cdd: mov r9, rsi
    r9 = v6735;

    // 0x180207ce0: call rax
    rsp = 0x7fff001fef38;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t43;
    *(uint8_t*)0x7fff001fee4e = t44;
    *(uint8_t*)0x7fff001fee4d = t45;
    *(uint8_t*)0x7fff001fee4c = t46;
    *(uint8_t*)0x7fff001fee4b = t47;
    *(uint8_t*)0x7fff001fee4a = t48;
    *(uint8_t*)0x7fff001fee49 = t49;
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
    *(uint8_t*)0x7fff001fee7f = t50;
    *(uint8_t*)0x7fff001fee7e = t51;
    *(uint8_t*)0x7fff001fee7d = t52;
    *(uint8_t*)0x7fff001fee7c = t53;
    *(uint8_t*)0x7fff001fee7b = t54;
    *(uint8_t*)0x7fff001fee7a = t55;
    *(uint8_t*)0x7fff001fee79 = t56;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t57;
    *(uint8_t*)0x7fff001fee26 = t58;
    *(uint8_t*)0x7fff001fee25 = t59;
    *(uint8_t*)0x7fff001fee24 = t60;
    *(uint8_t*)0x7fff001fee23 = t61;
    *(uint8_t*)0x7fff001fee22 = t62;
    *(uint8_t*)0x7fff001fee21 = t63;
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
    *(uint8_t*)0x7fff001feebf = t64;
    *(uint8_t*)0x7fff001feebe = t65;
    *(uint8_t*)0x7fff001feebd = t66;
    *(uint8_t*)0x7fff001feebc = t67;
    *(uint8_t*)0x7fff001feebb = t68;
    *(uint8_t*)0x7fff001feeba = t69;
    *(uint8_t*)0x7fff001feeb9 = t70;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t71;
    *(uint8_t*)0x7fff001feec6 = t72;
    *(uint8_t*)0x7fff001feec5 = t73;
    *(uint8_t*)0x7fff001feec4 = t74;
    *(uint8_t*)0x7fff001feec3 = t75;
    *(uint8_t*)0x7fff001feec2 = t76;
    *(uint8_t*)0x7fff001feec1 = t77;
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
    *(uint8_t*)0x7fff001feee7 = t78;
    *(uint8_t*)0x7fff001feee6 = t79;
    *(uint8_t*)0x7fff001feee5 = t80;
    *(uint8_t*)0x7fff001feee4 = t81;
    *(uint8_t*)0x7fff001feee3 = t82;
    *(uint8_t*)0x7fff001feee2 = t83;
    *(uint8_t*)0x7fff001feee1 = t84;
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
    *(uint8_t*)0x7fff001feeff = t85;
    *(uint8_t*)0x7fff001feefe = t86;
    *(uint8_t*)0x7fff001feefd = t87;
    *(uint8_t*)0x7fff001feefc = t88;
    *(uint8_t*)0x7fff001feefb = t89;
    *(uint8_t*)0x7fff001feefa = t90;
    *(uint8_t*)0x7fff001feef9 = t91;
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
    *(uint8_t*)0x7fff001fef0f = t92;
    *(uint8_t*)0x7fff001fef0e = t93;
    *(uint8_t*)0x7fff001fef0d = t94;
    *(uint8_t*)0x7fff001fef0c = t95;
    *(uint8_t*)0x7fff001fef0b = t96;
    *(uint8_t*)0x7fff001fef0a = t97;
    *(uint8_t*)0x7fff001fef09 = t98;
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
    *(uint8_t*)0x7fff001fef37 = t99;
    *(uint8_t*)0x7fff001fef36 = t100;
    *(uint8_t*)0x7fff001fef35 = t101;
    *(uint8_t*)0x7fff001fef34 = t102;
    *(uint8_t*)0x7fff001fef33 = t103;
    *(uint8_t*)0x7fff001fef32 = t104;
    *(uint8_t*)0x7fff001fef31 = t105;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t106;
    *(uint8_t*)0x7fff001fef66 = t107;
    *(uint8_t*)0x7fff001fef65 = t108;
    *(uint8_t*)0x7fff001fef64 = t109;
    *(uint8_t*)0x7fff001fef63 = t110;
    *(uint8_t*)0x7fff001fef62 = t111;
    *(uint8_t*)0x7fff001fef61 = t112;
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
    *(uint8_t*)0x7fff001fef7f = t113;
    *(uint8_t*)0x7fff001fef7e = t114;
    *(uint8_t*)0x7fff001fef7d = t115;
    *(uint8_t*)0x7fff001fef7c = t116;
    *(uint8_t*)0x7fff001fef7b = t117;
    *(uint8_t*)0x7fff001fef7a = t118;
    *(uint8_t*)0x7fff001fef79 = t119;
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
    *(uint8_t*)0x7fff001fefbf = t120;
    *(uint8_t*)0x7fff001fefbe = t121;
    *(uint8_t*)0x7fff001fefbd = t122;
    *(uint8_t*)0x7fff001fefbc = t123;
    *(uint8_t*)0x7fff001fefbb = t124;
    *(uint8_t*)0x7fff001fefba = t125;
    *(uint8_t*)0x7fff001fefb9 = t126;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a175f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18118998a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18118999b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805d0737: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805d0746: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xcc;
    *(uint8_t*)0x7fff001fed8e = 0x9e;
    *(uint8_t*)0x7fff001fed8d = 0x68;
    *(uint8_t*)0x7fff001fed8c = 0xd4;
    *(uint8_t*)0x7fff001fed8b = 0x28;
    *(uint8_t*)0x7fff001fed8a = 0x9c;
    *(uint8_t*)0x7fff001fed89 = 0x18;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1805d0752: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t127;
    *(uint8_t*)0x7fff001fede6 = t128;
    *(uint8_t*)0x7fff001fede5 = t129;
    *(uint8_t*)0x7fff001fede4 = t130;
    *(uint8_t*)0x7fff001fede3 = t131;
    *(uint8_t*)0x7fff001fede2 = t132;
    *(uint8_t*)0x7fff001fede1 = t133;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1805d075b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t134;
    *(uint8_t*)0x7fff001fed56 = t135;
    *(uint8_t*)0x7fff001fed55 = t136;
    *(uint8_t*)0x7fff001fed54 = t137;
    *(uint8_t*)0x7fff001fed53 = t138;
    *(uint8_t*)0x7fff001fed52 = t139;
    *(uint8_t*)0x7fff001fed51 = t140;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x1805d0767: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v2831;

    // 0x1805d0797: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6a1563a1ecaef8;

    // 0x1805d079a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xc3;
    *(uint8_t*)0x7fff001fedce = 0x27;
    *(uint8_t*)0x7fff001fedcd = 0x4e;
    *(uint8_t*)0x7fff001fedcc = 0xbc;
    *(uint8_t*)0x7fff001fedcb = 0x60;
    *(uint8_t*)0x7fff001fedca = 0xed;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2846;

    // 0x1805d07b2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2889;

    // 0x1805d07ce: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t141;
    *(uint8_t*)0x7fff001feda6 = t142;
    *(uint8_t*)0x7fff001feda5 = t143;
    *(uint8_t*)0x7fff001feda4 = t144;
    *(uint8_t*)0x7fff001feda3 = t145;
    *(uint8_t*)0x7fff001feda2 = t146;
    *(uint8_t*)0x7fff001feda1 = t147;
    *(uint64_t*)0x7fff001feda0 = v2930;

    // 0x1805d07dc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2885;

    // 0x1805d07e6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x1805d07f5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t148;
    *(uint8_t*)0x7fff001fed4e = t149;
    *(uint8_t*)0x7fff001fed4d = t150;
    *(uint8_t*)0x7fff001fed4c = t151;
    *(uint8_t*)0x7fff001fed4b = t152;
    *(uint8_t*)0x7fff001fed4a = t153;
    *(uint8_t*)0x7fff001fed49 = t154;
    *(uint64_t*)0x7fff001fed48 = v2987;

    // 0x1805d0804: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t155;
    *(uint8_t*)0x7fff001fed46 = t156;
    *(uint8_t*)0x7fff001fed45 = t157;
    *(uint8_t*)0x7fff001fed44 = t158;
    *(uint8_t*)0x7fff001fed43 = t159;
    *(uint8_t*)0x7fff001fed42 = t160;
    *(uint8_t*)0x7fff001fed41 = t161;
    *(uint64_t*)0x7fff001fed40 = v3000;

    // 0x1805d0813: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3013;

    // 0x1805d0822: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t162;
    *(uint8_t*)0x7fff001fed3e = t163;
    *(uint8_t*)0x7fff001fed3d = t164;
    *(uint8_t*)0x7fff001fed3c = t165;
    *(uint8_t*)0x7fff001fed3b = t166;
    *(uint8_t*)0x7fff001fed3a = t167;
    *(uint8_t*)0x7fff001fed39 = t168;
    *(uint64_t*)0x7fff001fed38 = v3026;

    // 0x1805d0831: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t169;
    *(uint8_t*)0x7fff001fed96 = t170;
    *(uint8_t*)0x7fff001fed95 = t171;
    *(uint8_t*)0x7fff001fed94 = t172;
    *(uint8_t*)0x7fff001fed93 = t173;
    *(uint8_t*)0x7fff001fed92 = t174;
    *(uint8_t*)0x7fff001fed91 = t175;
    *(uint64_t*)0x7fff001fed90 = v3039;

    // 0x1805d0848: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t176;
    *(uint8_t*)0x7fff001fed36 = t177;
    *(uint8_t*)0x7fff001fed35 = t178;
    *(uint8_t*)0x7fff001fed34 = t179;
    *(uint8_t*)0x7fff001fed33 = t180;
    *(uint8_t*)0x7fff001fed32 = t181;
    *(uint8_t*)0x7fff001fed31 = t182;
    *(uint64_t*)0x7fff001fed30 = v3054;

    // 0x1805d08c1: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3052;

    // 0x1805d08cf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3135;

    // 0x1805d08d7: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3217;

    // 0x1805d08e4: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3173;

    // 0x1805d08ec: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1805d08f6: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d08fe: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1805d0901: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0906: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1805d090b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d091a: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3339;

    // 0x1805d093d: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3422;

    // 0x1805d0945: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3440;

    // 0x1805d094f: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1805d0964: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0973: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0988: mov dword ptr [rbp - 0x5c], r9d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1805d098c: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0995: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1805d099d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d09b6: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d09da: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1805d0a19: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3800;

    // 0x1805d0a2b: cmp dword ptr [rbp - 0x40], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a3e: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a4e: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1805d0a51: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a6c: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1805d0a71: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a86: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a93: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1805d0ad3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t183;
    *(uint8_t*)0x7fff001fee16 = t184;
    *(uint8_t*)0x7fff001fee15 = t185;
    *(uint8_t*)0x7fff001fee14 = t186;
    *(uint8_t*)0x7fff001fee13 = t187;
    *(uint8_t*)0x7fff001fee12 = t188;
    *(uint8_t*)0x7fff001fee11 = t189;
    *(uint64_t*)0x7fff001fee10 = v4093;

    // 0x1805d0ad7: mov word ptr [rcx + r8], ax
    *(uint8_t*)0x7fff001fed21 = t189;
    *(uint16_t*)0x7fff001fed20 = t190;

    // 0x1805d0b36: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed27 = 0xab;
    *(uint8_t*)0x7fff001fed26 = 0xf4;
    *(uint8_t*)0x7fff001fed25 = 0xe5;
    *(uint8_t*)0x7fff001fed24 = 0xb9;
    *(uint8_t*)0x7fff001fed23 = 0x46;
    *(uint8_t*)0x7fff001fed22 = 0x5d;
    *(uint8_t*)0x7fff001fed21 = 0x10;
    *(uint64_t*)0x7fff001fed20 = v4179;

    // 0x1805d0b72: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xab;
    *(uint8_t*)0x7fff001fee1e = 0xf4;
    *(uint8_t*)0x7fff001fee1d = 0xe5;
    *(uint8_t*)0x7fff001fee1c = 0xb9;
    *(uint8_t*)0x7fff001fee1b = 0x46;
    *(uint8_t*)0x7fff001fee1a = 0x5d;
    *(uint8_t*)0x7fff001fee19 = 0x10;
    *(uint64_t*)0x7fff001fee18 = v4251;

    // 0x1805d0bae: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xab;
    *(uint8_t*)0x7fff001fedf6 = 0xf4;
    *(uint8_t*)0x7fff001fedf5 = 0xe5;
    *(uint8_t*)0x7fff001fedf4 = 0xb9;
    *(uint8_t*)0x7fff001fedf3 = 0x46;
    *(uint8_t*)0x7fff001fedf2 = 0x5d;
    *(uint8_t*)0x7fff001fedf1 = 0x10;
    *(uint64_t*)0x7fff001fedf0 = v4315;

    // 0x1805d0bea: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xab;
    *(uint8_t*)0x7fff001fed7e = 0xf4;
    *(uint8_t*)0x7fff001fed7d = 0xe5;
    *(uint8_t*)0x7fff001fed7c = 0xb9;
    *(uint8_t*)0x7fff001fed7b = 0x46;
    *(uint8_t*)0x7fff001fed7a = 0x5d;
    *(uint8_t*)0x7fff001fed79 = 0x10;
    *(uint64_t*)0x7fff001fed78 = v4379;

    // 0x1805d0c29: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xab;
    *(uint8_t*)0x7fff001fedfe = 0xf4;
    *(uint8_t*)0x7fff001fedfd = 0xe5;
    *(uint8_t*)0x7fff001fedfc = 0xb9;
    *(uint8_t*)0x7fff001fedfb = 0x46;
    *(uint8_t*)0x7fff001fedfa = 0x5d;
    *(uint8_t*)0x7fff001fedf9 = 0x10;
    *(uint64_t*)0x7fff001fedf8 = v4443;

    // 0x1805d0c65: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xab;
    *(uint8_t*)0x7fff001fed6e = 0xf4;
    *(uint8_t*)0x7fff001fed6d = 0xe5;
    *(uint8_t*)0x7fff001fed6c = 0xb9;
    *(uint8_t*)0x7fff001fed6b = 0x46;
    *(uint8_t*)0x7fff001fed6a = 0x5d;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = v4507;

    // 0x1805d0ca4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xab;
    *(uint8_t*)0x7fff001fed76 = 0xf4;
    *(uint8_t*)0x7fff001fed75 = 0xe5;
    *(uint8_t*)0x7fff001fed74 = 0xb9;
    *(uint8_t*)0x7fff001fed73 = 0x46;
    *(uint8_t*)0x7fff001fed72 = 0x5d;
    *(uint8_t*)0x7fff001fed71 = 0x10;
    *(uint64_t*)0x7fff001fed70 = v4571;

    // 0x1805d0ddb: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0xab;
    *(uint8_t*)0x7fff001fee06 = 0xf4;
    *(uint8_t*)0x7fff001fee05 = 0xe5;
    *(uint8_t*)0x7fff001fee04 = 0xb9;
    *(uint8_t*)0x7fff001fee03 = 0x46;
    *(uint8_t*)0x7fff001fee02 = 0x5d;
    *(uint8_t*)0x7fff001fee01 = 0x10;
    *(uint64_t*)0x7fff001fee00 = v4757;

    // 0x1805d0e52: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf37f8d6931b090c4;

    // 0x1805d0f66: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd03431bcdc109eff;

    // 0x1805d0fc3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xcc;
    *(uint8_t*)0x7fff001fee0e = 0x9e;
    *(uint8_t*)0x7fff001fee0d = 0x68;
    *(uint8_t*)0x7fff001fee0c = 0xd4;
    *(uint8_t*)0x7fff001fee0b = 0x28;
    *(uint8_t*)0x7fff001fee0a = 0x9c;
    *(uint8_t*)0x7fff001fee09 = 0x18;
    *(uint64_t*)0x7fff001fee08 = v5489;

    // 0x1805d0fde: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xa7;
    *(uint8_t*)0x7fff001fee26 = 0x36;
    *(uint8_t*)0x7fff001fee25 = 0xd9;
    *(uint8_t*)0x7fff001fee24 = 0xc4;
    *(uint8_t*)0x7fff001fee23 = 0x5b;
    *(uint8_t*)0x7fff001fee22 = 0xad;
    *(uint8_t*)0x7fff001fee21 = 0xf4;
    *(uint64_t*)0x7fff001fee20 = v5530;

    // 0x1805d0ffd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t191;
    *(uint8_t*)0x7fff001fede6 = t192;
    *(uint8_t*)0x7fff001fede5 = t193;
    *(uint8_t*)0x7fff001fede4 = t194;
    *(uint8_t*)0x7fff001fede3 = t195;
    *(uint8_t*)0x7fff001fede2 = t196;
    *(uint8_t*)0x7fff001fede1 = t197;
    *(uint64_t*)0x7fff001fede0 = v5574;

    // 0x1805d102a: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d1057: cmp dword ptr [rbp - 0x5c], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d1061: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d10a0: cmp dword ptr [rbp - 0x54], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d10bd: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = 0xa7;
    *(uint8_t*)0x7fff001fee46 = 0x36;
    *(uint8_t*)0x7fff001fee45 = 0xd9;
    *(uint8_t*)0x7fff001fee44 = 0xc4;
    *(uint8_t*)0x7fff001fee43 = 0x5b;
    *(uint8_t*)0x7fff001fee42 = 0xad;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v5818;

    // 0x1805d10c4: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
    *(uint64_t*)0x7fff001fee48 = v5831;

    // 0x1805d10cc: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t205;
    *(uint8_t*)0x7fff001fee7e = t206;
    *(uint8_t*)0x7fff001fee7d = t207;
    *(uint8_t*)0x7fff001fee7c = t208;
    *(uint8_t*)0x7fff001fee7b = t209;
    *(uint8_t*)0x7fff001fee7a = t210;
    *(uint8_t*)0x7fff001fee79 = t211;
    *(uint64_t*)0x7fff001fee78 = v5609;

    // 0x1805d10dc: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d112d: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = v1071;
    *(uint8_t*)0x7fff001feebe = v1069;
    *(uint8_t*)0x7fff001feebd = v1067;
    *(uint8_t*)0x7fff001feebc = v1065;
    *(uint8_t*)0x7fff001feebb = v1063;
    *(uint8_t*)0x7fff001feeba = v1061;
    *(uint8_t*)0x7fff001feeb9 = v1059;
    *(uint64_t*)0x7fff001feeb8 = v5980;

    // 0x1805d1156: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t212;
    *(uint8_t*)0x7fff001feec6 = t213;
    *(uint8_t*)0x7fff001feec5 = t214;
    *(uint8_t*)0x7fff001feec4 = t215;
    *(uint8_t*)0x7fff001feec3 = t216;
    *(uint8_t*)0x7fff001feec2 = t217;
    *(uint8_t*)0x7fff001feec1 = t218;
    *(uint64_t*)0x7fff001feec0 = v6021;

    // 0x1805d116c: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t219;
    *(uint8_t*)0x7fff001feefe = t220;
    *(uint8_t*)0x7fff001feefd = t221;
    *(uint8_t*)0x7fff001feefc = t222;
    *(uint8_t*)0x7fff001feefb = t223;
    *(uint8_t*)0x7fff001feefa = t224;
    *(uint8_t*)0x7fff001feef9 = t225;
    *(uint64_t*)0x7fff001feef8 = v6054;

    // 0x1805d1189: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t226;
    *(uint8_t*)0x7fff001fef36 = t227;
    *(uint8_t*)0x7fff001fef35 = t228;
    *(uint8_t*)0x7fff001fef34 = t229;
    *(uint8_t*)0x7fff001fef33 = t230;
    *(uint8_t*)0x7fff001fef32 = t231;
    *(uint8_t*)0x7fff001fef31 = t232;
    *(uint64_t*)0x7fff001fef30 = v6089;

    // 0x1805d11a9: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v6124;

    // 0x1805d11c6: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
    *(uint64_t*)0x7fff001fef60 = v6159;

    // 0x1805d11e6: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t240;
    *(uint8_t*)0x7fff001fef7e = t241;
    *(uint8_t*)0x7fff001fef7d = t242;
    *(uint8_t*)0x7fff001fef7c = t243;
    *(uint8_t*)0x7fff001fef7b = t244;
    *(uint8_t*)0x7fff001fef7a = t245;
    *(uint8_t*)0x7fff001fef79 = t246;
    *(uint64_t*)0x7fff001fef78 = v6194;

    // 0x1805d1203: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t247;
    *(uint8_t*)0x7fff001fefbe = t248;
    *(uint8_t*)0x7fff001fefbd = t249;
    *(uint8_t*)0x7fff001fefbc = t250;
    *(uint8_t*)0x7fff001fefbb = t251;
    *(uint8_t*)0x7fff001fefba = t252;
    *(uint8_t*)0x7fff001fefb9 = t253;
    *(uint64_t*)0x7fff001fefb8 = v6229;

    // 0x1805d120b: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = v1071;
    *(uint8_t*)0x7fff001fefde = v1069;
    *(uint8_t*)0x7fff001fefdd = v1067;
    *(uint8_t*)0x7fff001fefdc = v1065;
    *(uint8_t*)0x7fff001fefdb = v1063;
    *(uint8_t*)0x7fff001fefda = v1061;
    *(uint8_t*)0x7fff001fefd9 = v1059;
    *(uint64_t*)0x7fff001fefd8 = v5960;

    // 0x1805d122e: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6270;

    // 0x1805d124e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6301;

    // 0x1803f29d8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1803f29dd;

    // 0x1803f29e5: call 0x180207b7a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1803f29ea;

    // 0x180207b7a: push r15
    *(uint8_t*)0x7fff001feff7 = t254;
    *(uint8_t*)0x7fff001feff6 = t255;
    *(uint8_t*)0x7fff001feff5 = t256;
    *(uint8_t*)0x7fff001feff4 = t257;
    *(uint8_t*)0x7fff001feff3 = t258;
    *(uint8_t*)0x7fff001feff2 = t259;
    *(uint8_t*)0x7fff001feff1 = t260;
    *(uint64_t*)0x7fff001feff0 = v6428;

    // 0x180207b7c: push r14
    *(uint8_t*)0x7fff001fefef = t261;
    *(uint8_t*)0x7fff001fefee = t262;
    *(uint8_t*)0x7fff001fefed = t263;
    *(uint8_t*)0x7fff001fefec = t264;
    *(uint8_t*)0x7fff001fefeb = t265;
    *(uint8_t*)0x7fff001fefea = t266;
    *(uint8_t*)0x7fff001fefe9 = t267;
    *(uint64_t*)0x7fff001fefe8 = v6432;

    // 0x180207b7e: push r13
    *(uint8_t*)0x7fff001fefe7 = t268;
    *(uint8_t*)0x7fff001fefe6 = t269;
    *(uint8_t*)0x7fff001fefe5 = t270;
    *(uint8_t*)0x7fff001fefe4 = t271;
    *(uint8_t*)0x7fff001fefe3 = t272;
    *(uint8_t*)0x7fff001fefe2 = t273;
    *(uint8_t*)0x7fff001fefe1 = t274;
    *(uint64_t*)0x7fff001fefe0 = v6452;

    // 0x180207b80: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6442;

    // 0x180207b82: push rsi
    *(uint8_t*)0x7fff001fefd7 = t275;
    *(uint8_t*)0x7fff001fefd6 = t276;
    *(uint8_t*)0x7fff001fefd5 = t277;
    *(uint8_t*)0x7fff001fefd4 = t278;
    *(uint8_t*)0x7fff001fefd3 = t279;
    *(uint8_t*)0x7fff001fefd2 = t280;
    *(uint8_t*)0x7fff001fefd1 = t281;
    *(uint64_t*)0x7fff001fefd0 = v6448;

    // 0x180207b83: push rdi
    *(uint8_t*)0x7fff001fefcf = t282;
    *(uint8_t*)0x7fff001fefce = t283;
    *(uint8_t*)0x7fff001fefcd = t284;
    *(uint8_t*)0x7fff001fefcc = t285;
    *(uint8_t*)0x7fff001fefcb = t286;
    *(uint8_t*)0x7fff001fefca = t287;
    *(uint8_t*)0x7fff001fefc9 = t288;
    *(uint64_t*)0x7fff001fefc8 = v6406;

    // 0x180207b84: push rbp
    *(uint8_t*)0x7fff001fefc7 = t289;
    *(uint8_t*)0x7fff001fefc6 = t290;
    *(uint8_t*)0x7fff001fefc5 = t291;
    *(uint8_t*)0x7fff001fefc4 = t292;
    *(uint8_t*)0x7fff001fefc3 = t293;
    *(uint8_t*)0x7fff001fefc2 = t294;
    *(uint8_t*)0x7fff001fefc1 = t295;
    *(uint64_t*)0x7fff001fefc0 = v6462;

    // 0x180207b85: push rbx
    *(uint8_t*)0x7fff001fefbf = t296;
    *(uint8_t*)0x7fff001fefbe = t297;
    *(uint8_t*)0x7fff001fefbd = t298;
    *(uint8_t*)0x7fff001fefbc = t299;
    *(uint8_t*)0x7fff001fefbb = t300;
    *(uint8_t*)0x7fff001fefba = t301;
    *(uint8_t*)0x7fff001fefb9 = t302;
    *(uint64_t*)0x7fff001fefb8 = v6440;

    // 0x180207c05: mov qword ptr [rsp + 0x70], r15
    *(uint8_t*)0x7fff001fefb7 = v1071;
    *(uint8_t*)0x7fff001fefb6 = v1069;
    *(uint8_t*)0x7fff001fefb5 = v1067;
    *(uint8_t*)0x7fff001fefb4 = v1065;
    *(uint8_t*)0x7fff001fefb3 = v1063;
    *(uint8_t*)0x7fff001fefb2 = v1061;
    *(uint8_t*)0x7fff001fefb1 = v1059;
    *(uint64_t*)0x7fff001fefb0 = v6592;

    // 0x180207c8c: imul ecx, ebp, 0xffffdf6b
    *(bytes<0>*)<sym> = t303;

    // 0x180207c92: xor ecx, 0x4d4b
    *(bytes<0>*)<sym> = t304;

    // 0x180207c9d: mov word ptr [r12], cx
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint16_t*)0x7fff001fef90 = t306;

    // 0x180207cd2: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
    *(uint64_t*)0x7fff001fef60 = v6746;

    // 0x180207ce0: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x20;
    *(uint8_t*)0x7fff001fef39 = 0x7c;
    *(uint64_t*)0x7fff001fef38 = 0x180207ce2;

    // 0xf4a278b240558e1c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t314;
    *(uint8_t*)0xf4a278b240558e1c = t314;

    // 0xf4a278b240558e1e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t315;
    *(uint8_t*)0xf4a278b240558e1c = t315;

    // 0xf4a278b240558e20: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t316;
    *(uint8_t*)0xf4a278b240558e1c = t316;

    // 0xf4a278b240558e22: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t317;
    *(uint8_t*)0xf4a278b240558e1c = t317;

    // 0xf4a278b240558e24: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t318;
    *(uint8_t*)0xf4a278b240558e1c = t318;

    // 0xf4a278b240558e26: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t319;
    *(uint8_t*)0xf4a278b240558e1c = t319;

    // 0xf4a278b240558e28: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t320;
    *(uint8_t*)0xf4a278b240558e1c = t320;

    // 0xf4a278b240558e2a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t321;
    *(uint8_t*)0xf4a278b240558e1c = t321;

    // 0xf4a278b240558e2c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t322;
    *(uint8_t*)0xf4a278b240558e1c = t322;

    // 0xf4a278b240558e2e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t323;
    *(uint8_t*)0xf4a278b240558e1c = t323;

    // 0xf4a278b240558e30: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t324;
    *(uint8_t*)0xf4a278b240558e1c = t324;

    // 0xf4a278b240558e32: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t325;
    *(uint8_t*)0xf4a278b240558e1c = t325;

    // 0xf4a278b240558e34: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t326;
    *(uint8_t*)0xf4a278b240558e1c = t326;

    // 0xf4a278b240558e36: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t327;
    *(uint8_t*)0xf4a278b240558e1c = t327;

    // 0xf4a278b240558e38: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t328;
    *(uint8_t*)0xf4a278b240558e1c = t328;

    // 0xf4a278b240558e3a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t329;
    *(uint8_t*)0xf4a278b240558e1c = t329;

    // 0xf4a278b240558e3c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t330;
    *(uint8_t*)0xf4a278b240558e1c = t330;

    // 0xf4a278b240558e3e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t331;
    *(uint8_t*)0xf4a278b240558e1c = t331;

    // 0xf4a278b240558e40: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t332;
    *(uint8_t*)0xf4a278b240558e1c = t332;

    // 0xf4a278b240558e42: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t333;
    *(uint8_t*)0xf4a278b240558e1c = t333;

    // 0xf4a278b240558e44: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t334;
    *(uint8_t*)0xf4a278b240558e1c = t334;

    // 0xf4a278b240558e46: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t335;
    *(uint8_t*)0xf4a278b240558e1c = t335;

    // 0xf4a278b240558e48: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t336;
    *(uint8_t*)0xf4a278b240558e1c = t336;

    // 0xf4a278b240558e4a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t337;
    *(uint8_t*)0xf4a278b240558e1c = t337;

    // 0xf4a278b240558e4c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t338;
    *(uint8_t*)0xf4a278b240558e1c = t338;

    // 0xf4a278b240558e4e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t339;
    *(uint8_t*)0xf4a278b240558e1c = t339;

    // 0xf4a278b240558e50: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t340;
    *(uint8_t*)0xf4a278b240558e1c = t340;

    // 0xf4a278b240558e52: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t341;
    *(uint8_t*)0xf4a278b240558e1c = t341;

    // 0xf4a278b240558e54: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t342;
    *(uint8_t*)0xf4a278b240558e1c = t342;

    // 0xf4a278b240558e56: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t343;
    *(uint8_t*)0xf4a278b240558e1c = t343;

    // 0xf4a278b240558e58: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t344;
    *(uint8_t*)0xf4a278b240558e1c = t344;

    // 0xf4a278b240558e5a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t345;
    *(uint8_t*)0xf4a278b240558e1c = t345;

    // 0xf4a278b240558e5c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t346;
    *(uint8_t*)0xf4a278b240558e1c = t346;

    // 0xf4a278b240558e5e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t347;
    *(uint8_t*)0xf4a278b240558e1c = t347;

    // 0xf4a278b240558e60: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t348;
    *(uint8_t*)0xf4a278b240558e1c = t348;

    // 0xf4a278b240558e62: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t349;
    *(uint8_t*)0xf4a278b240558e1c = t349;

    // 0xf4a278b240558e64: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t350;
    *(uint8_t*)0xf4a278b240558e1c = t350;

    // 0xf4a278b240558e66: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t351;
    *(uint8_t*)0xf4a278b240558e1c = t351;

    // 0xf4a278b240558e68: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t352;
    *(uint8_t*)0xf4a278b240558e1c = t352;

    // 0xf4a278b240558e6a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t353;
    *(uint8_t*)0xf4a278b240558e1c = t353;

    // 0xf4a278b240558e6c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t354;
    *(uint8_t*)0xf4a278b240558e1c = t354;

    // 0xf4a278b240558e6e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t355;
    *(uint8_t*)0xf4a278b240558e1c = t355;

    // 0xf4a278b240558e70: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t356;
    *(uint8_t*)0xf4a278b240558e1c = t356;
```
