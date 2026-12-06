# Devirtualized pseudocode — chain driver_1403bc4d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bc4d9` |
| seed | `0x53927f8b3f15b579` |
| insns_emulated | `4000` |
| expected_insns | `908` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17ac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 860 |
| raw mem_writes | 7279 |
| stmts after lifting | 8139 |
| constant-only writes before fold | 7387 |
| constant-only writes after fold  | 7387 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 6807 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff070
   rdx = 0x20019
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17ae
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x1)
    t2 = (v2930 ^ v2928)
    t3 = (v2932 * v2928)
    t4 = (v2943 >> 0x3c)
    t5 = (v2952 >> 0x20)
    t6 = (v2954 >> (zext<64>(extract<7:0>(v2945)) & 0x3f))
    t7 = (v2970 ^ v2968)
    t8 = (v2974 * v2968)
    t9 = (v2985 >> 0x3c)
   t10 = (v2994 >> 0x20)
   t11 = (v2996 >> (zext<64>(extract<7:0>(v2987)) & 0x3f))
   t12 = (v2961 ^ v2939)
   t13 = (v3010 * v2928)
   t14 = (v3003 ^ v2981)
   t15 = (v3021 * v2968)
   t16 = (v3028 ^ v3017)
   t17 = (v3039 ^ v3032)
   t18 = (v3050 ^ v3048)
   t19 = (v3065 * v3048)
   t20 = (v3076 >> 0x3c)
   t21 = (v3085 >> 0x20)
   t22 = (v3087 >> (zext<64>(extract<7:0>(v3078)) & 0x3f))
   t23 = (v3094 ^ v3072)
   t24 = (v3101 * v3048)
   t25 = (v3121 ^ v3017)
   t26 = (v3132 ^ v3125)
   t27 = (v3143 - v3108)
   t28 = (v3134 | v3041)
   t29 = concat(0x0, ((v3169 == 1) ? 0x1 : 0x0))
   t30 = (v3175 ^ v3173)
   t31 = (v3177 * v3173)
   t32 = (v3188 >> 0x3c)
   t33 = (v3197 >> 0x20)
   t34 = (v3199 >> (zext<64>(extract<7:0>(v3190)) & 0x3f))
   t35 = (v3206 ^ v3184)
   t36 = (v3213 * v3173)
   t37 = (v3220 ^ v3017)
   t38 = concat(0x0, ((v3246 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3294)
   t40 = concat(extract<63:8>(v2058), 0x47)
   t41 = (v3295 * v3668)
   t42 = (v3670 + v2390)
   t43 = (v3695 - v3693)
   t44 = (v3872 - v3865)
   t45 = (v3882 + v3874)
   t46 = (v3865 + v3693)
   t47 = (v3896 + v3892)
   t48 = (v3942 - v3935)
   t49 = (v3952 + v3944)
   t50 = (v3935 + v3693)
   t51 = (v3966 + v3962)
   t52 = (v4012 - v4005)
   t53 = (v4022 + v4014)
   t54 = (v4005 + v3693)
   t55 = (v4036 + v4032)
   t56 = (v4082 - v4075)
   t57 = (v4092 + v4084)
   t58 = (v4075 + v3693)
   t59 = (v4106 + v4102)
   t60 = (v4152 - v4145)
   t61 = (v4162 + v4154)
   t62 = (v4145 + v3693)
   t63 = (v4176 + v4172)
   t64 = (v3697 - v4222)
   t65 = (v4237 + v4229)
   t66 = (v4222 + v3693)
   t67 = (v4251 + v4247)
   t68 = (v4996 ^ v5083)
   t69 = (v5085 * v5083)
   t70 = (v5096 >> 0x3c)
   t71 = (v5105 >> 0x20)
   t72 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t73 = (v5114 ^ v5092)
   t74 = (v5140 * v5083)
   t75 = (v5147 ^ v3017)
   t76 = (v5200 + v5151)
   t77 = (v5202 * v3295)
   t78 = (v5403 - v5379)
   t79 = (v5595 - v5602)
   t80 = (v5618 + v5610)
   t81 = (v5836 - v5672)
   t82 = (v6020 - v5672)
   t83 = (v6038 + v6030)
   t84 = (v6131 - v5672)
   t85 = (v6168 - v6123)
   t86 = (v6203 + v6195)
   t87 = (v6123 + v3771)
   t88 = (v6229 + v6221)
   t89 = (v6286 - v6288)
   t90 = (v6290 - v6266)
   t91 = (v6308 + v6306)
   t92 = zext<?>(v6422)
   t93 = zext<?>(v6431)
   t94 = (v6440 * v6432)
   t95 = (v6446 * v6432)
   t96 = (v6452 - v6420)
   t97 = (v6448 + v6420)
   t98 = (v6495 + v6442)
   t99 = zext<?>(v6513)
  t100 = zext<?>(v6522)
  t101 = zext<?>(v6530)
  t102 = zext<?>(v6533)
  t103 = concat(0x0, (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6558)
  t105 = zext<?>(v6569)
  t106 = zext<?>(v6577)
  t107 = zext<?>(v6585)
  t108 = zext<?>(v6588)
  t109 = concat(extract<63:8>(v6559), ((v6601 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, ((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, (((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6588)))
  t112 = zext<?>(v6621)
  t113 = zext<?>(v6624)
  t114 = zext<?>(v6632)
  t115 = zext<?>(v6640)
  t116 = (v6648 * v6641)
  t117 = (v6654 * v6641)
  t118 = (v6656 + v6511)
  t119 = (v6668 + v6650)
  t120 = (v6691 * v6693)
  t121 = (v6817 * v6815)
  t122 = (v6819 + v6695)
  t123 = (v6811 * v6831)
  t124 = (v6837 * v6693)
  t125 = (v6693 * v6815)
  t126 = (v6839 + v6833)
  t127 = (v6843 + v6833)
  t128 = (v6925 - v6929)
  t129 = (v6721 - v6929)
  t130 = (v7023 - v7016)
  t131 = (v7033 + v7025)
  t132 = (v7219 * v3295)
  t133 = (v7225 + v7221)
  t134 = (v7247 + v7239)
  t135 = (v7271 + v7261)
  t136 = (v7293 + v7285)
  t137 = (v7315 + v7307)
  t138 = (v7369 + v7361)
  t139 = (v7371 + v6245)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2050)
  t148 = extract<55:48>(v2050)
  t149 = extract<47:40>(v2050)
  t150 = extract<39:32>(v2050)
  t151 = extract<31:24>(v2050)
  t152 = extract<23:16>(v2050)
  t153 = extract<15:8>(v2050)
  t154 = extract<63:56>(v2054)
  t155 = extract<55:48>(v2054)
  t156 = extract<47:40>(v2054)
  t157 = extract<39:32>(v2054)
  t158 = extract<31:24>(v2054)
  t159 = extract<23:16>(v2054)
  t160 = extract<15:8>(v2054)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2053)
  t183 = extract<55:48>(v2053)
  t184 = extract<47:40>(v2053)
  t185 = extract<39:32>(v2053)
  t186 = extract<31:24>(v2053)
  t187 = extract<23:16>(v2053)
  t188 = extract<15:8>(v2053)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2403)
  t204 = extract<55:48>(v2403)
  t205 = extract<47:40>(v2403)
  t206 = extract<39:32>(v2403)
  t207 = extract<31:24>(v2403)
  t208 = extract<23:16>(v2403)
  t209 = extract<15:8>(v2403)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2049)
  t218 = extract<55:48>(v2049)
  t219 = extract<47:40>(v2049)
  t220 = extract<39:32>(v2049)
  t221 = extract<31:24>(v2049)
  t222 = extract<23:16>(v2049)
  t223 = extract<15:8>(v2049)
  t224 = extract<63:56>(v2972)
  t225 = extract<55:48>(v2972)
  t226 = extract<47:40>(v2972)
  t227 = extract<39:32>(v2972)
  t228 = extract<31:24>(v2972)
  t229 = extract<23:16>(v2972)
  t230 = extract<15:8>(v2972)
  t231 = extract<63:56>(v3108)
  t232 = extract<55:48>(v3108)
  t233 = extract<47:40>(v3108)
  t234 = extract<39:32>(v3108)
  t235 = extract<31:24>(v3108)
  t236 = extract<23:16>(v3108)
  t237 = extract<15:8>(v3108)
  t238 = (v3224 - v3231)
  t239 = (extract<31:0>(v3248) & extract<31:0>(v3171))
  t240 = extract<63:56>(v3295)
  t241 = extract<55:48>(v3295)
  t242 = extract<47:40>(v3295)
  t243 = extract<39:32>(v3295)
  t244 = extract<31:24>(v3294)
  t245 = extract<23:16>(v3294)
  t246 = extract<15:8>(v3294)
  t247 = extract<63:56>(v3653)
  t248 = extract<55:48>(v3653)
  t249 = extract<47:40>(v3653)
  t250 = extract<39:32>(v3653)
  t251 = extract<31:24>(v3653)
  t252 = extract<23:16>(v3653)
  t253 = extract<15:8>(v3653)
  t254 = extract<63:56>(v3674)
  t255 = extract<55:48>(v3674)
  t256 = extract<47:40>(v3674)
  t257 = extract<39:32>(v3674)
  t258 = extract<31:24>(v3674)
  t259 = extract<23:16>(v3674)
  t260 = extract<15:8>(v3674)
  t261 = extract<63:56>(v3784)
  t262 = extract<55:48>(v3784)
  t263 = extract<47:40>(v3784)
  t264 = extract<39:32>(v3784)
  t265 = extract<31:24>(v3784)
  t266 = extract<23:16>(v3784)
  t267 = extract<15:8>(v3784)
  t268 = extract<63:56>(v3797)
  t269 = extract<55:48>(v3797)
  t270 = extract<47:40>(v3797)
  t271 = extract<39:32>(v3797)
  t272 = extract<31:24>(v3797)
  t273 = extract<23:16>(v3797)
  t274 = extract<15:8>(v3797)
  t275 = extract<63:56>(v3812)
  t276 = extract<55:48>(v3812)
  t277 = extract<47:40>(v3812)
  t278 = extract<39:32>(v3812)
  t279 = extract<31:24>(v3812)
  t280 = extract<23:16>(v3812)
  t281 = extract<15:8>(v3812)
  t282 = extract<63:56>(v3825)
  t283 = extract<55:48>(v3825)
  t284 = extract<47:40>(v3825)
  t285 = extract<39:32>(v3825)
  t286 = extract<31:24>(v3825)
  t287 = extract<23:16>(v3825)
  t288 = extract<15:8>(v3825)
  t289 = extract<63:56>(v3693)
  t290 = extract<55:48>(v3693)
  t291 = extract<47:40>(v3693)
  t292 = extract<39:32>(v3693)
  t293 = extract<31:24>(v3693)
  t294 = extract<23:16>(v3693)
  t295 = extract<15:8>(v3693)
  t296 = extract<63:56>(v4205)
  t297 = extract<55:48>(v4205)
  t298 = extract<47:40>(v4205)
  t299 = extract<39:32>(v4205)
  t300 = extract<31:24>(v4205)
  t301 = extract<23:16>(v4205)
  t302 = extract<15:8>(v4205)
  t303 = extract<63:56>(v6245)
  t304 = extract<55:48>(v6245)
  t305 = extract<47:40>(v6245)
  t306 = extract<39:32>(v6245)
  t307 = extract<31:24>(v6245)
  t308 = extract<23:16>(v6245)
  t309 = extract<15:8>(v6245)
  t310 = (0xbac8d555 + extract<31:0>(v6420))
  t311 = (v6422 + 0x9873f2b2)
  t312 = extract<63:56>(v6466)
  t313 = extract<55:48>(v6466)
  t314 = extract<47:40>(v6466)
  t315 = extract<39:32>(v6466)
  t316 = extract<31:24>(v6466)
  t317 = extract<23:16>(v6466)
  t318 = extract<15:8>(v6466)
  t319 = extract<31:0>(v6511)
  t320 = (v6513 & 0x7fff)
  t321 = (v6530 >> 0xf)
  t322 = -(extract<15:0>(v6522))
  t323 = (v6533 + extract<31:0>(v6556))
  t324 = (v6558 << 0xf)
  t325 = (v6569 | v6522)
  t326 = (v6585 >> 0x1e)
  t327 = (v6558 & 0x7fff)
  t328 = (((((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0) & ((v6601 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6588))
  t329 = zext<?>(v6620)
  t330 = (v6621 << 0x1e)
  t331 = (v6577 & 0x3fffffff)
  t332 = (v6632 | v6624)
  t333 = extract<63:56>(v6725)
  t334 = extract<55:48>(v6725)
  t335 = extract<47:40>(v6725)
  t336 = extract<39:32>(v6725)
  t337 = extract<31:24>(v6725)
  t338 = extract<23:16>(v6725)
  t339 = extract<15:8>(v6725)
  t340 = extract<63:56>(v6749)
  t341 = extract<55:48>(v6749)
  t342 = extract<47:40>(v6749)
  t343 = extract<39:32>(v6749)
  t344 = extract<31:24>(v6749)
  t345 = extract<23:16>(v6749)
  t346 = extract<15:8>(v6749)
  t347 = extract<63:56>(v6499)
  t348 = extract<55:48>(v6499)
  t349 = extract<47:40>(v6499)
  t350 = extract<39:32>(v6499)
  t351 = extract<31:24>(v6499)
  t352 = extract<23:16>(v6499)
  t353 = extract<15:8>(v6499)
  t354 = extract<63:56>(v6672)
  t355 = extract<55:48>(v6672)
  t356 = extract<47:40>(v6672)
  t357 = extract<39:32>(v6672)
  t358 = extract<31:24>(v6672)
  t359 = extract<23:16>(v6672)
  t360 = extract<15:8>(v6672)
  t361 = extract<63:56>(v6891)
  t362 = extract<55:48>(v6891)
  t363 = extract<47:40>(v6891)
  t364 = extract<39:32>(v6891)
  t365 = extract<31:24>(v6891)
  t366 = extract<23:16>(v6891)
  t367 = extract<15:8>(v6891)
  t368 = extract<63:56>(v6910)
  t369 = extract<55:48>(v6910)
  t370 = extract<47:40>(v6910)
  t371 = extract<39:32>(v6910)
  t372 = extract<31:24>(v6910)
  t373 = extract<23:16>(v6910)
  t374 = extract<15:8>(v6910)
  t375 = extract<63:56>(v6995)
  t376 = extract<55:48>(v6995)
  t377 = extract<47:40>(v6995)
  t378 = extract<39:32>(v6995)
  t379 = extract<31:24>(v6995)
  t380 = extract<23:16>(v6995)
  t381 = extract<15:8>(v6995)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fd199d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fc0274: mov rbp, rsp
    rbp = v2770;

    // 0x140fc027e: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140fc0286: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140fc02d3: setb sil
    rsi = t1;

    // 0x140fc02ff: mov rdx, rcx
    rdx = v2913;

    // 0x140fc0310: mov r8, rbx
    r8 = v2792;

    // 0x140fc0313: xor r8, r9
    r8 = t2;

    // 0x140fc0316: imul r8, r9
    r8 = t3;

    // 0x140fc031a: mov rcx, r8
    rcx = v2939;

    // 0x140fc031d: shr rcx, 0x3c
    rcx = t4;

    // 0x140fc0321: mov r13, r8
    r13 = v2939;

    // 0x140fc0324: shr r13, 0x20
    r13 = t5;

    // 0x140fc0328: shr r13, cl
    r13 = t6;

    // 0x140fc0335: mov r11, rbx
    r11 = v2792;

    // 0x140fc0338: mov rax, rbx
    rax = v2792;

    // 0x140fc033b: xor r11, r10
    r11 = t7;

    // 0x140fc033e: imul r11, r10
    r11 = t8;

    // 0x140fc0342: mov rcx, r11
    rcx = v2981;

    // 0x140fc0345: shr rcx, 0x3c
    rcx = t9;

    // 0x140fc0349: mov rbx, r11
    rbx = v2981;

    // 0x140fc034c: shr rbx, 0x20
    rbx = t10;

    // 0x140fc0350: shr rbx, cl
    rbx = t11;

    // 0x140fc0353: xor r13, r8
    r13 = t12;

    // 0x140fc0356: imul r13, r9
    r13 = t13;

    // 0x140fc035a: xor rbx, r11
    rbx = t14;

    // 0x140fc035d: imul rbx, r10
    rbx = t15;

    // 0x140fc0361: xor rbx, r13
    rbx = t16;

    // 0x140fc036e: xor r11, rbx
    r11 = t17;

    // 0x140fc037b: mov r9, rax
    r9 = v2972;

    // 0x140fc037e: mov rdi, rax
    rdi = v2972;

    // 0x140fc0385: xor r9, r8
    r9 = t18;

    // 0x140fc0388: imul r9, r8
    r9 = t19;

    // 0x140fc038c: mov rcx, r9
    rcx = v3072;

    // 0x140fc038f: shr rcx, 0x3c
    rcx = t20;

    // 0x140fc0393: mov r10, r9
    r10 = v3072;

    // 0x140fc0396: shr r10, 0x20
    r10 = t21;

    // 0x140fc039a: shr r10, cl
    r10 = t22;

    // 0x140fc039d: xor r10, r9
    r10 = t23;

    // 0x140fc03a0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140fc03ac: imul r10, r8
    r10 = t24;

    // 0x140fc03b0: xor r10, r13
    r10 = t25;

    // 0x140fc03bd: xor rcx, r10
    rcx = t26;

    // 0x140fc03c7: mov r9, rbx
    r9 = v3141;

    // 0x140fc03ca: sub r9, rax
    r9 = t27;

    // 0x140fc03d4: or rcx, r11
    rcx = t28;

    // 0x140fc03d7: sete r10b
    r10 = t29;

    // 0x140fc03e5: mov r11, rdi
    r11 = v3052;

    // 0x140fc03e8: xor r11, r8
    r11 = t30;

    // 0x140fc03eb: imul r11, r8
    r11 = t31;

    // 0x140fc03ef: mov rcx, r11
    rcx = v3184;

    // 0x140fc03f2: shr rcx, 0x3c
    rcx = t32;

    // 0x140fc03f6: mov r14, r11
    r14 = v3184;

    // 0x140fc03f9: shr r14, 0x20
    r14 = t33;

    // 0x140fc03fd: shr r14, cl
    r14 = t34;

    // 0x140fc0400: xor r14, r11
    r14 = t35;

    // 0x140fc0403: imul r14, r8
    r14 = t36;

    // 0x140fc0407: xor r14, r13
    r14 = t37;

    // 0x140fc0419: sete dil
    rdi = t38;

    // 0x140fc041d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140fc042f: mov r11, r12
    r11 = v2673;

    // 0x140fc0432: mov rax, rdx
    rax = v3250;

    // 0x140fc0435: xor rax, r8
    rax = v3252;

    // 0x140fc043c: mov rcx, rax
    rcx = v3265;

    // 0x140fc0443: mov r12, rax
    r12 = v3265;

    // 0x140fc044d: and edi, r10d
    rdi = t39;

    // 0x140fc045b: mov rax, r12
    rax = v3320;

    // 0x140fc045e: mov r8, rdx
    r8 = v3250;

    // 0x140fc046b: xor r8, r12
    r8 = v3328;

    // 0x140fc0472: mov rcx, r8
    rcx = v3337;

    // 0x140fc0479: mov r10, r8
    r10 = v3337;

    // 0x140fc048d: mov r14, rdx
    r14 = v3250;

    // 0x140fc04a1: xor r14, r12
    r14 = v3397;

    // 0x140fc04a8: mov rcx, r14
    rcx = v3406;

    // 0x140fc04af: mov r8, r14
    r8 = v3406;

    // 0x140fc04f2: xor rdx, r14
    rdx = v3491;

    // 0x140fc04f9: mov rcx, rdx
    rcx = v3500;

    // 0x140fc0500: mov r12, rdx
    r12 = v3500;

    // 0x140fc0511: mov r14, qword ptr [rbp - 0x10]
    r14 = v2883;

    // 0x140fc0546: or sil, cl
    rsi = t40;

    // 0x140fc0550: or rax, r10
    rax = v3612;

    // 0x140fc0564: imul rcx, rax
    rcx = v3637;

    // 0x140fc0575: imul rsi, qword ptr [r11 + 0x120]
    rsi = v2057;

    // 0x140fc058e: imul rdi, rsi
    rdi = t41;

    // 0x140fc0592: add rdi, qword ptr [r11 + 0xc0]
    rdi = t42;

    // 0x140fc05a0: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x140fc05a4: mov rsi, rbx
    rsi = v3141;

    // 0x140fc05a7: sub rsi, rdx
    rsi = t43;

    // 0x140fc05b3: mov r8, rdi
    r8 = v3714;

    // 0x140fc05b6: imul r8, rsi
    r8 = v3697;

    // 0x140fc05ec: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x140fc05f3: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x140fc05fb: mov rax, qword ptr [r11 + 0x30]
    rax = v2050;

    // 0x140fc0603: mov rcx, qword ptr [r11 + 0xa8]
    rcx = v2315;

    // 0x140fc060a: mov rax, qword ptr [r11 + 0xf8]
    rax = v2053;

    // 0x140fc0618: mov rax, qword ptr [r11 + 0x170]
    rax = v2049;

    // 0x140fc0626: mov rax, qword ptr [rbp - 0x68]
    rax = v3108;

    // 0x140fc0645: mov r9, rsi
    r9 = v3697;

    // 0x140fc0648: sub r9, r8
    r9 = t44;

    // 0x140fc0655: add r14, r9
    r14 = t45;

    // 0x140fc0658: imul r14, rdi
    r14 = v3884;

    // 0x140fc065c: add r8, rdx
    r8 = t46;

    // 0x140fc065f: add r8, r14
    r8 = t47;

    // 0x140fc067f: mov r9, rsi
    r9 = v3697;

    // 0x140fc0682: sub r9, r8
    r9 = t48;

    // 0x140fc068f: add r14, r9
    r14 = t49;

    // 0x140fc0692: imul r14, rdi
    r14 = v3954;

    // 0x140fc0696: add r8, rdx
    r8 = t50;

    // 0x140fc0699: add r8, r14
    r8 = t51;

    // 0x140fc06b9: mov r9, rsi
    r9 = v3697;

    // 0x140fc06bc: sub r9, r8
    r9 = t52;

    // 0x140fc06c9: add r14, r9
    r14 = t53;

    // 0x140fc06cc: imul r14, rdi
    r14 = v4024;

    // 0x140fc06d0: add r8, rdx
    r8 = t54;

    // 0x140fc06d3: add r8, r14
    r8 = t55;

    // 0x140fc06f3: mov r9, rsi
    r9 = v3697;

    // 0x140fc06f6: sub r9, r8
    r9 = t56;

    // 0x140fc0703: add r14, r9
    r14 = t57;

    // 0x140fc0706: imul r14, rdi
    r14 = v4094;

    // 0x140fc070a: add r8, rdx
    r8 = t58;

    // 0x140fc070d: add r8, r14
    r8 = t59;

    // 0x140fc072d: mov r9, rsi
    r9 = v3697;

    // 0x140fc0730: sub r9, r8
    r9 = t60;

    // 0x140fc073d: add r14, r9
    r14 = t61;

    // 0x140fc0740: imul r14, rdi
    r14 = v4164;

    // 0x140fc0744: add r8, rdx
    r8 = t62;

    // 0x140fc074e: add r8, r14
    r8 = t63;

    // 0x140fc075b: mov r11, qword ptr [rbp - 0x48]
    r11 = v2972;

    // 0x140fc076d: mov r10, r15
    r10 = v2794;

    // 0x140fc0773: sub rsi, r8
    rsi = t64;

    // 0x140fc0780: add r9, rsi
    r9 = t65;

    // 0x140fc0783: imul r9, rdi
    r9 = v4239;

    // 0x140fc0787: add r8, rdx
    r8 = t66;

    // 0x140fc078a: add r8, r9
    r8 = t67;

    // 0x140fc07b7: mov rdx, rcx
    rdx = v3810;

    // 0x140fc07bd: mov r8, rbx
    r8 = v4304;

    // 0x140fc07d0: imul r9, rdi
    r9 = v4324;

    // 0x140fc07f7: mov r8, rbx
    r8 = v4304;

    // 0x140fc080a: imul r9, rdi
    r9 = v4394;

    // 0x140fc0831: mov r8, rbx
    r8 = v4304;

    // 0x140fc0844: imul r9, rdi
    r9 = v4464;

    // 0x140fc086b: mov r8, rbx
    r8 = v4304;

    // 0x140fc087e: imul r9, rdi
    r9 = v4534;

    // 0x140fc08a5: mov r8, rbx
    r8 = v4304;

    // 0x140fc08b8: imul r9, rdi
    r9 = v4604;

    // 0x140fc08dd: mov r8, rbx
    r8 = v4304;

    // 0x140fc08f0: imul r9, rdi
    r9 = v4666;

    // 0x140fc0917: mov r8, rbx
    r8 = v4304;

    // 0x140fc092a: imul r9, rdi
    r9 = v4736;

    // 0x140fc0951: mov r8, rbx
    r8 = v4304;

    // 0x140fc0964: imul r9, rdi
    r9 = v4806;

    // 0x140fc098a: mov r8, rbx
    r8 = v4304;

    // 0x140fc099d: mov r8, rdi
    r8 = v4876;

    // 0x140fc09a0: mov r12, qword ptr [rbp - 0x20]
    r12 = v2913;

    // 0x140fc09b8: sub r9, r8
    r9 = v4901;

    // 0x140fc09c8: sub rdi, r8
    rdi = v4876;

    // 0x140fc09d5: add rsi, r8
    rsi = v4935;

    // 0x140fc09d8: mov r15, qword ptr [rbp - 0x28]
    r15 = v2827;

    // 0x140fc09e0: sub rdi, r14
    rdi = v4927;

    // 0x140fc09e3: add rsi, r14
    rsi = v4954;

    // 0x140fc09eb: add rsi, rdi
    rsi = v4976;

    // 0x140fc09ee: mov r9, r11
    r9 = v4205;

    // 0x140fc09f1: mov rdi, r11
    rdi = v4205;

    // 0x140fc09f4: sub rdi, rax
    rdi = v4998;

    // 0x140fc09fb: add rdi, rax
    rdi = v3840;

    // 0x140fc0a32: imul rdi, rcx
    rdi = v5052;

    // 0x140fc0a43: xor r9, r8
    r9 = t68;

    // 0x140fc0a46: imul r9, r8
    r9 = t69;

    // 0x140fc0a4a: mov rcx, r9
    rcx = v5092;

    // 0x140fc0a4d: shr rcx, 0x3c
    rcx = t70;

    // 0x140fc0a51: mov rsi, r9
    rsi = v5092;

    // 0x140fc0a54: shr rsi, 0x20
    rsi = t71;

    // 0x140fc0a58: shr rsi, cl
    rsi = t72;

    // 0x140fc0a65: xor rsi, r9
    rsi = t73;

    // 0x140fc0a68: imul rsi, r8
    rsi = t74;

    // 0x140fc0a6c: xor rsi, r13
    rsi = t75;

    // 0x140fc0a6f: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3250;

    // 0x140fc0a76: mov r8, r13
    r8 = v5158;

    // 0x140fc0a83: xor r8, r9
    r8 = v5162;

    // 0x140fc0a8a: mov rcx, r8
    rcx = v5171;

    // 0x140fc0a91: mov rdi, r8
    rdi = v5171;

    // 0x140fc0a98: shr rdi, cl
    rdi = v5186;

    // 0x140fc0aa5: add rax, rsi
    rax = t76;

    // 0x140fc0aaf: mov r8, r13
    r8 = v5158;

    // 0x140fc0abc: xor r8, r9
    r8 = v5223;

    // 0x140fc0ac3: mov rcx, r8
    rcx = v5232;

    // 0x140fc0aca: mov rsi, r8
    rsi = v5232;

    // 0x140fc0ad1: shr rsi, cl
    rsi = v5247;

    // 0x140fc0ade: mov r8, r13
    r8 = v5158;

    // 0x140fc0aeb: xor r8, r9
    r8 = v5281;

    // 0x140fc0af2: mov rcx, r8
    rcx = v5290;

    // 0x140fc0af9: mov rbx, r8
    rbx = v5290;

    // 0x140fc0b10: mov r11, rcx
    r11 = v5321;

    // 0x140fc0b38: imul rax, qword ptr [rbp - 0x50]
    rax = t77;

    // 0x140fc0b51: sub rdi, rax
    rdi = t78;

    // 0x140fc0b58: mov rcx, r11
    rcx = v5328;

    // 0x140fc0b61: mov r8, r13
    r8 = v5158;

    // 0x140fc0b6e: xor r8, r9
    r8 = v5430;

    // 0x140fc0b75: mov rcx, r8
    rcx = v5439;

    // 0x140fc0b7c: mov r14, r8
    r14 = v5439;

    // 0x140fc0bac: mov r11, rdx
    r11 = v5520;

    // 0x140fc0bb3: mov r8, r13
    r8 = v5158;

    // 0x140fc0bc0: xor r8, r9
    r8 = v5528;

    // 0x140fc0bc7: mov rcx, r8
    rcx = v5537;

    // 0x140fc0bce: mov rbx, r8
    rbx = v5537;

    // 0x140fc0be9: add rdi, rax
    rdi = v5379;

    // 0x140fc0bec: sub rbx, rdi
    rbx = t79;

    // 0x140fc0bf9: add rax, rbx
    rax = t80;

    // 0x140fc0bfc: mov rsi, r13
    rsi = v5158;

    // 0x140fc0c09: xor rsi, r8
    rsi = v5630;

    // 0x140fc0c10: mov rcx, rsi
    rcx = v5639;

    // 0x140fc0c17: mov rdx, rsi
    rdx = v5639;

    // 0x140fc0c25: add rax, rdi
    rax = v5602;

    // 0x140fc0c2f: mov rdi, r13
    rdi = v5158;

    // 0x140fc0c32: mov r12, r13
    r12 = v5158;

    // 0x140fc0c3f: xor rdi, r8
    rdi = v5695;

    // 0x140fc0c46: mov rcx, rdi
    rcx = v5704;

    // 0x140fc0c4d: mov rsi, rdi
    rsi = v5704;

    // 0x140fc0c61: mov rdi, r13
    rdi = v5158;

    // 0x140fc0c6e: xor rdi, r8
    rdi = v5753;

    // 0x140fc0c75: mov rcx, rdi
    rcx = v5762;

    // 0x140fc0c7c: mov r9, rdi
    r9 = v5762;

    // 0x140fc0cba: sub rdi, rax
    rdi = t81;

    // 0x140fc0cc5: mov r13, r8
    r13 = v5846;

    // 0x140fc0cd6: mov r8, r12
    r8 = v5693;

    // 0x140fc0ce3: xor r8, r9
    r8 = v5883;

    // 0x140fc0cea: mov rcx, r8
    rcx = v5892;

    // 0x140fc0cf1: mov r14, r8
    r14 = v5892;

    // 0x140fc0d23: mov rsi, r12
    rsi = v5693;

    // 0x140fc0d30: xor rsi, r9
    rsi = v5964;

    // 0x140fc0d37: mov rcx, rsi
    rcx = v5973;

    // 0x140fc0d3e: mov r11, rsi
    r11 = v5973;

    // 0x140fc0d52: mov rcx, r11
    rcx = v6013;

    // 0x140fc0d55: sub rcx, rax
    rcx = t82;

    // 0x140fc0d58: sub rcx, rdi
    rcx = v6022;

    // 0x140fc0d65: add r9, rcx
    r9 = t83;

    // 0x140fc0d68: mov rdx, r12
    rdx = v5693;

    // 0x140fc0d75: xor rdx, r14
    rdx = v6050;

    // 0x140fc0d7c: mov rcx, rdx
    rcx = v6059;

    // 0x140fc0d83: mov r8, rdx
    r8 = v6059;

    // 0x140fc0da4: add rcx, rax
    rcx = v5672;

    // 0x140fc0da7: mov rdx, r8
    rdx = v6099;

    // 0x140fc0daa: sub rdx, rax
    rdx = t84;

    // 0x140fc0dad: sub rdx, rdi
    rdx = v6133;

    // 0x140fc0db0: sub rdx, r9
    rdx = v6141;

    // 0x140fc0db3: mov rax, qword ptr [rbp - 0x10]
    rax = v2883;

    // 0x140fc0dc7: sub rax, rcx
    rax = t85;

    // 0x140fc0dce: mov r9, rsi
    r9 = v6166;

    // 0x140fc0dd5: sub rdx, rax
    rdx = v6149;

    // 0x140fc0de2: add rdi, rdx
    rdi = t86;

    // 0x140fc0de5: add rcx, qword ptr [rbp - 0x60]
    rcx = t87;

    // 0x140fc0de9: add rcx, rax
    rcx = v6213;

    // 0x140fc0df6: add rax, rcx
    rax = t88;

    // 0x140fc0df9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3572;

    // 0x140fc0e01: add rax, rdi
    rax = v6231;

    // 0x140fc0e15: mov rbx, r10
    rbx = v4220;

    // 0x140fc0e1c: mov rax, qword ptr [rbp - 0x30]
    rax = v3784;

    // 0x140fc0e20: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3810;

    // 0x140fc0e27: sub rax, rdi
    rax = t89;

    // 0x140fc0e2a: sub rax, rcx
    rax = t90;

    // 0x140fc0e2d: mov rsi, rax
    rsi = v6298;

    // 0x140fc0e3a: add rax, rsi
    rax = t91;

    // 0x140fc0e4d: or r15, r13
    r15 = v5852;

    // 0x140fc0e50: mov rcx, r9
    rcx = v6182;

    // 0x140fc0e53: or rcx, rdx
    rcx = v6239;

    // 0x140fc0e5a: mov rdx, r15
    rdx = v6336;

    // 0x140fc0e5d: or rdx, rcx
    rdx = v6345;

    // 0x140fc0e64: mov r10, qword ptr [rbp - 0x40]
    r10 = v5385;

    // 0x140fc0e68: or r10, qword ptr [rbp - 0x20]
    r10 = v5566;

    // 0x140fc0e6c: or r10, rdx
    r10 = v6365;

    // 0x140fc0e73: add rdi, rax
    rdi = v6328;

    // 0x140fc0e7d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3693;

    // 0x140fc0e84: add eax, ecx
    rax = t92;

    // 0x140fc0e86: add eax, 0x9873f2b2
    rax = t93;

    // 0x140fc0e95: imul r9, rax
    r9 = t94;

    // 0x140fc0ea3: imul rdx, rax
    rdx = t95;

    // 0x140fc0ea7: mov rax, qword ptr [rbp - 0x18]
    rax = v3797;

    // 0x140fc0eab: sub rax, rcx
    rax = t96;

    // 0x140fc0eb2: add rax, rcx
    rax = v6420;

    // 0x140fc0eb9: add rdx, rcx
    rdx = t97;

    // 0x140fc0ebc: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3619;

    // 0x140fc0ec3: imul rdx, rcx
    rdx = v6485;

    // 0x140fc0ec7: add rdx, r9
    rdx = t98;

    // 0x140fc0ed1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3812;

    // 0x140fc0ed8: add r9d, esi
    r9 = t99;

    // 0x140fc0edb: and r9d, 0x7fff
    r9 = t100;

    // 0x140fc0ee2: mov r14d, esi
    r14 = t101;

    // 0x140fc0ee5: shr r14d, 0xf
    r14 = t102;

    // 0x140fc0ef0: seta r13b
    r13 = t103;

    // 0x140fc0ef4: add r14d, r13d
    r14 = t104;

    // 0x140fc0ef7: mov eax, r14d
    rax = t104;

    // 0x140fc0efa: shl eax, 0xf
    rax = t105;

    // 0x140fc0efd: or eax, r9d
    rax = t106;

    // 0x140fc0f00: mov r9d, esi
    r9 = t107;

    // 0x140fc0f03: shr r9d, 0x1e
    r9 = t108;

    // 0x140fc0f0e: sete r14b
    r14 = t109;

    // 0x140fc0f12: and r13b, r14b
    r13 = t110;

    // 0x140fc0f15: add r13b, r9b
    r13 = t111;

    // 0x140fc0f18: movzx r9d, r13b
    r9 = t112;

    // 0x140fc0f1c: shl r9d, 0x1e
    r9 = t113;

    // 0x140fc0f20: and eax, 0x3fffffff
    rax = t114;

    // 0x140fc0f25: or eax, r9d
    rax = t115;

    // 0x140fc0f32: imul r9, rax
    r9 = t116;

    // 0x140fc0f40: imul r13, rax
    r13 = t117;

    // 0x140fc0f44: add r13, rsi
    r13 = t118;

    // 0x140fc0f47: imul r13, rcx
    r13 = v6660;

    // 0x140fc0f4b: add r13, r9
    r13 = t119;

    // 0x140fc0f4e: mov rax, qword ptr [rbp - 0x88]
    rax = v5502;

    // 0x140fc0f6a: mov r12, qword ptr [rbp - 0x68]
    r12 = v3108;

    // 0x140fc0f6e: imul rsi, r12
    rsi = t120;

    // 0x140fc0f8b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5121;

    // 0x140fc0f96: mov rax, qword ptr [rbp - 0xd0]
    rax = v3254;

    // 0x140fc0f9d: mov r9, qword ptr [rbp - 0x10]
    r9 = v6245;

    // 0x140fc0fa8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6466;

    // 0x140fc0fbb: mov r13, rax
    r13 = v6723;

    // 0x140fc0fc8: or rcx, r15
    rcx = v6802;

    // 0x140fc0fcb: imul rcx, r12
    rcx = v6693;

    // 0x140fc0fd9: mov rax, rcx
    rax = v6811;

    // 0x140fc0fdc: imul rax, rdi
    rax = t121;

    // 0x140fc0fe0: add rax, rsi
    rax = t122;

    // 0x140fc0fed: imul rcx, rdx
    rcx = t123;

    // 0x140fc0ffb: imul rdx, r12
    rdx = t124;

    // 0x140fc0fff: imul r12, rdi
    r12 = t125;

    // 0x140fc1003: add rdx, rcx
    rdx = t126;

    // 0x140fc1006: add r12, rcx
    r12 = t127;

    // 0x140fc1009: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6166;

    // 0x140fc1011: add rax, rdx
    rax = v6823;

    // 0x140fc1014: sub r12, rdx
    r12 = v6855;

    // 0x140fc1017: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3572;

    // 0x140fc101f: add r12, rax
    r12 = v6869;

    // 0x140fc1029: mov rax, qword ptr [rbp - 0xe0]
    rax = v3653;

    // 0x140fc1045: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2972;

    // 0x140fc1049: sub rax, rcx
    rax = t128;

    // 0x140fc104c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5385;

    // 0x140fc1054: sub r14, rcx
    r14 = t129;

    // 0x140fc1057: sub r14, rax
    r14 = v6945;

    // 0x140fc105a: mov r9, qword ptr [rbp - 0x20]
    r9 = v5566;

    // 0x140fc1062: add r14, rax
    r14 = v6941;

    // 0x140fc1065: add rcx, r14
    rcx = v6929;

    // 0x140fc1070: add r14, rcx
    r14 = v6975;

    // 0x140fc1088: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3825;

    // 0x140fc108f: sub rdx, rax
    rdx = t130;

    // 0x140fc109c: add rcx, rdx
    rcx = t131;

    // 0x140fc10b0: add rdx, rcx
    rdx = v7049;

    // 0x140fc10c4: mov r10, qword ptr [rbp - 0x80]
    r10 = v5846;

    // 0x140fc10d6: add rcx, rax
    rcx = v7084;

    // 0x140fc10dc: mov r11, qword ptr [rbp - 0x28]
    r11 = v5955;

    // 0x140fc10e4: sub rax, rcx
    rax = v7080;

    // 0x140fc10f1: add rdx, rax
    rdx = v7116;

    // 0x140fc10f8: add rax, r8
    rax = v6099;

    // 0x140fc10fb: sub rax, rdx
    rax = v7130;

    // 0x140fc111d: add rax, qword ptr [rbp - 0x60]
    rax = v3771;

    // 0x140fc1121: add rax, rcx
    rax = v7166;

    // 0x140fc1124: add rax, rdx
    rax = v7174;

    // 0x140fc1134: add rcx, rsi
    rcx = v7192;

    // 0x140fc1148: imul rcx, qword ptr [rbp - 0x50]
    rcx = t132;

    // 0x140fc1157: add rax, rcx
    rax = t133;

    // 0x140fc115e: sub rcx, rax
    rcx = v7221;

    // 0x140fc116b: add rdx, rcx
    rdx = t134;

    // 0x140fc1172: sub rcx, rdx
    rcx = v7239;

    // 0x140fc1175: mov r8, rdx
    r8 = v7257;

    // 0x140fc1182: add rdx, rcx
    rdx = t135;

    // 0x140fc1189: sub rcx, rdx
    rcx = v7261;

    // 0x140fc1196: add rsi, rcx
    rsi = t136;

    // 0x140fc119d: sub rcx, rsi
    rcx = v7285;

    // 0x140fc11aa: add rdi, rcx
    rdi = t137;

    // 0x140fc11b2: add rax, qword ptr [rbp - 0xe8]
    rax = v3674;

    // 0x140fc11b9: add rax, r8
    rax = v7329;

    // 0x140fc11bc: add rax, rdx
    rax = v7337;

    // 0x140fc11bf: add rax, rsi
    rax = v7345;

    // 0x140fc11c2: add rax, rdi
    rax = v7353;

    // 0x140fc11cf: add rcx, rax
    rcx = t138;

    // 0x140fc11d2: add rcx, qword ptr [rbp - 0x10]
    rcx = t139;

    // 0x140fc11d6: mov r12, r13
    r12 = v6784;

    // 0x140fc11e0: pop rbp
    rbp = v2057;

    // 0x140391fbb: mov rsp, r12
    rsp = v7387;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6403;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6749;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6499;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6672;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6891;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6910;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6995;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7057;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140391fcb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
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
    *(uint8_t*)0x7fff001fee77 = t147;
    *(uint8_t*)0x7fff001fee76 = t148;
    *(uint8_t*)0x7fff001fee75 = t149;
    *(uint8_t*)0x7fff001fee74 = t150;
    *(uint8_t*)0x7fff001fee73 = t151;
    *(uint8_t*)0x7fff001fee72 = t152;
    *(uint8_t*)0x7fff001fee71 = t153;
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
    *(uint8_t*)0x7fff001fee97 = t154;
    *(uint8_t*)0x7fff001fee96 = t155;
    *(uint8_t*)0x7fff001fee95 = t156;
    *(uint8_t*)0x7fff001fee94 = t157;
    *(uint8_t*)0x7fff001fee93 = t158;
    *(uint8_t*)0x7fff001fee92 = t159;
    *(uint8_t*)0x7fff001fee91 = t160;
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
    *(uint8_t*)0x7fff001feecf = t161;
    *(uint8_t*)0x7fff001feece = t162;
    *(uint8_t*)0x7fff001feecd = t163;
    *(uint8_t*)0x7fff001feecc = t164;
    *(uint8_t*)0x7fff001feecb = t165;
    *(uint8_t*)0x7fff001feeca = t166;
    *(uint8_t*)0x7fff001feec9 = t167;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001fef2f = t175;
    *(uint8_t*)0x7fff001fef2e = t176;
    *(uint8_t*)0x7fff001fef2d = t177;
    *(uint8_t*)0x7fff001fef2c = t178;
    *(uint8_t*)0x7fff001fef2b = t179;
    *(uint8_t*)0x7fff001fef2a = t180;
    *(uint8_t*)0x7fff001fef29 = t181;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t182;
    *(uint8_t*)0x7fff001fef3e = t183;
    *(uint8_t*)0x7fff001fef3d = t184;
    *(uint8_t*)0x7fff001fef3c = t185;
    *(uint8_t*)0x7fff001fef3b = t186;
    *(uint8_t*)0x7fff001fef3a = t187;
    *(uint8_t*)0x7fff001fef39 = t188;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t189;
    *(uint8_t*)0x7fff001fef46 = t190;
    *(uint8_t*)0x7fff001fef45 = t191;
    *(uint8_t*)0x7fff001fef44 = t192;
    *(uint8_t*)0x7fff001fef43 = t193;
    *(uint8_t*)0x7fff001fef42 = t194;
    *(uint8_t*)0x7fff001fef41 = t195;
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
    *(uint8_t*)0x7fff001fef67 = t196;
    *(uint8_t*)0x7fff001fef66 = t197;
    *(uint8_t*)0x7fff001fef65 = t198;
    *(uint8_t*)0x7fff001fef64 = t199;
    *(uint8_t*)0x7fff001fef63 = t200;
    *(uint8_t*)0x7fff001fef62 = t201;
    *(uint8_t*)0x7fff001fef61 = t202;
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
    *(uint8_t*)0x7fff001fef97 = t203;
    *(uint8_t*)0x7fff001fef96 = t204;
    *(uint8_t*)0x7fff001fef95 = t205;
    *(uint8_t*)0x7fff001fef94 = t206;
    *(uint8_t*)0x7fff001fef93 = t207;
    *(uint8_t*)0x7fff001fef92 = t208;
    *(uint8_t*)0x7fff001fef91 = t209;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t210;
    *(uint8_t*)0x7fff001fef9e = t211;
    *(uint8_t*)0x7fff001fef9d = t212;
    *(uint8_t*)0x7fff001fef9c = t213;
    *(uint8_t*)0x7fff001fef9b = t214;
    *(uint8_t*)0x7fff001fef9a = t215;
    *(uint8_t*)0x7fff001fef99 = t216;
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
    *(uint8_t*)0x7fff001fefb7 = t217;
    *(uint8_t*)0x7fff001fefb6 = t218;
    *(uint8_t*)0x7fff001fefb5 = t219;
    *(uint8_t*)0x7fff001fefb4 = t220;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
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

    // 0x1403bc4f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fd19ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fd19bf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fc0273: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fc0298: cmp r15, rax
    *(bytes<0>*)<sym> = 0xffa698328fce345d;

    // 0x140fc029b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140fc02ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe63be2042c67e364;

    // 0x140fc02b1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x140fc02bf: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe63be2042c67e363;

    // 0x140fc02d0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5b64fba5b5e2d70f;

    // 0x140fc02e3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5b64fba5b5e2d710;

    // 0x140fc02e9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x140fc02f9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xffa698328fce345e;

    // 0x140fc0302: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2913;

    // 0x140fc0381: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t224;
    *(uint8_t*)0x7fff001fedee = t225;
    *(uint8_t*)0x7fff001feded = t226;
    *(uint8_t*)0x7fff001fedec = t227;
    *(uint8_t*)0x7fff001fedeb = t228;
    *(uint8_t*)0x7fff001fedea = t229;
    *(uint8_t*)0x7fff001fede9 = t230;
    *(uint64_t*)0x7fff001fede8 = v2972;

    // 0x140fc03a8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t231;
    *(uint8_t*)0x7fff001fedce = t232;
    *(uint8_t*)0x7fff001fedcd = t233;
    *(uint8_t*)0x7fff001fedcc = t234;
    *(uint8_t*)0x7fff001fedcb = t235;
    *(uint8_t*)0x7fff001fedca = t236;
    *(uint8_t*)0x7fff001fedc9 = t237;
    *(uint64_t*)0x7fff001fedc8 = v3108;

    // 0x140fc0416: cmp r14, rcx
    *(bytes<0>*)<sym> = t238;

    // 0x140fc044d: and edi, r10d
    *(bytes<0>*)<sym> = t239;

    // 0x140fc0450: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t240;
    *(uint8_t*)0x7fff001fede6 = t241;
    *(uint8_t*)0x7fff001fede5 = t242;
    *(uint8_t*)0x7fff001fede4 = t243;
    *(uint8_t*)0x7fff001fede3 = t244;
    *(uint8_t*)0x7fff001fede2 = t245;
    *(uint8_t*)0x7fff001fede1 = t246;
    *(uint64_t*)0x7fff001fede0 = v3295;

    // 0x140fc0490: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3250;

    // 0x140fc04d0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3324;

    // 0x140fc0525: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xda4018ac5a445498;

    // 0x140fc0539: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3572;

    // 0x140fc0543: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x46;

    // 0x140fc0553: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3619;

    // 0x140fc057d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t247;
    *(uint8_t*)0x7fff001fed56 = t248;
    *(uint8_t*)0x7fff001fed55 = t249;
    *(uint8_t*)0x7fff001fed54 = t250;
    *(uint8_t*)0x7fff001fed53 = t251;
    *(uint8_t*)0x7fff001fed52 = t252;
    *(uint8_t*)0x7fff001fed51 = t253;
    *(uint64_t*)0x7fff001fed50 = v3653;

    // 0x140fc0599: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t254;
    *(uint8_t*)0x7fff001fed4e = t255;
    *(uint8_t*)0x7fff001fed4d = t256;
    *(uint8_t*)0x7fff001fed4c = t257;
    *(uint8_t*)0x7fff001fed4b = t258;
    *(uint8_t*)0x7fff001fed4a = t259;
    *(uint8_t*)0x7fff001fed49 = t260;
    *(uint64_t*)0x7fff001fed48 = v3674;

    // 0x140fc05e5: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3254;

    // 0x140fc05ef: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x20;
    *(uint8_t*)0x7fff001fedd6 = 0x58;
    *(uint8_t*)0x7fff001fedd5 = 0x75;
    *(uint8_t*)0x7fff001fedd4 = 0xf8;
    *(uint8_t*)0x7fff001fedd3 = 0x88;
    *(uint8_t*)0x7fff001fedd2 = 0x2c;
    *(uint8_t*)0x7fff001fedd1 = 0x3b;
    *(uint64_t*)0x7fff001fedd0 = v3771;

    // 0x140fc05f7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t261;
    *(uint8_t*)0x7fff001fee06 = t262;
    *(uint8_t*)0x7fff001fee05 = t263;
    *(uint8_t*)0x7fff001fee04 = t264;
    *(uint8_t*)0x7fff001fee03 = t265;
    *(uint8_t*)0x7fff001fee02 = t266;
    *(uint8_t*)0x7fff001fee01 = t267;
    *(uint64_t*)0x7fff001fee00 = v3784;

    // 0x140fc05ff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t268;
    *(uint8_t*)0x7fff001fee1e = t269;
    *(uint8_t*)0x7fff001fee1d = t270;
    *(uint8_t*)0x7fff001fee1c = t271;
    *(uint8_t*)0x7fff001fee1b = t272;
    *(uint8_t*)0x7fff001fee1a = t273;
    *(uint8_t*)0x7fff001fee19 = t274;
    *(uint64_t*)0x7fff001fee18 = v3797;

    // 0x140fc0611: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t275;
    *(uint8_t*)0x7fff001fed76 = t276;
    *(uint8_t*)0x7fff001fed75 = t277;
    *(uint8_t*)0x7fff001fed74 = t278;
    *(uint8_t*)0x7fff001fed73 = t279;
    *(uint8_t*)0x7fff001fed72 = t280;
    *(uint8_t*)0x7fff001fed71 = t281;
    *(uint64_t*)0x7fff001fed70 = v3812;

    // 0x140fc061f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t282;
    *(uint8_t*)0x7fff001fed5e = t283;
    *(uint8_t*)0x7fff001fed5d = t284;
    *(uint8_t*)0x7fff001fed5c = t285;
    *(uint8_t*)0x7fff001fed5b = t286;
    *(uint8_t*)0x7fff001fed5a = t287;
    *(uint8_t*)0x7fff001fed59 = t288;
    *(uint64_t*)0x7fff001fed58 = v3825;

    // 0x140fc0747: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t289;
    *(uint8_t*)0x7fff001fed7e = t290;
    *(uint8_t*)0x7fff001fed7d = t291;
    *(uint8_t*)0x7fff001fed7c = t292;
    *(uint8_t*)0x7fff001fed7b = t293;
    *(uint8_t*)0x7fff001fed7a = t294;
    *(uint8_t*)0x7fff001fed79 = t295;
    *(uint64_t*)0x7fff001fed78 = v3693;

    // 0x140fc075f: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x7fff001fed37 = t296;
    *(uint8_t*)0x7fff001fed36 = t297;
    *(uint8_t*)0x7fff001fed35 = t298;
    *(uint8_t*)0x7fff001fed34 = t299;
    *(uint8_t*)0x7fff001fed33 = t300;
    *(uint8_t*)0x7fff001fed32 = t301;
    *(uint8_t*)0x7fff001fed31 = t302;
    *(uint64_t*)0x7fff001fed30 = v4205;

    // 0x140fc07a6: mov dword ptr [r9 + r8], esi
    *(uint32_t*)0x7fff001fed30 = 0x5186592e;

    // 0x140fc08cc: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001fed37 = t296;
    *(uint8_t*)0x7fff001fed36 = t297;
    *(uint8_t*)0x7fff001fed35 = t298;
    *(uint8_t*)0x7fff001fed34 = t299;
    *(uint8_t*)0x7fff001fed33 = t300;
    *(uint8_t*)0x7fff001fed32 = t301;
    *(uint8_t*)0x7fff001fed31 = t302;
    *(uint64_t*)0x7fff001fed30 = v4205;

    // 0x140fc0978: movdqu xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x3e;
    *(uint8_t*)0x7fff001fed36 = 0x92;
    *(uint8_t*)0x7fff001fed35 = 0x35;
    *(uint8_t*)0x7fff001fed34 = 0xeb;
    *(uint8_t*)0x7fff001fed33 = 0x6a;
    *(uint8_t*)0x7fff001fed32 = 0x87;
    *(uint8_t*)0x7fff001fed31 = 0xa6;
    *(uint128_t*)0x7fff001fed30 = 0x3e9235eb6a87a6d2;

    // 0x140fc09ce: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3810;

    // 0x140fc0a08: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5012;

    // 0x140fc0a5e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xda;
    *(uint8_t*)0x7fff001fed86 = 0x9d;
    *(uint8_t*)0x7fff001fed85 = 0x1d;
    *(uint8_t*)0x7fff001fed84 = 0x1e;
    *(uint8_t*)0x7fff001fed83 = 0xd8;
    *(uint8_t*)0x7fff001fed82 = 0xea;
    *(uint8_t*)0x7fff001fed81 = 0x48;
    *(uint64_t*)0x7fff001fed80 = v5121;

    // 0x140fc0b13: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xe9;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0xf2;
    *(uint8_t*)0x7fff001fed9c = 0xab;
    *(uint8_t*)0x7fff001fed9b = 0x9c;
    *(uint8_t*)0x7fff001fed9a = 0xeb;
    *(uint8_t*)0x7fff001fed99 = 0xa0;
    *(uint64_t*)0x7fff001fed98 = v5321;

    // 0x140fc0b31: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x85;
    *(uint8_t*)0x7fff001fed96 = 0x41;
    *(uint8_t*)0x7fff001fed95 = 0xcb;
    *(uint8_t*)0x7fff001fed94 = 0xfc;
    *(uint8_t*)0x7fff001fed93 = 0xfe;
    *(uint8_t*)0x7fff001fed92 = 0xd6;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v5361;

    // 0x140fc0b43: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5385;

    // 0x140fc0ba2: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xec;
    *(uint8_t*)0x7fff001fedae = 0x85;
    *(uint8_t*)0x7fff001fedad = 0xe9;
    *(uint8_t*)0x7fff001fedac = 0xac;
    *(uint8_t*)0x7fff001fedab = 0x9b;
    *(uint8_t*)0x7fff001fedaa = 0xbb;
    *(uint8_t*)0x7fff001feda9 = 0xe7;
    *(uint64_t*)0x7fff001feda8 = v5502;

    // 0x140fc0bdb: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5566;

    // 0x140fc0cc8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5846;

    // 0x140fc0d0f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7230858f92fc8143;

    // 0x140fc0d98: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5955;

    // 0x140fc0dd1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6166;

    // 0x140fc0e04: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
    *(uint64_t*)0x7fff001fee20 = v6245;

    // 0x140fc0e18: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x29;
    *(uint8_t*)0x7fff001fedbe = 0xba;
    *(uint8_t*)0x7fff001fedbd = 0x10;
    *(uint8_t*)0x7fff001fedbc = 0x5a;
    *(uint8_t*)0x7fff001fedbb = 0xfe;
    *(uint8_t*)0x7fff001fedba = 0x3;
    *(uint8_t*)0x7fff001fedb9 = 0xc1;
    *(uint64_t*)0x7fff001fedb8 = v4220;

    // 0x140fc0e56: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6345;

    // 0x140fc0e60: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6365;

    // 0x140fc0e84: add eax, ecx
    *(bytes<0>*)<sym> = t310;

    // 0x140fc0e86: add eax, 0x9873f2b2
    *(bytes<0>*)<sym> = t311;

    // 0x140fc0eb5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t312;
    *(uint8_t*)0x7fff001fee1e = t313;
    *(uint8_t*)0x7fff001fee1d = t314;
    *(uint8_t*)0x7fff001fee1c = t315;
    *(uint8_t*)0x7fff001fee1b = t316;
    *(uint8_t*)0x7fff001fee1a = t317;
    *(uint8_t*)0x7fff001fee19 = t318;
    *(uint64_t*)0x7fff001fee18 = v6466;

    // 0x140fc0ed8: add r9d, esi
    *(bytes<0>*)<sym> = t319;

    // 0x140fc0edb: and r9d, 0x7fff
    *(bytes<0>*)<sym> = t320;

    // 0x140fc0ee2: mov r14d, esi
    *(bytes<0>*)<sym> = t319;

    // 0x140fc0ee5: shr r14d, 0xf
    *(bytes<0>*)<sym> = t321;

    // 0x140fc0eec: cmp ax, r9w
    *(bytes<0>*)<sym> = t322;

    // 0x140fc0ef4: add r14d, r13d
    *(bytes<0>*)<sym> = t323;

    // 0x140fc0efa: shl eax, 0xf
    *(bytes<0>*)<sym> = t324;

    // 0x140fc0efd: or eax, r9d
    *(bytes<0>*)<sym> = t325;

    // 0x140fc0f00: mov r9d, esi
    *(bytes<0>*)<sym> = t319;

    // 0x140fc0f03: shr r9d, 0x1e
    *(bytes<0>*)<sym> = t326;

    // 0x140fc0f07: test r14d, 0x7fff
    *(bytes<0>*)<sym> = t327;

    // 0x140fc0f18: movzx r9d, r13b
    *(bytes<0>*)<sym> = t328;
    *(bytes<0>*)<sym> = t329;

    // 0x140fc0f1c: shl r9d, 0x1e
    *(bytes<0>*)<sym> = t330;

    // 0x140fc0f20: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t331;

    // 0x140fc0f25: or eax, r9d
    *(bytes<0>*)<sym> = t332;

    // 0x140fc0fa1: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t333;
    *(uint8_t*)0x7fff001fee46 = t334;
    *(uint8_t*)0x7fff001fee45 = t335;
    *(uint8_t*)0x7fff001fee44 = t336;
    *(uint8_t*)0x7fff001fee43 = t337;
    *(uint8_t*)0x7fff001fee42 = t338;
    *(uint8_t*)0x7fff001fee41 = t339;
    *(uint64_t*)0x7fff001fee40 = v6725;

    // 0x140fc0fa4: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v6403;

    // 0x140fc0fac: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
    *(uint64_t*)0x7fff001fee70 = v6749;

    // 0x140fc0fb0: mov qword ptr [rax + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
    *(uint64_t*)0x7fff001fee90 = v6499;

    // 0x140fc0fb4: mov qword ptr [rax + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v6672;

    // 0x140fc1022: mov qword ptr [r13 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
    *(uint64_t*)0x7fff001fef40 = v6891;

    // 0x140fc1030: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
    *(uint64_t*)0x7fff001fef60 = v6910;

    // 0x140fc1073: mov qword ptr [r13 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
    *(uint64_t*)0x7fff001fef98 = v6995;

    // 0x140fc10b3: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x2;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7057;

    // 0x140fc1137: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x7b;
    *(uint8_t*)0x7fff001fefde = 0x85;
    *(uint8_t*)0x7fff001fefdd = 0xf2;
    *(uint8_t*)0x7fff001fefdc = 0xf8;
    *(uint8_t*)0x7fff001fefdb = 0x9b;
    *(uint8_t*)0x7fff001fefda = 0x7d;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v7200;

    // 0x140391fbe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x140391fc3;

    // 0x140391fcb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x140391fcf;

    // 0x17ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
