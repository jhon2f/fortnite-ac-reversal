# Devirtualized pseudocode — chain driver_140471aed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140471aed` |
| seed | `0x61d845f9ac441a70` |
| insns_emulated | `4000` |
| expected_insns | `892` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db90086` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 848 |
| raw mem_writes | 7141 |
| stmts after lifting | 7989 |
| constant-only writes before fold | 7289 |
| constant-only writes after fold  | 7289 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 6699 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db90088
```

## CSE common sub-expressions

```
    t1 = (v5136 ^ v5132)
    t2 = (v5138 * v5132)
    t3 = (v5149 >> 0x3c)
    t4 = (v5158 >> 0x20)
    t5 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
    t6 = (v5167 ^ v5145)
    t7 = (v5182 * v5132)
    t8 = (v5195 ^ v5193)
    t9 = (v5199 * v5193)
   t10 = (v5210 >> 0x3c)
   t11 = (v5219 >> 0x20)
   t12 = (v5221 >> (zext<64>(extract<7:0>(v5212)) & 0x3f))
   t13 = (v5228 ^ v5206)
   t14 = (v5235 * v5193)
   t15 = (v5189 ^ v5242)
   t16 = (v5253 ^ v5246)
   t17 = (v5264 ^ v5262)
   t18 = (v5266 * v5262)
   t19 = (v5277 >> 0x3c)
   t20 = (v5286 >> 0x20)
   t21 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t22 = (v5295 ^ v5273)
   t23 = (v5302 * v5262)
   t24 = (v5309 ^ v5242)
   t25 = (v5322 ^ v5320)
   t26 = (v5324 * v5320)
   t27 = (v5335 >> 0x3c)
   t28 = (v5344 >> 0x20)
   t29 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
   t30 = (v5360 ^ v5313)
   t31 = (v5362 | v5255)
   t32 = (v5353 ^ v5331)
   t33 = (v5376 * v5320)
   t34 = (v5383 ^ v5242)
   t35 = (v5394 ^ v5387)
   t36 = (v5396 | v5369)
   t37 = concat(0x0, ((v5455 == 1) ? 0x1 : 0x0))
   t38 = (v5463 ^ v5461)
   t39 = (v5465 * v5461)
   t40 = (v5476 >> 0x3c)
   t41 = (v5485 >> 0x20)
   t42 = (v5487 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
   t43 = (v5494 ^ v5472)
   t44 = (v5521 * v5461)
   t45 = (v5528 ^ v5242)
   t46 = (v5572 ^ v5568)
   t47 = (v5574 * v5568)
   t48 = (v5585 >> 0x3c)
   t49 = (v5594 >> 0x20)
   t50 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t51 = (v5610 + v5560)
   t52 = (v5603 ^ v5581)
   t53 = (v5620 * v5568)
   t54 = (v5633 ^ v5631)
   t55 = (v5635 * v5631)
   t56 = (v5646 >> 0x3c)
   t57 = (v5655 >> 0x20)
   t58 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
   t59 = (v5664 ^ v5642)
   t60 = (v5671 * v5631)
   t61 = (v5627 ^ v5678)
   t62 = (v5689 ^ v5682)
   t63 = (v5700 ^ v5698)
   t64 = (v5702 * v5698)
   t65 = (v5713 >> 0x3c)
   t66 = (v5722 >> 0x20)
   t67 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
   t68 = (v5731 ^ v5709)
   t69 = (v5738 * v5698)
   t70 = (v5745 ^ v5678)
   t71 = (v5758 ^ v5756)
   t72 = (v5762 * v5756)
   t73 = (v5773 >> 0x3c)
   t74 = (v5782 >> 0x20)
   t75 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t76 = (v5798 ^ v5749)
   t77 = (v5800 | v5691)
   t78 = (v5791 ^ v5769)
   t79 = (v5814 * v5756)
   t80 = (v5821 ^ v5678)
   t81 = (v5832 ^ v5825)
   t82 = (v5834 | v5807)
   t83 = concat(0x0, ((v5905 == 1) ? 0x1 : 0x0))
   t84 = (v5911 ^ v5909)
   t85 = (v5913 * v5909)
   t86 = (v5924 >> 0x3c)
   t87 = (v5933 >> 0x20)
   t88 = (v5935 >> (zext<64>(extract<7:0>(v5926)) & 0x3f))
   t89 = (v5942 ^ v5920)
   t90 = (v5973 * v5909)
   t91 = (v5980 ^ v5678)
   t92 = (v6025 + v6017)
   t93 = zext<?>(v6099)
   t94 = zext<?>(v6102)
   t95 = zext<?>(v6110)
   t96 = zext<?>(v6119)
   t97 = (0x36b15eeb + v6120)
   t98 = (v6124 - v6111)
   t99 = (v6097 - v6134)
  t100 = concat(0x0, (((~(v6186) & ~(v6190)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6202)
  t102 = (v6203 << 0x27)
  t103 = (v6126 & v6218)
  t104 = (v6220 - v6134)
  t105 = (v6227 + v6211)
  t106 = (v6339 - v6332)
  t107 = (v6349 + v6341)
  t108 = (v6381 + v6403)
  t109 = (v6424 - v6426)
  t110 = (v6428 - v6417)
  t111 = (v6444 + v6436)
  t112 = (v6464 + v6472)
  t113 = (v6583 & v6579)
  t114 = (v6585 + v6585)
  t115 = (v6581 + v6579)
  t116 = (v6600 - v6592)
  t117 = (v6602 & v6612)
  t118 = (v6604 & v6612)
  t119 = (v6628 - v6581)
  t120 = (v6638 + v6581)
  t121 = (v6667 >> 0x27)
  t122 = (v6581 >> 0x26)
  t123 = zext<?>(v6683)
  t124 = concat(0x0, (((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v6708)
  t126 = zext<?>(v6798)
  t127 = zext<?>(v6807)
  t128 = zext<?>(v6816)
  t129 = (v6817 << 0x27)
  t130 = (v6825 | v6621)
  t131 = (v6832 >> 0x32)
  t132 = (v6846 - v6839)
  t133 = (v6856 + v6839)
  t134 = (v6883 + v5532)
  t135 = (v7033 + v5984)
  t136 = (v7089 + v7081)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v2403)
  t201 = extract<55:48>(v2403)
  t202 = extract<47:40>(v2403)
  t203 = extract<39:32>(v2403)
  t204 = extract<31:24>(v2403)
  t205 = extract<23:16>(v2403)
  t206 = extract<15:8>(v2403)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2805)
  t222 = extract<55:48>(v2805)
  t223 = extract<47:40>(v2805)
  t224 = extract<39:32>(v2805)
  t225 = extract<31:24>(v2805)
  t226 = extract<23:16>(v2805)
  t227 = extract<15:8>(v2805)
  t228 = extract<63:56>(v2986)
  t229 = extract<55:48>(v2986)
  t230 = extract<47:40>(v2986)
  t231 = extract<39:32>(v2986)
  t232 = extract<31:24>(v2986)
  t233 = extract<23:16>(v2986)
  t234 = extract<15:8>(v2986)
  t235 = extract<63:56>(v2999)
  t236 = extract<55:48>(v2999)
  t237 = extract<47:40>(v2999)
  t238 = extract<39:32>(v2999)
  t239 = extract<31:24>(v2999)
  t240 = extract<23:16>(v2999)
  t241 = extract<15:8>(v2999)
  t242 = extract<63:56>(v3025)
  t243 = extract<55:48>(v3025)
  t244 = extract<47:40>(v3025)
  t245 = extract<39:32>(v3025)
  t246 = extract<31:24>(v3025)
  t247 = extract<23:16>(v3025)
  t248 = extract<15:8>(v3025)
  t249 = extract<63:56>(v3051)
  t250 = extract<55:48>(v3051)
  t251 = extract<47:40>(v3051)
  t252 = extract<39:32>(v3051)
  t253 = extract<31:24>(v3051)
  t254 = extract<23:16>(v3051)
  t255 = extract<15:8>(v3051)
  t256 = extract<63:56>(v3064)
  t257 = extract<55:48>(v3064)
  t258 = extract<47:40>(v3064)
  t259 = extract<39:32>(v3064)
  t260 = extract<31:24>(v3064)
  t261 = extract<23:16>(v3064)
  t262 = extract<15:8>(v3064)
  t263 = extract<63:56>(v5532)
  t264 = extract<55:48>(v5532)
  t265 = extract<47:40>(v5532)
  t266 = extract<39:32>(v5532)
  t267 = extract<31:24>(v5532)
  t268 = extract<23:16>(v5532)
  t269 = extract<15:8>(v5532)
  t270 = extract<31:0>(v6097)
  t271 = (v6099 & 0x36b15eeb)
  t272 = (v6102 + v6102)
  t273 = (v6120 - v6122)
  t274 = (v6122 - v6126)
  t275 = (extract<31:0>(v6192) - zext<?>(v6196))
  t276 = (extract<31:0>(v6676) & 0xd10802)
  t277 = (v6621 - v6614)
  t278 = (extract<31:0>(v6706) | v6683)
  t279 = (v6614 - v6579)
  t280 = extract<63:56>(v6320)
  t281 = extract<55:48>(v6320)
  t282 = extract<47:40>(v6320)
  t283 = extract<39:32>(v6320)
  t284 = extract<31:24>(v6320)
  t285 = extract<23:16>(v6320)
  t286 = extract<15:8>(v6320)
  t287 = extract<63:56>(v6407)
  t288 = extract<55:48>(v6407)
  t289 = extract<47:40>(v6407)
  t290 = extract<39:32>(v6407)
  t291 = extract<31:24>(v6407)
  t292 = extract<23:16>(v6407)
  t293 = extract<15:8>(v6407)
  t294 = extract<63:56>(v6642)
  t295 = extract<55:48>(v6642)
  t296 = extract<47:40>(v6642)
  t297 = extract<39:32>(v6642)
  t298 = extract<31:24>(v6642)
  t299 = extract<23:16>(v6642)
  t300 = extract<15:8>(v6642)
  t301 = extract<63:56>(v6476)
  t302 = extract<55:48>(v6476)
  t303 = extract<47:40>(v6476)
  t304 = extract<39:32>(v6476)
  t305 = extract<31:24>(v6476)
  t306 = extract<23:16>(v6476)
  t307 = extract<15:8>(v6476)
  t308 = (extract<31:0>(v6669) + zext<?>(v6718))
  t309 = (v6798 - v6708)
  t310 = (v6807 + 0x1688401)
  t311 = extract<63:56>(v6860)
  t312 = extract<55:48>(v6860)
  t313 = extract<47:40>(v6860)
  t314 = extract<39:32>(v6860)
  t315 = extract<31:24>(v6860)
  t316 = extract<23:16>(v6860)
  t317 = extract<15:8>(v6860)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bf208: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a12c42: mov rbp, rsp
    rbp = v2770;

    // 0x141a12c4c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a12c54: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a12c5d: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141a12c65: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141a12c81: mov rcx, rax
    rcx = v2831;

    // 0x141a12c87: mov rsi, rcx
    rsi = v2835;

    // 0x141a12cae: mov r9, r8
    r9 = v2880;

    // 0x141a12ce4: mov rsi, r8
    rsi = v2931;

    // 0x141a12ce7: or rsi, r9
    rsi = v2944;

    // 0x141a12cea: mov r13, r9
    r13 = v2882;

    // 0x141a12cf1: imul rdi, rsi
    rdi = v2855;

    // 0x141a12cfb: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141a12d07: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141a12d16: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141a12d22: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141a12d31: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141a12d3d: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141a12d49: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141a12d73: mov rdi, rcx
    rdi = v2835;

    // 0x141a12d86: imul r8, rsi
    r8 = v3111;

    // 0x141a12dab: mov rdi, rcx
    rdi = v2835;

    // 0x141a12de8: imul r8, rsi
    r8 = v3173;

    // 0x141a12e10: imul r8, rsi
    r8 = v3260;

    // 0x141a12e32: mov rax, rcx
    rax = v2835;

    // 0x141a12e45: imul rdx, rsi
    rdx = v3314;

    // 0x141a12e7d: mov rax, rcx
    rax = v2835;

    // 0x141a12e90: imul rdx, rsi
    rdx = v3401;

    // 0x141a12efa: mov rcx, rax
    rcx = v3541;

    // 0x141a12f11: sub rdx, rcx
    rdx = v3564;

    // 0x141a12f21: sub rax, rcx
    rax = v3541;

    // 0x141a12f27: add r8, rcx
    r8 = v3598;

    // 0x141a12f2e: sub rax, rdi
    rax = v3590;

    // 0x141a12f31: add r8, rdi
    r8 = v3606;

    // 0x141a12f38: add r8, rax
    r8 = v3626;

    // 0x141a12f44: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3038;

    // 0x141a12f48: mov r11, rsi
    r11 = v3659;

    // 0x141a12f4e: mov r14, rsi
    r14 = v3659;

    // 0x141a12f5f: mov rdx, rax
    rdx = v3686;

    // 0x141a12f6d: add rdx, r13
    rdx = v3699;

    // 0x141a12f77: mov r8, r10
    r8 = v3711;

    // 0x141a12f7e: add r8, rdx
    r8 = v3703;

    // 0x141a12fd8: mov r12, rsi
    r12 = v3659;

    // 0x141a13001: mov rax, rcx
    rax = v3741;

    // 0x141a1309a: or rcx, rax
    rcx = v4181;

    // 0x141a130a7: mov r13, qword ptr [rbp - 0x58]
    r13 = v2820;

    // 0x141a130b5: mov rbx, rcx
    rbx = v4197;

    // 0x141a130c9: mov r8, rsi
    r8 = v3659;

    // 0x141a130cc: mov rdi, rsi
    rdi = v3659;

    // 0x141a130cf: xor rdi, rdx
    rdi = v4244;

    // 0x141a130d6: mov rcx, rdi
    rcx = v4257;

    // 0x141a130dd: mov r9, rdi
    r9 = v4257;

    // 0x141a130e4: shr r9, cl
    r9 = v4272;

    // 0x141a130fb: mov r11, r9
    r11 = v4303;

    // 0x141a13108: mov rdx, r8
    rdx = v4246;

    // 0x141a1310b: mov r12, r8
    r12 = v4246;

    // 0x141a1310e: xor rdx, rax
    rdx = v4309;

    // 0x141a13115: mov rcx, rdx
    rcx = v4322;

    // 0x141a1311c: mov r8, rdx
    r8 = v4322;

    // 0x141a13130: mov r9, r12
    r9 = v4313;

    // 0x141a13133: xor r9, rdi
    r9 = v4351;

    // 0x141a1313a: mov rcx, r9
    rcx = v4362;

    // 0x141a13141: mov r10, r9
    r10 = v4362;

    // 0x141a13173: mov rdi, r12
    rdi = v4313;

    // 0x141a13176: xor rdi, rax
    rdi = v4429;

    // 0x141a1317d: mov rcx, rdi
    rcx = v4440;

    // 0x141a13184: mov r9, rdi
    r9 = v4440;

    // 0x141a131a5: mov r14, qword ptr [rbp - 8]
    r14 = v2901;

    // 0x141a131ad: add rsi, rbx
    rsi = v4231;

    // 0x141a131e0: mov r9, r12
    r9 = v4313;

    // 0x141a131e3: xor r9, rdx
    r9 = v4565;

    // 0x141a131ea: mov rcx, r9
    rcx = v4576;

    // 0x141a131f1: mov r10, r9
    r10 = v4576;

    // 0x141a13217: mov rsi, rdx
    rsi = v4640;

    // 0x141a13224: mov r8, r12
    r8 = v4313;

    // 0x141a13227: xor r8, rdx
    r8 = v4644;

    // 0x141a1322e: mov rcx, r8
    rcx = v4655;

    // 0x141a13235: mov rbx, r8
    rbx = v4655;

    // 0x141a13249: mov r9, qword ptr [rbp - 0x68]
    r9 = v3361;

    // 0x141a13268: mov r8, r12
    r8 = v4313;

    // 0x141a1326b: xor r8, rdx
    r8 = v4728;

    // 0x141a13272: mov rcx, r8
    rcx = v4739;

    // 0x141a13279: mov rax, r8
    rax = v4739;

    // 0x141a13297: mov r8, r12
    r8 = v4313;

    // 0x141a1329a: xor r8, rdx
    r8 = v4786;

    // 0x141a132a1: mov rcx, r8
    rcx = v4797;

    // 0x141a132a8: mov r9, r8
    r9 = v4797;

    // 0x141a132dd: mov r15, qword ptr [rbp - 0x10]
    r15 = v3518;

    // 0x141a132f2: sub rdx, rdi
    rdx = v4888;

    // 0x141a13309: mov r9, r12
    r9 = v4313;

    // 0x141a1330c: xor r9, r8
    r9 = v4911;

    // 0x141a13313: mov rcx, r9
    rcx = v4922;

    // 0x141a1331a: mov r10, r9
    r10 = v4922;

    // 0x141a1332e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3432;

    // 0x141a13332: mov r11, qword ptr [rbp - 0x18]
    r11 = v3462;

    // 0x141a13341: mov rsi, r15
    rsi = v4868;

    // 0x141a13365: mov r8, rcx
    r8 = v5011;

    // 0x141a13376: mov rsi, r12
    rsi = v4313;

    // 0x141a13379: xor rsi, rax
    rsi = v5031;

    // 0x141a13380: mov rcx, rsi
    rcx = v5042;

    // 0x141a13387: mov r9, rsi
    r9 = v5042;

    // 0x141a133a2: add rdx, rdi
    rdx = v4862;

    // 0x141a133a5: mov rax, r9
    rax = v5082;

    // 0x141a133a8: sub rax, rdx
    rax = v5108;

    // 0x141a133c6: mov r15, qword ptr [rbp - 0x50]
    r15 = v2805;

    // 0x141a133ca: mov r8, r15
    r8 = v5134;

    // 0x141a133cd: xor r8, rax
    r8 = t1;

    // 0x141a133d0: imul r8, rax
    r8 = t2;

    // 0x141a133d4: mov rcx, r8
    rcx = v5145;

    // 0x141a133d7: shr rcx, 0x3c
    rcx = t3;

    // 0x141a133db: mov rsi, r8
    rsi = v5145;

    // 0x141a133de: shr rsi, 0x20
    rsi = t4;

    // 0x141a133e2: shr rsi, cl
    rsi = t5;

    // 0x141a133e5: add r12, rdx
    r12 = v5100;

    // 0x141a133e8: xor rsi, r8
    rsi = t6;

    // 0x141a133eb: imul rsi, rax
    rsi = t7;

    // 0x141a133f9: mov r8, r15
    r8 = v5134;

    // 0x141a133fc: mov rdi, r15
    rdi = v5134;

    // 0x141a133ff: xor r8, rdx
    r8 = t8;

    // 0x141a13402: imul r8, rdx
    r8 = t9;

    // 0x141a13406: mov rcx, r8
    rcx = v5206;

    // 0x141a13409: shr rcx, 0x3c
    rcx = t10;

    // 0x141a1340d: mov rax, r8
    rax = v5206;

    // 0x141a13410: shr rax, 0x20
    rax = t11;

    // 0x141a13414: shr rax, cl
    rax = t12;

    // 0x141a13417: xor rax, r8
    rax = t13;

    // 0x141a1341a: imul rax, rdx
    rax = t14;

    // 0x141a1341e: xor rsi, rax
    rsi = t15;

    // 0x141a1342b: xor rdx, rsi
    rdx = t16;

    // 0x141a13438: mov r9, r15
    r9 = v5134;

    // 0x141a1343b: xor r9, r8
    r9 = t17;

    // 0x141a1343e: imul r9, r8
    r9 = t18;

    // 0x141a13442: mov rcx, r9
    rcx = v5273;

    // 0x141a13445: shr rcx, 0x3c
    rcx = t19;

    // 0x141a13449: mov rsi, r9
    rsi = v5273;

    // 0x141a1344c: shr rsi, 0x20
    rsi = t20;

    // 0x141a13450: shr rsi, cl
    rsi = t21;

    // 0x141a13453: xor rsi, r9
    rsi = t22;

    // 0x141a13456: imul rsi, r8
    rsi = t23;

    // 0x141a1345a: xor rsi, rax
    rsi = t24;

    // 0x141a13467: mov r9, r15
    r9 = v5134;

    // 0x141a1346a: xor r9, r8
    r9 = t25;

    // 0x141a1346d: imul r9, r8
    r9 = t26;

    // 0x141a13471: mov rcx, r9
    rcx = v5331;

    // 0x141a13474: shr rcx, 0x3c
    rcx = t27;

    // 0x141a13478: mov r10, r9
    r10 = v5331;

    // 0x141a1347b: shr r10, 0x20
    r10 = t28;

    // 0x141a1347f: shr r10, cl
    r10 = t29;

    // 0x141a1348c: xor rcx, rsi
    rcx = t30;

    // 0x141a1348f: or rcx, rdx
    rcx = t31;

    // 0x141a13492: xor r10, r9
    r10 = t32;

    // 0x141a13495: imul r10, r8
    r10 = t33;

    // 0x141a13499: xor r10, rax
    r10 = t34;

    // 0x141a134a6: xor rdx, r10
    rdx = t35;

    // 0x141a134a9: mov r9, r14
    r9 = v4496;

    // 0x141a134af: mov r10, r13
    r10 = v4206;

    // 0x141a134bf: sub r15, r12
    r15 = v5416;

    // 0x141a134d0: or rdx, rcx
    rdx = t36;

    // 0x141a134d3: sete r8b
    r8 = t37;

    // 0x141a134d7: mov r11, r8
    r11 = v5457;

    // 0x141a134e4: mov r8, rdi
    r8 = v5197;

    // 0x141a134e7: xor r8, rdx
    r8 = t38;

    // 0x141a134ea: imul r8, rdx
    r8 = t39;

    // 0x141a134ee: mov rcx, r8
    rcx = v5472;

    // 0x141a134f1: shr rcx, 0x3c
    rcx = t40;

    // 0x141a134f5: mov rbx, r8
    rbx = v5472;

    // 0x141a134f8: shr rbx, 0x20
    rbx = t41;

    // 0x141a134fc: shr rbx, cl
    rbx = t42;

    // 0x141a13502: mov rsi, r11
    rsi = v5501;

    // 0x141a13509: xor rbx, r8
    rbx = t43;

    // 0x141a1350c: imul rbx, rdx
    rbx = t44;

    // 0x141a13510: xor rbx, rax
    rbx = t45;

    // 0x141a13517: mov rax, rbx
    rax = v5532;

    // 0x141a1351a: sub rax, r12
    rax = v5550;

    // 0x141a1351d: sub rax, r15
    rax = v5552;

    // 0x141a1352a: mov rdx, rdi
    rdx = v5197;

    // 0x141a1352d: mov r9, rdi
    r9 = v5197;

    // 0x141a13530: xor r9, r8
    r9 = t46;

    // 0x141a13533: imul r9, r8
    r9 = t47;

    // 0x141a13537: mov rcx, r9
    rcx = v5581;

    // 0x141a1353a: shr rcx, 0x3c
    rcx = t48;

    // 0x141a1353e: mov r11, r9
    r11 = v5581;

    // 0x141a13541: shr r11, 0x20
    r11 = t49;

    // 0x141a13545: shr r11, cl
    r11 = t50;

    // 0x141a13552: add rdi, rax
    rdi = t51;

    // 0x141a13555: xor r11, r9
    r11 = t52;

    // 0x141a13558: imul r11, r8
    r11 = t53;

    // 0x141a13566: mov r9, rdx
    r9 = v5570;

    // 0x141a13569: xor r9, r8
    r9 = t54;

    // 0x141a1356c: imul r9, r8
    r9 = t55;

    // 0x141a13570: mov rcx, r9
    rcx = v5642;

    // 0x141a13573: shr rcx, 0x3c
    rcx = t56;

    // 0x141a13577: mov rax, r9
    rax = v5642;

    // 0x141a1357a: shr rax, 0x20
    rax = t57;

    // 0x141a1357e: shr rax, cl
    rax = t58;

    // 0x141a13581: xor rax, r9
    rax = t59;

    // 0x141a13584: imul rax, r8
    rax = t60;

    // 0x141a13588: xor r11, rax
    r11 = t61;

    // 0x141a13595: xor r8, r11
    r8 = t62;

    // 0x141a135a2: mov rbx, rdx
    rbx = v5570;

    // 0x141a135a5: xor rbx, r11
    rbx = t63;

    // 0x141a135a8: imul rbx, r11
    rbx = t64;

    // 0x141a135ac: mov rcx, rbx
    rcx = v5709;

    // 0x141a135af: shr rcx, 0x3c
    rcx = t65;

    // 0x141a135b3: mov r9, rbx
    r9 = v5709;

    // 0x141a135b6: shr r9, 0x20
    r9 = t66;

    // 0x141a135ba: shr r9, cl
    r9 = t67;

    // 0x141a135bd: xor r9, rbx
    r9 = t68;

    // 0x141a135c0: imul r9, r11
    r9 = t69;

    // 0x141a135c4: xor r9, rax
    r9 = t70;

    // 0x141a135d1: mov rbx, rdx
    rbx = v5570;

    // 0x141a135d4: mov r13, rdx
    r13 = v5570;

    // 0x141a135d7: xor rbx, r11
    rbx = t71;

    // 0x141a135da: imul rbx, r11
    rbx = t72;

    // 0x141a135de: mov rcx, rbx
    rcx = v5769;

    // 0x141a135e1: shr rcx, 0x3c
    rcx = t73;

    // 0x141a135e5: mov r14, rbx
    r14 = v5769;

    // 0x141a135e8: shr r14, 0x20
    r14 = t74;

    // 0x141a135ec: shr r14, cl
    r14 = t75;

    // 0x141a135f9: xor rcx, r9
    rcx = t76;

    // 0x141a135fc: or rcx, r8
    rcx = t77;

    // 0x141a135ff: xor r14, rbx
    r14 = t78;

    // 0x141a13602: imul r14, r11
    r14 = t79;

    // 0x141a13606: xor r14, rax
    r14 = t80;

    // 0x141a13613: xor r8, r14
    r8 = t81;

    // 0x141a1361a: mov r9, qword ptr [rbp - 0x30]
    r9 = v2882;

    // 0x141a13628: add rdx, r12
    rdx = v5174;

    // 0x141a13635: sub r11, rdx
    r11 = v5866;

    // 0x141a13645: or r8, rcx
    r8 = t82;

    // 0x141a13648: sete sil
    rsi = t83;

    // 0x141a13656: mov rbx, r13
    rbx = v5760;

    // 0x141a13659: xor rbx, r8
    rbx = t84;

    // 0x141a1365c: imul rbx, r8
    rbx = t85;

    // 0x141a13660: mov rcx, rbx
    rcx = v5920;

    // 0x141a13663: shr rcx, 0x3c
    rcx = t86;

    // 0x141a13667: mov r13, rbx
    r13 = v5920;

    // 0x141a1366a: shr r13, 0x20
    r13 = t87;

    // 0x141a1366e: shr r13, cl
    r13 = t88;

    // 0x141a1367b: mov r14, qword ptr [rbp - 0x38]
    r14 = v3638;

    // 0x141a1367f: mov r10, qword ptr [rbp - 0x88]
    r10 = v4502;

    // 0x141a1368d: xor r13, rbx
    r13 = t89;

    // 0x141a13690: imul r13, r8
    r13 = t90;

    // 0x141a13694: xor r13, rax
    r13 = t91;

    // 0x141a13697: mov rax, r13
    rax = v5984;

    // 0x141a1369a: sub rax, r12
    rax = v5991;

    // 0x141a1369d: sub rax, r15
    rax = v5993;

    // 0x141a136a0: sub rax, rdi
    rax = v6001;

    // 0x141a136a3: sub rax, r11
    rax = v6009;

    // 0x141a136b0: add rcx, rax
    rcx = t92;

    // 0x141a136b3: add rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x141a136b7: add rdx, r11
    rdx = v6035;

    // 0x141a136be: mov r10, rsi
    r10 = v5966;

    // 0x141a136d2: add rdx, rcx
    rdx = v6070;

    // 0x141a136d9: mov r9, qword ptr [rbp - 0x50]
    r9 = v2805;

    // 0x141a136dd: mov ecx, r9d
    rcx = t93;

    // 0x141a136e0: and ecx, 0x36b15eeb
    rcx = t94;

    // 0x141a136e6: add ecx, ecx
    rcx = t95;

    // 0x141a136e8: mov edx, r9d
    rdx = t96;

    // 0x141a136eb: lea r8, [rdx + 0x36b15eeb]
    r8 = t97;

    // 0x141a136f2: mov rax, r8
    rax = v6122;

    // 0x141a136f5: sub rax, rcx
    rax = t98;

    // 0x141a136f8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3051;

    // 0x141a136fc: sub r9, rdi
    r9 = t99;

    // 0x141a136ff: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4699;

    // 0x141a13703: or rcx, qword ptr [rbp - 0x60]
    rcx = v4870;

    // 0x141a13707: or rcx, qword ptr [rbp - 0x20]
    rcx = v5011;

    // 0x141a1370b: mov rsi, rcx
    rsi = v6153;

    // 0x141a1371c: seta r11b
    r11 = t100;

    // 0x141a13723: sbb r11d, 0
    r11 = t101;

    // 0x141a13727: shl r11, 0x27
    r11 = t102;

    // 0x141a13735: and rax, rdx
    rax = t103;

    // 0x141a13738: sub rax, rdi
    rax = t104;

    // 0x141a1373b: add rax, r11
    rax = t105;

    // 0x141a1373e: lea rdx, [rsi + rdi]
    rdx = v6134;

    // 0x141a13742: sub rax, rsi
    rax = v6235;

    // 0x141a13745: sub r9, rsi
    r9 = v6136;

    // 0x141a13748: mov r14, qword ptr [rbp - 0x10]
    r14 = v5426;

    // 0x141a13750: add rdx, rax
    rdx = v6243;

    // 0x141a13753: sub r9, rax
    r9 = v6253;

    // 0x141a13756: mov rax, r10
    rax = v6055;

    // 0x141a13759: or rax, qword ptr [rbp - 0x18]
    rax = v5876;

    // 0x141a1375d: mov r15, rax
    r15 = v6285;

    // 0x141a13760: mov r11, rax
    r11 = v6285;

    // 0x141a13767: mov r8, qword ptr [rbp - 8]
    r8 = v5501;

    // 0x141a1376b: or r15, r8
    r15 = v6307;

    // 0x141a13772: add r9, rdx
    r9 = v6267;

    // 0x141a1377f: mov r12, qword ptr [rbp - 0x58]
    r12 = v2820;

    // 0x141a13786: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2986;

    // 0x141a1378d: sub rdx, rax
    rdx = t106;

    // 0x141a1379a: add rsi, rdx
    rsi = t107;

    // 0x141a137a8: or rdi, qword ptr [rbp - 0xc0]
    rdi = v2931;

    // 0x141a137bc: or rdi, r8
    rdi = v6372;

    // 0x141a137bf: or rdi, r11
    rdi = v6389;

    // 0x141a137c2: imul rsi, rdi
    rsi = v6351;

    // 0x141a137c6: add rbx, rsi
    rbx = t108;

    // 0x141a137d6: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3025;

    // 0x141a137dd: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2818;

    // 0x141a137e4: sub rdx, rsi
    rdx = t109;

    // 0x141a137e7: sub rdx, rax
    rdx = t110;

    // 0x141a137f4: add r11, rdx
    r11 = t111;

    // 0x141a13807: imul r11, rdi
    r11 = v6446;

    // 0x141a1380b: add r8, r11
    r8 = t112;

    // 0x141a13818: mov r10, qword ptr [rbp - 0x28]
    r10 = v3038;

    // 0x141a13820: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4197;

    // 0x141a1382e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3361;

    // 0x141a13835: lea r11, [rax + rsi]
    r11 = v6492;

    // 0x141a13839: sub rdx, rax
    rdx = v6508;

    // 0x141a13840: mov rax, r10
    rax = v6486;

    // 0x141a13846: add r11, rdx
    r11 = v6516;

    // 0x141a13849: sub rax, rdx
    rax = v6532;

    // 0x141a13850: add rax, r11
    rax = v6540;

    // 0x141a13861: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x141a13865: mov r15, rsi
    r15 = v6581;

    // 0x141a13868: and r15, r14
    r15 = t113;

    // 0x141a1386b: add r15, r15
    r15 = t114;

    // 0x141a1386e: lea r11, [rsi + r14]
    r11 = t115;

    // 0x141a13872: mov rdx, r11
    rdx = v6600;

    // 0x141a13875: sub r11, r15
    r11 = t116;

    // 0x141a13882: and rdx, rcx
    rdx = t117;

    // 0x141a13885: and r11, rcx
    r11 = t118;

    // 0x141a13888: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2999;

    // 0x141a1388f: sub r10, rsi
    r10 = t119;

    // 0x141a13892: imul r10, rdi
    r10 = v6630;

    // 0x141a13896: add r10, rsi
    r10 = t120;

    // 0x141a138a2: mov r15, rsi
    r15 = v6581;

    // 0x141a138a5: shr r15, 0x27
    r15 = t121;

    // 0x141a138a9: shr rsi, 0x26
    rsi = t122;

    // 0x141a138ad: and esi, 0xd10802
    rsi = t123;

    // 0x141a138b8: seta al
    rax = t124;

    // 0x141a138bb: or eax, esi
    rax = t125;

    // 0x141a138c0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x141a138c7: mov r14, qword ptr [rbp - 0x30]
    r14 = v6078;

    // 0x141a138e4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6560;

    // 0x141a138ef: mov r10, rdx
    r10 = v6724;

    // 0x141a138f2: adc r15d, 0
    r15 = t126;

    // 0x141a138f6: sub r15d, eax
    r15 = t127;

    // 0x141a138f9: add r15d, 0x1688401
    r15 = t128;

    // 0x141a13900: shl r15, 0x27
    r15 = t129;

    // 0x141a13904: or r15, r11
    r15 = t130;

    // 0x141a13907: shr r15, cl
    r15 = t131;

    // 0x141a1390a: mov rax, qword ptr [rbp - 0xd8]
    rax = v3064;

    // 0x141a13911: sub rax, r15
    rax = t132;

    // 0x141a13914: imul rax, rdi
    rax = v6848;

    // 0x141a13918: add rax, r15
    rax = t133;

    // 0x141a1392c: mov r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x141a13933: add rax, qword ptr [rbp - 0x80]
    rax = t134;

    // 0x141a13944: mov rbx, qword ptr [rbp - 8]
    rbx = v5501;

    // 0x141a1394c: sub rcx, rax
    rcx = v6901;

    // 0x141a13966: add rcx, rax
    rcx = v6932;

    // 0x141a13969: mov r15, qword ptr [rbp - 0x40]
    r15 = v6285;

    // 0x141a13971: add rcx, rdx
    rcx = v6934;

    // 0x141a13985: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4521;

    // 0x141a13994: add rax, rcx
    rax = v6969;

    // 0x141a13997: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5082;

    // 0x141a139bd: mov r11, qword ptr [rbp - 0x48]
    r11 = v6153;

    // 0x141a139c5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3012;

    // 0x141a139c9: add rdx, rsi
    rdx = v7023;

    // 0x141a139cf: mov rdi, rsi
    rdi = v7033;

    // 0x141a139d2: sub rdi, rcx
    rdi = v7041;

    // 0x141a139e7: add rsi, r13
    rsi = t135;

    // 0x141a139ea: sub rsi, rcx
    rsi = v7065;

    // 0x141a139ed: sub rsi, r8
    rsi = v7073;

    // 0x141a139fa: add rdi, rsi
    rdi = t136;

    // 0x141a13a05: add rax, rcx
    rax = v7103;

    // 0x141a13a08: add rax, r8
    rax = v7111;

    // 0x141a13a18: add rcx, rdi
    rcx = v7129;

    // 0x141a13a41: add rax, rsi
    rax = v7170;

    // 0x141a13a49: sub rsi, rax
    rsi = v7166;

    // 0x141a13a56: add rcx, rsi
    rcx = v7192;

    // 0x141a13a64: sub rsi, rcx
    rsi = v7184;

    // 0x141a13a67: mov rdi, rsi
    rdi = v7214;

    // 0x141a13a74: add rsi, rdi
    rsi = v7224;

    // 0x141a13a7b: add rdx, rax
    rdx = v7025;

    // 0x141a13a7e: add rdx, rcx
    rdx = v7238;

    // 0x141a13a81: add rdx, rsi
    rdx = v7246;

    // 0x141a13a94: mov r12, r10
    r12 = v6796;

    // 0x141a13a9e: pop rbp
    rbp = v2057;

    // 0x1403fb1e0: mov rsp, r12
    rsp = v7280;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6320;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6407;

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
    rsi = v6642;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6476;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6783;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6860;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fb1f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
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
    *(uint8_t*)0x7fff001fee97 = t151;
    *(uint8_t*)0x7fff001fee96 = t152;
    *(uint8_t*)0x7fff001fee95 = t153;
    *(uint8_t*)0x7fff001fee94 = t154;
    *(uint8_t*)0x7fff001fee93 = t155;
    *(uint8_t*)0x7fff001fee92 = t156;
    *(uint8_t*)0x7fff001fee91 = t157;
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
    *(uint8_t*)0x7fff001feecf = t158;
    *(uint8_t*)0x7fff001feece = t159;
    *(uint8_t*)0x7fff001feecd = t160;
    *(uint8_t*)0x7fff001feecc = t161;
    *(uint8_t*)0x7fff001feecb = t162;
    *(uint8_t*)0x7fff001feeca = t163;
    *(uint8_t*)0x7fff001feec9 = t164;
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
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001fef2f = t172;
    *(uint8_t*)0x7fff001fef2e = t173;
    *(uint8_t*)0x7fff001fef2d = t174;
    *(uint8_t*)0x7fff001fef2c = t175;
    *(uint8_t*)0x7fff001fef2b = t176;
    *(uint8_t*)0x7fff001fef2a = t177;
    *(uint8_t*)0x7fff001fef29 = t178;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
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
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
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
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t207;
    *(uint8_t*)0x7fff001fef9e = t208;
    *(uint8_t*)0x7fff001fef9d = t209;
    *(uint8_t*)0x7fff001fef9c = t210;
    *(uint8_t*)0x7fff001fef9b = t211;
    *(uint8_t*)0x7fff001fef9a = t212;
    *(uint8_t*)0x7fff001fef99 = t213;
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
    *(uint8_t*)0x7fff001fefb7 = t214;
    *(uint8_t*)0x7fff001fefb6 = t215;
    *(uint8_t*)0x7fff001fefb5 = t216;
    *(uint8_t*)0x7fff001fefb4 = t217;
    *(uint8_t*)0x7fff001fefb3 = t218;
    *(uint8_t*)0x7fff001fefb2 = t219;
    *(uint8_t*)0x7fff001fefb1 = t220;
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

    // 0x140471b04: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bf219: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bf22a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a12c41: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a12c50: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x1a;
    *(uint8_t*)0x7fff001fedbe = 0x8d;
    *(uint8_t*)0x7fff001fedbd = 0x30;
    *(uint8_t*)0x7fff001fedbc = 0x63;
    *(uint8_t*)0x7fff001fedbb = 0xc1;
    *(uint8_t*)0x7fff001fedba = 0x23;
    *(uint8_t*)0x7fff001fedb9 = 0x54;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141a12c59: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t221;
    *(uint8_t*)0x7fff001fede6 = t222;
    *(uint8_t*)0x7fff001fede5 = t223;
    *(uint8_t*)0x7fff001fede4 = t224;
    *(uint8_t*)0x7fff001fede3 = t225;
    *(uint8_t*)0x7fff001fede2 = t226;
    *(uint8_t*)0x7fff001fede1 = t227;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x141a12ca7: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x8b11cf662e539b82;

    // 0x141a12cbe: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xbbdfaa31e81f3f42;

    // 0x141a12cc5: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2901;

    // 0x141a12cd6: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xbbdfaa31e81f3f41;

    // 0x141a12cdd: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2931;

    // 0x141a12ced: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2882;

    // 0x141a12d00: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t228;
    *(uint8_t*)0x7fff001fed7e = t229;
    *(uint8_t*)0x7fff001fed7d = t230;
    *(uint8_t*)0x7fff001fed7c = t231;
    *(uint8_t*)0x7fff001fed7b = t232;
    *(uint8_t*)0x7fff001fed7a = t233;
    *(uint8_t*)0x7fff001fed79 = t234;
    *(uint64_t*)0x7fff001fed78 = v2986;

    // 0x141a12d0f: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t235;
    *(uint8_t*)0x7fff001fed66 = t236;
    *(uint8_t*)0x7fff001fed65 = t237;
    *(uint8_t*)0x7fff001fed64 = t238;
    *(uint8_t*)0x7fff001fed63 = t239;
    *(uint8_t*)0x7fff001fed62 = t240;
    *(uint8_t*)0x7fff001fed61 = t241;
    *(uint64_t*)0x7fff001fed60 = v2999;

    // 0x141a12d1e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3012;

    // 0x141a12d2a: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t242;
    *(uint8_t*)0x7fff001fed6e = t243;
    *(uint8_t*)0x7fff001fed6d = t244;
    *(uint8_t*)0x7fff001fed6c = t245;
    *(uint8_t*)0x7fff001fed6b = t246;
    *(uint8_t*)0x7fff001fed6a = t247;
    *(uint8_t*)0x7fff001fed69 = t248;
    *(uint64_t*)0x7fff001fed68 = v3025;

    // 0x141a12d39: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3038;

    // 0x141a12d45: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t249;
    *(uint8_t*)0x7fff001fedf6 = t250;
    *(uint8_t*)0x7fff001fedf5 = t251;
    *(uint8_t*)0x7fff001fedf4 = t252;
    *(uint8_t*)0x7fff001fedf3 = t253;
    *(uint8_t*)0x7fff001fedf2 = t254;
    *(uint8_t*)0x7fff001fedf1 = t255;
    *(uint64_t*)0x7fff001fedf0 = v3051;

    // 0x141a12d51: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t256;
    *(uint8_t*)0x7fff001fed5e = t257;
    *(uint8_t*)0x7fff001fed5d = t258;
    *(uint8_t*)0x7fff001fed5c = t259;
    *(uint8_t*)0x7fff001fed5b = t260;
    *(uint8_t*)0x7fff001fed5a = t261;
    *(uint8_t*)0x7fff001fed59 = t262;
    *(uint64_t*)0x7fff001fed58 = v3064;

    // 0x141a12d62: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fed57 = t235;
    *(uint8_t*)0x7fff001fed56 = t236;
    *(uint8_t*)0x7fff001fed55 = t237;
    *(uint8_t*)0x7fff001fed54 = t238;
    *(uint8_t*)0x7fff001fed53 = t239;
    *(uint8_t*)0x7fff001fed52 = t240;
    *(uint8_t*)0x7fff001fed51 = t241;
    *(uint64_t*)0x7fff001fed50 = v2999;

    // 0x141a12d9a: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x7fff001fed57 = t249;
    *(uint8_t*)0x7fff001fed56 = t250;
    *(uint8_t*)0x7fff001fed55 = t251;
    *(uint8_t*)0x7fff001fed54 = t252;
    *(uint8_t*)0x7fff001fed53 = t253;
    *(uint8_t*)0x7fff001fed52 = t254;
    *(uint8_t*)0x7fff001fed51 = t255;
    *(uint64_t*)0x7fff001fed50 = v3051;

    // 0x141a12dec: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fed50 = v3210;

    // 0x141a12e21: mov qword ptr [rax + r8], rdi
    *(uint64_t*)0x7fff001fed50 = v3191;

    // 0x141a12e6c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x8f;
    *(uint8_t*)0x7fff001fedce = 0xc9;
    *(uint8_t*)0x7fff001fedcd = 0x3b;
    *(uint8_t*)0x7fff001fedcc = 0x9a;
    *(uint8_t*)0x7fff001fedcb = 0x63;
    *(uint8_t*)0x7fff001fedca = 0x35;
    *(uint8_t*)0x7fff001fedc9 = 0x90;
    *(uint64_t*)0x7fff001fedc8 = v3361;

    // 0x141a12e97: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x141a12ea1: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3432;

    // 0x141a12ebf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3462;

    // 0x141a12edc: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfb2f7867cb5dd994;

    // 0x141a12edf: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x2d;
    *(uint8_t*)0x7fff001fedde = 0xd8;
    *(uint8_t*)0x7fff001feddd = 0xc7;
    *(uint8_t*)0x7fff001feddc = 0x33;
    *(uint8_t*)0x7fff001feddb = 0x96;
    *(uint8_t*)0x7fff001fedda = 0x7b;
    *(uint8_t*)0x7fff001fedd9 = 0x75;
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x141a12ee6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3518;

    // 0x141a12f3b: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3638;

    // 0x141a12fa8: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141a12fc2: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a12fcb: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1300b: cmp r13, rdx
    *(bytes<0>*)<sym> = v3699;

    // 0x141a13012: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3741;

    // 0x141a13059: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1306a: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a13075: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1307b: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a130b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x1;
    *(uint8_t*)0x7fff001fed9e = 0x52;
    *(uint8_t*)0x7fff001fed9d = 0xab;
    *(uint8_t*)0x7fff001fed9c = 0xe7;
    *(uint8_t*)0x7fff001fed9b = 0x9d;
    *(uint8_t*)0x7fff001fed9a = 0xb8;
    *(uint8_t*)0x7fff001fed99 = 0xe8;
    *(uint64_t*)0x7fff001fed98 = v4197;

    // 0x141a131b0: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x1;
    *(uint8_t*)0x7fff001fedae = 0x52;
    *(uint8_t*)0x7fff001fedad = 0xab;
    *(uint8_t*)0x7fff001fedac = 0xe7;
    *(uint8_t*)0x7fff001fedab = 0x9d;
    *(uint8_t*)0x7fff001fedaa = 0xb8;
    *(uint8_t*)0x7fff001feda9 = 0xe8;
    *(uint64_t*)0x7fff001feda8 = v4502;

    // 0x141a131ba: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xc;
    *(uint8_t*)0x7fff001fed96 = 0xf3;
    *(uint8_t*)0x7fff001fed95 = 0xca;
    *(uint8_t*)0x7fff001fed94 = 0x2e;
    *(uint8_t*)0x7fff001fed93 = 0x4e;
    *(uint8_t*)0x7fff001fed92 = 0x38;
    *(uint8_t*)0x7fff001fed91 = 0x30;
    *(uint64_t*)0x7fff001fed90 = v4521;

    // 0x141a13211: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xacf24ef1e9514f9a;

    // 0x141a1324d: mov qword ptr [rcx + r15], r9
    *(uint64_t*)0x7fff001fed50 = v4686;

    // 0x141a13253: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4699;

    // 0x141a132e4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4870;

    // 0x141a13336: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001fed57 = 0x70;
    *(uint8_t*)0x7fff001fed56 = 0x31;
    *(uint8_t*)0x7fff001fed55 = 0xba;
    *(uint8_t*)0x7fff001fed54 = 0x9d;
    *(uint8_t*)0x7fff001fed53 = 0x5b;
    *(uint8_t*)0x7fff001fed52 = 0x1c;
    *(uint8_t*)0x7fff001fed51 = 0x47;
    *(uint64_t*)0x7fff001fed50 = v4955;

    // 0x141a13354: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd7c41068ddb06a8c;

    // 0x141a13368: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5011;

    // 0x141a1339b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x77;
    *(uint8_t*)0x7fff001feda6 = 0x45;
    *(uint8_t*)0x7fff001feda5 = 0xe;
    *(uint8_t*)0x7fff001feda4 = 0xb9;
    *(uint8_t*)0x7fff001feda3 = 0xf0;
    *(uint8_t*)0x7fff001feda2 = 0x54;
    *(uint8_t*)0x7fff001feda1 = 0xe4;
    *(uint64_t*)0x7fff001feda0 = v5082;

    // 0x141a134c5: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5426;

    // 0x141a13505: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5501;

    // 0x141a13513: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t263;
    *(uint8_t*)0x7fff001fedb6 = t264;
    *(uint8_t*)0x7fff001fedb5 = t265;
    *(uint8_t*)0x7fff001fedb4 = t266;
    *(uint8_t*)0x7fff001fedb3 = t267;
    *(uint8_t*)0x7fff001fedb2 = t268;
    *(uint8_t*)0x7fff001fedb1 = t269;
    *(uint64_t*)0x7fff001fedb0 = v5532;

    // 0x141a1363b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5876;

    // 0x141a13686: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v5953;

    // 0x141a136c1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5966;

    // 0x141a136d5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x89;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0xec;
    *(uint8_t*)0x7fff001fee04 = 0xd2;
    *(uint8_t*)0x7fff001fee03 = 0xcb;
    *(uint8_t*)0x7fff001fee02 = 0x45;
    *(uint8_t*)0x7fff001fee01 = 0x6e;
    *(uint64_t*)0x7fff001fee00 = v6078;

    // 0x141a136dd: mov ecx, r9d
    *(bytes<0>*)<sym> = t270;

    // 0x141a136e0: and ecx, 0x36b15eeb
    *(bytes<0>*)<sym> = t271;

    // 0x141a136e6: add ecx, ecx
    *(bytes<0>*)<sym> = t272;

    // 0x141a136e8: mov edx, r9d
    *(bytes<0>*)<sym> = t270;

    // 0x141a1370e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6153;

    // 0x141a13719: cmp rdx, r8
    *(bytes<0>*)<sym> = t273;

    // 0x141a13720: cmp r8, rax
    *(bytes<0>*)<sym> = t274;

    // 0x141a13723: sbb r11d, 0
    *(bytes<0>*)<sym> = t275;

    // 0x141a13763: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6285;

    // 0x141a13853: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x1;
    *(uint8_t*)0x7fff001fee0e = 0x52;
    *(uint8_t*)0x7fff001fee0d = 0xab;
    *(uint8_t*)0x7fff001fee0c = 0xe7;
    *(uint8_t*)0x7fff001fee0b = 0x9d;
    *(uint8_t*)0x7fff001fee0a = 0xb8;
    *(uint8_t*)0x7fff001fee09 = 0xe8;
    *(uint64_t*)0x7fff001fee08 = v6560;

    // 0x141a138ad: and esi, 0xd10802
    *(bytes<0>*)<sym> = t276;

    // 0x141a138b5: cmp r11, rdx
    *(bytes<0>*)<sym> = t277;

    // 0x141a138bb: or eax, esi
    *(bytes<0>*)<sym> = t278;

    // 0x141a138bd: cmp rdx, r14
    *(bytes<0>*)<sym> = t279;

    // 0x141a138cb: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = 0x89;
    *(uint8_t*)0x7fff001fee46 = 0x10;
    *(uint8_t*)0x7fff001fee45 = 0xec;
    *(uint8_t*)0x7fff001fee44 = 0xd2;
    *(uint8_t*)0x7fff001fee43 = 0xcb;
    *(uint8_t*)0x7fff001fee42 = 0x45;
    *(uint8_t*)0x7fff001fee41 = 0x6e;
    *(uint64_t*)0x7fff001fee40 = v6726;

    // 0x141a138ce: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
    *(uint64_t*)0x7fff001fee48 = v6320;

    // 0x141a138d2: mov qword ptr [rdx + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
    *(uint64_t*)0x7fff001fee70 = v6407;

    // 0x141a138d6: mov qword ptr [rdx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
    *(uint64_t*)0x7fff001feec8 = v6642;

    // 0x141a138dd: mov qword ptr [rdx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v6476;

    // 0x141a138e8: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x1;
    *(uint8_t*)0x7fff001fef36 = 0x52;
    *(uint8_t*)0x7fff001fef35 = 0xab;
    *(uint8_t*)0x7fff001fef34 = 0xe7;
    *(uint8_t*)0x7fff001fef33 = 0x9d;
    *(uint8_t*)0x7fff001fef32 = 0xb8;
    *(uint8_t*)0x7fff001fef31 = 0xe8;
    *(uint64_t*)0x7fff001fef30 = v6783;

    // 0x141a138f2: adc r15d, 0
    *(bytes<0>*)<sym> = t308;

    // 0x141a138f6: sub r15d, eax
    *(bytes<0>*)<sym> = t309;

    // 0x141a138f9: add r15d, 0x1688401
    *(bytes<0>*)<sym> = t310;

    // 0x141a1391b: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t311;
    *(uint8_t*)0x7fff001fefb6 = t312;
    *(uint8_t*)0x7fff001fefb5 = t313;
    *(uint8_t*)0x7fff001fefb4 = t314;
    *(uint8_t*)0x7fff001fefb3 = t315;
    *(uint8_t*)0x7fff001fefb2 = t316;
    *(uint8_t*)0x7fff001fefb1 = t317;
    *(uint64_t*)0x7fff001fefb0 = v6860;

    // 0x141a13974: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x40;
    *(uint8_t*)0x7fff001fefde = 0x81;
    *(uint8_t*)0x7fff001fefdd = 0x93;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0x4d;
    *(uint8_t*)0x7fff001fefda = 0x67;
    *(uint8_t*)0x7fff001fefd9 = 0x1;
    *(uint64_t*)0x7fff001fefd8 = v6948;

    // 0x141a13a1b: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xbe;
    *(uint8_t*)0x7fff001fefe6 = 0xee;
    *(uint8_t*)0x7fff001fefe5 = 0xbe;
    *(uint8_t*)0x7fff001fefe4 = 0x1d;
    *(uint8_t*)0x7fff001fefe3 = 0xc6;
    *(uint8_t*)0x7fff001fefe2 = 0x37;
    *(uint8_t*)0x7fff001fefe1 = 0xaf;
    *(uint64_t*)0x7fff001fefe0 = v7137;

    // 0x1403fb1e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1403fb1e8;

    // 0x1403fb1f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1403fb1f4;

    // 0x152abe79db90086: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = 0xd6;
```
