# Devirtualized pseudocode — chain bdll_1803c0d89

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c0d89` |
| seed | `0x3babb7f52d5e700c` |
| insns_emulated | `890` |
| expected_insns | `796` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 775 |
| raw mem_writes | 1151 |
| stmts after lifting | 1926 |
| constant-only writes before fold | 1140 |
| constant-only writes after fold  | 1140 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 559 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2818 + v2822)
    t2 = (v2818 >> 0x22)
    t3 = (v2824 & v2833)
    t4 = zext<?>(v2850)
    t5 = (v2851 << 0x22)
    t6 = (v2859 | v2835)
    t7 = concat(extract<63:8>(v2835), 0x0)
    t8 = (v2998 - v2866)
    t9 = (v3242 + v3133)
   t10 = (v3133 >> 0x22)
   t11 = zext<?>(v3389)
   t12 = (v3335 & v3296)
   t13 = zext<?>(v3428)
   t14 = (v3445 << 0x22)
   t15 = (v3453 | v3413)
   t16 = (v4829 ^ v4825)
   t17 = (v4831 * v4825)
   t18 = (v4842 >> 0x3c)
   t19 = (v4851 >> 0x20)
   t20 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t21 = (v4869 ^ v4867)
   t22 = (v4873 * v4867)
   t23 = (v4884 >> 0x3c)
   t24 = (v4893 >> 0x20)
   t25 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
   t26 = (v4860 ^ v4838)
   t27 = (v4909 * v4825)
   t28 = (v4902 ^ v4880)
   t29 = (v4920 * v4867)
   t30 = (v4927 ^ v4916)
   t31 = (v4938 ^ v4931)
   t32 = (v4949 ^ v4947)
   t33 = (v4951 * v4947)
   t34 = (v4962 >> 0x3c)
   t35 = (v4971 >> 0x20)
   t36 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
   t37 = (v4980 ^ v4958)
   t38 = (v4987 * v4947)
   t39 = (v4994 ^ v4916)
   t40 = (v5005 ^ v4998)
   t41 = (v5016 ^ v5014)
   t42 = (v5018 * v5014)
   t43 = (v5029 >> 0x3c)
   t44 = (v5038 >> 0x20)
   t45 = (v5040 >> (zext<64>(extract<7:0>(v5031)) & 0x3f))
   t46 = (v5007 | v4940)
   t47 = (v5047 ^ v5025)
   t48 = (v5061 * v5014)
   t49 = (v5068 ^ v4916)
   t50 = (v5079 ^ v5072)
   t51 = (v5081 | v5054)
   t52 = concat(0x0, ((v5138 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5144)
   t54 = (v5167 ^ v5165)
   t55 = (v5169 * v5165)
   t56 = (v5180 >> 0x3c)
   t57 = (v5189 >> 0x20)
   t58 = (v5191 >> (zext<64>(extract<7:0>(v5182)) & 0x3f))
   t59 = (v5198 ^ v5176)
   t60 = (v5205 * v5165)
   t61 = (v5212 ^ v4916)
   t62 = (v5216 - v4817)
   t63 = (v5223 - v5129)
   t64 = (v5239 + v5231)
   t65 = (v5434 * v5152)
   t66 = concat(extract<63:8>(v5241), 0x0)
   t67 = zext<?>(v5453)
   t68 = concat(extract<63:8>(v5454), 0x0)
   t69 = (v5129 + v5436)
   t70 = (v5463 + v4817)
   t71 = (v5473 - v5465)
   t72 = (v5475 + 0x4aa4c)
   t73 = concat(extract<63:8>(v5436), 0x0)
   t74 = (v5795 - v5436)
   t75 = (v5819 + v5811)
   t76 = (v5465 + v5746)
   t77 = (v5845 + v5837)
   t78 = (v5913 * v5950)
   t79 = (v5993 - v5995)
   t80 = (v5997 * v5950)
   t81 = (v6005 + v5995)
   t82 = (v6030 - v6028)
   t83 = -(v6028)
   t84 = (v6055 - v6051)
   t85 = (v6073 + v6051)
   t86 = (v6032 - v6077)
   t87 = (v6093 * v5921)
   t88 = (v6077 + v6028)
   t89 = (v6099 + v6095)
   t90 = (v6077 + v6095)
   t91 = (v6085 - v6095)
   t92 = -(v6109)
   t93 = (v6178 - v6180)
   t94 = -(v6180)
   t95 = (v6196 - v6192)
   t96 = (v6212 + v6192)
   t97 = (v6180 + v6216)
   t98 = (v6182 - v6216)
   t99 = (v6240 * v5921)
  t100 = (v6216 + v6242)
  t101 = -(v6246)
  t102 = (v6224 + v6242)
  t103 = (v6232 - v6242)
  t104 = (v6323 * v5950)
  t105 = zext<?>(v6354)
  t106 = zext<?>(v6369)
  t107 = zext<?>(v6379)
  t108 = zext<?>(v6401)
  t109 = (v6409 * v6393)
  t110 = (v6443 * v5950)
  t111 = (v6451 + v6441)
  t112 = (v6478 * v5950)
  t113 = (v6661 * v5925)
  t114 = (v6653 - v6669)
  t115 = (v6683 + v6681)
  t116 = (v6713 + v6669)
  t117 = (v6737 + v6729)
  t118 = (v6739 + v5861)
  t119 = (v6903 * v6901)
  t120 = (v6909 >> 0x20)
  t121 = (v6918 >> 0x3c)
  t122 = (v6911 >> (zext<64>(extract<7:0>(v6920)) & 0x3f))
  t123 = (v6927 ^ v6905)
  t124 = (v6934 * v6901)
  t125 = (v6941 ^ v6789)
  t126 = (v6952 * v6945)
  t127 = (v6958 ^ v6954)
  t128 = (v6967 * v6945)
  t129 = (v6973 ^ v6969)
  t130 = (v6982 * v6945)
  t131 = (v6988 ^ v6984)
  t132 = (v7007 * v6899)
  t133 = extract<127:64>((zext<?>(v7007) * zext<?>(v6899)))
  t134 = extract<63:0>(bvudiv(concat(v7010, v7009), zext<?>(v6897)))
  t135 = extract<63:0>(bvurem(concat(v7010, v7009), zext<?>(v6897)))
  t136 = extract<63:56>(v2059)
  t137 = extract<55:48>(v2059)
  t138 = extract<47:40>(v2059)
  t139 = extract<39:32>(v2059)
  t140 = extract<31:24>(v2059)
  t141 = extract<23:16>(v2059)
  t142 = extract<15:8>(v2059)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2056)
  t151 = extract<55:48>(v2056)
  t152 = extract<47:40>(v2056)
  t153 = extract<39:32>(v2056)
  t154 = extract<31:24>(v2056)
  t155 = extract<23:16>(v2056)
  t156 = extract<15:8>(v2056)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2049)
  t165 = extract<55:48>(v2049)
  t166 = extract<47:40>(v2049)
  t167 = extract<39:32>(v2049)
  t168 = extract<31:24>(v2049)
  t169 = extract<23:16>(v2049)
  t170 = extract<15:8>(v2049)
  t171 = extract<63:56>(v2055)
  t172 = extract<55:48>(v2055)
  t173 = extract<47:40>(v2055)
  t174 = extract<39:32>(v2055)
  t175 = extract<31:24>(v2055)
  t176 = extract<23:16>(v2055)
  t177 = extract<15:8>(v2055)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2247)
  t193 = extract<55:48>(v2247)
  t194 = extract<47:40>(v2247)
  t195 = extract<39:32>(v2247)
  t196 = extract<31:24>(v2247)
  t197 = extract<23:16>(v2247)
  t198 = extract<15:8>(v2247)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2805)
  t221 = extract<55:48>(v2805)
  t222 = extract<47:40>(v2805)
  t223 = extract<39:32>(v2805)
  t224 = extract<31:24>(v2805)
  t225 = extract<23:16>(v2805)
  t226 = extract<15:8>(v2805)
  t227 = (v2835 - v2822)
  t228 = (extract<31:0>(v2826) + zext<?>(v2844))
  t229 = extract<63:56>(v3012)
  t230 = extract<55:48>(v3012)
  t231 = extract<47:40>(v3012)
  t232 = extract<39:32>(v3012)
  t233 = extract<31:24>(v3012)
  t234 = extract<23:16>(v3012)
  t235 = extract<15:8>(v3012)
  t236 = extract<63:56>(v3038)
  t237 = extract<55:48>(v3038)
  t238 = extract<47:40>(v3038)
  t239 = extract<39:32>(v3038)
  t240 = extract<31:24>(v3038)
  t241 = extract<23:16>(v3038)
  t242 = extract<15:8>(v3038)
  t243 = extract<63:56>(v3051)
  t244 = extract<55:48>(v3051)
  t245 = extract<47:40>(v3051)
  t246 = extract<39:32>(v3051)
  t247 = extract<31:24>(v3051)
  t248 = extract<23:16>(v3051)
  t249 = extract<15:8>(v3051)
  t250 = extract<63:56>(v3064)
  t251 = extract<55:48>(v3064)
  t252 = extract<47:40>(v3064)
  t253 = extract<39:32>(v3064)
  t254 = extract<31:24>(v3064)
  t255 = extract<23:16>(v3064)
  t256 = extract<15:8>(v3064)
  t257 = extract<63:56>(v3079)
  t258 = extract<55:48>(v3079)
  t259 = extract<47:40>(v3079)
  t260 = extract<39:32>(v3079)
  t261 = extract<31:24>(v3079)
  t262 = extract<23:16>(v3079)
  t263 = extract<15:8>(v3079)
  t264 = extract<63:56>(v3094)
  t265 = extract<55:48>(v3094)
  t266 = extract<47:40>(v3094)
  t267 = extract<39:32>(v3094)
  t268 = extract<31:24>(v3094)
  t269 = extract<23:16>(v3094)
  t270 = extract<15:8>(v3094)
  t271 = extract<63:56>(v3107)
  t272 = extract<55:48>(v3107)
  t273 = extract<47:40>(v3107)
  t274 = extract<39:32>(v3107)
  t275 = extract<31:24>(v3107)
  t276 = extract<23:16>(v3107)
  t277 = extract<15:8>(v3107)
  t278 = extract<63:56>(v3133)
  t279 = extract<55:48>(v3133)
  t280 = extract<47:40>(v3133)
  t281 = extract<39:32>(v3133)
  t282 = extract<31:24>(v3133)
  t283 = extract<23:16>(v3133)
  t284 = extract<15:8>(v3133)
  t285 = (0x1800 + extract<31:0>(v3343))
  t286 = (v3413 - v3406)
  t287 = (v3389 + zext<?>(v3422))
  t288 = extract<63:56>(v3460)
  t289 = extract<55:48>(v3460)
  t290 = extract<47:40>(v3460)
  t291 = extract<39:32>(v3460)
  t292 = extract<31:24>(v3460)
  t293 = extract<23:16>(v3460)
  t294 = extract<15:8>(v3460)
  t295 = (extract<31:0>(v5142) & 0x1)
  t296 = extract<63:56>(v5145)
  t297 = extract<55:48>(v5145)
  t298 = extract<47:40>(v5145)
  t299 = extract<39:32>(v5145)
  t300 = extract<31:24>(v5144)
  t301 = extract<23:16>(v5144)
  t302 = extract<15:8>(v5144)
  t303 = extract<63:56>(v5436)
  t304 = extract<55:48>(v5436)
  t305 = extract<47:40>(v5436)
  t306 = extract<39:32>(v5436)
  t307 = extract<31:24>(v5436)
  t308 = extract<23:16>(v5436)
  t309 = extract<15:8>(v5436)
  t310 = extract<31:0>(v5451)
  t311 = extract<63:56>(v5861)
  t312 = extract<55:48>(v5861)
  t313 = extract<47:40>(v5861)
  t314 = extract<39:32>(v5861)
  t315 = extract<31:24>(v5861)
  t316 = extract<23:16>(v5861)
  t317 = extract<15:8>(v5861)
  t318 = extract<63:56>(v5925)
  t319 = extract<55:48>(v5925)
  t320 = extract<47:40>(v5925)
  t321 = extract<39:32>(v5925)
  t322 = extract<63:56>(v5869)
  t323 = extract<55:48>(v5869)
  t324 = extract<47:40>(v5869)
  t325 = extract<39:32>(v5869)
  t326 = extract<31:24>(v5869)
  t327 = extract<23:16>(v5869)
  t328 = extract<15:8>(v5869)
  t329 = extract<63:56>(v5961)
  t330 = extract<55:48>(v5961)
  t331 = extract<47:40>(v5961)
  t332 = extract<39:32>(v5961)
  t333 = extract<31:24>(v5961)
  t334 = extract<23:16>(v5961)
  t335 = extract<15:8>(v5961)
  t336 = extract<63:56>(v6009)
  t337 = extract<55:48>(v6009)
  t338 = extract<47:40>(v6009)
  t339 = extract<39:32>(v6009)
  t340 = extract<31:24>(v6009)
  t341 = extract<23:16>(v6009)
  t342 = extract<15:8>(v6009)
  t343 = extract<63:56>(v6159)
  t344 = extract<55:48>(v6159)
  t345 = extract<47:40>(v6159)
  t346 = extract<39:32>(v6159)
  t347 = extract<31:24>(v6159)
  t348 = extract<23:16>(v6159)
  t349 = extract<15:8>(v6159)
  t350 = extract<63:56>(v6302)
  t351 = extract<55:48>(v6302)
  t352 = extract<47:40>(v6302)
  t353 = extract<39:32>(v6302)
  t354 = extract<31:24>(v6302)
  t355 = extract<23:16>(v6302)
  t356 = extract<15:8>(v6302)
  t357 = extract<63:56>(v6335)
  t358 = extract<55:48>(v6335)
  t359 = extract<47:40>(v6335)
  t360 = extract<39:32>(v6335)
  t361 = extract<31:24>(v6335)
  t362 = extract<23:16>(v6335)
  t363 = extract<15:8>(v6335)
  t364 = (v5144 | 0x1)
  t365 = (v6354 | 0x1)
  t366 = (0x37 & v6369)
  t367 = (v6379 & 0x1)
  t368 = extract<63:56>(v6420)
  t369 = extract<55:48>(v6420)
  t370 = extract<47:40>(v6420)
  t371 = extract<39:32>(v6420)
  t372 = extract<31:24>(v6420)
  t373 = extract<23:16>(v6420)
  t374 = extract<15:8>(v6420)
  t375 = extract<63:56>(v6455)
  t376 = extract<55:48>(v6455)
  t377 = extract<47:40>(v6455)
  t378 = extract<39:32>(v6455)
  t379 = extract<31:24>(v6455)
  t380 = extract<23:16>(v6455)
  t381 = extract<15:8>(v6455)
  t382 = extract<63:56>(v6490)
  t383 = extract<55:48>(v6490)
  t384 = extract<47:40>(v6490)
  t385 = extract<39:32>(v6490)
  t386 = extract<31:24>(v6490)
  t387 = extract<23:16>(v6490)
  t388 = extract<15:8>(v6490)
  t389 = extract<63:56>(v6825)
  t390 = extract<55:48>(v6825)
  t391 = extract<47:40>(v6825)
  t392 = extract<39:32>(v6825)
  t393 = extract<31:24>(v6825)
  t394 = extract<23:16>(v6825)
  t395 = extract<15:8>(v6825)
  t396 = extract<63:56>(v6783)
  t397 = extract<55:48>(v6783)
  t398 = extract<47:40>(v6783)
  t399 = extract<39:32>(v6783)
  t400 = extract<31:24>(v6783)
  t401 = extract<23:16>(v6783)
  t402 = extract<15:8>(v6783)
  t403 = extract<63:56>(v6817)
  t404 = extract<55:48>(v6817)
  t405 = extract<47:40>(v6817)
  t406 = extract<39:32>(v6817)
  t407 = extract<31:24>(v6817)
  t408 = extract<23:16>(v6817)
  t409 = extract<15:8>(v6817)
  t410 = (v6975 & v6960)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f6b575: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c0c943: mov rbp, rsp
    rbp = v2770;

    // 0x180c0c94d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c0c958: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c0c964: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180c0c96c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x180c0c979: lea rdx, [rsi + rax]
    rdx = t1;

    // 0x180c0c97d: shr rsi, 0x22
    rsi = t2;

    // 0x180c0c98b: and rdx, r9
    rdx = t3;

    // 0x180c0c991: adc esi, 0
    rsi = t4;

    // 0x180c0c994: shl rsi, 0x22
    rsi = t5;

    // 0x180c0c998: or rsi, rdx
    rsi = t6;

    // 0x180c0c9bd: seta dl
    rdx = t7;

    // 0x180c0c9c3: mov rax, qword ptr [r12 + 0x10]
    rax = v2109;

    // 0x180c0ca0e: sub rax, rsi
    rax = t8;

    // 0x180c0ca15: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c0ca21: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c0ca2d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180c0ca39: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180c0ca45: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180c0ca54: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180c0ca5c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180c0ca73: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c0ca82: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c0ca91: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c0ca9d: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c0cab0: mov rax, r10
    rax = v3077;

    // 0x180c0cab3: mov rsi, r9
    rsi = v2833;

    // 0x180c0cabd: mov r9, r10
    r9 = v3077;

    // 0x180c0cae0: mov r14, rdi
    r14 = v3135;

    // 0x180c0cae6: mov r15, rdi
    r15 = v3135;

    // 0x180c0cae9: lea r11, [rdi + r8]
    r11 = v3092;

    // 0x180c0caed: mov r13, rdi
    r13 = v3135;

    // 0x180c0caf4: mov rbx, r8
    rbx = v3092;

    // 0x180c0cb08: mov r12, qword ptr [rbp - 0x30]
    r12 = v2985;

    // 0x180c0cb14: mov rdi, rsi
    rdi = v3150;

    // 0x180c0cb1a: add r14, r14
    r14 = v3233;

    // 0x180c0cb1d: mov rdx, r11
    rdx = v3242;

    // 0x180c0cb2a: lea rax, [r11 + rcx]
    rax = t9;

    // 0x180c0cb2e: sub rax, r14
    rax = v3333;

    // 0x180c0cb31: shr rcx, 0x22
    rcx = t10;

    // 0x180c0cb46: sub r11, r14
    r11 = v3242;

    // 0x180c0cb49: add ebx, ecx
    rbx = t11;

    // 0x180c0cb4b: add ebx, r13d
    rbx = t11;

    // 0x180c0cb51: and rax, rdi
    rax = t12;

    // 0x180c0cb57: adc ebx, esi
    rbx = t13;

    // 0x180c0cb5c: sbb ebx, r8d
    rbx = t13;

    // 0x180c0cb5f: shl rbx, 0x22
    rbx = t14;

    // 0x180c0cb63: or rbx, rax
    rbx = t15;

    // 0x180c0cb8f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2820;

    // 0x180c0cbae: mov r11, r13
    r11 = v3551;

    // 0x180c0cbbf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3152;

    // 0x180c0cbd7: mov rax, r13
    rax = v3551;

    // 0x180c0cbe1: mov r15, r12
    r15 = v3279;

    // 0x180c0cc01: mov rax, r13
    rax = v3551;

    // 0x180c0cc0f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3025;

    // 0x180c0cc16: mov rax, rsi
    rax = v3729;

    // 0x180c0cc26: mov r12, rsi
    r12 = v3729;

    // 0x180c0cc3b: or r8, rcx
    r8 = v3742;

    // 0x180c0cc45: mov rcx, r13
    rcx = v3551;

    // 0x180c0cc6d: or rax, rcx
    rax = v3828;

    // 0x180c0cc70: mov r8, rax
    r8 = v3860;

    // 0x180c0cc86: mov rsi, r13
    rsi = v3551;

    // 0x180c0cca2: or r12, rcx
    r12 = v3884;

    // 0x180c0cca5: mov rax, r13
    rax = v3551;

    // 0x180c0ccc0: mov r13, qword ptr [rbp - 0x78]
    r13 = v3120;

    // 0x180c0ccc4: mov r10, r13
    r10 = v3973;

    // 0x180c0ccc7: xor r10, rax
    r10 = v3971;

    // 0x180c0ccce: mov rcx, r10
    rcx = v3984;

    // 0x180c0ccd5: mov r9, r10
    r9 = v3984;

    // 0x180c0cce9: mov r8, r13
    r8 = v3973;

    // 0x180c0ccec: xor r8, rsi
    r8 = v4013;

    // 0x180c0ccf3: mov rcx, r8
    rcx = v4024;

    // 0x180c0ccfa: mov r15, r8
    r15 = v4024;

    // 0x180c0cd2c: mov rsi, r13
    rsi = v3973;

    // 0x180c0cd2f: xor rsi, rax
    rsi = v4092;

    // 0x180c0cd36: mov rcx, rsi
    rcx = v4103;

    // 0x180c0cd3d: mov r8, rsi
    r8 = v4103;

    // 0x180c0cd68: mov r8, r13
    r8 = v3973;

    // 0x180c0cd6b: xor r8, rsi
    r8 = v4159;

    // 0x180c0cd72: mov rcx, r8
    rcx = v4170;

    // 0x180c0cd79: mov r10, r8
    r10 = v4170;

    // 0x180c0cdae: mov rsi, r13
    rsi = v3973;

    // 0x180c0cdb1: xor rsi, rax
    rsi = v4242;

    // 0x180c0cdb8: mov rcx, rsi
    rcx = v4253;

    // 0x180c0cdbf: mov r8, rsi
    r8 = v4253;

    // 0x180c0cdc9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3213;

    // 0x180c0cdcd: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3281;

    // 0x180c0ce1c: mov r15, qword ptr [rbp - 0x28]
    r15 = v2914;

    // 0x180c0ce20: mov rdi, r15
    rdi = v4372;

    // 0x180c0ce2a: mov rcx, rdi
    rcx = v4383;

    // 0x180c0ce31: mov r8, rdi
    r8 = v4383;

    // 0x180c0ce48: mov r10, r15
    r10 = v4372;

    // 0x180c0ce52: mov rcx, r10
    rcx = v4430;

    // 0x180c0ce59: mov rdi, r10
    rdi = v4430;

    // 0x180c0ce7b: mov r9, r15
    r9 = v4372;

    // 0x180c0ce85: mov rcx, r9
    rcx = v4492;

    // 0x180c0ce8c: mov r10, r9
    r10 = v4492;

    // 0x180c0cec7: mov r8, r15
    r8 = v4372;

    // 0x180c0ced1: mov rcx, r8
    rcx = v4575;

    // 0x180c0ced8: mov r10, r8
    r10 = v4575;

    // 0x180c0cefb: mov r10, rdx
    r10 = v3521;

    // 0x180c0cf0e: sub r8, r14
    r8 = v4653;

    // 0x180c0cf11: imul r8, rcx
    r8 = v4655;

    // 0x180c0cf1d: mov r9, rcx
    r9 = v4681;

    // 0x180c0cf31: mov rcx, r15
    rcx = v4694;

    // 0x180c0cf38: mov rbx, r15
    rbx = v4694;

    // 0x180c0cf42: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3501;

    // 0x180c0cf49: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3532;

    // 0x180c0cf66: add r8, r14
    r8 = v4663;

    // 0x180c0cf69: mov rax, rbx
    rax = v4767;

    // 0x180c0cf80: add r14, r8
    r14 = v4785;

    // 0x180c0cf8d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3051;

    // 0x180c0cf91: mov rsi, r9
    rsi = v4827;

    // 0x180c0cf94: xor rsi, rdx
    rsi = t16;

    // 0x180c0cf97: imul rsi, rdx
    rsi = t17;

    // 0x180c0cf9b: mov rcx, rsi
    rcx = v4838;

    // 0x180c0cf9e: shr rcx, 0x3c
    rcx = t18;

    // 0x180c0cfa2: mov rax, rsi
    rax = v4838;

    // 0x180c0cfa5: shr rax, 0x20
    rax = t19;

    // 0x180c0cfa9: shr rax, cl
    rax = t20;

    // 0x180c0cfb6: mov r8, r9
    r8 = v4827;

    // 0x180c0cfb9: mov r11, r9
    r11 = v4827;

    // 0x180c0cfbc: xor r8, rdi
    r8 = t21;

    // 0x180c0cfbf: imul r8, rdi
    r8 = t22;

    // 0x180c0cfc3: mov rcx, r8
    rcx = v4880;

    // 0x180c0cfc6: shr rcx, 0x3c
    rcx = t23;

    // 0x180c0cfca: mov r9, r8
    r9 = v4880;

    // 0x180c0cfcd: shr r9, 0x20
    r9 = t24;

    // 0x180c0cfd1: shr r9, cl
    r9 = t25;

    // 0x180c0cfd4: xor rax, rsi
    rax = t26;

    // 0x180c0cfd7: imul rax, rdx
    rax = t27;

    // 0x180c0cfdb: xor r9, r8
    r9 = t28;

    // 0x180c0cfde: imul r9, rdi
    r9 = t29;

    // 0x180c0cfe2: xor r9, rax
    r9 = t30;

    // 0x180c0cfef: xor rdx, r9
    rdx = t31;

    // 0x180c0cffc: mov rdi, r11
    rdi = v4871;

    // 0x180c0cfff: xor rdi, rsi
    rdi = t32;

    // 0x180c0d002: imul rdi, rsi
    rdi = t33;

    // 0x180c0d006: mov rcx, rdi
    rcx = v4958;

    // 0x180c0d009: shr rcx, 0x3c
    rcx = t34;

    // 0x180c0d00d: mov r8, rdi
    r8 = v4958;

    // 0x180c0d010: shr r8, 0x20
    r8 = t35;

    // 0x180c0d014: shr r8, cl
    r8 = t36;

    // 0x180c0d017: xor r8, rdi
    r8 = t37;

    // 0x180c0d01a: imul r8, rsi
    r8 = t38;

    // 0x180c0d01e: xor r8, rax
    r8 = t39;

    // 0x180c0d02b: xor rsi, r8
    rsi = t40;

    // 0x180c0d038: mov r8, r11
    r8 = v4871;

    // 0x180c0d03b: xor r8, rdi
    r8 = t41;

    // 0x180c0d03e: imul r8, rdi
    r8 = t42;

    // 0x180c0d042: mov rcx, r8
    rcx = v5025;

    // 0x180c0d045: shr rcx, 0x3c
    rcx = t43;

    // 0x180c0d049: mov r9, r8
    r9 = v5025;

    // 0x180c0d04c: shr r9, 0x20
    r9 = t44;

    // 0x180c0d050: shr r9, cl
    r9 = t45;

    // 0x180c0d053: or rsi, rdx
    rsi = t46;

    // 0x180c0d056: xor r9, r8
    r9 = t47;

    // 0x180c0d059: imul r9, rdi
    r9 = t48;

    // 0x180c0d05d: xor r9, rax
    r9 = t49;

    // 0x180c0d06a: xor rcx, r9
    rcx = t50;

    // 0x180c0d08d: imul r15, rdi
    r15 = v5108;

    // 0x180c0d091: or rcx, rsi
    rcx = t51;

    // 0x180c0d099: sete cl
    rcx = t52;

    // 0x180c0d09c: and ecx, edx
    rcx = t53;

    // 0x180c0d09e: mov r9, rcx
    r9 = v5145;

    // 0x180c0d0b2: mov rsi, r11
    rsi = v4871;

    // 0x180c0d0b5: xor rsi, rdx
    rsi = t54;

    // 0x180c0d0b8: imul rsi, rdx
    rsi = t55;

    // 0x180c0d0bc: mov rcx, rsi
    rcx = v5176;

    // 0x180c0d0bf: shr rcx, 0x3c
    rcx = t56;

    // 0x180c0d0c3: mov rdi, rsi
    rdi = v5176;

    // 0x180c0d0c6: shr rdi, 0x20
    rdi = t57;

    // 0x180c0d0ca: shr rdi, cl
    rdi = t58;

    // 0x180c0d0cd: xor rdi, rsi
    rdi = t59;

    // 0x180c0d0d0: imul rdi, rdx
    rdi = t60;

    // 0x180c0d0d4: xor rdi, rax
    rdi = t61;

    // 0x180c0d0d7: sub rdi, r14
    rdi = t62;

    // 0x180c0d0da: sub rdi, r15
    rdi = t63;

    // 0x180c0d0e7: add r11, rdi
    r11 = t64;

    // 0x180c0d0f4: mov rsi, r13
    rsi = v3973;

    // 0x180c0d0f7: xor rsi, rdx
    rsi = v5249;

    // 0x180c0d0fe: mov rcx, rsi
    rcx = v5260;

    // 0x180c0d105: mov rax, rsi
    rax = v5260;

    // 0x180c0d11c: mov r8, r13
    r8 = v3973;

    // 0x180c0d11f: xor r8, rdi
    r8 = v5296;

    // 0x180c0d126: mov rcx, r8
    rcx = v5307;

    // 0x180c0d12d: mov rsi, r8
    rsi = v5307;

    // 0x180c0d14f: mov rdi, r13
    rdi = v3973;

    // 0x180c0d152: xor rdi, rdx
    rdi = v5358;

    // 0x180c0d159: mov rcx, rdi
    rcx = v5369;

    // 0x180c0d160: mov r8, rdi
    r8 = v5369;

    // 0x180c0d18e: mov rsi, r11
    rsi = v5241;

    // 0x180c0d191: imul rsi, r9
    rsi = t65;

    // 0x180c0d19c: mov r11b, byte ptr [rbp - 0x60]
    r11 = t66;

    // 0x180c0d1a0: mov ebx, r11d
    rbx = t67;

    // 0x180c0d1a3: and bl, r10b
    rbx = t68;

    // 0x180c0d1a6: lea r9, [r15 + rsi]
    r9 = t69;

    // 0x180c0d1aa: add r9, r14
    r9 = t70;

    // 0x180c0d1b7: sub r8, r9
    r8 = t71;

    // 0x180c0d1ba: add r8, 0x4aa4c
    r8 = t72;

    // 0x180c0d1d3: sete sil
    rsi = t73;

    // 0x180c0d1e1: mov rdi, r13
    rdi = v3973;

    // 0x180c0d1e4: xor rdi, rdx
    rdi = v5517;

    // 0x180c0d1eb: mov rcx, rdi
    rcx = v5528;

    // 0x180c0d1f2: mov rbx, rdi
    rbx = v5528;

    // 0x180c0d203: and sil, r11b
    rsi = t73;

    // 0x180c0d216: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3603;

    // 0x180c0d21a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3631;

    // 0x180c0d226: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3686;

    // 0x180c0d22a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3714;

    // 0x180c0d236: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3783;

    // 0x180c0d23d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3811;

    // 0x180c0d248: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3860;

    // 0x180c0d24f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3901;

    // 0x180c0d25e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3956;

    // 0x180c0d278: mov r11, rdi
    r11 = v5659;

    // 0x180c0d285: xor r13, rdi
    r13 = v5668;

    // 0x180c0d28c: mov rcx, r13
    rcx = v5677;

    // 0x180c0d293: mov rsi, r13
    rsi = v5677;

    // 0x180c0d2b1: mov rax, qword ptr [rbp - 0x18]
    rax = v2820;

    // 0x180c0d2bc: mov r12, qword ptr [rbp - 0x98]
    r12 = v2792;

    // 0x180c0d2c3: mov rcx, r12
    rcx = v5746;

    // 0x180c0d2e3: sub rsi, qword ptr [rbp - 0xb0]
    rsi = t74;

    // 0x180c0d2ea: sub rsi, r8
    rsi = v5803;

    // 0x180c0d2f7: add r14, rsi
    r14 = t75;

    // 0x180c0d2fa: add r9, r12
    r9 = t76;

    // 0x180c0d2fd: add r9, r8
    r9 = v5829;

    // 0x180c0d30a: add rcx, r9
    rcx = t77;

    // 0x180c0d30d: mov rdi, r11
    rdi = v5666;

    // 0x180c0d314: add rcx, r14
    rcx = v5847;

    // 0x180c0d317: mov r12, rcx
    r12 = v5861;

    // 0x180c0d32f: or r8, qword ptr [rbp - 0x100]
    r8 = v2965;

    // 0x180c0d336: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2805;

    // 0x180c0d33d: mov rax, qword ptr [rbp - 0x50]
    rax = v5613;

    // 0x180c0d341: sub rcx, rax
    rcx = v5909;

    // 0x180c0d344: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5145;

    // 0x180c0d34b: mov rsi, r11
    rsi = v5921;

    // 0x180c0d34e: or rsi, r10
    rsi = v5923;

    // 0x180c0d355: or r8, rdi
    r8 = v5855;

    // 0x180c0d358: or r8, rsi
    r8 = v5925;

    // 0x180c0d35b: imul rcx, r8
    rcx = t78;

    // 0x180c0d35f: add rcx, rax
    rcx = v5957;

    // 0x180c0d362: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2673;

    // 0x180c0d370: mov rax, qword ptr [rbp - 0x108]
    rax = v3012;

    // 0x180c0d377: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3094;

    // 0x180c0d37e: sub rax, rsi
    rax = t79;

    // 0x180c0d381: imul rax, r8
    rax = t80;

    // 0x180c0d385: add rax, rsi
    rax = t81;

    // 0x180c0d38c: mov r15, qword ptr [rbp - 0x110]
    r15 = v3064;

    // 0x180c0d393: mov r14, qword ptr [rbp - 0x118]
    r14 = v3038;

    // 0x180c0d39a: sub r14, r15
    r14 = t82;

    // 0x180c0d39d: mov r13, qword ptr [rbp - 0x30]
    r13 = v4635;

    // 0x180c0d3a1: or r13, qword ptr [rbp - 0x28]
    r13 = v6040;

    // 0x180c0d3a5: mov r12, r13
    r12 = v6042;

    // 0x180c0d3a8: imul r12, r14
    r12 = v6032;

    // 0x180c0d3ac: sub rdx, r15
    rdx = t83;

    // 0x180c0d3af: sub rdx, r12
    rdx = t84;

    // 0x180c0d3b2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5116;

    // 0x180c0d3b6: imul rdx, rcx
    rdx = v6063;

    // 0x180c0d3ba: add rdx, r12
    rdx = t85;

    // 0x180c0d3bd: sub r14, rdx
    r14 = t86;

    // 0x180c0d3c0: mov rax, r14
    rax = v6085;

    // 0x180c0d3c3: imul rax, r11
    rax = t87;

    // 0x180c0d3c7: lea r12, [rdx + r15]
    r12 = t88;

    // 0x180c0d3cb: add r12, rax
    r12 = t89;

    // 0x180c0d3ce: add rdx, rax
    rdx = t90;

    // 0x180c0d3d1: sub r14, rax
    r14 = t91;

    // 0x180c0d3d4: neg rdx
    rdx = t92;

    // 0x180c0d3d7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5491;

    // 0x180c0d3e2: add r12, rdx
    r12 = v6101;

    // 0x180c0d3e5: sub r14, rdx
    r14 = v6117;

    // 0x180c0d3ec: add r14, r12
    r14 = v6139;

    // 0x180c0d3f3: mov r14, qword ptr [rbp - 0x80]
    r14 = v3051;

    // 0x180c0d3f7: mov r12, qword ptr [rbp - 0x120]
    r12 = v3079;

    // 0x180c0d3fe: sub r14, r12
    r14 = t93;

    // 0x180c0d401: mov rdx, r13
    rdx = v6042;

    // 0x180c0d404: imul rdx, r14
    rdx = v6182;

    // 0x180c0d408: sub rbx, r12
    rbx = t94;

    // 0x180c0d40b: sub rbx, rdx
    rbx = t95;

    // 0x180c0d40e: imul rbx, rcx
    rbx = v6204;

    // 0x180c0d412: add rbx, rdx
    rbx = t96;

    // 0x180c0d415: add r12, rbx
    r12 = t97;

    // 0x180c0d418: sub r14, rbx
    r14 = t98;

    // 0x180c0d41b: mov rdx, r14
    rdx = v6232;

    // 0x180c0d41e: imul rdx, r11
    rdx = t99;

    // 0x180c0d422: add rbx, rdx
    rbx = t100;

    // 0x180c0d425: neg rbx
    rbx = t101;

    // 0x180c0d42c: add r12, rdx
    r12 = t102;

    // 0x180c0d42f: sub r14, rdx
    r14 = t103;

    // 0x180c0d432: add r12, rbx
    r12 = v6266;

    // 0x180c0d435: sub r14, rbx
    r14 = v6274;

    // 0x180c0d43c: add r14, r12
    r14 = v6282;

    // 0x180c0d446: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5636;

    // 0x180c0d44a: sub r15, rcx
    r15 = v6028;

    // 0x180c0d44d: imul r15, r8
    r15 = t104;

    // 0x180c0d451: add r15, rcx
    r15 = v6331;

    // 0x180c0d45b: or r11d, dword ptr [rbp - 0x6c]
    r11 = t105;

    // 0x180c0d463: or r11d, r13d
    r11 = t106;

    // 0x180c0d46a: and edx, r11d
    rdx = t107;

    // 0x180c0d46d: mov rax, qword ptr [rbp - 0x78]
    rax = v3120;

    // 0x180c0d474: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3107;

    // 0x180c0d47b: sub rbx, r9
    rbx = v6391;

    // 0x180c0d47e: and edx, 1
    rdx = t108;

    // 0x180c0d481: or edx, edi
    rdx = t108;

    // 0x180c0d483: imul rdx, rbx
    rdx = t109;

    // 0x180c0d487: add rdx, r9
    rdx = v6416;

    // 0x180c0d491: mov rdx, rax
    rdx = v6387;

    // 0x180c0d494: mov rax, qword ptr [rbp - 0x88]
    rax = v3501;

    // 0x180c0d49e: imul rdx, r8
    rdx = t110;

    // 0x180c0d4a2: add rdx, rax
    rdx = t111;

    // 0x180c0d4ac: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3133;

    // 0x180c0d4b3: mov rax, qword ptr [rbp - 0x60]
    rax = v5596;

    // 0x180c0d4b7: sub rdx, rax
    rdx = v6474;

    // 0x180c0d4ba: imul rdx, r8
    rdx = t112;

    // 0x180c0d4be: add rdx, rax
    rdx = v6486;

    // 0x180c0d4d6: mov rax, qword ptr [rbp - 0x38]
    rax = v5768;

    // 0x180c0d4de: mov rbx, rdi
    rbx = v5855;

    // 0x180c0d4e1: add rdx, rax
    rdx = v6511;

    // 0x180c0d4fe: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2792;

    // 0x180c0d505: mov r9, qword ptr [rbp - 0x90]
    r9 = v3025;

    // 0x180c0d51c: add rdx, rax
    rdx = v6574;

    // 0x180c0d526: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4329;

    // 0x180c0d52a: mov rax, rsi
    rax = v6601;

    // 0x180c0d545: add rdx, rsi
    rdx = v6611;

    // 0x180c0d548: imul rdx, r13
    rdx = v6613;

    // 0x180c0d55c: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6635;

    // 0x180c0d575: imul r8, qword ptr [rbp - 0x18]
    r8 = t113;

    // 0x180c0d57a: sub rsi, r8
    rsi = t114;

    // 0x180c0d57d: mov r11, rsi
    r11 = v6673;

    // 0x180c0d58a: add rsi, r11
    rsi = t115;

    // 0x180c0d591: add rax, r9
    rax = v6562;

    // 0x180c0d59a: add rax, r8
    rax = t116;

    // 0x180c0d59d: add rax, rsi
    rax = v6721;

    // 0x180c0d5aa: add rdx, rax
    rdx = t117;

    // 0x180c0d5ad: add rdx, qword ptr [rbp - 0x48]
    rdx = t118;

    // 0x180c0d5b1: mov r12, r10
    r12 = v5969;

    // 0x180c0d5bb: pop rbp
    rbp = v2057;

    // 0x1803ba2bb: mov rsp, r12
    rsp = v6755;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5961;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6009;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6159;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6302;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6335;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    r13 = v6420;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6455;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6490;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6799;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6797;

    // 0x18000fb89: mov rdx, r8
    rdx = v6789;

    // 0x18000fb8c: imul rdx, rax
    rdx = t119;

    // 0x18000fb90: mov r10, rdx
    r10 = v6905;

    // 0x18000fb93: shr r10, 0x20
    r10 = t120;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6905;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t121;

    // 0x18000fb9e: shr r10, cl
    r10 = t122;

    // 0x18000fba1: xor r10, rdx
    r10 = t123;

    // 0x18000fba4: imul r10, rax
    r10 = t124;

    // 0x18000fba8: xor r10, r8
    r10 = t125;

    // 0x18000fbb5: imul rax, r10
    rax = t126;

    // 0x18000fbc3: xor rcx, rax
    rcx = t127;

    // 0x18000fbd0: imul rax, r10
    rax = t128;

    // 0x18000fbde: xor r8, rax
    r8 = t129;

    // 0x18000fbeb: imul rax, r10
    rax = t130;

    // 0x18000fbf9: xor rsi, rax
    rsi = t131;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6960;

    // 0x18000fc04: mov rax, r10
    rax = v6997;

    // 0x18000fc07: mul r9
    rax = t132;
    rdx = t133;

    // 0x18000fc0a: div r11
    rax = t134;
    rdx = t135;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee7f = t143;
    *(uint8_t*)0x7fff001fee7e = t144;
    *(uint8_t*)0x7fff001fee7d = t145;
    *(uint8_t*)0x7fff001fee7c = t146;
    *(uint8_t*)0x7fff001fee7b = t147;
    *(uint8_t*)0x7fff001fee7a = t148;
    *(uint8_t*)0x7fff001fee79 = t149;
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
    *(uint8_t*)0x7fff001fee27 = t150;
    *(uint8_t*)0x7fff001fee26 = t151;
    *(uint8_t*)0x7fff001fee25 = t152;
    *(uint8_t*)0x7fff001fee24 = t153;
    *(uint8_t*)0x7fff001fee23 = t154;
    *(uint8_t*)0x7fff001fee22 = t155;
    *(uint8_t*)0x7fff001fee21 = t156;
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
    *(uint8_t*)0x7fff001feebf = t157;
    *(uint8_t*)0x7fff001feebe = t158;
    *(uint8_t*)0x7fff001feebd = t159;
    *(uint8_t*)0x7fff001feebc = t160;
    *(uint8_t*)0x7fff001feebb = t161;
    *(uint8_t*)0x7fff001feeba = t162;
    *(uint8_t*)0x7fff001feeb9 = t163;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t164;
    *(uint8_t*)0x7fff001feec6 = t165;
    *(uint8_t*)0x7fff001feec5 = t166;
    *(uint8_t*)0x7fff001feec4 = t167;
    *(uint8_t*)0x7fff001feec3 = t168;
    *(uint8_t*)0x7fff001feec2 = t169;
    *(uint8_t*)0x7fff001feec1 = t170;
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
    *(uint8_t*)0x7fff001feee7 = t171;
    *(uint8_t*)0x7fff001feee6 = t172;
    *(uint8_t*)0x7fff001feee5 = t173;
    *(uint8_t*)0x7fff001feee4 = t174;
    *(uint8_t*)0x7fff001feee3 = t175;
    *(uint8_t*)0x7fff001feee2 = t176;
    *(uint8_t*)0x7fff001feee1 = t177;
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
    *(uint8_t*)0x7fff001feeff = t178;
    *(uint8_t*)0x7fff001feefe = t179;
    *(uint8_t*)0x7fff001feefd = t180;
    *(uint8_t*)0x7fff001feefc = t181;
    *(uint8_t*)0x7fff001feefb = t182;
    *(uint8_t*)0x7fff001feefa = t183;
    *(uint8_t*)0x7fff001feef9 = t184;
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
    *(uint8_t*)0x7fff001fef0f = t185;
    *(uint8_t*)0x7fff001fef0e = t186;
    *(uint8_t*)0x7fff001fef0d = t187;
    *(uint8_t*)0x7fff001fef0c = t188;
    *(uint8_t*)0x7fff001fef0b = t189;
    *(uint8_t*)0x7fff001fef0a = t190;
    *(uint8_t*)0x7fff001fef09 = t191;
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
    *(uint8_t*)0x7fff001fef37 = t192;
    *(uint8_t*)0x7fff001fef36 = t193;
    *(uint8_t*)0x7fff001fef35 = t194;
    *(uint8_t*)0x7fff001fef34 = t195;
    *(uint8_t*)0x7fff001fef33 = t196;
    *(uint8_t*)0x7fff001fef32 = t197;
    *(uint8_t*)0x7fff001fef31 = t198;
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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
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
    *(uint8_t*)0x7fff001fef7f = t206;
    *(uint8_t*)0x7fff001fef7e = t207;
    *(uint8_t*)0x7fff001fef7d = t208;
    *(uint8_t*)0x7fff001fef7c = t209;
    *(uint8_t*)0x7fff001fef7b = t210;
    *(uint8_t*)0x7fff001fef7a = t211;
    *(uint8_t*)0x7fff001fef79 = t212;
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
    *(uint8_t*)0x7fff001fefbf = t213;
    *(uint8_t*)0x7fff001fefbe = t214;
    *(uint8_t*)0x7fff001fefbd = t215;
    *(uint8_t*)0x7fff001fefbc = t216;
    *(uint8_t*)0x7fff001fefbb = t217;
    *(uint8_t*)0x7fff001fefba = t218;
    *(uint8_t*)0x7fff001fefb9 = t219;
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

    // 0x1803c0da0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f6b586: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f6b597: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c0c942: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c0c951: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xd4;
    *(uint8_t*)0x7fff001fed9e = 0x1a;
    *(uint8_t*)0x7fff001fed9d = 0xc8;
    *(uint8_t*)0x7fff001fed9c = 0x63;
    *(uint8_t*)0x7fff001fed9b = 0xbe;
    *(uint8_t*)0x7fff001fed9a = 0x84;
    *(uint8_t*)0x7fff001fed99 = 0xd3;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x180c0c95d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t220;
    *(uint8_t*)0x7fff001fed06 = t221;
    *(uint8_t*)0x7fff001fed05 = t222;
    *(uint8_t*)0x7fff001fed04 = t223;
    *(uint8_t*)0x7fff001fed03 = t224;
    *(uint8_t*)0x7fff001fed02 = t225;
    *(uint8_t*)0x7fff001fed01 = t226;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x180c0c98e: cmp rdx, rax
    *(bytes<0>*)<sym> = t227;

    // 0x180c0c991: adc esi, 0
    *(bytes<0>*)<sym> = t228;

    // 0x180c0c9a5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x180c0c9a9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe2b9c16c065358c7;

    // 0x180c0c9ac: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180c0c9ba: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe2b9c16c065358c8;

    // 0x180c0c9c8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2914;

    // 0x180c0c9d8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x238c9a271f69ae6;

    // 0x180c0c9df: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x180c0c9ec: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x238c9a271f69ae5;

    // 0x180c0c9f7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2965;

    // 0x180c0ca03: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2985;

    // 0x180c0ca1a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t229;
    *(uint8_t*)0x7fff001fed2e = t230;
    *(uint8_t*)0x7fff001fed2d = t231;
    *(uint8_t*)0x7fff001fed2c = t232;
    *(uint8_t*)0x7fff001fed2b = t233;
    *(uint8_t*)0x7fff001fed2a = t234;
    *(uint8_t*)0x7fff001fed29 = t235;
    *(uint64_t*)0x7fff001fed28 = v3012;

    // 0x180c0ca26: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v3025;

    // 0x180c0ca32: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t236;
    *(uint8_t*)0x7fff001fed1e = t237;
    *(uint8_t*)0x7fff001fed1d = t238;
    *(uint8_t*)0x7fff001fed1c = t239;
    *(uint8_t*)0x7fff001fed1b = t240;
    *(uint8_t*)0x7fff001fed1a = t241;
    *(uint8_t*)0x7fff001fed19 = t242;
    *(uint64_t*)0x7fff001fed18 = v3038;

    // 0x180c0ca41: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t243;
    *(uint8_t*)0x7fff001fedb6 = t244;
    *(uint8_t*)0x7fff001fedb5 = t245;
    *(uint8_t*)0x7fff001fedb4 = t246;
    *(uint8_t*)0x7fff001fedb3 = t247;
    *(uint8_t*)0x7fff001fedb2 = t248;
    *(uint8_t*)0x7fff001fedb1 = t249;
    *(uint64_t*)0x7fff001fedb0 = v3051;

    // 0x180c0ca4d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t250;
    *(uint8_t*)0x7fff001fed26 = t251;
    *(uint8_t*)0x7fff001fed25 = t252;
    *(uint8_t*)0x7fff001fed24 = t253;
    *(uint8_t*)0x7fff001fed23 = t254;
    *(uint8_t*)0x7fff001fed22 = t255;
    *(uint8_t*)0x7fff001fed21 = t256;
    *(uint64_t*)0x7fff001fed20 = v3064;

    // 0x180c0ca64: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t257;
    *(uint8_t*)0x7fff001fed16 = t258;
    *(uint8_t*)0x7fff001fed15 = t259;
    *(uint8_t*)0x7fff001fed14 = t260;
    *(uint8_t*)0x7fff001fed13 = t261;
    *(uint8_t*)0x7fff001fed12 = t262;
    *(uint8_t*)0x7fff001fed11 = t263;
    *(uint64_t*)0x7fff001fed10 = v3079;

    // 0x180c0ca7b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t264;
    *(uint8_t*)0x7fff001fed46 = t265;
    *(uint8_t*)0x7fff001fed45 = t266;
    *(uint8_t*)0x7fff001fed44 = t267;
    *(uint8_t*)0x7fff001fed43 = t268;
    *(uint8_t*)0x7fff001fed42 = t269;
    *(uint8_t*)0x7fff001fed41 = t270;
    *(uint64_t*)0x7fff001fed40 = v3094;

    // 0x180c0ca8a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t271;
    *(uint8_t*)0x7fff001fed0e = t272;
    *(uint8_t*)0x7fff001fed0d = t273;
    *(uint8_t*)0x7fff001fed0c = t274;
    *(uint8_t*)0x7fff001fed0b = t275;
    *(uint8_t*)0x7fff001fed0a = t276;
    *(uint8_t*)0x7fff001fed09 = t277;
    *(uint64_t*)0x7fff001fed08 = v3107;

    // 0x180c0ca99: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3120;

    // 0x180c0caa9: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x180c0cab9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3152;

    // 0x180c0cacb: cmp rax, 0x38
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180c0cadc: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3213;

    // 0x180c0cb10: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3281;

    // 0x180c0cb23: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t278;
    *(uint8_t*)0x7fff001fed3e = t279;
    *(uint8_t*)0x7fff001fed3d = t280;
    *(uint8_t*)0x7fff001fed3c = t281;
    *(uint8_t*)0x7fff001fed3b = t282;
    *(uint8_t*)0x7fff001fed3a = t283;
    *(uint8_t*)0x7fff001fed39 = t284;
    *(uint64_t*)0x7fff001fed38 = v3133;

    // 0x180c0cb3f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x180c0cb49: add ebx, ecx
    *(bytes<0>*)<sym> = t285;

    // 0x180c0cb54: cmp rax, r11
    *(bytes<0>*)<sym> = t286;

    // 0x180c0cb57: adc ebx, esi
    *(bytes<0>*)<sym> = t287;

    // 0x180c0cb59: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c0cb6d: cmp rax, 0x30
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180c0cb7e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3501;

    // 0x180c0cba3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3532;

    // 0x180c0cbc3: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x48;

    // 0x180c0cbd3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3603;

    // 0x180c0cbe4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3631;

    // 0x180c0cbef: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x40;

    // 0x180c0cbfd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3686;

    // 0x180c0cc0b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3714;

    // 0x180c0cc2d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x32557f;

    // 0x180c0cc3e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x80;
    *(uint8_t*)0x7fff001fed52 = 0x32;
    *(uint8_t*)0x7fff001fed51 = 0xb;
    *(uint64_t*)0x7fff001fed50 = v3783;

    // 0x180c0cc4f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3811;

    // 0x180c0cc60: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x325587;

    // 0x180c0cc73: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0x32;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v3860;

    // 0x180c0cc90: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3901;

    // 0x180c0cc97: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x180c0ccaf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3956;

    // 0x180c0cdd1: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001ff03f = t288;
    *(uint8_t*)0x7fff001ff03e = t289;
    *(uint8_t*)0x7fff001ff03d = t290;
    *(uint8_t*)0x7fff001ff03c = t291;
    *(uint8_t*)0x7fff001ff03b = t292;
    *(uint8_t*)0x7fff001ff03a = t293;
    *(uint8_t*)0x7fff001ff039 = t294;
    *(uint64_t*)0x7fff001ff038 = v3460;

    // 0x180c0cde9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa13f68397dbb77ef;

    // 0x180c0cdf7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4329;

    // 0x180c0ce0b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x236caddfff629584;

    // 0x180c0cf00: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4635;

    // 0x180c0cf4d: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4725;

    // 0x180c0cf54: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4738;

    // 0x180c0cf62: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xf8;
    *(uint8_t*)0x7fff001fedf6 = 0x10;
    *(uint8_t*)0x7fff001fedf5 = 0x96;
    *(uint8_t*)0x7fff001fedf4 = 0x72;
    *(uint8_t*)0x7fff001fedf3 = 0x34;
    *(uint8_t*)0x7fff001fedf2 = 0x64;
    *(uint8_t*)0x7fff001fedf1 = 0x5e;
    *(uint64_t*)0x7fff001fedf0 = v4767;

    // 0x180c0d075: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x180c0d089: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5116;

    // 0x180c0d09c: and ecx, edx
    *(bytes<0>*)<sym> = t295;

    // 0x180c0d0a1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t296;
    *(uint8_t*)0x7fff001fed7e = t297;
    *(uint8_t*)0x7fff001fed7d = t298;
    *(uint8_t*)0x7fff001fed7c = t299;
    *(uint8_t*)0x7fff001fed7b = t300;
    *(uint8_t*)0x7fff001fed7a = t301;
    *(uint8_t*)0x7fff001fed79 = t302;
    *(uint64_t*)0x7fff001fed78 = v5145;

    // 0x180c0d195: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t303;
    *(uint8_t*)0x7fff001fed86 = t304;
    *(uint8_t*)0x7fff001fed85 = t305;
    *(uint8_t*)0x7fff001fed84 = t306;
    *(uint8_t*)0x7fff001fed83 = t307;
    *(uint8_t*)0x7fff001fed82 = t308;
    *(uint8_t*)0x7fff001fed81 = t309;
    *(uint64_t*)0x7fff001fed80 = v5436;

    // 0x180c0d1a0: mov ebx, r11d
    *(bytes<0>*)<sym> = t310;

    // 0x180c0d1c9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5491;

    // 0x180c0d213: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa1af17a61c30aabe;

    // 0x180c0d222: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5596;

    // 0x180c0d232: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5613;

    // 0x180c0d25a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5636;

    // 0x180c0d2b8: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x5f;
    *(uint8_t*)0x7fff001fee26 = 0x89;
    *(uint8_t*)0x7fff001fee25 = 0x6f;
    *(uint8_t*)0x7fff001fee24 = 0x17;
    *(uint8_t*)0x7fff001fee23 = 0x58;
    *(uint8_t*)0x7fff001fee22 = 0xee;
    *(uint8_t*)0x7fff001fee21 = 0xf8;
    *(uint64_t*)0x7fff001fee20 = v5728;

    // 0x180c0d2d9: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xf6;
    *(uint8_t*)0x7fff001fedfe = 0xaf;
    *(uint8_t*)0x7fff001fedfd = 0xe6;
    *(uint8_t*)0x7fff001fedfc = 0x10;
    *(uint8_t*)0x7fff001fedfb = 0x63;
    *(uint8_t*)0x7fff001fedfa = 0x7e;
    *(uint8_t*)0x7fff001fedf9 = 0x4e;
    *(uint64_t*)0x7fff001fedf8 = v5768;

    // 0x180c0d31a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t311;
    *(uint8_t*)0x7fff001fedee = t312;
    *(uint8_t*)0x7fff001feded = t313;
    *(uint8_t*)0x7fff001fedec = t314;
    *(uint8_t*)0x7fff001fedeb = t315;
    *(uint8_t*)0x7fff001fedea = t316;
    *(uint8_t*)0x7fff001fede9 = t317;
    *(uint64_t*)0x7fff001fede8 = v5861;

    // 0x180c0d351: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t318;
    *(uint8_t*)0x7fff001fee1e = t319;
    *(uint8_t*)0x7fff001fee1d = t320;
    *(uint8_t*)0x7fff001fee1c = t321;
    *(uint8_t*)0x7fff001fee1b = t300;
    *(uint8_t*)0x7fff001fee1a = t301;
    *(uint8_t*)0x7fff001fee19 = t302;
    *(uint64_t*)0x7fff001fee18 = v5925;

    // 0x180c0d369: mov qword ptr [r10], r12
    *(uint8_t*)0x7fff001fee47 = t322;
    *(uint8_t*)0x7fff001fee46 = t323;
    *(uint8_t*)0x7fff001fee45 = t324;
    *(uint8_t*)0x7fff001fee44 = t325;
    *(uint8_t*)0x7fff001fee43 = t326;
    *(uint8_t*)0x7fff001fee42 = t327;
    *(uint8_t*)0x7fff001fee41 = t328;
    *(uint64_t*)0x7fff001fee40 = v5869;

    // 0x180c0d36c: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
    *(uint64_t*)0x7fff001fee48 = v5961;

    // 0x180c0d388: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t336;
    *(uint8_t*)0x7fff001fee7e = t337;
    *(uint8_t*)0x7fff001fee7d = t338;
    *(uint8_t*)0x7fff001fee7c = t339;
    *(uint8_t*)0x7fff001fee7b = t340;
    *(uint8_t*)0x7fff001fee7a = t341;
    *(uint8_t*)0x7fff001fee79 = t342;
    *(uint64_t*)0x7fff001fee78 = v6009;

    // 0x180c0d3ef: mov qword ptr [r10 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t343;
    *(uint8_t*)0x7fff001feebe = t344;
    *(uint8_t*)0x7fff001feebd = t345;
    *(uint8_t*)0x7fff001feebc = t346;
    *(uint8_t*)0x7fff001feebb = t347;
    *(uint8_t*)0x7fff001feeba = t348;
    *(uint8_t*)0x7fff001feeb9 = t349;
    *(uint64_t*)0x7fff001feeb8 = v6159;

    // 0x180c0d43f: mov qword ptr [r10 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
    *(uint64_t*)0x7fff001feec0 = v6302;

    // 0x180c0d454: mov qword ptr [r10 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t357;
    *(uint8_t*)0x7fff001feefe = t358;
    *(uint8_t*)0x7fff001feefd = t359;
    *(uint8_t*)0x7fff001feefc = t360;
    *(uint8_t*)0x7fff001feefb = t361;
    *(uint8_t*)0x7fff001feefa = t362;
    *(uint8_t*)0x7fff001feef9 = t363;
    *(uint64_t*)0x7fff001feef8 = v6335;

    // 0x180c0d45b: or r11d, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t364;

    // 0x180c0d463: or r11d, r13d
    *(bytes<0>*)<sym> = t365;

    // 0x180c0d46a: and edx, r11d
    *(bytes<0>*)<sym> = t366;

    // 0x180c0d47e: and edx, 1
    *(bytes<0>*)<sym> = t367;

    // 0x180c0d48a: mov qword ptr [r10 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
    *(uint64_t*)0x7fff001fef78 = v6420;

    // 0x180c0d4a5: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
    *(uint64_t*)0x7fff001fefb0 = v6455;

    // 0x180c0d4c1: mov qword ptr [r10 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t382;
    *(uint8_t*)0x7fff001fefbe = t383;
    *(uint8_t*)0x7fff001fefbd = t384;
    *(uint8_t*)0x7fff001fefbc = t385;
    *(uint8_t*)0x7fff001fefbb = t386;
    *(uint8_t*)0x7fff001fefba = t387;
    *(uint8_t*)0x7fff001fefb9 = t388;
    *(uint64_t*)0x7fff001fefb8 = v6490;

    // 0x180c0d4e4: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe6;
    *(uint8_t*)0x7fff001fefde = 0x64;
    *(uint8_t*)0x7fff001fefdd = 0x99;
    *(uint8_t*)0x7fff001fefdc = 0x92;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0xd5;
    *(uint64_t*)0x7fff001fefd8 = v6527;

    // 0x180c0d51f: mov qword ptr [r10 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6582;

    // 0x1803ba2be: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x1803ba2c3;

    // 0x1803ba2cb: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x1803ba2d0;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t389;
    *(uint8_t*)0x7fff001feff6 = t390;
    *(uint8_t*)0x7fff001feff5 = t391;
    *(uint8_t*)0x7fff001feff4 = t392;
    *(uint8_t*)0x7fff001feff3 = t393;
    *(uint8_t*)0x7fff001feff2 = t394;
    *(uint8_t*)0x7fff001feff1 = t395;
    *(uint64_t*)0x7fff001feff0 = v6825;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t396;
    *(uint8_t*)0x7fff001fefee = t397;
    *(uint8_t*)0x7fff001fefed = t398;
    *(uint8_t*)0x7fff001fefec = t399;
    *(uint8_t*)0x7fff001fefeb = t400;
    *(uint8_t*)0x7fff001fefea = t401;
    *(uint8_t*)0x7fff001fefe9 = t402;
    *(uint64_t*)0x7fff001fefe8 = v6783;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t403;
    *(uint8_t*)0x7fff001fefe6 = t404;
    *(uint8_t*)0x7fff001fefe5 = t405;
    *(uint8_t*)0x7fff001fefe4 = t406;
    *(uint8_t*)0x7fff001fefe3 = t407;
    *(uint8_t*)0x7fff001fefe2 = t408;
    *(uint8_t*)0x7fff001fefe1 = t409;
    *(uint64_t*)0x7fff001fefe0 = v6817;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t410;
```
