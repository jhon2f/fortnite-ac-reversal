# Devirtualized pseudocode — chain bdll_1803b3f6b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b3f6b` |
| seed | `0x3d893c873c887f47` |
| insns_emulated | `1019` |
| expected_insns | `927` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 917 |
| raw mem_writes | 1035 |
| stmts after lifting | 1952 |
| constant-only writes before fold | 1162 |
| constant-only writes after fold  | 1162 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 583 |
| CSE duplicate RHS avoided | 16 |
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
    t1 = (v2826 - v2818)
    t2 = (v3510 - v3027)
    t3 = (v2824 - v4112)
    t4 = (v4114 - v4128)
    t5 = (v4143 + v4135)
    t6 = (v4170 - v4155)
    t7 = (v4186 + v4178)
    t8 = (v4128 + v4112)
    t9 = (v4145 - v4155)
   t10 = (v4209 + v4155)
   t11 = (v4217 - v4233)
   t12 = (v4225 + v4233)
   t13 = (v4245 + v4253)
   t14 = (v4770 ^ v4766)
   t15 = (v4772 * v4766)
   t16 = (v4783 >> 0x3c)
   t17 = (v4792 >> 0x20)
   t18 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t19 = (v4801 ^ v4779)
   t20 = (v4808 * v4766)
   t21 = (v4821 ^ v4819)
   t22 = (v4825 * v4819)
   t23 = (v4836 >> 0x3c)
   t24 = (v4845 >> 0x20)
   t25 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t26 = (v4854 ^ v4832)
   t27 = (v4861 * v4819)
   t28 = (v4815 ^ v4868)
   t29 = (v4879 ^ v4872)
   t30 = (v4903 ^ v4901)
   t31 = (v4905 * v4901)
   t32 = (v4916 >> 0x3c)
   t33 = (v4925 >> 0x20)
   t34 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t35 = (v4934 ^ v4912)
   t36 = (v4941 * v4901)
   t37 = (v4948 ^ v4868)
   t38 = (v4959 ^ v4952)
   t39 = (v5039 | v4961)
   t40 = concat(extract<63:8>(v5041), ((v5046 == 1) ? 0x1 : 0x0))
   t41 = (v5052 ^ v5050)
   t42 = (v5054 * v5050)
   t43 = (v5065 >> 0x3c)
   t44 = (v5074 >> 0x20)
   t45 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t46 = (v5083 ^ v5061)
   t47 = (v5090 * v5050)
   t48 = concat(0x0, (0x1 & ((v5046 == 1) ? 0x1 : 0x0)))
   t49 = (v5097 ^ v4868)
   t50 = (v5115 ^ v5108)
   t51 = concat(0x0, ((v5122 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5140)
   t53 = zext<?>(v5143)
   t54 = (v5166 ^ v5164)
   t55 = (v5168 * v5164)
   t56 = (v5179 >> 0x3c)
   t57 = (v5188 >> 0x20)
   t58 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
   t59 = (v5197 ^ v5175)
   t60 = (v5204 * v5164)
   t61 = (v5211 ^ v4868)
   t62 = (v5215 - v5222)
   t63 = (v5238 + v5230)
   t64 = (v5240 * v5151)
   t65 = (v5248 + v5222)
   t66 = (v5480 - v5252)
   t67 = (v5686 - v5252)
   t68 = (v5688 - v5503)
   t69 = (v5704 + v5696)
   t70 = (v5916 + v5252)
   t71 = (v5926 - v5918)
   t72 = (v6111 - v5252)
   t73 = (v6113 - v5503)
   t74 = (v6129 - v5949)
   t75 = (v6145 + v6137)
   t76 = (v5918 + v2792)
   t77 = (v6155 + v5949)
   t78 = (v6171 + v6163)
   t79 = (v6204 - v4269)
   t80 = (v6220 - v4269)
   t81 = (v6232 | v5007)
   t82 = (v6249 * v6234)
   t83 = (v6206 - v6255)
   t84 = -(v6255)
   t85 = (v6251 + v6279)
   t86 = (v6263 - v6279)
   t87 = (v6230 + v6283)
   t88 = (v6241 - v6283)
   t89 = (v6323 + v6347)
   t90 = (v6339 - v6347)
   t91 = (v6381 | v4961)
   t92 = (v6390 - v6392)
   t93 = concat(extract<63:8>(v6347), 0x0)
   t94 = concat(extract<63:8>(v6351), 0xb4)
   t95 = concat(extract<63:8>(v6347), 0xb4)
   t96 = (v6383 | v4881)
   t97 = concat(0x0, ((v6436 == 0) ? 0x1 : 0x0))
   t98 = zext<?>(v6489)
   t99 = zext<?>(v6492)
  t100 = (v6575 - v6577)
  t101 = (v6579 + v6595)
  t102 = (v6621 * v6234)
  t103 = (v6629 - v6623)
  t104 = (v6579 - v6651)
  t105 = (v6659 - v6647)
  t106 = (v6667 + v6595)
  t107 = (v6613 - v6623)
  t108 = (v6651 + v3737)
  t109 = (v6683 - v6647)
  t110 = (v6691 + v6647)
  t111 = (v6733 - v6751)
  t112 = (v6741 + v6751)
  t113 = (v6796 - v6798)
  t114 = (v6818 * v6234)
  t115 = (v6842 - v6830)
  t116 = (v6849 - v6798)
  t117 = (v6800 - v6830)
  t118 = -(v6830)
  t119 = (v6865 - v6881)
  t120 = (v6857 - v6881)
  t121 = (v6915 + v6907)
  t122 = (v6925 + v6814)
  t123 = (v6927 + v6881)
  t124 = (v6945 - v6961)
  t125 = (v6953 + v6961)
  t126 = (v7025 * v3953)
  t127 = (v7015 - v7032)
  t128 = (v7044 + v7036)
  t129 = (v7104 * v5144)
  t130 = (v7094 - v7112)
  t131 = (v7130 + v7122)
  t132 = (v7122 - v7140)
  t133 = (v7152 + v7144)
  t134 = (v7176 + v7168)
  t135 = (v7168 - v7188)
  t136 = (v7200 + v7192)
  t137 = (v7234 - v7032)
  t138 = (v7236 - v7118)
  t139 = (v7032 + v4050)
  t140 = (v7256 + v7118)
  t141 = (v7264 + v7252)
  t142 = (v7344 + v7112)
  t143 = (v7352 + v7140)
  t144 = (v7368 + v7188)
  t145 = (v7392 + v7384)
  t146 = (v7394 + v6185)
  t147 = (v7558 * v7556)
  t148 = (v7564 >> 0x20)
  t149 = (v7573 >> 0x3c)
  t150 = (v7566 >> (zext<64>(extract<7:0>(v7575)) & 0x3f))
  t151 = (v7582 ^ v7560)
  t152 = (v7589 * v7556)
  t153 = (v7596 ^ v7554)
  t154 = (v7607 * v7600)
  t155 = (v7613 ^ v7609)
  t156 = (v7600 * v7630)
  t157 = (v7636 ^ v7632)
  t158 = (v7655 * v7552)
  t159 = extract<127:64>((zext<?>(v7655) * zext<?>(v7552)))
  t160 = extract<63:0>(bvudiv(concat(v7658, v7657), zext<?>(v7444)))
  t161 = extract<63:0>(bvurem(concat(v7658, v7657), zext<?>(v7444)))
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2247)
  t219 = extract<55:48>(v2247)
  t220 = extract<47:40>(v2247)
  t221 = extract<39:32>(v2247)
  t222 = extract<31:24>(v2247)
  t223 = extract<23:16>(v2247)
  t224 = extract<15:8>(v2247)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2805)
  t247 = extract<55:48>(v2805)
  t248 = extract<47:40>(v2805)
  t249 = extract<39:32>(v2805)
  t250 = extract<31:24>(v2805)
  t251 = extract<23:16>(v2805)
  t252 = extract<15:8>(v2805)
  t253 = extract<63:56>(v3001)
  t254 = extract<55:48>(v3001)
  t255 = extract<47:40>(v3001)
  t256 = extract<39:32>(v3001)
  t257 = extract<31:24>(v3001)
  t258 = extract<23:16>(v3001)
  t259 = extract<15:8>(v3001)
  t260 = extract<63:56>(v3014)
  t261 = extract<55:48>(v3014)
  t262 = extract<47:40>(v3014)
  t263 = extract<39:32>(v3014)
  t264 = extract<31:24>(v3014)
  t265 = extract<23:16>(v3014)
  t266 = extract<15:8>(v3014)
  t267 = extract<63:56>(v3029)
  t268 = extract<55:48>(v3029)
  t269 = extract<47:40>(v3029)
  t270 = extract<39:32>(v3029)
  t271 = extract<31:24>(v3029)
  t272 = extract<23:16>(v3029)
  t273 = extract<15:8>(v3029)
  t274 = extract<63:56>(v3042)
  t275 = extract<55:48>(v3042)
  t276 = extract<47:40>(v3042)
  t277 = extract<39:32>(v3042)
  t278 = extract<31:24>(v3042)
  t279 = extract<23:16>(v3042)
  t280 = extract<15:8>(v3042)
  t281 = extract<63:56>(v3068)
  t282 = extract<55:48>(v3068)
  t283 = extract<47:40>(v3068)
  t284 = extract<39:32>(v3068)
  t285 = extract<31:24>(v3068)
  t286 = extract<23:16>(v3068)
  t287 = extract<15:8>(v3068)
  t288 = extract<63:56>(v3094)
  t289 = extract<55:48>(v3094)
  t290 = extract<47:40>(v3094)
  t291 = extract<39:32>(v3094)
  t292 = extract<31:24>(v3094)
  t293 = extract<23:16>(v3094)
  t294 = extract<15:8>(v3094)
  t295 = extract<63:56>(v4881)
  t296 = extract<55:48>(v4881)
  t297 = extract<47:40>(v4881)
  t298 = extract<39:32>(v4881)
  t299 = extract<31:24>(v4881)
  t300 = extract<23:16>(v4881)
  t301 = extract<15:8>(v4881)
  t302 = extract<63:56>(v4961)
  t303 = extract<55:48>(v4961)
  t304 = extract<47:40>(v4961)
  t305 = extract<39:32>(v4961)
  t306 = extract<31:24>(v4961)
  t307 = extract<23:16>(v4961)
  t308 = extract<15:8>(v4961)
  t309 = extract<63:56>(v5117)
  t310 = extract<55:48>(v5117)
  t311 = extract<47:40>(v5117)
  t312 = extract<39:32>(v5117)
  t313 = extract<31:24>(v5117)
  t314 = extract<23:16>(v5117)
  t315 = extract<15:8>(v5117)
  t316 = (0x1 & ((v5046 == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v5139)
  t318 = (extract<31:0>(v5137) & v5140)
  t319 = extract<63:56>(v5144)
  t320 = extract<55:48>(v5144)
  t321 = extract<47:40>(v5144)
  t322 = extract<39:32>(v5144)
  t323 = extract<31:24>(v5143)
  t324 = extract<23:16>(v5143)
  t325 = extract<15:8>(v5143)
  t326 = extract<63:56>(v6185)
  t327 = extract<55:48>(v6185)
  t328 = extract<47:40>(v6185)
  t329 = extract<39:32>(v6185)
  t330 = extract<31:24>(v6185)
  t331 = extract<23:16>(v6185)
  t332 = extract<15:8>(v6185)
  t333 = extract<63:56>(v6379)
  t334 = extract<55:48>(v6379)
  t335 = extract<47:40>(v6379)
  t336 = extract<39:32>(v6379)
  t337 = extract<31:24>(v6379)
  t338 = extract<23:16>(v6379)
  t339 = extract<15:8>(v6379)
  t340 = ((v6436 == 0) ? 0x1 : 0x0)
  t341 = zext<?>(v6488)
  t342 = (v6489 & 0xb4)
  t343 = extract<63:56>(v6554)
  t344 = extract<55:48>(v6554)
  t345 = extract<47:40>(v6554)
  t346 = extract<39:32>(v6554)
  t347 = extract<31:24>(v6554)
  t348 = extract<23:16>(v6554)
  t349 = extract<15:8>(v6554)
  t350 = extract<63:56>(v6775)
  t351 = extract<55:48>(v6775)
  t352 = extract<47:40>(v6775)
  t353 = extract<39:32>(v6775)
  t354 = extract<31:24>(v6775)
  t355 = extract<23:16>(v6775)
  t356 = extract<15:8>(v6775)
  t357 = extract<63:56>(v6987)
  t358 = extract<55:48>(v6987)
  t359 = extract<47:40>(v6987)
  t360 = extract<39:32>(v6987)
  t361 = extract<31:24>(v6987)
  t362 = extract<23:16>(v6987)
  t363 = extract<15:8>(v6987)
  t364 = extract<63:56>(v7272)
  t365 = extract<55:48>(v7272)
  t366 = extract<47:40>(v7272)
  t367 = extract<39:32>(v7272)
  t368 = extract<31:24>(v7272)
  t369 = extract<23:16>(v7272)
  t370 = extract<15:8>(v7272)
  t371 = extract<63:56>(v7480)
  t372 = extract<55:48>(v7480)
  t373 = extract<47:40>(v7480)
  t374 = extract<39:32>(v7480)
  t375 = extract<31:24>(v7480)
  t376 = extract<23:16>(v7480)
  t377 = extract<15:8>(v7480)
  t378 = extract<63:56>(v7438)
  t379 = extract<55:48>(v7438)
  t380 = extract<47:40>(v7438)
  t381 = extract<39:32>(v7438)
  t382 = extract<31:24>(v7438)
  t383 = extract<23:16>(v7438)
  t384 = extract<15:8>(v7438)
  t385 = extract<63:56>(v7472)
  t386 = extract<55:48>(v7472)
  t387 = extract<47:40>(v7472)
  t388 = extract<39:32>(v7472)
  t389 = extract<31:24>(v7472)
  t390 = extract<23:16>(v7472)
  t391 = extract<15:8>(v7472)
  t392 = (v7466 & v7615)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e839b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181241b58: mov rbp, rsp
    rbp = v2770;

    // 0x181241b62: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181241b6a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181241b76: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181241b7e: mov rdi, r12
    rdi = v2673;

    // 0x181241b81: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x181241b90: mov r8, r14
    r8 = v2824;

    // 0x181241b93: sub r8, rax
    r8 = t1;

    // 0x181241bba: mov r10, rsi
    r10 = v2867;

    // 0x181241be4: mov r11, rdx
    r11 = v2913;

    // 0x181241bfb: mov rdx, r9
    rdx = v2934;

    // 0x181241c19: mov rcx, r11
    rcx = v2915;

    // 0x181241c1c: or r9, r10
    r9 = v2869;

    // 0x181241c1f: imul r8, r9
    r8 = v2828;

    // 0x181241c23: mov r10, rdi
    r10 = v2820;

    // 0x181241c2a: mov r11, qword ptr [rdi + 0x50]
    r11 = v2234;

    // 0x181241c2e: mov rsi, qword ptr [rdi + 0x78]
    rsi = v2048;

    // 0x181241c39: mov rsi, qword ptr [rdi + 0x80]
    rsi = v2049;

    // 0x181241c47: mov rdi, qword ptr [rdi + 0xa0]
    rdi = v2055;

    // 0x181241c4e: mov rsi, qword ptr [r10 + 0xb8]
    rsi = v2054;

    // 0x181241c59: mov rsi, qword ptr [r10 + 0xc8]
    rsi = v2051;

    // 0x181241c75: mov rsi, qword ptr [r10 + 0x138]
    rsi = v2053;

    // 0x181241c83: mov rsi, qword ptr [r10 + 0x170]
    rsi = v2411;

    // 0x181241c8e: mov rsi, qword ptr [r10 + 0x178]
    rsi = v2057;

    // 0x181241ca8: mov r10, rax
    r10 = v3107;

    // 0x181241cbb: mov r15, r10
    r15 = v3144;

    // 0x181241cc2: or r8, r15
    r8 = v3111;

    // 0x181241cc5: mov r15, rax
    r15 = v3107;

    // 0x181241cf1: or r10, r13
    r10 = v3210;

    // 0x181241cfe: mov rbx, rax
    rbx = v3107;

    // 0x181241d0f: mov r8, r14
    r8 = v2824;

    // 0x181241d15: mov r13, r8
    r13 = v3264;

    // 0x181241d18: imul r13, rcx
    r13 = v3272;

    // 0x181241d2a: or rax, r15
    rax = v3255;

    // 0x181241d39: mov rsi, rdx
    rsi = v2936;

    // 0x181241d3c: imul rax, rdx
    rax = v3331;

    // 0x181241d80: imul r15, rdx
    r15 = v3397;

    // 0x181241d87: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2867;

    // 0x181241d8b: imul r8, rdx
    r8 = v3361;

    // 0x181241dca: imul r10, rsi
    r10 = v3480;

    // 0x181241dd1: mov rax, r14
    rax = v2824;

    // 0x181241dd4: sub rax, rdi
    rax = t2;

    // 0x181241dd7: imul rax, r9
    rax = v3512;

    // 0x181241dec: mov r8, r14
    r8 = v2824;

    // 0x181241df2: mov rax, r8
    rax = v3546;

    // 0x181241e05: mov rax, r10
    rax = v3566;

    // 0x181241e08: imul rax, rcx
    rax = v3574;

    // 0x181241e35: imul r15, rsi
    r15 = v3607;

    // 0x181241e3f: imul r10, rdx
    r10 = v3643;

    // 0x181241e7e: mov rax, r10
    rax = v3710;

    // 0x181241e81: imul rax, rsi
    rax = v3729;

    // 0x181241ed4: imul rdi, rcx
    rdi = v3805;

    // 0x181241ef8: imul r10, rsi
    r10 = v3844;

    // 0x181241f29: imul rbx, rdx
    rbx = v3883;

    // 0x181241f3d: mov rax, qword ptr [rbp - 0x28]
    rax = v3081;

    // 0x181241f44: mov r13, r10
    r13 = v3932;

    // 0x181241f54: mov r10, rbx
    r10 = v3953;

    // 0x181241f57: mov r15, rbx
    r15 = v3953;

    // 0x181241f5e: imul r10, rcx
    r10 = v3961;

    // 0x181241f89: imul rbx, rsi
    rbx = v4018;

    // 0x181241f8d: mov rax, r15
    rax = v3963;

    // 0x181241fad: add r10, rbx
    r10 = v4026;

    // 0x181241fb0: mov r15, rdx
    r15 = v3435;

    // 0x181241fb3: imul rax, rdx
    rax = v4040;

    // 0x181241fc8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3094;

    // 0x181241fcc: sub r14, rdx
    r14 = t3;

    // 0x181241fcf: imul r9, r14
    r9 = v4114;

    // 0x181241fe0: sub r14, rdi
    r14 = t4;

    // 0x181241fed: add r10, r14
    r10 = t5;

    // 0x181241ff0: mov rax, r10
    rax = v4145;

    // 0x181241ff3: imul rax, rcx
    rax = v4153;

    // 0x181241ff7: mov r14, rcx
    r14 = v2973;

    // 0x18124200a: sub rcx, rax
    rcx = t6;

    // 0x181242017: add rbx, rcx
    rbx = t7;

    // 0x18124201a: mov rcx, qword ptr [r9 + rdx]
    rcx = v3756;

    // 0x181242025: add rdi, rdx
    rdi = t8;

    // 0x181242028: sub r10, rax
    r10 = t9;

    // 0x18124202b: add rdi, rax
    rdi = t10;

    // 0x18124202e: imul rbx, rsi
    rbx = v4188;

    // 0x181242032: sub r10, rbx
    r10 = t11;

    // 0x181242035: add rdi, rbx
    rdi = t12;

    // 0x181242038: imul r10, r15
    r10 = v4237;

    // 0x18124203c: mov r9, r15
    r9 = v4085;

    // 0x18124203f: add rdi, r10
    rdi = t13;

    // 0x18124204c: mov r15, qword ptr [rax + rdi]
    r15 = v3756;

    // 0x181242073: mov r13, rsi
    r13 = v3347;

    // 0x181242079: imul rcx, rax
    rcx = v4290;

    // 0x1812420a3: mov rdx, rdi
    rdx = v4358;

    // 0x1812420b0: mov rdi, r15
    rdi = v4269;

    // 0x1812420ba: mov rcx, rdi
    rcx = v4379;

    // 0x1812420c1: mov r8, rdi
    r8 = v4379;

    // 0x1812420cb: imul rsi, r9
    rsi = v4342;

    // 0x1812420ea: mov rsi, r15
    rsi = v4269;

    // 0x1812420f4: mov rcx, rsi
    rcx = v4453;

    // 0x1812420fb: mov rdi, rsi
    rdi = v4453;

    // 0x181242119: mov r9, r15
    r9 = v4269;

    // 0x181242123: mov rcx, r9
    rcx = v4511;

    // 0x18124212a: mov r10, r9
    r10 = v4511;

    // 0x181242167: mov r8, r15
    r8 = v4269;

    // 0x181242171: mov rcx, r8
    rcx = v4598;

    // 0x181242178: mov r9, r8
    r9 = v4598;

    // 0x1812421aa: mov r8, r15
    r8 = v4269;

    // 0x1812421b4: mov rcx, r8
    rcx = v4677;

    // 0x1812421bb: mov r9, r8
    r9 = v4677;

    // 0x1812421f5: mov r10, qword ptr [rbp - 0x50]
    r10 = v3029;

    // 0x1812421f9: mov rdi, r10
    rdi = v4768;

    // 0x1812421fc: xor rdi, rax
    rdi = t14;

    // 0x1812421ff: imul rdi, rax
    rdi = t15;

    // 0x181242203: mov rcx, rdi
    rcx = v4779;

    // 0x181242206: shr rcx, 0x3c
    rcx = t16;

    // 0x18124220a: mov r8, rdi
    r8 = v4779;

    // 0x18124220d: shr r8, 0x20
    r8 = t17;

    // 0x181242211: shr r8, cl
    r8 = t18;

    // 0x181242214: xor r8, rdi
    r8 = t19;

    // 0x181242217: imul r8, rax
    r8 = t20;

    // 0x181242225: mov r9, r10
    r9 = v4768;

    // 0x181242228: mov r11, r10
    r11 = v4768;

    // 0x18124222b: xor r9, rax
    r9 = t21;

    // 0x18124222e: imul r9, rax
    r9 = t22;

    // 0x181242232: mov rcx, r9
    rcx = v4832;

    // 0x181242235: shr rcx, 0x3c
    rcx = t23;

    // 0x181242239: mov rdi, r9
    rdi = v4832;

    // 0x18124223c: shr rdi, 0x20
    rdi = t24;

    // 0x181242240: shr rdi, cl
    rdi = t25;

    // 0x181242243: xor rdi, r9
    rdi = t26;

    // 0x181242246: imul rdi, rax
    rdi = t27;

    // 0x18124224a: xor r8, rdi
    r8 = t28;

    // 0x181242257: xor rax, r8
    rax = t29;

    // 0x18124225a: mov r10, rax
    r10 = v4881;

    // 0x18124226e: mov r8, r11
    r8 = v4823;

    // 0x181242271: xor r8, rax
    r8 = t30;

    // 0x181242274: imul r8, rax
    r8 = t31;

    // 0x181242278: mov rcx, r8
    rcx = v4912;

    // 0x18124227b: shr rcx, 0x3c
    rcx = t32;

    // 0x18124227f: mov r9, r8
    r9 = v4912;

    // 0x181242282: shr r9, 0x20
    r9 = t33;

    // 0x181242286: shr r9, cl
    r9 = t34;

    // 0x181242289: xor r9, r8
    r9 = t35;

    // 0x18124228c: imul r9, rax
    r9 = t36;

    // 0x181242290: xor r9, rdi
    r9 = t37;

    // 0x18124229d: xor rcx, r9
    rcx = t38;

    // 0x1812422b6: mov rdx, r14
    rdx = v4159;

    // 0x1812422c9: sub r8, rsi
    r8 = v5025;

    // 0x1812422cc: imul r8, rax
    r8 = v5027;

    // 0x1812422d0: mov rax, r10
    rax = v4888;

    // 0x1812422d3: or rax, rcx
    rax = t39;

    // 0x1812422d6: sete al
    rax = t40;

    // 0x1812422e3: mov r10, r11
    r10 = v4823;

    // 0x1812422e6: xor r10, r9
    r10 = t41;

    // 0x1812422e9: imul r10, r9
    r10 = t42;

    // 0x1812422ed: mov rcx, r10
    rcx = v5061;

    // 0x1812422f0: shr rcx, 0x3c
    rcx = t43;

    // 0x1812422f4: mov rbx, r10
    rbx = v5061;

    // 0x1812422f7: shr rbx, 0x20
    rbx = t44;

    // 0x1812422fb: shr rbx, cl
    rbx = t45;

    // 0x1812422fe: xor rbx, r10
    rbx = t46;

    // 0x181242301: imul rbx, r9
    rbx = t47;

    // 0x181242305: and dl, al
    rdx = t48;

    // 0x181242307: xor rbx, rdi
    rbx = t49;

    // 0x181242314: xor rax, rbx
    rax = t50;

    // 0x181242323: sete cl
    rcx = t51;

    // 0x181242326: movzx eax, dl
    rax = t52;

    // 0x181242329: and ecx, eax
    rcx = t53;

    // 0x18124232b: mov r9, rcx
    r9 = v5144;

    // 0x18124233c: mov rdx, r11
    rdx = v4823;

    // 0x18124233f: xor rdx, rax
    rdx = t54;

    // 0x181242342: imul rdx, rax
    rdx = t55;

    // 0x181242346: mov rcx, rdx
    rcx = v5175;

    // 0x181242349: shr rcx, 0x3c
    rcx = t56;

    // 0x18124234d: mov r10, rdx
    r10 = v5175;

    // 0x181242350: shr r10, 0x20
    r10 = t57;

    // 0x181242354: shr r10, cl
    r10 = t58;

    // 0x181242357: xor r10, rdx
    r10 = t59;

    // 0x18124235a: imul r10, rax
    r10 = t60;

    // 0x18124235e: xor r10, rdi
    r10 = t61;

    // 0x181242361: add r8, rsi
    r8 = v5035;

    // 0x181242364: sub r10, r8
    r10 = t62;

    // 0x181242371: add r11, r10
    r11 = t63;

    // 0x181242374: imul r11, r9
    r11 = t64;

    // 0x181242378: add r11, r8
    r11 = t65;

    // 0x181242385: mov r9, qword ptr [rbp - 0x20]
    r9 = v3107;

    // 0x181242389: mov r8, r9
    r8 = v5262;

    // 0x18124238c: xor r8, rsi
    r8 = v5260;

    // 0x181242393: mov rcx, r8
    rcx = v5273;

    // 0x18124239a: mov rdi, r8
    rdi = v5273;

    // 0x1812423ae: mov r10, r9
    r10 = v5262;

    // 0x1812423b1: xor r10, rax
    r10 = v5302;

    // 0x1812423b8: mov rcx, r10
    rcx = v5313;

    // 0x1812423bf: mov rdx, r10
    rdx = v5313;

    // 0x1812423f1: mov rdi, r9
    rdi = v5262;

    // 0x1812423f4: xor rdi, rax
    rdi = v5380;

    // 0x1812423fb: mov rcx, rdi
    rcx = v5391;

    // 0x181242402: mov r8, rdi
    r8 = v5391;

    // 0x181242440: sub rbx, r11
    rbx = t66;

    // 0x18124244a: imul rbx, rcx
    rbx = v5482;

    // 0x181242461: mov rdi, r9
    rdi = v5262;

    // 0x181242464: xor rdi, rsi
    rdi = v5523;

    // 0x18124246b: mov rcx, rdi
    rcx = v5534;

    // 0x181242472: mov r10, rdi
    r10 = v5534;

    // 0x1812424a0: mov r8, rcx
    r8 = v5597;

    // 0x1812424b1: mov rdi, r9
    rdi = v5262;

    // 0x1812424b4: xor rdi, rax
    rdi = v5617;

    // 0x1812424bb: mov rcx, rdi
    rcx = v5628;

    // 0x1812424c2: mov rsi, rdi
    rsi = v5628;

    // 0x1812424c9: shr rsi, cl
    rsi = v5643;

    // 0x1812424dd: mov rax, rsi
    rax = v5668;

    // 0x1812424e0: sub rax, r11
    rax = t67;

    // 0x1812424e3: sub rax, rbx
    rax = t68;

    // 0x1812424f0: add r9, rax
    r9 = t69;

    // 0x1812424fd: mov r10, qword ptr [rbp - 0x28]
    r10 = v3081;

    // 0x181242501: mov rsi, r10
    rsi = v5716;

    // 0x181242504: xor rsi, rdx
    rsi = v5714;

    // 0x18124250b: mov rcx, rsi
    rcx = v5727;

    // 0x181242512: mov rax, rsi
    rax = v5727;

    // 0x181242529: mov r14, r10
    r14 = v5716;

    // 0x18124252c: xor r14, rsi
    r14 = v5763;

    // 0x181242533: mov rcx, r14
    rcx = v5774;

    // 0x18124253a: mov r13, r14
    r13 = v5774;

    // 0x18124255c: mov rsi, r10
    rsi = v5716;

    // 0x18124255f: xor rsi, rdx
    rsi = v5825;

    // 0x181242566: mov rcx, rsi
    rcx = v5836;

    // 0x18124256d: mov r14, rsi
    r14 = v5836;

    // 0x1812425a2: mov rax, qword ptr [rbp - 0x10]
    rax = v2867;

    // 0x1812425a9: lea rdi, [rbx + r9]
    rdi = v5503;

    // 0x1812425ad: add rdi, r11
    rdi = t70;

    // 0x1812425ba: sub r8, rdi
    r8 = t71;

    // 0x1812425c5: imul r8, rdx
    r8 = v5928;

    // 0x1812425dd: mov rdx, r10
    rdx = v5716;

    // 0x1812425e0: xor rdx, r14
    rdx = v5969;

    // 0x1812425e7: mov rcx, rdx
    rcx = v5980;

    // 0x1812425ee: mov rax, rdx
    rax = v5980;

    // 0x181242627: xor r10, rax
    r10 = v6055;

    // 0x18124262e: mov rcx, r10
    rcx = v6064;

    // 0x181242635: mov rsi, r10
    rsi = v6064;

    // 0x181242649: mov rax, rsi
    rax = v6104;

    // 0x18124264c: sub rax, r11
    rax = t72;

    // 0x18124264f: sub rax, rbx
    rax = t73;

    // 0x181242652: sub rax, r9
    rax = v6121;

    // 0x181242655: sub rax, r8
    rax = t74;

    // 0x181242662: add rdx, rax
    rdx = t75;

    // 0x181242665: add rdi, qword ptr [rbp - 0x78]
    rdi = t76;

    // 0x181242669: add rdi, r8
    rdi = t77;

    // 0x181242676: add r10, rdi
    r10 = t78;

    // 0x18124267d: add r10, rdx
    r10 = v6173;

    // 0x181242684: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2805;

    // 0x18124268b: sub rcx, r15
    rcx = t79;

    // 0x18124268e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4981;

    // 0x181242696: mov r8, qword ptr [rbp - 0x50]
    r8 = v3029;

    // 0x18124269a: sub r8, r15
    r8 = t80;

    // 0x18124269d: lea rax, [rdx + r15]
    rax = v4269;

    // 0x1812426a1: mov r15, qword ptr [rbp - 0x58]
    r15 = v5144;

    // 0x1812426a5: or r15, qword ptr [rbp - 0x60]
    r15 = t81;

    // 0x1812426a9: sub r8, rdx
    r8 = v6222;

    // 0x1812426ac: mov rdi, r8
    rdi = v6241;

    // 0x1812426af: imul rdi, r15
    rdi = t82;

    // 0x1812426b3: add rdx, rdi
    rdx = v6251;

    // 0x1812426b6: sub rcx, rdx
    rcx = t83;

    // 0x1812426b9: neg rdx
    rdx = t84;

    // 0x1812426bc: imul rdx, qword ptr [rbp - 0x30]
    rdx = v6271;

    // 0x1812426c1: add rdi, rdx
    rdi = t85;

    // 0x1812426c4: sub rcx, rdx
    rcx = t86;

    // 0x1812426c7: add rax, rdi
    rax = t87;

    // 0x1812426ca: sub r8, rdi
    r8 = t88;

    // 0x1812426cd: mov rdx, rcx
    rdx = v6291;

    // 0x1812426d0: mov r14, qword ptr [rbp - 0x48]
    r14 = v5597;

    // 0x1812426d8: add rax, rdx
    rax = v6299;

    // 0x1812426db: sub r8, rdx
    r8 = v6307;

    // 0x1812426de: sub rcx, rdx
    rcx = v6291;

    // 0x1812426e1: imul r8, qword ptr [rbp - 0x20]
    r8 = v6331;

    // 0x1812426e6: add rax, r8
    rax = t89;

    // 0x1812426e9: sub rcx, r8
    rcx = t90;

    // 0x1812426f0: add rcx, rax
    rcx = v6351;

    // 0x1812426f3: mov rdi, rcx
    rdi = v6371;

    // 0x1812426f6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5117;

    // 0x1812426fd: or rcx, qword ptr [rbp - 0x90]
    rcx = t91;

    // 0x181242704: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3001;

    // 0x18124270b: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3068;

    // 0x181242712: sub r11, r13
    r11 = t92;

    // 0x181242715: mov r8b, byte ptr [rbp - 3]
    r8 = t93;

    // 0x181242719: mov al, byte ptr [rbp - 2]
    rax = t94;

    // 0x18124271c: or r8b, al
    r8 = t95;

    // 0x181242728: or al, r9b
    rax = t94;

    // 0x18124272b: or rcx, qword ptr [rbp - 0x98]
    rcx = t96;

    // 0x18124273c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4412;

    // 0x181242746: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2820;

    // 0x181242754: setne bl
    rbx = t97;

    // 0x18124275c: or bl, r9b
    rbx = t97;

    // 0x18124275f: movzx eax, bl
    rax = t98;

    // 0x181242762: and eax, edi
    rax = t99;

    // 0x181242782: add rax, r13
    rax = v6392;

    // 0x181242789: mov rbx, rcx
    rbx = v6444;

    // 0x18124278c: mov r9, qword ptr [rbp - 0x100]
    r9 = v3014;

    // 0x181242793: mov rax, qword ptr [rbp - 0xb8]
    rax = v3673;

    // 0x18124279a: sub r9, rax
    r9 = t100;

    // 0x1812427aa: lea rax, [r9 + rdi]
    rax = t101;

    // 0x1812427ae: mov r10, qword ptr [rbp - 0x18]
    r10 = v4981;

    // 0x1812427b6: sub rdx, rax
    rdx = v6587;

    // 0x1812427bc: mov r8, rdx
    r8 = v6613;

    // 0x1812427bf: imul r8, r15
    r8 = t102;

    // 0x1812427c3: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3710;

    // 0x1812427ca: sub r11, rax
    r11 = v6627;

    // 0x1812427cd: sub r11, r8
    r11 = t103;

    // 0x1812427d0: mov r13, qword ptr [rbp - 0x30]
    r13 = v5490;

    // 0x1812427d4: imul r11, r13
    r11 = v6637;

    // 0x1812427d8: add rax, r8
    rax = v6623;

    // 0x1812427db: sub r9, rax
    r9 = t104;

    // 0x1812427de: sub r9, r11
    r9 = t105;

    // 0x1812427e1: add r9, rdi
    r9 = t106;

    // 0x1812427e4: sub rdx, r8
    rdx = t107;

    // 0x1812427e7: add rax, qword ptr [rbp - 0xc8]
    rax = t108;

    // 0x1812427ee: sub rdx, r11
    rdx = t109;

    // 0x1812427f1: add rax, r11
    rax = t110;

    // 0x1812427f4: mov r8, r9
    r8 = v6675;

    // 0x1812427f7: mov rdi, r9
    rdi = v6675;

    // 0x1812427fa: mov r9, r14
    r9 = v6317;

    // 0x181242801: sub rdx, rdi
    rdx = v6699;

    // 0x181242804: sub r8, rdi
    r8 = v6715;

    // 0x181242807: add rax, rdi
    rax = v6707;

    // 0x18124280a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5936;

    // 0x18124280e: imul rdx, rcx
    rdx = v6725;

    // 0x181242812: sub r8, rdx
    r8 = t111;

    // 0x181242815: add rax, rdx
    rax = t112;

    // 0x18124281c: add rax, r8
    rax = v6763;

    // 0x181242826: mov r14, rbx
    r14 = v6573;

    // 0x181242829: mov r11, qword ptr [rbp - 0x108]
    r11 = v3042;

    // 0x181242830: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4196;

    // 0x181242837: sub r11, r8
    r11 = t113;

    // 0x18124283a: mov rdx, r10
    rdx = v6599;

    // 0x181242841: lea rax, [r8 + rdx]
    rax = v6798;

    // 0x181242845: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3055;

    // 0x18124284f: imul rbx, r15
    rbx = t114;

    // 0x181242853: add rdx, rbx
    rdx = v6826;

    // 0x181242860: mov r12, qword ptr [rbp - 0x80]
    r12 = v2822;

    // 0x181242867: sub rdi, rdx
    rdi = t115;

    // 0x18124286a: sub rdi, r8
    rdi = t116;

    // 0x18124286d: sub r11, rdx
    r11 = t117;

    // 0x181242870: neg rdx
    rdx = t118;

    // 0x181242873: imul rdx, r13
    rdx = v6873;

    // 0x181242877: sub r11, rdx
    r11 = t119;

    // 0x18124287a: mov r8, r11
    r8 = v6885;

    // 0x181242881: sub rdi, rdx
    rdi = t120;

    // 0x181242884: sub rdi, r8
    rdi = v6899;

    // 0x181242891: add r9, rdi
    r9 = t121;

    // 0x181242894: mov rdi, rbx
    rdi = v6826;

    // 0x181242897: add rdi, rax
    rdi = t122;

    // 0x18124289a: add rdi, rdx
    rdi = t123;

    // 0x18124289d: mov rax, r11
    rax = v6885;

    // 0x1812428a0: sub rax, r8
    rax = v6943;

    // 0x1812428a3: add rdi, r8
    rdi = v6935;

    // 0x1812428a6: imul r9, rcx
    r9 = v6917;

    // 0x1812428aa: mov r13, rcx
    r13 = v6749;

    // 0x1812428ad: sub rax, r9
    rax = t124;

    // 0x1812428b0: add rdi, r9
    rdi = t125;

    // 0x1812428b8: add rdi, rax
    rdi = v6975;

    // 0x1812428d6: mov rcx, r10
    rcx = v6599;

    // 0x1812428d9: or r15, r10
    r15 = v6234;

    // 0x1812428dc: imul r15, qword ptr [rbp - 0x68]
    r15 = t126;

    // 0x1812428e1: sub rax, r15
    rax = t127;

    // 0x1812428ee: add rdx, rax
    rdx = t128;

    // 0x1812428f1: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5668;

    // 0x181242920: add rsi, r11
    rsi = v7080;

    // 0x181242923: imul rsi, qword ptr [rbp - 0x60]
    rsi = v7082;

    // 0x181242938: imul rdi, qword ptr [rbp - 0x58]
    rdi = t129;

    // 0x18124293d: mov r9, qword ptr [rbp - 0x30]
    r9 = v5490;

    // 0x181242941: imul rdx, r9
    rdx = v7046;

    // 0x181242945: sub r11, rdi
    r11 = t130;

    // 0x181242952: add r8, r11
    r8 = t131;

    // 0x181242955: imul r8, r9
    r8 = v7132;

    // 0x181242959: sub r11, r8
    r11 = t132;

    // 0x181242966: add r9, r11
    r9 = t133;

    // 0x181242969: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5597;

    // 0x181242971: sub r11, r9
    r11 = v7144;

    // 0x18124297e: add r12, r11
    r12 = t134;

    // 0x181242981: mov rax, r13
    rax = v6965;

    // 0x181242984: imul r12, r13
    r12 = v7178;

    // 0x181242988: sub r11, r12
    r11 = t135;

    // 0x181242995: add r13, r11
    r13 = t136;

    // 0x181242998: mov r14, qword ptr [rbp - 0x10]
    r14 = v6048;

    // 0x1812429a4: or r14, rax
    r14 = v7186;

    // 0x1812429a7: or r14, rcx
    r14 = v7220;

    // 0x1812429aa: mov r11, qword ptr [rbp - 0x68]
    r11 = v3953;

    // 0x1812429ae: sub r11, r15
    r11 = t137;

    // 0x1812429b1: sub r11, rdx
    r11 = t138;

    // 0x1812429b4: imul r11, r14
    r11 = v7244;

    // 0x1812429b8: add r15, qword ptr [rbp - 0xe8]
    r15 = t139;

    // 0x1812429bf: add r15, rdx
    r15 = t140;

    // 0x1812429c2: add r15, r11
    r15 = t141;

    // 0x1812429c5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2820;

    // 0x1812429e1: add rdx, r10
    rdx = v7303;

    // 0x1812429fa: add rax, qword ptr [rbp - 0xd8]
    rax = v2999;

    // 0x181242a04: add rax, rdi
    rax = t142;

    // 0x181242a07: add rax, r8
    rax = t143;

    // 0x181242a0a: add rax, r9
    rax = v7360;

    // 0x181242a0d: add rax, r12
    rax = t144;

    // 0x181242a10: add rax, r13
    rax = v7376;

    // 0x181242a1d: add rdx, rax
    rdx = t145;

    // 0x181242a20: add rdx, qword ptr [rbp - 0x28]
    rdx = t146;

    // 0x181242a24: mov r12, rcx
    r12 = v7280;

    // 0x181242a2e: pop rbp
    rbp = v2057;

    // 0x18040592b: mov rsp, r12
    rsp = v7410;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6379;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6554;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6775;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6987;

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
    rax = v7272;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7454;

    // 0x18014a178: mov rax, rcx
    rax = v7452;

    // 0x18014a185: mov rsi, rcx
    rsi = v7452;

    // 0x18014a188: imul rsi, r11
    rsi = t147;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7560;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t148;

    // 0x18014a193: mov rcx, rsi
    rcx = v7560;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t149;

    // 0x18014a19a: shr rdx, cl
    rdx = t150;

    // 0x18014a19d: xor rdx, rsi
    rdx = t151;

    // 0x18014a1a0: imul rdx, r11
    rdx = t152;

    // 0x18014a1a4: xor rdx, rax
    rdx = t153;

    // 0x18014a1b1: imul rax, rdx
    rax = t154;

    // 0x18014a1bf: xor rcx, rax
    rcx = t155;

    // 0x18014a1d1: imul rdx, rax
    rdx = t156;

    // 0x18014a1df: xor rsi, rdx
    rsi = t157;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7615;

    // 0x18014a1ea: mov rax, r11
    rax = v7645;

    // 0x18014a1ed: mul r10
    rax = t158;
    rdx = t159;

    // 0x18014a1f0: div r8
    rax = t160;
    rdx = t161;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee7f = t169;
    *(uint8_t*)0x7fff001fee7e = t170;
    *(uint8_t*)0x7fff001fee7d = t171;
    *(uint8_t*)0x7fff001fee7c = t172;
    *(uint8_t*)0x7fff001fee7b = t173;
    *(uint8_t*)0x7fff001fee7a = t174;
    *(uint8_t*)0x7fff001fee79 = t175;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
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
    *(uint8_t*)0x7fff001feebf = t183;
    *(uint8_t*)0x7fff001feebe = t184;
    *(uint8_t*)0x7fff001feebd = t185;
    *(uint8_t*)0x7fff001feebc = t186;
    *(uint8_t*)0x7fff001feebb = t187;
    *(uint8_t*)0x7fff001feeba = t188;
    *(uint8_t*)0x7fff001feeb9 = t189;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t190;
    *(uint8_t*)0x7fff001feec6 = t191;
    *(uint8_t*)0x7fff001feec5 = t192;
    *(uint8_t*)0x7fff001feec4 = t193;
    *(uint8_t*)0x7fff001feec3 = t194;
    *(uint8_t*)0x7fff001feec2 = t195;
    *(uint8_t*)0x7fff001feec1 = t196;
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
    *(uint8_t*)0x7fff001feee7 = t197;
    *(uint8_t*)0x7fff001feee6 = t198;
    *(uint8_t*)0x7fff001feee5 = t199;
    *(uint8_t*)0x7fff001feee4 = t200;
    *(uint8_t*)0x7fff001feee3 = t201;
    *(uint8_t*)0x7fff001feee2 = t202;
    *(uint8_t*)0x7fff001feee1 = t203;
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
    *(uint8_t*)0x7fff001feeff = t204;
    *(uint8_t*)0x7fff001feefe = t205;
    *(uint8_t*)0x7fff001feefd = t206;
    *(uint8_t*)0x7fff001feefc = t207;
    *(uint8_t*)0x7fff001feefb = t208;
    *(uint8_t*)0x7fff001feefa = t209;
    *(uint8_t*)0x7fff001feef9 = t210;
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
    *(uint8_t*)0x7fff001fef0f = t211;
    *(uint8_t*)0x7fff001fef0e = t212;
    *(uint8_t*)0x7fff001fef0d = t213;
    *(uint8_t*)0x7fff001fef0c = t214;
    *(uint8_t*)0x7fff001fef0b = t215;
    *(uint8_t*)0x7fff001fef0a = t216;
    *(uint8_t*)0x7fff001fef09 = t217;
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
    *(uint8_t*)0x7fff001fef37 = t218;
    *(uint8_t*)0x7fff001fef36 = t219;
    *(uint8_t*)0x7fff001fef35 = t220;
    *(uint8_t*)0x7fff001fef34 = t221;
    *(uint8_t*)0x7fff001fef33 = t222;
    *(uint8_t*)0x7fff001fef32 = t223;
    *(uint8_t*)0x7fff001fef31 = t224;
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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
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
    *(uint8_t*)0x7fff001fef7f = t232;
    *(uint8_t*)0x7fff001fef7e = t233;
    *(uint8_t*)0x7fff001fef7d = t234;
    *(uint8_t*)0x7fff001fef7c = t235;
    *(uint8_t*)0x7fff001fef7b = t236;
    *(uint8_t*)0x7fff001fef7a = t237;
    *(uint8_t*)0x7fff001fef79 = t238;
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
    *(uint8_t*)0x7fff001fefbf = t239;
    *(uint8_t*)0x7fff001fefbe = t240;
    *(uint8_t*)0x7fff001fefbd = t241;
    *(uint8_t*)0x7fff001fefbc = t242;
    *(uint8_t*)0x7fff001fefbb = t243;
    *(uint8_t*)0x7fff001fefba = t244;
    *(uint8_t*)0x7fff001fefb9 = t245;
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

    // 0x1803b3f82: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e839c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e839d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181241b57: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181241b66: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x49;
    *(uint8_t*)0x7fff001fedbe = 0x1b;
    *(uint8_t*)0x7fff001fedbd = 0x56;
    *(uint8_t*)0x7fff001fedbc = 0xa4;
    *(uint8_t*)0x7fff001fedbb = 0xfa;
    *(uint8_t*)0x7fff001fedba = 0x18;
    *(uint8_t*)0x7fff001fedb9 = 0xf1;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x181241b6f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t246;
    *(uint8_t*)0x7fff001fed56 = t247;
    *(uint8_t*)0x7fff001fed55 = t248;
    *(uint8_t*)0x7fff001fed54 = t249;
    *(uint8_t*)0x7fff001fed53 = t250;
    *(uint8_t*)0x7fff001fed52 = t251;
    *(uint8_t*)0x7fff001fed51 = t252;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x181241ba0: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x7511c8c66517398b;

    // 0x181241ba3: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181241bb3: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x7511c8c66517398c;

    // 0x181241bbd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x181241bcb: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xc1f562c2c888d9ff;

    // 0x181241bce: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181241bde: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xc1f562c2c888da00;

    // 0x181241bf4: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x82eea91ca03153e4;

    // 0x181241c0a: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x82eea91ca03153e3;

    // 0x181241c10: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x181241c26: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x181241c32: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t253;
    *(uint8_t*)0x7fff001fed3e = t254;
    *(uint8_t*)0x7fff001fed3d = t255;
    *(uint8_t*)0x7fff001fed3c = t256;
    *(uint8_t*)0x7fff001fed3b = t257;
    *(uint8_t*)0x7fff001fed3a = t258;
    *(uint8_t*)0x7fff001fed39 = t259;
    *(uint64_t*)0x7fff001fed38 = v3001;

    // 0x181241c40: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t260;
    *(uint8_t*)0x7fff001fed36 = t261;
    *(uint8_t*)0x7fff001fed35 = t262;
    *(uint8_t*)0x7fff001fed34 = t263;
    *(uint8_t*)0x7fff001fed33 = t264;
    *(uint8_t*)0x7fff001fed32 = t265;
    *(uint8_t*)0x7fff001fed31 = t266;
    *(uint64_t*)0x7fff001fed30 = v3014;

    // 0x181241c55: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t267;
    *(uint8_t*)0x7fff001fede6 = t268;
    *(uint8_t*)0x7fff001fede5 = t269;
    *(uint8_t*)0x7fff001fede4 = t270;
    *(uint8_t*)0x7fff001fede3 = t271;
    *(uint8_t*)0x7fff001fede2 = t272;
    *(uint8_t*)0x7fff001fede1 = t273;
    *(uint64_t*)0x7fff001fede0 = v3029;

    // 0x181241c60: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t274;
    *(uint8_t*)0x7fff001fed2e = t275;
    *(uint8_t*)0x7fff001fed2d = t276;
    *(uint8_t*)0x7fff001fed2c = t277;
    *(uint8_t*)0x7fff001fed2b = t278;
    *(uint8_t*)0x7fff001fed2a = t279;
    *(uint8_t*)0x7fff001fed29 = t280;
    *(uint64_t*)0x7fff001fed28 = v3042;

    // 0x181241c6e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3055;

    // 0x181241c7c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t281;
    *(uint8_t*)0x7fff001fed46 = t282;
    *(uint8_t*)0x7fff001fed45 = t283;
    *(uint8_t*)0x7fff001fed44 = t284;
    *(uint8_t*)0x7fff001fed43 = t285;
    *(uint8_t*)0x7fff001fed42 = t286;
    *(uint8_t*)0x7fff001fed41 = t287;
    *(uint64_t*)0x7fff001fed40 = v3068;

    // 0x181241c8a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3081;

    // 0x181241c95: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t288;
    *(uint8_t*)0x7fff001fee1e = t289;
    *(uint8_t*)0x7fff001fee1d = t290;
    *(uint8_t*)0x7fff001fee1c = t291;
    *(uint8_t*)0x7fff001fee1b = t292;
    *(uint8_t*)0x7fff001fee1a = t293;
    *(uint8_t*)0x7fff001fee19 = t294;
    *(uint64_t*)0x7fff001fee18 = v3094;

    // 0x181241cb1: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181241ccf: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181241d08: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3107;

    // 0x181241d20: cmp r15, rbx
    *(bytes<0>*)<sym> = v3255;

    // 0x181241d8f: mov qword ptr [r8 + r10], rbx
    *(uint64_t*)0x7fff001fed18 = v3427;

    // 0x181241ddb: mov qword ptr [rax + rdi], r8
    *(uint64_t*)0x7fff001fed18 = v3502;

    // 0x181241e53: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xa7;
    *(uint8_t*)0x7fff001fed7e = 0x2d;
    *(uint8_t*)0x7fff001fed7d = 0x31;
    *(uint8_t*)0x7fff001fed7c = 0xc;
    *(uint8_t*)0x7fff001fed7b = 0x46;
    *(uint8_t*)0x7fff001fed7a = 0xd0;
    *(uint8_t*)0x7fff001fed79 = 0x96;
    *(uint64_t*)0x7fff001fed78 = v3673;

    // 0x181241e77: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x4f;
    *(uint8_t*)0x7fff001fed76 = 0xfb;
    *(uint8_t*)0x7fff001fed75 = 0x55;
    *(uint8_t*)0x7fff001fed74 = 0xb9;
    *(uint8_t*)0x7fff001fed73 = 0xf2;
    *(uint8_t*)0x7fff001fed72 = 0x43;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3710;

    // 0x181241e92: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x2e;
    *(uint8_t*)0x7fff001fed6e = 0x10;
    *(uint8_t*)0x7fff001fed6d = 0x3c;
    *(uint8_t*)0x7fff001fed6c = 0x52;
    *(uint8_t*)0x7fff001fed6b = 0xe8;
    *(uint8_t*)0x7fff001fed6a = 0x5f;
    *(uint8_t*)0x7fff001fed69 = 0xd7;
    *(uint64_t*)0x7fff001fed68 = v3737;

    // 0x181241ea6: mov qword ptr [r10 + rdi], rax
    *(uint8_t*)0x7fff001fed1f = 0x7e;
    *(uint8_t*)0x7fff001fed1e = 0xb;
    *(uint8_t*)0x7fff001fed1d = 0x92;
    *(uint8_t*)0x7fff001fed1c = 0xc;
    *(uint8_t*)0x7fff001fed1b = 0xda;
    *(uint8_t*)0x7fff001fed1a = 0xa3;
    *(uint8_t*)0x7fff001fed19 = 0x14;
    *(uint64_t*)0x7fff001fed18 = v3756;

    // 0x181241f1f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2999;

    // 0x181241f5a: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x25;
    *(uint8_t*)0x7fff001fedce = 0xef;
    *(uint8_t*)0x7fff001fedcd = 0xc4;
    *(uint8_t*)0x7fff001fedcc = 0x49;
    *(uint8_t*)0x7fff001fedcb = 0xa6;
    *(uint8_t*)0x7fff001fedca = 0xe;
    *(uint8_t*)0x7fff001fedc9 = 0xbd;
    *(uint64_t*)0x7fff001fedc8 = v3953;

    // 0x181241f72: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x5c;
    *(uint8_t*)0x7fff001fed66 = 0x29;
    *(uint8_t*)0x7fff001fed65 = 0xa;
    *(uint8_t*)0x7fff001fed64 = 0xbf;
    *(uint8_t*)0x7fff001fed63 = 0x9f;
    *(uint8_t*)0x7fff001fed62 = 0x6e;
    *(uint8_t*)0x7fff001fed61 = 0xd7;
    *(uint64_t*)0x7fff001fed60 = v3949;

    // 0x181241fa3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xda;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0x3b;
    *(uint8_t*)0x7fff001fed4c = 0xb6;
    *(uint8_t*)0x7fff001fed4b = 0x59;
    *(uint8_t*)0x7fff001fed4a = 0xf1;
    *(uint8_t*)0x7fff001fed49 = 0x42;
    *(uint64_t*)0x7fff001fed48 = v4050;

    // 0x181241fc4: mov qword ptr [rax + rdi], r10
    *(uint8_t*)0x180331177 = 0x0;
    *(uint8_t*)0x180331176 = 0x0;
    *(uint8_t*)0x180331175 = 0x0;
    *(uint8_t*)0x180331174 = 0x0;
    *(uint8_t*)0x180331173 = 0x0;
    *(uint8_t*)0x180331172 = 0x0;
    *(uint8_t*)0x180331171 = 0x0;
    *(uint64_t*)0x180331170 = v4091;

    // 0x18124201e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7e;
    *(uint8_t*)0x7fff001fed86 = 0xb;
    *(uint8_t*)0x7fff001fed85 = 0x92;
    *(uint8_t*)0x7fff001fed84 = 0xc;
    *(uint8_t*)0x7fff001fed83 = 0xda;
    *(uint8_t*)0x7fff001fed82 = 0xa3;
    *(uint8_t*)0x7fff001fed81 = 0x14;
    *(uint64_t*)0x7fff001fed80 = v4196;

    // 0x1812420d2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x8f;
    *(uint8_t*)0x7fff001fed8e = 0xa3;
    *(uint8_t*)0x7fff001fed8d = 0xa7;
    *(uint8_t*)0x7fff001fed8c = 0xbf;
    *(uint8_t*)0x7fff001fed8b = 0xf8;
    *(uint8_t*)0x7fff001fed8a = 0x29;
    *(uint8_t*)0x7fff001fed89 = 0xd;
    *(uint64_t*)0x7fff001fed88 = v4412;

    // 0x181242157: cmp r10, rax
    *(bytes<0>*)<sym> = 0x472cf2e7a6a8c269;

    // 0x181242198: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9573e131bc5c46e;

    // 0x1812421c7: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1812421e0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8897e007a9676f35;

    // 0x1812421e8: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18124225d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t295;
    *(uint8_t*)0x7fff001fed9e = t296;
    *(uint8_t*)0x7fff001fed9d = t297;
    *(uint8_t*)0x7fff001fed9c = t298;
    *(uint8_t*)0x7fff001fed9b = t299;
    *(uint8_t*)0x7fff001fed9a = t300;
    *(uint8_t*)0x7fff001fed99 = t301;
    *(uint64_t*)0x7fff001fed98 = v4881;

    // 0x1812422a0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t302;
    *(uint8_t*)0x7fff001feda6 = t303;
    *(uint8_t*)0x7fff001feda5 = t304;
    *(uint8_t*)0x7fff001feda4 = t305;
    *(uint8_t*)0x7fff001feda3 = t306;
    *(uint8_t*)0x7fff001feda2 = t307;
    *(uint8_t*)0x7fff001feda1 = t308;
    *(uint64_t*)0x7fff001feda0 = v4961;

    // 0x1812422ab: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4981;

    // 0x1812422bb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5007;

    // 0x181242317: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t309;
    *(uint8_t*)0x7fff001fedae = t310;
    *(uint8_t*)0x7fff001fedad = t311;
    *(uint8_t*)0x7fff001fedac = t312;
    *(uint8_t*)0x7fff001fedab = t313;
    *(uint8_t*)0x7fff001fedaa = t314;
    *(uint8_t*)0x7fff001feda9 = t315;
    *(uint64_t*)0x7fff001feda8 = v5117;

    // 0x181242326: movzx eax, dl
    *(bytes<0>*)<sym> = t316;
    *(bytes<0>*)<sym> = t317;

    // 0x181242329: and ecx, eax
    *(bytes<0>*)<sym> = t318;

    // 0x18124232e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t319;
    *(uint8_t*)0x7fff001fedde = t320;
    *(uint8_t*)0x7fff001feddd = t321;
    *(uint8_t*)0x7fff001feddc = t322;
    *(uint8_t*)0x7fff001feddb = t323;
    *(uint8_t*)0x7fff001fedda = t324;
    *(uint8_t*)0x7fff001fedd9 = t325;
    *(uint64_t*)0x7fff001fedd8 = v5144;

    // 0x181242429: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xb4;

    // 0x18124242f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xfa;
    *(uint8_t*)0x7fff001fedb6 = 0x9f;
    *(uint8_t*)0x7fff001fedb5 = 0x65;
    *(uint8_t*)0x7fff001fedb4 = 0x9e;
    *(uint8_t*)0x7fff001fedb3 = 0x80;
    *(uint8_t*)0x7fff001fedb2 = 0x82;
    *(uint8_t*)0x7fff001fedb1 = 0x62;
    *(uint64_t*)0x7fff001fedb0 = v2822;

    // 0x181242446: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5490;

    // 0x181242490: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfc01fcf574356d5f;

    // 0x1812424a3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5597;

    // 0x1812424d6: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xad;
    *(uint8_t*)0x7fff001fed96 = 0x69;
    *(uint8_t*)0x7fff001fed95 = 0xf1;
    *(uint8_t*)0x7fff001fed94 = 0xca;
    *(uint8_t*)0x7fff001fed93 = 0xda;
    *(uint8_t*)0x7fff001fed92 = 0xe7;
    *(uint8_t*)0x7fff001fed91 = 0x34;
    *(uint64_t*)0x7fff001fed90 = v5668;

    // 0x1812425c1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5936;

    // 0x18124260f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x26955e1f6802b842;

    // 0x181242680: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t326;
    *(uint8_t*)0x7fff001fee0e = t327;
    *(uint8_t*)0x7fff001fee0d = t328;
    *(uint8_t*)0x7fff001fee0c = t329;
    *(uint8_t*)0x7fff001fee0b = t330;
    *(uint8_t*)0x7fff001fee0a = t331;
    *(uint8_t*)0x7fff001fee09 = t332;
    *(uint64_t*)0x7fff001fee08 = v6185;

    // 0x18124274a: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = t326;
    *(uint8_t*)0x7fff001fee46 = t327;
    *(uint8_t*)0x7fff001fee45 = t328;
    *(uint8_t*)0x7fff001fee44 = t329;
    *(uint8_t*)0x7fff001fee43 = t330;
    *(uint8_t*)0x7fff001fee42 = t331;
    *(uint8_t*)0x7fff001fee41 = t332;
    *(uint64_t*)0x7fff001fee40 = v6185;

    // 0x18124274d: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t333;
    *(uint8_t*)0x7fff001fee7e = t334;
    *(uint8_t*)0x7fff001fee7d = t335;
    *(uint8_t*)0x7fff001fee7c = t336;
    *(uint8_t*)0x7fff001fee7b = t337;
    *(uint8_t*)0x7fff001fee7a = t338;
    *(uint8_t*)0x7fff001fee79 = t339;
    *(uint64_t*)0x7fff001fee78 = v6379;

    // 0x18124275f: movzx eax, bl
    *(bytes<0>*)<sym> = t340;
    *(bytes<0>*)<sym> = t341;

    // 0x181242762: and eax, edi
    *(bytes<0>*)<sym> = t342;

    // 0x181242777: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6048;

    // 0x181242785: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t343;
    *(uint8_t*)0x7fff001feebe = t344;
    *(uint8_t*)0x7fff001feebd = t345;
    *(uint8_t*)0x7fff001feebc = t346;
    *(uint8_t*)0x7fff001feebb = t347;
    *(uint8_t*)0x7fff001feeba = t348;
    *(uint8_t*)0x7fff001feeb9 = t349;
    *(uint64_t*)0x7fff001feeb8 = v6554;

    // 0x18124281f: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
    *(uint64_t*)0x7fff001feec0 = v6775;

    // 0x1812428bb: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
    *(uint64_t*)0x7fff001fef08 = v6987;

    // 0x1812429c9: mov qword ptr [rcx + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
    *(uint64_t*)0x7fff001fefb0 = v7272;

    // 0x1812429e4: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd0;
    *(uint8_t*)0x7fff001fefde = 0xee;
    *(uint8_t*)0x7fff001fefdd = 0x7;
    *(uint8_t*)0x7fff001fefdc = 0x55;
    *(uint8_t*)0x7fff001fefdb = 0xdf;
    *(uint8_t*)0x7fff001fefda = 0x54;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint64_t*)0x7fff001fefd8 = v7311;

    // 0x18040592e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x180405933;

    // 0x18040593b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x180405940;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t371;
    *(uint8_t*)0x7fff001feff6 = t372;
    *(uint8_t*)0x7fff001feff5 = t373;
    *(uint8_t*)0x7fff001feff4 = t374;
    *(uint8_t*)0x7fff001feff3 = t375;
    *(uint8_t*)0x7fff001feff2 = t376;
    *(uint8_t*)0x7fff001feff1 = t377;
    *(uint64_t*)0x7fff001feff0 = v7480;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t378;
    *(uint8_t*)0x7fff001fefee = t379;
    *(uint8_t*)0x7fff001fefed = t380;
    *(uint8_t*)0x7fff001fefec = t381;
    *(uint8_t*)0x7fff001fefeb = t382;
    *(uint8_t*)0x7fff001fefea = t383;
    *(uint8_t*)0x7fff001fefe9 = t384;
    *(uint64_t*)0x7fff001fefe8 = v7438;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t385;
    *(uint8_t*)0x7fff001fefe6 = t386;
    *(uint8_t*)0x7fff001fefe5 = t387;
    *(uint8_t*)0x7fff001fefe4 = t388;
    *(uint8_t*)0x7fff001fefe3 = t389;
    *(uint8_t*)0x7fff001fefe2 = t390;
    *(uint8_t*)0x7fff001fefe1 = t391;
    *(uint64_t*)0x7fff001fefe0 = v7472;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7466;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t392;
```
